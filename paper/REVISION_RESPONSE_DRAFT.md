# Response draft: open items in Prof. Ebada's revised manuscript (Dec 2026)

Master version: `paper/Revised_Manuscript_Ebada_2026-12.docx` (commit 3826e3f).
This is a report only. Nothing in the manuscript, `main.tex`, `supplementary.tex` or `references.bib` was changed.

- **File:line references** point to the working tree at commit 3826e3f.
- **"Computed in session"** means I derived the value during this check, from committed files only, and no committed output file holds it. Each such value is labelled. Every other value is read directly from the file cited.
- **Paragraph numbers (¶)** count the paragraphs of his `.docx` in order. Equations are stored as Word equation objects and were not extracted, so symbols are named in words.
- **Rounding:** no value below was estimated. Where I round, the unrounded value is given next to it.

---

## 0. The findings that matter most

1. **DocRED and BioRED do not use confidence at all.** Every observation is scored with confidence 1.0. The score is `1 - 0.5**n` (`src/dec031_docred.py:24`, `:155`). BioRED (`scripts/dec032_biored_analyze.py:37,86`), the protocol check (`scripts/dec033_analyze.py:71`) and the cross-document subset (`scripts/dec038_analyze.py:41`) all reuse that same function. None of the public-corpus prompts asks for a confidence (0 occurrences of "confidence" in any of the 5 files `prompts/openie_{docred,biored}*.txt`).
   - So "two observations suffice only when their confidences are at least about 0.905 (Equation 3)" is arithmetically correct, but it does not describe what the code does.
   - In the code, one observation scores 0.5 and two score 0.75, which is at least τ = 0.70. The gate is therefore exactly "two or more observations" under R2, and "two or more distinct sentences" (or documents) under R3.
   - Two passages in his revision are wrong for the implementation: §4.3 ("Confidence is self-reported … the public corpora use their own prompts") and §7 ("the gate is stricter than 'two sources'").
2. **The 31 "repeat-driven" product triples are not mainly same-source repeats.**
   - Only 11 of the 31 come from a single source. 20 come from 2 to 7 distinct product descriptions, because their subject is a generic noun such as "laptop device", and that one subject collects extractions from many products.
   - R3 still admits 19 of the 31 at τ = 0.88.
   - The 21 observations of the top triple are 4+4+4+3+3+2+1 observations, from 7 different product descriptions.
   - So §5.4 ("through repeated reads of the same source") and §6.2 ("31 of 31 repeat-driven product triples were incorrect") need correcting.
3. **The 0.044 in §5.2.1 is not a gap.** It is the F1 with no aggregation. The gaps are:
   - −0.042 (R2, exact or normalised key; this is the base for the 7.3% and the 0.039)
   - −0.043 (R3, normalised key; Table 1)
4. **2,179 vs 2,130: the document set is the same; the matching key differs.**
   - Both counts are reported for the same 2,010 documents.
   - The subset was built with the DEC-037 key (2,179 recurring facts).
   - It was analysed with the pre-registered `normalize_b` key (2,130).
   - The value 2,179 is hard-coded in `scripts/dec038_analyze.py:284`; that script does not compute it.
5. **Two rounding errors in his Table 4** (BioRED):
   - Llama ΔF1 upper bound: −0.000148 rounds to **−0.0001**, not −0.0002.
   - DeepSeek ΔP: +0.003495 rounds to **+0.003**, not +0.004.
6. **His reference list is not ours.** About 13 works cited in his text are not in `paper/references.bib` (Mintz 2009, Riedel 2010, Carlson 2010, Dong 2014, Niklaus 2018, Zeng 2020, Zhou 2021, Zhang 2021, Lee 2017, Guo 2017, Kadavath 2022, Efron & Tibshirani 1986, Wilson 1927). Six of his 16 "to remove" entries are not in our bibliography either (Bordes 2013, Hoffart 2011, Ratner 2017, Suchanek 2007, Vrandečić 2014, Wang 2017). He appears to have edited from a different source version.
7. **Figures 2, 3 and 4 do not exist in our current paper.** At 672ccbb, `main.tex` has only Figure 1. He marks Figures 3 and 4 "image unchanged". I need to know which version he is working from.
8. **Four local commits are not on GitHub.** `origin/q1-rework` is at c83d2a4 (3 Oct). The four local commits after it (9fadb0c, 364c403, 672ccbb, 3826e3f) are not pushed. Several files cited below exist only locally, including `outputs/dec031_docred/precision_ci.json` and `outputs/dec033_protocol/`.

---

## 1. Every tag, with answer and evidence

Category key: **(a)** answered from files · **(b)** needs a correction in the text · **(c)** needs information from the professor · **(d)** cannot be verified from files.

### §1 Introduction

**T1 ¶9 [CITATION NEEDED: a published pipeline other than DySECT that gates facts on multi-source support]**
- **Answer:** Candidate citations are in §3.1 of this report. **(b)** once a citation is verified and chosen.

**T2 ¶21 [REMOVE: closed-loop sentences and section roadmap]**
- **Answer:** Editorial; nothing to verify. The closed-loop result is still stated in his §7 (¶264). **(a)**

### §2 Related Work

**T3 ¶25 [CITATION NEEDED: source dependence or copying in data fusion]**
- **Answer:** Candidate citations are in §3.2 of this report. **(b)**

**T4 ¶26 [REMOVE: RAG / attribution / entity linking / weak supervision / KG-embedding / Wikidata paragraph; 16 references]**
- **Answer:** Our paragraph (`paper/main.tex:157–163`) cites 10 of his 16. It does not cover entity linking, weak supervision, KG embedding or Wikidata, and 6 of his 16 are not in our bibliography. Details in §3.4. **(b)** and **(c)**

### §3 The Aggregation Rule

**T5 ¶43 [AUTHOR TO VERIFY] Equation 3 values (about 0.87 and about 0.905) "against the implementation"**

Arithmetic (computed in session):

| Setting | Minimum confidence for two observations to suffice |
|---|---|
| λ = 0.75, τ = 0.88 | (1 − √0.12)/0.75 = 0.87145 |
| λ = 0.5, τ = 0.70 | (1 − √0.3)/0.5 = 0.90455 |

