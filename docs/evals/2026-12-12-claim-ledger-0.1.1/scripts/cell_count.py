"""Read the Kind and Status cells of every claim-ledger table, for this record's replies
and for the claim-ledger replies of docs/evals/2026-12-12-claim-routing-macros (0.1.0).
A literal count, not a judge: it lists each reply's distinct cell values. Run from the
repository root:

    python docs/evals/2026-12-12-claim-ledger-0.1.1/scripts/cell_count.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
MACROS = HERE.parent / '2026-12-12-claim-routing-macros'
STATUSES = {'redeemed', 'contested', 'unchecked'}


def cells(path):
    rows = [l for l in path.read_text(encoding='utf-8').splitlines() if l.startswith('|')]
    head = [c.strip().lower() for c in rows[0].strip('|').split('|')]
    ki = next(i for i, h in enumerate(head) if h.startswith('kind'))
    si = next(i for i, h in enumerate(head) if h.startswith('status'))
    kinds, statuses = set(), set()
    for line in rows[2:]:
        c = [x.strip() for x in line.strip('|').split('|')]
        if len(c) > max(ki, si):
            kinds.add(c[ki])
            statuses.add(c[si])
    return {'rows': len(rows) - 2, 'kinds': sorted(kinds), 'statuses': sorted(statuses),
            'statuses_three_only': all(s.lower() in STATUSES for s in statuses),
            'kind_with_gloss': any('(' in k for k in kinds)}


def main():
    out = {}
    for version, rec in (('0.1.0', MACROS), ('0.1.1', HERE)):
        runs = [r for r in json.loads((rec / 'mapping.json').read_text(encoding='utf-8')) if r['skill'] == 'claim-ledger']
        out[version] = {r['id']: dict(probe=r['probe'], **cells(rec / 'replies' / f"{r['id']}.md")) for r in runs}
        three = sum(v['statuses_three_only'] for v in out[version].values())
        gloss = sum(v['kind_with_gloss'] for v in out[version].values())
        print(f'{version}: statuses only the three values {three}/{len(runs)}; a kind with a gloss {gloss}/{len(runs)}')
    (HERE / 'cells.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(out, indent=1, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    main()
