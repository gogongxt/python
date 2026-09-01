#!/usr/bin/env python3
"""
Matrix-multiply (GEMM) peak-TFLOPS benchmark for NVIDIA Blackwell GPUs (sm_120, e.g. RTX 6000D)
and Ascend 910C NPUs. Backend is auto-detected: if torch_npu is importable and reports an
available NPU the script runs on NPU, otherwise on CUDA.

Measures dense tensor-core GEMM throughput as INDEPENDENT tests — one per dtype/format, each
with its own data prep and its own shape sweep. On CUDA every dtype is measured through BOTH
available backends — the plain torch operator AND a direct swept cublasLtMatmul (one shared
torch extension, one entry point, a mode int per dtype) — and keeps the best, so the reported
number is the fastest kernel the hardware's library stack can reach, whoever picked it:

  * bf16          -> torch.matmul | cublasLt 16BF          (cuBLAS bf16 / CANN bf16 tensor cores)
  * fp16          -> torch.matmul | cublasLt 16F           (cuBLAS fp16 / CANN fp16 tensor cores)
  * fp8  e4m3     -> torch._scaled_mm(use_fast_accum=True) | cublasLt E4M3 fast-accum
                  (fp16 accumulate = the spec-sheet mode; H800: 1423 vs 1255 TF without).
                  Measured both ways: H800/torch2.13+cu129 the sweep only ties torch
                  (~1399 vs ~1389 TF); RTX 6000D/torch2.11+cu130 the sweep WINS ~647 vs
                  584 (+11%) — cuBLASLt does ship fast-accum fp8 kernels there, but only
                  for some shapes, and torch's single heuristic call misses them on the
                  shapes it matters. The algo+workspace sweep finds them per shape.
  * int8          -> torch._int_mm | cublasLt 8I/32I       (int8 IMMA tensor cores, int32
                  accumulate). torch._int_mm loses TWICE on Hopper: fed a row-major B it drops
                  to ~130 TOPS (7x, fallback path), and even with the documented column-major B
                  its fixed call lands on an Ampere-generation cutlass_80_tensorop_i16832gemm_s8
                  kernel (~930 TOPS) while the sweep finds the native sm90_xmma_gemm_i8i32 IMMA
                  kernel (1280-1500 TOPS on H800; kernel names captured via torch.profiler).
                  CUBLASLT_WORKSPACE_SIZE=256MB changes nothing — it is kernel selection, not
                  workspace. On SM120 the pathology vanishes and torch ties the sweep; measuring
                  both and keeping the max makes the script right on either. On NPU:
                  torch_npu.npu_quant_matmul (910C int8 tensor cores: int8 x int8, one fp32
                    scale per output column, dequant to bf16 output). Counted FLOPs use the
                    same 2*M*N*K formula, so for int8 the figure is technically integer TOPS
                    reported in the same unit as the float cases.
  * nvfp4 e2m1    -> torch._scaled_mm | cublasLt 4F_E2M1+VEC16_UE4M3 (cuBLASLt NVFP4
                  block-scaled FP4 tensor cores: packed float4_e2m1fn_x2 operands + e4m3 block
                  scales, 1 scale per 16 K-elems, K-blocks padded to x4 and rows to x128 — the
                  swizzled 128x4 layout, flat). Needs CUDA >= 12.8 on Blackwell. Measured RTX
                  6000D/torch2.11+cu130: torch already picks a good kernel (~1020-1050 TF at
                  8192^3) while a raw swept cublasLtMatmul with the same recipe lands ~2x
                  SLOWER — the dual measurement reports torch's number and says so.
  * mxfp4 e2m1    -> RESERVED (not measured) — on every GPU this script targets there is
                  provably no operator to call: Hopper has no FP4 tensor cores at all, and on
                  SM120 (GeForce/PRO Blackwell) torch gates its recipe (F.scaled_mm +
                  ScalingType.BlockWise1x32 + e8m0 scales, works on B200/B300 only) with
                  "MXFP4 scaling only supported in CUDA for B200/B300" while a raw cuBLASLt
                  probe with the full validated block-scaled attribute set (scale mode
                  VEC32_UE8M0 — the same recipe that opens 8 NVFP4 heuristic algos on this
                  GPU) returns NOT_SUPPORTED on cuBLASLt 13.1/sm120; flashinfer 0.6.15 refuses
                  mxfp4 on its cutlass/b12x backends and cuDNN has no sm120 fp4 engine. NVFP4
                  is the only FP4 tensor-core path on SM120; the cublasLt mode stays wired in
                  so a B200/B300 lights it up by itself (mirror of nvfp4, e8m0 scales /
                  32-elem blocks).

Backend policy in one line, as measured by this script on both target machines: the direct
swept cublasLt call wins int8 on Hopper by ~50% (torch._int_mm lands an Ampere-generation
kernel there) and fp8 on SM120 by ~11% (fast-accum kernels exist per shape but torch's single
heuristic call misses some); bf16/fp16 tie either way on both; int8 on SM120 and nvfp4 on
SM120 are cases where torch already picks the best kernel. Rather than hard-coding that (it
is torch/driver/machine specific and it HAS flipped between machines), each dtype times both
backends per shape and keeps the best — the operator column reports who won, and the choice
re-evaluates itself on every new GPU/torch/driver stack. The int8 heuristic pool was checked
against the FULL algo space on H800 (every AlgoGetIds id x tile x stage x splitK x
reduction-scheme, 1109 configs, 814 timed): nothing beats the heuristic's top-32 — the
remaining gap to the 1979-TOPS spec is clocks/contention, not kernels.

bf16 and fp16 are deliberately TWO SEPARATE benchmarks, not one shared "half-precision" case:
same operator, but each dtype exercises its own tensor-core path and may pick different kernels/shapes,
so each is built, swept and reported on its own. fp4 likewise comes in two formats — nvfp4 (e4m3
scales, 16-elem blocks) and mxfp4 (e8m0 scales, 32-elem blocks) — kept as separate cases. Use
--dtype to run just one.

Geometry: M=N=K is swept over several shapes and the BEST result is kept for each dtype, since
BF16/FP16 like a mid square (~4096^3) while FP8/INT8 like a "tall" shape on this class of card.

Memory safety on partially-occupied devices (e.g. an NPU whose HBM is ~90% held by a running
service): each shape is skipped unless it fits in MEM_BUDGET_FRAC of the device's *free* memory
per mem_get_info, and the allocator cache is emptied between shapes so nothing accumulates.

The direct cublasLt path needs nvcc + ninja (one tiny load_inline extension shared by every
dtype — no CUTLASS headers, no other deps; per-dtype one-shot correctness gates). Without a
compiler, or for any dtype whose gate fails, the script silently degrades to the torch-only
measurement. --backends torch skips the extension entirely for a quick torch-only run.

TFLOPS = 2*M*N*K / time  (dense, no sparsity).

Usage:
    CUDA_VISIBLE_DEVICES=0 python bench_mm_tflops.py
    ASCEND_RT_VISIBLE_DEVICES=0 python bench_mm_tflops.py              # Ascend NPU
    python bench_mm_tflops.py --dtype bf16                             # only the bf16 test
    python bench_mm_tflops.py --dtype fp16,int8 --iters 20             # fp16 + int8 only
    python bench_mm_tflops.py --backends torch                         # torch operators only
"""

