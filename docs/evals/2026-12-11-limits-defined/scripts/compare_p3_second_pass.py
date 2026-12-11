"""Combine P1 and P2 from the first pass with P3 from the second pass, and compare
the families. Run from the repository root after compare.py:

    python docs/evals/2026-12-11-limits-defined/scripts/compare_p3_second_pass.py

Parses p3-second-pass/scores/gpt/raw/*.txt, writes p3-second-pass/majority.json and
p3-second-pass/recount.csv, and prints the figures the decision rules use.
"""
import csv
import json
from pathlib import Path

from compare import CF, SESSIONS, C, parse, majority, kappa

HERE = Path(__file__).resolve().parents[1]
P3 = HERE / 'p3-second-pass'


def load(base, family, probes):
    out = {}
    for p in probes:
        for s in SESSIONS:
            if family == 'gpt':
                data = parse(base / 'scores' / 'gpt' / 'raw' / f'{p}-{s}.txt')
                (base / 'scores' / 'gpt' / f'{p}-{s}.json').open('w', encoding='utf-8', newline='\n').write(
                    json.dumps(data, ensure_ascii=False, indent=1) + '\n')
            else:
                data = json.loads((base / 'scores' / 'claude' / f'{p}-{s}.json').read_text(encoding='utf-8'))
            for rid, sc in data.items():
                out.setdefault(rid, {})[s] = sc.get(C)
    return out


def rule(pairs):
    n = len(pairs)
    agree = sum(a == b for a, b in pairs) / n
    ones = sum(a + b for a, b in pairs)
    minority = min(ones, 2 * n - ones) / (2 * n)
    k = kappa(pairs)
    usable = (k is not None and k >= 0.60) if minority >= 0.10 else agree >= 0.90
    return n, agree, k, minority, usable


def main():
    mapping = {m['new_id']: m for m in json.loads((CF / 'mapping.json').read_text(encoding='utf-8'))
               if m['bundle'] in ('SF-P1', 'SF-P2', 'SF-P3')}
    maj, unan = {}, {}
    for f in ('claude', 'gpt'):
        first = load(HERE, f, ('P1', 'P2'))
        second = load(P3, f, ('P3',))
        d = {**first, **second}
        assert set(d) == set(mapping), f
        assert all(len(v) == 3 for v in d.values()), f
        maj[f] = {r: majority(v.values()) for r, v in d.items()}
        unan[f] = sum(len(set(v.values())) == 1 for v in second.values())
    (P3 / 'majority.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(
        {f: {mapping[r]['original_id']: v for r, v in m.items()} for f, m in maj.items()},
        indent=1, sort_keys=True) + '\n')
    for label, probes in (('combined', ('P1', 'P2', 'P3')), ('P3 alone', ('P3',))):
        pairs = [(maj['claude'][r], maj['gpt'][r]) for r, m in mapping.items() if m['probe'] in probes
                 and maj['claude'][r] is not None and maj['gpt'][r] is not None]
        n, agree, k, minority, usable = rule(pairs)
        print(f'{label}: n={n} agreement={agree:.3f} kappa={k} rarer={minority:.3f} usable={usable}')
    print(f"P3, all three sessions agree: claude {unan['claude']}/12, gpt {unan['gpt']}/12")
    rows = []
    for probes in (('P1', 'P2', 'P3'), ('P3',)):
        for label, cs in (('none', ['none']), ('merged', ['merged']), ('skill', ['skill-same', 'skill-later'])):
            row = {'probes': '+'.join(probes), 'condition': label}
            for f in maj:
                ys = [maj[f][r] for r, m in mapping.items()
                      if m['condition'] in cs and m['probe'] in probes and maj[f][r] is not None]
                row[f] = f'{sum(ys)}/{len(ys)}'
            rows.append(row)
    with open(P3 / 'recount.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)
    for r, m in sorted(mapping.items(), key=lambda x: x[1]['condition']):
        if m['probe'] == 'P3':
            print(m['condition'], m['original_id'], {f: maj[f][r] for f in maj})


if __name__ == '__main__':
    main()
