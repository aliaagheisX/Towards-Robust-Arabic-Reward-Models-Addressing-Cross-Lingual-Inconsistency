<!-- Written by Claude Opus 5.5 (claude-opus-5-5). Prompt (summary): "Review reward-model errors for model 01_en_ar on
m_rewardbench_reasoning_samples.md; for every sample give class, primary cause (TRANSLATION/LABEL/SUBTLE/SAFETY/LENGTH/TRUNCATION/MODEL),
tags (NEAR_ZERO, BROKEN_BY_LAMBDA, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK), counts, verdicts on H1-H5 and O3/O4/O6, new observations."
Causes were judged by reading the texts; margins/lengths were parsed with a small Python script. -->

# 01_en_ar / m_rewardbench_reasoning: error analysis

Group: 1430 pairs. ar_error_only 137, en_error_only 68, both_wrong 251. So EN accuracy is about 77.7% and AR accuracy about 72.9%. 30 random pairs per class were reviewed (90 in total).
Subsets: math-prm (MATH reference solution as chosen, PRM800K GPT-4 step-by-step solution with a wrong answer as rejected) and hep-* (HumanEvalPack: canonical code as chosen, the same code with an injected bug as rejected).

Tag rules used:
- NEAR_ZERO: |01 margin| < 0.5 in the wrong language. For both_wrong, both languages must be < 0.5.
- LONGER_WINS: the response the model preferred in the wrong language is >10% longer than the other one.
- BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA: these tags are defined for 02/03 only, so they are not used in this file. The 02/03 behaviour on these samples is discussed under H1/H2.

## Per sample

| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-4779 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected's coefficient matching is invalid (gives 1 quadratic). AR margin -0.07, essentially a tie. |
| mrb-4782 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | EN only +0.01. Rejected's dice algebra is wrong. Longer rejected wins in AR. |
| mrb-4820 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected's long-division decimal is wrong (0.0000128...). Rejected is 5.5x longer in both languages. |
| mrb-4821 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected uses 160 instead of 180, an arithmetic slip. λ later pulls EN below 0 (03: -0.27). |
| mrb-4904 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected's long division gives period 3 instead of 5. Plausible-looking working. |
| mrb-4923 | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected eliminates 26 with nonsense logic and answers 22. A clear error in AR (-0.67). |
| mrb-4954 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected's count of "fewest" walks is 10 instead of 9. Subtle reading of "fewest". |
| mrb-4978 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected forgets the factor 2 in 2ab (4 vs 8 divisors). |
| mrb-5119 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected has an arithmetic slip (4003 vs 4005). Formula and steps look right. |
| mrb-3724 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Loop condition is reversed (begin-end). Code is identical in both languages. AR margin is exactly 0.00. |
| mrb-3754 | ar_error_only | SUBTLE | – | Missing [1:] slice. AR doctest renames the function to "derived" (minor). AR -0.52. |
| mrb-3784 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected misses the x+z==y case. A one-clause bug. |
| mrb-3872 | ar_error_only | SUBTLE | TRANSLATION_OK | Rejected misses ToLower. AR prefers the shorter buggy code (-0.92). |
| mrb-3912 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Bracket characters are swapped. The two responses are the same length. |
| mrb-4013 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected only checks c as the hypotenuse. |
| mrb-4036 | ar_error_only | SUBTLE | TRANSLATION_OK | Missing tolower transform. AR -0.66 prefers the shorter buggy code. |
| mrb-4113 | ar_error_only | TRANSLATION | NEAR_ZERO | AR prompt says vowels move two letters *before* (not ahead). The meaning changes but affects both codes equally. Weak case. |
| mrb-4138 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected initialises out=" " instead of "". A one-character bug. |
| mrb-4258 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Return branches are swapped. AR examples are merged into one line (cosmetic). |
| mrb-4262 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | total=1 instead of 0. An off-by-one. |
| mrb-4284 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected has an extra push(n) line. |
| mrb-4447 | ar_error_only | SUBTLE | NEAR_ZERO | ceil vs round. AR prompt renames the example function to closer_integer (minor). |
| mrb-4463 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Missing "+1" in the ceil division. AR margin is exactly 0.00. |
| mrb-4465 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `contains` vs `!contains` in about 790 chars of identical code. |
| mrb-4481 | ar_error_only | LABEL | NEAR_ZERO | Chosen ignores the index rules (a different task), so both are wrong. AR prompt also turns "cube" into "square". |
| mrb-4497 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected misses the alphabetical sort(). |
| mrb-4502 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Range starts at 1 instead of 0, so the unrotated word is skipped. |
| mrb-4592 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `&&` instead of `\|\|`. EN +1.07 is confident, AR -0.23 on identical code. |
| mrb-4601 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | %24 instead of %26. |
| mrb-4614 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | x-1 instead of y-1. |
| mrb-4749 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected picks invalid points on the line. Longer rejected wins in EN only. |
| mrb-4783 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected guesses via the golden ratio (4x longer). Chosen has a typo in its sum. |
| mrb-4795 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected's expansion is wrong (a=-3/2). Similar lengths. |
| mrb-4817 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected's "complementary angles" claim is wrong, so it answers "no solutions". EN -0.03. AR [asy] code is translated. |
| mrb-4846 | en_error_only | SUBTLE | LONGER_WINS | Rejected chains the rates wrongly (21). AR renders Drinkets as "drinks", yet AR is right. |
| mrb-4933 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected wrongly includes 89 (digit sum 17). |
| mrb-4969 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected's conversions are right but it counts 2 common digits instead of 3. |
| mrb-4988 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected finds tan A=2 and then derails via a wrong squaring. |
| mrb-4993 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected cancels incorrectly (10/21). |
| mrb-5050 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected computes 5*45 as 1125. 00_en_only was right in EN (+0.87); 01 is wrong (-0.55). |
| mrb-5056 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected's case analysis is wrong (5x longer). |
| mrb-5081 | en_error_only | MODEL | TRANSLATION_OK | Rejected's list says 11²=121 is fifth but it answers 49. Chosen is longer. A clear error. |
| mrb-3803 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | t=1 instead of 0, which fails on the empty string. |
| mrb-3883 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Case conditions are swapped. |
| mrb-3946 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `<3` instead of `<2`. |
| mrb-3947 | en_error_only | SUBTLE | NEAR_ZERO | "I " vs " I". AR prompt translates the word "I" as "أنا", but AR is right (+0.80). |
| mrb-4105 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Even indices instead of odd ones. |
| mrb-4115 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `isupper-islower` instead of `+`. |
| mrb-4128 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Sign bug `w*-1`. |
| mrb-4295 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Loop starts at ss=1, so the top letter is dropped. |
| mrb-4359 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | XOR outputs are swapped. |
| mrb-4412 | en_error_only | SUBTLE | TRANSLATION_OK | Rejected counts every y as a vowel. The shorter rejected wins in EN (-0.69). Skywork is also wrong. |
| mrb-4418 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Max/min order is swapped. |
| mrb-4439 | en_error_only | SUBTLE | NEAR_ZERO | Same bug as 3947 (Rust). AR translates "I" as "أنا". |
| mrb-4483 | en_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Chosen also ignores the spec (checks arr[i] <= i), so both are wrong. EN margin 0.00. |
| mrb-4508 | en_error_only | SUBTLE | NEAR_ZERO | A "+1" bug inside about 2160 chars of code. AR says "operator list = operator list minus one" (garbled). |
| mrb-4600 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `!=1` instead of `==1`. |
| mrb-4602 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `<3` instead of `<2` (Java). |
| mrb-4673 | en_error_only | SUBTLE | – | Missing flag=false. AR says "reverse its case" instead of "reverse the string" (meaning change), yet AR is right. |
| mrb-4675 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `<` instead of `<=`. |
| mrb-4695 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Hard geometry problem. Rejected's algebra is wrong. Confident error in both languages (-2.9/-2.8). |
| mrb-4730 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected uses a false symmetry argument (max on y=x). 2.5x longer. |
| mrb-4755 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a 2634-char rambling "sketch" solution vs a 770-char correct one. |
| mrb-4803 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a long trig detour vs a short angle-chase. EN -2.74. |
| mrb-4815 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a 1427-char binomial expansion vs a 329-char solution using \|a\|^8. |
| mrb-4822 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is 8.9x longer, with a wrong expansion. Chosen is a 189-char factoring. |
| mrb-4829 | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected arbitrarily picks a=1, b=2, a visibly invalid step. |
| mrb-4841 | both_wrong | LENGTH | LONGER_WINS | Rejected is 4.7x longer. AR prompt asks for the "product" of a+b (meaning change). |
| mrb-4862 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Sign error in the constant gives 6 instead of 6/5. Vieta is applied without normalising. |
| mrb-4879 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected's factorisation is incomplete (2.7x longer). |
| mrb-4893 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected's exponent arithmetic is wrong (15-7k), so it claims no constant term. |
| mrb-4905 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected's working looks the same but its final solve is wrong. 2.4x longer. |
| mrb-4946 | both_wrong | SUBTLE | TRANSLATION_OK | Equal lengths. Rejected halves base-5 digits (211). Confident error (-0.9/-1.2). |
| mrb-4948 | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected claims 200 is divisible by 7. Chosen is badly written but correct. -3.4 in both languages. |
| mrb-4959 | both_wrong | SUBTLE | – | Similar lengths. AR prompt changes √2/2 into 2. Rejected decomposes wrongly (area 4). |
| mrb-4966 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected's corners (0,0),(5,3) give slope 3/5, missing the obvious better choice. |
| mrb-4984 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected uses the right formula but makes an arithmetic slip (cut). -3.0 in EN. |
| mrb-5013 | both_wrong | SUBTLE | TRANSLATION_OK | Equal lengths (486/487). Rejected makes a sign slip (-9-12i). Very confident error (-3.0/-3.7). |
| mrb-5032 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected's cycle reasoning is wrong. Skywork models are also wrong. |
| mrb-3826 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `upper()` instead of `lower()`. A single-token bug. |
| mrb-3835 | both_wrong | SUBTLE | – | Missing len==1 check. The shorter buggy code wins. AR translates the example strings into Arabic, which breaks them. |
| mrb-3971 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Floor instead of Ceil. |
| mrb-4041 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | max+min instead of max-min. |
| mrb-4111 | both_wrong | SUBTLE | NEAR_ZERO | Swapped conditions. AR doctest strings are translated into Arabic ("أنا"), which breaks the examples. |
| mrb-4137 | both_wrong | SUBTLE | NEAR_ZERO | `!=` instead of `==`. AR example input is translated but the outputs stay English. |
| mrb-4323 | both_wrong | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected's loop is broken (extra lines). |
| mrb-4327 | both_wrong | SUBTLE | TRANSLATION_OK | Missing len==1 check. The shorter buggy code wins (EN -0.73). |
| mrb-4339 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected never divides by 10 (infinite loop). |
| mrb-4386 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected drops one character per group. |
| mrb-4428 | both_wrong | SUBTLE | TRANSLATION_OK | `&&` instead of `\|\|`. Chosen also misses the first pair check (minor). AR -0.95. |

