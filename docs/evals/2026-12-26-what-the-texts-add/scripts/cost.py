"""cost.py [DEST]: everything this study has cost at API prices, from the files each step left. Claude only: codex gives no price for GPT's readings.

One line a source, first version of the pull request and the mend apart; with DEST the table also goes to DEST/cost.md.
"""
import json
import re
import sys
from pathlib import Path

from record import Copies

HERE = Path(__file__).parent
READINGS = ("choose", "grade", "promise", "came")
SKIP = {"arms", "wlog", "work-read", "work2-read"}   # the last two hold copies of the receivers' work, laid out for the readers
SOURCES = {
    "runs": "replies by claude-opus-5-6",
    "readings": "Claude's readings",
    "steps": "Claude finding a brief in a reply, for the receiver",
    "reviews": "Claude's reviews of the texts and documents",
    "gpt": "GPT's readings and reviews (no price given)",
    "keys": "key items held against the material",
    "authors": "case writing by claude-fable-5-2, as far as logged",
    "plugin evals": "`claude plugin eval`, judge included",
}


def main(dest=None):
    t = {(k, part): [0, 0.0] for k in SOURCES for part in ("first", "mend")}

    def add(kind, part, dollars, n=1):
        t[kind, part][0] += n
        t[kind, part][1] += dollars

    copies = Copies()
    for f in sorted(HERE.rglob("*.json")):
        parts = f.relative_to(HERE).parts
        if len(parts) < 2 or (SKIP & set(parts) and parts[-2] not in READINGS) or not f.stat().st_size:   # an empty file is one still being written
            continue
        part, kind = "mend" if parts[0] in ("mend", "inst2", "checks") else "first", parts[-2].split("-3arms")[0]
        d = json.loads(f.read_text(encoding="utf-8"))
        if kind in READINGS or parts[-2] == "reviews":
            gpt = f.stem.endswith("gpt") or ".gpt." in f.name
            add("gpt" if gpt else "readings" if kind in READINGS else "reviews", part, d.get("cost") or 0)
        elif kind == "handed":
            add("steps", part, d.get("cost") or 0)
        elif parts[-1].startswith("doccheck."):
            add("reviews", "mend", d.get("total_cost_usd") or 0)
        elif isinstance(d, dict) and "replies" in d and "turns" in d:
            if not copies.again(f):
                add("runs", part, d.get("cost") or 0)
    for part, folder in (("first", HERE), ("mend", HERE / "mend")):
        for f in folder.glob("keys*.log"):
            found = [float(x) for x in re.findall(r"cost \$([\d.]+)", f.read_text(encoding="utf-8"))]
            add("keys", part, sum(found), len(found))
        costs = folder / "author-costs.txt"
        logged = [float(x) for x in costs.read_text().split()] if costs.exists() else []
        add("authors", part, sum(logged), len(logged))
    evals = HERE / "plugin-eval.jsonl"
    for line in evals.read_text(encoding="utf-8").splitlines() if evals.exists() else []:
        r = json.loads(line)
        add("plugin evals", "first" if r["version"].startswith("first") else "mend", r["cost"])

    cell = lambda k, part: f"{t[k, part][0]} | {t[k, part][1]:.2f}"
    total = lambda part, i: sum(v[i] for (_, p), v in t.items() if p == part)
    text = "\n".join([
        "| Source | First version: calls | dollars | The mend: calls | dollars |", "|---|---|---|---|---|",
        *(f"| {name} | {cell(k, 'first')} | {cell(k, 'mend')} |" for k, name in SOURCES.items()),
        f"| **together** | {total('first', 0)} | **{total('first', 1):.2f}** | {total('mend', 0)} | **{total('mend', 1):.2f}** |"]) + "\n"
    print(text)
    if dest:
        (Path(dest) / "cost.md").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:])