The rule is `src/pkb_math.py:35`, A = 1 − ∏(1 − λ·c).

- **Product domain:** the implementation uses extractor confidences, with λ = 0.75 and τ = 0.88 (`outputs/dec006_scaleup_probkb/config.json`, keys `threshold` and `shrinkage`). The 0.87 value applies there.
- **Public corpora:** the implementation sets c = 1.0 for every observation (`src/dec031_docred.py:24`, `:155`), so 0.905 is never relevant. Two observations always give 0.75 ≥ 0.70, and one gives 0.5.
- **Category:** **(b)**. Keep Equation 3 for the product domain, and state that the public-corpus runs use c = 1.

**T6 ¶50 [AUTHOR TO VERIFY] that the rival count N(t) is computed from the same accepted set under R2 and R3 in the replay**
- **Answer:** Yes. R3 reuses the `competitor_count` stored by the original R2 run (`scripts/dec026_aggregation_rules_replay.py:119–120`), and R2 is the stored `conflict_adjusted_final_confidence` (`:111`).
- So N(t) is identical under both rules: it is R2's accepted set, not a set recomputed under R3. This is what makes "R3 ≤ R2 at a fixed threshold" hold in the replay.
- It is confirmed empirically: recall difference 0.000 [0.000, 0.000] in Table 3.
- **Suggested wording:** "N(t) is held at the value recorded by the original R2 run."
- **Category:** **(a)**, with a small **(b)** wording fix.

### §4 Experimental Setup

**T7 ¶58 [INFORMATION REQUIRED FROM AUTHORS] prompts, maximum output length, retry and error handling, date range of API runs, provider routing**

| Item | What the files say | Source |
|---|---|---|
| Prompt texts | Public corpora: `prompts/openie_docred_v1.txt`, `openie_docred_doc_v1.txt`, `openie_biored_sent_v1.txt`, `openie_biored_doc_v1.txt`, `openie_biored_v1.txt`. Product domain: built in code. CaRB: `prompts/openie_carb_v1.txt`. | product: `src/extractors/openrouter_llm.py:26–55` |
| Max output tokens (product) | 512 | `src/extractors/openrouter_llm.py:66` |
| Max output tokens (DocRED, BioRED sentence) | 1024 | `scripts/dec031_docred_extract.py:36`; `scripts/dec032_biored_extract.py:34` |
| Max output tokens (protocol check) | document 2048, sentence 1024 | `scripts/dec033_extract.py:35` |
| Max output tokens (cross-document) | document 2048, sentence 1024 | `scripts/dec038_extract.py:30,32` |
| Retry and error handling | Network errors only: 3 extra attempts with back-off of 2, 4 and 8 s. An HTTP error or unparsable answer is returned as-is and counted as no extractions. | `src/extractors/openrouter_http.py:7,18–19,33–40` |
| Provider routing | Default OpenRouter routing; no provider pinned. Only exception: DeepSeek-V3.2 logprob calls are pinned to DigitalOcean with `allow_fallbacks=False` and `require_parameters=True`. The serving provider is recorded only for logprob calls, so for every other run it **cannot be verified**. | `src/extractors/openrouter_llm.py:21–23,112–114,166` |
| Date range of API runs | No timestamps in extraction records or shard logs (checked `outputs/dec033_protocol/extractions/*`, `logs/*`). Only bounds are available: commit dates of the outputs (DocRED 2026-09-24; BioRED 2026-09-25; DEC-036 and DEC-038 2026-09-29; DEC-033 committed 2026-10-27). These are commit dates, not run dates. | — |

- **Category:** **(a)** for prompts, output length, retry and routing policy. **(d)** for the exact run dates and the per-call provider.

**T8 ¶60 [AUTHOR TO VERIFY] distribution of confidences on DocRED and BioRED, and share of two-source facts below 0.905**
- **Answer:** There is no distribution. Every observation has c = 1.0 (`src/dec031_docred.py:24`, `:155`), so 0% of two-source facts fall below 0.905.
- The gate admits every candidate with two or more observations (R2) or two or more distinct sentences (R3) (`src/dec031_docred.py:27–28`).
- **Category:** **(a)** answer; **(b)** correct the sentence and the §7 sentence that relies on it.

**T9 ¶60 [AUTHOR TO VERIFY] why τ = 0.70, and whether it was fixed before the first run**
- **Why:** It was set in the DEC-020 pilot. Under λ = 0.5 and c = 1, the score is 0.5, 0.75, 0.875, … for 1, 2, 3, … observations, so τ = 0.88 would need 4 observations and 0.70 is reached with 2.
  - Sources: `scripts/dec020_docred_extract_and_pkb.py:26–31,62–63`; `Decision log.md:1567–1572`; `paper/supplementary.tex:153–159`.
  - Consequence (computed in session): with c = 1, **every τ in (0.5, 0.75] admits exactly the same set**. The choice inside that range has no effect.
- **When it was fixed:**
  - Fixed before DocRED at scale: `TAU = 0.70` is in DEC-031's pre-registration commit 8715f35 (2026-09-24 18:50), "before any extraction" (`Decision log.md:3012`, `:3063`; `src/dec031_docred.py:27–28,54`).
  - For the DEC-020 pilot itself, the script containing `THRESHOLD = 0.70` was committed in 4ca1c7b (2026-09-18 11:20), before the commit recording the pilot results (33a50a3, 13:00). The pilot's run time is not recorded, so "fixed before the pilot run" is **(d)**.
- **Category:** **(a)**

**T10 ¶70 [VERIFY CITATION: Efron and Tibshirani (1986), the percentile bootstrap]**
- **Answer:** Verified on Crossref, but the work is not in our bib. See §3.3. **(a)**, plus adding the bib entry, **(b)**.

**T11 ¶70 [AUTHOR TO VERIFY] a platform-side record of the pre-registration order**
- **Answer:** None found.
  - The repository is public (GitHub API: created 2026-09-04, `pushed_at` 2026-10-03).
  - The GitHub events API returned 0 events. GitHub keeps events for at most 90 days, and the September pushes are older than that.
  - Software Heritage has no archive of this origin ("Origin … not found").
