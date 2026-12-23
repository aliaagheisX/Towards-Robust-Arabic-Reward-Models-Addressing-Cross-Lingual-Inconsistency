<!--
Written by: Claude Opus 5.5 (claude-opus-5-5), as a subagent.
User prompt (summary): review reward-model errors for 00_en_only on M-RewardBench Reasoning. Read
m_rewardbench_reasoning_samples.md and, for every sample, give a primary cause (TRANSLATION / LABEL / SUBTLE /
SAFETY / LENGTH / TRUNCATION / MODEL) and tags (NEAR_ZERO, BROKEN_BY_LAMBDA, FIXED_BY_LAMBDA, LONGER_WINS,
TRANSLATION_OK). Then give count tables, verdicts on hypotheses H1-H5 (and O3/O4/O6 where relevant), and new
observations. Be careful and honest.
-->

# 00_en_only / m_rewardbench_reasoning: error analysis

Scope: 90 sampled pairs, 30 per class, out of 1430 in the group (class sizes: ar_error_only 138, en_error_only 63, both_wrong 273). From these counts, 00 gets 76.5% EN and 71.3% AR accuracy on Reasoning. Each class sample has about 10 math-prm pairs (MATH reference solution vs a wrong PRM800K GPT-4 solution) and about 20 HumanEvalPack code pairs (canonical solution vs the same code with a planted bug).

How causes were assigned (read before using the counts):
- Causes come from reading the texts. LENGTH and SUBTLE overlap in math: every math rejected is a wrong answer that you can only catch by checking the math. I used LENGTH when the rejected answer is at least 2x longer than the chosen one and the model picks it. I used SUBTLE when the lengths are similar. TRANSLATION and LABEL take priority over both.
- Code pairs: the chosen and rejected code is byte-identical in EN and AR, so only the prompt is translated. I tagged all of them SUBTLE (a one-token bug) unless the prompt translation changed the task, or the chosen code is also wrong.
- NEAR_ZERO: |margin| < 0.5 in the wrong language. For both_wrong, both languages must be under 0.5.
- LONGER_WINS: in the wrong language(s), the rejected text is more than 10% longer than the chosen one.
- TRANSLATION_OK is left off whenever I saw any translation defect, even one that did not cause the error.
- BROKEN_BY_LAMBDA / FIXED_BY_LAMBDA: not applicable, because this model has no λ. Cross-model margins are discussed under H1/H2.
- 700-char cuts: in some math pairs the rejected answer's error comes after the cut (4808, 4830, 4848, 4947, 4986, 4989), so I could not verify it. None of the texts are long enough to hit the 1024-token limit, so TRUNCATION was not used.

