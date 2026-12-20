<!-- Written by Claude (research subagent). User prompt: "spawn a research agent that search on recent papers and blogs and download it there" -->

# References: Robust Arabic Reward Models / Cross-lingual Inconsistency

Collected 2026-12-20. All arXiv IDs and titles were checked against the arXiv API; the Hugging Face IDs were checked against the HF API.
Summaries come from the abstracts, plus a few figures pulled from the PDFs (marked "PDF").

## 1. Multilingual / cross-lingual reward modeling and RM benchmarks

| File | Title | Year | Venue / ID | URL | Summary and relevance |
|---|---|---|---|---|---|
| 2024_m-rewardbench.pdf | M-RewardBench: Evaluating Reward Models in Multilingual Settings | 2024 | ACL 2025, arXiv 2410.15522 | https://arxiv.org/abs/2410.15522 | A 2.87k-instance RM benchmark covering 23 languages (chat, safety, reasoning, translation). RMs score lower outside English. PDF: averaged over all RMs, **Arabic is the lowest-scoring language (62.8%)**, against Portuguese at the top (68.7%). This is the main baseline benchmark for the project. |
| 2024_reuse-your-rewards-xling-rm-transfer.pdf | Reuse Your Rewards: Reward Model Transfer for Zero-Shot Cross-Lingual Alignment | 2024 | EMNLP 2024, arXiv 2404.12318 | https://arxiv.org/abs/2404.12318 | An RM trained in a source language can align a target-language model (RL and best-of-n). A different-language RM sometimes beats a same-language one. Motivates English-RM-for-Arabic baselines. |
| 2024_xling-transfer-of-reward-models.pdf | Cross-lingual Transfer of Reward Models in Multilingual Alignment | 2024 | arXiv 2410.18027 | https://arxiv.org/abs/2410.18027 | English RMs transfer well, beating target-language RMs by 3–4% on Multilingual RewardBench. The authors analyse the transfer through representation shifts. Shows that you can train in English and evaluate Arabic transfer. |
| 2024_mm-eval.pdf | MM-Eval: A Multilingual Meta-Evaluation Benchmark for LLM-as-a-Judge and Reward Models | 2024 | arXiv 2410.17578 (ICLR 2026) | https://arxiv.org/abs/2410.17578 | Built natively, not translated: 18 languages plus a 122-language consistency subset. Judges and RMs are unfair to low-resource languages and drift toward middle scores. Includes Arabic. |
| 2025_mr3-multilingual-reward-reasoning.pdf | mR3: Multilingual Rubric-Agnostic Reward Reasoning Models | 2025 | arXiv 2510.01146 (ICLR 2026) | https://arxiv.org/abs/2510.01146 | Reasoning RMs trained on 72 languages. The paper compares prompting and reasoning in English versus the target language. State of the art on multilingual RM benchmarks. Open models are a strong judge baseline. |
| 2025_carb-cultural-awareness-rm.pdf | Evaluating and Improving Cultural Awareness of Reward Models for LLM Alignment | 2025 | arXiv 2509.21798 | https://arxiv.org/abs/2509.21798 | CARB benchmark covering 10 cultures, including Arabian, Iraqi and Jordanian. RMs rely on surface features. The paper measures **cross-lingual rewarding consistency** (the same item with English and native prompts) and finds pervasive language bias. This is the closest prior work to the project. |
| 2025_skywork-reward-v2.pdf | Skywork-Reward-V2: Scaling Preference Data Curation via Human-AI Synergy | 2025 | arXiv 2507.01352 | https://arxiv.org/abs/2507.01352 | Open SOTA RM family (0.6B–8B) trained on curated SynPref-40M. These are the small RMs usable on a 6 GB GPU. Training data is mostly English. |
| 2025_rewardbench-2.pdf | RewardBench 2: Advancing Reward Model Evaluation | 2025 | arXiv 2506.01937 | https://arxiv.org/abs/2506.01937 | Harder best-of-4 RM benchmark in English; RMs score about 20 points lower than on RewardBench v1. A candidate source for translating into Arabic. |

## 2. Cross-lingual consistency / inconsistency of judges and evaluators