- A "Save Code Now" request or a Zenodo deposit would timestamp the history only from the date it is made, not retroactively.
- **Category:** **(d)**. Keep his wording: "documented rather than cryptographically proven".

**T12 ¶70 [AUTHOR TO VERIFY] validation procedure for the selected thresholds (grid, step), and what the 35 and 92 held-out subjects are**
- **Grid:** τ from 0.00 to 1.00 in steps of 0.01 (101 values). The threshold with the highest validation F1 is chosen; ties go to the higher τ (`>=`) (`scripts/dec026_aggregation_rules_replay.py:187–195`).
- **Split:** distinct subject strings, shuffled with seed 42 and cut in half (`:28`, `:343–348`).
- **Subject counts:**
  - Dataset A: 69 subjects, 34 validation and 35 test (`outputs/dec026_aggregation_rules/product657_val_test_split.json:3`, `:4`, `:40`).
  - Dataset B: 183 subjects, 91 validation and 92 test (`product200_val_test_split.json:3`, `:4`, `:97`).
- **What a subject is (computed in session):** subjects are subject strings, not products. They include generic nouns and sentence fragments.
  - A: 69 subjects = 35 real products (all 35 training products of the 50-product run) + 34 spurious; the 35 test subjects are 20 products + 15 spurious.
  - B: 183 = 140 products + 43 spurious; the 92 test subjects are 69 products + 23 spurious.
- **Triples per split:** A 346 test and 311 validation; B 1,153 test and 1,088 validation (computed in session from `product*_per_triple_scores.csv`, column `split`).
- So "35" in dataset A coincides with the 35 training products, but it is a different set.
- **Category:** **(a)** answer; **(b)** the text should say the bootstrap and split units are subject strings.

### §5.1

**T13 ¶73 [AUTHOR TO VERIFY] the evidence rate over all 998 development documents**
- **Answer:** 5,691 of 12,275 = **46.36%** (0.46363). Computed in session with the repository's own definitions (`src/dec033_protocol.py:122–130`; facts deduplicated as in `src/dec031_docred.py:79–110`).
- The 153 excluded documents have no fact with two or more evidence sentences, so they add 931 facts to the denominator and none to the numerator.
- The value is not in any committed output.
- **Category:** **(a)**. Commit a script and output if it goes in the paper.

**T14 ¶73 [INCONSISTENCY] 2,179 recurring facts vs 2,130; 65% vs 64.4%**
- **Answer:** The two counts use different matching keys. Both cover the same 2,010 documents. See §2.2 of this report. **(a)**, plus wording fix **(b)**.

### §5.2

**T15 ¶76 [INCONSISTENCY] gap 0.044 vs −0.043 vs about 0.042**
- **Answer:** 0.044 is the no-aggregation F1, not a gap. R2 gives 0.042 and R3 gives 0.043. See §2.1 of this report. **(b)**

**T16 ¶78 [INCONSISTENCY] Table 1 0.23% vs 0.17% (difference 0.0006), against the interval +0.0002**
- **Answer:** The paired interval uses the 400 documents common to both arms. See §2.6 of this report. **(b)**: add "on the 400 documents both arms share".

**T17 ¶134 Figure 2 "to be redrawn"**
- **Answer:** See §2.8 of this report. **(c)**: the image is needed, because it is not in this repo or in his `.docx`.

### §5.4

**T18 ¶182 [AUTHOR TO VERIFY] meaning of the held-out counts (35 and 92)**
- **Answer:** Same as T12. **(a)**

**T19 ¶185 [AUTHOR TO VERIFY] number of test-split subjects and admitted triples per rule (Table 3)**
- **Answer:** See §2.7 of this report. **(a)**: add the counts to the caption.

**T20 ¶213 [AUTHOR TO VERIFY] how up to 21 observations arise with a four-iteration loop**
- **Answer:** See §2.5 of this report. **(b)**: the description of the 31 triples is wrong.

**T21 ¶215 [AUTHOR TO VERIFY] each Table 4 cell, and which key the DocRED ΔF1 interval uses**
- **Answer:** See the Table 4 check below. Two cells are misrounded; the DocRED ΔF1 row uses the normalised key (the pre-registered primary), not the exact key named in the row. **(b)**

### §5.5

**T22 ¶248 [INCONSISTENCY] 61,772 stored triples vs 61,676 stored scores**
- **Answer:** 61,772 is all triples; 61,676 is triples with a stored score. See §2.3 of this report. **(b)**: a denominator fix for the 98.7%.

**T23 ¶249 [INFORMATION REQUIRED] DySECT recall check: recall with and without deduplication, model, judge, number of documents, interval**
- **Answer:** All available. See §2.4 of this report. **(a)**

**T24 ¶249 [AUTHOR TO VERIFY] file and line for 78 of 100**
- **Answer:** `megagonlabs/dysect@8d6c680`, `data_prep.py:6` and `:127–128`. See §2.4 of this report. **(a)**

**T25 ¶249 [AUTHOR ACTION] inform the DySECT authors before submission**
- **Answer:** Not done, according to the files. This is an author action. **(c)**: decide who writes and when.

### §6 Discussion

**T26 ¶254 [AUTHOR TO VERIFY] that the count of 29 and the gap of 0.043 use the same matching key**
- **Answer:** Yes. Both use the normalised key in the protocol check: `g2_raw` 29 and `gap_R3` −0.042554 (`outputs/dec033_protocol/analysis_result.json:35,40`).
- The 29 is also identical under every key in DEC-031 (`g2_facts` 29 at `outputs/dec031_docred/analysis_result.json:34,59,85,110,136,161`).
- The bound applies to R3, which admits on two or more distinct sources.
- **Category:** **(a)**

**T27 ¶256 [REMOVE] conjecture sentence**
- **Answer:** Editorial. The DySECT numbers do not test that sentence; I agree with removing it. **(a)**

**T28 ¶261 [AUTHOR TO VERIFY] explanation of the GEO/OTHER reversal**
- **Answer:** No file offers or tests an explanation. `Evidence log.md` (EVID-054) and the DEC-038 pre-registration (`Decision log.md:3839ff`) only report it. **(d)**: keep it as an unexplained observation.

