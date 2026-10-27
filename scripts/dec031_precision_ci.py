"""DEC-031 secondary analysis (zero API cost): R3 - R2 precision of
admitted items on DocRED, with a paired bootstrap CI over documents.

The main text reports this precision difference (secondary; the
pre-registered R3 test is F1). Its intervals were previously recorded
only in the Evidence log (EVID-046); this script regenerates them from
the committed extractions so that a committed output backs them.

Everything is reused from scripts/dec031_docred_analyze.py: the same
extractions, per-document counts, setting ("all", every sentence),
bootstrap seed and resample matrix (10,000 resamples over documents,
pooled counts recomputed per resample, [2.5, 97.5] percentile CI).

Usage: python -m scripts.dec031_precision_ci
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from scripts.dec031_docred_analyze import (BOOT_SEED, EXTRACTIONS_DIR, N_BOOTSTRAP,
                                           load_extractions, per_doc_counts)
from src.dec031_docred import KEYS, load_docs

OUT_PATH = Path("outputs/dec031_docred/precision_ci.json")
SETTING = "all"


def precision(tp: float, fp: float) -> float:
    return tp / (tp + fp) if tp + fp else 0.0


def main():
    docs = load_docs()
    by_doc, _ = load_extractions(EXTRACTIONS_DIR)
    complete = [d for d in docs if len(by_doc.get(d["doc_idx"], {})) == len(d["sentences"])]
    rng = np.random.default_rng(BOOT_SEED)
    idx = rng.integers(0, len(complete), size=(N_BOOTSTRAP, len(complete)))
    counts = [per_doc_counts(d, by_doc[d["doc_idx"]], SETTING) for d in complete]

    result = {"setting": SETTING, "n_docs": len(complete), "n_bootstrap": N_BOOTSTRAP,
              "boot_seed": BOOT_SEED, "metric": "precision of admitted items, R3 - R2",
              "keys": {}}
    for key in KEYS:
        tp = {r: np.array([c[f"{key}_{r}"]["tp"] for c in counts]) for r in ("R2", "R3")}
        fp = {r: np.array([c[f"{key}_{r}"]["fp"] for c in counts]) for r in ("R2", "R3")}

        def stat(ix):
            return (precision(tp["R3"][ix].sum(), fp["R3"][ix].sum())
                    - precision(tp["R2"][ix].sum(), fp["R2"][ix].sum()))

        point = stat(np.arange(len(complete)))
        boots = np.array([stat(ix) for ix in idx])
        lo, hi = np.percentile(boots, [2.5, 97.5])
        result["keys"][key] = {
            "R2": {"tp": int(tp["R2"].sum()), "fp": int(fp["R2"].sum()),
                   "precision": precision(tp["R2"].sum(), fp["R2"].sum())},
            "R3": {"tp": int(tp["R3"].sum()), "fp": int(fp["R3"].sum()),
                   "precision": precision(tp["R3"].sum(), fp["R3"].sum())},
            "diff": float(point), "ci95": [float(lo), float(hi)],
            "ci_excludes_zero": bool(lo > 0 or hi < 0),
        }
        print(f"{key:>5}: R2 P={result['keys'][key]['R2']['precision']:.4f} "
              f"R3 P={result['keys'][key]['R3']['precision']:.4f} "
              f"diff {point:+.4f} [{lo:+.4f}, {hi:+.4f}]")

    OUT_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Saved {OUT_PATH}")


if __name__ == "__main__":
    main()
