<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "write small document contain small plan or expiremental
setup that will use to move on. You can recommend multiple paths" (project: robust Arabic reward models addressing
cross-lingual inconsistency). Based on docs/references/README.md (papers found by a research subagent). -->
# Robust Arabic Reward Models: Cross-Lingual Inconsistency — Plan

## Problem
Reward models (RMs) score Arabic worse than English. On M-RewardBench, Arabic is the lowest-scoring of 23 languages.
They also score the *same* content differently depending on its language ("Lower-Resource, Higher Scores", CARB).
High accuracy can hide this inconsistency. The project measures it for Arabic and tries to reduce it.

**Research questions**
- **RQ1**: How inconsistent are open RMs between English and Arabic on parallel (same-content) preference pairs?
- **RQ2**: Which Arabic-specific variations break RMs? Candidates: diacritics, MSA vs dialect, Arabizi, code-switching, numerals, translated vs native text.
- **RQ3**: Does training with a cross-lingual consistency term give an RM that is more consistent *and* at least as accurate?
- **RQ4** (stretch): Does a more consistent RM give better Arabic outputs downstream (best-of-n)?

## Shared setup (every path uses it)
**Data**
- Evaluation, parallel EN↔AR: `CohereLabsCommunity/multilingual-reward-bench` (`arb_Arab` + English), `Skywalker-Harrison-mbz/ArabPref` (`pref_en` / `pref_ar`).
- Native-Arabic check: `prometheus-eval/MM-Eval` (Arabic subset).
- Training pairs: `alielfilali01/ultrafeedback-arabic`, `2A2I/argilla-dpo-mix-7k-arabic`, and the matching English originals, which give parallel pairs.
- Never train on a dataset (or its English source) that you also evaluate on.

**Models** (fit the 6 GB laptop or free Colab/Kaggle)
- Off-the-shelf RMs: `Skywork/Skywork-Reward-V2-Qwen3-0.6B` / `-1.7B` (laptop); `rubricreward/mR3-Qwen3-4B` and `Skywork-Reward-V2-Qwen3-4B` (4-bit, inference only); 8B versions on Colab.
- Backbones to train our own RM: `Qwen/Qwen3-0.6B` / `-1.7B` with LoRA, plus an Arabic-first model as a contrast (`inception42/jais-family-590m-chat` or `silma-ai/SILMA-Kashif-2B`).

**Metrics**
- Accuracy: pairwise accuracy (chosen > rejected) per language. This is the standard RewardBench metric.
- Consistency on parallel pairs:
  - **flip rate**: the RM prefers different responses in EN vs AR
  - **Spearman ρ** between EN and AR scores
  - **mean score gap** AR − EN, after z-scoring each RM's scores so RMs can be compared
- Report accuracy and consistency together. One without the other is misleading.

## Paths

### Path A — Diagnose (inference only, cheapest, answers RQ1 + RQ2)
1. Score all parallel pairs with 4–6 RMs, from small to large and from English-centric to multilingual (mR3) to Arabic-tuned if one is available.
2. Build an **Arabic perturbation suite** on the Arabic side. Each one keeps the meaning and changes the surface:
   - add or remove diacritics
   - MSA → dialect (Egyptian/Gulf, via an LLM, spot-check a sample by hand)
   - Arabizi
   - Arabic-English code-switching
   - Eastern ↔ Western numerals
   - machine-translated vs native response
3. Measure flip rate and score shift per perturbation, and look for which RM features predict sensitivity (size, multilingual training).

**Output:** the first RM-specific EN↔AR consistency study, plus a released perturbation benchmark (gaps 1–3 in the references).

### Path B — Fix: train a consistency-regularised Arabic RM (answers RQ3)
- Bradley-Terry RM with LoRA on a Qwen3-0.6B/1.7B backbone.
- Loss = BT(EN pairs) + BT(AR pairs) + λ · consistency, where consistency is the squared difference between the EN and AR reward margins of the same pair. Optionally also match the absolute scores.
- Ideas adapted from DCO and CM-Align, which apply this to the *policy*. For the RM itself it is untested (gap 4).

| Baseline | Trained on |
|---|---|
| B0 | English only (zero-shot transfer, as in "Reuse Your Rewards") |
| B1 | Translated Arabic only |
| B2 | EN + AR mixed |
| B3 | EN + AR + consistency term, sweep λ ∈ {0.1, 0.5, 1} |

- Optional: add the Path-A perturbations as augmentation, plus a translationese check. Does the RM prefer translated over native text (DIBJudge)?
- Evaluate everything on the shared metrics and the Path-A suite.

**Output:** a small open Arabic RM with measured consistency gains. These barely exist (gap 7).

### Path C — Downstream impact (stretch, answers RQ4)
- Arabic prompts → a small policy (Qwen3-1.7B / Jais-1.3B) samples n=8–16 answers → pick the best with B2 vs B3.
- Judge the winners with a strong judge on Colab, e.g. an 8B Arabic model or mR3-8B, plus a small human check.
- Do the judges disagree with each other? The multilingual-judge paper reports κ≈0.3, so a human check is needed.

**Output:** whether consistency matters in practice (gap 6).

## Recommendation
- **Core = A then B.**
  - A is inference only, so it starts immediately and gives a result even if training is slow.
  - A's perturbations become B's training augmentation and test set.
- **Add C** only if B shows a clear consistency gain.

Order:
1. Data loading and metrics (`src/`)
2. A on 2 small RMs to validate the pipeline
3. Full A
4. B0–B3 at 0.6B
5. Repeat the best at 1.7B
6. C

## Folder plan
```
src/          data.py (parallel pairs, perturbations), score.py (run RM), metrics.py, train_rm.py (BT + consistency)
experiments/  00-diagnose-<rm>/, 01-perturb/, 02-train-B0..B3/, 03-best-of-n/   (each: config.yaml + outputs)
docs/         plan.md, references/ (31 PDFs + README.md)
```

## Risks
- **Translated data.** Most Arabic preference data is machine-translated. Keep a native-Arabic test (MM-Eval, ArabPref) and report it separately.
- **Dialect perturbations made by an LLM may change meaning.** Hand-check about 50 per dialect.
- **Compute.** Train at ≤1.7B with LoRA on the laptop, and run 4B/8B inference on Colab/Kaggle in 4-bit.
- **Judge unreliability in Path C.** Use two judges plus a small human sample.
