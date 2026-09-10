# 模型信息报告

- **模型路径**: `/nfs/ofs-luban-data/model/deepseek-ai/DeepSeek-V4.1-Flash`

# 模型配置

<details><summary>原始 config.json</summary>

`/nfs/ofs-luban-data/model/deepseek-ai/DeepSeek-V4.1-Flash/config.json`

```json

{
  "architectures": [
    "DeepseekV41ForCausalLM"
  ],
  "model_type": "deepseek_v41",
  "dtype": "bfloat16",
  "transformers_version": "5.6.0",
  "bos_token_id": 0,
  "eos_token_id": 1,
  "pad_token_id": 2,
  "image_token_id": 129264,
  "quantization_config": {
    "quant_method": "fp8",
    "activation_scheme": "dynamic",
    "weight_block_size": [
      32,
      32
    ],
    "scale_fmt": "ue8m0",
    "expert_dtype": "fp4"
  },
  "text_config": {
    "model_type": "deepseek_v41_text",
    "vocab_size": 129280,
    "hidden_size": 5120,
    "moe_intermediate_size": 2304,
    "num_hidden_layers": 40,
    "num_attention_heads": 64,
    "num_key_value_heads": 1,
    "head_dim": 512,
    "qk_rope_head_dim": 64,
    "q_lora_rank": 1280,
    "o_lora_rank": 1024,
    "o_groups": 8,
    "hidden_act": "silu",
    "swiglu_limit": 10.0,
    "rms_norm_eps": 1e-20,
    "attention_bias": false,
    "attention_dropout": 0.0,
    "initializer_range": 0.02,
    "use_cache": true,
    "tie_word_embeddings": false,
    "max_position_embeddings": 1048576,
    "rope_theta": 10000,
    "rope_scaling": {
      "rope_type": "yarn",
      "factor": 16,
      "beta_fast": 32,
      "beta_slow": 1,
      "original_max_position_embeddings": 65536
    },
    "n_routed_experts": 384,
    "n_shared_experts": 1,
    "num_experts_per_tok": 6,
    "scoring_func": "sqrtsoftplus",
    "topk_method": "noaux_tc",
    "norm_topk_prob": true,
    "routed_scaling_factor": 1.5,
    "sliding_window": 128,
    "compress_ratios": [
      0,
      0,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      2,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      0,
      0,
      0
    ],
    "compress_rope_theta": 160000,
    "kv_source_layer_ids": [
      2,
      8,
      14,
      20
    ],
    "index_source_layer_ids": [
      2,
      8,
      14,
      20,
      24,
      28,
      32,
      36
    ],
    "index_n_heads": 32,
    "index_head_dim": 128,
    "index_topk": 512,
    "candidate_source_layer_id": 20,
    "candidate_topk_blocks": 2048,
    "candidate_block_size": 8,
    "hc_mult": 4,
    "hc_sinkhorn_iters": 20,
    "hc_eps": 1e-06,
    "engram_layer_ids": [
      1,
      14
    ],
    "engram_num_embeddings": [
      384006168,
      384016682
    ],
    "engram_max_ngram_size": 4,
    "engram_vocab_size": 16000000,
    "engram_n_heads": 8,
    "engram_head_dim": 256,
    "engram_pad_token_id": 2,
    "engram_compressed_vocab_size": 99092,
    "num_nextn_predict_layers": 3,
    "dspark_block_size": 5,
    "dspark_noise_token_id": 128799,
    "dspark_target_layer_ids": [
      37,
      38,
      39
    ],
    "dspark_markov_rank": 256,
    "dspark_n_routed_experts": 128,
    "dspark_num_experts_per_tok": 3
  },
  "vision_config": {
    "model_type": "deepseek_v41_vision",
    "num_hidden_layers": 32,
    "hidden_size": 1024,
    "num_attention_heads": 16,
    "intermediate_size": 2816,
    "patch_size": 14,
    "rope_theta": 10000,
    "downsample_ratio": 3,
    "max_image_tokens": 1024,
    "min_pixels": 295936,
    "max_wh_ratio": null
  }
}

```
</details>

