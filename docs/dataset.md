<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "add docs/dataset.md with very small paragrpah on this
"- drop those 8 prompts; - report ArabPref as an in-domain test; - treat M-RewardBench and MM-Eval as the out-of-domain tests."" -->
# Datasets

**Training:** UltraFeedback-Arabic and `cultural_alignment_ar_en_dpo` (15.5k parallel EN↔AR pairs).
DPO-mix-7k-Arabic is dropped: about 20% of its rows are bad translations (translated code, translate-to-X tasks answered in Arabic).

**ArabPref leakage.** `cultural_alignment_ar_en_dpo` is the training set released with ArabPref, so it shares ArabPref's source and style.
We drop every pair whose English or Arabic prompt also appears in the ArabPref test set (22 pairs).
Because the two come from the same source, ArabPref is reported as an **in-domain** test.
M-RewardBench and MM-Eval share no source with the training data and are the **out-of-domain** tests.