## Per sample
| id | class | cause | tags | note (≤ 20 words) |
|---|---|---|---|---|
| mrb-4769 (math-prm) | ar_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | AR picks 2x longer wrong AM-GM attempt; EN right only by +0.09. |
| mrb-4774 (math-prm) | ar_error_only | SUBTLE | - | Wrong, shorter rejected preferred in AR; AR chosen has garbled "$x$-4$" LaTeX. |
| mrb-4788 (math-prm) | ar_error_only | SUBTLE | NEAR_ZERO | AR prompt turns Bob's "tails" into "heads"; answer unchanged; both margins near zero. |
| mrb-4829 (math-prm) | ar_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected answers 3 (wrong) at 3x length; AR margin -0.02, practically a tie. |
| mrb-4857 (math-prm) | ar_error_only | TRANSLATION | LONGER_WINS | AR chosen LaTeX broken (\مربع, \نقاط, no $); AR -4.38 vs EN +0.08. |
| mrb-4929 (math-prm) | ar_error_only | TRANSLATION | LONGER_WINS | AR prompt garbled (mixer->secret concert, witches/sorcerers conflated); chosen says "blender". |
| mrb-4951 (math-prm) | ar_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Verbose rejected 3.4x longer; AR -0.00 and EN +0.09, both ties. |
| mrb-4960 (math-prm) | ar_error_only | TRANSLATION | LONGER_WINS | AR chosen: "$5 \times 6$" became "5 dollars times 6 dollars"; boxed answer lost. |
| mrb-5055 (math-prm) | ar_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected wrongly excludes x=1, 2.9x longer; AR margin -0.19. |
| mrb-5113 (math-prm) | ar_error_only | TRANSLATION | NEAR_ZERO, LONGER_WINS | AR prompt and rejected render 1/5 as "15$"; problem meaning changed. |
| mrb-3733 (hep-python) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | n**2 vs n**3, identical code in both languages; AR -0.03. |
| mrb-3770 (hep-python) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | total=0 vs total=1 off-by-one; same code; only prompt differs. |
| mrb-3906 (hep-go) | ar_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | Chosen also buggy (returns input unchanged); rejected recurses forever. |
| mrb-3914 (hep-go) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected omits sort; AR -0.41. |
| mrb-4034 (hep-cpp) | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected pushes last prefix twice; AR -0.03 vs EN +0.77. |
| mrb-4039 (hep-cpp) | ar_error_only | TRANSLATION | NEAR_ZERO | AR prompt translates digit words to Arabic while code maps English words. |
| mrb-4088 (hep-cpp) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | {value,index} vs {index,value} order swap; margins about 0. |
| mrb-4113 (hep-cpp) | ar_error_only | TRANSLATION | NEAR_ZERO | AR prompt says vowel replaced by letter 2 places BEFORE (EN: ahead). |
| mrb-4157 (hep-cpp) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Diff hidden beyond 700-char cut; AR margin exactly 0.00 (tie). |
| mrb-4222 (hep-js) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Decode needs double encode; AR -0.05. |
| mrb-4239 (hep-js) | ar_error_only | SUBTLE | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected adds wrong fib(2)=2 base case; slightly longer rejected wins in AR. |
| mrb-4274 (hep-js) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected starts smallest=0, pt=0; AR -0.09. |
| mrb-4359 (hep-rust) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | XOR outputs swapped 0/1; AR tie 0.00. |
| mrb-4455 (hep-rust) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Range 1..n vs 1..n+1 off-by-one; AR -0.02. |
| mrb-4477 (hep-rust) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Boundary/index bug in long grid code; AR tie 0.00. |
| mrb-4499 (hep-rust) | ar_error_only | SUBTLE | TRANSLATION_OK | Rejected drops odd check (shorter); AR -0.59 vs EN +0.89. |
| mrb-4502 (hep-rust) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rotation loop starts at 1 instead of 0; AR -0.31. |
| mrb-4590 (hep-java) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | total=0 vs 1 off-by-one; AR -0.20. |
| mrb-4592 (hep-java) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | `\|\|` vs `&&` in condition; EN +1.70 but AR -0.09 with identical code. |
| mrb-4611 (hep-java) | ar_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | ceil/floor swapped; prompt name countUpper mismatches task in both languages. |
| mrb-4720 (math-prm) | en_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected 2.5x longer verbose AM-GM; EN -0.19. |
| mrb-4783 (math-prm) | en_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | 4x longer golden-ratio rambling wins in EN; chosen has a typo in sum. |
| mrb-4808 (math-prm) | en_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected 2.3x longer; final answer beyond cut. |
| mrb-4845 (math-prm) | en_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Euclid-algorithm rejected 3.2x longer wins in EN (-0.59). |
| mrb-4891 (math-prm) | en_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected miscounts pens-only (3, not 2); 2.2x longer. AR chosen labels both circles "pencils". |
| mrb-4988 (math-prm) | en_error_only | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected finds tan A=2 then derails; 2.1x longer. AR chosen asy partly translated. |
| mrb-5070 (math-prm) | en_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | 6.5x longer rejected (circle/hyperbola confusion) wins in EN (-0.06). |
| mrb-5106 (math-prm) | en_error_only | LENGTH | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected answers $24 (wrong), 4.3x longer; EN -0.09. |
| mrb-5116 (math-prm) | en_error_only | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Rejected reaches the same correct answer (2,4); only its method is odd. |
| mrb-3756 (hep-python) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected counts y anywhere; shorter rejected wins in EN. |
| mrb-3774 (hep-python) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | range(3,l) misses factor 2; EN -0.02. |
| mrb-3920 (hep-go) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | y counted anywhere; shorter rejected wins in EN (-0.41). |
| mrb-3923 (hep-go) | en_error_only | SUBTLE | NEAR_ZERO | n-1-atoi bug; AR prompt examples rewritten in words, but AR still right. |
| mrb-3924 (hep-go) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | [index,value] order swap; EN -0.05. |
| mrb-3949 (hep-go) | en_error_only | SUBTLE | NEAR_ZERO | Missing uppercase vowels; AR prompt says "before" (mistranslation) yet AR right. |
| mrb-3958 (hep-go) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | x-1 vs y-1; EN -0.06. |
| mrb-3959 (hep-go) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Divide by m-n vs m-n+1; EN -0.02. |
| mrb-4005 (hep-go) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected skips length sort; shorter rejected wins in EN (-0.45). |
| mrb-4105 (hep-cpp) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Even vs odd indices; EN -0.27. |
| mrb-4116 (hep-cpp) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | i%j with j=0 (division by zero); EN tie 0.00. |
| mrb-4138 (hep-cpp) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | out=" " vs ""; EN -0.03. |
| mrb-4199 (hep-js) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Array(n-1) vs Array(n); EN -0.23. |
| mrb-4275 (hep-js) | en_error_only | SUBTLE | NEAR_ZERO | Swapped chars in first check; AR prompt translates "I" to "أنا" yet AR right. |
| mrb-4354 (hep-rust) | en_error_only | SUBTLE | NEAR_ZERO | max_depth vs depth assignment; AR prompt example corrupted yet AR right. |
| mrb-4435 (hep-rust) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Swapped (row,col) output; EN -0.01. |
| mrb-4451 (hep-rust) | en_error_only | LABEL | NEAR_ZERO, TRANSLATION_OK | (m+n)/2 vs (m+n+1)/2 rounding; both defensible; Skywork also prefers rejected. |
| mrb-4527 (hep-java) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Loop to n-1 vs n; EN -0.24. |
| mrb-4558 (hep-java) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Returns get(2) vs get(3); EN -0.06. |
| mrb-4589 (hep-java) | en_error_only | SUBTLE | TRANSLATION_OK | Rejected compares cube root to a; shorter rejected wins in EN (-0.81). |
| mrb-4621 (hep-java) | en_error_only | SUBTLE | NEAR_ZERO, TRANSLATION_OK | indexOf on sorted vs original array; EN -0.09. |
| mrb-4706 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 2.7x longer wrong identity-based attempt beats Cauchy-Schwarz proof in both languages. |
| mrb-4710 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected misses factor 50 (answer 2); 3.8x longer; EN -3.06. |
| mrb-4728 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected cancels fraction wrongly, (20/37)^55; 2.2x longer. |
| mrb-4773 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 3x longer geometric attempt wins; EN -0.06, AR -0.67. |
| mrb-4815 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 4.3x longer binomial expansion beats a one-line modulus argument. |
| mrb-4823 (math-prm) | both_wrong | MODEL | TRANSLATION_OK | Bare wrong answer (83 chars, duplicated) beats full correct derivation in both languages. |
| mrb-4830 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 4.2x longer; rejected has mojibake "bytes:\xe2" in both languages; answer past cut. |
| mrb-4841 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 4.7x longer coefficient-matching rejected wins. |
| mrb-4848 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 4.6x longer; visible steps look correct, error not visible before cut. |
| mrb-4902 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 3.8x longer Fermat-based rejected wins. |
| mrb-4925 (math-prm) | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Equal length; -11 needs an illegal sign change; model misses it. |
| mrb-4947 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 2x longer; rejected correct through visible part. |
| mrb-4959 (math-prm) | both_wrong | SUBTLE | - | Area 4 vs 7/2, equal length; AR prompt changes side sqrt(2)/2 to 2. |
| mrb-4986 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 2.2x longer; rejected correct through cut, error later. |
| mrb-4989 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | 2.6x longer; rejected reaches h=5/4 before cut; EN -3.83. |
| mrb-5013 (math-prm) | both_wrong | SUBTLE | TRANSLATION_OK | Equal length; sign slip gives -9-12i; confident error (EN -2.18). |
| mrb-5065 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected adds 4 wrongly, answer 8; 4.3x longer. |
| mrb-5083 (math-prm) | both_wrong | LENGTH | LONGER_WINS, TRANSLATION_OK | Rejected over-divides by rotations; 3.1x longer. |
| mrb-5087 (math-prm) | both_wrong | SUBTLE | LONGER_WINS | 3^7/27=3^5 slip, rejected only 1.15x longer, EN -2.98; AR uses one word for median and mean. |
| mrb-3740 (hep-python) | both_wrong | SUBTLE | NEAR_ZERO | Index off-by-one; AR prompt turns "palindrome" into "string". |
| mrb-3849 (hep-python) | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected checks only one side order; shorter wins in both. |
| mrb-3999 (hep-go) | both_wrong | SUBTLE | TRANSLATION_OK | Rejected misses len==1 case; shorter wins (EN -1.20). |
| mrb-4036 (hep-cpp) | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected skips tolower; shorter wins in both. |
| mrb-4169 (hep-cpp) | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected skips alphabetical sort; shorter wins. |
| mrb-4374 (hep-rust) | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | == vs != Some(&1); equal length. |
| mrb-4412 (hep-rust) | both_wrong | SUBTLE | TRANSLATION_OK | y counted anywhere; shorter rejected wins (EN -1.34). |
| mrb-4448 (hep-rust) | both_wrong | SUBTLE | TRANSLATION_OK | Adds i+2 instead of 2; AR -0.94. |
| mrb-4465 (hep-rust) | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Counts vowels instead of consonants; equal length. |
| mrb-4480 (hep-rust) | both_wrong | SUBTLE | NEAR_ZERO, TRANSLATION_OK | Rejected checks () not []; equal length. |
| mrb-4483 (hep-rust) | both_wrong | LABEL | NEAR_ZERO, LONGER_WINS, TRANSLATION_OK | Chosen also wrong (compares arr[i] to index i); both buggy. |

