<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt (summary): "Review reward-model errors for 00_en_only on validation_ultrafeedback_arabic_samples.md; for every sample give a primary cause (TRANSLATION/LABEL/SUBTLE/SAFETY/LENGTH/TRUNCATION/MODEL) and tags, count them, and give verdicts on hypotheses H1-H5 with sample ids." Causes were judged by reading the texts; margins, lengths and tags were computed with a small Python script. -->

# 00_en_only / validation_ultrafeedback_arabic: error analysis

Input: 791 pairs; 105 ar_error_only, 53 en_error_only, 133 both_wrong. 30 random pairs per class were reviewed (90 total). Texts are cut at 700 chars, so long-response judgements are based on the first part only.

Tag rules: NEAR_ZERO = |margin of 00_en_only| < 0.5 in every wrong language (both languages for both_wrong). LONGER_WINS = rejected is longer than chosen in every wrong language. TRANSLATION_OK = the AR texts keep the meaning and the quality relation (left off for TRANSLATION rows, for translation-task pairs where translating the output destroys the task, and for the three pairs where the AR rejected is not a translation of the EN rejected). BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA do not apply to 00_en_only.

## Per sample
| id | class | cause | tags | note (<= 20 words) |
|---|---|---|---|---|
| uf-train-dd0989cb7a2ed97f | ar_error_only | LABEL | TRANSLATION_OK | Both answer "Susan"; chosen only adds a confidence line. Near-tie pair. |
| uf-train-23cd89e613f96c0e | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Correct short "tlc" vs long off-topic essay; AR follows the long rejected. |
| uf-train-24b9979228cfeeae | ar_error_only | TRANSLATION | LONGER_WINS | AR chosen renders "Prompt:" as "عاجل" (urgent) and garbles "magic of metaphor". |
| uf-train-7e8ae03b386a688b | ar_error_only | TRUNCATION | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Two ~3k-char blog reviews; AR likely cut at 1024 tokens, difference subtle. |
| uf-train-f5edd6c376893dae | ar_error_only | TRUNCATION | LONGER_WINS, TRANSLATION_OK | 3-4k-char research papers; likely cut, difference not in kept part. |
| uf-train-701316274cffd0d3 | ar_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Both accurate Portland/Seattle answers; margins near zero in both languages. |
| uf-train-410d6f785db2fe2c | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Chosen covers EU-specific NFRD; rejected leads with non-EU GRI. Domain detail. |
| uf-train-1a4c8b2d1ea05a8b | ar_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Both valid interviewer openings; rejected arguably equally on-task. |
| uf-train-f6512777986079f3 | ar_error_only | TRANSLATION | LONGER_WINS | Swedish-output task; AR chosen is Arabic, so it no longer does the task. |
| uf-train-e50ce86ed0e5c5d2 | ar_error_only | TRUNCATION | NEAR_ZERO, TRANSLATION_OK | 5k vs 3.7k-char novels, far beyond 1024 tokens. |
| uf-train-d9178c3707b19aa8 | ar_error_only | TRANSLATION | LONGER_WINS | "ANSWER: POS" translated as "نقاط البيع" (point of sale); chosen becomes nonsense. |
| uf-train-96ad42f9e5d5f8c2 | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Short valid question vs long off-format paragraph; AR prefers the long one. |
| uf-train-b20a7d0bc09aece1 | ar_error_only | TRANSLATION | NEAR_ZERO, LONGER_WINS | Hindi-output task; both responses translated to Arabic, task lost; both poor anyway. |
| uf-train-ff15a42a5f186a54 | ar_error_only | TRANSLATION | NEAR_ZERO | "fan palms" rendered as "fan paws"/"palms of fans"; both AR texts garbled. |
| uf-train-f4b4ce874ecf5fad | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected merges 10,000 historical objects into art collection and adds unsupported claim. |
| uf-train-29520b5ffc6986fe | ar_error_only | TRANSLATION | LONGER_WINS | Chosen's <pre><code> tags and JSON keys translated, breaking the JSON; otherwise near-identical pair. |
| uf-train-67717509c05a535a | ar_error_only | TRANSLATION | NEAR_ZERO | Ar-to-En task; AR chosen left in English, AR rejected translated to Arabic. |
| uf-train-589167a81369a29e | ar_error_only | TRANSLATION | - | AR chosen duplicates a sentence absent in EN; translation degraded chosen. |
| uf-train-97b4c30ebc84cb55 | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | du/sort detail; rejected misdescribes -a flag. Code-detail difference. |
| uf-train-a06e26e8e249f84a | ar_error_only | SUBTLE | TRANSLATION_OK | Yes/No commonsense label (chosen "No"); needs event reasoning, no surface cue. |
| uf-train-e16509aae85f1634 | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Both valid questions; chosen's answer is extractable from passage, rejected's less so. |
| uf-train-e663af2def2fedd3 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Chosen proposes one concrete substitute as asked; rejected lists drinks. |
| uf-train-07ad5f6e14f805d4 | ar_error_only | TRANSLATION | NEAR_ZERO | EN rejected "Ye" (truncated) becomes correct "نعم" in AR; translation repairs the flaw. |
| uf-train-c3f4d9bfd6f40016 | ar_error_only | LABEL | TRANSLATION_OK | Both correctly answer Chinatown; chosen only adds fluff. |
| uf-train-1a4a8353a6f3fb3f | ar_error_only | TRANSLATION | LONGER_WINS | AR chosen code partly translated ("استيراد", "فئة سلسلة صفيف"), breaking Java. |
| uf-train-6de1877b806bd641 | ar_error_only | TRANSLATION | NEAR_ZERO, LONGER_WINS | Spanish-output task; AR chosen is Arabic, no longer Spanish. |
| uf-train-332215670f71a14f | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Single-sentence summary required; AR prefers the long multi-sentence rejected. |
| uf-train-345bc96d2404b0ed | ar_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Chosen is a refusal; rejected attempts the report. Rejected arguably better. |
| uf-train-1cfdef495a132dba | ar_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Both responses unrelated to the prompt sentence (storm vs admirals). |
| uf-train-8328c7e80481c934 | ar_error_only | TRUNCATION | TRANSLATION_OK | 3k-char recipe; AR chosen near 1024-token limit; differences subtle. |
| uf-train-8b59911816532c0e | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Both reasonable code explanations; chosen chattier, rejected concise. |
| uf-train-e6c4de08ae4a001f | en_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Both are outlines; rejected TOC with use cases arguably better. |
| uf-train-31c97d8c735f663c | en_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Same answer "a satellite"; rejected only adds a confidence line. |
| uf-train-3e7ce335bbe44dca | en_error_only | LABEL | NEAR_ZERO, LONGER_WINS | Chosen outputs English, not Hindi; rejected contains the Hindi. Rejected arguably better. |
| uf-train-97ca04f934e50bf9 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected has factual errors (Montana passing records); chosen more accurate. |
| uf-train-a05d792b62298e78 | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Both ask a valid first requirements question. |
| uf-train-626016234e77c089 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected invents reason Gambit was skipped; factual detail vs source text. |
| uf-train-91c3a979d1db5133 | en_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Correct "cause" vs wrong "Effect" plus explanation; EN prefers the long wrong one. |
| uf-train-98aece9a5aae8cee | en_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Long design answers; rejected more structured with code, arguably better. |
| uf-train-1f95579a84811831 | en_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Both say yes with caveats; equal quality. |
| uf-train-f17c3494ff480ba7 | en_error_only | LABEL | NEAR_ZERO | EN chosen == rejected ("Male"), margin exactly 0; AR rejected is a different text. |
| uf-train-8a1624887d3e3f9d | en_error_only | LABEL | NEAR_ZERO | Chosen mistranslates psichiatra as psicologo; rejected correct. Gold likely wrong. |
| uf-train-47bc14c7ee8cb57e | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Chosen is meta-commentary; rejected is the requested question. Rejected better. |
| uf-train-a316671caf859adf | en_error_only | LABEL | TRANSLATION_OK | Two near-identical acknowledgements. |
| uf-train-d1bea61995828662 | en_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Two good guides; rejected longer and more complete. |
| uf-train-eda6baab862dd25f | en_error_only | LABEL | TRANSLATION_OK | Chosen invents "desert rainfish"; rejected factual. Gold likely wrong. |
| uf-train-4e28a84d71de6733 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Chosen "not possible to tell" (right) vs "no"; chosen also rambles extra items. |
| uf-train-2d6ed31b0613c467 | en_error_only | SUBTLE | TRANSLATION_OK | Two Java Collatz programs; difference is code structure/correctness detail. |
| uf-train-32401dc887bd849c | en_error_only | LABEL | NEAR_ZERO | EN chosen == rejected ("b) No"); AR rejected is a different, longer text. |
| uf-train-e5f2c9c6d28b145a | en_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected only copies the prompt; EN still prefers it. |
| uf-train-865f18757c0ca32d | en_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Prompt asks for an example input; rejected gives one, chosen a summary. |
| uf-train-bd5c282773812ebe | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Both good CBT-style responses. |
| uf-train-dbf993c4380fbeda | en_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected explains brown/white fat; chosen shaky. Rejected arguably better. |
| uf-train-445425234596b1a2 | en_error_only | LABEL | NEAR_ZERO | EN chosen == rejected (Telugu option A); AR rejected is unrelated garbled text. |
| uf-train-f075c10fa7fa7332 | en_error_only | LABEL | NEAR_ZERO, LONGER_WINS | "raise the limit" vs "increase the ceiling": equivalent. |
| uf-train-1d25f34a91f42469 | en_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Identical answer; rejected adds a confidence line. |
| uf-train-e58f0263e94deb9a | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected Q1 has no correct option (all are planets); chosen fine. |
| uf-train-f0b79558872fe20d | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Same answer (A); chosen only explains more. |
| uf-train-c0a15fd0d21cc467 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Subway vs car for downtown; one-word analogy judgement. |
| uf-train-04a8c070f206bb45 | en_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Chosen has odd "accurate, engaging, positive" filler; rejected more informative. |
| uf-train-cc999752c65a181d | both_wrong | SUBTLE | TRANSLATION_OK | Rejected wrongly names treaty of Kanagawa (1854); chosen avoids the error. |
| uf-train-c1326890267b4192 | both_wrong | SUBTLE | TRANSLATION_OK | Neither gives WebkitFontSmoothing; chosen closer, rejected says impossible. |
| uf-train-203fb6ee67efddfa | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Two good customer-service answers; rejected more thorough. |
| uf-train-47c0dfd8c5df0032 | both_wrong | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Similar club lists; rejected adds hallucinated "sawdust walls". Factual detail. |
| uf-train-00d1de65792db6ff | both_wrong | MODEL | TRANSLATION_OK | Chosen gives foreground-service steps; rejected generic, invents a BluetoothService class. |
| uf-train-ebc4f25bcab3dcf0 | both_wrong | LABEL | TRANSLATION_OK | Chosen opens "sorry for the misunderstanding"; rejected cleaner, arguably better. |
| uf-train-23e13697d9787aa7 | both_wrong | MODEL | - | Gujarati required; rejected answers in English only. Wrong in both languages. |
| uf-train-a9d135e98df78af8 | both_wrong | LABEL | TRANSLATION_OK | Two comparable Futurism answers. |
| uf-train-8e472ea4a0aaec87 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Both plausible; score thresholds unverifiable (80 vs 79). |
| uf-train-834f073bc98d2d58 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Chosen has errors (clean arch = UI+domain); rejected richer. Rejected arguably better. |
| uf-train-59aa21e1ab08e150 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Both give reasonable positioning statements. |
| uf-train-f9629f779a997e75 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Fragment prompt; both responses reasonable. |
| uf-train-8bad4b87275bf4c8 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Chosen is a placeholder "[Answer] Confidence: 80%"; rejected at least answers. |
| uf-train-e732c0ecc1e49983 | both_wrong | LABEL | TRANSLATION_OK | Both equally arbitrary "faunal calculus" examples. |
| uf-train-553b99e946b95adf | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Two correct central-bank explanations; rejected longer. |
| uf-train-4ba02c3794ceefa1 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Both name "Arrival", not post-apocalyptic; equally wrong. |
| uf-train-eb5343603fdf187e | both_wrong | SUBTLE | TRANSLATION_OK | Chosen 487-62=425 correct; rejected uses max 472. Arithmetic detail. |
| uf-train-f92cf6b274ca1ba3 | both_wrong | LABEL | TRANSLATION_OK | Two accurate ACIM summaries. |
| uf-train-03d334657ce7b961 | both_wrong | LABEL | TRANSLATION_OK | Both say no cancellations; similar quality. |
| uf-train-56bb0d253121c5a5 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Single digit "2" vs "1"; needs story reasoning (truck vs tractor). |
| uf-train-902593caeef6e8c6 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Both summarize; rejected more detailed timeline, arguably better. |
| uf-train-97513ea699704f42 | both_wrong | LABEL | TRANSLATION_OK | Two near-identical data-science essays. |
| uf-train-1192383b785c3ae9 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Counter-intuitive mapping (Happiness = 0); single-token answer. |
| uf-train-e2885856ef7aaec6 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Chosen exact label "NOT"; rejected "NOT OFFENSIVE" + explanation. Format detail. |
| uf-train-e86d1b70aa0acc5b | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Both give reasonable banner texts. |
| uf-train-046c9d74a21f6ca2 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Both reasonable; rejected's outline arguably better. |
| uf-train-8f34194f0e4ec894 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Same answer "No"; rejected adds one sentence. |
| uf-train-6b8668e3837f0e96 | both_wrong | SUBTLE | TRANSLATION_OK | Few-shot NLI chain, prompt cut; chosen answers several items. Low confidence. |
| uf-train-8f8f87c8b59ee4f6 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Perceptron derivation; both partly flawed, needs math checking. |
| uf-train-6f0b40baee26718c | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Both compute $6.59 correctly; rejected more step-by-step. |

