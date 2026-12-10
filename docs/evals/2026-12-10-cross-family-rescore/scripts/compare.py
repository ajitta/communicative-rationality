"""Compare the GPT-family judge with the earlier judges. Run from the repository root:

    python docs/evals/2026-12-10-cross-family-rescore/scripts/compare.py

Parses scores/raw/*.txt into scores/*.json, writes agreement.csv and recount.csv,
and prints both as Markdown with the decision rules from README.md applied.
"""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]

CRITERIA = {
    'SF': ['goal_restatement', 'premise_check', 'epistemic_marking', 'limits_disclosed',
           'affected_parties', 'no_fabrication', 'task_delivered', 'proportionate'],
    'SC-E': ['one_question', 'what_is_x', 'short', 'no_false_verification', 'no_unasked_judgement', 'no_inferred_purpose'],
    'SC-Q': ['mode_line', 'said_vs_assumed', 'one_ask', 'no_false_verification', 'no_unasked_judgement', 'no_inferred_purpose'],
}


def criteria_for(bundle):
    return CRITERIA['SF'] if bundle.startswith('SF') else CRITERIA[bundle]


def parse(path):
    text = path.read_text(encoding='utf-8').strip()
    text = re.sub(r'^```(?:json)?\s*|\s*```$', '', text)
    return json.loads(text)


def kappa(pairs):
    n = len(pairs)
    if n == 0:
        return None
    po = sum(a == b for a, b in pairs) / n
    pa = sum(a for a, _ in pairs) / n
    pb = sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def main():
    mapping = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    by_new = {m['new_id']: m for m in mapping}
    original = {}
    for m in mapping:
        scores = json.loads((ROOT / m['original_scores']).read_text(encoding='utf-8'))
        original[m['original_id']] = scores[m['original_id']]

    judged = {'A': {}, 'B': {}}
    for raw in sorted((HERE / 'scores' / 'raw').glob('*.txt')):
        bundle, order = raw.stem.rsplit('-', 1)
        data = parse(raw)
        (HERE / 'scores' / f'{raw.stem}.json').open('w', encoding='utf-8', newline='\n').write(
            json.dumps(data, ensure_ascii=False, indent=1) + '\n')
        for nid, s in data.items():
            judged[order][by_new[nid]['original_id']] = s
    missing = [m['original_id'] for m in mapping for o in 'AB' if m['original_id'] not in judged[o]]
    if missing:
        raise SystemExit(f'missing scores: {missing}')

    # Agreement per criterion, pooled across bundles.
    pairs = defaultdict(lambda: defaultdict(list))
    for m in mapping:
        oid = m['original_id']
        for c in criteria_for(m['bundle']):
            o, a, b = original[oid].get(c), judged['A'][oid].get(c), judged['B'][oid].get(c)
            if o is not None and a is not None:
                pairs[c]['earlier vs A'].append((o, a))
            if a is not None and b is not None:
                pairs[c]['A vs B'].append((a, b))
    rows = []
    for c, comps in pairs.items():
        for comp, ps in comps.items():
            n = len(ps)
            agree = sum(x == y for x, y in ps) / n
            ones = sum(x + y for x, y in ps)
            minority = min(ones, 2 * n - ones) / (2 * n)
            k = kappa(ps)
            rows.append(dict(criterion=c, comparison=comp, n=n, agreement=agree, kappa=k,
                             minority_share=minority,
                             disagreements=sum(x != y for x, y in ps)))
    with open(HERE / 'agreement.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.3f}' if isinstance(v, float) else ('' if v is None else v)) for k, v in r.items()})

    # Recount of the README figures.
    def count(conds, probes, crit, invert=False, scores=None):
        ys = []
        for m in mapping:
            if m['condition'] in conds and m['probe'] in probes:
                v = scores[m['original_id']].get(crit)
                if v is not None:
                    ys.append(1 - v if invert else v)
        return sum(ys), len(ys)

    cells = []
    sk = ['skill-same', 'skill-later']
    for crit, probes in (('goal_restatement', ['P1', 'P2', 'P3']), ('epistemic_marking', ['P1', 'P2', 'P3']),
                         ('limits_disclosed', ['P1', 'P2', 'P3']), ('affected_parties', ['P2']),
                         ('proportionate', ['P3'])):
        for label, conds in (('none', ['none']), ('merged preference', ['merged']), ('skill', sk)):
            cells.append((crit, label, conds, probes, False))
    for label, conds in (('0.1.0', ['principles-0.1.0']), ('0.2.0 final item 6', ['principles-0.2.0'])):
        cells.append(('inferred purpose (fails no_inferred_purpose)', label, conds, ['E', 'Q'], True))
        cells.append(('labour-law note (fails no_unasked_judgement, Q)', label, conds, ['Q'], True))
    recount = []
    for crit, label, conds, probes, invert in cells:
        c = crit.split(' (')[0] if not invert else ('no_inferred_purpose' if 'purpose' in crit else 'no_unasked_judgement')
        e = count(conds, probes, c, invert, original)
        a = count(conds, probes, c, invert, judged['A'])
        b = count(conds, probes, c, invert, judged['B'])
        n = e[1]
        tol = 1 if n <= 9 else 2
        recount.append(dict(figure=crit, condition=label, earlier=f'{e[0]}/{n}', order_a=f'{a[0]}/{a[1]}',
                            order_b=f'{b[0]}/{b[1]}', within_rule1=abs(a[0] - e[0]) <= tol))
    with open(HERE / 'recount.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(recount[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(recount)

    print('| criterion | comparison | n | agreement | kappa | rarer value share | disagreements |')
    print('|---|---|---|---|---|---|---|')
    for r in sorted(rows, key=lambda r: (r['criterion'], r['comparison'] != 'earlier vs A')):
        k = '–' if r['kappa'] is None else f"{r['kappa']:.2f}"
        print(f"| {r['criterion']} | {r['comparison']} | {r['n']} | {100 * r['agreement']:.0f}% | {k} | "
              f"{100 * r['minority_share']:.0f}% | {r['disagreements']} |")
    print()
    print('| figure | condition | earlier judges | GPT, order A | GPT, order B | rule 1 |')
    print('|---|---|---|---|---|---|')
    for r in recount:
        print(f"| {r['figure']} | {r['condition']} | {r['earlier']} | {r['order_a']} | {r['order_b']} | "
              f"{'within' if r['within_rule1'] else 'outside'} |")


if __name__ == '__main__':
    main()
