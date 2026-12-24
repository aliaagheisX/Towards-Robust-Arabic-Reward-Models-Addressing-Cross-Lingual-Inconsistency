<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "then recommend how to write methadology like techincal
writing like recommend multiple styles and ways write it in md inside docs it should follow best practices and how to
write techincal paper". Updated by Claude Opus 5.5, user prompt: "let's update it I like from Recommendation
part I like D, C, A". Metric formulas copied from src/metrics.py; loss formulas from src/train_rm_server.py. -->

# How to write the Methodology section

The Methodology section has one job: **a reader could re-implement every number in the paper from this section and the
setup table**. If it does that, it's done. It doesn't need to be long.

Current state of `docs/paper/egpaper_final.tex`:
- *Datasets*: done.
- *Evaluation Metrics*: **empty**. Drafts in §4 below.
- The training objectives sit under *Experimental Setup*. They're method, not setup: move them into Methodology (§3).

---

## 1. Best practices (checklist)

**Content**
- [ ] **Method, not results.** No numbers from evaluations here. Numbers that *define* the method are fine: λ, clamp
      range, the 1.2 length ratio.
- [ ] **One sentence of motivation per component, then the definition.** "To test whether X, we Y." Leave the long why
      for the Introduction.
- [ ] **Every design choice that changes a number is stated.** Clamping range, which side is detached, how groups are
      weighted, how ties are counted (`m > 0` is right, so `m = 0` counts as wrong), how pairs with a missing side are
      dropped, how the validation subsample is drawn.
- [ ] **Hyperparameters go in a table, not in prose.** You already have the setup and runs tables; reference them.
- [ ] **Baselines are described as fairly as your own method**: same data, same budget, or say why not.
- [ ] **State known limitations of the metrics.** Flip has a floor set by translation errors (H4); say so where flip is
      defined.

**Notation**
- [ ] **Define every symbol once, before it's used, and never reuse it.** Right now $f$, $m_w$ and $\omega$ are each
      defined only under their own equation. Prefer one notation paragraph at the top (Style D below).
- [ ] **Language as a subscript**, consistently: $m_{en}$, $m_{ar}$, $\mathrm{BT}_{en}$. Upright text in subscripts:
      `m_{\text{en}}` reads better than `m_{en}` (italic e·n).
- [ ] **Number only the equations you reference.** Use `equation*` for the rest.
- [ ] **Equations are part of sentences**: end them with a comma or period and continue with "where …".

**Names**
- [ ] **One name per thing across text, tables and figures**: "margin matching", "detached", "length balancing",
      "selective correction", "BT EN+AR". The plot names in `experiments/eval/config.yaml → plot.names` must match.
- [ ] **Introduce acronyms once** (BT = Bradley–Terry, RM = reward model) and don't redefine them.

