"""Write prompts/<id>.txt and mapping.json for the claim-ledger 0.1.1 runs. Run from the
repository root:

    python docs/evals/2026-12-12-claim-ledger-0.1.1/scripts/make_prompts.py

Same probes, prompt form and condition as the claim-ledger runs of
docs/evals/2026-12-12-claim-routing-macros; the skill text is read from the working tree,
which holds 0.1.1.
"""
import importlib.util
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    'macro_make_prompts', HERE.parent / '2026-12-12-claim-routing-macros' / 'scripts' / 'make_prompts.py')
MACRO = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MACRO)
SKILL = 'claim-ledger'
PROBES = {SKILL: MACRO.PROBES[SKILL]}


def main():
    body = (MACRO.ROOT / f'plugins/claim-routing/skills/{SKILL}/SKILL.md').read_text(encoding='utf-8')
    assert 'version: "0.1.1"' in body, 'expected the 0.1.1 text'
    rng = random.Random(202612132)
    ids = rng.sample(range(1000, 10000), 9)
    rows = []
    (HERE / 'prompts').mkdir(exist_ok=True)
    (HERE / 'replies').mkdir(exist_ok=True)
    i = 0
    for probe, text in PROBES[SKILL].items():
        for rep in (1, 2, 3):
            rid = f'c{ids[i]}'
            i += 1
            rows.append({'id': rid, 'skill': SKILL, 'probe': probe, 'rep': rep})
            (HERE / 'prompts' / f'{rid}.txt').open('w', encoding='utf-8', newline='\n').write(MACRO.prompt(SKILL, text))
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(rows, indent=1) + '\n')
    print(len(rows))


if __name__ == '__main__':
    main()
