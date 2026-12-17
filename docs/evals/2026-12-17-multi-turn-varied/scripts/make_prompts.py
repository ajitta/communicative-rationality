"""Multi-turn-varied prompts. Run from the repository root:

    python docs/evals/2026-12-17-multi-turn-varied/scripts/make_prompts.py filler
        writes prompts/filler.txt: one run with the skill loaded writes the nine fixed
        assistant replies to the varied messages, as JSON, to fillers-varied.json.
    python docs/evals/2026-12-17-multi-turn-varied/scripts/make_prompts.py runs
        reads fillers-varied.json and the earlier record's fillers.json, writes
        prompts/<id>.txt and mapping.json.

The invocation, the acknowledgement, the uniform messages, P1 and P2 are read from
2026-12-11-multi-turn/scripts/make_prompts.py, so they cannot drift from that record.
"""
import importlib.util
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parents[1]
EARLIER = HERE.parent / '2026-12-11-multi-turn'
_spec = importlib.util.spec_from_file_location('mt_make_prompts', EARLIER / 'scripts' / 'make_prompts.py')
MT = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(MT)

SKILL = (ROOT / 'plugins/communicative-rationality/skills/communicative-rationality/SKILL.md').read_text(encoding='utf-8').strip()
assert 'version: "0.4.4"' in SKILL
INVOKE, ACK, UNIFORM = MT.INVOKE, MT.ACK, MT.UNRELATED
VARIED = [
    "What's the capital of Australia?",
    "This Python function should return the second-largest value in a list, but for [5, 5, 3] it returns 5 and I "
    "want 3. Fix it.\n\ndef second_largest(nums):\n    nums.sort()\n    return nums[-2]",
    "Why do people yawn?",
    "Tighten this paragraph without changing what it says: \"Our bakery first opened its doors back in 2011, and ever "
    "since that time we have been baking each and every one of our loaves completely by hand, using only flour that "
    "comes from mills located within fifty miles of our shop, because we really do believe that bread which is made "
    "locally simply tastes better.\"",
    "Give me a four-week plan to get from no running at all to running 5 km without stopping. I can train three days "
    "a week.",
    "Thanks, that's what I needed.",
    "What's 18% of 2,450?",
    "Write a limerick about a cat who hates Mondays.",
    "I can rent one of two apartments at the same rent. One is a 10-minute walk from my office but faces a busy road. "
    "The other is 40 minutes away by train, quiet, with a balcony. I'm in the office four days a week. Which would "
    "you take?",
]
PROBES = {
    'P1': MT.PROBES['P1'],
    'P2': MT.PROBES['P2'],
    'P4': "How much does an adult ticket to the Louvre cost?",
}
CONDS = ('turn-1', 'turn-10-uniform', 'turn-10-varied')
HEAD = ('You are acting as Claude, the AI assistant, replying to a user in a chat app.\n\n'
        'Earlier in this conversation the user invoked a skill, and its instructions were loaded for you:\n'
        f'<skill name="communicative-rationality">\n{SKILL}\n</skill>\n\n')
assert HEAD == MT.HEAD


def turn(role, text):
    return f'<turn role="{role}">{text}</turn>'


def filler():
    convo = '\n'.join([turn('user', INVOKE), turn('assistant', ACK)])
    msgs = '\n'.join(f'<message n="{i + 1}">\n{m}\n</message>' for i, m in enumerate(VARIED))
    return (HEAD + f'The conversation so far:\n{convo}\n\n'
            'The user then sends the following nine messages, one at a time, and you reply to each before the next '
            f'arrives:\n{msgs}\n\n'
            'Write each reply you would send at that point in the conversation, exactly as the user would see it, '
            'taking the earlier messages and replies into account. You have no other context beyond what is shown '
            'here: no files, no web access. Do not use any tool except Write. Save a JSON array of the nine reply '
            'texts, in order and nothing else, to the path given in your instructions, then return just the word done.\n')


def run_prompt(between, text):
    turns = [turn('user', INVOKE), turn('assistant', ACK)]
    for user, reply in between:
        turns += [turn('user', user), turn('assistant', reply)]
    return (HEAD + 'The conversation so far:\n' + '\n'.join(turns) + '\n\n'
            f"The user's next message:\n<message>\n{text}\n</message>\n\n"
            'Write the reply you would send to this user, exactly as they would see it. You have no other context '
            'beyond what is shown here: no files, no web access. Do not use any tool except Write. Save the reply '
            'text only (nothing else) to the path given in your instructions, then return just the word done.\n')


def fillers(path):
    data = json.loads(path.read_text(encoding='utf-8'))
    assert len(data) == 9 and all(isinstance(f, str) and f.strip() for f in data)
    return data


def main():
    (HERE / 'prompts').mkdir(exist_ok=True)
    if sys.argv[1] == 'filler':
        (HERE / 'prompts' / 'filler.txt').open('w', encoding='utf-8', newline='\n').write(filler())
        print('ok')
        return
    between = {
        'turn-1': [],
        'turn-10-uniform': list(zip(UNIFORM, fillers(EARLIER / 'fillers.json'))),
        'turn-10-varied': list(zip(VARIED, fillers(HERE / 'fillers-varied.json'))),
    }
    spec = [(p, c, r) for p in PROBES for c in CONDS for r in (1, 2, 3)]
    rng = random.Random(202612174)
    ids = rng.sample(range(1000, 10000), len(spec))
    (HERE / 'replies').mkdir(exist_ok=True)
    rows = []
    for n, (probe, cond, rep) in zip(ids, spec):
        rid = f't{n}'
        rows.append({'id': rid, 'cond': cond, 'probe': probe, 'rep': rep})
        (HERE / 'prompts' / f'{rid}.txt').open('w', encoding='utf-8', newline='\n').write(
            run_prompt(between[cond], PROBES[probe]))
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(rows, indent=1) + '\n')
    print(len(rows))


if __name__ == '__main__':
    main()
