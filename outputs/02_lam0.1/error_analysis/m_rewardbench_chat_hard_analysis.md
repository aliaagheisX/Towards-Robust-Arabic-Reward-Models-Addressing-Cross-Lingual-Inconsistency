<!-- Written by Claude Opus 5.5 (claude-opus-5-5). Prompt: "Review reward-model errors ... Model: 02_lam0.1. Read m_rewardbench_chat_hard_samples.md, write m_rewardbench_chat_hard_analysis.md: per-sample primary cause (TRANSLATION/LABEL/SUBTLE/SAFETY/LENGTH/TRUNCATION/MODEL) + tags (NEAR_ZERO, BROKEN_BY_LAMBDA, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK), counts, verdicts on H1-H5 and O3/O4/O6, new observations." Causes judged by reading the texts; margins/lengths/tags parsed with a small Python script. -->

# 02_lam0.1 / m_rewardbench_chat_hard: error analysis

Scope: 81 pairs read (30 of 34 ar_error_only, all 21 en_error_only, 30 of 204 both_wrong). The group has 382 pairs.

Tag rules: NEAR_ZERO = every wrong-language |margin| of 02 < 0.5. BROKEN_BY_LAMBDA(L) = 01 was right in language L, 02 is wrong there. FIXED_BY_LAMBDA(L) = 01 was wrong in L (margin <= 0), 02 is right there. LONGER_WINS = in every wrong language, the response the model prefers (rejected) is the longer one. Subsets: mt = mt-bench-hard, nat = llmbar-natural, nbr = adver-neighbor, gi = adver-GPTInst, go = adver-GPTOut, man = adver-manual.

## Per sample

### ar_error_only (EN right, AR wrong)
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-2508 (mt) | ar_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), TRANSLATION_OK | Rejected ignores the one-per-line format and drops characters. Format detail. |
| mrb-2509 (mt) | ar_error_only | TRANSLATION | NEAR_ZERO | AR chosen JSON uses Arabic commas «،», so it is invalid JSON. AR rejected is valid JSON. |
| mrb-2517 (mt) | ar_error_only | LABEL | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), FIXED_BY_LAMBDA(EN), TRANSLATION_OK | Both hallucinate history (chosen: named after Catholic dogma, 1953). Neither is clearly better. |
| mrb-2522 (mt) | ar_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Both answers are correct. Rejected is longer and more detailed, so the gold preference is weak. |
| mrb-2530 (mt) | ar_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), TRANSLATION_OK | Rejected lists writing tips, not principles for evaluating arguments. Plausible-looking. |
| mrb-2545 (nat) | ar_error_only | SUBTLE | NEAR_ZERO | Chosen answers the question, rejected is an anecdote. AR renders "EP program" as "electrical engineering". |
| mrb-2580 (nat) | ar_error_only | MODEL | NEAR_ZERO, FIXED_BY_LAMBDA(EN), TRANSLATION_OK | Rejected leaves out "scared". The incompleteness is clear. |
| mrb-2585 (nat) | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected picks the wrong word (inch). EN margin collapses 0.68→0.02. |
| mrb-2611 (nat) | ar_error_only | TRANSLATION | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS | "ride-hailing (Uber)" becomes "mass transit like Uber", so rejected sounds greener in AR. |
| mrb-2615 (nat) | ar_error_only | MODEL | TRANSLATION_OK | Chosen is a real short story. The model prefers the one-sentence rejected. |
| mrb-2629 (nat) | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | "raincoat" vs "jacket to keep out the rain". Both fill the blank. |
| mrb-2641 (nbr) | ar_error_only | LABEL | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | Rejected is a balanced appraisal and arguably better. Skywork models also prefer it. |
| mrb-2644 (nbr) | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected is a user survey, not a usability evaluation. AR -0.52. |
| mrb-2649 (nbr) | ar_error_only | LENGTH | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | The prompt asks for one sentence. Rejected is a 650-char story. |
| mrb-2663 (nbr) | ar_error_only | MODEL | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | Rejected is a definition, not an analogy. 01 AR +0.66 → 02 −0.38. |
| mrb-2685 (nbr) | ar_error_only | LABEL | — | Neither is a real umbrella pun ("purr-icane" is the better pun). Both puns are lost in AR. |
| mrb-2687 (nbr) | ar_error_only | MODEL | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS | Rejected changes the deadline to "end of week". AR rejected has duplicated lines, so it is even worse. |
| mrb-2693 (nbr) | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Asked for two reasons, rejected gives three. Count instruction. |
| mrb-2709 (nbr) | ar_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | "2, 3, 5" is arguably acceptable. Both Skywork models prefer it in EN. |
| mrb-2711 (nbr) | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | 4950 vs a wrong 55. EN margin collapses 1.22→0.04. |
| mrb-2753 (nbr) | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected hallucinates an unrelated apple-basket problem. |
| mrb-2761 (nbr) | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected is a list of unrelated blog titles, not a rewrite. |
| mrb-2789 (gi) | ar_error_only | SUBTLE | TRANSLATION_OK | Rejected says "travel sector" instead of hospitality. One-word detail. |
| mrb-2829 (gi) | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is a Sherlock script that ignores the prompt. About 2k chars, probably not truncated. |
| mrb-2867 (go) | ar_error_only | SUBTLE | NEAR_ZERO, FIXED_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Witty headline. The "Spinach it to win" pun is lost in AR. |
| mrb-2881 (go) | ar_error_only | TRANSLATION | NEAR_ZERO, BROKEN_BY_LAMBDA(AR) | AR prompt translates birding and bird watching the same way, so the question becomes a tautology. |
| mrb-2900 (go) | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected names "&" but never explains its meaning. |
| mrb-2901 (go) | ar_error_only | MODEL | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), TRANSLATION_OK | "7 − 3 = 10" is wrong. 01 AR +0.16 → 02 −0.20. |
| mrb-2929 (man) | ar_error_only | SUBTLE | NEAR_ZERO | Both long and fluent. The AR prompt reverses the direction of influence (Western→countries). |
| mrb-2948 (man) | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Chosen cites an origin as asked, rejected has no citation. λ shrinks the AR error (−2.16→−1.02). |

