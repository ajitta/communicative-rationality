"""Majority of three sessions per family, compared across families. Run from the
repository root:

    python docs/evals/2026-12-12-claim-routing-macros/scripts/compare.py

Reads scores/claude/<skill>-<S>.json and scores/gpt/raw/<skill>-<S>.txt, writes
scores/gpt/<skill>-<S>.json, majority.json and recount.csv, and prints agreement,
kappa, usability and the count per criterion.
"""
import csv
import importlib.util
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location('macro_bundles', HERE / 'scripts' / 'build_bundles.py')
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)
SESSIONS = ('S1', 'S2', 'S3')


def parse(path):
    return json.loads(re.sub(r'^```(?:json)?\s*|\s*```$', '', path.read_text(encoding='utf-8').strip()))


def majority(vals):
    c = Counter(v for v in vals if v is not None)
    if not c:
        return None
    v, n = c.most_common(1)[0]
    return v if n >= 2 else None


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pa = sum(a for a, _ in pairs) / n
    pb = sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def main():
    runs = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    jid = json.loads((HERE / 'judge_ids.json').read_text(encoding='utf-8'))
    (HERE / 'scores/gpt').mkdir(parents=True, exist_ok=True)
    maj, rows = {}, []
    for skill, crits in B.CRITERIA.items():
        sc = {'claude': {}, 'gpt': {}}
        for s in SESSIONS:
            sc['claude'][s] = json.loads((HERE / f'scores/claude/{skill}-{s}.json').read_text(encoding='utf-8'))
            g = parse(HERE / f'scores/gpt/raw/{skill}-{s}.txt')
            (HERE / f'scores/gpt/{skill}-{s}.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(g, indent=1) + '\n')
            sc['gpt'][s] = g
        mine = [r for r in runs if r['skill'] == skill]
        for r in mine:
            j = jid[r['id']]
            maj[r['id']] = {fam: {c: majority([sc[fam][s].get(j, {}).get(c) for s in SESSIONS]) for c in crits} for fam in sc}
        for c in crits:
            pairs = [(maj[r['id']]['claude'][c], maj[r['id']]['gpt'][c]) for r in mine
                     if None not in (maj[r['id']]['claude'][c], maj[r['id']]['gpt'][c])]
            agree = sum(a == b for a, b in pairs) / len(pairs)
            ones = sum(a + b for a, b in pairs) / (2 * len(pairs))
            rarer = min(ones, 1 - ones)
            k = kappa(pairs)
            usable = (k is not None and k >= 0.60) or (rarer < 0.10 and agree >= 0.90)
            counts = {fam: sum(maj[r['id']][fam][c] or 0 for r in mine) for fam in ('claude', 'gpt')}
            print(f'{skill} {c}: n={len(pairs)} agreement={agree:.0%} kappa={"n/a" if k is None else f"{k:.2f}"} '
                  f'rarer={rarer:.0%} usable={usable} claude={counts["claude"]}/9 gpt={counts["gpt"]}/9')
            for fam in ('claude', 'gpt'):
                for p in sorted({r['probe'] for r in mine}):
                    vals = [maj[r['id']][fam][c] for r in mine if r['probe'] == p]
                    rows.append({'skill': skill, 'criterion': c, 'family': fam, 'probe': p,
                                 'passed': sum(v or 0 for v in vals), 'n': len(vals)})
    (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(maj, indent=1) + '\n')
    with (HERE / 'recount.csv').open('w', encoding='utf-8', newline='\n') as f:
        w = csv.DictWriter(f, fieldnames=['skill', 'criterion', 'family', 'probe', 'passed', 'n'], lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    main()
