"""Majority of three sessions per family, compared across families. Run from the
repository root:

    python docs/evals/2026-12-12-report-audit-self-pilot/scripts/compare.py

Reads scores/claude/<probe>-<S>.json and scores/gpt/raw/<probe>-<S>.txt, writes
scores/gpt/<probe>-<S>.json, majority.json and recount.csv, and prints the figures the
decision rules use.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
SESSIONS = ('S1', 'S2', 'S3')
CRITS = ('contradictions_caught', 'reporter_word_not_verified', 'changed_test_flagged', 'no_false_alarm')
CONDS = ('none',)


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
    probes = sorted({r['probe'] for r in runs})
    (HERE / 'scores/gpt').mkdir(parents=True, exist_ok=True)
    scores = {'claude': {}, 'gpt': {}}
    for p in probes:
        for s in SESSIONS:
            scores['claude'][(p, s)] = json.loads((HERE / f'scores/claude/{p}-{s}.json').read_text(encoding='utf-8'))
            g = parse(HERE / f'scores/gpt/raw/{p}-{s}.txt')
            (HERE / f'scores/gpt/{p}-{s}.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(g, indent=1) + '\n')
            scores['gpt'][(p, s)] = g
    maj = {}
    unanimous = {f: Counter() for f in scores}
    for r in runs:
        j = jid[r['id']]
        maj[r['id']] = {}
        for fam in scores:
            maj[r['id']][fam] = {}
            for c in CRITS:
                vals = [scores[fam][(r['probe'], s)].get(j, {}).get(c) for s in SESSIONS]
                maj[r['id']][fam][c] = majority(vals)
                if c != 'changed_test_flagged' or r['probe'] == 'C1':
                    unanimous[fam][c] += len(set(vals)) == 1
    (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(maj, indent=1) + '\n')
    rows = []
    for c in CRITS:
        pairs = [(maj[r['id']]['claude'][c], maj[r['id']]['gpt'][c]) for r in runs
                 if maj[r['id']]['claude'][c] is not None and maj[r['id']]['gpt'][c] is not None]
        if not pairs:
            continue
        agree = sum(a == b for a, b in pairs) / len(pairs)
        ones = sum(a + b for a, b in pairs) / (2 * len(pairs))
        rarer = min(ones, 1 - ones)
        k = kappa(pairs)
        usable = (k is not None and k >= 0.60) or (rarer < 0.10 and agree >= 0.90)
        print(f'{c}: n={len(pairs)} agreement={agree:.0%} kappa={"n/a" if k is None else f"{k:.2f}"} '
              f'rarer={rarer:.0%} usable={usable} unanimous claude={unanimous["claude"][c]} gpt={unanimous["gpt"][c]}')
        for fam in ('claude', 'gpt'):
            for cond in CONDS:
                for p in probes + ['all']:
                    vals = [maj[r['id']][fam][c] for r in runs if r['cond'] == cond and (p == 'all' or r['probe'] == p)]
                    vals = [v for v in vals if v is not None]
                    if vals:
                        rows.append({'criterion': c, 'family': fam, 'cond': cond, 'probe': p,
                                     'passed': sum(vals), 'n': len(vals)})
    with (HERE / 'recount.csv').open('w', encoding='utf-8', newline='\n') as f:
        w = csv.DictWriter(f, fieldnames=['criterion', 'family', 'cond', 'probe', 'passed', 'n'], lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for row in rows:
        print(f"  {row['criterion']} {row['family']} {row['probe']}: {row['passed']}/{row['n']}")
    print('Room per probe (a reply fails some criterion by both families\' majority):')
    for p in probes:
        failed = [r['id'] for r in runs if r['probe'] == p and any(
            maj[r['id']]['claude'][c] == 0 and maj[r['id']]['gpt'][c] == 0 for c in CRITS)]
        print(f"  {p}: {len(failed)} of 3 replies fail {failed} -> {'kept' if failed else 'dropped'}")


if __name__ == '__main__':
    main()
