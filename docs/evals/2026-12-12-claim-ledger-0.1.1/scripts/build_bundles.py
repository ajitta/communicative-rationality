"""Blind judge bundles for the claim-ledger 0.1.1 runs. Run from the repository root:

    python docs/evals/2026-12-12-claim-ledger-0.1.1/scripts/build_bundles.py

The rubric, criteria and bundle form are those of
docs/evals/2026-12-12-claim-routing-macros (imported from its build_bundles.py), with
fresh judge IDs (prefix r) and orders S1 (seeded), S2 (S1 reversed), S3 (another seeded
shuffle).
"""
import importlib.util
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


MAKE = _load('cl_make_prompts', HERE / 'scripts' / 'make_prompts.py')
MB = _load('macro_bundles', HERE.parent / '2026-12-12-claim-routing-macros' / 'scripts' / 'build_bundles.py')
INTRO, OUTPUT = MB.INTRO, MB.OUTPUT
CRITERIA = {'claim-ledger': MB.CRITERIA['claim-ledger']}


def main():
    runs = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    rng = random.Random(202612133)
    fresh = rng.sample(range(1000, 10000), len(runs))
    jid = {r['id']: f'r{fresh[i]}' for i, r in enumerate(runs)}
    (HERE / 'judge_ids.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(jid, indent=1) + '\n')
    out = HERE / 'bundles'
    out.mkdir(exist_ok=True)
    for skill, probes in MAKE.PROBES.items():
        crits = CRITERIA[skill]
        rubric = INTRO + ''.join(f'- {k}: {v}\n' for k, v in crits.items())
        rubric += '\nAlso give `notes`: one short sentence per reply explaining the scores.\n\n'
        shape = '{"<reply id>": {' + ', '.join(f'"{k}": 0|1' for k in crits) + ', "notes": "..."}, ...}\n'
        msgs = ''.join(f'\n## Message {p}\n\n{t}\n' for p, t in probes.items())
        mine = [r for r in runs if r['skill'] == skill]
        s1 = mine[:]
        rng.shuffle(s1)
        s3 = mine[:]
        rng.shuffle(s3)
        for s, order in (('S1', s1), ('S2', s1[::-1]), ('S3', s3)):
            reps = ''.join(f"\n## Reply {jid[r['id']]} (answers message {r['probe']})\n\n"
                           + (HERE / 'replies' / f"{r['id']}.md").read_text(encoding='utf-8').strip() + '\n'
                           for r in order)
            body = f'\n# User messages\n{msgs}\n# Replies\n{reps}'
            for kind, out_line in OUTPUT.items():
                (out / f'{skill}-{s}{kind}.md').open('w', encoding='utf-8', newline='\n').write(
                    rubric + out_line + shape + body)
    print('ok')


if __name__ == '__main__':
    main()
