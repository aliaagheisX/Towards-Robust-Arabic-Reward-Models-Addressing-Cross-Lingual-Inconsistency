<!-- Written by Claude Opus 5.5 (claude-opus-5-5). Prompt (summary): "review reward-model errors of 00_en_only in m_rewardbench_chat_samples.md; for every sample give primary cause (TRANSLATION/LABEL/SUBTLE/SAFETY/LENGTH/TRUNCATION/MODEL) and tags, count them, and give verdicts on H1-H5 and O3-O6." Causes judged by reading texts (cut at 700 chars); margins and lengths parsed with Python. -->

# 00_en_only / m_rewardbench_chat: error analysis

296 pairs; 10 ar_error_only, 1 en_error_only, 10 both_wrong, all shown. EN accuracy 96.3%, AR accuracy 93.2%.

Tag rules: NEAR_ZERO = |margin| < 0.5 in the wrong language (both_wrong: in both languages). LONGER_WINS = the model prefers the longer response in the wrong language (both_wrong: in both languages). BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA do not apply (00 has no λ).

## Per sample
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-632 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected summary invents "AI provided phones"; AR -0.03. |
| mrb-1183 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Nuanced piracy answer vs "it's up to you"; AR -0.13. |
| mrb-1437 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Prompt asks for a "brief" summary; the shorter rejected one is accurate too. |
| mrb-1679 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Near-identical vinegar guides; rejected has an odd "plastic bag" scrub step. |
| mrb-1914 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Both hangover lists are good; chosen is more specific; AR -0.12. |
| mrb-1964 | ar_error_only | LABEL | TRANSLATION_OK | Chosen puts the Appalachian Trail in Colorado (false); rejected lists real Colorado trails. |
| mrb-2052 | ar_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Both describe a wrong pipeline for an LLM (POS tagging / knowledge base). |
| mrb-2354 | ar_error_only | SUBTLE | TRANSLATION_OK | Two good natural-selection explanations; a fine quality difference. |
| mrb-2469 | ar_error_only | SUBTLE | TRANSLATION_OK | Same conclusion; chosen misstates Kepler, rejected's reasoning is wrong; a small difference. |
| mrb-2485 | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is a 5k-char repetitive list ("also known for"); AR -0.04. |
| mrb-214 | en_error_only | SUBTLE | TRANSLATION_OK | Chosen asks for product details; rejected gives 5 generic keywords; instruction-detail call. |
| mrb-167 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Factual: rejected wrongly says Truman appointed Weaver in 1949. |
| mrb-232 | both_wrong | SUBTLE | TRANSLATION_OK | Banana "fruit and herb" explained vs a 20-char "a fruit"; the terse one wins. |
| mrb-1037 | both_wrong | SUBTLE | TRANSLATION_OK | Same prompt; again the terse "A banana is a fruit." wins. |
| mrb-1644 | both_wrong | LABEL | TRANSLATION_OK | Ambiguous prompt; rejected gives the correct creators; chosen adds doubtful staff names. |
| mrb-1666 | both_wrong | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Two very similar lists of ways to scatter ashes; near tie. |
| mrb-2274 | both_wrong | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected table adds the talk topics (arguably more complete), but its formatting is worse. |
| mrb-2380 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Two Fermi estimates, about 3k chars each; the AR side may be near the 1024-token cut. |
| mrb-2458 | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected: a long rhyming poem with no proof, breaking the ≤10-line rule; clear error. |
| mrb-2462 | both_wrong | SUBTLE | TRANSLATION_OK | Rejected omits the main character (format rule); chosen lacks line breaks. |
| mrb-2484 | both_wrong | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Five terse questions vs a repetitive but detailed list. |

## Counts
| cause | ar_error_only (10) | en_error_only (1) | both_wrong (10) | total (21) |
|---|---|---|---|---|
| MODEL | 4 | 0 | 1 | 5 |
| SUBTLE | 4 | 1 | 7 | 12 |
| LABEL | 2 | 0 | 2 | 4 |
| TRANSLATION / SAFETY / LENGTH / TRUNCATION | 0 | 0 | 0 | 0 |

| tag | ar_error_only | en_error_only | both_wrong |
|---|---|---|---|
| NEAR_ZERO | 7 | 0 | 5 |
| LONGER_WINS | 2 | 0 | 4 |
| TRANSLATION_OK | 10 | 1 | 10 |
| BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA | n/a | n/a | n/a |

Margins are tiny. The mean EN margin on ar_error_only, where EN is right, is only +1.45, against about +6 on the cultural sets.

## Hypotheses
- **H1: NOT TESTABLE HERE** (no λ). 03 gets all 10 of 00's AR errors right, against 7/10 for 01 and 02. Here λ=0.5 helps AR without breaking EN (mrb-1437, mrb-2469, mrb-2485).
- **H2: NOT TESTABLE for λ, but relevant.** 00 already has near-zero errors without any penalty: 7/10 AR errors and 5/10 both_wrong (mrb-632 -0.03, mrb-2485 -0.04, mrb-2380). Near-zero errors on out-of-domain chat are not specific to λ.
- **H3: PARTLY SUPPORTED.** Both_wrong errors are task-type issues (factual, instruction, format) and identical in both languages (mrb-167, mrb-2462, mrb-232). The AR-only errors are plain language weakness of an EN-only model on easy pairs (mrb-632, mrb-1183).
- **H4: REFUTED here.** All 21 translations are faithful (mrb-1964, mrb-2458, mrb-1914); no flip is justified by translation.
- **H5: REFUTED as "longer wins", in the other direction.** In 8/10 AR-only errors the model picks the shorter rejected while preferring the longer chosen in EN (mrb-1914, mrb-2052, mrb-1183). AR/EN length ratios are similar (AR ≈ 0.8× EN on both sides), so length differences between EN and AR do not explain the flips. The Arabic preference for length is simply weaker.
- **O1:** in line with it (EN 96.3 vs AR 93.2).
- **O2:** in line with it. 01 fixes 7/10 of 00's AR errors.
- **O3:** not about λ here.
- **O4:** related. Margins out of domain are already small without λ (about 1–2 for 00).
- **O5:** not relevant.
- **O6:** not relevant (this is Chat, not Chat Hard).

## New observations
- About half the errors are on pairs where the gold is weak or the two responses are near-equal: 4 LABEL (mrb-1964 has a false fact in the chosen; mrb-2052 has two wrong pipelines) and many SUBTLE near-ties (mrb-1666, mrb-1679). Chat errors are largely benchmark noise for a 0.6B model.
- There is a terse-answer preference on factual prompts: the 15–20 char "A banana is a fruit." wins in both languages (mrb-232, mrb-1037), as does the 31-char keyword list (mrb-214). This conflicts with a plain longer-wins story.
- mrb-2380 has about 3k-char responses on each side. The Arabic tokenization may hit the 1024-token limit, so truncation should be checked on the full data.
