# Task: DEC-025 — offline comparison of confidence-aggregation rules

Branch `q1-rework`. This is a replay experiment over already-saved knowledge-base
snapshots. No API calls, no GPU, no new extraction. Pre-register before running.

## Why

DySECT (Amin-Naseri, Kim & Hruschka, ACL 2026, arXiv 2603.06915) publishes the
same aggregation rule this project uses: Eq. 1 `C_agg(t) = 1 - prod_i (1 - lambda*c_i)^f_i`
with default lambda = 0.75, and Eq. 2 `C(t) = C_agg(t) / (m(t) + 1)`. This project
therefore cannot claim that formula as a contribution. What it can contribute is a
formal analysis of the rule's failure modes and a corrected rule tested against it.

Two failure modes are already established in this repository:
- **Rival ceiling:** for a single-valued predicate with m >= 1 competitors,
  C(t) < 1/(m+1) <= 0.5, so with tau = 0.88 a contested slot can never be admitted,
  regardless of evidence, and candidates are never deleted.
- **Repeat-counting:** the f_i exponent treats repeated observations as independent
  support. At temperature 0 the same model re-reading the same text produces the
  same output, so repetition inflates confidence in repeated errors (EVID-029:
  31 incorrect triples observed 2-21 times each; EVID-036: ECE 0.3332).

## Rules

1. Replay only. Never re-extract, never call an API, never invent a number.
2. Pre-register in "Decision log.md" BEFORE running: hypotheses, metrics, the
   threshold-selection procedure, and what counts as a null result. Report nulls.
3. Every reported number must come from this replay's own saved output, committed
   under outputs/dec025_aggregation_rules/.

## Data

Use the gold-labelled snapshots already in the repository: the 657-triple
product-domain snapshot used for EVID-013/014/036, and the 200-product run
(EVID-029). Use `src/pkb_replay.py` if it fits; extend it rather than rewriting.
Report exactly which snapshot files were used and how many triples each holds.

## Rules to compare

Apply each rule to the same stored observations, so only the scoring changes.

- R1 Max-merge: C(t) = max_i c_i.
- R2 Published rule (DySECT / current project): Eq. 1 + Eq. 2, lambda = 0.75.
- R3 Source-count: as R1's noisy-or form but aggregate over DISTINCT sources
  (structured row, unstructured document) rather than repeat count; a repeated
  observation from the same source counts once. State precisely how you define a
  distinct source from the stored provenance fields.
- R4 Evidence-share conflict handling: keep the Noisy-OR support A(t) but replace
  the /(m+1) divisor with the candidate's share of support in its slot,
  C(t) = A(t) * A(t) / sum_j A(t_j) over all candidates j in the same
  subject-predicate slot. This removes the ceiling: an uncontested-in-evidence
  winner can still reach a high score.
- R5 R3 + R4 combined.

## Metrics

For every rule report, on the same data: precision, recall and F1 at the
acceptance threshold; ECE (ten equal-width bins) and Brier score; the number of
admitted triples; and the number of contested single-valued slots in which any
candidate was admitted (this is the quantity the ceiling suppresses; R2 should be
near zero by construction — confirm empirically rather than asserting).

Select the acceptance threshold for each rule on the validation split only, then
report test-split numbers once. Report 95% bootstrap CIs over products (10,000
resamples) for F1 differences against R2, since the snapshot is fixed and there
are no training seeds to vary.

## Deliverables

- outputs/dec025_aggregation_rules/ with raw per-triple scores per rule.
- A new EVID entry with the full results table, and a Decision log status row.
- A short written statement of whether R3, R4 or R5 beats R2, whether the result
  is a null, and what may be claimed from it.

Write the pre-registration first. Show it to me with the planned file paths, and
stop. Do not run anything until I approve.
