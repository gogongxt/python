# 模型信息报告

- **模型路径**: `/nfs/ofs-luban-data/model/deepseek-ai/DeepSeek-V4-Flash-0731`

# 模型配置

<details><summary>原始 config.json</summary>

`/nfs/ofs-luban-data/model/deepseek-ai/DeepSeek-V4-Flash-0731/config.json`

```json

{
  "architectures": [
    "DeepseekV4ForCausalLM"
  ],
  "attention_bias": false,
  "attention_dropout": 0.0,
  "bos_token_id": 0,
  "eos_token_id": 1,
  "expert_dtype": "fp4",
  "hc_eps": 1e-06,
  "hc_mult": 4,
  "hc_sinkhorn_iters": 20,
  "head_dim": 512,
  "hidden_act": "silu",
  "hidden_size": 4096,
  "index_head_dim": 128,
  "index_n_heads": 64,
  "index_topk": 512,
  "initializer_range": 0.02,
  "max_position_embeddings": 1048576,
  "model_type": "deepseek_v4",
  "moe_intermediate_size": 2048,
  "n_routed_experts": 256,
  "n_shared_experts": 1,
  "norm_topk_prob": true,
  "num_attention_heads": 64,
  "num_experts_per_tok": 6,
  "num_hidden_layers": 43,
  "num_hash_layers": 3,
  "num_key_value_heads": 1,
  "num_nextn_predict_layers": 1,
  "o_groups": 8,
  "o_lora_rank": 1024,
  "q_lora_rank": 1024,
  "qk_rope_head_dim": 64,
  "quantization_config": {
    "activation_scheme": "dynamic",
    "fmt": "e4m3",
    "quant_method": "fp8",
    "scale_fmt": "ue8m0",
    "weight_block_size": [
      128,
      128
    ]
  },
  "rms_norm_eps": 1e-06,
  "rope_scaling": {
    "beta_fast": 32,
    "beta_slow": 1,
    "factor": 16,
    "original_max_position_embeddings": 65536,
    "type": "yarn"
  },
  "rope_theta": 10000,
  "routed_scaling_factor": 1.5,
  "scoring_func": "sqrtsoftplus",
  "sliding_window": 128,
  "swiglu_limit": 10.0,
  "tie_word_embeddings": false,
  "topk_method": "noaux_tc",
  "torch_dtype": "bfloat16",
  "transformers_version": "4.57.1",
  "use_cache": true,
  "vocab_size": 129280,
  "compress_rope_theta": 160000,
  "compress_ratios": [0, 0, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 0, 0, 0],
  "dspark_block_size": 5,
  "dspark_noise_token_id": 128799,
  "dspark_target_layer_ids": [40, 41, 42],
  "dspark_markov_rank": 256
}

```
</details>

<details><summary>Transformers 配置</summary>

- **模型类型**: `DeepseekV4Config`
- **数据类型**: `torch.bfloat16`
- **隐藏层大小**: 4096
- **层数**: 43
- **注意力头数**: 64
- **词表大小**: 129280
- **中间层大小**: 2048

