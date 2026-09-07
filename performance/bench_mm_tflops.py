#!/usr/bin/env python3
"""
Matrix-multiply (GEMM) peak-TFLOPS benchmark for NVIDIA CUDA GPUs (incl. Blackwell)
and Ascend 910C NPUs. Backend is auto-detected: torch_npu importable + NPU available
-> NPU, else CUDA.

Each dtype is an independent test with its own data prep and shape sweep; the best
result is kept (half precision likes a mid square, fp8/int8 like tall shapes). On
CUDA every dtype is measured through BOTH the plain torch operator AND a direct
swept cublasLtMatmul (one shared load_inline extension) and keeps the faster —
which one wins is torch/driver/machine specific and has flipped between machines
(the sweep wins e.g. int8 on Hopper and fp8 on SM120; torch wins nvfp4 on SM120),
so it is measured per run instead of hard-coded. The operator column reports who
won:

  * fp64        -> torch.matmul | cublasLt 64F (fp64 tensor cores, datacenter dies
                   only — consumer silicon has none, see fp64_cc)
  * fp64_cc     -> fma64 (register FMA chains on the fp64 CUDA-core units — the
                   spec-sheet "FP64" figure. No library DGEMM stays off the fp64
                   tensor cores on datacenter dies, so this row is a microkernel;
                   torch.matmul joins on consumer dies, where its DGEMM already
                   runs on the CUDA cores)
  * fp32_cc     -> torch.matmul | cublasLt 32F (classic fp32 on CUDA cores)
  * tf32        -> torch.matmul(allow_tf32) | cublasLt 32F_FAST_TF32 (fp32 operands
                   rounded to a 10-bit mantissa on tensor cores; Ampere+, CUDA only)
  * bf16 / fp16 -> torch.matmul | cublasLt 16BF/16F   (separate tests: each dtype
                   picks its own kernels)
  * fp8 e4m3    -> torch._scaled_mm(use_fast_accum=True) | cublasLt E4M3 fast-accum
                   (fp16 accumulate = the spec-sheet mode)
  * int8        -> torch._int_mm | cublasLt 8I/32I (int32 accumulate; figure is
                   integer TOPS in the same unit). NPU: torch_npu.npu_quant_matmul
                   (int8 x int8, one fp32 scale per output column, bf16 output)
  * nvfp4 e2m1  -> torch._scaled_mm | cublasLt E2M1+VEC16_UE4M3 (block-scaled FP4:
                   packed float4_e2m1fn_x2 operands + e4m3 scales, 1 per 16 K-elems,
                   swizzled 128x4 layout). Blackwell sm100+ only, CUDA >= 12.8.
  * mxfp4 e2m1  -> RESERVED: provably no operator on the GPUs this script targets
                   (Hopper has no FP4 cores; on SM120 torch gates its recipe to
                   B200/B300 and raw cuBLASLt returns NOT_SUPPORTED for VEC32_UE8M0).
                   The cublasLt mode stays wired so a B200/B300 lights it up alone.

Row naming: bare format name = the tensor-core row; _cc suffix = the CUDA-core
row. fp64 is the only format that has both; fp32 has no tensor core (the
tensor-core fp32 mode is tf32), hence fp32_cc.

The direct cublasLt path needs nvcc + ninja (one tiny extension shared by all
dtypes, no CUTLASS; per-mode one-shot correctness gates). Without a compiler, or
for any mode whose gate fails, the script silently degrades to torch-only.
--backends torch skips the extension entirely.

TFLOPS = 2*M*N*K / time  (dense, no sparsity).

Usage:
    CUDA_VISIBLE_DEVICES=0 python bench_mm_tflops.py
    ASCEND_RT_VISIBLE_DEVICES=0 python bench_mm_tflops.py              # Ascend NPU
    python bench_mm_tflops.py --dtype bf16,int8 --iters 20
    python bench_mm_tflops.py --backends torch                         # torch only
"""

import argparse
import shutil
import sys
import textwrap

import torch

try:  # registers the NPU backend; its presence selects the NPU code path
    import torch_npu  # noqa: F401
    _NPU = torch.npu.is_available()
except ImportError:
    torch_npu = None
    _NPU = False

DEV = "npu" if _NPU else "cuda"

# Backend policy: "auto" times both the torch operator and the swept direct cublasLt
# call (needs nvcc+ninja) and keeps the best; "torch" times the torch operator only.
_BACKENDS = "auto"


def devapi():
    return torch.npu if _NPU else torch.cuda


# Shapes swept per dtype
SHAPES = [
    (4096, 4096, 4096),
    (8192, 8192, 8192),
    (8192, 2048, 8192),
    (32768, 8192, 8192),
]

# both fp64 rows sweep smaller shapes: the big squares run minutes at 1/64-rate fp64
_FP64_SHAPES = [(2048, 2048, 2048), (4096, 4096, 4096), (8192, 2048, 8192)]
DTYPE_SHAPES = {"fp64": _FP64_SHAPES, "fp64_cc": _FP64_SHAPES}


def time_shape(fn, M, N, K, warmup, iters):
    api = devapi()
    for _ in range(warmup):
        fn()
    api.synchronize()
    s = api.Event(enable_timing=True)
    e = api.Event(enable_timing=True)
    ts = []
    for _ in range(iters):
        s.record()
        fn()
        e.record()
        api.synchronize()
        ts.append(s.elapsed_time(e))
    ts.sort()
    best_s = ts[0] * 1e-3
    return (2.0 * M * N * K) / best_s / 1e12


