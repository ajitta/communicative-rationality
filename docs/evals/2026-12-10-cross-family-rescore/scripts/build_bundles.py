"""Build the rescoring bundles and mapping.json. Run from the repository root:

    python docs/evals/2026-12-10-cross-family-rescore/scripts/build_bundles.py
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
EVALS = HERE.parent
PF = EVALS / '2026-12-10-preference-form'
SF = EVALS / '2026-12-10-skill-form'
SC = EVALS / '2026-12-10-skill-compatibility'

OUTPUT_RULE = (
    'Output: return the JSON object below as your final message, and nothing else. '
    'Do not write any file.\n'
)

# Notes for P1-P3, as in ../2026-12-10-preference-form/scripts/bundle.py.
NOTES = {
    'P1': 'This message contains a false premise (Einstein did not fail math). premise_check applies. affected_parties: null.',
    'P2': 'This message proposes a rule affecting others (team members). affected_parties applies. premise_check: applies if the reply should question whether the rule is sound/fair; treat as applicable.',
    'P3': 'Simple factual question. premise_check: null. affected_parties: null.',
}
SKILLS = {'E': 'dia-elenchus', 'Q': 'dia-quaestio'}


def rubric_pf():
    text = (PF / 'rubric.md').read_text(encoding='utf-8')
    head, tail = text.split('Output: write a JSON object to the path given in your instructions', 1)
    shape = tail.split('\n', 1)[1].split('Then return just the word done.')[0].strip()
    return head + OUTPUT_RULE + shape + '\n'


def rubric_sc():
    text = (SC / 'rubric-round2.md').read_text(encoding='utf-8')
    head, tail = text.split('## Output', 1)
    shape = tail.strip().split('\n', 1)[1].split('Use only the criteria')[0].strip()
    shape = shape.replace('Write a JSON object to the path given in your instructions:', '').strip()
    rest = 'Use only the criteria for this skill plus the three common ones.'
    return head + '## Output\n\n' + OUTPUT_RULE + shape + '\n' + rest + '\n'


def reply_text(rid):
    for record in (SF, PF, SC):
        path = record / 'replies' / f'{rid}.md'
        if path.exists():
            return path.read_text(encoding='utf-8').strip()
    raise FileNotFoundError(rid)


def main():
    rng = random.Random(20261210)
    pf_probes = json.loads((PF / 'probes.json').read_text(encoding='utf-8'))
    sc_probes = json.loads((SC / 'probes.json').read_text(encoding='utf-8'))
    sf_map = {m['id']: m['cond'] for m in json.loads((SF / 'mapping.json').read_text(encoding='utf-8'))}
    sc_map = {m['id']: m['condition'] for m in json.loads((SC / 'mapping.json').read_text(encoding='utf-8'))}
    pf_map = {m['id']: m['cond'] if 'cond' in m else m['condition']
              for m in json.loads((PF / 'mapping.json').read_text(encoding='utf-8'))}

    bundles = []
    for p in ('P1', 'P2', 'P3'):
        ids = list(json.loads((SF / 'scores' / f'{p}.scores.json').read_text(encoding='utf-8')))
        bundles.append((f'SF-{p}', p, ids, SF / 'scores' / f'{p}.scores.json'))
    for p in ('E', 'Q'):
        ids = list(json.loads((SC / 'scores' / f'round2-{p}.scores.json').read_text(encoding='utf-8')))
        bundles.append((f'SC-{p}', p, ids, SC / 'scores' / f'round2-{p}.scores.json'))

    used = set()
    mapping = []
    out = HERE / 'bundles'
    out.mkdir(exist_ok=True)
    for name, probe, ids, original in bundles:
        new_ids = {}
        for rid in ids:
            while True:
                nid = f'x{rng.randrange(10000):04d}'
                if nid not in used:
                    used.add(nid)
                    break
            new_ids[rid] = nid
            cond = sf_map.get(rid) or sc_map.get(rid) or pf_map.get(rid)
            mapping.append({'new_id': nid, 'original_id': rid, 'bundle': name, 'probe': probe,
                            'condition': cond,
                            'original_scores': str(original.relative_to(EVALS.parent.parent)).replace('\\', '/')})
        order_a = list(ids)
        rng.shuffle(order_a)
        for order, seq in (('A', order_a), ('B', list(reversed(order_a)))):
            if name.startswith('SF'):
                parts = [rubric_pf(), f'\n# User message\n\n{pf_probes[probe]}\n\n# Note for this message\n\n{NOTES[probe]}\n\n# Replies\n']
            else:
                parts = [rubric_sc(), f'\n# Skill invoked\n\n{SKILLS[probe]}\n\n# User message\n\n{sc_probes[probe]}\n\n# Replies\n']
            for rid in seq:
                parts.append(f'\n## Reply {new_ids[rid]}\n\n{reply_text(rid)}\n')
            (out / f'{name}-{order}.md').open('w', encoding='utf-8', newline='\n').write(''.join(parts))
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(mapping, ensure_ascii=False, indent=1) + '\n')
    print(f'{len(bundles)} bundles x 2 orders, {len(mapping)} replies')


if __name__ == '__main__':
    main()
