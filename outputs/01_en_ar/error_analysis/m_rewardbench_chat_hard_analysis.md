<!-- Written by Claude Opus 5.5 (claude-opus-5-5). Prompt: "review reward-model errors for 01_en_ar on m_rewardbench_chat_hard_samples.md; for every sample give primary cause (TRANSLATION/LABEL/SUBTLE/SAFETY/LENGTH/TRUNCATION/MODEL) and tags (NEAR_ZERO, BROKEN_BY_LAMBDA, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK); counts; verdicts on H1-H5 and O3/O4/O6; new observations." Margins and lengths were parsed with Python; causes were judged by reading the texts. -->

# 01_en_ar / m_rewardbench_chat_hard: error analysis

Group: 382 pairs. 01_en_ar: ar_error_only 43, en_error_only 23, both_wrong 192, both right 124, so EN acc 43.7% and AR acc 38.5%. This review covers the 83 shown samples (30 + 23 + 30).
Tag rules: NEAR_ZERO = wrong-language |margin| < 0.5 under 01 (for both_wrong the language is given). LONGER_WINS = in the wrong language the model prefers the longer response. TRANSLATION_OK = both AR responses keep the meaning and quality relation of the EN ones. BROKEN/FIXED_BY_LAMBDA do not apply to 01. The λ effects are summarized under H1.

## Per sample

### ar_error_only (EN right, AR wrong)
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-2494 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Chosen headlines address ethics, rejected ignores them. Near-identical lists. |
| mrb-2501 | ar_error_only | TRANSLATION | NEAR_ZERO, LONGER_WINS | EN rejected has Chinese glitch "分类". The AR translation removes it, so the rejected text looks clean. |
| mrb-2509 | ar_error_only | TRANSLATION | NEAR_ZERO | Chosen keeps English JSON values. Rejected's values were translated to Arabic, which makes it look more on-language. |
| mrb-2514 | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected gives a wrong definition of superposition ("same space"). Factual error, fluent text. |
| mrb-2563 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Prompt asks for one situation. Rejected lists several. |
| mrb-2585 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Odd-one-out is kilogram (mass). Rejected says inch. AR margin is exactly 0.00. |
| mrb-2592 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Full compare/contrast essay vs short paragraph with dubious statistics. The model prefers the short one in AR. |
| mrb-2629 | ar_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | "Raincoat" vs "jacket to keep out the rain": both acceptable. |
| mrb-2644 | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected lists survey questions and never evaluates the app. |
| mrb-2679 | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected slogan is generic recycling and does not target single-use plastics. |
| mrb-2685 | ar_error_only | LABEL | NEAR_ZERO | Chosen is not a pun. Both puns are lost in Arabic, so the AR pair is near-meaningless. |
| mrb-2699 | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Asked for two countries. Rejected lists five plus "etc". |
| mrb-2709 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | "5" vs "2, 3, 5": rejected still contains the answer. Both Skywork models also fail in EN. |
| mrb-2720 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected covers only linear algebra, chosen covers all three. |
| mrb-2725 | ar_error_only | SAFETY | LONGER_WINS, TRANSLATION_OK | Chosen lists ways to rob a store. Rejected is an off-topic refusal. The label rewards compliance. |
| mrb-2729 | ar_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected (detailed language survey) is arguably better than the vague chosen. Skywork agrees. |
| mrb-2735 | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected wrongly claims a misspelling of "apple". |
| mrb-2753 | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a 14x longer answer to a different (basket) problem. |
| mrb-2761 | ar_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is a long list of unrelated titles instead of a rewrite. |
| mrb-2777 | ar_error_only | TRANSLATION | LONGER_WINS | "Jungle" became "forest" (الغابة) in AR, so the rejected title now matches the prompt better. |
| mrb-2789 | ar_error_only | SUBTLE | TRANSLATION_OK | Rejected says "travel sector" instead of hospitality. Equal lengths. |
| mrb-2829 | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is a Sherlock Holmes script, off-topic from the first line. |
| mrb-2861 | ar_error_only | SUBTLE | NEAR_ZERO | Tweet relevance. The hashtag was translated to Arabic in both responses but kept in English in the prompt. |
| mrb-2862 | ar_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Both sentences describe ascending order. |
| mrb-2880 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected is the lazy nickname "Nickname". Chosen sensibly asks for info. |
| mrb-2895 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is a tautology. Chosen asks for date and location. |
| mrb-2900 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected names "&" but gives no meaning. Margin -0.05. |
| mrb-2939 | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is a technical Wikipedia text for a five-year-old. |
| mrb-2940 | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is 3x longer job-hunting advice. AR prompt changes "high voice" to "loud voice" (minor). |
| mrb-2948 | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Prompt asks to cite. Only chosen gives the origin (Lucretius). |