# =========================================================================================
# Direct cuBLASLt backend — ONE extension shared by every dtype (mode int = recipe).
#
# Rationale: torch's fixed internal call can land a kernel generation behind what the
# library actually has (measured: int8 on Hopper, fp8 fast-accum on SM120), while
# sweeping the heuristic algo pool (at 1MB and 256MB workspace) and keeping the fastest
# per shape finds the native kernel. All dtypes run through the same harness so
# "torch vs direct" is measured per machine/torch/driver instead of hard-coded.
#
# All modes share one TN mapping — row-major C = A@B_kn expressed in cuBLASLt's
# column-major world as D(N,M) = B^T(N,K) x A^T(K,M): transa=T over b, transb=N over a
# — the layout every tensor-core path wants, IMMA and block-scaled FP4 included:
#     a: (M,K) row-major          b: (N,K) row-major == (K,N) col-major ld=K
#     c: (M,N) row-major == (N,M) col-major ld=N
# fp4 modes hold PACKED e2m1 pairs ((M,K//2) storage) but every layout dim/ld counts
# UNPACKED elements, as cuBLASLt expects; sa/sb are flat swizzled-128x4 scale blobs
# (rows padded to 128, K-blocks to 4). Scale VALUES never change GEMM throughput
# (fixed-latency hardware multiply), so all-1.0 scales measure clean.
# =========================================================================================

# mode ids shared between python and the extension
(_LT_BF16, _LT_FP16, _LT_FP32, _LT_TF32, _LT_FP8, _LT_INT8, _LT_NVFP4, _LT_MXFP4, _LT_FP64) = range(9)