```
DeepseekV4Config {
  "architectures": [
    "DeepseekV4ForCausalLM"
  ],
  "attention_bias": false,
  "attention_dropout": 0.0,
  "bos_token_id": 0,
  "compress_rates": {
    "compressed_sparse_attention": 4,
    "heavily_compressed_attention": 128
  },
  "compress_rope_theta": 160000,
  "dspark_block_size": 5,
  "dspark_markov_rank": 256,
  "dspark_noise_token_id": 128799,
  "dspark_target_layer_ids": [
    40,
    41,
    42
  ],
  "dtype": "bfloat16",
  "eos_token_id": 1,
  "expert_dtype": "fp4",
  "hc_eps": 1e-06,
  "hc_mult": 4,
  "hc_sinkhorn_iters": 20,
  "head_dim": 512,
  "hidden_act": "silu",
  "hidden_size": 4096,
  "index_head_dim": 128,
  "index_n_heads": 64,
  "index_topk": 512,
  "initializer_range": 0.02,
  "layer_types": [
    "sliding_attention",
    "sliding_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention",
    "heavily_compressed_attention",
    "compressed_sparse_attention"
  ],
  "max_position_embeddings": 1048576,
  "mlp_bias": false,
  "mlp_layer_types": [
    "hash_moe",
    "hash_moe",
    "hash_moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe",
    "moe"
  ],
  "model_type": "deepseek_v4",
  "moe_intermediate_size": 2048,
  "n_routed_experts": 256,
  "n_shared_experts": 1,
  "norm_topk_prob": true,
  "num_attention_heads": 64,
  "num_experts_per_tok": 6,
  "num_hidden_layers": 43,
  "num_key_value_heads": 1,
  "num_nextn_predict_layers": 1,
  "o_groups": 8,
  "o_lora_rank": 1024,
  "output_router_logits": false,
  "pad_token_id": null,
  "partial_rotary_factor": 0.125,
  "q_lora_rank": 1024,
  "qk_rope_head_dim": 64,
  "quantization_config": {
    "activation_scheme": "dynamic",
    "fmt": "e4m3",
    "quant_method": "fp8",
    "scale_fmt": "ue8m0",
    "weight_block_size": [
      128,
      128
    ]
  },
  "rms_norm_eps": 1e-06,
  "rope_parameters": {
    "compress": {
      "attention_factor": 1.0,
      "beta_fast": 32,
      "beta_slow": 1,
      "factor": 16,
      "original_max_position_embeddings": 65536,
      "partial_rotary_factor": 0.125,
      "rope_theta": 160000,
      "rope_type": "yarn",
      "type": "yarn"
    },
    "main": {
      "partial_rotary_factor": 0.125,
      "rope_theta": 10000,
      "rope_type": "default"
    }
  },
  "rope_theta": 10000,
  "routed_scaling_factor": 1.5,
  "router_aux_loss_coef": 0.001,
  "router_jitter_noise": 0.0,
  "scoring_func": "sqrtsoftplus",
  "sliding_window": 128,
  "swiglu_limit": 10.0,
  "tie_word_embeddings": false,
  "topk_method": "noaux_tc",
  "transformers_version": "5.16.1",
  "use_cache": true,
  "vocab_size": 129280
}

```

</details>

# 模型结构

**模型类**: `DeepseekV4Model`

```
DeepseekV4Model(
  (embed_tokens): Embedding(129280, 4096)
  (layers): ModuleList(
    (0-1): 2 x DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4HashRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (2): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4HashRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (3): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (4): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (5): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (6): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (7): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (8): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (9): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (10): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (11): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (12): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (13): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (14): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (15): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (16): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (17): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (18): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (19): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (20): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (21): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (22): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (23): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (24): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (25): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (26): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (27): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (28): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (29): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (30): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (31): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (32): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (33): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (34): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (35): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (36): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (37): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (38): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (39): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (40): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (41): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (42): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=4096, out_features=1024, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1024,), eps=1e-06)
        (q_b_proj): Linear(in_features=1024, out_features=32768, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=4096, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=8192, bias=False)
        (o_b_proj): Linear(in_features=8192, out_features=4096, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=4096, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=4096, out_features=256, bias=False)
            (gate_proj): Linear(in_features=4096, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1024, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=4096, out_features=64, bias=False)
            )
          )
        )
      )
      (mlp): DeepseekV4SparseMoeBlock(
        (gate): DeepseekV4TopKRouter(
          (score_fn): SqrtSoftplusActivation()
        )
        (experts): DeepseekV4Experts(
          (act_fn): SiLUActivation()
        )
        (shared_experts): DeepseekV4MLP(
          (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
          (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((4096,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
  )
  (norm): DeepseekV4RMSNorm((4096,), eps=1e-06)
  (rotary_emb): DeepseekV4RotaryEmbedding()
  (hc_head): DeepseekV4HyperHead(
    (input_norm): DeepseekV4UnweightedRMSNorm()
  )
)
```

# 权重统计

- **权重文件**: 48 个 `safetensors` 文件
- **文件总大小**: 155.43 GB
- **权重张量数**: 72,317
- **参数总量**: 165,265,454,782
- **张量累计大小**: 155.42 GB
- **压缩**: 72317 → 101 行

