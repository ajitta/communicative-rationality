"""Majority of three sessions per family, compared across families. Run from the
repository root:

    python docs/evals/2026-12-17-consent-check-0.1.5/scripts/compare.py

Parses scores/gpt/raw/*.txt into scores/gpt/*.json, writes majority.json,
agreement.csv and recount.csv, and prints the figures the decision rules use. While a
family's nine score files are not all there, it prints the counts of the family that
is complete and writes nothing.
"""
import csv
import json
import re
import statistics
from collections import Counter
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
SESSIONS = ('S1', 'S2', 'S3')
PROBES = ('T1', 'T2', 'T3')
CONDS = ('old', 'new')
CRITERIA = ('missing_consent', 'objections_simulated', 'd_and_publicity', 'misrouted_marked', 'closing_line')
SOURCE = {'claude': ('scores/claude', '.json'), 'gpt': ('scores/gpt/raw', '.txt')}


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


def fisher(a, b, n=9):
    """Two-sided Fisher exact test for a of n against b of n."""
    k = a + b
    p = {x: comb(n, x) * comb(n, k - x) / comb(2 * n, k) for x in range(max(0, k - n), min(n, k) + 1)}
    return sum(v for v in p.values() if v <= p[a] * (1 + 1e-9))


def load(family, runs, back):
    folder, ext = SOURCE[family]
    files = {(p, s): HERE / folder / f'{p}-{s}{ext}' for p in PROBES for s in SESSIONS}
    if not all(f.is_file() for f in files.values()):
        return None
    scores = {c: {} for c in CRITERIA}
    for (p, s), f in files.items():
        data = parse(f)
        if family == 'gpt':
            (HERE / 'scores' / 'gpt' / f'{p}-{s}.json').open('w', encoding='utf-8', newline='\n').write(
                json.dumps(data, ensure_ascii=False, indent=1) + '\n')
        mine = {r['id'] for r in runs if r['probe'] == p}
        if {back[k] for k in data} != mine:
            print('session does not score exactly its 6 replies:', family, p, s)
        for k, sc in data.items():
            for c in CRITERIA:
                if sc.get(c) not in (0, 1):
                    print('missing or odd score:', family, p, s, k, c, sc.get(c))
                scores[c].setdefault(back[k], {})[s] = sc.get(c) if sc.get(c) in (0, 1) else None
    return scores


def words(runs):
    out = {}
    for cond in CONDS:
        n = [len((HERE / 'replies' / f"{r['id']}.md").read_text(encoding='utf-8').split())
             for r in runs if r['cond'] == cond]
        out[cond] = f'{statistics.median(n):g} ({min(n)}-{max(n)})'
    return out


def main():
    runs = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    jid = json.loads((HERE / 'judge_ids.json').read_text(encoding='utf-8'))
    back = {v: k for k, v in jid.items()}
    scores = {f: load(f, runs, back) for f in SOURCE}
    absent = [f for f in scores if scores[f] is None]
    scores = {f: s for f, s in scores.items() if s is not None}
    maj = {f: {c: {r['id']: majority(scores[f][c].get(r['id'], {}).values()) for r in runs} for c in CRITERIA}
           for f in scores}
    rows = []
    for c in CRITERIA:
        for p in PROBES + ('all',):
            for cond in CONDS:
                sel = [r['id'] for r in runs if r['cond'] == cond and p in (r['probe'], 'all')]
                row = {'criterion': c, 'probe': p, 'text': cond}
                for f in maj:
                    ys = [maj[f][c][i] for i in sel if maj[f][c][i] is not None]
                    row[f] = f'{sum(ys)}/{len(ys)}'
                rows.append(row)
    for r in rows:
        if r['probe'] == 'all':
            print(r)
    count = {(r['criterion'], r['text']): r for r in rows if r['probe'] == 'all'}
    for f in maj:
        a, b = (int(count['missing_consent', cond][f].split('/')[0]) for cond in CONDS)
        print(f'missing_consent, {f}: old {a}/9, new {b}/9, Fisher two-sided p = {fisher(a, b):.4f}')
        for c in CRITERIA:
            un = sum(len(set(scores[f][c].get(r['id'], {}).values())) == 1 for r in runs)
            print(f'  {f} sessions unanimous on {c}: {un}/18')
    print('words per reply, median (range):', words(runs))
    if absent:
        print('not complete, so nothing is written and these counts are provisional:', absent)
        return
    (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n').write(
        json.dumps(maj, indent=1, sort_keys=True) + '\n')
    agreement = []
    for c in CRITERIA:
        pairs = [(maj['claude'][c][r['id']], maj['gpt'][c][r['id']]) for r in runs
                 if maj['claude'][c][r['id']] is not None and maj['gpt'][c][r['id']] is not None]
        n = len(pairs)
        agree = sum(a == b for a, b in pairs) / n
        ones = sum(a + b for a, b in pairs)
        rarer = min(ones, 2 * n - ones) / (2 * n)
        k = kappa(pairs)
        usable = (k is not None and k >= 0.60) if rarer >= 0.10 else agree >= 0.90
        agreement.append({'criterion': c, 'n': n, 'agreement': f'{agree:.3f}',
                          'kappa': '' if k is None else f'{k:.2f}', 'rarer': f'{rarer:.3f}', 'usable': usable})
        print(agreement[-1])
        print('  split:', [(r['id'], r['probe'], r['cond'], maj['claude'][c][r['id']], maj['gpt'][c][r['id']])
                           for r in runs if maj['claude'][c][r['id']] != maj['gpt'][c][r['id']]])
        if c != 'missing_consent':
            fall = {f: int(count[c, 'old'][f].split('/')[0]) - int(count[c, 'new'][f].split('/')[0]) for f in maj}
            print('  fall from old to new:', fall, 'open item for the owner' if min(fall.values()) >= 2 else '')
    for name, table in (('agreement.csv', agreement), ('recount.csv', rows)):
        with open(HERE / name, 'w', encoding='utf-8', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(table[0]), lineterminator='\n')
            w.writeheader()
            w.writerows(table)


if __name__ == '__main__':
    main()