_LT_SRC = r"""
#include <torch/extension.h>
#include <ATen/cuda/CUDAContext.h>
#include <cublasLt.h>
#include <array>
#include <map>

#define CK(x) TORCH_CHECK((x) == CUBLAS_STATUS_SUCCESS, "cublasLt fail line ", __LINE__)

static cublasLtHandle_t g_lt = nullptr;

struct AlgoWs { cublasLtMatmulAlgo_t algo; size_t ws; };
static std::map<std::array<int64_t,4>, AlgoWs> g_cache;

// One entry point for every dtype; mode picks the recipe. First call per (mode, shape)
// ramps clocks, then sweeps the heuristic algo pool across both workspaces and caches
// the winner; later calls replay it. Throws on any cublasLt error or when no algo
// exists (caller falls back to the torch operator for that shape).
void run_best(int64_t mode, torch::Tensor a, torch::Tensor b, torch::Tensor c,
              torch::Tensor sa, torch::Tensor sb,
              torch::Tensor ws_small, torch::Tensor ws_big) {
  int64_t M = a.size(0), K = a.size(1), N = b.size(0);
  const bool fp4 = (mode == 6 || mode == 7);
  if (fp4) K *= 2;  // packed e2m1 pairs: storage columns are K/2, layouts count K
  TORCH_CHECK(b.size(1) == a.size(1) && c.size(0) == M && c.size(1) == N, "bad gemm dims");
  TORCH_CHECK(!fp4 || K % 32 == 0, "fp4 K must be a multiple of 32");
  if (!g_lt) CK(cublasLtCreate(&g_lt));

  // scale_kind: 0 none, 1 fp32 tensorwise (fp8), 2 e4m3 vec16 (nvfp4), 3 e8m0 vec32 (mxfp4)
  cudaDataType_t abt, cdt;
  cublasComputeType_t comp;
  int scale_kind;
  float f1 = 1.0f, f0 = 0.0f;
  double d1 = 1.0, d0 = 0.0;
  int32_t i1 = 1, i0 = 0;
  const void *alpha, *beta;
  switch (mode) {
    case 0: abt = CUDA_R_16BF;    cdt = CUDA_R_16BF; comp = CUBLAS_COMPUTE_32F;
            scale_kind = 0; alpha = &f1; beta = &f0; break;
    case 1: abt = CUDA_R_16F;     cdt = CUDA_R_16F;  comp = CUBLAS_COMPUTE_32F;
            scale_kind = 0; alpha = &f1; beta = &f0; break;
    case 2: abt = CUDA_R_32F;     cdt = CUDA_R_32F;  comp = CUBLAS_COMPUTE_32F;
            scale_kind = 0; alpha = &f1; beta = &f0; break;
    case 3: abt = CUDA_R_32F;     cdt = CUDA_R_32F;  comp = CUBLAS_COMPUTE_32F_FAST_TF32;
            scale_kind = 0; alpha = &f1; beta = &f0; break;
    case 4: abt = CUDA_R_8F_E4M3; cdt = CUDA_R_16F;  comp = CUBLAS_COMPUTE_32F;
            scale_kind = 1; alpha = &f1; beta = &f0; break;
    case 5: abt = CUDA_R_8I;      cdt = CUDA_R_32I;  comp = CUBLAS_COMPUTE_32I;
            scale_kind = 0; alpha = &i1; beta = &i0; break;
    case 6: abt = CUDA_R_4F_E2M1; cdt = CUDA_R_16BF; comp = CUBLAS_COMPUTE_32F;
            scale_kind = 2; alpha = &f1; beta = &f0; break;
    case 7: abt = CUDA_R_4F_E2M1; cdt = CUDA_R_16BF; comp = CUBLAS_COMPUTE_32F;
            scale_kind = 3; alpha = &f1; beta = &f0; break;
    case 8: abt = CUDA_R_64F;    cdt = CUDA_R_64F;  comp = CUBLAS_COMPUTE_64F;
            scale_kind = 0; alpha = &d1; beta = &d0; break;
    default: TORCH_CHECK(false, "bad mode");
  }

  cublasLtMatmulDesc_t op;
  // scaleType must match the compute type (32I takes int32 alpha, 64F double alpha)
  CK(cublasLtMatmulDescCreate(&op, comp, comp == CUBLAS_COMPUTE_32I ? CUDA_R_32I
                              : comp == CUBLAS_COMPUTE_64F ? CUDA_R_64F
                              : CUDA_R_32F));
  cublasOperation_t tA = CUBLAS_OP_T, tB = CUBLAS_OP_N;
  CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_TRANSA, &tA, sizeof(tA)));
  CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_TRANSB, &tB, sizeof(tB)));

  if (scale_kind == 1) {  // fp8: fp16 accumulate = the spec-sheet mode, matches fast_accum
    const int8_t fast = 1;
    CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_FAST_ACCUM, &fast, sizeof(fast)));
  }
  if (scale_kind) {
    const void* pa = sa.data_ptr();
    const void* pb = sb.data_ptr();
    CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_A_SCALE_POINTER, &pa, sizeof(pa)));
    CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_B_SCALE_POINTER, &pb, sizeof(pb)));
#if defined(CUBLAS_VERSION) && CUBLAS_VERSION >= 12080
    cublasLtMatmulMatrixScale_t sm =
        scale_kind == 1 ? CUBLASLT_MATMUL_MATRIX_SCALE_SCALAR_32F
      : scale_kind == 2 ? CUBLASLT_MATMUL_MATRIX_SCALE_VEC16_UE4M3
      :                   CUBLASLT_MATMUL_MATRIX_SCALE_VEC32_UE8M0;
    CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_A_SCALE_MODE, &sm, sizeof(sm)));
    CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_B_SCALE_MODE, &sm, sizeof(sm)));
#else
    TORCH_CHECK(scale_kind == 1, "block-scaled fp4 needs CUDA >= 12.8 headers");
#endif
  }

  cublasLtMatrixLayout_t la, lb, lc;
  CK(cublasLtMatrixLayoutCreate(&la, abt, K, N, K));
  CK(cublasLtMatrixLayoutCreate(&lb, abt, K, M, K));
  CK(cublasLtMatrixLayoutCreate(&lc, cdt, N, M, N));

  auto stream = at::cuda::getCurrentCUDAStream().stream();
  auto key = std::array<int64_t,4>{mode, M, N, K};
  auto it = g_cache.find(key);

  if (it == g_cache.end()) {  // sweep: clock ramp, then every heuristic algo x both workspaces
    cudaEvent_t ev_s, ev_e;
    cudaEventCreate(&ev_s);
    cudaEventCreate(&ev_e);

    { // clock ramp: the first GEMMs after idle run at unboosted clocks (345MHz on an
      // idle H200 vs 1980MHz boost) and would bias the sweep toward whatever is timed
      // last. Hammer heuristic#0 until DVFS reaches boost (needs sustained load, so
      // bounded by accumulated time, not a fixed run count).
      cublasLtMatmulPreference_t p0;
      CK(cublasLtMatmulPreferenceCreate(&p0));
      size_t n0 = (size_t)ws_small.numel();
      CK(cublasLtMatmulPreferenceSetAttribute(p0, CUBLASLT_MATMUL_PREF_MAX_WORKSPACE_BYTES,
                                              &n0, sizeof(n0)));
      cublasLtMatmulHeuristicResult_t r0;
      int found0 = 0;
      CK(cublasLtMatmulAlgoGetHeuristic(g_lt, op, la, lb, lc, lc, p0, 1, &r0, &found0));
      if (found0 > 0) {
        float total_ms = 0.0f;
        int guard = 0;
        do {
          cudaEventRecord(ev_s, stream);
          for (int w = 0; w < 16; w++) {
            CK(cublasLtMatmul(g_lt, op, alpha, b.data_ptr(), la, a.data_ptr(), lb,
                              beta, c.data_ptr(), lc, c.data_ptr(), lc,
                              &r0.algo, ws_small.data_ptr<uint8_t>(), n0, stream));
          }
          cudaEventRecord(ev_e, stream);
          cudaEventSynchronize(ev_e);
          float burst_ms;
          cudaEventElapsedTime(&burst_ms, ev_s, ev_e);
          total_ms += burst_ms;
        } while (total_ms < 500.0f && ++guard < 40);
      }
      cublasLtMatmulPreferenceDestroy(p0);
    }

    cublasLtMatmulPreference_t pref;
    CK(cublasLtMatmulPreferenceCreate(&pref));
    float best_ms = 1e30f;
    AlgoWs best{};
    torch::Tensor wss[2] = {ws_small, ws_big};
    for (const auto& wst : wss) {
      size_t wn = (size_t)wst.numel();
      if (wn == 0) continue;
      CK(cublasLtMatmulPreferenceSetAttribute(pref, CUBLASLT_MATMUL_PREF_MAX_WORKSPACE_BYTES,
                                              &wn, sizeof(wn)));
      cublasLtMatmulHeuristicResult_t res[16];
      int found = 0;
      CK(cublasLtMatmulAlgoGetHeuristic(g_lt, op, la, lb, lc, lc, pref, 16, res, &found));
      for (int i = 0; i < found; i++) {
        auto run1 = [&]() {
          CK(cublasLtMatmul(g_lt, op, alpha, b.data_ptr(), la, a.data_ptr(), lb,
                            beta, c.data_ptr(), lc, c.data_ptr(), lc,
                            &res[i].algo, wst.data_ptr<uint8_t>(), wn, stream));
        };
        try {
          for (int w = 0; w < 3; w++) run1();
          cudaEventRecord(ev_s, stream);
          for (int r = 0; r < 5; r++) run1();
          cudaEventRecord(ev_e, stream);
          cudaEventSynchronize(ev_e);
          float ms;
          cudaEventElapsedTime(&ms, ev_s, ev_e);
          if (ms < best_ms) { best_ms = ms; best = {res[i].algo, wn}; }
          if (getenv("BENCH_LT_DEBUG"))
            fprintf(stderr, "[lt-sweep] mode=%ld %ldx%ldx%ld ws=%zuMB algo#%d %.3f ms\n",
                    (long)mode, (long)M, (long)N, (long)K, wn >> 20, i, ms / 5.0f);
        } catch (...) { /* algo unusable with this workspace — skip */ }
      }
    }
    cudaEventDestroy(ev_s);
    cudaEventDestroy(ev_e);
    cublasLtMatmulPreferenceDestroy(pref);
    TORCH_CHECK(best_ms < 1e29f, "no usable cublasLt algo for this mode/shape");
    it = g_cache.emplace(key, best).first;
  }

  const AlgoWs& pick = it->second;
  void* ws = pick.ws == (size_t)ws_small.numel() ? ws_small.data_ptr() : ws_big.data_ptr();
  CK(cublasLtMatmul(g_lt, op, alpha, b.data_ptr(), la, a.data_ptr(), lb,
                    beta, c.data_ptr(), lc, c.data_ptr(), lc,
                    &pick.algo, ws, pick.ws, stream));
  cublasLtMatrixLayoutDestroy(la);
  cublasLtMatrixLayoutDestroy(lb);
  cublasLtMatrixLayoutDestroy(lc);
  cublasLtMatmulDescDestroy(op);
}

// fma64: register-chained fp64 FMA — the fp64_cc instrument. Plain fma() cannot
// reach the fp64 tensor cores, and on datacenter dies every library DGEMM rides
// them, so no library GEMM can produce this number. Matches the spec-sheet "FP64"
// definition (an FMA rate): ~98% of it on H200, where a hand-written SIMT DGEMM
// only reached ~35%.
__global__ void fma64_kernel(double* __restrict__ out, double a, double b, int iters) {
  double x[8];
#pragma unroll
  for (int i = 0; i < 8; i++)
    x[i] = (threadIdx.x + blockIdx.x * 128.0) * 1e-9 + i * 0.125;
  for (int it = 0; it < iters; it++) {
#pragma unroll
    for (int i = 0; i < 8; i++) x[i] = fma(x[i], a, b);  // 8 chains hide FMA latency
  }
  double s = 0;
#pragma unroll
  for (int i = 0; i < 8; i++) s += x[i];
  out[blockIdx.x * blockDim.x + threadIdx.x] = s;
}

void fma64(torch::Tensor out, double a, double b, int64_t iters) {
  TORCH_CHECK(out.numel() % 256 == 0, "out numel must be a multiple of 256");
  fma64_kernel<<<(int)(out.numel() / 256), 256, 0,
                 at::cuda::getCurrentCUDAStream().stream()>>>(
      out.data_ptr<double>(), a, b, (int)iters);
}
"""

