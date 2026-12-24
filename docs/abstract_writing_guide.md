<!-- Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "write in md same brainstroming like we did in
methadaology what we can do as styles recommend one and show in *md* not in latex recommendations".
Numbers from Table tab:results in docs/paper/egpaper_final.tex. -->

# How to write the Abstract

The abstract has one job: **a reader who reads only this paragraph knows the problem, what you did, and what you
found**. Aim for 150–200 words and one paragraph.

Current state: `\begin{abstract}` in `docs/paper/egpaper_final.tex` is **empty**.

---

## 1. Checklist

- [ ] **Five moves, one or two sentences each:** context → problem → what we do → main findings → takeaway.
- [ ] **Unlike the intro, numbers are allowed here.** One or two key numbers make the claims concrete. More than three
      turns it into a table.
- [ ] **Same words as the paper:** "disagree"/"flip", "margin matching", "BT EN+AR". No new names.
- [ ] **No citations, no equations, no acronyms without expansion** (RM, BT).
- [ ] **Report the trade-off too**, not only the gain. A reader should learn that matching costs English accuracy.
- [ ] **No overclaiming:** "reduces", not "solves"; "one public model family", not "reward models in general".
- [ ] **Write it last**, after Results and Conclusion are fixed, so the numbers match.

---

## 2. Four ways to write it

### Style A: Classic (context → gap → method → result)
Starts broad (reward models, Arabic) and narrows to the finding.
- **Good for:** readers outside the subfield; course-report audience.
- **Risk:** the first two sentences say nothing specific. Keep context to one sentence.

### Style B: Finding-first
The first sentence is the surprising fact: the same reward model prefers different responses in English and Arabic.
- **Good for:** catching attention fast; the problem is the main contribution.
- **Risk:** without context, a reader may not see why it matters.

### Style C: Question-driven
Frames the paper as answers to questions: Do reward models agree across languages? Does Arabic data fix it? Does a
consistency loss?
- **Good for:** this paper. Your four contributions already answer four questions in order.
- **Risk:** reads like a list if each answer isn't one short sentence.

### Style D: Numbers-heavy
Every claim carries a number: "flip drops from 14.0% to 8.1% at a 5.1-point cost".
- **Good for:** venue papers where reviewers skim for results.
- **Risk:** too dense; the reader loses the story. Your intro already avoids numbers, so this would be a jump in tone.

### Recommendation: B opening + C body, with two numbers
- **B** for the first sentence: open with the problem itself, not with LLMs in general (the intro already does that).
- **C** for the body: one short sentence per contribution, in the same order as the intro list.
- **Two numbers only**: the margin-matching flip reduction and its English cost on M-RewardBench. That is the main
  trade-off, and it is the one figure (Fig. tradeoff) a reader should look at.

---

## 3. Draft in the recommended style

> A reward model should prefer the same response to a prompt whether it is written in English or in Arabic. We find
> that this often fails: on parallel English–Arabic preference pairs, two sizes of a strong public reward model
> prefer different responses in the two languages on 11–26% of pairs. We fine-tune a small reward model on parallel pairs and ask what
> reduces this disagreement. Training on Arabic pairs as well helps but does not remove it. Adding a margin-matching
> loss, which asks for the same preference strength in both languages, reduces disagreement further, from 14.0% to
> 8.1% on M-RewardBench, but costs 5.1 points of English accuracy, partly because some pairs become wrong in both
> languages. Matching only the Arabic side to a fixed English target keeps part of the gain at a much smaller cost.
> Two other changes, length balancing and correcting only the pairs that disagree, do not reduce disagreement beyond
> training on both languages. Agreeing across languages and picking the better response are different skills, and
> improving one can cost the other.

(~150 words.)

**What makes it fit B + C:**
- Sentence 1–2 is the finding (B), with one number for scale.
- Sentences 3–8 answer the four questions in the same order as the contributions (C).
- The two numbers are the main trade-off; everything else is in words.
- The last sentence is the takeaway, not a summary of the method.

---

## 4. Other styles of the same opening, for comparison

**Style A (classic)**
> Reward models guide language models toward responses humans prefer, but most are built and tested in English.
> For Arabic, …

**Style D (numbers-heavy)**
> Skywork-Reward-V2 flips its preference on 11–26% of parallel English–Arabic pairs; training on Arabic pairs lowers
> flip from 19.8% to 13.7% on UltraFeedback validation; margin matching (λ = 0.5) lowers it from 14.0% to 8.1% on
> M-RewardBench at −5.1 English accuracy; …

Use one style for the whole abstract. Don't mix.

---

## 5. Common mistakes to check

| Mistake | Example here | Fix |
|---|---|---|
| Generic first sentence | "LLMs have advanced NLP…" | Start from the cross-lingual problem |
| Only the gain, no cost | "matching reduces flip by 6 points" | Add the English accuracy cost |
| Number not in the paper | a rounded or older value | Copy from Table tab:results |
| Method name differs from paper | "consistency loss" vs "margin matching" | Use the table names |
| Future work in the abstract | "we plan to…" | Move to Conclusion |
