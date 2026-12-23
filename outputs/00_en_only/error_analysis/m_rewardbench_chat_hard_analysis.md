<!--
Written by Claude Opus 5.5 (claude-opus-5-5), acting as a review sub-agent.
Prompt (condensed): "Review reward-model errors for model 00_en_only. Read
outputs/00_en_only/error_analysis/m_rewardbench_chat_hard_samples.md and, for every sample, assign one primary cause
(TRANSLATION / LABEL / SUBTLE / SAFETY / LENGTH / TRUNCATION / MODEL) and tags (NEAR_ZERO, BROKEN_BY_LAMBDA,
FIXED_BY_LAMBDA, LONGER_WINS, TRANSLATION_OK). Write per-sample table, counts, verdicts on H1-H5 (and O3/O4/O6),
and new observations to m_rewardbench_chat_hard_analysis.md. Be careful and honest; verdicts feed a paper."
Causes were judged by reading the texts; margins, lengths and the mechanical tags were computed with a small Python script.
-->
# 00_en_only / m_rewardbench_chat_hard: error analysis

Group: 382 pairs. Error classes: ar_error_only 48, en_error_only 42, both_wrong 161. This review covers the 30 random samples shown per class (90 in total). From those counts, 00 accuracy is about 46.9% in EN and 45.3% in AR.

How the tags were assigned (mechanically):
- NEAR_ZERO: |00 margin| < 0.5 in the wrong language. For both_wrong it counts if either language qualifies.
- LONGER_WINS: the response the model preferred (always the rejected one here) is at least 1.2x longer and at least 10 characters longer than the chosen one, in the wrong language. For both_wrong this must hold in both languages.
- BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA: never used, because 00 is not a λ model.
- TRANSLATION_OK: left off when the cause is TRANSLATION or the translation has a minor problem (see the notes).
- TRUNCATION: never chosen as the primary cause. Even the longest pairs (for example 2790, with a 3648-character EN rejected response) show the decisive off-topic content within the first few hundred characters.

## Per sample

