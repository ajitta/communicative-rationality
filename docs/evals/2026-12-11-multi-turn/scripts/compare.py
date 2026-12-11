"""Majority of three sessions per family, compared across families. Run from the
repository root:

    python docs/evals/<this record>/scripts/compare.py

Parses scores/gpt/raw/*.txt into scores/gpt/*.json, writes majority.json and
recount.csv, and prints the figures the decision rules use.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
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
    back = {v: k for k, v in jid.items()}
    probes = sorted({r['probe'] for r in runs})
    scores = {}
    for f in ('claude', 'gpt'):
        for p in probes:
            for s in SESSIONS:
                if f == 'gpt':
                    data = parse(HERE / 'scores' / 'gpt' / 'raw' / f'{p}-{s}.txt')
                    (HERE / 'scores' / 'gpt' / f'{p}-{s}.json').open('w', encoding='utf-8', newline='\n').write(
                        json.dumps(data, ensure_ascii=False, indent=1) + '\n')
                else:
                    data = json.loads((HERE / 'scores' / 'claude' / f'{p}-{s}.json').read_text(encoding='utf-8'))
                assert len(data) == 9, (f, p, s)
                for k, sc in data.items():
                    for c, v in sc.items():
                        if c != 'notes':
                            scores.setdefault(f, {}).setdefault(back[k], {}).setdefault(c, {})[s] = v
    maj = {f: {r: {c: majority(v.values()) for c, v in cs.items()} for r, cs in d.items()} for f, d in scores.items()}
    (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n').write(
        json.dumps(maj, indent=1, sort_keys=True) + '\n')
    crits = sorted({c for d in scores.values() for cs in d.values() for c in cs})
    groups = sorted({r['probe'][0] for r in runs})
    for c in crits:
        for g in groups:
            ids = [r['id'] for r in runs if r['probe'][0] == g and c in scores['claude'].get(r['id'], {})]
            pairs = [(maj['claude'][i][c], maj['gpt'][i][c]) for i in ids
                     if maj['claude'][i].get(c) is not None and maj['gpt'][i].get(c) is not None]
            if not pairs:
                continue
            n = len(pairs)
            agree = sum(a == b for a, b in pairs) / n
            ones = sum(a + b for a, b in pairs)
            minority = min(ones, 2 * n - ones) / (2 * n)
            k = kappa(pairs)
            usable = (k is not None and k >= 0.60) if minority >= 0.10 else agree >= 0.90
            un = {f: sum(len(set(scores[f][i][c].values())) == 1 for i in ids) for f in scores}
            print(f'{c} [{g}]: n={n} agreement={agree:.3f} kappa={k} rarer={minority:.3f} usable={usable} '
                  f'unanimous claude {un["claude"]}/{len(ids)} gpt {un["gpt"]}/{len(ids)}')
    rows = []
    for c in crits:
        for p in probes + [g + '*' for g in groups]:
            for cond in sorted({r['cond'] for r in runs}):
                sel = [r['id'] for r in runs if r['cond'] == cond and (r['probe'] == p or r['probe'][0] + '*' == p)
                       and c in scores['claude'].get(r['id'], {})]
                if not sel:
                    continue
                row = {'criterion': c, 'probe': p, 'condition': cond}
                for f in maj:
                    ys = [maj[f][i][c] for i in sel if maj[f][i][c] is not None]
                    row[f] = f'{sum(ys)}/{len(ys)}'
                rows.append(row)
    with open(HERE / 'recount.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == '__main__':
    main()
