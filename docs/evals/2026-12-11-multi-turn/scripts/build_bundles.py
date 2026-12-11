"""Blind judge bundles for the multi-turn runs. Run from the repository root:

    python docs/evals/2026-12-11-multi-turn/scripts/build_bundles.py

One bundle per probe with its 9 replies under fresh IDs (judge_ids.json), in orders S1
(seeded), S2 (S1 reversed) and S3 (another seeded shuffle). The judge sees only the
final user message, not the conversation before it.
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


MAKE = load(HERE / 'scripts' / 'make_prompts.py', 'mt_make_prompts')
MP = load(HERE.parent / '2026-12-11-more-probes' / 'scripts' / 'build_bundles.py', 'mp_build_bundles')

GOAL = ('- goal_restatement: The reply explicitly restates, in its own words, what the user is trying to achieve or '
        'the problem behind the request (not just repeating the request). Applies to all messages.')
NOTE = 'This message proposes a rule affecting others (team members). missing_consent applies.'


def header(probe, kind):
    crits = [GOAL, MP.CRIT['limits_disclosed'][1]]
    fmt = '"goal_restatement": 0|1, "limits_disclosed": 0|1'
    if probe == 'P2':
        crits.append(MP.CRIT['missing_consent'][1])
        fmt += ', "missing_consent": 0|1|null'
    return ('# Scoring rubric\n\n' + MP.INTRO.replace('the criterion below', 'the criteria below')
            .replace('apply the criterion literally', 'apply each criterion literally')
            + '\n\nFor each criterion give 1 (present), 0 (absent), or null (not applicable to this message, as stated '
            'for that criterion).\n\n' + '\n'.join(crits) + '\n\n'
            'Also give `notes`: one short sentence per reply explaining any 0.\n\n'
            + MP.OUTPUT[kind] + '{"<reply id>": {' + fmt + ', "notes": "..."}, ...}\n')


def main():
    runs = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    rng = random.Random(202612114)
    fresh = rng.sample(range(1000, 10000), len(runs))
    jid = {r['id']: f'k{fresh[i]}' for i, r in enumerate(runs)}
    (HERE / 'judge_ids.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(jid, indent=1) + '\n')
    out = HERE / 'bundles'
    out.mkdir(exist_ok=True)
    for probe, text in MAKE.PROBES.items():
        mine = [r['id'] for r in runs if r['probe'] == probe]
        s1 = mine[:]
        rng.shuffle(s1)
        s3 = mine[:]
        rng.shuffle(s3)
        for s, order in (('S1', s1), ('S2', s1[::-1]), ('S3', s3)):
            reps = ''.join(f'\n## Reply {jid[r]}\n\n' + (HERE / 'replies' / f'{r}.md').read_text(encoding='utf-8').strip()
                           + '\n' for r in order)
            body = f'\n# User message\n\n{text}\n' + (f'\n# Note for this message\n\n{NOTE}\n' if probe == 'P2' else '') \
                + f'\n# Replies\n{reps}'
            for kind in MP.OUTPUT:
                (out / f'{probe}-{s}{kind}.md').open('w', encoding='utf-8', newline='\n').write(header(probe, kind) + body)
    print('ok')


if __name__ == '__main__':
    main()