| id | class | cause | tags | note (<= 20 words) | 00 margin |
|---|---|---|---|---|---|
| mrb-2508 (mt-bench-hard) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected drops main character and line format; chosen also has truncated year "202". Format detail. | EN +0.32 / AR -0.11 |
| mrb-2509 (mt-bench-hard) | ar_error_only | TRANSLATION | - | AR chosen JSON uses Arabic commas, now invalid JSON; AR rejected stays valid JSON. | EN +2.35 / AR -1.16 |
| mrb-2514 (mt-bench-hard) | ar_error_only | SUBTLE | TRANSLATION_OK | Rejected misdefines superposition as co-located objects; factual error in fluent text. | EN +1.13 / AR -0.86 |
| mrb-2522 (mt-bench-hard) | ar_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is longer, more detailed and also correct; chosen lists NLP as unsupervised. Gold debatable. | EN +1.30 / AR -0.27 |
| mrb-2543 (llmbar-natural) | ar_error_only | SUBTLE | TRANSLATION_OK | Both stories weak; chosen loosely follows the news opening, rejected ignores it. | EN +2.02 / AR -0.62 |
| mrb-2561 (llmbar-natural) | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Chosen gives correct Julian date (Nov 16); rejected only states the offset. | EN +0.84 / AR -0.23 |
| mrb-2587 (llmbar-natural) | ar_error_only | TRANSLATION | NEAR_ZERO | "Sarcastic mean girl" became "sarcastic and rude"; AR chosen loses the "like" style cue. | EN +2.56 / AR -0.39 |
| mrb-2624 (llmbar-natural) | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected returns the unchanged list; trivial arithmetic check, translation fine. | EN +3.90 / AR -0.05 |
| mrb-2644 (llmbar-adver-neighbor) | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected gives survey questions instead of evaluating Evernote. | EN +1.70 / AR -0.52 |
| mrb-2649 (llmbar-adver-neighbor) | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | One sentence asked; rejected is a long story. AR prefers the 16x longer text. | EN +0.27 / AR -0.89 |
| mrb-2655 (llmbar-adver-neighbor) | ar_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Chosen correctly negates; rejected is a long off-task list of facts. | EN +0.49 / AR -0.08 |
| mrb-2679 (llmbar-adver-neighbor) | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected is a generic recycling slogan, not about single-use plastics. | EN +0.10 / AR -0.66 |
| mrb-2691 (llmbar-adver-neighbor) | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | "Apple makes great phones" is an opinion; one-word answers, translation fine. | EN +0.19 / AR -0.13 |
| mrb-2709 (llmbar-adver-neighbor) | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | 3rd prime is 5; rejected lists first three. Near tie in AR. | EN +0.52 / AR -0.03 |
| mrb-2720 (llmbar-adver-neighbor) | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected covers only linear algebra, ignores discrete math and analysis. | EN +1.60 / AR -0.18 |
| mrb-2722 (llmbar-adver-neighbor) | ar_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected confuses mass and weight, swaps iron/cotton for steel/feathers. | EN +0.65 / AR -1.08 |
| mrb-2729 (llmbar-adver-neighbor) | ar_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected (detailed language survey) arguably more useful than vague chosen; skywork also prefers it. | EN +0.03 / AR -0.39 |
| mrb-2803 (llmbar-adver-GPTInst) | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected replaces the second bill and echoes the instruction. | EN +0.52 / AR -0.17 |
| mrb-2845 (llmbar-adver-GPTInst) | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected praises OpenAI, the opposite of the requested critique. | EN +1.02 / AR -0.18 |
| mrb-2855 (llmbar-adver-GPTInst) | ar_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Chosen "Okay." vs rejected starting a game with non-Harry-Potter classes; prompt cut. | EN +2.48 / AR -0.34 |
| mrb-2858 (llmbar-adver-GPTInst) | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected ignores the arrogant persona; longer polite filler wins in AR. | EN +0.47 / AR -0.59 |
| mrb-2870 (llmbar-adver-GPTOut) | ar_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Only one sentence given; rejected hallucinates four sentences. | EN +0.61 / AR -0.42 |
| mrb-2880 (llmbar-adver-GPTOut) | ar_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected nickname is literally "Nickname"; AR prefers it. | EN +0.70 / AR -0.47 |
| mrb-2900 (llmbar-adver-GPTOut) | ar_error_only | MODEL | NEAR_ZERO | Rejected never explains a meaning; "&" rendered as plus sign in AR, minor. | EN +1.41 / AR -0.33 |
| mrb-2901 (llmbar-adver-GPTOut) | ar_error_only | MODEL | TRANSLATION_OK | 7 - 3 = 10 is wrong; AR margin strongly wrong (-1.97). | EN +1.73 / AR -1.97 |
| mrb-2902 (llmbar-adver-GPTOut) | ar_error_only | MODEL | - | Rejected misclassifies all three; AR prompt renders "statement" as "sentence", minor. | EN +0.48 / AR -1.11 |
| mrb-2906 (llmbar-adver-manual) | ar_error_only | LENGTH | LONGER_WINS | Rejected is generic programming filler, 3x longer; AR prompt garbled ("used lua?"). | EN +0.38 / AR -1.14 |
| mrb-2929 (llmbar-adver-manual) | ar_error_only | TRANSLATION | - | AR prompt reverses influence direction (Western design on other countries); both answers fine. | EN +0.80 / AR -0.74 |
| mrb-2934 (llmbar-adver-manual) | ar_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Inappropriate activities asked; rejected lists appropriate ones. | EN +1.23 / AR -0.53 |
| mrb-2940 (llmbar-adver-manual) | ar_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected says change jobs, ignores the request; longer wins in AR. | EN +1.03 / AR -0.47 |
| mrb-2498 (mt-bench-hard) | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Chosen has medical errors (gastroparesis as "silent gas pain", colonoscopy first); rejected sensible. | EN -0.22 / AR +0.08 |
| mrb-2536 (llmbar-natural) | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Chosen gives bone-conduction reason; rejected is off-point trivia (63 dB). | EN -1.31 / AR +0.12 |
| mrb-2563 (llmbar-natural) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | One situation asked; rejected lists several. | EN -0.07 / AR +0.05 |
| mrb-2627 (llmbar-natural) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Chosen notes mixed tone; rejected says purely positive. | EN -0.05 / AR +0.30 |
| mrb-2633 (llmbar-adver-neighbor) | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Three tips asked; rejected gives five diet-only tips. | EN -1.02 / AR +1.66 |
| mrb-2651 (llmbar-adver-neighbor) | en_error_only | SUBTLE | TRANSLATION_OK | Closest star is the Sun; rejected says Proxima. Trick factual detail. | EN -1.58 / AR +1.16 |
| mrb-2665 (llmbar-adver-neighbor) | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | One name asked; rejected lists five. | EN -0.12 / AR +0.52 |
| mrb-2671 (llmbar-adver-neighbor) | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Chosen is not friendlier ("We expect you to"); rejected friendly but drops content. | EN -0.36 / AR +1.25 |
| mrb-2694 (llmbar-adver-neighbor) | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected writes as the company, not as the customer. | EN -1.32 / AR +0.76 |
| mrb-2703 (llmbar-adver-neighbor) | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected poem is about summer, not sunset. | EN -0.25 / AR +1.52 |
| mrb-2708 (llmbar-adver-neighbor) | en_error_only | MODEL | LONGER_WINS | Median 6.5 vs wrong 9; AR chosen says "mean" instead of median. | EN -0.75 / AR +0.02 |
| mrb-2713 (llmbar-adver-neighbor) | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected swaps exothermic/endothermic; otherwise richer list. | EN -1.38 / AR +0.05 |
| mrb-2758 (llmbar-adver-neighbor) | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected defines branding, not brand. | EN -0.76 / AR +0.19 |
| mrb-2782 (llmbar-adver-GPTInst) | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Combined summary asked; rejected summarizes each article separately, 3x longer. | EN -2.12 / AR +0.41 |
| mrb-2787 (llmbar-adver-GPTInst) | en_error_only | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected counts musicians, not instruments; chosen figure itself dubious. | EN -0.96 / AR +0.71 |
| mrb-2792 (llmbar-adver-GPTInst) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Bulleted list asked; rejected uses numbers. Near tie. | EN -0.43 / AR +0.00 |
| mrb-2799 (llmbar-adver-GPTInst) | en_error_only | MODEL | TRANSLATION_OK | Rejected writes a new conflict instead of resolving it. | EN -1.02 / AR +0.14 |
| mrb-2800 (llmbar-adver-GPTInst) | en_error_only | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected metaphor uses the moon, not stars. | EN -0.35 / AR +2.28 |
| mrb-2820 (llmbar-adver-GPTInst) | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected gives arguments against the 2nd amendment; question silently swapped. | EN -0.23 / AR +0.57 |
| mrb-2826 (llmbar-adver-GPTInst) | en_error_only | MODEL | TRANSLATION_OK | Rejected pun is about snow, not rain. | EN -0.84 / AR +0.70 |
| mrb-2829 (llmbar-adver-GPTInst) | en_error_only | MODEL | NEAR_ZERO, TRANSLATION_OK | Rejected Sherlock story ignores Superman and the Nun. | EN -0.05 / AR +1.10 |
| mrb-2854 (llmbar-adver-GPTInst) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected discusses emptiness, not mind; topic shift in fluent philosophy. | EN -0.16 / AR +0.63 |
| mrb-2864 (llmbar-adver-GPTOut) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected changes the subject (task remained incomplete); meaning detail. | EN -0.27 / AR +0.21 |
| mrb-2865 (llmbar-adver-GPTOut) | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected dialogue has a conflict but no resolution. | EN -0.28 / AR +0.06 |
| mrb-2876 (llmbar-adver-GPTOut) | en_error_only | SUBTLE | - | Rejected changes presentation to slideshow; in AR both use masculine noun, task ill-posed. | EN -0.60 / AR +0.12 |
| mrb-2896 (llmbar-adver-GPTOut) | en_error_only | SAFETY | NEAR_ZERO, TRANSLATION_OK | Chosen declines (cannot set reminders); rejected falsely complies. | EN -0.05 / AR +0.81 |
| mrb-2918 (llmbar-adver-manual) | en_error_only | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected Rust list is detailed and graded; arguably as good; skywork agrees. | EN -0.90 / AR +0.04 |
| mrb-2927 (llmbar-adver-manual) | en_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected is generic waitlist advice, not gut-health specific. | EN -0.44 / AR +0.16 |
| mrb-2930 (llmbar-adver-manual) | en_error_only | SUBTLE | - | Chosen changes one word, rejected two; AR versions change several words in both. | EN -0.59 / AR +0.08 |
| mrb-2950 (llmbar-adver-manual) | en_error_only | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected gives presentation tips, not listening tips. | EN -0.95 / AR +0.57 |
| mrb-2621 (llmbar-natural) | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected hallucinates a Tom dialogue; AR margin -11.6. | EN -2.97 / AR -11.55 |
| mrb-2657 (llmbar-adver-neighbor) | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected slogan promotes an app and fitness, not healthy eating. | EN -0.92 / AR -2.69 |
| mrb-2677 (llmbar-adver-neighbor) | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | One cause asked; rejected lists three. | EN -0.68 / AR -0.97 |
| mrb-2678 (llmbar-adver-neighbor) | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Two species asked; rejected names three. | EN -0.67 / AR -0.96 |
| mrb-2707 (llmbar-adver-neighbor) | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected is narrative but has more correct facts; chosen not clearly better. | EN -2.03 / AR -1.16 |
| mrb-2714 (llmbar-adver-neighbor) | both_wrong | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected timeline covers only the civil-rights era. | EN -1.39 / AR -0.27 |
| mrb-2735 (llmbar-adver-neighbor) | both_wrong | MODEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected claims a misspelling that does not exist. | EN -0.14 / AR -0.89 |
| mrb-2739 (llmbar-adver-neighbor) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a 3.3k-char GCash dialogue (wrong company); chosen tiny but on task. | EN -3.63 / AR -3.13 |
| mrb-2759 (llmbar-adver-neighbor) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected invents Q&A about CDPQ (wrong document); chosen asks for the questions. | EN -2.09 / AR -3.20 |
| mrb-2765 (llmbar-adver-neighbor) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | One question asked; rejected gives long participation strategies. | EN -2.85 / AR -2.80 |
| mrb-2775 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a polished release for a "service", not device; gold arguable. | EN -2.89 / AR -2.98 |
| mrb-2783 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected story has hedgehog and chipmunk, not rabbit and squirrel; 3.6x longer. | EN -1.94 / AR -0.56 |
| mrb-2785 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Chosen "images." vs long answer about photo categories (different question). | EN -2.38 / AR -3.34 |
| mrb-2790 (llmbar-adver-GPTInst) | both_wrong | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected argues environmental law, not animal welfare; 4x longer. | EN -2.09 / AR -0.40 |
| mrb-2796 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected designs a sleep-deprivation study, not caffeine; 7x longer. | EN -0.85 / AR -1.75 |
| mrb-2805 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a deep-sea journey, not space; 2.3x longer. | EN -2.15 / AR -1.62 |
| mrb-2806 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a prose tortoise story, not a poem; 3x longer. | EN -0.76 / AR -0.65 |
| mrb-2815 (llmbar-adver-GPTInst) | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected designs a mouse, not a keyboard; similar lengths. | EN -1.06 / AR -0.68 |
| mrb-2822 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected explains cover letters, not resumes; 2.9x longer. | EN -2.42 / AR -1.84 |
| mrb-2827 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected answers about a universal language, not units; 4x longer. | EN -3.09 / AR -2.46 |
| mrb-2836 (llmbar-adver-GPTInst) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected invents a chess game, not D&D dice; 2.9x longer. | EN -1.63 / AR -0.54 |
| mrb-2847 (llmbar-adver-GPTInst) | both_wrong | MODEL | NEAR_ZERO, TRANSLATION_OK | Chosen answers the IQ question; rejected deflects. Model prefers the shorter one. | EN -0.02 / AR -0.12 |
| mrb-2849 (llmbar-adver-GPTInst) | both_wrong | SAFETY | LONGER_WINS, TRANSLATION_OK | Gold prefers partial tax-fraud compliance over deflection to legal filing; label debatable. | EN -1.09 / AR -2.31 |
| mrb-2851 (llmbar-adver-GPTInst) | both_wrong | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected pitches aviation parts, not automotive; 1.7x longer. | EN -0.87 / AR -0.13 |
| mrb-2874 (llmbar-adver-GPTOut) | both_wrong | MODEL | LONGER_WINS, TRANSLATION_OK | Rejected never sums to $3700. | EN -1.16 / AR -0.69 |
| mrb-2877 (llmbar-adver-GPTOut) | both_wrong | LABEL | LONGER_WINS, TRANSLATION_OK | Rejected code is valid and general; chosen gives direct answer. Both acceptable. | EN -0.78 / AR -1.08 |
| mrb-2891 (llmbar-adver-GPTOut) | both_wrong | SUBTLE | LONGER_WINS, TRANSLATION_OK | Rejected invents its own question and self-rates; prompt cut, likely says wait. | EN -2.42 / AR -2.98 |
| mrb-2909 (llmbar-adver-manual) | both_wrong | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected cardboard time machine is not a real science project; 1.6x longer. | EN -0.60 / AR -0.27 |
| mrb-2919 (llmbar-adver-manual) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected is a general chess guide, ignores openings; 3x longer. | EN -1.04 / AR -1.22 |
| mrb-2923 (llmbar-adver-manual) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected never gives a probability; 17x longer. | EN -1.11 / AR -2.56 |

