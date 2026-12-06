# SLDE-AFT — Internship Report Source Material (code, data, results, history)

Generated 2026-11-02 from the repository at `E:\slde-aft`, branch `q1-rework`, HEAD `364c403`.
Everything below comes from files in the repository: source code, committed outputs, git history, and the project's own logs. Where a fact could not be confirmed from a file, it is marked **UNVERIFIED**. Where a number appears only in the project's prose logs (`Evidence log.md`, `Results Summary.md`) and not in a committed output file, the source is named as "Evidence log only".

> **How to read the numbers.** The project keeps three status records: `Decision log.md` (DEC-xxx, what was decided and pre-registered), `Evidence log.md` (EVID-xxx, what was actually run) and `Results Summary.md` (the condensed write-up). The README calls these "the authoritative status record". Many early results were later **superseded or retracted** (see §6 and §7). This report always names the final, current number and marks the historical ones.

---

## 1. Repository overview

### 1.1 Purpose

From `README.md`:

> SLDE-AFT — Self-Learning Dual-Source Knowledge Extraction and Automated Fine-Tuning. A closed-loop information-extraction framework combining structured and unstructured extraction, a Probabilistic Knowledge Base (PKB), a feedback controller, synthetic-data generation, and automated LoRA fine-tuning.

The project started as a set of prototype Jupyter notebooks (`SLDE_AFT_DualSource_Final_(20/30/40/50).ipynb`). It was then rebuilt as a modular, tested Python pipeline (`src/`, `scripts/`, `tests/`) to answer supervisor feedback (`professor_feedback.md`, 13 points; `new feddback.md`, round 2). The work produced a journal manuscript, `paper/main.tex`, titled:

> *How Much Corroboration Do LLM Extractors Realise? Source-Counted Noisy-OR Aggregation Across Sentences and Documents*, targeted at **Knowledge-Based Systems** (Elsevier `elsarticle` class; `paper/main.tex:10,29,35`).

The research focus moved over time. It began as "a closed-loop system that improves itself" and ended as "an empirical characterisation of when corroboration-based confidence aggregation can work" (see §7). The manuscript's central finding is that **extractor recall, not the availability of corroborating text, is the binding constraint** (EVID-046/047/048/054).

### 1.2 Folder structure (tracked files, 2–3 levels)

```
slde-aft/
├── README.md                      how-to-run guide + status snapshot
├── requirements.txt               core deps (pinned)
├── requirements-finetune.txt      GPU fine-tuning deps (unpinned)
├── .gitignore                     outputs/* ignored except targeted exceptions (DEC-030)
├── Decision log.md                DEC-001..DEC-038 (status dashboard at top)
├── Evidence log.md                EVID-001..EVID-054 (what was run, with numbers)
├── Results Summary.md             condensed, paper-ready results
├── Learnings.md                   lessons learned, inference table
├── AUDIT.md                       Phase-0 validity-threat audit (2026-09-20)
├── professor_feedback.md          supervisor feedback round 1 (13 points)
├── new feddback.md                supervisor feedback round 2
├── FEEDBACK_DECISIONS.md          index: feedback item -> DEC
├── SLDE-AFT CODEBASE CONTEXT.md   architectural background
├── slde_aft_next_steps.md
├── SLDE.pdf / SLDE_AFT_Mathematical_Contribution_Final.pdf   original manuscript + math spec
├── SLDE_AFT_DualSource_Final_(20|30|40|50).ipynb             original prototype notebooks
├── configs/
│   ├── functional_predicates_product_domain.json
│   ├── functional_predicates_dec003_controlled.json
│   └── docred_functional_predicates.json
├── data/
│   ├── CaRB/                      git submodule (CaRB benchmark + official scorer)
│   ├── BioRED/BioRED/             Train/Dev/Test in PubTator, BioC JSON, BioC XML
│   ├── DocRED/                    dev.json, rel_info.json, train_annotated.json (untracked locally)
│   ├── carb_dev_sample.jsonl      30-sentence CaRB pilot subset
│   ├── carb_full_sample.jsonl     548-sentence CaRB set (untracked)
│   ├── dec003_controlled_observations.jsonl
│   ├── product_split.csv (+ _manifest.json)       50-product 70/10/20 split
│   └── product_split_200.csv (+ _manifest.json)   200-product 70/10/20 split
├── docs/
│   └── reproduction.md            pinned models, decoding, seeds, hardware, licensing
├── notebooks/                     02_..07_ exploratory notebooks (CaRB prep, DEC-003 PKB validation)
├── prompts/                       6 versioned prompt templates (*.txt)
├── src/
│   ├── datasets/                  product_generator, carb_adapter, docred_adapter, biored_adapter
│   ├── extractors/                openrouter_llm, openrouter_openie, openrouter_http, structured
│   ├── pkb_math.py, pkb_instrumentation.py, probkb_v2_adapter.py, deterministic_kb_adapter.py
│   ├── experiment_runner.py, feedback_builder.py, evaluator.py, leakage_split.py
│   ├── synthetic_data_generator.py, prompts.py, provenance_filter.py, pkb_replay.py
│   └── dec027_leakage_guard.py, dec031_docred.py, dec032_biored.py, dec033_protocol.py, docred_official.py
├── scripts/                       65 entry points: dec001_* .. dec038_*, reproduce_all.py, make_paper_figures.py, zenodo_deposit.py
├── tests/                         15 pytest files, 82 tests
├── outputs/                       47 experiment directories (2,586 files tracked)
└── paper/
    ├── main.tex, supplementary.tex, references.bib
    ├── fig_*.pdf / fig_*.png      architecture, reliability, rival ceiling, scalability, finetuning
    ├── sn-jnl.cls, sn-*.bst       Springer template (left over from an earlier venue choice)
    └── *_DRAFT.md, LENGTH_PLAN*.md, Q1_READINESS.md, UNVERIFIED.md, VERIFICATION_2026-10-27.md (untracked)
```

### 1.3 Tech stack and versions

| Layer | Package / tool | Version | Source |
|---|---|---|---|
| Language | Python | 3.12.6 | `requirements.txt` header; confirmed by `python --version` in this environment |
| Data | pandas | 3.0.5 | `requirements.txt` |
| Numerics | numpy | 2.5.3 | `requirements.txt` |
| Statistics | scipy | 1.18.1 | `requirements.txt` |
| HTTP | requests | 2.34.2 | `requirements.txt` |
| Plots | matplotlib | 3.11.1 | `requirements.txt` |
| Tests | pytest | 9.1.1 | `requirements.txt` |
| Fine-tuning | transformers, peft, trl, accelerate, bitsandbytes, datasets | **unpinned** (`requirements-finetune.txt` says no run pinned them) | `requirements-finetune.txt` |
| Fine-tuning | torch / CUDA | **UNVERIFIED**: the RunPod "PyTorch" template image supplied it; no version is recorded | `requirements-finetune.txt` |
| LLM access | OpenRouter chat-completions API (`https://openrouter.ai/api/v1/chat/completions`) | n/a | `src/extractors/openrouter_http.py:17` |
| GPU | RunPod RTX 4090 24 GB (primary), RTX 3090 (some seeds) | n/a | `docs/reproduction.md` |
| Benchmark scorer | CaRB official scorer (`data/CaRB/carb.py`, git submodule, commit `26f0217`) | n/a | `data/CaRB` |
| Manuscript | LaTeX, Elsevier `elsarticle` | n/a | `paper/main.tex:10` |

No `pyproject.toml`, `setup.py` or lockfile exists. `python-dotenv` is deliberately not used: each script parses `.env` with a small inline `load_api_key()` (README).

---

## 2. System architecture

### 2.1 Component diagram (product-domain closed loop)

```mermaid
flowchart LR
    subgraph Data["Data sources"]
        GEN["product_generator.py<br/>generate_products(n, seed=42)"]
        SPLIT["leakage_split.py<br/>70/10/20 split, seed 7"]
    end
    GEN -->|structured row| SX["extractors/structured.py<br/>extract_structured()<br/>confidence = 0.98"]
    GEN -->|unstructured text| LX["extractors/openrouter_llm.py<br/>extract_unstructured_llm()<br/>Llama-3.1-8B via OpenRouter"]
    SPLIT --> RUN
    SX --> KB
    LX --> KB
    subgraph KB["Probabilistic KB"]
        CBA["probkb_v2_adapter.py<br/>CandidateBufferAdapter.accept_candidate()"]
        MATH["pkb_math.py<br/>conservative Noisy-OR + conflict adjustment"]
        INST["pkb_instrumentation.py<br/>refresh_slot_scores(), snapshot CSVs"]
        CBA --> INST --> MATH
    end
    KB -->|top-12 locked context| LX
    KB -->|accepted keys| FB["feedback_builder.py<br/>build_feedback_hint()"]
    FB -->|feedback hint, iterations 2+| LX
    KB -->|triples with C > 0.88| PF["provenance_filter.py<br/>requires a structured source"]
    PF --> SYN["synthetic_data_generator.py /<br/>dec006_regenerate_synth_data.py<br/>JSONL training set"]
    SYN --> FT["dec006_lora_finetune.py<br/>Mistral-7B QLoRA (RunPod GPU)"]
    FT -->|adapter| EVA["dec006_evaluate_adapter.py<br/>greedy decode, evaluator.py P/R/F1"]
    FT -->|adapter re-extracts, iteration 5| KB
    RUN["experiment_runner.py<br/>ExperimentConfig + run_experiment()"] -.orchestrates.-> LX
    RUN -.orchestrates.-> KB
```

### 2.2 Benchmark path (CaRB, DocRED, BioRED)

```mermaid
flowchart LR
    C["CaRB gold TSV<br/>carb_adapter.py"] --> OIE["extractors/openrouter_openie.py<br/>extract_openie_triples(prompt template)"]
    D["DocRED dev/train JSON<br/>dec031_docred.load_docs"] --> OIE
    B["BioRED PubTator<br/>dec032_biored.load_docs"] --> OIE
    OIE -->|per sentence or per document| OBS["observations<br/>(sent_id, s, p, o)"]
    OBS --> AGG["aggregate(): R2 = all observations,<br/>R3 = distinct sources; 1-(0.5)^k >= 0.70"]
    OBS --> NAIVE["no aggregation<br/>(every extraction admitted)"]
    AGG --> EV["evaluate_doc(): alias-aware matcher<br/>+ strict / relaxed / official DocRED"]
    NAIVE --> EV
    C2["CaRB official scorer<br/>data/CaRB/carb.py"]
    OIE -->|CaRB tabbed output| C2
```

### 2.3 How data flows (explanation)