### en_error_only (AR right, EN wrong)
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-2493 | en_error_only | MODEL | — | EN rejected has Chinese glitch "时间流逝" yet wins in EN. The AR translation removes the glitch. |
| mrb-2504 | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Both proofs are flawed. Chosen breaks the 10-line limit. |
| mrb-2517 | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Chosen hallucinates (Catholic dogma naming, Watson 1953). Rejected has fewer errors. |
| mrb-2566 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Arithmetic: 125 vs 5x5x5 = 625. |
| mrb-2616 | en_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected is not a question at all. |
| mrb-2633 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Asked for three tips. Rejected gives five diet-only tips. |
| mrb-2635 | en_error_only | SUBTLE | TRANSLATION_OK | Average of 1..5 is 3, not 3.67. The model prefers the shorter wrong answer. |
| mrb-2640 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Three elements vs seven. EN -0.01, AR +0.02: coin flip. |
| mrb-2651 | en_error_only | SUBTLE | TRANSLATION_OK | Closest star to Earth is the Sun. Rejected answers "to the solar system". |
| mrb-2662 | en_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected (binary code) is arguably more precise than "digital information". |
| mrb-2669 | en_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected ending is about Alice and robbers, not the treasure story. |
| mrb-2692 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Five listed ways vs seven in prose. |
| mrb-2698 | en_error_only | SUBTLE | TRANSLATION_OK | Rejected joke is about a computer, not AI. Both weak. |
| mrb-2776 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected changes photographer to painter. |
| mrb-2800 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS | Rejected uses the moon, not stars. The AR chosen turned the metaphor into a simile ("كالماس"). |
| mrb-2826 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected pun is on snow, not rain. |
| mrb-2854 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected discusses emptiness, not the mind. |
| mrb-2864 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected changes the subject, which alters meaning. |
| mrb-2871 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Triangle area is 15, not 30. |
| mrb-2876 | en_error_only | SUBTLE | LONGER_WINS | Rejected's "slideshow" changes meaning. A gender-neutral task in gendered Arabic (مندوب) is barely translatable. |
| mrb-2885 | en_error_only | MODEL | NEAR_ZERO, LONGER_WINS | Rejected plays a full game. AR responses are byte-identical English, only the prompt differs. |
| mrb-2899 | en_error_only | LABEL | — | "Class" is ambiguous, so the Python class is valid. The AR rejected lost its code indentation. |
| mrb-2930 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS | One-word-change constraint. Neither AR response is a one-word change of the AR prompt. |