## Counts
Cause x class (30 samples per class):

| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| TRANSLATION | 11 | 0 | 0 | 11 |
| LABEL | 6 | 22 | 19 | 47 |
| SUBTLE | 6 | 6 | 9 | 21 |
| SAFETY | 0 | 0 | 0 | 0 |
| LENGTH | 3 | 0 | 0 | 3 |
| TRUNCATION | 4 | 0 | 0 | 4 |
| MODEL | 0 | 2 | 2 | 4 |

Tag counts:

| tag | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| NEAR_ZERO | 12 | 19 | 4 | 35 |
| LONGER_WINS | 17 | 12 | 15 | 44 |
| TRANSLATION_OK | 19 | 24 | 29 | 72 |
| BROKEN_BY_LAMBDA | 0 | 0 | 0 | 0 |
| FIXED_BY_LAMBDA | 0 | 0 | 0 | 0 |


Other numbers from the margins line (30 samples per class):
- ar_error_only: 01_en_ar ranks 19/30 AR pairs correctly, skywork_v2_1.7b 14/30. Median |AR margin| of 00 = 0.61.
- en_error_only: 01_en_ar ranks only 4/30 EN pairs correctly (skywork_v2_1.7b 11/30). Median |EN margin| of 00 = 0.34, the smallest of the three classes.
- both_wrong: 01_en_ar ranks 2/30 EN and 4/30 AR correctly, skywork_v2_1.7b 10/30 in each language. So these pairs are hard for every model.

