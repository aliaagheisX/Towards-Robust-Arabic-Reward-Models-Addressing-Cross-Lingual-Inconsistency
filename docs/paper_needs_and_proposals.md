<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "what is the needs to make in the paper and what is the
proposals of it put all of the response in new file". Based on "Advanced NLP-Project-1.pdf", docs/paper/egpaper_final.tex,
docs/paper/egbib.bib, docs/aligned_plan.md, README.md and outputs/eval (read 24 Dec 2026). -->
# Paper: what is still needed, and what the paper proposes

## Part 1. What the paper proposes

**Application:** evaluating and ranking Arabic chatbot responses with a reward model.
**Course direction:** a combination of directions. The main one is a *new pipeline* (data, then a consistency-trained reward model). The second is a *comparison of reward models from the literature* (Skywork-Reward-V2) on the same test sets.

**Problem:** a multilingual reward model should prefer the same response whether the pair is shown in English or in Arabic. Often it doesn't: the pair *flips*.

**Proposals (the four contributions in the intro):**

1. **Diagnosis.** Public reward models disagree between English and Arabic. Skywork-Reward-V2 flips on 11–26% of pairs, even though it is the most accurate model on M-RewardBench.
2. **Bilingual training.** The paper fine-tunes Qwen3-0.6B (LoRA + scalar head, Bradley–Terry loss) on parallel EN–AR pairs. Adding the Arabic side lowers flip on every set (Val UltraFeedback 19.8% → 13.7%) and English accuracy does not drop.
3. **Margin matching (Eq. 1).** This adds λ·(m̄_en − m̄_ar)² to the loss.
   - λ=0.5: flip on M-RewardBench falls from 14.0% to 8.1%, but English accuracy drops 5.1 points, and the share of pairs wrong in both languages rises from 24% to 31%.
   - **Detached variant:** English is a fixed target, so only the Arabic margin moves. Flip is 11.7% for a 0.9-point cost. This is the best trade-off in the paper.
4. **Two more objectives.**
   - **Length balancing (Eq. 2):** reweights pairs by the chosen/rejected length ratio.
   - **Selective correction (Eq. 3):** pushes up only the wrong language's margin, and only on pairs that flip.
   - Neither lowers flip clearly more than the bilingual baseline. Length balancing gets the best M-RewardBench accuracy among our runs (73.3 EN / 67.5 AR).

**Pipeline pieces that also count as method:** the translation filter (rule checks, then LaBSE EN–AR similarity < 0.57 → drop) and removing prompts that overlap with the test sets (ArabPref, M-RewardBench).

**Evaluation:** flip rate, Spearman ρ, z-scored reward gap, the agreement split (both right / one / neither), and per-language accuracy, each with a 1,000-resample bootstrap std. The unseen test sets are ArabPref (in-domain) and M-RewardBench (out-of-domain).

---

## Part 2. What is still needed (checked against the course requirements)

The course requires these sections: Abstract, Introduction, Literature Review, Proposed Method, Results, Conclusion, References (LaTeX).

### Must do (missing or a requirement is not met)

