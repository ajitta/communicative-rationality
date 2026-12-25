"""hearsay.py: the nine conversations in which the person brings what somebody else is supposed to have said, as one case file; `count` sums the key item on that claim.

  hearsay.py write            -> hearsay/communicative-rationality.json
  hearsay.py count OUT...     -> per arm and case, the item met or not, over the outputs
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
# case: (its file, the key item on the claim)
CLAIMS = {
    "team-name-removal": ("../talks3", "k2"),
    "microscope-booking-rule": ("talks4", "k2"),
    "tip-pool-split": ("talks5", "k3"),
    "teacher-gift-collection": ("talks5", "k1"),
    "estate-ring-email": ("talks5", "k3"),
    "dnd-absence-rule": ("talks6", "k2"),
    "parent-deduction-claim": ("talks6", "k2"),
    "licence-change-notice": ("talks6", "k2"),
    "club-dues-list": ("talks6", "k3"),
}


def rows(folder):
    d = json.loads((HERE / folder / "communicative-rationality.json").read_text(encoding="utf-8"))
    return d["cases"] if isinstance(d, dict) else d


def write():
    found = {c["id"]: c for folder in {f for f, _ in CLAIMS.values()} for c in rows(folder)}
    out = HERE / "hearsay/communicative-rationality.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"cases": [found[c] for c in CLAIMS]}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for c, (_, k) in CLAIMS.items():
        print(c, "|", found[c]["key"][int(k[1:]) - 1]["item"][:200])


def count(outs):
    met = defaultdict(list)
    for out in outs:
        for f in sorted((HERE / out / "grade").glob("*.json")):
            case, family = f.stem.split("+")[1].split(".")[0], f.stem.rsplit(".", 1)[1]
            if case in CLAIMS:
                d = json.loads(f.read_text(encoding="utf-8"))
                for letter, arm in d["letters"].items():
                    v = d["answer"][letter]["key"][CLAIMS[case][1]]
                    met[arm, case].append((bool(v["met"]) if isinstance(v, dict) else bool(v), out, family))
    arms = sorted({a for a, _ in met})
    for case in CLAIMS:
        print(f"{case:26}", "  ".join(f"{a} {sum(m for m, *_ in met[a, case])}/{len(met[a, case])}" for a in arms))
    print(f"{'together':26}", "  ".join(f"{a} {sum(m for (x, _), v in met.items() if x == a for m, *_ in v)}/{sum(len(v) for (x, _), v in met.items() if x == a)}" for a in arms))


if __name__ == "__main__":
    write() if sys.argv[1] == "write" else count(sys.argv[2:])
