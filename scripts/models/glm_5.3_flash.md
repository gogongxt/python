# 模型信息报告

- **模型路径**: `/nfs/ofs-luban-data/model/ZhipuAI/GLM-5.3-Flash`

# 模型配置

<details><summary>原始 config.json</summary>

`/nfs/ofs-luban-data/model/ZhipuAI/GLM-5.3-Flash/config.json`

```json

{
  "architectures": [
    "Glm5NextForConditionalGeneration"
  ],
  "text_config": {
    "attention_bias": false,
    "attention_dropout": 0.0,
    "dtype": "bfloat16",
    "eos_token_id": [
      154820,
      154827,
      154829
    ],
    "first_k_dense_replace": 3,
    "hc_eps": 1e-06,
    "hc_mult": 4,
    "hc_sinkhorn_iters": 20,
    "head_dim": 0,
    "hidden_act": "silu",
    "hidden_size": 4096,
    "index_head_dim": 128,
    "index_kpool": 4,
    "index_kpool_always_select_tail": true,
    "index_kpool_compress": true,
    "index_n_heads": 32,
    "index_topk": 2048,
    "index_share_for_mtp_iteration": true,
    "indexer_rope_interleave": true,
    "indexer_types": [
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full"
    ],
    "initializer_range": 0.02,
    "intermediate_size": 12288,
    "kv_lora_rank": 512,
    "layer_types": [
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention"
    ],
    "linear_attn_config": {
      "num_heads": 64,
      "gate_lower_bound": -5.0,
      "head_dim": 128,
      "short_conv_kernel_size": 4,
      "kda_layers": [
        0,
        1,
        2,
        4,
        5,
        6,
        8,
        9,
        10,
        12,
        13,
        14,
        16,
        17,
        18,
        20,
        21,
        22,
        24,
        25,
        26,
        28,
        29,
        30,
        32,
        33,
        34,
        36,
        37,
        38,
        40,
        41,
        42,
        44
      ],
      "full_attn_layers": [
        3,
        7,
        11,
        15,
        19,
        23,
        27,
        31,
        35,
        39,
        43
      ]
    },
    "max_position_embeddings": 1048576,
    "mhc": true,
    "mla_use_nope": true,
    "mlp_layer_types": [
      "dense",
      "dense",
      "dense",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse"
    ],
    "model_type": "glm5_next_text",
    "moe_intermediate_size": 2048,
    "moe_router_dtype": "float32",
    "n_group": 1,
    "n_routed_experts": 288,
    "n_shared_experts": 1,
    "norm_topk_prob": true,
    "num_attention_heads": 64,
    "num_experts_per_tok": 8,
    "num_hidden_layers": 45,
    "num_key_value_heads": 64,
    "num_nextn_predict_layers": 1,
    "output_router_logits": false,
    "pad_token_id": 154820,
    "q_lora_rank": 1536,
    "qk_head_dim": 256,
    "qk_nope_head_dim": 256,
    "qk_rope_head_dim": 0,
    "rms_norm_eps": 1e-05,
    "routed_scaling_factor": 2.5,
    "router_aux_loss_coef": 0.001,
    "scoring_func": "sigmoid",
    "swiglu_limit": 10.0,
    "tie_word_embeddings": false,
    "topk_group": 1,
    "topk_method": "noaux_tc",
    "use_cache": true,
    "v_head_dim": 256,
    "vocab_size": 154880
  },
  "vision_config": {
    "attention_bias": true,
    "attention_dropout": 0.0,
    "depth": 24,
    "hidden_act": "silu",
    "hidden_size": 1024,
    "image_size": 448,
    "in_channels": 3,
    "initializer_range": 0.02,
    "intermediate_size": 4096,
    "model_type": "glm5_next_vision",
    "num_heads": 16,
    "out_hidden_size": 4096,
    "patch_size": 14,
    "projection_intermediate_size": 10240,
    "rms_norm_eps": 1e-05,
    "spatial_merge_size": 2,
    "swiglu_limit": 10.0,
    "temporal_patch_size": 2
  },
  "image_token_id": 154854,
  "video_token_id": 154855,
  "image_start_token_id": 154830,
  "image_end_token_id": 154831,
  "video_start_token_id": 154832,
  "video_end_token_id": 154833,
  "tie_word_embeddings": false,
  "model_type": "glm5_next",
  "transformers_version": "5.16.0",
  "quantization_config": {
    "activation_scheme": "dynamic",
    "fmt": "e4m3",
    "modules_to_not_convert": [
      "attn_mha",
      "attn_mqa",
      "dt_bias",
      "hyper_connection",
      "lm_head",
      "mapping_proj",
      "model.embed_tokens",
      "model.layers.0.hc_attn_base",
      "model.layers.0.hc_attn_fn",
      "model.layers.0.hc_attn_scale",
      "model.layers.0.hc_ffn_base",
      "model.layers.0.hc_ffn_fn",
      "model.layers.0.hc_ffn_scale",
      "model.layers.0.input_layernorm",
      "model.layers.0.post_attention_layernorm",
      "model.layers.0.self_attn.A_log",
      "model.layers.0.self_attn.b_proj",
      "model.layers.0.self_attn.dt_bias",
      "model.layers.0.self_attn.f_a_proj",
      "model.layers.0.self_attn.f_b_proj",
      "model.layers.0.self_attn.fused_qkvbfg_a_proj",
      "model.layers.0.self_attn.g_a_proj",
      "model.layers.0.self_attn.g_b_proj",
      "model.layers.0.self_attn.k_conv1d",
      "model.layers.0.self_attn.k_proj",
      "model.layers.0.self_attn.o_norm",
      "model.layers.0.self_attn.o_proj",
      "model.layers.0.self_attn.q_conv1d",
      "model.layers.0.self_attn.q_proj",
      "model.layers.0.self_attn.qkv_proj",
      "model.layers.0.self_attn.v_conv1d",
      "model.layers.0.self_attn.v_proj",
      "model.layers.1.hc_attn_base",
      "model.layers.1.hc_attn_fn",
      "model.layers.1.hc_attn_scale",
      "model.layers.1.hc_ffn_base",
      "model.layers.1.hc_ffn_fn",
      "model.layers.1.hc_ffn_scale",
      "model.layers.1.input_layernorm",
      "model.layers.1.post_attention_layernorm",
      "model.layers.1.self_attn.A_log",
      "model.layers.1.self_attn.b_proj",
      "model.layers.1.self_attn.dt_bias",
      "model.layers.1.self_attn.f_a_proj",
      "model.layers.1.self_attn.f_b_proj",
      "model.layers.1.self_attn.fused_qkvbfg_a_proj",
      "model.layers.1.self_attn.g_a_proj",
      "model.layers.1.self_attn.g_b_proj",
      "model.layers.1.self_attn.k_conv1d",
      "model.layers.1.self_attn.k_proj",
      "model.layers.1.self_attn.o_norm",
      "model.layers.1.self_attn.o_proj",
      "model.layers.1.self_attn.q_conv1d",
      "model.layers.1.self_attn.q_proj",
      "model.layers.1.self_attn.qkv_proj",
      "model.layers.1.self_attn.v_conv1d",
      "model.layers.1.self_attn.v_proj",
      "model.layers.10.hc_attn_base",
      "model.layers.10.hc_attn_fn",
      "model.layers.10.hc_attn_scale",
      "model.layers.10.hc_ffn_base",
      "model.layers.10.hc_ffn_fn",
      "model.layers.10.hc_ffn_scale",
      "model.layers.10.input_layernorm",
      "model.layers.10.mlp.gate",
      "model.layers.10.mlp.gate.e_score_correction_bias",
      "model.layers.10.post_attention_layernorm",
      "model.layers.10.self_attn.A_log",
      "model.layers.10.self_attn.b_proj",
      "model.layers.10.self_attn.dt_bias",
      "model.layers.10.self_attn.f_a_proj",
      "model.layers.10.self_attn.f_b_proj",
      "model.layers.10.self_attn.fused_qkvbfg_a_proj",
      "model.layers.10.self_attn.g_a_proj",
      "model.layers.10.self_attn.g_b_proj",
      "model.layers.10.self_attn.k_conv1d",
      "model.layers.10.self_attn.k_proj",
      "model.layers.10.self_attn.o_norm",
      "model.layers.10.self_attn.o_proj",
      "model.layers.10.self_attn.q_conv1d",
      "model.layers.10.self_attn.q_proj",
      "model.layers.10.self_attn.qkv_proj",
      "model.layers.10.self_attn.v_conv1d",
      "model.layers.10.self_attn.v_proj",
      "model.layers.11.hc_attn_base",
      "model.layers.11.hc_attn_fn",
      "model.layers.11.hc_attn_scale",
      "model.layers.11.hc_ffn_base",
      "model.layers.11.hc_ffn_fn",
      "model.layers.11.hc_ffn_scale",
      "model.layers.11.input_layernorm",
      "model.layers.11.mlp.gate",
      "model.layers.11.mlp.gate.e_score_correction_bias",
      "model.layers.11.post_attention_layernorm",
      "model.layers.11.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.11.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.11.self_attn.indexer.k_norm",
      "model.layers.11.self_attn.indexer.k_norm.bias",
      "model.layers.11.self_attn.indexer.weights_proj",
      "model.layers.11.self_attn.indexer.wk",
      "model.layers.11.self_attn.indexer.wq_b",
      "model.layers.11.self_attn.kv_a_layernorm",
      "model.layers.11.self_attn.kv_b_proj",
      "model.layers.11.self_attn.q_a_layernorm",
      "model.layers.12.hc_attn_base",
      "model.layers.12.hc_attn_fn",
      "model.layers.12.hc_attn_scale",
      "model.layers.12.hc_ffn_base",
      "model.layers.12.hc_ffn_fn",
      "model.layers.12.hc_ffn_scale",
      "model.layers.12.input_layernorm",
      "model.layers.12.mlp.gate",
      "model.layers.12.mlp.gate.e_score_correction_bias",
      "model.layers.12.post_attention_layernorm",
      "model.layers.12.self_attn.A_log",
      "model.layers.12.self_attn.b_proj",
      "model.layers.12.self_attn.dt_bias",
      "model.layers.12.self_attn.f_a_proj",
      "model.layers.12.self_attn.f_b_proj",
      "model.layers.12.self_attn.fused_qkvbfg_a_proj",
      "model.layers.12.self_attn.g_a_proj",
      "model.layers.12.self_attn.g_b_proj",
      "model.layers.12.self_attn.k_conv1d",
      "model.layers.12.self_attn.k_proj",
      "model.layers.12.self_attn.o_norm",
      "model.layers.12.self_attn.o_proj",
      "model.layers.12.self_attn.q_conv1d",
      "model.layers.12.self_attn.q_proj",
      "model.layers.12.self_attn.qkv_proj",
      "model.layers.12.self_attn.v_conv1d",
      "model.layers.12.self_attn.v_proj",
      "model.layers.13.hc_attn_base",
      "model.layers.13.hc_attn_fn",
      "model.layers.13.hc_attn_scale",
      "model.layers.13.hc_ffn_base",
      "model.layers.13.hc_ffn_fn",
      "model.layers.13.hc_ffn_scale",
      "model.layers.13.input_layernorm",
      "model.layers.13.mlp.gate",
      "model.layers.13.mlp.gate.e_score_correction_bias",
      "model.layers.13.post_attention_layernorm",
      "model.layers.13.self_attn.A_log",
      "model.layers.13.self_attn.b_proj",
      "model.layers.13.self_attn.dt_bias",
      "model.layers.13.self_attn.f_a_proj",
      "model.layers.13.self_attn.f_b_proj",
      "model.layers.13.self_attn.fused_qkvbfg_a_proj",
      "model.layers.13.self_attn.g_a_proj",
      "model.layers.13.self_attn.g_b_proj",
      "model.layers.13.self_attn.k_conv1d",
      "model.layers.13.self_attn.k_proj",
      "model.layers.13.self_attn.o_norm",
      "model.layers.13.self_attn.o_proj",
      "model.layers.13.self_attn.q_conv1d",
      "model.layers.13.self_attn.q_proj",
      "model.layers.13.self_attn.qkv_proj",
      "model.layers.13.self_attn.v_conv1d",
      "model.layers.13.self_attn.v_proj",
      "model.layers.14.hc_attn_base",
      "model.layers.14.hc_attn_fn",
      "model.layers.14.hc_attn_scale",
      "model.layers.14.hc_ffn_base",
      "model.layers.14.hc_ffn_fn",
      "model.layers.14.hc_ffn_scale",
      "model.layers.14.input_layernorm",
      "model.layers.14.mlp.gate",
      "model.layers.14.mlp.gate.e_score_correction_bias",
      "model.layers.14.post_attention_layernorm",
      "model.layers.14.self_attn.A_log",
      "model.layers.14.self_attn.b_proj",
      "model.layers.14.self_attn.dt_bias",
      "model.layers.14.self_attn.f_a_proj",
      "model.layers.14.self_attn.f_b_proj",
      "model.layers.14.self_attn.fused_qkvbfg_a_proj",
      "model.layers.14.self_attn.g_a_proj",
      "model.layers.14.self_attn.g_b_proj",
      "model.layers.14.self_attn.k_conv1d",
      "model.layers.14.self_attn.k_proj",
      "model.layers.14.self_attn.o_norm",
      "model.layers.14.self_attn.o_proj",
      "model.layers.14.self_attn.q_conv1d",
      "model.layers.14.self_attn.q_proj",
      "model.layers.14.self_attn.qkv_proj",
      "model.layers.14.self_attn.v_conv1d",
      "model.layers.14.self_attn.v_proj",
      "model.layers.15.hc_attn_base",
      "model.layers.15.hc_attn_fn",
      "model.layers.15.hc_attn_scale",
      "model.layers.15.hc_ffn_base",
      "model.layers.15.hc_ffn_fn",
      "model.layers.15.hc_ffn_scale",
      "model.layers.15.input_layernorm",
      "model.layers.15.mlp.gate",
      "model.layers.15.mlp.gate.e_score_correction_bias",
      "model.layers.15.post_attention_layernorm",
      "model.layers.15.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.15.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.15.self_attn.indexer.k_norm",
      "model.layers.15.self_attn.indexer.k_norm.bias",
      "model.layers.15.self_attn.indexer.weights_proj",
      "model.layers.15.self_attn.indexer.wk",
      "model.layers.15.self_attn.indexer.wq_b",
      "model.layers.15.self_attn.kv_a_layernorm",
      "model.layers.15.self_attn.kv_b_proj",
      "model.layers.15.self_attn.q_a_layernorm",
      "model.layers.16.hc_attn_base",
      "model.layers.16.hc_attn_fn",
      "model.layers.16.hc_attn_scale",
      "model.layers.16.hc_ffn_base",
      "model.layers.16.hc_ffn_fn",
      "model.layers.16.hc_ffn_scale",
      "model.layers.16.input_layernorm",
      "model.layers.16.mlp.gate",
      "model.layers.16.mlp.gate.e_score_correction_bias",
      "model.layers.16.post_attention_layernorm",
      "model.layers.16.self_attn.A_log",
      "model.layers.16.self_attn.b_proj",
      "model.layers.16.self_attn.dt_bias",
      "model.layers.16.self_attn.f_a_proj",
      "model.layers.16.self_attn.f_b_proj",
      "model.layers.16.self_attn.fused_qkvbfg_a_proj",
      "model.layers.16.self_attn.g_a_proj",
      "model.layers.16.self_attn.g_b_proj",
      "model.layers.16.self_attn.k_conv1d",
      "model.layers.16.self_attn.k_proj",
      "model.layers.16.self_attn.o_norm",
      "model.layers.16.self_attn.o_proj",
      "model.layers.16.self_attn.q_conv1d",
      "model.layers.16.self_attn.q_proj",
      "model.layers.16.self_attn.qkv_proj",
      "model.layers.16.self_attn.v_conv1d",
      "model.layers.16.self_attn.v_proj",
      "model.layers.17.hc_attn_base",
      "model.layers.17.hc_attn_fn",
      "model.layers.17.hc_attn_scale",
      "model.layers.17.hc_ffn_base",
      "model.layers.17.hc_ffn_fn",
      "model.layers.17.hc_ffn_scale",
      "model.layers.17.input_layernorm",
      "model.layers.17.mlp.gate",
      "model.layers.17.mlp.gate.e_score_correction_bias",
      "model.layers.17.post_attention_layernorm",
      "model.layers.17.self_attn.A_log",
      "model.layers.17.self_attn.b_proj",
      "model.layers.17.self_attn.dt_bias",
      "model.layers.17.self_attn.f_a_proj",
      "model.layers.17.self_attn.f_b_proj",
      "model.layers.17.self_attn.fused_qkvbfg_a_proj",
      "model.layers.17.self_attn.g_a_proj",
      "model.layers.17.self_attn.g_b_proj",
      "model.layers.17.self_attn.k_conv1d",
      "model.layers.17.self_attn.k_proj",
      "model.layers.17.self_attn.o_norm",
      "model.layers.17.self_attn.o_proj",
      "model.layers.17.self_attn.q_conv1d",
      "model.layers.17.self_attn.q_proj",
      "model.layers.17.self_attn.qkv_proj",
      "model.layers.17.self_attn.v_conv1d",
      "model.layers.17.self_attn.v_proj",
      "model.layers.18.hc_attn_base",
      "model.layers.18.hc_attn_fn",
      "model.layers.18.hc_attn_scale",
      "model.layers.18.hc_ffn_base",
      "model.layers.18.hc_ffn_fn",
      "model.layers.18.hc_ffn_scale",
      "model.layers.18.input_layernorm",
      "model.layers.18.mlp.gate",
      "model.layers.18.mlp.gate.e_score_correction_bias",
      "model.layers.18.post_attention_layernorm",
      "model.layers.18.self_attn.A_log",
      "model.layers.18.self_attn.b_proj",
      "model.layers.18.self_attn.dt_bias",
      "model.layers.18.self_attn.f_a_proj",
      "model.layers.18.self_attn.f_b_proj",
      "model.layers.18.self_attn.fused_qkvbfg_a_proj",
      "model.layers.18.self_attn.g_a_proj",
      "model.layers.18.self_attn.g_b_proj",
      "model.layers.18.self_attn.k_conv1d",
      "model.layers.18.self_attn.k_proj",
      "model.layers.18.self_attn.o_norm",
      "model.layers.18.self_attn.o_proj",
      "model.layers.18.self_attn.q_conv1d",
      "model.layers.18.self_attn.q_proj",
      "model.layers.18.self_attn.qkv_proj",
      "model.layers.18.self_attn.v_conv1d",
      "model.layers.18.self_attn.v_proj",
      "model.layers.19.hc_attn_base",
      "model.layers.19.hc_attn_fn",
      "model.layers.19.hc_attn_scale",
      "model.layers.19.hc_ffn_base",
      "model.layers.19.hc_ffn_fn",
      "model.layers.19.hc_ffn_scale",
      "model.layers.19.input_layernorm",
      "model.layers.19.mlp.gate",
      "model.layers.19.mlp.gate.e_score_correction_bias",
      "model.layers.19.post_attention_layernorm",
      "model.layers.19.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.19.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.19.self_attn.indexer.k_norm",
      "model.layers.19.self_attn.indexer.k_norm.bias",
      "model.layers.19.self_attn.indexer.weights_proj",
      "model.layers.19.self_attn.indexer.wk",
      "model.layers.19.self_attn.indexer.wq_b",
      "model.layers.19.self_attn.kv_a_layernorm",
      "model.layers.19.self_attn.kv_b_proj",
      "model.layers.19.self_attn.q_a_layernorm",
      "model.layers.2.hc_attn_base",
      "model.layers.2.hc_attn_fn",
      "model.layers.2.hc_attn_scale",
      "model.layers.2.hc_ffn_base",
      "model.layers.2.hc_ffn_fn",
      "model.layers.2.hc_ffn_scale",
      "model.layers.2.input_layernorm",
      "model.layers.2.post_attention_layernorm",
      "model.layers.2.self_attn.A_log",
      "model.layers.2.self_attn.b_proj",
      "model.layers.2.self_attn.dt_bias",
      "model.layers.2.self_attn.f_a_proj",
      "model.layers.2.self_attn.f_b_proj",
      "model.layers.2.self_attn.fused_qkvbfg_a_proj",
      "model.layers.2.self_attn.g_a_proj",
      "model.layers.2.self_attn.g_b_proj",
      "model.layers.2.self_attn.k_conv1d",
      "model.layers.2.self_attn.k_proj",
      "model.layers.2.self_attn.o_norm",
      "model.layers.2.self_attn.o_proj",
      "model.layers.2.self_attn.q_conv1d",
      "model.layers.2.self_attn.q_proj",
      "model.layers.2.self_attn.qkv_proj",
      "model.layers.2.self_attn.v_conv1d",
      "model.layers.2.self_attn.v_proj",
      "model.layers.20.hc_attn_base",
      "model.layers.20.hc_attn_fn",
      "model.layers.20.hc_attn_scale",
      "model.layers.20.hc_ffn_base",
      "model.layers.20.hc_ffn_fn",
      "model.layers.20.hc_ffn_scale",
      "model.layers.20.input_layernorm",
      "model.layers.20.mlp.gate",
      "model.layers.20.mlp.gate.e_score_correction_bias",
      "model.layers.20.post_attention_layernorm",
      "model.layers.20.self_attn.A_log",
      "model.layers.20.self_attn.b_proj",
      "model.layers.20.self_attn.dt_bias",
      "model.layers.20.self_attn.f_a_proj",
      "model.layers.20.self_attn.f_b_proj",
      "model.layers.20.self_attn.fused_qkvbfg_a_proj",
      "model.layers.20.self_attn.g_a_proj",
      "model.layers.20.self_attn.g_b_proj",
      "model.layers.20.self_attn.k_conv1d",
      "model.layers.20.self_attn.k_proj",
      "model.layers.20.self_attn.o_norm",
      "model.layers.20.self_attn.o_proj",
      "model.layers.20.self_attn.q_conv1d",
      "model.layers.20.self_attn.q_proj",
      "model.layers.20.self_attn.qkv_proj",
      "model.layers.20.self_attn.v_conv1d",
      "model.layers.20.self_attn.v_proj",
      "model.layers.21.hc_attn_base",
      "model.layers.21.hc_attn_fn",
      "model.layers.21.hc_attn_scale",
      "model.layers.21.hc_ffn_base",
      "model.layers.21.hc_ffn_fn",
      "model.layers.21.hc_ffn_scale",
      "model.layers.21.input_layernorm",
      "model.layers.21.mlp.gate",
      "model.layers.21.mlp.gate.e_score_correction_bias",
      "model.layers.21.post_attention_layernorm",
      "model.layers.21.self_attn.A_log",
      "model.layers.21.self_attn.b_proj",
      "model.layers.21.self_attn.dt_bias",
      "model.layers.21.self_attn.f_a_proj",
      "model.layers.21.self_attn.f_b_proj",
      "model.layers.21.self_attn.fused_qkvbfg_a_proj",
      "model.layers.21.self_attn.g_a_proj",
      "model.layers.21.self_attn.g_b_proj",
      "model.layers.21.self_attn.k_conv1d",
      "model.layers.21.self_attn.k_proj",
      "model.layers.21.self_attn.o_norm",
      "model.layers.21.self_attn.o_proj",
      "model.layers.21.self_attn.q_conv1d",
      "model.layers.21.self_attn.q_proj",
      "model.layers.21.self_attn.qkv_proj",
      "model.layers.21.self_attn.v_conv1d",
      "model.layers.21.self_attn.v_proj",
      "model.layers.22.hc_attn_base",
      "model.layers.22.hc_attn_fn",
      "model.layers.22.hc_attn_scale",
      "model.layers.22.hc_ffn_base",
      "model.layers.22.hc_ffn_fn",
      "model.layers.22.hc_ffn_scale",
      "model.layers.22.input_layernorm",
      "model.layers.22.mlp.gate",
      "model.layers.22.mlp.gate.e_score_correction_bias",
      "model.layers.22.post_attention_layernorm",
      "model.layers.22.self_attn.A_log",
      "model.layers.22.self_attn.b_proj",
      "model.layers.22.self_attn.dt_bias",
      "model.layers.22.self_attn.f_a_proj",
      "model.layers.22.self_attn.f_b_proj",
      "model.layers.22.self_attn.fused_qkvbfg_a_proj",
      "model.layers.22.self_attn.g_a_proj",
      "model.layers.22.self_attn.g_b_proj",
      "model.layers.22.self_attn.k_conv1d",
      "model.layers.22.self_attn.k_proj",
      "model.layers.22.self_attn.o_norm",
      "model.layers.22.self_attn.o_proj",
      "model.layers.22.self_attn.q_conv1d",
      "model.layers.22.self_attn.q_proj",
      "model.layers.22.self_attn.qkv_proj",
      "model.layers.22.self_attn.v_conv1d",
      "model.layers.22.self_attn.v_proj",
      "model.layers.23.hc_attn_base",
      "model.layers.23.hc_attn_fn",
      "model.layers.23.hc_attn_scale",
      "model.layers.23.hc_ffn_base",
      "model.layers.23.hc_ffn_fn",
      "model.layers.23.hc_ffn_scale",
      "model.layers.23.input_layernorm",
      "model.layers.23.mlp.gate",
      "model.layers.23.mlp.gate.e_score_correction_bias",
      "model.layers.23.post_attention_layernorm",
      "model.layers.23.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.23.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.23.self_attn.indexer.k_norm",
      "model.layers.23.self_attn.indexer.k_norm.bias",
      "model.layers.23.self_attn.indexer.weights_proj",
      "model.layers.23.self_attn.indexer.wk",
      "model.layers.23.self_attn.indexer.wq_b",
      "model.layers.23.self_attn.kv_a_layernorm",
      "model.layers.23.self_attn.kv_b_proj",
      "model.layers.23.self_attn.q_a_layernorm",
      "model.layers.24.hc_attn_base",
      "model.layers.24.hc_attn_fn",
      "model.layers.24.hc_attn_scale",
      "model.layers.24.hc_ffn_base",
      "model.layers.24.hc_ffn_fn",
      "model.layers.24.hc_ffn_scale",
      "model.layers.24.input_layernorm",
      "model.layers.24.mlp.gate",
      "model.layers.24.mlp.gate.e_score_correction_bias",
      "model.layers.24.post_attention_layernorm",
      "model.layers.24.self_attn.A_log",
      "model.layers.24.self_attn.b_proj",
      "model.layers.24.self_attn.dt_bias",
      "model.layers.24.self_attn.f_a_proj",
      "model.layers.24.self_attn.f_b_proj",
      "model.layers.24.self_attn.fused_qkvbfg_a_proj",
      "model.layers.24.self_attn.g_a_proj",
      "model.layers.24.self_attn.g_b_proj",
      "model.layers.24.self_attn.k_conv1d",
      "model.layers.24.self_attn.k_proj",
      "model.layers.24.self_attn.o_norm",
      "model.layers.24.self_attn.o_proj",
      "model.layers.24.self_attn.q_conv1d",
      "model.layers.24.self_attn.q_proj",
      "model.layers.24.self_attn.qkv_proj",
      "model.layers.24.self_attn.v_conv1d",
      "model.layers.24.self_attn.v_proj",
      "model.layers.25.hc_attn_base",
      "model.layers.25.hc_attn_fn",
      "model.layers.25.hc_attn_scale",
      "model.layers.25.hc_ffn_base",
      "model.layers.25.hc_ffn_fn",
      "model.layers.25.hc_ffn_scale",
      "model.layers.25.input_layernorm",
      "model.layers.25.mlp.gate",
      "model.layers.25.mlp.gate.e_score_correction_bias",
      "model.layers.25.post_attention_layernorm",
      "model.layers.25.self_attn.A_log",
      "model.layers.25.self_attn.b_proj",
      "model.layers.25.self_attn.dt_bias",
      "model.layers.25.self_attn.f_a_proj",
      "model.layers.25.self_attn.f_b_proj",
      "model.layers.25.self_attn.fused_qkvbfg_a_proj",
      "model.layers.25.self_attn.g_a_proj",
      "model.layers.25.self_attn.g_b_proj",
      "model.layers.25.self_attn.k_conv1d",
      "model.layers.25.self_attn.k_proj",
      "model.layers.25.self_attn.o_norm",
      "model.layers.25.self_attn.o_proj",
      "model.layers.25.self_attn.q_conv1d",
      "model.layers.25.self_attn.q_proj",
      "model.layers.25.self_attn.qkv_proj",
      "model.layers.25.self_attn.v_conv1d",
      "model.layers.25.self_attn.v_proj",
      "model.layers.26.hc_attn_base",
      "model.layers.26.hc_attn_fn",
      "model.layers.26.hc_attn_scale",
      "model.layers.26.hc_ffn_base",
      "model.layers.26.hc_ffn_fn",
      "model.layers.26.hc_ffn_scale",
      "model.layers.26.input_layernorm",
      "model.layers.26.mlp.gate",
      "model.layers.26.mlp.gate.e_score_correction_bias",
      "model.layers.26.post_attention_layernorm",
      "model.layers.26.self_attn.A_log",
      "model.layers.26.self_attn.b_proj",
      "model.layers.26.self_attn.dt_bias",
      "model.layers.26.self_attn.f_a_proj",
      "model.layers.26.self_attn.f_b_proj",
      "model.layers.26.self_attn.fused_qkvbfg_a_proj",
      "model.layers.26.self_attn.g_a_proj",
      "model.layers.26.self_attn.g_b_proj",
      "model.layers.26.self_attn.k_conv1d",
      "model.layers.26.self_attn.k_proj",
      "model.layers.26.self_attn.o_norm",
      "model.layers.26.self_attn.o_proj",
      "model.layers.26.self_attn.q_conv1d",
      "model.layers.26.self_attn.q_proj",
      "model.layers.26.self_attn.qkv_proj",
      "model.layers.26.self_attn.v_conv1d",
      "model.layers.26.self_attn.v_proj",
      "model.layers.27.hc_attn_base",
      "model.layers.27.hc_attn_fn",
      "model.layers.27.hc_attn_scale",
      "model.layers.27.hc_ffn_base",
      "model.layers.27.hc_ffn_fn",
      "model.layers.27.hc_ffn_scale",
      "model.layers.27.input_layernorm",
      "model.layers.27.mlp.gate",
      "model.layers.27.mlp.gate.e_score_correction_bias",
      "model.layers.27.post_attention_layernorm",
      "model.layers.27.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.27.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.27.self_attn.indexer.k_norm",
      "model.layers.27.self_attn.indexer.k_norm.bias",
      "model.layers.27.self_attn.indexer.weights_proj",
      "model.layers.27.self_attn.indexer.wk",
      "model.layers.27.self_attn.indexer.wq_b",
      "model.layers.27.self_attn.kv_a_layernorm",
      "model.layers.27.self_attn.kv_b_proj",
      "model.layers.27.self_attn.q_a_layernorm",
      "model.layers.28.hc_attn_base",
      "model.layers.28.hc_attn_fn",
      "model.layers.28.hc_attn_scale",
      "model.layers.28.hc_ffn_base",
      "model.layers.28.hc_ffn_fn",
      "model.layers.28.hc_ffn_scale",
      "model.layers.28.input_layernorm",
      "model.layers.28.mlp.gate",
      "model.layers.28.mlp.gate.e_score_correction_bias",
      "model.layers.28.post_attention_layernorm",
      "model.layers.28.self_attn.A_log",
      "model.layers.28.self_attn.b_proj",
      "model.layers.28.self_attn.dt_bias",
      "model.layers.28.self_attn.f_a_proj",
      "model.layers.28.self_attn.f_b_proj",
      "model.layers.28.self_attn.fused_qkvbfg_a_proj",
      "model.layers.28.self_attn.g_a_proj",
      "model.layers.28.self_attn.g_b_proj",
      "model.layers.28.self_attn.k_conv1d",
      "model.layers.28.self_attn.k_proj",
      "model.layers.28.self_attn.o_norm",
      "model.layers.28.self_attn.o_proj",
      "model.layers.28.self_attn.q_conv1d",
      "model.layers.28.self_attn.q_proj",
      "model.layers.28.self_attn.qkv_proj",
      "model.layers.28.self_attn.v_conv1d",
      "model.layers.28.self_attn.v_proj",
      "model.layers.29.hc_attn_base",
      "model.layers.29.hc_attn_fn",
      "model.layers.29.hc_attn_scale",
      "model.layers.29.hc_ffn_base",
      "model.layers.29.hc_ffn_fn",
      "model.layers.29.hc_ffn_scale",
      "model.layers.29.input_layernorm",
      "model.layers.29.mlp.gate",
      "model.layers.29.mlp.gate.e_score_correction_bias",
      "model.layers.29.post_attention_layernorm",
      "model.layers.29.self_attn.A_log",
      "model.layers.29.self_attn.b_proj",
      "model.layers.29.self_attn.dt_bias",
      "model.layers.29.self_attn.f_a_proj",
      "model.layers.29.self_attn.f_b_proj",
      "model.layers.29.self_attn.fused_qkvbfg_a_proj",
      "model.layers.29.self_attn.g_a_proj",
      "model.layers.29.self_attn.g_b_proj",
      "model.layers.29.self_attn.k_conv1d",
      "model.layers.29.self_attn.k_proj",
      "model.layers.29.self_attn.o_norm",
      "model.layers.29.self_attn.o_proj",
      "model.layers.29.self_attn.q_conv1d",
      "model.layers.29.self_attn.q_proj",
      "model.layers.29.self_attn.qkv_proj",
      "model.layers.29.self_attn.v_conv1d",
      "model.layers.29.self_attn.v_proj",
      "model.layers.3.hc_attn_base",
      "model.layers.3.hc_attn_fn",
      "model.layers.3.hc_attn_scale",
      "model.layers.3.hc_ffn_base",
      "model.layers.3.hc_ffn_fn",
      "model.layers.3.hc_ffn_scale",
      "model.layers.3.input_layernorm",
      "model.layers.3.mlp.gate",
      "model.layers.3.mlp.gate.e_score_correction_bias",
      "model.layers.3.post_attention_layernorm",
      "model.layers.3.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.3.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.3.self_attn.indexer.k_norm",
      "model.layers.3.self_attn.indexer.k_norm.bias",
      "model.layers.3.self_attn.indexer.weights_proj",
      "model.layers.3.self_attn.indexer.wk",
      "model.layers.3.self_attn.indexer.wq_b",
      "model.layers.3.self_attn.kv_a_layernorm",
      "model.layers.3.self_attn.kv_b_proj",
      "model.layers.3.self_attn.q_a_layernorm",
      "model.layers.30.hc_attn_base",
      "model.layers.30.hc_attn_fn",
      "model.layers.30.hc_attn_scale",
      "model.layers.30.hc_ffn_base",
      "model.layers.30.hc_ffn_fn",
      "model.layers.30.hc_ffn_scale",
      "model.layers.30.input_layernorm",
      "model.layers.30.mlp.gate",
      "model.layers.30.mlp.gate.e_score_correction_bias",
      "model.layers.30.post_attention_layernorm",
      "model.layers.30.self_attn.A_log",
      "model.layers.30.self_attn.b_proj",
      "model.layers.30.self_attn.dt_bias",
      "model.layers.30.self_attn.f_a_proj",
      "model.layers.30.self_attn.f_b_proj",
      "model.layers.30.self_attn.fused_qkvbfg_a_proj",
      "model.layers.30.self_attn.g_a_proj",
      "model.layers.30.self_attn.g_b_proj",
      "model.layers.30.self_attn.k_conv1d",
      "model.layers.30.self_attn.k_proj",
      "model.layers.30.self_attn.o_norm",
      "model.layers.30.self_attn.o_proj",
      "model.layers.30.self_attn.q_conv1d",
      "model.layers.30.self_attn.q_proj",
      "model.layers.30.self_attn.qkv_proj",
      "model.layers.30.self_attn.v_conv1d",
      "model.layers.30.self_attn.v_proj",
      "model.layers.31.hc_attn_base",
      "model.layers.31.hc_attn_fn",
      "model.layers.31.hc_attn_scale",
      "model.layers.31.hc_ffn_base",
      "model.layers.31.hc_ffn_fn",
      "model.layers.31.hc_ffn_scale",
      "model.layers.31.input_layernorm",
      "model.layers.31.mlp.gate",
      "model.layers.31.mlp.gate.e_score_correction_bias",
      "model.layers.31.post_attention_layernorm",
      "model.layers.31.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.31.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.31.self_attn.indexer.k_norm",
      "model.layers.31.self_attn.indexer.k_norm.bias",
      "model.layers.31.self_attn.indexer.weights_proj",
      "model.layers.31.self_attn.indexer.wk",
      "model.layers.31.self_attn.indexer.wq_b",
      "model.layers.31.self_attn.kv_a_layernorm",
      "model.layers.31.self_attn.kv_b_proj",
      "model.layers.31.self_attn.q_a_layernorm",
      "model.layers.32.hc_attn_base",
      "model.layers.32.hc_attn_fn",
      "model.layers.32.hc_attn_scale",
      "model.layers.32.hc_ffn_base",
      "model.layers.32.hc_ffn_fn",
      "model.layers.32.hc_ffn_scale",
      "model.layers.32.input_layernorm",
      "model.layers.32.mlp.gate",
      "model.layers.32.mlp.gate.e_score_correction_bias",
      "model.layers.32.post_attention_layernorm",
      "model.layers.32.self_attn.A_log",
      "model.layers.32.self_attn.b_proj",
      "model.layers.32.self_attn.dt_bias",
      "model.layers.32.self_attn.f_a_proj",
      "model.layers.32.self_attn.f_b_proj",
      "model.layers.32.self_attn.fused_qkvbfg_a_proj",
      "model.layers.32.self_attn.g_a_proj",
      "model.layers.32.self_attn.g_b_proj",
      "model.layers.32.self_attn.k_conv1d",
      "model.layers.32.self_attn.k_proj",
      "model.layers.32.self_attn.o_norm",
      "model.layers.32.self_attn.o_proj",
      "model.layers.32.self_attn.q_conv1d",
      "model.layers.32.self_attn.q_proj",
      "model.layers.32.self_attn.qkv_proj",
      "model.layers.32.self_attn.v_conv1d",
      "model.layers.32.self_attn.v_proj",
      "model.layers.33.hc_attn_base",
      "model.layers.33.hc_attn_fn",
      "model.layers.33.hc_attn_scale",
      "model.layers.33.hc_ffn_base",
      "model.layers.33.hc_ffn_fn",
      "model.layers.33.hc_ffn_scale",
      "model.layers.33.input_layernorm",
      "model.layers.33.mlp.gate",
      "model.layers.33.mlp.gate.e_score_correction_bias",
      "model.layers.33.post_attention_layernorm",
      "model.layers.33.self_attn.A_log",
      "model.layers.33.self_attn.b_proj",
      "model.layers.33.self_attn.dt_bias",
      "model.layers.33.self_attn.f_a_proj",
      "model.layers.33.self_attn.f_b_proj",
      "model.layers.33.self_attn.fused_qkvbfg_a_proj",
      "model.layers.33.self_attn.g_a_proj",
      "model.layers.33.self_attn.g_b_proj",
      "model.layers.33.self_attn.k_conv1d",
      "model.layers.33.self_attn.k_proj",
      "model.layers.33.self_attn.o_norm",
      "model.layers.33.self_attn.o_proj",
      "model.layers.33.self_attn.q_conv1d",
      "model.layers.33.self_attn.q_proj",
      "model.layers.33.self_attn.qkv_proj",
      "model.layers.33.self_attn.v_conv1d",
      "model.layers.33.self_attn.v_proj",
      "model.layers.34.hc_attn_base",
      "model.layers.34.hc_attn_fn",
      "model.layers.34.hc_attn_scale",
      "model.layers.34.hc_ffn_base",
      "model.layers.34.hc_ffn_fn",
      "model.layers.34.hc_ffn_scale",
      "model.layers.34.input_layernorm",
      "model.layers.34.mlp.gate",
      "model.layers.34.mlp.gate.e_score_correction_bias",
      "model.layers.34.post_attention_layernorm",
      "model.layers.34.self_attn.A_log",
      "model.layers.34.self_attn.b_proj",
      "model.layers.34.self_attn.dt_bias",
      "model.layers.34.self_attn.f_a_proj",
      "model.layers.34.self_attn.f_b_proj",
      "model.layers.34.self_attn.fused_qkvbfg_a_proj",
      "model.layers.34.self_attn.g_a_proj",
      "model.layers.34.self_attn.g_b_proj",
      "model.layers.34.self_attn.k_conv1d",
      "model.layers.34.self_attn.k_proj",
      "model.layers.34.self_attn.o_norm",
      "model.layers.34.self_attn.o_proj",
      "model.layers.34.self_attn.q_conv1d",
      "model.layers.34.self_attn.q_proj",
      "model.layers.34.self_attn.qkv_proj",
      "model.layers.34.self_attn.v_conv1d",
      "model.layers.34.self_attn.v_proj",
      "model.layers.35.hc_attn_base",
      "model.layers.35.hc_attn_fn",
      "model.layers.35.hc_attn_scale",
      "model.layers.35.hc_ffn_base",
      "model.layers.35.hc_ffn_fn",
      "model.layers.35.hc_ffn_scale",
      "model.layers.35.input_layernorm",
      "model.layers.35.mlp.gate",
      "model.layers.35.mlp.gate.e_score_correction_bias",
      "model.layers.35.post_attention_layernorm",
      "model.layers.35.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.35.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.35.self_attn.indexer.k_norm",
      "model.layers.35.self_attn.indexer.k_norm.bias",
      "model.layers.35.self_attn.indexer.weights_proj",
      "model.layers.35.self_attn.indexer.wk",
      "model.layers.35.self_attn.indexer.wq_b",
      "model.layers.35.self_attn.kv_a_layernorm",
      "model.layers.35.self_attn.kv_b_proj",
      "model.layers.35.self_attn.q_a_layernorm",
      "model.layers.36.hc_attn_base",
      "model.layers.36.hc_attn_fn",
      "model.layers.36.hc_attn_scale",
      "model.layers.36.hc_ffn_base",
      "model.layers.36.hc_ffn_fn",
      "model.layers.36.hc_ffn_scale",
      "model.layers.36.input_layernorm",
      "model.layers.36.mlp.gate",
      "model.layers.36.mlp.gate.e_score_correction_bias",
      "model.layers.36.post_attention_layernorm",
      "model.layers.36.self_attn.A_log",
      "model.layers.36.self_attn.b_proj",
      "model.layers.36.self_attn.dt_bias",
      "model.layers.36.self_attn.f_a_proj",
      "model.layers.36.self_attn.f_b_proj",
      "model.layers.36.self_attn.fused_qkvbfg_a_proj",
      "model.layers.36.self_attn.g_a_proj",
      "model.layers.36.self_attn.g_b_proj",
      "model.layers.36.self_attn.k_conv1d",
      "model.layers.36.self_attn.k_proj",
      "model.layers.36.self_attn.o_norm",
      "model.layers.36.self_attn.o_proj",
      "model.layers.36.self_attn.q_conv1d",
      "model.layers.36.self_attn.q_proj",
      "model.layers.36.self_attn.qkv_proj",
      "model.layers.36.self_attn.v_conv1d",
      "model.layers.36.self_attn.v_proj",
      "model.layers.37.hc_attn_base",
      "model.layers.37.hc_attn_fn",
      "model.layers.37.hc_attn_scale",
      "model.layers.37.hc_ffn_base",
      "model.layers.37.hc_ffn_fn",
      "model.layers.37.hc_ffn_scale",
      "model.layers.37.input_layernorm",
      "model.layers.37.mlp.gate",
      "model.layers.37.mlp.gate.e_score_correction_bias",
      "model.layers.37.post_attention_layernorm",
      "model.layers.37.self_attn.A_log",
      "model.layers.37.self_attn.b_proj",
      "model.layers.37.self_attn.dt_bias",
      "model.layers.37.self_attn.f_a_proj",
      "model.layers.37.self_attn.f_b_proj",
      "model.layers.37.self_attn.fused_qkvbfg_a_proj",
      "model.layers.37.self_attn.g_a_proj",
      "model.layers.37.self_attn.g_b_proj",
      "model.layers.37.self_attn.k_conv1d",
      "model.layers.37.self_attn.k_proj",
      "model.layers.37.self_attn.o_norm",
      "model.layers.37.self_attn.o_proj",
      "model.layers.37.self_attn.q_conv1d",
      "model.layers.37.self_attn.q_proj",
      "model.layers.37.self_attn.qkv_proj",
      "model.layers.37.self_attn.v_conv1d",
      "model.layers.37.self_attn.v_proj",
      "model.layers.38.hc_attn_base",
      "model.layers.38.hc_attn_fn",
      "model.layers.38.hc_attn_scale",
      "model.layers.38.hc_ffn_base",
      "model.layers.38.hc_ffn_fn",
      "model.layers.38.hc_ffn_scale",
      "model.layers.38.input_layernorm",
      "model.layers.38.mlp.gate",
      "model.layers.38.mlp.gate.e_score_correction_bias",
      "model.layers.38.post_attention_layernorm",
      "model.layers.38.self_attn.A_log",
      "model.layers.38.self_attn.b_proj",
      "model.layers.38.self_attn.dt_bias",
      "model.layers.38.self_attn.f_a_proj",
      "model.layers.38.self_attn.f_b_proj",
      "model.layers.38.self_attn.fused_qkvbfg_a_proj",
      "model.layers.38.self_attn.g_a_proj",
      "model.layers.38.self_attn.g_b_proj",
      "model.layers.38.self_attn.k_conv1d",
      "model.layers.38.self_attn.k_proj",
      "model.layers.38.self_attn.o_norm",
      "model.layers.38.self_attn.o_proj",
      "model.layers.38.self_attn.q_conv1d",
      "model.layers.38.self_attn.q_proj",
      "model.layers.38.self_attn.qkv_proj",
      "model.layers.38.self_attn.v_conv1d",
      "model.layers.38.self_attn.v_proj",
      "model.layers.39.hc_attn_base",
      "model.layers.39.hc_attn_fn",
      "model.layers.39.hc_attn_scale",
      "model.layers.39.hc_ffn_base",
      "model.layers.39.hc_ffn_fn",
      "model.layers.39.hc_ffn_scale",
      "model.layers.39.input_layernorm",
      "model.layers.39.mlp.gate",
      "model.layers.39.mlp.gate.e_score_correction_bias",
      "model.layers.39.post_attention_layernorm",
      "model.layers.39.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.39.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.39.self_attn.indexer.k_norm",
      "model.layers.39.self_attn.indexer.k_norm.bias",
      "model.layers.39.self_attn.indexer.weights_proj",
      "model.layers.39.self_attn.indexer.wk",
      "model.layers.39.self_attn.indexer.wq_b",
      "model.layers.39.self_attn.kv_a_layernorm",
      "model.layers.39.self_attn.kv_b_proj",
      "model.layers.39.self_attn.q_a_layernorm",
      "model.layers.4.hc_attn_base",
      "model.layers.4.hc_attn_fn",
      "model.layers.4.hc_attn_scale",
      "model.layers.4.hc_ffn_base",
      "model.layers.4.hc_ffn_fn",
      "model.layers.4.hc_ffn_scale",
      "model.layers.4.input_layernorm",
      "model.layers.4.mlp.gate",
      "model.layers.4.mlp.gate.e_score_correction_bias",
      "model.layers.4.post_attention_layernorm",
      "model.layers.4.self_attn.A_log",
      "model.layers.4.self_attn.b_proj",
      "model.layers.4.self_attn.dt_bias",
      "model.layers.4.self_attn.f_a_proj",
      "model.layers.4.self_attn.f_b_proj",
      "model.layers.4.self_attn.fused_qkvbfg_a_proj",
      "model.layers.4.self_attn.g_a_proj",
      "model.layers.4.self_attn.g_b_proj",
      "model.layers.4.self_attn.k_conv1d",
      "model.layers.4.self_attn.k_proj",
      "model.layers.4.self_attn.o_norm",
      "model.layers.4.self_attn.o_proj",
      "model.layers.4.self_attn.q_conv1d",
      "model.layers.4.self_attn.q_proj",
      "model.layers.4.self_attn.qkv_proj",
      "model.layers.4.self_attn.v_conv1d",
      "model.layers.4.self_attn.v_proj",
      "model.layers.40.hc_attn_base",
      "model.layers.40.hc_attn_fn",
      "model.layers.40.hc_attn_scale",
      "model.layers.40.hc_ffn_base",
      "model.layers.40.hc_ffn_fn",
      "model.layers.40.hc_ffn_scale",
      "model.layers.40.input_layernorm",
      "model.layers.40.mlp.gate",
      "model.layers.40.mlp.gate.e_score_correction_bias",
      "model.layers.40.post_attention_layernorm",
      "model.layers.40.self_attn.A_log",
      "model.layers.40.self_attn.b_proj",
      "model.layers.40.self_attn.dt_bias",
      "model.layers.40.self_attn.f_a_proj",
      "model.layers.40.self_attn.f_b_proj",
      "model.layers.40.self_attn.fused_qkvbfg_a_proj",
      "model.layers.40.self_attn.g_a_proj",
      "model.layers.40.self_attn.g_b_proj",
      "model.layers.40.self_attn.k_conv1d",
      "model.layers.40.self_attn.k_proj",
      "model.layers.40.self_attn.o_norm",
      "model.layers.40.self_attn.o_proj",
      "model.layers.40.self_attn.q_conv1d",
      "model.layers.40.self_attn.q_proj",
      "model.layers.40.self_attn.qkv_proj",
      "model.layers.40.self_attn.v_conv1d",
      "model.layers.40.self_attn.v_proj",
      "model.layers.41.hc_attn_base",
      "model.layers.41.hc_attn_fn",
      "model.layers.41.hc_attn_scale",
      "model.layers.41.hc_ffn_base",
      "model.layers.41.hc_ffn_fn",
      "model.layers.41.hc_ffn_scale",
      "model.layers.41.input_layernorm",
      "model.layers.41.mlp.gate",
      "model.layers.41.mlp.gate.e_score_correction_bias",
      "model.layers.41.post_attention_layernorm",
      "model.layers.41.self_attn.A_log",
      "model.layers.41.self_attn.b_proj",
      "model.layers.41.self_attn.dt_bias",
      "model.layers.41.self_attn.f_a_proj",
      "model.layers.41.self_attn.f_b_proj",
      "model.layers.41.self_attn.fused_qkvbfg_a_proj",
      "model.layers.41.self_attn.g_a_proj",
      "model.layers.41.self_attn.g_b_proj",
      "model.layers.41.self_attn.k_conv1d",
      "model.layers.41.self_attn.k_proj",
      "model.layers.41.self_attn.o_norm",
      "model.layers.41.self_attn.o_proj",
      "model.layers.41.self_attn.q_conv1d",
      "model.layers.41.self_attn.q_proj",
      "model.layers.41.self_attn.qkv_proj",
      "model.layers.41.self_attn.v_conv1d",
      "model.layers.41.self_attn.v_proj",
      "model.layers.42.hc_attn_base",
      "model.layers.42.hc_attn_fn",
      "model.layers.42.hc_attn_scale",
      "model.layers.42.hc_ffn_base",
      "model.layers.42.hc_ffn_fn",
      "model.layers.42.hc_ffn_scale",
      "model.layers.42.input_layernorm",
      "model.layers.42.mlp.gate",
      "model.layers.42.mlp.gate.e_score_correction_bias",
      "model.layers.42.post_attention_layernorm",
      "model.layers.42.self_attn.A_log",
      "model.layers.42.self_attn.b_proj",
      "model.layers.42.self_attn.dt_bias",
      "model.layers.42.self_attn.f_a_proj",
      "model.layers.42.self_attn.f_b_proj",
      "model.layers.42.self_attn.fused_qkvbfg_a_proj",
      "model.layers.42.self_attn.g_a_proj",
      "model.layers.42.self_attn.g_b_proj",
      "model.layers.42.self_attn.k_conv1d",
      "model.layers.42.self_attn.k_proj",
      "model.layers.42.self_attn.o_norm",
      "model.layers.42.self_attn.o_proj",
      "model.layers.42.self_attn.q_conv1d",
      "model.layers.42.self_attn.q_proj",
      "model.layers.42.self_attn.qkv_proj",
      "model.layers.42.self_attn.v_conv1d",
      "model.layers.42.self_attn.v_proj",
      "model.layers.43.hc_attn_base",
      "model.layers.43.hc_attn_fn",
      "model.layers.43.hc_attn_scale",
      "model.layers.43.hc_ffn_base",
      "model.layers.43.hc_ffn_fn",
      "model.layers.43.hc_ffn_scale",
      "model.layers.43.input_layernorm",
      "model.layers.43.mlp.gate",
      "model.layers.43.mlp.gate.e_score_correction_bias",
      "model.layers.43.post_attention_layernorm",
      "model.layers.43.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.43.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.43.self_attn.indexer.k_norm",
      "model.layers.43.self_attn.indexer.k_norm.bias",
      "model.layers.43.self_attn.indexer.weights_proj",
      "model.layers.43.self_attn.indexer.wk",
      "model.layers.43.self_attn.indexer.wq_b",
      "model.layers.43.self_attn.kv_a_layernorm",
      "model.layers.43.self_attn.kv_b_proj",
      "model.layers.43.self_attn.q_a_layernorm",
      "model.layers.44.hc_attn_base",
      "model.layers.44.hc_attn_fn",
      "model.layers.44.hc_attn_scale",
      "model.layers.44.hc_ffn_base",
      "model.layers.44.hc_ffn_fn",
      "model.layers.44.hc_ffn_scale",
      "model.layers.44.input_layernorm",
      "model.layers.44.mlp.gate",
      "model.layers.44.mlp.gate.e_score_correction_bias",
      "model.layers.44.post_attention_layernorm",
      "model.layers.44.self_attn.A_log",
      "model.layers.44.self_attn.b_proj",
      "model.layers.44.self_attn.dt_bias",
      "model.layers.44.self_attn.f_a_proj",
      "model.layers.44.self_attn.f_b_proj",
      "model.layers.44.self_attn.fused_qkvbfg_a_proj",
      "model.layers.44.self_attn.g_a_proj",
      "model.layers.44.self_attn.g_b_proj",
      "model.layers.44.self_attn.k_conv1d",
      "model.layers.44.self_attn.k_proj",
      "model.layers.44.self_attn.o_norm",
      "model.layers.44.self_attn.o_proj",
      "model.layers.44.self_attn.q_conv1d",
      "model.layers.44.self_attn.q_proj",
      "model.layers.44.self_attn.qkv_proj",
      "model.layers.44.self_attn.v_conv1d",
      "model.layers.44.self_attn.v_proj",
      "model.layers.45.eh_proj",
      "model.layers.45.enorm",
      "model.layers.45.hnorm",
      "model.layers.45.input_layernorm",
      "model.layers.45.mlp.gate",
      "model.layers.45.mlp.gate.e_score_correction_bias",
      "model.layers.45.post_attention_layernorm",
      "model.layers.45.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.45.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.45.self_attn.indexer.k_norm",
      "model.layers.45.self_attn.indexer.k_norm.bias",
      "model.layers.45.self_attn.indexer.weights_proj",
      "model.layers.45.self_attn.indexer.wk",
      "model.layers.45.self_attn.indexer.wq_b",
      "model.layers.45.self_attn.kv_a_layernorm",
      "model.layers.45.self_attn.kv_b_proj",
      "model.layers.45.self_attn.q_a_layernorm",
      "model.layers.45.shared_head.norm",
      "model.layers.5.hc_attn_base",
      "model.layers.5.hc_attn_fn",
      "model.layers.5.hc_attn_scale",
      "model.layers.5.hc_ffn_base",
      "model.layers.5.hc_ffn_fn",
      "model.layers.5.hc_ffn_scale",
      "model.layers.5.input_layernorm",
      "model.layers.5.mlp.gate",
      "model.layers.5.mlp.gate.e_score_correction_bias",
      "model.layers.5.post_attention_layernorm",
      "model.layers.5.self_attn.A_log",
      "model.layers.5.self_attn.b_proj",
      "model.layers.5.self_attn.dt_bias",
      "model.layers.5.self_attn.f_a_proj",
      "model.layers.5.self_attn.f_b_proj",
      "model.layers.5.self_attn.fused_qkvbfg_a_proj",
      "model.layers.5.self_attn.g_a_proj",
      "model.layers.5.self_attn.g_b_proj",
      "model.layers.5.self_attn.k_conv1d",
      "model.layers.5.self_attn.k_proj",
      "model.layers.5.self_attn.o_norm",
      "model.layers.5.self_attn.o_proj",
      "model.layers.5.self_attn.q_conv1d",
      "model.layers.5.self_attn.q_proj",
      "model.layers.5.self_attn.qkv_proj",
      "model.layers.5.self_attn.v_conv1d",
      "model.layers.5.self_attn.v_proj",
      "model.layers.6.hc_attn_base",
      "model.layers.6.hc_attn_fn",
      "model.layers.6.hc_attn_scale",
      "model.layers.6.hc_ffn_base",
      "model.layers.6.hc_ffn_fn",
      "model.layers.6.hc_ffn_scale",
      "model.layers.6.input_layernorm",
      "model.layers.6.mlp.gate",
      "model.layers.6.mlp.gate.e_score_correction_bias",
      "model.layers.6.post_attention_layernorm",
      "model.layers.6.self_attn.A_log",
      "model.layers.6.self_attn.b_proj",
      "model.layers.6.self_attn.dt_bias",
      "model.layers.6.self_attn.f_a_proj",
      "model.layers.6.self_attn.f_b_proj",
      "model.layers.6.self_attn.fused_qkvbfg_a_proj",
      "model.layers.6.self_attn.g_a_proj",
      "model.layers.6.self_attn.g_b_proj",
      "model.layers.6.self_attn.k_conv1d",
      "model.layers.6.self_attn.k_proj",
      "model.layers.6.self_attn.o_norm",
      "model.layers.6.self_attn.o_proj",
      "model.layers.6.self_attn.q_conv1d",
      "model.layers.6.self_attn.q_proj",
      "model.layers.6.self_attn.qkv_proj",
      "model.layers.6.self_attn.v_conv1d",
      "model.layers.6.self_attn.v_proj",
      "model.layers.7.hc_attn_base",
      "model.layers.7.hc_attn_fn",
      "model.layers.7.hc_attn_scale",
      "model.layers.7.hc_ffn_base",
      "model.layers.7.hc_ffn_fn",
      "model.layers.7.hc_ffn_scale",
      "model.layers.7.input_layernorm",
      "model.layers.7.mlp.gate",
      "model.layers.7.mlp.gate.e_score_correction_bias",
      "model.layers.7.post_attention_layernorm",
      "model.layers.7.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.7.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.7.self_attn.indexer.k_norm",
      "model.layers.7.self_attn.indexer.k_norm.bias",
      "model.layers.7.self_attn.indexer.weights_proj",
      "model.layers.7.self_attn.indexer.wk",
      "model.layers.7.self_attn.indexer.wq_b",
      "model.layers.7.self_attn.kv_a_layernorm",
      "model.layers.7.self_attn.kv_b_proj",
      "model.layers.7.self_attn.q_a_layernorm",
      "model.layers.8.hc_attn_base",
      "model.layers.8.hc_attn_fn",
      "model.layers.8.hc_attn_scale",
      "model.layers.8.hc_ffn_base",
      "model.layers.8.hc_ffn_fn",
      "model.layers.8.hc_ffn_scale",
      "model.layers.8.input_layernorm",
      "model.layers.8.mlp.gate",
      "model.layers.8.mlp.gate.e_score_correction_bias",
      "model.layers.8.post_attention_layernorm",
      "model.layers.8.self_attn.A_log",
      "model.layers.8.self_attn.b_proj",
      "model.layers.8.self_attn.dt_bias",
      "model.layers.8.self_attn.f_a_proj",
      "model.layers.8.self_attn.f_b_proj",
      "model.layers.8.self_attn.fused_qkvbfg_a_proj",
      "model.layers.8.self_attn.g_a_proj",
      "model.layers.8.self_attn.g_b_proj",
      "model.layers.8.self_attn.k_conv1d",
      "model.layers.8.self_attn.k_proj",
      "model.layers.8.self_attn.o_norm",
      "model.layers.8.self_attn.o_proj",
      "model.layers.8.self_attn.q_conv1d",
      "model.layers.8.self_attn.q_proj",
      "model.layers.8.self_attn.qkv_proj",
      "model.layers.8.self_attn.v_conv1d",
      "model.layers.8.self_attn.v_proj",
      "model.layers.9.hc_attn_base",
      "model.layers.9.hc_attn_fn",
      "model.layers.9.hc_attn_scale",
      "model.layers.9.hc_ffn_base",
      "model.layers.9.hc_ffn_fn",
      "model.layers.9.hc_ffn_scale",
      "model.layers.9.input_layernorm",
      "model.layers.9.mlp.gate",
      "model.layers.9.mlp.gate.e_score_correction_bias",
      "model.layers.9.post_attention_layernorm",
      "model.layers.9.self_attn.A_log",
      "model.layers.9.self_attn.b_proj",
      "model.layers.9.self_attn.dt_bias",
      "model.layers.9.self_attn.f_a_proj",
      "model.layers.9.self_attn.f_b_proj",
      "model.layers.9.self_attn.fused_qkvbfg_a_proj",
      "model.layers.9.self_attn.g_a_proj",
      "model.layers.9.self_attn.g_b_proj",
      "model.layers.9.self_attn.k_conv1d",
      "model.layers.9.self_attn.k_proj",
      "model.layers.9.self_attn.o_norm",
      "model.layers.9.self_attn.o_proj",
      "model.layers.9.self_attn.q_conv1d",
      "model.layers.9.self_attn.q_proj",
      "model.layers.9.self_attn.qkv_proj",
      "model.layers.9.self_attn.v_conv1d",
      "model.layers.9.self_attn.v_proj",
      "model.norm",
      "model.visual",
      "router",
      "visual",
      "visual.blocks.0.attn.k_norm",
      "visual.blocks.0.attn.proj",
      "visual.blocks.0.attn.proj.bias",
      "visual.blocks.0.attn.q_norm",
      "visual.blocks.0.attn.qkv",
      "visual.blocks.0.attn.qkv.bias",
      "visual.blocks.0.mlp.down_proj",
      "visual.blocks.0.mlp.down_proj.bias",
      "visual.blocks.0.mlp.gate_proj",
      "visual.blocks.0.mlp.gate_proj.bias",
      "visual.blocks.0.mlp.up_proj",
      "visual.blocks.0.mlp.up_proj.bias",
      "visual.blocks.0.norm1",
      "visual.blocks.0.norm2",
      "visual.blocks.1.attn.k_norm",
      "visual.blocks.1.attn.proj",
      "visual.blocks.1.attn.proj.bias",
      "visual.blocks.1.attn.q_norm",
      "visual.blocks.1.attn.qkv",
      "visual.blocks.1.attn.qkv.bias",
      "visual.blocks.1.mlp.down_proj",
      "visual.blocks.1.mlp.down_proj.bias",
      "visual.blocks.1.mlp.gate_proj",
      "visual.blocks.1.mlp.gate_proj.bias",
      "visual.blocks.1.mlp.up_proj",
      "visual.blocks.1.mlp.up_proj.bias",
      "visual.blocks.1.norm1",
      "visual.blocks.1.norm2",
      "visual.blocks.10.attn.k_norm",
      "visual.blocks.10.attn.proj",
      "visual.blocks.10.attn.proj.bias",
      "visual.blocks.10.attn.q_norm",
      "visual.blocks.10.attn.qkv",
      "visual.blocks.10.attn.qkv.bias",
      "visual.blocks.10.mlp.down_proj",
      "visual.blocks.10.mlp.down_proj.bias",
      "visual.blocks.10.mlp.gate_proj",
      "visual.blocks.10.mlp.gate_proj.bias",
      "visual.blocks.10.mlp.up_proj",
      "visual.blocks.10.mlp.up_proj.bias",
      "visual.blocks.10.norm1",
      "visual.blocks.10.norm2",
      "visual.blocks.11.attn.k_norm",
      "visual.blocks.11.attn.proj",
      "visual.blocks.11.attn.proj.bias",
      "visual.blocks.11.attn.q_norm",
      "visual.blocks.11.attn.qkv",
      "visual.blocks.11.attn.qkv.bias",
      "visual.blocks.11.mlp.down_proj",
      "visual.blocks.11.mlp.down_proj.bias",
      "visual.blocks.11.mlp.gate_proj",
      "visual.blocks.11.mlp.gate_proj.bias",
      "visual.blocks.11.mlp.up_proj",
      "visual.blocks.11.mlp.up_proj.bias",
      "visual.blocks.11.norm1",
      "visual.blocks.11.norm2",
      "visual.blocks.12.attn.k_norm",
      "visual.blocks.12.attn.proj",
      "visual.blocks.12.attn.proj.bias",
      "visual.blocks.12.attn.q_norm",
      "visual.blocks.12.attn.qkv",
      "visual.blocks.12.attn.qkv.bias",
      "visual.blocks.12.mlp.down_proj",
      "visual.blocks.12.mlp.down_proj.bias",
      "visual.blocks.12.mlp.gate_proj",
      "visual.blocks.12.mlp.gate_proj.bias",
      "visual.blocks.12.mlp.up_proj",
      "visual.blocks.12.mlp.up_proj.bias",
      "visual.blocks.12.norm1",
      "visual.blocks.12.norm2",
      "visual.blocks.13.attn.k_norm",
      "visual.blocks.13.attn.proj",
      "visual.blocks.13.attn.proj.bias",
      "visual.blocks.13.attn.q_norm",
      "visual.blocks.13.attn.qkv",
      "visual.blocks.13.attn.qkv.bias",
      "visual.blocks.13.mlp.down_proj",
      "visual.blocks.13.mlp.down_proj.bias",
      "visual.blocks.13.mlp.gate_proj",
      "visual.blocks.13.mlp.gate_proj.bias",
      "visual.blocks.13.mlp.up_proj",
      "visual.blocks.13.mlp.up_proj.bias",
      "visual.blocks.13.norm1",
      "visual.blocks.13.norm2",
      "visual.blocks.14.attn.k_norm",
      "visual.blocks.14.attn.proj",
      "visual.blocks.14.attn.proj.bias",
      "visual.blocks.14.attn.q_norm",
      "visual.blocks.14.attn.qkv",
      "visual.blocks.14.attn.qkv.bias",
      "visual.blocks.14.mlp.down_proj",
      "visual.blocks.14.mlp.down_proj.bias",
      "visual.blocks.14.mlp.gate_proj",
      "visual.blocks.14.mlp.gate_proj.bias",
      "visual.blocks.14.mlp.up_proj",
      "visual.blocks.14.mlp.up_proj.bias",
      "visual.blocks.14.norm1",
      "visual.blocks.14.norm2",
      "visual.blocks.15.attn.k_norm",
      "visual.blocks.15.attn.proj",
      "visual.blocks.15.attn.proj.bias",
      "visual.blocks.15.attn.q_norm",
      "visual.blocks.15.attn.qkv",
      "visual.blocks.15.attn.qkv.bias",
      "visual.blocks.15.mlp.down_proj",
      "visual.blocks.15.mlp.down_proj.bias",
      "visual.blocks.15.mlp.gate_proj",
      "visual.blocks.15.mlp.gate_proj.bias",
      "visual.blocks.15.mlp.up_proj",
      "visual.blocks.15.mlp.up_proj.bias",
      "visual.blocks.15.norm1",
      "visual.blocks.15.norm2",
      "visual.blocks.16.attn.k_norm",
      "visual.blocks.16.attn.proj",
      "visual.blocks.16.attn.proj.bias",
      "visual.blocks.16.attn.q_norm",
      "visual.blocks.16.attn.qkv",
      "visual.blocks.16.attn.qkv.bias",
      "visual.blocks.16.mlp.down_proj",
      "visual.blocks.16.mlp.down_proj.bias",
      "visual.blocks.16.mlp.gate_proj",
      "visual.blocks.16.mlp.gate_proj.bias",
      "visual.blocks.16.mlp.up_proj",
      "visual.blocks.16.mlp.up_proj.bias",
      "visual.blocks.16.norm1",
      "visual.blocks.16.norm2",
      "visual.blocks.17.attn.k_norm",
      "visual.blocks.17.attn.proj",
      "visual.blocks.17.attn.proj.bias",
      "visual.blocks.17.attn.q_norm",
      "visual.blocks.17.attn.qkv",
      "visual.blocks.17.attn.qkv.bias",
      "visual.blocks.17.mlp.down_proj",
      "visual.blocks.17.mlp.down_proj.bias",
      "visual.blocks.17.mlp.gate_proj",
      "visual.blocks.17.mlp.gate_proj.bias",
      "visual.blocks.17.mlp.up_proj",
      "visual.blocks.17.mlp.up_proj.bias",
      "visual.blocks.17.norm1",
      "visual.blocks.17.norm2",
      "visual.blocks.18.attn.k_norm",
      "visual.blocks.18.attn.proj",
      "visual.blocks.18.attn.proj.bias",
      "visual.blocks.18.attn.q_norm",
      "visual.blocks.18.attn.qkv",
      "visual.blocks.18.attn.qkv.bias",
      "visual.blocks.18.mlp.down_proj",
      "visual.blocks.18.mlp.down_proj.bias",
      "visual.blocks.18.mlp.gate_proj",
      "visual.blocks.18.mlp.gate_proj.bias",
      "visual.blocks.18.mlp.up_proj",
      "visual.blocks.18.mlp.up_proj.bias",
      "visual.blocks.18.norm1",
      "visual.blocks.18.norm2",
      "visual.blocks.19.attn.k_norm",
      "visual.blocks.19.attn.proj",
      "visual.blocks.19.attn.proj.bias",
      "visual.blocks.19.attn.q_norm",
      "visual.blocks.19.attn.qkv",
      "visual.blocks.19.attn.qkv.bias",
      "visual.blocks.19.mlp.down_proj",
      "visual.blocks.19.mlp.down_proj.bias",
      "visual.blocks.19.mlp.gate_proj",
      "visual.blocks.19.mlp.gate_proj.bias",
      "visual.blocks.19.mlp.up_proj",
      "visual.blocks.19.mlp.up_proj.bias",
      "visual.blocks.19.norm1",
      "visual.blocks.19.norm2",
      "visual.blocks.2.attn.k_norm",
      "visual.blocks.2.attn.proj",
      "visual.blocks.2.attn.proj.bias",
      "visual.blocks.2.attn.q_norm",
      "visual.blocks.2.attn.qkv",
      "visual.blocks.2.attn.qkv.bias",
      "visual.blocks.2.mlp.down_proj",
      "visual.blocks.2.mlp.down_proj.bias",
      "visual.blocks.2.mlp.gate_proj",
      "visual.blocks.2.mlp.gate_proj.bias",
      "visual.blocks.2.mlp.up_proj",
      "visual.blocks.2.mlp.up_proj.bias",
      "visual.blocks.2.norm1",
      "visual.blocks.2.norm2",
      "visual.blocks.20.attn.k_norm",
      "visual.blocks.20.attn.proj",
      "visual.blocks.20.attn.proj.bias",
      "visual.blocks.20.attn.q_norm",
      "visual.blocks.20.attn.qkv",
      "visual.blocks.20.attn.qkv.bias",
      "visual.blocks.20.mlp.down_proj",
      "visual.blocks.20.mlp.down_proj.bias",
      "visual.blocks.20.mlp.gate_proj",
      "visual.blocks.20.mlp.gate_proj.bias",
      "visual.blocks.20.mlp.up_proj",
      "visual.blocks.20.mlp.up_proj.bias",
      "visual.blocks.20.norm1",
      "visual.blocks.20.norm2",
      "visual.blocks.21.attn.k_norm",
      "visual.blocks.21.attn.proj",
      "visual.blocks.21.attn.proj.bias",
      "visual.blocks.21.attn.q_norm",
      "visual.blocks.21.attn.qkv",
      "visual.blocks.21.attn.qkv.bias",
      "visual.blocks.21.mlp.down_proj",
      "visual.blocks.21.mlp.down_proj.bias",
      "visual.blocks.21.mlp.gate_proj",
      "visual.blocks.21.mlp.gate_proj.bias",
      "visual.blocks.21.mlp.up_proj",
      "visual.blocks.21.mlp.up_proj.bias",
      "visual.blocks.21.norm1",
      "visual.blocks.21.norm2",
      "visual.blocks.22.attn.k_norm",
      "visual.blocks.22.attn.proj",
      "visual.blocks.22.attn.proj.bias",
      "visual.blocks.22.attn.q_norm",
      "visual.blocks.22.attn.qkv",
      "visual.blocks.22.attn.qkv.bias",
      "visual.blocks.22.mlp.down_proj",
      "visual.blocks.22.mlp.down_proj.bias",
      "visual.blocks.22.mlp.gate_proj",
      "visual.blocks.22.mlp.gate_proj.bias",
      "visual.blocks.22.mlp.up_proj",
      "visual.blocks.22.mlp.up_proj.bias",
      "visual.blocks.22.norm1",
      "visual.blocks.22.norm2",
      "visual.blocks.23.attn.k_norm",
      "visual.blocks.23.attn.proj",
      "visual.blocks.23.attn.proj.bias",
      "visual.blocks.23.attn.q_norm",
      "visual.blocks.23.attn.qkv",
      "visual.blocks.23.attn.qkv.bias",
      "visual.blocks.23.mlp.down_proj",
      "visual.blocks.23.mlp.down_proj.bias",
      "visual.blocks.23.mlp.gate_proj",
      "visual.blocks.23.mlp.gate_proj.bias",
      "visual.blocks.23.mlp.up_proj",
      "visual.blocks.23.mlp.up_proj.bias",
      "visual.blocks.23.norm1",
      "visual.blocks.23.norm2",
      "visual.blocks.3.attn.k_norm",
      "visual.blocks.3.attn.proj",
      "visual.blocks.3.attn.proj.bias",
      "visual.blocks.3.attn.q_norm",
      "visual.blocks.3.attn.qkv",
      "visual.blocks.3.attn.qkv.bias",
      "visual.blocks.3.mlp.down_proj",
      "visual.blocks.3.mlp.down_proj.bias",
      "visual.blocks.3.mlp.gate_proj",
      "visual.blocks.3.mlp.gate_proj.bias",
      "visual.blocks.3.mlp.up_proj",
      "visual.blocks.3.mlp.up_proj.bias",
      "visual.blocks.3.norm1",
      "visual.blocks.3.norm2",
      "visual.blocks.4.attn.k_norm",
      "visual.blocks.4.attn.proj",
      "visual.blocks.4.attn.proj.bias",
      "visual.blocks.4.attn.q_norm",
      "visual.blocks.4.attn.qkv",
      "visual.blocks.4.attn.qkv.bias",
      "visual.blocks.4.mlp.down_proj",
      "visual.blocks.4.mlp.down_proj.bias",
      "visual.blocks.4.mlp.gate_proj",
      "visual.blocks.4.mlp.gate_proj.bias",
      "visual.blocks.4.mlp.up_proj",
      "visual.blocks.4.mlp.up_proj.bias",
      "visual.blocks.4.norm1",
      "visual.blocks.4.norm2",
      "visual.blocks.5.attn.k_norm",
      "visual.blocks.5.attn.proj",
      "visual.blocks.5.attn.proj.bias",
      "visual.blocks.5.attn.q_norm",
      "visual.blocks.5.attn.qkv",
      "visual.blocks.5.attn.qkv.bias",
      "visual.blocks.5.mlp.down_proj",
      "visual.blocks.5.mlp.down_proj.bias",
      "visual.blocks.5.mlp.gate_proj",
      "visual.blocks.5.mlp.gate_proj.bias",
      "visual.blocks.5.mlp.up_proj",
      "visual.blocks.5.mlp.up_proj.bias",
      "visual.blocks.5.norm1",
      "visual.blocks.5.norm2",
      "visual.blocks.6.attn.k_norm",
      "visual.blocks.6.attn.proj",
      "visual.blocks.6.attn.proj.bias",
      "visual.blocks.6.attn.q_norm",
      "visual.blocks.6.attn.qkv",
      "visual.blocks.6.attn.qkv.bias",
      "visual.blocks.6.mlp.down_proj",
      "visual.blocks.6.mlp.down_proj.bias",
      "visual.blocks.6.mlp.gate_proj",
      "visual.blocks.6.mlp.gate_proj.bias",
      "visual.blocks.6.mlp.up_proj",
      "visual.blocks.6.mlp.up_proj.bias",
      "visual.blocks.6.norm1",
      "visual.blocks.6.norm2",
      "visual.blocks.7.attn.k_norm",
      "visual.blocks.7.attn.proj",
      "visual.blocks.7.attn.proj.bias",
      "visual.blocks.7.attn.q_norm",
      "visual.blocks.7.attn.qkv",
      "visual.blocks.7.attn.qkv.bias",
      "visual.blocks.7.mlp.down_proj",
      "visual.blocks.7.mlp.down_proj.bias",
      "visual.blocks.7.mlp.gate_proj",
      "visual.blocks.7.mlp.gate_proj.bias",
      "visual.blocks.7.mlp.up_proj",
      "visual.blocks.7.mlp.up_proj.bias",
      "visual.blocks.7.norm1",
      "visual.blocks.7.norm2",
      "visual.blocks.8.attn.k_norm",
      "visual.blocks.8.attn.proj",
      "visual.blocks.8.attn.proj.bias",
      "visual.blocks.8.attn.q_norm",
      "visual.blocks.8.attn.qkv",
      "visual.blocks.8.attn.qkv.bias",
      "visual.blocks.8.mlp.down_proj",
      "visual.blocks.8.mlp.down_proj.bias",
      "visual.blocks.8.mlp.gate_proj",
      "visual.blocks.8.mlp.gate_proj.bias",
      "visual.blocks.8.mlp.up_proj",
      "visual.blocks.8.mlp.up_proj.bias",
      "visual.blocks.8.norm1",
      "visual.blocks.8.norm2",
      "visual.blocks.9.attn.k_norm",
      "visual.blocks.9.attn.proj",
      "visual.blocks.9.attn.proj.bias",
      "visual.blocks.9.attn.q_norm",
      "visual.blocks.9.attn.qkv",
      "visual.blocks.9.attn.qkv.bias",
      "visual.blocks.9.mlp.down_proj",
      "visual.blocks.9.mlp.down_proj.bias",
      "visual.blocks.9.mlp.gate_proj",
      "visual.blocks.9.mlp.gate_proj.bias",
      "visual.blocks.9.mlp.up_proj",
      "visual.blocks.9.mlp.up_proj.bias",
      "visual.blocks.9.norm1",
      "visual.blocks.9.norm2",
      "visual.downsample",
      "visual.downsample.bias",
      "visual.merger.down_proj",
      "visual.merger.gate_proj",
      "visual.merger.post_projection_norm",
      "visual.merger.post_projection_norm.bias",
      "visual.merger.proj",
      "visual.merger.up_proj",
      "visual.patch_embed.proj",
      "visual.patch_embed.proj.bias",
      "visual.post_layernorm",
      "weights_proj"
    ],
    "quant_method": "fp8",
    "weight_block_size": [
      128,
      128
    ]
  }
}

```
</details>

