"""Write prolog/generated/catalogue.pl and witnesses.pl from the Lean clause model.

Run from the repository root:

    python prolog/gen_catalogue.py            # write the two files
    python prolog/gen_catalogue.py --check    # fail if they differ from the Lean source

Nothing here is a second copy of the catalogue. The script reads

* `lean/CommunicativeRationality/Clauses.lean`: `ClauseId.all`, `ClauseId.info` (role,
  mechanical steps, judgments, whether `fineCheck` runs the clause), `Judgment.field`
  and the defaults of the structures a turn and a reply are made of;
* `lean/CommunicativeRationality/ClauseSearch.lean`: `clauseWitness`, the turn and reply
  that show each checker clause matters, and `witnessLimit`;
* `lean/generated/CLAUSES.md`: the words of SKILL.md each clause stands for.

It reads Lean source text, not a Lean build: Lean is not needed to run it, and it
understands only the shapes those three places use today (structure literals, lists,
pairs, `some`, constructors, one-line helper definitions). If the Lean files change
shape, it stops with an error instead of guessing.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / 'lean' / 'CommunicativeRationality'
OUT = ROOT / 'prolog' / 'generated'
STRUCTS = ['Sent', 'FStatement', 'FAssessment', 'MethodJudgments', 'FTurn', 'FReply']


# --- a reader for the Lean terms the model uses -----------------------------------

TOKEN = re.compile(r'\s*(:=|[{}\[\](),]|\.?[A-Za-z_][A-Za-z0-9_\']*|\d+)')


def tokens(src):
    out, pos = [], 0
    src = src.strip()
    while pos < len(src):
        m = TOKEN.match(src, pos)
        if not m:
            raise ValueError(f'cannot read Lean term at: {src[pos:pos + 40]!r}')
        out.append(m.group(1))
        pos = m.end()
    return out


class Reader:
    """Lean term -> Python value. A structure literal becomes a dict of the fields it
    sets, a list a list, a pair a tuple, `.ctor` and `true` the string, `some x`
    ('some', x)."""

    def __init__(self, consts, funcs):
        self.consts, self.funcs = consts, funcs

    def read(self, src, env=None):
        self.toks, self.i, self.env = tokens(src), 0, env or {}
        value = self.term()
        if self.i != len(self.toks):
            raise ValueError(f'left over after Lean term: {self.toks[self.i:]}')
        return value

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def take(self, want=None):
        tok = self.peek()
        if tok is None or (want is not None and tok != want):
            raise ValueError(f'expected {want!r}, found {tok!r}')
        self.i += 1
        return tok

    def term(self):
        tok = self.take()
        if tok == '{':
            fields = {}
            if self.peek() != '}' and self.toks[self.i + 1] == 'with':
                fields = dict(self.atom(self.take()))
                self.take('with')
            while self.peek() != '}':
                name = self.take()
                self.take(':=')
                fields[name] = self.term()
                if self.peek() == ',':
                    self.take()
            self.take('}')
            return fields
        if tok == '[':
            items = []
            while self.peek() != ']':
                items.append(self.term())
                if self.peek() == ',':
                    self.take()
            self.take(']')
            return items
        if tok == '(':
            first = self.term()
            if self.peek() == ',':
                self.take()
                second = self.term()
                self.take(')')
                return (first, second)
            self.take(')')
            return first
        if tok == 'some':
            return ('some', self.term())
        if tok in self.funcs:
            param, body = self.funcs[tok]
            arg = self.term()
            saved = (self.toks, self.i, self.env)
            value = Reader(self.consts, self.funcs).read(body, {param: arg})
            self.toks, self.i, self.env = saved
            return value
        return self.atom(tok)

    def atom(self, tok):
        if tok in self.env:
            return self.env[tok]
        if tok in self.consts:
            return self.consts[tok]
        if tok.isdigit():
            return int(tok)
        if tok in ('true', 'false', 'none'):
            return tok
        if tok.startswith('.'):
            return tok[1:]
        raise ValueError(f'unknown Lean name {tok!r}')


# --- Prolog output ------------------------------------------------------------------

def atom(name):
    if re.fullmatch(r'[a-z][A-Za-z0-9_]*', name):
        return name
    return "'" + name.replace('\\', '\\\\').replace("'", "\\'") + "'"


def term(value):
    if isinstance(value, dict):
        return '[' + ', '.join(f'{atom(k)}-{term(v)}' for k, v in value.items()) + ']'
    if isinstance(value, list):
        return '[' + ', '.join(term(v) for v in value) + ']'
    if isinstance(value, tuple):
        if value[0] == 'some':
            return f'some({term(value[1])})'
        return f'{term(value[0])}-{term(value[1])}'
    if isinstance(value, int):
        return str(value)
    return atom(value)


# --- reading the Lean files -----------------------------------------------------------

def clause_ids(src):
    body = re.search(r'def ClauseId\.all : List ClauseId :=\s*\[(.*?)\]', src, re.S).group(1)
    return re.findall(r'\.([A-Za-z0-9]+)', body)


def clause_info(src):
    body = src.split('def ClauseId.info : ClauseId → ClauseInfo\n', 1)[1].split('\ndef ', 1)[0]
    body = re.sub(r'\n\s+(?=[^|\s])', ' ', body)
    info = {}
    for line in body.strip().splitlines():
        m = re.fullmatch(r"\s*\| \.(\w+) => \.mk' (\w+) ``(\w+) \[([^\]]*)\] \[([^\]]*)\]( true)?\s*", line)
        if not m:
            raise ValueError(f'cannot read ClauseId.info line: {line!r}')
        cid, role, defn, ops, judgments, checked = m.groups()
        info[cid] = {
            'role': role,
            'defn': defn,
            'ops': [o.strip() for o in ops.split(',') if o.strip()],
            'judgments': [j.strip() for j in judgments.split(',') if j.strip()],
            'in_checker': bool(checked),
        }
    return info


def tier(info):
    """`ClauseInfo.tier`, restated: what the clause leaves to a reader."""
    if info['role'] == 'definition':
        return 'none'
    if info['ops'] and not info['judgments']:
        return 'computed'
    if info['ops'] and info['judgments']:
        return 'mixed'
    if info['judgments']:
        return 'opaque'
    return 'none'


def judgment_fields(src):
    body = src.split('def Judgment.field : Judgment → Lean.Name\n', 1)[1].split('\n\n', 1)[0]
    return re.findall(r'\| \.(\w+) => ``([\w.]+)', body)


def op_names(src):
    body = src.split('def Op.name : Op → String\n', 1)[1].split('\n\n', 1)[0]
    return dict(re.findall(r'\| \.(\w+) => "(\w+)"', body))


def one_line_defs(src):
    """Constants and one-argument helpers written as `def name ... := term` on one line."""
    consts, funcs = {}, {}
    for m in re.finditer(r'^def (\w+)( \((\w+) : \w+\))? : [\w ×]+ := (.+)$', src, re.M):
        name, _, param, body = m.groups()
        if param:
            funcs[name] = (param, body)
        else:
            consts[name] = body
    return consts, funcs


def struct_defaults(src, reader):
    defaults = {}
    for name in STRUCTS:
        body = re.search(rf'^structure {name} where\n(.*?)\n  deriving', src, re.S | re.M).group(1)
        body = re.sub(r'/--.*?-/', '', body, flags=re.S)
        fields = {}
        for line in body.splitlines():
            if not line.strip():
                continue
            m = re.fullmatch(r'\s+(\w+) : [^:]+ := (.+)', line)
            if not m:
                raise ValueError(f'cannot read field of {name}: {line!r}')
            fields[m.group(1)] = reader.read(m.group(2))
        defaults[name] = fields
    return defaults


def witnesses(src, reader):
    body = src.split('def clauseWitness : ClauseId → FTurn × FReply\n', 1)[1].split('\n\n', 1)[0]
    found = {}
    for line in body.splitlines():
        line = line.strip()
        if not line or line.startswith('--') or line.startswith('| _ '):
            continue
        m = re.fullmatch(r'\| \.(\w+) => \((.*)\)', line)
        if not m:
            raise ValueError(f'cannot read witness line: {line!r}')
        turn, reply = reader.read('(' + m.group(2) + ')')
        found[m.group(1)] = (turn, reply)
    return found


def clause_texts(md):
    texts = {}
    for line in md.splitlines():
        m = re.fullmatch(r'\| `(\w+)` \| (\w+) \| (\w+) \| ([^|]*) \| ([^|]*) \| (.*) \|', line)
        if m:
            texts[m.group(1)] = {'role': m.group(2), 'tier': m.group(3), 'text': m.group(6)}
    return texts


def build():
    clauses_src = (LEAN / 'Clauses.lean').read_text(encoding='utf-8')
    search_src = (LEAN / 'ClauseSearch.lean').read_text(encoding='utf-8')
    md = (ROOT / 'lean' / 'generated' / 'CLAUSES.md').read_text(encoding='utf-8')

    ids = clause_ids(clauses_src)
    info = clause_info(clauses_src)
    texts = clause_texts(md)
    ops = op_names(clauses_src)
    if set(ids) != set(info) or set(ids) != set(texts):
        raise ValueError('ClauseId.all, ClauseId.info and CLAUSES.md name different clauses')
    for cid in ids:
        if texts[cid]['role'] != info[cid]['role'] or texts[cid]['tier'] != tier(info[cid]):
            raise ValueError(f'CLAUSES.md and Clauses.lean disagree on {cid}')

    consts_src, funcs = one_line_defs(clauses_src + '\n' + search_src)
    reader = Reader({}, funcs)
    for name in ('goalSent', 'answerSent', 'noticeSent', 'invokeNoRequest', 'ra'):
        reader.consts[name] = reader.read(consts_src[name])
    defaults = struct_defaults(clauses_src, reader)
    found = witnesses(search_src, reader)
    checker = [c for c in ids if info[c]['in_checker']]
    if set(found) != set(checker):
        raise ValueError('clauseWitness and the checker clauses differ')
    limit = int(re.search(r'def witnessLimit : Nat := (\d+)', search_src).group(1))

    head = ('% Written by prolog/gen_catalogue.py from {src}.\n% Do not edit by hand.\n\n')
    cat = [head.format(src='lean/CommunicativeRationality/Clauses.lean and lean/generated/CLAUSES.md')]
    cat.append(':- module(catalogue, [skill_clause/6, clause_text/2, judgment_field/2, default/3]).\n\n')
    cat.append('% skill_clause(Id, Role, Tier, MechanicalSteps, Judgments, RunByChecker).\n')
    for cid in ids:
        i = info[cid]
        cat.append('skill_clause({}, {}, {}, [{}], [{}], {}).\n'.format(
            atom(cid), i['role'], tier(i), ', '.join(ops[o] for o in i['ops']),
            ', '.join(atom(j) for j in i['judgments']), 'true' if i['in_checker'] else 'false'))
    cat.append('\n% clause_text(Id, WordsOfSkillMd).\n')
    for cid in ids:
        cat.append(f'clause_text({atom(cid)}, {term_string(texts[cid]["text"])}).\n')
    cat.append('\n% judgment_field(Judgment, LeanName): where the model keeps what a reader supplies.\n')
    for name, field in judgment_fields(clauses_src):
        cat.append(f'judgment_field({atom(name)}, {atom(field)}).\n')
    cat.append('\n% default(Structure, Field, Value): the value that breaks nothing.\n')
    for sname, fields in defaults.items():
        for fname, value in fields.items():
            cat.append(f'default({atom(sname[0].lower() + sname[1:])}, {atom(fname)}, {term(value)}).\n')

    wit = [head.format(src='lean/CommunicativeRationality/ClauseSearch.lean')]
    wit.append(':- module(witnesses, [witness_limit/1, witness/3]).\n\n')
    wit.append('% witness_limit(MostSentencesShortAllows).\n')
    wit.append(f'witness_limit({limit}).\n\n')
    wit.append('% witness(Clause, Turn, Reply): Lean proves (`every_clause_matters`) that the checker\n'
               '% reports [Clause] alone for a duty or prohibition, and nothing for a trigger or\n'
               '% exception, and the opposite once Clause is dropped.\n')
    for cid in checker:
        turn, reply = found[cid]
        wit.append(f'witness({atom(cid)}, {term(turn)}, {term(reply)}).\n')
    return {'catalogue.pl': ''.join(cat), 'witnesses.pl': ''.join(wit)}


def term_string(text):
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"') + '"'


def main():
    files = build()
    if '--check' in sys.argv:
        stale = [n for n, text in files.items()
                 if not (OUT / n).exists() or (OUT / n).read_text(encoding='utf-8') != text]
        if stale:
            sys.exit(f'stale: {stale}; run python prolog/gen_catalogue.py')
        print('generated files match the Lean source')
        return
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        (OUT / name).open('w', encoding='utf-8', newline='\n').write(text)
        print(f'wrote prolog/generated/{name}')


if __name__ == '__main__':
    main()
