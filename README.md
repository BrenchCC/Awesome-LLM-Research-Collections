# Awesome-LLM-Research-Collections

> Language: English | [中文](README.zh-CN.md)

> A Tool Recommend for read paper faster: [幻觉翻译](https://hjfy.top/)

# Contents

- [Attention](#attention)
  - [Attention Architecture](#attention-architecture)
  - [Retrieval Heads](#retrieval-heads)
- [LLMs](#llms)
  - [Foundation Models](#foundation-models)
  - [Inference](#inference)
  - [Interpretability](#interpretability)
  - [Detection](#detection)
  - [Evaluation](#evaluation)
- [Multimodal LLMs](#multimodal-llms)
  - [Video Generation](#video-generation)
  - [Vision-Language](#vision-language)
  - [Multimodal Reasoning](#multimodal-reasoning)
  - [VLA](#vla)
- [Embeddings](#embeddings)
- [Structured Data](#structured-data)
- [SFT](#sft)
  - [SFT Methods](#sft-methods)
- [Training](#training)
  - [Data Preparation](#data-preparation)
  - [Optimization](#optimization)
  - [Distillation](#distillation)
- [Reinforcement Learning](#reinforcement-learning)
  - [Policy Optimization](#policy-optimization)
  - [OPD](#opd)
  - [Reward Modeling](#reward-modeling)
  - [Video Generation RL](#video-generation-rl)
  - [Multimodal RL](#multimodal-rl)
  - [Reasoning RL](#reasoning-rl)
  - [Agentic RL](#agentic-rl)
  - [VLA RL](#vla-rl)
- [Agents Application](#agents-application)
  - [Computer Use](#computer-use)
  - [Tool Use](#tool-use)
  - [Web Agents](#web-agents)
  - [Data Agents](#data-agents)
  - [AI Research](#ai-research)
  - [Agent Skills](#agent-skills)
  - [Agent Development](#agent-development)
  - [Agent Evaluation](#agent-evaluation)
  - [Memory](#memory)
- [Vision](#vision)
  - [Vision Encoders](#vision-encoders)
  - [Generative Visual Perception](#generative-visual-perception)
  - [Object Detection](#object-detection)
  - [OCR](#ocr)
  - [Semantic Correspondence](#semantic-correspondence)
- [Auto-Prompt](#auto-prompt)
  - [Prompt Optimization](#prompt-optimization)
  - [Judge Prompting](#judge-prompting)
- [Notes](#notes)
  - [Paper Readings](#paper-readings)
  - [Technical Reflections](#technical-reflections)
- [Blogs](#blogs)

# Attention

## Attention Architecture

- **ReSink: Why Retaining Recurrent State Breaks Attention Sinks in Hybrid LLM** (2026.12) \
  **Description**: In hybrid LLMs, carrying recurrent state across a KV cache eviction boundary can erase the attention sink and cause repetitive generation. ReSink computes only the boundary token from a zero linear state and preserves the prefix state for subsequent tokens, restoring the sink without retraining or extra KV slots. \
  <a href="https://arxiv.org/abs/2612.32186"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Muir: Linear Attention with Sensitivity-Allocated Gating and Matched-Filter Readout** (2026.11) \
  **Description**: Muir improves gated delta-rule linear attention by allocating lower-rank capacity to less sensitive erase gates, using matched-filter readout to reduce state interference, and introducing a stable parallel update. It improves language modeling and long-context recall over Gated DeltaNet-2 while matching its throughput. \
  <a href="https://arxiv.org/abs/2611.08376"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **DepthGraft: Structural Regularization through Hierarchical Cross-Layer KV Reconstruction** (2026.11) \
  **Description**: DepthGraft reconstructs deep-layer keys and values from stride-aligned shallow and middle layers, using cross-layer KV reuse to distribute gradients and regularize KV representations. Across dense and MoE models, it improves downstream performance while reducing KV-cache storage by roughly one third and enabling earlier prefill completion. \
  <a href="https://arxiv.org/abs/2611.03142"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/jianke0604/DepthGraft"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **Mixture-of-Loops Transformer** (2026.11) \
  **Description**: Mixture-of-Loops Transformer uses attention over selectively reused key-value memory across layers and loops to balance expressivity and efficiency. Its U-shaped variant separates memory construction from prediction and skips unused decoder traversals, improving pretraining efficiency while matching non-looped inference latency in the reported small-scale setting. \
  <a href="https://arxiv.org/abs/2611.34923"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/hustvl/MoLT"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **FlashMemory-DeepSeek-V4: Lightning Index Ultra-Long Context via Lookahead Sparse Attention** (2026.06) \
  **Description**: This paper proposes Lookahead Sparse Attention, which uses a separately trained neural memory indexer to predict future context needs and retain only query-critical KV chunks on GPU. FlashMemory reduces the physical KV cache footprint to 13.5% of full-context attention on average while preserving or slightly improving long-context accuracy. \
  <a href="https://arxiv.org/abs/2606.09079"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/libertywing/FlashMemory-Deepseek-V4"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/libertywing/FlashMemory-Deepseek-V4"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **MiniMax Sparse Attention** (2026.06) \
  **Description**: This paper introduces MiniMax Sparse Attention, a blockwise sparse attention mechanism built on GQA that uses a lightweight Index Branch to select group-specific Top-k KV blocks before exact sparse attention. Co-designed GPU kernels turn the sparsity into large practical speedups at million-token context while maintaining performance close to dense GQA. \
  <a href="https://arxiv.org/abs/2606.13392"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/MiniMax-AI/MSA"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/MiniMaxAI/MiniMax-M3"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **GQLA: Group-Query Latent Attention for Hardware-Adaptive Large Language Model Decoding** (2026.05) \
  **Description**: This paper proposes Group-Query Latent Attention, a minimal MLA modification that exposes both MQA-absorb and GQA decoding paths from the same trained weights. The runtime can select the path that matches target hardware without retraining or custom kernels, enabling H100-style compressed decoding, H20-oriented GQA plus MTP, and up to 8-way zero-redundancy tensor parallelism. \
  <a href="https://arxiv.org/abs/2605.15250"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/MuLabPKU/TransArch/tree/main/GQLA_preprint"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Attention Residuals** (2026.03) \
  **Description**: This work replaces fixed residual accumulation with attention over previous layer outputs, enabling input-dependent depth-wise aggregation and reducing PreNorm-induced representation dilution. It also introduces Block AttnRes for scalable training with lower memory and communication overhead. \
  <a href="https://arxiv.org/abs/2603.15031"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/MoonshotAI/Attention-Residuals"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **Kimi Linear: An Expressive, Efficient Attention Architecture** (2025.10) \
  **Description**: This paper introduces Kimi Linear, a hybrid architecture whose Kimi Delta Attention module combines fine-grained gating with an efficient chunkwise algorithm based on specialized diagonal-plus-low-rank transitions. A 48B-parameter model with 3B activated parameters outperforms full MLA under the same training recipe while reducing KV cache usage by up to 75% and delivering up to 6× decoding throughput at a 1M-token context. \
  <a href="https://arxiv.org/abs/2510.26692"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/MoonshotAI/Kimi-Linear"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/moonshotai/kimi-linear-a3b"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **RoFormer: Enhanced Transformer with Rotary Position Embedding** (2021.04) \
  **Description**: This paper introduces Rotary Position Embedding (RoPE), which encodes absolute positions through rotations while making self-attention explicitly depend on relative positions. RoPE supports flexible sequence lengths, distance-aware dependency decay, and relative position encoding for linear self-attention. \
  <a href="https://arxiv.org/abs/2104.09864"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/ZhuiyiTechnology/roformer"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/junnyu/roformer_chinese_base"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Fast Transformer Decoding: One Write-Head is All You Need** (2019.11) \
  **Description**: This paper introduces multi-query attention, sharing keys and values across attention heads to reduce the memory-bandwidth cost of incremental Transformer decoding. The variant speeds up decoding substantially while incurring only minor quality degradation relative to multi-head attention baselines. \
  <a href="https://arxiv.org/abs/1911.02150"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

## Retrieval Heads

- **A Broader Look into MLLM's Retrieval Heads** (2026.10) \
  **Description**: Across 18 language, vision-language, and omni-modal checkpoints, this paper finds that a sparse set of retrieval attention heads is largely shared across modalities and retained during modality adaptation; ablating these heads sharply impairs audio-visual retrieval. Training their attention with a ranking objective improves Qwen3-VL-8B's page Recall@1 on MMDocIR by 6.03 points. \
  <a href="https://arxiv.org/abs/2610.32411"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

# LLMs

## Foundation Models

- **Recurloop Transformer: Superposition Across Depth and Tokens** (2026.12) \
  **Description**: Recurloop reuses shared Transformer layers within tokens and carries final hidden states across tokens, using gated feedback and asymmetric two-stream routing to avoid conflicts between current-token and historical information. At matched tokens and FLOPs, it improves over standard and looped baselines from 113M to 1.3B parameters, reaching up to 2.39x FLOP efficiency. \
  <a href="https://arxiv.org/abs/2612.03907"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/zgcagi/Recurloop"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/zgcagi/recurloop"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **MiniMax-M4: Scaling Model Intelligence Under Compute Constraints** (2026.12) \
  **Description**: MiniMax-M4 is a natively multimodal MoE foundation model with 2.74T total parameters, 66B active parameters per token, and a 1M-token context window. It combines hardware-aware model-system co-design, sparse attention and SSD-backed KV caching, and multi-teacher on-policy distillation to scale training and inference under compute constraints. \
  <a href="https://arxiv.org/abs/2612.11484"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.minimax.io/blog/m4"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **INTELLECT-4: Technical Report** (2026.12) \
  **Description**: Prime Intellect developed INTELLECT-4, a 284B-parameter mixture-of-experts model, by applying supervised fine-tuning and asynchronous reinforcement learning to DeepSeek-V4-Flash-Base. Trained in prime-agent to use a persistent Python kernel to call tools, compact context, and delegate subtasks, it outperformed DeepSeek-V4-Flash-0731, a model derived from the same base, on 13 of 14 agentic benchmarks. \
  <a href="https://arxiv.org/abs/2612.35428"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.primeintellect.ai/blog/intellect-4"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/PrimeIntellect-ai/prime-rl"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/PrimeIntellect/INTELLECT-4"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **BDH-CQ: In-Context Learning with Recurrent Latent Reasoning** (2026.08) \
  **Description**: BDH-CQ combines in-context learning through continuously updated recurrent memory with iterative reasoning in a high-dimensional latent space, without verbalizing intermediate reasoning. On ARC-AGI-1, its 150M-parameter configuration attains 29.5% pass@2 at a computed cost of $0.0007 per task, improving the reported cost-accuracy frontier. \
  <a href="https://arxiv.org/abs/2608.09888"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/pathwaycom/arc-task-gen"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability** (2026.08) \
  **Description**: Qwen3.8-Flash-Next combines hybrid Gated DeltaNet and sparse attention, gated residual branches, and host-memory n-gram embeddings in a 125B-parameter MoE backbone with 6B parameters activated per token. Joint architecture and Muon optimizer ablations examine downstream quality, training and inference costs, and stability, yielding competitive pretraining performance at roughly one-ninth the predecessor's training FLOPs. \
  <a href="https://arxiv.org/abs/2608.30320"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://qwen.ai/blog?id=qwen3.8-flash-next"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen3.8-Flash-Next"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/Qwen/Qwen3.8-Flash-Next"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Kimi K3: Open Frontier Intelligence** (2026.07) \
  **Description**: Kimi K3 is a 2.8T-parameter MoE foundation model with 104B activated parameters, native vision, and a 1-million-token context window, built on Kimi Delta Attention, Attention Residuals, and Stable LatentMoE. These architectural and training advances improve overall scaling efficiency by about 2.5× over Kimi K2 and support frontier-level long-horizon coding, agentic, reasoning, and vision performance. \
  <a href="https://arxiv.org/abs/2607.24653"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.kimi.com/blog/kimi-k3"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MoonshotAI/Kimi-K3"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/moonshotai/Kimi-K3"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **The MiniMax-M2 Series: Mini Activations Unleashing Max Real-World Intelligence** (2026.05) \
  **Description**: This technical report presents the MiniMax-M2 series, MoE language models with a small active-parameter footprint designed for real-world agentic deployment. It combines agent-driven verifiable data pipelines, the Forge agent-native RL system, and early self-evolution in M2.7 to improve coding, deep-search, office-task, and reasoning performance. \
  <a href="https://arxiv.org/abs/2605.26494"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.minimax.io/blog/minimax-m27"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MiniMax-AI/MiniMax-M2.7"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/MiniMaxAI/MiniMax-M2.7"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **The Latent Space: Foundation, Evolution, Mechanism, Ability, and Outlook** (2026.04) \
  **Description**: This survey argues that continuous latent space is becoming a native computational substrate for language-based models, addressing the inefficiencies of explicit token-level generation such as redundancy, discretization bottlenecks, and semantic loss. It further organizes the field through mechanism and ability perspectives, and outlines key open challenges for future research. \
  <a href="https://arxiv.org/abs/2604.02029"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/YU-deep/Awesome-Latent-Space"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence** (2026.04) \
  **Description**: DeepSeek-V4 introduces 1.6T-parameter Pro and 284B-parameter Flash MoE language models, both supporting one-million-token contexts. Its hybrid Compressed Sparse Attention and Heavily Compressed Attention, Manifold-Constrained Hyper-Connections, and Muon optimizer improve long-context efficiency, with Pro using 27% of DeepSeek-V3.2's single-token inference FLOPs and 10% of its KV cache in the one-million-token setting. \
  <a href="https://arxiv.org/abs/2606.19348"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://deepseek.com/en/news/v4-preview/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://huggingface.co/collections/deepseek-ai/deepseek-v4"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **GLM-5: from Vibe Coding to Agentic Engineering** (2026.02) \
  **Description**: GLM-5 is a next-generation foundation model targeting long-horizon agentic engineering, with reduced training and inference cost and preserved long-context capability. It introduces asynchronous RL infrastructure and agent RL algorithms to improve post-training efficiency and real-world coding performance. \
  <a href="https://arxiv.org/abs/2602.15763"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://z.ai/blog/glm-5"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/zai-org/GLM-5"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/zai-org/GLM-5"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Kimi K2.5: Visual Agentic Intelligence** (2026.02) \
  **Description**: This paper introduces an open-source multimodal agentic model that jointly optimizes text and vision through unified pretraining, SFT, and reinforcement learning. It also proposes Agent Swarm, a parallel orchestration framework for decomposing and executing complex tasks with coordinated agents. \
  <a href="https://arxiv.org/abs/2602.02276"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.kimi.com/ai-models/kimi-k2-5"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MoonshotAI/Kimi-K2.5"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/moonshotai/Kimi-K2.5"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **MiMo-V2-Flash Technical Report** (2026.01) \
  **Description**: MiMo-V2-Flash is a 309B-parameter MoE foundation model with 15B active parameters, built for fast reasoning, coding, and agentic workloads through hybrid sliding-window/global attention, 27T-token pretraining, and long-context extension to 256k. It introduces Multi-Teacher On-Policy Distillation for scalable post-training and repurposes multi-token prediction as a draft model for speculative decoding speedups. \
  <a href="https://arxiv.org/abs/2601.02780"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/xiaomimimo/MiMo-V2-Flash"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/XiaomiMiMo/MiMo-V2-Flash"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models** (2026.01) \
  **Description**: This paper introduces conditional memory as a sparsity axis complementary to MoE, instantiated by Engram for constant-time lookup of static knowledge. A scaling law guides the allocation between neural computation and memory, enabling Engram models to improve knowledge, reasoning, code, math, and long-context retrieval at matched parameters and FLOPs. \
  <a href="https://arxiv.org/abs/2601.07372"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/deepseek-ai/Engram"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models** (2025.12) \
  **Description**: DeepSeek-V3.2 is an open large language model that combines efficient long-context computation with strong reasoning and agent performance. Its key ingredients include DeepSeek Sparse Attention, scalable RL post-training, and a large-scale agentic task synthesis pipeline for improving tool-use generalization and instruction-following robustness. \
  <a href="https://arxiv.org/abs/2512.02556"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://api-docs.deepseek.com/news/news251201"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://huggingface.co/deepseek-ai/DeepSeek-V3.2"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models** (2025.08) \
  **Description**: GLM-4.5 introduces an open-source MoE foundation model with hybrid reasoning modes (thinking/direct response) to better support agentic, reasoning, and coding tasks. It combines large-scale pretraining and RL-based post-training, and releases both full and compact variants with strong benchmark performance. \
  <a href="https://arxiv.org/abs/2508.06471"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/zai-org/GLM-4.5"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/zai-org/GLM-4.5"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Kimi K2: Open Agentic Intelligence** (2025.07) \
  **Description**: Kimi K2 presents a trillion-parameter MoE language model focused on strong agentic, reasoning, and coding capabilities with stable large-scale training. The work introduces MuonClip with QK-clip to improve optimization stability and token efficiency during pretraining. \
  <a href="https://arxiv.org/abs/2507.20534"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://moonshotai.github.io/Kimi-K2/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MoonshotAI/Kimi-K2"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/moonshotai/Kimi-K2-Base"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Qwen3 Technical Report** (2025.05) \
  **Description**: This report presents the Qwen3 family spanning dense and MoE models across a wide parameter range, emphasizing stronger multilingual performance and efficiency. It unifies deliberative thinking and fast response modes in one framework and scales post-training to improve reasoning, coding, and agentic behavior. \
  <a href="https://arxiv.org/abs/2505.09388"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://qwen.ai/blog?id=qwen3"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen3"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/Qwen/qwen3"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **MiniMax-01: Scaling Foundation Models with Lightning Attention** (2025.01) \
  **Description**: MiniMax-01 introduces a long-context model family built around Lightning Attention and MoE to improve scaling efficiency and practical throughput. It combines optimized parallelization and communication-computation overlap to train large models with stronger long-context performance. \
  <a href="https://arxiv.org/abs/2501.08313"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.minimax.io/news/minimax-01-series-2"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MiniMax-AI/MiniMax-01"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/MiniMaxAI/MiniMax-Text-01"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **DeepSeek-V3 Technical Report** (2024.12) \
  **Description**: DeepSeek-V3 is a 671B-parameter MoE language model with 37B activated parameters per token, built for efficient inference and cost-effective large-scale training. It extends MLA and DeepSeekMoE with auxiliary-loss-free load balancing and a multi-token prediction objective, achieving strong open-model performance with stable 14.8T-token pretraining and SFT/RL post-training. \
  <a href="https://arxiv.org/abs/2412.19437"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/deepseek-ai/DeepSeek-V3"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/deepseek-ai/DeepSeek-V3"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-Improvement** (2024.09) \
  **Description**: This paper presents Qwen2.5-Math, a family of math-specialized language models that applies self-improvement throughout pre-training, post-training, and inference. The approach strengthens mathematical reasoning and tool-augmented problem solving across multiple model sizes. \
  <a href="https://arxiv.org/abs/2409.12122"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen2.5-Math"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/Qwen/qwen25-math-66f7162f2be749b8a8e63c8a"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Qwen2 Technical Report** (2024.07) \
  **Description**: This report introduces the Qwen2 series of dense and mixture-of-experts language models, covering base and instruction-tuned variants across a broad parameter range. It emphasizes stronger multilingual, coding, math, and reasoning performance while remaining competitive with proprietary systems. \
  <a href="https://arxiv.org/abs/2407.10671"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen2"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/Qwen/qwen2-6641dc1d5fbb1a48c8708a52"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model** (2024.05) \
  **Description**: DeepSeek-V2 is a 236B-parameter MoE language model with 21B activated parameters per token and 128K context length, designed for economical training and efficient inference. It combines Multi-head Latent Attention for KV-cache compression with DeepSeekMoE sparse computation, reducing training cost and KV cache while improving throughput and open-model performance. \
  <a href="https://arxiv.org/abs/2405.04434"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/deepseek-ai/DeepSeek-V2"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/deepseek-ai/DeepSeek-V2"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Inference

- **The Value of Thinking: Learning When to Reason in Hybrid Decision Models** (2026.11) \
  **Description**: This paper introduces a hybrid decision model that routes each request between a zero-token answer from one forward pass and full autoregressive reasoning according to the estimated value of thinking. Its calibrated decision policy optimisation trains the router from episode-level returns when per-decision labels are unavailable. \
  <a href="https://arxiv.org/abs/2611.16961"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/zhengxuyu/HDM-code"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/fredreick/HDM-blocks"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Thinking Inertia: LLMs Keep Thinking When Told Not To** (2026.10) \
  **Description**: This paper evaluates no-thinking behavior by separating visible pre-answer text from final answers and measuring answer-only compliance, question relevance, and explicit inference. Across six LLMs and six prompting interventions, explicit inference persists under no-thinking controls, becoming more prevalent as answer spaces open and exposing a compliance–accuracy trade-off on open-ended tasks. \
  <a href="https://arxiv.org/abs/2610.11765"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://thinking-inertia.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/thinking-inertia/code"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/thinking-inertia/llm-nothinking-trajectories"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **TAO: Tool-Aware Joint Scheduling for LLM-Based Agentic Serving** (2026.10) \
  **Description**: TAO jointly schedules agent sessions across GPU nodes by combining predicted tool-return readiness, time-decayed node-specific cache credit, and token footprint in a dynamic program. Across 12 reported settings, it reduces latency and time to first token while improving decode throughput against the evaluated baselines. \
  <a href="https://arxiv.org/abs/2610.37230"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **LLMRouter: Unified Infrastructure for Developing, Evaluating, and Deploying LLM Routers** (2026.08) \
  **Description**: LLMRouter formulates LLM routing as a sequential decision process spanning single-turn, multi-turn, and personalized settings, and provides modular infrastructure with an automated pipeline for joint quality-cost evaluation. Its xRouteBench benchmark covers five routing scenarios, while experiments across more than 16 representative routers show that learned routers achieve a 14.6% relative improvement over the strongest fixed-model baseline. \
  <a href="https://arxiv.org/abs/2608.06867"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://ulab-uiuc.github.io/LLMRouter/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/ulab-uiuc/LLMRouter"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/ulab-ai/xRouteBench"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **AI4AI at Test-Time: Strong-to-Weak Capability Transfer via Harnesses** (2026.08) \
  **Description**: This paper introduces strong-to-weak scaffolding, in which a stronger builder model constructs an inference-time harness that improves a weaker target model without updating its parameters. Across four Theory-of-Mind benchmarks, the harness nearly doubles average performance by offloading unstable reasoning to deterministic code, task-specific routing, and strict answer-format enforcement. \
  <a href="https://arxiv.org/abs/2608.12307"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Large Language Models Explore by Latent Distilling** (2026.04) \
  **Description**: This paper proposes Exploratory Sampling (ESamp), a decoding method that addresses the shallow lexical variation of standard stochastic sampling by encouraging semantic exploration. It trains a lightweight Distiller at test time to predict deep-layer representations from shallow ones, then uses prediction error as a novelty signal to reweight candidate tokens and improve Pass@k efficiency. \
  <a href="https://arxiv.org/abs/2604.24927"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/LinesHogan/tLLM"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Procedural Knowledge at Scale Improves Reasoning** (2026.04) \
  **Description**: Reasoning Memory decomposes existing reasoning trajectories into 32 million self-contained subquestion–subroutine pairs, then retrieves relevant subroutines within the model's reasoning trace as procedural priors. Across six math, science, and coding benchmarks, it outperforms document-, trajectory-, and template-based RAG as well as a compute-matched test-time scaling baseline. \
  <a href="https://arxiv.org/abs/2604.01348"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/facebookresearch/reasoning-memory"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Caterpillar of Thoughts: The Optimal Test-Time Algorithm for Large Language Models** (2026.03) \
  **Description**: This paper presents a theoretical framework for optimal test-time computation in LLMs, proving that the optimal algorithm always generates a caterpillar tree structure, and introduces CaT which achieves better success rate than Tree-of-Thoughts with fewer token generations. \
  <a href="https://arxiv.org/abs/2603.22784"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **FinChain: A Symbolic Benchmark for Verifiable Chain-of-Thought Financial Reasoning** (2025.06) \
  **Description**: FinChain introduces a contamination-free benchmark for machine-verifiable multi-step financial reasoning, covering 58 topics across 12 domains through parameterized templates with executable Python traces. Its ChainEval metric jointly evaluates final-answer correctness and step-level reasoning consistency, revealing persistent weaknesses across 26 leading LLMs. \
  <a href="https://arxiv.org/abs/2506.02515"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://mbzuai-nlp.github.io/finchain/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/mbzuai-nlp/finchain"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/spaces/Usmansafder/finchain-space"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Interpretability

- **SAE Interprets MoE: Sparse AutoEncoders Reveal That MoE Experts Exhibit Human-Interpretable Fine-Grained Specialization** (2026.11) \
  **Description**: This paper trains sparse autoencoders on MoE layer outputs and decomposes each latent's pre-activation into expert contributions, revealing specialization that routing frequency misses. In Qwen3-30B-A3B, most latents are dominated by one or two experts whose interpretable roles divide broad domains into finer tasks. \
  <a href="https://arxiv.org/abs/2611.08089"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://bytedance-seed.github.io/SAE-interprets-MoE/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Bytedance-Seed/SAE-Interprets-MoE"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/ByteDance-Seed/Qwen3-30B-A3B-MoE-SAE"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Your Transformer Can Hold Two Thoughts at Once: Evidence of Linear Superposition in LLMs** (2026.09) \
  **Description**: This paper presents evidence that mixing embeddings from distinct text streams preserves a superposition of their next-token distributions, a property that weakens during pretraining and can be restored through lightweight fine-tuning. It also introduces guided decoding to recover two coherent continuations from a single mixed forward pass. \
  <a href="https://arxiv.org/abs/2609.29845"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

## Detection

- **Base Models Look Human To AI Detectors** (2026.05) \
  **Description**: This paper finds that commercial AI-text detectors often label base-model outputs as more human than outputs from instruction-tuned counterparts, suggesting they track tuning artifacts and local context rather than invariant machine-text signals. It proposes Humanization by Iterative Paraphrasing (HIP), a detector-agnostic fine-tuning and iterative paraphrasing pipeline that improves semantic preservation while evading detectors. \
  <a href="https://arxiv.org/abs/2605.19516"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/YixuanEvenXu/humanization-by-iterative-paraphrasing"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## Evaluation

- **Rethinking Text Simplification Evaluation as Preference Learning** (2026.12) \
  **Description**: SIMPLE Score reframes text simplification evaluation as preference learning and predicts both a reference-free quality score and its uncertainty. Across evaluation benchmarks, it agrees more closely with human judgments than prior metrics and generalizes to out-of-domain text. \
  <a href="https://arxiv.org/abs/2612.06254"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://huggingface.co/spaces/mpapucci/simple-score"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/michelepapucci/simple-score"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/mpapucci/simple-score-large"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **AltRA-Test: An Alternative Annotator Test for LLM Judges Without Shared Annotators** (2026.11) \
  **Description**: AltRA-Test uses bootstrap resampling to compare inter-annotator agreement between all-human panels and panels with one human annotation replaced by an LLM judgment, even when items have different human annotators. Across 20 text, image, audio, and video datasets, it tests when replacing a human annotator with an LLM is statistically justified. \
  <a href="https://arxiv.org/abs/2611.26073"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://huggingface.co/datasets/naghamo/altra-test"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

# Multimodal LLMs

## Video Generation

- **Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming** (2026.12) \
  **Description**: Vidu S3 is a family of real-time video models for interactive characters, live video editing, and code-driven gaming. Its Avatar and Editing models respond to streaming inputs, while Game renders stylized gameplay from code written and updated by agents. \
  <a href="https://arxiv.org/abs/2612.05429"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.vidu.com/vidu-stream"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/shengshu-ai/Vidu-S3"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/GensPI/Vidu-S3"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **JVT: Just Video Transformer makes pixel-space video diffusion simple** (2026.11) \
  **Description**: JVT uses a large-patch diffusion transformer to generate videos directly in pixel space without a pretrained autoencoder or specialized multi-stage architecture. It also jointly generates camera-conditioned RGB video and disparity, improving camera following while providing explicit scene geometry. \
  <a href="https://arxiv.org/abs/2611.18549"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://zhoutimemachine.github.io/JVT/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/ZhouTimeMachine/JVT"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **StreamEval: Evaluating Interactive Streaming Video Generation Models** (2026.10) \
  **Description**: StreamEval is a benchmark for interactive streaming video generation across avatar dialogue and performance, world generation, and video editing. Its 300 scripted cases span 15–300-second sessions and use ten metrics to assess task execution, state consistency, visual fidelity, and audio-visual coordination. \
  <a href="https://arxiv.org/abs/2610.28402"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://streameval.ai/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/StreamEval/StreamEval"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/StreamEval/StreamEval"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Vision-Language

- **Imagining: Text-Only Training for Streaming Omni-Modal Interaction** (2026.12) \
  **Description**: Imagining fine-tunes the language component of Qwen3-Omni on 36,000 text-only dialogues, pairing each successive scene description with a reply or a silence marker to teach the model when to respond. At inference, the model processes real audio and video streams through its original encoders and outperforms four open-source streaming omni-modal models on five of six benchmarks. \
  <a href="https://arxiv.org/abs/2612.38500"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/HarlandZZC/Imagining"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Spatial Coding First Exam: Evaluating Native Spatial Coding of VLMs in Metric Space** (2026.12) \
  **Description**: Spatial Coding First Exam evaluates whether vision-language models can write executable 3D programs that reconstruct driving, indoor, and tabletop scenes at real-world scale, measuring geometric, semantic, and visual fidelity. In simulations across all three domains, adding depth information to RGB images reduced mean geometric error and improved overall downstream task success rates. \
  <a href="https://arxiv.org/abs/2612.39846"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://ganwanshui.github.io/Spatial-Coding-First-Exam/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/GANWANSHUI/Spatial-Coding-First-Exam"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **SingVL: Strengthening and Unifying Specialist Capabilities in Vision-Language Models** (2026.12) \
  **Description**: SingVL combines supervised fine-tuning on expert demonstrations with multi-teacher on-policy distillation to integrate perception, reasoning, and cognition into one vision-language model. Across 107 evaluation configurations, SingVL outscored its base model on average in each of four categories covering general capabilities, safety, specialist tasks, and end-to-end content moderation. \
  <a href="https://arxiv.org/abs/2612.33738"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.inclusion-ai.org/SingVL/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/inclusionAI/SingVL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **HiUni: Harmonizing Understanding and Generation in Shared Visual Space** (2026.11) \
  **Description**: HiUni extends a pretrained vision-language model to share one language-aligned ViT and dense Transformer backbone across image understanding, generation, and editing. A Pixel Diffusion Head and lightweight HiGate pathway enable pixel-space synthesis while retaining the base model's understanding performance. \
  <a href="https://arxiv.org/abs/2611.26107"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://ernie-research.github.io/HiUni/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/ernie-research/HiUni"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/ernie-research/HiUni"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **WeVisOne-VL: Unified Visual Perception from Objects to Pixels** (2026.10) \
  **Description**: WeVisOne-VL unifies object-level and pixel-level visual perception in a vision-language model, supporting detection, localization, counting, pointing, OCR, segmentation, and matting through structured token prediction and a lightweight pixel decoder. Trained with staged supervised fine-tuning followed by mixed-task reinforcement learning, it reports leading results across more than 30 benchmarks. \
  <a href="https://arxiv.org/abs/2610.31329"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://tencent.github.io/WeVisOne-VL/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Tencent/WeVisOne-VL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/tencent/WeVisOne-VL-4B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **OmniCompass: A Holistic Benchmark for Omni-Modal Video Grounding and Understanding** (2026.10) \
  **Description**: OmniCompass evaluates video understanding through visual and joint audio-visual tracks, combining temporal grounding, spatial grounding, and question answering under paired text-only and text+image target specifications. Evaluation of 50 MLLMs reveals persistent difficulties in precise grounding, audio-visual understanding, and consistency across target specifications. \
  <a href="https://arxiv.org/abs/2610.18829"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://omnicompass.netlify.app/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/PolyU-VCLab/OmniCompass"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/VCLab-PolyU/OmniCompass"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **MJev-Spatial: System One Spatial Intelligence via Native Attention Matching** (2026.10) \
  **Description**: MJev-Spatial unifies spatial choice, numerical prediction, and pointing as candidate classification, reusing pretrained query and key projections without adding parameters or generating answer tokens. Coarse-to-fine classification handles scalar and point outputs, while joint teacher-forced supervision and balanced batching improve training efficiency; the Qwen3.5-4B-based model outperforms its autoregressive base on all twelve evaluated benchmarks. \
  <a href="https://arxiv.org/abs/2610.22276"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/Fr0zenCrane/MJev-Spatial"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/mindlab-research/MJev-Spatial-4B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Look Only When Needed: Certificate-Guided Visual Routing for Efficient Diffusion VLMs** (2026.10) \
  **Description**: LOWN avoids repeatedly processing an image during diffusion VLM decoding by reusing the last image-conditioned prediction when it agrees with a text-only prediction, and adapts the number of tokens unmasked at each step. Without additional training, it retains 99.6% of LLaDA-V's score across ten benchmarks using 35.3% of the decoding FLOPs on average. \
  <a href="https://arxiv.org/abs/2610.36671"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://hyeon9698.github.io/LOWN/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/hyeon9698/LOWN"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Intern-S2-Preview: Scientific Agentic Foundation Model** (2026.08) \
  **Description**: Intern-S2-Preview is a series of scientific agentic foundation models that combines multimodal scientific pre-training with unified supervised fine-tuning, multi-task and agentic reinforcement learning, and on-policy distillation for scientific understanding, reasoning, generation, and long-horizon tasks. Its 397B model adds time-series forecasting and a separate Memory Decoder path for rapid scientific specialization, achieving competitive or leading results across scientific, multimodal, agentic, and general-purpose benchmarks. \
  <a href="https://arxiv.org/abs/2608.13505"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/InternLM/Intern-S1"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/internlm/Intern-S2-Preview-397B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **VideoChat3: Fully Open Video MLLM for Efficient and Generalist Video Understanding** (2026.07) \
  **Description**: VideoChat3 is a fully open 4B video-centric MLLM that combines I3D-ViT with adaptive frame resolution for efficient spatiotemporal and streaming perception. Its scalable data synthesis pipeline curates datasets for general, long-form, and streaming video, improving cross-domain generalization while reducing computation. \
  <a href="https://arxiv.org/abs/2607.14935"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://mcg-nju.github.io/VideoChat3/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MCG-NJU/VideoChat3"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/MCG-NJU/videochat3"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Lance: Unified Multimodal Modeling by Multi-Task Synergy** (2026.05) \
  **Description**: Lance introduces a lightweight native unified multimodal model for image and video understanding, generation, and editing without relying mainly on capacity scaling. It combines shared interleaved context modeling, decoupled capability pathways, dual-stream MoE, modality-aware rotary positional encoding, and staged multi-task training to improve both generation and understanding. \
  <a href="https://arxiv.org/abs/2605.18678"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://lance-project.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/bytedance/Lance"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/bytedance-research/Lance"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Video-MME-v2: Towards the Next Stage in Benchmarks for Comprehensive Video Understanding** (2026.04) \
  **Description**: This paper introduces Video-MME-v2, an improved video understanding benchmark addressing the saturation issue in existing benchmarks where inflated leaderboard scores fail to reflect real-world model capabilities. \
  <a href="https://arxiv.org/abs/2604.05015"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://video-mme-v2.netlify.app/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MME-Benchmarks/Video-MME-v2"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/MME-Benchmarks/Video-MME-v2"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **V-Reflection: Transforming MLLMs from Passive Observers to Active Interrogators** (2026.04) \
  **Description**: V-Reflection converts MLLMs from passive visual consumers to active interrogators through a think-then-look reflection mechanism that grounds each reasoning step in visual evidence. A two-stage distillation design improves fine-grained perception while keeping inference fully autoregressive and efficient. \
  <a href="https://arxiv.org/abs/2604.03307"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://idea-research.github.io/V-Reflection/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/IDEA-Research/V-Reflection"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/garlandchou/V-Reflection"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **ThinkJEPA: Empowering Latent World Models with Large Vision-Language Reasoning Model** (2026.03) \
  **Description**: This paper proposes a VLM-guided JEPA-style latent world modeling framework that combines dense-frame dynamics prediction with long-horizon semantic guidance through a dual-temporal design. It further introduces a hierarchical pyramid representation extraction module to transfer multi-layer VLM reasoning features into latent forecasting for more robust hand-manipulation trajectory prediction. \
  <a href="https://arxiv.org/abs/2603.22281"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Qwen3-VL Technical Report** (2025.11) \
  **Description**: We introduce Qwen3-VL, the most capable vision-language model in the Qwen series to date, achieving superior performance across a broad range of multimodal benchmarks. It natively supports interleaved contexts of up to 256K tokens, seamlessly integrating text, images, and video. \
  <a href="https://arxiv.org/abs/2511.21631"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://qwen.ai/blog?id=99f0335c4ad9ff6153e517418d48535ab6d8afef&from=research.latest-advancements-list"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen3-VL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/Qwen/qwen3-vl"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **InternVL3.5: Advancing Open-Source Multimodal Models in Versatility, Reasoning, and Efficiency** (2025.08) \
  **Description**: This paper introduces InternVL 3.5, a new family of open-source multimodal models that significantly advances versatility, reasoning capability, and inference efficiency, featuring the Cascade Reinforcement Learning framework. \
  <a href="https://arxiv.org/abs/2508.18265"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Qwen2.5-VL Technical Report** (2025.02) \
  **Description**: This technical report introduces Qwen2.5-VL, a flagship vision-language model with stronger visual recognition, precise localization, robust document parsing, and long-video understanding. It also improves agentic interaction with visual environments through better grounding and structured perception capabilities. \
  <a href="https://arxiv.org/abs/2502.13923"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen2.5-VL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/Qwen/qwen25-vl-67ad1d2357b3028d1e9c4d56"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **InternVL 2.5: Expanding Performance Boundaries of Open-Source Multimodal Models with Model, Data, and Test-Time Scaling** (2024.12) \
  **Description**: This paper introduces InternVL 2.5, an advanced multimodal LLM series that was the first open-source MLLMs to surpass 70% on the MMMU benchmark, achieving a 3.7-point improvement through Chain-of-Thought reasoning. \
  <a href="https://arxiv.org/abs/2412.05271"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://huggingface.co/spaces/OpenGVLab/InternVL"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution** (2024.09) \
  **Description**: This paper introduces Qwen2-VL, a vision-language model series that uses Naive Dynamic Resolution to process images at arbitrary resolutions and M-RoPE to fuse text, image, and video positional information. Scaling the model to 2B, 8B, and 72B parameters with larger multimodal data yields competitive image, video, multilingual OCR, document understanding, and agentic visual interaction performance. \
  <a href="https://arxiv.org/abs/2409.12191"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://qwenlm.github.io/blog/qwen2-vl/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen2-VL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/Qwen/qwen2-vl"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **LLaVA-NeXT-Interleave: Tackling Multi-image, Video, and 3D in Large Multimodal Models** (2024.07) \
  **Description**: This paper introduces LLaVA-NeXT-Interleave, which simultaneously tackles Multi-image, Multi-frame (video), Multi-view (3D), and Multi-patch scenarios in large multimodal models, extending visual instruction tuning to multi-modal scenarios. \
  <a href="https://arxiv.org/abs/2407.07895"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://llava-vl.github.io/blog/2024-06-16-llava-next-interleave/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/LLaVA-VL/LLaVA-NeXT"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **How Good is my Video LMM? Complex Video Reasoning and Robustness Evaluation Suite for Video-LMMs** (2024.05) \
  **Description**: This paper introduces CVRR-ES, a benchmark that comprehensively assesses Video-LMMs across 11 diverse real-world video dimensions, evaluating 9 recent models and finding that most open-source Video-LMMs struggle with robustness and reasoning on complex videos. \
  <a href="https://arxiv.org/abs/2405.03690"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://mbzuai-oryx.github.io/CVRR-Evaluation-Suite/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond** (2023.08) \
  **Description**: This paper introduces Qwen-VL, a vision-language model series built on Qwen-LM with a visual receptor, multimodal interface, three-stage training pipeline, and multilingual multimodal corpus. By aligning image-caption-box tuples, Qwen-VL supports visual understanding, grounding, and text reading while achieving strong results across visual-centric benchmarks. \
  <a href="https://arxiv.org/abs/2308.12966"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen-VL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/Qwen/Qwen-VL"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **LLaVA: Visual Instruction Tuning** (2023.04) \
  **Description**: This paper presents LLaVA, a large multimodal model trained end-to-end on machine-generated instruction tuning data, showing impressive multimodal chat abilities and achieving state-of-the-art results on Science QA. \
  <a href="https://arxiv.org/abs/2304.08485"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://llava-vl.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

## Multimodal Reasoning

- **Demystifying Thinking With Images** (2026.12) \
  **Description**: Ablations across three frameworks and 13 benchmarks show that disabling region localization and cropping at inference does not reduce average accuracy on general benchmarks. Once the input is detailed enough to locate the target, the accuracy gain from Thinking With Images grows with the resolution gap between the input and the available crop. \
  <a href="https://arxiv.org/abs/2612.12272"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://irisicy4.github.io/DemystifyingTWI/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Irisicy4/DemystifyingTWI"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Think Before You Link: Rarity, Reasoning, and Retrieval in Multilingual Entity Linking** (2026.09) \
  **Description**: This paper characterizes rare-entity failures in multilingual multimodal entity linking using 15 metrics spanning popularity, documentation, knowledge-graph structure, and cross-lingual coverage. It introduces a training-free vision-language framework that iteratively retrieves and reasons over Wikipedia evidence, improving accuracy overall and especially on rare-entity slices, and releases the MERLIN-Rare benchmark. \
  <a href="https://arxiv.org/abs/2609.10745"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://neulab.github.io/think-before-you-link/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/neulab/think-before-you-link"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/neulab/merlin-rare"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Multimodal Chain-of-Thought Reasoning: A Comprehensive Survey** (2025.03) \
  **Description**: This survey addresses the lack of an up-to-date review of multimodal Chain-of-Thought reasoning in MLLMs across image, video, speech, audio, 3D, and structured data. It introduces foundational definitions, a comprehensive taxonomy, methodological analysis across applications, and open challenges for future multimodal reasoning research. \
  <a href="https://arxiv.org/abs/2503.12605"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/yaotingwangofficial/Awesome-MCoT"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

## VLA

- **Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving** (2026.08) \
  **Description**: Qwen-Drive-1.0 integrates 3D perception, visual question answering, and motion planning around an unchanged pretrained vision-language model, using an external BEV perception head and a Planning Expert for future ego trajectories. A staged recipe combines driving supervision with general vision-language data, preserving broad visual understanding while achieving strong 3D scene and closed-loop planning performance. \
  <a href="https://arxiv.org/abs/2609.00111"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://qwen.ai/blog?id=qwen-drive-1.0"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen-Drive-1.0"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/Qwen/Qwen-Drive-1.0-4B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **LA4VLA: Learning to Act without Seeing via Language-Action Pretraining** (2026.06) \
  **Description**: This paper proposes LA4VLA, a language-action pretraining framework that teaches VLA policies language-conditioned action priors without visual observations by decomposing demonstrations into atomic action segments with low-level descriptions. It builds the LA-33K dataset and shows that combining language-action and VLA supervision improves manipulation success in both simulation and real-world tasks. \
  <a href="https://arxiv.org/abs/2606.27295"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/MINT-SJTU/LA4VLA"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/MINT-SJTU/LA-33K"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Xiaomi OneVL: One-Step Latent Reasoning and Planning with Vision-Language Explanation** (2026.04) \
  **Description**: OneVL addresses real-time trajectory planning in VLA-based autonomous driving by compressing Chain-of-Thought reasoning into compact latent tokens supervised by both language reconstruction and future-frame prediction. Its three-stage training pipeline yields latent reasoning that surpasses explicit CoT while keeping answer-only inference latency. \
  <a href="https://arxiv.org/abs/2604.18486"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://xiaomi-embodied-intelligence.github.io/OneVL/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/xiaomi-research/onevl"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/xiaomi-research/onevl-models"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **CLAP: Contrastive Latent Action Pretraining for Learning Vision-Language-Action Models from Human Videos** (2026.01) \
  **Description**: CLAP learns an executable latent action vocabulary from robot trajectories and contrastively aligns human video transitions with it, enabling VLA pretraining on abundant unlabeled human videos. It combines an autoregressive VLA with a rectified-flow action head and knowledge-matching regularization for efficient control and target-domain adaptation. \
  <a href="https://arxiv.org/abs/2601.04061"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://lin-shan.com/CLAP/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/LinShan-Bin/OpenCLAP"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/LinShan/clap"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

# Embeddings

- **WeMM-Embedding-Omni: Pushing the Embedding Frontier Across Modalities, Tasks, and Scales** (2026.12) \
  **Description**: WeMM-Embedding-Omni is a family of universal embedding models spanning 0.9B to 35B-A3B parameters that maps text, images, visual documents, audio, and audio-visual video into a shared space. Its three-stage training combines omnimodal alignment, multi-teacher distillation, and closed-set decision tasks, achieving leading results across multimodal embedding benchmarks. \
  <a href="https://arxiv.org/abs/2612.15097"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/Tencent/WeMM-Embedding"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/tencent/wemm-embedding"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models** (2025.06) \
  **Description**: This paper introduces Qwen3 Embedding, a family of text embedding and reranking models built on Qwen3 foundation models with a multi-stage training pipeline, model merging, and LLM-synthesized multilingual data. The series covers 0.6B, 4B, and 8B sizes and achieves state-of-the-art results across multilingual embedding, retrieval, reranking, code retrieval, and cross-lingual benchmarks. \
  <a href="https://arxiv.org/abs/2506.05176"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://qwenlm.github.io/blog/qwen3-embedding/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/QwenLM/Qwen3-Embedding"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/Qwen/qwen3-embedding"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **CoQuIR: A Comprehensive Benchmark for Code Quality-Aware Information Retrieval** (2025.05) \
  **Description**: This paper introduces CoQuIR, the first large-scale multilingual benchmark for quality-aware code retrieval, with 42,725 queries and 134,907 snippets annotated for correctness, efficiency, security, and maintainability. Its two quality-centric metrics and evaluation of 23 retrievers expose major quality-awareness gaps, while contrastive training improves quality-aware retrieval without sacrificing semantic relevance. \
  <a href="https://arxiv.org/abs/2506.11066"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/TRUMANCFY/CoQuIR"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/CoQuIR"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

# Structured Data

- **Antom 3-in-1 Transformer: A Payment Foundation Model** (2026.11) \
  **Description**: Antom 3-in-1 Transformer combines sequence, tabular, and graph representations to pretrain a payment risk model with about 7B parameters, of which roughly 1.7B are active per task route. In a four-month online experiment, it reduced the overall loss rate by 37.88% relative to XGB-Online. \
  <a href="https://arxiv.org/abs/2611.25403"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.ant-intl.com/en/news/detail/ant-international-launches-full-stack-ai-native-solutions-for-payment-account-fx-treasury-and-growth-operations-for-global-businesses/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://huggingface.co/ant-intl/Antom-3-in-1-Transformer"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **LimiX-2: A Contextual Mechanism Network Towards General Structured-Data Intelligence** (2026.09) \
  **Description**: LimiX-2 uses Contextual Mechanism Networks and context-conditional masked modeling to learn the joint structure of tabular data from synthetic causal datasets. It improves prediction across three tabular benchmarks and its feature attention supports causal skeleton recovery. \
  <a href="https://arxiv.org/abs/2609.17488"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.limix.ai/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/limix-ldm-ai/LimiX"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/stable-ai/LimiX-2"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

# SFT

## SFT Methods

- **StudentSim: Training LLM-based Student Simulators** (2026.09) \
  **Description**: StudentSim turns sparse records for individual learners into personalized LLM simulators through pooled training followed by per-student specialization. StudentSimEval measures whether they match each learner's responses and react to tutor guidance across chess, English writing, and mathematics. \
  <a href="https://arxiv.org/abs/2609.01591"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://microsoft.github.io/StudentSim/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/microsoft/StudentSim"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Data Difficulty and the Generalization--Extrapolation Tradeoff in LLM Fine-Tuning** (2026.05) \
  **Description**: This paper systematically studies difficulty-based data selection for supervised fine-tuning and shows that no single difficulty level is universally optimal. It explains the data-size-dependent optimum through a tradeoff between in-distribution generalization and extrapolation, with the best difficulty shifting toward harder examples as the data budget grows. \
  <a href="https://arxiv.org/abs/2605.12906"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Rethinking Generalization in Reasoning SFT: A Conditional Analysis on Optimization, Data, and Model Capability** (2026.04) \
  **Description**: This paper challenges the common claim that supervised fine-tuning (SFT) only memorizes while RL generalizes, finding cross-domain generalization from reasoning SFT with long chain-of-thought supervision depends jointly on optimization dynamics, training data, and base model capability. \
  <a href="https://arxiv.org/abs/2604.06628"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/Nebularaid2000/rethink_sft_generalization"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/jasonrqh/rethink-sft-generalization"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **ProFit: Leveraging High-Value Signals in SFT via Probability-Guided Token Selection** (2026.01) \
  **Description**: This paper presents ProFit, a supervised fine-tuning method that mitigates single-reference overfitting by using token probability as a proxy for semantic importance and masking low-probability tokens. The approach focuses learning on core logical content and improves reasoning and math performance over standard SFT baselines. \
  <a href="https://arxiv.org/abs/2601.09195"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **BEFT: Bias-Efficient Fine-Tuning of Language Models in Low-Data Regimes** (2025.09) \
  **Description**: This paper studies which attention-projection bias terms to fine-tune in low-data settings and finds that directly tuning the value bias generally outperforms tuning query or key biases. The result holds across encoder-only and decoder-only language models up to 6.7B parameters, including bias-free models augmented with a value bias. \
  <a href="https://arxiv.org/abs/2509.15974"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/whubaichuan/BEFT"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

# Training

## Data Preparation

- **Trajectory2Gym: Decision-Grounded Compositional Interaction Synthesis for Tool-Use Agents** (2026.10) \
  **Description**: Trajectory2Gym constructs executable tool-use interactions to cover underrepresented multi-step dependencies and supervises only decisions justified by the agent's visible history. Structural-support selection and parent-normalized SFT improve the mean score across Tau1, Tau2, and BFCL by 16.9–29.8 percentage points across five Qwen3 scales. \
  <a href="https://arxiv.org/abs/2610.33568"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://yihaohu0118.github.io/Trajectory2Gym-page/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/yihaohu0118/Trajectory2Gym"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/mis2/Trajectory2gym"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **A-RSI: Adaptive Task Refresh for Zero-Data Multimodal Self-Improvement** (2026.10) \
  **Description**: A-RSI monitors reward variation and accuracy in training logs to refresh a multimodal task pool when its learning signal declines. Model-authored programs generate questions with independently checkable answers without external training examples or human-written labels, raising the average score across eleven benchmarks from 57.77 to 61.05 with 800 fresh tasks. \
  <a href="https://arxiv.org/abs/2610.38568"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://seerray-lab.github.io/A-RSI/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **GraphForge: Training Working Agents with Graph-Anchored Workspace Synthesis** (2026.09) \
  **Description**: GraphForge synthesizes training tasks for working agents from real-file workspaces, using an evidence graph to ground both task requirements and verification rubrics. It checks executability and revises tasks before collecting trajectories, improving downstream agent performance through fine-tuning. \
  <a href="https://arxiv.org/abs/2609.38923"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://huggingface.co/collections/groundhogLLM/graphforge"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **BigBang: Pursuing Open-Ended Intelligence through Self-Evolving Synthesis of Verifiable Frontier Tasks** (2026.08) \
  **Description**: BigBang is a general-purpose 35B-A3B model post-trained on verifiable frontier tasks generated by an adversarial, self-evolving generator-critic framework. Calibrated with held-out research tasks, the pipeline iteratively improves task difficulty and evaluation quality, yielding broad gains in scientific research, reasoning, coding, and tool use. \
  <a href="https://endlessfrontier.tech/assets/paper.pdf"><img src="assets/icons/paper.svg" alt="Paper" width="20"></a>
  <a href="https://endlessfrontier.tech/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/endless-frontier/BigBang-v1"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/endless-frontier/BigBang-v1"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **DataPrep-Bench: Benchmarking LLMs as Training Data Preparators** (2026.05) \
  **Description**: DataPrep-Bench is the first unified, downstream-grounded benchmark for evaluating how LLMs, agents, and data-centric workflows construct supervised training data and predict candidate datasets' downstream utility. It also introduces a skill-guided construction agent and the Distributional Alignment Score, which outperforms existing quality, diversity, and heuristic evaluators across most tested domains. \
  <a href="https://arxiv.org/abs/2607.20465"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://datapreparationbench.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/OpenDCAI/Data-Preparation-Bench"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/lhpku20010120/Data-Prep-Bench"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Optimization

- **In-Context Learning as a Rehearsal of Recovery for Depth Pruning** (2026.12) \
  **Description**: To select Transformer layers for pruning, the authors use a few forward passes to measure how much removing a candidate layer impairs in-context learning and predict performance after fine-tuning. At 25% layer removal, this method achieved the best average performance across five language models under both fine-tuning objectives. \
  <a href="https://arxiv.org/abs/2612.29360"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://naver-ai.github.io/ICL4DepthPruning/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/naver-ai/ICL4DepthPruning"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Think Less, Locally: Local Preference Learning for Reasoning Compression** (2026.11) \
  **Description**: LoCo identifies overthinking states in self-generated reasoning traces, regenerates shorter verified continuations from the same prefixes, and uses DPO on these local preference pairs to teach when to conclude. Trained only on mathematics, it cuts completion length by 41.7–45.4% on math and 23.4–36.3% on code while maintaining or improving accuracy. \
  <a href="https://arxiv.org/abs/2611.04814"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/MuyaoYuan/LoCo"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/MuyaoYuan/LoCo-7B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **PowLU: An Activation Function for Stable Pre-Training of LLMs** (2026.05) \
  **Description**: This paper identifies SwiGLU's near-quadratic amplification on large positive inputs as a source of outliers and numerical instability in low-precision large-scale LLM pre-training. It proposes Power Linear Unit (PowLU), a rational-power activation that preserves adaptive nonlinearity while stabilizing spike regions, with scaling-law and Ling-model experiments showing competitive performance and improved training scalability. \
  <a href="https://arxiv.org/abs/2605.25704"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Pre-training LLM without Learning Rate Decay Enhances Supervised Fine-Tuning** (2026.03) \
  **Description**: This paper shows that Warmup-Stable-Only pre-training, which keeps the learning rate constant after warmup, consistently improves downstream SFT performance over decay-based schedules across 1B and 8B models. Its loss-landscape analysis attributes the gain to flatter minima that preserve model adaptability. \
  <a href="https://arxiv.org/abs/2603.16127"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

## Distillation

- **P²-MOPD: Accelerating Multi-Teacher On-Policy Distillation via Parameter Priors** (2026.11) \
  **Description**: P²-MOPD treats expert task vectors as parameter priors and jointly trains their mixing coefficients with the student's weights under a multi-teacher on-policy distillation objective. It recovers expert capabilities faster and more evenly across domains than standard MOPD, exceeding its final average recovery in half the training steps. \
  <a href="https://arxiv.org/abs/2611.03953"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/SinuoWang/P2-MOPD"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **SteerDistill: Quantizing LLM Agents via Closed-Loop Teacher Steering** (2026.11) \
  **Description**: SteerDistill uses a full-precision teacher and execution feedback to steer a quantized agent through failed turns, then distills the verified corrections into the student for unassisted inference. Across five agentic benchmarks, it improves W4A16 performance over quantized baselines and stays within one point of the BF16 teacher. \
  <a href="https://arxiv.org/abs/2611.13410"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://air-embodied-brain.github.io/SteerDistill/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/air-embodied-brain/SteerDistill"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Rethinking On-Policy Distillation of Large Language Models II: One Training Example** (2026.09) \
  **Description**: This paper studies on-policy distillation at the data-minimal limit and finds that training on a single query recovers most of the gain from full-data OPD across domains and model families. It explains this through state coverage and student-teacher alignment, showing that 16 semantically distinct queries can match full-data training while OPD is data-overfed but algorithm-starved. \
  <a href="https://arxiv.org/abs/2609.04172"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/Thinking-Space/One-Shot-OPD"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **On-Policy or Off-Policy Learning? A Systematic Study of Distillation Dynamics** (2026.09) \
  **Description**: This controlled study separates rollout policy, token-level KL direction, and learning rate in strong-to-weak distillation. Forward KL is robust to rollout source, reverse KL favors student-generated rollouts, and learning rate has a stronger effect on forgetting and update sparsity than rollout policy. \
  <a href="https://arxiv.org/abs/2609.35259"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Simple-OPD: Demystifying Warm-up for On-policy Distillation** (2026.08) \
  **Description**: This paper shows that effective warm-up for on-policy distillation depends on teacher-compatible chain-of-thought supervision rather than answer correctness alone. It proposes Simple-OPD, a plug-and-play initialization recipe that uses near-saturation LoRA warm-up on teacher-generated reasoning traces to balance in-domain adaptation and out-of-distribution generalization. \
  <a href="https://arxiv.org/abs/2608.06802"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://wangjunjie-ai.github.io/publication/2026-08-07-simple-opd"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Utaotao/Simple-OPD"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Escaping the KL Agreement Trap in On-Policy Distillation** (2026.06) \
  **Description**: This paper identifies a low-KL agreement trap in on-policy distillation, where a teacher locally agrees with a student's corrupted rollout and provides little corrective supervision. It proposes KAT, an adaptive online termination rule that filters these uninformative suffixes, improving mathematical reasoning accuracy while reducing average rollout length by 59.73%. \
  <a href="https://arxiv.org/abs/2606.09471"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **On-Policy Distillation with Best-of-N Teacher Rollout Selection** (2026.05) \
  **Description**: This paper proposes BRTS, which samples multiple teacher trajectories and selects supervision by prioritizing correctness and then alignment with the student's current behavior. An auxiliary teacher-context branch and ground-truth-conditioned recovery improve OPD on challenging mathematical reasoning benchmarks. \
  <a href="https://arxiv.org/abs/2605.09725"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/BWGZK-keke/BRTS"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Trust Region On-Policy Distillation** (2026.05) \
  **Description**: This paper proposes TrOPD to stabilize on-policy distillation under large teacher-student distribution mismatch by restricting reverse-KL supervision to reliable regions. It handles outliers through clipping, masking, or forward-KL estimation and uses teacher-prefix off-policy guidance to steer exploration back toward trustworthy regions. \
  <a href="https://arxiv.org/abs/2606.01249"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Revisiting On-Policy Distillation: Empirical Failure Modes and Simple Fixes** (2026.03) \
  **Description**: This paper identifies three failure modes in sampled-token OPD: imbalanced token supervision, unreliable teacher guidance on student-generated prefixes, and tokenizer or special-token mismatch. It combines teacher top-K local support matching with top-p rollout sampling and special-token masking, improving stability and outperforming standard OPD by 19.8%. \
  <a href="https://arxiv.org/abs/2603.25562"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/hhh675597/revisiting_opd"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Knowledge Distillation of Large Language Models** (2023.06) \
  **Description**: This paper studies white-box knowledge distillation for generative LLMs and proposes MiniLLM, replacing the standard forward KLD objective with reverse KLD to avoid overestimating low-probability teacher regions. The method derives an effective optimization procedure and improves instruction-following quality, calibration, exposure bias, and long-text generation across model families from 120M to 13B parameters. \
  <a href="https://arxiv.org/abs/2306.08543"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/microsoft/LMOps/tree/main/minillm"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/MiniLLM"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

# Reinforcement Learning

## Policy Optimization

- **REINFORCE-K: Stable Asynchronous RL with KL-Regularized Importance Sampling** (2026.12) \
  **Description**: In asynchronous RL, stale weights and different compute kernels can cause the learner and rollout engine to assign different probabilities to the same token. REINFORCE-K keeps importance sampling unclipped and penalizes the KL divergence of the learner policy from the rollout policy, bounding the variance of importance weights when probability ratios are bounded while preserving unbiased per-token reward updates. \
  <a href="https://arxiv.org/abs/2612.27713"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/NVIDIA-NeMo/labs-molt"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Bellman Policy Optimization** (2026.09) \
  **Description**: This paper introduces Bellman Policy Optimization (BPO), a critic-free RLVR method that uses the Bellman equations to reformulate Policy Mirror Descent as a trajectory-level objective with the same unique optimum, avoiding intermediate state-value estimation. Its practical loss replaces GRPO's importance-sampling ratio with a mismatch-correction weight based on smoothed complementary token probabilities. \
  <a href="https://arxiv.org/abs/2609.15987"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Score Centering Stabilizes Off-policy Reinforcement Learning** (2026.09) \
  **Description**: This paper identifies accumulating gradient drift as a primary cause of LLM reinforcement learning instability under training-inference mismatch and introduces an additive score-centering correction to cancel it. Across 0.6B–30B models, score centering matches or outperforms importance-sampling methods under quantization and combines with them to improve robustness to stale rollouts. \
  <a href="https://arxiv.org/abs/2609.20807"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/martin-marek/score-centering"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Is One Layer Enough? Training A Single Transformer Layer Can Match Full-Parameter RL Training** (2026.07) \
  **Description**: This paper introduces layer contribution to measure how much of full-parameter RL improvement can be recovered by training each transformer layer independently. Across multiple models, RL algorithms, and tasks, it finds that gains consistently concentrate in a few middle layers and that single-layer training can match or surpass full-parameter training. \
  <a href="https://arxiv.org/abs/2607.01232"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Turning Off-Policy Tokens On-Policy: A Plug-in Approach for Improving LLM Alignment** (2026.07) \
  **Description**: This paper introduces Selective Importance Sampling (SIS), a plug-in correction for off-policy LLM reinforcement learning that uses token-level rejection tests to treat accepted tokens as on-policy while retaining standard importance sampling for rejected tokens. SIS reduces the gap between token- and sequence-level gradient estimators with negligible overhead, improving performance and robustness across dense and MoE models. \
  <a href="https://arxiv.org/abs/2607.04728"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **SERPO: Self-Evolving Rubric Policy Optimization for Open-Ended Test-Time Reinforcement Learning** (2026.07) \
  **Description**: This paper introduces SERPO, a test-time reinforcement learning framework for open-ended generation that co-evolves response evidence, query-specific rubrics, and policy parameters without labeled feedback, external reward models, or stronger judges. Probabilistic criterion scoring turns verdict-token likelihoods into rewards, enabling the actor and its self-generated evaluation criteria to improve in a closed loop. \
  <a href="https://arxiv.org/abs/2607.26873"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/chiefovoavicii/SERPO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Rethinking the Divergence Regularization in LLM RL** (2026.06) \
  **Description**: This paper proposes Divergence Regularized Policy Optimization (DRPO), replacing DPPO's hard divergence mask with a smooth advantage-weighted quadratic regularizer that preserves its trust-region geometry. DRPO provides bounded continuous gradient weights and corrective signals beyond the trust-region boundary, improving LLM RL training stability and efficiency. \
  <a href="https://arxiv.org/abs/2606.09821"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/Tencent-Hunyuan/UniRL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Constraint-Infused Policy Optimization: Principles and Practices for Harnessing Advanced LLM Reasoning** (2026.05) \
  **Description**: This paper formulates LLM reinforcement learning as constrained policy optimization, unifying existing algorithms through different constraint choices and exposing the roles of clipping, KL regularization, and trust regions. It derives Constraint-Infused Policy Optimization (CIPO), which improves reasoning performance and training stability across diverse tasks and model families. \
  <a href="https://arxiv.org/abs/2605.16826"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/trestad/CIPO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **BandPO: Bridging Trust Regions and Ratio Clipping via Probability-Aware Bounds for LLM Reinforcement Learning** (2026.03) \
  **Description**: BandPO projects trust regions defined by general divergence measures into dynamic, probability-aware clipping intervals, expanding the update margin for low-probability high-advantage actions. This principled replacement for fixed PPO-style clipping improves exploration and robustly mitigates entropy collapse across LLM reinforcement learning settings. \
  <a href="https://arxiv.org/abs/2603.04918"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/OpenMOSS/BandPO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Soft Adaptive Policy Optimization** (2025.11) \
  **Description**: This paper introduces Soft Adaptive Policy Optimization (SAPO), replacing hard clipping in group-based LLM reinforcement learning with a temperature-controlled soft gate that continuously attenuates off-policy token updates. Its sequence-coherent, token-adaptive objective improves training stability, sample efficiency, and reasoning performance across text and Qwen3-VL models. \
  <a href="https://arxiv.org/abs/2511.20347"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Group Sequence Policy Optimization** (2025.07) \
  **Description**: This paper introduces GSPO, a reinforcement learning algorithm for LLMs that replaces token-level importance ratios with sequence-level likelihood ratios and performs sequence-level clipping, rewarding, and optimization. GSPO improves training efficiency and performance over GRPO, stabilizes MoE RL training, and helps simplify large-scale RL infrastructure for Qwen3 models. \
  <a href="https://arxiv.org/abs/2507.18071"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://qwen.ai/blog?id=gspo"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **DAPO: An Open-Source LLM Reinforcement Learning System at Scale** (2025.03) \
  **Description**: This paper introduces Decoupled Clip and Dynamic Sampling Policy Optimization (DAPO), an open large-scale reinforcement learning system for eliciting LLM reasoning. It releases the training recipe, code, dataset, and model weights, reaching 50 points on AIME 2024 with Qwen2.5-32B and improving reproducibility for large-scale LLM RL. \
  <a href="https://arxiv.org/abs/2503.14476"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://dapo-sia.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/BytedTsinghua-SIA/DAPO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/BytedTsinghua-SIA/DAPO-Qwen-32B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Provably Mitigating Overoptimization in RLHF: Your SFT Loss is Implicitly an Adversarial Regularizer** (2024.05) \
  **Description**: This paper identifies RLHF overoptimization as a consequence of distribution shift and uncertainty in learned preferences, then introduces Regularized Preference Optimization (RPO), which combines a preference optimization objective with an SFT loss that acts as an adversarial regularizer. RPO provides finite-sample guarantees and empirically improves alignment over DPO while reducing drift toward undesired responses. \
  <a href="https://arxiv.org/abs/2405.16436"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/YSLIU627/Regularized-Preference-Optimization"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **KTO: Model Alignment as Prospect Theoretic Optimization** (2024.02) \
  **Description**: This paper frames successful LLM alignment losses as human-aware losses that encode biases from prospect theory, then introduces KTO to optimize generation utility directly from binary desirable/undesirable feedback. KTO matches or exceeds preference-pair methods from 1B to 30B scales, highlighting how the best alignment loss depends on the setting's inductive biases. \
  <a href="https://arxiv.org/abs/2402.01306"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Direct Preference Optimization: Your Language Model is Secretly a Reward Model** (2023.05) \
  **Description**: This paper introduces Direct Preference Optimization (DPO), which reparameterizes the RLHF reward model so the optimal policy can be learned directly from preference data with a simple classification loss. DPO removes separate reward-model fitting and online reinforcement learning while matching or improving PPO-based RLHF with simpler, more stable training. \
  <a href="https://arxiv.org/abs/2305.18290"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/eric-mitchell/direct-preference-optimization"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Proximal Policy Optimization Algorithms** (2017.07) \
  **Description**: This paper introduces Proximal Policy Optimization (PPO), a family of policy-gradient methods that alternates environment sampling with multiple minibatch epochs on a surrogate objective. PPO retains key trust-region benefits while being simpler to implement and empirically balancing sample efficiency, performance, and wall-clock time. \
  <a href="https://arxiv.org/abs/1707.06347"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://openai.com/index/openai-baselines-ppo/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/openai/baselines"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## OPD

- **Zero-Data On-Policy Self-Evolution of Large Language Models** (2026.11) \
  **Description**: OPSE trains a model to generate its own math problems and strategy hints, rewarding teacher-student divergence only when the hints preserve the model's majority answer and increase its share among completed responses. It then distills the hint-privileged teacher into the student on student-generated rollouts, enabling repeated self-improvement without curated training problems. \
  <a href="https://arxiv.org/abs/2612.00577"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://patrick-xu-py.github.io/xueqiang_patrick_xu/blog/opse/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/GasolSun36/OPSE"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **The Teacher Is a Direction, Not a Destination: Extrapolating RL-Induced Representation Residuals in On-Policy Distillation** (2026.09) \
  **Description**: RIDE performs on-policy distillation by extrapolating the layerwise representation shift from a base model to its RL-trained teacher and regressing the student's hidden states toward those targets on student-generated trajectories. Across four model pairs, it approaches or exceeds the teachers and outperforms output-space reward extrapolation. \
  <a href="https://arxiv.org/abs/2609.36484"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/xixixixixxxx/RIDE"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **Does On-Policy Distillation Really Distill? From Noisy Teacher to Self-Improvement** (2026.08) \
  **Description**: This paper finds that noisy teacher supervision is not the main source of on-policy distillation gains: suppressing student-sampled low-probability tokens with a fixed negative advantage achieves comparable performance. It introduces On-Policy Self-Adaptation (OPSA), a teacher- and reward-free method that scales negative advantages by token entropy to improve reasoning and generalization. \
  <a href="https://arxiv.org/abs/2608.31046"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://dripnowhy.github.io/On-Policy-Self-Adaptation/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/DripNowhy/On-Policy-Self-Adaptation"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/Tuwhy/on-policy-self-adaptation"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **PowerOPD: Stabilizing On-Policy Distillation with Bounded Power Transformation** (2026.06) \
  **Description**: This paper identifies the unbounded log-ratio reward as the source of high-variance gradients and unstable training in sampled-token on-policy distillation. PowerOPD replaces it with a bounded, sign-consistent reward family derived from the Box-Cox power transformation, improving mathematical reasoning accuracy while reducing time and memory relative to full-vocabulary OPD. \
  <a href="https://arxiv.org/abs/2606.17199"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Anti-Self-Distillation for Reasoning RL via Pointwise Mutual Information** (2026.05) \
  **Description**: This paper analyzes why on-policy self-distillation can hurt math reasoning, showing through pointwise mutual information that privileged context overemphasizes solution-implied tokens while suppressing deliberation tokens needed for search. It proposes AntiSD, which ascends rather than descends the self-distillation divergence with an entropy gate, reaching GRPO-level accuracy in 2 to 10x fewer steps and improving final accuracy by up to 11.5 points. \
  <a href="https://arxiv.org/abs/2605.11609"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/FloyedShen/AntiSD"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Draft-OPD: Adapting Speculative Draft Models from LLMs via On-Policy Distillation** (2026.05) \
  **Description**: This paper proposes Draft-OPD, which adapts speculative draft models from RL-trained LLM traces through on-policy distillation without requiring expensive online generation for the draft model. It proves an equivalence between RL training and OPD-style distillation, reuses collected RL experience, and improves speculative decoding speed by up to 2.14x while preserving task performance. \
  <a href="https://arxiv.org/abs/2605.29343"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.haodilei.top/draft-opd/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/bingyang-lei/Draft-OPD"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/bingyang-lei/draft-opd"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **OmniOPD: Logit-Free On-Policy Distillation via Speculative Verification** (2026.05) \
  **Description**: This paper introduces OmniOPD, a logit-free on-policy distillation framework that replaces brittle token-level logit matching with Monte Carlo chunk rollouts scored by semantic similarity, enabling black-box teachers. A peak-entropy scheduler focuses verification on uncertain reasoning forks, while Bayesian smoothing and a base-model KL anchor stabilize training; it outperforms standard OPD by up to 28.64% on math. \
  <a href="https://arxiv.org/abs/2606.01476"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Self-Distilled RLVR** (2026.04) \
  **Description**: This paper studies on-policy self-distillation for RLVR and shows that relying only on a privileged self-teacher can cause information leakage and unstable long-term training. It proposes RLSD, which uses self-distillation to estimate token-level update magnitudes while keeping RLVR's environment feedback as the reliable update direction. \
  <a href="https://arxiv.org/abs/2604.03128"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://huggingface.co/datasets/iieycx/rlsd-train-MMFineReason-123K"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Learning beyond Teacher: Generalized On-Policy Distillation with Reward Extrapolation** (2026.02) \
  **Description**: This paper shows that on-policy distillation is a special case of dense KL-constrained RL, then proposes G-OPD with a flexible reference model and reward scaling factor. Its reward extrapolation variant, ExOPD, improves over standard OPD and can let students surpass domain teachers when merging RL-trained experts. \
  <a href="https://arxiv.org/abs/2602.12125"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/RUCBM/G-OPD"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/Keven16/G-OPD-Training-Data"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models** (2026.01) \
  **Description**: This paper introduces On-Policy Self-Distillation (OPSD), where a single LLM acts as teacher and student under different contexts: the teacher sees privileged verified reasoning traces while the student samples from the question-only policy. By matching per-token distributions over the student's on-policy rollouts, OPSD provides dense supervision without an external teacher and achieves stronger token efficiency than GRPO and off-policy distillation on math reasoning. \
  <a href="https://arxiv.org/abs/2601.18734"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://siyan-zhao.github.io/blog/2026/opsd/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/siyan-zhao/OPSD"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Self-Distillation Enables Continual Learning** (2026.01) \
  **Description**: This paper introduces Self-Distillation Fine-Tuning (SDFT), an on-policy self-distillation method that learns from expert demonstrations by using a demonstration-conditioned model as its own teacher. It improves new-task acquisition while reducing catastrophic forgetting, enabling sequential accumulation of skills and knowledge without explicit reward functions. \
  <a href="https://arxiv.org/abs/2601.19897"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://self-distillation.github.io/SDFT"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/idanshen/Self-Distillation"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## Reward Modeling

- **RULER: Instance-aware Rubric Rewards for SVG Generation** (2026.09) \
  **Description**: RULER addresses unreliable evaluation and reward hacking in text-to-SVG generation by deriving six instruction-specific rubric items across semantic, visual, and stylistic dimensions. A vision-language judge scores rendered outputs item by item, and their weighted scores provide GRPO rewards without paired SVG ground truth or human preference labels. \
  <a href="https://arxiv.org/abs/2609.25270"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://hangyuran.github.io/RULER/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **The Verification Horizon: No Silver Bullet for Coding Agent Rewards** (2026.06) \
  **Description**: This paper frames reliable verification as the emerging bottleneck for coding agents and evaluates reward signals by scalability, faithfulness, and robustness. Through test, rubric, user-feedback, and automated-agent verifiers, it shows that targeted designs can curb reward hacking and argues that verification must co-evolve with increasingly capable generators. \
  <a href="https://arxiv.org/abs/2606.26300"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Bringing Value Models Back: Generative Critics for Value Modeling in LLM Reinforcement Learning** (2026.04) \
  **Description**: This paper revisits value modeling for LLM reinforcement learning and argues that one-shot discriminative critics are limited by their expressiveness. It introduces Generative Actor-Critic (GenAC), whose critic reasons before estimating value and uses in-context conditioning to track the current actor, improving value approximation, ranking reliability, out-of-distribution generalization, and downstream RL performance. \
  <a href="https://arxiv.org/abs/2604.10701"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Reason Only When Needed: Efficient Generative Reward Modeling via Model-Internal Uncertainty** (2026.04) \
  **Description**: This paper introduces E-GRM, which estimates uncertainty from the convergence of parallel model generations and triggers chain-of-thought reasoning only when needed. A lightweight discriminative scorer trained with a hybrid regression-ranking objective provides fine-grained reasoning-path rewards, reducing inference cost while improving accuracy. \
  <a href="https://arxiv.org/abs/2604.10072"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **MemReward: Graph-Based Experience Memory for LLM Reward Prediction with Limited Labels** (2026.03) \
  **Description**: This paper introduces MemReward, a graph-based experience memory framework that achieves 97.3% of Oracle performance on 3B and 96.6% on 1.5B models for reward prediction with limited labels, surpassing Oracle in out-of-domain tasks. \
  <a href="https://arxiv.org/abs/2603.19310"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/ulab-uiuc/MemReward"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/ulab-ai/MemReward"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Scaling Reward Modeling without Human Supervision** (2026.03) \
  **Description**: This paper studies unsupervised reward model scaling by learning preferences over web-corpus document prefixes and suffixes without human annotations. It reports consistent RewardBench gains across model backbones and shows downstream improvements in best-of-N selection and policy optimization. \
  <a href="https://arxiv.org/abs/2603.02225"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Reward Modeling from Natural Language Human Feedback** (2026.01) \
  **Description**: This paper introduces RLVR on preference data for training Generative Reward Models, demonstrating that binary classification tasks make GRMs susceptible to guessing correct outcomes without sound critiques, and proposes a method to address this limitation. \
  <a href="https://arxiv.org/abs/2601.07349"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **A Survey of Process Reward Models: From Outcome Signals to Process Supervisions for Large Language Models** (2025.10) \
  **Description**: This survey reviews Process Reward Models for evaluating and guiding LLM reasoning at the step or trajectory level rather than only judging final answers. It organizes the full loop of process data generation, PRM construction, and PRM use in test-time scaling and reinforcement learning across math, code, multimodal reasoning, robotics, and agents. \
  <a href="https://arxiv.org/abs/2510.08049"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

## Video Generation RL

- **KVPO: ODE-Native GRPO for Autoregressive Video Alignment via KV Semantic Exploration** (2026.05) \
  **Description**: KVPO aligns streaming autoregressive video generators with human preferences using an ODE-native online GRPO framework. It replaces noise-based exploration with causal-semantic routing of historical KV cache entries and optimizes a velocity-field surrogate policy based on Trajectory Velocity Energy. \
  <a href="https://arxiv.org/abs/2605.14278"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://richard-zhang-ai.github.io/KVPO-Project/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Richard-Zhang-AI/KVPO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/Richard-ZZZZZ/KVPO"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Multimodal RL

- **CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning** (2026.11) \
  **Description**: CodingDINO trains an agent to write, render, inspect, and revise executable code that reconstructs 2D and 3D images and videos. Its multi-turn reinforcement learning rewards valid execution and visual agreement with the target using frozen DINO features and relative depth, learning code-based visual representations across six benchmarks. \
  <a href="https://arxiv.org/abs/2611.40817"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://skywalker-yqz.github.io/CodingDINO/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Skywalker-yqz/CodingDINO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/Skywalker0410/CodingDINO"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Turns Matter: Advancing Streaming Video RL via Turn-Level Credit** (2026.11) \
  **Description**: TurnWise adapts GRPO to streaming video understanding by scoring silence-completed prefixes to assign each respond-or-wait decision its own group-relative advantage. It averages token losses within turns and then across turns so short waiting decisions receive equal weight, improving streaming performance without a learned critic or extra rollouts. \
  <a href="https://arxiv.org/abs/2611.06728"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/XD111ds/turn-wise-rl"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/shuai22/turns-matter-rl-ckpt"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Adaptive Reward Routing: Dynamic Multi-Reward Optimization for Joint Audio-Video Diffusion via Forward-Process RL** (2026.09) \
  **Description**: Adaptive Reward Routing improves reinforcement learning for joint audio-video diffusion by using cross-attention responses to direct reward-driven updates and reward-gradient interactions to adjust competing objectives. It improves modality quality, semantic alignment, and audio-video synchronization over RL baselines. \
  <a href="https://arxiv.org/abs/2609.37200"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Reflection Anchors for Propagation-Aware Visual Retention in Long-Chain Multimodal Reasoning** (2026.05) \
  **Description**: RAPO addresses visual information fading during long vision-language reasoning with a GRPO-based policy optimization method. It selects high-entropy reflection anchors and uses a chain-masked KL objective to strengthen the image's influence on later reasoning steps. \
  <a href="https://arxiv.org/abs/2605.09614"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://coder-gx.github.io/RAPO/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/coder-gx/RAPO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **CapRL: Stimulating Dense Image Caption Capabilities via Reinforcement Learning** (2025.09) \
  **Description**: This paper introduces CapRL, the first RLVR framework for open-ended image captioning, which rewards captions by whether a vision-free language model can answer image questions using only the generated description. The resulting CapRL-3B model produces more informative and diverse captions, while its generated caption data improves large vision-language model pretraining across 12 benchmarks. \
  <a href="https://arxiv.org/abs/2509.22647"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/InternLM/CapRL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/internlm/CapRL-3B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Visual Planning: Let's Think Only with Images** (2025.05) \
  **Description**: This paper introduces Visual Planning, a paradigm that performs step-by-step planning through sequences of images rather than text for vision-first spatial tasks. Its Visual Planning via Reinforcement Learning (VPRL) framework uses GRPO to post-train large vision models and improves planning on FrozenLake, Maze, and MiniBehavior. \
  <a href="https://arxiv.org/abs/2505.11409"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/yix8/VisualPlanning"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## Reasoning RL

- **Are Dense Rewards Worth Their Tokens in GRPO?** (2026.11) \
  **Description**: Using a matched-compute protocol across 1,668 runs, this study finds that dense process rewards do not outperform standard GRPO once generated tokens and training time are counted, despite apparent gains per update. Selecting prompts with predicted success near one-half yields small, reproducible improvements at equal compute. \
  <a href="https://arxiv.org/abs/2611.13560"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning** (2026.07) \
  **Description**: This paper scales reinforcement learning with verifiable rewards from a base model to one trillion parameters through a stable pipeline combining clipped importance sampling, training-inference ratio correction, and mixed-precision control. The resulting model improves sample efficiency and reasoning quality while spontaneously developing structured, self-verifying, and adaptive reasoning behaviors. \
  <a href="https://arxiv.org/abs/2607.12395"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **All Roads Lead to Rome: Incentivizing Divergent Thinking in Vision-Language Models** (2026.04) \
  **Description**: This paper presents MUPO, a reinforcement learning approach that addresses diversity collapse in GRPO-trained VLMs by incentivizing divergent thinking across multiple solutions, enabling deeper yet broader reasoning patterns. \
  <a href="https://arxiv.org/abs/2604.00479"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://xytian1008.github.io/MUPO/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/xytian1008/MUPO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/xytian1008/MUPO-Thinker-7B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **VL-Calibration: Decoupled Confidence Calibration for Large Vision-Language Models Reasoning** (2026.04) \
  **Description**: This paper introduces VL-Calibration, a reinforcement learning framework that separates visual and reasoning confidence in large vision-language models to address confidently incorrect predictions. It estimates visual certainty from image-perturbation grounding and token entropy, then applies token-level advantage reweighting to improve calibration and visual reasoning accuracy. \
  <a href="https://arxiv.org/abs/2604.09529"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/Mr-Loevan/VL-Calibration"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **The Art of Efficient Reasoning: Data, Reward, and Optimization** (2026.03) \
  **Description**: This paper studies efficient reasoning in LLMs, using RL to incentivize short accurate trajectories, with findings on training stages, rewards, and generalization across models from 0.6B to 30B parameters. \
  <a href="https://arxiv.org/abs/2602.20945"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://wutaiqiang.github.io/project/Art"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **FIPO: Eliciting Deep Reasoning with Future-KL Influenced Policy Optimization** (2026.03) \
  **Description**: This paper presents FIPO, a reinforcement learning algorithm that overcomes reasoning bottlenecks in LLMs by addressing coarse-grained credit assignment in GRPO-style training, where outcome-based rewards fail to distinguish critical logical pivots from trivial tokens. \
  <a href="https://arxiv.org/abs/2603.19835"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Agentic Proposing: Enhancing Large Language Model Reasoning via Compositional Skill Synthesis** (2026.02) \
  **Description**: This paper introduces Agentic Proposing, a framework that uses a specialized agent with Multi-Granularity Policy Optimization (MGPO) to dynamically select and compose modular reasoning skills for synthesizing high-precision training trajectories. \
  <a href="https://arxiv.org/abs/2602.03279"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models** (2025.05) \
  **Description**: This paper studies policy entropy collapse as a bottleneck in RL for reasoning language models, showing an empirical relationship between entropy and downstream performance that makes the performance ceiling predictable. It derives entropy dynamics from the covariance between action probability and logit updates, then proposes Clip-Cov and KL-Cov to preserve exploration and improve downstream performance. \
  <a href="https://arxiv.org/abs/2505.22617"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Seek in the Dark: Reasoning via Test-Time Instance-Level Policy Gradient in Latent Space** (2025.05) \
  **Description**: This paper introduces LatentSeek, a test-time instance-level adaptation framework that uses policy gradients and self-generated rewards to iteratively optimize an LLM's latent representations without updating model parameters. It improves reasoning across GSM8K, MATH-500, and AIME2024 while typically converging within only a few iterations. \
  <a href="https://arxiv.org/abs/2505.13308"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://bigai-nlco.github.io/LatentSeek/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/bigai-nlco/LatentSeek"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning** (2025.01) \
  **Description**: This paper shows that pure reinforcement learning can directly elicit advanced reasoning behaviors in LLMs without human-labeled reasoning traces. The proposed framework induces self-reflection, verification, and adaptive strategy use, leading to strong gains on math, coding, and STEM reasoning tasks. \
  <a href="https://arxiv.org/abs/2501.12948"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://huggingface.co/deepseek-ai/DeepSeek-R1"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models** (2024.02) \
  **Description**: This paper introduces DeepSeekMath 7B, combining a carefully engineered web-scale math data selection pipeline with Group Relative Policy Optimization (GRPO), a PPO variant. The approach improves mathematical reasoning while reducing PPO's memory usage, reaching strong competition-level MATH performance without external tools or voting. \
  <a href="https://arxiv.org/abs/2402.03300"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/deepseek-ai/deepseek-math"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/deepseek-ai/deepseek-math-7b-rl"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Agentic RL

- **OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents** (2026.12) \
  **Description**: OSCP adds an auxiliary objective to agent reinforcement learning that uses successful on-policy rollouts to predict task-relevant state changes in temporal order until task completion. Joint training improves ALFWorld and WebShop success rates over GRPO without extra environment interactions, a separate world model, or inference-time overhead. \
  <a href="https://arxiv.org/abs/2612.13675"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://zyy182.github.io/OSCP/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/zyy182/OSCP"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-ALFWorld"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution** (2026.11) \
  **Description**: MemRSI trains a personal-memory manager with SFT and state-conditioned GRPO in a multimodal memory environment, then lets it revise its own learning harness when further training improves memory utility. Across three long-term conversational-memory benchmarks, it raises the average judge score by 8.6 points over the strongest controlled baseline. \
  <a href="https://arxiv.org/abs/2611.36706"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Sharpening Tax in Post-Training** (2026.10) \
  **Description**: This paper finds that RL post-training often raises agents' single-shot accuracy while reducing the range of tasks they can solve with repeated attempts, and introduces Sharpening Tax to measure the lost test-time scalability. Posterior-tempered group sampling adapts rollout temperature to task difficulty during RL training, improving both accuracy and solution coverage. \
  <a href="https://arxiv.org/abs/2610.01509"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://changdaeoh.github.io/sharpening-tax/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/changdaeoh/sharpening-tax"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement** (2026.10) \
  **Description**: MiMo-V2.6 scales agentic reinforcement learning through asynchronous large-batch training, diverse environments and harnesses, and groupwise agentic grading for more informative rewards on long-horizon tasks. Router freezing, layered defenses against reward hacking, and unified mixed-task rollout infrastructure support stable scaling across coding, general, visual, and cybersecurity tasks. \
  <a href="https://arxiv.org/abs/2610.11959"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://mimo.xiaomi.com/rl/mimo-v26/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Agent-Reflex: Teaching Language Agents to Act Reflectively** (2026.10) \
  **Description**: Agent-Reflex trains tool-using agents to reflect proactively and recover from noisy tool feedback and user corrections by mining reusable reflection skills and converting them into reflective supervised fine-tuning data. Its On-Policy Reflective Policy Optimization combines agentic RL under noisy interactions with reflection-guided on-policy distillation, improving long-horizon tool use and robustness to noise. \
  <a href="https://arxiv.org/abs/2610.17953"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/RUC-NLPIR/Agent-Reflex"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/dongguanting/agent-reflex"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Multiscale Policy Optimization for Long-Horizon LLM Agents** (2026.10) \
  **Description**: Multiscale Policy Optimization aligns long-horizon agent training with turn-level value changes by combining multiscale advantage estimation for token-level credit assignment with turn-level importance sampling for policy updates. It improves performance over RL baselines on search, tool-use, and automation tasks. \
  <a href="https://arxiv.org/abs/2610.35013"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/IQuestLab/Multiscale-Policy-Optimization"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **SafeEvolve: Harness-Policy Co-Evolution from Agent Experience for Safety Alignment** (2026.09) \
  **Description**: SafeEvolve uses safety evidence from on-policy agent trajectories to co-evolve runtime safety prompts, hierarchical skills, and the policy. It combines bounded, auditable harness updates with harness-use SFT and harness-augmented RL using verifier-decomposed rewards, improving the balance between safety and task utility during multi-step interactions. \
  <a href="https://arxiv.org/abs/2609.02786"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/MaoPopovich/SafeEvolve"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization** (2026.09) \
  **Description**: X-Tree mines reusable hierarchies of action spans from agent trajectories without LLM calls, merging frequently reused and successful subprocedures into an experience tree. Its nodes guide offline RL as training instances, online RLVR through adaptive skill bonuses, and on-policy self-distillation as privileged teacher context. \
  <a href="https://arxiv.org/abs/2609.32993"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://sitaocheng.github.io/xtree/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/sitaocheng/X-Tree"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/papers/2609.32993"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **DART-SD: Diamond-topology Aware Retrieval and Tuning for Self-Distillation of Multi-Turn Tool-Calling Agents** (2026.08) \
  **Description**: This paper proposes DART-SD, a topology-aware self-distillation framework that represents multi-turn tool execution as an Interaction-State Transition Graph (ISTG), preserving the diamond-shaped alternatives induced by order-independent sub-goals. It identifies the Critical Topological Breakpoint (CTB) in failed student rollouts and applies supervision only to retrieved recovery steps, protecting valid prefixes while progressively improving tool-use behavior. \
  <a href="https://arxiv.org/abs/2608.18524"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **ContextPilot: Teaching Agents for Proactive Context Management via Fine-grained RL** (2026.08) \
  **Description**: ContextPilot equips long-horizon agents with planning, long-term memory, and soft context-offloading tools to keep working context compact. Its context-aware partial rollout and action-level credit assignment focus exploration and policy updates on consequential context-editing decisions, improving long-context QA and deep-search performance. \
  <a href="https://arxiv.org/abs/2608.28476"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://tencent.github.io/ContextPilot/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Tencent/ContextPilot"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/panzs19/contextpilot"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **EnvHarness: Awakening Static Worlds for Agent Learning** (2026.08) \
  **Description**: EnvHarness wraps static agent environments with composable plug-in components that reshape their behavior while preserving the original logic and verifiers. Its automated EnvRigger diagnoses policy weaknesses from trajectories and synthesizes targeted environments, providing stronger learning signals for reinforcement learning and continuous policy-environment co-evolution. \
  <a href="https://arxiv.org/abs/2608.19880"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://envharness.com/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/google-research/envharness"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Skill Self-Play: Pushing the Frontier of LLM Capability with Co-Evolving Skills** (2026.07) \
  **Description**: This paper introduces Skill Self-Play, a reinforcement learning framework in which a proposer, solver, and dynamic skill controller co-evolve through skill-conditioned task generation, frontier exploration, and feedback-driven skill-library updates. It combines reliable skill-specific verification with open-ended task diversity to improve tool use and reasoning across diverse LLM backbones. \
  <a href="https://arxiv.org/abs/2607.22529"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/Qwen-Applications/skill-self-play"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **OpenForgeRL: Train Harness-native Agents in Any Environment** (2026.07) \
  **Description**: OpenForgeRL is an open-source framework for end-to-end reinforcement learning of agents inside the stateful, multi-process inference harnesses and environments used at deployment. A lightweight recording proxy converts harness model calls into data for standard RL stacks, while a Kubernetes orchestrator isolates and scales rollouts across tool-use and multimodal GUI environments. \
  <a href="https://arxiv.org/abs/2607.21557"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/MSR-Orchard/OpenForge-RL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **OPID: On-Policy Skill Distillation for Agentic Reinforcement Learning** (2026.06) \
  **Description**: This paper proposes OPID, which extracts hierarchical episode- and step-level skills from completed on-policy trajectories and converts their effect into token-level self-distillation advantages alongside the outcome advantage. Its critical-first routing supplies dense, distribution-matched hindsight supervision, improving agent performance, sample efficiency, and robustness on embodied, web-shopping, and search-based tasks. \
  <a href="https://arxiv.org/abs/2606.26790"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/jinyangwu/OPID"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Group-Graph Policy Optimization for Long-Horizon Agentic Reinforcement Learning** (2026.06) \
  **Description**: This paper proposes Group-Graph Policy Optimization (G2PO), which converts sampled interaction trajectories into a global state-transition graph to reduce variance in state-value estimation for long-horizon agentic reinforcement learning. Its group-aggregation values and edge-centric advantages provide fine-grained credit assignment under sparse, delayed rewards, improving success rates by up to 22.2% over GRPO. \
  <a href="https://arxiv.org/abs/2606.22995"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/Nala-YN/G2PO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Spreadsheet-RL: Advancing Large Language Model Agents on Realistic Spreadsheet Tasks via Reinforcement Learning** (2026.05) \
  **Description**: Spreadsheet-RL is an RL fine-tuning framework for training specialized spreadsheet agents in a realistic Microsoft Excel environment, addressing complex multi-step workflows that prompting-based agents struggle with. It adds automated start-goal spreadsheet data collection, a multi-turn Spreadsheet Gym with sandboxed Excel tools, and a Domain-Spreadsheet benchmark to improve real-world spreadsheet automation. \
  <a href="https://arxiv.org/abs/2605.22642"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://spreadsheet-rl.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Spreadsheet-RL/Spreadsheet-RL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Search-R2: Enhancing Search-Integrated Reasoning via Actor-Refiner Collaboration** (2026.02) \
  **Description**: This paper introduces Actor-Refiner collaboration to address the multi-scale credit assignment problem in search-integrated reasoning RL, where sparse trajectory-level rewards fail to distinguish high-quality reasoning from fortuitous guesses, reducing redundant or misleading search behaviors. \
  <a href="https://arxiv.org/abs/2602.03647"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **SkillRL: Evolving Agents via Recursive Skill-Augmented Reinforcement Learning** (2026.02) \
  **Description**: SkillRL distills raw agent trajectories into a hierarchical SkillBank, retrieves general and task-specific heuristics adaptively, and recursively evolves the skill library alongside the policy during reinforcement learning. This reduces token overhead while improving generalization and performance across embodied, web-shopping, and search-augmented tasks. \
  <a href="https://arxiv.org/abs/2602.08234"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/aiming-lab/SkillRL"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/Jianwen/SkillRL-SFT-Data"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Arena-RL: Training LLMs as Game Players with Vision-Language Action Models** (2026.01) \
  **Description**: This paper introduces Arena-RL, a reinforcement learning framework that trains LLM-driven agents to play visual games via vision-language action models, focusing on policy improvement from interactive game feedback. It demonstrates that reward-driven optimization over game trajectories can significantly improve strategic decision-making and generalization across game environments. \
  <a href="https://arxiv.org/abs/2601.06487"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Agentic Reinforced Policy Optimization** (2025.07) \
  **Description**: This paper introduces ARPO, an agentic RL algorithm for training multi-turn LLM agents that must balance long-horizon reasoning with stepwise tool interactions. It uses entropy-adaptive rollout sampling and advantage attribution over tool-use steps, improving performance across computational reasoning, knowledge reasoning, and deep search benchmarks with roughly half the tool budget of prior trajectory-level RL methods. \
  <a href="https://arxiv.org/abs/2507.19849"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/RUC-NLPIR/ARPO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/collections/dongguanting/arpo-688229ff8a6143fe5b4ad8ae"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning** (2025.03) \
  **Description**: This paper introduces Search-R1, an RL framework where LLMs learn to autonomously generate search queries during step-by-step reasoning with real-time retrieval, improving their ability to acquire external knowledge and up-to-date information. \
  <a href="https://arxiv.org/abs/2503.09516"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/PeterGriffinJin/Search-R1"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Search-o1: Agentic Search-Enhanced Large Reasoning Models** (2025.01) \
  **Description**: This paper introduces Search-o1, a framework that enhances large reasoning models with an agentic retrieval-augmented generation mechanism and a Reason-in-Documents module for refining retrieved documents, addressing knowledge insufficiency in extended reasoning processes. \
  <a href="https://arxiv.org/abs/2501.05366"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/sunnynexus/Search-o1"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## VLA RL

- **SRPO: Self-Referential Policy Optimization for Vision-Language-Action Models** (2025.11) \
  **Description**: This paper proposes SRPO, a reinforcement learning framework for vision-language-action models that replaces sparse binary rewards with progress-wise rewards derived from the model's own successful trajectories. It uses latent world-model representations to measure behavioral progress robustly and achieves state-of-the-art manipulation success on LIBERO with far fewer RL steps. \
  <a href="https://arxiv.org/abs/2511.15605"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

# Agents Application

## Computer Use

- **WorkX: A Privacy-first and Cost-efficient AI Assistant** (2026.12) \
  **Description**: WorkX is a desktop agent that chooses between on-device and cloud models each turn based on reasoning complexity and expected tool use, maintaining separate model contexts from a shared execution history. Across nine simulated multi-turn conversations, hybrid inference reduced cloud token usage by 42.61% and estimated API charges by 38.05% compared with cloud-only inference, while the mean composite score fell from 95.53 to 86.44. \
  <a href="https://arxiv.org/abs/2612.36899"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://workx-app.pages.dev/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/AMAP-ML/WorkX"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Learning from Failure: Inference-Time Self-Improvement for Computer-Use Agents** (2026.06) \
  **Description**: This paper proposes a failure-driven inference-time self-improvement loop for computer-use agents that turns failed trajectories into LLM-diagnosed strategy and code patches, rather than discarding them. On OSWorld, it upgrades OpenCUA-72B from 42.3% to 48.9% without additional training and only modest inference overhead. \
  <a href="https://arxiv.org/abs/2606.31270"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/snow10072740/Learning_from_Failure"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## Tool Use

- **OpenVLHarness: Real World Visual Agentic Tool-Use with Multimodal Memory** (2026.10) \
  **Description**: OpenVLHarness combines task-level tool interfaces and evidence rendering with persistent multimodal memory, retaining images, structured data, and web references as addressable artifacts. A coding interface composes evidence across tools, enabling iterative visual reasoning and improving performance across 22 benchmarks with eight open and proprietary backbones. \
  <a href="https://arxiv.org/abs/2610.26860"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://openvlharness.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/uclanlp/OpenVLHarness"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/uclanlp/OpenVLHarness-Evaluation-Datasets"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Is Grep All You Need? How Agent Harnesses Reshape Agentic Search** (2026.05) \
  **Description**: This paper empirically studies how retrieval strategy, agent harness design, and tool-result delivery interact in agentic search. Across LongMemEval experiments with Chronos and provider CLI harnesses, grep often outperforms vector retrieval, while overall performance remains strongly shaped by the harness and tool-calling style. \
  <a href="https://arxiv.org/abs/2605.15184"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction** (2026.05) \
  **Description**: This paper introduces Direct Corpus Interaction (DCI), a retrieval paradigm in which agents search raw corpora with general-purpose terminal tools such as grep, file reads, and lightweight scripts instead of fixed top-k retrievers. DCI requires no embedding model, vector index, or retrieval API, and substantially outperforms sparse, dense, and reranking baselines on IR benchmarks and end-to-end agentic search tasks. \
  <a href="https://arxiv.org/abs/2605.05242"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Thinking with Programming Vision: Towards a Unified View for Thinking with Images** (2025.12) \
  **Description**: This paper identifies brittleness in current multimodal tool-using reasoning under simple image orientation changes and corruptions, and proposes CodeVision, a code-as-tool framework that lets models invoke arbitrary image operations through generated code. It combines SFT and RL with dense process rewards to improve multi-tool reasoning, execution efficiency, and error recovery on thinking-with-images tasks. \
  <a href="https://arxiv.org/abs/2512.03746"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/ByteDance-BandAI/CodeVision"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## Web Agents

- **Tongyi DeepResearch Technical Report** (2025.10) \
  **Description**: Tongyi DeepResearch is a 30.5B-parameter agentic language model with 3.3B parameters activated per token, built for long-horizon information-seeking tasks through agentic mid-training and post-training. A fully automatic data synthesis pipeline and stage-specific environments enable scalable, stable interactions across training stages. \
  <a href="https://arxiv.org/abs/2510.24701"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://tongyi-agent.github.io/blog/introducing-tongyi-deep-research/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Alibaba-NLP/DeepResearch"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/Alibaba-NLP/Tongyi-DeepResearch-30B-A3B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Data Agents

- **Data Agents: Levels, State of the Art, and Open Problems** (2026.02) \
  **Description**: Data agents use LLMs and tools to automate data management, preparation, and analysis, but inconsistent definitions obscure capability and accountability boundaries. This tutorial introduces an L0-L5 autonomy taxonomy and lifecycle-driven survey, mapping current systems and outlining a roadmap toward proactive and generative data agents. \
  <a href="https://arxiv.org/abs/2602.04261"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/HKUSTDial/awesome-data-agents"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Clio: Privacy-Preserving Insights into Real-World AI Use** (2024.12) \
  **Description**: Clio is a privacy-preserving platform that uses AI assistants to extract, cluster, and summarize aggregate patterns from millions of conversations without requiring human reviewers to inspect raw data. Its evaluations and deployment on one million Claude.ai conversations show how large-scale usage analysis can reveal real-world applications and emerging safety risks while protecting user privacy. \
  <a href="https://arxiv.org/abs/2412.13678"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.anthropic.com/news/clio"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

## AI Research

- **Repo-To-Skill: Distilling GitHub Repositories Into AI4AI Skills** (2026.09) \
  **Description**: This paper identifies operational knowledge as the missing layer in autonomous ML research agents and presents DisCo, a skill-powered agent that distills repository knowledge into compact, verified, reusable skills. Its AREX-Skill Library contains over 5,000 skills distilled from 1,000 repositories, and the skill-equipped agent substantially improves performance across four autonomous research benchmarks under a fixed backbone, harness, and execution budget. \
  <a href="https://arxiv.org/abs/2609.02749"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/VectorSpaceLab/AREX-Skill"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Agentic Artifact Creation: Systems, Evaluation, Principles, and Opportunities** (2026.08) \
  **Description**: This survey defines agentic artifact creation as stateful construction in which an AI system materially builds or revises a deliverable, with intermediate observations redirecting later work. It reviews 230 systems and 29 benchmarks across six artifact families, analyzes construction and evaluation challenges, and proposes principles for explicit responsibility, targeted repair, and post-change revalidation. \
  <a href="https://arxiv.org/abs/2608.28122"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://agentic-creation.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/GeminiLight/awesome-agentic-artifact-creation"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **AutoResearch: Insight In, Hallucination Out** (2026.08) \
  **Description**: AutoResearch is a two-stage multi-agent system that links research-idea generation with evidence-grounded execution, using cross-model review, experiment decomposition, and independent audits. Across cross-modal retrieval, systems optimization, and benchmark-driven machine learning, it turns candidate ideas into measurable progress while detecting and correcting unreliable experimental results. \
  <a href="https://arxiv.org/abs/2608.17906"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/EvoMap/AutoResearch"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Spark-to-Paper: End-to-End Research Paper Generation as a Composable Skill** (2026.08) \
  **Description**: Spark-to-Paper implements end-to-end research paper generation as thirteen composable skills inside an existing coding assistant, covering literature retrieval, experiment planning and execution, evidence-guided revision, and editable figure production. It combines deterministic integrity checks with self-critique and bounded recovery from self-refutation loops to keep long-horizon research workflows grounded in measured evidence. \
  <a href="https://arxiv.org/abs/2608.11924"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://spark-to-paper-skills.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Spark-To-Paper-Skills/spark-to-paper-skills"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **AI for Auto-Research: Roadmap & User Guide** (2026.05) \
  **Description**: This survey analyzes AI-assisted research across creation, writing, validation, and dissemination, showing where automation is reliable and where autonomy still fails on novelty, experiments, and scientific judgment. It provides a lifecycle taxonomy, benchmark suite, tool inventory, design principles, and practitioner playbook for human-governed AI research workflows. \
  <a href="https://arxiv.org/abs/2605.18661"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://worldbench.github.io/awesome-ai-auto-research"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/worldbench/awesome-ai-auto-research"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Crafter: A Multi-Agent Harness for Editable Scientific Figure Generation from Diverse Inputs** (2026.05) \
  **Description**: This paper proposes Crafter, a multi-agent harness for generating publication-style scientific figures across multiple figure types and input conditions, and CraftEditor for converting raster outputs into editable SVGs. It also introduces CraftBench, a human-annotated benchmark for scientific figure generation, and shows gains over standalone generators and agentic baselines. \
  <a href="https://arxiv.org/abs/2605.30611"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/HaozheZhao/Crafter"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/BleachNick/CraftBench"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **AIRA_2: Overcoming Bottlenecks in AI Research Agents** (2026.03) \
  **Description**: This paper introduces AIRA_2, an AI research agent architecture that addresses limited experiment throughput, noisy validation-based selection, and static single-turn operators. It combines asynchronous multi-GPU workers, Hidden Consistent Evaluation, and interactive ReAct agents to improve long-horizon research task performance. \
  <a href="https://arxiv.org/abs/2603.26499"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

## Agent Skills

- **med-e1: Towards Building Action Infrastructure for Medical Agents by Recursive Self-Improvement** (2026.12) \
  **Description**: The med-e1 plugin library pairs step-by-step clinical skills with 15 tools that let medical agents consult 75 reference sources. Its recursive self-improvement engine revises plugins using agent session logs, uses validation tasks to decide which edits to keep or roll back, and refines the strategy for proposing future edits. \
  <a href="https://arxiv.org/abs/2612.35112"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://uni-medical.github.io/med-e1/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/uni-medical/med-e1"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/med-e/med-e1"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **SkillEvo: Self-Renewing Evolution Gradients from Multi-Turn Interaction Feedback** (2026.08) \
  **Description**: SkillEvo evolves agent skills using multi-turn user simulation to continuously generate feedback that reveals layered interaction failures. An independent governance layer repairs factual degradation and structural bloat, outperforming self-reflection and single-turn-QA-driven evolution across production cloud-service skills. \
  <a href="https://arxiv.org/abs/2608.13120"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **SkillsVote: Lifecycle Governance of Agent Skills from Collection, Recommendation to Evolution** (2026.05) \
  **Description**: SkillsVote addresses noisy and hard-to-govern agent trajectories by treating Agent Skills as reusable experience artifacts with collection, recommendation, attribution, and evolution controls. It profiles large-scale open-source skill corpora, recommends structured skill context before execution, and admits only evidence-gated successful discoveries to improve frozen agents without model updates. \
  <a href="https://arxiv.org/abs/2605.18401"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://skills.vote/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MemTensor/skills-vote"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **From Context to Skills: Can Language Models Learn from Context Skillfully?** (2026.04) \
  **Description**: Ctx2Skill addresses context learning for long, dense contexts where manual skill annotation is costly and automated skill construction lacks external feedback. It uses a multi-agent self-play loop with Cross-time Replay to autonomously discover, refine, and select reusable natural-language skills that improve solving rates across language models. \
  <a href="https://arxiv.org/abs/2604.27660"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/S1s-Z/Ctx2Skill"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/ssz1111/Ctx2Skill"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **SkillReducer: Optimizing LLM Agent Skills for Token Efficiency** (2026.03) \
  **Description**: This paper presents SkillReducer, a two-stage optimization framework that compresses LLM agent skills (pre-packaged instruction sets) by 48% for descriptions and 39% for body while improving functional quality by 2.8%, reducing token costs and attention dilution in agent contexts. \
  <a href="https://arxiv.org/abs/2603.29919"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

## Agent Development

- **CAMEL Framework: A Comprehensive Framework for Scaling Agent Systems and Applications** (2026.12) \
  **Description**: CAMEL provides modular components that human developers and autonomous coding agents can combine to study how multi-agent systems scale as agents and environments grow in number and agents evolve. The authors evaluate the framework across more than 30 benchmarks and applications spanning multiple domains. \
  <a href="https://arxiv.org/abs/2612.18082"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.camel-ai.org/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/camel-ai/camel"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Thinking Fast, Anywhere: One System-1 for the Decision Points of Any Agent Workflow** (2026.11) \
  **Description**: AnyS1 compiles enumerable decisions from procedural agent skills and trains one calibrated 4B System-1 on execution-grounded states to handle routine choices across unseen workflows. At run time, it defers uncertain decisions to System-2 while preserving task success and reducing episode cost and model-call time. \
  <a href="https://arxiv.org/abs/2611.23751"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://middle-chunjie.github.io/AnyS1/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/middle-chunjie/AnyS1"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/smSquirrel/AnyS1-4B"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Fewer Tokens, Better Action: GPT-6 Astra Robot Agents with 14% Higher Success Rate but 65% Fewer Tokens** (2026.10) \
  **Description**: PyRUA-Lean lets robot agents compose action primitives and VLA policies in executable Python cells with conditional checks, local retries, and selective visual feedback. Across 700 simulated tasks, it raises success from 63.1% to 71.7% under equal LLM-call budgets; on tasks both agents solve, it uses 49% fewer calls and 65% fewer input tokens. \
  <a href="https://arxiv.org/abs/2610.01939"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://dagroup-pku.github.io/PyRUA-Lean/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/DAGroup-PKU/PyRUA-Lean"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Self-Evolving Agent Harness** (2026.10) \
  **Description**: This paper formalizes feedback-driven harness self-evolution with fixed model weights, separating persistent update targets from revision proposal and admission mechanisms across prompts, memory, workflows, tools, and runtime code. It analyzes evolutionary search and continual PAC-learning guarantees under explicit assumptions, and discusses evaluation, applications, and deployment accountability. \
  <a href="https://arxiv.org/abs/2610.18813"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://zgcagi.github.io/Harness-RSI/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **RSIHub: A Composable Framework for Agent-Evolution Methods** (2026.10) \
  **Description**: RSIHub provides shared infrastructure for agent-evolution methods, combining reusable operators and recipes with controlled mutable resources, fixed evaluation, recovery, and traceable candidate histories. It implements AHE, Hyperagents, A-Evolve, and GEPA without changing the framework core, enabling comparisons under consistent evaluation conditions. \
  <a href="https://arxiv.org/abs/2610.32253"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://simpleagentlab.com/rsihub/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/simple-agent-lab/RSIHub"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Qwen-Planner-Agent: A Closed-Loop AI-for-AI Framework for Real-World Mobile Planner Agents** (2026.09) \
  **Description**: Qwen-Planner-Agent links agent-driven task and trajectory generation, supervised and reinforcement learning for a mobile planner, and evidence-guided harness refinement in a closed development loop. Its competence-aware reward design reduces reasoning and tool-use costs while preserving task performance. \
  <a href="https://arxiv.org/abs/2609.29892"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://tongyi-mai.github.io/Qwen-Planner-Agent/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement** (2026.09) \
  **Description**: This paper uses the Headroom-Closed Index to examine current LLM limitations and proposes a five-stage roadmap for recursive self-improvement, from executing human-directed changes to improving the improvement process itself. It surveys requirements and challenges across scientific discovery, embodied intelligence, and software engineering. \
  <a href="https://arxiv.org/abs/2609.11873"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://theseus-labs-rsi.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/theseus-labs-rsi/awesome-rsi"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Raven: The Harness of Harnesses for Composable Agentic Intelligence** (2026.09) \
  **Description**: Raven automatically constructs and evolves modular harnesses for specific models and domains, then composes the resulting agents through a Host Agent that decomposes goals, coordinates execution, and integrates results. Its archives and EverOS preserve task experience for reusable skills and future collaboration. \
  <a href="https://arxiv.org/abs/2609.33439"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://raven.evermind.ai/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/EverMind-AI/Raven"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Agent Priors-guided Policy Learning** (2026.09) \
  **Description**: APPL uses each skill policy's structural prior as an interface between learning from a few demonstrations and agent-based skill composition. A construction agent trains and verifies prior-specific policies, while a runtime agent selects and combines them for new tasks and scenes. \
  <a href="https://arxiv.org/abs/2609.35690"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://agentics-robotics.github.io/APPL/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Agentics-robotics/Agent-Priors-guided-Policy-Learning"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/papers/2609.35690"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **LongHorizon-Harness: Advancing Long-Horizon Agents for Real-World Tasks** (2026.08) \
  **Description**: LongHorizon-Harness reframes long-horizon execution as explicit task-state management, updating external state only with facts independently verified from the environment. Its Manage-Execute-Audit loop separates planning, fresh-context execution, and read-only verification, improving reliability across computer-use and terminal benchmarks. \
  <a href="https://arxiv.org/abs/2608.01964"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **OneDayAgent: Towards a Long-Horizon Harness for Autonomous Agents** (2026.08) \
  **Description**: OneDayAgent turns open-ended long-horizon requests into a managed execution process that combines bounded subtask decomposition, execution memory under context pressure, and global verification with targeted repair across heterogeneous tools. On 104 AgentIF-OneDay tasks, it scores 0.821 with GLM-5.2 and runs across five backend LLMs from three model families without backend-specific tuning. \
  <a href="https://arxiv.org/abs/2608.05013"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/zjunlp/OneDayAgent"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/zjunlp/onedayagent_traj"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Self-Evolving Coding Agents** (2026.08) \
  **Description**: This survey defines self-evolving coding agents and organizes the field through an object-centered taxonomy of evolving frameworks, memory, skills, tools, models, and collaboration structures, complemented by when evolution occurs and which software-specific evidence drives it. It also identifies executable feedback, repository context, and coding trajectories as distinctive foundations for evolution while outlining challenges in reliability, safety, cost, maintainability, and generalization. \
  <a href="https://arxiv.org/abs/2608.03392"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/zhouhao1024/Awesome-Self-Evolving-Coding-Agents"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Prime Agent: A Self-Improving RLM Harness** (2026.08) \
  **Description**: Prime Agent is an open-source harness for long-horizon evaluation and coding workflows that combines a persistent IPython REPL, durable histories and reusable agent assets, and recursively coordinated subagents. It standardizes execution, recovery, verification, and resource accounting while letting models construct their own strategies, substantially improving performance across reasoning, coding, and autonomous-task benchmarks. \
  <a href="https://arxiv.org/abs/2608.23552"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.primeintellect.ai/blog/prime-agent"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/PrimeIntellect-ai/prime-agent"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/papers/2608.23552"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Apodex 1.1: Scaling Agentic Intelligence for Complex Work** (2026.08) \
  **Description**: Apodex 1.1 develops sustained, verifiable progress on complex real-world tasks through Environment Scaling and Agentic Coordination Scaling, combining executable file, search, and code environments with stateful multi-agent decomposition, asynchronous coordination, and replanning. Its shared execution harness and AgentOS turn trajectories and coordination traces into reliable behavior, while the 35B-parameter Apodex 1.1 Mini provides a locally deployable form of this working capability. \
  <a href="https://arxiv.org/abs/2608.23283"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://www.apodex.com/blog/apodex-1.1-scaling-agentic-intelligence-for-complex-work"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/ApodexAI/FrontierAgent"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/papers/2608.23283"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **Harness Handbook: Making Evolving Agent Harnesses Readable,Navigable, and Editable** (2026.07) \
  **Description**: This paper introduces Harness Handbook, a behavior-centric representation that combines static analysis with LLM-assisted structuring to map distributed agent-harness behaviors to their source code. Its Behavior-Guided Progressive Disclosure method improves behavior localization and edit planning while reducing planner token usage. \
  <a href="https://arxiv.org/abs/2607.13285"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://ruhan-wang.github.io/Harness-Handbook/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/Ruhan-Wang/Harness_Handbook"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **LLM-as-a-Verifier: A General-Purpose Verification Framework** (2026.07) \
  **Description**: This paper introduces LLM-as-a-Verifier, a training-free framework that derives continuous verification scores from scoring-token probability distributions and scales verification through finer score granularity, repeated evaluation, and criteria decomposition. It provides accurate, fine-grained feedback for selecting and tracking agent solutions across coding, robotics, and medicine. \
  <a href="https://arxiv.org/abs/2607.05391"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://llm-as-a-verifier.com/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/llm-as-a-verifier/llm-as-a-verifier"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Towards Long-Horizon Agents: A Survey** (2026.07) \
  **Description**: This survey formalizes long-horizon agency as a harness-coupled decision process and presents a unified taxonomy spanning externalized harness engineering and internalized model optimization. It organizes the field's evolution, applications, benchmarks, and open problems through six connected perspectives. \
  <a href="https://openreview.net/forum?id=HyhfhlbWGh"><img src="assets/icons/paper.svg" alt="Paper" width="20"></a>
  <a href="https://long-horizon-agents.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/RUC-NLPIR/Awesome-Long-Horizon-Agents"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Nurture-First Agent Development: Building Domain-Expert AI Agents Through Conversational Knowledge Crystallization** (2026.03) \
  **Description**: This paper proposes Nurture-First Development, a paradigm for growing domain-expert agents through structured conversational interaction rather than fixed code-first or prompt-first construction. It formalizes a Knowledge Crystallization Cycle, Three-Layer Cognitive Architecture, Dual-Workspace Pattern, and Spiral Development Model for continuously converting tacit practitioner knowledge into reusable agent assets. \
  <a href="https://arxiv.org/abs/2603.10808"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Controlled Self-Evolution for Algorithmic Code Optimization** (2026.01) \
  **Description**: This paper proposes EvoControl, a controlled self-evolution framework for algorithmic code optimization that balances correctness with exploration across generate-verify-refine cycles. It uses staged self-evolution, genetic-style population search, and evolutionary memory to improve code quality on challenging algorithmic benchmarks. \
  <a href="https://arxiv.org/abs/2601.07348"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/QuantaAlpha/EvoControl"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents** (2025.05) \
  **Description**: Darwin Gödel Machine (DGM) is a self-improving coding-agent system that repeatedly rewrites its own code, evaluates each change on coding benchmarks, and explores an expanding archive of agent variants. It raises performance from 20.0% to 50.0% on SWE-bench and from 14.2% to 30.7% on Polyglot, outperforming ablations without self-improvement or open-ended exploration. \
  <a href="https://arxiv.org/abs/2505.22954"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://sakana.ai/dgm/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/jennyzzt/dgm"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## Agent Evaluation

- **AutoCV-Bench: Can Frontier Models Autonomously Solve Computer Vision Problems?** (2026.12) \
  **Description**: AutoCV-Bench tests whether models can build deployable computer vision systems on 46 tasks across six domains, each with a compute budget and a human expert reference. When models guided a fixed coding agent instead of handling development independently, the average score rose from 68.9 to 69.5 and token costs fell by 59%. \
  <a href="https://arxiv.org/abs/2612.29408"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://mbzuai-oryx.github.io/autocv-bench/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/mbzuai-oryx/autocv-bench"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Self-Evolving Evaluation Environments for Computer-Use Agents** (2026.11) \
  **Description**: CUA-SEE is a closed-loop evaluation environment that co-evolves tasks and executable verifiers from computer-use agent rollouts. It expands benchmark difficulty and coverage, probes agent-specific capability boundaries, and validates state-grounded checkpoints to improve evaluation precision. \
  <a href="https://arxiv.org/abs/2611.30962"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **UserArena: Benchmarking Interactive User Simulation for Long-Horizon Shopping Agents** (2026.10) \
  **Description**: UserArena benchmarks long-horizon shopping-agent user simulation with 64,729 real e-commerce sessions, an interactive environment, and five levels of evaluation validated against production A/B outcomes. It also introduces On-Policy Trajectory Distillation, which uses trajectory-level intent to supervise student-generated rollouts and improve simulation fidelity. \
  <a href="https://arxiv.org/abs/2610.30932"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://recgpt-team.github.io/UserArena-Page/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/RecGPT-Team/UserArena"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **SWE-Bench ProMax: Benchmarking Agents on Large-Scale Multilingual Code Refactoring** (2026.08) \
  **Description**: SWE-Bench ProMax is an expert-curated benchmark of 170 large-scale code-refactoring tasks drawn from real commits across seven programming languages, with rewritten specifications and manually reviewed tests. Its cross-file tasks average 11.4 modified files and 261.6 changed lines, while the best evaluated frontier model resolves only 41.2%. \
  <a href="https://arxiv.org/abs/2608.09802"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://huggingface.co/datasets/swe-bench-promax/SWE-Bench-ProMax"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **HarnessEval-W: Agentifying the Evaluation of Visual Worlds** (2026.08) \
  **Description**: HarnessEval-W is an agentified pipeline for evaluating world-model rollouts: a parent agent decomposes each case into measurable subproblems, delegates them to tool-equipped specialists, validates their evidence, and produces an auditable evidence tree instead of only a scalar score. Across 330 cases and 18 world models, its judgments closely align with human preferences while providing fine-grained diagnoses. \
  <a href="https://arxiv.org/abs/2608.16859"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://mirros-lab.github.io/HarnessEval-W/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/MirroS-Lab/HarnessEval-W"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **LoopArena: Benchmarking Models as Runtime Controllers for Loop Engineering** (2026.08) \
  **Description**: LoopArena benchmarks how well a Controller model guides a separate, fixed coding-agent Worker through long-running software tasks using structured evidence and loop contracts. Its three evaluation settings range from next-step contract selection to full-task control; the best observed full-task strict success rate is 24.69%, while the lower-cost condensed setting reduces estimated inference cost by 64.4% on average. \
  <a href="https://arxiv.org/abs/2608.28281"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://amap-ml.github.io/LoopArena/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/AMAP-ML/LoopArena"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/papers/2608.28281"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **AutoLab: Can Frontier Models Solve Long-Horizon Auto Research and Engineering Tasks?** (2026.06) \
  **Description**: AutoLab introduces a benchmark for ultra-long-horizon closed-loop optimization across system optimization, puzzles, model development, and CUDA kernels, with 36 expert-curated tasks that require agents to iteratively edit, run, measure, and improve real artifacts under strict budgets. Evaluations of 17 frontier models show that persistence and empirical feedback, rather than initial attempt quality alone, dominate success, motivating more time-aware and iterative autonomous-agent research. \
  <a href="https://arxiv.org/abs/2606.05080"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://autolab.moe/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/autolabhq/autolab"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **From Holistic Evaluation to Structured Criteria: Rubrics Across the Evolving LLM Landscape** (2026.06) \
  **Description**: This survey presents rubrics as explicit, structured criteria that turn holistic quality judgments into verifiable and actionable standards for LLM evaluation and training. It organizes rubric construction, optimization, reliability, and benchmarks, tracing their roles from evaluation through dense process-level feedback to self-improvement. \
  <a href="https://arxiv.org/abs/2606.08625"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/AI9Stars/LLM-Rubrics-Survey"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## Memory

- **Self-Improvement Memory Enables Continual Recursive Self-Improvement** (2026.11) \
  **Description**: Self-Improvement Memory records the rationale, expected and observed outcomes, and evaluation context of harness edits so an optimizer can reuse or revise them when benchmarks or policy models change. Across four domains, it improves continued harness optimization over carrying forward the harness alone or only root-cause notes. \
  <a href="https://arxiv.org/abs/2611.18856"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://lucasxinyu.github.io/sim/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

- **Don't Just Trust Your Memory: Evidence-Linked Memory Reduces Memory-Induced Degradation in LLM Agents** (2026.11) \
  **Description**: WikiTrace links each agent memory insight to a summary and the raw trajectory of its source task, letting agents inspect evidence when a lesson is unclear, conflicting, or derived from failure. Across five agentic benchmarks, it improves on existing memory methods while reducing memory-induced degradation. \
  <a href="https://arxiv.org/abs/2611.14320"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/yukyeongleee/wikitrace"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Beyond Memory: Harnessing Long-Horizon Agents with Explicit Belief States** (2026.10) \
  **Description**: PoS maintains an explicit belief about the current world and unresolved task requirements as an agent's decision context. It validates belief updates, detects stalled progress, and applies targeted recovery to improve long-horizon task execution and diagnosis. \
  <a href="https://arxiv.org/abs/2610.01415"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://luoyu100.github.io/projects/progression-of-states/project/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/luoyu100/PoS"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Memory Tax: Dissecting the Net Value of Agent Memory** (2026.10) \
  **Description**: Comparing dedicated agent-memory systems with retrieval from raw history, this study finds that many underperform naive RAG and separates memory's gains from its losses as memory benefit and memory tax. It traces the tax to memory processing that removes, obscures, or makes evidence harder to access, motivating evaluations of memory's net value. \
  <a href="https://arxiv.org/abs/2610.34073"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://hexuan21.github.io/MemoryTax/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/hexuan21/MemoryTax"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/hexuan21/MemoryTax-Res"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

- **MemTrapBench: Benchmarking Cognitive Traps in LLM Memory Use** (2026.08) \
  **Description**: MemTrapBench evaluates memory-induced cognitive traps in which faithful, relevant retrieved memories distort LLM reasoning or beliefs, covering Reasoning Fixation and Belief Distortion. Across memory frameworks, it finds performance below a no-memory baseline and introduces AdaptiveMem, an inference-time prompting method that mitigates these failures while preserving standard memory-benchmark performance. \
  <a href="https://arxiv.org/abs/2608.20202"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/zjunlp/MemTrapBench"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Agent Memory Distillation: Empowering Small LLM Agents with Hierarchical Teacher Memory** (2026.08) \
  **Description**: Agent Memory Distillation is a training-free framework that transfers successful teacher-agent experience to 4B-8B student agents through complementary Workflow, Subtask, and Function memories, using proactive injection for planning and reactive retrieval for tool errors. Across four student models, it improves average accuracy over zero-shot by 27.2, 11.2, and 3.4 percentage points on AppWorld, BFCL V3, and ToolSandbox, respectively. \
  <a href="https://arxiv.org/abs/2608.07169"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://agent-memory-distillation.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/taeilkim2465/agentic_memory_distillation"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **ABot-AgentOS: A General Robotic Agent OS with Lifelong Multi-modal Memory** (2026.07) \
  **Description**: This paper presents ABot-AgentOS, a deliberative runtime layer above robot controllers that coordinates planning, isolated skill execution, verification, edge-cloud collaboration, and persistent multimodal graph memory. It also introduces EmbodiedWorldBench and a leakage-resistant self-evolution loop that turns diagnosed memory failures into gated runtime improvements for long-horizon embodied tasks. \
  <a href="https://arxiv.org/abs/2607.10350"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/amap-cvlab/ABot-AgentOS"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **Trajectory-Informed Memory Generation for Self-Improving Agent Systems** (2026.03) \
  **Description**: This paper presents a framework that extracts actionable learnings from LLM agent execution trajectories and retrieves them as contextual memory for future tasks. It combines trajectory intelligence extraction, decision attribution, contextual learning generation, and adaptive memory retrieval to improve AppWorld task completion, especially on complex scenarios. \
  <a href="https://arxiv.org/abs/2603.10600"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Beyond a Million Tokens: Benchmarking and Enhancing Long-Term Memory in LLMs** (2025.10) \
  **Description**: This paper introduces BEAM, a benchmark of long, coherent conversations and probing questions for evaluating long-term memory in LLMs, and proposes LIGHT, a memory framework with episodic memory, working memory, and a scratchpad. Together, they expose long-context memory limitations and improve performance on long-horizon conversational reasoning tasks. \
  <a href="https://arxiv.org/abs/2510.27246"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **MLP Memory: A Retriever-Pretrained Memory for Large Language Models** (2025.08) \
  **Description**: This paper introduces MLP Memory, a lightweight parametric module that learns to internalize retrieval patterns by pretraining an MLP to imitate a kNN retriever's behavior, bridging the gap between RAG and fine-tuning approaches. \
  <a href="https://arxiv.org/abs/2508.01832"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **MemAgent: Reshaping Long-Context LLM with Multi-Conv RL-based Memory Agent** (2025.07) \
  **Description**: This paper introduces MemAgent, a multi-conversation RL-based memory agent that addresses the challenge of handling infinitely long documents with linear complexity without performance degradation during extrapolation. \
  <a href="https://arxiv.org/abs/2507.02259"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://memagent-sialab.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

# Vision

## Vision Encoders

- **CausalViT: A Native Causal Vision Encoder at Million-Token Scale** (2026.12) \
  **Description**: CausalViT combines bidirectional attention within each frame with causal attention across frames. A fixed-size recurrent state summarizes the distant past while a bounded window retains recent details, allowing the encoder to process millions of visual tokens with constant memory for history. \
  <a href="https://arxiv.org/abs/2612.11463"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://causalvit.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>

## Generative Visual Perception

- **Open Vision Banana: A Fully Open Recipe for Generative Visual Perception** (2026.11) \
  **Description**: Open Vision Banana adapts open image generators into a shared model for segmentation, depth, and surface-normal prediction using public training data and RGB outputs. It also introduces legend ensembling, which votes across color assignments to improve segmentation without retraining. \
  <a href="https://arxiv.org/abs/2611.15844"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://openvisionbanana.github.io/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/OpenVisionBanana/OpenVisionBanana"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/FunAILab/Open-Vision-Banana"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Object Detection

- **DINO: DETR with Improved DeNoising Anchor Boxes for End-to-End Object Detection** (2022.03) \
  **Description**: DINO improves DETR-like object detectors by introducing contrastive denoising training, mixed query selection for anchor initialization, and a look-forward-twice box prediction scheme, achieving state-of-the-art results on COCO with significantly reduced model and data requirements. \
  <a href="https://arxiv.org/abs/2203.03605"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/IDEA-Research/DINO"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## OCR

- **All-in-One Multilingual Scene Text Recognition with Script-aware Mixture-of-Experts** (2026.09) \
  **Description**: This paper introduces ScriptMoE, a multilingual scene text recognizer that shares a visual encoder and routes each image to two script-aligned decoder experts alongside a shared expert. It also builds TextMuSS-10M, a synthetic dataset covering 10 scripts and 229 languages, to address scarce training data and improve multilingual recognition without the cost of large vision-language models. \
  <a href="https://arxiv.org/abs/2609.24058"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/YesianRohn/ScriptMoE"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/Yesianrohn/TextMuSS-10M"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

## Semantic Correspondence

- **SOCO: Benchmarking Semantic Object Correspondence in Vision Foundation Models** (2026.05) \
  **Description**: SOCO introduces a taxonomy-driven benchmark with consistent, functionally meaningful keypoint annotations across 100 categories and more than one million correspondence pairs. Its evaluation reveals gaps in cross-category transfer and object-part geometry understanding while showing that correspondence performance strongly predicts dense downstream task performance. \
  <a href="https://arxiv.org/abs/2605.31597"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://genintel.github.io/SOCO/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/GenIntel/OmniProbe"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="https://huggingface.co/datasets/GenIntelLab/SOCO"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>

# Auto-Prompt

## Prompt Optimization

- **Revisiting LLMs as Context Engineers** (2026.11) \
  **Description**: This study benchmarks LLM-based context engineering across models and reasoning tasks, finding that no method consistently wins and scaling does not reliably improve performance. Gains are negatively correlated with the diversity of reasoning failures, highlighting the difficulty of extracting useful generalizable experiences. \
  <a href="https://arxiv.org/abs/2611.30494"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://costa-nus.github.io/LCEBench/"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="https://github.com/costa-nus/LCEBench"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning** (2025.07) \
  **Description**: GEPA introduces a prompt optimizer that uses natural language reflection to learn high-level rules from trial and error, outperforming GRPO by 6% on average with up to 35x fewer rollouts. It also beats MIPROv2 by over 10% and shows promising results as an inference-time search strategy for code optimization. \
  <a href="https://arxiv.org/abs/2507.19457"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="https://github.com/gepa-ai/gepa"><img src="assets/icons/github.svg" alt="Code" width="20"></a>

## Judge Prompting

- **Becoming Experienced Judges: Selective Test-Time Learning for Evaluators** (2025.12) \
  **Description**: This paper introduces Learning While Evaluating (LWE), enabling LLM-as-a-judge systems to improve sequentially at inference time by updating an evolving meta-prompt with self-generated feedback. It further proposes Selective LWE, which updates only on self-inconsistent cases to improve evaluation quality with better cost efficiency. \
  <a href="https://arxiv.org/abs/2512.06751"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

- **Auto-Prompt Ensemble for LLM Judge** (2025.10) \
  **Description**: APE improves LLM-as-a-judge reliability by automatically discovering auxiliary evaluation dimensions from failure cases and ensembling them with confidence-aware selection. It boosts agreement with human-aligned benchmarks by using test-time computation more effectively. \
  <a href="https://arxiv.org/abs/2510.06538"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>

# Notes

## Paper Readings

- **DeepSeek-V4 Hybrid Attention: From Compressed Memory to Million-Token Context** (Created: 2026-09-18; Updated: 2026-12-25) \
  **Description**: A derivation-first reading of DeepSeek-V4's CSA, Lightning Indexer, HCA, and mHC residual paths, grounded in the technical report and a pinned official inference implementation. \
  [[Note](notes/en/llms/deepseek-v4-hybrid-attention/index.qmd)]
  [[中文](notes/zh/llms/deepseek-v4-hybrid-attention/index.qmd)]

- **The DINO Series: Architecture, Training, and Task Adaptation** (Created: 2026-09-12; Updated: 2026-12-25) \
  **Description**: A practical account of DINO, DINOv2, and DINOv3: self-distillation, local features, training steps, and losses, with a DINOv2 + SimCLR retrieval case study. \
  [[Note](notes/en/vision/dino-series/index.qmd)]
  [[中文](notes/zh/vision/dino-series/index.qmd)]

- **Self-Evolving Coding Agents: Taxonomy, Feedback Loops, and Trustworthy Evolution** (Created: 2026-08-17; Updated: 2026-12-25) \
  **Description**: A structured reading of how coding agents evolve their frameworks, memory, skills and tools, models, and collaboration structures, organized by evolution object, timing, and software evidence, with an extension on validation, versioning, and rollback for trustworthy evolution. \
  [[Note](notes/en/agents/self-evolving-coding-agents/index.qmd)]
  [[中文](notes/zh/agents/self-evolving-coding-agents/index.qmd)]

- **SkillRL: How a Failure Becomes a Reusable Skill** (Created: 2026-08-10; Updated: 2026-12-25) \
  **Description**: A reading of SkillRL through ALFWorld's Skipping State Changes failure, tracing candidate-skill extraction, SkillBank organization, skill-aware policy training, and the boundary between paper evidence, repository behavior, and production admission controls. \
  [[Note](notes/en/reinforcement-learning/skillrl-failure-to-reusable-skill/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/skillrl-failure-to-reusable-skill/index.qmd)]

- **Kimi Linear and KDA: From Channel-Wise Forgetting to Hardware-Efficient Linear Attention** (Created: 2026-08-03; Updated: 2026-12-25) \
  **Description**: A technical reading of Kimi Linear through its recurrence, WY/UT parallel algorithm, 3:1 KDA/MLA hybrid, experiments, and public implementations. \
  [[Note](notes/en/attention/kimi-linear-kda/index.qmd)]
  [[中文](notes/zh/attention/kimi-linear-kda/index.qmd)]

- **Kimi K3: Architecture, Training, and Million-Token Agentic RL** (Created: 2026-08-01; Updated: 2026-12-25) \
  **Description**: A plain-language explanation of Kimi K3's KDA, Block AttnRes, LatentMoE, 1M context, and nine-policy RL, with clear boundaries between paper claims and external tests. \
  [[Note](notes/en/llms/kimi-k3-open-frontier-intelligence/index.qmd)]
  [[中文](notes/zh/llms/kimi-k3-open-frontier-intelligence/index.qmd)]

- **Data Agents: Levels, State of the Art, and Open Problems** (Created: 2026-07-29; Updated: 2026-12-25) \
  **Description**: A lifecycle-based reading of the L0–L5 autonomy framework, tracing data agents from responsive assistants and procedural executors to supervised orchestrators while examining gaps in responsibility, governance, and evaluation. \
  [[Note](notes/en/agents/data-agents-levels/index.qmd)]
  [[中文](notes/zh/agents/data-agents-levels/index.qmd)]

- **From Qwen to Qwen3.6: The Architecture and Training Evolution of Seven Generations** (Created: 2026-07-28; Updated: 2026-12-25) \
  **Description**: A seven-generation account of how Qwen evolved across attention, MoE, data, post-training, native multimodality, and agent environments—and why Qwen3-Next is an architectural bridge rather than a separate generation. \
  [[Note](notes/en/llms/from-qwen-to-qwen3-6/index.qmd)]
  [[中文](notes/zh/llms/from-qwen-to-qwen3-6/index.qmd)]

- **SAPO: Replacing Hard Ratio Clipping with a Continuous Soft Gate** (Created: 2026-06-30; Updated: 2026-12-25) \
  **Description**: An analysis of SAPO through its surrogate objective, gradient weights, asymmetric temperatures, and Qwen3-VL experiments, with attention to its token-level behavior and sequence-level approximation. \
  [[Note](notes/en/reinforcement-learning/SAPO/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/SAPO/index.qmd)]

- **Entropy Collapse: Policy Entropy Consumption in LLM Reinforcement Learning** (Created: 2026-06-18; Updated: 2026-12-25) \
  **Description**: A note on entropy collapse in LLM reinforcement learning, covering policy entropy, the difference between SFT and RL, DAPO's Clip-Higher strategy, and covariance regularization. \
  [[Note](notes/en/reinforcement-learning/Entropy_Collapse/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/Entropy_Collapse/index.qmd)]

- **From Qwen-VL to Qwen3-VL: Four Generations of Architecture and Training** (Created: 2026-06-15; Updated: 2026-12-25) \
  **Description**: A technical review of how four Qwen-VL generations evolved across vision-language alignment, dynamic resolution, spatiotemporal position encoding, video modeling, and deep visual fusion. \
  [[Note](notes/en/mllms/From-Qwen-VL-to-Qwen3-VL/index.qmd)]
  [[中文](notes/zh/mllms/From-Qwen-VL-to-Qwen3-VL/index.qmd)]

- **CapRL: Stimulating Vision-Language Captioning Capabilities with Reinforcement Learning** (Created: 2026-06-15; Updated: 2026-12-25) \
  **Description**: CapRL evaluates captions through the MCQ accuracy of a vision-free LLM, turning subjective caption-quality scoring into a verifiable reward for training image-captioning models. \
  [[Note](notes/en/reinforcement-learning/CapRL/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/CapRL/index.qmd)]

## Technical Reflections

- **How Qwen3.8-Max developed oh-my-cli over 16 days** (Created: 2026-12-25; Updated: 2026-12-25) \
  **Description**: Examine 119 PR merge times, an interrupted task, two scheduling policies and the evolution of /goal to assess the evidence for agent self-improvement. \
  [[Note](notes/en/agents/qwen3dot8-rsi-oh-my-cli/index.qmd)]
  [[中文](notes/zh/agents/qwen3dot8-rsi-oh-my-cli/index.qmd)]

- **How Reasoning Effort Is Trained: Conditioning, Budget Rewards, and Inference Control** (Created: 2026-09-24; Updated: 2026-12-25) \
  **Description**: Use public evidence from gpt-oss, BudgetThinker, s1, and Qwen3 to explain how conditional training, reward design, and runtime controls produce reasoning effort settings. \
  [[Note](notes/en/reinforcement-learning/reasoning-effort-training/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/reasoning-effort-training/index.qmd)]

- **Jev in One Reading: From a System One Decision Model to Interactive Agents** (Created: 2026-09-22; Updated: 2026-12-25) \
  **Description**: A source-bounded explanation of why Jev gives up text generation, how its probabilistic interface works, and where it fits in agents, video editing, and interactive narratives. \
  [[Note](notes/en/agents/jev-system-one-decision-model/index.qmd)]
  [[中文](notes/zh/agents/jev-system-one-decision-model/index.qmd)]

- **KDA and Gated DeltaNet: How Linear Attention Reads and Writes Finite State** (Created: 2026-09-20; Updated: 2026-12-25) \
  **Description**: A concise comparison of Kimi KDA and Qwen Gated DeltaNet through the delta rule, decay granularity, hybrid stacks, and public code. \
  [[Note](notes/en/attention/kda-vs-gated-deltanet/index.qmd)]
  [[中文](notes/zh/attention/kda-vs-gated-deltanet/index.qmd)]

- **A Comprehensive Guide to RSI (Self-Evolution, Self-Evolving Agents)** (Created: 2026-09-14; Updated: 2026-12-25) \
  **Description**: A taxonomy of Recursive Self-Improvement (RSI) across improvement targets, evolution structures, update roles, timing, and feedback. \
  [[Note](notes/en/agents/rsi-guide/index.qmd)]
  [[中文](notes/zh/agents/rsi-guide/index.qmd)]

- **Query Understanding and Rewriting: Training, Retrieval, and Agent Architecture Boundaries** (Created: 2026-09-07; Updated: 2026-12-25) \
  **Description**: Intent recognition, clarification, behavior-driven rewriting, distillation, and retrieval evaluation, with evidence-dependent multi-hop training data and a discussion of Agent state management versus AIGC recaptioning. \
  [[Note](notes/en/agents/query-understanding-and-rewriting/index.qmd)]
  [[中文](notes/zh/agents/query-understanding-and-rewriting/index.qmd)]

- **From Policy Lag to Advantage Collapse: Effective Update Signals in LLM Reinforcement Learning** (Created: 2026-09-01; Updated: 2026-12-25) \
  **Description**: An analysis of ineffective LLM RL updates through rollout policies, PPO clipping, homogeneous GRPO rewards, and interventions across data, sampling, supervision, and optimization. \
  [[Note](notes/en/reinforcement-learning/policy-lag-and-advantage-collapse/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/policy-lag-and-advantage-collapse/index.qmd)]

- **Building a Cold-Start Evaluation Dataset for AI Agents Without Production Data** (Created: 2026-08-28; Updated: 2026-12-25) \
  **Description**: A practical method for building auditable pre-launch agent eval datasets from capability maps, human-authored gold seeds, controlled mutations, state oracles, resettable environments, and release gates. \
  [[Note](notes/en/agents/cold-start-agent-evaluation-dataset/index.qmd)]
  [[中文](notes/zh/agents/cold-start-agent-evaluation-dataset/index.qmd)]

- **KL Divergence: From Mathematical Derivations to LLM Reinforcement Learning** (Created: 2026-08-27; Updated: 2026-12-25) \
  **Description**: Understand the mathematical structure of KL divergence and what it controls in PPO, DPO, GRPO, and On-Policy Distillation. \
  [[Note](notes/en/reinforcement-learning/kl-divergence-llm-rl/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/kl-divergence-llm-rl/index.qmd)]

- **Agentic RL Trajectory Data Contracts: From Harness State to Trainable Samples** (Created: 2026-08-26; Updated: 2026-12-25) \
  **Description**: A practical account of how Agentic RL preserves auditable token-level training data from model calls, context reconstruction, rollout grouping, and credit assignment. \
  [[Note](notes/en/reinforcement-learning/agentic-rl-trajectory-data-contract/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/agentic-rl-trajectory-data-contract/index.qmd)]

- **Local Credit Assignment and the Boundary of Global Correctness in OPD: Starting from a Distilled-RL Intuition** (Created: 2026-08-25; Updated: 2026-12-25) \
  **Description**: Starting from a teacher-defined dense reward intuition, this note derives OPD's reverse-KL signal, examines local agreement after a corrupted prefix, and separates the roles of KAT, BRTS, TrOPD, local support matching, and verifiers. \
  [[Note](notes/en/opd/opd-local-credit-global-correctness/index.qmd)]
  [[中文](notes/zh/opd/opd-local-credit-global-correctness/index.qmd)]

- **Recursive Self-Improvement: From Artifacts and Harnesses to Model–Scaffold Co-evolution** (Created: 2026-08-21; Updated: 2026-12-25) \
  **Description**: A two-axis review of 2026 recursive self-improvement work, with an auditable standard for admitting self-generated updates. \
  [[Note](notes/en/agents/recursive-self-improvement/index.qmd)]
  [[中文](notes/zh/agents/recursive-self-improvement/index.qmd)]

- **What RL Actually Changes: Reasoning Patterns, Distillation, and Controllable Post-Training** (Created: 2026-08-21; Updated: 2026-12-25) \
  **Description**: A technical reflection on SFT, RLVR, distillation, and second-stage RL through the existence, selection, transfer, and control of reasoning patterns. \
  [[Note](notes/en/reinforcement-learning/rl-matters/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/rl-matters/index.qmd)]

- **How to Evaluate AI Agents Scientifically: Metrics, Environments, Judges, and the Regression Loop** (Created: 2026-08-19; Updated: 2026-12-25) \
  **Description**: A practical guide to AI agent evaluation covering outcome and process metrics, environment and task design, LLM-as-a-Judge, failure attribution, and dual regression. \
  [[Note](notes/en/agents/scientific-agent-evaluation/index.qmd)]
  [[中文](notes/zh/agents/scientific-agent-evaluation/index.qmd)]

- **From Clio to an Executable Skill: Engineering LLM-Assisted Embedding Clustering** (Created: 2026-08-12; Updated: 2026-12-25) \
  **Description**: An engineering reconstruction of Clio's semantic clustering subsystem, evaluated on 20 Newsgroups to expose the gains, costs, reproducibility limits, and missing privacy controls of LLM-assisted hierarchy building. \
  [[Note](notes/en/agents/clio-llm-embedding-clustering/index.qmd)]
  [[中文](notes/zh/agents/clio-llm-embedding-clustering/index.qmd)]

- **The Benchmark Behind the Benchmark: Judge Noise and Trustworthy Agent Comparisons** (Created: 2026-08-10; Updated: 2026-12-25) \
  **Description**: An analysis of agent noise, judge variance, evidence contracts, continuous scoring, ensembles, and model comparison through a 106-task multi-judge experiment, with a clear distinction between consistency and correctness. \
  [[Note](notes/en/agents/benchmark-behind-the-benchmark/index.qmd)]
  [[中文](notes/zh/agents/benchmark-behind-the-benchmark/index.qmd)]

- **Treating Agents as Algorithms: Engineering Skills, CLIs, and Workflows** (Created: 2026-08-05; Updated: 2026-12-25) \
  **Description**: An engineering reflection on constraining execution variability and making multi-step agent tasks recoverable through responsibility boundaries, progressive disclosure, Gate validation, persistent state, and Workflow orchestration. \
  [[Note](notes/en/agents/skill-design-sharing/index.qmd)]
  [[中文](notes/zh/agents/skill-design-sharing/index.qmd)]

- **Long Trajectories, Learned Values, and Adaptive Verification: The Changing Constraints of Agentic RL** (Created: 2026-07-06; Updated: 2026-12-25) \
  **Description**: A synthesis of GLM-5.2, Qwen, GenAC, OPID, and two related studies on how long-horizon agents reshape trajectory sampling, credit assignment, reward verification, and dense supervision. \
  [[Note](notes/en/llms/agentic-rl-long-horizon-verification/index.qmd)]
  [[中文](notes/zh/llms/agentic-rl-long-horizon-verification/index.qmd)]

- **Keeping an SFT Gradient in DPO: From Relative Preference to a Chosen-Likelihood Anchor** (Created: 2026-07-02; Updated: 2026-12-25) \
  **Description**: A code-centered analysis of how chosen-response SFT changes DPO gradients, data and memory constraints, and the experiments needed to retain or reject the hypothesis. \
  [[Note](notes/en/training/dpo-with-sft-loss/index.qmd)]
  [[中文](notes/zh/training/dpo-with-sft-loss/index.qmd)]

- **Agent Experience Learning: From Textual Reflection and Programmatic Skills to Policy Internalization** (Created: 2026-06-30; Updated: 2026-12-25) \
  **Description**: A technical synthesis of how LLM agents turn task trajectories into retrievable experience, executable skills, and parametric behavior, with an emphasis on library maintenance, evaluation, and engineering boundaries. \
  [[Note](notes/en/agents/agent-experience-learning/index.qmd)]
  [[中文](notes/zh/agents/agent-experience-learning/index.qmd)]

- **Dissecting GRPO Loss in Code: Components, Negative Values, and Objective Ascent** (Created: 2026-06-30; Updated: 2026-12-25) \
  **Description**: A line-by-line analysis of importance ratios, clipping, KL penalties, and aggregation in a minimal GRPO implementation, explaining negative loss values, objective ascent, and near-zero experiments. \
  [[Note](notes/en/llms/grpo-loss-analysis/index.qmd)]
  [[中文](notes/zh/llms/grpo-loss-analysis/index.qmd)]

- **From 1D-RoPE to Qwen's MRoPE: Frequency Allocation in Rotary Position Embeddings** (Created: 2026-06-29; Updated: 2026-12-25) \
  **Description**: Starting from a six-dimensional vector, this note derives the relative-position property of 1D-RoPE and compares blockwise MRoPE in Qwen2.5-VL with Interleaved-MRoPE in Qwen3-VL. \
  [[Note](notes/en/mllms/From-1D-ROPE-to-MROPE/index.qmd)]
  [[中文](notes/zh/mllms/From-1D-ROPE-to-MROPE/index.qmd)]

- **PPO, DPO, and GRPO: Objectives and Training Loops for LLM Alignment** (Created: 2026-06-16; Updated: 2026-12-25) \
  **Description**: A comparison of PPO, DPO, and GRPO through their objectives, advantage estimators, training loops, engineering tradeoffs, and practical boundaries. \
  [[Note](notes/en/reinforcement-learning/PPO-DPO-GRPO/index.qmd)]
  [[中文](notes/zh/reinforcement-learning/PPO-DPO-GRPO/index.qmd)]

- **OPD: Capability Integration Interface in Post-training** (Created: 2026-05-28; Updated: 2026-12-25) \
  **Description**: A technical reflection on how OPD becomes a capability integration interface in post-training through Qwen3, GLM-5, MiMo-V2, and DeepSeek-V4. \
  [[Note](notes/en/opd/post-training-opd/index.qmd)]
  [[中文](notes/zh/opd/post-training-opd/index.qmd)]

# Blogs

- **Qwen3.8-Max: A New Bar for Coding and Cowork** (2026-08-03) \
  **Description**: The Qwen team shows how Qwen3.8-Max built and refined the oh-my-cli coding agent autonomously for over ten days and how it extracts insights from text and charts across hundreds of pages of financial reports. \
  [[Blog](https://qwen.ai/blog?id=qwen3.8)]
  [[GitHub](https://github.com/qwen-code-dev-bot/oh-my-cli)]

- **When AI builds itself** (2026-06-04) \
  **Description**: Anthropic Institute uses public benchmarks and internal Anthropic data to argue that AI is already accelerating AI development, then discusses recursive self-improvement, future scenarios, and the need for stronger oversight and coordination. \
  [[Blog](https://www.anthropic.com/institute/recursive-self-improvement)]