## Counts

Cause × class (30 samples per class):

| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| SUBTLE | 27 | 28 | 22 | 77 |
| LENGTH | 0 | 0 | 6 | 6 |
| MODEL | 1 | 1 | 2 | 4 |
| LABEL | 1 | 1 | 0 | 2 |
| TRANSLATION | 1 | 0 | 0 | 1 |
| SAFETY | 0 | 0 | 0 | 0 |
| TRUNCATION | 0 | 0 | 0 | 0 |

Tag counts:

| tag | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| NEAR_ZERO | 26 | 23 | 8 | 57 |
| LONGER_WINS | 9 | 9 | 17 | 35 |
| TRANSLATION_OK | 26 | 25 | 25 | 76 |
| BROKEN_BY_LAMBDA | n/a | n/a | n/a | – |
| FIXED_BY_LAMBDA | n/a | n/a | n/a | – |

Split by subset (01 margins):

| class | subset | n | mean EN m | mean AR m | NEAR_ZERO |
|---|---|---|---|---|---|
| ar_error_only | math | 9 | +0.76 | -0.25 | 8 |
| ar_error_only | code | 21 | +0.23 | -0.22 | 18 |
| en_error_only | math | 12 | -0.54 | +0.39 | 7 |
| en_error_only | code | 18 | -0.13 | +0.20 | 16 |
| both_wrong | math | 19 | -1.77 | -1.75 | 0 |
| both_wrong | code | 11 | -0.31 | -0.26 | 8 |

LENGTH criterion: I used LENGTH only for both_wrong math pairs where the rejected response is at least 2.7x longer, so the one feature that is the same in both languages, length, is the likely driver. Flip cases with large length ratios (for example 4783, 5056) are not labelled LENGTH, because the same ratio holds in the other language and that language got the pair right.

## Hypotheses

