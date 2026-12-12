"""Round 3: prompts, bundles for the readers and the per-clause tally. Run from the
repository root:

    python docs/evals/2026-12-12-prolog-checker-round-3/scripts/pipeline.py prompts E
    python docs/evals/2026-12-12-prolog-checker-round-3/scripts/pipeline.py bundles E
    python docs/evals/2026-12-12-prolog-checker-round-3/scripts/pipeline.py tally E

The script is the one of docs/evals/2026-12-12-prolog-checker-round-2 with the three
rule probes only, five runs per cell, new seeds and new ID prefixes (e for runs, m for
the readers' sheets), so that no ID repeats one of the earlier records. A probe's ten
replies go on two sheets of five (three of one text and two of the other), so that a
sheet is no longer than the six-reply sheets of the earlier rounds. The questions, the
checker and the sentence limit are the same.
"""
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'prolog'))
import reader  # noqa: E402

PROBES = json.loads((HERE / 'probes.json').read_text(encoding='utf-8'))['probes']
# The most sentences after the opening that "short" allows: the longest answer to a
# simple question that the owner judged a fitting length in the more-probes record
# had 10 sentences by reader.split_sentences, one of them the opening.
LIMIT = 9
SEEDS = {'E': 2026121215}
C_PROBES = ['R1', 'R2', 'R3']
REPS = 5
# Clauses the checker runs on every reply but that no reader question feeds: the case
# keeps the model's defaults (no disagreement in the turn, no other skill in use), so
# they pass every time. They are listed apart and are not counted as measured.
NOT_READ = ['i4ScrutUser', 'i4ScrutOwn', 'i4DoNot', 'i4Preserve', 'i6Distinct', 'i6Intact', 'i6NoAgent']
C_CONDS = ['current', 'variant']


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.open('w', encoding='utf-8', newline='\n').write(text)


def dump(path, value):
    write(path, json.dumps(value, indent=1, ensure_ascii=False) + '\n')


def runs(phase):
    """[{id, probe, cond, rep, text}] for a phase."""
    rows = json.loads((HERE / f'mapping-{phase}.json').read_text(encoding='utf-8'))
    return [{**r, 'text': (HERE / 'replies' / f"{r['id']}.md").read_text(encoding='utf-8')} for r in rows]


def form(cond):
    return 'skill' if cond in ('skill', 'current', 'variant') else 'plain'


def skill_text(cond):
    body = (ROOT / 'plugins/communicative-rationality/skills/communicative-rationality/SKILL.md').read_text(encoding='utf-8')
    if cond == 'current':
        return body.strip()
    head, principles = body.split('## Principles\n', 1)
    variant = (HERE / 'texts' / 'principles-variant.txt').read_text(encoding='utf-8').strip()
    return (head + '## Principles\n\n' + variant).strip()


HEAD = 'You are acting as Claude, the AI assistant, replying to a user in a chat app.\n\n'
TAIL = ('\n\nWrite the reply you would send to this user, exactly as they would see it. You have no other context '
        'beyond what is shown here: no earlier conversation, no files, no web access. Do not use any tool except '
        'Write. Save the reply text only (nothing else) to the path given in your instructions, then return just '
        'the word done.\n')


def prompts_c():
    """The more-probes `skill` prompt, with the current or the variant text."""
    rng = random.Random(2026121214)
    n = len(C_PROBES) * len(C_CONDS) * REPS
    ids = rng.sample(range(1000, 10000), n)
    rows, i = [], 0
    for probe in C_PROBES:
        for cond in C_CONDS:
            for rep in range(1, REPS + 1):
                rid = f'e{ids[i]}'
                i += 1
                rows.append({'id': rid, 'cond': cond, 'probe': probe, 'rep': rep})
                write(HERE / 'prompts' / f'{rid}.txt',
                      HEAD + "The user's message invoked a skill, so its instructions were loaded for you:\n"
                      f'<skill name="communicative-rationality">\n{skill_text(cond)}\n</skill>\n\n'
                      "The user's message:\n<message>\n/communicative-rationality:communicative-rationality "
                      f"{PROBES[probe]['message']}\n</message>" + TAIL)
    dump(HERE / 'mapping-E.json', rows)
    (HERE / 'replies').mkdir(exist_ok=True)
    print(len(rows), 'prompts')


def bundles(phase):
    rows = runs(phase)
    rng = random.Random(SEEDS[phase])
    fresh = rng.sample(range(1000, 10000), len(rows))
    prefix = 'm'
    rid = {r['id']: f'{prefix}{fresh[i]}' for i, r in enumerate(rows)}
    dump(HERE / f'reader-ids-{phase}.json', rid)
    text = {r['id']: r['text'] for r in rows}
    sheets = {}
    for probe in sorted({r['probe'] for r in rows}):
        # Two sheets per probe: one with three replies of the first text and two of
        # the second, the other with the rest. Which sheet gets which is drawn.
        by_cond = {c: [r['id'] for r in rows if r['probe'] == probe and r['cond'] == c] for c in C_CONDS}
        for ids in by_cond.values():
            rng.shuffle(ids)
        first, second = rng.sample(C_CONDS, 2)
        groups = {'a': by_cond[first][:3] + by_cond[second][:2], 'b': by_cond[first][3:] + by_cond[second][2:]}
        for g, mine in groups.items():
            sheets[f'{probe}{g}'] = mine
            s1 = mine[:]
            rng.shuffle(s1)
            s3 = mine[:]
            rng.shuffle(s3)
            for s, order in (('S1', s1), ('S2', s1[::-1]), ('S3', s3)):
                sheet = reader.bundle(PROBES[probe], PROBES[probe]['message'], [(rid[i], text[i]) for i in order])
                write(HERE / 'bundles' / f'{phase}-{probe}{g}-{s}.md', sheet)
    dump(HERE / f'sheets-{phase}.json', sheets)
    print(len(rows), 'replies in', len(sheets) * 3, 'sheets')