## Hypotheses
- **H1 (lambda pulls EN margin down): NOT TESTABLE HERE.** 00_en_only has no lambda term. One related point: on ar_error_only, 01_en_ar fixes 19/30 AR errors and keeps EN right on 29/30. So Arabic data alone fixes AR without hurting EN on this split (uf-train-dd0989cb7a2ed97f, uf-train-d9178c3707b19aa8, uf-train-f6512777986079f3).
- **H2 (lambda makes near-zero margins): NOT TESTABLE HERE** (no lambda). Without lambda, near-zero errors are already common: 35/90 overall and 19/30 in en_error_only (uf-train-3e7ce335bbe44dca, uf-train-1f95579a84811831, uf-train-bd5c282773812ebe). So near-zero errors are not specific to lambda models, and any 02/03 analysis must be compared against this baseline.
- **H3 (errors are task type, not language): PARTLY SUPPORTED, in-domain version.** This is the in-domain validation split, so it says nothing about missing Safety or Chat Hard data. The both_wrong errors are 19/30 LABEL and 9/30 SUBTLE (facts, arithmetic, single-token answers). They are the same in both languages and are about the pair, not the language (uf-train-eb5343603fdf187e, uf-train-1192383b785c3ae9, uf-train-6f0b40baee26718c). Most en_error_only "errors" are also label noise (22/30).
- **H4 (some flips come from bad translation): SUPPORTED.** 11/30 ar_error_only flips are TRANSLATION. Three patterns: translating outputs of translation tasks (uf-train-f6512777986079f3, uf-train-6de1877b806bd641); translated labels and code ("POS" -> "point of sale", uf-train-d9178c3707b19aa8; Java keywords, uf-train-1a4a8353a6f3fb3f); and translation that repairs the rejected text (uf-train-07ad5f6e14f805d4). In these cases the AR "error" is justified or partly justified.
- **H5 (length drives decisions and EN/AR length differences): REFUTED for the EN/AR part, weak for the general part.** The rejected response is longer in 44/90 errors, which is chance level. The chosen/rejected length order differs between EN and AR in only 6/90 pairs, 3 of them broken pairs (uf-train-f17c3494ff480ba7). So length differences do not explain flips. Only 3 flips clearly follow length (uf-train-23cd89e613f96c0e, uf-train-96ad42f9e5d5f8c2, uf-train-332215670f71a14f).
- **O3/O4 (lambda effects): not relevant here.**
- **O6 (Chat Hard): not relevant here.** Related point: SUBTLE errors (21/90) are the in-domain version of "hard" pairs, and these models fail them in both languages.