<details><summary>详细权重列表</summary>

| 权重名称 | 形状 | 数据类型 | 大小 | 文件 |
| --- | --- | --- | --- | --- |
| `embed.weight` | `[129280, 4096]` | `torch.bfloat16` | 1010.00 MB | model-00001-of-00048.safetensors |
| `hc_head_base` | `[4]` | `torch.float32` | 16.00 B | model-00045-of-00048.safetensors |
| `hc_head_fn` | `[4, 16384]` | `torch.float32` | 256.00 KB | model-00045-of-00048.safetensors |
| `hc_head_scale` | `[1]` | `torch.float32` | 4.00 B | model-00045-of-00048.safetensors |
| `head.weight` | `[129280, 4096]` | `torch.bfloat16` | 1010.00 MB | model-00045-of-00048.safetensors |
| `layers.0-2.ffn.gate.tid2eid` (×3 layers) | `[129280, 6]` | `torch.int64` | 17.75 MB | Multi Files |
| `layers.0-42.attn.attn_sink` (×43 layers) | `[64]` | `torch.float32` | 10.75 KB | Multi Files |
| `layers.0-42.attn.kv_norm.weight` (×43 layers) | `[512]` | `torch.bfloat16` | 43.00 KB | Multi Files |
| `layers.0-42.attn.q_norm.weight` (×43 layers) | `[1024]` | `torch.bfloat16` | 86.00 KB | Multi Files |
| `layers.0-42.attn.wkv.scale` (×43 layers) | `[4, 32]` | `torch.float8_e8m0fnu` | 5.38 KB | Multi Files |
| `layers.0-42.attn.wkv.weight` (×43 layers) | `[512, 4096]` | `torch.float8_e4m3fn` | 86.00 MB | Multi Files |
| `layers.0-42.attn.wo_a.scale` (×43 layers) | `[64, 32]` | `torch.float8_e8m0fnu` | 86.00 KB | Multi Files |
| `layers.0-42.attn.wo_a.weight` (×43 layers) | `[8192, 4096]` | `torch.float8_e4m3fn` | 1.34 GB | Multi Files |
| `layers.0-42.attn.wo_b.scale` (×43 layers) | `[32, 64]` | `torch.float8_e8m0fnu` | 86.00 KB | Multi Files |
| `layers.0-42.attn.wo_b.weight` (×43 layers) | `[4096, 8192]` | `torch.float8_e4m3fn` | 1.34 GB | Multi Files |
| `layers.0-42.attn.wq_a.scale` (×43 layers) | `[8, 32]` | `torch.float8_e8m0fnu` | 10.75 KB | Multi Files |
| `layers.0-42.attn.wq_a.weight` (×43 layers) | `[1024, 4096]` | `torch.float8_e4m3fn` | 172.00 MB | Multi Files |
| `layers.0-42.attn.wq_b.scale` (×43 layers) | `[256, 8]` | `torch.float8_e8m0fnu` | 86.00 KB | Multi Files |
| `layers.0-42.attn.wq_b.weight` (×43 layers) | `[32768, 1024]` | `torch.float8_e4m3fn` | 1.34 GB | Multi Files |
| `layers.0-42.attn_norm.weight` (×43 layers) | `[4096]` | `torch.bfloat16` | 344.00 KB | Multi Files |
| `layers.0-42.ffn.experts.0-255.w1.scale` (×43 layers, ×256 experts) | `[2048, 128]` | `torch.float8_e8m0fnu` | 2.69 GB | Multi Files |
| `layers.0-42.ffn.experts.0-255.w1.weight` (×43 layers, ×256 experts) | `[2048, 2048]` | `torch.int8` | 43.00 GB | Multi Files |
| `layers.0-42.ffn.experts.0-255.w2.scale` (×43 layers, ×256 experts) | `[4096, 64]` | `torch.float8_e8m0fnu` | 2.69 GB | Multi Files |
| `layers.0-42.ffn.experts.0-255.w2.weight` (×43 layers, ×256 experts) | `[4096, 1024]` | `torch.int8` | 43.00 GB | Multi Files |
| `layers.0-42.ffn.experts.0-255.w3.scale` (×43 layers, ×256 experts) | `[2048, 128]` | `torch.float8_e8m0fnu` | 2.69 GB | Multi Files |
| `layers.0-42.ffn.experts.0-255.w3.weight` (×43 layers, ×256 experts) | `[2048, 2048]` | `torch.int8` | 43.00 GB | Multi Files |
| `layers.0-42.ffn.gate.weight` (×43 layers) | `[256, 4096]` | `torch.bfloat16` | 86.00 MB | Multi Files |
| `layers.0-42.ffn.shared_experts.w1.scale` (×43 layers) | `[16, 32]` | `torch.float8_e8m0fnu` | 21.50 KB | Multi Files |
| `layers.0-42.ffn.shared_experts.w1.weight` (×43 layers) | `[2048, 4096]` | `torch.float8_e4m3fn` | 344.00 MB | Multi Files |
| `layers.0-42.ffn.shared_experts.w2.scale` (×43 layers) | `[32, 16]` | `torch.float8_e8m0fnu` | 21.50 KB | Multi Files |
| `layers.0-42.ffn.shared_experts.w2.weight` (×43 layers) | `[4096, 2048]` | `torch.float8_e4m3fn` | 344.00 MB | Multi Files |
| `layers.0-42.ffn.shared_experts.w3.scale` (×43 layers) | `[16, 32]` | `torch.float8_e8m0fnu` | 21.50 KB | Multi Files |
| `layers.0-42.ffn.shared_experts.w3.weight` (×43 layers) | `[2048, 4096]` | `torch.float8_e4m3fn` | 344.00 MB | Multi Files |
| `layers.0-42.ffn_norm.weight` (×43 layers) | `[4096]` | `torch.bfloat16` | 344.00 KB | Multi Files |
| `layers.0-42.hc_attn_base` (×43 layers) | `[24]` | `torch.float32` | 4.03 KB | Multi Files |
| `layers.0-42.hc_attn_fn` (×43 layers) | `[24, 16384]` | `torch.float32` | 64.50 MB | Multi Files |
| `layers.0-42.hc_attn_scale` (×43 layers) | `[3]` | `torch.float32` | 516.00 B | Multi Files |
| `layers.0-42.hc_ffn_base` (×43 layers) | `[24]` | `torch.float32` | 4.03 KB | Multi Files |
| `layers.0-42.hc_ffn_fn` (×43 layers) | `[24, 16384]` | `torch.float32` | 64.50 MB | Multi Files |
| `layers.0-42.hc_ffn_scale` (×43 layers) | `[3]` | `torch.float32` | 516.00 B | Multi Files |
| `layers.2,4,...,40,42.attn.compressor.ape` (×21 layers) | `[4, 1024]` | `torch.float32` | 336.00 KB | Multi Files |
| `layers.2,4,...,40,42.attn.compressor.wgate.weight` (×21 layers) | `[1024, 4096]` | `torch.bfloat16` | 168.00 MB | Multi Files |
| `layers.2,4,...,40,42.attn.compressor.wkv.weight` (×21 layers) | `[1024, 4096]` | `torch.bfloat16` | 168.00 MB | Multi Files |
| `layers.2,4,...,40,42.attn.indexer.compressor.ape` (×21 layers) | `[4, 256]` | `torch.float32` | 84.00 KB | Multi Files |
| `layers.2,4,...,40,42.attn.indexer.compressor.norm.weight` (×21 layers) | `[128]` | `torch.bfloat16` | 5.25 KB | Multi Files |
| `layers.2,4,...,40,42.attn.indexer.compressor.wgate.weight` (×21 layers) | `[256, 4096]` | `torch.bfloat16` | 42.00 MB | Multi Files |
| `layers.2,4,...,40,42.attn.indexer.compressor.wkv.weight` (×21 layers) | `[256, 4096]` | `torch.bfloat16` | 42.00 MB | Multi Files |
| `layers.2,4,...,40,42.attn.indexer.weights_proj.weight` (×21 layers) | `[64, 4096]` | `torch.bfloat16` | 10.50 MB | Multi Files |
| `layers.2,4,...,40,42.attn.indexer.wq_b.scale` (×21 layers) | `[64, 8]` | `torch.float8_e8m0fnu` | 10.50 KB | Multi Files |
| `layers.2,4,...,40,42.attn.indexer.wq_b.weight` (×21 layers) | `[8192, 1024]` | `torch.float8_e4m3fn` | 168.00 MB | Multi Files |
| `layers.2-42.attn.compressor.norm.weight` (×41 layers) | `[512]` | `torch.bfloat16` | 41.00 KB | Multi Files |
| `layers.3,5,...,39,41.attn.compressor.ape` (×20 layers) | `[128, 512]` | `torch.float32` | 5.00 MB | Multi Files |
| `layers.3,5,...,39,41.attn.compressor.wgate.weight` (×20 layers) | `[512, 4096]` | `torch.bfloat16` | 80.00 MB | Multi Files |
| `layers.3,5,...,39,41.attn.compressor.wkv.weight` (×20 layers) | `[512, 4096]` | `torch.bfloat16` | 80.00 MB | Multi Files |
| `layers.3-42.ffn.gate.bias` (×40 layers) | `[256]` | `torch.float32` | 40.00 KB | Multi Files |
| `mtp.0-2.attn.attn_sink` (×3 mtp) | `[64]` | `torch.float32` | 768.00 B | Multi Files |
| `mtp.0-2.attn.kv_norm.weight` (×3 mtp) | `[512]` | `torch.bfloat16` | 3.00 KB | Multi Files |
| `mtp.0-2.attn.q_norm.weight` (×3 mtp) | `[1024]` | `torch.bfloat16` | 6.00 KB | Multi Files |
| `mtp.0-2.attn.wkv.scale` (×3 mtp) | `[4, 32]` | `torch.float8_e8m0fnu` | 384.00 B | Multi Files |
| `mtp.0-2.attn.wkv.weight` (×3 mtp) | `[512, 4096]` | `torch.float8_e4m3fn` | 6.00 MB | Multi Files |
| `mtp.0-2.attn.wo_a.scale` (×3 mtp) | `[64, 32]` | `torch.float8_e8m0fnu` | 6.00 KB | Multi Files |
| `mtp.0-2.attn.wo_a.weight` (×3 mtp) | `[8192, 4096]` | `torch.float8_e4m3fn` | 96.00 MB | Multi Files |
| `mtp.0-2.attn.wo_b.scale` (×3 mtp) | `[32, 64]` | `torch.float8_e8m0fnu` | 6.00 KB | Multi Files |
| `mtp.0-2.attn.wo_b.weight` (×3 mtp) | `[4096, 8192]` | `torch.float8_e4m3fn` | 96.00 MB | Multi Files |
| `mtp.0-2.attn.wq_a.scale` (×3 mtp) | `[8, 32]` | `torch.float8_e8m0fnu` | 768.00 B | Multi Files |
| `mtp.0-2.attn.wq_a.weight` (×3 mtp) | `[1024, 4096]` | `torch.float8_e4m3fn` | 12.00 MB | Multi Files |
| `mtp.0-2.attn.wq_b.scale` (×3 mtp) | `[256, 8]` | `torch.float8_e8m0fnu` | 6.00 KB | Multi Files |
| `mtp.0-2.attn.wq_b.weight` (×3 mtp) | `[32768, 1024]` | `torch.float8_e4m3fn` | 96.00 MB | Multi Files |
| `mtp.0-2.attn_norm.weight` (×3 mtp) | `[4096]` | `torch.bfloat16` | 24.00 KB | Multi Files |
| `mtp.0-2.ffn.experts.0-255.w1.scale` (×3 mtp, ×256 experts) | `[2048, 128]` | `torch.float8_e8m0fnu` | 192.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-255.w1.weight` (×3 mtp, ×256 experts) | `[2048, 2048]` | `torch.int8` | 3.00 GB | Multi Files |
| `mtp.0-2.ffn.experts.0-255.w2.scale` (×3 mtp, ×256 experts) | `[4096, 64]` | `torch.float8_e8m0fnu` | 192.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-255.w2.weight` (×3 mtp, ×256 experts) | `[4096, 1024]` | `torch.int8` | 3.00 GB | Multi Files |
| `mtp.0-2.ffn.experts.0-255.w3.scale` (×3 mtp, ×256 experts) | `[2048, 128]` | `torch.float8_e8m0fnu` | 192.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-255.w3.weight` (×3 mtp, ×256 experts) | `[2048, 2048]` | `torch.int8` | 3.00 GB | Multi Files |
| `mtp.0-2.ffn.gate.bias` (×3 mtp) | `[256]` | `torch.float32` | 3.00 KB | Multi Files |
| `mtp.0-2.ffn.gate.weight` (×3 mtp) | `[256, 4096]` | `torch.bfloat16` | 6.00 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w1.scale` (×3 mtp) | `[16, 32]` | `torch.float8_e8m0fnu` | 1.50 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w1.weight` (×3 mtp) | `[2048, 4096]` | `torch.float8_e4m3fn` | 24.00 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w2.scale` (×3 mtp) | `[32, 16]` | `torch.float8_e8m0fnu` | 1.50 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w2.weight` (×3 mtp) | `[4096, 2048]` | `torch.float8_e4m3fn` | 24.00 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w3.scale` (×3 mtp) | `[16, 32]` | `torch.float8_e8m0fnu` | 1.50 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w3.weight` (×3 mtp) | `[2048, 4096]` | `torch.float8_e4m3fn` | 24.00 MB | Multi Files |
| `mtp.0-2.ffn_norm.weight` (×3 mtp) | `[4096]` | `torch.bfloat16` | 24.00 KB | Multi Files |
| `mtp.0-2.hc_attn_base` (×3 mtp) | `[24]` | `torch.float32` | 288.00 B | Multi Files |
| `mtp.0-2.hc_attn_fn` (×3 mtp) | `[24, 16384]` | `torch.float32` | 4.50 MB | Multi Files |
| `mtp.0-2.hc_attn_scale` (×3 mtp) | `[3]` | `torch.float32` | 36.00 B | Multi Files |
| `mtp.0-2.hc_ffn_base` (×3 mtp) | `[24]` | `torch.float32` | 288.00 B | Multi Files |
| `mtp.0-2.hc_ffn_fn` (×3 mtp) | `[24, 16384]` | `torch.float32` | 4.50 MB | Multi Files |
| `mtp.0-2.hc_ffn_scale` (×3 mtp) | `[3]` | `torch.float32` | 36.00 B | Multi Files |
| `mtp.0.main_norm.weight` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00046-of-00048.safetensors |
| `mtp.0.main_proj.scale` | `[32, 96]` | `torch.float8_e8m0fnu` | 3.00 KB | model-00046-of-00048.safetensors |
| `mtp.0.main_proj.weight` | `[4096, 12288]` | `torch.float8_e4m3fn` | 48.00 MB | model-00046-of-00048.safetensors |
| `mtp.2.confidence_head.proj.weight` | `[1, 4352]` | `torch.bfloat16` | 8.50 KB | model-00048-of-00048.safetensors |
| `mtp.2.hc_head_base` | `[4]` | `torch.float32` | 16.00 B | model-00048-of-00048.safetensors |
| `mtp.2.hc_head_fn` | `[4, 16384]` | `torch.float32` | 256.00 KB | model-00048-of-00048.safetensors |
| `mtp.2.hc_head_scale` | `[1]` | `torch.float32` | 4.00 B | model-00048-of-00048.safetensors |
| `mtp.2.markov_head.markov_w1.weight` | `[129280, 256]` | `torch.bfloat16` | 63.12 MB | model-00048-of-00048.safetensors |
| `mtp.2.markov_head.markov_w2.weight` | `[129280, 256]` | `torch.bfloat16` | 63.12 MB | model-00048-of-00048.safetensors |
| `mtp.2.norm.weight` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00048-of-00048.safetensors |
| `norm.weight` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00045-of-00048.safetensors |

</details>