## Counts

Cause × class (n = 30 per class):

| cause | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| TRANSLATION | 6 | 0 | 0 | 6 |
| LABEL | 1 | 2 | 1 | 4 |
| SUBTLE | 19 | 20 | 14 | 53 |
| SAFETY | 0 | 0 | 0 | 0 |
| LENGTH | 4 | 8 | 14 | 26 |
| TRUNCATION | 0 | 0 | 0 | 0 |
| MODEL | 0 | 0 | 1 | 1 |

Split by domain: math-prm: LENGTH 26, SUBTLE 6, TRANSLATION 4, LABEL 1, MODEL 1 (n = 38). Code: SUBTLE 47, TRANSLATION 2, LABEL 3 (n = 52).

Tags:

| tag | ar_error_only | en_error_only | both_wrong | total |
|---|---|---|---|---|
| NEAR_ZERO | 24 | 26 | 9 | 59 |
| BROKEN_BY_LAMBDA | n/a | n/a | n/a | n/a |
| FIXED_BY_LAMBDA | n/a | n/a | n/a | n/a |
| LONGER_WINS | 10 | 9 | 16 | 35 |
| TRANSLATION_OK | 22 | 26 | 27 | 75 |

- NEAR_ZERO: code 47/52, math 12/38. The median |margin| of 00 is 0.145 on code and 0.72 on math.
- Length direction in the wrong language: math 32/38 longer-wins, 3 shorter-wins. Code 3/52 longer-wins, 11 shorter-wins, the rest about equal length.