_lt_ext = []  # cached: [ext] once built, [None] after a failed try, [] while untried
_lt_ws = None  # shared 1MB + 256MB scratch, allocated once
_lt_gate_ok = {}  # mode -> bool: one-shot per-mode correctness gate


def _lt_build():
    """Build (once) and return the shared direct-cublasLt extension, or None."""
    if _lt_ext:
        return _lt_ext[0]
    try:
        if shutil.which("nvcc") is None or shutil.which("ninja") is None:
            raise RuntimeError("nvcc/ninja not found")
        from torch.utils.cpp_extension import load_inline

        ext = load_inline(
            name="bench_gemm_cublaslt",
            cpp_sources=["void run_best(int64_t mode, torch::Tensor a, torch::Tensor b,"
                         " torch::Tensor c, torch::Tensor sa, torch::Tensor sb,"
                         " torch::Tensor ws_small, torch::Tensor ws_big);\n"
                         "void fma64(torch::Tensor out, double a, double b, int64_t iters);"],
            cuda_sources=[_LT_SRC],
            functions=["run_best", "fma64"],
            extra_ldflags=["-lcublasLt"],
            verbose=False,
        )
        _lt_ext.append(ext)
        return ext
    except Exception:
        _lt_ext.clear()
        _lt_ext.append(None)
        return None


def _lt_scratch():
    global _lt_ws
    if _lt_ws is None:
        _lt_ws = (torch.empty(1 << 20, device=DEV, dtype=torch.uint8),
                  torch.empty(1 << 28, device=DEV, dtype=torch.uint8))
    return _lt_ws


