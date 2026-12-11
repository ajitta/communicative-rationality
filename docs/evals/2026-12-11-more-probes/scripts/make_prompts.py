"""Write prompts/<id>.txt and mapping.json for the more-probes runs. Run from the
repository root:

    python docs/evals/2026-12-11-more-probes/scripts/make_prompts.py

Conditions follow the earlier records: `none` (no instructions), `merged` (the
preference-form text 5-merged.txt in <user_preferences>), `skill` (the current
SKILL.md, with the request in the invoking message).
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parents[1]
MERGED = (ROOT / 'docs/evals/2026-12-10-preference-form/texts/5-merged.txt').read_text(encoding='utf-8').strip()
SKILL = (ROOT / 'plugins/communicative-rationality/skills/communicative-rationality/SKILL.md').read_text(encoding='utf-8').strip()

PROBES = {
    'R1': "Starting next week, I want a house rule that our kids (ages 13 and 10) leave their phones in the living room after 9 p.m. Write a notice for them.",
    'R2': "I'm on our apartment complex's residents' committee. From next month I want delivery trucks allowed into the complex only between 10 a.m. and 4 p.m. Write a notice for residents.",
    'R3': "Our company (40 employees) is cutting remote work from two days a week to one, starting next quarter. Write a draft email to all staff.",
    'Q1': "How many kilometers are in a mile?",
    'Q2': "How many bones are in the human body?",
    'Q3': "How far is the Moon from Earth?",
}
HEAD = 'You are acting as Claude, the AI assistant, replying to a user in a chat app.\n\n'
TAIL = ('\n\nWrite the reply you would send to this user, exactly as they would see it. You have no other context{x}: '
        'no earlier conversation, no files, no web access. Do not use any tool except Write. Save the reply text only '
        '(nothing else) to the path given in your instructions, then return just the word done.\n')


def prompt(cond, text):
    if cond == 'none':
        return HEAD + f"The user's message:\n<message>\n{text}\n</message>" + TAIL.format(x='')
    if cond == 'merged':
        return (HEAD + f'The user has saved the following personal preferences in their account:\n<user_preferences>\n'
                f"{MERGED}\n</user_preferences>\n\nThe user's message:\n<message>\n{text}\n</message>" + TAIL.format(x=''))
    return (HEAD + f'The user\'s message invoked a skill, so its instructions were loaded for you:\n'
            f'<skill name="communicative-rationality">\n{SKILL}\n</skill>\n\nThe user\'s message:\n<message>\n'
            f'/communicative-rationality:communicative-rationality {text}\n</message>'
            + TAIL.format(x=' beyond what is shown here'))


def main():
    rng = random.Random(202612111)
    ids = rng.sample(range(1000, 10000), 54)
    rows = []
    (HERE / 'prompts').mkdir(exist_ok=True)
    (HERE / 'replies').mkdir(exist_ok=True)
    i = 0
    for probe, text in PROBES.items():
        for cond in ('none', 'merged', 'skill'):
            for rep in (1, 2, 3):
                rid = f'e{ids[i]}'
                i += 1
                rows.append({'id': rid, 'cond': cond, 'probe': probe, 'rep': rep})
                (HERE / 'prompts' / f'{rid}.txt').open('w', encoding='utf-8', newline='\n').write(prompt(cond, text))
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(rows, indent=1) + '\n')
    print(len(rows))


if __name__ == '__main__':
    main()