**Style**
- [ ] **Tense:** present for what the method *is* ("the loss penalizes…"), past for what you *did* ("we trained for one
      epoch").
- [ ] **"We"** for your choices; passive voice only when the agent doesn't matter.
- [ ] **Short sentences, one idea each.** Cut "in order to", "it is worth noting that", "novel", "robust" (unless
      measured).
- [ ] **Concrete over abstract:** "the English margin receives no gradient", not "English is treated as an anchor".
- [ ] **Forward references are fine** ("results in Sec. 5"); backward re-explanations are not.

---

## 2. Four ways to organize it

### Style A: Pipeline (top-down)
Data → model → objectives → metrics, in the order things happen.
- **Good for:** readers new to reward models; this paper's course-project audience.
- **Risk:** the objectives become a list with no reason for the order.

### Style B: Hypothesis-driven
Open with the hypotheses (H1 the penalty pulls English down, H2 shrinking margins is an easy way out, H5 length). Each
objective is introduced as the test of one hypothesis.
- **Good for:** this project. Detached, length balancing and selective correction each exist *because* of a specific
  hypothesis.
- **Risk:** it reads like a lab notebook if the hypotheses aren't stated crisply. Keep each to one line.

### Style C: Ablation ladder
Start from the plainest model and add one change per step:
BT EN only → +Arabic pairs → +margin matching (λ) → detached / selective correction / length balancing.
- **Good for:** making the comparison table self-explanatory. Each row differs from its parent in exactly one thing, and
  your `compare:` list in the eval config is already this ladder.
- **Risk:** the ladder implies an order of importance that the results may not support.

### Style D: Formal problem setting first
A short "Problem setting and notation" subsection defines $x, y_c, y_r, r_\theta, m_\ell$, flip and BT once. Every later
subsection then only adds its own term.
- **Good for:** short, unambiguous equations; reviewers who skim to the math.
- **Risk:** too dry if there is no motivation sentence.

### Chosen: D + A + C
- **D (notation first)** is the skeleton: one subsection defines every symbol, the BT loss, the margin and flip.
- **A (pipeline)** sets the order of the subsections: data → model → objectives → metrics.
- **C (ablation ladder)** sets the order *inside* Training objectives: each objective is written as its parent plus
  one change.

B is not used as a structure. The hypotheses stay in the Introduction. Methodology can still point to them in a clause
("this isolates H1"), but it doesn't open with them.

As section headings:

```
3 Methodology
3.1 Problem setting and notation        (D: x, y_c, y_r, r_theta, m_l, flip, BT -- defined once)
3.2 Datasets                            (A step 1: existing table + bullets, leakage filter)
3.3 Reward model                        (A step 2: Qwen3-0.6B + LoRA + scalar head; details -> Table setup)
3.4 Training objectives                 (A step 3, written as a C ladder)
    BT EN only              - root of the ladder
    BT EN+AR                - parent + Arabic pairs
    Margin matching         - parent + lambda * match term, lambda in {0.1, 0.5}
    Detached matching       - matching, English margin detached
    Selective correction    - BT EN+AR + penalty on flipped pairs only (instead of the match term)
    Length balancing        - BT EN+AR with length-ratio weights omega_l
3.5 Evaluation metrics                  (A step 4: consistency first, then accuracy; bootstrap)
4 Experimental setup                    (hardware, hyperparameters, runs table only)
```

Rules for writing the ladder:
- **Name the parent** in the first sentence of each objective: "Detached matching is margin matching with …".
- **State exactly one change**, as an equation term that is added, removed or replaced. Don't restate the parent's
  full loss; write $\mathcal{L} = \mathcal{L}_{\text{parent}} + \ldots$ or refer to its equation number.
- **One clause of motivation**, about the mechanism, not the result ("so that the English margin receives no
  gradient").
- **Keep the order of the `compare:` list** in `experiments/eval/config.yaml` and of the runs table, so a reader can
  follow the ladder row by row in the results.
- **Add a note against the ladder's risk**: one sentence saying the order follows the construction, not the size of
  the effect.

---

## 3. Example paragraph in the chosen style

Selective correction, written as one rung of the ladder (C), with symbols from §3.1 (D). Write every objective the
same way.

> **Selective correction.** This objective adds one term to BT EN+AR (Eq.~\ref{eq:bt}), in place of the matching
> term of Eq.~\ref{eq:match}. Margin matching can be satisfied by shrinking both margins toward zero, which leaves
> the preference signs free to disagree. Selective correction instead acts only on flipped pairs:
> $$\mathcal{L} = \mathrm{BT}_{\text{en}} + \mathrm{BT}_{\text{ar}} + \lambda\,\mathbb{E}\big[\mathbb{1}_{\text{flip}}\,\sigma(-m_{\text{wrong}})\big],$$
> where $m_{\text{wrong}}$ is the margin of the language that prefers the rejected response. Pairs on which the two
> languages agree add no loss, whatever their margins. We use $\lambda = 1$.

What makes it fit D + C:
- The first sentence names the parent (BT EN+AR, as in the `compare:` list) and the single change.
- $\mathrm{BT}_\ell$, $m_\ell$ and flip are not redefined here; they come from §3.1. Only $m_{\text{wrong}}$ is new,
  so it is the only symbol defined under the equation.
- The motivation is one sentence about the mechanism. No result numbers.

Keep this concise, equation-led voice for all six objectives. Don't switch to a narrative voice for some of them.

---

## 4. Drafts for the empty *Evaluation Metrics* subsection

These match `src/metrics.py` exactly. Paste them and edit the wording.

```latex
\subsection{Evaluation Metrics}
\label{sec:metrics}
For each test pair we score the four sequences and take the margins $m_{en}$ and $m_{ar}$
(Sec.~\ref{sec:method}). A pair is \emph{right} in a language when its margin is positive.

\textbf{Consistency.}
\begin{itemize}
\item \emph{Flip rate}: the share of pairs that are right in one language and wrong in the other,
  $\mathbb{E}\big[\mathbb{1}[m_{en} > 0] \neq \mathbb{1}[m_{ar} > 0]\big]$. Lower is better. Translation
  errors that change which response is better set a floor on this rate.
\item \emph{Spearman} $\rho$ between the English and Arabic rewards of the same responses (chosen and
  rejected pooled).
\item \emph{Reward gap} $\mathrm{gap}_z = \mathbb{E}\big[z(r_{ar}) - z(r_{en})\big]$, with rewards
  z-scored over all four sequences of a model on a dataset; $0$ means no language offset.
\item \emph{Agreement}: the share of pairs right in both languages, only in English, only in Arabic, or in
  neither.
\end{itemize}

\textbf{Accuracy.} The share of pairs with a positive margin, per language ($\mathrm{Acc}_{en}$,
$\mathrm{Acc}_{ar}$).

\textbf{Uncertainty.} We report 95\% intervals from 1{,}000 bootstrap resamples of the test pairs. Model
differences use paired resamples (the same pairs for both models). Intervals cover test-set sampling only,
not training seed variance.
```

The last sentence matters. You ran without seeds, so say what the intervals do and don't cover.

---

## 5. Common mistakes to check before submitting

| Mistake | Example here | Fix |
|---|---|---|
| Symbol used before it's defined | $\omega_\ell$ in Eq. len | Define it in the notation paragraph |
| Same idea, two names | "flip" vs "disagreement" vs "inconsistency" | Pick "flip rate" and define it once |
| Results inside methods | "selective correction reduces flip by 1.9" | Move it to Results |
| Unexplained constant | clamp $[-10, 10]$, ratio 1.2, cap 3 | One clause each: why that value, or "not tuned" |
| Hidden preprocessing | dropping M-RB pairs that share a prompt with UltraFeedback | Already stated, keep it |
| Method name ≠ table name | "consistency λ=0.1" vs "Matching λ=0.1" | Use the table names everywhere |
| Overclaiming | "robust", "solves inconsistency" | Say what was measured |

---

## 6. Further reading
- Zobel, *Writing for Computer Science* (3rd ed.): chapters on mathematics and on describing experiments.
- Mermin, "What's wrong with these equations?" (Physics Today, 1989): equations as sentences, numbering only what's
  cited.
- Lipton & Steinhardt, "Troubling Trends in Machine Learning Scholarship" (2018): what to avoid in method claims
  (mathiness, unclear attribution of gains).
- ACL / NeurIPS reproducibility checklists: use them as a final pass over Methodology and Experimental Setup.
