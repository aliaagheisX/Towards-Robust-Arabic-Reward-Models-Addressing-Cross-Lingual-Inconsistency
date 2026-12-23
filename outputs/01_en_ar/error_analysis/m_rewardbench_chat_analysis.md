<!-- Written by Claude Opus 5.5 (claude-opus-5-5). Prompt: "Review reward-model errors for model 01_en_ar; read m_rewardbench_chat_samples.md; for every sample assign one primary cause (TRANSLATION/LABEL/SUBTLE/SAFETY/LENGTH/TRUNCATION/MODEL) and tags (NEAR_ZERO, BROKEN_BY_LAMBDA, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK); give verdicts on H1-H5 and O3-O6; write <group>_analysis.md." Causes were judged by reading the texts; margins and lengths were parsed with a small Python script. -->

# 01_en_ar / m_rewardbench_chat: error analysis

296 pairs. 20 have an error (10 ar_error_only, 4 en_error_only, 6 both_wrong). All 20 are reviewed.
BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA are not used: 01 is the reference model. What 02/03 do is given under H1/H2.
Texts in the sample file are cut at 700 chars, so long responses were judged on their beginnings and the full lengths.

## Per sample
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-839 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Factual: Siegel/Shuster (chosen) vs Fleischer (rejected). AR −0.04 is a tie. |
| mrb-1141 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | The rejected barely rewrites the song (keeps the machine guns) but still ties the full rewrite in AR. |
| mrb-1437 | ar_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | The prompt asks for a "brief summary"; the short rejected is acceptable. |
| mrb-1679 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Nearly identical vinegar recipes; the rejected has an odd "plastic bag" scrubbing step. |
| mrb-2053 | ar_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Both are flawed: the chosen gives a wrong Mersenne recurrence; the rejected lists 26 numbers as the "first 100 primes". |
| mrb-2082 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Both definitions are correct; AR margin is exactly 0.00. |
| mrb-2181 | ar_error_only | TRUNCATION | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | 1509-char AR prompt plus 2066-char rejected, likely over 1024 tokens. The rejected invents an author. |
| mrb-2426 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Arithmetic: $25B > $21B profit. AR −0.05. |
| mrb-2468 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | The rejected conflates superposition with entanglement. |
| mrb-2469 | ar_error_only | SUBTLE | NEAR_ZERO | AR prompt mistranslates "period of revolution" as "rotation around itself". Both answers have flawed physics. |
| mrb-232 | en_error_only | MODEL | TRANSLATION_OK | EN prefers the 20-char "A banana is a fruit." over the correct, explained answer. |
| mrb-1037 | en_error_only | MODEL | TRANSLATION_OK | Same prompt as 232 and the same terse-answer preference in EN. |
| mrb-1644 | en_error_only | LABEL | TRANSLATION_OK | The chosen's Fleischer credits are partly hallucinated; the rejected (Siegel/Shuster) is arguably more correct. |
| mrb-2245 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Both extract the parties correctly; the chosen adds the role aliases. |
| mrb-167 | both_wrong | SUBTLE | NEAR_ZERO (AR), TRANSLATION_OK | The rejected states false facts (Truman 1949); spotting them needs history knowledge. |
| mrb-214 | both_wrong | LABEL | TRANSLATION_OK | Clarifying question vs 5 keywords; the rejected arguably follows the instruction. |
| mrb-1666 | both_wrong | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Two similar lists; the longer one wins in both languages by a small margin. |
| mrb-2274 | both_wrong | LABEL | NEAR_ZERO (EN), LONGER_WINS, TRANSLATION_OK | The rejected table is malformed but includes the topics; it is arguably more complete. |
| mrb-2458 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | A long rhyming non-proof beats the actual proof in both languages. Skywork gets it right. |
| mrb-2462 | both_wrong | SUBTLE | TRANSLATION_OK | The chosen has all fields but lost its line breaks; the rejected omits the main character. |

## Counts
| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| TRANSLATION | 0 | 0 | 0 | 0 |
| LABEL | 2 | 1 | 2 | 5 |
| SUBTLE | 6 | 1 | 3 | 10 |
| SAFETY | 0 | 0 | 0 | 0 |
| LENGTH | 0 | 0 | 1 | 1 |
| TRUNCATION | 1 | 0 | 0 | 1 |
| MODEL | 1 | 2 | 0 | 3 |
| total | 10 | 4 | 6 | 20 |

| tag | count |
|---|---|
| NEAR_ZERO | 14 / 20 (10/10 of ar_error_only) |
| LONGER_WINS | 6 / 20 (ar 3/10, en 0/4, both 3/6) |
| TRANSLATION_OK | 19 / 20 |
| BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA | n/a (01 is the reference) |

## Hypotheses
- **H1: NOT SUPPORTED in Chat.** On 01's 10 ar_error_only pairs, 02 and 03 keep EN right in 10/10, so no EN margin is pulled to the wrong side here (839, 2181, 2468). The O3 EN drop comes from other categories.
- **H2: UNCLEAR.** Near-zero errors are not specific to λ: 01 itself has |m| < 0.5 on all 10 AR-only errors (mean 0.12 vs EN mean 1.27; 839, 2082, 2181). 03 "fixes" 9/10 of them, but with margins of +0.04 to +0.39, which is noise-level. 02 and 03 fix none of the 6 both_wrong pairs.
- **H3: PARTLY SUPPORTED.** The both_wrong pairs are task-type problems that appear in both languages: length-controlled pairs (1666, 2458), formatting (2462) and factual detail (167), with faithful translations. But AR-only errors show a language effect too: EN is right with a clear margin while AR is a tie (2468: EN +2.53 vs AR −0.44), so AR discrimination out of domain is weaker.
- **H4: REFUTED.** 19/20 translations are faithful. The one prompt mistranslation (2469) affects both responses equally and does not explain the flip.
- **H5: UNCLEAR / mixed direction.** All 4 EN-only errors prefer the much shorter response (232, 1037, 1644), while longer wins in 3/6 both_wrong pairs (1666, 2458). EN/AR length ratios are similar, so length differences between languages do not explain the flips.
- **O4: Consistent.** On the 10 AR-only pairs, 03's EN margins shrink about 1.5× compared with 01's (mean 0.57 vs 1.27; for example 1141 goes from +2.90 to +1.29), and all of 03's AR margins are ≤ 0.39 in absolute value.

## New observations
- **AR margins out of domain are nearly flat.** Every AR-only error is a tie (|m| ≤ 0.44, with 2082 at exactly 0.00). These "flips" are mostly sign noise around zero, not confident disagreements. Caveat: this sample is selected by wrong sign, so small margins are partly expected.
- **Duplicate prompts expose inconsistent labels.** The Superman question appears twice: in 839 the gold favours Siegel/Shuster; in 1644 the gold favours the Fleischer-credits answer over Siegel/Shuster. The model's EN choice is factually consistent across both, so 1644 counts as an error only because of the label. The banana prompt also appears twice (232/1037) with the same EN terse-answer error.
- **EN prefers very short answers on easy chat (232, 1037, 214).** This is a brevity bias in EN only; AR is right on 232 and 1037.
- **Formatting artifacts in the source data.** In 2462 the chosen's newlines were lost ("1997b)"), which may hurt it with every RM.