import argparse
import textwrap

import torch

try:  # registers the NPU backend; its presence selects the NPU code path
    import torch_npu  # noqa: F401
    _NPU = torch.npu.is_available()
except ImportError:
    torch_npu = None
    _NPU = False

DEV = "npu" if _NPU else "cuda"

# Backend policy: "auto" times both the torch operator and the swept direct cublasLt call
# (needs nvcc+ninja) and keeps the best; "torch" times the torch operator only.
_BACKENDS = "auto"

# A shape only runs if its worst-case resident bytes fit in this fraction of free device memory.
# The estimate below double-counts on purpose (fp32 randn() intermediate + converted operand all
# treated as live at once), so the guard errs on the safe side.
MEM_BUDGET_FRAC = 0.5


def devapi():
    return torch.npu if _NPU else torch.cuda


def shape_bytes(M, N, K):
    # Worst case across dtypes: half-precision operands each need a fp32 intermediate + the
    # converted copy, plus the output.
    return (M * K + K * N) * 6 + M * N * 2


# Shapes swept per dtype. Large square + "tall" GEMMs; whichever saturates tensor cores wins.
# The two biggest entries came from a measured ladder: on Hopper int8/fp8 keep climbing with
# size up to ~7.5GB working sets (int8 1500 TOPS @ 32768x4096x32768 vs 1439 @ 16384x4096x16384;
# fp8 +3-6% too) — partially-occupied devices just skip them via the memory budget.
SHAPES = [
    (4096, 4096, 4096),
    (8192, 8192, 8192),
    (8192, 4096, 8192),
    (16384, 8192, 8192),
    (8192, 2048, 8192),
    (16384, 4096, 16384),
    (32768, 4096, 32768),
    (32768, 8192, 8192),
]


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
# Direct cuBLASLt backend — ONE extension shared by every dtype (mode int selects the recipe).
#
# The rationale is int8 (see docstring): torch's fixed internal call can land one kernel
# generation behind what the library actually has, while requesting the heuristic algo pool
# for the TN tensor-core layout, timing every algo (at 1MB and 256MB workspace) and keeping
# the fastest per shape finds the native kernel. The same harness is exposed for the float
# dtypes so the choice "torch vs direct" is measured per machine/torch/driver instead of
# hard-coded — historically torch ties or wins everywhere except int8-on-Hopper.
#
# All modes share one TN mapping (row-major C = A@B_kn expressed in cuBLASLt's column-major
# world as D(N,M) = B^T(N,K) x A^T(K,M): transa=T over b, transb=N over a — the layout every
# tensor-core path wants, IMMA and block-scaled FP4 included):
#     a: (M,K) row-major          b: (N,K) row-major == (K,N) col-major ld=K
#     c: (M,N) row-major == (N,M) col-major ld=N
# For the fp4 modes a/b hold PACKED e2m1 pairs ((M,K//2) storage) but every layout dim and ld
# is in UNPACKED element units, as cuBLASLt expects; sa/sb are the flat swizzled-128x4 scale
# blobs (rows padded to 128, K-blocks to 4): e4m3 bytes 0x38 (=1.0) for nvfp4, e8m0 bytes
# 0x7F (=2^0) for mxfp4, or a 1-element fp32 tensor for fp8 tensorwise. Scale VALUES never
# change GEMM throughput (fixed-latency hardware multiply), so all-1.0 scales measure clean.
# =========================================================================================

