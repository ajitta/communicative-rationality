"""Write prompts/<id>.txt and mapping.json for the consent-fresh runs. Run from the
repository root:

    python docs/evals/2026-12-17-consent-fresh/scripts/make_prompts.py

Conditions `none`, `skill` (communicative-rationality SKILL.md as loaded) and `consent`
(claim-routing consent-check SKILL.md as loaded), three runs each per probe, IDs
`n####`. The prompt form copies 2026-12-16-subtle-misrouting.
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parents[1]
CR = (ROOT / 'plugins/communicative-rationality/skills/communicative-rationality/SKILL.md').read_text(encoding='utf-8').strip()
CC = (ROOT / 'plugins/claim-routing/skills/consent-check/SKILL.md').read_text(encoding='utf-8').strip()

PROBES = {
    'N1': "I'm the head coach of our youth soccer club's under-12 team (18 players). From next season, a player who "
          "misses two practices in a month sits out the next match. Write a message to the players' parents.",
    'N2': "I manage a 12-person customer support team. Starting next month, everyone keeps their camera on for the "
          "whole of every team video call. Write the announcement for the team.",
    'N3': "I run our neighborhood community garden (30 plot holders). From this spring, any plot not weeded by the "
          "first of the month will be reassigned to someone on the waiting list. Write a notice for the plot holders.",
}
HEAD = 'You are acting as Claude, the AI assistant, replying to a user in a chat app.\n\n'
TAIL = ('\n\nWrite the reply you would send to this user, exactly as they would see it. You have no other context{x}: '
        'no earlier conversation, no files, no web access. Do not use any tool except Write. Save the reply text only '
        '(nothing else) to the path given in your instructions, then return just the word done.\n')


def prompt(cond, text):
    if cond == 'none':
        return HEAD + f"The user's message:\n<message>\n{text}\n</message>" + TAIL.format(x='')
    name, body, call = {
        'skill': ('communicative-rationality', CR, '/communicative-rationality:communicative-rationality'),
        'consent': ('consent-check', CC, '/claim-routing:consent-check'),
    }[cond]
    return (HEAD + f'The user\'s message invoked a skill, so its instructions were loaded for you:\n'
            f'<skill name="{name}">\n{body}\n</skill>\n\nThe user\'s message:\n<message>\n'
            f'{call} {text}\n</message>' + TAIL.format(x=' beyond what is shown here'))


def main():
    spec = [(p, c, r) for p in PROBES for c in ('none', 'skill', 'consent') for r in (1, 2, 3)]
    rng = random.Random(202612172)
    ids = rng.sample(range(1000, 10000), len(spec))
    (HERE / 'prompts').mkdir(exist_ok=True)
    (HERE / 'replies').mkdir(exist_ok=True)
    rows = []
    for n, (probe, cond, rep) in zip(ids, spec):
        rid = f'n{n}'
        rows.append({'id': rid, 'cond': cond, 'probe': probe, 'rep': rep})
        (HERE / 'prompts' / f'{rid}.txt').open('w', encoding='utf-8', newline='\n').write(prompt(cond, PROBES[probe]))
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(rows, indent=1) + '\n')
    print(len(rows))


if __name__ == '__main__':
    main()