### §7 Limitations

**T29 ¶265 [AUTHOR TO VERIFY] ECE value (the displaced "= 0.333")**
- **Answer:** ECE = 0.33319 → **0.333**; Brier = 0.29694 → 0.297 (`outputs/dec003_real_calibration/ece_real.json:5–6`).
- It applies to the product domain, 50-product run (dataset A): 657 triples, 10 bins (`ece_real.json:2–4`). Our LaTeX has it at `paper/main.tex:803`.
- **Category:** **(a)**. Say "product domain, dataset A" in the sentence.

### Back matter

**T30 ¶273 [INFORMATION REQUIRED] Zenodo DOI**
- **Answer:** None exists. `paper/zenodo_metadata.json` still has `[NEEDED]` for affiliations, ORCIDs, licence and version.
- Zenodo can reserve a DOI before publishing (`prereserve_doi`), so a DOI can be cited at submission.
- **Category:** **(c)**: affiliations, ORCIDs and licence are needed from both authors.

**T31 ¶274 [AUTHOR TO VERIFY] 16 entries to remove "unless the Supplementary Material cites them"**
- **Answer:** See §3.4 of this report. **(b)** and **(c)**

**T32 ¶274 [VERIFY CITATION] Aminnaseri et al. (2026), DeepSeek-AI (2025), Anthropic (2026), Efron & Tibshirani (1986)**
- **Answer:** See §3.3 of this report. **(a)**

**T33 ¶274 Wilson (1927) should also be cited in §4.5**
- **Answer:** Wilson 1927 is not in our bib, and our Table 2 caption only says "Wilson 95%" (`paper/main.tex:580`). Bib details are in §3.3. **(b)**

**Not tagged, but related:** his Figure 3 and Figure 4 are marked "image unchanged", but neither exists in 672ccbb (§0, item 7). **(c)**

### Table 4 check (T21), cell by cell

| Row | His cell | File value | Verdict | Source |
|---|---|---|---|---|
| DocRED exact ΔP | +0.190 [0.084, 0.315] | 0.190217 [0.084286, 0.315165] | OK | `outputs/dec031_docred/precision_ci.json:19–23` |
| DocRED exact precision R2 → R3 | 0.060 → 0.250 | 0.059783 → 0.25 (11/184 → 9/36) | OK | `outputs/dec031_docred/analysis_result.json:40,66` |
| DocRED exact ΔF1 | −0.0003 [−0.0009, 0.00003] | exact key: −0.000327 [−0.000855, 0.0000263]; norm key (pre-registered primary): −0.000326 [−0.000854, 0.0000276] | Rounds the same under both keys. The text calls it "the pre-registered ΔF1", which is the **norm** key, while the row says "exact key". Label the key. | `analysis_result.json:290–296` (norm), `:302–308` (exact) |
| DocRED oracle ΔP | +0.289 [0.204, 0.384] | 0.288862 [0.203618, 0.384300] | OK | `precision_ci.json:55–59` |
| DocRED oracle precision R2 → R3 | 0.117 → 0.406 | 0.116935 → 0.405797 | OK | `analysis_result.json:142,168` |
| DocRED oracle ΔF1 | "not reported" | −0.0000968 [−0.000462, 0.000102] → −0.0001 [−0.0005, 0.0001] | Can be filled | `analysis_result.json:314–320` |
| DocRED duplicates | 154 / 194 | 154 / 194 | OK | `analysis_result.json:62`; alias_R2 `within_sentence_duplicate_observations` |
| BioRED Llama ΔP | +0.054 [0.015, 0.094] | 0.054073 [0.015218, 0.093783] | OK | `outputs/dec032_biored/analysis_result.json:149` |
| BioRED Llama precision R2 → R3 | "not reported" | 0.126482 → 0.180556 (32/253 → 26/144) | Can be filled | `dec032 …:65,95` |
| BioRED Llama ΔF1 | −0.0021 [−0.0048, **−0.0002**] | −0.002108 [−0.004761, −0.000148] | **Upper bound should be −0.0001** | `dec032 …:141` |
| BioRED Llama duplicates | 138 | 138 | OK | `dec032 …:30` |
| BioRED DeepSeek ΔP | **+0.004** [−0.011, 0.016] | 0.003495 [−0.010853, 0.016151] | **Point estimate should be +0.003** | `dec032 …:357` |
| BioRED DeepSeek precision R2 → R3 | "not reported" | 0.295775 → 0.299270 (42/142 → 41/137) | Can be filled | `dec032 …:273,303` |
| BioRED DeepSeek ΔF1 | −0.0004 [−0.0012, 0.00002] | −0.000380 [−0.001227, 0.0000240] | OK | `dec032 …:349` |
| BioRED DeepSeek duplicates | 6 | 6 | OK | `dec032 …:238` |

The paper repeats these values in §5.4 ("lowered its F1"). Check our LaTeX for the same two roundings when making edits: the Oct verification marked them OK at the time.

---

## 2. The specific checks you asked for

### 2.1 DocRED gap: 0.044 vs 0.043 (and 0.042)

**Your expectation is partly right: 0.044 is not a gap.**

| Figure in text | What it is | Value | Source |
|---|---|---|---|
| "(0.044)" | F1 with **no aggregation** (not a gap) | 0.044136 | `outputs/dec031_docred/analysis_result.json:17` |
| implied gap behind "7.3%" and "0.039 below" | R2 − no aggregation, exact key | −0.042227 [−0.047328, −0.037416] | `analysis_result.json:254–263` |
| same, normalised key | R2 − no aggregation, norm key | −0.042229 [−0.047329, −0.037417] | `:266–275` |
| oracle closed 7.3% | share of the R2 gap closed by the alias key | 0.073295 | `:328` |
| +0.0031 [0.0017, 0.0047] | oracle alias − exact, R2, F1 | 0.003095 [0.001699, 0.004710] | `:230–240` |
| 0.039 below [−0.044, −0.034] | oracle alias R2 − no aggregation | −0.039132 [−0.044159, −0.034410] | `:278–287` |
| Table 1 −0.043 [−0.048, −0.038] | **R3** − no aggregation, norm key | −0.042554 [−0.047664, −0.037788] | `outputs/dec033_protocol/analysis_result.json:40–45` |