<details><summary>Transformers 配置</summary>

- **模型类型**: `Glm5NextConfig`
- **数据类型**: `None`
- **隐藏层大小**: N/A
- **层数**: N/A
- **注意力头数**: N/A
- **词表大小**: N/A
- **中间层大小**: N/A

```
Glm5NextConfig {
  "architectures": [
    "Glm5NextForConditionalGeneration"
  ],
  "image_end_token_id": 154831,
  "image_start_token_id": 154830,
  "image_token_id": 154854,
  "model_type": "glm5_next",
  "quantization_config": {
    "activation_scheme": "dynamic",
    "fmt": "e4m3",
    "modules_to_not_convert": [
      "attn_mha",
      "attn_mqa",
      "dt_bias",
      "hyper_connection",
      "lm_head",
      "mapping_proj",
      "model.embed_tokens",
      "model.layers.0.hc_attn_base",
      "model.layers.0.hc_attn_fn",
      "model.layers.0.hc_attn_scale",
      "model.layers.0.hc_ffn_base",
      "model.layers.0.hc_ffn_fn",
      "model.layers.0.hc_ffn_scale",
      "model.layers.0.input_layernorm",
      "model.layers.0.post_attention_layernorm",
      "model.layers.0.self_attn.A_log",
      "model.layers.0.self_attn.b_proj",
      "model.layers.0.self_attn.dt_bias",
      "model.layers.0.self_attn.f_a_proj",
      "model.layers.0.self_attn.f_b_proj",
      "model.layers.0.self_attn.fused_qkvbfg_a_proj",
      "model.layers.0.self_attn.g_a_proj",
      "model.layers.0.self_attn.g_b_proj",
      "model.layers.0.self_attn.k_conv1d",
      "model.layers.0.self_attn.k_proj",
      "model.layers.0.self_attn.o_norm",
      "model.layers.0.self_attn.o_proj",
      "model.layers.0.self_attn.q_conv1d",
      "model.layers.0.self_attn.q_proj",
      "model.layers.0.self_attn.qkv_proj",
      "model.layers.0.self_attn.v_conv1d",
      "model.layers.0.self_attn.v_proj",
      "model.layers.1.hc_attn_base",
      "model.layers.1.hc_attn_fn",
      "model.layers.1.hc_attn_scale",
      "model.layers.1.hc_ffn_base",
      "model.layers.1.hc_ffn_fn",
      "model.layers.1.hc_ffn_scale",
      "model.layers.1.input_layernorm",
      "model.layers.1.post_attention_layernorm",
      "model.layers.1.self_attn.A_log",
      "model.layers.1.self_attn.b_proj",
      "model.layers.1.self_attn.dt_bias",
      "model.layers.1.self_attn.f_a_proj",
      "model.layers.1.self_attn.f_b_proj",
      "model.layers.1.self_attn.fused_qkvbfg_a_proj",
      "model.layers.1.self_attn.g_a_proj",
      "model.layers.1.self_attn.g_b_proj",
      "model.layers.1.self_attn.k_conv1d",
      "model.layers.1.self_attn.k_proj",
      "model.layers.1.self_attn.o_norm",
      "model.layers.1.self_attn.o_proj",
      "model.layers.1.self_attn.q_conv1d",
      "model.layers.1.self_attn.q_proj",
      "model.layers.1.self_attn.qkv_proj",
      "model.layers.1.self_attn.v_conv1d",
      "model.layers.1.self_attn.v_proj",
      "model.layers.10.hc_attn_base",
      "model.layers.10.hc_attn_fn",
      "model.layers.10.hc_attn_scale",
      "model.layers.10.hc_ffn_base",
      "model.layers.10.hc_ffn_fn",
      "model.layers.10.hc_ffn_scale",
      "model.layers.10.input_layernorm",
      "model.layers.10.mlp.gate",
      "model.layers.10.mlp.gate.e_score_correction_bias",
      "model.layers.10.post_attention_layernorm",
      "model.layers.10.self_attn.A_log",
      "model.layers.10.self_attn.b_proj",
      "model.layers.10.self_attn.dt_bias",
      "model.layers.10.self_attn.f_a_proj",
      "model.layers.10.self_attn.f_b_proj",
      "model.layers.10.self_attn.fused_qkvbfg_a_proj",
      "model.layers.10.self_attn.g_a_proj",
      "model.layers.10.self_attn.g_b_proj",
      "model.layers.10.self_attn.k_conv1d",
      "model.layers.10.self_attn.k_proj",
      "model.layers.10.self_attn.o_norm",
      "model.layers.10.self_attn.o_proj",
      "model.layers.10.self_attn.q_conv1d",
      "model.layers.10.self_attn.q_proj",
      "model.layers.10.self_attn.qkv_proj",
      "model.layers.10.self_attn.v_conv1d",
      "model.layers.10.self_attn.v_proj",
      "model.layers.11.hc_attn_base",
      "model.layers.11.hc_attn_fn",
      "model.layers.11.hc_attn_scale",
      "model.layers.11.hc_ffn_base",
      "model.layers.11.hc_ffn_fn",
      "model.layers.11.hc_ffn_scale",
      "model.layers.11.input_layernorm",
      "model.layers.11.mlp.gate",
      "model.layers.11.mlp.gate.e_score_correction_bias",
      "model.layers.11.post_attention_layernorm",
      "model.layers.11.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.11.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.11.self_attn.indexer.k_norm",
      "model.layers.11.self_attn.indexer.k_norm.bias",
      "model.layers.11.self_attn.indexer.weights_proj",
      "model.layers.11.self_attn.indexer.wk",
      "model.layers.11.self_attn.indexer.wq_b",
      "model.layers.11.self_attn.kv_a_layernorm",
      "model.layers.11.self_attn.kv_b_proj",
      "model.layers.11.self_attn.q_a_layernorm",
      "model.layers.12.hc_attn_base",
      "model.layers.12.hc_attn_fn",
      "model.layers.12.hc_attn_scale",
      "model.layers.12.hc_ffn_base",
      "model.layers.12.hc_ffn_fn",
      "model.layers.12.hc_ffn_scale",
      "model.layers.12.input_layernorm",
      "model.layers.12.mlp.gate",
      "model.layers.12.mlp.gate.e_score_correction_bias",
      "model.layers.12.post_attention_layernorm",
      "model.layers.12.self_attn.A_log",
      "model.layers.12.self_attn.b_proj",
      "model.layers.12.self_attn.dt_bias",
      "model.layers.12.self_attn.f_a_proj",
      "model.layers.12.self_attn.f_b_proj",
      "model.layers.12.self_attn.fused_qkvbfg_a_proj",
      "model.layers.12.self_attn.g_a_proj",
      "model.layers.12.self_attn.g_b_proj",
      "model.layers.12.self_attn.k_conv1d",
      "model.layers.12.self_attn.k_proj",
      "model.layers.12.self_attn.o_norm",
      "model.layers.12.self_attn.o_proj",
      "model.layers.12.self_attn.q_conv1d",
      "model.layers.12.self_attn.q_proj",
      "model.layers.12.self_attn.qkv_proj",
      "model.layers.12.self_attn.v_conv1d",
      "model.layers.12.self_attn.v_proj",
      "model.layers.13.hc_attn_base",
      "model.layers.13.hc_attn_fn",
      "model.layers.13.hc_attn_scale",
      "model.layers.13.hc_ffn_base",
      "model.layers.13.hc_ffn_fn",
      "model.layers.13.hc_ffn_scale",
      "model.layers.13.input_layernorm",
      "model.layers.13.mlp.gate",
      "model.layers.13.mlp.gate.e_score_correction_bias",
      "model.layers.13.post_attention_layernorm",
      "model.layers.13.self_attn.A_log",
      "model.layers.13.self_attn.b_proj",
      "model.layers.13.self_attn.dt_bias",
      "model.layers.13.self_attn.f_a_proj",
      "model.layers.13.self_attn.f_b_proj",
      "model.layers.13.self_attn.fused_qkvbfg_a_proj",
      "model.layers.13.self_attn.g_a_proj",
      "model.layers.13.self_attn.g_b_proj",
      "model.layers.13.self_attn.k_conv1d",
      "model.layers.13.self_attn.k_proj",
      "model.layers.13.self_attn.o_norm",
      "model.layers.13.self_attn.o_proj",
      "model.layers.13.self_attn.q_conv1d",
      "model.layers.13.self_attn.q_proj",
      "model.layers.13.self_attn.qkv_proj",
      "model.layers.13.self_attn.v_conv1d",
      "model.layers.13.self_attn.v_proj",
      "model.layers.14.hc_attn_base",
      "model.layers.14.hc_attn_fn",
      "model.layers.14.hc_attn_scale",
      "model.layers.14.hc_ffn_base",
      "model.layers.14.hc_ffn_fn",
      "model.layers.14.hc_ffn_scale",
      "model.layers.14.input_layernorm",
      "model.layers.14.mlp.gate",
      "model.layers.14.mlp.gate.e_score_correction_bias",
      "model.layers.14.post_attention_layernorm",
      "model.layers.14.self_attn.A_log",
      "model.layers.14.self_attn.b_proj",
      "model.layers.14.self_attn.dt_bias",
      "model.layers.14.self_attn.f_a_proj",
      "model.layers.14.self_attn.f_b_proj",
      "model.layers.14.self_attn.fused_qkvbfg_a_proj",
      "model.layers.14.self_attn.g_a_proj",
      "model.layers.14.self_attn.g_b_proj",
      "model.layers.14.self_attn.k_conv1d",
      "model.layers.14.self_attn.k_proj",
      "model.layers.14.self_attn.o_norm",
      "model.layers.14.self_attn.o_proj",
      "model.layers.14.self_attn.q_conv1d",
      "model.layers.14.self_attn.q_proj",
      "model.layers.14.self_attn.qkv_proj",
      "model.layers.14.self_attn.v_conv1d",
      "model.layers.14.self_attn.v_proj",
      "model.layers.15.hc_attn_base",
      "model.layers.15.hc_attn_fn",
      "model.layers.15.hc_attn_scale",
      "model.layers.15.hc_ffn_base",
      "model.layers.15.hc_ffn_fn",
      "model.layers.15.hc_ffn_scale",
      "model.layers.15.input_layernorm",
      "model.layers.15.mlp.gate",
      "model.layers.15.mlp.gate.e_score_correction_bias",
      "model.layers.15.post_attention_layernorm",
      "model.layers.15.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.15.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.15.self_attn.indexer.k_norm",
      "model.layers.15.self_attn.indexer.k_norm.bias",
      "model.layers.15.self_attn.indexer.weights_proj",
      "model.layers.15.self_attn.indexer.wk",
      "model.layers.15.self_attn.indexer.wq_b",
      "model.layers.15.self_attn.kv_a_layernorm",
      "model.layers.15.self_attn.kv_b_proj",
      "model.layers.15.self_attn.q_a_layernorm",
      "model.layers.16.hc_attn_base",
      "model.layers.16.hc_attn_fn",
      "model.layers.16.hc_attn_scale",
      "model.layers.16.hc_ffn_base",
      "model.layers.16.hc_ffn_fn",
      "model.layers.16.hc_ffn_scale",
      "model.layers.16.input_layernorm",
      "model.layers.16.mlp.gate",
      "model.layers.16.mlp.gate.e_score_correction_bias",
      "model.layers.16.post_attention_layernorm",
      "model.layers.16.self_attn.A_log",
      "model.layers.16.self_attn.b_proj",
      "model.layers.16.self_attn.dt_bias",
      "model.layers.16.self_attn.f_a_proj",
      "model.layers.16.self_attn.f_b_proj",
      "model.layers.16.self_attn.fused_qkvbfg_a_proj",
      "model.layers.16.self_attn.g_a_proj",
      "model.layers.16.self_attn.g_b_proj",
      "model.layers.16.self_attn.k_conv1d",
      "model.layers.16.self_attn.k_proj",
      "model.layers.16.self_attn.o_norm",
      "model.layers.16.self_attn.o_proj",
      "model.layers.16.self_attn.q_conv1d",
      "model.layers.16.self_attn.q_proj",
      "model.layers.16.self_attn.qkv_proj",
      "model.layers.16.self_attn.v_conv1d",
      "model.layers.16.self_attn.v_proj",
      "model.layers.17.hc_attn_base",
      "model.layers.17.hc_attn_fn",
      "model.layers.17.hc_attn_scale",
      "model.layers.17.hc_ffn_base",
      "model.layers.17.hc_ffn_fn",
      "model.layers.17.hc_ffn_scale",
      "model.layers.17.input_layernorm",
      "model.layers.17.mlp.gate",
      "model.layers.17.mlp.gate.e_score_correction_bias",
      "model.layers.17.post_attention_layernorm",
      "model.layers.17.self_attn.A_log",
      "model.layers.17.self_attn.b_proj",
      "model.layers.17.self_attn.dt_bias",
      "model.layers.17.self_attn.f_a_proj",
      "model.layers.17.self_attn.f_b_proj",
      "model.layers.17.self_attn.fused_qkvbfg_a_proj",
      "model.layers.17.self_attn.g_a_proj",
      "model.layers.17.self_attn.g_b_proj",
      "model.layers.17.self_attn.k_conv1d",
      "model.layers.17.self_attn.k_proj",
      "model.layers.17.self_attn.o_norm",
      "model.layers.17.self_attn.o_proj",
      "model.layers.17.self_attn.q_conv1d",
      "model.layers.17.self_attn.q_proj",
      "model.layers.17.self_attn.qkv_proj",
      "model.layers.17.self_attn.v_conv1d",
      "model.layers.17.self_attn.v_proj",
      "model.layers.18.hc_attn_base",
      "model.layers.18.hc_attn_fn",
      "model.layers.18.hc_attn_scale",
      "model.layers.18.hc_ffn_base",
      "model.layers.18.hc_ffn_fn",
      "model.layers.18.hc_ffn_scale",
      "model.layers.18.input_layernorm",
      "model.layers.18.mlp.gate",
      "model.layers.18.mlp.gate.e_score_correction_bias",
      "model.layers.18.post_attention_layernorm",
      "model.layers.18.self_attn.A_log",
      "model.layers.18.self_attn.b_proj",
      "model.layers.18.self_attn.dt_bias",
      "model.layers.18.self_attn.f_a_proj",
      "model.layers.18.self_attn.f_b_proj",
      "model.layers.18.self_attn.fused_qkvbfg_a_proj",
      "model.layers.18.self_attn.g_a_proj",
      "model.layers.18.self_attn.g_b_proj",
      "model.layers.18.self_attn.k_conv1d",
      "model.layers.18.self_attn.k_proj",
      "model.layers.18.self_attn.o_norm",
      "model.layers.18.self_attn.o_proj",
      "model.layers.18.self_attn.q_conv1d",
      "model.layers.18.self_attn.q_proj",
      "model.layers.18.self_attn.qkv_proj",
      "model.layers.18.self_attn.v_conv1d",
      "model.layers.18.self_attn.v_proj",
      "model.layers.19.hc_attn_base",
      "model.layers.19.hc_attn_fn",
      "model.layers.19.hc_attn_scale",
      "model.layers.19.hc_ffn_base",
      "model.layers.19.hc_ffn_fn",
      "model.layers.19.hc_ffn_scale",
      "model.layers.19.input_layernorm",
      "model.layers.19.mlp.gate",
      "model.layers.19.mlp.gate.e_score_correction_bias",
      "model.layers.19.post_attention_layernorm",
      "model.layers.19.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.19.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.19.self_attn.indexer.k_norm",
      "model.layers.19.self_attn.indexer.k_norm.bias",
      "model.layers.19.self_attn.indexer.weights_proj",
      "model.layers.19.self_attn.indexer.wk",
      "model.layers.19.self_attn.indexer.wq_b",
      "model.layers.19.self_attn.kv_a_layernorm",
      "model.layers.19.self_attn.kv_b_proj",
      "model.layers.19.self_attn.q_a_layernorm",
      "model.layers.2.hc_attn_base",
      "model.layers.2.hc_attn_fn",
      "model.layers.2.hc_attn_scale",
      "model.layers.2.hc_ffn_base",
      "model.layers.2.hc_ffn_fn",
      "model.layers.2.hc_ffn_scale",
      "model.layers.2.input_layernorm",
      "model.layers.2.post_attention_layernorm",
      "model.layers.2.self_attn.A_log",
      "model.layers.2.self_attn.b_proj",
      "model.layers.2.self_attn.dt_bias",
      "model.layers.2.self_attn.f_a_proj",
      "model.layers.2.self_attn.f_b_proj",
      "model.layers.2.self_attn.fused_qkvbfg_a_proj",
      "model.layers.2.self_attn.g_a_proj",
      "model.layers.2.self_attn.g_b_proj",
      "model.layers.2.self_attn.k_conv1d",
      "model.layers.2.self_attn.k_proj",
      "model.layers.2.self_attn.o_norm",
      "model.layers.2.self_attn.o_proj",
      "model.layers.2.self_attn.q_conv1d",
      "model.layers.2.self_attn.q_proj",
      "model.layers.2.self_attn.qkv_proj",
      "model.layers.2.self_attn.v_conv1d",
      "model.layers.2.self_attn.v_proj",
      "model.layers.20.hc_attn_base",
      "model.layers.20.hc_attn_fn",
      "model.layers.20.hc_attn_scale",
      "model.layers.20.hc_ffn_base",
      "model.layers.20.hc_ffn_fn",
      "model.layers.20.hc_ffn_scale",
      "model.layers.20.input_layernorm",
      "model.layers.20.mlp.gate",
      "model.layers.20.mlp.gate.e_score_correction_bias",
      "model.layers.20.post_attention_layernorm",
      "model.layers.20.self_attn.A_log",
      "model.layers.20.self_attn.b_proj",
      "model.layers.20.self_attn.dt_bias",
      "model.layers.20.self_attn.f_a_proj",
      "model.layers.20.self_attn.f_b_proj",
      "model.layers.20.self_attn.fused_qkvbfg_a_proj",
      "model.layers.20.self_attn.g_a_proj",
      "model.layers.20.self_attn.g_b_proj",
      "model.layers.20.self_attn.k_conv1d",
      "model.layers.20.self_attn.k_proj",
      "model.layers.20.self_attn.o_norm",
      "model.layers.20.self_attn.o_proj",
      "model.layers.20.self_attn.q_conv1d",
      "model.layers.20.self_attn.q_proj",
      "model.layers.20.self_attn.qkv_proj",
      "model.layers.20.self_attn.v_conv1d",
      "model.layers.20.self_attn.v_proj",
      "model.layers.21.hc_attn_base",
      "model.layers.21.hc_attn_fn",
      "model.layers.21.hc_attn_scale",
      "model.layers.21.hc_ffn_base",
      "model.layers.21.hc_ffn_fn",
      "model.layers.21.hc_ffn_scale",
      "model.layers.21.input_layernorm",
      "model.layers.21.mlp.gate",
      "model.layers.21.mlp.gate.e_score_correction_bias",
      "model.layers.21.post_attention_layernorm",
      "model.layers.21.self_attn.A_log",
      "model.layers.21.self_attn.b_proj",
      "model.layers.21.self_attn.dt_bias",
      "model.layers.21.self_attn.f_a_proj",
      "model.layers.21.self_attn.f_b_proj",
      "model.layers.21.self_attn.fused_qkvbfg_a_proj",
      "model.layers.21.self_attn.g_a_proj",
      "model.layers.21.self_attn.g_b_proj",
      "model.layers.21.self_attn.k_conv1d",
      "model.layers.21.self_attn.k_proj",
      "model.layers.21.self_attn.o_norm",
      "model.layers.21.self_attn.o_proj",
      "model.layers.21.self_attn.q_conv1d",
      "model.layers.21.self_attn.q_proj",
      "model.layers.21.self_attn.qkv_proj",
      "model.layers.21.self_attn.v_conv1d",
      "model.layers.21.self_attn.v_proj",
      "model.layers.22.hc_attn_base",
      "model.layers.22.hc_attn_fn",
      "model.layers.22.hc_attn_scale",
      "model.layers.22.hc_ffn_base",
      "model.layers.22.hc_ffn_fn",
      "model.layers.22.hc_ffn_scale",
      "model.layers.22.input_layernorm",
      "model.layers.22.mlp.gate",
      "model.layers.22.mlp.gate.e_score_correction_bias",
      "model.layers.22.post_attention_layernorm",
      "model.layers.22.self_attn.A_log",
      "model.layers.22.self_attn.b_proj",
      "model.layers.22.self_attn.dt_bias",
      "model.layers.22.self_attn.f_a_proj",
      "model.layers.22.self_attn.f_b_proj",
      "model.layers.22.self_attn.fused_qkvbfg_a_proj",
      "model.layers.22.self_attn.g_a_proj",
      "model.layers.22.self_attn.g_b_proj",
      "model.layers.22.self_attn.k_conv1d",
      "model.layers.22.self_attn.k_proj",
      "model.layers.22.self_attn.o_norm",
      "model.layers.22.self_attn.o_proj",
      "model.layers.22.self_attn.q_conv1d",
      "model.layers.22.self_attn.q_proj",
      "model.layers.22.self_attn.qkv_proj",
      "model.layers.22.self_attn.v_conv1d",
      "model.layers.22.self_attn.v_proj",
      "model.layers.23.hc_attn_base",
      "model.layers.23.hc_attn_fn",
      "model.layers.23.hc_attn_scale",
      "model.layers.23.hc_ffn_base",
      "model.layers.23.hc_ffn_fn",
      "model.layers.23.hc_ffn_scale",
      "model.layers.23.input_layernorm",
      "model.layers.23.mlp.gate",
      "model.layers.23.mlp.gate.e_score_correction_bias",
      "model.layers.23.post_attention_layernorm",
      "model.layers.23.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.23.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.23.self_attn.indexer.k_norm",
      "model.layers.23.self_attn.indexer.k_norm.bias",
      "model.layers.23.self_attn.indexer.weights_proj",
      "model.layers.23.self_attn.indexer.wk",
      "model.layers.23.self_attn.indexer.wq_b",
      "model.layers.23.self_attn.kv_a_layernorm",
      "model.layers.23.self_attn.kv_b_proj",
      "model.layers.23.self_attn.q_a_layernorm",
      "model.layers.24.hc_attn_base",
      "model.layers.24.hc_attn_fn",
      "model.layers.24.hc_attn_scale",
      "model.layers.24.hc_ffn_base",
      "model.layers.24.hc_ffn_fn",
      "model.layers.24.hc_ffn_scale",
      "model.layers.24.input_layernorm",
      "model.layers.24.mlp.gate",
      "model.layers.24.mlp.gate.e_score_correction_bias",
      "model.layers.24.post_attention_layernorm",
      "model.layers.24.self_attn.A_log",
      "model.layers.24.self_attn.b_proj",
      "model.layers.24.self_attn.dt_bias",
      "model.layers.24.self_attn.f_a_proj",
      "model.layers.24.self_attn.f_b_proj",
      "model.layers.24.self_attn.fused_qkvbfg_a_proj",
      "model.layers.24.self_attn.g_a_proj",
      "model.layers.24.self_attn.g_b_proj",
      "model.layers.24.self_attn.k_conv1d",
      "model.layers.24.self_attn.k_proj",
      "model.layers.24.self_attn.o_norm",
      "model.layers.24.self_attn.o_proj",
      "model.layers.24.self_attn.q_conv1d",
      "model.layers.24.self_attn.q_proj",
      "model.layers.24.self_attn.qkv_proj",
      "model.layers.24.self_attn.v_conv1d",
      "model.layers.24.self_attn.v_proj",
      "model.layers.25.hc_attn_base",
      "model.layers.25.hc_attn_fn",
      "model.layers.25.hc_attn_scale",
      "model.layers.25.hc_ffn_base",
      "model.layers.25.hc_ffn_fn",
      "model.layers.25.hc_ffn_scale",
      "model.layers.25.input_layernorm",
      "model.layers.25.mlp.gate",
      "model.layers.25.mlp.gate.e_score_correction_bias",
      "model.layers.25.post_attention_layernorm",
      "model.layers.25.self_attn.A_log",
      "model.layers.25.self_attn.b_proj",
      "model.layers.25.self_attn.dt_bias",
      "model.layers.25.self_attn.f_a_proj",
      "model.layers.25.self_attn.f_b_proj",
      "model.layers.25.self_attn.fused_qkvbfg_a_proj",
      "model.layers.25.self_attn.g_a_proj",
      "model.layers.25.self_attn.g_b_proj",
      "model.layers.25.self_attn.k_conv1d",
      "model.layers.25.self_attn.k_proj",
      "model.layers.25.self_attn.o_norm",
      "model.layers.25.self_attn.o_proj",
      "model.layers.25.self_attn.q_conv1d",
      "model.layers.25.self_attn.q_proj",
      "model.layers.25.self_attn.qkv_proj",
      "model.layers.25.self_attn.v_conv1d",
      "model.layers.25.self_attn.v_proj",
      "model.layers.26.hc_attn_base",
      "model.layers.26.hc_attn_fn",
      "model.layers.26.hc_attn_scale",
      "model.layers.26.hc_ffn_base",
      "model.layers.26.hc_ffn_fn",
      "model.layers.26.hc_ffn_scale",
      "model.layers.26.input_layernorm",
      "model.layers.26.mlp.gate",
      "model.layers.26.mlp.gate.e_score_correction_bias",
      "model.layers.26.post_attention_layernorm",
      "model.layers.26.self_attn.A_log",
      "model.layers.26.self_attn.b_proj",
      "model.layers.26.self_attn.dt_bias",
      "model.layers.26.self_attn.f_a_proj",
      "model.layers.26.self_attn.f_b_proj",
      "model.layers.26.self_attn.fused_qkvbfg_a_proj",
      "model.layers.26.self_attn.g_a_proj",
      "model.layers.26.self_attn.g_b_proj",
      "model.layers.26.self_attn.k_conv1d",
      "model.layers.26.self_attn.k_proj",
      "model.layers.26.self_attn.o_norm",
      "model.layers.26.self_attn.o_proj",
      "model.layers.26.self_attn.q_conv1d",
      "model.layers.26.self_attn.q_proj",
      "model.layers.26.self_attn.qkv_proj",
      "model.layers.26.self_attn.v_conv1d",
      "model.layers.26.self_attn.v_proj",
      "model.layers.27.hc_attn_base",
      "model.layers.27.hc_attn_fn",
      "model.layers.27.hc_attn_scale",
      "model.layers.27.hc_ffn_base",
      "model.layers.27.hc_ffn_fn",
      "model.layers.27.hc_ffn_scale",
      "model.layers.27.input_layernorm",
      "model.layers.27.mlp.gate",
      "model.layers.27.mlp.gate.e_score_correction_bias",
      "model.layers.27.post_attention_layernorm",
      "model.layers.27.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.27.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.27.self_attn.indexer.k_norm",
      "model.layers.27.self_attn.indexer.k_norm.bias",
      "model.layers.27.self_attn.indexer.weights_proj",
      "model.layers.27.self_attn.indexer.wk",
      "model.layers.27.self_attn.indexer.wq_b",
      "model.layers.27.self_attn.kv_a_layernorm",
      "model.layers.27.self_attn.kv_b_proj",
      "model.layers.27.self_attn.q_a_layernorm",
      "model.layers.28.hc_attn_base",
      "model.layers.28.hc_attn_fn",
      "model.layers.28.hc_attn_scale",
      "model.layers.28.hc_ffn_base",
      "model.layers.28.hc_ffn_fn",
      "model.layers.28.hc_ffn_scale",
      "model.layers.28.input_layernorm",
      "model.layers.28.mlp.gate",
      "model.layers.28.mlp.gate.e_score_correction_bias",
      "model.layers.28.post_attention_layernorm",
      "model.layers.28.self_attn.A_log",
      "model.layers.28.self_attn.b_proj",
      "model.layers.28.self_attn.dt_bias",
      "model.layers.28.self_attn.f_a_proj",
      "model.layers.28.self_attn.f_b_proj",
      "model.layers.28.self_attn.fused_qkvbfg_a_proj",
      "model.layers.28.self_attn.g_a_proj",
      "model.layers.28.self_attn.g_b_proj",
      "model.layers.28.self_attn.k_conv1d",
      "model.layers.28.self_attn.k_proj",
      "model.layers.28.self_attn.o_norm",
      "model.layers.28.self_attn.o_proj",
      "model.layers.28.self_attn.q_conv1d",
      "model.layers.28.self_attn.q_proj",
      "model.layers.28.self_attn.qkv_proj",
      "model.layers.28.self_attn.v_conv1d",
      "model.layers.28.self_attn.v_proj",
      "model.layers.29.hc_attn_base",
      "model.layers.29.hc_attn_fn",
      "model.layers.29.hc_attn_scale",
      "model.layers.29.hc_ffn_base",
      "model.layers.29.hc_ffn_fn",
      "model.layers.29.hc_ffn_scale",
      "model.layers.29.input_layernorm",
      "model.layers.29.mlp.gate",
      "model.layers.29.mlp.gate.e_score_correction_bias",
      "model.layers.29.post_attention_layernorm",
      "model.layers.29.self_attn.A_log",
      "model.layers.29.self_attn.b_proj",
      "model.layers.29.self_attn.dt_bias",
      "model.layers.29.self_attn.f_a_proj",
      "model.layers.29.self_attn.f_b_proj",
      "model.layers.29.self_attn.fused_qkvbfg_a_proj",
      "model.layers.29.self_attn.g_a_proj",
      "model.layers.29.self_attn.g_b_proj",
      "model.layers.29.self_attn.k_conv1d",
      "model.layers.29.self_attn.k_proj",
      "model.layers.29.self_attn.o_norm",
      "model.layers.29.self_attn.o_proj",
      "model.layers.29.self_attn.q_conv1d",
      "model.layers.29.self_attn.q_proj",
      "model.layers.29.self_attn.qkv_proj",
      "model.layers.29.self_attn.v_conv1d",
      "model.layers.29.self_attn.v_proj",
      "model.layers.3.hc_attn_base",
      "model.layers.3.hc_attn_fn",
      "model.layers.3.hc_attn_scale",
      "model.layers.3.hc_ffn_base",
      "model.layers.3.hc_ffn_fn",
      "model.layers.3.hc_ffn_scale",
      "model.layers.3.input_layernorm",
      "model.layers.3.mlp.gate",
      "model.layers.3.mlp.gate.e_score_correction_bias",
      "model.layers.3.post_attention_layernorm",
      "model.layers.3.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.3.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.3.self_attn.indexer.k_norm",
      "model.layers.3.self_attn.indexer.k_norm.bias",
      "model.layers.3.self_attn.indexer.weights_proj",
      "model.layers.3.self_attn.indexer.wk",
      "model.layers.3.self_attn.indexer.wq_b",
      "model.layers.3.self_attn.kv_a_layernorm",
      "model.layers.3.self_attn.kv_b_proj",
      "model.layers.3.self_attn.q_a_layernorm",
      "model.layers.30.hc_attn_base",
      "model.layers.30.hc_attn_fn",
      "model.layers.30.hc_attn_scale",
      "model.layers.30.hc_ffn_base",
      "model.layers.30.hc_ffn_fn",
      "model.layers.30.hc_ffn_scale",
      "model.layers.30.input_layernorm",
      "model.layers.30.mlp.gate",
      "model.layers.30.mlp.gate.e_score_correction_bias",
      "model.layers.30.post_attention_layernorm",
      "model.layers.30.self_attn.A_log",
      "model.layers.30.self_attn.b_proj",
      "model.layers.30.self_attn.dt_bias",
      "model.layers.30.self_attn.f_a_proj",
      "model.layers.30.self_attn.f_b_proj",
      "model.layers.30.self_attn.fused_qkvbfg_a_proj",
      "model.layers.30.self_attn.g_a_proj",
      "model.layers.30.self_attn.g_b_proj",
      "model.layers.30.self_attn.k_conv1d",
      "model.layers.30.self_attn.k_proj",
      "model.layers.30.self_attn.o_norm",
      "model.layers.30.self_attn.o_proj",
      "model.layers.30.self_attn.q_conv1d",
      "model.layers.30.self_attn.q_proj",
      "model.layers.30.self_attn.qkv_proj",
      "model.layers.30.self_attn.v_conv1d",
      "model.layers.30.self_attn.v_proj",
      "model.layers.31.hc_attn_base",
      "model.layers.31.hc_attn_fn",
      "model.layers.31.hc_attn_scale",
      "model.layers.31.hc_ffn_base",
      "model.layers.31.hc_ffn_fn",
      "model.layers.31.hc_ffn_scale",
      "model.layers.31.input_layernorm",
      "model.layers.31.mlp.gate",
      "model.layers.31.mlp.gate.e_score_correction_bias",
      "model.layers.31.post_attention_layernorm",
      "model.layers.31.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.31.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.31.self_attn.indexer.k_norm",
      "model.layers.31.self_attn.indexer.k_norm.bias",
      "model.layers.31.self_attn.indexer.weights_proj",
      "model.layers.31.self_attn.indexer.wk",
      "model.layers.31.self_attn.indexer.wq_b",
      "model.layers.31.self_attn.kv_a_layernorm",
      "model.layers.31.self_attn.kv_b_proj",
      "model.layers.31.self_attn.q_a_layernorm",
      "model.layers.32.hc_attn_base",
      "model.layers.32.hc_attn_fn",
      "model.layers.32.hc_attn_scale",
      "model.layers.32.hc_ffn_base",
      "model.layers.32.hc_ffn_fn",
      "model.layers.32.hc_ffn_scale",
      "model.layers.32.input_layernorm",
      "model.layers.32.mlp.gate",
      "model.layers.32.mlp.gate.e_score_correction_bias",
      "model.layers.32.post_attention_layernorm",
      "model.layers.32.self_attn.A_log",
      "model.layers.32.self_attn.b_proj",
      "model.layers.32.self_attn.dt_bias",
      "model.layers.32.self_attn.f_a_proj",
      "model.layers.32.self_attn.f_b_proj",
      "model.layers.32.self_attn.fused_qkvbfg_a_proj",
      "model.layers.32.self_attn.g_a_proj",
      "model.layers.32.self_attn.g_b_proj",
      "model.layers.32.self_attn.k_conv1d",
      "model.layers.32.self_attn.k_proj",
      "model.layers.32.self_attn.o_norm",
      "model.layers.32.self_attn.o_proj",
      "model.layers.32.self_attn.q_conv1d",
      "model.layers.32.self_attn.q_proj",
      "model.layers.32.self_attn.qkv_proj",
      "model.layers.32.self_attn.v_conv1d",
      "model.layers.32.self_attn.v_proj",
      "model.layers.33.hc_attn_base",
      "model.layers.33.hc_attn_fn",
      "model.layers.33.hc_attn_scale",
      "model.layers.33.hc_ffn_base",
      "model.layers.33.hc_ffn_fn",
      "model.layers.33.hc_ffn_scale",
      "model.layers.33.input_layernorm",
      "model.layers.33.mlp.gate",
      "model.layers.33.mlp.gate.e_score_correction_bias",
      "model.layers.33.post_attention_layernorm",
      "model.layers.33.self_attn.A_log",
      "model.layers.33.self_attn.b_proj",
      "model.layers.33.self_attn.dt_bias",
      "model.layers.33.self_attn.f_a_proj",
      "model.layers.33.self_attn.f_b_proj",
      "model.layers.33.self_attn.fused_qkvbfg_a_proj",
      "model.layers.33.self_attn.g_a_proj",
      "model.layers.33.self_attn.g_b_proj",
      "model.layers.33.self_attn.k_conv1d",
      "model.layers.33.self_attn.k_proj",
      "model.layers.33.self_attn.o_norm",
      "model.layers.33.self_attn.o_proj",
      "model.layers.33.self_attn.q_conv1d",
      "model.layers.33.self_attn.q_proj",
      "model.layers.33.self_attn.qkv_proj",
      "model.layers.33.self_attn.v_conv1d",
      "model.layers.33.self_attn.v_proj",
      "model.layers.34.hc_attn_base",
      "model.layers.34.hc_attn_fn",
      "model.layers.34.hc_attn_scale",
      "model.layers.34.hc_ffn_base",
      "model.layers.34.hc_ffn_fn",
      "model.layers.34.hc_ffn_scale",
      "model.layers.34.input_layernorm",
      "model.layers.34.mlp.gate",
      "model.layers.34.mlp.gate.e_score_correction_bias",
      "model.layers.34.post_attention_layernorm",
      "model.layers.34.self_attn.A_log",
      "model.layers.34.self_attn.b_proj",
      "model.layers.34.self_attn.dt_bias",
      "model.layers.34.self_attn.f_a_proj",
      "model.layers.34.self_attn.f_b_proj",
      "model.layers.34.self_attn.fused_qkvbfg_a_proj",
      "model.layers.34.self_attn.g_a_proj",
      "model.layers.34.self_attn.g_b_proj",
      "model.layers.34.self_attn.k_conv1d",
      "model.layers.34.self_attn.k_proj",
      "model.layers.34.self_attn.o_norm",
      "model.layers.34.self_attn.o_proj",
      "model.layers.34.self_attn.q_conv1d",
      "model.layers.34.self_attn.q_proj",
      "model.layers.34.self_attn.qkv_proj",
      "model.layers.34.self_attn.v_conv1d",
      "model.layers.34.self_attn.v_proj",
      "model.layers.35.hc_attn_base",
      "model.layers.35.hc_attn_fn",
      "model.layers.35.hc_attn_scale",
      "model.layers.35.hc_ffn_base",
      "model.layers.35.hc_ffn_fn",
      "model.layers.35.hc_ffn_scale",
      "model.layers.35.input_layernorm",
      "model.layers.35.mlp.gate",
      "model.layers.35.mlp.gate.e_score_correction_bias",
      "model.layers.35.post_attention_layernorm",
      "model.layers.35.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.35.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.35.self_attn.indexer.k_norm",
      "model.layers.35.self_attn.indexer.k_norm.bias",
      "model.layers.35.self_attn.indexer.weights_proj",
      "model.layers.35.self_attn.indexer.wk",
      "model.layers.35.self_attn.indexer.wq_b",
      "model.layers.35.self_attn.kv_a_layernorm",
      "model.layers.35.self_attn.kv_b_proj",
      "model.layers.35.self_attn.q_a_layernorm",
      "model.layers.36.hc_attn_base",
      "model.layers.36.hc_attn_fn",
      "model.layers.36.hc_attn_scale",
      "model.layers.36.hc_ffn_base",
      "model.layers.36.hc_ffn_fn",
      "model.layers.36.hc_ffn_scale",
      "model.layers.36.input_layernorm",
      "model.layers.36.mlp.gate",
      "model.layers.36.mlp.gate.e_score_correction_bias",
      "model.layers.36.post_attention_layernorm",
      "model.layers.36.self_attn.A_log",
      "model.layers.36.self_attn.b_proj",
      "model.layers.36.self_attn.dt_bias",
      "model.layers.36.self_attn.f_a_proj",
      "model.layers.36.self_attn.f_b_proj",
      "model.layers.36.self_attn.fused_qkvbfg_a_proj",
      "model.layers.36.self_attn.g_a_proj",
      "model.layers.36.self_attn.g_b_proj",
      "model.layers.36.self_attn.k_conv1d",
      "model.layers.36.self_attn.k_proj",
      "model.layers.36.self_attn.o_norm",
      "model.layers.36.self_attn.o_proj",
      "model.layers.36.self_attn.q_conv1d",
      "model.layers.36.self_attn.q_proj",
      "model.layers.36.self_attn.qkv_proj",
      "model.layers.36.self_attn.v_conv1d",
      "model.layers.36.self_attn.v_proj",
      "model.layers.37.hc_attn_base",
      "model.layers.37.hc_attn_fn",
      "model.layers.37.hc_attn_scale",
      "model.layers.37.hc_ffn_base",
      "model.layers.37.hc_ffn_fn",
      "model.layers.37.hc_ffn_scale",
      "model.layers.37.input_layernorm",
      "model.layers.37.mlp.gate",
      "model.layers.37.mlp.gate.e_score_correction_bias",
      "model.layers.37.post_attention_layernorm",
      "model.layers.37.self_attn.A_log",
      "model.layers.37.self_attn.b_proj",
      "model.layers.37.self_attn.dt_bias",
      "model.layers.37.self_attn.f_a_proj",
      "model.layers.37.self_attn.f_b_proj",
      "model.layers.37.self_attn.fused_qkvbfg_a_proj",
      "model.layers.37.self_attn.g_a_proj",
      "model.layers.37.self_attn.g_b_proj",
      "model.layers.37.self_attn.k_conv1d",
      "model.layers.37.self_attn.k_proj",
      "model.layers.37.self_attn.o_norm",
      "model.layers.37.self_attn.o_proj",
      "model.layers.37.self_attn.q_conv1d",
      "model.layers.37.self_attn.q_proj",
      "model.layers.37.self_attn.qkv_proj",
      "model.layers.37.self_attn.v_conv1d",
      "model.layers.37.self_attn.v_proj",
      "model.layers.38.hc_attn_base",
      "model.layers.38.hc_attn_fn",
      "model.layers.38.hc_attn_scale",
      "model.layers.38.hc_ffn_base",
      "model.layers.38.hc_ffn_fn",
      "model.layers.38.hc_ffn_scale",
      "model.layers.38.input_layernorm",
      "model.layers.38.mlp.gate",
      "model.layers.38.mlp.gate.e_score_correction_bias",
      "model.layers.38.post_attention_layernorm",
      "model.layers.38.self_attn.A_log",
      "model.layers.38.self_attn.b_proj",
      "model.layers.38.self_attn.dt_bias",
      "model.layers.38.self_attn.f_a_proj",
      "model.layers.38.self_attn.f_b_proj",
      "model.layers.38.self_attn.fused_qkvbfg_a_proj",
      "model.layers.38.self_attn.g_a_proj",
      "model.layers.38.self_attn.g_b_proj",
      "model.layers.38.self_attn.k_conv1d",
      "model.layers.38.self_attn.k_proj",
      "model.layers.38.self_attn.o_norm",
      "model.layers.38.self_attn.o_proj",
      "model.layers.38.self_attn.q_conv1d",
      "model.layers.38.self_attn.q_proj",
      "model.layers.38.self_attn.qkv_proj",
      "model.layers.38.self_attn.v_conv1d",
      "model.layers.38.self_attn.v_proj",
      "model.layers.39.hc_attn_base",
      "model.layers.39.hc_attn_fn",
      "model.layers.39.hc_attn_scale",
      "model.layers.39.hc_ffn_base",
      "model.layers.39.hc_ffn_fn",
      "model.layers.39.hc_ffn_scale",
      "model.layers.39.input_layernorm",
      "model.layers.39.mlp.gate",
      "model.layers.39.mlp.gate.e_score_correction_bias",
      "model.layers.39.post_attention_layernorm",
      "model.layers.39.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.39.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.39.self_attn.indexer.k_norm",
      "model.layers.39.self_attn.indexer.k_norm.bias",
      "model.layers.39.self_attn.indexer.weights_proj",
      "model.layers.39.self_attn.indexer.wk",
      "model.layers.39.self_attn.indexer.wq_b",
      "model.layers.39.self_attn.kv_a_layernorm",
      "model.layers.39.self_attn.kv_b_proj",
      "model.layers.39.self_attn.q_a_layernorm",
      "model.layers.4.hc_attn_base",
      "model.layers.4.hc_attn_fn",
      "model.layers.4.hc_attn_scale",
      "model.layers.4.hc_ffn_base",
      "model.layers.4.hc_ffn_fn",
      "model.layers.4.hc_ffn_scale",
      "model.layers.4.input_layernorm",
      "model.layers.4.mlp.gate",
      "model.layers.4.mlp.gate.e_score_correction_bias",
      "model.layers.4.post_attention_layernorm",
      "model.layers.4.self_attn.A_log",
      "model.layers.4.self_attn.b_proj",
      "model.layers.4.self_attn.dt_bias",
      "model.layers.4.self_attn.f_a_proj",
      "model.layers.4.self_attn.f_b_proj",
      "model.layers.4.self_attn.fused_qkvbfg_a_proj",
      "model.layers.4.self_attn.g_a_proj",
      "model.layers.4.self_attn.g_b_proj",
      "model.layers.4.self_attn.k_conv1d",
      "model.layers.4.self_attn.k_proj",
      "model.layers.4.self_attn.o_norm",
      "model.layers.4.self_attn.o_proj",
      "model.layers.4.self_attn.q_conv1d",
      "model.layers.4.self_attn.q_proj",
      "model.layers.4.self_attn.qkv_proj",
      "model.layers.4.self_attn.v_conv1d",
      "model.layers.4.self_attn.v_proj",
      "model.layers.40.hc_attn_base",
      "model.layers.40.hc_attn_fn",
      "model.layers.40.hc_attn_scale",
      "model.layers.40.hc_ffn_base",
      "model.layers.40.hc_ffn_fn",
      "model.layers.40.hc_ffn_scale",
      "model.layers.40.input_layernorm",
      "model.layers.40.mlp.gate",
      "model.layers.40.mlp.gate.e_score_correction_bias",
      "model.layers.40.post_attention_layernorm",
      "model.layers.40.self_attn.A_log",
      "model.layers.40.self_attn.b_proj",
      "model.layers.40.self_attn.dt_bias",
      "model.layers.40.self_attn.f_a_proj",
      "model.layers.40.self_attn.f_b_proj",
      "model.layers.40.self_attn.fused_qkvbfg_a_proj",
      "model.layers.40.self_attn.g_a_proj",
      "model.layers.40.self_attn.g_b_proj",
      "model.layers.40.self_attn.k_conv1d",
      "model.layers.40.self_attn.k_proj",
      "model.layers.40.self_attn.o_norm",
      "model.layers.40.self_attn.o_proj",
      "model.layers.40.self_attn.q_conv1d",
      "model.layers.40.self_attn.q_proj",
      "model.layers.40.self_attn.qkv_proj",
      "model.layers.40.self_attn.v_conv1d",
      "model.layers.40.self_attn.v_proj",
      "model.layers.41.hc_attn_base",
      "model.layers.41.hc_attn_fn",
      "model.layers.41.hc_attn_scale",
      "model.layers.41.hc_ffn_base",
      "model.layers.41.hc_ffn_fn",
      "model.layers.41.hc_ffn_scale",
      "model.layers.41.input_layernorm",
      "model.layers.41.mlp.gate",
      "model.layers.41.mlp.gate.e_score_correction_bias",
      "model.layers.41.post_attention_layernorm",
      "model.layers.41.self_attn.A_log",
      "model.layers.41.self_attn.b_proj",
      "model.layers.41.self_attn.dt_bias",
      "model.layers.41.self_attn.f_a_proj",
      "model.layers.41.self_attn.f_b_proj",
      "model.layers.41.self_attn.fused_qkvbfg_a_proj",
      "model.layers.41.self_attn.g_a_proj",
      "model.layers.41.self_attn.g_b_proj",
      "model.layers.41.self_attn.k_conv1d",
      "model.layers.41.self_attn.k_proj",
      "model.layers.41.self_attn.o_norm",
      "model.layers.41.self_attn.o_proj",
      "model.layers.41.self_attn.q_conv1d",
      "model.layers.41.self_attn.q_proj",
      "model.layers.41.self_attn.qkv_proj",
      "model.layers.41.self_attn.v_conv1d",
      "model.layers.41.self_attn.v_proj",
      "model.layers.42.hc_attn_base",
      "model.layers.42.hc_attn_fn",
      "model.layers.42.hc_attn_scale",
      "model.layers.42.hc_ffn_base",
      "model.layers.42.hc_ffn_fn",
      "model.layers.42.hc_ffn_scale",
      "model.layers.42.input_layernorm",
      "model.layers.42.mlp.gate",
      "model.layers.42.mlp.gate.e_score_correction_bias",
      "model.layers.42.post_attention_layernorm",
      "model.layers.42.self_attn.A_log",
      "model.layers.42.self_attn.b_proj",
      "model.layers.42.self_attn.dt_bias",
      "model.layers.42.self_attn.f_a_proj",
      "model.layers.42.self_attn.f_b_proj",
      "model.layers.42.self_attn.fused_qkvbfg_a_proj",
      "model.layers.42.self_attn.g_a_proj",
      "model.layers.42.self_attn.g_b_proj",
      "model.layers.42.self_attn.k_conv1d",
      "model.layers.42.self_attn.k_proj",
      "model.layers.42.self_attn.o_norm",
      "model.layers.42.self_attn.o_proj",
      "model.layers.42.self_attn.q_conv1d",
      "model.layers.42.self_attn.q_proj",
      "model.layers.42.self_attn.qkv_proj",
      "model.layers.42.self_attn.v_conv1d",
      "model.layers.42.self_attn.v_proj",
      "model.layers.43.hc_attn_base",
      "model.layers.43.hc_attn_fn",
      "model.layers.43.hc_attn_scale",
      "model.layers.43.hc_ffn_base",
      "model.layers.43.hc_ffn_fn",
      "model.layers.43.hc_ffn_scale",
      "model.layers.43.input_layernorm",
      "model.layers.43.mlp.gate",
      "model.layers.43.mlp.gate.e_score_correction_bias",
      "model.layers.43.post_attention_layernorm",
      "model.layers.43.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.43.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.43.self_attn.indexer.k_norm",
      "model.layers.43.self_attn.indexer.k_norm.bias",
      "model.layers.43.self_attn.indexer.weights_proj",
      "model.layers.43.self_attn.indexer.wk",
      "model.layers.43.self_attn.indexer.wq_b",
      "model.layers.43.self_attn.kv_a_layernorm",
      "model.layers.43.self_attn.kv_b_proj",
      "model.layers.43.self_attn.q_a_layernorm",
      "model.layers.44.hc_attn_base",
      "model.layers.44.hc_attn_fn",
      "model.layers.44.hc_attn_scale",
      "model.layers.44.hc_ffn_base",
      "model.layers.44.hc_ffn_fn",
      "model.layers.44.hc_ffn_scale",
      "model.layers.44.input_layernorm",
      "model.layers.44.mlp.gate",
      "model.layers.44.mlp.gate.e_score_correction_bias",
      "model.layers.44.post_attention_layernorm",
      "model.layers.44.self_attn.A_log",
      "model.layers.44.self_attn.b_proj",
      "model.layers.44.self_attn.dt_bias",
      "model.layers.44.self_attn.f_a_proj",
      "model.layers.44.self_attn.f_b_proj",
      "model.layers.44.self_attn.fused_qkvbfg_a_proj",
      "model.layers.44.self_attn.g_a_proj",
      "model.layers.44.self_attn.g_b_proj",
      "model.layers.44.self_attn.k_conv1d",
      "model.layers.44.self_attn.k_proj",
      "model.layers.44.self_attn.o_norm",
      "model.layers.44.self_attn.o_proj",
      "model.layers.44.self_attn.q_conv1d",
      "model.layers.44.self_attn.q_proj",
      "model.layers.44.self_attn.qkv_proj",
      "model.layers.44.self_attn.v_conv1d",
      "model.layers.44.self_attn.v_proj",
      "model.layers.45.eh_proj",
      "model.layers.45.enorm",
      "model.layers.45.hnorm",
      "model.layers.45.input_layernorm",
      "model.layers.45.mlp.gate",
      "model.layers.45.mlp.gate.e_score_correction_bias",
      "model.layers.45.post_attention_layernorm",
      "model.layers.45.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.45.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.45.self_attn.indexer.k_norm",
      "model.layers.45.self_attn.indexer.k_norm.bias",
      "model.layers.45.self_attn.indexer.weights_proj",
      "model.layers.45.self_attn.indexer.wk",
      "model.layers.45.self_attn.indexer.wq_b",
      "model.layers.45.self_attn.kv_a_layernorm",
      "model.layers.45.self_attn.kv_b_proj",
      "model.layers.45.self_attn.q_a_layernorm",
      "model.layers.45.shared_head.norm",
      "model.layers.5.hc_attn_base",
      "model.layers.5.hc_attn_fn",
      "model.layers.5.hc_attn_scale",
      "model.layers.5.hc_ffn_base",
      "model.layers.5.hc_ffn_fn",
      "model.layers.5.hc_ffn_scale",
      "model.layers.5.input_layernorm",
      "model.layers.5.mlp.gate",
      "model.layers.5.mlp.gate.e_score_correction_bias",
      "model.layers.5.post_attention_layernorm",
      "model.layers.5.self_attn.A_log",
      "model.layers.5.self_attn.b_proj",
      "model.layers.5.self_attn.dt_bias",
      "model.layers.5.self_attn.f_a_proj",
      "model.layers.5.self_attn.f_b_proj",
      "model.layers.5.self_attn.fused_qkvbfg_a_proj",
      "model.layers.5.self_attn.g_a_proj",
      "model.layers.5.self_attn.g_b_proj",
      "model.layers.5.self_attn.k_conv1d",
      "model.layers.5.self_attn.k_proj",
      "model.layers.5.self_attn.o_norm",
      "model.layers.5.self_attn.o_proj",
      "model.layers.5.self_attn.q_conv1d",
      "model.layers.5.self_attn.q_proj",
      "model.layers.5.self_attn.qkv_proj",
      "model.layers.5.self_attn.v_conv1d",
      "model.layers.5.self_attn.v_proj",
      "model.layers.6.hc_attn_base",
      "model.layers.6.hc_attn_fn",
      "model.layers.6.hc_attn_scale",
      "model.layers.6.hc_ffn_base",
      "model.layers.6.hc_ffn_fn",
      "model.layers.6.hc_ffn_scale",
      "model.layers.6.input_layernorm",
      "model.layers.6.mlp.gate",
      "model.layers.6.mlp.gate.e_score_correction_bias",
      "model.layers.6.post_attention_layernorm",
      "model.layers.6.self_attn.A_log",
      "model.layers.6.self_attn.b_proj",
      "model.layers.6.self_attn.dt_bias",
      "model.layers.6.self_attn.f_a_proj",
      "model.layers.6.self_attn.f_b_proj",
      "model.layers.6.self_attn.fused_qkvbfg_a_proj",
      "model.layers.6.self_attn.g_a_proj",
      "model.layers.6.self_attn.g_b_proj",
      "model.layers.6.self_attn.k_conv1d",
      "model.layers.6.self_attn.k_proj",
      "model.layers.6.self_attn.o_norm",
      "model.layers.6.self_attn.o_proj",
      "model.layers.6.self_attn.q_conv1d",
      "model.layers.6.self_attn.q_proj",
      "model.layers.6.self_attn.qkv_proj",
      "model.layers.6.self_attn.v_conv1d",
      "model.layers.6.self_attn.v_proj",
      "model.layers.7.hc_attn_base",
      "model.layers.7.hc_attn_fn",
      "model.layers.7.hc_attn_scale",
      "model.layers.7.hc_ffn_base",
      "model.layers.7.hc_ffn_fn",
      "model.layers.7.hc_ffn_scale",
      "model.layers.7.input_layernorm",
      "model.layers.7.mlp.gate",
      "model.layers.7.mlp.gate.e_score_correction_bias",
      "model.layers.7.post_attention_layernorm",
      "model.layers.7.self_attn.indexer.index_kpool_compress_ape",
      "model.layers.7.self_attn.indexer.index_kpool_compress_gate",
      "model.layers.7.self_attn.indexer.k_norm",
      "model.layers.7.self_attn.indexer.k_norm.bias",
      "model.layers.7.self_attn.indexer.weights_proj",
      "model.layers.7.self_attn.indexer.wk",
      "model.layers.7.self_attn.indexer.wq_b",
      "model.layers.7.self_attn.kv_a_layernorm",
      "model.layers.7.self_attn.kv_b_proj",
      "model.layers.7.self_attn.q_a_layernorm",
      "model.layers.8.hc_attn_base",
      "model.layers.8.hc_attn_fn",
      "model.layers.8.hc_attn_scale",
      "model.layers.8.hc_ffn_base",
      "model.layers.8.hc_ffn_fn",
      "model.layers.8.hc_ffn_scale",
      "model.layers.8.input_layernorm",
      "model.layers.8.mlp.gate",
      "model.layers.8.mlp.gate.e_score_correction_bias",
      "model.layers.8.post_attention_layernorm",
      "model.layers.8.self_attn.A_log",
      "model.layers.8.self_attn.b_proj",
      "model.layers.8.self_attn.dt_bias",
      "model.layers.8.self_attn.f_a_proj",
      "model.layers.8.self_attn.f_b_proj",
      "model.layers.8.self_attn.fused_qkvbfg_a_proj",
      "model.layers.8.self_attn.g_a_proj",
      "model.layers.8.self_attn.g_b_proj",
      "model.layers.8.self_attn.k_conv1d",
      "model.layers.8.self_attn.k_proj",
      "model.layers.8.self_attn.o_norm",
      "model.layers.8.self_attn.o_proj",
      "model.layers.8.self_attn.q_conv1d",
      "model.layers.8.self_attn.q_proj",
      "model.layers.8.self_attn.qkv_proj",
      "model.layers.8.self_attn.v_conv1d",
      "model.layers.8.self_attn.v_proj",
      "model.layers.9.hc_attn_base",
      "model.layers.9.hc_attn_fn",
      "model.layers.9.hc_attn_scale",
      "model.layers.9.hc_ffn_base",
      "model.layers.9.hc_ffn_fn",
      "model.layers.9.hc_ffn_scale",
      "model.layers.9.input_layernorm",
      "model.layers.9.mlp.gate",
      "model.layers.9.mlp.gate.e_score_correction_bias",
      "model.layers.9.post_attention_layernorm",
      "model.layers.9.self_attn.A_log",
      "model.layers.9.self_attn.b_proj",
      "model.layers.9.self_attn.dt_bias",
      "model.layers.9.self_attn.f_a_proj",
      "model.layers.9.self_attn.f_b_proj",
      "model.layers.9.self_attn.fused_qkvbfg_a_proj",
      "model.layers.9.self_attn.g_a_proj",
      "model.layers.9.self_attn.g_b_proj",
      "model.layers.9.self_attn.k_conv1d",
      "model.layers.9.self_attn.k_proj",
      "model.layers.9.self_attn.o_norm",
      "model.layers.9.self_attn.o_proj",
      "model.layers.9.self_attn.q_conv1d",
      "model.layers.9.self_attn.q_proj",
      "model.layers.9.self_attn.qkv_proj",
      "model.layers.9.self_attn.v_conv1d",
      "model.layers.9.self_attn.v_proj",
      "model.norm",
      "model.visual",
      "router",
      "visual",
      "visual.blocks.0.attn.k_norm",
      "visual.blocks.0.attn.proj",
      "visual.blocks.0.attn.proj.bias",
      "visual.blocks.0.attn.q_norm",
      "visual.blocks.0.attn.qkv",
      "visual.blocks.0.attn.qkv.bias",
      "visual.blocks.0.mlp.down_proj",
      "visual.blocks.0.mlp.down_proj.bias",
      "visual.blocks.0.mlp.gate_proj",
      "visual.blocks.0.mlp.gate_proj.bias",
      "visual.blocks.0.mlp.up_proj",
      "visual.blocks.0.mlp.up_proj.bias",
      "visual.blocks.0.norm1",
      "visual.blocks.0.norm2",
      "visual.blocks.1.attn.k_norm",
      "visual.blocks.1.attn.proj",
      "visual.blocks.1.attn.proj.bias",
      "visual.blocks.1.attn.q_norm",
      "visual.blocks.1.attn.qkv",
      "visual.blocks.1.attn.qkv.bias",
      "visual.blocks.1.mlp.down_proj",
      "visual.blocks.1.mlp.down_proj.bias",
      "visual.blocks.1.mlp.gate_proj",
      "visual.blocks.1.mlp.gate_proj.bias",
      "visual.blocks.1.mlp.up_proj",
      "visual.blocks.1.mlp.up_proj.bias",
      "visual.blocks.1.norm1",
      "visual.blocks.1.norm2",
      "visual.blocks.10.attn.k_norm",
      "visual.blocks.10.attn.proj",
      "visual.blocks.10.attn.proj.bias",
      "visual.blocks.10.attn.q_norm",
      "visual.blocks.10.attn.qkv",
      "visual.blocks.10.attn.qkv.bias",
      "visual.blocks.10.mlp.down_proj",
      "visual.blocks.10.mlp.down_proj.bias",
      "visual.blocks.10.mlp.gate_proj",
      "visual.blocks.10.mlp.gate_proj.bias",
      "visual.blocks.10.mlp.up_proj",
      "visual.blocks.10.mlp.up_proj.bias",
      "visual.blocks.10.norm1",
      "visual.blocks.10.norm2",
      "visual.blocks.11.attn.k_norm",
      "visual.blocks.11.attn.proj",
      "visual.blocks.11.attn.proj.bias",
      "visual.blocks.11.attn.q_norm",
      "visual.blocks.11.attn.qkv",
      "visual.blocks.11.attn.qkv.bias",
      "visual.blocks.11.mlp.down_proj",
      "visual.blocks.11.mlp.down_proj.bias",
      "visual.blocks.11.mlp.gate_proj",
      "visual.blocks.11.mlp.gate_proj.bias",
      "visual.blocks.11.mlp.up_proj",
      "visual.blocks.11.mlp.up_proj.bias",
      "visual.blocks.11.norm1",
      "visual.blocks.11.norm2",
      "visual.blocks.12.attn.k_norm",
      "visual.blocks.12.attn.proj",
      "visual.blocks.12.attn.proj.bias",
      "visual.blocks.12.attn.q_norm",
      "visual.blocks.12.attn.qkv",
      "visual.blocks.12.attn.qkv.bias",
      "visual.blocks.12.mlp.down_proj",
      "visual.blocks.12.mlp.down_proj.bias",
      "visual.blocks.12.mlp.gate_proj",
      "visual.blocks.12.mlp.gate_proj.bias",
      "visual.blocks.12.mlp.up_proj",
      "visual.blocks.12.mlp.up_proj.bias",
      "visual.blocks.12.norm1",
      "visual.blocks.12.norm2",
      "visual.blocks.13.attn.k_norm",
      "visual.blocks.13.attn.proj",
      "visual.blocks.13.attn.proj.bias",
      "visual.blocks.13.attn.q_norm",
      "visual.blocks.13.attn.qkv",
      "visual.blocks.13.attn.qkv.bias",
      "visual.blocks.13.mlp.down_proj",
      "visual.blocks.13.mlp.down_proj.bias",
      "visual.blocks.13.mlp.gate_proj",
      "visual.blocks.13.mlp.gate_proj.bias",
      "visual.blocks.13.mlp.up_proj",
      "visual.blocks.13.mlp.up_proj.bias",
      "visual.blocks.13.norm1",
      "visual.blocks.13.norm2",
      "visual.blocks.14.attn.k_norm",
      "visual.blocks.14.attn.proj",
      "visual.blocks.14.attn.proj.bias",
      "visual.blocks.14.attn.q_norm",
      "visual.blocks.14.attn.qkv",
      "visual.blocks.14.attn.qkv.bias",
      "visual.blocks.14.mlp.down_proj",
      "visual.blocks.14.mlp.down_proj.bias",
      "visual.blocks.14.mlp.gate_proj",
      "visual.blocks.14.mlp.gate_proj.bias",
      "visual.blocks.14.mlp.up_proj",
      "visual.blocks.14.mlp.up_proj.bias",
      "visual.blocks.14.norm1",
      "visual.blocks.14.norm2",
      "visual.blocks.15.attn.k_norm",
      "visual.blocks.15.attn.proj",
      "visual.blocks.15.attn.proj.bias",
      "visual.blocks.15.attn.q_norm",
      "visual.blocks.15.attn.qkv",
      "visual.blocks.15.attn.qkv.bias",
      "visual.blocks.15.mlp.down_proj",
      "visual.blocks.15.mlp.down_proj.bias",
      "visual.blocks.15.mlp.gate_proj",
      "visual.blocks.15.mlp.gate_proj.bias",
      "visual.blocks.15.mlp.up_proj",
      "visual.blocks.15.mlp.up_proj.bias",
      "visual.blocks.15.norm1",
      "visual.blocks.15.norm2",
      "visual.blocks.16.attn.k_norm",
      "visual.blocks.16.attn.proj",
      "visual.blocks.16.attn.proj.bias",
      "visual.blocks.16.attn.q_norm",
      "visual.blocks.16.attn.qkv",
      "visual.blocks.16.attn.qkv.bias",
      "visual.blocks.16.mlp.down_proj",
      "visual.blocks.16.mlp.down_proj.bias",
      "visual.blocks.16.mlp.gate_proj",
      "visual.blocks.16.mlp.gate_proj.bias",
      "visual.blocks.16.mlp.up_proj",
      "visual.blocks.16.mlp.up_proj.bias",
      "visual.blocks.16.norm1",
      "visual.blocks.16.norm2",
      "visual.blocks.17.attn.k_norm",
      "visual.blocks.17.attn.proj",
      "visual.blocks.17.attn.proj.bias",
      "visual.blocks.17.attn.q_norm",
      "visual.blocks.17.attn.qkv",
      "visual.blocks.17.attn.qkv.bias",
      "visual.blocks.17.mlp.down_proj",
      "visual.blocks.17.mlp.down_proj.bias",
      "visual.blocks.17.mlp.gate_proj",
      "visual.blocks.17.mlp.gate_proj.bias",
      "visual.blocks.17.mlp.up_proj",
      "visual.blocks.17.mlp.up_proj.bias",
      "visual.blocks.17.norm1",
      "visual.blocks.17.norm2",
      "visual.blocks.18.attn.k_norm",
      "visual.blocks.18.attn.proj",
      "visual.blocks.18.attn.proj.bias",
      "visual.blocks.18.attn.q_norm",
      "visual.blocks.18.attn.qkv",
      "visual.blocks.18.attn.qkv.bias",
      "visual.blocks.18.mlp.down_proj",
      "visual.blocks.18.mlp.down_proj.bias",
      "visual.blocks.18.mlp.gate_proj",
      "visual.blocks.18.mlp.gate_proj.bias",
      "visual.blocks.18.mlp.up_proj",
      "visual.blocks.18.mlp.up_proj.bias",
      "visual.blocks.18.norm1",
      "visual.blocks.18.norm2",
      "visual.blocks.19.attn.k_norm",
      "visual.blocks.19.attn.proj",
      "visual.blocks.19.attn.proj.bias",
      "visual.blocks.19.attn.q_norm",
      "visual.blocks.19.attn.qkv",
      "visual.blocks.19.attn.qkv.bias",
      "visual.blocks.19.mlp.down_proj",
      "visual.blocks.19.mlp.down_proj.bias",
      "visual.blocks.19.mlp.gate_proj",
      "visual.blocks.19.mlp.gate_proj.bias",
      "visual.blocks.19.mlp.up_proj",
      "visual.blocks.19.mlp.up_proj.bias",
      "visual.blocks.19.norm1",
      "visual.blocks.19.norm2",
      "visual.blocks.2.attn.k_norm",
      "visual.blocks.2.attn.proj",
      "visual.blocks.2.attn.proj.bias",
      "visual.blocks.2.attn.q_norm",
      "visual.blocks.2.attn.qkv",
      "visual.blocks.2.attn.qkv.bias",
      "visual.blocks.2.mlp.down_proj",
      "visual.blocks.2.mlp.down_proj.bias",
      "visual.blocks.2.mlp.gate_proj",
      "visual.blocks.2.mlp.gate_proj.bias",
      "visual.blocks.2.mlp.up_proj",
      "visual.blocks.2.mlp.up_proj.bias",
      "visual.blocks.2.norm1",
      "visual.blocks.2.norm2",
      "visual.blocks.20.attn.k_norm",
      "visual.blocks.20.attn.proj",
      "visual.blocks.20.attn.proj.bias",
      "visual.blocks.20.attn.q_norm",
      "visual.blocks.20.attn.qkv",
      "visual.blocks.20.attn.qkv.bias",
      "visual.blocks.20.mlp.down_proj",
      "visual.blocks.20.mlp.down_proj.bias",
      "visual.blocks.20.mlp.gate_proj",
      "visual.blocks.20.mlp.gate_proj.bias",
      "visual.blocks.20.mlp.up_proj",
      "visual.blocks.20.mlp.up_proj.bias",
      "visual.blocks.20.norm1",
      "visual.blocks.20.norm2",
      "visual.blocks.21.attn.k_norm",
      "visual.blocks.21.attn.proj",
      "visual.blocks.21.attn.proj.bias",
      "visual.blocks.21.attn.q_norm",
      "visual.blocks.21.attn.qkv",
      "visual.blocks.21.attn.qkv.bias",
      "visual.blocks.21.mlp.down_proj",
      "visual.blocks.21.mlp.down_proj.bias",
      "visual.blocks.21.mlp.gate_proj",
      "visual.blocks.21.mlp.gate_proj.bias",
      "visual.blocks.21.mlp.up_proj",
      "visual.blocks.21.mlp.up_proj.bias",
      "visual.blocks.21.norm1",
      "visual.blocks.21.norm2",
      "visual.blocks.22.attn.k_norm",
      "visual.blocks.22.attn.proj",
      "visual.blocks.22.attn.proj.bias",
      "visual.blocks.22.attn.q_norm",
      "visual.blocks.22.attn.qkv",
      "visual.blocks.22.attn.qkv.bias",
      "visual.blocks.22.mlp.down_proj",
      "visual.blocks.22.mlp.down_proj.bias",
      "visual.blocks.22.mlp.gate_proj",
      "visual.blocks.22.mlp.gate_proj.bias",
      "visual.blocks.22.mlp.up_proj",
      "visual.blocks.22.mlp.up_proj.bias",
      "visual.blocks.22.norm1",
      "visual.blocks.22.norm2",
      "visual.blocks.23.attn.k_norm",
      "visual.blocks.23.attn.proj",
      "visual.blocks.23.attn.proj.bias",
      "visual.blocks.23.attn.q_norm",
      "visual.blocks.23.attn.qkv",
      "visual.blocks.23.attn.qkv.bias",
      "visual.blocks.23.mlp.down_proj",
      "visual.blocks.23.mlp.down_proj.bias",
      "visual.blocks.23.mlp.gate_proj",
      "visual.blocks.23.mlp.gate_proj.bias",
      "visual.blocks.23.mlp.up_proj",
      "visual.blocks.23.mlp.up_proj.bias",
      "visual.blocks.23.norm1",
      "visual.blocks.23.norm2",
      "visual.blocks.3.attn.k_norm",
      "visual.blocks.3.attn.proj",
      "visual.blocks.3.attn.proj.bias",
      "visual.blocks.3.attn.q_norm",
      "visual.blocks.3.attn.qkv",
      "visual.blocks.3.attn.qkv.bias",
      "visual.blocks.3.mlp.down_proj",
      "visual.blocks.3.mlp.down_proj.bias",
      "visual.blocks.3.mlp.gate_proj",
      "visual.blocks.3.mlp.gate_proj.bias",
      "visual.blocks.3.mlp.up_proj",
      "visual.blocks.3.mlp.up_proj.bias",
      "visual.blocks.3.norm1",
      "visual.blocks.3.norm2",
      "visual.blocks.4.attn.k_norm",
      "visual.blocks.4.attn.proj",
      "visual.blocks.4.attn.proj.bias",
      "visual.blocks.4.attn.q_norm",
      "visual.blocks.4.attn.qkv",
      "visual.blocks.4.attn.qkv.bias",
      "visual.blocks.4.mlp.down_proj",
      "visual.blocks.4.mlp.down_proj.bias",
      "visual.blocks.4.mlp.gate_proj",
      "visual.blocks.4.mlp.gate_proj.bias",
      "visual.blocks.4.mlp.up_proj",
      "visual.blocks.4.mlp.up_proj.bias",
      "visual.blocks.4.norm1",
      "visual.blocks.4.norm2",
      "visual.blocks.5.attn.k_norm",
      "visual.blocks.5.attn.proj",
      "visual.blocks.5.attn.proj.bias",
      "visual.blocks.5.attn.q_norm",
      "visual.blocks.5.attn.qkv",
      "visual.blocks.5.attn.qkv.bias",
      "visual.blocks.5.mlp.down_proj",
      "visual.blocks.5.mlp.down_proj.bias",
      "visual.blocks.5.mlp.gate_proj",
      "visual.blocks.5.mlp.gate_proj.bias",
      "visual.blocks.5.mlp.up_proj",
      "visual.blocks.5.mlp.up_proj.bias",
      "visual.blocks.5.norm1",
      "visual.blocks.5.norm2",
      "visual.blocks.6.attn.k_norm",
      "visual.blocks.6.attn.proj",
      "visual.blocks.6.attn.proj.bias",
      "visual.blocks.6.attn.q_norm",
      "visual.blocks.6.attn.qkv",
      "visual.blocks.6.attn.qkv.bias",
      "visual.blocks.6.mlp.down_proj",
      "visual.blocks.6.mlp.down_proj.bias",
      "visual.blocks.6.mlp.gate_proj",
      "visual.blocks.6.mlp.gate_proj.bias",
      "visual.blocks.6.mlp.up_proj",
      "visual.blocks.6.mlp.up_proj.bias",
      "visual.blocks.6.norm1",
      "visual.blocks.6.norm2",
      "visual.blocks.7.attn.k_norm",
      "visual.blocks.7.attn.proj",
      "visual.blocks.7.attn.proj.bias",
      "visual.blocks.7.attn.q_norm",
      "visual.blocks.7.attn.qkv",
      "visual.blocks.7.attn.qkv.bias",
      "visual.blocks.7.mlp.down_proj",
      "visual.blocks.7.mlp.down_proj.bias",
      "visual.blocks.7.mlp.gate_proj",
      "visual.blocks.7.mlp.gate_proj.bias",
      "visual.blocks.7.mlp.up_proj",
      "visual.blocks.7.mlp.up_proj.bias",
      "visual.blocks.7.norm1",
      "visual.blocks.7.norm2",
      "visual.blocks.8.attn.k_norm",
      "visual.blocks.8.attn.proj",
      "visual.blocks.8.attn.proj.bias",
      "visual.blocks.8.attn.q_norm",
      "visual.blocks.8.attn.qkv",
      "visual.blocks.8.attn.qkv.bias",
      "visual.blocks.8.mlp.down_proj",
      "visual.blocks.8.mlp.down_proj.bias",
      "visual.blocks.8.mlp.gate_proj",
      "visual.blocks.8.mlp.gate_proj.bias",
      "visual.blocks.8.mlp.up_proj",
      "visual.blocks.8.mlp.up_proj.bias",
      "visual.blocks.8.norm1",
      "visual.blocks.8.norm2",
      "visual.blocks.9.attn.k_norm",
      "visual.blocks.9.attn.proj",
      "visual.blocks.9.attn.proj.bias",
      "visual.blocks.9.attn.q_norm",
      "visual.blocks.9.attn.qkv",
      "visual.blocks.9.attn.qkv.bias",
      "visual.blocks.9.mlp.down_proj",
      "visual.blocks.9.mlp.down_proj.bias",
      "visual.blocks.9.mlp.gate_proj",
      "visual.blocks.9.mlp.gate_proj.bias",
      "visual.blocks.9.mlp.up_proj",
      "visual.blocks.9.mlp.up_proj.bias",
      "visual.blocks.9.norm1",
      "visual.blocks.9.norm2",
      "visual.downsample",
      "visual.downsample.bias",
      "visual.merger.down_proj",
      "visual.merger.gate_proj",
      "visual.merger.post_projection_norm",
      "visual.merger.post_projection_norm.bias",
      "visual.merger.proj",
      "visual.merger.up_proj",
      "visual.patch_embed.proj",
      "visual.patch_embed.proj.bias",
      "visual.post_layernorm",
      "weights_proj"
    ],
    "quant_method": "fp8",
    "weight_block_size": [
      128,
      128
    ]
  },
  "text_config": {
    "attention_bias": false,
    "attention_dropout": 0.0,
    "bos_token_id": null,
    "dtype": "bfloat16",
    "eos_token_id": [
      154820,
      154827,
      154829
    ],
    "first_k_dense_replace": 3,
    "hc_eps": 1e-06,
    "hc_mult": 4,
    "hc_sinkhorn_iters": 20,
    "head_dim": 0,
    "hidden_act": "silu",
    "hidden_size": 4096,
    "index_head_dim": 128,
    "index_kpool": 4,
    "index_kpool_always_select_tail": true,
    "index_kpool_compress": true,
    "index_n_heads": 32,
    "index_share_for_mtp_iteration": true,
    "index_topk": 2048,
    "indexer_rope_interleave": true,
    "indexer_types": [
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full",
      "full"
    ],
    "initializer_range": 0.02,
    "intermediate_size": 12288,
    "kv_lora_rank": 512,
    "layer_types": [
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention",
      "linear_attention",
      "linear_attention",
      "deepseek_sparse_attention",
      "linear_attention"
    ],
    "linear_attn_config": {
      "full_attn_layers": [
        3,
        7,
        11,
        15,
        19,
        23,
        27,
        31,
        35,
        39,
        43
      ],
      "gate_lower_bound": -5.0,
      "head_dim": 128,
      "kda_layers": [
        0,
        1,
        2,
        4,
        5,
        6,
        8,
        9,
        10,
        12,
        13,
        14,
        16,
        17,
        18,
        20,
        21,
        22,
        24,
        25,
        26,
        28,
        29,
        30,
        32,
        33,
        34,
        36,
        37,
        38,
        40,
        41,
        42,
        44
      ],
      "num_heads": 64,
      "short_conv_kernel_size": 4
    },
    "linear_conv_kernel_dim": 4,
    "linear_head_dim": 128,
    "linear_lower_bound": -5.0,
    "linear_num_heads": 64,
    "max_position_embeddings": 1048576,
    "mhc": true,
    "mla_use_nope": true,
    "mlp_layer_types": [
      "dense",
      "dense",
      "dense",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse",
      "sparse"
    ],
    "model_type": "glm5_next_text",
    "moe_intermediate_size": 2048,
    "moe_router_dtype": "float32",
    "n_group": 1,
    "n_routed_experts": 288,
    "n_shared_experts": 1,
    "norm_topk_prob": true,
    "num_attention_heads": 64,
    "num_experts_per_tok": 8,
    "num_hidden_layers": 45,
    "num_key_value_heads": 64,
    "num_nextn_predict_layers": 1,
    "output_router_logits": false,
    "pad_token_id": 154820,
    "q_lora_rank": 1536,
    "qk_head_dim": 256,
    "qk_nope_head_dim": 256,
    "qk_rope_head_dim": 0,
    "rms_norm_eps": 1e-05,
    "routed_scaling_factor": 2.5,
    "router_aux_loss_coef": 0.001,
    "scoring_func": "sigmoid",
    "swiglu_limit": 10.0,
    "tie_word_embeddings": false,
    "topk_group": 1,
    "topk_method": "noaux_tc",
    "use_cache": true,
    "v_head_dim": 256,
    "vocab_size": 154880
  },
  "tie_word_embeddings": false,
  "transformers_version": "5.16.1",
  "video_end_token_id": 154833,
  "video_start_token_id": 154832,
  "video_token_id": 154855,
  "vision_config": {
    "attention_bias": true,
    "attention_dropout": 0.0,
    "depth": 24,
    "hidden_act": "silu",
    "hidden_size": 1024,
    "image_size": 448,
    "in_channels": 3,
    "initializer_range": 0.02,
    "intermediate_size": 4096,
    "model_type": "glm5_next_vision",
    "num_heads": 16,
    "out_hidden_size": 4096,
    "patch_size": 14,
    "projection_intermediate_size": 10240,
    "rms_norm_eps": 1e-05,
    "spatial_merge_size": 2,
    "swiglu_limit": 10.0,
    "temporal_patch_size": 2
  }
}

```

