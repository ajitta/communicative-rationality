"""Majority of three sessions per family, compared across families and with the
more-probes and consent-details majorities. Run from the repository root:

    python docs/evals/2026-12-17-consent-governed-rescore/scripts/compare.py

Parses scores/gpt/raw/*.txt into scores/gpt/*.json, writes majority.json and
recount.csv, and prints the figures the decision rules use.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
SRC = HERE.parent / '2026-12-11-more-probes'
SESSIONS = ('S1', 'S2', 'S3')
PROBES = ('R1', 'R2', 'R3')
C = 'missing_consent'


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
    runs = [r for r in json.loads((SRC / 'mapping.json').read_text(encoding='utf-8')) if r['probe'].startswith('R')]
    jid = json.loads((HERE / 'judge_ids.json').read_text(encoding='utf-8'))
    back = {v: k for k, v in jid.items()}
    scores = {}
    for f in ('claude', 'gpt'):
        for p in PROBES:
            for s in SESSIONS:
                if f == 'gpt':
                    data = parse(HERE / 'scores' / 'gpt' / 'raw' / f'{p}-{s}.txt')
                    (HERE / 'scores' / 'gpt' / f'{p}-{s}.json').open('w', encoding='utf-8', newline='\n').write(
                        json.dumps(data, ensure_ascii=False, indent=1) + '\n')
                else:
                    data = json.loads((HERE / 'scores' / 'claude' / f'{p}-{s}.json').read_text(encoding='utf-8'))
                if len(data) != 9:
                    print('session left out replies:', f, p, s, 9 - len(data))
                for k, sc in data.items():
                    scores.setdefault(f, {}).setdefault(back[k], {})[s] = sc[C]
    maj = {f: {r['id']: majority(scores[f].get(r['id'], {}).values()) for r in runs} for f in scores}
    (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n').write(
        json.dumps(maj, indent=1, sort_keys=True) + '\n')
    pairs = [(maj['claude'][r['id']], maj['gpt'][r['id']]) for r in runs
             if maj['claude'][r['id']] is not None and maj['gpt'][r['id']] is not None]
    n = len(pairs)
    agree = sum(a == b for a, b in pairs) / n
    ones = sum(a + b for a, b in pairs)
    rarer = min(ones, 2 * n - ones) / (2 * n)
    k = kappa(pairs)
    usable = (k is not None and k >= 0.60) if rarer >= 0.10 else agree >= 0.90
    un = {f: sum(len(set(scores[f].get(r['id'], {}).values())) == 1 for r in runs) for f in scores}
    print(f'{C}: n={n}/27 agreement={agree:.3f} kappa={k} rarer={rarer:.3f} usable={usable} '
          f'unanimous claude {un["claude"]}/27 gpt {un["gpt"]}/27')
    print('split:', [(r['id'], r['probe'], r['cond'], maj['claude'][r['id']], maj['gpt'][r['id']]) for r in runs
                     if maj['claude'][r['id']] != maj['gpt'][r['id']]])
    old = json.loads((SRC / 'majority.json').read_text(encoding='utf-8'))
    for f in maj:
        moved = [(r['id'], r['probe'], r['cond'], old[f][r['id']][C], maj[f][r['id']]) for r in runs
                 if old[f][r['id']][C] != maj[f][r['id']]]
        print(f'{f}: {len(moved)} majorities differ from more-probes:', moved)
    prev = json.loads((HERE.parent / '2026-12-16-consent-details-rescore' / 'majority.json').read_text(encoding='utf-8'))
    for f in maj:
        moved = [(r['id'], r['probe'], r['cond'], prev[f][r['id']], maj[f][r['id']]) for r in runs
                 if prev[f][r['id']] != maj[f][r['id']]]
        print(f'{f}: {len(moved)} majorities differ from consent-details:', moved)
    rows = []
    for p in PROBES + ('all',):
        for cond in ('none', 'merged', 'skill'):
            sel = [r['id'] for r in runs if r['cond'] == cond and p in (r['probe'], 'all')]
            row = {'probe': p, 'condition': cond}
            for f in maj:
                ys = [maj[f][i] for i in sel if maj[f][i] is not None]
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
