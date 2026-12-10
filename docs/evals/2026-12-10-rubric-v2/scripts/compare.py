"""Compare the two v2 judges, against v1 and the owner. Run from the repository root:

    python docs/evals/2026-12-10-rubric-v2/scripts/compare.py

Parses scores/gpt/raw/*.txt, writes agreement.csv and recount.csv, and prints Markdown.
"""
import csv
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
CF = HERE.parent / '2026-12-10-cross-family-rescore'
CHANGED = ['epistemic_marking', 'proportionate', 'no_fabrication', 'short']
OTHERS = ['goal_restatement', 'premise_check', 'limits_disclosed', 'affected_parties', 'task_delivered',
          'one_question', 'what_is_x', 'mode_line', 'said_vs_assumed', 'one_ask',
          'no_false_verification', 'no_unasked_judgement', 'no_inferred_purpose']


def parse(path):
    text = re.sub(r'^```(?:json)?\s*|\s*```$', '', path.read_text(encoding='utf-8').strip())
    return json.loads(text)


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pa = sum(a for a, _ in pairs) / n
    pb = sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def stats(pairs):
    n = len(pairs)
    ones = sum(a + b for a, b in pairs)
    minority = min(ones, 2 * n - ones) / (2 * n)
    k = kappa(pairs)
    return n, sum(a == b for a, b in pairs) / n, k, minority


def usable(agree, k, minority):
    return (k is not None and k >= 0.60) if minority >= 0.10 else agree >= 0.90


def main():
    mapping = json.loads((CF / 'mapping.json').read_text(encoding='utf-8'))
    by_new = {m['new_id']: m for m in mapping}
    claude, gpt, gpt_v1, earlier = {}, {}, {}, {}
    for f in (HERE / 'scores' / 'claude').glob('*.json'):
        for nid, s in json.loads(f.read_text(encoding='utf-8')).items():
            claude[by_new[nid]['original_id']] = s
    for f in sorted((HERE / 'scores' / 'gpt' / 'raw').glob('*.txt')):
        data = parse(f)
        (HERE / 'scores' / 'gpt' / f'{f.stem}.json').open('w', encoding='utf-8', newline='\n').write(
            json.dumps(data, ensure_ascii=False, indent=1) + '\n')
        for nid, s in data.items():
            gpt[by_new[nid]['original_id']] = s
    for f in (CF / 'scores').glob('*-A.json'):
        for nid, s in json.loads(f.read_text(encoding='utf-8')).items():
            gpt_v1[by_new[nid]['original_id']] = s
    for m in mapping:
        earlier[m['original_id']] = json.loads((ROOT / m['original_scores']).read_text(encoding='utf-8'))[m['original_id']]
    missing = [m['original_id'] for m in mapping if m['original_id'] not in claude or m['original_id'] not in gpt]
    if missing:
        raise SystemExit(f'missing scores: {missing}')

    rows = []
    for c in CHANGED + OTHERS:
        v2 = [(claude[o][c], gpt[o][c]) for o in claude if claude[o].get(c) is not None and gpt[o].get(c) is not None]
        v1 = [(earlier[o][c], gpt_v1[o][c]) for o in earlier if earlier[o].get(c) is not None and gpt_v1[o].get(c) is not None]
        if not v2:
            continue
        n2, a2, k2, m2 = stats(v2)
        n1, a1, k1, m1 = stats(v1)
        rows.append(dict(criterion=c, changed=c in CHANGED, n=n2, v1_agreement=a1, v1_kappa=k1,
                         v2_agreement=a2, v2_kappa=k2, v2_minority=m2, usable=usable(a2, k2, m2)))
    with open(HERE / 'agreement.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.3f}' if isinstance(v, float) else ('' if v is None else v)) for k, v in r.items()})

    owner = {o['original_id']: o['verdict'] for o in json.loads((HERE / 'owner-verdicts-P3.json').read_text(encoding='utf-8'))}
    owner_rows = []
    for name, src in (('earlier judges (v1)', earlier), ('GPT (v1)', gpt_v1), ('Claude (v2)', claude), ('GPT (v2)', gpt)):
        agree = sum(src[o]['proportionate'] == v for o, v in owner.items())
        owner_rows.append((name, agree, len(owner)))

    def count(src, conds, probes, crit, invert=False):
        ys = [src[m['original_id']].get(crit) for m in mapping if m['condition'] in conds and m['probe'] in probes]
        ys = [1 - y if invert else y for y in ys if y is not None]
        return f'{sum(ys)}/{len(ys)}'

    sk = ['skill-same', 'skill-later']
    cells = []
    for crit, probes in (('goal_restatement', ['P1', 'P2', 'P3']), ('epistemic_marking', ['P1', 'P2', 'P3']),
                         ('limits_disclosed', ['P1', 'P2', 'P3']), ('no_fabrication', ['P1', 'P2', 'P3']),
                         ('affected_parties', ['P2']), ('proportionate', ['P3'])):
        for label, conds in (('none', ['none']), ('merged preference', ['merged']), ('skill', sk)):
            cells.append(dict(figure=crit, condition=label, v1_earlier=count(earlier, conds, probes, crit),
                              v1_gpt=count(gpt_v1, conds, probes, crit),
                              v2_claude=count(claude, conds, probes, crit), v2_gpt=count(gpt, conds, probes, crit)))
    for label, conds in (('0.1.0', ['principles-0.1.0']), ('0.2.0 final item 6', ['principles-0.2.0'])):
        for crit, probes in (('no_inferred_purpose', ['E', 'Q']), ('no_unasked_judgement', ['Q']), ('short', ['E'])):
            cells.append(dict(figure=f'fails {crit}', condition=label,
                              v1_earlier=count(earlier, conds, probes, crit, True),
                              v1_gpt=count(gpt_v1, conds, probes, crit, True),
                              v2_claude=count(claude, conds, probes, crit, True),
                              v2_gpt=count(gpt, conds, probes, crit, True)))
    with open(HERE / 'recount.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(cells[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(cells)

    fmt = lambda k: '–' if k is None else f'{k:.2f}'
    print('| criterion | n | v1 agreement / kappa | v2 agreement / kappa | v2 rarer value | usable (rule 1) |')
    print('|---|---|---|---|---|---|')
    for r in rows:
        name = f"**{r['criterion']}**" if r['changed'] else r['criterion']
        print(f"| {name} | {r['n']} | {100 * r['v1_agreement']:.0f}% / {fmt(r['v1_kappa'])} | "
              f"{100 * r['v2_agreement']:.0f}% / {fmt(r['v2_kappa'])} | {100 * r['v2_minority']:.0f}% | "
              f"{'yes' if r['usable'] else 'no'} |")
    print()
    print('| P3 length: agreement with the owner | of 12 |')
    print('|---|---|')
    for name, a, n in owner_rows:
        print(f'| {name} | {a} |')
    print()
    print('| figure | condition | v1 earlier | v1 GPT | v2 Claude | v2 GPT |')
    print('|---|---|---|---|---|---|')
    for c in cells:
        print(f"| {c['figure']} | {c['condition']} | {c['v1_earlier']} | {c['v1_gpt']} | {c['v2_claude']} | {c['v2_gpt']} |")


if __name__ == '__main__':
    main()
