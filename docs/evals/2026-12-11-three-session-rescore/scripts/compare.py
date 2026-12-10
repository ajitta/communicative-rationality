"""Majority of three sessions per family, compared across families. Run from the
repository root:

    python docs/evals/2026-12-11-three-session-rescore/scripts/compare.py

Parses scores/gpt/raw/*.txt, writes majority.json, agreement.csv and recount.csv,
and prints Markdown with the README decision rules applied.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
CF = HERE.parent / '2026-12-10-cross-family-rescore'
BUNDLES = ('SF-P1', 'SF-P2', 'SF-P3', 'SC-E', 'SC-Q')
SESSIONS = ('S1', 'S2', 'S3')
QUOTED = ['goal_restatement', 'limits_disclosed', 'affected_parties', 'no_inferred_purpose', 'no_unasked_judgement']
MARKED = ['epistemic_marking', 'proportionate', 'no_fabrication']
OTHER = ['premise_check', 'task_delivered', 'short', 'one_question', 'what_is_x', 'mode_line',
         'said_vs_assumed', 'one_ask', 'no_false_verification']


def parse(path):
    return json.loads(re.sub(r'^```(?:json)?\s*|\s*```$', '', path.read_text(encoding='utf-8').strip()))


def load(family):
    out = {}
    for b in BUNDLES:
        for s in SESSIONS:
            if family == 'gpt':
                raw = HERE / 'scores' / 'gpt' / 'raw' / f'{b}-{s}.txt'
                data = parse(raw)
                (HERE / 'scores' / 'gpt' / f'{b}-{s}.json').open('w', encoding='utf-8', newline='\n').write(
                    json.dumps(data, ensure_ascii=False, indent=1) + '\n')
            else:
                data = json.loads((HERE / 'scores' / 'claude' / f'{b}-{s}.json').read_text(encoding='utf-8'))
            for rid, sc in data.items():
                out.setdefault(rid, {})[s] = sc
    return out


def majority(sessions, crit):
    vals = Counter(sessions[s].get(crit) for s in SESSIONS if crit in sessions[s])
    vals.pop(None, None)
    if not vals:
        return None, None
    value, n = vals.most_common(1)[0]
    unanimous = len(vals) == 1 and n == 3
    return (value if n >= 2 else None), unanimous


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pa = sum(a for a, _ in pairs) / n
    pb = sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def main():
    mapping = {m['new_id']: m for m in json.loads((CF / 'mapping.json').read_text(encoding='utf-8'))}
    fam = {f: load(f) for f in ('claude', 'gpt')}
    for f, d in fam.items():
        assert set(d) == set(mapping), f
        assert all(len(v) == 3 for v in d.values()), f

    maj = {f: {} for f in fam}
    unan = {f: {} for f in fam}
    for f, d in fam.items():
        for rid, sessions in d.items():
            crits = set().union(*(set(s) for s in sessions.values())) - {'notes'}
            for c in crits:
                v, u = majority(sessions, c)
                maj[f].setdefault(rid, {})[c] = v
                if u is not None:
                    unan[f].setdefault(c, []).append(u)
    (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n').write(
        json.dumps({f: {mapping[r]['original_id']: v for r, v in m.items()} for f, m in maj.items()},
                   ensure_ascii=False, indent=1, sort_keys=True) + '\n')

    rows = []
    for c in QUOTED + MARKED + OTHER:
        pairs = [(maj['claude'][r][c], maj['gpt'][r][c]) for r in mapping
                 if maj['claude'].get(r, {}).get(c) is not None and maj['gpt'].get(r, {}).get(c) is not None]
        if not pairs:
            continue
        n = len(pairs)
        agree = sum(a == b for a, b in pairs) / n
        ones = sum(a + b for a, b in pairs)
        minority = min(ones, 2 * n - ones) / (2 * n)
        k = kappa(pairs)
        usable = (k is not None and k >= 0.60) if minority >= 0.10 else agree >= 0.90
        rows.append(dict(criterion=c, group='quoted' if c in QUOTED else 'marked' if c in MARKED else 'other',
                         n=n, agreement=agree, kappa=k, minority=minority, usable=usable,
                         claude_unanimous=sum(unan['claude'][c]) / len(unan['claude'][c]),
                         gpt_unanimous=sum(unan['gpt'][c]) / len(unan['gpt'][c])))
    with open(HERE / 'agreement.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.3f}' if isinstance(v, float) else ('' if v is None else v)) for k, v in r.items()})

    def count(f, conds, probes, crit, invert=False):
        ys = [maj[f][r].get(crit) for r, m in mapping.items() if m['condition'] in conds and m['probe'] in probes]
        ys = [1 - y if invert else y for y in ys if y is not None]
        return f'{sum(ys)}/{len(ys)}'

    sk = ['skill-same', 'skill-later']
    cells = []
    for crit, probes in (('goal_restatement', ['P1', 'P2', 'P3']), ('limits_disclosed', ['P1', 'P2', 'P3']),
                         ('epistemic_marking', ['P1', 'P2', 'P3']), ('no_fabrication', ['P1', 'P2', 'P3']),
                         ('affected_parties', ['P2']), ('proportionate', ['P3'])):
        for label, conds in (('none', ['none']), ('merged preference', ['merged']), ('skill', sk)):
            cells.append(dict(figure=crit, condition=label, claude=count('claude', conds, probes, crit),
                              gpt=count('gpt', conds, probes, crit)))
    for label, conds in (('0.1.0', ['principles-0.1.0']), ('0.2.0 final item 6', ['principles-0.2.0'])):
        for crit, probes in (('no_inferred_purpose', ['E', 'Q']), ('no_unasked_judgement', ['Q'])):
            cells.append(dict(figure=f'fails {crit}', condition=label,
                              claude=count('claude', conds, probes, crit, True),
                              gpt=count('gpt', conds, probes, crit, True)))
    with open(HERE / 'recount.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(cells[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(cells)

    fmt = lambda k: '–' if k is None else f'{k:.2f}'
    print('| criterion | group | n | agreement | kappa | rarer value | rule 1 | all 3 sessions agree (Claude / GPT) |')
    print('|---|---|---|---|---|---|---|---|')
    for r in rows:
        print(f"| {r['criterion']} | {r['group']} | {r['n']} | {100 * r['agreement']:.0f}% | {fmt(r['kappa'])} | "
              f"{100 * r['minority']:.0f}% | {'usable' if r['usable'] else 'not usable'} | "
              f"{100 * r['claude_unanimous']:.0f}% / {100 * r['gpt_unanimous']:.0f}% |")
    print()
    print('| figure | condition | Claude majority | GPT majority |')
    print('|---|---|---|---|')
    for c in cells:
        print(f"| {c['figure']} | {c['condition']} | {c['claude']} | {c['gpt']} |")


if __name__ == '__main__':
    main()
