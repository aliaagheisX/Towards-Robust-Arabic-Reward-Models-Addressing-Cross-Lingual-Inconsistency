<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "can you write aligned_plan.md with simple paragraphs of
the plan aligned with requirments path B with small of A". Based on docs/plan.md, docs/dataset.md and
"Advanced NLP-Project-1.pdf". -->
# Aligned Plan: Path B with a small Path A

## Application and direction
The application is **evaluating and ranking Arabic chatbot responses**: a reward model scores which of two answers is better. The project follows a **combination of two course directions**. The main one is a **new pipeline**: parallel English–Arabic preference data, then a reward model trained with a cross-lingual consistency term. The second is a **comparison of at least 4 reward models from the literature** on the same Arabic and English test sets. All the models are transformer sequence models that read the tokenized prompt and response, so both directions' sequence-model requirements are met.

## Small Path A: diagnose existing reward models
We score the parallel test pairs with four off-the-shelf reward models: Skywork-Reward-V2 at 0.6B, 1.7B and 4B (4-bit), plus mR3-Qwen3-4B. For each model we report English accuracy, Arabic accuracy and cross-lingual consistency. We also apply two or three cheap Arabic perturbations that keep the meaning: adding diacritics, switching between Eastern and Western numerals, and English–Arabic code-switching. This is inference only. It gives the "compare ≥4 models" result, motivates Path B, and supplies the baselines from the literature that the course asks us to compare against.

## Path B: train a consistency-regularised Arabic reward model
We fine-tune Qwen3-0.6B with LoRA as a Bradley-Terry reward model: a transformer with a scalar head, trained so the chosen response scores higher than the rejected one. Each training pair exists in both English and Arabic. The loss is the Bradley-Terry loss on the English pair, plus the same loss on the Arabic pair, plus λ times the squared difference between the English and Arabic reward margins. The last term pushes the model to give the same verdict in both languages. We compare three runs: **B0**, English only; **B2**, English + Arabic mixed; and **B3**, English + Arabic plus the consistency term, with λ ∈ {0.1, 0.5}. Training and model settings come from a YAML config.

## Data
We train on UltraFeedback-Arabic and `cultural_alignment_ar_en_dpo` (15.5k parallel pairs), with any pair whose prompt also appears in the ArabPref test set removed. DPO-mix-7k-Arabic is not used because of bad translations (see `docs/dataset.md`). For testing we use only unseen sets: **ArabPref** as the in-domain test, **M-RewardBench** (Arabic paired with English RewardBench) as the out-of-domain test, and optionally the Arabic part of **MM-Eval**, which is natively written and includes dialects. No test set is used for training. Every dataset is published on Hugging Face and linked in the README.

## Metrics and results
Every model is reported with two kinds of number side by side. **Accuracy** is the percentage of pairs where the chosen response scores higher than the rejected one, per language. **Consistency** has three measures:
- the **flip rate**, how often the model prefers a different answer in English than in Arabic;
- the **Spearman correlation** between English and Arabic scores;
- the **mean Arabic − English score gap**, computed after z-scoring each model's scores.

The results table puts B0, B2 and B3 next to the four Path A models and next to the Arabic accuracies published in the M-RewardBench and mR3 papers. This is the comparison with literature that the requirements ask for. If time allows, we also correlate the score gap with the model's negative log-likelihood on the text, to test the "uncertainty" explanation from "Lower-Resource, Higher Scores".

## Paper (LaTeX)
The paper is written in LaTeX (ACL template). Its sections follow the course list:
- **Abstract.**
- **Introduction:** the problem and the research questions.
- **Literature Review:** built from `docs/references/README.md`. It states what is new compared with CARB and "Lower-Resource, Higher Scores": Arabic-specific perturbations, a trained consistency term, and current small open models.
- **Proposed Method:** the Path B pipeline and loss.
- **Results:** Path A and Path B tables, plus the comparison with published numbers.
- **Conclusion.**
- **References.**

## Deliverables
The submission is one zip named with the team number, emailed by Wednesday 23 Dec 2026 at midnight. It contains:
- modular, commented code in `src/` and `scripts/`;
- YAML configs in `experiments/`;
- a README that explains how to download the data, train and evaluate, lists the dependencies and links every dataset;
- the paper as a PDF together with its LaTeX sources.

## Order of work
1. Data loaders and metrics.
2. Path A scoring of the four reward models.
3. Path B training: B0, B2 and B3 at 0.6B.
4. Tables and figures.
5. Paper, README and packaging.

If time runs short, keep B2 vs B3 and all four Path A models (four is the course minimum for a comparison), and drop the perturbations and the NLL analysis.