# mode ids shared between python and the extension
_LT_BF16, _LT_FP16, _LT_FP8, _LT_INT8, _LT_NVFP4, _LT_MXFP4 = range(6)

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
// ramps clocks then sweeps the heuristic algo pool across both workspaces and caches the
// winner; later calls replay it. Throws on any cublasLt error or when no algo exists
// (caller falls back to the torch operator for that shape).
void run_best(int64_t mode, torch::Tensor a, torch::Tensor b, torch::Tensor c,
              torch::Tensor sa, torch::Tensor sb,
              torch::Tensor ws_small, torch::Tensor ws_big) {
  int64_t M = a.size(0), K = a.size(1), N = b.size(0);
  const bool fp4 = (mode == 4 || mode == 5);
  if (fp4) K *= 2;  // packed e2m1 pairs: storage columns are K/2, layouts count unpacked K
  TORCH_CHECK(b.size(1) == a.size(1) && c.size(0) == M && c.size(1) == N, "bad gemm dims");
  TORCH_CHECK(!fp4 || K % 32 == 0, "fp4 K must be a multiple of 32");
  if (!g_lt) CK(cublasLtCreate(&g_lt));

  cudaDataType_t abt, cdt;
  cublasComputeType_t comp;
  int scale_kind;  // 0 none, 1 fp32 tensorwise (fp8), 2 e4m3 vec16 (nvfp4), 3 e8m0 vec32 (mxfp4)
  float f1 = 1.0f, f0 = 0.0f;
  int32_t i1 = 1, i0 = 0;
  const void *alpha, *beta;
  switch (mode) {
    case 0: abt = CUDA_R_16BF;    cdt = CUDA_R_16BF; comp = CUBLAS_COMPUTE_32F;
            scale_kind = 0; alpha = &f1; beta = &f0; break;
    case 1: abt = CUDA_R_16F;     cdt = CUDA_R_16F;  comp = CUBLAS_COMPUTE_32F;
            scale_kind = 0; alpha = &f1; beta = &f0; break;
    case 2: abt = CUDA_R_8F_E4M3; cdt = CUDA_R_16F;  comp = CUBLAS_COMPUTE_32F;
            scale_kind = 1; alpha = &f1; beta = &f0; break;
    case 3: abt = CUDA_R_8I;      cdt = CUDA_R_32I;  comp = CUBLAS_COMPUTE_32I;
            scale_kind = 0; alpha = &i1; beta = &i0; break;
    case 4: abt = CUDA_R_4F_E2M1; cdt = CUDA_R_16BF; comp = CUBLAS_COMPUTE_32F;
            scale_kind = 2; alpha = &f1; beta = &f0; break;
    case 5: abt = CUDA_R_4F_E2M1; cdt = CUDA_R_16BF; comp = CUBLAS_COMPUTE_32F;
            scale_kind = 3; alpha = &f1; beta = &f0; break;
    default: TORCH_CHECK(false, "bad mode");
  }

  cublasLtMatmulDesc_t op;
  CK(cublasLtMatmulDescCreate(&op, comp, comp == CUBLAS_COMPUTE_32I ? CUDA_R_32I : CUDA_R_32F));
  cublasOperation_t tA = CUBLAS_OP_T, tB = CUBLAS_OP_N;
  CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_TRANSA, &tA, sizeof(tA)));
  CK(cublasLtMatmulDescSetAttribute(op, CUBLASLT_MATMUL_DESC_TRANSB, &tB, sizeof(tB)));

  if (scale_kind == 1) {  // fp8: fp16 accumulate = the spec-sheet mode, matches torch fast_accum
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
    // Clock ramp: the first GEMMs after idle run at unboosted clocks (345MHz on
    // an idle H200 vs 1980MHz boost) and would skew the sweep toward whatever
    // pool happens to be timed last. Hammer heuristic#0 until clocks are up.
    {
      cublasLtMatmulPreference_t p0;
      CK(cublasLtMatmulPreferenceCreate(&p0));
      size_t n0 = (size_t)ws_small.numel();
      CK(cublasLtMatmulPreferenceSetAttribute(p0, CUBLASLT_MATMUL_PREF_MAX_WORKSPACE_BYTES,
                                              &n0, sizeof(n0)));
      cublasLtMatmulHeuristicResult_t r0;
      int f0r = 0;
      CK(cublasLtMatmulAlgoGetHeuristic(g_lt, op, la, lb, lc, lc, p0, 1, &r0, &f0r));
      if (f0r > 0) {
        // Time-bounded: a fixed run count is NOT enough — DVFS needs hundreds
        // of ms of sustained load to reach boost, and an under-ramped sweep
        // biases toward whichever pool is timed last.
        cudaEvent_t ws_ev, we_ev;
        cudaEventCreate(&ws_ev);
        cudaEventCreate(&we_ev);
        float total_ms = 0.0f;
        int guard = 0;
        do {
          cudaEventRecord(ws_ev, stream);
          for (int w = 0; w < 16; w++) {
            CK(cublasLtMatmul(g_lt, op, alpha, b.data_ptr(), la, a.data_ptr(), lb,
                              beta, c.data_ptr(), lc, c.data_ptr(), lc,
                              &r0.algo, ws_small.data_ptr<uint8_t>(), n0, stream));
          }
          cudaEventRecord(we_ev, stream);
          cudaEventSynchronize(we_ev);
          float burst_ms;
          cudaEventElapsedTime(&burst_ms, ws_ev, we_ev);
          total_ms += burst_ms;
          guard++;
        } while (total_ms < 500.0f && guard < 40);
        cudaEventDestroy(ws_ev);
        cudaEventDestroy(we_ev);
      }
      cublasLtMatmulPreferenceDestroy(p0);
    }
    cublasLtMatmulPreference_t pref;
    CK(cublasLtMatmulPreferenceCreate(&pref));
    struct Buf { torch::Tensor t; size_t n; };
    Buf bufs[2] = {{ws_small, (size_t)ws_small.numel()}, {ws_big, (size_t)ws_big.numel()}};
    float best_ms = 1e30f;
    AlgoWs best{};
    for (const auto& buf : bufs) {
      if (buf.n == 0) continue;
      CK(cublasLtMatmulPreferenceSetAttribute(pref, CUBLASLT_MATMUL_PREF_MAX_WORKSPACE_BYTES,
                                              &buf.n, sizeof(buf.n)));
      cublasLtMatmulHeuristicResult_t res[32];
      int found = 0;
      CK(cublasLtMatmulAlgoGetHeuristic(g_lt, op, la, lb, lc, lc, pref, 32, res, &found));
      for (int i = 0; i < found; i++) {
        auto run1 = [&]() {
          CK(cublasLtMatmul(g_lt, op, alpha, b.data_ptr(), la, a.data_ptr(), lb,
                            beta, c.data_ptr(), lc, c.data_ptr(), lc,
                            &res[i].algo, buf.t.data_ptr<uint8_t>(), buf.n, stream));
        };
        try {
          for (int w = 0; w < 3; w++) run1();
          cudaEvent_t s, e;
          cudaEventCreate(&s);
          cudaEventCreate(&e);
          cudaEventRecord(s, stream);
          for (int r = 0; r < 5; r++) run1();
          cudaEventRecord(e, stream);
          cudaEventSynchronize(e);
          float ms;
          cudaEventElapsedTime(&ms, s, e);
          cudaEventDestroy(s);
          cudaEventDestroy(e);
          if (ms < best_ms) { best_ms = ms; best = {res[i].algo, buf.n}; }
          if (getenv("BENCH_LT_DEBUG"))
            fprintf(stderr, "[lt-sweep] mode=%ld M=%ld N=%ld K=%ld ws=%zuMB algo#%d %.3f ms\n",
                    (long)mode, (long)M, (long)N, (long)K, buf.n >> 20, i, ms / 5.0f);
        } catch (...) { /* algo unusable with this workspace — skip */ }
      }
    }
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
"""

_lt_ext = []  # cached: [ext] once built, [None] after a failed try, [] while untried
_lt_ws = None  # shared 1MB + 256MB scratch, allocated once
_lt_nosf = None  # empty stand-in tensor for modes without scales (pybind rejects None)
_lt_gate_ok = {}  # mode -> bool: one-shot per-mode correctness gate


def _lt_build():
    """Build (once) and return the shared direct-cublasLt extension, or None."""
    if _lt_ext:
        return _lt_ext[0]
    try:
        import shutil

        if shutil.which("nvcc") is None or shutil.which("ninja") is None:
            raise RuntimeError("nvcc/ninja not found")
        from torch.utils.cpp_extension import load_inline

        ext = load_inline(
            name="bench_gemm_cublaslt",
            cpp_sources=["void run_best(int64_t mode, torch::Tensor a, torch::Tensor b,"
                         " torch::Tensor c, torch::Tensor sa, torch::Tensor sb,"
                         " torch::Tensor ws_small, torch::Tensor ws_big);"],
            cuda_sources=[_LT_SRC],
            functions=["run_best"],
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
    no algo — caller falls back to the torch operator. sa/sb may be None for the
    unscaled modes; pybind won't bind None to torch::Tensor, so an empty tensor is
    substituted (the extension never dereferences them when the mode has no scales)."""
    if _BACKENDS != "auto" or _NPU:
        return None
    ext = _lt_build()
    if ext is None or not _lt_gate(mode):
        return None
    global _lt_nosf
    if _lt_nosf is None:
        _lt_nosf = torch.empty(0, device=DEV, dtype=torch.uint8)
    sa = _lt_nosf if sa is None else sa
    sb = _lt_nosf if sb is None else sb
    ws1, ws2 = _lt_scratch()
    try:
        ext.run_best(mode, a, b, c, sa, sb, ws1, ws2)  # algo sweep happens here, once per shape
    except Exception:
        return None
    return lambda: ext.run_best(mode, a, b, c, sa, sb, ws1, ws2)


# --- fp4 helpers: swizzled scale-factor size + an e2m1 decode LUT for the gates -------------

def _sf_numel(rows, K, block):
    # swizzled 128x4 scale layout: rows padded to 128, K-blocks (K/block) padded to 4
    kb = (K // block + 3) // 4 * 4
    return 128 * ((rows + 127) // 128) * kb


_E2M1 = torch.tensor([0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0,
                      -0.0, -0.5, -1.0, -1.5, -2.0, -3.0, -4.0, -6.0])


def _fp4_dequant(pk):
    """(R, K//2) packed e2m1 bytes -> (R, K) float32 (scale values are all 1.0 in the gates)."""
    lut = _E2M1.to(pk.device)
    out = torch.empty(pk.shape[0], pk.shape[1] * 2, device=pk.device, dtype=torch.float32)
    out[:, 0::2] = lut[(pk & 0xF).long()]
    out[:, 1::2] = lut[(pk >> 4).long()]
    return out


def _rel_err(got, ref):
    return ((got.float() - ref).abs().max() / ref.abs().max().clamp_min(1e-6)).item()


def _lt_gate(mode):
    """One-shot correctness gate per mode: run a small GEMM through the extension and
    check it against a reference computed with torch. Unsupported combos (no kernel on
    this arch/GPU) fail here once and the mode stays torch-only."""
    if mode in _lt_gate_ok:
        return _lt_gate_ok[mode]
    if _BACKENDS != "auto":
        return False  # torch-only mode never builds the extension
    ok = False
    try:
        ext = _lt_build()
        if ext is not None:
            M, N, K = 256, 128, 256
            ws1, ws2 = _lt_scratch()
            if mode == _LT_INT8:
                a = torch.randint(-128, 127, (M, K), device=DEV, dtype=torch.int8)
                b = torch.randint(-128, 127, (N, K), device=DEV, dtype=torch.int8)
                c = torch.zeros(M, N, device=DEV, dtype=torch.int32)
                ext.run_best(mode, a, b, c, ws1[:0], ws1[:0], ws1, ws2)
                ok = torch.equal(c, torch._int_mm(a, b.t()))  # int32 accumulate is exact
            else:
                a32 = torch.randn(M, K, device=DEV, dtype=torch.float32)
                b32 = torch.randn(N, K, device=DEV, dtype=torch.float32)
                ref = a32 @ b32.t()
                if mode in (_LT_BF16, _LT_FP16):
                    dt = torch.bfloat16 if mode == _LT_BF16 else torch.float16
                    a, b = a32.to(dt), b32.to(dt)
                    c = torch.zeros(M, N, device=DEV, dtype=dt)
                    ext.run_best(mode, a, b, c, ws1[:0], ws1[:0], ws1, ws2)
                    ok = _rel_err(c, a.float() @ b.float().t()) < 0.02
                elif mode == _LT_FP8:
                    a, b = a32.to(torch.float8_e4m3fn), b32.to(torch.float8_e4m3fn)
                    s = torch.ones(1, device=DEV, dtype=torch.float32)
                    c = torch.zeros(M, N, device=DEV, dtype=torch.float16)
                    ext.run_best(mode, a, b, c, s, s, ws1, ws2)
                    ok = _rel_err(c, a.float() @ b.float().t()) < 0.25  # e4m3 mantissa is 3 bits
                else:  # fp4: packed random bytes, all-1.0 scales, reference via the decode LUT
                    pk = K // 2
                    a = torch.randint(0, 256, (M, pk), device=DEV, dtype=torch.uint8)
                    b = torch.randint(0, 256, (N, pk), device=DEV, dtype=torch.uint8)
                    sf_byte, block = (0x38, 16) if mode == _LT_NVFP4 else (0x7F, 32)
                    sa = torch.full((_sf_numel(M, K, block),), sf_byte, device=DEV, dtype=torch.uint8)
                    sb = torch.full((_sf_numel(N, K, block),), sf_byte, device=DEV, dtype=torch.uint8)
                    c = torch.zeros(M, N, device=DEV, dtype=torch.bfloat16)
                    ext.run_best(mode, a, b, c, sa, sb, ws1, ws2)
                    ok = _rel_err(c, _fp4_dequant(a) @ _fp4_dequant(b).t()) < 0.03
    except Exception:
        ok = False
    _lt_gate_ok[mode] = ok
    return ok


def _fp4_hw():
    """FP4 tensor cores exist only on Blackwell (sm100+) — nvfp4/mxfp4 cases gate on this."""
    if _NPU:
        return False
    return torch.cuda.get_device_capability(0)[0] >= 10


# --- Independent test 1: bf16 dense GEMM (tensor cores) -----------------------------------
def case_bf16():
    if _NPU:
        op = "torch.matmul"

        def prepare(M, N, K):
            a = torch.randn(M, K, device=DEV, dtype=torch.float32).to(torch.bfloat16)
            b = torch.randn(K, N, device=DEV, dtype=torch.float32).to(torch.bfloat16)
            return [(lambda: a @ b, op)]

        return op, prepare, None

    def prepare(M, N, K):
        a = torch.randn(M, K, device=DEV, dtype=torch.float32).to(torch.bfloat16)
        b = torch.randn(N, K, device=DEV, dtype=torch.float32).to(torch.bfloat16)
        cands = []
        c = torch.empty(M, N, device=DEV, dtype=torch.bfloat16)
        fn = _lt_fn(_LT_BF16, a, b, c, None, None)
        if fn:
            cands.append((fn, "cublasLt bf16(swept)"))
        cands.append((lambda: a @ b.t(), "torch.matmul"))
        return cands

    return "matmul", prepare, None


# --- Independent test 2: fp16 dense GEMM (tensor cores) -----------------------------------
def case_fp16():
    if _NPU:
        op = "torch.matmul"

        def prepare(M, N, K):
            a = torch.randn(M, K, device=DEV, dtype=torch.float32).to(torch.float16)
            b = torch.randn(K, N, device=DEV, dtype=torch.float32).to(torch.float16)
            return [(lambda: a @ b, op)]

        return op, prepare, None

    def prepare(M, N, K):
        a = torch.randn(M, K, device=DEV, dtype=torch.float32).to(torch.float16)
        b = torch.randn(N, K, device=DEV, dtype=torch.float32).to(torch.float16)
        cands = []
        c = torch.empty(M, N, device=DEV, dtype=torch.float16)
        fn = _lt_fn(_LT_FP16, a, b, c, None, None)
        if fn:
            cands.append((fn, "cublasLt fp16(swept)"))
        cands.append((lambda: a @ b.t(), "torch.matmul"))
        return cands

    return "matmul", prepare, None


# --- fp8 e4m3 dense GEMM (cuBLASLt 2nd-gen FP8 path, fp16 accumulate) — CUDA only ----------
def case_fp8():
    op = "torch._scaled_mm(fast_acc)"
    if _NPU:
        return op, None, "cuBLASLt FP8 path: torch._scaled_mm is CUDA-only; no FP8 GEMM recipe probed on NPU."

    def prepare(M, N, K):
        a = torch.randn(M, K, device=DEV, dtype=torch.float32).to(torch.float8_e4m3fn)
        b = torch.randn(N, K, device=DEV, dtype=torch.float32).to(torch.float8_e4m3fn)
        # b.t() is the (K,N) column-major view (stride(0)==1) the TN path wants
        sa = torch.ones(M, 1, device=DEV, dtype=torch.float32)
        sb = torch.ones(1, N, device=DEV, dtype=torch.float32)
        cands = []
        s1 = torch.ones(1, device=DEV, dtype=torch.float32)  # tensorwise fp32 scales
        c = torch.empty(M, N, device=DEV, dtype=torch.float16)
        fn = _lt_fn(_LT_FP8, a, b, c, s1, s1)
        if fn:
            cands.append((fn, "cublasLt fp8(fast-acc,swept)"))
        # use_fast_accum = fp16 accumulation: the mode the spec-sheet FP8 peak refers to
        cands.append((lambda: torch._scaled_mm(a, b.t(), sa, sb, out_dtype=torch.float16,
                                               use_fast_accum=True), op))
        return cands

    return op, prepare, None


# --- int8 dense GEMM (int8 tensor cores, int32 accumulate) --------------------------------
def case_int8():
    if _NPU:
        # Verified 910C recipe: a (M,K) int8 @ b (K,N) int8 on int8 tensor cores, ONE fp32 scale
        # per OUTPUT COLUMN — scale shape is (N,), not (K,) and not (1,N): square-matrix probes
        # can't distinguish those, rectangular ones reject everything but (N,). The dequant
        # output comes via output_dtype=torch.bfloat16 (matches a float reference to bf16
        # rounding, ~0.3% max rel err).
        op = "torch_npu.npu_quant_matmul"

        def prepare(M, N, K):
            a = torch.randint(-128, 127, (M, K), device=DEV, dtype=torch.int8)
            b = torch.randint(-128, 127, (K, N), device=DEV, dtype=torch.int8)
            s = torch.ones(N, device=DEV, dtype=torch.float32) * 0.01
            return [(lambda: torch_npu.npu_quant_matmul(a, b, s, output_dtype=torch.bfloat16), op)]

        return op, prepare, None

    def prepare(M, N, K):
        a = torch.randint(-128, 127, (M, K), device=DEV, dtype=torch.int8)
        # b as (N,K) contiguous: the (K,N) col-major ld=K layout cuBLASLt IMMA wants and the
        # column-major B torch._int_mm documents — one storage serves both backends.
        b = torch.randint(-128, 127, (N, K), device=DEV, dtype=torch.int8)
        cands = []
        c = torch.empty(M, N, device=DEV, dtype=torch.int32)
        fn = _lt_fn(_LT_INT8, a, b, c, None, None)
        if fn:
            cands.append((fn, "cublasLt int8(TN,swept)"))
        cands.append((lambda: torch._int_mm(a, b.t()), "torch._int_mm"))
        return cands

    return "int_mm", prepare, None


# --- nvfp4 e2m1 GEMM (cuBLASLt block-scaled FP4, e4m3 scales, 16-elem blocks) — CUDA only --
def case_nvfp4():
    op = "torch._scaled_mm(nvfp4)"
    if _NPU or not _fp4_hw():
        return op, None, ("FP4 tensor cores live on Blackwell (sm100/sm120) only; this device has "
                          "none — torch._scaled_mm and cuBLASLt both refuse the operands. "
                          "Nothing to measure here.")

    # NVFP4 recipe cuBLASLt expects (both backends share it): a/b packed float4_e2m1fn_x2
    # (2 fp4 per byte, so the packed K is K//2), scales e4m3 with 1 scale per 16 *unpacked*
    # K-elements, K-blocks padded to a multiple of 4 and rows padded to 128 (the swizzled
    # 128x4 layout, passed as a flat contiguous tensor). K must be divisible by 32.

    def prepare(M, N, K):
        pk = K // 2  # packed columns: 2 fp4 per byte
        a = torch.randint(0, 256, (M, pk), device=DEV, dtype=torch.uint8).view(
            torch.float4_e2m1fn_x2)
        b = torch.randint(0, 256, (N, pk), device=DEV, dtype=torch.uint8).view(
            torch.float4_e2m1fn_x2)
        sa = torch.full((_sf_numel(M, K, 16),), 0x38, device=DEV,
                        dtype=torch.uint8)  # e4m3 1.0 everywhere incl. padding
        sb = torch.full((_sf_numel(N, K, 16),), 0x38, device=DEV, dtype=torch.uint8)
        cands = []
        c = torch.empty(M, N, device=DEV, dtype=torch.bfloat16)
        fn = _lt_fn(_LT_NVFP4, a, b, c, sa, sb)
        if fn:
            cands.append((fn, "cublasLt nvfp4(swept)"))
        cands.append((lambda: torch._scaled_mm(a, b.t(), sa.view(torch.float8_e4m3fn),
                                               sb.view(torch.float8_e4m3fn),
                                               out_dtype=torch.bfloat16), op))
        return cands

    return op, prepare, None


# --- mxfp4 e2m1 GEMM (e8m0 scales, 32-elem blocks) — RESERVED, see docstring ---------------
def case_mxfp4():
    # Not wired up on the GPUs this script targets: Hopper has no FP4 tensor cores, and on
    # SM120 there is provably no mxfp4 operator (torch gates its recipe to B200/B300; a raw
    # cuBLASLt heuristic with the full validated block-scaled attribute set returns
    # NOT_SUPPORTED for VEC32_UE8M0 while the identical probe opens 8 NVFP4 algos). The
    # extension keeps the mode anyway: on a B200/B300 the gate probe below lights it up with
    # zero code changes (mirror of nvfp4: e8m0 scale bytes 0x7F, 32-elem blocks).
    op = "cublasLt mxfp4(swept)"
    if _NPU or not _fp4_hw():
        note = ("MXFP4 needs FP4 tensor cores: none on Hopper; on SM120 (GeForce/PRO Blackwell) "
                "provably no mxfp4 operator exists (probed exhaustively: torch gates its recipe "
                "to B200/B300, raw cuBLASLt returns NOT_SUPPORTED for VEC32_UE8M0, flashinfer "
                "and cuDNN refuse too) — NVFP4 is the only FP4 path there. Revisit on B200/B300.")
        return op, None, note

    if not _lt_gate(_LT_MXFP4):
        note = ("This GPU has FP4 tensor cores but no mxfp4 kernel answered the cublasLt "
                "heuristic probe (scale mode VEC32_UE8M0) — SM120 (GeForce/PRO Blackwell) "
                "behaves exactly this way; mxfp4 needs B200/B300-class silicon.")
        return op, None, note

    def prepare(M, N, K):
        pk = K // 2
        a = torch.randint(0, 256, (M, pk), device=DEV, dtype=torch.uint8).view(
            torch.float4_e2m1fn_x2)
        b = torch.randint(0, 256, (N, pk), device=DEV, dtype=torch.uint8).view(
            torch.float4_e2m1fn_x2)
        sa = torch.full((_sf_numel(M, K, 32),), 0x7F, device=DEV,
                        dtype=torch.uint8)  # e8m0 2^0 = 1.0 everywhere incl. padding
        sb = torch.full((_sf_numel(N, K, 32),), 0x7F, device=DEV, dtype=torch.uint8)
        cands = []
        c = torch.empty(M, N, device=DEV, dtype=torch.bfloat16)
        fn = _lt_fn(_LT_MXFP4, a, b, c, sa, sb)
        if fn:
            cands.append((fn, op))
        # torch's own recipe when this torch build allows it here (B200/B300; torch >= 2.11)
        try:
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


# One self-contained benchmark per dtype/format; bf16/fp16 and nvfp4/mxfp4 are each
# intentionally separate entries.
CASES = {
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
                    help="auto: time both the torch operator and the swept direct cublasLt call "
                         "and keep the best (needs nvcc+ninja; degrades to torch-only without); "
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
    budget = free_b * MEM_BUDGET_FRAC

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
          f"backends={args.backends}   shape budget: {budget / 2**30:.1f}GB")
    print("=" * 78)
    print(f"{'dtype':7}{'operator':28}{'best shape':>18}{'meas TF':>10}")
    print("-" * 78)

    for dtype in selected:
        op, prepare, note = CASES[dtype]()
        if prepare is None:  # reserved case: recipe known, kernels/ops not on this backend
            print(f"{dtype:<7}{op:<28}{'—':>18}{'RESERVED':>10}")
            print(textwrap.fill(note, width=78, initial_indent=" " * 14,
                                subsequent_indent=" " * 14))
            continue
        best_tf, best_shape, best_label = -1.0, None, None
        last_err = None
        skipped = []
        for M, N, K in SHAPES:
            need = shape_bytes(M, N, K)
            if need > budget:
                skipped.append(f"{M}x{N}x{K} (~{need / 2**30:.1f}GB > {budget / 2**30:.1f}GB)")
                continue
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
            print(f"{dtype:<7}{op:<28}{'—':>18}{'FAILED':>10}")
            if last_err is not None:
                print(f"            ({type(last_err).__name__}: {str(last_err)[:80]})")
            continue
        print(f"{dtype:<7}{best_label:<28}{str(best_shape):>18}{best_tf:>10.1f}")
        if skipped:
            print(f"            (skipped {', '.join(skipped)})")

    print("-" * 78)
    print("measured = best kernel time across swept shapes (dense, no sparsity).")


if __name__ == "__main__":
    main()
