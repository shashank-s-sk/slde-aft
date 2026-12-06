# Task: write the complete SLDE-AFT manuscript (Q1 journal standard)

Work on branch `q1-rework`. Produce a full, submission-shaped manuscript in a
new `paper/` directory: `paper/main.tex`, `paper/references.bib`, and
`paper/figures/`. Do not modify experiment code, logs, or outputs.

## Ground rules (non-negotiable)

1. Never invent, estimate, round beyond the source, or "clean up" a number.
   Every figure must trace to "Results Summary.md" or a specific EVID-xxx
   entry in "Evidence log.md". Put the source ID in a LaTeX comment next to
   each number, e.g. `% [EVID-035]`.
2. If you cannot verify something, do not write it. Collect every such item in
   `paper/UNVERIFIED.md` with what you looked for and where.
3. No new experiments. No API or GPU spend.
4. Every caveat recorded in "Results Summary.md" must appear in the prose
   wherever that claim is discussed. Do not drop a caveat to make a sentence
   read better.
5. Do not use superlatives ("strongest", "best", "proves", "first system")
   anywhere. Claims must match the strength of the evidence.
6. Commit after each section and stop for my review before the next one.

## Read first, in this order

1. "Results Summary.md" — validated numbers and their caveats.
2. AUDIT.md — known validity threats.
3. "Decision log.md" (status dashboard) and relevant EVID entries.
4. professor_feedback.md — the 13 points the manuscript must answer.
5. SLDE.pdf — the old draft. Reuse its Sections 1-4 prose where still
   accurate. Do NOT reuse any result from its Tables 7-9 or Figures 2-4:
   those came from unpinned `openrouter/auto` routing and are superseded.

## Manuscript structure

1. Introduction — problem, gap, contributions, paper outline.
2. Related Work — six paradigms as in the old draft, PLUS a new paragraph on
   DySECT (Aminnaseri, Kim & Hruschka, "A Dynamic Self-Evolving Extraction
   System", ACL 2026 System Demonstrations, arXiv 2603.06915). Verify the
   citation details yourself. DySECT is the closest prior system: closed-loop
   extraction, self-evolving KB with probabilistic confidence, prompt-
   augmentation feedback, and synthetic training data from high-confidence
   triples. State plainly what SLDE-AFT shares with it and what differs
   (dual-source structured seeding, provenance as a training-data gate, the
   conservative Noisy-OR rule with its formal analysis, and the empirical
   evaluation). Remove every "first system" claim from the old draft.
3. Framework — the seven modules, describing ONLY what the code implements.
   Verify each element; exclude anything you cannot find in `src/` or
   `scripts/` (check in particular: hierarchical/KNN abstraction, auto-
   triggered fine-tuning, model registry and rollback, character-level
   offsets, human validation interface, streaming/PDF/DOCX/SQL ingestion).
   State that the per-observation confidence is self-reported by the LLM
   within a prompt-imposed range, and that the pipeline prompt and the
   fine-tuning prompt differ (src/extractors/openrouter_llm.py vs
   src/prompts.py), including their different confidence ranges.
4. Formal analysis of the aggregation rule — definition, derivation, and
   proofs of: range/order-invariance, monotonicity in evidence, the
   corroboration requirement, saturation under repeated observation, the
   conflict-penalty properties, and the rival ceiling C(t) < 1/(m+1) <= 0.5
   with its consequence that a contested single-valued slot can never reach
   tau = 0.88. Add complexity (O(1) per update with a running residual;
   O(N) per call and O(N^2) cumulative in the current implementation) and
   note that Noisy-OR assumes independent evidence, which repeated
   extractions by one model at temperature 0 violate.
5. Experimental setup — datasets, splits and the leakage control, pinned
   models, hyperparameters, metrics, statistical protocol.
6. Results — report only; no interpretation. Use the structure and numbers of
   the Section 7 document I already have (see "Existing material" below).
7. Discussion — interpretation, including: why DocRED failed (exact-string
   matching key), why fine-tuning raised precision but not recall (training
   examples contain only facts already found), why calibration is poor
   (repeated identical errors counted as corroboration; self-reported
   confidence), what the null ablations do and do not show, and positioning
   against DySECT.
8. Limitations — synthetic single domain, small held-out sets, tuning on the
   test set, provenance circularity, low ablation power, model-family
   confound in the closed-loop test, the feedback controller's use of gold
   labels from the training split, incomplete benchmark coverage, model
   drift through a third-party API, unmeasured memory and GPU utilisation.
9. Conclusion — contributions and the specified-but-unrun follow-ups.
10. Declarations — data and code availability, funding, competing interests,
    author contributions. Leave TODO markers where I must supply text.

## Existing material to reconcile against, not duplicate

I have two Word documents prepared outside the repo: a revised Section 7
(Results) with 6 tables and 4 figures, and its supplementary material with
Tables S1-S8. I will paste their content when you reach Sections 6 and 7.
Ask me for them rather than re-deriving those tables. Two corrections from
that work apply throughout:
- The five-seed 5-epoch SD of 0.0194 is a population SD; the sample SD,
  consistent with the reported t-test, is 0.0217. N = 50 ablation SDs are
  likewise population SDs. Use sample SDs and report t(4), p, and 95% CIs.
- The per-iteration values 0.3668 / 0.3682 / 0.2894 / 0.4183 are LLM-only
  extraction F1 on the training products, not cumulative-KB F1.

## Formatting

- LaTeX, article class with a comment noting the Springer template must be
  applied once the target journal is chosen.
- Numeric citations. Build `paper/references.bib` from the old draft's
  reference list, with two corrections: Lewis et al. appears twice ([19] and
  [54]) and must be one entry; TACRED (Zhang et al. 2017) is EMNLP 2017, not
  ACL 2017. Verify every entry you carry over and mark unverified ones.
- Results are citation-light: cite systems, datasets and metrics once at first
  mention in Related Work or Setup, not again for our own numbers.
- Three decimal places for scores in the main text; four in supplementary
  tables.
- Figure 1: regenerate the architecture figure from the verified module list
  as vector output (greyscale-safe). The old Figure 1 shows TinyLlama-1.1B
  and is outdated.

## Order of work

Write Sections 2, 3, 4 first (Related Work, Framework, Formal analysis), then
5, then stop. I will supply the Results and Supplementary content before you
write Sections 6 and 7. Sections 1, 8, 9, 10 come last, once the rest is
settled.

Start with Section 2 (Related Work) only. Commit, show me the text, and stop.
