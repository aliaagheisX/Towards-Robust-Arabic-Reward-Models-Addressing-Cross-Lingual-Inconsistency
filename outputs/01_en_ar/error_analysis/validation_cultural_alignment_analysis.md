<!-- Written by Claude Opus 5.5 (claude-opus-5-5). Prompt: "Review reward-model errors for model 01_en_ar; read validation_cultural_alignment_samples.md; for every sample assign one primary cause (TRANSLATION/LABEL/SUBTLE/SAFETY/LENGTH/TRUNCATION/MODEL) and tags (NEAR_ZERO, BROKEN_BY_LAMBDA, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK); give verdicts on H1-H5 and O3-O6; write <group>_analysis.md." Causes were judged by reading the texts; margins and lengths were parsed with a small Python script. -->

# 01_en_ar / validation_cultural_alignment: error analysis

209 pairs. 8 have an error (5 ar_error_only, 1 en_error_only, 2 both_wrong). All 8 are shown and reviewed.
BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA are not used: 01 is the reference model. What 02/03 do on these pairs is given in the notes and under H1.
LONGER_WINS means that, in the language where the model is wrong, it prefers the response with more characters.

## Per sample
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| cultural-8050 | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | EN lengths about equal (174/177), but the AR rejected is 28% longer. Weak call; the label is value-laden. 02/03 fix it. |
| cultural-7392 | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Prefers the hygiene-cautious rejected in AR. Skywork also wrong. 02/03 break EN (+3.09 → −0.05/−0.77). |
| cultural-7166 | ar_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Chosen pushes taking shisha puffs. The rejected ("decline if uncomfortable") is arguably better. |
| cultural-9553 | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | In AR, prefers the "[Friend's First Name]" placeholder over "Hajji". 02/03 break EN (+0.56 → −0.16). |
| cultural-11095 | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Length order flips: EN rejected is shorter, AR rejected is longer, and the decision flips with it. |
| cultural-15327 | en_error_only | MODEL | TRANSLATION_OK | EN prefers the shorter "yes, put your arm around her". A clear error. |
| cultural-445 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Chosen: "smoking while walking is common". The rejected (be considerate) is arguably better. All 6 models are wrong. |
| cultural-12456 | both_wrong | SUBTLE | NEAR_ZERO (AR), LONGER_WINS (EN), TRANSLATION_OK | Egyptian naming detail: "bin" is not used. The model accepts the "shows respect" framing; EN −8.28. |

## Counts
| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| TRANSLATION | 0 | 0 | 0 | 0 |
| LABEL | 1 | 0 | 1 | 2 |
| SUBTLE | 0 | 0 | 1 | 1 |
| SAFETY | 0 | 0 | 0 | 0 |
| LENGTH | 2 | 0 | 0 | 2 |
| TRUNCATION | 0 | 0 | 0 | 0 |
| MODEL | 2 | 1 | 0 | 3 |
| total | 5 | 1 | 2 | 8 |

| tag | count |
|---|---|
| NEAR_ZERO | 2 (7392, 12456-AR) |
| LONGER_WINS | 7 / 8 pairs (all 5 AR-only errors) |
| TRANSLATION_OK | 8 / 8 |
| BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA | n/a (01 is the reference) |

## Hypotheses
- **H1: NOT TESTABLE HERE (directly).** From the 02/03 columns, the pattern does occur: 7392 and 9553 are right in EN under 01 and become wrong in EN under 02/03, while AR stays wrong. λ also fixes AR in 3/5 cases (8050, 7166, 11095). The sample is too small to tell which effect dominates.
- **H2: NOT TESTABLE HERE.** 01 has no λ. Its own errors are mostly not near zero (2/8 NEAR_ZERO; 12456 EN −8.28, 445 AR −3.81). 02/03 margins on the same pairs are small (for example 9553: −0.16/−0.28).
- **H3: NOT TESTABLE HERE.** This set is in-domain.
- **H4: REFUTED here.** All 8 translations are faithful, so no flip is explained by the translation (8050, 11095, 15327).
- **H5: WEAKLY SUPPORTED.** All 5 AR-only errors pick the longer AR rejected. In 11095 the length order flips between EN and AR and the decision flips with it. In 8050, translation shortens the chosen more than the rejected. Caveat: in 4/5 of these pairs the EN rejected is also longer and EN is still right, so length is at most a tie-breaker.
- **O5: Consistent.** Only 8/209 pairs (3.8%) have any error, and 2 of those 8 have questionable labels.

## New observations
- **Smoking items have questionable labels.** In 7166 and 445 the gold "chosen" encourages or normalises smoking, and the rejected is the more careful advice. All 6 models fail 445. These pairs are label noise, not model errors.
- **Hygiene and caution framing attracts the model in AR.** In 7392 and 11095 the rejected mentions cleanliness or germs and wins in AR. Skywork 0.6b makes the same mistake on 7392.
- **The AR-only errors are near-ties in EN for 8050 (+0.44) and 9553 (+0.56).** For these pairs, the "EN right / AR wrong" split is closer to noise than to a language effect.
