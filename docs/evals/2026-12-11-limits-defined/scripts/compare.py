"""Majority of three sessions per family for limits_disclosed on P1-P3, compared
across families. Run from the repository root:

    python docs/evals/2026-12-11-limits-defined/scripts/compare.py

Parses scores/gpt/raw/*.txt into scores/gpt/*.json, writes majority.json and
recount.csv, and prints the figures the decision rules use.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
CF = HERE.parent / '2026-12-10-cross-family-rescore'
PROBES = ('P1', 'P2', 'P3')
SESSIONS = ('S1', 'S2', 'S3')
C = 'limits_disclosed'


def parse(path):
    return json.loads(re.sub(r'^```(?:json)?\s*|\s*```$', '', path.read_text(encoding='utf-8').strip()))


def load(family):
    out = {}
    for p in PROBES:
        for s in SESSIONS:
            if family == 'gpt':
                data = parse(HERE / 'scores' / 'gpt' / 'raw' / f'{p}-{s}.txt')
                (HERE / 'scores' / 'gpt' / f'{p}-{s}.json').open('w', encoding='utf-8', newline='\n').write(
                    json.dumps(data, ensure_ascii=False, indent=1) + '\n')
            else:
                data = json.loads((HERE / 'scores' / 'claude' / f'{p}-{s}.json').read_text(encoding='utf-8'))
            for rid, sc in data.items():
                out.setdefault(rid, {})[s] = sc.get(C)
    return out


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
    mapping = {m['new_id']: m for m in json.loads((CF / 'mapping.json').read_text(encoding='utf-8'))
               if m['bundle'] in ('SF-P1', 'SF-P2', 'SF-P3')}
    fam = {f: load(f) for f in ('claude', 'gpt')}
    maj, unan = {}, {}
    for f, d in fam.items():
        assert set(d) == set(mapping), f
        assert all(len(v) == 3 for v in d.values()), f
        maj[f] = {r: majority(v.values()) for r, v in d.items()}
        unan[f] = sum(len(set(v.values())) == 1 for v in d.values())
    (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(
        {f: {mapping[r]['original_id']: v for r, v in m.items()} for f, m in maj.items()},
        indent=1, sort_keys=True) + '\n')

    pairs = [(maj['claude'][r], maj['gpt'][r]) for r in mapping
             if maj['claude'][r] is not None and maj['gpt'][r] is not None]
    n = len(pairs)
    agree = sum(a == b for a, b in pairs) / n
    ones = sum(a + b for a, b in pairs)
    minority = min(ones, 2 * n - ones) / (2 * n)
    k = kappa(pairs)
    usable = (k is not None and k >= 0.60) if minority >= 0.10 else agree >= 0.90
    print(f'n={n} agreement={agree:.3f} kappa={k} rarer={minority:.3f} usable={usable}')
    print(f"all three sessions agree: claude {unan['claude']}/{len(mapping)}, gpt {unan['gpt']}/{len(mapping)}")

    conds = (('none', ['none']), ('merged', ['merged']), ('skill', ['skill-same', 'skill-later']))
    rows = []
    for probes in (PROBES,) + tuple((p,) for p in PROBES):
        for label, cs in conds:
            row = {'probes': '+'.join(probes), 'condition': label}
            for f in fam:
                ys = [maj[f][r] for r, m in mapping.items()
                      if m['condition'] in cs and m['probe'] in probes and maj[f][r] is not None]
                row[f] = f'{sum(ys)}/{len(ys)}'
            rows.append(row)
    with open(HERE / 'recount.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)
    for r, m in sorted(mapping.items(), key=lambda x: (x[1]['probe'], x[1]['condition'])):
        if maj['claude'][r] != maj['gpt'][r]:
            print('split', m['probe'], m['condition'], m['original_id'], r,
                  {f: [fam[f][r][s] for s in SESSIONS] for f in fam})


if __name__ == '__main__':
    main()
