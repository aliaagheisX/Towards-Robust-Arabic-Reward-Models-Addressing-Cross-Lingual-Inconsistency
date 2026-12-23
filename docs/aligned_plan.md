<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "can you write aligned_plan.md with simple paragraphs of
the plan aligned with requirments path B with small of A". Based on docs/plan.md, docs/dataset.md and
"Advanced NLP-Project-1.pdf". Section "Status after the first runs" added by Claude Opus 5.5 from the prompt
"can you access this links and see outputs evals etc... I want to make sure exprs are actually meaningful I don't feel
it is ... let's update our plan" (MLflow runs 02 and 03 on the H200 server, read 22 Dec 2026). -->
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
The submission is one zip named with the team number (deadline postponed from 23 Dec 2026, new date TBD). It contains:
- modular, commented code in `src/` and `scripts/`;
- YAML configs in `experiments/`;
- a README that explains how to download the data, train and evaluate, lists the dependencies and links every dataset;
- the paper as a PDF together with its LaTeX sources.

## Status after the first runs (22 Dec 2026)
Only B3 with λ=0.1 (exp 02) and λ=0.5 (exp 03) are on the MLflow server. Both use Qwen3-0.6B with LoRA, 1 epoch and seed 0. Validation is 1000 held-out pairs from the training sources.

| run | val acc EN | val acc AR | val flip |
|---|---|---|---|
| 02, λ=0.1 | 81.4 | 78.8 | 8.4 |
| 03, λ=0.5 | 79.4 | 78.5 | 5.5 |

These numbers cannot support a claim yet:
- **No baseline yet.** B0 (exp 00) and B2 (exp 01, λ=0) were started after 02 and 03 and are still running. Until B2 finishes we cannot say that the consistency term lowered the flip rate.
- **Consistency comes from English getting worse.** Going from λ=0.1 to λ=0.5, Arabic accuracy stays the same (78.8 → 78.5), English accuracy drops 2 points and the EN–AR gap closes. The term pulls the English margin toward the weaker Arabic one; it does not lift Arabic. Exp 04 (`detach_en`), which keeps English fixed as the target, tests exactly this and should run.
- **The validation set is in-domain and machine-translated.** Every Arabic pair is a translation of its English pair with the same label, so agreement is easy. Nothing has been measured yet on ArabPref, M-RewardBench or MM-Eval, which are the test sets the paper reports.
- **The differences are within noise.** With 1000 pairs, an accuracy has a 95% interval of about ±2.5 points, and each run has one seed. The accuracy differences (0.3–2 points) are noise. The flip difference (8.4 vs 5.5) is borderline and needs a paired bootstrap.
- **A low `cons` can mean smaller margins, not more agreement.** The mean |margin| per language is not logged, so we cannot tell which.
- **We don't know whether the problem exists on this data.** Path A has not run. If off-the-shelf Skywork-0.6B already has a flip rate of about 5% on these pairs, there is little left to fix.

## Order of work: quick wins first
A full run takes about 3.5 h on the H200. There will be **no extra seeds**. Uncertainty comes from paired bootstrap intervals on the test sets instead: they need no extra training, and because every model is scored on the same pairs, they can show a difference between models even with one run each.

1. **Evaluation script** (`src/evaluate.py`, YAML config). It scores a checkpoint from `hub_repo`, or an off-the-shelf RM, on ArabPref, M-RewardBench and the in-domain val set. Per test set it reports:
   - accuracy per language;
   - flip rate;
   - Spearman ρ between EN and AR;
   - the z-scored AR−EN gap;
   - the mean |margin| per language;
   - a 95% paired-bootstrap interval for each, and for the B3 − B2 difference.

   Inference only, minutes per model. **Win 1:** test-set numbers for exp 02 and 03 now, and for 00 and 01 as soon as they finish, with no new training.
2. **Path A** with the same script: four off-the-shelf RMs, inference only. **Win 2:** the literature comparison the course requires, and it shows how big the inconsistency is on ArabPref and M-RewardBench.
3. **Main table at the full budget:** B0 (exp 00, running), B2 (exp 01, next), B3 with λ=0.1 and 0.5 (exp 02, 03, done). Nothing more is trained at this budget.
4. **Ablations at a fast budget.** These compare runs against each other, not against the main table:
   - settings: `max_train_samples: 16000`, `max_len: 512`, LoRA r=8, the same batch for every run;
   - about 4–5× fewer tokens, so roughly 45 min a run;
   - runs: a fast B2 as the reference, a fast B3 with λ=0.5, and a fast `detach_en` (exp 04). If there is time, add λ=1.
   - **Win 3:** whether keeping English fixed lets Arabic rise, instead of English falling.
5. **Decision rule, fixed before looking at the test sets.** B3 counts as better than B2 only if both of these hold:
   - its flip rate on ArabPref and on M-RewardBench is lower, with a bootstrap interval that excludes 0;
   - its Arabic accuracy is not more than 1 point lower.

   Otherwise we report a negative result: the consistency term trades English accuracy for agreement.
6. Tables and figures.
7. Paper, README and packaging.

If time runs short, keep B2 vs B3 and all four Path A models (four is the course minimum for a comparison), and drop the perturbations and the NLL analysis.
