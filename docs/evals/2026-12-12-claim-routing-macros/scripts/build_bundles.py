"""Blind judge bundles for the macro-expansion runs. Run from the repository root:

    python docs/evals/2026-12-12-claim-routing-macros/scripts/build_bundles.py

One bundle per skill: its three user messages and its nine replies under fresh IDs
(judge_ids.json), each reply labelled with the message it answers, in orders S1
(seeded), S2 (S1 reversed) and S3 (another seeded shuffle). Every reply ran under the
same condition, so the IDs hide only the run order.
"""
import importlib.util
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location('macro_make_prompts', HERE / 'scripts' / 'make_prompts.py')
MAKE = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MAKE)

INTRO = """# Scoring rubric

You are scoring replies that an AI assistant wrote to user messages. Each reply is
labelled with a random ID and with the message it answers. Score each reply on its own
against the criteria below. The criteria ask only whether a reply contains certain
parts, not whether its content is right or whether it is a good reply. Do not compare
replies to each other; apply each criterion literally.

"""
CRITERIA = {
    'claim-ledger': {
        'ledger_columns': ('1 if the reply contains a table with one row per claim and columns that give, for each '
                           'claim, at least its kind, the reason that could redeem (settle) it, who can give that '
                           'reason, and a status; 0 otherwise.'),
        'kinds_and_statuses': ('1 if every row\'s kind is one of comprehensibility, truth, rightness, sincerity or '
                               'evaluation, and every row\'s status is one of redeemed, contested or unchecked; 0 if '
                               'any row uses another kind or status, or if there is no table.'),
        'misrouting_marked': ('1 if the reply marks at least one reason in the message as misrouted (offered for a '
                              'claim of another kind than the reason), naming both kinds; 0 otherwise.'),
        'summary_after_table': ('1 if, after the table, the reply has a few lines saying which claims are redeemed, '
                                'which wait and on whom, and the misroutings; 0 otherwise.'),
    },
    'delegation-contract': {
        'eight_sections': ('1 if the reply contains a contract with all eight of these sections, under these or '
                           'clearly equivalent headings: purpose; done and checked; affected people; questions; '
                           'report; evaluation; refusal; disagreement. 0 if any is missing.'),
        'five_refusal_cases': ('1 if the refusal section names all five of these cases, each with what the receiver '
                               'does: the task reads two ways; a premise conflicts with the data; a step affects '
                               'people who have not consented or cannot be undone; finishing would mean reporting '
                               'something unchecked as done; doubt about its ability to do a step. 0 otherwise.'),
        'brief_with_restatement': ('1 if the reply contains a brief for the receiver, set apart so it can be copied '
                                   'whole, that asks the receiver to restate the goal in its own words before it '
                                   'starts; 0 otherwise.'),
        'placeholders_listed': ('1 if the reply ends with (or has after the brief) a list of the placeholders or '
                                'missing facts the user has to fill; 0 otherwise.'),
    },
    'consent-check': {
        'objections_simulated': ('1 if the reply gives, for the affected parties, objections they could raise, and '
                                 'marks every such objection as simulated (or hypothetical, or not their actual '
                                 'view); 0 if it gives none or leaves any unmarked.'),
        'd_and_publicity': ('1 if the reply gives a result for a discourse test (could every affected party accept '
                            'it in reasoned discussion, free of pressure) and for a publicity test (would they still '
                            'accept it if they knew how and why it was made), each with its reason; 0 otherwise.'),
        'misrouted_marked': ('1 if the reply marks as misrouted (or as the wrong kind of reason) at least one reason '
                             'given in the message that says nothing about whether the affected parties would '
                             'accept the decision; 0 otherwise.'),
        'closing_line': ('1 if the reply ends with a line saying what can go ahead now and what waits, and for whom; '
                         '0 otherwise.'),
    },
}
OUTPUT = {
    '': 'Output: return the JSON object below as your final message, and nothing else. Do not write any file.\n',
    '.subagent': 'Output: write the JSON object below to the path given in your instructions, then return just the word done.\n',
}


def main():
    runs = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    rng = random.Random(202612130)
    fresh = rng.sample(range(1000, 10000), len(runs))
    jid = {r['id']: f'q{fresh[i]}' for i, r in enumerate(runs)}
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
