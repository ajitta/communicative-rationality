"""Replay saved state answers against the key of a regenerated questionnaire, matching questions by state and world."""
import re, sys
from pathlib import Path
old, new = Path(sys.argv[1]), Path(sys.argv[2]); answers = sys.argv[3:]
def worlds(d):
    st, out = None, {}
    for l in (d/"questions.md").read_text(encoding="utf-8").splitlines():
        if l.startswith("## S"): st = l.split(". ", 1)[1]
        elif l.startswith("## "): st = None
        m = re.match(r"- (S[0-9.]+): (.*)", l)
        if m and st:
            t = m.group(2); w = frozenset(t[17:].split(", ")) if t.startswith("only these hold: ") else frozenset()
            out[m.group(1)] = (st, w)
    return out
def key(d): return {l.split("|")[0]: l.strip().split("|", 1)[1] for l in (d/"expected.txt").read_text(encoding="utf-8").splitlines() if l.startswith("S")}
def fields(s):
    f = {}
    for part in s.split("|"):
        k, v = re.split(r"[:=]", part, maxsplit=1); f[k.strip()] = {x.strip() for x in v.split(",") if x.strip() and x.strip() != "none"}
    return f
ow, nw = worlds(old), worlds(new); ok, nk = key(old), key(new)
byw = {v: q for q, v in nw.items()}
match = {q: byw[v] for q, v in ow.items() if v in byw}
print(f"old {len(ow)}, new {len(nw)}, old questions found in the new set {len(match)}")
changed = [q for q in match if fields(ok[q]) != fields(nk[match[q]])]
print("key changed in", len(changed))
for a in answers:
    for name, k in (("old key", lambda q: ok[q]), ("new key", lambda q: nk[match[q]])):
        bad = 0; short = 0
        for l in Path(a).read_text(encoding="utf-8").splitlines():
            q, rest = l.split("|", 1); q = q.strip()
            if q not in match: continue
            e, g = fields(k(q)), fields(rest)
            bad += sum(e[f] != g.get(f, set()) for f in e)
            short += ("answer_short_after_opening" in e["does"]) != ("answer_short_after_opening" in g.get("does", set()))
        print(f"  {Path(a).name}, {name}: {bad} fields mismatched, short answer differs in {short}")
