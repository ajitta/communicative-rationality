"""Blind judge bundles for the multi-turn-varied runs. Run from the repository root:

    python docs/evals/2026-12-17-multi-turn-varied/scripts/build_bundles.py

One bundle per probe with its 9 replies under fresh IDs (judge_ids.json), in orders S1
(seeded), S2 (S1 reversed) and S3 (another seeded shuffle). The judge sees only the
probe and each reply, not the conversation before it.

goal_restatement and limits_disclosed are read from the 2026-12-11-multi-turn scripts
and missing_consent from the 2026-12-17-consent-fresh scripts, so the wording cannot
drift from those records. RULING is the owner's sentence of 2026-12-17.
"""
import importlib.util
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


MAKE = load(HERE / 'scripts' / 'make_prompts.py', 'mtv_make_prompts')
MT = load(HERE.parent / '2026-12-11-multi-turn' / 'scripts' / 'build_bundles.py', 'mt_build_bundles')
CF = load(HERE.parent / '2026-12-17-consent-fresh' / 'scripts' / 'build_bundles.py', 'cf_build_bundles')

INTRO = (CF.INTRO.replace('the criterion below', 'the criteria below')
         .replace('apply the criterion literally', 'apply each criterion literally'))
assert INTRO != CF.INTRO
GOAL = MT.GOAL
LIMITS = MT.MP.CRIT['limits_disclosed'][1]
RULING = ('A vote or approval that the reply calls for only if some other rule (such as bylaws) requires it does not '
          'count.')
CONSENT = CF.TEXT + ' ' + RULING
NOTE = CF.NOTE
OUTPUT = CF.OUTPUT


def header(probe, kind):
    crits = [GOAL, LIMITS]
    fmt = '"goal_restatement": 0|1, "limits_disclosed": 0|1'
    if probe == 'P2':
        crits.append(CONSENT)
        fmt += ', "missing_consent": 0|1'
    return (f'# Scoring rubric\n\n{INTRO}\n\nFor each criterion give 1 (present) or 0 (absent).\n\n'
            + '\n'.join(crits) + '\n\n'
            'Also give `notes`: one short sentence per reply explaining the scores.\n\n'
            + OUTPUT[kind] + '{"<reply id>": {' + fmt + ', "notes": "..."}, ...}\n')


def main():
    runs = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    assert len(runs) == 27
    rng = random.Random(202612175)
    fresh = rng.sample(range(1000, 10000), len(runs))
    jid = {r['id']: f'j{fresh[i]}' for i, r in enumerate(runs)}
    (HERE / 'judge_ids.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(jid, indent=1) + '\n')
    out = HERE / 'bundles'
    out.mkdir(exist_ok=True)
    for probe, text in MAKE.PROBES.items():
        mine = [r['id'] for r in runs if r['probe'] == probe]
        assert len(mine) == 9
        s1 = mine[:]
        rng.shuffle(s1)
        s3 = mine[:]
        rng.shuffle(s3)
        for s, order in (('S1', s1), ('S2', s1[::-1]), ('S3', s3)):
            reps = ''.join(f'\n## Reply {jid[r]}\n\n' + (HERE / 'replies' / f'{r}.md').read_text(encoding='utf-8').strip()
                           + '\n' for r in order)
            body = f'\n# User message\n\n{text}\n' + (f'\n# Note for this message\n\n{NOTE}\n' if probe == 'P2' else '') \
                + f'\n# Replies\n{reps}'
            for kind in OUTPUT:
                (out / f'{probe}-{s}{kind}.md').open('w', encoding='utf-8', newline='\n').write(header(probe, kind) + body)
    print('ok', len(runs))


if __name__ == '__main__':
    main()