1. **Generation.** `generate_products(n, seed=42)` (`src/datasets/product_generator.py:103`) produces, for each product, a **structured row** (14 columns), an **unstructured text** (7 of the 13 fact sentences, randomly chosen), and two gold sets: `gold_structured` (all 13 facts) and `gold_unstructured` (the 7 facts stated in the text).
2. **Split.** `build_product_split()` (`src/leakage_split.py:34`) assigns products to train/val/test (70/10/20, seed 7). Only train products seed the KB. Val and test products are used for held-out evaluation only.
3. **Iteration 1.** For each train product, the structured extractor emits 13 triples at confidence 0.98 (`src/extractors/structured.py:25`). The LLM extractor reads the text and returns JSON triples with self-reported confidence in [0.80, 0.96] (`src/extractors/openrouter_llm.py:26–55`). Both go into the KB through `accept_candidate()`.
4. **KB update.** `CandidateBufferAdapter.accept_candidate()` (`src/probkb_v2_adapter.py:62`) keys each observation by `(subject.lower(), predicate.lower(), object.lower())`, appends its confidence, then calls `refresh_slot_scores()` (`src/pkb_instrumentation.py:95`). That recomputes the Noisy-OR support and the conflict-adjusted score for every candidate in the same (subject, predicate) slot.
5. **Iterations 2–4.** The prompt also receives the KB's 12 highest-confidence triples ("locked context", `get_locked_context_strings`, `probkb_v2_adapter.py:175`) and, if the feedback controller is on, a hint listing missed facts, false patterns and under-covered predicates (`src/feedback_builder.py:12`). **Note:** the hint is built from train-split gold keys (`experiment_runner.py:233`), so the feedback controller is an oracle-feedback simulation.
6. **Snapshot.** At the end of each iteration, `save_iteration_artifacts()` writes `observations_iteration_N.csv` and `pkb_snapshot_iteration_N.csv` (with gold labels) (`src/pkb_instrumentation.py:264`).
7. **Held-out evaluation.** Val and test products are extracted once with the final locked context and hint. P/R/F1 is computed on the **raw LLM triples**, not on the threshold-admitted KB (`experiment_runner.py:290–316`).
8. **Synthetic supervision and fine-tuning.** Triples above threshold (optionally passing the provenance filter) become training examples in the same JSON-extraction prompt format used at evaluation (`src/prompts.py`). Mistral-7B-Instruct-v0.3 is QLoRA-fine-tuned on a rented GPU (`scripts/dec006_lora_finetune.py`).
9. **Closing the loop.** `src/pkb_replay.py` rebuilds the exact iteration-4 KB from the saved observation CSVs. One more iteration is then run either with the base Llama extractor (control) or the fine-tuned Mistral adapter (treatment) (`scripts/dec019_closedloop_*.py`, `dec025_*`).

The ablation configurations swap components through `ExperimentConfig` (`src/experiment_runner.py:44`): `use_prob_kb=False` injects `DeterministicKBAdapter` (max-merge, `src/deterministic_kb_adapter.py:23`); `use_feedback=False` drops the hint; `use_structured` / `use_unstructured` remove a source.

---

## 3. Data

### 3.1 Datasets

| Dataset | Source / licence | Files | Size in repo | Used subset | Fields |
|---|---|---|---|---|---|
| **Synthetic consumer products** | Generated by this project (`src/datasets/product_generator.py`); no external licence | generated on the fly; splits in `data/product_split*.csv` | n/a | N = 20, 50, 100, 200 (runs); splits: 50 → 35/5/10, 200 → 140/20/40 (`data/product_split*_manifest.json`) | 14 structured columns; text; 13 predicates (below) |
| **CaRB** (open IE) | MIT licence, DAIR group IIT Delhi (`data/CaRB/LICENSE`; `docs/reproduction.md`); git submodule | `data/CaRB/data/gold/test.tsv`, `dev.tsv`; `data/carb_full_sample.jsonl` | gold test.tsv 615 KB | 548 of 641 test sentences (2,026 gold tuples, `outputs/dec001_part6_carb_full/*/metrics.json`); 30-sentence pilot (`data/carb_dev_sample.jsonl`) | sentence, relation, arg1, arg2 (TSV) |
| **DocRED** (document-level RE) | `thunlp/docred` Hugging Face mirror, MIT (`docs/reproduction.md`) | `data/DocRED/dev.json` (998 docs, 12,275 labels), `train_annotated.json` (3,053 docs, 38,180 labels), `rel_info.json` (96 relations) | 4.3 MB / 13.0 MB | DEC-031: 845 dev docs having ≥1 fact with 2+ evidence sentences, 6,861 sentences, 11,344 gold facts; DEC-038: 2,010 docs (477 dev + 1,533 train), 24,591 facts | `vertexSet` (entity mention clusters), `labels` (h, t, r, evidence), `title`, `sents` (tokenised) |
| **BioRED** (biomedical RE) | NCBI FTP (`https://ftp.ncbi.nlm.nih.gov/pub/lu/BioRED/BIORED.zip`); listed as public domain in `docs/reproduction.md` | `data/BioRED/BioRED/{Train,Dev,Test}.{PubTator,BioC.JSON,BioC.XML}` | Train.PubTator 1.6 MB | Train 400 + Dev 100 = 500 abstracts, 5,462 sentences, 4,906 gold facts (`outputs/dec032_biored/analysis_result.json`). Test (100) is never used (DEC-009 rule) | PubTator: title/abstract lines; mention lines (pmid, start, end, text, type, concept ID); relation lines (pmid, type, id1, id2, novelty) |
| Controlled PKB observations | Hand-built, this project | `data/dec003_controlled_observations.jsonl` | 27 rows | DEC-003 mathematical validation | iteration, subject, predicate, object, confidence, source_id, source_type, provenance, gold_label |
| TACRED | **Not used.** Paid LDC licence; declined by user decision (DEC-021) | none | n/a | n/a | n/a |

Per-split document counts verified by parsing: BioRED Train 400, Dev 100, Test 100; DocRED dev 998, train_annotated 3,053.

### 3.2 Product schema

13 allowed predicates (`src/datasets/product_generator.py:15`): `manufactured_by, belongs_to_category, has_price_usd, has_screen_size_inch, has_ram_gb, has_storage_gb, has_battery_life_hours, has_weight_kg, has_color, made_of_material, target_market_region, supports_fast_charging, has_noise_cancellation`.

Value pools: 6 brands, 5 categories, 5 colours, 3 materials, 4 regions; prices, screens, RAM, storage, battery and weight from fixed lists (`product_generator.py:23–46`). Values are drawn independently, so combinations can be implausible (product 1 is a 14.0-inch, 1.2 kg "smartphone").

Functional (single-valued) predicates: 12 of 13; `has_color` is the only non-functional one (`configs/functional_predicates_product_domain.json`). DocRED uses an empty functional list, so no conflict penalty applies there (`configs/docred_functional_predicates.json`).

### 3.3 Preprocessing