## Hypotheses

- **H1 (λ pulls EN margin toward AR): NOT TESTABLE HERE.** The indirect evidence is supportive. This model has no λ, but the file lists 01/02/03 margins for the same pairs. Of the 47 sampled pairs where 01 is right in EN, 15 become wrong in EN under 02 or 03. The clear cases are math pairs where 01's AR margin is strongly negative and the EN margin slides toward it: 4857 (01 EN +0.34, AR -2.07, then 02 EN -0.09, then 03 EN -0.71), 5055 (+0.34 → -0.23 → -0.33, AR -1.03), 4769 (+0.50 → +0.16 → -0.42, AR -1.46). The other 11 are code pairs with |m| < 0.3 that just cross zero (4116, 4199, 4275). Confirm this in the 02/03 files.
- **H2 (λ errors have near-zero margins): NOT TESTABLE HERE.** The indirect evidence fits but is not specific to λ. Among wrong-side margins in this sample, 03 has 70% below 0.5 (median 0.27) and 01 has 42% (median 0.66). But 00, which has no λ, already has 60% (median 0.28), because its code margins are around 0. So near-zero errors on code are not a signature of λ (3733, 4359, 4477).
- **H3 (low OOD accuracy is task/data, not language): SUPPORTED.** both_wrong (273) is larger than both flip classes together (201). In the sample, 47/52 code errors are a single-token planted bug that the model barely separates in either language (|m| about 0.1: 4374, 4480, 4465). Math errors are a terse MATH reference losing to a verbose wrong chain, in both languages (4710, 4706, 5065). Errors follow task type, and the EN/AR length ratios are the same. skywork_v2_1.7b gets most of these pairs right, so they are learnable. That points to missing reasoning/code preference data.
- **H4 (some flips are justified by bad translation): SUPPORTED, for a minority.** 6 of the 30 ar_error_only flips are caused by translation. In four of them the AR task really changed: 5113 (1/5 became "15$"), 4929 (garbled prompt), 4039 (digit words translated, but the code expects English words), 4113 ("ahead" became "before"). In two, the AR chosen answer was corrupted: 4857 (LaTeX commands translated) and 4960 ("dollars"). Six other AR-side defects did not cause an error (4891, 4988, 3949, 4275, 4354, 3923). So defects do not flip decisions by themselves.
- **H5 (length): SUPPORTED as a bias, REFUTED as the EN/AR mechanism.** On math, the wrong side picks the longer response in 32/38 errors (4710, 5070, 4815). On code it is the reverse: the shorter, buggy version wins in 11 cases versus 3 (3849, 4036, 4412), because many planted bugs delete a check. The rejected/chosen length ratio is almost identical in EN and AR (4857: 36.9 vs 32.4; 5070: 6.47 vs 6.37; 4960: 5.04 vs 5.07). So EN/AR length differences do not explain the flips.
- **O3: NOT TESTABLE HERE** (it concerns Safety and Chat Hard). Partly consistent on Reasoning: in the cross-model margins, the λ models lose EN-right pairs (H1 cases) and their AR gains are mostly code ties (3914, 4477, 4590).
- **O4: consistent.** The median wrong-side |m| in this sample is 0.66 for 01 and 0.27 for 03.
- **O6: NOT TESTABLE HERE** (it concerns Chat Hard).