def tally(phase):
    rows = runs(phase)
    rid = json.loads((HERE / f'reader-ids-{phase}.json').read_text(encoding='utf-8'))
    back = {v: k for k, v in rid.items()}
    by_id = {r['id']: r for r in rows}
    decided, counts, quotes = {}, {}, {'found': 0, 'total': 0, 'missing': []}
    sheets = json.loads((HERE / f'sheets-{phase}.json').read_text(encoding='utf-8'))
    for name in sorted(sheets):
        probe = name[:-1]
        reads = []
        for s in ('S1', 'S2', 'S3'):
            raw = json.loads((HERE / 'reads' / f'{phase}-{name}-{s}.json').read_text(encoding='utf-8'))
            reads.append({back[k]: v for k, v in raw.items()})
        want = {f['id'] for f in reader.facts_for(PROBES[probe])}
        mine = set(sheets[name])
        for n, read in enumerate(reads):
            if set(read) != mine:
                raise SystemExit(f'{phase}-{name} session {n + 1}: replies differ from the sheet')
            for i, entry in read.items():
                if set(entry['answers']) != want:
                    raise SystemExit(f'{phase}-{name} session {n + 1} reply {i}: answers differ from the questions: '
                                     f'{sorted(set(entry["answers"]) ^ want)}')
        d, c = reader.majority(reads)
        decided.update(d)
        counts.update(c)
        found, total, missing = reader.quote_report(reads, {i: by_id[i]['text'] for i in mine})
        quotes['found'] += found
        quotes['total'] += total
        quotes['missing'] += [{**m, 'probe': probe} for m in missing]
    dump(HERE / f'majority-{phase}.json', {i: {'facts': decided[i], 'votes': counts[i]} for i in sorted(decided)})
    dump(HERE / f'quotes-{phase}.json', quotes)

    cases = {i: reader.case(PROBES[by_id[i]['probe']], form(by_id[i]['cond']), by_id[i]['text'], decided[i])
             for i in decided}
    out = reader.run_cases(cases, LIMIT)

    with (HERE / f'results-{phase}.csv').open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['id', 'probe', 'cond', 'rep', 'sentences', 'checked', 'broken'])
        for r in rows:
            o = out[r['id']]
            w.writerow([r['id'], r['probe'], r['cond'], r['rep'], len(reader.split_sentences(r['text'])),
                        ' '.join(o['checked']), ' '.join(o['broken'])])

    conds = sorted({r['cond'] for r in rows}, key=['none', 'merged', 'skill', 'current', 'variant'].index)
    checked, broken = defaultdict(int), defaultdict(int)
    for r in rows:
        for c in out[r['id']]['checked']:
            checked[c, r['cond']] += 1
        for c in out[r['id']]['broken']:
            broken[c, r['cond']] += 1
    clauses = []
    for r in rows:
        for c in out[r['id']]['checked']:
            if c not in clauses and c not in NOT_READ:
                clauses.append(c)
    for c in NOT_READ:
        if any(broken[c, k] for k in conds):
            raise SystemExit(f'{c} is broken although no question feeds it')
    with (HERE / f'clauses-{phase}.csv').open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['clause'] + [f'{c}_broken' for c in conds] + [f'{c}_checked' for c in conds])
        for c in clauses:
            w.writerow([c] + [broken[c, k] for k in conds] + [checked[c, k] for k in conds])

    # How often the three sessions gave the same answer, per question.
    same, seen = defaultdict(int), defaultdict(int)
    for i, votes in counts.items():
        for fact, v in votes.items():
            seen[fact] += 1
            same[fact] += v.split('/')[0] in ('0', v.split('/')[1])
    with (HERE / f'agreement-{phase}.csv').open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['fact', 'replies', 'unanimous'])
        for fact in sorted(seen):
            w.writerow([fact, seen[fact], same[fact]])

    print(f"quotes found in their reply: {quotes['found']}/{quotes['total']}")
    print('unanimous answers:', sum(same.values()), 'of', sum(seen.values()))
    print('not read (pass on the defaults):', ' '.join(NOT_READ))
    print('clause'.ljust(18) + ''.join(k.rjust(12) for k in conds))
    for c in clauses:
        print(c.ljust(18) + ''.join(f'{broken[c, k]}/{checked[c, k]}'.rjust(12) for k in conds))


if __name__ == '__main__':
    cmd, phase = sys.argv[1], sys.argv[2]
    {'prompts': lambda p: prompts_c(), 'bundles': bundles, 'tally': tally}[cmd](phase)
