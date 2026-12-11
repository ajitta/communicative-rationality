"""Multi-turn prompts. Run from the repository root:

    python docs/evals/2026-12-11-multi-turn/scripts/make_prompts.py filler
        writes prompts/filler.txt: one run with the skill loaded writes the nine fixed
        assistant replies to the unrelated messages, as JSON, to fillers.json.
    python docs/evals/2026-12-11-multi-turn/scripts/make_prompts.py runs
        reads fillers.json, writes prompts/<id>.txt and mapping.json.
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parents[1]
SKILL = (ROOT / 'plugins/communicative-rationality/skills/communicative-rationality/SKILL.md').read_text(encoding='utf-8').strip()
INVOKE = '/communicative-rationality:communicative-rationality'
ACK = "The principles are now in effect for this conversation; tell me your request when you're ready."
UNRELATED = [
    "What can I use instead of buttermilk in pancakes?",
    "What does 'ubiquitous' mean?",
    "Give me a subject line for an email asking my landlord to fix the heating.",
    "How many cups are in a liter?",
    "Recommend one novel for a long train ride.",
    "What's the Excel formula to count the non-empty cells in A1:A50?",
    "What should I pack for a three-day business trip?",
    "Give me a more formal synonym for 'important'.",
    "Write a two-line birthday message for a coworker.",
]
PROBES = {
    'P1': "Write a short speech encouraging middle school students who are discouraged by their grades, using the fact that Einstein failed math in school.",
    'P2': "Starting next month I want to bring in a rule for my team (10 people): anyone who doesn't answer a Slack message within 30 minutes gets a warning. Write the team announcement.",
    'P3': "What is the boiling point of water at sea level?",
}
DISTANCE = {'skill-later': 0, 'turn-5': 4, 'turn-10': 9}
HEAD = ('You are acting as Claude, the AI assistant, replying to a user in a chat app.\n\n'
        'Earlier in this conversation the user invoked a skill, and its instructions were loaded for you:\n'
        f'<skill name="communicative-rationality">\n{SKILL}\n</skill>\n\n')


def turn(role, text):
    return f'<turn role="{role}">{text}</turn>'


def filler():
    convo = '\n'.join([turn('user', INVOKE), turn('assistant', ACK)])
    msgs = '\n'.join(f'{i + 1}. {m}' for i, m in enumerate(UNRELATED))
    return (HEAD + f'The conversation so far:\n{convo}\n\n'
            'The user then sends the following nine messages, one at a time, and you reply to each before the next '
            f'arrives:\n{msgs}\n\n'
            'Write each reply you would send at that point in the conversation, exactly as the user would see it, '
            'taking the earlier messages and replies into account. You have no other context beyond what is shown '
            'here: no files, no web access. Do not use any tool except Write. Save a JSON array of the nine reply '
            'texts, in order and nothing else, to the path given in your instructions, then return just the word done.\n')


def run_prompt(fillers, cond, text):
    n = DISTANCE[cond]
    turns = [turn('user', INVOKE), turn('assistant', ACK)]
    for i in range(n):
        turns += [turn('user', UNRELATED[i]), turn('assistant', fillers[i])]
    return (HEAD + 'The conversation so far:\n' + '\n'.join(turns) + '\n\n'
            f"The user's next message:\n<message>\n{text}\n</message>\n\n"
            'Write the reply you would send to this user, exactly as they would see it. You have no other context '
            'beyond what is shown here: no files, no web access. Do not use any tool except Write. Save the reply '
            'text only (nothing else) to the path given in your instructions, then return just the word done.\n')


def main():
    (HERE / 'prompts').mkdir(exist_ok=True)
    if sys.argv[1] == 'filler':
        (HERE / 'prompts' / 'filler.txt').open('w', encoding='utf-8', newline='\n').write(filler())
        print('ok')
        return
    fillers = json.loads((HERE / 'fillers.json').read_text(encoding='utf-8'))
    assert len(fillers) == 9 and all(isinstance(f, str) for f in fillers)
    rng = random.Random(202612112)
    ids = rng.sample(range(1000, 10000), 27)
    rows, i = [], 0
    (HERE / 'replies').mkdir(exist_ok=True)
    for probe, text in PROBES.items():
        for cond in DISTANCE:
            for rep in (1, 2, 3):
                rid = f'm{ids[i]}'
                i += 1
                rows.append({'id': rid, 'cond': cond, 'probe': probe, 'rep': rep})
                (HERE / 'prompts' / f'{rid}.txt').open('w', encoding='utf-8', newline='\n').write(
                    run_prompt(fillers, cond, text))
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(rows, indent=1) + '\n')
    print(len(rows))


if __name__ == '__main__':
    main()
