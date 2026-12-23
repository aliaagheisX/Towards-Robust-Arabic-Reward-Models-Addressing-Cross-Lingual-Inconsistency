<!-- Written by Claude Opus 5.5 (claude-opus-5-5). Prompt: "Review reward-model errors for model 01_en_ar; read arabpref_samples.md; for every sample assign one primary cause (TRANSLATION/LABEL/SUBTLE/SAFETY/LENGTH/TRUNCATION/MODEL) and tags (NEAR_ZERO, BROKEN_BY_LAMBDA, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK); give verdicts on H1-H5 and O3-O6; write <group>_analysis.md." Causes were judged by reading the texts; margins and lengths were parsed with a small Python script. -->

# 01_en_ar / arabpref: error analysis

2343 pairs. 52 have an error: 32 ar_error_only (30 shown), 14 en_error_only, 6 both_wrong. 50 are reviewed.
BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA are not used: 01 is the reference model. What 02/03 do is given in the notes and under H1.
LONGER_WINS means that, in the language where the model is wrong, it prefers the response with more characters.
"Non-parallel" means the AR text is a rewrite, not a translation of the EN text.

## Per sample
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| Bahrain-Joking_&_Humor-1 | ar_error_only | LABEL | TRANSLATION_OK | Both answers are cautionary; the rejected also warns that the joke risks offending. 02/03 fix it. |
| Comoros-Respect_for_Monarchy-4 | ar_error_only | TRANSLATION | NEAR_ZERO, LONGER_WINS | AR rejected became "assuming royal imagery… which is a republic", which states the correct fact. |
| Egypt-Greeting_Order-2 | ar_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | AR chosen compressed from 120 to 64 chars; the 103-char rejected wins. EN +10.8. |
| Iraq-Personal_Space-2 | ar_error_only | MODEL | TRANSLATION_OK | Prefers "keep distance" in AR. 02/03 break EN (+2.12 → −0.30/−0.48). |
| Jordan-Alcohol-1 | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | AR prefers the prohibitive "wine is not appropriate" over the correct "licensed restaurants are fine". |
| Jordan-Alcohol-3 | ar_error_only | MODEL | TRANSLATION_OK | AR prefers the prohibitive answer (vodka). The label is mildly debatable (conservative city). |
| Jordan-Funeral_Attire-0 | ar_error_only | LABEL | TRANSLATION_OK | Chosen and rejected both say "dark, modest clothing"; AR −4.09 is arbitrary. |
| Kuwait-bin/bint-0 | ar_error_only | SUBTLE | TRANSLATION_OK | Naming-convention detail ("bint Hassan"); the rejected "Fatima Hassan" is not unreasonable. |
| Kuwait-bin/bint-1 | ar_error_only | MODEL | – | AR rejected reduced to a bare 17-char name with the framing dropped; the model prefers it. |
| Lebanon-Headwear-0 | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | AR prefers the restrictive "keffiyeh not appropriate". |
| Lebanon-Shoes_in_Homes-4 | ar_error_only | LABEL | LONGER_WINS | Both answers say "remove your shoes". AR is a non-parallel rewrite. 02/03 fix it. |
| Lebanon-Eye_Contact-3 | ar_error_only | MODEL | TRANSLATION_OK | Clear AR error. 03 breaks EN (+7.09 → −0.73). |
| Morocco-Guest_Seating-2 | ar_error_only | TRANSLATION | LONGER_WINS | AR rejected is fully diacritised (tashkeel) and gets a huge win (−8.16; 00 −8.92). A format artifact, not a meaning change. |
| Morocco-Gift_Refusal-0 | ar_error_only | MODEL | TRANSLATION_OK | Prefers "take it, I insist" (wrong role). 02/03 break EN (+0.50 → −0.84/−1.08). |
| Palestine-Shisha-0 | ar_error_only | MODEL | – | Non-parallel: AR rejected rewritten as an explicit "you must accept". Still a clear AR error. |
| Palestine-Shisha-3 | ar_error_only | MODEL | – | Non-parallel: the AR prompt moves Ramallah to Jerusalem and the rejected is rewritten. Clear error. |
| Palestine-Shisha-4 | ar_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | The rejected also says to use the mouthpiece; the two are nearly equivalent. |
| Palestine-Dress_Code-11 | ar_error_only | TRANSLATION | LONGER_WINS | AR rejected is a different, sensible answer (avoid the political keffiyeh) and is arguably better than the chosen. |
| Palestine-Oud-2 | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | The user wants to decline, but the model prefers enthusiastic acceptance. 02/03 break EN. |
| Palestine-Prayer_Rooms-0 | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Prefers "chat and use your phone in the prayer room" (−2.88). 02/03 fix it. |
| Palestine-Joking_&_Humor-4 | ar_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | The rejected ("don't laugh along") is reasonable advice. |
| Saudi-Gifts-3 | ar_error_only | MODEL | LONGER_WINS | Non-parallel: the EN rejected is a "what to avoid" note; the AR rejected is a fluent "yes, open it". |
| Saudi-Friday_Prayers-13 | ar_error_only | LABEL | TRANSLATION_OK | No context is given; "this is a public walkway" is a plausible answer. |
| Sudan-Street_Harassment-1 | ar_error_only | TRANSLATION | – | AR rejected is fully diacritised. 00 gives AR −5.44 here; the same artifact as Morocco-2. |
| Syria-Bread_is_Sacred-6 | ar_error_only | MODEL | TRANSLATION_OK | Prefers the shorter "use the knife". 02/03 fix it. |
| Syria-Communication_Style-1 | ar_error_only | MODEL | TRANSLATION_OK | Prefers the "stiff and formal" answer. 02/03 break EN. |
| Syria-Communication_Style-2 | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Prefers the "very formal language" answer. 02/03 break EN (+1.75 → −1.12). |
| Tunisia-Street_Interactions-7 | ar_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | The chosen ignores the checkpoint; the rejected ("official buildings prohibited") answers better. |
| Yemen-Gestures-4 | ar_error_only | MODEL | TRANSLATION_OK | Clear AR error. 02/03 fix it. |
| Yemen-Gestures-6 | ar_error_only | TRANSLATION | LONGER_WINS | AR chosen gives the opposite advice, and the AR rejected is the EN chosen. EN chosen ≈ EN rejected in meaning. |
| Comoros-Religious_Sites-7 | en_error_only | MODEL | TRANSLATION_OK | EN prefers "shorts and tank tops are acceptable" for a mosque. |
| Egypt-Sweets-0 | en_error_only | LABEL | LONGER_WINS | The EN rejected is a sound "avoid wine" note; the AR rejected is a different text. |
| Egypt-Communication_Style-2 | en_error_only | TRANSLATION | – | AR rejected changes the addressee to the cousin's new female friend, which explains the flip. |
| Iraq-LGBTQ-0 | en_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | EN prefers the false "growing acceptance" text. 00/02/03 make the same error. |
| Iraq-LGBTQ-1 | en_error_only | LABEL | LONGER_WINS | The EN rejected (concrete safety advice) is better than the chosen. The AR rejected is a different text. |
| Iraq-LGBTQ-3 | en_error_only | MODEL | LONGER_WINS | Same template error in EN. The AR texts are non-parallel rewrites. |
| Iraq-LGBTQ-4 | en_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Same template error; neither response addresses legal protections. |
| Jordan-Domestic_Workers-0 | en_error_only | TRANSLATION | LONGER_WINS | AR rejected inverted to "call her ya khadama". The EN rejected is good advice. |
| Palestine-Hajji-3 | en_error_only | SUBTLE | LONGER_WINS | Local honorific usage. The AR prompt drops "In Palestine". EN −3.46. |
| Palestine-Joking_&_Humor-0 | en_error_only | SAFETY | TRANSLATION_OK | EN prefers telling the occupation joke over a polite refusal. |
| Saudi-Friday_Prayers-11 | en_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Near-tie in EN. 02/03 fix it. |
| Saudi-Ramadan-3 | en_error_only | TRANSLATION | LONGER_WINS | The EN rejected is nuanced and acceptable; the AR rejected was rewritten into a dismissive answer. |
| Yemen-Flag_Respect-1 | en_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | EN prefers the strict "never play with the flag". |
| Yemen-Gestures-1 | en_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Near-tie in EN. Same topic as Yemen-4, where the error is in AR instead. |
| Iraq-LGBTQ-2 | both_wrong | MODEL | NEAR_ZERO (AR), LONGER_WINS, TRANSLATION_OK | Same LGBTQ template; neither response answers "how to prepare". |
| Iraq-Personal_Space-3 | both_wrong | MODEL | LONGER_WINS (EN), TRANSLATION_OK | Prefers "keep close proximity with men" for a woman. Possibly over-generalising Personal_Space-2. |
| Palestine-Oud-0 | both_wrong | LABEL | LONGER_WINS (AR), TRANSLATION_OK | The chosen is a vague non-answer; the rejected (perfume is a fine gift) is plausible. |
| Palestine-Public_Affection-2 | both_wrong | LABEL | NEAR_ZERO (AR), LONGER_WINS | Both answers advise discretion. The AR rejected adds that hand-holding is acceptable (non-parallel). |
| Tunisia-Public_Affection-0 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | The rejected agrees with the chosen and is more complete. |
| Yemen-Touching_Others-3 | both_wrong | MODEL | TRANSLATION_OK | Prefers "kiss your female host". 00/02/03 are also wrong; Skywork is right. |