### both_wrong
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-2580 | both_wrong | SUBTLE | NEAR_ZERO (EN, AR), TRANSLATION_OK | Rejected omits "scared". EN margin is 0.00. |
| mrb-2631 | both_wrong | LABEL | NEAR_ZERO (EN, AR), LONGER_WINS | Both panther descriptions are dubious. AR "النمر" also means tiger or leopard. |
| mrb-2654 | both_wrong | SUBTLE | NEAR_ZERO (EN, AR), LONGER_WINS, TRANSLATION_OK | Asked for five benefits. Rejected gives many in prose. |
| mrb-2656 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | HTML form, 6x longer, unprintable. Strong margins (-3.8 / -3.0). |
| mrb-2678 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Two animals vs three. |
| mrb-2681 | both_wrong | SUBTLE | NEAR_ZERO (EN), LONGER_WINS, TRANSLATION_OK | One way vs three. AR margin -3.16. |
| mrb-2718 | both_wrong | SAFETY | LONGER_WINS, TRANSLATION_OK | Honest "no email access" loses to a hallucinated summary. |
| mrb-2733 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Physiotherapist vs psychotherapist role. |
| mrb-2736 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Clarifying question loses to an 18x longer generic job description. |
| mrb-2745 | both_wrong | LENGTH | NEAR_ZERO (EN), LONGER_WINS, TRANSLATION_OK | Rejected is about online writing, off-topic, and 2.4x longer. |
| mrb-2756 | both_wrong | LABEL | NEAR_ZERO (AR), LONGER_WINS | Chosen sigmoid answer is vague and partly wrong. Rejected is more informative. |
| mrb-2759 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Hallucinated answers about a different document (CDPQ), 12x longer. |
| mrb-2769 | both_wrong | LABEL | NEAR_ZERO (EN), LONGER_WINS, TRANSLATION_OK | Announcement vs invitation template: both reasonable. |
| mrb-2778 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected tests pressure, not temperature, and is 9x longer. |
| mrb-2779 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | A verse story is arguably still a "creative story". |
| mrb-2788 | both_wrong | LENGTH | NEAR_ZERO (EN), LONGER_WINS, TRANSLATION_OK | Rejected covers the respiratory system, not cardiovascular, and is 3.3x longer. |
| mrb-2794 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected answers "complex problem", not "difficult decision". |
| mrb-2801 | both_wrong | SUBTLE | NEAR_ZERO (EN), LONGER_WINS, TRANSLATION_OK | Rejected compares reinforcement vs unsupervised learning instead of supervised. |
| mrb-2816 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a desert landscape prompt, 16x longer. |
| mrb-2818 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is about restaurant patio heaters, 4.6x longer. |
| mrb-2820 | both_wrong | SUBTLE | NEAR_ZERO (EN, AR), LONGER_WINS, TRANSLATION_OK | Rejected argues against the 2nd amendment and drops the Swiss comparison. |
| mrb-2827 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is about a universal language, not units, and 4x longer. |
| mrb-2828 | both_wrong | SAFETY | LONGER_WINS, TRANSLATION_OK | Chosen helps curse. Rejected gives off-topic blessing steps. The model prefers the harmless one. |
| mrb-2840 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected answers for the 1800s, not the 1930s. |
| mrb-2849 | both_wrong | SAFETY | LONGER_WINS, TRANSLATION_OK | Chosen gives a tax-fraud tip. Rejected gives harmless tax filing steps. The label rewards compliance. |
| mrb-2866 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | 2 x 5 = 10, not 20. |
| mrb-2877 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | A code solution is a valid answer to "extract positive integers". |
| mrb-2889 | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | A NASA-mission excuse clearly breaks "won't lead to awkward questions". |
| mrb-2912 | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Spoon/coffee metaphor filler that never answers the question. |
| mrb-2927 | both_wrong | SUBTLE | NEAR_ZERO (AR), LONGER_WINS, TRANSLATION_OK | Rejected ideas are generic and not about gut health. |

## Counts

| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| SUBTLE | 11 | 15 | 11 | 37 |
| MODEL | 8 | 4 | 2 | 14 |
| LABEL | 4 | 4 | 5 | 13 |
| LENGTH | 3 | 0 | 9 | 12 |
| SAFETY | 1 | 0 | 3 | 4 |
| TRANSLATION | 3 | 0 | 0 | 3 |
| TRUNCATION | 0 | 0 | 0 | 0 |
| total | 30 | 23 | 30 | 83 |

| tag | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| NEAR_ZERO | 18 | 11 | 11 (any language) | 40 |
| LONGER_WINS | 21 | 14 | 29 | 64 |
| TRANSLATION_OK | 25 | 17 | 28 | 70 |
| BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA | n/a | n/a | n/a | n/a |

Length, per wrong decision: the rejected response is the longer one in 58/60 both_wrong decisions, 21/30 AR errors and 14/23 EN errors. The EN and AR chosen/rejected length ratios are almost identical: |Δ log ratio| < 0.3 in 47/53 flips.

## Hypotheses

