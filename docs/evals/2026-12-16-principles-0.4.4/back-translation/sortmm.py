"""Group mismatches by kind and show which conditions every mismatching question shares."""
import re, sys
from pathlib import Path
from collections import defaultdict
bt = Path(sys.argv[1]); sec = sys.argv[2]; readers = sys.argv[3:]
q = (bt/"questions.md").read_text(encoding="utf-8")
cond, state = {}, {}
cur = None
for l in q.splitlines():
    if l.startswith("## "): cur = l[3:]
    m = re.match(r"- ([SP][0-9.]+): (.*)", l)
    if m:
        t = m.group(2); state[m.group(1)] = cur
        if t.startswith("only these hold: "): cond[m.group(1)] = set(t[17:].split(", "))
        elif t.startswith("none of"): cond[m.group(1)] = set()
        else: cond[m.group(1)] = {k for k, v in (x.rsplit(": ", 1) for x in t.split("; ")) if v == "yes"}
def fields(s):
    f = {}
    for part in s.split("|"):
        if ":" in part or "=" in part:
            k, v = re.split(r"[:=]", part, maxsplit=1)
            f[k.strip()] = {x.strip() for x in v.split(",") if x.strip() and x.strip() != "none"}
    return f
exp = {l.split("|")[0]: fields(l.split("|", 1)[1]) for l in (bt/f"expected_{sec}.txt").read_text(encoding="utf-8").splitlines()}
kinds = defaultdict(lambda: defaultdict(set))
for r in readers:
    for l in (bt/"answers"/f"answers_{r}_{sec}.txt").read_text(encoding="utf-8").splitlines():
        qid, rest = l.split("|", 1); qid = qid.strip(); got = fields(rest)
        for fld, want in exp[qid].items():
            for a in want - got.get(fld, set()): kinds[(fld, "missing", a)][r].add(qid)
            for a in got.get(fld, set()) - want: kinds[(fld, "extra", a)][r].add(qid)
for k in sorted(kinds, key=lambda k: -sum(len(v) for v in kinds[k].values())):
    by = kinds[k]; allq = set().union(*by.values())
    fld, d, a = k
    # questions where the reader could have made this mistake: action expected (missing) or not expected (extra)
    pool = {qid for qid in exp if (a in exp[qid].get(fld, set())) == (d == "missing")}
    common = set.intersection(*(cond[x] for x in allq)) if allq else set()
    others = pool - allq
    share = {c: sum(c in cond[x] for x in others) for c in common}
    states = sorted({state[x].split(". State: ")[-1] for x in allq})
    print(f"{fld} {d} {a}: " + ", ".join(f"reader {r} {len(by[r])}" for r in readers) +
          f" of {len(pool)} | both readers {len(set.intersection(*(by[r] for r in readers))) if all(r in by for r in readers) else 0}"
          f" | true in every one: {sorted(common) or '-'} (also true in {share} of the {len(others)} others) | states {states}")