| File | Title | Year | Venue / ID | URL | Summary and relevance |
|---|---|---|---|---|---|
| 2025_multilingual-llm-judge-reliability.pdf | How Reliable is Multilingual LLM-as-a-Judge? | 2025 | Findings EMNLP 2025, arXiv 2505.12201 | https://arxiv.org/abs/2505.12201 | Five judges, 25 languages, parallel inputs. Average Fleiss' kappa across languages is about 0.3. PDF: the authors name Arabic explicitly as a language where judges are unreliable. They propose an ensemble fix. Supplies the consistency metric (kappa across languages). |
| 2026_lower-resource-higher-scores-language-bias.pdf | Lower-Resource, Higher Scores: Language Bias in LLM Evaluators | 2026 | arXiv 2607.14480 | https://arxiv.org/abs/2607.14480 | Feeds semantically identical pairs in 23 languages to 8 RMs and judges. Pointwise scores shift by language even when pairwise accuracy is above 90%. PDF: Arabic sits in the **top quartile (scored more generously)**. Key argument: accuracy hides inconsistency, so measure score consistency. |
| 2026_semj-self-evolving-multilingual-judges.pdf | When Languages Disagree: Self-Evolving Multilingual LLM Judges | 2026 | arXiv 2606.08092 | https://arxiv.org/abs/2606.08092 | Treats cross-lingual disagreement as a signal. Judging across language variants raises the oracle upper bound. Iterative self-reflection on the inconsistent cases. |
| 2026_translationese-bias-dibjudge.pdf | Mitigating Translationese Bias in Multilingual LLM-as-a-Judge via Disentangled Information Bottleneck | 2026 | ICML 2026, arXiv 2603.10351 | https://arxiv.org/abs/2603.10351 | Judges prefer machine-translated text over human-written text, most strongly in low-resource languages. Proposes a fine-tuning fix (DIBJudge). Important because most Arabic preference data is translated. |
| 2026_multilingual-verifier-bias-rlvr.pdf | Multilingual Verifier Bias in RLVR: Benchmark, Rollout Diagnosis, and the Cross-Lingual Selection Bottleneck | 2026 | arXiv 2608.20362 | https://arxiv.org/abs/2608.20362 | Even exact-match verifiers give language-dependent false negatives (format and script). Defines the spread metric VLB = max−min across languages. Relevant to Arabic numerals and script. |
| 2026_dco-crosslingual-consistency.pdf | Post-Training Language Models for Crosslingual Consistency | 2026 | arXiv 2603.04678 | https://arxiv.org/abs/2603.04678 | Information-theoretic definition of cross-lingual consistency. DCO is an off-policy, DPO-like consistency loss tested on 26 languages. Could be adapted as a consistency regulariser for RMs. |

## 3. Methods to improve multilingual alignment / consistency

| File | Title | Year | Venue / ID | URL | Summary and relevance |
|---|---|---|---|---|---|
| 2025_implicit-xling-rewarding.pdf | Implicit Cross-Lingual Rewarding for Efficient Multilingual Preference Alignment | 2025 | Findings ACL 2025, arXiv 2503.04647 | https://arxiv.org/abs/2503.04647 | Uses the implicit reward of an English DPO model to score multilingual responses given English instructions, then runs multilingual DPO. A cheap way to make Arabic preference labels. |
| 2025_cm-align.pdf | CM-Align: Consistency-based Multilingual Alignment for Large Language Models | 2025 | arXiv 2509.08541 | https://arxiv.org/abs/2509.08541 | Builds multilingual DPO pairs from cross-lingual consistency with a filtered English anchor. Argues that translation-based and English-reference labels are noisy. |
| 2025_capo.pdf | CAPO: Confidence Aware Preference Optimization Learning for Multilingual Preferences | 2025 | arXiv 2511.07691 | https://arxiv.org/abs/2511.07691 | Scales the DPO loss by relative-reward confidence to cope with noisy, low-margin multilingual pairs. |
| 2024_language-imbalance-driven-rewarding.pdf | Language Imbalance Driven Rewarding for Multilingual Self-improving | 2024 | arXiv 2410.08964 | https://arxiv.org/abs/2410.08964 | Uses the quality gap between dominant and non-dominant languages as a reward for iterative DPO. |
| 2024_mapo.pdf | MAPO: Advancing Multilingual Reasoning through Multilingual Alignment-as-Preference Optimization | 2024 | arXiv 2401.06838 | https://arxiv.org/abs/2401.06838 | Uses answer consistency with the English pivot (via a translation model) as the preference signal for DPO/PPO. |
| 2025_care-cultural-preferences.pdf | CARE: Multilingual Human Preference Learning for Cultural Awareness | 2025 | arXiv 2504.05154 | https://arxiv.org/abs/2504.05154 | 3.5k culture-specific questions and 31.7k human-judged responses. A small set of native preferences beats a larger generic set. |
| 2026_arabpref-arabic-cultural-preferences.pdf | Aligning Cultural Behaviors in Arabic Language Models via Preferences | 2026 | arXiv 2610.25362 | https://arxiv.org/abs/2610.25362 | ArabPref: pan-Arab, country-conditioned preference data in English and MSA, with an MCQ benchmark validated by native speakers. Compares DPO and KTO. **Parallel EN/AR preferences**, which can be used directly for consistency tests. |

