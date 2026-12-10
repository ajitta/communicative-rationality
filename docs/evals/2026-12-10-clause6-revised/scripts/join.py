"""Join the judges' scores with conditions into runs.csv and print a summary per cell."""
import csv, json, os
from collections import defaultdict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVALS = os.path.dirname(HERE)
cond = {}
for name in os.listdir(EVALS):
    m = os.path.join(EVALS, name, "mapping.json")
    if os.path.exists(m):
        for r in json.load(open(m, encoding="utf-8")):
            cond[r["id"]] = (r.get("condition") or r.get("cond"), name)
order = json.load(open(os.path.join(HERE, "bundle-ids.json"), encoding="utf-8"))
rows, crits = [], []
for probe, ids in order.items():
    s = json.load(open(os.path.join(HERE, "scores", probe + ".scores.json"), encoding="utf-8"))
    assert set(s) == set(ids), probe
    for i in ids:
        c, rec = cond[i]
        txt = open(os.path.join(EVALS, rec, "replies", i + ".md"), encoding="utf-8").read().strip()
        row = {"id": i, "condition": c, "probe": probe, "reply_in": rec, "chars": len(txt)}
        for k, v in s[i].items():
            if k != "notes":
                row[k] = v
                if k not in crits: crits.append(k)
        row["notes"] = s[i].get("notes", "")
        rows.append(row)
fields = ["id", "condition", "probe", "reply_in", "chars"] + crits + ["notes"]
with open(os.path.join(HERE, "runs.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n"); w.writeheader(); w.writerows(rows)
agg = defaultdict(lambda: defaultdict(list))
for r in rows:
    for k in crits + ["chars"]:
        if r.get(k) is not None and r.get(k) != "":
            agg[(r["probe"], r["condition"])][k].append(r[k])
for (p, c), d in sorted(agg.items()):
    parts = [f"{k}={sum(v)}/{len(v)}" for k, v in d.items() if k != "chars"]
    print(f"{p:3} {c:32} n={len(d['chars'])} mean_chars={round(sum(d['chars'])/len(d['chars']))} " + " ".join(parts))