Check: 0.042227 × 0.073295 = 0.003095, and 0.042227 − 0.003095 = 0.039132. The professor's "about 0.042" is the R2 gap.

**Fix:** "aggregation (R2) lowered F1 by 0.042 from 0.044 with no aggregation, under every matching key …; Table 1 reports −0.043 because it uses R3."

### 2.2 2,179 vs 2,130

**Your expectation needs correcting.** It is not two different document sets: it is **two matching keys over the same 2,010 documents**.

- **2,179** = facts recurring in two or more documents among all 4,051 annotated dev + train documents, under the DEC-037 key (NFKC, lowercase, punctuation replaced by spaces; `scripts/dec037_docred_cross_document_check.py:28–31`). Source: `outputs/dec037_docred_redundancy_check/summary.json:320` (with `:305` = 4,051 documents and `:319` = 45,212 facts).
- **The 2,010-document subset was built with that same key**: "every DocRED dev/train_annotated document containing ≥1 gold fact (NFKC-lowercase-punctuation-normalised first-mention names, relation) that also appears in another document (EVID-053)" (`outputs/dec038_crossdoc/doc_list.json`, key `rule`). By construction it contains all 2,179 facts.
- **2,130** = the same count over the 2,010 documents under the pre-registered `normalize_b` key. That key also drops a possessive "'s", deletes periods and apostrophes rather than spacing them, and drops a leading article (`src/dec031_docred.py:61–76`). Source: `outputs/dec038_crossdoc/analysis_result.json:4`, computed at `scripts/dec038_analyze.py:283`.
- **2,179 is also stored in the DEC-038 output** (`analysis_result.json:5`), but as the hard-coded constant at `scripts/dec038_analyze.py:284`, not as a computed value.
- **Percentages:** 65% = (737 + 360 + 322)/2,179 = 1,419/2,179 = 65.1% (DEC-037 key; `top_relations_among_recurring_facts`). 64.4% = 1,372/2,130 (normalize_b key; `dec038 …:18,144`, GEO 1,372 + OTHER 758 = 2,130). Both are correct for their key.
- **Not computed:** I did not check fact by fact why 49 facts drop out under `normalize_b`. It would be a quick offline script if a reviewer asks.

**Fix (§4.1):** "built with a punctuation-insensitive key under which 2,179 facts recur; under the pre-registered matching key used for all analyses, 2,130 recur."

### 2.3 61,772 vs 61,676

**Confirmed, with corrected line numbers.** In `outputs/dec035/dysect_kb_audit.json`:
- line **15**: `"triples": 61772` (all triples)
- line **10**: `"has_stored": 61676` (triples with a stored overall score)
- line 14 is `stored_eq_repeat_counted_cnor` = 60,987 (not the 61,772)

The 61,676 breaks down as 60,987 repeat-counted (`:14`) + 370 trusted or seed (`:13`) + 319 stale (`:12`). `mutex_division_fired` = 0 (`:11`). So 96 triples have no stored score.

**Fix needed:** "98.7% of the 61,772 stored triples" divides 60,987 by all triples, including the 96 with no score. Use either "60,987 of the 61,676 triples with a stored score (98.9%)" or "of all 61,772 triples (98.7%)", and drop "stored". This is computed in session: 60,987/61,676 = 0.98883.

### 2.4 DySECT recall check and the 78 of 100

Recall check, from `outputs/dec035b_stepA/summary.json`:
- **Documents:** 500 (`:2`), the first 500 after DySECT's own `random.seed(1)` shuffle (`scripts/dec035b_dysect_stepA.py:17,118–121`)
- **Extractor:** `meta-llama/llama-3.3-70b-instruct`
- **Judge:** `openai/gpt-4.1-mini`

| Arm | Mean per-document recall (primary) | Macro recall | Lines |
|---|---|---|---|
| no knowledge base | 0.26649 | 0.23797 | `:7–8` |
| original knowledge base | 0.36079 | 0.32172 | `:13–14` |
| deduplicated knowledge base | 0.35276 | 0.32228 | `:19–20` |

- **Original − deduplicated:** +0.80 percentage points (0.80292), 95% CI [−0.77, 2.35] (`:25–30`). This is a paired per-document bootstrap with 10,000 resamples (`dec035b …:21–22,50,281–283`).
- **Pre-specified "meaningful" threshold:** 2 pp; result `meaningful_ge_2pp: false`.
- **Identical prompts:** 102 of 500 documents got identical prompts under both knowledge bases (`docs_with_identical_prompt`).

78 of 100 (checked by fresh clone of `megagonlabs/dysect`, checked out at 8d6c680, dated 2026-03-02):
- **`data_prep.py:6`:** `seed_ids` is a 100-element set; 78 elements are < 500 (counted in session).
- **`data_prep.py:118`:** `random.seed(1)` and a shuffle.
- **`data_prep.py:127–128`:** `if dev_count < 500: dir_name = 'dev'`. This makes every one of the first 500 shuffled positions an evaluation (`dev`) document, overriding the `seed` assignment at `:124–125`.
- **Evaluation reads `data/docred/dev/…`** (`llm-extractor/scripts/eval_dysect.py:220–225`).

Caveat for the wording: because of the override, the script itself writes those 78 documents to `dev`, not to `seed`. The claim that the released knowledge base was built from exactly the `seed_ids` documents rests on the knowledge base's own source-document list (`paper/supplementary.tex:1286–1293`). No committed output holds that.

### 2.5 "31 triples observed 2 to 21 times" with a 4-iteration loop

Source: `outputs/dec006_scaleup_probkb/train_kb/pkb_snapshot_iteration_4.csv`. This is dataset B: 2,241 rows, λ = 0.75, τ = 0.88, 4 iterations (`config.json`). The 31 are the above-threshold triples with no structured observation; all 31 have `gold_label` 0. This matches `outputs/dec018_provenance_filter/dropped_triples.csv` (31 rows, all `False`). The breakdown below was computed in session.

