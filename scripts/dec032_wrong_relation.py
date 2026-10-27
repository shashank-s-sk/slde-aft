"""DEC-032 descriptive error count (zero API cost): BioRED predictions
that connect a correct gold concept pair with the wrong relation type.

Definition (the only one computed). A predicted triple of the
sentence-level run counts as "correct concept pair, wrong relation type"
when, for the abstract it was extracted from:
  (a) its predicate is one of BioRED's eight relation types;
  (b) its subject and object match the annotated mentions of the two
      concepts of some gold fact, in either order, using the primary
      (alias) evaluator's mention matching (dec031 normalize_b); and
  (c) it matches no gold fact under the primary evaluator, i.e. no gold
      fact links that concept pair with that relation type.
Triples are counted once per abstract after the evaluator's own
normalisation (normalize_b(subject), normalize_text(predicate),
normalize_b(object)), the same deduplication the evaluator applies to
predictions. The comparison figure, correct facts, is the primary
evaluator's true-positive count of the no-aggregation arm (distinct gold
facts matched).

Usage: python -m scripts.dec032_wrong_relation
"""

from __future__ import annotations

import json
from pathlib import Path

from scripts.dec032_biored_analyze import EXTRACTIONS_DIR, load_run
from src.dec031_docred import normalize_b
from src.dec032_biored import load_docs, matched_fact, valid_relation
from src.evaluator import normalize_text

OUT = Path("outputs/dec032_biored/wrong_relation_count.json")
MODELS = ("llama", "deepseek")


def main():
    docs = load_docs()
    result = {"definition": __doc__.split("Usage:")[0].strip(), "unit": "sentence", "models": {}}
    for model in MODELS:
        by_doc, _ = load_run(EXTRACTIONS_DIR / f"{model}_sentence")
        wrong, correct = set(), set()
        for d in docs:
            forms = {c: {normalize_b(m) for m in ms} for c, ms in d["mentions"].items()}
            pairs = [(forms[a], forms[b]) for _, a, b in d["gold_facts"]]
            for triples in by_doc.get(d["doc_idx"], {}).values():
                for t in triples:
                    item = (t["subject"], t["predicate"], t["object"])
                    g = matched_fact(d, item)
                    if g is not None:
                        correct.add((d["doc_idx"], g))
                        continue
                    if not valid_relation(t["predicate"]):
                        continue
                    s, o = normalize_b(t["subject"]), normalize_b(t["object"])
                    if any((s in fa and o in fb) or (s in fb and o in fa) for fa, fb in pairs):
                        wrong.add((d["doc_idx"], s, normalize_text(t["predicate"]), o))
        result["models"][model] = {"correct_concept_pair_wrong_relation": len(wrong),
                                   "correct_facts": len(correct)}
        print(f"{model}: wrong relation {len(wrong)}, correct facts {len(correct)}")
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("saved", OUT)


if __name__ == "__main__":
    main()
