# Master plan: Q1 Springer submission readiness

Branch `q1-rework`. Execute in stages, in order. Stop for my approval after each
stage. Pre-register every experiment before running it. Report nulls and
negatives; never re-run to chase significance. Every number traces to a
committed output.

Target framing for the whole paper (all claims must fit inside it):

> A published closed-loop extraction design is analysed formally and evaluated
> independently. One of its mechanisms is shown to have a structural defect
> (the rival ceiling), a correction is proposed and measured (distinct-source
> counting), and the design's claimed benefits are not reproduced under
> controlled evaluation.

---

## Stage 1 — DEC-029 (higher-powered ablation)

As pre-registered. 30 seeds; cost is approved. Report the achieved minimum
detectable effect and 95% CIs for every comparison. Do not call any null
"properly powered" without stating the detectable effect. Commit, push, stop.

## Stage 2 — DEC-031: DocRED at scale with a normalised matching key

The manuscript currently *speculates* that exact-string matching caused the
DocRED failure. This converts that into evidence.

- At least 200 DocRED development documents (the current pilot is 15).
- Two arms on identical extractions: (a) the current exact-string key;
  (b) a normalised key (case/whitespace folding, article and punctuation
  stripping, entity-alias matching using DocRED's own entity mentions).
  Specify the normalisation precisely before running.
- Report precision, recall and F1 for: no aggregation, PKB with the exact key,
  PKB with the normalised key. Report contested-slot counts for each.
- Also run R3 (distinct-source counting) on this data: this is the first test
  of the corrected rule outside the synthetic product domain, and the paper's
  claim about R3 depends on it.
- Estimate API cost before running and wait for approval.
- Pre-register what counts as confirming the matching-key explanation and what
  counts as refuting it.

## Stage 3 — DEC-032: BioRED as a genuine second domain

- 200-500 BioRED abstracts (the current pilot is 15).
- Report both strict and relaxed (containment) matching, as in the pilot.
- At least one external baseline on the same subset, so the numbers mean
  something in isolation.
- Run R3 here too, for a second out-of-domain test of the corrected rule.
- Estimate cost first.

## Stage 4 — Manuscript completion

Write the remaining sections, in this order:

1. **Limitations.** Must include: single synthetic primary domain; the
   provenance gate validated only against a generator-derived structured
   source (with DEC-028's noise sweep as partial mitigation); the ablation's
   detectable effect after DEC-029; the closed-loop test's single seed and
   model-family confound; the feedback controller's use of training-split gold
   labels, so the loop is not fully self-supervised; two unpinned prompt
   templates with different self-reported confidence ranges; no pinned
   software versions before DEC-027; unmeasured memory and GPU utilisation;
   the unindexed candidate scan; and whatever Stages 2-3 do not settle.
2. **Conclusion.** Contributions and the specific experiments that would
   settle what remains open.
3. **Introduction.** Write this LAST, once every result is final. The
   contribution list must be exactly: (i) formal analysis of the published
   aggregation rule including the rival-ceiling result; (ii) empirical
   demonstration that the ceiling blocks contested slots, including under a
   noisy structured source; (iii) the corrected rule with measured gains and
   its out-of-domain tests; (iv) an independent controlled evaluation finding
   no end-to-end benefit from the design's mechanisms, including the negative
   leakage-free fine-tuning result. Do NOT claim the architecture, the
   formula, the shrinkage default, the feedback-mode names, or any form of
   "first system".
4. **Declarations.** Data and code availability (the repository), funding,
   competing interests, author contributions. Mark anything I must supply.
5. **Figure 1.** Regenerate the architecture figure from the verified,
   as-built module list; vector output, greyscale-safe. The existing figure
   shows TinyLlama-1.1B and is outdated.
6. **Reliability diagram.** Build it if calibration_bins_real.csv can be
   regenerated from committed outputs; otherwise keep the placeholder and say
   so in the text.

## Stage 5 — Springer formatting and length

- Apply the Springer Nature LaTeX template (sn-jnl) for the chosen journal.
- The manuscript is currently ~49 pages and ~14,300 words. Propose a specific
  plan to reach the target journal's limit: what moves to supplementary
  material, what is cut, what stays. Do not cut any limitation or caveat.
- Check the journal's author guidelines for: reference style, figure
  requirements, data-availability statement, and any reporting checklist.

## Stage 6 — Q1 readiness review

Produce `paper/Q1_READINESS.md`:
- Each of professor_feedback.md's 13 points: addressed, partly addressed, or
  not addressed, with the evidence for each judgement.
- Every claim in the manuscript with its supporting evidence and the strongest
  objection a reviewer could still make.
- An explicit list of what remains weak.
- A recommendation on venue tier, based on the evidence rather than ambition.

Be critical, not reassuring. If the paper is not ready, say so and say why.

## Optional Stage 7 — direct replication of DySECT

The strongest available addition, if time allows. DySECT's code is public. Run
their system on DocRED, check whether their reported recall gains reproduce,
then apply R3 inside their pipeline. This makes the comparison direct rather
than "different setup, different result", and would materially strengthen the
paper's central claim. Scope and estimate it before starting.

Start with Stage 1.
