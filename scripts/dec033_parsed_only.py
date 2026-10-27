"""DEC-033 descriptive analysis (zero API cost, NOT pre-registered):
document-level arms restricted to documents whose response parsed.

The pre-registered analysis (scripts/dec033_analyze.py) counts an
unparsable response as a document with no extractions. The main text's
Limitations also quote rho for the Llama document arms excluding those
documents; until now those values were recorded only in the Evidence log
(EVID-048). This script regenerates them from the committed extractions.

A document is "parsed" when its extraction record has no error. Gold
facts, recall, the verified corroborated share and rho are computed over
parsed documents only, with the annotation rates of the full corpus,
exactly as in the pre-registered analysis.

Usage: python -m scripts.dec033_parsed_only
"""

from __future__ import annotations

import json
from pathlib import Path

from scripts.dec033_analyze import ARMS, doc_counts
from src import dec031_docred as D
from src import dec033_protocol as P

OUT = Path("outputs/dec033_protocol/parsed_only_descriptive.json")


def load_with_errors(path: Path) -> tuple[dict[int, dict[int, list[dict]]], set[int]]:
    by, errored = {}, set()
    for f in sorted(path.glob("shard_*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r["http_status"] is None:
                continue
            by.setdefault(r["doc_idx"], {})[r.get("unit_id", r.get("sent_id"))] = r["triples"]
            if r["error"]:
                errored.add(r["doc_idx"])
    return by, errored


def main():
    docs = {"docred": P.load_docred(), "biored": P.load_biored()}
    rates = {"docred": P.annotation_rate("docred", docs["docred"], "evidence"),
             "biored": P.annotation_rate("biored", docs["biored"])}
    result = {"status": "descriptive, not pre-registered", "annotation_rates": rates, "arms": {}}
    for (corpus, model, unit), path in ARMS.items():
        if unit != "document":
            continue
        ext, errored = load_with_errors(path)
        complete = [d for d in docs[corpus] if len(ext.get(d["doc_idx"], {})) == 1]
        parsed = [d for d in complete if d["doc_idx"] not in errored]
        counts = [doc_counts(corpus, unit, d, ext[d["doc_idx"]]) for d in parsed]
        tot = lambda arm, f: sum(c[arm][f] for c in counts)
        gold = sum(c["gold"] for c in counts)
        verified = sum(c["g2_verified"] for c in counts)
        naive, r3 = (D.prf(tot(a, "tp"), tot(a, "fp"), tot(a, "fn")) for a in ("naive", "R3"))
        s = {"docs_complete": len(complete), "docs_unparsable": len(complete) - len(parsed),
             "docs_parsed": len(parsed), "gold_facts_parsed": gold,
             "recall": naive["recall"], "g2_verified": verified,
             "g2_verified_share": verified / gold, "rho": verified / gold / rates[corpus],
             "gap_R3": r3["f1"] - naive["f1"]}
        key = "/".join((corpus, model, unit))
        result["arms"][key] = s
        print(f"{key:26} parsed {s['docs_parsed']}/{s['docs_complete']}  "
              f"share {100 * s['g2_verified_share']:.2f}%  rho {s['rho']:.3f}  "
              f"recall {s['recall']:.3f}  gap {s['gap_R3']:+.3f}")
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", OUT)


if __name__ == "__main__":
    main()
