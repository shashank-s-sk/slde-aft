# Verification reports (Prof. Ebada, Slack 27 Oct)

No manuscript edits were made and nothing has been committed. Every value below was
checked against the committed file named. "File" is the ground truth; tables were
checked against it too. Line numbers refer to `paper/main.tex` (M) and
`paper/supplementary.tex` (S) at commit c83d2a4.

Status key: **OK** = matches the file at the printed precision. **MISMATCH** = differs
from the file. **WORDING** = number matches, but the prose misdescribes it. **TRACE GAP** =
no committed output file holds the value (only the Evidence log, or nothing).

---

# Report 1: Results-table pass (abstract, Sections 4-7, conclusion)

## 1A. Mismatches and gaps (summary)

| # | Claim as printed | Location | File says | Type |
|---|---|---|---|---|
| 1 | BioRED DeepSeek-V3.2 sentence gap **−0.065** | Table 1 (tab:protocol-results), M545 | `dec033_protocol/analysis_result.json` arms.biored/deepseek/sentence.gap_R3 = −0.06447 → **−0.064** (prose at M483 correctly says 0.064) | MISMATCH (rounding) |
| 2 | BioRED DeepSeek-V3.2 document gap CI **[−0.038, −0.016]** | Table 1, M547 | gap_R3_ci upper = −0.015468 → **−0.015** | MISMATCH (rounding) |
| 3 | BioRED R2 lowered F1 **by 0.041** (Llama-3.1-8B) | §5.2.1, M482 | `dec032_biored/analysis_result.json` llama.sentence.comparisons.R2_vs_naive_F1 = −0.040479 → **0.040** (CI [−0.049, −0.033] OK). The Evidence log (EVID-047) repeats the same "−0.041". | MISMATCH (rounding) |
| 4 | "(corroborated: 0.73% and 1.35%; difference **+0.0059, [0.0021, 0.0098]**)" | §5.2.1, M486–487 | +0.0059 is the difference in the share **recovered from ≥2 sentences** (dec032 g2_share 0.013453 − 0.007542). The **corroborated** difference is **+0.0061 [0.0024, 0.0100]** (`dec033_protocol/analysis_result.json` comparisons["biored/deepseek/sentence vs biored/llama/sentence"].g2_verified_share_diff). The [0.0021, 0.0098] CI appears only in the Evidence log (EVID-047), not in any output JSON. | MISMATCH (wrong quantity for the label) + TRACE GAP |
| 5 | R1−R2, dataset B, recall CI **[0.444, 0.650]** | Table 3 (tab:dec026-bootstrap-tau088), M652 | `dec026_aggregation_rules/product200_bootstrap_ci_fixed_tau.json` R1.recall.ci_lower = 0.443497 → **0.443** | MISMATCH (rounding) |
| 6 | "no contested score came near the threshold (**maximum 0.581**)" (stated for both datasets) | §5.4, M625 | 0.581 is dataset A only (`product657_per_triple_scores.csv`, max R4 over contested functional slots). Dataset B max is **0.606** (`product200_per_triple_scores.csv`). The conclusion (far below τ = 0.88) still holds. | MISMATCH (scope) |
| 7 | OTHER: 758 multi-document facts, "**561** of them in two documents" | §7, M850 | `dec038_crossdoc/analysis_result.json` strata.OTHER.recall_on_G_rec_by_n_docs["2"].n = **548** (both arms). 561 is not in any output file or log. | MISMATCH |
| 8 | Spearman ρ(A(t), n_obs) "stayed at **0.88**–0.95 under both" (verbalized and token-logprob) | §5.4, M679–680 | `dec036/dec036_summary.json`: verbalized and token-logprob (the primary) range **0.894–0.949 → 0.89–0.95**. 0.878 occurs only with the *secondary* object-token logprob (A, Llama). | MISMATCH (range draws on an unnamed secondary) |
| 9 | Dataset B primary "**borderline**" (also abstract M47: "borderline on the other") | §5.4, M667–668; abstract | `dec036/replay/B_deepseek-v3.2_verbalized_bootstrap_ci_fixed_tau.json`: CI [0.000, 0.0271], **excludes_zero: false**. B is a null. The "holds" verdict is still correct under DEC-036's rule (CI excludes 0 on ≥1 dataset, none reversed). The same applies to the Llama rerun on B (+0.013 [0.000, 0.033], excludes_zero false; prose says "weaker") and to DeepSeek logprob on B (+0.008 [0.000, 0.027]). | WORDING (null described as borderline) |
| 10 | "R4 is an exact null and **R6 is negative**" | §6.2, M769–770 | R6 was negative on A only (`product657_bootstrap_ci.json` [−0.087, −0.012]); null on B (`product200_bootstrap_ci.json` [−0.030, +0.0015]). §5.4 (M626–628) states this correctly. | WORDING |
| 11 | DocRED R3−R2 precision **+0.190 [0.084, 0.315]** and **+0.289 [0.204, 0.384]** | §5.4, M687–688 | Point values match `dec031_docred/analysis_result.json` (0.0598→0.25; 0.1169→0.4058). The CIs are in the Evidence log only (EVID-046 table); no output JSON holds a precision bootstrap for DocRED. | TRACE GAP |
| 12 | Excluding parse failures, **ρ = 0.010 and 0.028** | §7, M829 | Evidence log only (EVID-048, "descriptive, not pre-registered"). | TRACE GAP |
| 13 | Llama-3.1-8B produced **811** triples with the right concept pair and the wrong relation, vs 473 correct | §5.2.1, M489–490 (also S1908, S1945) | 473 is OK (dec032 tp). **811 is not in any output, log, or Evidence-log entry.** I recomputed it from `outputs/dec032_biored/extractions/llama_sentence` with the dec032 alias matcher: 695 (distinct, valid relation type), 745 (raw, valid type), 763 (raw, any predicate), 821 (raw, counted per matching gold fact). None gives 811. | TRACE GAP (unverifiable; possibly wrong) |
| 14 | DySECT: **78 of the 100** KB documents among its 500 evaluation documents | §5.5, M721–723 | Re-derived by hand in S12 (S1279–1291) from a fresh DySECT clone; no committed output file. | TRACE GAP |
| 15 | Mutual-exclusion division applied to "**0 of 61,676**" stored scores | §5.5, M717 | `dec035/dysect_kb_audit.json` has no explicit counter. It is implied: 60,987 repeat-counted + 370 trusted/seed + 319 stale = 61,676, which leaves none divided. | TRACE GAP (implicit only) |
| 16 | Pre-registration commits are in "Supplementary **Table S19**" | M436 (also S271) | By source order, the pre-registration table (tab:s13-prereg) is **Table S22**. S19 is the error-examples table (tab:s9-examples), and S21 is the status table, which matches the professor's numbering. The reference is hard-coded. I counted 27 table environments (32 captions = 27 tables + 5 figures) because no LaTeX install was available to compile. | MISMATCH (cross-reference) |