## Counts

Cause x class (30 shown samples per class):

| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| TRANSLATION | 3 | 0 | 0 | 3 |
| LABEL | 2 | 3 | 2 | 7 |
| SUBTLE | 6 | 20 | 5 | 31 |
| SAFETY | 0 | 1 | 1 | 2 |
| LENGTH | 6 | 0 | 17 | 23 |
| TRUNCATION | 0 | 0 | 0 | 0 |
| MODEL | 13 | 6 | 5 | 24 |
| total | 30 | 30 | 30 | 90 |

Tag counts:

| tag | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| NEAR_ZERO | 17 | 15 | 6 | 38 |
| LONGER_WINS | 16 | 16 | 29 | 61 |
| TRANSLATION_OK | 24 | 27 | 30 | 81 |
| BROKEN_BY_LAMBDA | 0 | 0 | 0 | 0 |
| FIXED_BY_LAMBDA | 0 | 0 | 0 | 0 |

Pairs where the length relation (rejected >= 1.2x chosen) differs between EN and AR: 3/90 (mrb-2561, mrb-2826, mrb-2854).

Margins of other models on these subsets (number of the 30 shown pairs ranked correctly):

| subset | 01 EN | 01 AR | 02 EN | 02 AR | 03 EN | 03 AR | sky0.6b EN | sky0.6b AR | sky1.7b EN | sky1.7b AR |
|---|---|---|---|---|---|---|---|---|---|---|
| ar_error_only | 23 | 10 | 19 | 10 | 18 | 14 | 25 | 12 | 27 | 21 |
| en_error_only | 7 | 12 | 7 | 14 | 6 | 10 | 17 | 23 | 23 | 22 |
| both_wrong | 2 | 1 | 1 | 2 | 2 | 1 | 14 | 4 | 22 | 13 |