<details><summary>Transformers 配置</summary>

**错误**: Transformers 解析配置失败 - `The checkpoint you are trying to load has model type `deepseek_v41` but Transformers does not recognize this architecture. This could be because of an issue with the checkpoint, or because your version of Transformers is out of date.

You can update Transformers with the command `pip install --upgrade transformers`. If this does not work, and the checkpoint is very new, then there may not be a release version that supports this model yet. In this case, you can get the most up-to-date code by installing Transformers from source with the command `pip install git+https://github.com/huggingface/transformers.git``

</details>

# 模型结构

**错误**: 解析模型结构失败

# 权重统计

- **权重文件**: 48 个 `safetensors` 文件
- **文件总大小**: 475.25 GB
- **权重张量数**: 96,085
- **参数总量**: 508,182,659,298
- **张量累计大小**: 475.24 GB
- **压缩**: 96085 → 116 行

<details><summary>详细权重列表</summary>

| 权重名称 | 形状 | 数据类型 | 大小 | 文件 |
| --- | --- | --- | --- | --- |
| `aligner.w1.bias` | `[5120]` | `torch.bfloat16` | 10.00 KB | model-00001-of-00048.safetensors |
| `aligner.w1.weight` | `[5120, 9216]` | `torch.bfloat16` | 90.00 MB | model-00001-of-00048.safetensors |
| `aligner.w2.bias` | `[5120]` | `torch.bfloat16` | 10.00 KB | model-00001-of-00048.safetensors |
| `aligner.w2.weight` | `[5120, 5120]` | `torch.bfloat16` | 50.00 MB | model-00001-of-00048.safetensors |
| `embed.weight` | `[129280, 5120]` | `torch.bfloat16` | 1.23 GB | model-00002-of-00048.safetensors |
| `head.weight` | `[129280, 5120]` | `torch.bfloat16` | 1.23 GB | model-00043-of-00048.safetensors |
| `image_end` | `[5120]` | `torch.bfloat16` | 10.00 KB | model-00002-of-00048.safetensors |
| `image_newline` | `[5120]` | `torch.bfloat16` | 10.00 KB | model-00002-of-00048.safetensors |
| `image_start` | `[5120]` | `torch.bfloat16` | 10.00 KB | model-00002-of-00048.safetensors |
| `layers.0-39.attn.attn_sink` (×40 layers) | `[64]` | `torch.float32` | 10.00 KB | Multi Files |
| `layers.0-39.attn.kv_norm.weight` (×40 layers) | `[512]` | `torch.bfloat16` | 40.00 KB | Multi Files |
| `layers.0-39.attn.q_norm.weight` (×40 layers) | `[1280]` | `torch.bfloat16` | 100.00 KB | Multi Files |
| `layers.0-39.attn.wkv.scale` (×40 layers) | `[16, 160]` | `torch.float8_e8m0fnu` | 100.00 KB | Multi Files |
| `layers.0-39.attn.wkv.weight` (×40 layers) | `[512, 5120]` | `torch.float8_e4m3fn` | 100.00 MB | Multi Files |
| `layers.0-39.attn.wo_a.scale` (×40 layers) | `[256, 128]` | `torch.float8_e8m0fnu` | 1.25 MB | Multi Files |
| `layers.0-39.attn.wo_a.weight` (×40 layers) | `[8192, 4096]` | `torch.float8_e4m3fn` | 1.25 GB | Multi Files |
| `layers.0-39.attn.wo_b.scale` (×40 layers) | `[160, 256]` | `torch.float8_e8m0fnu` | 1.56 MB | Multi Files |
| `layers.0-39.attn.wo_b.weight` (×40 layers) | `[5120, 8192]` | `torch.float8_e4m3fn` | 1.56 GB | Multi Files |
| `layers.0-39.attn.wq_a.scale` (×40 layers) | `[40, 160]` | `torch.float8_e8m0fnu` | 250.00 KB | Multi Files |
| `layers.0-39.attn.wq_a.weight` (×40 layers) | `[1280, 5120]` | `torch.float8_e4m3fn` | 250.00 MB | Multi Files |
| `layers.0-39.attn.wq_b.scale` (×40 layers) | `[1024, 40]` | `torch.float8_e8m0fnu` | 1.56 MB | Multi Files |
| `layers.0-39.attn.wq_b.weight` (×40 layers) | `[32768, 1280]` | `torch.float8_e4m3fn` | 1.56 GB | Multi Files |
| `layers.0-39.attn_norm.weight` (×40 layers) | `[5120]` | `torch.bfloat16` | 400.00 KB | Multi Files |
| `layers.0-39.ffn.experts.0-383.w1.scale` (×40 layers, ×384 experts) | `[2304, 160]` | `torch.float8_e8m0fnu` | 5.27 GB | Multi Files |
| `layers.0-39.ffn.experts.0-383.w1.weight` (×40 layers, ×384 experts) | `[2304, 2560]` | `torch.int8` | 84.38 GB | Multi Files |
| `layers.0-39.ffn.experts.0-383.w2.scale` (×40 layers, ×384 experts) | `[5120, 72]` | `torch.float8_e8m0fnu` | 5.27 GB | Multi Files |
| `layers.0-39.ffn.experts.0-383.w2.weight` (×40 layers, ×384 experts) | `[5120, 1152]` | `torch.int8` | 84.38 GB | Multi Files |
| `layers.0-39.ffn.experts.0-383.w3.scale` (×40 layers, ×384 experts) | `[2304, 160]` | `torch.float8_e8m0fnu` | 5.27 GB | Multi Files |
| `layers.0-39.ffn.experts.0-383.w3.weight` (×40 layers, ×384 experts) | `[2304, 2560]` | `torch.int8` | 84.38 GB | Multi Files |
| `layers.0-39.ffn.gate.bias` (×40 layers) | `[384]` | `torch.float32` | 60.00 KB | Multi Files |
| `layers.0-39.ffn.gate.bias_vl` (×40 layers) | `[384]` | `torch.float32` | 60.00 KB | Multi Files |
| `layers.0-39.ffn.gate.weight` (×40 layers) | `[384, 5120]` | `torch.bfloat16` | 150.00 MB | Multi Files |
| `layers.0-39.ffn.shared_experts.w1.scale` (×40 layers) | `[72, 160]` | `torch.float8_e8m0fnu` | 450.00 KB | Multi Files |
| `layers.0-39.ffn.shared_experts.w1.weight` (×40 layers) | `[2304, 5120]` | `torch.float8_e4m3fn` | 450.00 MB | Multi Files |
| `layers.0-39.ffn.shared_experts.w2.scale` (×40 layers) | `[160, 72]` | `torch.float8_e8m0fnu` | 450.00 KB | Multi Files |
| `layers.0-39.ffn.shared_experts.w2.weight` (×40 layers) | `[5120, 2304]` | `torch.float8_e4m3fn` | 450.00 MB | Multi Files |
| `layers.0-39.ffn.shared_experts.w3.scale` (×40 layers) | `[72, 160]` | `torch.float8_e8m0fnu` | 450.00 KB | Multi Files |
| `layers.0-39.ffn.shared_experts.w3.weight` (×40 layers) | `[2304, 5120]` | `torch.float8_e4m3fn` | 450.00 MB | Multi Files |
| `layers.0-39.ffn_norm.weight` (×40 layers) | `[5120]` | `torch.bfloat16` | 400.00 KB | Multi Files |
| `layers.0-39.hc_attn_base` (×40 layers) | `[24]` | `torch.float32` | 3.75 KB | Multi Files |
| `layers.0-39.hc_attn_fn` (×40 layers) | `[24, 20480]` | `torch.float32` | 75.00 MB | Multi Files |
| `layers.0-39.hc_attn_scale` (×40 layers) | `[3]` | `torch.float32` | 480.00 B | Multi Files |
| `layers.0-39.hc_ffn_base` (×40 layers) | `[24]` | `torch.float32` | 3.75 KB | Multi Files |
| `layers.0-39.hc_ffn_fn` (×40 layers) | `[24, 20480]` | `torch.float32` | 75.00 MB | Multi Files |
| `layers.0-39.hc_ffn_scale` (×40 layers) | `[3]` | `torch.float32` | 480.00 B | Multi Files |
| `layers.1,14.engram.k_weight` (×2 layers) | `[4, 5120]` | `torch.bfloat16` | 80.00 KB | Multi Files |
| `layers.1,14.engram.q_weight` (×2 layers) | `[4, 5120]` | `torch.bfloat16` | 80.00 KB | Multi Files |
| `layers.1,14.engram.wkv.scale` (×2 layers) | `[800, 192]` | `torch.float8_e8m0fnu` | 300.00 KB | Multi Files |
| `layers.1,14.engram.wkv.weight` (×2 layers) | `[25600, 6144]` | `torch.float8_e4m3fn` | 300.00 MB | Multi Files |
| `layers.1.engram.embed.scale` | `[384006168, 8]` | `torch.float8_e8m0fnu` | 2.86 GB | model-00047-of-00048.safetensors |
| `layers.1.engram.embed.weight` | `[384006168, 256]` | `torch.float8_e4m3fn` | 91.55 GB | model-00047-of-00048.safetensors |
| `layers.2,8,14,20,24,28,32,36.attn.indexer.weights_proj.weight` (×8 layers) | `[32, 5120]` | `torch.bfloat16` | 2.50 MB | Multi Files |
| `layers.2,8,14,20,24,28,32,36.attn.indexer.wq_b.scale` (×8 layers) | `[128, 40]` | `torch.float8_e8m0fnu` | 40.00 KB | Multi Files |
| `layers.2,8,14,20,24,28,32,36.attn.indexer.wq_b.weight` (×8 layers) | `[4096, 1280]` | `torch.float8_e4m3fn` | 40.00 MB | Multi Files |
| `layers.2,8,14,20.attn.compressor.norm.weight` (×4 layers) | `[512]` | `torch.bfloat16` | 4.00 KB | Multi Files |
| `layers.2,8,14,20.attn.compressor.wkv.weight` (×4 layers) | `[512, 5120]` | `torch.bfloat16` | 20.00 MB | Multi Files |
| `layers.2,8,14,20.attn.indexer.k_norm.weight` (×4 layers) | `[128]` | `torch.bfloat16` | 1.00 KB | Multi Files |
| `layers.2,8,14,20.attn.indexer.wk.weight` (×4 layers) | `[128, 512]` | `torch.bfloat16` | 512.00 KB | Multi Files |
| `layers.2,8,14.attn.compressor.wgate.weight` (×3 layers) | `[512, 5120]` | `torch.bfloat16` | 15.00 MB | Multi Files |
| `layers.14.engram.embed.scale` | `[384016682, 8]` | `torch.float8_e8m0fnu` | 2.86 GB | model-00048-of-00048.safetensors |
| `layers.14.engram.embed.weight` | `[384016682, 256]` | `torch.float8_e4m3fn` | 91.56 GB | model-00048-of-00048.safetensors |
| `mtp.0-2.attn.attn_sink` (×3 mtp) | `[64]` | `torch.float32` | 768.00 B | Multi Files |
| `mtp.0-2.attn.kv_norm.weight` (×3 mtp) | `[512]` | `torch.bfloat16` | 3.00 KB | Multi Files |
| `mtp.0-2.attn.q_norm.weight` (×3 mtp) | `[1280]` | `torch.bfloat16` | 7.50 KB | Multi Files |
| `mtp.0-2.attn.wkv.scale` (×3 mtp) | `[16, 160]` | `torch.float8_e8m0fnu` | 7.50 KB | Multi Files |
| `mtp.0-2.attn.wkv.weight` (×3 mtp) | `[512, 5120]` | `torch.float8_e4m3fn` | 7.50 MB | Multi Files |
| `mtp.0-2.attn.wo_a.scale` (×3 mtp) | `[256, 128]` | `torch.float8_e8m0fnu` | 96.00 KB | Multi Files |
| `mtp.0-2.attn.wo_a.weight` (×3 mtp) | `[8192, 4096]` | `torch.float8_e4m3fn` | 96.00 MB | Multi Files |
| `mtp.0-2.attn.wo_b.scale` (×3 mtp) | `[160, 256]` | `torch.float8_e8m0fnu` | 120.00 KB | Multi Files |
| `mtp.0-2.attn.wo_b.weight` (×3 mtp) | `[5120, 8192]` | `torch.float8_e4m3fn` | 120.00 MB | Multi Files |
| `mtp.0-2.attn.wq_a.scale` (×3 mtp) | `[40, 160]` | `torch.float8_e8m0fnu` | 18.75 KB | Multi Files |
| `mtp.0-2.attn.wq_a.weight` (×3 mtp) | `[1280, 5120]` | `torch.float8_e4m3fn` | 18.75 MB | Multi Files |
| `mtp.0-2.attn.wq_b.scale` (×3 mtp) | `[1024, 40]` | `torch.float8_e8m0fnu` | 120.00 KB | Multi Files |
| `mtp.0-2.attn.wq_b.weight` (×3 mtp) | `[32768, 1280]` | `torch.float8_e4m3fn` | 120.00 MB | Multi Files |
| `mtp.0-2.attn_norm.weight` (×3 mtp) | `[5120]` | `torch.bfloat16` | 30.00 KB | Multi Files |
| `mtp.0-2.ffn.experts.0-127.w1.scale` (×3 mtp, ×128 experts) | `[2304, 160]` | `torch.float8_e8m0fnu` | 135.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-127.w1.weight` (×3 mtp, ×128 experts) | `[2304, 2560]` | `torch.int8` | 2.11 GB | Multi Files |
| `mtp.0-2.ffn.experts.0-127.w2.scale` (×3 mtp, ×128 experts) | `[5120, 72]` | `torch.float8_e8m0fnu` | 135.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-127.w2.weight` (×3 mtp, ×128 experts) | `[5120, 1152]` | `torch.int8` | 2.11 GB | Multi Files |
| `mtp.0-2.ffn.experts.0-127.w3.scale` (×3 mtp, ×128 experts) | `[2304, 160]` | `torch.float8_e8m0fnu` | 135.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-127.w3.weight` (×3 mtp, ×128 experts) | `[2304, 2560]` | `torch.int8` | 2.11 GB | Multi Files |
| `mtp.0-2.ffn.gate.bias` (×3 mtp) | `[128]` | `torch.float32` | 1.50 KB | Multi Files |
| `mtp.0-2.ffn.gate.bias_vl` (×3 mtp) | `[128]` | `torch.float32` | 1.50 KB | Multi Files |
| `mtp.0-2.ffn.gate.weight` (×3 mtp) | `[128, 5120]` | `torch.bfloat16` | 3.75 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w1.scale` (×3 mtp) | `[72, 160]` | `torch.float8_e8m0fnu` | 33.75 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w1.weight` (×3 mtp) | `[2304, 5120]` | `torch.float8_e4m3fn` | 33.75 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w2.scale` (×3 mtp) | `[160, 72]` | `torch.float8_e8m0fnu` | 33.75 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w2.weight` (×3 mtp) | `[5120, 2304]` | `torch.float8_e4m3fn` | 33.75 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w3.scale` (×3 mtp) | `[72, 160]` | `torch.float8_e8m0fnu` | 33.75 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w3.weight` (×3 mtp) | `[2304, 5120]` | `torch.float8_e4m3fn` | 33.75 MB | Multi Files |
| `mtp.0-2.ffn_norm.weight` (×3 mtp) | `[5120]` | `torch.bfloat16` | 30.00 KB | Multi Files |
| `mtp.0-2.hc_attn_base` (×3 mtp) | `[24]` | `torch.float32` | 288.00 B | Multi Files |
| `mtp.0-2.hc_attn_fn` (×3 mtp) | `[24, 20480]` | `torch.float32` | 5.62 MB | Multi Files |
| `mtp.0-2.hc_attn_scale` (×3 mtp) | `[3]` | `torch.float32` | 36.00 B | Multi Files |
| `mtp.0-2.hc_ffn_base` (×3 mtp) | `[24]` | `torch.float32` | 288.00 B | Multi Files |
| `mtp.0-2.hc_ffn_fn` (×3 mtp) | `[24, 20480]` | `torch.float32` | 5.62 MB | Multi Files |
| `mtp.0-2.hc_ffn_scale` (×3 mtp) | `[3]` | `torch.float32` | 36.00 B | Multi Files |
| `mtp.0.main_norm.weight` | `[5120]` | `torch.bfloat16` | 10.00 KB | model-00044-of-00048.safetensors |
| `mtp.0.main_proj.scale` | `[160, 480]` | `torch.float8_e8m0fnu` | 75.00 KB | model-00044-of-00048.safetensors |
| `mtp.0.main_proj.weight` | `[5120, 15360]` | `torch.float8_e4m3fn` | 75.00 MB | model-00044-of-00048.safetensors |
| `mtp.2.confidence_head.proj.weight` | `[1, 5376]` | `torch.bfloat16` | 10.50 KB | model-00046-of-00048.safetensors |
| `mtp.2.markov_head.embed.weight` | `[129280, 256]` | `torch.bfloat16` | 63.12 MB | model-00046-of-00048.safetensors |
| `mtp.2.markov_head.head.weight` | `[129280, 256]` | `torch.bfloat16` | 63.12 MB | model-00046-of-00048.safetensors |
| `mtp.2.norm.weight` | `[5120]` | `torch.bfloat16` | 10.00 KB | model-00046-of-00048.safetensors |
| `norm.weight` | `[5120]` | `torch.bfloat16` | 10.00 KB | model-00043-of-00048.safetensors |
| `vision.blocks.0-31.attn.wo.bias` (×32 blocks) | `[1024]` | `torch.bfloat16` | 64.00 KB | model-00001-of-00048.safetensors |
| `vision.blocks.0-31.attn.wo.weight` (×32 blocks) | `[1024, 1024]` | `torch.bfloat16` | 64.00 MB | model-00001-of-00048.safetensors |
| `vision.blocks.0-31.attn.wqkv.bias` (×32 blocks) | `[3072]` | `torch.bfloat16` | 192.00 KB | model-00001-of-00048.safetensors |
| `vision.blocks.0-31.attn.wqkv.weight` (×32 blocks) | `[3072, 1024]` | `torch.bfloat16` | 192.00 MB | model-00001-of-00048.safetensors |
| `vision.blocks.0-31.mlp.w1.weight` (×32 blocks) | `[5632, 1024]` | `torch.bfloat16` | 352.00 MB | model-00001-of-00048.safetensors |
| `vision.blocks.0-31.mlp.w2.weight` (×32 blocks) | `[1024, 2816]` | `torch.bfloat16` | 176.00 MB | model-00001-of-00048.safetensors |
| `vision.blocks.0-31.norm1.weight` (×32 blocks) | `[1024]` | `torch.bfloat16` | 64.00 KB | model-00001-of-00048.safetensors |
| `vision.blocks.0-31.norm2.weight` (×32 blocks) | `[1024]` | `torch.bfloat16` | 64.00 KB | model-00001-of-00048.safetensors |
| `vision.norm.weight` | `[1024]` | `torch.bfloat16` | 2.00 KB | model-00001-of-00048.safetensors |
| `vision.patch_embed.proj.bias` | `[1024]` | `torch.bfloat16` | 2.00 KB | model-00001-of-00048.safetensors |
| `vision.patch_embed.proj.weight` | `[1024, 588]` | `torch.bfloat16` | 1.15 MB | model-00001-of-00048.safetensors |

</details>

