# Paper placement

The paired README headings and `CATEGORY_SLUGS` in [the generator](../../scripts/check_readme_qmd_sync.py) define the live taxonomy. Check the relevant headings for both languages. Choose by central novelty even when keywords or benchmarks suggest another section. Use the paper's main problem and contribution, then training objective, modality, system role and component. Explain the deciding distinction briefly when placement is ambiguous.

| Section | What belongs here |
| --- | --- |
| Reinforcement Learning / 强化学习 | Policy improvement, online preference optimization, reward modeling for RL, exploration and credit assignment. Includes RLHF, RLAIF, PPO, GRPO, RL-framed DPO, Reasoning RL, Agentic RL, VLA RL and applicable OPD work. Reward-driven training takes priority over modality. |
| SFT / 监督微调 | SFT-specific methods, data recipes, token weighting and generalization studies under SFT Methods. |
| Training / 训练 | Reusable data preparation, curriculum, distillation, weighting, optimization or efficiency methods across models. A broadly useful recipe takes priority over its test domain. |
| Auto-Prompt / 自动提示 | Prompt creation, optimization, search, ensembles and judge prompt evolution. |
| Agents Application / 智能体应用 | Agent design, planning, tools, evaluation, memory, computer or web use and multi-agent or embodied workflows. A benchmark alone does not make a foundation model an agent contribution. |
| Embeddings / 嵌入模型 | Retrieval encoders, dense or contrastive representations, similarity, multimodal matching and reranking representations. Hidden-state analysis alone stays with the model. |
| Attention / 注意力机制 | Attention variants, routing, layer interactions, KV cache, compression or long-context efficiency when the primitive itself is new. |
| Structured Data / 结构化数据 | Structured or tabular foundation models and joint modeling of tables, sequences or graphs as the central contribution. |
| Vision / 视觉 | Visual encoders (Vision Encoders / 视觉编码器), detection, OCR, correspondence and generative visual perception when the visual method itself is central. |
| Multimodal LLMs / 多模态大模型 | Vision-language, video, audio, grounding, alignment and multimodal understanding, reasoning or generation. Includes VLA when perception or architecture is the novelty. |
| LLMs / 大语言模型 | Text-first foundation reports, MoE, pretraining, inference, interpretation, evaluation, reasoning, coding and long-context language modeling without a more specific contribution. |

## Heading changes

Prefer the most specific matching `##` under the appropriate `#`. In a subdivided category, add a reusable sibling when needed. Use direct entries for intentionally flat categories. Avoid near duplicates. Reuse names such as Foundation Models, Vision-Language, Agentic RL and VLA RL where they fit. For a new distinction use a concise noun phrase matching sibling plurality and group related headings together.

Create a new top-level section only when none fits, the closest placement would mislead readers and the distinction will recur. Limit this to one per paper unless explicitly requested. Place it near a related heading or at the end of the paper catalog. Keep Notes and Blogs separate.

Change both language headings and `# Contents` / `# 目录` together. Match the section's existing depth for second-level links, remove stale links and verify anchors. Ensure equivalent headings map to the same nonempty stable slug, extending the generator's bilingual mappings and category descriptions if needed. For new top-level pages check both `papers/en/<slug>.qmd` and `papers/zh/<slug>.qmd` against the render globs and navigation in [Quarto configuration](../../_quarto.yml). Subheadings alone do not need new pages.