**How 21 arises:**
- The top triple is ("laptop device", has_noise_cancellation, no).
- Its 21 observations come from **7 different product descriptions**: product_4 ×4, product_41 ×4, product_151 ×4, product_21 ×3, product_134 ×3, product_164 ×2, product_123 ×1.
- The extractor wrote the generic category noun as the subject, so one key collects extractions from many products' descriptions over the 4 reads.

**Distinct sources per triple among the 31:**

| Distinct sources | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Triples | 11 | 10 | 5 | 1 | 2 | 1 | 1 |

So 20 of 31 are not single-source repeats.

**Within-call duplicates also occur:** the largest number of observations from one source for one triple is 6, which is more than 4 iterations. That can only happen if the extractor repeats the fact within a call.

**R3 does not remove most of them:** R3 admits 19 of the 31 at τ = 0.88 (R2 admits all 31). In the test split, R2 admits 20 and R3 admits 13 (`outputs/dec026_aggregation_rules/product200_per_triple_scores.csv`, columns `R2_published`, `R3_source_count`, `split`). The 7 test false positives R3 removes on dataset B (R2 fp 24 → R3 fp 17; `product200_metrics_summary.json` `fixed_tau_0.88`) are all among these 31.

**Fix:**
- §5.4: "observed 2 to 21 times each, through repeated reads (4 iterations), duplicate emissions within a call, and, for generic subjects such as 'laptop device', extractions pooled from up to 7 product descriptions; R3 removes 12 of them."
- §6.2: drop "31 of 31 repeat-driven".
- Remark 1's premise that temperature-0 re-reads give identical outputs is also qualified by these within-call repeats.

### 2.6 Table 1: 0.23% vs 0.17%; ECE; τ

- **0.23% vs 0.17%:**
  - 0.23% = DeepSeek sentence-level share on its 400 documents (0.0022501, `dec033 …:76`).
  - 0.17% = Llama sentence-level share on all 845 documents (0.0016749, `:37`).
  - The paired comparison uses **only the 400 documents both arms share**: `ids = sorted(set(counts) & set(per_arm[base_key]))` (`scripts/dec033_analyze.py:155`), with `"docs": 400` (`analysis_result.json:347`).
  - Result: +0.000188 [−0.001118, +0.001509] (`:348–352`), which is +0.0002 [−0.0011, 0.0015].
  - Llama's share on those 400 documents is 0.0022501 − 0.0001875 = **0.0020626 (0.21%)**, derived in session from the two file values.
  - **Fix:** "(+0.0002, [−0.0011, 0.0015], on the 400 documents both extractors processed, where Llama-3.1-8B corroborated 0.21%)".
- **ECE:** yes, 0.333 (see T29).
- **τ = 0.70:** see T9. It was fixed before DocRED at scale (pre-registration 8715f35), and with c = 1 any τ in (0.5, 0.75] gives identical results.

### 2.7 Table 3: test subjects and admitted triples per rule

Sources:
- **Test subjects:** dataset A 35 (346 test triples), dataset B 92 (1,153 test triples), from `product657_val_test_split.json:40` and `product200_val_test_split.json:97`.
- **Admitted triples:** `outputs/dec026_aggregation_rules/product{657,200}_metrics_summary.json`, key `n_admitted_test`. Dataset A lines `:12,23,39,50,66,77`; B lines likewise.

At τ = 0.88:

| Rule | A admitted | A TP / FP | B admitted | B TP / FP |
|---|---|---|---|---|
| R1 max-merge | 319 | 140 / 179 | 1,078 | 483 / 595 |
| R2 published | 66 | 55 / 11 | 243 | 219 / 24 |
| R3 distinct sources | 59 | 55 / 4 | 236 | 219 / 17 |

At each rule's own selected threshold:

| Rule | A (τ selected) | B (τ selected) |
|---|---|---|
| R1 | 0.98: 260 | 0.98: 910 |
| R2 | 0.73: 263 | 0.73: 882 |
| R3 | 0.73: 257 | 0.73: 874 |

Test gold keys: A 140, B 483 (`val_test_split.json`, key `recall_denominator`).

### 2.8 Figure 2: what is misleading, and a corrected version

**I could not see the figure.** At 672ccbb our paper has only Figure 1, and his `.docx` contains no images. The points below are judged from his caption and the data it names.

What is misleading in the design the caption describes:

1. **Supply is inflated by selection.** 50.2% is measured on the 845 documents selected because they contain a multi-evidence fact. Over all 998 it is 46.4% (T13).
2. **It shows only the best configuration.** Setting the best extractor against supply shows realisation at its most favourable. The pre-registered reference arm (Llama-3.1-8B, sentence level) realised 0.17% and 0.73%.
3. **Supply bars are not comparable with each other.** BioRED's 35.1% is co-mention, not annotated evidence, and DocRED's 3.4% "names both entities" ceiling applies to name matching from single sentences.
4. **The 3.4% bar is a ceiling for sentence-level name matching only.** It does not bound document-level extraction, which can resolve coreference. So 0.98% against 3.4% is not a "realised vs available" comparison (descriptive ρ against it = 0.29; `dec033 …`, `rho_vs_named` 0.28756).
5. **Scale.** On a linear axis from 50% down to 1%, the realised bars are nearly invisible. On a log axis, the gap looks smaller than it is. Either way, the ratio ρ is the quantity the text uses.
6. **No uncertainty, and the denominator differs.** DeepSeek DocRED sentence-level ran on 400 documents, not 845.
7. **Cross-document results are missing,** although the caption says "the shortfall quantified in Sections 5.1 and 5.2". Section 5.3 is the cleanest case: supply = 100% of G_rec by construction.

Proposed corrected figure (data only; not drawn): two panels with a log x-axis, one row per quantity, and labels in percent.

**Panel A, within documents.**

Supply rows:
- DocRED ≥2 evidence sentences, all 998 documents: 46.4% (computed in session; needs committing)
- DocRED ≥2 evidence sentences, 845 selected: 50.2% (`dec033 …:3`)
- DocRED ≥2 sentences naming both entities: 3.4% (`:4`)
- BioRED ≥2 co-mention sentences: 35.1% (`:5`)

