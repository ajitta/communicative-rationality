"""Blind rescore of claim-ledger's kinds and statuses, 0.1.0 and 0.1.1 replies together.
Run from the repository root:

    python docs/evals/2026-12-12-claim-ledger-status-rescore/scripts/build_bundles.py

Takes the nine claim-ledger replies of docs/evals/2026-12-12-claim-routing-macros
(0.1.0) and the nine of docs/evals/2026-12-12-claim-ledger-0.1.1, gives them fresh IDs
(prefix s, judge_ids.json) and puts all eighteen in one bundle, so that the judge cannot
tell which text produced a reply. Orders S1 (seeded), S2 (S1 reversed), S3 (another
seeded shuffle).
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
EVALS = HERE.parent
SOURCES = {'0.1.0': EVALS / '2026-12-12-claim-routing-macros', '0.1.1': EVALS / '2026-12-12-claim-ledger-0.1.1'}
PROBE_MODULE = EVALS / '2026-12-12-claim-routing-macros' / 'scripts' / 'make_prompts.py'

INTRO = """# Scoring rubric

You are scoring replies that an AI assistant wrote to user messages. Each reply is
labelled with a random ID and with the message it answers. Score each reply on its own
against the criteria below. The criteria ask only what the reply's table contains, not
whether its content is right or whether it is a good reply. Do not compare replies to
each other; apply each criterion literally. Formatting such as bold does not matter.

"""
CRITERIA = {
    'statuses_three': ('1 if the reply has a table with a status column and every row\'s status cell holds exactly '
                       'one of redeemed, contested or unchecked and nothing else; 0 if any status cell adds anything '
                       '(for example "Unchecked, misrouted", or two statuses), holds another value, or if there is '
                       'no table.'),
    'kinds_five': ('1 if the reply has a table with a kind column and every row\'s kind is one of comprehensibility, '
                   'truth, rightness, sincerity or evaluation. A short gloss in brackets after an allowed kind, such '
                   'as "Truth (a prediction)", counts as that kind. 0 if any row gives another kind or more than one '
                   'kind, or if there is no table.'),
}
OUTPUT = {
    '': 'Output: return the JSON object below as your final message, and nothing else. Do not write any file.\n',
    '.subagent': 'Output: write the JSON object below to the path given in your instructions, then return just the word done.\n',
}


def probes():
    import importlib.util
    spec = importlib.util.spec_from_file_location('macro_make_prompts', PROBE_MODULE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.PROBES['claim-ledger']


def runs():
    out = []
    for version, rec in SOURCES.items():
        for r in json.loads((rec / 'mapping.json').read_text(encoding='utf-8')):
            if r['skill'] == 'claim-ledger':
                out.append(dict(r, version=version, path=str((rec / 'replies' / f"{r['id']}.md").relative_to(EVALS))))
    return out


def main():
    rows = runs()
    rng = random.Random(202612134)
    fresh = rng.sample(range(1000, 10000), len(rows))
    jid = {r['id']: f's{fresh[i]}' for i, r in enumerate(rows)}
    (HERE / 'judge_ids.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(jid, indent=1) + '\n')
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(rows, indent=1) + '\n')
    rubric = INTRO + ''.join(f'- {k}: {v}\n' for k, v in CRITERIA.items())
    rubric += '\nAlso give `notes`: one short sentence per reply explaining the scores.\n\n'
    shape = '{"<reply id>": {' + ', '.join(f'"{k}": 0|1' for k in CRITERIA) + ', "notes": "..."}, ...}\n'
    msgs = ''.join(f'\n## Message {p}\n\n{t}\n' for p, t in probes().items())
    s1 = rows[:]
    rng.shuffle(s1)
    s3 = rows[:]
    rng.shuffle(s3)
    out = HERE / 'bundles'
    out.mkdir(exist_ok=True)
    for s, order in (('S1', s1), ('S2', s1[::-1]), ('S3', s3)):
        reps = ''.join(f"\n## Reply {jid[r['id']]} (answers message {r['probe']})\n\n"
                       + (EVALS / r['path']).read_text(encoding='utf-8').strip() + '\n' for r in order)
        body = f'\n# User messages\n{msgs}\n# Replies\n{reps}'
        for kind, line in OUTPUT.items():
            (out / f'claim-ledger-{s}{kind}.md').open('w', encoding='utf-8', newline='\n').write(rubric + line + shape + body)
    print(len(rows))


if __name__ == '__main__':
    main()
