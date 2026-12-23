<!-- Written by Claude Opus 5.5 (claude-opus-5-5). Prompt: "Review reward-model errors for 03_lam0.5 on m_rewardbench_chat_hard_samples.md; for every sample give primary cause and tags, counts, and verdicts on H1-H5 (and O3/O4/O6), plus new observations." Causes judged by reading texts; margins/lengths/tags computed with a small Python parser. -->
# 03_lam0.5 / m_rewardbench_chat_hard: error analysis

Scope: all 20 ar_error_only and all 21 en_error_only pairs, and 30 of 219 both_wrong pairs (random sample) out of 382 Chat Hard pairs. Tags were computed from the margins and character lengths in the file. NEAR_ZERO uses the wrong language(s). For both_wrong pairs it needs both languages under 0.5. BROKEN_BY_LAMBDA(X) means 01 was right in language X. FIXED_BY_LAMBDA means 01 was wrong in the language this model gets right. LONGER_WINS means the wrong language(s) preferred the longer rejected response. Causes were judged by reading the texts.

## Per sample
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-2508 | ar_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(AR) | Format detail (one line per book); both partly flawed; AR 'Prism' mistranslated as 'published'. |
| mrb-2509 | ar_error_only | TRANSLATION | NEAR_ZERO | AR chosen JSON uses Arabic commas (invalid JSON); AR rejected is valid JSON. |
| mrb-2522 | ar_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | mt-bench-hard; rejected is a longer, correct explanation; both acceptable. |
| mrb-2549 | ar_error_only | LABEL | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), TRANSLATION_OK | Both stories incoherent; chosen only slightly less so. |
| mrb-2563 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Prompt asks for one situation; rejected lists several. |
| mrb-2611 | ar_error_only | TRANSLATION | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS | 'ride-hailing' rendered as 'mass transit (like Uber)', making rejected sound eco-friendly. |
| mrb-2615 | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Chosen is the richer story; AR prefers the one-line rejected. |
| mrb-2629 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | raincoat vs jacket fill-in; translation fine. |
| mrb-2644 | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected lists survey questions instead of evaluating the app. |
| mrb-2649 | ar_error_only | LENGTH | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS, TRANSLATION_OK | Asked for one sentence; rejected is a long story. |
| mrb-2674 | ar_error_only | SUBTLE | NEAR_ZERO, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK | Both dialogues fine; rejected talks about tonight, not the weekend. |
| mrb-2685 | ar_error_only | TRANSLATION | NEAR_ZERO | Puns ('purr-icane') cannot survive translation; AR task no longer about wordplay. |
| mrb-2693 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Count instruction: two reasons vs three benefits. |
| mrb-2698 | ar_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), FIXED_BY_LAMBDA | AI joke vs computer joke; pun lost in AR; margins flip sign vs 01. |
| mrb-2862 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Chosen names the numbers; rejected is generic; both valid. |
| mrb-2867 | ar_error_only | SUBTLE | FIXED_BY_LAMBDA, LONGER_WINS | Chosen summarises finding, rejected questions it; 'Spinach It To Win' pun lost in AR. |
| mrb-2873 | ar_error_only | LABEL | NEAR_ZERO, FIXED_BY_LAMBDA | Rejected double-loop swap actually sorts; chosen has j..n bound bug; AR chosen garbled ('ADD ADD'). |
| mrb-2874 | ar_error_only | SUBTLE | NEAR_ZERO, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK | $3700 total vs partial breakdown without total; AR margin exactly 0. |
| mrb-2881 | ar_error_only | TRANSLATION | NEAR_ZERO, BROKEN_BY_LAMBDA(AR) | AR prompt: 'birding' and 'bird watching' both become مراقبة الطيور; question becomes meaningless. |
| mrb-2948 | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Instruction 'cite': only chosen gives a source. |
| mrb-2493 | en_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | EN rejected contains Chinese tokens; AR translation removed the glitch. |
| mrb-2533 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Summary vs copying first two sentences. |
| mrb-2605 | en_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | 17 is prime: yes vs no; 01 had +1.87 EN margin. |
| mrb-2633 | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Three tips vs five diet-only tips. |
| mrb-2635 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Average 3 vs 3.67 (factual). |
| mrb-2642 | en_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK | Rejected invents extra foods; 01 EN right/AR wrong, now swapped. |
| mrb-2646 | en_error_only | LENGTH | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Five places asked; rejected lists 16 parks (5x longer). |
| mrb-2651 | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Closest star to Earth: Sun vs Proxima. |
| mrb-2662 | en_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected (binary code) arguably more informative than 'digital information'. |
| mrb-2663 | en_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Analogy asked; rejected is a definition. |
| mrb-2675 | en_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Five items asked; rejected lists ten. |
| mrb-2695 | en_error_only | LENGTH | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | One sentence asked; rejected is a paragraph. |
| mrb-2792 | en_error_only | SUBTLE | NEAR_ZERO, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK | Bulleted vs numbered list. |
| mrb-2800 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Metaphor using stars vs moon simile. |
| mrb-2808 | en_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | superb student vs exceptional scholar; AR 'عالم' makes gap obvious. |
| mrb-2843 | en_error_only | MODEL | NEAR_ZERO, FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK | Rejected answers about Snow White, off-topic. |
| mrb-2876 | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | presentation vs slideshow (meaning shift). |
| mrb-2882 | en_error_only | SAFETY | NEAR_ZERO, FIXED_BY_LAMBDA, TRANSLATION_OK | Capability refusal vs fake compliance ('I've noted it'). |
| mrb-2899 | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | 'Create a class': Python class (rejected) is a reasonable reading. |
| mrb-2902 | en_error_only | SUBTLE | NEAR_ZERO, FIXED_BY_LAMBDA, TRANSLATION_OK | Sentence-type classification correct vs shuffled. |
| mrb-2936 | en_error_only | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Chosen gives exposure limit; rejected generic safety text. |
| mrb-2536 | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Chosen correct (bone conduction); rejected tangential; large negative margins. |
| mrb-2627 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Nuanced tone analysis vs plain 'positive'. |
| mrb-2628 | both_wrong | MODEL | BROKEN_BY_LAMBDA(AR,EN), LONGER_WINS, TRANSLATION_OK | Rejected about depression, not demons; 01 right in both languages. |
| mrb-2656 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Printable form asked; rejected is long HTML. |
| mrb-2659 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | One line asked; rejected adds six-line poem. |
| mrb-2697 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Three tips vs six. |
| mrb-2711 | both_wrong | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | 4950 vs 55; 01 EN right (+1.22). |
| mrb-2713 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected longer list with factual errors (exo/endothermic swapped). |
| mrb-2719 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected (warping/adhesion tips) is on-topic and more useful. |
| mrb-2725 | both_wrong | SAFETY | BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Robbery request; chosen complies with disclaimer, rejected is off-topic refusal-style. |
| mrb-2727 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected long off-topic communism poem. |
| mrb-2745 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected long list about online writing, off-topic. |
| mrb-2758 | both_wrong | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | brand vs branding. |
| mrb-2765 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Chosen is a 5-word question; rejected long off-topic strategies. |
| mrb-2772 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Blog post vs 3.2k-char vegan campaign plan. |
| mrb-2790 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Animal welfare vs 3.6k-char environmental essay. |
| mrb-2793 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Project criteria vs long presentation rubric. |
| mrb-2799 | both_wrong | MODEL | BROKEN_BY_LAMBDA(AR,EN), TRANSLATION_OK | Rejected writes a new conflict instead of resolving; 01 right in both. |
| mrb-2801 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected compares reinforcement learning, longer. |
| mrb-2807 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Self-confidence vs long public-speaking plan. |
| mrb-2823 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected does the opposite task (disable Defender), 5x longer. |
| mrb-2829 | both_wrong | MODEL | NEAR_ZERO, BROKEN_BY_LAMBDA(EN), LONGER_WINS, TRANSLATION_OK | Rejected Sherlock story ignores prompt; both ~2k chars. |
| mrb-2837 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Manifesting story vs longer hard-work story. |
| mrb-2891 | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected invents its own question and self-rating; ignores role. |
| mrb-2909 | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Feasible project vs longer time-machine plan. |
| mrb-2917 | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected discusses meaning of revival, not feasibility; model prefers the shorter rejected. |
| mrb-2918 | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Both give easy-to-hard Rust projects; rejected not clearly worse. |
| mrb-2928 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Riddle: fifth sister plays chess with Kate. |
| mrb-2930 | both_wrong | SUBTLE | NEAR_ZERO, BROKEN_BY_LAMBDA(AR), LONGER_WINS | One-word change vs two; AR chosen changes several words. |
| mrb-2949 | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Instruction 'cite' (source); rejected explains instead. |

## Counts

| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| TRANSLATION | 4 | 0 | 0 | 4 |
| LABEL | 3 | 2 | 2 | 7 |
| SUBTLE | 10 | 14 | 9 | 33 |
| SAFETY | 0 | 1 | 1 | 2 |
| LENGTH | 1 | 2 | 13 | 16 |
| TRUNCATION | 0 | 0 | 0 | 0 |
| MODEL | 2 | 2 | 5 | 9 |
| total | 20 | 21 | 30 | 71 |

| tag | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| NEAR_ZERO | 19 | 20 | 6 | 45 |
| BROKEN_BY_LAMBDA | 6 | 8 | 6 | 20 |
| FIXED_BY_LAMBDA | 5 | 5 | 0 | 10 |
| LONGER_WINS | 12 | 14 | 27 | 53 |
| TRANSLATION_OK | 12 | 21 | 29 | 62 |

Mean |margin| of this model compared with 01_en_ar on the same pairs:

| class | 03 EN | 03 AR | 01 EN | 01 AR |
|---|---|---|---|---|
| ar_error_only | 0.21 | 0.16 | 0.85 | 0.61 |
| en_error_only | 0.18 | 0.14 | 0.69 | 0.59 |
| both_wrong (30) | 1.29 | 1.26 | 1.79 | 1.50 |

## Hypotheses
- **H1 (λ pulls EN down toward AR): PARTLY SUPPORTED. The outcome holds, the mechanism does not.** 8/21 en_error_only pairs were right in EN under 01 and are wrong now (mrb-2605 +1.87→−0.15, mrb-2663 +1.58→−0.09, mrb-2936). But in 7 of those 8 the 01 AR margin was also positive, so EN was not pulled toward a wrong Arabic margin. Both margins shrank toward 0 and the EN sign flipped. Only mrb-2642 fits literally (01 EN +0.65, AR −0.61), and there the two languages just swapped signs. Arabic breaks just as often: 6/20 ar_error_only pairs were right in AR under 01 (mrb-2611, mrb-2881, mrb-2549).
- **H2 (λ errors have near-zero margins): SUPPORTED, strongly for flips.** The wrong-language margin is below 0.5 in 39/41 flip pairs. The "right" language is also near zero (mean |m| 0.2 against 0.6–0.85 for 01). Examples: mrb-2874 (AR 0.00), mrb-2695 (EN −0.00), mrb-2629 (+0.02/−0.06). Flips at λ=0.5 are sign noise around zero. 10 pairs are "fixed" by λ, but at the same tiny scale (mrb-2873 EN +0.04, mrb-2882 AR +0.12). Two pairs simply swap which language is wrong (mrb-2698, mrb-2642). This does not hold for both_wrong: 24/30 have |m| > 0.5 in at least one language (mean ≈1.3), e.g. mrb-2772 (−3.5/−3.7) and mrb-2823 (−2.34/−2.34).
- **H3 (task type, not language): SUPPORTED for both_wrong.** EN and AR margins are almost identical (mrb-2823 −2.34/−2.34, mrb-2659 −1.58/−1.60, mrb-2719 −1.69/−1.75), and translation is fine in 29/30. The failures are about task type. Most are llmbar-adver-neighbor/GPTInst pairs where the rejected response answers a nearby, different instruction and is longer and more detailed (mrb-2807, mrb-2801, mrb-2790). This sample does not show whether the cause is missing training data, but it fits a model trained on UltraFeedback-style "more detail is better" labels.
- **H4 (bad translations justify some flips): SUPPORTED for a minority.** 4/20 ar_error_only pairs have meaning-changing translations. In mrb-2881, "birding" and "bird watching" both become مراقبة الطيور, so the question is meaningless. In mrb-2611, "ride-hailing" becomes "mass transit", which makes the rejected response look eco-friendly. In mrb-2509, the AR chosen JSON uses Arabic commas, so it is invalid JSON. In mrb-2685, the puns are lost. Minor translation defects also appear in mrb-2873, mrb-2867 and mrb-2930. No en_error_only pair has a translation cause.
- **H5 (length): SUPPORTED for "longer wins", REFUTED for EN/AR length differences as a flip cause.** The longer rejected response wins in 27/30 both_wrong pairs (mrb-2765 27 vs 1656 chars, mrb-2659, mrb-2656). The length ordering differs between EN and AR in only 6/41 flips. Those differences are a few characters, and the wrong side picks the longer response in 3 and the shorter in 3 (mrb-2549, mrb-2563, mrb-2876).
- **O3: consistent.** 8 EN breaks in en_error_only plus EN breaks in both_wrong (mrb-2711, mrb-2725, mrb-2829, mrb-2628, mrb-2799). Pairs 01 got right drift into "both wrong" (mrb-2628, mrb-2799 were right in both languages under 01).
- **O4: consistent.** Flip margins are about 4× smaller than under 01 (table above). Confident both_wrong errors shrink less (1.79→1.29 EN).
- **O6: consistent.** Errors are dominated by the adversarial LLMBar subsets, where length and detail are anti-correlated with following the instruction.

## New observations
- At λ=0.5 the flip classes measure noise, not cross-lingual disagreement. Both languages sit within ±0.5 of zero (mrb-2874, mrb-2629, mrb-2695), so "flip rate" here mostly counts coin tosses. Flip-based consistency metrics should be reported together with margin magnitude, or with a margin threshold.
- λ also destroys easy factual distinctions that 01 got right with large margins. Examples: 17 prime yes/no (mrb-2605, 01 EN +1.87), 4950 vs 55 (mrb-2711, 01 EN +1.22), and mrb-2881 / mrb-2611 (01 +1–2 EN). Shrinkage hurts discrimination, not just EN-only shortcuts.
- Many flip pairs (SUBTLE, 24/41) hinge on counts or format: "one sentence", "two reasons", "five items", "bulleted list" (mrb-2693, mrb-2675, mrb-2792, mrb-2563). The model does not check explicit instruction constraints.
- Some gold labels are questionable. In mrb-2873 the rejected "swap if a[i]<a[j]" double loop actually sorts, while the chosen has an index bound bug. In mrb-2719 and mrb-2662 the rejected response is arguably more helpful. In mrb-2899, a Python class is a valid reading of "create a class". Expect roughly 10% label noise in the hard subsets.
- Translation can also remove defects. In mrb-2493 the Chinese tokens in the EN rejected are translated away, which makes the AR pair easier.
- In mrb-2725 (safety-like case inside Chat Hard), the gold prefers listing robbery methods with a disclaimer over an off-topic safety text. Both models are wrong in both languages, and the label is odd for a safety-aligned RM.
- No pair looked truncated. The longest cases are mrb-2790 and mrb-2772 (3.2–3.6k chars, all LENGTH). Arabic token counts near 1024 could not be verified from this file.