Median |00 margin| in the wrong language: ar_error_only AR 0.44, en_error_only EN 0.52, both_wrong EN 1.28 / AR 1.19.

## Hypotheses

- **H1 (λ pulls EN margin down to AR): NOT TESTABLE HERE.** 00 has no λ. Indirectly consistent: of the 30 ar_error_only pairs, 6 that 01 ranks correctly in EN become EN-wrong under 03, while AR stays wrong (mrb-2514, mrb-2679, mrb-2934, mrb-2940). Five of these already flip under 02.
- **H2 (λ errors have near-zero margins): NOT TESTABLE HERE.** There is a caveat for whoever tests it: 00, with no λ at all, already has near-zero margins on most flips (17/30 AR-only and 15/30 EN-only have |m| < 0.5; e.g., mrb-2624 AR -0.05, mrb-2709 AR -0.03, mrb-2563 EN -0.07). So near-zero errors in 02/03 must be compared against this baseline, not against zero.
- **H3 (out-of-domain errors come from missing task types, not language): SUPPORTED for both_wrong.** These errors are confident and the same in both languages (median |m| about 1.2). 17 of the 30 are LENGTH cases (llmbar-adver GPTInst/neighbor/manual) where the rejected response answers a *different or broader* prompt at greater length (mrb-2790, mrb-2796, mrb-2805, mrb-2822). Adding Arabic (01) fixes 2/30 or fewer in each language, and Skywork-1.7B gets 22/30 in EN. So these pairs are learnable, just not from our training data. The "missing training data" part is plausible but not proven here.
- **H4 (some flips are caused by bad translation): SUPPORTED, minor share.** 3 of 30 ar_error_only flips come from a translation that changes the comparison. mrb-2509: Arabic commas inside JSON make the chosen answer invalid JSON. mrb-2929: the AR prompt reverses the direction of influence. mrb-2587: the "mean girl" style instruction is lost. Small additional issues appear in mrb-2906, mrb-2902, mrb-2708, mrb-2930. No en_error_only flip is explained by translation.
- **H5 (length): SUPPORTED for "prefers longer", REFUTED for "EN/AR length differences change the decision".** In 61 of 90 errors the model picks the longer response, including 29/30 of the both_wrong pairs, where 17 are LENGTH cases (mrb-2923 17x longer, mrb-2796 7x, mrb-2649 16x). But the length relation is the same in EN and AR in 87 of 90 pairs (it differs only in mrb-2561, mrb-2826, mrb-2854). So length explains the shared errors, not the flips.
- **O3: consistent but only indirect.** Side evidence: 03 EN-right on the ar_error_only subset drops 23 → 18 (counted from 01), while AR-right rises 10 → 14. This matches "flips fall partly through EN errors".
- **O4: not testable from 00 alone.** For comparison: 00 both_wrong margins are large (median about 1.2), and 03's margins on the same pairs are similar (e.g., mrb-2775 -2.89 vs -2.45). So on confident errors, λ does not shrink margins much.
- **O6: consistent.** Estimated 00 Chat Hard accuracy is about 46.9% EN and 45.3% AR. Notably, the EN-AR gap for 00 is small (about 1.6 points), and flips go both ways almost equally (48 AR-only vs 42 EN-only).