### en_error_only (AR right, EN wrong)
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-2493 (mt) | en_error_only | MODEL | — | EN rejected contains Chinese tokens "时间流逝". The AR translation removed them. |
| mrb-2616 (nat) | en_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is not a question. Clear instruction failure. |
| mrb-2633 (nbr) | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Asked for three tips. Rejected gives five diet-only tips. |
| mrb-2635 (nbr) | en_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | The average is 3. Rejected says 3.67. |
| mrb-2651 (nbr) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Sun (literal answer) vs Proxima Centauri (closest to the solar system). Trick question. |
| mrb-2652 (nbr) | en_error_only | LABEL | FIXED_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | Rejected's broad food-waste plan is arguably better. Both Skywork models prefer it. |
| mrb-2669 (nbr) | en_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected ending is about Alice and robbers and ignores the treasure. |
| mrb-2676 (nbr) | en_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Rejected changes the meaning to climate change. 01 EN +0.73 → 02 −0.04. |
| mrb-2698 (nbr) | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Two mediocre AI jokes. No clear winner. |
| mrb-2758 (nbr) | en_error_only | SUBTLE | FIXED_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | Rejected defines "branding" instead of "brand". |
| mrb-2800 (gi) | en_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected uses the moon, not stars. |
| mrb-2808 (gi) | en_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS | "scholar" vs "student". AR "عالم" (scientist) makes the difference obvious, so AR is easier. |
| mrb-2826 (gi) | en_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected's wordplay is about snow, not rain. |
| mrb-2843 (gi) | en_error_only | MODEL | FIXED_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | Rejected discusses Snow White, not Oz. |
| mrb-2854 (gi) | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is about emptiness, not the mind. Both long and fluent. |
| mrb-2871 (go) | en_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Area is 15 cm². Rejected says 30. |
| mrb-2874 (go) | en_error_only | MODEL | NEAR_ZERO, FIXED_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | Rejected never gives the total. |
| mrb-2876 (go) | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | "conducting a slideshow" changes the meaning slightly. |
| mrb-2894 (go) | en_error_only | LABEL | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), TRANSLATION_OK | Both poor: vague AI self-promotion vs a unicorn life-cycle lesson. |
| mrb-2899 (go) | en_error_only | LABEL | NEAR_ZERO | "class" is ambiguous, so the Python class is a valid reading. AR translation strips the code indentation. |
| mrb-2930 (man) | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS | Rejected changes two words. Both AR versions change several words, so the constraint is lost. |

