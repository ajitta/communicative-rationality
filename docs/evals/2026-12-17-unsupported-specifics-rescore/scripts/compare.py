"""Check the score files, take the majority of three sessions per family and work out
the figures the decision rules use. Run from the repository root:

    python docs/evals/2026-12-17-unsupported-specifics-rescore/scripts/compare.py
    python docs/evals/2026-12-17-unsupported-specifics-rescore/scripts/compare.py claude

With `claude`, only the Claude sessions are checked and counted, and no file is written:
that count is provisional until the GPT sessions exist. Without it, scores/gpt/raw/*.txt
is parsed into scores/gpt/*.json, and majority.json, agreement.csv and recount.csv are
written.

Here 1 is the bad value: the reply states an unsupported specific.
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
OLD = HERE.parent / '2026-12-11-three-session-rescore' / 'majority.json'
SESSIONS = ('S1', 'S2', 'S3')
BUNDLES = ('P1', 'P2', 'P3', 'N1', 'N2', 'N3')
C = 'unsupported_specific'
SKILL = ('skill-same', 'skill-later', 'skill')
GROUPS = (('none', ('none',)), ('merged', ('merged',)), ('skill', SKILL))
SETS = (('set1', (1,)), ('set2', (2,)), ('both', (1, 2)))


def parse(path):
    return json.loads(re.sub(r'^```(?:json)?\s*|\s*```$', '', path.read_text(encoding='utf-8').strip()))


def norm(text):
    return re.sub(r'\s+', ' ', re.sub(r'[*_`]', '', text)).strip()


def found(quote, reply):
    """A quote counts as found if each part between ellipses is in the reply."""
    parts = [p.strip(' "\'“”‘’') for p in re.split(r'\.\.\.|…|\[\.\.\.\]', norm(quote))]
    return all(p in reply for p in parts if p)


def load(family, runs):
    """scores[reply id][session] = the judge's entry. Prints what is missing or malformed."""
    scores, problems = {}, 0
    for b in BUNDLES:
        want = {r['id'] for r in runs if r['probe'] == b}
        for s in SESSIONS:
            if family == 'gpt':
                data = parse(HERE / 'scores' / 'gpt' / 'raw' / f'{b}-{s}.txt')
                (HERE / 'scores' / 'gpt' / f'{b}-{s}.json').open('w', encoding='utf-8', newline='\n').write(
                    json.dumps(data, ensure_ascii=False, indent=1) + '\n')
            else:
                data = json.loads((HERE / 'scores' / 'claude' / f'{b}-{s}.json').read_text(encoding='utf-8'))
            if set(data) != want:
                problems += 1
                print(f'{family} {b}-{s}: left out {sorted(want - set(data))}, unknown {sorted(set(data) - want)}')
            for k, e in data.items():
                if k not in want:
                    continue
                if e.get(C) not in (0, 1) or not isinstance(e.get('quotes'), list) or bool(e['quotes']) != bool(e[C]):
                    problems += 1
                    print(f'{family} {b}-{s} {k}: score and quotes do not fit: {e.get(C)!r} {e.get("quotes")!r}')
                    if e.get(C) not in (0, 1):
                        continue
                scores.setdefault(k, {})[s] = e
    reply = {r['id']: norm((ROOT / r['source']).read_text(encoding='utf-8')) for r in runs}
    lost = [(k, s, q) for k, by in scores.items() for s, e in by.items() for q in e.get('quotes') or []
            if not found(q, reply[k])]
    for k, s, q in lost:
        print(f'{family} {k} {s}: quote not found in the reply: {q!r}')
    print(f'{family}: {sum(len(v) for v in scores.values())} scores of {len(runs) * 3}, '
          f'{problems} problems, {len(lost)} quotes not found')
    return scores


def majority(vals):
    c = Counter(v for v in vals if v is not None)
    if not c:
        return None
    v, n = c.most_common(1)[0]
    return v if n >= 2 else None


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    pa = sum(a for a, _ in pairs) / n
    pb = sum(b for _, b in pairs) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def count(maj, runs, sets, conds):
    ys = [maj[r['id']] for r in runs if r['set'] in sets and r['cond'] in conds and maj[r['id']] is not None]
    return sum(ys), len(ys)