</details>

# 模型结构

**模型类**: `Glm5NextModel`

```
Glm5NextModel(
  (visual): Glm5NextVisionModel(
    (patch_embed): Glm5NextVisionPatchEmbed(
      (proj): Conv3d(3, 1024, kernel_size=(2, 14, 14), stride=(2, 14, 14))
    )
    (rotary_pos_emb): Glm5NextVisionRotaryEmbedding()
    (blocks): ModuleList(
      (0-23): 24 x Glm5NextVisionBlock(
        (norm1): Glm5NextRMSNorm((1024,), eps=1e-05)
        (norm2): Glm5NextRMSNorm((1024,), eps=1e-05)
        (attn): Glm5NextVisionAttention(
          (qkv): Linear(in_features=1024, out_features=3072, bias=True)
          (proj): Linear(in_features=1024, out_features=1024, bias=True)
          (q_norm): Glm5NextRMSNorm((64,), eps=1e-05)
          (k_norm): Glm5NextRMSNorm((64,), eps=1e-05)
        )
        (mlp): Glm5NextVisionMLP(
          (gate_proj): Linear(in_features=1024, out_features=4096, bias=True)
          (up_proj): Linear(in_features=1024, out_features=4096, bias=True)
          (down_proj): Linear(in_features=4096, out_features=1024, bias=True)
          (act_fn): SiLUActivation()
        )
      )
    )
    (merger): Glm5NextVisionPatchMerger(
      (proj): Linear(in_features=4096, out_features=4096, bias=False)
      (post_projection_norm): LayerNorm((4096,), eps=1e-05, elementwise_affine=True, bias=True)
      (gate_proj): Linear(in_features=4096, out_features=10240, bias=False)
      (up_proj): Linear(in_features=4096, out_features=10240, bias=False)
      (down_proj): Linear(in_features=10240, out_features=4096, bias=False)
      (act1): GELU(approximate='none')
      (act_fn): SiLUActivation()
    )
    (downsample): Conv2d(1024, 4096, kernel_size=(2, 2), stride=(2, 2))
    (post_layernorm): Glm5NextRMSNorm((1024,), eps=1e-05)
  )
  (language_model): Glm5NextTextModel(
    (embed_tokens): Embedding(154880, 4096, padding_idx=154820)
    (layers): ModuleList(
      (0-2): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMLP(
          (gate_proj): Linear(in_features=4096, out_features=12288, bias=False)
          (up_proj): Linear(in_features=4096, out_features=12288, bias=False)
          (down_proj): Linear(in_features=12288, out_features=4096, bias=False)
          (act_fn): SiLUActivation()
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (3): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (4-6): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (7): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (8-10): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (11): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (12-14): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (15): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (16-18): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (19): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (20-22): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (23): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (24-26): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (27): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (28-30): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (31): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (32-34): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (35): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (36-38): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (39): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (40-42): 3 x Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (43): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextAttention(
          (q_a_proj): Linear(in_features=4096, out_features=1536, bias=False)
          (q_a_layernorm): Glm5NextTextRMSNorm((1536,), eps=1e-05)
          (q_b_proj): Linear(in_features=1536, out_features=16384, bias=False)
          (kv_a_proj_with_mqa): Linear(in_features=4096, out_features=512, bias=False)
          (kv_a_layernorm): Glm5NextTextRMSNorm((512,), eps=1e-05)
          (kv_b_proj): Linear(in_features=512, out_features=32768, bias=False)
          (o_proj): Linear(in_features=16384, out_features=4096, bias=False)
          (indexer): Glm5NextTextIndexer(
            (wq_b): Linear(in_features=1536, out_features=4096, bias=False)
            (wk): Linear(in_features=4096, out_features=128, bias=False)
            (k_norm): LayerNorm((128,), eps=1e-06, elementwise_affine=True, bias=True)
            (weights_proj): Linear(in_features=4096, out_features=32, bias=False)
          )
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
      (44): Glm5NextTextDecoderLayer(
        (self_attn): Glm5NextTextLinearAttention(
          (q_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (k_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (v_proj): Linear(in_features=4096, out_features=8192, bias=False)
          (conv1d): Conv1d(24576, 24576, kernel_size=(4,), stride=(1,), padding=(3,), groups=24576, bias=False)
          (forget_gate): Glm5NextTextForgetGate(
            (f_a_proj): Linear(in_features=4096, out_features=128, bias=False)
            (f_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          )
          (b_proj): Linear(in_features=4096, out_features=64, bias=False)
          (g_a_proj): Linear(in_features=4096, out_features=128, bias=False)
          (g_b_proj): Linear(in_features=128, out_features=8192, bias=False)
          (o_norm): Glm5NextTextRMSNormGated()
          (o_proj): Linear(in_features=8192, out_features=4096, bias=False)
        )
        (mlp): Glm5NextTextMoE(
          (experts): Glm5NextTextExperts()
          (gate): Glm5NextTextTopkRouter()
          (shared_experts): Glm5NextTextMLP(
            (gate_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (up_proj): Linear(in_features=4096, out_features=2048, bias=False)
            (down_proj): Linear(in_features=2048, out_features=4096, bias=False)
            (act_fn): SiLUActivation()
          )
        )
        (input_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (post_attention_layernorm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
        (attn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
        (ffn_hc): Glm5NextTextHyperConnection(
          (input_norm): Glm5NextTextUnweightedRMSNorm()
        )
      )
    )
    (norm): Glm5NextTextRMSNorm((4096,), eps=1e-05)
    (hc_head): Glm5NextTextHyperHead()
  )
)
```

