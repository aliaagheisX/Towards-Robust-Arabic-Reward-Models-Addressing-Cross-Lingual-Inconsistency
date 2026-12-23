<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "add docs/dataset.md with very small paragrpah on this
"- drop those 8 prompts; - report ArabPref as an in-domain test; - treat M-RewardBench and MM-Eval as the out-of-domain tests."" -->
# Datasets

**Training:** UltraFeedback-Arabic and `cultural_alignment_ar_en_dpo` (15.5k parallel EN↔AR pairs).
DPO-mix-7k-Arabic is dropped: about 20% of its rows are bad translations (translated code, translate-to-X tasks answered in Arabic).

**ArabPref leakage.** `cultural_alignment_ar_en_dpo` is the training set released with ArabPref, so it shares ArabPref's source and style.
We drop every pair whose English or Arabic prompt also appears in the ArabPref test set (22 pairs).
Because the two come from the same source, ArabPref is reported as an **in-domain** test.
M-RewardBench and MM-Eval share no source with the training data and are the **out-of-domain** tests.
Exception: 25 M-RewardBench pairs (all Chat Hard, llmbar subsets) have a prompt that is also an UltraFeedback prompt; we drop them (2,869 → 2,844).

**Cleaning `cultural_alignment`.** In about 7% of rows the Arabic "prompt" is an answer to the English question, not a translation of it.
Rules, checked by hand on 50 length outliers plus random samples:
- drop if the English prompt has `?` but the Arabic one has no `?`/`؟`;
- drop if the Arabic/English prompt length ratio, with diacritics removed, is outside 0.5–1.5;
- drop if the chosen or rejected ratio is below 0.4;
- drop if the English asks how to greet or thank someone and the Arabic prompt is the greeting itself;
- drop refusals and duplicates;
- strip `Prompt:`/`Accept:`/`Reject:` labels.

15,530 → 14,184 pairs. About 10% of labels are still weak (the rejected answer is not clearly bad); no cheap rule catches them.