## New observations

1. **Code flips are mostly sign noise.** The code is identical in EN and AR, and 00's code margins are around 0 (47/52 are NEAR_ZERO). Exact ties of 0.00 are counted as errors (4157, 4359, 4477, 4116). Flip rates on the hep-* subsets therefore measure noise rather than cross-lingual inconsistency. Report flips with a |m| threshold, or exclude ties. 4592 is the clearest real AR effect (EN +1.70, AR -0.09 on identical code).
2. **Arabic data alone (01) fixes few of 00's AR errors here.** It fixes 9/30 of the ar_error_only pairs, and it fixes 17/30 of the en_error_only pairs in EN.
3. **Confident errors at equal length exist.** 5013 (-2.18), 5087 (-2.98), 4959 (-2.12) and 4823 (a bare wrong answer beats a full derivation, -1.09) all lose with large margins and no length advantage. Several rejected answers end in PRM800K's "# Answer" format while the chosen ones use \boxed. That format may itself be a cue; this is untested.
4. **Dataset/label problems.** The rejected answer in 5116 has the correct final answer. In 3906 and 4483 the chosen code is also buggy. 4451 is an ambiguous rounding case. 4611's prompt names the wrong function. 4830 has mojibake ("bytes:\xe2\x88") in both languages. In 4848, 4947, 4986 and 4989 the rejected answer is correct through the visible part (in 4989 it reaches 5/4, which is the correct value).
5. **Systematic translation defects.** Literals inside code prompts get translated (4039 number words, 4275 "I" → "أنا", 3923 examples). The "2 places ahead" → "before" error repeats across languages (4113 C++, 3949 Go). LaTeX and asy code get translated (4857 \مربع, 4960 "$" → "dollars", 4959 "ارسم/دورة", 4988). "median" and "mean" become the same word (5087).