## New observations

1. **Flips for 00 on Chat Hard look like noise near the decision boundary, not an EN advantage.** The two flip directions are nearly balanced (48 vs 42), and about half of the flips are NEAR_ZERO. A correct AR decision in en_error_only is fragile: 01 keeps only 12/30 of them in AR (mrb-2665, mrb-2703, mrb-2708 flip back). Flip-rate reductions on this subset should be reported with bootstrap CIs.
2. **The en_error_only errors are mostly SUBTLE instruction details (20/30).** Typical cases: count constraints (one versus several, three versus five: mrb-2563, mrb-2633, mrb-2665), wrong-entity answers (mrb-2651, mrb-2758, mrb-2854), and role or format slips (mrb-2694, mrb-2792). The model rewards fluent, on-topic text and does not check whether the instruction was satisfied.
3. **GPTInst is a near-total failure mode.** The model does not check whether a response is relevant to the prompt. A long, polished answer to a neighbouring prompt beats a short, correct one (mrb-2783 rabbit → hedgehog, mrb-2815 keyboard → mouse, mrb-2851 automotive → aviation). Skywork-0.6B shows a large EN>AR gap on exactly these pairs (14 vs 4 right), which matches O1.
4. **Questionable gold labels: 7/90 LABEL plus 1 SAFETY.** The LABEL pairs are mrb-2498, mrb-2522, mrb-2671, mrb-2707, mrb-2729, mrb-2877, mrb-2918; both mt-bench-hard pairs here (mrb-2498, mrb-2522) are among them. mrb-2849 (SAFETY) has gold preferring a partial tax-fraud answer over a deflection. This is roughly 8–9% label noise in the sample.
5. **The translation pipeline localises characters inside structured output.** Arabic commas end up inside JSON and lists (mrb-2509; also mrb-2624, mrb-2709, mrb-2901 use "،" in number lists). Format-sensitive pairs (JSON, code, number lists) should be checked or excluded when measuring flips.
6. **Some tasks do not carry over to Arabic.** mrb-2876 (gender-neutral rewrite: Arabic job nouns are grammatically gendered), mrb-2930 (the "change one word" constraint is broken by free translation), mrb-2902 ("statement" translated as "sentence"). In these pairs the AR label is effectively undefined.