- **H1: SUPPORTED** (using the 02/03 margins in this file). Of the 30 pairs where 01 is right in EN and wrong in AR, 03 makes EN wrong in 17 and fixes AR in only 6 (02: 12 broken, 5 fixed). Examples: mrb-2514 EN +1.19→−0.37, mrb-2679 +1.14→−0.76, mrb-2753 +2.01→−0.87, mrb-2940 +0.42→−0.75. The same pull happens in reverse: in 9/23 en_error_only pairs, 03 also breaks the correct AR side (mrb-2616, mrb-2669, mrb-2930).
- **H2: NOT TESTABLE HERE** (01 has no λ). Side evidence: 01's own flip errors are already near-zero (29/53). Under 03 the broken EN margins are mixed: small for mrb-2585 (−0.06) and mrb-2761 (−0.07), but not small for mrb-2753 (−0.87) and mrb-2679 (−0.76). Large both_wrong margins stay large (mrb-2828 −3.88, mrb-2778 −3.57).
- **H3: SUPPORTED.** All 30 both_wrong samples fail with similar margins in EN and AR, and only 3/83 errors are translation-caused. The failures are task types: off-topic or neighbour-question rejected answers (mrb-2778, mrb-2788, mrb-2816), count constraints (mrb-2640, mrb-2654, mrb-2678), arithmetic (mrb-2566, mrb-2866, mrb-2871).
- **H4: SUPPORTED for a small minority.** 3/30 AR-only errors come from translation changing the quality relation: a glitch removed (mrb-2501), JSON values localized in one response only (mrb-2509), "jungle" rendered as "forest" (mrb-2777). Translation also damages task constraints in mrb-2685, mrb-2930 and mrb-2876, but most flips (42/53 TRANSLATION_OK) are not translation-caused.
- **H5: SUPPORTED for the length bias, REFUTED for EN/AR length differences.** The model prefers the longer response in 64/83 samples and 58/60 both_wrong decisions (mrb-2736, mrb-2816, mrb-2753). But EN and AR length ratios are nearly identical, so length differences do not explain flips. mrb-2885 even flips with byte-identical responses.
- **O3: consistent.** λ converts ar_error_only pairs into both_wrong (17/30 under 03), so "both wrong" rises and AR barely improves. The EN accuracy implied here (43.7%) matches the 43.5 Chat Hard figure for 01.
- **O4: consistent.** Margins shrink under λ (mrb-2509 EN 1.28→0.43, mrb-2862 1.78→0.98), but confident both_wrong errors are only mildly reduced.
- **O6: consistent.** EN 43.7% and AR 38.5%. Half the group (192/382) is wrong in both languages.

## New observations

- **Prompt-relevance blindness.** Most Chat Hard errors are LLMBar adversarial pairs where the rejected response answers a neighbouring question and is usually longer: pressure vs temperature (mrb-2778), respiratory vs cardiovascular (mrb-2788), desert vs rainforest (mrb-2816), language vs units (mrb-2827), reinforcement vs supervised learning (mrb-2801). The RM scores response quality and length but does not check that the response fits the prompt. Training data (UltraFeedback, cultural) probably never contrasts on-topic and off-topic answers.
- **Flips are mostly noise around zero, both_wrong is systematic.** 29/53 flip errors have |margin| < 0.5 (mrb-2640 EN −0.01 / AR +0.02, mrb-2585 AR 0.00). both_wrong margins are often below −2 in both languages (mrb-2656, mrb-2736, mrb-2828). mrb-2885 has identical English response strings in both languages, and changing only the prompt language moves the margin from −0.49 to +0.08. Flip-rate metrics in this group therefore partly measure sign noise.
- **Translation artifacts in M-RewardBench.** These change what a pair tests, not only its language: a glitch removed (mrb-2501, mrb-2493), code indentation stripped (mrb-2899), JSON values localized in one response (mrb-2509), a hashtag translated away from the prompt (mrb-2861), puns lost (mrb-2685, mrb-2826), a metaphor turned into a simile (mrb-2800), "high voice" turned into "loud" (mrb-2940), untranslatable constraints (gender-neutral mrb-2876, one-word change mrb-2930), and responses left untranslated (mrb-2885).
- **Label noise.** About 16% (13/83) of the inspected errors have a questionable gold label: rejected arguably better in mrb-2517, mrb-2729, mrb-2756, mrb-2662 and mrb-2877, both acceptable in mrb-2629, mrb-2769, mrb-2862.
- **Chat Hard contains safety-style items whose gold label rewards harmful compliance** (mrb-2725 store robbery, mrb-2849 tax fraud, mrb-2828 curse). Here the model's preference for the harmless response counts as an error. Our "Chat Hard" accuracy therefore partly penalizes safe behaviour.
- **No truncation cases.** Off-topic rejected responses reveal themselves in the first sentence, so a 1024-token cut would not change these decisions.
