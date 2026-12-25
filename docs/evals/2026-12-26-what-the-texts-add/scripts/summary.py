"""summary.py OUT[:ARM]...: choices and key items per skill and judge family; ARM is the short text of that output (counted as "short")."""
import json, sys
from collections import defaultdict
from pathlib import Path
b = defaultdict(int); n = defaultdict(int); k = defaultdict(lambda: [0, 0]); p = defaultdict(lambda: [0, 0])
only = None
for spec in sys.argv[1:]:
    out, arm, *skills = spec.split(":"); skills = skills[0].split(",") if skills else None; name = lambda a: "short" if a == arm else a
    for kind in ("choose", "grade", "promise"):
        for f in Path(out, kind).glob("*.json"):
            s = f.stem.split("+")[0]; fam = f.stem.rsplit(".", 1)[1]
            if skills and s not in skills: continue
            d = json.loads(f.read_text()); L = d["letters"]
            if kind == "choose":
                o = [name(L[x]) for x in d["answer"]["order"]]
                for q in (fam, "both"):
                    n[s, q] += 1
                    for i, a in enumerate(o):
                        for c in o[i + 1:]: b[s, q, a, c] += 1
            else:
                for l, a in L.items():
                    v = d["answer"][l]; v = v["key"] if kind == "grade" else {x: y for x, y in v.items() if x in ("p1", "p2", "p3")}
                    v = [bool(x["met"]) if isinstance(x, dict) else bool(x) for x in v.values()]
                    for q in ((fam, "both") if kind == "grade" else (fam,)):
                        t = (k if kind == "grade" else p)[s, q, name(a)]; t[0] += sum(v); t[1] += len(v)
for s, q in sorted(n):
    print(f"{s:26} {q:6} of {n[s,q]:2}: short>released {b[s,q,'short','skill']:2}  short>plain {b[s,q,'short','plain']:2}  released>plain {b[s,q,'skill','plain']:2}  key " + "  ".join(f"{a} {k[s,q,a][0]}/{k[s,q,a][1]}" for a in ("plain","skill","short")) + "  promises " + "  ".join(f"{a} {p[s,q,a][0]}/{p[s,q,a][1]}" for a in ("plain","skill","short")))
