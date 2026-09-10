# 模型信息报告

- **模型路径**: `/nfs/ofs-luban-data/model/deepseek-ai/DeepSeek-V4-Pro-0813`

# 模型配置

<details><summary>原始 config.json</summary>

`/nfs/ofs-luban-data/model/deepseek-ai/DeepSeek-V4-Pro-0813/config.json`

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
  "hidden_size": 7168,
  "index_head_dim": 128,
  "index_n_heads": 64,
  "index_topk": 1024,
  "initializer_range": 0.02,
  "max_position_embeddings": 1048576,
  "model_type": "deepseek_v4",
  "moe_intermediate_size": 3072,
  "n_routed_experts": 384,
  "n_shared_experts": 1,
  "norm_topk_prob": true,
  "num_attention_heads": 128,
  "num_experts_per_tok": 6,
  "num_hidden_layers": 61,
  "num_hash_layers": 3,
  "num_key_value_heads": 1,
  "num_nextn_predict_layers": 1,
  "o_groups": 16,
  "o_lora_rank": 1024,
  "q_lora_rank": 1536,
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
  "routed_scaling_factor": 2.5,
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
  "compress_ratios": [128, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 128, 4, 0, 0, 0],
  "dspark_block_size": 5,
  "dspark_noise_token_id": 128799,
  "dspark_target_layer_ids": [58, 59, 60],
  "dspark_markov_rank": 512
}

```
</details>

<details><summary>Transformers 配置</summary>

- **模型类型**: `DeepseekV4Config`
- **数据类型**: `torch.bfloat16`
- **隐藏层大小**: 7168
- **层数**: 61
- **注意力头数**: 128
- **词表大小**: 129280
- **中间层大小**: 3072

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
  "dspark_markov_rank": 512,
  "dspark_noise_token_id": 128799,
  "dspark_target_layer_ids": [
    58,
    59,
    60
  ],
  "dtype": "bfloat16",
  "eos_token_id": 1,
  "expert_dtype": "fp4",
  "hc_eps": 1e-06,
  "hc_mult": 4,
  "hc_sinkhorn_iters": 20,
  "head_dim": 512,
  "hidden_act": "silu",
  "hidden_size": 7168,
  "index_head_dim": 128,
  "index_n_heads": 64,
  "index_topk": 1024,
  "initializer_range": 0.02,
  "layer_types": [
    "heavily_compressed_attention",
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
  "moe_intermediate_size": 3072,
  "n_routed_experts": 384,
  "n_shared_experts": 1,
  "norm_topk_prob": true,
  "num_attention_heads": 128,
  "num_experts_per_tok": 6,
  "num_hidden_layers": 61,
  "num_key_value_heads": 1,
  "num_nextn_predict_layers": 1,
  "o_groups": 16,
  "o_lora_rank": 1024,
  "output_router_logits": false,
  "pad_token_id": null,
  "partial_rotary_factor": 0.125,
  "q_lora_rank": 1536,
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
  "routed_scaling_factor": 2.5,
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
  (embed_tokens): Embedding(129280, 7168)
  (layers): ModuleList(
    (0-1): 2 x DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (2): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (3): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (4): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (5): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (6): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (7): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (8): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (9): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (10): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (11): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (12): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (13): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (14): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (15): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (16): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (17): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (18): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (19): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (20): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (21): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (22): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (23): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (24): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (25): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (26): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (27): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (28): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (29): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (30): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (31): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (32): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (33): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (34): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (35): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (36): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (37): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (38): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (39): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (40): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (41): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (42): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (43): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (44): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (45): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (46): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (47): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (48): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (49): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (50): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (51): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (52): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (53): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (54): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (55): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (56): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (57): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (58): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (59): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4HCACompressor(
          (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=512, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
    (60): DeepseekV4DecoderLayer(
      (self_attn): DeepseekV4Attention(
        (q_a_proj): Linear(in_features=7168, out_features=1536, bias=False)
        (q_a_norm): DeepseekV4RMSNorm((1536,), eps=1e-06)
        (q_b_proj): Linear(in_features=1536, out_features=65536, bias=False)
        (q_b_norm): DeepseekV4UnweightedRMSNorm()
        (kv_proj): Linear(in_features=7168, out_features=512, bias=False)
        (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
        (o_a_proj): DeepseekV4GroupedLinear(in_features=4096, out_features=16384, bias=False)
        (o_b_proj): Linear(in_features=16384, out_features=7168, bias=False)
        (compressor): DeepseekV4CSACompressor(
          (kv_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (gate_proj): Linear(in_features=7168, out_features=1024, bias=False)
          (kv_norm): DeepseekV4RMSNorm((512,), eps=1e-06)
          (rotary_emb): DeepseekV4RotaryEmbedding()
          (indexer): DeepseekV4Indexer(
            (kv_proj): Linear(in_features=7168, out_features=256, bias=False)
            (gate_proj): Linear(in_features=7168, out_features=256, bias=False)
            (kv_norm): DeepseekV4RMSNorm((128,), eps=1e-06)
            (q_b_proj): Linear(in_features=1536, out_features=8192, bias=False)
            (rotary_emb): DeepseekV4RotaryEmbedding()
            (scorer): DeepseekV4IndexerScorer(
              (weights_proj): Linear(in_features=7168, out_features=64, bias=False)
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
          (gate_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (up_proj): Linear(in_features=7168, out_features=3072, bias=False)
          (down_proj): Linear(in_features=3072, out_features=7168, bias=False)
          (act_fn): SiLUActivation()
        )
      )
      (input_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (post_attention_layernorm): DeepseekV4RMSNorm((7168,), eps=1e-06)
      (attn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
      (ffn_hc): DeepseekV4HyperConnection(
        (input_norm): DeepseekV4UnweightedRMSNorm()
      )
    )
  )
  (norm): DeepseekV4RMSNorm((7168,), eps=1e-06)
  (rotary_emb): DeepseekV4RotaryEmbedding()
  (hc_head): DeepseekV4HyperHead(
    (input_norm): DeepseekV4UnweightedRMSNorm()
  )
)
```

