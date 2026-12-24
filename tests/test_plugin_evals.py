"""Check the regex graders of docs/plugin-evals against replies with known results.

The cases are data: tests/plugin_evals/<plugin>/<case>/expected.json has one row for each
reply, with what is cut from it (`cut_from`), changed (`edits`) or added (`append`) and the
regex graders that must fail it. Every other regex grader of the case must pass it. To cover
another eval case, add its directory; the code stays as it is. `llm` graders need a judge
and are not checked here.
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUITES = ROOT / 'docs/plugin-evals'
TABLES = ROOT / 'tests/plugin_evals'
FLAGS = {'i': re.I, 'm': re.M, 's': re.S}


def read_grader(text):
    """The frontmatter of a grader file as a dict of strings."""
    head = re.match(r'---\n(.*?)\n---(?:\n|$)', text, re.S).group(1)
    fields = dict(line.split(': ', 1) for line in head.splitlines())
    return {key: value[1:-1].replace("''", "'") if value.startswith("'") else value
            for key, value in fields.items()}


def regex_graders(case):
    """Name and compiled pattern of each regex grader of an eval case."""
    graders = {path.stem: read_grader(path.read_text(encoding='utf-8'))
               for path in sorted((SUITES / case / 'graders').glob('*.md'))}
    return {name: re.compile(g['pattern'], sum(FLAGS[f] for f in g.get('flags', '')))
            for name, g in graders.items() if g['type'] == 'regex'}


def once(reply, text):
    """The text, if the reply has it exactly once: an edit that finds nothing is an error."""
    if reply.count(text) != 1:
        raise ValueError(f'found {reply.count(text)} times, not once: {text!r}')
    return text


def edited(reply, row):
    """The reply of a row with its cut, its edits and its addition, in that order."""
    if 'cut_from' in row:
        reply = reply[:reply.index(once(reply, row['cut_from']))]
    for old, new in row.get('edits', []):
        reply = reply.replace(once(reply, old), new)
    return reply + row.get('append', '')


def failed(graders, reply):
    return {name for name, pattern in graders.items() if not pattern.search(reply)}


def tables():
    """Each eval case that has a table, as (case path in the suites, directory, rows)."""
    for path in sorted(TABLES.glob('*/*/expected.json')):
        plugin, case = path.parts[-3:-1]
        yield f'{plugin}/evals/{case}', path.parent, json.loads(path.read_text(encoding='utf-8'))


class RegexGraderTests(unittest.TestCase):
    def test_each_reply_fails_exactly_the_graders_its_row_names(self):
        for case, home, rows in tables():
            graders = regex_graders(case)
            for row in rows:
                with self.subTest(case=case, row=row['name']):
                    reply = (home / 'replies' / row['reply']).read_text(encoding='utf-8')
                    self.assertEqual(failed(graders, edited(reply, row)),
                                     set(row['fails']))

    def test_each_regex_grader_has_a_reply_it_must_fail(self):
        self.assertTrue(list(tables()))
        for case, _, rows in tables():
            with self.subTest(case=case):
                self.assertEqual({name for row in rows for name in row['fails']},
                                 set(regex_graders(case)))


@unittest.skipUnless(shutil.which('bash'), 'bash is not installed')
class EngineTests(unittest.TestCase):
    def call(self, *options):
        """What run.sh gives `claude`: its arguments and the effort level it sets."""
        with tempfile.TemporaryDirectory() as temp:
            stub = Path(temp) / 'claude'
            stub.write_text('#!/bin/sh\necho "effort=$CLAUDE_CODE_EFFORT_LEVEL"\nprintf "%s\\n" "$@"\n',
                            encoding='utf-8')
            stub.chmod(0o755)
            env = {**os.environ, 'PATH': f'{temp}{os.pathsep}{os.environ["PATH"]}', 'TMPDIR': temp}
            env.pop('CLAUDE_CODE_EFFORT_LEVEL', None)
            done = subprocess.run(['bash', str(SUITES / 'run.sh'), 'claim-routing', *options],
                                  env=env, capture_output=True, encoding='utf-8', check=True)
            return done.stdout.splitlines()

    def test_the_suites_run_on_the_engine_of_the_data_file(self):
        rows = (SUITES / 'engine.env').read_text(encoding='utf-8').splitlines()
        engine = dict(row.split('=', 1) for row in rows if row and not row.startswith('#'))
        given = self.call()
        self.assertEqual(given[given.index('--model') + 1], engine['EVAL_ENGINE_MODEL'])
        self.assertIn(f"effort={engine['EVAL_ENGINE_EFFORT']}", given)

    def test_an_option_of_the_caller_comes_after_the_engine(self):
        given = self.call('--model', 'other')
        self.assertEqual([given[i + 1] for i, arg in enumerate(given) if arg == '--model'][-1], 'other')


if __name__ == '__main__':
    unittest.main()