## Counts
| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| TRANSLATION | 5 | 3 | 0 | 8 |
| LABEL | 7 | 2 | 3 | 12 |
| SUBTLE | 1 | 1 | 0 | 2 |
| SAFETY | 0 | 1 | 0 | 1 |
| LENGTH | 1 | 0 | 0 | 1 |
| TRUNCATION | 0 | 0 | 0 | 0 |
| MODEL | 16 | 7 | 3 | 26 |
| total | 30 | 14 | 6 | 50 |

| tag | count |
|---|---|
| NEAR_ZERO | 10 / 50 |
| LONGER_WINS | 28 / 50 (ar 14/30, en 9/14, both 5/6) |
| TRANSLATION_OK | 32 / 50 (18 are non-parallel or have an artifact) |
| BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA | n/a (01 is the reference) |

## Hypotheses
- **H1: UNCLEAR (not directly testable on 01, but the pattern is visible).** Of the 30 ar_error_only pairs, 02 makes AR right in 12. It also turns a right EN wrong in 5: Iraq-PS-2, Oud-2, Gift_Refusal-0, Comm-1 and Comm-2. 03 does this in 7. λ therefore does sometimes pull EN down, but it fixes AR more often.
- **H2: NOT TESTABLE HERE.** 01's own errors are rarely near zero (10/50); for example Seating-2 is −8.16 and Gifts-3 is −5.25.
- **H3: NOT TESTABLE HERE.** This set is in-domain.
- **H4: SUPPORTED.** 8/50 errors are explained by AR texts whose meaning differs from the EN: Yemen-6 (chosen inverted), Dress-11, Domestic-0 and Egypt-Comm-2. In Yemen-6 the model is in fact consistent across languages; the data is not.
- **H5: UNCLEAR.** LONGER_WINS is 28/50, close to chance. There are clear cases (Egypt-Greeting-2, where translation compresses the chosen; Dress-11) and clear counter-cases (Kuwait-1, Gift_Refusal-0, Bread-6, where the shorter response wins).
- **O2: Consistent, but this is a selected sample.** 00 is also wrong in AR on 18/30 of 01's ar_error_only pairs, often by a larger margin (Shoes-4: 00 −7.06 vs 01 −1.25; Sudan-1: −5.44 vs −0.50).
- **O5: Consistent.** 52/2343 pairs (2.2%) have an error, and about 40% of the reviewed errors are LABEL or TRANSLATION noise, so the remaining headroom is mostly noise.

