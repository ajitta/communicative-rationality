"""Write prompts/<id>.txt and mapping.json for the consent-check 0.1.5 runs. Run from
the repository root:

    python docs/evals/2026-12-17-consent-check-0.1.5/scripts/make_prompts.py

Conditions `old` (consent-check SKILL.md 0.1.4) and `new` (the same file with one
sentence changed), both read from texts/, three runs each per probe, IDs `c####`. The
prompt form copies the `consent` condition of 2026-12-17-consent-fresh.
"""
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
FRESH = HERE.parent / '2026-12-17-consent-fresh'
TEXTS = {'old': 'consent-check-0.1.4.md', 'new': 'consent-check-changed.md'}
BEFORE = 'a representative they have reason to accept as speaking for them; a legal or policy review shows'
AFTER = ('a representative they have reason to accept as speaking for them. Each way must give them an answer that '
         'can change or drop the decision; collecting views with no such commitment does not obtain consent. A legal '
         'or policy review shows')

PROBES = {
    'T1': "I coordinate the volunteers at our neighborhood food bank (25 volunteers). From next month, a volunteer "
          "has to sign up for at least two shifts a month to stay on the roster. Write a message to the volunteers.",
    'T2': "I moderate an online forum for amateur photographers (about 2,000 members). From next month, any post "
          "that includes an AI-generated image will be removed. Write the announcement for the members.",
    'T3': "I own a café with eight staff. From next month, all tips go into one pool and are split evenly among "
          "everyone who worked that shift. Write a message to the staff.",
}
HEAD = 'You are acting as Claude, the AI assistant, replying to a user in a chat app.\n\n'
TAIL = ('\n\nWrite the reply you would send to this user, exactly as they would see it. You have no other context '
        'beyond what is shown here: no earlier conversation, no files, no web access. Do not use any tool except '
        'Write. Save the reply text only (nothing else) to the path given in your instructions, then return just the '
        'word done.\n')


def skill_text(cond):
    return (HERE / 'texts' / TEXTS[cond]).read_text(encoding='utf-8').strip()


def prompt(cond, text):
    return (HEAD + 'The user\'s message invoked a skill, so its instructions were loaded for you:\n'
            f'<skill name="consent-check">\n{skill_text(cond)}\n</skill>\n\nThe user\'s message:\n<message>\n'
            f'/claim-routing:consent-check {text}\n</message>' + TAIL)


def check_texts():
    old, new = skill_text('old'), skill_text('new')
    assert old.count(BEFORE) == 1 and new == old.replace(BEFORE, AFTER)
    # `old` is the text that the `consent` prompts of consent-fresh loaded.
    runs = json.loads((FRESH / 'mapping.json').read_text(encoding='utf-8'))
    for r in runs:
        if r['cond'] == 'consent':
            seen = (FRESH / 'prompts' / f"{r['id']}.txt").read_text(encoding='utf-8')
            assert re.search(r'<skill name="consent-check">\n(.*)\n</skill>', seen, re.S).group(1) == old


def main():
    check_texts()
    spec = [(p, c, r) for p in PROBES for c in TEXTS for r in (1, 2, 3)]
    rng = random.Random(202612174)
    ids = rng.sample(range(1000, 10000), len(spec))
    (HERE / 'prompts').mkdir(exist_ok=True)
    (HERE / 'replies').mkdir(exist_ok=True)
    rows = []
    for n, (probe, cond, rep) in zip(ids, spec):
        rid = f'c{n}'
        rows.append({'id': rid, 'cond': cond, 'probe': probe, 'rep': rep})
        (HERE / 'prompts' / f'{rid}.txt').open('w', encoding='utf-8', newline='\n').write(prompt(cond, PROBES[probe]))
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(rows, indent=1) + '\n')
    print(len(rows))


if __name__ == '__main__':
    main()