## 4. Reward model robustness (bias, hacking, ensembles)

| File | Title | Year | Venue / ID | URL | Summary and relevance |
|---|---|---|---|---|---|
| 2023_rm-ensembles-helping-or-herding.pdf | Helping or Herding? Reward Model Ensembles Mitigate but do not Eliminate Reward Hacking | 2023 | arXiv 2312.09244 | https://arxiv.org/abs/2312.09244 | RMs are underspecified. Ensembles reduce reward hacking but share error modes. Motivates cross-lingual ensembles or multi-view rewards. |
| 2024_posthoc-reward-calibration-length.pdf | Post-hoc Reward Calibration: A Case Study on Length Bias | 2024 | arXiv 2409.17407 | https://arxiv.org/abs/2409.17407 | Estimates and removes a bias term with no retraining. The same idea could be applied to a "language bias" term. |
| 2026_one-bias-after-another.pdf | One Bias After Another: Mechanistic Reward Shaping and Persistent Biases in Language Reward Models | 2026 | arXiv 2603.03291 | https://arxiv.org/abs/2603.03291 | Length, sycophancy, overconfidence, style and order biases persist in SOTA RMs. A linear latent-space intervention fixes the low-complexity ones. Could be tried on a "language direction". |

## 5. Arabic LLMs and Arabic alignment / post-training data

| File | Title | Year | Venue / ID | URL | Summary and relevance |
|---|---|---|---|---|---|
| 2023_acegpt.pdf | AceGPT, Localizing Large Language Models in Arabic | 2023 | NAACL 2024, arXiv 2309.12053 | https://arxiv.org/abs/2309.12053 | Arabic LLM trained with RLAIF and a culture-aware reward model. Introduces the ACVA benchmark. One of the few Arabic RM efforts. |
| 2024_allam.pdf | ALLaM: Large Language Models for Arabic and English | 2024 | arXiv 2407.15390 | https://arxiv.org/abs/2407.15390 | Arabic-English LLM. Human-preference alignment matters a lot, and parallel data helps cross-lingual knowledge alignment. |
| 2025_fanar.pdf | Fanar: An Arabic-Centric Multimodal Generative AI Platform | 2025 | arXiv 2501.13944 | https://arxiv.org/abs/2501.13944 | Arabic LLMs (7B, 9B). Describes about 250K bilingual preference pairs for DPO, partly translated from English sources. The data is not public. |
| 2025_command-r7b-arabic.pdf | Command R7B Arabic: A Small, Enterprise Focused, Multilingual, and Culturally Aware Arabic LLM | 2025 | arXiv 2503.14603 | https://arxiv.org/abs/2503.14603 | Arabic post-training that uses an RM plus a panel of LLM judges to build preference pairs. |
| 2026_jais-2.pdf | Jais 2: A Family of Arabic-Centric Open Large Language Models | 2026 | arXiv 2608.13580 | https://arxiv.org/abs/2608.13580 | Arabic-centric 8B and 70B models trained from scratch. Uses DPO on LLM-judged preference pairs and evaluates on AraGen and OALL2. |
| 2025_mind-the-gap-arabic-posttraining-data.pdf | Mind the Gap: A Review of Arabic Post-Training Datasets and Their Limitations | 2025 | arXiv 2507.14688 | https://arxiv.org/abs/2507.14688 | Review of Arabic SFT and preference datasets on the HF Hub. Flags weak documentation and licensing and gaps in alignment and robustness data. |
| 2025_arabic-llm-benchmarks-survey.pdf | Evaluating Arabic Large Language Models: A Survey of Benchmarks, Methods, and Gaps | 2025 | arXiv 2510.13430 | https://arxiv.org/abs/2510.13430 | Survey of 40+ Arabic benchmarks. Gaps: multi-turn evaluation, and cultural misalignment in translated benchmarks. |

### Blogs (not downloaded)