# 权重统计

- **权重文件**: 66 个 `safetensors` 文件
- **文件总大小**: 831.43 GB
- **权重张量数**: 149,782
- **参数总量**: 889,484,881,098
- **张量累计大小**: 831.42 GB
- **压缩**: 149782 → 101 行

<details><summary>详细权重列表</summary>

| 权重名称 | 形状 | 数据类型 | 大小 | 文件 |
| --- | --- | --- | --- | --- |
| `embed.weight` | `[129280, 7168]` | `torch.bfloat16` | 1.73 GB | model-00001-of-00066.safetensors |
| `hc_head_base` | `[4]` | `torch.float32` | 16.00 B | model-00063-of-00066.safetensors |
| `hc_head_fn` | `[4, 28672]` | `torch.float32` | 448.00 KB | model-00063-of-00066.safetensors |
| `hc_head_scale` | `[1]` | `torch.float32` | 4.00 B | model-00063-of-00066.safetensors |
| `head.weight` | `[129280, 7168]` | `torch.bfloat16` | 1.73 GB | model-00063-of-00066.safetensors |
| `layers.0-1,3,5,...,57,59.attn.compressor.ape` (×31 layers) | `[128, 512]` | `torch.float32` | 7.75 MB | Multi Files |
| `layers.0-1,3,5,...,57,59.attn.compressor.wgate.weight` (×31 layers) | `[512, 7168]` | `torch.bfloat16` | 217.00 MB | Multi Files |
| `layers.0-1,3,5,...,57,59.attn.compressor.wkv.weight` (×31 layers) | `[512, 7168]` | `torch.bfloat16` | 217.00 MB | Multi Files |
| `layers.0-2.ffn.gate.tid2eid` (×3 layers) | `[129280, 6]` | `torch.int64` | 17.75 MB | Multi Files |
| `layers.0-60.attn.attn_sink` (×61 layers) | `[128]` | `torch.float32` | 30.50 KB | Multi Files |
| `layers.0-60.attn.compressor.norm.weight` (×61 layers) | `[512]` | `torch.bfloat16` | 61.00 KB | Multi Files |
| `layers.0-60.attn.kv_norm.weight` (×61 layers) | `[512]` | `torch.bfloat16` | 61.00 KB | Multi Files |
| `layers.0-60.attn.q_norm.weight` (×61 layers) | `[1536]` | `torch.bfloat16` | 183.00 KB | Multi Files |
| `layers.0-60.attn.wkv.scale` (×61 layers) | `[4, 56]` | `torch.float8_e8m0fnu` | 13.34 KB | Multi Files |
| `layers.0-60.attn.wkv.weight` (×61 layers) | `[512, 7168]` | `torch.float8_e4m3fn` | 213.50 MB | Multi Files |
| `layers.0-60.attn.wo_a.scale` (×61 layers) | `[128, 32]` | `torch.float8_e8m0fnu` | 244.00 KB | Multi Files |
| `layers.0-60.attn.wo_a.weight` (×61 layers) | `[16384, 4096]` | `torch.float8_e4m3fn` | 3.81 GB | Multi Files |
| `layers.0-60.attn.wo_b.scale` (×61 layers) | `[56, 128]` | `torch.float8_e8m0fnu` | 427.00 KB | Multi Files |
| `layers.0-60.attn.wo_b.weight` (×61 layers) | `[7168, 16384]` | `torch.float8_e4m3fn` | 6.67 GB | Multi Files |
| `layers.0-60.attn.wq_a.scale` (×61 layers) | `[12, 56]` | `torch.float8_e8m0fnu` | 40.03 KB | Multi Files |
| `layers.0-60.attn.wq_a.weight` (×61 layers) | `[1536, 7168]` | `torch.float8_e4m3fn` | 640.50 MB | Multi Files |
| `layers.0-60.attn.wq_b.scale` (×61 layers) | `[512, 12]` | `torch.float8_e8m0fnu` | 366.00 KB | Multi Files |
| `layers.0-60.attn.wq_b.weight` (×61 layers) | `[65536, 1536]` | `torch.float8_e4m3fn` | 5.72 GB | Multi Files |
| `layers.0-60.attn_norm.weight` (×61 layers) | `[7168]` | `torch.bfloat16` | 854.00 KB | Multi Files |
| `layers.0-60.ffn.experts.0-383.w1.scale` (×61 layers, ×384 experts) | `[3072, 224]` | `torch.float8_e8m0fnu` | 15.01 GB | Multi Files |
| `layers.0-60.ffn.experts.0-383.w1.weight` (×61 layers, ×384 experts) | `[3072, 3584]` | `torch.int8` | 240.19 GB | Multi Files |
| `layers.0-60.ffn.experts.0-383.w2.scale` (×61 layers, ×384 experts) | `[7168, 96]` | `torch.float8_e8m0fnu` | 15.01 GB | Multi Files |
| `layers.0-60.ffn.experts.0-383.w2.weight` (×61 layers, ×384 experts) | `[7168, 1536]` | `torch.int8` | 240.19 GB | Multi Files |
| `layers.0-60.ffn.experts.0-383.w3.scale` (×61 layers, ×384 experts) | `[3072, 224]` | `torch.float8_e8m0fnu` | 15.01 GB | Multi Files |
| `layers.0-60.ffn.experts.0-383.w3.weight` (×61 layers, ×384 experts) | `[3072, 3584]` | `torch.int8` | 240.19 GB | Multi Files |
| `layers.0-60.ffn.gate.weight` (×61 layers) | `[384, 7168]` | `torch.bfloat16` | 320.25 MB | Multi Files |
| `layers.0-60.ffn.shared_experts.w1.scale` (×61 layers) | `[24, 56]` | `torch.float8_e8m0fnu` | 80.06 KB | Multi Files |
| `layers.0-60.ffn.shared_experts.w1.weight` (×61 layers) | `[3072, 7168]` | `torch.float8_e4m3fn` | 1.25 GB | Multi Files |
| `layers.0-60.ffn.shared_experts.w2.scale` (×61 layers) | `[56, 24]` | `torch.float8_e8m0fnu` | 80.06 KB | Multi Files |
| `layers.0-60.ffn.shared_experts.w2.weight` (×61 layers) | `[7168, 3072]` | `torch.float8_e4m3fn` | 1.25 GB | Multi Files |
| `layers.0-60.ffn.shared_experts.w3.scale` (×61 layers) | `[24, 56]` | `torch.float8_e8m0fnu` | 80.06 KB | Multi Files |
| `layers.0-60.ffn.shared_experts.w3.weight` (×61 layers) | `[3072, 7168]` | `torch.float8_e4m3fn` | 1.25 GB | Multi Files |
| `layers.0-60.ffn_norm.weight` (×61 layers) | `[7168]` | `torch.bfloat16` | 854.00 KB | Multi Files |
| `layers.0-60.hc_attn_base` (×61 layers) | `[24]` | `torch.float32` | 5.72 KB | Multi Files |
| `layers.0-60.hc_attn_fn` (×61 layers) | `[24, 28672]` | `torch.float32` | 160.12 MB | Multi Files |
| `layers.0-60.hc_attn_scale` (×61 layers) | `[3]` | `torch.float32` | 732.00 B | Multi Files |
| `layers.0-60.hc_ffn_base` (×61 layers) | `[24]` | `torch.float32` | 5.72 KB | Multi Files |
| `layers.0-60.hc_ffn_fn` (×61 layers) | `[24, 28672]` | `torch.float32` | 160.12 MB | Multi Files |
| `layers.0-60.hc_ffn_scale` (×61 layers) | `[3]` | `torch.float32` | 732.00 B | Multi Files |
| `layers.2,4,...,58,60.attn.compressor.ape` (×30 layers) | `[4, 1024]` | `torch.float32` | 480.00 KB | Multi Files |
| `layers.2,4,...,58,60.attn.compressor.wgate.weight` (×30 layers) | `[1024, 7168]` | `torch.bfloat16` | 420.00 MB | Multi Files |
| `layers.2,4,...,58,60.attn.compressor.wkv.weight` (×30 layers) | `[1024, 7168]` | `torch.bfloat16` | 420.00 MB | Multi Files |
| `layers.2,4,...,58,60.attn.indexer.compressor.ape` (×30 layers) | `[4, 256]` | `torch.float32` | 120.00 KB | Multi Files |
| `layers.2,4,...,58,60.attn.indexer.compressor.norm.weight` (×30 layers) | `[128]` | `torch.bfloat16` | 7.50 KB | Multi Files |
| `layers.2,4,...,58,60.attn.indexer.compressor.wgate.weight` (×30 layers) | `[256, 7168]` | `torch.bfloat16` | 105.00 MB | Multi Files |
| `layers.2,4,...,58,60.attn.indexer.compressor.wkv.weight` (×30 layers) | `[256, 7168]` | `torch.bfloat16` | 105.00 MB | Multi Files |
| `layers.2,4,...,58,60.attn.indexer.weights_proj.weight` (×30 layers) | `[64, 7168]` | `torch.bfloat16` | 26.25 MB | Multi Files |
| `layers.2,4,...,58,60.attn.indexer.wq_b.scale` (×30 layers) | `[64, 12]` | `torch.float8_e8m0fnu` | 22.50 KB | Multi Files |
| `layers.2,4,...,58,60.attn.indexer.wq_b.weight` (×30 layers) | `[8192, 1536]` | `torch.float8_e4m3fn` | 360.00 MB | Multi Files |
| `layers.3-60.ffn.gate.bias` (×58 layers) | `[384]` | `torch.float32` | 87.00 KB | Multi Files |
| `mtp.0-2.attn.attn_sink` (×3 mtp) | `[128]` | `torch.float32` | 1.50 KB | Multi Files |
| `mtp.0-2.attn.kv_norm.weight` (×3 mtp) | `[512]` | `torch.bfloat16` | 3.00 KB | Multi Files |
| `mtp.0-2.attn.q_norm.weight` (×3 mtp) | `[1536]` | `torch.bfloat16` | 9.00 KB | Multi Files |
| `mtp.0-2.attn.wkv.scale` (×3 mtp) | `[4, 56]` | `torch.float8_e8m0fnu` | 672.00 B | Multi Files |
| `mtp.0-2.attn.wkv.weight` (×3 mtp) | `[512, 7168]` | `torch.float8_e4m3fn` | 10.50 MB | Multi Files |
| `mtp.0-2.attn.wo_a.scale` (×3 mtp) | `[128, 32]` | `torch.float8_e8m0fnu` | 12.00 KB | Multi Files |
| `mtp.0-2.attn.wo_a.weight` (×3 mtp) | `[16384, 4096]` | `torch.float8_e4m3fn` | 192.00 MB | Multi Files |
| `mtp.0-2.attn.wo_b.scale` (×3 mtp) | `[56, 128]` | `torch.float8_e8m0fnu` | 21.00 KB | Multi Files |
| `mtp.0-2.attn.wo_b.weight` (×3 mtp) | `[7168, 16384]` | `torch.float8_e4m3fn` | 336.00 MB | Multi Files |
| `mtp.0-2.attn.wq_a.scale` (×3 mtp) | `[12, 56]` | `torch.float8_e8m0fnu` | 1.97 KB | Multi Files |
| `mtp.0-2.attn.wq_a.weight` (×3 mtp) | `[1536, 7168]` | `torch.float8_e4m3fn` | 31.50 MB | Multi Files |
| `mtp.0-2.attn.wq_b.scale` (×3 mtp) | `[512, 12]` | `torch.float8_e8m0fnu` | 18.00 KB | Multi Files |
| `mtp.0-2.attn.wq_b.weight` (×3 mtp) | `[65536, 1536]` | `torch.float8_e4m3fn` | 288.00 MB | Multi Files |
| `mtp.0-2.attn_norm.weight` (×3 mtp) | `[7168]` | `torch.bfloat16` | 42.00 KB | Multi Files |
| `mtp.0-2.ffn.experts.0-383.w1.scale` (×3 mtp, ×384 experts) | `[3072, 224]` | `torch.float8_e8m0fnu` | 756.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-383.w1.weight` (×3 mtp, ×384 experts) | `[3072, 3584]` | `torch.int8` | 11.81 GB | Multi Files |
| `mtp.0-2.ffn.experts.0-383.w2.scale` (×3 mtp, ×384 experts) | `[7168, 96]` | `torch.float8_e8m0fnu` | 756.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-383.w2.weight` (×3 mtp, ×384 experts) | `[7168, 1536]` | `torch.int8` | 11.81 GB | Multi Files |
| `mtp.0-2.ffn.experts.0-383.w3.scale` (×3 mtp, ×384 experts) | `[3072, 224]` | `torch.float8_e8m0fnu` | 756.00 MB | Multi Files |
| `mtp.0-2.ffn.experts.0-383.w3.weight` (×3 mtp, ×384 experts) | `[3072, 3584]` | `torch.int8` | 11.81 GB | Multi Files |
| `mtp.0-2.ffn.gate.bias` (×3 mtp) | `[384]` | `torch.float32` | 4.50 KB | Multi Files |
| `mtp.0-2.ffn.gate.weight` (×3 mtp) | `[384, 7168]` | `torch.bfloat16` | 15.75 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w1.scale` (×3 mtp) | `[24, 56]` | `torch.float8_e8m0fnu` | 3.94 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w1.weight` (×3 mtp) | `[3072, 7168]` | `torch.float8_e4m3fn` | 63.00 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w2.scale` (×3 mtp) | `[56, 24]` | `torch.float8_e8m0fnu` | 3.94 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w2.weight` (×3 mtp) | `[7168, 3072]` | `torch.float8_e4m3fn` | 63.00 MB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w3.scale` (×3 mtp) | `[24, 56]` | `torch.float8_e8m0fnu` | 3.94 KB | Multi Files |
| `mtp.0-2.ffn.shared_experts.w3.weight` (×3 mtp) | `[3072, 7168]` | `torch.float8_e4m3fn` | 63.00 MB | Multi Files |
| `mtp.0-2.ffn_norm.weight` (×3 mtp) | `[7168]` | `torch.bfloat16` | 42.00 KB | Multi Files |
| `mtp.0-2.hc_attn_base` (×3 mtp) | `[24]` | `torch.float32` | 288.00 B | Multi Files |
| `mtp.0-2.hc_attn_fn` (×3 mtp) | `[24, 28672]` | `torch.float32` | 7.88 MB | Multi Files |
| `mtp.0-2.hc_attn_scale` (×3 mtp) | `[3]` | `torch.float32` | 36.00 B | Multi Files |
| `mtp.0-2.hc_ffn_base` (×3 mtp) | `[24]` | `torch.float32` | 288.00 B | Multi Files |
| `mtp.0-2.hc_ffn_fn` (×3 mtp) | `[24, 28672]` | `torch.float32` | 7.88 MB | Multi Files |
| `mtp.0-2.hc_ffn_scale` (×3 mtp) | `[3]` | `torch.float32` | 36.00 B | Multi Files |
| `mtp.0.main_norm.weight` | `[7168]` | `torch.bfloat16` | 14.00 KB | model-00064-of-00066.safetensors |
| `mtp.0.main_proj.scale` | `[56, 168]` | `torch.float8_e8m0fnu` | 9.19 KB | model-00064-of-00066.safetensors |
| `mtp.0.main_proj.weight` | `[7168, 21504]` | `torch.float8_e4m3fn` | 147.00 MB | model-00064-of-00066.safetensors |
| `mtp.2.confidence_head.proj.weight` | `[1, 7680]` | `torch.bfloat16` | 15.00 KB | model-00066-of-00066.safetensors |
| `mtp.2.hc_head_base` | `[4]` | `torch.float32` | 16.00 B | model-00066-of-00066.safetensors |
| `mtp.2.hc_head_fn` | `[4, 28672]` | `torch.float32` | 448.00 KB | model-00066-of-00066.safetensors |
| `mtp.2.hc_head_scale` | `[1]` | `torch.float32` | 4.00 B | model-00066-of-00066.safetensors |
| `mtp.2.markov_head.markov_w1.weight` | `[129280, 512]` | `torch.bfloat16` | 126.25 MB | model-00066-of-00066.safetensors |
| `mtp.2.markov_head.markov_w2.weight` | `[129280, 512]` | `torch.bfloat16` | 126.25 MB | model-00066-of-00066.safetensors |
| `mtp.2.norm.weight` | `[7168]` | `torch.bfloat16` | 14.00 KB | model-00066-of-00066.safetensors |
| `norm.weight` | `[7168]` | `torch.bfloat16` | 14.00 KB | model-00063-of-00066.safetensors |

</details>