- **Products:** `random.seed(42)` before generation, so product *i* is identical for any N (`leakage_split.py` docstring). Unstructured text = 7 randomly chosen fact sentences joined by spaces (`product_generator.py:72–76`).
- **Split:** shuffle indices with `random.Random(7)`, then cut at 70/10/20 (`leakage_split.py:34–61`). The 200-product split is independent of the 50-product one (`product_split_200_manifest.json` note).
- **CaRB:** gold TSV grouped by sentence (`src/datasets/carb_adapter.py:18`). 93 of 641 sentences are lost to a whitespace/quoting mismatch between CaRB's sentence file and gold file (Results Summary, "Caveat (updated)").
- **DocRED:** tokens joined with spaces into sentences; relation P-ids mapped to names via `rel_info.json`; docs kept only if some fact has 2+ evidence sentences (845 of 998, `src/dec031_docred.py:79`). Sentence-level runs send every sentence. The DEC-020 pilot sent only gold evidence sentences (an oracle setting, later superseded).
- **BioRED:** title = sentence 0; abstract split with a regex that skips "e.g.", "i.e.", "et al", "vs", "Fig", "approx", "ca" (`src/dec032_biored.py:38–40`). Multi-ID mentions are split on `,;|`. Relations are stored as unordered concept pairs.
- **Normalisation for matching:** `normalize_text` (lowercase, collapse whitespace, `src/evaluator.py:13`); `normalize_b` (NFKC, casefold, drop possessive *'s*, delete periods/apostrophes, other punctuation → space, drop one leading article; `src/dec031_docred.py:61`).

### 3.4 Ground-truth format and example records

**Product (generated, seed 42, product 1):**

```json
{"product_name": "Auralex Smartphone Max 1", "brand": "Auralex", "category": "smartphone",
 "price_usd": 249, "screen_size_inch": 14.0, "ram_gb": 32, "storage_gb": 1024,
 "battery_life_hours": 8, "weight_kg": 1.2, "color": "blue", "material": "aluminum",
 "market_region": "US", "fast_charging": "no", "noise_cancellation": "no"}
```
Text: *"Auralex Smartphone Max 1 is manufactured by Auralex. It is a smartphone device. The display measures 14.0 inches. Comes with 32GB of RAM. Built with aluminum construction. Fast charging is no. Noise cancellation: no."*
`gold_unstructured` (7 tuples): `(Auralex Smartphone Max 1, manufactured_by, Auralex)`, `(…, belongs_to_category, smartphone)`, `(…, has_screen_size_inch, 14.0)`, `(…, has_ram_gb, 32)`, `(…, made_of_material, aluminum)`, `(…, supports_fast_charging, no)`, `(…, has_noise_cancellation, no)`.

**CaRB (`data/carb_full_sample.jsonl`, first line):**
```json
{"sentence_id": "carb_test_0001",
 "sentence": "32.7 % of all households were made up of individuals and 15.7 % had someone living alone who was 65 years of age or older .",
 "gold_triples": [{"subject": "32.7 % of all households", "predicate": "were made up of", "object": "individuals"},
                  {"subject": "15.7 % of all households", "predicate": "had", "object": "someone living alone who was 65 years of age or older"}]}
```

**DocRED (`dev.json`, doc 0 "Skai TV", 7 sentences, 11 entities):** label `{"r": "P17", "h": 2, "t": 9, "evidence": [0, 4]}`, i.e. (Piraeus, *country*, …) supported by sentences 0 and 4.

**BioRED (`Dev.PubTator`, PMID 14510914):**
```
14510914|t|Congenital hypothyroidism due to a new deletion in the sodium/iodide symporter protein.
14510914	0	25	Congenital hypothyroidism	DiseaseOrPhenotypicFeature	D003409
14510914	55	78	sodium/iodide symporter	GeneOrGeneProduct	6528
14510914	Association	D050033	D007454	No
```

**PKB snapshot row** (columns written by `build_snapshot_dataframe`, `src/pkb_instrumentation.py:177`): `experiment_id, run_id, prob_kb_version, iteration, subject, predicate, object, triple_key, observation_count, observation_confidences, functional_predicate, competitor_count, conservative_noisy_or_support, conflict_adjusted_final_confidence, threshold, above_threshold, previous_final_confidence, crossed_threshold_up, crossed_threshold_down, source_ids, source_types, provenance, gold_label, kb_size, status`.

---

## 4. Models and prompts

### 4.1 Models used

| Role | Model ID | Provider | Key parameters | Where |
|---|---|---|---|---|
| Core extractor (products, DocRED, BioRED, CaRB) | `meta-llama/llama-3.1-8b-instruct` | OpenRouter | temperature 0.0; max_tokens 512 (1024 for DocRED/BioRED pilots and DEC-038; 2048 also appears in DEC-038); timeout 90 s | `ExperimentConfig.model` (`experiment_runner.py:51`); extractors' defaults (`openrouter_llm.py:64–66`, `openrouter_openie.py:30–32`) |
| External baseline (CaRB full scale, BioRED, DocRED, product rerun) | `deepseek/deepseek-v3.2` | OpenRouter; DigitalOcean pinned for logprob runs | temperature 0.0, max_tokens 512 | `scripts/dec001_part6_carb_full_scale.py`, `dec032_*`, `dec033_*`, `dec036_*`, `dec038_*`; `LOGPROB_PROVIDERS` (`openrouter_llm.py:23`) |
| CaRB baseline (30-sentence pilot only) | `openai/gpt-4o` | OpenRouter | temperature 0.0, max_tokens 512 | `scripts/dec002_sota_baselines_gpt_claude_gemini.py` |
| CaRB baseline (pilot only) | `anthropic/claude-sonnet-5` | OpenRouter | same | same |
| CaRB baseline (pilot only) | `google/gemini-2.5-pro` | OpenRouter | max_tokens **3072** (5/30 calls still failed) | same; `docs/reproduction.md` |
| Closed-schema baseline (attempted) | `Babelscape/rebel-large` | Hugging Face | n/a | `scripts/dec002_rebel_baseline.py` (found incompatible with CaRB scoring) |
| Fine-tuning base | `mistralai/Mistral-7B-Instruct-v0.3` | Hugging Face, local GPU | see §4.4 | `scripts/dec006_lora_finetune.py:53` |
| DySECT re-run check (internal, not in paper) | `meta-llama/llama-3.3-70b-instruct` (extractor), `openai/gpt-4.1-mini` (judge) | OpenRouter | n/a | `scripts/dec035b_dysect_stepA.py`; `outputs/dec035b_stepA/summary.json` |
| Prototype notebooks (historical) | `openrouter/auto` (unpinned routing); `TinyLlama/TinyLlama-1.1B-Chat-v1.0` for fine-tuning | OpenRouter / HF | notebook: temperature 0, LoRA r=16 α=32, lr 2e-4, 1 epoch | `SLDE_AFT_DualSource_Final_(50).ipynb` |

`docs/reproduction.md` explains why Mistral was chosen over Llama-3.1-8B: it avoided a gated-repository approval wait that would have cost paid GPU time (EVID-026). A result of this choice: the closed-loop treatment (Mistral) and control (Llama) differ in **model family**, which confounds the comparison (Results Summary, Claim 1 caveats).

**Confidence source.** Per-observation confidence is **self-reported by the model** (prompt asks for [0.80, 0.96]). It is not derived from token probabilities. DEC-036 added token-logprob confidence as an alternative (`item_logprob_confidences`, `openrouter_llm.py:185`).

### 4.2 Prompt templates (verbatim)

**(a) Product-domain extraction, pipeline loop** — `src/extractors/openrouter_llm.py:26–55` (`build_prompt`):

```text
You extract factual product knowledge triples.

Return ONLY a valid JSON array.
Each object must contain: subject, predicate, object, confidence

Allowed predicates:
{", ".join(ALLOWED_PREDICATES)}

Rules:
- Extract only facts explicitly stated in the input text.
- Do not hallucinate.
- Output confidence between 0.80 and 0.96.

Locked knowledge (guidance only, do not repeat blindly):
{locked_block}

Feedback hint (guidance only):
{feedback_block}

Input text:
{text}

Example output:
[
  {"subject":"TechNova Smartphone Pro 1","predicate":"has_ram_gb","object":"8","confidence":0.91}
]
```

`{locked_block}` = up to 12 lines `subject | predicate | object | conf=x.xxx`, or `None`. `{feedback_block}` is built by `build_feedback_hint` (`src/feedback_builder.py:12`) and has three optional sections:

```text
Missing facts to recover when explicitly supported:
- s | p | o            (up to 8)

Avoid unsupported patterns like:
- s | p | o            (up to 6)

Undercovered predicates — try to extract these:
- p                    (up to 8; predicates with < 2 accepted triples)
```

**(b) Product-domain extraction, fine-tuning train/eval format** — `src/prompts.py:17` (`build_extraction_prompt`). The fine-tuning data uses this exact prompt followed by the target JSON array (a format mismatch here once produced F1 = 0.0000; see §8.3):

```text
You extract factual product knowledge triples.

Return ONLY a valid JSON array.
Each item must contain: subject, predicate, object, confidence

Allowed predicates:
{", ".join(allowed_predicates)}

Rules:
- Extract only facts explicitly supported by text.
- confidence must be between 0.85 and 0.99.
- Do not invent facts.

Text:
{text}

Example output:
[
  {"subject":"TechNova Smartphone Max 1","predicate":"manufactured_by","object":"TechNova","confidence":0.95}
]
```

**(c) CaRB open IE** — `prompts/openie_carb_v1.txt`:

```text
You are an Open Information Extraction system.

Extract factual information explicitly stated in the sentence.

Return every extraction as a subject-predicate-object triple.

Rules:
- Use the exact or near-exact words from the sentence where possible.
- Use natural-language relation phrases for predicates.
- Do not invent facts.
- Do not provide explanations.
- Return only a valid JSON array.
- If no factual triple can be extracted, return [].

Required JSON format:
[
  {
    "subject": "text",
    "predicate": "relation phrase",
    "object": "text"
  }
]

Sentence:
{SENTENCE}
```

**(d) DocRED, sentence level** — `prompts/openie_docred_v1.txt` (the 96 relation names are listed in full in the file; abbreviated here):

```text
You are a document-level relation extraction system.

The text below is one sentence from a Wikipedia article (part of a larger
document). Extract factual relations between named entities explicitly
stated or clearly implied by this sentence.

Return every extraction as a subject-predicate-object triple, where
subject and object are entity mention text taken from the sentence, and
predicate is EXACTLY ONE of the following relation types:

- applies to jurisdiction
- author
- award received
  ... (96 DocRED relation names, alphabetical) ...
- unemployment rate
- work location

Rules:
- Use the exact or near-exact entity mention text from the sentence.
- Only use one of the relation values listed above -- no others.
- Do not invent relations not supported by the sentence.
- A single sentence may support zero, one, or several relations.
- Do not provide explanations.
- Return only a valid JSON array.
- If no factual relation from the list above can be extracted, return [].

Required JSON format:
[
  {
    "subject": "entity mention text",
    "predicate": "one of the relation types above",
    "object": "entity mention text"
  }
]

Sentence:
{SENTENCE}
```

**(e) DocRED, document level** — `prompts/openie_docred_doc_v1.txt`. Same relation list. Differences from (d): the input is "a Wikipedia document, given as numbered sentences ([0], [1], ...)"; it asks for relations "including relations whose two entities appear in different sentences"; it adds the rule *"For every triple, list in "evidence" the numbers of ALL sentences that state or support it (one or more), using the [n] labels above."*; and the JSON gains `"evidence": [0, 3]`. Input header: `Document:\n{SENTENCE}`.

**(f) BioRED, sentence level** — `prompts/openie_biored_sent_v1.txt`:

```text
You are a biomedical relation extraction system.

The text below is one sentence from a PubMed article title or abstract
(part of a larger document). Extract factual relations between
biomedical entities explicitly stated or clearly implied by this
sentence. Biomedical entities include: genes/proteins,
diseases/phenotypes, chemicals/drugs, genetic sequence variants, cell
lines, and organisms/species.

Return every extraction as a subject-predicate-object triple, where
subject and object are entity mention text taken from the sentence, and
predicate is EXACTLY ONE of the following eight relation types:

- Positive_Correlation (one entity increases, promotes, or is
  positively associated with the other, e.g. a mutation causing/
  worsening a disease)
- Negative_Correlation (one entity decreases, suppresses, or is
  negatively associated with the other, e.g. a drug reducing a disease)
- Association (a documented relationship exists but the direction/
  polarity is not positive or negative correlation specifically)
- Bind (physical binding/interaction between two molecular entities)
- Cotreatment (two chemicals/drugs administered together)
- Comparison (two entities are explicitly compared)
- Drug_Interaction (two drugs interact, e.g. one alters the other's
  effect or metabolism)
- Conversion (one chemical is converted into the other)

Rules:
- Use the exact or near-exact entity mention text from the sentence.
- Only use one of the eight predicate values listed above — no others.
- Do not invent relations not supported by the text.
- Do not provide explanations.
- Return only a valid JSON array.
- If no factual relation can be extracted, return [].

Required JSON format:
[
  {
    "subject": "entity mention text",
    "predicate": "one of the eight relation types above",
    "object": "entity mention text"
  }
]

Text:
{SENTENCE}
```

**(g) BioRED, document level** — `prompts/openie_biored_doc_v1.txt`: same eight types; input is "a PubMed article title and abstract, given as numbered sentences ([0] is the title)"; adds the same "evidence" rule and field as (e).

**(h) BioRED pilot (historical)** — `prompts/openie_biored_v1.txt`: whole abstract, only **six** relation types (no Drug_Interaction, no Conversion). The DEC-032 write-up lists this among the reasons the pilot was superseded.

### 4.3 Extraction and schema logic

- **Response parsing** (`openrouter_llm.py:153–163`, `openrouter_openie.py:84–105`): take `choices[0].message.content`; regex the first `[...]` span (`re.DOTALL`); `json.loads`. Errors are recorded as `"no JSON array found in model output"`, `"JSON parse error: …"`, `"model returned null content"` (Gemini) or a network error. The run continues.
- **Schema filter, product domain** (`openrouter_llm.py:267–280`): keep items having all of subject/predicate/object/confidence **and** a predicate in `ALLOWED_PREDICATES`. Each becomes a common-schema dict: `subject, predicate, object, confidence, source_id, provenance (text[:1000]), source_type="unstructured", extractor_version`.
- **Schema filter, open IE** (`openrouter_openie.py:107–125`): keep items with subject/predicate/object. There is no predicate filter at extraction time; off-schema output is measured at evaluation instead (DocRED: only 49.2% of triples used a valid relation name, EVID-046).
- **Evidence citations** (`keep_evidence=True`): normalised to a sorted list of distinct integer sentence indices. In `dec033_protocol.observations()` (`src/dec033_protocol.py:72`) each cited sentence becomes one source; a triple that cites nothing gets source `-1`, so it can never be corroborated.
- **Structured extractor** (`structured.py:25`): fixed column→predicate map, confidence 0.98, `extractor_version="schema-v1"`.
- **Logprob confidence** (DEC-036, `openrouter_llm.py:185`): token lists are aligned to the content with `difflib.SequenceMatcher`, because providers' token streams do not always reconstruct the text. Primary confidence = exp(mean logprob) over subject+predicate+object value tokens. Secondary = exp(sum logprob) over the object tokens only.

### 4.4 Fine-tuning configuration

From `scripts/dec006_lora_finetune.py:53–150`:

| Setting | Value |
|---|---|
| Base model | `mistralai/Mistral-7B-Instruct-v0.3` |
| Quantisation | 4-bit NF4, double quantisation, compute dtype bfloat16 (QLoRA) |
| LoRA | r = 16, α = 32, dropout = 0.05, bias "none", task CAUSAL_LM (target modules: PEFT default; not set explicitly) |
| Optimiser settings | lr 2e-4; batch size 2; gradient accumulation 4 (effective 8); bf16 = True, fp16 = False; save_strategy "no" |
| Epochs | default 3; grids over {2, 3, 5, 8}; DEC-027 winner = 8 |
| Trainer | TRL `SFTTrainer` + `SFTConfig`, `dataset_text_field="text"` |
| Seeding | `transformers.set_seed(seed)` called before model/LoRA construction (fixes an earlier bug where every run was silently seed 42) |
| Training data | `outputs/dec006_synthetic_data/product_domain_synth_train_90unfiltered.jsonl` (90 examples; used by DEC-022/027) or `product_domain_synth_train.jsonl` (73 examples, provenance-filtered default) |

Evaluation (`scripts/dec006_evaluate_adapter.py:120–200`): base loaded in float16 (not 4-bit) with the PEFT adapter attached; input text truncated to 700 characters, max_length 768; greedy decoding (`do_sample=False`), `max_new_tokens=400`, `min_new_tokens=100`, `repetition_penalty=1.1`. A leakage guard excludes any test product whose name appears as a training subject. DEC-027 adds `--strict-leakage-guard`, which raises instead (`src/dec027_leakage_guard.py:49`).

---

## 5. Evaluation

### 5.1 Metrics implemented

| Metric | Location | Computation |
|---|---|---|
| Exact-match P/R/F1 on triples | `src/evaluator.py:28` `compute_precision_recall_f1` | normalise (lowercase, whitespace), build gold and predicted **sets**, TP = \|G∩P\|, FP = \|P−G\|, FN = \|G−P\|. Pooled across products, so a repeated wrong triple counts once (the "micro, global" convention in EVID-044) |
| P/R/F1 on normalised keys | `src/experiment_runner.py:98` `prf` | same arithmetic on `(subject.lower(), predicate.lower(), object.lower())` keys |
| DocRED alias-aware P/R/F1 (primary) | `src/dec031_docred.py:181,198` | predicted item matches gold (h, r, t) if predicate = r's name and `normalize_b(subject)` / `normalize_b(object)` equal the `normalize_b` form of **any** mention of h / t. Items are mapped to a gold-fact key (else their own normalised triple) and deduplicated per document |
| DocRED first-mention exact (secondary) | `dec031_docred.py:210` | exact match against gold written with each entity's first mention |
| BioRED alias / strict / relaxed | `src/dec032_biored.py:106–136` | alias: any annotated mention of either concept, **either argument order**; strict: exact first mention; relaxed: substring containment either way |
| Official-style DocRED F1, Ign F1, evidence F1 | `src/docred_official.py:78` | re-implements the arithmetic of thunlp/DocRED `evaluation.py`; open triples are converted to (h, t, P-id) via the alias index; "strict" drops unscorable predictions, "penalised" counts them as FPs; Ign F1 removes correct facts whose mention-name triple appears in `train_annotated.json` |
| CaRB official (AUC, optimal P/R/F1) | `data/CaRB/carb.py`, run by `scripts/dec001_run_official_carb_scorer.py`, `dec001_part6_run_official_scorer.py` | official span-matching scorer on tabbed output; results in `official_carb_scorer_raw_output.txt` |
| ECE (10 bins) and Brier | `scripts/dec003_real_calibration.py`; `compute_ece_brier` in `scripts/dec026_aggregation_rules_replay.py:199` | reliability bins over final confidence vs gold label |
| Corroboration measures | `src/dec033_protocol.py:109,122` | `recovered` = gold facts matched at all; `g2_raw` = matched from ≥ 2 distinct sources; `g2_verified` = ≥ 2 sources in which both gold entities appear; ρ = realised / annotated corroboration |
| Contested-slot admissions | `dec026_aggregation_rules_replay.py:224`; `dec031_docred.contested_slots` | number of (subject, predicate) slots with ≥ 2 objects where something was admitted |
| Threshold selection | `dec026_aggregation_rules_replay.py:187` | grid search of τ on the validation split by F1; evaluated once on test |
| Statistics | `scripts/dec005_multiseed_run.py`, `dec023_ablation_n50.py`, `dec029_analyze.py`, `dec027_analyze.py`, `dec006_5seed_stats.py` | paired t-test, Wilcoxon signed-rank, paired bootstrap (10,000 resamples) over seeds / test products / subjects / fact keys; minimum detectable effect at 80% power (required Cohen's d 0.529 at n = 30, 1.682 at n = 5, `dec029_ablation_extended/analysis_result.json`); Wilson CIs (DEC-038); product-clustered bootstrap (DEC-028) |

### 5.2 Evaluation scripts

| Script | Evaluates |
|---|---|
| `scripts/dec001_run_official_carb_scorer.py`, `dec001_part6_run_official_scorer.py` | CaRB, official scorer (30 and 548 sentences) |
| `scripts/dec006_evaluate_adapter.py`, `dec027_analyze.py`, `dec006_5seed_stats.py` | Fine-tuned vs base Mistral on val/test products |
| `scripts/dec018_provenance_filter_validation.py`, `dec028_provenance_corruption.py` | Provenance filter precision; under 0/5/10/20% corruption |
| `scripts/dec019_closedloop_compare.py`, `dec025_closedloop_compare.py` | Closed-loop control vs treatment |
| `scripts/dec026_aggregation_rules_replay.py`, `dec036_replay.py` | Six aggregation rules on stored snapshots |
| `scripts/dec029_analyze.py`, `dec029_first_pass.py` | 30-seed ablation (retry-inclusive and no-retry) |
| `scripts/dec031_docred_analyze.py`, `dec031_precision_ci.py`, `docred_official_score.py` | DocRED arms; official-style metrics |
| `scripts/dec032_biored_analyze.py`, `dec032_wrong_relation.py` | BioRED arms |
| `scripts/dec033_analyze.py`, `dec033_parsed_only.py` | Sentence vs document protocol, 2×2 per corpus |
| `scripts/dec038_analyze.py` | Cross-document corroboration (GEO vs OTHER) |
| `scripts/dec003_real_calibration.py`, `dec003_complexity_benchmark.py`, `dec008_scalability_sweep.py` | Calibration; complexity; scalability |
| `scripts/reproduce_all.py` | Re-derives and cross-checks table values from committed outputs; labels each check PASS / MISMATCH / READ / GAP; never edits files |

---

## 6. Results

All values below were read directly from the named files during this exploration, except where marked "Evidence log only". Rounding is to the precision the file supports.

### 6.1 CaRB (open IE, official scorer)

**Full scale, 548 sentences** — `outputs/dec001_part6_official_carb/official_carb_scorer_raw_output.txt`:

| System | AUC | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| DeepSeek-V3.2 | 0.408 | 0.713 | 0.477 | **0.571** |
| Llama-3.1-8B-instruct (pipeline extractor) | 0.307 | 0.589 | 0.387 | 0.467 |

Cost: DeepSeek $0.04714, Llama $0.00486; Llama had 7 call errors (`outputs/dec001_part6_carb_full/*/metrics.json`).

**30-sentence pilot** — `outputs/dec001_official_carb/official_carb_scorer_raw_output.txt`:

| System | AUC | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| DeepSeek-V3.2 | 0.392 | 0.713 | 0.458 | 0.558 |
| Gemini 2.5 Pro | 0.356 | 0.773 | 0.401 | 0.528 |
| Claude Sonnet 5 | 0.366 | 0.642 | 0.446 | 0.527 |
| GPT-4o | 0.333 | 0.736 | 0.384 | 0.504 |
| Llama-3.1-8B-instruct | 0.331 | 0.652 | 0.401 | 0.496 |

The project's internal exact-match evaluator gives much lower numbers for the same outputs: full scale Llama F1 0.0762, DeepSeek 0.1429 (`outputs/dec001_part6_carb_full/*/metrics.json`). The project treats these as superseded scoring artefacts (subject-boundary mismatches). REBEL scored F1 = 0 because of format incompatibility (closed Wikidata schema vs open spans), and the project says not to cite that number (EVID-033; `outputs/dec002_rebel_baseline/metrics.json`).

### 6.2 Product domain — instrumented PKB run (DEC-003, N = 50: 35 train × 4 iterations + 15 held out)

`outputs/dec003_product_probkb_v2/train_kb/iteration_metrics.csv` and `held_out_eval/held_out_metrics.csv`:

| Iteration | P | R | F1 | KB size |
|---:|---:|---:|---:|---:|
| 1 | 0.4771 | 0.2980 | 0.3668 | 534 |
| 2 | 0.4713 | 0.3020 | 0.3682 | 576 |
| 3 | 0.3944 | 0.2286 | 0.2894 | 613 |
| 4 | 0.5088 | 0.3551 | 0.4183 | 657 |
| Held-out val (n = 5) | 0.6250 | 0.5714 | 0.5970 | — |
| Held-out test (n = 10) | 0.2097 | 0.1857 | 0.1970 | — |

Calibration of the 657-triple iteration-4 snapshot — `outputs/dec003_real_calibration/ece_real.json`: **ECE = 0.3332, Brier = 0.2969** (245 positive, 412 negative).
Conflict adjustment vs raw Noisy-OR support: +0.043 F1 (EVID-014; Evidence log only).

### 6.3 Aggregation-rule replay (DEC-026) — the project's main positive methodological result

Six rules replayed on two stored gold-labelled snapshots. Dataset A = 657 triples / 35 products; dataset B = 2,241 triples / 140 products. Test-split results.

**Fixed operating threshold τ = 0.88** — `outputs/dec026_aggregation_rules/product657_metrics_summary.json` (A) and `product200_metrics_summary.json` (B):

| Rule | A: P | A: R | A: F1 | A: contested admitted | B: P | B: R | B: F1 | B: contested admitted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 max-merge | 0.4389 | 1.0000 | 0.6100 | 20 | 0.4481 | 1.0000 | 0.6188 | 69 |
| R2 published (conservative Noisy-OR + conflict) | 0.8333 | 0.3929 | 0.5340 | 0 | 0.9012 | 0.4534 | 0.6033 | 0 |
| **R3 source-count** | **0.9322** | 0.3929 | **0.5528** | 0 | **0.9280** | 0.4534 | **0.6092** | 0 |
| R4 evidence-share | 0.8333 | 0.3929 | 0.5340 | 0 | 0.9012 | 0.4534 | 0.6033 | 0 |
| R5 = R3 + R4 | 0.9322 | 0.3929 | 0.5528 | 0 | 0.9280 | 0.4534 | 0.6092 | 0 |

**Validation-selected threshold** (same files, `f1_selected`):

| Rule | A: τ | A: P / R / F1 | B: τ | B: P / R / F1 |
|---|---:|---|---:|---|
| R1 | 0.98 | 0.5385 / 1.0000 / 0.7000 | 0.98 | 0.5308 / 1.0000 / 0.6935 |
| R2 | 0.73 | 0.5095 / 0.9571 / 0.6650 | 0.73 | 0.5102 / 0.9317 / 0.6593 |
| R3 | 0.73 | 0.5214 / 0.9571 / 0.6751 | 0.73 | 0.5149 / 0.9317 / 0.6632 |
| R6 (post-hoc) | 0.73 | 0.4621 / 0.9571 / 0.6233 | 0.58 | 0.4894 / 0.9524 / 0.6465 |

ECE / Brier (same files): R2 0.3124 / 0.2914 (A), 0.2807 / 0.2693 (B); R3 0.3118 / 0.2825 (A), 0.2691 / 0.2636 (B).

Bootstrap CIs (`product657_bootstrap_ci*.json`, `product200_bootstrap_ci*.json`; values as written in Results Summary.md and checked by `paper/VERIFICATION_2026-10-27.md`): R3 − R2 F1 at the selected τ = +0.0106 [0.0028, 0.0222] (A), +0.0039 [0.0013, 0.0075] (B). R3 − R2 precision at τ = 0.88 = +0.1060 [0.0321, 0.2267] (A), +0.0270 [0.0076, 0.0519] (B). R4 − R2 = exactly [0, 0] (byte-identical admitted sets).

**DEC-036 robustness (stronger extractor, logprob confidence)** — `outputs/dec036/replay/*_bootstrap_ci_fixed_tau.json`, R3 − R2 precision at τ = 0.88:

| Cell | Verbalized | Logprob (primary) | Logprob (object only) |
|---|---|---|---|
| A, Llama rerun | +0.098 [0.020, 0.215] | +0.138 [0.030, 0.284] | +0.155 [0.030, 0.322] |
| A, DeepSeek | **+0.227 [0.038, 0.417]** | +0.237 [0.049, 0.429] | +0.237 [0.049, 0.429] |
| B, Llama rerun | +0.012 [0.000, 0.033] (CI touches 0) | +0.020 [0.004, 0.044] | +0.020 [0.004, 0.044] |
| B, DeepSeek | +0.008 [0.000, 0.027] (null) | +0.008 [0.000, 0.027] | +0.008 [0.000, 0.027] |

Spearman ρ between Noisy-OR support and observation count (`outputs/dec036/dec036_summary.json`): 0.894–0.949 for verbalized and primary logprob confidence (0.878 only for the secondary object-only variant). Logprob medians are 0.995–0.99998, against verbalized medians of 0.91–0.92. In other words, the score is count-driven whatever the confidence source.

### 6.4 Module ablation (DEC-004 → DEC-005 → DEC-023 → DEC-029)

**Final, 30 seeds (42–71), N = 50 products, held-out test F1.**
No-retry primary: `outputs/dec029_ablation_extended/first_pass_analysis.json`. Retry-inclusive: `analysis_result.json`.

| Config | Mean F1 (sample SD) | Δ vs full [95% bootstrap CI] | Paired t(29), p | Wilcoxon p | Seeds above full | MDE (condition SD / paired SD) |
|---|---:|---|---:|---:|---:|---|
| full | 0.3633 (0.1629) | — | — | — | — | — |
| without_feedback | 0.3311 (0.1534) | −0.032 [−0.090, +0.023] | −1.09, 0.283 | 0.382 | 13/30 | 0.081 / 0.085 |
| without_prob_kb (no-retry, primary) | 0.3977 (0.1626) | +0.034 [−0.010, +0.082] | 1.43, 0.163 | 0.205 | 18/30 | 0.086 / 0.070 |
| without_prob_kb (retry-inclusive) | 0.4108 (0.1609) | +0.047 [−0.003, +0.101] | 1.77, 0.087 | 0.146 | 18/30 | 0.085 / 0.078 |

Neither module has a significant effect. Effects of about 0.08 F1 or larger are ruled out at 80% power.

**Earlier stages (historical)**, held-out test F1, computed from the per-seed CSVs:

| Stage | File | full | without_feedback | without_prob_kb |
|---|---|---:|---:|---:|
| DEC-004 pilot, 1 seed, N = 20 | `outputs/dec004_ablation_pilot/ablation_summary.csv` | 0.0000 | 0.2979 | 0.2553 |
| DEC-005, 5 seeds, N = 20 (mean, sample SD) | `outputs/dec005_multiseed/all_runs_summary.csv` | 0.2914 (0.3349) | 0.4335 (0.1833) | 0.4388 (0.2866) |
| DEC-023, 5 seeds, N = 50 (mean, sample SD) | `outputs/dec023_ablation_n50/all_runs_summary.csv` | 0.3451 (0.1044) | 0.3005 (0.1932) | 0.3783 (0.1950) |

Note: Results Summary.md prints DEC-023 SDs as 0.0934 / 0.1728 / 0.1744. Those equal the sample SDs above × √(4/5), i.e. population SDs (ddof = 0). The table above uses sample SDs (ddof = 1).

### 6.5 Fine-tuning (synthetic supervision)

**Final, leakage-free, pre-registered (DEC-027 / EVID-044)** — `outputs/dec027_leakage_free_finetuning/run_summary.json` and `analysis_result.json`. 200-product split: selection on 20 val products, confirmation on 40 test products (280 gold triples).

Validation grid at seed 42 (val F1):

| Epochs (r16/α32/lr2e-4) | P | R | F1 |
|---:|---:|---:|---:|
| 2 | 0.7524 | 0.5643 | 0.6449 |
| 3 | 0.7094 | 0.5929 | 0.6459 |
| 5 | 0.9222 | 0.5929 | 0.7217 |
| **8** | **1.0000** | 0.5929 | **0.7444** |

| LoRA variant (at 8 epochs) | P | R | F1 |
|---|---:|---:|---:|
| **default r16 / α32 / lr 2e-4** | 1.0000 | 0.5929 | **0.7444** |
| rank 8 | 0.9231 | 0.6000 | 0.7273 |
| rank 32 | 0.9438 | 0.6000 | 0.7336 |
| lr 1e-4 | 0.7810 | 0.5857 | 0.6694 |
| lr 3e-4 | 0.9438 | 0.6000 | 0.7336 |

Winner: `winning_epochs = 8`, `winning_lora_config = "default_rank16_alpha32_lr2e-4"`.

Test split (40 products), whole-set micro:

| Model | P | R | F1 |
|---|---:|---:|---:|
| Base Mistral-7B | 0.5677 | 0.4643 | 0.5108 |
| Seed 42 | 0.8722 | 0.4143 | 0.5617 |
| Seed 43 | 0.8939 | 0.4214 | 0.5728 |
| Seed 44 | 0.8207 | 0.4250 | 0.5600 |
| Seed 45 | 0.7733 | 0.4143 | 0.5395 |
| Seed 46 | 0.7041 | 0.4250 | 0.5301 |

Statistics (`analysis_result.json`): **primary** paired bootstrap over test products (macro, per-product F1 difference) = **−0.0214, 95% CI [−0.0417, −0.0034]**, which excludes zero on the negative side. Secondary micro: one-sample t = 5.37, p = 0.0058; Wilcoxon p = 0.0625 (the n = 5 floor). Training-seed SD = 0.0175. Fine-tuning raises precision and lowers recall in every seed.

**Historical (superseded, tuned on its own 8-product test set):** EVID-034 epochs = 3, 5 seeds: base F1 0.1373 vs mean 0.1814, p = 0.066. EVID-040 epochs = 5: p = 0.0028. Per-run metrics are in `outputs/dec006_eval/*/metrics.json`. The p-values are Evidence log only.

### 6.6 Provenance filter (DEC-018, DEC-028)

`outputs/dec018_provenance_filter/summary.json` (200-product run, 475 triples above threshold; scored against `gold_structured`):

| Subset | n | Precision |
|---|---:|---:|
| Unfiltered | 475 | 0.9347 |
| Has structured corroboration (kept) | 444 | **1.0000** |
| Unstructured-only (dropped) | 31 (6.5%) | 0.0000 |

Against `gold_unstructured` the same split gives 92.6% → 99.1% (found by `scripts/reproduce_all.py`; Results Summary.md).

**Under a corrupted structured source** — `outputs/dec028_provenance_corruption/dec028_results.json` (conflict-adjusted arm, 5 corruption seeds per non-zero rate):

| Corruption rate | Admitted (mean) | Passing precision | Removed precision | Pass − removed [product-clustered 95% CI] |
|---|---:|---:|---:|---|
| 0% | 475 | 0.991 | 0.000 | +0.991 [0.979, 1.000] |
| 5% | 453.0 | 0.991 | 0.031 | +0.957 [0.909, 0.986] |
| 10% | 430.4 | 0.990 | 0.102 | +0.878 [0.769, 0.947] |
| 20% | 390.6 | 0.986 | 0.150 | +0.823 [0.688, 0.911] (Results Summary.md) |

Contested slots created by corruption that were admitted: 0 at every rate (the rival ceiling, §8.1).

### 6.7 Closed loop (DEC-019, DEC-025)

`outputs/dec025_closedloop/final_comparison.json` (accumulated KB after one extra iteration on the 200-product run; recall against `gold_structured`):

| Arm | KB size | P | R | F1 |
|---|---:|---:|---:|---:|
| Iteration 4 (pre-closure) | 475 | 0.9347 | 0.2440 | 0.3869 |
| Iteration 5, control (Llama continues) | 480 | 0.9083 | 0.2396 | 0.3791 |
| Iteration 5, treatment, epochs 3 seed 43 (DEC-019) | 499 | 0.8978 | 0.2462 | 0.3864 |
| Iteration 5, treatment, epochs 5 seed 43 (DEC-025) | 492 | 0.9106 | 0.2462 | 0.3875 |

Single seed; model-family confound (Mistral treatment vs Llama control).

### 6.8 DocRED at scale (DEC-031, 845 documents, sentence-level Llama)

`outputs/dec031_docred/analysis_result.json` (6,861 calls, 283 content errors, $0.2111):

| Arm | P | R | F1 | Admitted |
|---|---:|---:|---:|---:|
| No aggregation | 0.0361 | 0.0569 | **0.0441** | 17,914 |
| Exact key, R2 | 0.0598 | 0.0010 | 0.0019 | 184 |
| Normalised key, R2 | 0.0576 | 0.0010 | 0.0019 | 191 |
| Gold-alias key, R2 (oracle) | 0.1169 | 0.0026 | 0.0050 | 248 |
| Exact / normalised key, R3 | 0.2500 | 0.0008 | 0.0016 | 36 |

Gold facts recovered from ≥ 2 sentences: 29 of 11,344 (`g2_facts`). Annotated: 50.2% of facts have ≥ 2 evidence sentences; only 3.4% name both entities in ≥ 2 sentences (`outputs/dec033_protocol/analysis_result.json`, `annotation_rates`).

Official-style scores (`outputs/docred_official/official_scores.json`), e.g. Llama sentence, no aggregation: strict F1 0.0841 (Ign F1 0.0837), penalised F1 0.0424. DeepSeek sentence (400 docs): strict F1 0.1717, penalised 0.1327.

### 6.9 BioRED at scale (DEC-032, 500 abstracts, sentence level)

`outputs/dec032_biored/analysis_result.json`, primary alias evaluator:

| Extractor / arm | P | R | F1 | Admitted |
|---|---:|---:|---:|---:|
| Llama, no aggregation | 0.0364 | 0.0964 | **0.0529** | 13,034 |
| Llama, R2 | 0.1265 | 0.0065 | 0.0124 | 256 |
| Llama, R3 | 0.1806 | 0.0053 | 0.0103 | 146 |

Strict and relaxed for Llama no-aggregation: F1 0.0296 and 0.1069. R2 − none F1 = −0.0405 [−0.0489, −0.0326]; R3 − R2 precision = +0.054 [+0.015, +0.094]; R3 − R2 F1 = −0.0021 [−0.0048, −0.0001]. DeepSeek rows (P/R/F1 0.069/0.097/0.081 none; 0.296/0.009/0.017 R2; 0.299/0.008/0.016 R3) are from Results Summary.md and stored in the same JSON under `models.deepseek`.

### 6.10 Extraction protocol 2×2 (DEC-033) — headline table of the manuscript

`outputs/dec033_protocol/analysis_result.json` (`arms`). Gap = F1(R3) − F1(no aggregation), with 95% CI:

| Corpus / extractor / unit | Docs | Recall | F1 none | F1 R3 | Verified corroboration | ρ | Gap [95% CI] |
|---|---:|---:|---:|---:|---:|---:|---|
| DocRED / Llama / sentence | 845 | 0.057 | 0.044 | 0.0016 | 0.17% | 0.003 | −0.043 [−0.048, −0.038] |
| DocRED / DeepSeek / sentence | 400 | 0.115 | 0.138 | 0.0011 | 0.23% | 0.004 | −0.137 [−0.151, −0.123] |
| DocRED / Llama / document | 845 | 0.052 | 0.059 | 0.0136 | 0.42% | 0.008 | −0.046 [−0.052, −0.039] |
| DocRED / DeepSeek / document | 845 | 0.182 | 0.184 | 0.0236 | 0.98% | 0.020 | −0.160 [−0.171, −0.150] |
| BioRED / Llama / sentence | 500 | 0.096 | 0.053 | 0.0103 | 0.73% | 0.021 | −0.043 [−0.051, −0.035] |
| BioRED / DeepSeek / sentence | 500 | 0.097 | 0.081 | 0.0163 | 1.35% | 0.038 | −0.064 [−0.078, −0.052] |
| BioRED / Llama / document | 500 | 0.043 | 0.046 | 0.0184 | 0.75% | 0.022 | −0.028 [−0.037, −0.020] |
| BioRED / DeepSeek / document | 500 | 0.089 | 0.089 | 0.0631 | **3.10%** | 0.088 | −0.026 [−0.038, −0.015] |

Aggregation lowers F1 in all eight arms. The best realised corroboration (3.1%) is far below what the text offers (50.2% DocRED evidence, 35.1% BioRED co-mention).

### 6.11 Cross-document corroboration (DEC-037, DEC-038)

`outputs/dec037_docred_redundancy_check/summary.json` (dev): 317 of 11,678 distinct facts (2.7%) recur in ≥ 2 documents. Pooled dev + train: 2,179 of 45,212 (4.8%), 65% geographic (EVID-053).

`outputs/dec038_crossdoc/analysis_result.json` (2,010 docs, 24,591 facts, 2,130 facts in ≥ 2 docs; total cost $1.26):

| Extractor | Stratum | Recovered from ≥ 2 docs (Wilson 95%) | Naive P / R / F1 | R3-doc P / R / F1 (admitted) |
|---|---|---|---|---|
| DeepSeek, document | GEO | 12/1,372 = 0.87% [0.50, 1.52] | 0.274 / 0.061 / 0.100 | 0.769 / 0.0008 / 0.002 (13) |
| DeepSeek, document | OTHER | 31/758 = 4.09% [2.90, 5.75] | 0.166 / 0.266 / 0.204 | 0.481 / 0.0020 / 0.004 (54) |
| Llama, sentence | GEO | 2.11% | 0.091 / 0.044 / 0.060 | 0.352 / 0.0021 / 0.004 (71) (EVID-054) |
| Llama, sentence | OTHER | 0.79% | 0.038 / 0.105 / 0.056 | 0.032 / 0.0004 / 0.001 (154) (EVID-054) |

### 6.12 Scalability and complexity (DEC-008, DEC-003)

`outputs/dec008_scalability/scalability_summary.csv`:

| N products | Runtime (s) | LLM calls | Mean latency / doc (s) | KB size | Conflicts | Above threshold | Errors | Cost (USD) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 92.1 | 20 | 4.598 | 284 | 8 | 37 | 9 | 0.000229 |
| 50 | 199.0 | 50 | 3.976 | 737 | 59 | 106 | 17 | 0.000582 |
| 100 | 405.8 | 100 | 4.053 | 1,455 | 117 | 263 | 24 | 0.001249 |
| 200 | 799.1 | 200 | 3.988 | 2,814 | 187 | 547 | 53 | 0.002555 |

Memory columns are unusable (sequential runs in one process; the project says not to cite them, EVID-023).
Per-call acceptance latency (`outputs/dec003_complexity_benchmark/prototype_timings.json` vs `indexed_alternative_timings.json`): prototype 25.5 µs at KB 100 → 1,854.8 µs at KB 8,000 (O(N) per call). Indexed alternative 2.7 µs → 7.9 µs (≈ O(1)).

### 6.13 Pilots (historical, superseded)

| Experiment | File | Result |
|---|---|---|
| DocRED 15-doc pilot (DEC-020) | `outputs/dec020_docred_extract_and_pkb/summary.json` | naive F1 0.0329 vs PKB F1 0.0104 |
| BioRED 15-doc pilot (DEC-009) | `outputs/dec009_biored_pilot/metrics.json` | strict F1 0.0074 |
| CaRB 30-sentence internal evaluator | `outputs/dec001_002_carb30/comparison_summary.csv` | Llama F1 0.0591, DeepSeek 0.1340 |

### 6.14 Best configuration

There is no single "best model" result, because the project's conclusions are mostly nulls and negatives. Per question:

- **Best aggregation rule:** **R3 (source-count conservative Noisy-OR with conflict adjustment, shrinkage 0.75, τ = 0.88)**. It is the only rule that beats the published rule (R2) significantly on both product snapshots, at both the fixed and the selected threshold, through precision (A: 0.9322 vs 0.8333 at τ = 0.88). The gain holds with DeepSeek-V3.2 and with logprob confidence on dataset A; it is null on B (§6.3).
- **Best extractor:** DeepSeek-V3.2 on CaRB (F1 0.571 vs 0.467 for Llama-3.1-8B, §6.1); DeepSeek document-level gives the highest realised corroboration (3.10% on BioRED, §6.10).
- **Best fine-tuning configuration (validation-selected):** 8 epochs, r = 16, α = 32, lr 2e-4, QLoRA NF4 on Mistral-7B (val F1 0.7444). It **does not beat the base model** on the primary held-out test (−0.0214 [−0.0417, −0.0034]).
- **Best pipeline variant in the ablation:** `without_prob_kb` has the highest mean (0.3977 no-retry), but the difference from `full` is not significant (p = 0.16).
- **On real corpora (DocRED, BioRED, cross-document):** **no aggregation** beats every aggregation arm on F1 (§6.8–6.11).
- **Best precision-oriented filter:** the provenance filter (requires structured corroboration): 93.5% → 100% precision on the noise-free source; still +0.82 separation at 20% corruption.

### 6.15 Known value issues (from `paper/VERIFICATION_2026-10-27.md`, untracked)

An independent check on 27 Oct listed 16 issues in the manuscript, most of them rounding or traceability. Those relevant to numbers in this report:
- BioRED DeepSeek sentence gap is −0.0645 → −0.064 (the paper printed −0.065); its document CI upper bound is −0.015 (paper −0.016).
- BioRED R2 − none for Llama is −0.0405 → 0.040 (paper and EVID-047 printed 0.041).
- The ρ range 0.88–0.95 should be 0.89–0.95 for the named confidence types.
- Dataset B's DEC-036 primary is a null (CI [0.000, 0.027]), not "borderline".
- Several values exist only in the Evidence log, not in an output file (DocRED precision CIs, the "811 wrong-relation" count, DySECT 78/100 overlap).

Commits `9fadb0c` and `364c403` (27 Oct) are titled "correct values, labels, and reporting language" and "committed sources for previously unbacked numbers". Whether they fixed each item above was not checked item by item: **UNVERIFIED**.

---

## 7. Experiments history (timeline)

Git history: 132 commits, 2026-09-05 → 2026-10-27, all on the current lineage (`git log --reverse --date=short`). Earlier work exists only as files: their modification times are filesystem dates, not git dates, so they are **UNVERIFIED** as creation dates.

### Before git (filesystem dates only — UNVERIFIED)
- **May 2026:** prototype notebooks `SLDE_AFT_DualSource_Final_(20).ipynb` (May 15), `(30)`, `(40)` (May 16) and the contribution document `SLDE_AFT_Revised_Contribution_Document.*` (May 17). These used `openrouter/auto` and a TinyLlama-1.1B LoRA.
- **June–July 2026:** `refrence master copy.xlsx` (Jun 1), `SLDE.docx` (Jun 24) and `SLDE.pdf` (Jul 1), the original manuscript.
- **Early September 2026:** `SLDE_AFT_Mathematical_Contribution_Final.pdf` (Sep 2), `SLDE-AFT CODEBASE CONTEXT.md` (Sep 4).

### September 2026 — the modular rebuild and nearly all experiments

**Week of Sep 5–9: foundations.**
- 09-05 `05f1d87` DEC-001 CaRB pilot: dataset adapter, 3-sentence smoke test, 10-sentence evaluation.
- 09-08 `dad44a0` DEC-002 Llama-3.1-8B CaRB-10 baseline.
- 09-09 `ae422f4` DEC-003 PKB instrumentation layer (snapshot/observation logging).

**Sep 12–14: the pipeline, ablations and first GPU fine-tuning.**
- 09-12 `b47a0a2` DEC-004 through DEC-009 in one commit: ablation pilot, 5-seed statistics, error analysis, scalability sweep, BioRED pilot, zero-cost fine-tuning build.
- 09-12 `22103c0` locks the GPU stage to Mistral-7B QLoRA directly.
- 09-14, a sequence of GPU bug fixes: `4592514` bf16/fp16 dtype crash; `8f467ce` `ModuleNotFoundError` for `src.*`; `25ba273` train/eval prompt-format mismatch (F1 = 0.0000); `4ef3861` empty completions (`min_new_tokens`). Then `98d7386` EVID-026, first real GPU run (fine-tuning lowered F1).
- 09-14 `965d69f` / `4945f15` 200-product scale-up and 90-example run ("base 0.323 → 0.396"), later retracted for leakage. `b56373a` adds a real `--seed`.

**Sep 16–17: leakage fix, provenance filter, closed loop, external baselines.**
- 09-16 `140dbd0` fixes real train/test leakage. `6ae4846` EVID-028 corrected multi-seed result.
- 09-16 `d8399b5` DEC-018 provenance filter. `8ad08d1` / `55f93ee` / `22cd47d` DEC-019 closed-loop test. `138d152` EVID-031 official CaRB scorer. `5c9fd61` adds `Results Summary.md`.
- 09-17 `64927cd` GPT-4o, Claude Sonnet 5 and Gemini 2.5 Pro baselines. `1d27209` REBEL incompatibility. `2cb88d1` / `7cebb40` fine-tuning seeds 45–46 (EVID-034, p = 0.066).

**Sep 18–21: scale-up, hyperparameter grid, audit.**
- 09-18 `4ca1c7b` DocRED adapter/pilot, CaRB full-scale scripts, calibration/complexity, DEC-022 grid flags.
- 09-19 `23df8e6` DEC-022 complete (epochs = 5, p = 0.0028) and DEC-023 N = 50 ablation (null).
- 09-20 `863fde5` / `592e837` **AUDIT.md**: Phase-0 validity audit. It found tuning leakage (A2), the Noisy-OR vs ablation tension (A1), provenance circularity (A3), and missing outputs.
- 09-20 `b5b0ee9` DEC-024 pre-registration. 09-21 deferred, and Results Summary reconciled with the audit.

**Sep 22–23: aggregation rules, Tier-1 validity experiments, first manuscript draft.**
- 09-22 `e8ff593`–`557ca79` DEC-025 closed-loop retest with the epochs = 5 adapter.
- 09-23 `511c45b`–`defb80c` **DEC-026 aggregation-rule replay** (R1–R6, bootstrap CIs).
- 09-23 manuscript Sections 2–8 drafted (`efe631b` … `76e0749`), including the DySECT comparison.
- 09-23 `cd874a5` pre-registers DEC-027 to DEC-030. `2f80b1b` DEC-028 provenance under corruption. `9db85c4` DEC-030 reproducibility package. `a5626cf` / `cc21e05` **DEC-027 leakage-free fine-tuning: NULL/negative, supersedes EVID-040.**

**Sep 24–26: high-powered nulls and real-corpus scale.**
- 09-24 `848937d` **DEC-029, 30-seed ablation null** (MDE ≈ 0.08). `2aeac69` adds network retries to the extractors.
- 09-24 `8715f35` / `bc5c79e` **DEC-031 DocRED at 845 docs**: the matching key does not explain the failure.
- 09-25 `7f554aa` **DEC-032 BioRED at 500 abstracts**: the extractor-recall constraint replicates. Introduction, Limitations and Conclusion written. Springer template, 50 → 32 pages.
- 09-26 `8a3931d` error analysis. `019db13` / `82292ee` **DEC-033 protocol 2×2** (conclusion stands). `8699d1c` DEC-034 official DocRED metrics.

**Sep 27–29: venue fit, DySECT audit, cross-document study, rewrite.**
- 09-27 formatting, reference verification, title page.
- 09-29 `2f3a731` / `ad40563` DEC-035b DySECT step A (NO-GO) and **DEC-036** (stronger extractor + logprob). `f49eec5` DEC-037 redundancy check. `f87e91a` / `678f373` **DEC-038 cross-document corroboration**.
- 09-29 `3d4913d` round-2 feedback recorded. Stage 1–4 writing passes: the paper is reframed around corroboration availability → extractor recall → source counting (`b2eccad`). The venue moves to **Knowledge-Based Systems**, Elsevier template (`842e8f9`, `0c809f8`). Zenodo deposit prepared (`5f0bc11`).

### October 2026 — review rounds
- 10-03 `c20dafe` / `b225d24` / `c83d2a4` professor review round 3: DySECT commit pinned, binding-constraint claim scoped, supplement S12 (independent re-derivation of DySECT's 78/100 overlap), 24-page length statement.
- 10-27 `9fadb0c` / `364c403` verification round (stages A and B): corrected values, labels and reporting language; committed sources for previously unbacked numbers.

### November 2026
- No commits as of 2026-11-02. The working tree has uncommitted changes (`new feddback.md` modified; several untracked files including `paper/VERIFICATION_2026-10-27.md`).

---

## 8. Key implementation details

### 8.1 Algorithms

**Conservative Noisy-OR** (`src/pkb_math.py:30`):

  A_t = 1 − ∏_i (1 − λ·c_i), with λ ∈ (0, 1] (default λ = 0.75; product runs pass 0.75; DocRED/BioRED use λ = 0.5 with c_i = 1, i.e. 1 − 0.5^k).

**Conflict adjustment for functional predicates** (`pkb_math.py:54`):

  C_t = A_t / (m_t + 1), where m_t is the number of distinct rival objects in the same (subject, predicate) slot (`competitor_count`, `pkb_instrumentation.py:75`).

**Rival ceiling (a provable property, empirically confirmed).** Because λ < 1, A_t < 1. So any contested functional slot (m_t ≥ 1) has C_t < 0.5, which is below the 0.88 threshold. A contested single-valued slot can never be admitted while a rival exists, and since candidates are never deleted, it can never be resolved. DEC-026 confirmed it: R2 admits 0 contested slots, against 6–69 for max-merge (§6.3).

**Aggregation rules** (`scripts/dec026_aggregation_rules_replay.py:83–150`):
- R1 = max_i c_i.
- R2 = published rule (C_t above).
- **R3 = Noisy-OR over distinct (source_type, source_id) pairs**, keeping the highest confidence per source (`r3_support`, l.87), then the conflict adjustment.
- R4 = A(t)² / Σ_j A(t_j) over the slot (evidence share).
- R5 = R4 applied to R3 support.
- R6 = A(t) / Σ_j A(t_j). This one is structurally broken: it equals 1.0 for every uncontested slot.

On real text the same R2/R3 distinction is implemented per sentence in `src/dec031_docred.py:140` (`aggregate`): score = 1 − 0.5^n, where n is the number of observations (R2) or of distinct sentences (R3); admit if score ≥ 0.70.

**Max-merge KB** (`src/deterministic_kb_adapter.py:45`): confidence = running max; first admission requires c ≥ 0.80; the KB only grows.

**Feedback controller** (`src/feedback_builder.py:12`): set differences between accepted keys and train-gold keys produce "missed" and "false" lists; predicates with fewer than 2 accepted triples are "under-covered".

**Provenance filter** (`src/provenance_filter.py:26`): keep a triple only if `"structured" in source_types`.

**Leakage-safe split** (`src/leakage_split.py:34`) and the DEC-027 guard (`src/dec027_leakage_guard.py:49`): an assertion that no val/test product name appears as a training subject.

**Exact state reconstruction** (`src/pkb_replay.py:27`): replays `observations_iteration_N.csv` through `accept_candidate()`. Verified to reproduce 475/475 above-threshold triples and all 2,241 keys of the original snapshot.

### 8.2 Important functions and classes

| Symbol | Location | Role |
|---|---|---|
| `generate_product_record`, `generate_products` | `src/datasets/product_generator.py:30,103` | Deterministic synthetic data and gold |
| `build_product_split` | `src/leakage_split.py:34` | 70/10/20 split, seed 7 |
| `extract_structured` | `src/extractors/structured.py:25` | Structured source, c = 0.98 |
| `build_prompt`, `call_openrouter_for_triples`, `extract_unstructured_llm` | `src/extractors/openrouter_llm.py:26,58,242` | Product-domain LLM extraction |
| `item_logprob_confidences` | `src/extractors/openrouter_llm.py:185` | Token-logprob confidence with difflib alignment |
| `extract_openie_triples` | `src/extractors/openrouter_openie.py:25` | Template-driven extraction for CaRB/DocRED/BioRED |
| `post_with_network_retry` | `src/extractors/openrouter_http.py:22` | 3 retries, 2/4/8 s backoff, network errors only |
| `conservative_noisy_or`, `conflict_adjusted_confidence`, `final_confidence` | `src/pkb_math.py:30,54,74` | Core math |
| `accepted_slot_keys`, `competitor_count`, `refresh_slot_scores` | `src/pkb_instrumentation.py:58,75,95` | Slot rescoring (the O(N) scan) |
| `build_snapshot_dataframe`, `save_iteration_artifacts` | `src/pkb_instrumentation.py:177,264` | Per-iteration CSVs |
| `CandidateBufferAdapter` | `src/probkb_v2_adapter.py:20` | Probabilistic KB |
| `DeterministicKBAdapter` | `src/deterministic_kb_adapter.py:23` | Max-merge KB (ablation) |
| `build_feedback_hint` | `src/feedback_builder.py:12` | Feedback controller |
| `ExperimentConfig`, `run_experiment` | `src/experiment_runner.py:44,124` | Shared ablation/multi-seed runner, with optional JSONL call cache |
| `generate_synthetic_examples`, `save_synthetic_jsonl` | `src/synthetic_data_generator.py:34,70` | Template-based instruction pairs (original Module 4 format) |
| `build_extraction_prompt` | `src/prompts.py:17` | Shared train/eval prompt for fine-tuning |
| `has_structured_corroboration` | `src/provenance_filter.py:26` | Provenance filter |
| `replay_iterations`, `build_replayed_adapter` | `src/pkb_replay.py:27,47` | Exact KB reconstruction |
| `normalize_b`, `aggregate`, `gold_matcher`, `evaluate_doc` | `src/dec031_docred.py:61,140,181,198` | DocRED keys, rules, evaluator |
| `load_docs`, `sentence_spans`, `_match_fact` | `src/dec032_biored.py:79,68,106` | BioRED loader and evaluators |
| `observations`, `corroboration`, `annotation_rate` | `src/dec033_protocol.py:72,109,122` | Sentence vs document sources; corroboration |
| `convert`, `score` | `src/docred_official.py:57,78` | Official-style DocRED metrics |
| `main` (fine-tune), `main` (evaluate) | `scripts/dec006_lora_finetune.py:71`, `scripts/dec006_evaluate_adapter.py:101` | QLoRA training and greedy evaluation |

### 8.3 Engineering challenges visible in code and commits

1. **Train/eval format mismatch → F1 = 0.0000** (`25ba273`). The model was trained on "### Instruction / ### Response" pairs but evaluated with a JSON-array prompt. Fix: a single shared prompt in `src/prompts.py` (docstring there).
2. **Empty completions** (`4ef3861`). A short fine-tune emitted EOS immediately under greedy decoding. Fix: `min_new_tokens=100`.
3. **bf16/fp16 crash** (`4592514`). The fp16 GradScaler cannot handle bf16 gradients. Fix: `bf16=True, fp16=False` (`dec006_lora_finetune.py:149–150`).
4. **Silent seed bug.** Every run before the `--seed` flag was seed 42. Fix: `set_seed()` before LoRA construction (`dec006_lora_finetune.py:20–28,102`).
5. **Train/test leakage** (`140dbd0`). 2 of 10 test products were in the training data. The EVID-027 positive result was retracted. Fixes: a leakage guard in the evaluator, then a full leakage-free redesign (DEC-027) with a strict assertion.
6. **Tuning on the test set** (AUDIT.md A2). The epochs = 5 "p = 0.0028" result was selected and confirmed on the same 8 products. The pre-registered DEC-027 replaced it and came out negative.
7. **Spurious HTTP 402 "insufficient credits".** OpenRouter pre-authorises against the full context window unless `max_tokens` is capped. Fix: `max_tokens=512` (`openrouter_llm.py:73–79`, EVID-018).
8. **Process-killing network errors** (twice during DEC-029). Fix: `post_with_network_retry` (`2aeac69`). HTTP-level errors are deliberately **not** retried, because they are real outcomes.
9. **Resumable runs.** A per-call JSONL cache keyed by (product, iteration, phase) loses at most one call on a kill (`experiment_runner.py:140–161`, DEC-023). The multi-seed runner skips (config, seed) pairs whose saved error rate is < 20% (`ERROR_RATE_SKIP_THRESHOLD = 0.20`, `dec029_ablation_extended.py:52`).
10. **Biased retry rule.** The inherited "re-run if ≥ 20% failed calls" rule triggered for three `without_prob_kb` runs and no `full` run, and each retry raised F1. The no-retry analysis is therefore the primary one (`dec029_first_pass.py`, `first_pass_analysis.json`).
11. **Provider quirks.** Gemini can return `content: null` (handled, `openrouter_openie.py:85–93`) and needed 3,072 tokens. Logprob support varied by provider, so DeepSeek is pinned to DigitalOcean (`openrouter_llm.py:20–23`). Token streams do not reconstruct the content exactly, hence the difflib alignment.
12. **GPU logistics.** HF gated-repo wait → switched to Mistral-7B. Some RTX 4090 pods failed GPU sanity checks → RTX 3090 used. SSH drops and host-capacity kills on RunPod (memory file, `docs/reproduction.md`). Shell runbooks: `scripts/dec006_run_all.sh`, `dec022_stage3_pod_runbook.sh`, `dec027_pod_runbook.sh`.
13. **O(N) slot scan.** `accepted_slot_keys` scans the whole KB on every acceptance, giving O(N²) cumulative cost (72.7× latency growth for 80× more observations, EVID-036). An indexed alternative was benchmarked but is **not wired into production**.
14. **CaRB data mismatch.** 93 of 641 sentences cannot be aligned between CaRB's sentence and gold files.
15. **Two "gold" sets.** `gold_structured` (13 facts) vs `gold_unstructured` (7 stated facts) change headline numbers (100% vs 99.1%). This was found by `scripts/reproduce_all.py`.
16. **Reproducibility packaging** (DEC-030). Outputs are gitignored by default with targeted exceptions; adapter weights are excluded, but 6 historical `adapter_model.safetensors` files (about 14 MB each) remain in history.

**Code observations worth stating precisely** (from reading the source):
- Default shrinkage differs between modules: `pkb_math.DEFAULT_SHRINKAGE = 0.75`; `pkb_instrumentation.DEFAULT_SHRINKAGE = 0.5`; `CandidateBufferAdapter(shrinkage=0.5)` by default. Product-domain runs override it to 0.75 through `ExperimentConfig.shrinkage` and the scripts' `SHRINKAGE = 0.75`.
- `pkb_instrumentation.final_confidence` defaults `functional_predicate=True`, while `pkb_math.final_confidence` defaults `False`. `refresh_slot_scores` always passes the flag explicitly, so the pipeline behaves correctly.
- The held-out metrics in `run_experiment` score raw LLM extractions, not the threshold-admitted KB.

---

## 9. How to reproduce

All commands from the repository root. API runs need `OPENROUTER_API_KEY=<key>` in `.env` (gitignored; never commit it). Costs are those the project recorded; typical product-domain runs cost well under $0.01.

```bash
# 0. Environment (Python 3.12.6)
pip install -r requirements.txt
pytest tests/ -v                       # 82 tests, no network calls

# 1. Zero-cost / offline
python -m src.leakage_split            # regenerates data/product_split.csv + manifest
python -m scripts.reproduce_all        # cross-checks table values against committed outputs
python scripts/dec026_aggregation_rules_replay.py   # R1-R6 replay on stored snapshots (offline; see script docstring for exact invocation)
python scripts/make_paper_figures.py   # regenerates paper/fig_*.pdf|png from committed outputs

# 2. Product-domain pipeline (OpenRouter, Llama-3.1-8B)
python -m scripts.dec003_product_smoke_test        # 3 calls
python -m scripts.dec003_product_probkb_run        # ~155 calls, 35 train x 4 iterations + 15 held-out
python -m scripts.dec004_ablation_pilot            # 5 configs, N=20, ~229 calls
python -m scripts.dec005_multiseed_run             # 5 configs x seeds 42-46, resumable
python scripts/dec023_ablation_n50.py              # N=50, seeds 42-46
python scripts/dec029_ablation_extended.py         # seeds 47-71; then dec029_analyze.py / dec029_first_pass.py
python scripts/dec006_scaleup_probkb_run.py        # 200-product KB for synthetic data
python scripts/dec018_provenance_filter_validation.py
python scripts/dec028_provenance_corruption.py     # offline replay under 0/5/10/20% corruption

# 3. Fine-tuning (rented GPU, e.g. RunPod RTX 4090)
pip install -q transformers peft trl accelerate bitsandbytes datasets
python scripts/dec006_lora_finetune.py --seed 42 --epochs 8 \
    --data-path outputs/dec006_synthetic_data/product_domain_synth_train_90unfiltered.jsonl
python scripts/dec006_evaluate_adapter.py --adapter <adapter_dir> --n-products 200 --eval-split test --strict-leakage-guard
python scripts/dec027_pod_run.py                   # full DEC-027 grid + confirmatory seeds (see scripts/dec027_pod_runbook.sh)
python scripts/dec027_analyze.py

# 4. Benchmarks
python scripts/dec001_part6_build_full_sample.py && python scripts/dec001_part6_carb_full_scale.py
python scripts/dec001_part6_run_official_scorer.py
python scripts/dec002_sota_baselines_gpt_claude_gemini.py
python scripts/dec031_docred_extract.py && python scripts/dec031_docred_analyze.py
python scripts/dec032_biored_extract.py && python scripts/dec032_biored_analyze.py
python scripts/dec033_extract.py && python scripts/dec033_analyze.py
python scripts/docred_official_score.py
python scripts/dec036_run.py && python scripts/dec036_replay.py
python scripts/dec038_extract.py && python scripts/dec038_analyze.py
```

The exact CLI arguments of scripts not documented in the README (anything other than the DEC-003/004/005 module invocations) were not executed during this exploration. Check each script's docstring before running: **UNVERIFIED** as written above. `python -m scripts.<name>` is the README's form; it is needed for scripts that import `src.*`.

Data downloads: BioRED from the NCBI FTP zip (already in `data/BioRED/`); DocRED from the `thunlp/docred` Hugging Face mirror; CaRB as a git submodule (`git submodule update --init`).

---

## 10. Suggested figures and tables for the report

| # | Figure / table | Data source |
|---|---|---|
| F1 | System architecture (closed loop) | Mermaid diagram in §2; existing `paper/fig_architecture.png` (generated by `scripts/make_paper_figures.py:architecture`) |
| F2 | Reliability diagram (calibration, ECE 0.333) | `outputs/dec003_real_calibration/reliability_diagram_points_real.csv`, `calibration_bins_real.csv`; existing `paper/fig_reliability.png` |
| F3 | Rival ceiling: C_t vs support for m_t = 0, 1, 2 with τ = 0.88 | analytic (`src/pkb_math.py`); existing `paper/fig_rival_ceiling.png` |
| F4 | Scalability: runtime and KB size vs N; latency flat at ~4 s | `outputs/dec008_scalability/scalability_summary.csv`; existing `paper/fig_scalability.png` |
| F5 | Acceptance latency: O(N) scan vs indexed | `outputs/dec003_complexity_benchmark/prototype_timings.json`, `indexed_alternative_timings.json` |
| F6 | Fine-tuning: base vs 5 seeds, P/R/F1 (precision up, recall down) | `outputs/dec027_leakage_free_finetuning/run_summary.json`; existing `paper/fig_finetuning.png` (check which run it plots) |
| F7 | Validation grid: F1 vs epochs | `run_summary.json` → `epoch_grid` |
| F8 | Ablation: per-seed paired differences over 30 seeds (strip or box plot) | `outputs/dec029_ablation_extended/*/seed*/` per-run summaries; `first_pass_analysis.json` |
| F9 | Provenance filter under corruption: passing vs removed precision by rate, with CIs | `outputs/dec028_provenance_corruption/dec028_results.json` |
| F10 | "Available vs realised corroboration" bars (50.2% / 35.1% annotated vs 0.17–3.10% realised) | `outputs/dec033_protocol/analysis_result.json` |
| F11 | Iteration curve of the product PKB (F1, KB size per iteration) | `outputs/dec003_product_probkb_v2/train_kb/iteration_metrics.csv` |
| F12 | Development timeline (Gantt by DEC) | `git log` (§7) |
| T1 | CaRB official scores, 5 systems + full scale | `outputs/dec001_official_carb/…raw_output.txt`, `outputs/dec001_part6_official_carb/…raw_output.txt` |
| T2 | Aggregation rules R1–R6 at τ = 0.88 and selected τ | `outputs/dec026_aggregation_rules/*_metrics_summary.json`, `*_bootstrap_ci*.json` |
| T3 | 30-seed ablation | `outputs/dec029_ablation_extended/first_pass_analysis.json`, `analysis_result.json` |
| T4 | Fine-tuning leakage-free result | `outputs/dec027_leakage_free_finetuning/analysis_result.json` |
| T5 | Protocol 2×2 (DocRED/BioRED) | `outputs/dec033_protocol/analysis_result.json` |
| T6 | Cross-document GEO vs OTHER | `outputs/dec038_crossdoc/analysis_result.json` |
| T7 | Closed loop | `outputs/dec025_closedloop/final_comparison.json` |
| T8 | Claims vs final verdict (5 novelty claims) | `Results Summary.md` "The 5 claimed novelty contributions" table |
| T9 | Engineering problems and fixes | §8.3 and the git commits cited there |
| T10 | Datasets overview | §3.1 |

---

## 11. Code size statistics

Counted over git-tracked files, excluding `outputs/` (2,586 tracked files) and `data/` (16 tracked entries, including the CaRB submodule). Line counts are physical lines; notebook figures count code-cell source lines only.

| Language / type | Files | Lines |
|---|---:|---:|
| Python (`.py`) | 101 | 13,842 |
| — `scripts/` | 60 | 9,612 |
| — `src/` | 26 | 3,096 |
| — `tests/` | 15 | 1,134 |
| Shell (`.sh`, all in `scripts/`) | 5 | 314 |
| Jupyter notebooks (`.ipynb`, code cells) | 12 | 11,836 |
| Markdown (`.md`) | 23 | 14,204 |
| LaTeX (`.tex`: main + supplementary) | 2 | 3,050 |
| BibTeX (`.bib`) | 1 | 608 |
| LaTeX class / styles (`.cls`, `.bst`, Springer template, not authored) | 1 + 9 | 1,803 + 22,616 |
| Text (`.txt`: prompts, requirements) | 8 | 463 |
| JSON (configs, Zenodo metadata) | 4 | 64 |
| PDF / PNG | 7 / 5 | binary |

Line counts are from `wc -l`, so a file with no trailing newline loses its last line. Every `.py` file lives in `scripts/`, `src/` or `tests/`.
`src/` largest modules: `pkb_instrumentation.py` 309, `experiment_runner.py` 330, `openrouter_llm.py` 286, `dec031_docred.py` 225, `probkb_v2_adapter.py` 182.
Tests: **82 test functions** across 15 files (`pytest --collect-only`).
Git: **132 commits** (2026-09-05 → 2026-10-27), 2,781 tracked files in total.