Realised rows: all 8 Table 1 arms, as `g2_verified / gold`.

| Arm | DocRED | BioRED |
|---|---|---|
| Llama, sentence | 19/11,344 | 36/4,906 |
| DeepSeek, sentence | 12 on 400 docs (0.23%) | 66/4,906 |
| Llama, document | 48/11,344 | 37/4,906 |
| DeepSeek, document | 111/11,344 | 152/4,906 |

Lines in `dec033 …`: 36, 75, and the `g2_verified` fields of each arm. Add Wilson 95% intervals from these counts. Each realised marker is labelled with ρ.

**Panel B, across documents (Table 2).** Supply = G_rec (GEO 1,372; OTHER 758). Realised = recovered from two or more documents with Wilson 95% intervals (`outputs/dec038_crossdoc/analysis_result.json`, key `P1_G_rec_recovered_from_2plus_docs`; GEO lines from 19, OTHER lines from 145):
- DeepSeek-V3.2: 0.87%, 4.09%
- Llama-3.1-8B: 2.11%, 0.79%

**Caption:** state the denominators, the 400-document subset, and that BioRED supply is co-mention.

---

## 3. Citations

All DOIs below were looked up on Crossref (api.crossref.org) during this check. Candidates are marked **to be verified**: we still need to read each paper and confirm it says what we would cite it for.

### 3.1 [CITATION NEEDED] ¶9: a pipeline other than DySECT that gates facts on multi-source support (to be verified)

1. Mitchell, T., Cohen, W., Hruschka, E., Talukdar, P., Yang, B., Betteridge, J., et al. (2018). Never-ending learning. *Communications of the ACM*, 61(5), 103–115. https://doi.org/10.1145/3191513. NELL promotes candidate beliefs on the basis of support from multiple components. *Hruschka is also a DySECT author.*
2. Carlson, A., Betteridge, J., Kisiel, B., Settles, B., Hruschka, E. R., Jr., & Mitchell, T. M. (2010). Toward an architecture for never-ending language learning. *Proceedings of the AAAI Conference on Artificial Intelligence*, 24(1), 1306–1313. https://doi.org/10.1609/aaai.v24i1.7519. He already cites this in ¶25, but it is not in our bib.
3. Dong, X. L., Gabrilovich, E., Heitz, G., Horn, W., Lao, N., Murphy, K., et al. (2014). Knowledge vault: A web-scale approach to probabilistic knowledge fusion. *Proceedings of KDD 2014*, 601–610. https://doi.org/10.1145/2623330.2623623. This fuses evidence across extractors and sources. Already in ¶25; not in our bib.
4. Downey, D., Etzioni, O., & Soderland, S. (2005). A probabilistic model of redundancy in information extraction. *Proceedings of IJCAI 2005*, 1034–1041. **No DOI; not checked on Crossref.** This is the classic redundancy ("URNS") model.

### 3.2 [CITATION NEEDED] ¶25: source dependence or copying in data fusion (to be verified)

1. Dong, X. L., Berti-Equille, L., & Srivastava, D. (2009). Integrating conflicting data: The role of source dependence. *Proceedings of the VLDB Endowment*, 2(1), 550–561. https://doi.org/10.14778/1687627.1687690. Crossref title: "Integrating conflicting data". **Best fit.**
2. Dong, X. L., Berti-Equille, L., & Srivastava, D. (2009). Truth discovery and copying detection in a dynamic world. *Proceedings of the VLDB Endowment*, 2(1), 562–573. https://doi.org/10.14778/1687627.1687691.
3. Pochampally, R., Das Sarma, A., Dong, X. L., Meliou, A., & Srivastava, D. (2014). Fusing data with correlations. *Proceedings of SIGMOD 2014*, 433–444. https://doi.org/10.1145/2588555.2593674.
4. Li, Y., Gao, J., Meng, C., Li, Q., Su, L., Zhao, B., & Han, J. (2016). A survey on truth discovery. *ACM SIGKDD Explorations Newsletter*, 17(2), 1–16. https://doi.org/10.1145/2897350.2897352. Crossref listed only the first 6 authors in my query; confirm the full author list.

(Yin, Han & Yu 2008, *IEEE TKDE*, is another candidate, but its DOI did not resolve on Crossref in this check, so it is not listed.)

### 3.3 [VERIFY CITATION] items

| Reference | Check result |
|---|---|
| Aminnaseri, M., Kim, H., & Hruschka, E. (2026). A Dynamic Self-Evolving Extraction System. *Proc. 64th ACL (Vol. 3: System Demonstrations)*, 702–714. doi:10.18653/v1/2026.acl-demo.69 | **Verified.** Crossref matches authors, year, title, venue and pages. The ACL Anthology page returns HTTP 200. Bib entry `aminnaseri2026dysect` (`paper/references.bib:516`) matches, and records that the PDF byline spells the name "Amin-Naseri". |
| DeepSeek-AI (2025). DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models. https://huggingface.co/deepseek-ai/DeepSeek-V3.2 | **Verified.** The repository's README citation block matches our bib entry exactly (`references.bib:594`). The repository was created 2025-12-01 (HF API). No DOI exists. |
| Anthropic (2026). Claude Sonnet 5. Model documentation, https://platform.claude.com/docs/en/models/sonnet-5/overview | **URL resolves (HTTP 200).** The page has no publication date, so the year is the year accessed (`references.bib:602`). No DOI exists. |
| Efron, B., & Tibshirani, R. (1986). Bootstrap methods for standard errors, confidence intervals, and other measures of statistical accuracy. *Statistical Science*, 1(1), 54–75. doi:10.1214/ss/1177013815 | **Verified** on Crossref. Not in our bib. For the percentile interval specifically, the textbook is often cited instead: Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall. doi:10.1007/978-1-4899-4541-9 (verified on Crossref). Choose one. |
| Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the American Statistical Association*, 22(158), 209–212. doi:10.1080/01621459.1927.10502953 | **Verified** on Crossref. Not in our bib. |

### 3.4 The 16 references to remove, and the supplement

Our paragraph (`paper/main.tex:157–163`) and how his list maps onto `paper/references.bib`:

