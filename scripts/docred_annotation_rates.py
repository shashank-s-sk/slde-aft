"""DocRED annotation-level corroboration rate: the 845 selected development
documents and all 998 (offline, no API calls).

The rate is the share of gold facts with two or more gold evidence
sentences, computed with the protocol check's own definition
(src/dec033_protocol.annotation_rate, basis "evidence").

- Selected: the 845 documents of src/dec031_docred.load_docs (documents with
  at least one gold fact supported by 2+ evidence sentences). This is the
  50.2% already in outputs/dec033_protocol/analysis_result.json
  (annotation_rates.docred); it is recomputed here as a consistency check.
- All 998: the same fact and evidence construction as
  src/dec033_protocol.load_docred (facts = distinct (head, relation name,
  tail); evidence = union of in-range evidence sentence ids per fact),
  applied without the 845-document filter.

Usage: python -m scripts.docred_annotation_rates
Output: outputs/docred_annotation_rates/summary.json
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from src import dec031_docred as D
from src import dec033_protocol as P

OUT = Path("outputs/docred_annotation_rates/summary.json")
DEC033 = Path("outputs/dec033_protocol/analysis_result.json")


def all_dev_docs() -> list[dict]:
    rel = json.loads(Path(D.REL_INFO_PATH).read_text(encoding="utf-8"))
    raw = json.loads(Path(D.DEV_PATH).read_text(encoding="utf-8"))
    docs = []
    for rd in raw:
        n_sent = len(rd["sents"])
        ev: dict[tuple, set] = defaultdict(set)
        for lab in rd["labels"]:
            ev[(lab["h"], rel.get(lab["r"], lab["r"]), lab["t"])] |= {
                e for e in lab.get("evidence", []) if e < n_sent}
        facts = sorted(ev)
        docs.append({"title": rd["title"], "gold_facts": facts,
                     "fact_evidence": [sorted(ev[f]) for f in facts]})
    return docs


def summarise(docs: list[dict]) -> dict:
    n_facts = sum(len(d["gold_facts"]) for d in docs)
    n_2plus = sum(len(P.fact_sentences("docred", d, g, "evidence")) >= 2
                  for d in docs for g in range(len(d["gold_facts"])))
    rate = P.annotation_rate("docred", docs, "evidence")
    assert abs(rate - n_2plus / n_facts) < 1e-12
    return {"documents": len(docs), "gold_facts": n_facts,
            "facts_with_2plus_evidence_sentences": n_2plus, "rate": rate}


def main() -> None:
    selected = summarise(P.load_docred())
    every = summarise(all_dev_docs())
    stored = json.loads(DEC033.read_text(encoding="utf-8"))["annotation_rates"]["docred"]
    assert abs(selected["rate"] - stored) < 1e-12, (selected["rate"], stored)
    assert every["facts_with_2plus_evidence_sentences"] == selected["facts_with_2plus_evidence_sentences"]
    result = {
        "definition": "share of gold facts (distinct head, relation, tail per document) "
                      "with 2+ gold evidence sentences; src/dec033_protocol.annotation_rate",
        "selected_845": selected,
        "all_998_dev": every,
        "consistency": {"selected_rate_equals_dec033_annotation_rates_docred": True,
                        "excluded_documents_contribute_no_2plus_facts": True},
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
