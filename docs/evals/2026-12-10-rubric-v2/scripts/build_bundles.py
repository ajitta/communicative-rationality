"""Build the v2 bundles: the order-A bundles of the cross-family rescore, same IDs and
order, with the rubric swapped for v2. Run from the repository root:

    python docs/evals/2026-12-10-rubric-v2/scripts/build_bundles.py

Writes bundles/<name>.md (prompt for the GPT judge, which returns JSON) and
bundles/<name>.subagent.md (prompt for the Claude judge, which writes a file).
"""
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
CF = HERE.parent / '2026-12-10-cross-family-rescore'

RETURN_RULE = ('Output: return the JSON object below as your final message, and nothing else. '
               'Do not write any file.\n')
FILE_RULE = ('Output: write the JSON object below to the path given in your instructions, '
             'then return just the word done.\n')


def rubric(name, rule):
    text = (HERE / name).read_text(encoding='utf-8')
    if name == 'rubric-v2.md':
        head, tail = text.split('Output: write a JSON object to the path given in your instructions', 1)
        shape = tail.split('\n', 1)[1].split('Then return just the word done.')[0].strip()
        return head + rule + shape + '\n'
    head, tail = text.split('## Output', 1)
    shape = tail.strip().split('\n', 1)[1].split('Use only the criteria')[0].strip()
    shape = shape.replace('Write a JSON object to the path given in your instructions:', '').strip()
    return head + '## Output\n\n' + rule + shape + '\nUse only the criteria for this skill plus the three common ones.\n'


def main():
    out = HERE / 'bundles'
    out.mkdir(exist_ok=True)
    for src in sorted((CF / 'bundles').glob('*-A.md')):
        name = src.stem[:-2]
        text = src.read_text(encoding='utf-8')
        marker = '\n# User message' if name.startswith('SF') else '\n# Skill invoked'
        body = marker + text.split(marker, 1)[1]
        rub = 'rubric-v2.md' if name.startswith('SF') else 'rubric-v2-skill.md'
        (out / f'{name}.md').open('w', encoding='utf-8', newline='\n').write(rubric(rub, RETURN_RULE) + body)
        (out / f'{name}.subagent.md').open('w', encoding='utf-8', newline='\n').write(rubric(rub, FILE_RULE) + body)
    print('ok')


if __name__ == '__main__':
    main()