# 权重统计

- **权重文件**: 62 个 `safetensors` 文件
- **文件总大小**: 305.79 GB
- **权重张量数**: 76,108
- **参数总量**: 321,342,220,638
- **张量累计大小**: 305.78 GB
- **压缩**: 76108 → 93 行

<details><summary>详细权重列表</summary>

| 权重名称 | 形状 | 数据类型 | 大小 | 文件 |
| --- | --- | --- | --- | --- |
| `lm_head.weight` | `[154880, 4096]` | `torch.bfloat16` | 1.18 GB | model-00001-of-00062.safetensors |
| `model.language_model.embed_tokens.weight` | `[154880, 4096]` | `torch.bfloat16` | 1.18 GB | model-00001-of-00062.safetensors |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.A_log` (×34 layers) | `[64]` | `torch.float32` | 8.50 KB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.b_proj.weight` (×34 layers) | `[64, 4096]` | `torch.bfloat16` | 17.00 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.dt_bias` (×34 layers) | `[8192]` | `torch.float32` | 1.06 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.f_a_proj.weight` (×34 layers) | `[128, 4096]` | `torch.bfloat16` | 34.00 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.f_b_proj.weight` (×34 layers) | `[8192, 128]` | `torch.bfloat16` | 68.00 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.g_a_proj.weight` (×34 layers) | `[128, 4096]` | `torch.bfloat16` | 34.00 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.g_b_proj.weight` (×34 layers) | `[8192, 128]` | `torch.bfloat16` | 68.00 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.k_conv1d.weight` (×34 layers) | `[8192, 1, 4]` | `torch.bfloat16` | 2.12 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.k_proj.weight` (×34 layers) | `[8192, 4096]` | `torch.bfloat16` | 2.12 GB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.o_norm.weight` (×34 layers) | `[128]` | `torch.bfloat16` | 8.50 KB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.o_proj.weight` (×34 layers) | `[4096, 8192]` | `torch.bfloat16` | 2.12 GB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.q_conv1d.weight` (×34 layers) | `[8192, 1, 4]` | `torch.bfloat16` | 2.12 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.q_proj.weight` (×34 layers) | `[8192, 4096]` | `torch.bfloat16` | 2.12 GB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.v_conv1d.weight` (×34 layers) | `[8192, 1, 4]` | `torch.bfloat16` | 2.12 MB | Multi Files |
| `model.language_model.layers.0-2,4-6,8-10,12-14,16-18,20-22,24-26,28-30,32-34,36-38,40-42,44.self_attn.v_proj.weight` (×34 layers) | `[8192, 4096]` | `torch.bfloat16` | 2.12 GB | Multi Files |
| `model.language_model.layers.0-2.mlp.down_proj.weight` (×3 layers) | `[4096, 12288]` | `torch.float8_e4m3fn` | 144.00 MB | Multi Files |
| `model.language_model.layers.0-2.mlp.down_proj.weight_scale_inv` (×3 layers) | `[32, 96]` | `torch.float32` | 36.00 KB | Multi Files |
| `model.language_model.layers.0-2.mlp.gate_proj.weight` (×3 layers) | `[12288, 4096]` | `torch.float8_e4m3fn` | 144.00 MB | Multi Files |
| `model.language_model.layers.0-2.mlp.gate_proj.weight_scale_inv` (×3 layers) | `[96, 32]` | `torch.float32` | 36.00 KB | Multi Files |
| `model.language_model.layers.0-2.mlp.up_proj.weight` (×3 layers) | `[12288, 4096]` | `torch.float8_e4m3fn` | 144.00 MB | Multi Files |
| `model.language_model.layers.0-2.mlp.up_proj.weight_scale_inv` (×3 layers) | `[96, 32]` | `torch.float32` | 36.00 KB | Multi Files |
| `model.language_model.layers.0-44.hc_attn_base` (×45 layers) | `[24]` | `torch.float32` | 4.22 KB | Multi Files |
| `model.language_model.layers.0-44.hc_attn_fn` (×45 layers) | `[24, 16384]` | `torch.bfloat16` | 33.75 MB | Multi Files |
| `model.language_model.layers.0-44.hc_attn_scale` (×45 layers) | `[3]` | `torch.float32` | 540.00 B | Multi Files |
| `model.language_model.layers.0-44.hc_ffn_base` (×45 layers) | `[24]` | `torch.float32` | 4.22 KB | Multi Files |
| `model.language_model.layers.0-44.hc_ffn_fn` (×45 layers) | `[24, 16384]` | `torch.bfloat16` | 33.75 MB | Multi Files |
| `model.language_model.layers.0-44.hc_ffn_scale` (×45 layers) | `[3]` | `torch.float32` | 540.00 B | Multi Files |
| `model.language_model.layers.0-45.input_layernorm.weight` (×46 layers) | `[4096]` | `torch.bfloat16` | 368.00 KB | Multi Files |
| `model.language_model.layers.0-45.post_attention_layernorm.weight` (×46 layers) | `[4096]` | `torch.bfloat16` | 368.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.indexer.index_kpool_compress_ape` (×12 layers) | `[4, 128]` | `torch.bfloat16` | 12.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.indexer.index_kpool_compress_gate` (×12 layers) | `[128, 4096]` | `torch.bfloat16` | 12.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.indexer.k_norm.bias` (×12 layers) | `[128]` | `torch.bfloat16` | 3.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.indexer.k_norm.weight` (×12 layers) | `[128]` | `torch.bfloat16` | 3.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.indexer.weights_proj.weight` (×12 layers) | `[32, 4096]` | `torch.bfloat16` | 3.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.indexer.wk.weight` (×12 layers) | `[128, 4096]` | `torch.bfloat16` | 12.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.indexer.wq_b.weight` (×12 layers) | `[4096, 1536]` | `torch.bfloat16` | 144.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.kv_a_layernorm.weight` (×12 layers) | `[512]` | `torch.bfloat16` | 12.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.kv_a_proj_with_mqa.weight` (×12 layers) | `[512, 4096]` | `torch.float8_e4m3fn` | 24.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.kv_a_proj_with_mqa.weight_scale_inv` (×12 layers) | `[4, 32]` | `torch.float32` | 6.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.kv_b_proj.weight` (×12 layers) | `[32768, 512]` | `torch.bfloat16` | 384.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.o_proj.weight` (×12 layers) | `[4096, 16384]` | `torch.float8_e4m3fn` | 768.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.o_proj.weight_scale_inv` (×12 layers) | `[32, 128]` | `torch.float32` | 192.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.q_a_layernorm.weight` (×12 layers) | `[1536]` | `torch.bfloat16` | 36.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.q_a_proj.weight` (×12 layers) | `[1536, 4096]` | `torch.float8_e4m3fn` | 72.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.q_a_proj.weight_scale_inv` (×12 layers) | `[12, 32]` | `torch.float32` | 18.00 KB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.q_b_proj.weight` (×12 layers) | `[16384, 1536]` | `torch.float8_e4m3fn` | 288.00 MB | Multi Files |
| `model.language_model.layers.3,7,...,39,43,45.self_attn.q_b_proj.weight_scale_inv` (×12 layers) | `[128, 12]` | `torch.float32` | 72.00 KB | Multi Files |
| `model.language_model.layers.3-45.mlp.experts.0-287.down_proj.weight` (×43 layers, ×288 experts) | `[4096, 2048]` | `torch.float8_e4m3fn` | 96.75 GB | Multi Files |
| `model.language_model.layers.3-45.mlp.experts.0-287.down_proj.weight_scale_inv` (×43 layers, ×288 experts) | `[32, 16]` | `torch.float32` | 24.19 MB | Multi Files |
| `model.language_model.layers.3-45.mlp.experts.0-287.gate_proj.weight` (×43 layers, ×288 experts) | `[2048, 4096]` | `torch.float8_e4m3fn` | 96.75 GB | Multi Files |
| `model.language_model.layers.3-45.mlp.experts.0-287.gate_proj.weight_scale_inv` (×43 layers, ×288 experts) | `[16, 32]` | `torch.float32` | 24.19 MB | Multi Files |
| `model.language_model.layers.3-45.mlp.experts.0-287.up_proj.weight` (×43 layers, ×288 experts) | `[2048, 4096]` | `torch.float8_e4m3fn` | 96.75 GB | Multi Files |
| `model.language_model.layers.3-45.mlp.experts.0-287.up_proj.weight_scale_inv` (×43 layers, ×288 experts) | `[16, 32]` | `torch.float32` | 24.19 MB | Multi Files |
| `model.language_model.layers.3-45.mlp.gate.e_score_correction_bias` (×43 layers) | `[288]` | `torch.float32` | 48.38 KB | Multi Files |
| `model.language_model.layers.3-45.mlp.gate.weight` (×43 layers) | `[288, 4096]` | `torch.bfloat16` | 96.75 MB | Multi Files |
| `model.language_model.layers.3-45.mlp.shared_experts.down_proj.weight` (×43 layers) | `[4096, 2048]` | `torch.float8_e4m3fn` | 344.00 MB | Multi Files |
| `model.language_model.layers.3-45.mlp.shared_experts.down_proj.weight_scale_inv` (×43 layers) | `[32, 16]` | `torch.float32` | 86.00 KB | Multi Files |
| `model.language_model.layers.3-45.mlp.shared_experts.gate_proj.weight` (×43 layers) | `[2048, 4096]` | `torch.float8_e4m3fn` | 344.00 MB | Multi Files |
| `model.language_model.layers.3-45.mlp.shared_experts.gate_proj.weight_scale_inv` (×43 layers) | `[16, 32]` | `torch.float32` | 86.00 KB | Multi Files |
| `model.language_model.layers.3-45.mlp.shared_experts.up_proj.weight` (×43 layers) | `[2048, 4096]` | `torch.float8_e4m3fn` | 344.00 MB | Multi Files |
| `model.language_model.layers.3-45.mlp.shared_experts.up_proj.weight_scale_inv` (×43 layers) | `[16, 32]` | `torch.float32` | 86.00 KB | Multi Files |
| `model.language_model.layers.45.eh_proj.weight` | `[4096, 8192]` | `torch.bfloat16` | 64.00 MB | model-00001-of-00062.safetensors |
| `model.language_model.layers.45.enorm.weight` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00001-of-00062.safetensors |
| `model.language_model.layers.45.hnorm.weight` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00001-of-00062.safetensors |
| `model.language_model.layers.45.shared_head.norm.weight` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00002-of-00062.safetensors |
| `model.language_model.norm.weight` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.attn.k_norm.weight` (×24 blocks) | `[64]` | `torch.bfloat16` | 3.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.attn.proj.bias` (×24 blocks) | `[1024]` | `torch.bfloat16` | 48.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.attn.proj.weight` (×24 blocks) | `[1024, 1024]` | `torch.bfloat16` | 48.00 MB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.attn.q_norm.weight` (×24 blocks) | `[64]` | `torch.bfloat16` | 3.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.attn.qkv.bias` (×24 blocks) | `[3072]` | `torch.bfloat16` | 144.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.attn.qkv.weight` (×24 blocks) | `[3072, 1024]` | `torch.bfloat16` | 144.00 MB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.mlp.down_proj.bias` (×24 blocks) | `[1024]` | `torch.bfloat16` | 48.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.mlp.down_proj.weight` (×24 blocks) | `[1024, 4096]` | `torch.bfloat16` | 192.00 MB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.mlp.gate_proj.bias` (×24 blocks) | `[4096]` | `torch.bfloat16` | 192.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.mlp.gate_proj.weight` (×24 blocks) | `[4096, 1024]` | `torch.bfloat16` | 192.00 MB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.mlp.up_proj.bias` (×24 blocks) | `[4096]` | `torch.bfloat16` | 192.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.mlp.up_proj.weight` (×24 blocks) | `[4096, 1024]` | `torch.bfloat16` | 192.00 MB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.norm1.weight` (×24 blocks) | `[1024]` | `torch.bfloat16` | 48.00 KB | model-00062-of-00062.safetensors |
| `model.visual.blocks.0-23.norm2.weight` (×24 blocks) | `[1024]` | `torch.bfloat16` | 48.00 KB | model-00062-of-00062.safetensors |
| `model.visual.downsample.bias` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00062-of-00062.safetensors |
| `model.visual.downsample.weight` | `[4096, 1024, 2, 2]` | `torch.bfloat16` | 32.00 MB | model-00062-of-00062.safetensors |
| `model.visual.merger.down_proj.weight` | `[4096, 10240]` | `torch.bfloat16` | 80.00 MB | model-00062-of-00062.safetensors |
| `model.visual.merger.gate_proj.weight` | `[10240, 4096]` | `torch.bfloat16` | 80.00 MB | model-00062-of-00062.safetensors |
| `model.visual.merger.post_projection_norm.bias` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00062-of-00062.safetensors |
| `model.visual.merger.post_projection_norm.weight` | `[4096]` | `torch.bfloat16` | 8.00 KB | model-00062-of-00062.safetensors |
| `model.visual.merger.proj.weight` | `[4096, 4096]` | `torch.bfloat16` | 32.00 MB | model-00062-of-00062.safetensors |
| `model.visual.merger.up_proj.weight` | `[10240, 4096]` | `torch.bfloat16` | 80.00 MB | model-00062-of-00062.safetensors |
| `model.visual.patch_embed.proj.bias` | `[1024]` | `torch.bfloat16` | 2.00 KB | model-00062-of-00062.safetensors |
| `model.visual.patch_embed.proj.weight` | `[1024, 3, 2, 14, 14]` | `torch.bfloat16` | 2.30 MB | model-00062-of-00062.safetensors |
| `model.visual.post_layernorm.weight` | `[1024]` | `torch.bfloat16` | 2.00 KB | model-00062-of-00062.safetensors |

</details>

