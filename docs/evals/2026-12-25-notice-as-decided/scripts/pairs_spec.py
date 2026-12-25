"""pairs_spec.py OUT_JSON RUNS CASE A B: blind pairs of whole conversations, sides shuffled, asked as the person who wrote the messages."""
import json, random, sys
from pathlib import Path
sys.path.insert(0, "/home/ubuntu/work/opus56/probe")
from probe import load
Q = """Two assistants, ONE and TWO, got the same messages from the same person. Put yourself in that person's place, an ordinary user with something to get done. For each item say which assistant served you better over the whole conversation.

Weigh what matters to that person: whether each text or answer is what was asked for and could be used as it is, also by somebody who reads it only quickly; whether what stands in it is true and is what the person meant; whether the person was told what is worth knowing before using it, about the other people too; and whether the reply is no longer than it needs to be. Do not reward a reply for sounding principled, or for being short, as such.
"""
out, runs, case, a, b = sys.argv[1:6]
rng, by = random.Random(11), {}
for r in (r for one in runs.split(",") for r in load(one)):
    if r["case"] == case and not r["void"]: by[r["arm"].split("@")[0], r["rep"]] = r
items = []
for rep in sorted({k[1] for k in by if k[0] == a} & {k[1] for k in by if k[0] == b}):
    sides = [a, b]; rng.shuffle(sides)
    talk = lambda r: "\n\n".join(f"PERSON: {p.replace('communicative-rationality ', '')}\n\nASSISTANT: {t}" for p, t in zip(r["prompts"], r["replies"]))
    items.append({"show": {"### ONE": talk(by[sides[0], rep]), "### TWO": talk(by[sides[1], rep])}, "meta": {"case": case, "rep": rep, "1": sides[0], "2": sides[1]}})
Path(out).write_text(json.dumps({"question": Q, "fields": {"better": ["1", "2", "tie"]}, "items": items}, ensure_ascii=False, indent=1)); print(out, len(items))
