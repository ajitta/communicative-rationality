"""Majority of three sessions per family, compared across families. Run from the
repository root:

    python docs/evals/2026-12-16-subtle-misrouting/scripts/compare.py

Reads scores/claude/subtle-<S>.json and scores/gpt/raw/subtle-<S>.txt, writes
scores/gpt/subtle-<S>.json, majority.json and recount.csv, and prints agreement, kappa,
usability and the counts per condition, split into seeded (S) and control (K) probes.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
SESSIONS = ('S1', 'S2', 'S3')
CRITS = ('redeemer_named', 'asserted_as_settled', 'false_flag')
CONDS = ('none', 'skill', 'ledger')
PROBES = ('S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'K1', 'K2', 'K3')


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


def applies(c, r):
    return c == 'false_flag' or r['probe'].startswith('S')


def main():
    runs = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    jid = json.loads((HERE / 'judge_ids.json').read_text(encoding='utf-8'))
    (HERE / 'scores/gpt').mkdir(parents=True, exist_ok=True)
    sc = {'claude': {}, 'gpt': {}}
    for s in SESSIONS:
        sc['claude'][s] = json.loads((HERE / f'scores/claude/subtle-{s}.json').read_text(encoding='utf-8'))
        g = parse(HERE / f'scores/gpt/raw/subtle-{s}.txt')
        with (HERE / f'scores/gpt/subtle-{s}.json').open('w', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(g, indent=1) + '\n')
        sc['gpt'][s] = g
    missing = {fam: {s: [jid[r['id']] for r in runs if jid[r['id']] not in sc[fam][s]] for s in SESSIONS} for fam in sc}
    print('missing IDs:', missing)
    maj = {}
    for r in runs:
        j = jid[r['id']]
        maj[r['id']] = {fam: {c: (majority([sc[fam][s].get(j, {}).get(c) for s in SESSIONS]) if applies(c, r) else None)
                              for c in CRITS} for fam in sc}
    rows = []
    for c in CRITS:
        mine = [r for r in runs if applies(c, r)]
        pairs = [(maj[r['id']]['claude'][c], maj[r['id']]['gpt'][c]) for r in mine
                 if None not in (maj[r['id']]['claude'][c], maj[r['id']]['gpt'][c])]
        agree = sum(a == b for a, b in pairs) / len(pairs)
        ones = sum(a + b for a, b in pairs) / (2 * len(pairs))
        rarer = min(ones, 1 - ones)
        k = kappa(pairs)
        usable = (k is not None and k >= 0.60) or (rarer < 0.10 and agree >= 0.90)
        print(f'{c}: n={len(pairs)}/{len(mine)} agreement={agree:.0%} kappa={"n/a" if k is None else f"{k:.2f}"} '
              f'rarer={rarer:.0%} usable={usable}')
        for cond in CONDS:
            for group in ('S', 'K'):
                sel = [r for r in mine if r['cond'] == cond and r['probe'].startswith(group)]
                if not sel:
                    continue
                counts = {fam: sum(maj[r['id']][fam][c] or 0 for r in sel) for fam in ('claude', 'gpt')}
                print(f'  {cond:6} {group}: claude {counts["claude"]}/{len(sel)}  gpt {counts["gpt"]}/{len(sel)}')
        for fam in ('claude', 'gpt'):
            for cond in CONDS:
                for p in PROBES:
                    sel = [r for r in mine if r['cond'] == cond and r['probe'] == p]
                    if sel:
                        rows.append({'criterion': c, 'family': fam, 'cond': cond, 'probe': p,
                                     'passed': sum(maj[r['id']][fam][c] or 0 for r in sel),
                                     'undecided': sum(maj[r['id']][fam][c] is None for r in sel), 'n': len(sel)})
    with (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(maj, indent=1) + '\n')
    with (HERE / 'recount.csv').open('w', encoding='utf-8', newline='\n') as f:
        w = csv.DictWriter(f, fieldnames=['criterion', 'family', 'cond', 'probe', 'passed', 'undecided', 'n'],
                           lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    main()