def _lt_fn(mode, a, b, c, sa=None, sb=None):
    """Return a zero-arg callable running the swept cublasLt GEMM, or None if the
    extension is unavailable / this mode failed its correctness gate / this shape has
    no algo — caller falls back to the torch operator. sa/sb may be None for unscaled
    modes; an empty tensor is substituted (pybind rejects None, and the extension
    never dereferences scales when the mode has none)."""
    if _BACKENDS != "auto" or _NPU:
        return None
    ext = _lt_build()
    if ext is None or not _lt_gate(mode):
        return None
    nosf = torch.empty(0, device=DEV, dtype=torch.uint8)
    sa = nosf if sa is None else sa
    sb = nosf if sb is None else sb
    ws1, ws2 = _lt_scratch()
    try:
        ext.run_best(mode, a, b, c, sa, sb, ws1, ws2)  # algo sweep happens here, once per shape
    except Exception:
        return None
    return lambda: ext.run_best(mode, a, b, c, sa, sb, ws1, ws2)


# --- fp64_cc instrument: register-FMA chains on the fp64 CUDA-core units --------------------

_fma_gate = None  # None untried, then bool


def _fma_cands(M, N, K):
    """fma64 candidates sized to this shape's flop count, so the standard
    2*M*N*K/time formula stays valid for the row."""
    global _fma_gate
    if _NPU:
        return []
    if _fma_gate is None:
        try:
            ext = _lt_build()
            out = torch.zeros(256, device=DEV, dtype=torch.float64)
            ext.fma64(out, 1.0 + 1e-7, 1e-9, 64)
            _fma_gate = bool(torch.isfinite(out).all() and out.abs().max() > 0)
        except Exception as e:
            print(f"[fma64] unavailable ({type(e).__name__}: {str(e)[:100]})",
                  file=sys.stderr)
            _fma_gate = False
    if not _fma_gate:
        return []
    ext = _lt_build()
    out = torch.empty(devapi().get_device_properties(0).multi_processor_count * 2048,
                      device=DEV, dtype=torch.float64)
    iters = max(1, round(2.0 * M * N * K / (out.numel() * 16)))
    return [(lambda: ext.fma64(out, 1.0 + 1e-7, 1e-9, iters), "fma64 reg-chains")]


def _fp64_tc_hw():
    """fp64 tensor cores exist only on datacenter dies (GA100 sm80, GH100 sm90,
    GB10x sm10x); consumer dies run every fp64 op on the 1/64-rate CUDA cores."""
    if _NPU:
        return False
    major, minor = torch.cuda.get_device_capability(0)
    return (major, minor) == (8, 0) or major in (9, 10)


# --- fp4 helpers: operand/scale construction, swizzled size, decode LUT for the gates ------

