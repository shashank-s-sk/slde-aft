# Task: Tier 1 validity experiments (DEC-027 to DEC-030)

Branch `q1-rework`. Four experiments that remove the validity objections a
journal reviewer would raise. Pre-register ALL FOUR first, in one pass, then run
them in the order below, stopping for my approval between each.

Renumber if these IDs are taken; keep the four grouped and consecutive, and tell
me what you used.

## Ground rules

1. Pre-register each experiment in "Decision log.md" BEFORE running it:
   hypothesis, metrics, seeds, statistical test, and what result counts as a
   null. Report nulls; never re-run to chase significance.
2. Never invent, estimate or round beyond the source. Every number traces to a
   saved output committed under `outputs/`.
3. Give me a cost and time estimate before anything that spends API or GPU
   budget, and wait for approval. Anything over $2 always needs approval.
4. Commit and push after each experiment, then stop for my review.
5. If an experiment cannot be run as specified, say why and propose an
   alternative rather than silently changing the design.

---

## A. DEC-027 — Leakage-free fine-tuning evaluation (GPU, ~45 min)

This is the previously specified but unrun DEC-024 design. It replaces the
current exploratory fine-tuning result.

- Use `data/product_split_200.csv` (140 train / 20 validation / 40 test).
- Select epochs {2,3,5,8} and the LoRA grid on the 20-product VALIDATION split
  only, at seed 42. Never look at the test split during selection.
- Evaluate the single winning configuration once on the untouched 40-product
  test split, with seeds 42-46.
- Fresh base-model evaluation on the same 40-product test set (the old 0.1373
  belongs to a different test set and does not transfer).
- Statistics: primary test is a paired bootstrap over the 40 test products
  (per-product F1 differences averaged across seeds, 10,000 resamples);
  positive only if the 95% CI excludes 0 AND the point estimate is >= 0.03
  (pre-registered minimum effect of interest). One-sample t-test and Wilcoxon
  are secondary and descriptive; note Wilcoxon's 0.0625 floor at n=5.
- Report training-seed variance and test-product variance separately.
- Leakage guard: assert, with a unit test, that no validation or test
  product index appears in the training examples, few-shot prompts, or
  feedback exemplars. Abort the run on violation.
- State whether the training data is provenance-filtered or unfiltered, and
  do not mix the two.
- Selection rule: best validation F1; ties within 0.01 go to the simpler or
  shorter configuration. Publish every validation score, not just the winner.

## B. DEC-028 — Provenance filter under a noisy structured source (free, replay)

Removes the circularity objection: currently the structured source and the gold
labels come from the same generator, so "corroborated by structured data" is
close to "matches gold" by construction.

- Corrupt the structured records at controlled rates: 0%, 5%, 10%, 20% of
  structured values replaced with plausible wrong values from the same value
  domain (keep the gold labels unchanged).
- Re-run the provenance filter over the saved 200-product triples at each rate.
- Report, per rate: the precision of triples that pass the filter, the
  precision of those removed, how many correct triples are wrongly removed,
  and how many incorrect triples wrongly pass.
- Five corruption seeds; report mean, sample SD and 95% bootstrap CIs.
- Pre-register the expected degradation shape and what would count as the
  filter failing.

## C. DEC-029 — Higher-powered module ablation (API cost — estimate first)

The five-seed ablation detects only effects of about 0.3 F1, which is close to
the whole score.

- Re-run the N=50 ablation (full, without feedback controller, without
  probabilistic KB) with 15-20 seeds, budget permitting. Give me the cost
  estimate before running.
- If the budget does not allow more seeds, propose the alternative: a paired
  bootstrap over test products at the existing five seeds, which quantifies
  test-set uncertainty without new extraction.
- Report the minimum detectable effect achieved at the final seed count, and
  95% CIs for every comparison. Do not describe any null as "properly
  powered" without stating the detectable effect.

## D. DEC-030 — Reproducibility package (free)

Answers professor feedback point 12 directly.

- Commit the raw outputs behind every number reported in the manuscript
  (add targeted .gitignore exceptions; exclude adapters over 50 MB and any
  secrets — provide a download script for those instead).
- Write `scripts/reproduce_all.py` that regenerates every table in the
  manuscript from the saved raw outputs, and diff its output against
  "Results Summary.md". Report any mismatch rather than fixing it silently.
- Fix the stale README status text; split `requirements.txt` into base and
  `requirements-finetune.txt` (torch, transformers, peft, trl, bitsandbytes).
- Record pinned model IDs, dates, decoding settings, seeds and hardware in
  `docs/reproduction.md`, with a data and licensing note.

---

## Final step: Q1 readiness review

After all four, produce `paper/Q1_READINESS.md` assessing the manuscript
against the standards a strong journal applies, and against
professor_feedback.md's 13 points. For each: what the evidence now supports,
what a reviewer could still object to, and what would remove that objection.
Be critical rather than reassuring — list what is still weak, including the
single synthetic domain and the 15-document DocRED and BioRED pilots. Do not
claim the paper is ready if it is not.

Start by writing all four pre-registrations. Show them to me with the cost and
time estimates, and run nothing until I approve.