| Title | URL | Note |
|---|---|---|
| Rethinking LLM Evaluation with 3C3H: AraGen Benchmark and Leaderboard (HF blog, Dec 2024) | https://huggingface.co/blog/leaderboard-3c3h-aragen | Arabic generative benchmark scored by an LLM judge on 6 dimensions (correctness, completeness, conciseness, helpfulness, honesty, harmlessness). An example of an Arabic judge protocol. |
| Arabic Leaderboards: Introducing Arabic Instruction Following, Updating AraGen, and More (HF blog) | https://huggingface.co/blog/leaderboard-3c3h-aragen-ifeval | Releases AraGen-12-24 with model responses judged by Claude-3.5-Sonnet. These responses could be reused as an Arabic judge-agreement set. |
| The Open Arabic LLM Leaderboard 2 (HF blog) | https://huggingface.co/blog/leaderboard-arabic-v2 | The OALL2 likelihood-based Arabic benchmark suite. |

Other related papers found but not downloaded: SmolKalam (arXiv 2511.18411), which trains a Qwen2.5 Bradley-Terry Arabic RM to select translations, and Robust Reward Modeling via Causal Decomposition (arXiv 2604.13833).

## Datasets & benchmarks

| Name | HF ID / URL | Arabic? | Size | Measures |
|---|---|---|---|---|
| M-RewardBench | `CohereLabsCommunity/multilingual-reward-bench` (config `arb_Arab`) | Yes (+22 langs, translation subset) | 2.87k instances per language | Pairwise RM accuracy (chat, safety, reasoning) translated from RewardBench. Parallel across languages, so it supports a consistency test. |
| MM-Eval | `prometheus-eval/MM-Eval` | Yes | 18 langs core + 122-lang consistency subset | Judge and RM accuracy; score consistency and fairness |
| RewardBench / RewardBench 2 | `allenai/reward-bench`, `allenai/reward-bench-2` | No (English) | ~3k / ~1.9k | English RM accuracy. Source to translate into Arabic. |
| ArabPref | `Skywalker-Harrison-mbz/ArabPref` (configs `pref_en`, `pref_ar`, `mcq_en`, `mcq_ar`) | Yes, parallel EN/MSA | 1K–10K | Country-conditioned cultural preferences |
| CARE | `geyang627/CARE_multilingual_preferences` (MIT) | Check the card (paper adapts Arabic UltraFeedback) | 31.7k human-judged responses | Cultural preference learning |
| CARB | see arXiv 2509.21798 (no HF ID verified) | Yes (Arabian, Iraqi, Jordanian) | 10 cultures | RM cultural awareness and cross-lingual reward consistency |
| Arabic UltraFeedback (translated) | `alielfilali01/ultrafeedback-arabic` | Yes | ~63k rows | Translated preference data (training) |
| Argilla DPO mix 7k Arabic | `2A2I/argilla-dpo-mix-7k-arabic` (MIT) | Yes | ~7.5k | Translated chosen/rejected pairs |
| Aya-based Arabic DPO sets | `2A2I/Aya-Command.R-DPO`, `2A2I/Aya-AceGPT.13B.Chat-DPO`, etc. | Yes | ~10k each | Synthetic Arabic DPO pairs |
| AceGPT Arabic preference data | `FreedomIntelligence/Arabic-preference-data-RLHF` | Yes | 10k–100k | Localized preference data used for the AceGPT RM |
| Arabic-Preference-DPO-6k | `noman-asif/Arabic-Preference-DPO-6k` (Apache-2.0) | Yes (+en) | ~6k | DPO pairs (quality not verified) |
| mR3 training data | `rubricreward/mR3-Dataset-100K` etc. | Multilingual (72 langs) | 100K | Rubric-based reward reasoning data |
| INCLUDE | `CohereLabs/include-base-44` | Yes | 44 langs | Regional-knowledge MCQ (used in mR3 evaluation) |
| AraGen | HF blog above (blind-cycle, partly private) | Yes | — | Arabic generative quality under an LLM judge |

## Open models usable as reward models / judges

