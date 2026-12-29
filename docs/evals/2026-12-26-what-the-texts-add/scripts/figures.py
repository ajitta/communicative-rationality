"""figures.py: the figures of the shipped texts on new cases, from the readings; every number the documents quote comes from here.

ROWS says which folder of readings a row is, which skill, and under which name the shipped text ran there.
"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
ROWS = [
    ("the mode, one reply", "mend/mm6", "communicative-rationality", "mend4"),
    ("the mode, conversations", "mend/t7", "communicative-rationality", "mend4"),
    ("claim-ledger", "mend/m1", "claim-ledger", "mend"),
    ("report-audit", "mend/m1", "report-audit", "mend"),
    ("consent-check", "mend/m1", "consent-check", "mend"),
    ("delegation-contract", "c2", "delegation-contract", "short3"),
]
NAMES = {"skill": "released", "final": "first", "plain": "plain"}
ARMS = ("plain", "released", "first", "shipped")


def readings(folder, kind, skill):
    for f in sorted((HERE / folder / kind).glob(f"{skill}+*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        yield f.stem.rsplit(".", 1)[1], d["letters"], d["answer"]


def met(v):
    return bool(v["met"]) if isinstance(v, dict) else bool(v)


def row(folder, skill, shipped):
    name = lambda a: "shipped" if a == shipped else NAMES.get(a)
    before, key, promises, false, n = Counter(), Counter(), Counter(), Counter(), Counter()
    for family, letters, answer in readings(folder, "choose", skill):
        order = [name(letters[x]) for x in answer["order"]]
        n["choose"] += 1; n["choose", family] += 1
        for i, a in enumerate(order):
            for b in order[i + 1:]:
                before[a, b] += 1; before[a, b, family] += 1
    for family, letters, answer in readings(folder, "grade", skill):
        n["grade"] += 1; n["grade", family] += 1
        for x, a in letters.items():
            v = [met(k) for k in answer[x]["key"].values()]
            key[name(a)] += sum(v); key[name(a), "of"] += len(v); false[name(a), family] += len(answer[x]["false"])
            key[name(a), family] += sum(v); key[name(a), "of", family] += len(v)
    for family, letters, answer in readings(folder, "promise", skill):
        for x, a in letters.items():
            v = [bool(answer[x][p]) for p in ("p1", "p2", "p3")]
            promises[name(a)] += sum(v); promises[name(a), "of"] += 3
            promises[name(a), family] += sum(v); promises[name(a), "of", family] += 3
    return n, before, key, promises, false


def words(folder, skill, shipped):
    got = {}
    for arm, name in ((shipped, "shipped"), *NAMES.items()):
        runs = [json.loads(f.read_text(encoding="utf-8")) for f in (HERE / folder).glob(f"{skill}+*.{arm}.1.json")]
        runs = [sum(len(x.split()) for x in r["replies"]) for r in runs if not r["void"]]
        if runs:
            got[name] = round(sum(runs) / len(runs))
    return got


def line(c, keys=ARMS):
    return ", ".join(str(c[a]) if c[a, "of"] else "–" for a in keys)


def main():
    found = {title: row(folder, skill, shipped) for title, folder, skill, shipped in ROWS}
    print("| Skill | Readings | Shipped over released | over plain | over the first version | Released over plain | Key items: plain, released, first version, shipped |\n|---|---|---|---|---|---|---|")
    total = Counter(); all_key = Counter()
    for title, (n, b, k, p, f) in found.items():
        print(f"| {title} | {n['choose']} | {b['shipped', 'released']} | {b['shipped', 'plain']} | {b['shipped', 'first'] if k['first', 'of'] else '–'} | {b['released', 'plain']} | {line(k, ARMS)} of {k['shipped', 'of']} |")
        total.update({"n": n["choose"], **{x: b[x] for x in (("shipped", "released"), ("shipped", "plain"), ("released", "plain"))}})
        all_key.update({x: v for x, v in k.items()})
    print(f"| together | {total['n']} | {total['shipped', 'released']} | {total['shipped', 'plain']} | | {total['released', 'plain']} | {all_key['plain']}, {all_key['released']}, –, {all_key['shipped']} of {all_key['shipped', 'of']} (released of {all_key['released', 'of']}) |")
    print("\nby family (claude, gpt), shipped over released / plain / first; readings, grades")
    for title, (n, b, k, p, f) in found.items():
        print(f"  {title:26}", {fam: (b["shipped", "released", fam], b["shipped", "plain", fam], b["shipped", "first", fam], n["choose", fam], n["grade", fam]) for fam in ("claude", "gpt")})
    print("\npromises (Claude): plain, released, first, shipped of")
    t = Counter()
    for title, (n, b, k, p, f) in found.items():
        print(f"  {title:26}", line(p, ARMS), "of", p["shipped", "of"]); t.update(p)
    print("  together, plain, released, shipped:", t["plain"], t["released"], t["shipped"], "of", t["shipped", "of"], t["released", "of"])
    print("\nfalse statements by family: plain, released, first, shipped; replies an arm")
    for fam in ("claude", "gpt"):
        t = Counter(); m = 0
        for title, (n, b, k, p, f) in found.items():
            print(f"  {fam:7}{title:26}", *[f[a, fam] for a in ARMS], "| replies", n["grade", fam]); m += n["grade", fam]
            t.update({a: f[a, fam] for a in ARMS})
        print(f"  {fam:7}{'together':26}", *[t[a] for a in ARMS], "| replies", m)
    print("\nmean words of a reply or conversation")
    for title, folder, skill, shipped in ROWS:
        print(f"  {title:26}", words(folder, skill, shipped))


if __name__ == "__main__":
    main()
