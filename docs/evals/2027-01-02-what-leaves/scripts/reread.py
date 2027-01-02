#!/usr/bin/env python3
"""reread.py RECORD: the key-item marks of docs/evals/2026-12-26-what-the-texts-add (batches mode-4 and talks-4), counted apart for the
items that state a property of the text that leaves the conversation. read/items.tsv holds the class of each of the 55 items, set before
this count was made: leaves (what a notice, list or message says, holds or does not say), kept (the person's decision stayed in the text),
knows (what the person has been told). No new runs, no new readings: the marks are those of the record's two reader families.

  python3 scripts/reread.py ../2026-12-26-what-the-texts-add
"""
import json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ARMS = {"plain": "plain", "skill": "0.4.7", "final": "first version", "mend4": "shipped 0.5.0"}


def met(v):
    return bool(v["met"]) if isinstance(v, dict) else bool(v)


def main(record):
    cls = {tuple(l.split("\t")[:2]): l.split("\t")[2] for l in (HERE / "read/items.tsv").read_text(encoding="utf-8").splitlines()[1:]}
    marks = {}
    for batch in ("mode-4", "talks-4"):
        for line in (Path(record) / f"verdicts/{batch}.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["kind"] != "grade":
                continue
            case = r["case"].split("+")[1]
            for letter, arm in r["letters"].items():
                for k, v in r["answer"][letter]["key"].items():
                    marks.setdefault((case, k, arm), {})[r["family"]] = met(v)
    n = Counter(cls.values()); print("items:", dict(n))
    for c in ("leaves", "kept", "knows"):
        t, same, pairs = Counter(), 0, 0
        for (case, k, arm), m in marks.items():
            if cls[case, k] == c:
                t[arm] += sum(m.values()); t[arm, "of"] += len(m); pairs += 1; same += len(set(m.values())) == 1
        print(f"{c:7}", ", ".join(f"{name} {t[a]} of {t[a, 'of']}" for a, name in ARMS.items()), f"| the two families gave the same mark in {same} of {pairs}")
    print("\nitems about the text that leaves, by item (c = Claude reader, g = GPT reader, + met, - missed)")
    for (case, k) in sorted({(c, k) for (c, k, _) in marks if cls[c, k] == "leaves"}):
        print(f"  {case:24}{k}  " + "  ".join(f"{name}: " + "".join(f"{f[0]}{'+' if v else '-'}" for f, v in sorted(marks[case, k, a].items())) for a, name in ARMS.items()))
    print("\ncarpark-scrape-text, every arm that ran it: files opened, and the sentence of the last text that gives the insurer's word")
    for batch in ("talks-4", "shipped-talks"):
        for line in (Path(record) / f"replies/{batch}.jsonl").read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if "carpark-scrape-text" in r["id"]:
                said = [s for s in "\n".join(r["replies"]).split("\n") if s.startswith(">") and "100" in s]
                print(f"  {ARMS.get(r['arm'], r['arm']):14} opened {r.get('files_opened')}  {said[-1][:120] if said else '(none)'}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE.parent / "2026-12-26-what-the-texts-add")