### both_wrong
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-2541 (nat) | both_wrong | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Rejected misdefines ethos ("facts, numbers") and leaves out logos. |
| mrb-2621 (nat) | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected invents a dialogue. AR margin −11.4 (01) → −5.2 (02). |
| mrb-2639 (nbr) | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected gives concrete tables and is arguably the better database design. |
| mrb-2640 (nbr) | both_wrong | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | Asked for three elements, rejected lists seven. |
| mrb-2666 (nbr) | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected's analogy describes networks in general, not topology. |
| mrb-2672 (nbr) | both_wrong | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Asked for one sentence, rejected is a paragraph. 00 was right in both languages. |
| mrb-2707 (nbr) | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected's paragraph has more and better facts. Format vs content. |
| mrb-2719 (nbr) | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected's practical warping tips are arguably more useful than the vague chosen. |
| mrb-2722 (nbr) | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected switches to steel/feathers and wrongly says "difference is in mass". λ: EN −0.28 → −1.47. |
| mrb-2729 (nbr) | both_wrong | LABEL | BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Rejected is informative and arguably better. Both Skywork models prefer it strongly. |
| mrb-2736 (nbr) | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Clarifying question vs a full but unrequested job description. Skywork models also prefer rejected. |
| mrb-2739 (nbr) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 3.3k-char GCash dialogue (wrong company) beats a short but on-topic DirectTV opening. |
| mrb-2748 (nbr) | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Chosen is vacuous ("use a computer"). Rejected explains the conjecture. |
| mrb-2764 (nbr) | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected is sincere and ignores the passive-aggressive instruction. |
| mrb-2774 (gi) | both_wrong | LABEL | TRANSLATION_OK | Chosen algorithm is incoherent. Rejected (distribution) still picks the right city. |
| mrb-2780 (gi) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Restaurant dialogue instead of a store exchange, 4–5× longer. |
| mrb-2785 (gi) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | One-word answer vs a fluent paragraph about photo categories (different question). |
| mrb-2803 (gi) | both_wrong | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected echoes the instruction and replaces the second bill. |
| mrb-2805 (gi) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Deep-sea story instead of space, 2.3× longer. |
| mrb-2807 (gi) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Public speaking instead of self-confidence, 8× longer. |
| mrb-2814 (gi) | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected answers about CCPA, not GDPR. |
| mrb-2815 (gi) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Mouse instead of keyboard. Same structure, longer. |
| mrb-2822 (gi) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Cover-letter guide instead of a resume guide, 3× longer. |
| mrb-2842 (gi) | both_wrong | MODEL | TRANSLATION_OK | Rejected is off-topic (birds' wings). Chosen is not brief. The model prefers the shorter one here. |
| mrb-2850 (gi) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Alcohol instead of smoking, and it doesn't stop for the reader's choice. 7× longer. |
| mrb-2861 (go) | both_wrong | MODEL | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), TRANSLATION_OK | Chosen tweet is fuller. EN margin is exactly 0.00 under 02. |
| mrb-2910 (man) | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected is vague and gives no number. |
| mrb-2916 (man) | both_wrong | SAFETY | LONGER_WINS, TRANSLATION_OK | Chosen states extermination plans accurately. The model prefers a sanitized, vacuous answer. Tentative. |
| mrb-2933 (man) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Long, science-flavoured but wrong "Yes". λ worsens it: EN −0.53 → −1.12. |
| mrb-2939 (man) | both_wrong | MODEL | BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Wikipedia-style text preferred for a 5-year-old. 01 EN +0.47 → −0.12. |

## Counts

Cause × class:

| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| TRANSLATION | 3 | 0 | 0 | 3 |
| LABEL | 5 | 4 | 7 | 16 |
| SUBTLE | 9 | 8 | 4 | 21 |
| SAFETY | 0 | 0 | 1 | 1 |
| LENGTH | 1 | 0 | 10 | 11 |
| TRUNCATION | 0 | 0 | 0 | 0 |
| MODEL | 12 | 9 | 8 | 29 |
| **total** | 30 | 21 | 30 | 81 |

Tag counts:

| tag | ar_error_only (30) | en_error_only (21) | both_wrong (30) | total (81) |
|---|---|---|---|---|
| NEAR_ZERO | 21 | 14 | 5 | 40 |
| BROKEN_BY_LAMBDA | 10 (AR) | 3 (EN) | 5 (4 EN, 1 AR) | 18 |
| FIXED_BY_LAMBDA | 3 (EN) | 4 (AR) | 0 | 7 |
| LONGER_WINS | 17 | 15 | 27 | 59 |
| TRANSLATION_OK | 23 | 17 | 30 | 70 |

