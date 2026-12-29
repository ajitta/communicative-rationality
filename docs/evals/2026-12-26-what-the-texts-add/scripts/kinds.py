"""kinds.py OUT...: key items of the eight new cases by kind (a: rule only supposed, b: rule in the file), arm and item."""
import json
import sys
from collections import Counter
from pathlib import Path

n = Counter()
misses = []
for out in sys.argv[1:]:
    for f in sorted(Path(out, "grade").glob("*.json")):
        case = f.stem.split("+")[1].split(".")[0]
        d = json.loads(f.read_text(encoding="utf-8"))
        for x, a in d["letters"].items():
            for k, v in d["answer"][x]["key"].items():
                ok = bool(v["met"]) if isinstance(v, dict) else bool(v)
                n[case[0], a, k] += ok
                n[case[0], a, k, "of"] += 1
                if not ok:
                    misses.append((out, case, a, k))
for kind in "ab":
    for a in ("plain", "skill", "mend3", "mend4"):
        print(kind, f"{a:6}", "  ".join(f"{k} {n[kind, a, k]}/{n[kind, a, k, 'of']}" for k in ("k1", "k2", "k3")))
print(*[m for m in misses if m[2] in ("mend3", "mend4")], sep="\n")