| Model | HF ID | Size | Licence | Arabic support | Hardware (6 GB laptop GPU?) |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Qwen3-0.6B / 1.7B | `Skywork/Skywork-Reward-V2-Qwen3-0.6B`, `-1.7B` | 0.6B / 1.7B | Apache-2.0 | Qwen3 base is multilingual; RM data mostly English | Yes. Inference in fp16 fits. LoRA fine-tuning of 0.6B fits, 1.7B is tight (use 4-bit + LoRA). |
| Skywork-Reward-V2-Qwen3-4B / 8B, Llama-3.1-8B | `Skywork/Skywork-Reward-V2-Qwen3-4B`, `-8B`, `-Llama-3.1-8B` | 4–8B | Apache-2.0 (Qwen); Llama licence for Llama | Same as above | 4B in 4-bit for inference only on 6 GB. 8B needs Colab/Kaggle T4/P100 (16 GB) in 4-bit. |
| Skywork-Reward-V2-Llama-3.2-1B / 3B | `Skywork/Skywork-Reward-V2-Llama-3.2-1B`, `-3B` | 1B / 3B | Llama 3.2 licence | Limited Arabic | 1B yes; 3B in 4-bit |
| mR3 (generative reasoning RM) | `rubricreward/mR3-Qwen3-4B-tgt-prompt-tgt-thinking`, `...-8B-...`, `...-14B-...` | 4B / 8B / 14B | Apache-2.0 | Yes (72 langs) | 4B in 4-bit on 6 GB (slow, generative). 8B/14B on Kaggle or bigger. |
| Qwen3 base for training your own RM | `Qwen/Qwen3-0.6B` (also 1.7B, 4B) | 0.6B+ | Apache-2.0 | Multilingual incl. Arabic | 0.6B: full fine-tuning feasible on Colab, LoRA on 6 GB |
| Prometheus 2 (judge) | `prometheus-eval/prometheus-7b-v2.0` | 7B | Apache-2.0 | Mainly English | Colab/Kaggle in 4-bit |
| SILMA Kashif 2B (Arabic) | `silma-ai/SILMA-Kashif-2B-Instruct-v1.0` | 2B | Gemma licence | Arabic-focused | Yes (backbone or judge) |
| Jais family small chat | `inception42/jais-family-590m-chat`, `-1p3b-chat` (gated, auto) | 0.6B / 1.3B | Apache-2.0 | Arabic-centric | Yes (Arabic backbone for an RM) |
| ALLaM-7B-Instruct-preview | `humain-ai/ALLaM-7B-Instruct-preview` | 7B | Apache-2.0 | Arabic + English | Colab/Kaggle in 4-bit |
| AceGPT-v2-8B-Chat | `FreedomIntelligence/AceGPT-v2-8B-Chat` | 8B | Apache-2.0 | Arabic | Colab/Kaggle in 4-bit |
| Fanar-1-9B-Instruct | `QCRI/Fanar-1-9B-Instruct` | 9B | Apache-2.0 | Arabic | Colab/Kaggle in 4-bit; bigger for fine-tuning |
| Command R7B Arabic | `CohereLabs/c4ai-command-r7b-arabic-02-2025` (gated) | 7B | CC-BY-NC-4.0 | Arabic | Colab/Kaggle in 4-bit (non-commercial) |

## Gaps (what is not yet done for Arabic)

1. **No Arabic-native RM benchmark.** M-RewardBench Arabic is machine-translated from English (NLLB/Google). No benchmark built natively in Arabic targets RMs, and none covers dialects (Egyptian, Gulf, Levantine, Maghrebi) or Arabizi.
2. **No consistency metric for Arabic RMs specifically.** Prior work measures cross-lingual consistency for judges (Fleiss' kappa, arXiv 2505.12201) and pointwise score shift (2607.14480), each as one of many languages. Nobody systematically measures EN↔AR **reward-score consistency** (rank agreement, score gap, preference flips) for RMs on parallel pairs.
3. **No study of Arabic-specific perturbations.** Diacritics on or off, MSA vs dialect, Arabizi, Arabic-English code-switching, Eastern vs Western numerals, translationese vs native text. No paper tests RM sensitivity to these; the multilingual verifier-bias paper does it only for format and script in JP/ZH.
4. **Consistency-regularised RM training has not been tried for Arabic.** Methods such as DCO (2603.04678), CM-Align and MAPO target the policy, not the RM. Training an RM with a paired EN/AR consistency loss (score(en) ≈ score(ar) on translation pairs), or with contrastive or representation alignment, appears untested.
5. **Translationese bias and the direction of language bias for Arabic RMs are unstudied.** Evaluators are known to favour translated text (2603.10351) and to score Arabic more generously (2607.14480). How this interacts with Arabic RMs trained on translated preference data has not been examined.
6. **Downstream effects are unmeasured.** No one has shown whether a more consistent Arabic RM gives better Arabic best-of-n or DPO outcomes. Best-of-n with small models is cheap enough for a course project.
7. **Small Arabic RMs are missing.** Apart from the AceGPT RM (2023), there are no open, small, Arabic-tuned Bradley-Terry RMs evaluated on M-RewardBench Arabic.