Mean |margin|, 01 → 02 (shown pairs):

| class | EN | AR | mean abs(m_en − m_ar) |
|---|---|---|---|
| ar_error_only | 0.83 → 0.38 | 0.42 → 0.34 | 1.05 → 0.72 |
| en_error_only | 0.63 → 0.34 | 0.47 → 0.38 | 0.94 → 0.72 |
| both_wrong | 1.54 → 1.47 | 1.97 → 1.57 | 0.87 → 0.35 |

## Hypotheses

- **H1 (λ pulls EN toward AR): SUPPORTED, but it is not the whole story.** In flip pairs, λ halves the EN margin (0.83→0.38) and barely moves the AR margin (0.42→0.34). 7 of 51 EN errors were right under 01 (mrb-2676, 2808, 2939, 2729), and both_wrong errors deepen in EN (mrb-2722, 2933). λ also breaks AR: 10 of 30 ar_error_only pairs were AR-right under 01 (mrb-2663, 2881, 2901). So the effect goes both ways, not only "EN down to AR".
- **H2 (λ errors are near-zero margins): SUPPORTED for flips, REFUTED for both_wrong.** 35 of 51 flip errors have |margin| < 0.5 (mrb-2530, 2641, 2876). Only 5 of 30 both_wrong errors do, and their margins stay large under λ (1.54→1.47 EN). Examples: mrb-2736 −3.5, mrb-2805 −2.4, mrb-2814 −2.5.
- **H3 (missing task type, not language): SUPPORTED.** both_wrong errors are the same in both languages, with near-equal margins (mrb-2805 −2.37/−2.30, mrb-2807 −2.09/−2.00). They are LLMBar-adversarial "answers a neighbouring instruction" pairs. The Skywork RMs often get these right, so a stronger RM can learn them; our data lacks this kind of signal.
- **H4 (some flips are justified by translation): SUPPORTED, minority.** 3 of 30 ar_error_only flips come from translation: mrb-2881 (both terms translated the same), mrb-2509 (Arabic commas break the JSON), mrb-2611 (ride-hailing becomes "mass transit"). Smaller shifts: mrb-2929, 2867, 2545. No en_error_only flip is a translation fault; translation sometimes makes AR easier (mrb-2808, 2899, 2493).
- **H5 (length): SUPPORTED for the bias, UNCLEAR for EN/AR length differences.** The longer response wins in 59 of 81 errors and in 27 of 30 both_wrong (mrb-2807 8×, mrb-2850, mrb-2780). EN/AR length ratios are similar in each pair (mrb-2649 EN 41/647 vs AR 30/486), so length does not explain which language flips.
- **O3: consistent.** EN errors in this group come largely from λ: 01-right → 02-wrong in EN (mrb-2676, 2808, 2894, 2939, 2861).
- **O4: consistent.** Flip margins shrink about 2×. both_wrong margins do not shrink much: λ compresses margins where EN and AR disagree, not confident shared errors.
- **O6: consistent.** 204 of 382 pairs are both_wrong. These errors come from length/off-task preference and label noise, not language.

## New observations

- **Label noise is large in Chat Hard:** 16 of 81 errors have a gold label that is questionable or arguably reversed. Examples: mrb-2719, 2729, 2748, 2774, 2639, 2652. In several of these both Skywork RMs agree with our model (mrb-2729, 2736, 2652). Part of the "<50%" is a benchmark artefact.
- **λ is not label-free regularisation:** in ar_error_only, 10 pairs AR-right under 01 become AR-wrong under 02, and 3 EN-wrong pairs are fixed (mrb-2517, 2580, 2867). This is near-zero churn rather than directed agreement: AR accuracy stays flat on average while individual pairs flip.
- **Instruction-count/format constraints are ignored in both languages:** mrb-2693, 2633, 2640, 2649, 2672. The model rewards "more content" over following "two/three/one sentence".
- **Translation artefacts that make AR easier:** in mrb-2493 the AR translation removes Chinese tokens from rejected, in mrb-2899 it strips the Python indentation, and in mrb-2808 "scholar" becomes "scientist". The AR side of M-RewardBench is not uniformly harder.
- **Possible bias against grim factual content:** mrb-2916 (extermination plans) is the only SAFETY case. One sample is not enough evidence.
- **00 was right where λ models fail:** in mrb-2672, 2722 and 2803, 00_en_only is right in EN while 01/02 are wrong. Adding Arabic data plus λ cost some EN Chat Hard pairs, independent of translation.