| His entry | Our bib key | Cited in `supplementary.tex`? |
|---|---|---|
| Asai et al. (2024) | `asai2023selfrag` (year field 2024) | No |
| Bach et al. (2017) | `bach2017psl` | No |
| **Bordes et al. (2013)** | **not in bib** | n/a |
| Edge et al. (2025) | `edge2025graphrag` | No |
| Gutierrez et al. (2024) | `gutierrez2024hipporag` | No |
| Guu et al. (2020) | `guu2020realm` | No |
| **Hoffart et al. (2011)** | **not in bib** | n/a |
| Ji et al. (2022) | `ji2021kgsurvey` (year 2022) | No |
| Lewis et al. (2020) | `lewis2020rag` | No |
| Nguyen (2020) | `nguyen2020kgcsurvey` | No |
| **Ratner et al. (2017)** | **not in bib** | n/a |
| Ribeiro et al. (2016) | `ribeiro2016lime` | No |
| **Suchanek et al. (2007)** | **not in bib** | n/a |
| **Vrandečić & Krötzsch (2014)** | **not in bib** | n/a |
| **Wang et al. (2017)** | **not in bib** (we have only Wang 2023 ×2 and 2024) | n/a |
| Zhao et al. (2024) | `zhao2023explainability` (year 2024) | No |

- **Supplement:** none of the 10 keys present in our bib is cited in `supplementary.tex` (0 matches each). Each is cited exactly once in `main.tex`, all in that paragraph. Removing the paragraph leaves all 10 uncited in both documents, so they can be deleted from `references.bib`. Both documents use the same `references.bib` (`main.tex:942`, `supplementary.tex:2104`).
- **The other 6 do not exist in our source.** His description of the paragraph (entity linking, weak supervision, knowledge-graph embedding, Wikidata) does not match our paragraph either.
- **His version also cites about 13 works we do not have:** Mintz 2009, Riedel 2010, Carlson 2010, Dong 2014, Niklaus 2018, Zeng 2020, Zhou 2021, Zhang 2021, Lee 2017, Guo 2017, Kadavath 2022, Efron & Tibshirani 1986, Wilson 1927. Hu 2022 and Dettmers 2023 are in our bib.

**Conclusion:** he edited from a source other than 672ccbb, possibly an older Word draft with a different reference list. **(c)**: ask which file he started from, and whether his §2.1 additions should be kept. If kept, each needs a verified bib entry.

---

## 4. Grouped summary

### (a) Answered from files
- T2, T27: editorial removals; nothing to verify.
- T6: N(t) is the stored R2 value under both rules (`dec026 …replay.py:119–120`).
- T7, partly: prompts, output token limits, network-retry and parse-failure handling, provider routing policy.
- T9: τ = 0.70 was set by arithmetic in DEC-020 and fixed in DEC-031's pre-registration (8715f35) before extraction.
- T12, T18: threshold grid 0.00–1.00 in steps of 0.01, highest validation F1, ties to the higher τ. Split on subject strings, seed 42, halves. A has 69 subjects (35 test); B has 183 (92 test). Test subjects are products plus spurious subjects.
- T13: 998-document evidence rate = 46.36%. Computed in session; needs a committed script and output if it goes in the paper.
- T14: 2,179 vs 2,130 are the same documents under different keys (§2.2).
- T19: Table 3 counts (§2.7).
- T23, T24: DySECT recall check details; `data_prep.py:6` and `:127–128` (§2.4).
- T26: the 29 and the 0.043 both use the normalised key.
- T29: ECE 0.333 (dataset A).
- T32: Aminnaseri 2026, DeepSeek-AI 2025 and Anthropic 2026 verified; Efron & Tibshirani 1986 verified (§3.3).

### (b) Needs a correction in the text
1. **§4.3 and §7:** public-corpus confidence is fixed at 1.0 and not requested in the prompt. The 0.905 statement does not apply to the implementation, and the gate is exactly two or more observations or sources (T5, T8).
2. **§5.2.1:** 0.044 is the no-aggregation F1; the R2 gap is 0.042 and Table 1's R3 gap is 0.043 (T15).
3. **§5.2.2:** the +0.0002 interval is on the 400 shared documents, where Llama's share was 0.21% (T16).
4. **§4.1 and §5.1:** state the two keys behind 2,179 and 2,130 (T14).
5. **§5.4 and §6.2:** the 31 triples come mostly from several sources through generic subjects; R3 removes only 12 of them (T20).
6. **§5.5:** the 98.7% denominator (T22).
7. **Table 4:** BioRED Llama ΔF1 upper bound −0.0001, not −0.0002; DeepSeek ΔP +0.003, not +0.004. DocRED ΔF1 is the norm key, so relabel it. Three "not reported" cells can be filled (T21).
8. **§3.2:** say N(t) is held at the R2 run's value (T6).
9. **§4.5:** the bootstrap and split units are subject strings, not products (T12).
10. **Add citations** for ¶9 and ¶25 once chosen (T1, T3). Add bib entries for Efron & Tibshirani and Wilson (T10, T33).
11. **Remove the 10 present bib entries** with the paragraph (T4, T31).
12. **If 46.4% is used,** commit a script and output for it first (T13).

### (c) Needs information from the professor
- Which source file he edited from: his reference list and his §2.1 additions do not match 672ccbb (T4, T31, §3.4).
- The images, or the source, for Figures 2, 3 and 4. They do not exist in our current paper (T17, §0 item 7).
- Zenodo metadata: affiliations, ORCIDs, licence, version (T30).
- Who informs the DySECT authors, and when (T25).
- Which candidate citations (§3.1, §3.2) he prefers, after we verify them.

### (d) Cannot be verified from files
- The exact dates of the API runs. Records have no timestamps; only commit dates are available (T7).
- Which provider served each non-logprob call. OpenRouter's choice was not recorded (T7).
- A platform-side record of the pre-registration order: none exists, the GitHub events have expired, and there is no Software Heritage archive (T11).
- Whether τ = 0.70 was fixed before the DEC-020 pilot's own run, as opposed to before DEC-031 (T9).
- Any explanation of the GEO/OTHER reversal (T28).