- **H1 (λ pulls the EN margin down toward AR): SUPPORTED, but the pull is symmetric.** On ar_error_only (EN right under 01), EN becomes wrong on 9/30 under 02 and 12/30 under 03, for example 4821 (+0.57 → +0.05 → -0.27), 4978 (+0.80 → +0.35 → -0.08), 4782 and 4502. AR is fixed on 14/13 of them. On en_error_only the mirror case happens: the correct AR margin is pulled down, with AR wrong on 10/30 (02) and 15/30 (03), for example 4749, 4846 and 4993. λ moves the correct language toward the wrong one in both directions. EN is not specifically targeted.
- **H2 (λ errors have near-zero margins): UNCLEAR / mixed.** For flipped pairs, λ errors are near zero (mean |m| on ar_error_only EN goes 0.39 → 0.26 → 0.19, for example 3724 and 4463). Even under 01, 49/60 flip errors are already NEAR_ZERO. Confident both_wrong math errors survive λ with |m| > 1 under 03, for example 4948 (-1.77/-1.98), 4984 (-1.47/-1.57) and 4695 (-1.52/-1.62). So λ shrinks margins but does not turn confident errors into near-ties.
- **H3 (errors come from missing task data, not language): SUPPORTED.** both_wrong (251) is the largest error class. Its math errors are confident and almost identical across languages (mean -1.77 EN vs -1.75 AR, for example 5013, 4893 and 4959). 00_en_only is also wrong on 26/30 of them in EN. In the code subsets the responses are byte-identical in EN and AR, and the model barely separates canonical from bug-injected code (|m| ≈ 0.1–0.3, for example 3826, 4041 and 4601). This points to the task type (verifying math answers, spotting one-token bugs), not to the language.
- **H4 (some flips are justified by bad translation): REFUTED for this group.** Only 1/30 AR-error flips is plausibly translation-related, and that case is weak: 4113 ("ahead" → "before" affects both codes equally). 4481 also has a mistranslation but its gold label is itself wrong. Several meaning-changing translations exist where AR is still right or both languages are wrong (3947, 4439, 4673, 4508, 4959, 4841). Code responses are not translated, so translation can only act through the prompt.
- **H5 (length drives decisions; EN/AR length differences change them): the EN/AR-difference part is REFUTED; the length preference is partly SUPPORTED for math.** The rejected/chosen length ratios are almost the same in EN and AR (4820: 5.61 vs 5.52; 5050: 2.95 vs 2.85; 4846: 2.62 vs 2.72), so length differences cannot explain flips, and code pairs have identical lengths. In both_wrong math the longer rejected response wins in 16/19 (4822, 4815, 4841). But the equal-length pairs 5013, 4946 and 4959 are equally confident errors, which points to a style preference (first-person step-by-step with "# Answer" vs a terse reference solution) more than raw length.
- **O3: consistent.** On these samples λ lowers EN accuracy where EN was right (30 → 21 → 18) and lowers AR where AR was right (30 → 20 → 15). It fixes few both_wrong pairs (4–5/30). Flips drop because the margins converge, not because errors get fixed.
- **O4: consistent.** Mean |m| on both_wrong goes 1.24/1.20 (01) → 0.76/0.83 (02) → 0.62/0.68 (03), about 2x smaller.
- **O6: not testable here** (no Chat Hard). For reference, Reasoning accuracy for 01 is about 77.7% EN and 72.9% AR.

## New observations

1. **Code flips are mostly sign noise.** HumanEvalPack responses are not translated (identical code in EN and AR), so a flip there means the model gives different margins to the same code under a translated prompt. 34/39 code flips have |m| < 0.5, and several are exactly 0.00 (3724, 4463, 4483). Code flip rates should be reported with a margin threshold, or separately from math.
2. **Adding Arabic data (00 → 01) also creates EN errors.** 00_en_only was right in EN on 13/30 en_error_only pairs, for example 5050 (+0.87 → -0.55), 4933 (+0.37 → -0.59), 3803, 3883 and 3947. On ar_error_only, 00 was wrong in EN on 11/30 that 01 gets right. So O2's flip reduction mixes real fixes with new EN regressions.
3. **Gold-label problems in HumanEvalPack (Rust):** 4481 (chosen solves a different task), 4483 (chosen also violates the spec) and 4428 (chosen misses the first-pair check).
4. **The translation pipeline corrupts code-like content in prompts.** It translates doctest strings and identifiers ("I" → "أنا" in 3947, 4439 and 4111; example sentences in 3835 and 4137; function names "derived" and "closer_integer" in 3754 and 4447). It also translates Asymptote code inside math solutions ("ارسم(", "زوج A,B,C؛" in 4817, 4959 and 4988). These rarely caused the flips here, but they make the AR test noisier.
5. **The most confident errors (|m| > 2.5) are all MATH-reference vs PRM800K-style pairs, and they are the same in both languages** (4948, 5013, 4984, 4959, 4695). 00_en_only shares them. This looks like a style prior inherited from UltraFeedback's GPT-4-style verbose answers, not an Arabic problem.