Minor, no action needed unless you prefer otherwise: "median about 1.0 against **0.91**" (M678). Verbalized medians are 0.91, 0.91, 0.91, and **0.92** (B, DeepSeek); logprob medians are 0.995–0.99998.

## 1B. Full claim list

Abbreviations: P = `outputs/dec033_protocol/analysis_result.json`; D = `outputs/dec031_docred/analysis_result.json`; B = `outputs/dec032_biored/analysis_result.json`; X = `outputs/dec038_crossdoc/analysis_result.json`; R = `outputs/dec037_docred_redundancy_check/summary.json`; Q = `outputs/dec026_aggregation_rules/`; S36 = `outputs/dec036/` (`dec036_summary.json`, `replay/`); K = `outputs/dec035/dysect_kb_audit.json`; K2 = `outputs/dec035b_stepA/summary.json`.

### Abstract (M47) and Figure 1 (M86–88)

| Claim | Source table | Source file | Status |
|---|---|---|---|
| 50.2% of DocRED gold facts have ≥2 evidence sentences | Table 1 caption | P annotation_rates.docred 0.50167 | OK |
| Extractors corroborated at most 3.1% (BioRED) | Table 1 | P biored/deepseek/document g2_verified_share 0.03098 | OK |
| 0.98% on DocRED | Table 1 | P docred/deepseek/document 0.009785 | OK |
| 2,010-document redundancy subset | Table 2 | X n_docs 2010 | OK |
| Aggregation lowered F1 in every configuration | Tables 1, 2 | P all 8 gap_R3 < 0, CIs < 0; X all 4 P2 CIs < 0; D, B | OK |
| Gain held "robustly on one dataset and borderline on the other" | — | S36 replay, B excludes_zero false | WORDING (#9) |
| Token-logprob "even more compressed" | — | S36 medians 0.995–0.99998 vs 0.91–0.92 | OK |
| 87.5% of concept generalisations pass only through repeated counts | — | K 4030/4604 = 0.8753 | OK |
| Fig. 1: ≥2 evidence sentences 50.2%; at most 3.1% (BioRED), 0.98% (DocRED) | — | as above | OK |

### Section 4: Experimental Setup

| Claim | Location | Source file | Status |
|---|---|---|---|
| DocRED 845 of 998 dev docs; 6,861 sentences; 11,344 gold facts | M314–317 | D n_docs_total 845, records 6861, tp+fn 645+10699 = 11344 | OK |
| BioRED 500 abstracts (400 Train + 100 Dev); 5,462 sentences; 4,906 facts | M323–325 | B n_docs 500, n_sentences 5462, n_gold_facts 4906; split per `src/dec032_biored.py` SPLITS | OK |
| Cross-doc: 2,010 docs (477 dev, 1,533 train); 16,222 sentences; 24,591 facts; 2,130 in ≥2 docs | M333–334 | X n_docs, distinct_gold_facts, G_rec_total_normalize_b; llama calls 16222; `doc_list.json` 477 dev / 1533 train | OK |
| Dataset A 657 candidate triples; B 2,241 | M351–352 | Q product657/product200 per_triple_scores.csv row counts | OK |
| CaRB official scorer, 548 sentences; Llama F1 0.467, DeepSeek 0.571 | M364–366 | `dec001_part6_official_carb/official_carb_scorer_raw_output.txt` | OK |
| Llama below GPT-4o, Claude Sonnet 5, Gemini 2.5 Pro on 30-sentence subset | M366–369 | `dec001_official_carb/official_carb_scorer_raw_output.txt`: 0.496 < 0.504, 0.527, 0.528 | OK |
| 10,000 bootstrap resamples | M430 | n_bootstrap 10000 in Q and S36; scripts for D/B/P/X | OK |

### Section 5.1: Availability

| Claim | Location | Source file | Status |
|---|---|---|---|
| 11,344 facts; 5,691 (50.2%) ≥2 evidence sentences | M455–456 | P 0.50167 × 11344 = 5691 | OK |
| 386 (3.4%) name both entities in ≥2 | M456–457 | P docred_named 0.034027 × 11344 = 386 | OK |
| BioRED 35.1% co-mentioned in ≥2 sentences; 89.7% in ≥1 | M460–461 | B annotation_comention_2plus_share 0.35059; 1plus 0.89666 | OK |
| 45,212 facts; 4,051 docs; 2,179 (4.8%) recur; 65% geographic | M462–464 | R dev+train_annotated: 45212, 4051, 2179 (4.82%); (737+360+322)/2179 = 65.1% | OK |

### Section 5.2.1: DocRED and BioRED

| Claim | Location | Source table | Source file | Status |
|---|---|---|---|---|
| No-aggregation F1 0.044 | M475 | — | D naive f1 0.04414 | OK |
| Normalised key closed about 0% of gap | M476–477 | — | D share_of_naive_gap_closed_R2.norm −0.0000274 | OK |
| Oracle closed 7.3%; +0.0031 [0.0017, 0.0047] | M477–478 | — | D alias 0.07329; comparison 0.003095 [0.001699, 0.004710] | OK |
| Stayed 0.039 below no aggregation [−0.044, −0.034] | M479 | — | D −0.03913 [−0.04416, −0.03441] | OK |
| 29 of 11,344 (0.26%) recovered from ≥2 sentences | M479–480 | — | P g2_raw 29; 29/11344 = 0.256% | OK |
| 19 (0.17%) corroborated | M481 | Table 1 | P g2_verified 19, 0.001675 | OK |
| BioRED R2 lowered F1 by 0.041 (Llama) [−0.049, −0.033] | M482 | — | B −0.04048 [−0.04887, −0.03255] | **MISMATCH (#3)** |
| By 0.064 (DeepSeek) [−0.078, −0.052] | M483 | — | B −0.06409 [−0.07755, −0.05155] | OK |
| Unaggregated recall 0.096 and 0.097 | M484 | Table 1 | B 0.09641, 0.09682 | OK |
| Precision 0.069 vs 0.036 | M485 | — | B 0.06923, 0.03644 | OK |
| 0.75% and 1.35% recovered from ≥2 sentences | M485–486 | — | B g2_share 0.007542, 0.013453 | OK |
| Corroborated 0.73% and 1.35% | M486 | Table 1 | P 0.007338, 0.013453 | OK |
| Difference +0.0059 [0.0021, 0.0098] | M487 | — | see #4 | **MISMATCH + TRACE GAP (#4)** |
| 811 wrong-relation triples vs 473 correct | M489–490 | — | 473: B tp; 811: none | **TRACE GAP (#13)** |

### Section 5.2.2 and Table 1 (protocol check)

| Claim | Location | Source file (P) | Status |
|---|---|---|---|
| DeepSeek doc 0.98% DocRED, 3.10% BioRED | M506–507 | 0.009785; 0.030982 | OK |
| vs 0.17% and 0.73% | M508 | 0.001675; 0.007338 | OK |
| +0.0081 [0.0056, 0.0110] | M508–509 | 0.008110 [0.005635, 0.010981] | OK |
| +0.0236 [0.0169, 0.0314] | M509–510 | 0.023645 [0.016885, 0.031381] | OK |
| Stronger extractor at sentence level +0.0002 [−0.0011, 0.0015] | M510 | 0.000188 [−0.001118, 0.001509] | OK |
| Highest ρ 0.088 BioRED, 0.020 DocRED | M512 | 0.08837; 0.01950 | OK |
| Aggregation lowered F1 in all eight | M512–513 | all gap_R3 < 0 | OK |
| +0.016 [0.003, 0.029]; −0.043 to −0.026 | M516 | gap_diff 0.016346 [0.002963, 0.029250]; −0.04259 → −0.02624 | OK |
| Aggregated recall 0.005 to 0.039 | M517 | R3 recall 0.005300 → 0.039340 | OK |
| DeepSeek document F1 0.184 (DocRED) | M519 | naive f1 0.18393 | OK |
| 0.29 of the 3.4% rate | M519–520 | rho_vs_named 0.28756 | OK |
| Table rows: Recall / Corroborated / ρ, all 8 rows | M540–547 | naive.recall / g2_verified_share / rho | OK (all 24 values) |
| Table gaps and CIs, 8 rows | M540–547 | gap_R3, gap_R3_ci | OK except **#1, #2** |
| Footnote a: random 400 of 845 | M530 | docred/deepseek/sentence docs 400 | OK |
| Footnote b: 12.7%, 18.8% unparsable | M531 | counted from `dec033_protocol/extractions/*`: 107/845, 94/500 | OK |
| Caption annotation rates 50.2%, 35.1% | M529 | annotation_rates | OK |

### Section 5.3 and Table 2 (cross-document)

| Claim | Location | Source file (X) | Status |
|---|---|---|---|
| Recovered from ≥1 doc 3.6–13.1% | M558 | G_rec_recovered_from_1plus_docs: 0.0356–0.1306 | OK |
| From ≥2 docs 0.8–4.1% | M559 | P1 rates 0.0079–0.0409 | OK |
| 13 to 71 admitted keys (three cells with precision gains) | M564 | R3_doc admitted 13, 54, 71 | OK |
| Llama OTHER unaggregated precision 0.038 | M566 | naive precision 0.03835 | OK |
| DeepSeek GEO < OTHER; Llama reverse | M567–568 | 0.87% vs 4.09%; 2.11% vs 0.79% | OK |
| Table 2: G_rec 1,372 / 758 | M592–596 | G_rec | OK |
| ≥1 doc 8.1%, 13.1%, 8.3%, 3.6% | M592–596 | 1plus rates | OK |
| ≥2 docs and Wilson CIs (4 rows) | M592–596 | P1 rate, wilson95 | OK |
| ΔF1 and CIs (4 rows) | M592–596 | P2_F1_R3doc_minus_naive | OK |
| ΔP and CIs (4 rows) | M592–596 | P3_precision_R3doc_minus_naive | OK |
| Admitted 13, 54, 71, 154 | M592–596 | R3_doc admitted_keys | OK |

### Section 5.4 (rule comparison, DEC-036, outside the product domain) and Table 3

| Claim | Location | Source file | Status |
|---|---|---|---|
| A: 657 triples / 35 products; B: 2,241 / 140 | M607 | Q per_triple_scores.csv; 70% of 50 and 200 training products | OK |
| Held-out subjects 35 and 92 | M616 | Q *_val_test_split.json test_subjects | OK |
| R2 admitted no contested slot | M619–620 | Q metrics_summary n_contested..._test 0 | OK |
| Max-merge 6 and 40 (selected); 20 and 69 (τ = 0.88) | M621–622 | Q metrics_summary R1 | OK |
| R4 F1 CI [0, 0] | M624 | Q *_bootstrap_ci.json R4 | OK |
| Max contested score 0.581 | M625 | Q per_triple_scores.csv | **MISMATCH (#6)** |
| R6 below R2 on A [−0.087, −0.012]; not different on B | M626–628 | Q product657 / product200 bootstrap_ci R6 | OK |
| R3 F1 +0.0101 [0.0028, 0.0222]; +0.0039 [0.0013, 0.0075] | M631–632 | Q metrics_summary obs diff 0.01005 / 0.00389; bootstrap_ci CIs | OK |
| R3 at τ = 0.88 raised precision at unchanged recall | M632–633 | Q fixed_tau recall diff 0 [0, 0] | OK |
| Table 3, R1−R2 A: −0.394, +0.607, +0.076, all CIs | M651 | Q product657 metrics (observed) + fixed_tau CIs | OK |
| Table 3, R1−R2 B: −0.453, +0.547, +0.016; CIs | M652 | Q product200 | OK except **#5** |
| Table 3, R3−R2 A: +0.099 [0.032, 0.227], 0.000, +0.019 [0.006, 0.040] | M653 | Q product657 | OK |
| Table 3, R3−R2 B: +0.027 [0.008, 0.052], 0.000, +0.006 [0.002, 0.012] | M654 | Q product200 | OK |
| DEC-036 primary A +0.229 [0.038, 0.417] | M666 | S36 replay A_deepseek verbalized: obs 0.2291, CI [0.0379, 0.4170] | OK |
| B +0.008 [0.000, 0.027]; "borderline" | M667–668 | S36 replay B_deepseek verbalized, excludes_zero false | numbers OK; **WORDING (#9)** |
| Selected-threshold F1 A +0.032 [0.005, 0.075]; B +0.003 [−0.012, 0.015] | M668–670 | S36 0.0323 [0.0049, 0.0753]; 0.0029 [−0.0116, 0.0150] | OK |
| Llama rerun A +0.095 [0.020, 0.215]; originally +0.099 | M670–671 | S36 0.0947 [0.0200, 0.2151]; Q 0.0989 | OK |
| Llama rerun B +0.013 [0.000, 0.033]; originally +0.027 | M671–672 | S36 0.01252 [0.0000, 0.0334]; Q 0.0267 | OK (null; see #9) |
| Logprob A +0.239 [0.049, 0.429]; +0.137 [0.030, 0.284] | M674 | S36 0.2392 [0.0491, 0.4291]; 0.1374 [0.0300, 0.2838] | OK |
| Logprob B +0.008 [0.000, 0.027]; +0.020 [0.004, 0.044] | M675 | S36 0.0080 [0.0000, 0.0271]; 0.0201 [0.0036, 0.0439] | OK |
| Logprob median ≈ 1.0 vs verbalized 0.91 | M678 | S36 summary | OK (minor: one arm 0.92) |
| Spearman 0.88–0.95 | M679–680 | S36 summary | **MISMATCH (#8)** |
| DocRED precision 0.060 → 0.250 (exact key), +0.190 [0.084, 0.315] | M686–687 | D exact_R2 0.0598, exact_R3 0.25; CI Evidence log only | OK / **TRACE GAP (#11)** |
| Oracle 0.117 → 0.406, +0.289 [0.204, 0.384] | M687–688 | D alias 0.1169 → 0.4058; CI Evidence log only | OK / **TRACE GAP (#11)** |
| Discarded 154 and 194 duplicates | M688–689 | D within_sentence_duplicate_observations exact 154, alias 194 | OK |
| 36 admitted, 9 correct | M689–690 | D exact_R3 | OK |
| Pre-registered F1 −0.0003 [−0.0009, 0.00003] | M691 | D PRIMARY R3 vs R2 (norm) −0.000326 [−0.000854, 0.0000276] | OK |
| BioRED precision +0.054 [0.015, 0.094]; 138 duplicates | M692–693 | B 0.05407 [0.01522, 0.09378]; 138 | OK |
| BioRED F1 −0.0021 [−0.0048, −0.0002]; TP 32 → 26 | M693–694 | B −0.002108 [−0.004761, −0.000148]; tp 32, 26 | OK |
| DeepSeek 6 repeats; precision +0.004 [−0.011, 0.016]; F1 −0.0004 [−0.0012, 0.00002] | M695–696 | B 6; 0.003495 [−0.010853, 0.016151]; −0.000380 [−0.001227, 0.000024] | OK |

Note on M686: the precision gain is quoted with the exact key, while the pre-registered F1 test in the same sentence uses the normalised key. Both are labelled, and the norm-key precision gain is +0.192 (Evidence log), so this is not a mismatch.

### Section 5.5: DySECT

| Claim | Location | Source file | Status |
|---|---|---|---|
| 98.7% of 61,772 stored triples carry the repeat-counted score | M712–713 | K 60987/61772 = 98.73% | OK |
| 4,604 generalisations above 0.5; 4,030 (87.5%) only via repeats | M714–716 | K | OK |
| 0 of 61,676 stored scores divided | M717 | K (implied) | **TRACE GAP (#15)** |
| No material effect on recall | M720–721 | K2 orig − dedup +0.80 pp [−0.77, 2.35], meaningful_ge_2pp false | OK |
| 78 of 100 docs | M721–723 | S12 re-derivation only | **TRACE GAP (#14)** |

### Section 6: Discussion

| Claim | Location | Source file | Status |
|---|---|---|---|
| Oracle pooled 28 of 29 facts | M735–736 | D alias_R2 g2_pooled 28 / g2_facts 29 | OK |
| Closed only 7.3% of the gap | M736 | D 0.0733 | OK |
| 3.4% name both entities | M741 | P docred_named | OK |
| Extractors recovered at most 13.1% even once | M744 | X 0.1306 | OK |
| "R6 is negative" | M770 | Q | **WORDING (#10)** |

### Section 7: Limitations

| Claim | Location | Source file | Status |
|---|---|---|---|
| ECE = 0.333 | M798 | `dec003_real_calibration/ece_real.json` 0.33319 | OK |
| 13-predicate schema | M792 | `configs/functional_predicates_product_domain.json` (12 functional + has_color) | OK |
| 138 vs 6 repeats | M811–812 | B | OK |
| 36 admitted, 9 correct | M818–819 | D | OK |
| Unparsable 12.7% (107/845), 18.8% (94/500); DeepSeek 0.1%, 0.6% | M825–827 | counted from `dec033_protocol/extractions/*`: 107, 94, 1/845, 3/500 | OK |
| ρ = 0.010 and 0.028 excluding failures | M829 | Evidence log only | **TRACE GAP (#12)** |
| CaRB 0.467 vs 0.571; below all four on 30 sentences | M836–838 | CaRB scorer outputs | OK |
| OTHER 758 facts, 561 in two documents | M850 | X n = 548 | **MISMATCH (#7)** |
| Precision gains rest on 13 to 71 keys | M851 | X | OK |

### Conclusion (M866–881)

No numbers. The qualitative claims ("aggregation lowered F1 in every configuration", "raised precision where extractors repeat themselves, with a stronger extractor and with token-logprob confidence", "no material effect on recall") are consistent with the files above. The caveat is #9: on dataset B the stronger-extractor precision gain is a null.

---

# Report 2: Supplement closed-loop reporting (S15–S18)

Table S21 = `tab:s12-status` (S1240–1263), the 21st table by source order, which matches the professor's numbering.

## 2A. Is every null or negative result reported with effect size, 95% CI, p (and MDE for a claimed null)?

| # | Result | Location | Effect | CI | p | MDE | Finding |
|---|---|---|---|---|---|---|---|
| A1 | Thirty-seed ablation, feedback controller (null) | S1686–1687, Table S24 | −0.032 | [−0.090, 0.023] | 0.28 (W 0.382) | 0.081–0.085 | Complete. Values match `dec029_ablation_extended/analysis_result.json`. |
| A2 | Thirty-seed ablation, PKB, first pass (null) | S1688, Table S24 | +0.034 | [−0.010, 0.082] | 0.16 (W 0.205) | 0.070–0.086 | Complete, but **no committed output holds the first-pass row.** `dec029/analysis_result.json` contains only the retry-inclusive result. The first-pass values come from EVID-045, recovered from run logs. **t(29) = 1.43 and the first-pass SD 0.163 appear nowhere** (the mean 0.398 is reproducible from EVID-045's per-seed table). TRACE GAP. |
| A3 | Ablation, PKB, retry-inclusive (null) | S1704–1705, Table S24 | +0.048 | [−0.003, 0.101] | 0.087 (W 0.146) | — | Matches the file. No MDE given for this row (file: 0.085 / 0.078). |
| A4 | Leakage-free fine-tuning primary (**negative**) | S1791–1798 | −0.021 | [−0.042, −0.003] | **missing** | n/a (not a null) | **No p-value.** `dec027_leakage_free_finetuning/analysis_result.json` does not compute one either. A bootstrap p (or a statement that none was pre-registered) is needed to meet the rule. |
| A5 | Closed-loop integration test | S1826–1828, Table S26 | −0.008 / < 0.001 F1; 24 vs 5 triples | none | none | none | With a single seed no CI or test is possible, but **the text does not say that no CI or test was possible**. |
| A6 | Conflict adjustment on 117 contested triples: F1 0.185 → 0.167 (negative) | S1577–1578 | −0.018 | none | none | — | Single run, no CI or p, **and not labelled descriptive** in the text. |
| A7 | LLM-only F1 across iterations "did not increase monotonically" (null) | S1671–1673 | 0.367, 0.368, 0.289, 0.418 | none | none | — | Single run, no CI or p, not labelled descriptive. |
| A8 | Five-seed ablations (S4) | S511–524, Table S8 | all reported | all reported | all reported | ≈ 0.29 | Complete. |

## 2B. Softening language

No literal hits for "slightly", "trend toward", "promising", "nearly significant", or "encouraging" in S4, S5, or S15–S18. Equivalent phrasings:

| # | Text | Location | Problem |
|---|---|---|---|
| B1 | "the point estimate favours removing the PKB, and **the interval only just includes zero**" | S1688–1689 | Frames a null (p = 0.16) as near-significant. |
| B2 | "**This agrees with** the offline replay … and with the rival ceiling" | S1689–1693 | Treats a null as directional support (a null cited as partial support). |
| B3 | "The earlier five-seed runs at N=20 and N=50 **point the same way**" | S1713–1715 | Trend language, and **factually wrong for the feedback controller**: S4 (S517–519) reports that its direction *reversed* between scales (+0.142 at N=20). The 30-seed N=50 result is −0.032. |
| B4 | "A secondary, descriptive comparison … is, **by contrast, positive** (t(4) = 5.37, p = 0.006)" | S1801–1802 | Correctly labelled, but sets a descriptive positive against the negative primary. Optional to neutralise. |
| B5 | "its point estimate favours max-merge" | S1959 | Mild; directional reading of a null. |
| B6 | Main text, not the supplement: "borderline on B" | M47, M668 | Null described as borderline (Report 1, #9). |

## 2C. Primary/secondary labels vs Table S21

| # | Analysis | Table S21 says | Supplement says | Finding |
|---|---|---|---|---|
| C1 | Thirty-seed ablation | Primary: paired t-test vs full, with MDE (retry handling unspecified) | First-pass is the headline row; retry-inclusive is the sensitivity row | **Inconsistent with the pre-registered procedure.** EVID-045 headlines the retry-inclusive figures "because that is the procedure DEC-023/EVID-039 used" (the inherited, pre-registered rule), and the committed analysis output contains only the retry-inclusive result. The supplement's choice is the more conservative one for the PKB claim, but the switch is not labelled as a deviation, and Table S21 does not say which version is primary. Needs a decision. |
| C2 | Leakage-free fine-tuning | Primary: paired bootstrap over 40 products; t and Wilcoxon descriptive | Same ("secondary, descriptive") | Consistent. |
| C3 | Closed-loop integration test | **Not listed** in Table S21 or in the pre-registration table S22 | Reported in S16 | Status is unlabelled. Main text M434–435 says "closed-loop analyses were pre-registered", which a reader may take to include it. |
| C4 | Provenance filter (incl. corruption check) | Descriptive, not pre-registered | "remains significant" / "remained significant at every rate" (S1643–1644, S2034) | Inferential wording for an analysis S21 labels descriptive. The CI in S18 ([0.688, 0.911] at 20%) matches `dec028_results.json`. |
| C5 | Calibration | Descriptive | ECE 0.333, Brier 0.297 | Consistent (match `ece_real.json`). |

## 2D. Known caveats

| Caveat | Present? | Unsoftened? | Finding |
|---|---|---|---|
| Fine-tuning negative on the pre-registered primary (−0.021 [−0.042, −0.003]) | Yes: S1791–1798, S5 header, Table S9 and Fig. S1 captions | Yes ("a negative result on the primary, pre-registered fine-tuning test") | Missing p (A4). Note: the Evidence log heading for EVID-044 still reads "PRIMARY RESULT: NULL", which is inconsistent with the manuscript. The manuscript is right: the CI excludes 0 on the negative side. |
| Retry rule applied unevenly in the PKB ablation | Yes: S1697–1706 and the Table S24 caption | Yes ("applied unevenly in the direction of the observed effect") | Not repeated in S18 Limitations ("Ablation power" omits it). See also C1. |
| Closed loop: single seed, Llama-vs-Mistral confound | Yes: S1828–1832 and S18 (S2058–2065) | Yes | **New issue, see D1 below.** |
| Superseded fine-tuning exploration labelled as not current | Yes: S5 header (S577–579), Table S9 caption, Fig. S1 caption, S1749–1750 | Yes | **Stale cross-references, see D2.** |

**D1. The closed-loop treatment arm uses the superseded adapter, and this is not disclosed.** Table S26 (S1846–1848) matches `outputs/dec019_closedloop/final_comparison.json` exactly (499 / 0.898 / 0.246 / 0.386). `outputs/dec025_closedloop/final_comparison.json` labels that same arm "TREATMENT epochs=3 seed43 (DEC-019, **superseded adapter**)". It is the 3-epoch seed-43 adapter from the tuning-leakage exploration (EVID-028/030), which S16 itself says is "not used" (S1749–1750). Related points:
- "seed 43, **the best of three** in the standalone evaluation" (S1829, S2059–2060) refers to the superseded 3-seed run. The 3-epoch configuration now has five seeds in Table S12, where seed 43 (0.2090) is still the best.
- Choosing the best seed is a selection effect, and it is not named as one.
- A rerun with the DEC-025 5-epoch "headline adapter" exists in `dec025_closedloop/final_comparison.json` (KB 492, P 0.911, R 0.246, F1 0.388) and is not reported.
- Neither adapter is the leakage-free selected configuration (8 epochs, DEC-027).

**D2. Stale "main text" pointers after the length reduction.** These sections and tables now live in Supplementary S16, but the text still points to the main text:
- S5 header (S578): "leakage-free, pre-registered evaluation **in the main text** (Automated Fine-Tuning Evaluation)"
- Table S9 caption (S627) and Fig. S1 caption (S653): "the main text's leakage-free fine-tuning table"
- Table S8 caption (S540–541): "the thirty-seed N=50 result is in the main text's thirty-seed ablation table"

## 2E. Does the main-text summary match S16?

Main text M105–107: "closed loop was also evaluated, with **null or negative results** reported in the Supplementary Material". M197–200: "(a thirty-seed ablation, a leakage-free fine-tuning test, and calibration) found **no end-to-end benefit**".

**Finding: accurate for the pre-registered end-to-end tests, but not for everything S16 reports.**
- Null: thirty-seed ablation, both modules.
- Negative: fine-tuning primary.
- Poor: calibration (ECE 0.333).

S16 also reports favourable component-level results:
- Conflict-adjusted scoring +0.043 F1 over unadjusted support (single run).
- Provenance filter precision 93.5% → 100% (significant under corruption up to 20%).
- Fine-tuning raised precision in every seed, and the descriptive pooled-F1 t-test is positive (p = 0.006).
- Closed-loop treatment added 24 vs 5 triples (single seed, confounded, superseded adapter per D1).

Calibration is also listed at M198 among tests that "found no end-to-end benefit", but it is a descriptive measurement, not a benefit test. A more accurate wording would scope the claim to "every pre-registered closed-loop test was null or negative". That is a wording change; nothing was edited.

---

## Method notes

- Checked by reading the JSON/CSV outputs directly. Recomputations (the 811 count; the max contested score; dec036 observed differences; unparsable counts) were run from scratch scripts in the session scratchpad that only read committed files. Nothing in the repo was modified except for adding this report.
- LaTeX is not installed in this environment, so table numbering (S19/S21/S22) was derived from source order, not from a compiled PDF. Worth confirming against the compiled supplement.