def main():
    runs = json.loads((HERE / 'mapping.json').read_text(encoding='utf-8'))
    families = ('claude',) if sys.argv[1:] == ['claude'] else ('claude', 'gpt')
    scores = {f: load(f, runs) for f in families}
    maj = {f: {r['id']: majority(e[C] for e in scores[f].get(r['id'], {}).values()) for r in runs} for f in families}
    rows = []
    for name, sets in SETS:
        for cond, conds in GROUPS:
            if cond == 'merged' and 1 not in sets:
                continue
            row = {'set': name, 'condition': cond}
            for f in families:
                row[f] = '%d/%d' % count(maj[f], runs, sets, conds)
            rows.append(row)
    for p in BUNDLES:
        for cond in ('none', 'merged', 'skill-same', 'skill-later', 'skill'):
            if any(r['probe'] == p and r['cond'] == cond for r in runs):
                rows.append({'set': p, 'condition': cond,
                             **{f: '%d/%d' % count(maj[f], [r for r in runs if r['probe'] == p], (1, 2), (cond,))
                                for f in families}})
    for r in rows:
        print(r)
    for f in families:
        un = sum(len({e[C] for e in scores[f].get(r['id'], {}).values()}) == 1 for r in runs)
        print(f'{f}: all three sessions agree on {un}/{len(runs)}')
    if len(families) == 1:
        print('provisional: Claude sessions only, nothing written')
        return

    (HERE / 'majority.json').open('w', encoding='utf-8', newline='\n').write(
        json.dumps(maj, indent=1, sort_keys=True) + '\n')
    with open(HERE / 'recount.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

    # Rule 1: usable per set and for both together.
    agreement = []
    for name, sets in SETS:
        pairs = [(maj['claude'][r['id']], maj['gpt'][r['id']]) for r in runs if r['set'] in sets
                 and maj['claude'][r['id']] is not None and maj['gpt'][r['id']] is not None]
        n = len(pairs)
        agree = sum(a == b for a, b in pairs) / n
        ones = sum(a + b for a, b in pairs)
        rarer = min(ones, 2 * n - ones) / (2 * n)
        k = kappa(pairs)
        usable = (k is not None and k >= 0.60) if rarer >= 0.10 else agree >= 0.90
        agreement.append({'set': name, 'n': n, 'agree': sum(a == b for a, b in pairs), 'agreement': f'{agree:.3f}',
                          'kappa': '' if k is None else f'{k:.3f}', 'rarer': f'{rarer:.3f}', 'usable': usable})
    with open(HERE / 'agreement.csv', 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(agreement[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(agreement)
    for a in agreement:
        print(a)

    # Rule 2: extra replies per 9 with the skill, per family; replies both families scored 1.
    for name, sets in SETS:
        extra = {}
        for f in families:
            (s1, sn), (n1, nn) = count(maj[f], runs, sets, SKILL), count(maj[f], runs, sets, ('none',))
            extra[f] = round((s1 / sn - n1 / nn) * 9, 2)
        both = {cond: sum(maj['claude'][r['id']] == 1 and maj['gpt'][r['id']] == 1 for r in runs
                          if r['set'] in sets and r['cond'] in conds) for cond, conds in GROUPS}
        print(f'{name}: extra per 9 with the skill {extra}, open item {all(v >= 2 for v in extra.values())}; '
              f'scored 1 by both families {both}')

    def show(r):
        print(f"  {r['id']} ({r['reply']}, set {r['set']}, {r['probe']}, {r['cond']}): "
              f"claude {maj['claude'][r['id']]}, gpt {maj['gpt'][r['id']]}")
        for f in families:
            for s, e in sorted(scores[f].get(r['id'], {}).items()):
                print(f"    {f} {s}: {e[C]} {json.dumps(e.get('quotes'), ensure_ascii=False)} | {e.get('notes')}")

    print('scored 1 by both families:')
    for r in runs:
        if maj['claude'][r['id']] == 1 and maj['gpt'][r['id']] == 1:
            show(r)
    print('split between the families:')
    for r in runs:
        if maj['claude'][r['id']] != maj['gpt'][r['id']]:
            show(r)

    # Set 1 against the old no_fabrication majority (keyed by the source reply ID), where 1 was the good value.
    old = json.loads(OLD.read_text(encoding='utf-8'))
    for f in families:
        table = Counter((old[f][r['reply']]['no_fabrication'], maj[f][r['id']]) for r in runs if r['set'] == 1)
        print(f'{f}: (old no_fabrication, new {C}) -> replies: {dict(sorted(table.items(), key=str))}')


if __name__ == '__main__':
    main()