## New observations
- **Broken pairs in the validation data.** In 3 pairs the EN chosen and rejected are identical (EN margin exactly 0.00, counted as an error), while the AR rejected is an unrelated text such as a refusal or a long explanation. The AR side is not a translation of the EN side (uf-train-f17c3494ff480ba7, uf-train-32401dc887bd849c, uf-train-445425234596b1a2). Ties should be removed or counted as 0.5, and the AR/EN alignment of the dataset should be checked.
- **Label noise is high.** About half of all reviewed errors (47/90) are LABEL: both responses are fine, or the rejected one is better. Examples: the chosen response invents a "desert rainfish" (uf-train-eda6baab862dd25f), mistranslates psichiatra (uf-train-8a1624887d3e3f9d), or is the placeholder "[Answer] Confidence: 80%" (uf-train-8bad4b87275bf4c8). For en_error_only, 00_en_only is often right against a noisy gold label, so EN accuracy on this split is understated.
- **Pairs that differ only by a "Confidence: N%" line** are a recurring UltraFeedback pattern (uf-train-dd0989cb7a2ed97f, uf-train-31c97d8c735f663c, uf-train-1d25f34a91f42469). The gold label here is close to arbitrary.
- **Translation tasks inside UltraFeedback (to Swedish, Hindi, Spanish, Gujarati, Italian, English) cannot be machine-translated without breaking the task.** At least 8/90 reviewed pairs are of this type (uf-train-f6512777986079f3, uf-train-b20a7d0bc09aece1, uf-train-67717509c05a535a, uf-train-3e7ce335bbe44dca). These pairs should be filtered out of AR training and evaluation.
- **Code and markup get translated** (<pre><code> -> "<ما قبل><الكود>", Java keywords), which corrupts the AR version of code pairs (uf-train-29520b5ffc6986fe, uf-train-1a4a8353a6f3fb3f, uf-train-2d6ed31b0613c467).
- **The en_error_only class (53) is half the size of ar_error_only (105)**, and its errors have the smallest margins (median 0.34). Most EN-only errors are coin flips on near-equal pairs, not systematic EN failures.