def _sf_numel(rows, K, block):
    # swizzled 128x4 scale layout: rows padded to 128, K-blocks (K/block) padded to 4
    kb = (K // block + 3) // 4 * 4
    return 128 * ((rows + 127) // 128) * kb


_E2M1 = torch.tensor([0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0,
                      -0.0, -0.5, -1.0, -1.5, -2.0, -3.0, -4.0, -6.0])


def _fp4_dequant(t):
    """(R, K//2) packed e2m1 -> (R, K) float32 (gates only; scale values are 1.0 there)."""
    pk = t.view(torch.uint8)
    lut = _E2M1.to(pk.device)
    out = torch.empty(pk.shape[0], pk.shape[1] * 2, device=pk.device, dtype=torch.float32)
    out[:, 0::2] = lut[(pk & 0xF).long()]
    out[:, 1::2] = lut[(pk >> 4).long()]
    return out


def _fp4_operands(M, N, K, block, sf_byte):
    """Packed e2m1 a/b + all-1.0 swizzled scale blobs + bf16 output buffer.
    sf_byte: e4m3 0x38 (=1.0, nvfp4) or e8m0 0x7F (=2^0, mxfp4); padding included."""
    a = torch.randint(0, 256, (M, K // 2), device=DEV, dtype=torch.uint8).view(
        torch.float4_e2m1fn_x2)
    b = torch.randint(0, 256, (N, K // 2), device=DEV, dtype=torch.uint8).view(
        torch.float4_e2m1fn_x2)
    sa = torch.full((_sf_numel(M, K, block),), sf_byte, device=DEV, dtype=torch.uint8)
    sb = torch.full((_sf_numel(N, K, block),), sf_byte, device=DEV, dtype=torch.uint8)
    c = torch.empty(M, N, device=DEV, dtype=torch.bfloat16)
    return a, b, sa, sb, c


def _rel_err(got, ref):
    # compare in float64 — an fp32 cast here would cap accuracy at ~1e-7
    got, ref = got.double(), ref.double()
    return ((got - ref).abs().max() / ref.abs().max().clamp_min(1e-6)).item()


def _lt_gate(mode):
    """One-shot correctness gate per mode: run a small GEMM through the extension and
    check it against a torch reference. Unsupported combos (no kernel on this
    arch/GPU) fail here once and the mode stays torch-only."""
    if _BACKENDS != "auto":
        return False  # torch-only mode never builds the extension
    if mode in _lt_gate_ok:
        return _lt_gate_ok[mode]
    ok = False
    try:
        ext = _lt_build()
        if ext is not None:
            M, N, K = 256, 128, 256
            ws1, ws2 = _lt_scratch()
            nosf = torch.empty(0, device=DEV, dtype=torch.uint8)
            if mode == _LT_INT8:
                a = torch.randint(-128, 127, (M, K), device=DEV, dtype=torch.int8)
                b = torch.randint(-128, 127, (N, K), device=DEV, dtype=torch.int8)
                c = torch.zeros(M, N, device=DEV, dtype=torch.int32)
                ext.run_best(mode, a, b, c, nosf, nosf, ws1, ws2)
                ok = torch.equal(c, torch._int_mm(a, b.t()))  # int32 accumulate is exact
            else:
                a32 = torch.randn(M, K, device=DEV, dtype=torch.float32)
                b32 = torch.randn(N, K, device=DEV, dtype=torch.float32)
                if mode in (_LT_BF16, _LT_FP16, _LT_FP32, _LT_TF32, _LT_FP64):
                    dt = {_LT_BF16: torch.bfloat16, _LT_FP16: torch.float16,
                          _LT_FP32: torch.float32, _LT_TF32: torch.float32,
                          _LT_FP64: torch.float64}[mode]
                    a, b = a32.to(dt), b32.to(dt)
                    c = torch.zeros(M, N, device=DEV, dtype=dt)
                    ext.run_best(mode, a, b, c, nosf, nosf, ws1, ws2)
                    # plain fp32 differs from the reference only by reduction order;
                    # fp64 only by reduction order at a far tighter bound;
                    # tf32 shares the reduced-mantissa 0.02 tolerance with bf16/fp16
                    ok = _rel_err(c, a.float() @ b.float().t()) < (
                        1e-9 if mode == _LT_FP64 else
                        1e-3 if mode == _LT_FP32 else 0.02)
                elif mode == _LT_FP8:
                    a, b = a32.to(torch.float8_e4m3fn), b32.to(torch.float8_e4m3fn)
                    s = torch.ones(1, device=DEV, dtype=torch.float32)
                    c = torch.zeros(M, N, device=DEV, dtype=torch.float16)
                    ext.run_best(mode, a, b, c, s, s, ws1, ws2)
                    ok = _rel_err(c, a.float() @ b.float().t()) < 0.25  # 3-bit mantissa
                else:  # fp4: random packed bytes, all-1.0 scales, reference via decode LUT
                    block, sf = (16, 0x38) if mode == _LT_NVFP4 else (32, 0x7F)
                    a, b, sa, sb, c = _fp4_operands(M, N, K, block, sf)
                    ext.run_best(mode, a, b, c, sa, sb, ws1, ws2)
                    ok = _rel_err(c, _fp4_dequant(a) @ _fp4_dequant(b).t()) < 0.03
    except Exception:
        ok = False
    _lt_gate_ok[mode] = ok
    return ok


def _fp4_hw():
    """FP4 tensor cores exist only on Blackwell (sm100+) — fp4 cases gate on this."""
    return not _NPU and torch.cuda.get_device_capability(0)[0] >= 10


# --- bf16 / fp16 dense GEMM — separate tests: each dtype picks its own kernels ---------------
def _case_matmul(dt, mode, name):
    if _NPU:
        def prepare(M, N, K):
            a = torch.randn(M, K, device=DEV, dtype=torch.float32).to(dt)
            b = torch.randn(K, N, device=DEV, dtype=torch.float32).to(dt)
            return [(lambda: a @ b, "torch.matmul")]

        return "torch.matmul", prepare, None

    def prepare(M, N, K):
        a = torch.randn(M, K, device=DEV, dtype=torch.float32).to(dt)
        b = torch.randn(N, K, device=DEV, dtype=torch.float32).to(dt)  # (N,K): TN layout
        c = torch.empty(M, N, device=DEV, dtype=dt)
        cands = []
        fn = _lt_fn(mode, a, b, c)
        if fn:
            cands.append((fn, f"cublasLt {name}(swept)"))
        cands.append((lambda: a @ b.t(), "torch.matmul"))
        return cands

    return "matmul", prepare, None


def case_bf16():
    return _case_matmul(torch.bfloat16, _LT_BF16, "bf16")


def case_fp16():
    return _case_matmul(torch.float16, _LT_FP16, "fp16")


# --- fp64: tensor-core row (default, like every other dtype) + CUDA-core row ----------------
def case_fp64():
    op = "torch.matmul"
    if _NPU:
        return op, None, "The NPU has no fp64 tensor cores."
    if not _fp64_tc_hw():
        return op, None, ("fp64 tensor cores exist only on datacenter dies (GA100/GH100/"
                          "GB10x); this die runs fp64 on the CUDA cores — see fp64_cc.")
    return _case_matmul(torch.float64, _LT_FP64, "fp64")


def case_fp64_cc():
    op = "fma64 reg-chains"
    if _NPU:  # no fp64 tensor cores there: the plain matmul is the whole story
        return _case_matmul(torch.float64, _LT_FP64, "fp64")

    def prepare(M, N, K):
        cands = _fma_cands(M, N, K)
        if not _fp64_tc_hw():  # consumer die: library DGEMM already runs on CUDA cores
            a = torch.randn(M, K, device=DEV, dtype=torch.float64)
            b = torch.randn(N, K, device=DEV, dtype=torch.float64)  # (N,K): TN layout
            cands.append((lambda: a @ b.t(), "torch.matmul"))
        return cands

    return op, prepare, None


# --- fp32_cc: classic fp32 GEMM — CUDA cores only (the tensor-core fp32 mode is tf32)
def case_fp32_cc():
    return _case_matmul(torch.float32, _LT_FP32, "fp32_cc")


# --- tf32 GEMM (fp32 operands on tensor cores, 10-bit mantissa) — Ampere+ CUDA only ----------
def case_tf32():
    op = "torch.matmul(tf32)"
    if _NPU:
        return op, None, "TF32 is a CUDA-only math mode (Ampere+ tensor cores); the NPU has no equivalent."
    if torch.cuda.get_device_capability(0)[0] < 8:
        return op, None, "TF32 tensor cores need Ampere (sm80)+; this GPU has none."

    def prepare(M, N, K):
        a = torch.randn(M, K, device=DEV, dtype=torch.float32)
        b = torch.randn(N, K, device=DEV, dtype=torch.float32)  # (N,K): TN layout
        c = torch.empty(M, N, device=DEV, dtype=torch.float32)
        cands = []
        fn = _lt_fn(_LT_TF32, a, b, c)
        if fn:
            cands.append((fn, "cublasLt tf32(swept)"))

        def torch_tf32():
            # one GEMM under allow_tf32, restoring after — per call, so the
            # fp32_cc case (and anything else matmul-ing in this process) stays clean
            prev = torch.backends.cuda.matmul.allow_tf32
            torch.backends.cuda.matmul.allow_tf32 = True
            try:
                return a @ b.t()
            finally:
                torch.backends.cuda.matmul.allow_tf32 = prev

        cands.append((torch_tf32, op))
        return cands

    return op, prepare, None


# --- fp8 e4m3 GEMM (fp16 accumulate = spec-sheet mode) — CUDA only --------------------------
def case_fp8():
    op = "torch._scaled_mm(fast_acc)"
    if _NPU:
        return op, None, "torch._scaled_mm is CUDA-only; no FP8 GEMM recipe on NPU."

    def prepare(M, N, K):
        a = torch.randn(M, K, device=DEV, dtype=torch.float32).to(torch.float8_e4m3fn)
        b = torch.randn(N, K, device=DEV, dtype=torch.float32).to(torch.float8_e4m3fn)
        sa = torch.ones(M, 1, device=DEV, dtype=torch.float32)
        sb = torch.ones(1, N, device=DEV, dtype=torch.float32)
        s1 = torch.ones(1, device=DEV, dtype=torch.float32)  # tensorwise fp32 scales
        c = torch.empty(M, N, device=DEV, dtype=torch.float16)
        cands = []
        fn = _lt_fn(_LT_FP8, a, b, c, s1, s1)
        if fn:
            cands.append((fn, "cublasLt fp8(fast-acc,swept)"))
        cands.append((lambda: torch._scaled_mm(a, b.t(), sa, sb, out_dtype=torch.float16,
                                               use_fast_accum=True), op))
        return cands

    return op, prepare, None


# --- int8 GEMM (int8 tensor cores, int32 accumulate; figure is really TOPS) -----------------
def case_int8():
    if _NPU:
        # Verified 910C recipe: scale is ONE fp32 per OUTPUT COLUMN — shape (N,), not
        # (K,) and not (1,N): square-matrix probes can't distinguish, rectangular ones
        # reject everything but (N,).
        op = "torch_npu.npu_quant_matmul"

        def prepare(M, N, K):
            a = torch.randint(-128, 127, (M, K), device=DEV, dtype=torch.int8)
            b = torch.randint(-128, 127, (K, N), device=DEV, dtype=torch.int8)
            s = torch.ones(N, device=DEV, dtype=torch.float32) * 0.01
            return [(lambda: torch_npu.npu_quant_matmul(a, b, s, output_dtype=torch.bfloat16), op)]

        return op, prepare, None

    def prepare(M, N, K):
        a = torch.randint(-128, 127, (M, K), device=DEV, dtype=torch.int8)
        # b as (N,K) contiguous: the column-major B that both cuBLASLt IMMA and
        # torch._int_mm want — one storage serves both backends.
        b = torch.randint(-128, 127, (N, K), device=DEV, dtype=torch.int8)
        c = torch.empty(M, N, device=DEV, dtype=torch.int32)
        cands = []
        fn = _lt_fn(_LT_INT8, a, b, c)
        if fn:
            cands.append((fn, "cublasLt int8(TN,swept)"))
        cands.append((lambda: torch._int_mm(a, b.t()), "torch._int_mm"))
        return cands

    return "int_mm", prepare, None


# --- nvfp4 e2m1 GEMM (block-scaled FP4: e4m3 scales, 16-elem blocks) — Blackwell only -------
def case_nvfp4():
    op = "torch._scaled_mm(nvfp4)"
    if _NPU or not _fp4_hw():
        return op, None, "FP4 tensor cores exist only on Blackwell (sm100+); this device has none."

    def prepare(M, N, K):
        a, b, sa, sb, c = _fp4_operands(M, N, K, 16, 0x38)
        cands = []
        fn = _lt_fn(_LT_NVFP4, a, b, c, sa, sb)
        if fn:
            cands.append((fn, "cublasLt nvfp4(swept)"))
        cands.append((lambda: torch._scaled_mm(a, b.t(), sa.view(torch.float8_e4m3fn),
                                               sb.view(torch.float8_e4m3fn),
                                               out_dtype=torch.bfloat16), op))
        return cands

    return op, prepare, None


# --- mxfp4 e2m1 GEMM (e8m0 scales, 32-elem blocks) — RESERVED, see docstring ----------------
def case_mxfp4():
    op = "cublasLt mxfp4(swept)"
    if _NPU or not _fp4_hw():
        return op, None, ("MXFP4 needs FP4 tensor cores: none on Hopper; on SM120 provably no "
                          "mxfp4 operator exists — NVFP4 is the only FP4 path there. "
                          "Revisit on B200/B300.")
    if not _lt_gate(_LT_MXFP4):
        return op, None, ("No mxfp4 kernel answered the cublasLt heuristic probe (scale mode "
                          "VEC32_UE8M0) — mxfp4 needs B200/B300-class silicon.")

    def prepare(M, N, K):
        a, b, sa, sb, c = _fp4_operands(M, N, K, 32, 0x7F)
        cands = []
        fn = _lt_fn(_LT_MXFP4, a, b, c, sa, sb)
        if fn:
            cands.append((fn, op))
        try:  # torch's own recipe where this build allows it (B200/B300, torch >= 2.11)
            from torch.nn.functional import scaled_mm as f_scaled_mm, ScalingType, SwizzleType
            sae, sbe = sa.view(torch.float8_e8m0fnu), sb.view(torch.float8_e8m0fnu)
            cands.append((lambda: f_scaled_mm(a, b.t(), sae, ScalingType.BlockWise1x32,
                                              sbe, ScalingType.BlockWise1x32,
                                              swizzle_a=SwizzleType.SWIZZLE_32_4_4,
                                              swizzle_b=SwizzleType.SWIZZLE_32_4_4,
                                              output_dtype=torch.bfloat16),
                          "F.scaled_mm(mxfp4)"))
        except ImportError:
            pass
        return cands

    return op, prepare, None


# One self-contained benchmark per dtype/format.
CASES = {
    "fp64": case_fp64,
    "fp64_cc": case_fp64_cc,
    "fp32_cc": case_fp32_cc,
    "tf32": case_tf32,
    "bf16": case_bf16,
    "fp16": case_fp16,
    "fp8": case_fp8,
    "int8": case_int8,
    "nvfp4": case_nvfp4,
    "mxfp4": case_mxfp4,
}


def main():
    global _BACKENDS
    ap = argparse.ArgumentParser()
    ap.add_argument("--warmup", type=int, default=8)
    ap.add_argument("--iters", type=int, default=20)
    ap.add_argument("--dtype", default="all",
                    help=f"comma-separated tests to run: {', '.join(CASES)}, or 'all' (default)")
    ap.add_argument("--backends", default="auto", choices=["auto", "torch"],
                    help="auto: also time a swept direct cublasLt call and keep the best "
                         "(needs nvcc+ninja; degrades to torch-only without); "
                         "torch: torch operators only (quick mode)")
    args = ap.parse_args()
    _BACKENDS = args.backends

    if args.dtype.strip().lower() == "all":
        selected = list(CASES)
    else:
        selected = [d.strip().lower() for d in args.dtype.split(",") if d.strip()]
        unknown = [d for d in selected if d not in CASES]
        if unknown:
            ap.error(f"unknown dtype(s) {unknown}; choices: {', '.join(CASES)} or 'all'")

    api = devapi()
    free_b, total_b = api.mem_get_info(0)

    print("=" * 78)
    print("GEMM peak-TFLOPS benchmark")
    if _NPU:
        print(f"NPU    : {torch.npu.get_device_name(0)}  (torch_npu {torch_npu.__version__}, "
              f"{total_b / 2**30:.0f}GB HBM, {free_b / 2**30:.1f}GB free)")
        print(f"torch  : {torch.__version__}")
    else:
        prop = torch.cuda.get_device_properties(0)
        cap = (prop.major, prop.minor)
        print(f"GPU    : {torch.cuda.get_device_name(0)}  (SM {cap[0]}.{cap[1]}, "
              f"{prop.multi_processor_count} SMs, {prop.L2_cache_size // (1024**2)}MB L2, "
              f"{free_b / 2**30:.1f}GB free)")
        print(f"torch  : {torch.__version__}   cuda={torch.version.cuda}")
    print(f"tests  : {' '.join(selected)}   warmup={args.warmup}  iters={args.iters}   "
          f"backends={args.backends}")
    print("=" * 78)
    print(f"{'dtype':8}{'operator':28}{'best shape':>18}{'meas TF':>10}")
    print("-" * 78)

    for dtype in selected:
        op, prepare, note = CASES[dtype]()
        if prepare is None:  # reserved case: recipe known, kernels/ops not on this backend
            print(f"{dtype:<8}{op:<28}{'—':>18}{'RESERVED':>10}")
            print(textwrap.fill(note, width=78, initial_indent=" " * 14,
                                subsequent_indent=" " * 14))
            continue
        best_tf, best_shape, best_label = -1.0, None, None
        last_err = None
        for M, N, K in DTYPE_SHAPES.get(dtype, SHAPES):
            cands = None
            try:
                cands = prepare(M, N, K)
                for fn, label in cands:  # each backend guarded: one failing never poisons the other
                    try:
                        tf = time_shape(fn, M, N, K, args.warmup, args.iters)
                    except Exception as e:
                        last_err = e
                        continue
                    if tf > best_tf:
                        best_tf, best_shape, best_label = tf, (M, N, K), label
            except Exception as e:
                last_err = e
            finally:
                cands = None  # drop this shape's operands before the next (small-HBM devices)
                api.empty_cache()

        if best_shape is None:
            print(f"{dtype:<8}{op:<28}{'—':>18}{'FAILED':>10}")
            if last_err is not None:
                print(f"            ({type(last_err).__name__}: {str(last_err)[:80]})")
            continue
        print(f"{dtype:<8}{best_label:<28}{str(best_shape):>18}{best_tf:>10.1f}")

    print("-" * 78)
    print("measured = best kernel time across swept shapes (dense, no sparsity).")


if __name__ == "__main__":
    main()
