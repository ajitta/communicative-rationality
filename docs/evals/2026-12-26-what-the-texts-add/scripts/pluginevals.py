"""pluginevals.py DEST: every run of `claude plugin eval` made for this change, from the results the runs left, as DEST/plugin-eval.jsonl and a table.

A line is one run: which text it had, the case, when it started (UTC), what it cost with the judge, and each grader with its vote. The text is found by
comparing the copied SKILL.md with the arms of the study, the version line left out.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
SCRATCH = Path.home() / ".hermes/cache/scratch"
FOLDERS = {  # result folder: which text of the study it ran
    "plugin-eval-claim-routing.0oyBVJ": "first version of the pull request",
    "plugin-eval-communicative-rationality.11cDTi": "first version of the pull request",
    "plugin-eval-claim-routing.2vhYsZ": "first version of the pull request",
    "plugin-eval-claim-routing.4VyrkQ": "shipped",
    "plugin-eval-communicative-rationality.1jzxWz": "shipped",
}
ARMS = ("short3", "final", "mend", "mend3")   # for a text that is the same in two arms, the later one


def bare(path):
    return re.sub(r"(?m)^  version:.*$", "", path.read_text(encoding="utf-8"))


def arm_of(folder, skill):
    ran = next((SCRATCH / folder).glob(f"*/skills/{skill}/SKILL.md"))
    return [a for a in ARMS if (p := HERE / f"arms/{a}/skills/{skill}/SKILL.md").is_file() and bare(p) == bare(ran)]


def rows():
    for folder, version in FOLDERS.items():
        for case in json.loads((SCRATCH / folder / "result.json").read_text(encoding="utf-8"))["cases"]:
            skill = next((s for s in ("claim-ledger", "consent-check", "delegation-contract", "report-audit") if case["name"].startswith(s)), "communicative-rationality")
            for i, run in enumerate(case["arms"]["with"], 1):
                yield {"version": version, "text": arm_of(folder, skill), "case": case["name"], "run": i, "started": run["startedAt"][:19],
                       "cost": round(run["costUsd"] + run["judgeCostUsd"], 3),
                       "graders": {g["name"]: {"passed": g["passed"], "explanation": g.get("explanation", "")[:200]} for g in run["graders"]}}


if __name__ == "__main__":
    found = list(rows())
    out = Path(sys.argv[1]) / "plugin-eval.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in found), encoding="utf-8")
    for version in dict.fromkeys(r["version"] for r in found):
        part = [r for r in found if r["version"] == version]
        votes = [g for r in part for g in r["graders"].values()]
        print(f"{version}: {len(part)} runs, {sum(all(g['passed'] for g in r['graders'].values()) for r in part)} with every grader passed; "
              f"{sum(g['passed'] for g in votes)} of {len(votes)} graders; ${sum(r['cost'] for r in part):.2f}")
        print("   texts:", sorted({(r["case"], r["text"][-1]) for r in part}))