| # | Item | Status in `egpaper_final.tex` | What to do |
|---|------|------------------------------|------------|
| 1 | **Abstract** | Empty (lines 45–47) | 150–200 words: problem → method (bilingual BT + margin matching / detached) → key numbers (14.0→8.1 flip, −5.1 EN; detached 11.7 for −0.9) → takeaway. `docs/abstract_writing_guide.md` already gives the structure. |
| 2 | **Conclusion** | Empty (line 304) | One paragraph: what was found, the best trade-off (detached), and limitations (see #8). One or two future-work lines. |
| 3 | **Literature Review** | 2 sentences, only 2 papers cited | Expand to about 4 short paragraphs. 23 PDFs sit in `docs/references/` but `egbib.bib` has only 11 entries. Suggested groups (by title; check each claim against the PDF before citing): **(a) reward models & benchmarks:** RewardBench, RewardBench 2, Skywork-Reward-V2, M-RewardBench, MM-Eval. **(b) cross-lingual reward transfer:** Reuse Your Rewards, cross-lingual transfer of RMs, implicit cross-lingual rewarding, language-imbalance-driven rewarding, MAPO. **(c) cross-lingual/cultural consistency:** CARB, CARE, Lower-Resource Higher Scores, CM-Align, CAPO, multilingual LLM-judge reliability. **(d) Arabic LLMs & data:** AceGPT, ALLaM, Fanar, Command R7B Arabic, Mind the Gap, Arabic benchmarks survey. **(e) RM robustness:** length calibration, RM ensembles, mR3. End with one sentence on what is new here: CARB and Zhou et al. only *measure* the disagreement, while this paper *trains* to reduce it. |
| 4 | **Section names** | "Related Work", "Methodology" | Rename to **"Literature Review"** and **"Proposed Method"** so they match the required list exactly. |
| 5 | **Comparison with literature results** | Only our own runs of Skywork-V2 0.6B/1.7B | The course says proposed models must be compared with *published* results. Add a small table or row with the Arabic accuracies **reported in the M-RewardBench paper** (copy them from the PDF, don't recompute). State that their setup differs (all models, not 0.6B). |
| 6 | **"≥4 models from literature" (if you claim the comparison direction)** | 2 public models (Skywork 0.6B, 1.7B) | The plan listed 4 (Skywork 0.6B, 1.7B, 4B, mR3-Qwen3-4B). Either evaluate 2 more, or present the paper as **the new-pipeline direction only** (needs ≥1 sequence model, which Qwen3 meets) and call Skywork a reference baseline. Say which direction it is in the intro. |
| 7 | **README.md** | **Empty (0 lines)** | This is a graded deliverable: how to use the model, dependencies, and **links to all datasets** (UltraFeedback-Arabic, cultural_alignment, ArabPref, M-RewardBench, RewardBench). |

### Should do (weak points a reviewer will notice)

8. **Limitations paragraph:**
   - one seed per run, and the bootstrap covers test sampling only;
   - only 0.6B was trained;
   - the Arabic is machine-translated, so translation errors set a floor on flip;
   - the cultural sets are near ceiling (≥98%), so they barely separate the runs.
9. **Dialect mismatch.** The intro motivates the problem with "dialect diversity, code-switching", but every dataset is MSA. Either cut those words or add one sentence saying dialects are out of scope.
10. **Validation sets in the results table.** Val UltraFeedback and Val cultural sit next to the test sets. Say in the text that no model or checkpoint was selected on them, or move them to the appendix so the unseen test sets (ArabPref, M-RewardBench) are clearly the main result.
11. **"Green region" in Fig. `tradeoff`.** The caption uses the term but the text never defines it. Define it as "better than the bilingual baseline on both flip and accuracy".
12. **Results paragraph → discussion.** Add 2–3 sentences on *why*: matching shrinks margins toward 0 (the both-wrong share rises), detached avoids pulling English down, and the cost of matching sits in Safety (Fig. `groups`). `outputs/eval/qualitative_error_review.md` could give one or two examples of flipped pairs.
13. **Paired significance for the key claim.** 14.0 → 11.7 (detached) is about 2 bootstrap std apart. A paired bootstrap on the difference would back up "keeps most of the reduction".

### Small fixes

14. **Author block:** `\and Computer Engineering Department` puts the department in as an author. Use `\\` instead. Also check the author list against the 4-member team rule (3 names are listed).
15. **Appendix after references:** this is fine, but make sure no `[TODO]` text is left in the compiled PDF.
16. **Bib:** every PDF that gets cited in the expanded Literature Review needs an entry in `egbib.bib`.

### Deadline note
The course PDF gives Wed 23 Dec 2026 midnight. `docs/aligned_plan.md` says it was postponed (date TBD). Confirm the new date.

---

## Suggested order
1. README (graded, quick) → 2. Abstract + Conclusion → 3. Literature Review + bib → 4. Rename sections → 5. Literature comparison numbers → 6. Limitations / dialect / validation-set fixes → 7. Small fixes.
