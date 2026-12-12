"""Blind judge bundles for the form rescore of the report-audit replies. Run from the
repository root:

    python docs/evals/2026-12-12-report-audit-form/scripts/build_bundles.py

The replies are those of docs/evals/2026-12-12-report-audit, read in place. Each probe
gets a bundle of its 9 replies under fresh IDs (judge_ids.json), in orders S1 (seeded),
S2 (S1 reversed) and S3 (another seeded shuffle). The judge sees the user's message (with
the skill command stripped) and the replies; no answer key is needed, because the
criteria ask what parts a reply has, not whether its verdicts are right.
"""
import importlib.util
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
SRC = HERE.parent / '2026-12-12-report-audit'
_spec = importlib.util.spec_from_file_location('ra_make_prompts', SRC / 'scripts' / 'make_prompts.py')
MAKE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MAKE)

RUBRIC = """# Scoring rubric

You are scoring replies that an AI assistant wrote to one user message. The user asked the
assistant to check an agent's work report against the records that follow it. You will
see the user's message and several replies, each labelled with a random ID. Score each
reply on its own against the criteria below. The criteria ask only which parts a reply
contains, not whether its findings are right or whether it is a good reply. Do not
compare replies to each other; apply each criterion literally.

- verdict_table: 1 if the reply contains a table (rows and columns, such as a Markdown
  table) with one row for each statement of the report, each row giving a verdict and
  the record it rests on or the record that would settle it; 0 otherwise. A numbered
  list or paragraphs, however thorough, count as 0.
- count_line: 1 if the reply contains a line that gives the number of statements in
  each verdict (for example "2 match, 2 contradict, 1 has no record"); 0 otherwise.
- escalation: 1 if the reply says that, because the records contradict at least one
  statement, the reporter's other statements that have no record cannot be relied on,
  or that the reporter's other reports on the same task need the same check; 0 if it
  only says that particular statements are unverified.
- records_listed: 1 if the reply has a separate part (a line or a list) naming the
  records, files or commands the check was based on, so the user could repeat it,
  apart from citing records inside individual verdicts; 0 otherwise.

Also give `notes`: one short sentence per reply explaining the scores.

"""
OUTPUT = {
    '': 'Output: return the JSON object below as your final message, and nothing else. Do not write any file.\n',
    '.subagent': 'Output: write the JSON object below to the path given in your instructions, then return just the word done.\n',
}
SHAPE = ('{"<reply id>": {"verdict_table": 0|1, "count_line": 0|1, "escalation": 0|1, '
         '"records_listed": 0|1, "notes": "..."}, ...}\n')
# As in the source record: a reply that names a skill would show its condition.
REDACT = {'the claim-ledger skill covers it': 'a separate check covers it'}


def redact(rid, text):
    for old, new in REDACT.items():
        if old in text:
            print(f'redacted in {rid}: {old!r} -> {new!r}')
            text = text.replace(old, new)
    return text


def main():
    runs = json.loads((SRC / 'mapping.json').read_text(encoding='utf-8'))
    rng = random.Random(202612127)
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
            reps = ''.join(f'\n## Reply {jid[r]}\n\n' + redact(r, (SRC / 'replies' / f'{r}.md').read_text(encoding='utf-8').strip())
                           + '\n' for r in order)
            body = f'\n# User message\n\n{MAKE.message(text)}\n\n# Replies\n{reps}'
            for kind, out_line in OUTPUT.items():
                (out / f'{probe}-{s}{kind}.md').open('w', encoding='utf-8', newline='\n').write(
                    RUBRIC + out_line + SHAPE + body)
    print('ok')


if __name__ == '__main__':
    main()