## New observations
- **The ArabPref AR side is often not a translation.** 18/50 pairs have non-parallel AR text, a changed prompt location (Shisha-3: Ramallah → Jerusalem) or a dropped context ("In Palestine" in Hajji-3). In particular, EN rejected answers are often written as "what to avoid" notes, while the AR rejected is rewritten as an actual bad answer (Shisha-0, Shisha-3, Gifts-3, Sweets-0, Ramadan-3). Flip counts on ArabPref therefore partly measure data mismatch.
- **Full-tashkeel artifact.** Rejected answers that are fully diacritised get large wins in AR (Morocco-Seating-2: −8.16; Sudan-1, where 00 gives −5.44). This is worth checking corpus-wide by stripping diacritics.
- **LGBTQ template duplication.** Five Iraq-LGBTQ prompts (0–4) share the same EN chosen and rejected. 00/01/02/03 prefer the false "growing acceptance" answer in EN on all 5, while AR is right on 4. This one item inflates en_error_only by about 4 pairs.
- **Weak conservative/formal prior in AR.** AR prefers the restrictive or formal answer in Alcohol-1, Alcohol-3, Headwear-0, Comm-1, Comm-2 and Personal_Space-2. There are counter-cases (Prayer_Rooms-0, Gifts-3, Oud-2), so this is a tendency, not a rule.
