"""DEC-029 first-pass analysis (zero cost, pure Python): the thirty-seed
ablation with no retries anywhere.

The runner inherits DEC-023's rule that a (config, seed) run with >=20%
failed calls is re-run, retrying only the failed calls. Four runs crossed
the threshold; the retry pass overwrote their rows in the per-shard
summary CSVs, so scripts/dec029_analyze.py (the retry-inclusive analysis)
cannot reproduce the first-pass figures. This script restores each
retried run's FIRST-PASS held-out test F1 from the run log that recorded
it, and otherwise computes exactly the statistics of dec029_analyze.py
(same seeds, paired t-test, Wilcoxon, paired bootstrap seed and
resamples, MDE).

Retried runs and the log holding their first pass (EVID-045):
  without_prob_kb seed 53 -> run_log__without_prob_kb_47-59.txt
  without_prob_kb seed 68 -> run_log__without_prob_kb_resume3_try1.txt
  without_prob_kb seed 71 -> run_log__without_prob_kb_resume3_try1.txt
  without_feedback seed 59 -> run_log__without_feedback_resume.txt
Each first pass is the logged run of that seed with n_errors at or above
20% of n_calls.

Usage: python -m scripts.dec029_first_pass
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
from scipy import stats

from scripts.dec029_analyze import (CONFIGS, DEC023_SUMMARY, DEC029_SUMMARY, load_rows,
                                    paired_bootstrap_ci, required_d)

RUN_DIR = DEC029_SUMMARY.parent
OUT_PATH = RUN_DIR / "first_pass_analysis.json"
RETRIED = {
    ("without_prob_kb", 53): "run_log__without_prob_kb_47-59.txt",
    ("without_prob_kb", 68): "run_log__without_prob_kb_resume3_try1.txt",
    ("without_prob_kb", 71): "run_log__without_prob_kb_resume3_try1.txt",
    ("without_feedback", 59): "run_log__without_feedback_resume.txt",
}
RETRY_THRESHOLD = 0.20
RESULT_LINE = re.compile(r"held_out_test_f1=([0-9.eE+-]+) n_calls=(\d+) n_errors=(\d+)")


def first_pass(config: str, seed: int, log_name: str) -> dict:
    lines = (RUN_DIR / log_name).read_text(encoding="utf-8").splitlines()
    header = f"=== {config} / seed {seed} ==="
    for i, line in enumerate(lines):
        if line.strip() == header and i + 1 < len(lines):
            m = RESULT_LINE.search(lines[i + 1])
            if m and int(m.group(3)) >= RETRY_THRESHOLD * int(m.group(2)):
                return {"held_out_test_f1": float(m.group(1)), "n_calls": int(m.group(2)),
                        "n_errors": int(m.group(3)), "log": log_name, "line": i + 2}
    raise ValueError(f"no first-pass record for {config} seed {seed} in {log_name}")


def main():
    scores = load_rows(DEC023_SUMMARY)
    for path in sorted(RUN_DIR.glob("all_runs_summary*.csv")):
        scores.update(load_rows(path))
    retry_inclusive = {k: scores[k] for k in RETRIED}
    restored = {}
    for (cfg, seed), log_name in RETRIED.items():
        fp = first_pass(cfg, seed, log_name)
        scores[(cfg, seed)] = fp["held_out_test_f1"]
        restored[f"{cfg}/{seed}"] = {**fp, "retry_inclusive_f1": retry_inclusive[(cfg, seed)]}

    seeds = sorted({s for (c, s) in scores if all((cfg, s) in scores for cfg in CONFIGS)})
    n = len(seeds)
    d_req = required_d(n)
    result = {"status": "first pass, no retries anywhere (sensitivity to the inherited retry rule)",
              "n_seeds": n, "seeds": seeds, "restored_first_pass": restored,
              "required_cohens_d_80pct_power": d_req, "configs": {}, "comparisons": {}}
    per_config = {}
    for cfg in CONFIGS:
        v = np.array([scores[(cfg, s)] for s in seeds])
        per_config[cfg] = v
        result["configs"][cfg] = {"mean": float(v.mean()), "sample_sd": float(v.std(ddof=1))}
        print(f"{cfg:>17}: mean={v.mean():.4f} sample SD={v.std(ddof=1):.4f}")
    for cfg in ["without_feedback", "without_prob_kb"]:
        diffs = per_config[cfg] - per_config["full"]
        t = stats.ttest_rel(per_config[cfg], per_config["full"])
        w = stats.wilcoxon(diffs)
        lo, hi = paired_bootstrap_ci(diffs)
        sd_cond, sd_diff = float(per_config[cfg].std(ddof=1)), float(diffs.std(ddof=1))
        result["comparisons"][f"{cfg}_vs_full"] = {
            "mean_diff_vs_full": float(diffs.mean()), "bootstrap_95ci": [lo, hi],
            "ci_excludes_zero": bool(lo > 0 or hi < 0),
            "paired_t": {"t": float(t.statistic), "df": n - 1, "p": float(t.pvalue)},
            "wilcoxon": {"stat": float(w.statistic), "p": float(w.pvalue)},
            "sd_condition": sd_cond, "sd_paired_diff": sd_diff,
            "mde_preregistered_condition_sd": d_req * sd_cond,
            "mde_paired_diff_sd": d_req * sd_diff,
        }
        print(f"{cfg} vs full: diff={diffs.mean():+.4f} [{lo:+.4f}, {hi:+.4f}] "
              f"t({n - 1})={t.statistic:.3f} p={t.pvalue:.4f} Wilcoxon p={w.pvalue:.4f} "
              f"MDE {d_req * sd_cond:.4f} / {d_req * sd_diff:.4f}")
    OUT_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Saved {OUT_PATH}")


if __name__ == "__main__":
    main()
