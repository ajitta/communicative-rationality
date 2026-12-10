"""Build the three-session bundles from the rubric-v2 bundles (order A), same IDs.
Run from the repository root:

    python docs/evals/2026-12-11-three-session-rescore/scripts/build_bundles.py

S1 keeps order A, S2 reverses it, S3 is a seeded shuffle. Writes
bundles/<bundle>-S<n>.md (GPT, returns JSON) and bundles/<bundle>-S<n>.subagent.md
(Claude subagent, writes a file).
"""
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
V2 = HERE.parent / '2026-12-10-rubric-v2' / 'bundles'


def split(text):
    head, rest = text.split('\n## Reply ', 1)
    replies = ['## Reply ' + r for r in ('\n## Reply ' + rest).split('\n## Reply ')[1:]]
    return head, [r.rstrip('\n') + '\n' for r in replies]


def main():
    rng = random.Random(20261211)
    out = HERE / 'bundles'
    out.mkdir(exist_ok=True)
    for name in ('SF-P1', 'SF-P2', 'SF-P3', 'SC-E', 'SC-Q'):
        texts = {kind: (V2 / f'{name}{kind}.md').read_text(encoding='utf-8') for kind in ('', '.subagent')}
        _, replies = split(texts[''])
        s3 = list(range(len(replies)))
        rng.shuffle(s3)
        orders = {'S1': list(range(len(replies))), 'S2': list(reversed(range(len(replies)))), 'S3': s3}
        for kind, text in texts.items():
            head, reps = split(text)
            assert len(reps) == 12
            for s, order in orders.items():
                body = head + '\n' + '\n'.join(reps[i] for i in order)
                (out / f'{name}-{s}{kind}.md').open('w', encoding='utf-8', newline='\n').write(body)
    print('ok')


if __name__ == '__main__':
    main()
