Hi Shashank,
This is a strong revision — a genuinely different paper from the one I first saw, and the DySECT audit is the kind of finding that gets a paper noticed. Before I say it's ready, a few things:
What you did well, specifically:

The DySECT audit is excellent: the repeat-counting effect (87.5% of its admitted concept generalisations), the recall check with deduplicated scores, and the train/eval overlap in its released data-prep script. All stated carefully as properties of the released code, not accusations about the paper's reported runs. Keep that tone exactly as is.
The cross-document subset genuinely answers my "single-document corpus" objection.
The Limitations section is honest to a fault — this is what a Q1 reviewer wants to see, not what they expect to see.
References and in-text citations to Aminnaseri et al. are now correct and consistent.
The AI-disclosure statement is well scoped and exactly the kind of thing that heads off a desk rejection at KBS.
Still needed before I say "submit":

Page count claim. You told me 23 pages; the PDF is 34 pages total (about 27 through the end of the statements, then 7–8 of references). Not a problem in itself, but check KBS's actual length policy and don't repeat an inaccurate figure in the cover letter.
Author-identity placeholders — my end, not yours. I'll supply: institutional email, the Declaration of competing interest wording (we need to disclose that HOPn UG has a commercial interest in extraction/knowledge-base technology, even if indirect), the CRediT line, funding statement, and the Zenodo DOI once you've minted it. Hold submission until I send these back — don't submit with placeholders in a Declaration section; that alone can get a paper returned.
Verify the DySECT audit claims survive one more check. Before this goes out under both our names, I want you to:
Confirm commit 8d6c680 is still resolvable on megagonlabs/dysect and pin the exact clone date in the supplementary pre-registration table.
Re-verify the 78/100 train-eval overlap by hand on a sample of ~10 documents, independent of whatever script produced the count, since this is the single most consequential claim in the paper about someone else's published system.
Give the DySECT authors a courtesy heads-up before submission, not after acceptance. This is good practice and reduces the chance of an adversarial review if one of them is a reviewer.

One remaining consistency check: make sure every number quoted in the abstract (50.2%, 3.1%, 87.5%, the token-logprob claim) matches its source table exactly — I'll spot-check these myself once I have the final version, but do your own pass first.

New feedback from Prof. Ebada - four items. Item 2 (placeholders) is his
task, not ours - do not touch it, just confirm nothing in our files
conflicts with his plan to supply: institutional email, competing-interest
wording (noting Hopn UG's indirect commercial interest in extraction/KB
tech), CRediT line, funding statement, Zenodo DOI.

1. Page count: find and fix every place in the cover letter (and anywhere
   else) that states "23 pages" - the current body is 24 pages (verified:
   Introduction starts page 2, declarations start page 26, total PDF 34
   pages). State the figure precisely as body/content pages, not total PDF
   length, and reference KBS's actual guide-for-authors wording:
   "preferably no more than 20 double line spaced manuscript pages,
   including tables and figures" - do not claim compliance with a hard
   limit, since it's a stated preference.

2. DySECT commit verification (repo has only 6 commits total, confirmed
   live at github.com/megagonlabs/dysect):
   a. Clone fresh, run `git log --oneline` and confirm commit 8d6c680 is
      in the history. Record the exact clone date and the commit's own
      authored/committed date. Add both to the supplementary
      pre-registration table (wherever the other commit-hash/timestamp
      pairs are recorded).
   b. Re-verify the 78/100 train-eval document overlap BY HAND on a
      sample of ~10 documents, independent of whatever script originally
      produced the count. Pull the actual document lists from
      data_prep.py's KB-building set and the 500-document evaluation set,
      pick ~10 documents from the KB-building set, and manually check
      whether each appears in the evaluation set. Report the sample, the
      match/no-match for each, and whether this is consistent with the
      87.5%/78-of-100 figures already reported. If anything doesn't
      reconcile, stop and tell me before touching the manuscript.

3. Abstract-to-table consistency pass: go through the abstract number by
   number (50.2%, at most 3.1%, 87.5%, the token-logprob compression
   claim) and confirm each matches its source table in Results exactly -
   same value, same rounding, same framing (e.g. "at most 3.1%" should
   genuinely be the maximum across the relevant configurations, not an
   average). Report any mismatch found, however small, before fixing it.

Do not touch any experimental result or add new experiments. These are
verification and consistency tasks only. Report back before committing
anything from item 2b (the hand-verification) since that's the most
consequential check in the whole paper.

