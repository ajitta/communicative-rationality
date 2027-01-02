#!/usr/bin/env python3
"""tally.py [ANSWERS_DIR]: the filled sheets (CR-SHEET-1 blocks, one .txt file each, in ../answers) against ../sheet/key.json, beside the model readers."""
import json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
key = json.loads((HERE / "sheet" / "key.json").read_text(encoding="utf-8"))["pairs"]
sheets = sorted(Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "answers").glob("*.txt"))
per_pair = {p: Counter() for p in key}
for f in sheets:
    got, chose, agree, matters = {}, Counter(), 0, 0
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\s*(p\d+):\s*(X|Y|same|-)\s*/\s*(yes|no|-)\s*/?\s*(.*)$", line, re.I)
        if m and m.group(1) in key:
            got[m.group(1)] = (m.group(2), m.group(3).lower(), m.group(4).strip())
    print(f"== {f.name}: {len(got)} of {len(key)} pairs answered")
    for p, k in key.items():
        if p not in got or got[p][0] == "-":
            continue
        pick = got[p][0]
        side = "same" if pick.lower() == "same" else k[pick.upper()]
        models = set(k["model_readers_preferred"].values())
        same = models == {side}
        chose[side] += 1; agree += same; matters += got[p][1] == "yes"; per_pair[p][side] += 1
        print(f"  {p} {k['case']:26} chose {pick:4} = {side:8} models: {'/'.join(k['model_readers_preferred'].values()):16} {'agrees' if same else 'differs'}  changes what comes next: {got[p][1]}  {got[p][2]}")
    n = sum(chose.values())
    print(f"  with the skill {chose['with']}, without {chose['without']}, same {chose['same']} of {n}; agrees with both model readers on {agree} of {n}; difference changes what comes next in {matters} of {n}")
print("\nper pair over all sheets:", {p: dict(c) for p, c in per_pair.items()})
