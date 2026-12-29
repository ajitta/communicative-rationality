"""pluginevals.py DEST: every run of `claude plugin eval` made for this change, as DEST/plugin-eval.jsonl, and a summary.

A line is one run: which text it had, the case, when it started (UTC), what it cost with the judge, and each grader with its vote. The first 33 runs are taken over
from the study's own plugin-eval.jsonl: their result files lay in a scratch folder that is emptied after a day. Later results lie in evals/<name>/ and are read there.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
KEPT = HERE / "plugin-eval.first33.jsonl"
LATER = {"evals/mode-shipped/result.json": "shipped"}   # result file: which text of the study it ran


def rows():
    for line in KEPT.read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if r["version"] == "shipped" and r["text"][-1] == "mend3" and not r["case"].startswith(("claim-ledger", "consent-check", "delegation-contract", "report-audit")):
            r["version"] = "the mode with mend3, one sentence before the shipped text"
        yield r
    for path, version in LATER.items():
        if not (HERE / path).exists():
            print("not there yet:", path); continue
        for case in json.loads((HERE / path).read_text(encoding="utf-8"))["cases"]:
            for i, run in enumerate(case["arms"]["with"], 1):
                yield {"version": version, "text": ["mend4"], "case": case["name"], "run": i, "started": run["startedAt"][:19],
                       "cost": round(run["costUsd"] + run["judgeCostUsd"], 3),
                       "graders": {g["name"]: {"passed": g["passed"], "explanation": g.get("explanation", "")[:200]} for g in run["graders"]}}


if __name__ == "__main__":
    found = list(rows())
    (Path(sys.argv[1]) / "plugin-eval.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in found), encoding="utf-8")
    for version in dict.fromkeys(r["version"] for r in found):
        part = [r for r in found if r["version"] == version]
        votes = [g for r in part for g in r["graders"].values()]
        print(f"{version}: {len(part)} runs, {sum(all(g['passed'] for g in r['graders'].values()) for r in part)} with every grader passed; "
              f"{sum(g['passed'] for g in votes)} of {len(votes)} graders; ${sum(r['cost'] for r in part):.2f}")
