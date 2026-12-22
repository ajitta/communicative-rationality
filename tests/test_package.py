import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins/communicative-rationality'
SKILL = PLUGIN / 'skills/communicative-rationality/SKILL.md'


def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def frontmatter(text):
    match = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not match:
        raise AssertionError('SKILL.md has no frontmatter')
    return match.group(1), text[match.end():]


class PackageTests(unittest.TestCase):
    def test_manifests_agree_on_name_and_version(self):
        claude = load(PLUGIN / '.claude-plugin/plugin.json')
        codex = load(PLUGIN / '.codex-plugin/plugin.json')
        portable = load(PLUGIN / 'plugin.json')
        market = market_entry('.claude-plugin/marketplace.json', 'communicative-rationality')
        head, _ = frontmatter(SKILL.read_text(encoding='utf-8'))
        skill_version = re.search(r'version:\s*"([^"]+)"', head).group(1)
        versions = {claude['version'], codex['version'], portable['version'], market['version'], skill_version}
        self.assertEqual(len(versions), 1, versions)
        names = {claude['name'], codex['name'], portable['name'], market['name']}
        self.assertEqual(names, {'communicative-rationality'})
        for manifest in (claude, codex, portable, market):
            self.assertEqual(manifest['description'], claude['description'])
        for manifest in (claude, codex, portable):
            self.assertEqual(manifest['license'], 'MIT')

    def test_marketplaces_point_at_the_plugin(self):
        self.assertEqual(
            market_entry('.claude-plugin/marketplace.json', 'communicative-rationality')['source'],
            './plugins/communicative-rationality')
        self.assertEqual(
            market_entry('.agents/plugins/marketplace.json',
                         'communicative-rationality')['source']['path'],
            './plugins/communicative-rationality')

    def test_both_marketplaces_list_the_two_plugins_and_nothing_else(self):
        plugins = sorted(p.name for p in (ROOT / 'plugins').iterdir() if p.is_dir())
        self.assertEqual(plugins, ['claim-routing', 'communicative-rationality'])
        for path in ('.claude-plugin/marketplace.json', '.agents/plugins/marketplace.json'):
            market = load(path)
            self.assertEqual(market['name'], 'communicative-rationality', path)
            self.assertEqual(sorted(p['name'] for p in market['plugins']), plugins, path)

    def test_skill_name_matches_directory(self):
        head, _ = frontmatter(SKILL.read_text(encoding='utf-8'))
        self.assertRegex(head, r'(?m)^name: communicative-rationality$')
        self.assertRegex(head, r'(?m)^description: .*invoked by name')

    def test_principles_equal_the_measured_text(self):
        _, body = frontmatter(SKILL.read_text(encoding='utf-8'))
        principles = body.split('## Principles\n', 1)[1].strip()
        source = load('docs/provenance.json')['principles']['source']
        measured = (ROOT / source).read_text(encoding='utf-8').strip()
        self.assertEqual(principles, measured)

    def test_one_skill_only(self):
        self.assertEqual(len(list(PLUGIN.rglob('SKILL.md'))), 1)

    def test_the_skill_is_the_only_distribution_form(self):
        for path in ('instructions/communicative-rationality.md',
                     '.cursor/rules/communicative-rationality.mdc'):
            self.assertFalse((ROOT / path).exists(), path)
        forms = [f['path'] for f in load('docs/provenance.json')['distribution_forms']]
        self.assertEqual(forms, [SKILL.relative_to(ROOT).as_posix()])

    def test_readme_zip_links_use_the_current_version(self):
        version = load(PLUGIN / '.claude-plugin/plugin.json')['version']
        for name in ('README.md', 'README.ko.md'):
            text = (ROOT / name).read_text(encoding='utf-8')
            versions = set(re.findall(r'release/communicative-rationality-([0-9.]+)\.zip', text))
            self.assertEqual(versions, {version}, name)
            routing = set(re.findall(r'release/claim-routing-([0-9.]+)\.zip', text))
            self.assertEqual(routing, {load(ROUTING / 'plugin.json')['version']}, name)


ROUTING = ROOT / 'plugins/claim-routing'
ROUTING_SKILLS = ('claim-ledger', 'delegation-contract', 'report-audit', 'consent-check')


def market_entry(path, name):
    entries = [p for p in load(path)['plugins'] if p['name'] == name]
    if len(entries) != 1:
        raise AssertionError(f'{path} has {len(entries)} entries named {name}')
    return entries[0]


class ClaimRoutingTests(unittest.TestCase):
    def test_manifests_agree_on_name_and_version(self):
        claude = load(ROUTING / '.claude-plugin/plugin.json')
        codex = load(ROUTING / '.codex-plugin/plugin.json')
        portable = load(ROUTING / 'plugin.json')
        market = market_entry('.claude-plugin/marketplace.json', 'claim-routing')
        versions = {claude['version'], codex['version'], portable['version'], market['version']}
        for name in ROUTING_SKILLS:
            head, _ = frontmatter((ROUTING / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8'))
            versions.add(re.search(r'version:\s*"([^"]+)"', head).group(1))
        self.assertEqual(len(versions), 1, versions)
        names = {claude['name'], codex['name'], portable['name'], market['name']}
        self.assertEqual(names, {'claim-routing'})
        for manifest in (claude, codex, portable, market):
            self.assertEqual(manifest['description'], claude['description'])
        for manifest in (claude, codex, portable):
            self.assertEqual(manifest['license'], 'MIT')

    def test_marketplaces_point_at_the_plugin(self):
        self.assertEqual(market_entry('.claude-plugin/marketplace.json', 'claim-routing')['source'],
                         './plugins/claim-routing')
        self.assertEqual(market_entry('.agents/plugins/marketplace.json', 'claim-routing')['source']['path'],
                         './plugins/claim-routing')

    def test_the_skills_are_the_listed_ones_and_called_by_name(self):
        found = sorted(p.parent.name for p in ROUTING.rglob('SKILL.md'))
        self.assertEqual(found, sorted(ROUTING_SKILLS))
        for name in ROUTING_SKILLS:
            head, _ = frontmatter((ROUTING / 'skills' / name / 'SKILL.md').read_text(encoding='utf-8'))
            self.assertRegex(head, rf'(?m)^name: {name}$')
            self.assertRegex(head, rf'(?m)^description: .*message starts with {name},.*invoked by name')
            self.assertTrue((ROUTING / 'skills' / name / 'agents/openai.yaml').is_file(), name)

    def test_provenance_lists_every_skill_and_claims_no_improvement(self):
        record = load('docs/provenance-claim-routing.json')
        self.assertIs(record['improvement_measured'], False)
        self.assertEqual(record['version'], load(ROUTING / '.claude-plugin/plugin.json')['version'])
        listed = {s['name']: s['path'] for s in record['skills']}
        self.assertEqual(set(listed), set(ROUTING_SKILLS))
        for name, path in listed.items():
            self.assertTrue((ROOT / path).is_file(), path)


TEXT_SUFFIXES = {'.md', '.json', '.py', '.sh', '.yml', '.yaml', '.txt', ''}


def git(*args):
    """Run git in the repository; None where git is not installed."""
    try:
        return subprocess.run(['git', '-c', 'core.quotepath=off', *args], cwd=ROOT,
                              capture_output=True, encoding='utf-8')
    except OSError:
        return None


def tracked_files():
    """The files git tracks, or every file where the tests run outside a checkout."""
    listed = git('ls-files', '-z')
    if listed and listed.returncode == 0 and listed.stdout:
        names = listed.stdout.split('\0')
        return sorted(ROOT / name for name in names if name and (ROOT / name).is_file())
    return sorted(p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts)


def documents(suffix=None):
    """The tracked text files outside the eval records, the research notes and release/."""
    for path in tracked_files():
        parts = path.relative_to(ROOT).parts
        if parts[0] == 'release' or parts[:2] == ('docs', 'researches'):
            continue
        if parts[:2] == ('docs', 'evals') and len(parts) > 3:
            continue
        if path.suffix == suffix or (suffix is None and path.suffix in TEXT_SUFFIXES):
            yield path


def anchors(path):
    """The heading anchors of a Markdown file, as GitHub makes them."""
    found, fenced = set(), False
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
        heading = None if fenced else re.match(r' {0,3}#{1,6} +(.+?)( +#+)?\s*$', line)
        if heading:
            text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', heading.group(1))
            base = re.sub(r'[^\w\- ]', '', re.sub(r'[`*]', '', text).lower()).replace(' ', '-')
            anchor, n = base, 0
            while anchor in found:
                n += 1
                anchor = f'{base}-{n}'
            found.add(anchor)
    return found


class DocumentTests(unittest.TestCase):
    EVIDENCE = ROOT / 'docs/evidence.md'

    def test_evidence_names_the_current_versions(self):
        # A version change has to bring the evidence page up to date with it.
        text = self.EVIDENCE.read_text(encoding='utf-8')
        current = text.split('## What applies to the current text')[1].split('\n## ')[0]
        for plugin in (PLUGIN, ROUTING):
            manifest = load(plugin / 'plugin.json')
            self.assertIn(f"{manifest['name']} {manifest['version']}.", current)

    def test_the_index_was_read_against_the_current_versions(self):
        # A version change has to bring the "Still applies?" column up to date too.
        index = (ROOT / 'docs/evals/README.md').read_text(encoding='utf-8')
        for plugin in (PLUGIN, ROUTING):
            manifest = load(plugin / 'plugin.json')
            section = index.split(f"### {manifest['name']}\n")[1].split('\n|')[0]
            self.assertIn(f"Rows read against {manifest['name']} {manifest['version']}.", section)

    def test_no_record_on_main_was_edited(self):
        # A record goes to main only with its results, and from then on it is closed: a
        # branch may not change, delete or add a file in a record directory that
        # origin/main has. Whether a record has its results is not checked. This compares
        # the branch with origin/main, so it says nothing once HEAD is origin/main, or
        # where origin/main was not fetched.
        base = git('merge-base', 'HEAD', 'origin/main')
        if base is None or base.returncode != 0:
            self.skipTest('origin/main is not available')
        base = base.stdout.strip()
        closed = set(git('ls-tree', '-d', '--name-only', base, 'docs/evals/').stdout.splitlines())
        changed = git('diff', '--name-status', '--no-renames', base, 'HEAD', '--', 'docs/evals')
        self.assertEqual(changed.returncode, 0, changed.stderr)
        edited = []
        for line in changed.stdout.splitlines():
            status, name = line.split('\t', 1)
            parts = Path(name).parts
            if len(parts) > 3 and (status != 'A' or '/'.join(parts[:3]) in closed):
                edited.append(line)
        self.assertEqual(edited, [])

    def test_a_changed_plugin_has_a_new_version(self):
        # main is what users install, so a change under plugins/ goes there with a new
        # version. Compared with origin/main, like the test above, and as silent on main.
        base = git('merge-base', 'HEAD', 'origin/main')
        if base is None or base.returncode != 0:
            self.skipTest('origin/main is not available')
        base = base.stdout.strip()
        for plugin in (PLUGIN, ROUTING):
            path = plugin.relative_to(ROOT).as_posix()
            if not git('diff', '--name-only', base, 'HEAD', '--', path).stdout.strip():
                continue
            before = json.loads(git('show', f'{base}:{path}/plugin.json').stdout)['version']
            now = json.loads(git('show', f'HEAD:{path}/plugin.json').stdout)['version']
            self.assertGreater(tuple(int(n) for n in now.split('.')),
                               tuple(int(n) for n in before.split('.')), path)

    def test_every_record_is_in_the_index(self):
        index = (ROOT / 'docs/evals/README.md').read_text(encoding='utf-8').split('## All records')[1]
        linked = set(re.findall(r'\]\(([^/)]+)/README\.md\)', index))
        records = {p.name for p in (ROOT / 'docs/evals').iterdir() if p.is_dir()}
        self.assertEqual(linked, records)

    def test_provenance_ends_at_the_current_versions(self):
        for plugin, name in ((PLUGIN, 'docs/provenance.json'),
                             (ROUTING, 'docs/provenance-claim-routing.json')):
            self.assertEqual(load(name)['changes'][-1]['version'],
                             load(plugin / 'plugin.json')['version'], name)

    def test_relative_links_lead_somewhere(self):
        for path in documents('.md'):
            name = path.relative_to(ROOT).as_posix()
            for link in re.findall(r'\]\(<?([^)>\s]+)', path.read_text(encoding='utf-8')):
                if link.startswith('http'):
                    continue
                target, _, anchor = unquote(link).partition('#')
                target = path.parent / target if target else path
                self.assertTrue(target.exists(), f'{name}: {link}')
                if anchor and target.suffix == '.md':
                    self.assertIn(anchor, anchors(target), f'{name}: {link}')

    def test_provenance_paths_exist_and_versions_rise(self):
        for name in ('docs/provenance.json', 'docs/provenance-claim-routing.json'):
            record = load(name)
            versions = [tuple(int(n) for n in c['version'].split('.')) for c in record['changes']]
            self.assertEqual(versions, sorted(set(versions)), name)
            paths = [c[key] for c in record['changes'] for key in ('principles', 'record') if key in c]
            paths += list(record.get('principles', {}).values())
            for path in paths:
                self.assertTrue((ROOT / path).is_file(), f'{name}: {path}')

    def test_korean_stays_in_the_korean_readme(self):
        # The records and the research notes may hold Korean too; documents() leaves
        # them out.
        for path in documents():
            if path == ROOT / 'README.ko.md':
                continue
            text = path.read_text(encoding='utf-8')
            self.assertIsNone(re.search('[\uac00-\ud7a3]', text),
                              path.relative_to(ROOT).as_posix())

    def test_the_two_readmes_have_the_same_structure(self):
        # "Same content in both" cannot be checked by a test. This holds the part that
        # can: the same sections in the same order, each with as many table rows, list
        # items and code blocks, and the same link targets. Read the sentences yourself.
        def outline(name):
            sections, links = [], set()
            for line in (ROOT / name).read_text(encoding='utf-8').splitlines():
                heading = re.match(r'(#+) ', line)
                if heading:
                    sections.append([len(heading.group(1)), 0, 0, 0])
                elif line.startswith('|'):
                    sections[-1][1] += 1
                elif re.match(r'(- |\d+\. )', line):
                    sections[-1][2] += 1
                elif line.startswith('```'):
                    sections[-1][3] += 1
                for link in re.findall(r'\]\(([^)\s]+)', line):
                    if not link.startswith('#') and link not in ('README.md', 'README.ko.md'):
                        links.add(link)
            return sections, links
        english, korean = outline('README.md'), outline('README.ko.md')
        self.assertEqual(english[0], korean[0], 'level, table rows, list items, fences')
        self.assertEqual(english[1], korean[1])

    def test_ripgrep_sees_only_the_readme_of_each_record(self):
        # docs/evals/.ignore keeps the raw files of the records out of searches, from
        # whichever directory the search starts, and leaves each record's README in.
        if not shutil.which('rg'):
            self.skipTest('ripgrep is not installed')
        evals = ROOT / 'docs/evals'
        records = sorted(p.name for p in evals.iterdir() if p.is_dir())
        nested = next(p for p in sorted((evals / records[0]).iterdir()) if p.is_dir())

        def search(cwd, target):
            found = subprocess.run(['rg', '--files', target], cwd=cwd, capture_output=True,
                                   encoding='utf-8').stdout.splitlines()
            paths = [os.path.normpath(os.path.join(cwd, f)) for f in found]
            return [Path(p).relative_to(evals) for p in paths if p.startswith(f'{evals}{os.sep}')]

        for cwd, target in ((ROOT, '.'), (ROOT, 'docs'), (ROOT, 'docs/evals'), (evals, '.')):
            found = search(cwd, target)
            self.assertEqual(sorted(f.parts[0] for f in found if f.name == 'README.md' and len(f.parts) == 2),
                             records, f'rg --files {target} in {cwd}')
            self.assertEqual([f for f in found if len(f.parts) > 1 and f.parts[1:] != ('README.md',)],
                             [], f'rg --files {target} in {cwd}')
        # Started inside a record, or below it, a search finds no raw file either.
        self.assertEqual(search(evals / records[0], '.'), [Path(records[0]) / 'README.md'])
        self.assertEqual(search(nested, '.'), [])
        self.assertEqual(search(ROOT, nested.relative_to(ROOT).as_posix()), [])


class SelfContainedTests(unittest.TestCase):
    # Installing a plugin copies only its own directory, so nothing in it may rely on
    # a file or page outside that directory, and what it says is for a user of the
    # plugin: measurement status and records are development notes. The manifests'
    # repository and $schema fields are metadata, not content, and are left out.
    OUTSIDE = re.compile(r'docs/|\.\./|https?://|README\.ko\.md|EXAMPLES\.md|\brepository\b'
                         r'|measur|\bevals?\b|\bprovenance\b|\bsamples?\b|not been established',
                         re.IGNORECASE)

    def test_plugin_files_rely_on_nothing_outside_the_plugin(self):
        for plugin in (PLUGIN, ROUTING):
            for path in sorted(p for p in plugin.rglob('*') if p.is_file()):
                text = path.read_text(encoding='utf-8')
                if path.suffix == '.json':
                    data = json.loads(text)
                    data.pop('repository', None)
                    data.pop('$schema', None)
                    text = json.dumps(data)
                with self.subTest(path=path.relative_to(ROOT).as_posix()):
                    found = self.OUTSIDE.search(text)
                    self.assertIsNone(found, found and found.group(0))


class ChatGPTArchiveTests(unittest.TestCase):
    def test_archives_contain_one_portable_manifest_and_its_skills(self):
        plugins = {
            PLUGIN: ('communicative-rationality',),
            ROUTING: ROUTING_SKILLS,
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            subprocess.run(
                [sys.executable, str(ROOT / 'scripts/package_plugins.py'),
                 '--output-dir', temp_dir],
                check=True, capture_output=True,
            )
            output = Path(temp_dir)
            expected_archives = set()
            for plugin, skill_names in plugins.items():
                with self.subTest(plugin=plugin.name):
                    manifest = load(plugin / 'plugin.json')
                    self.assertEqual(
                        manifest['$schema'],
                        'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json',
                    )
                    interface = manifest['extensions']['com.openai']['interface']
                    self.assertTrue(1 <= len(interface['shortDescription']) <= 30)
                    self.assertEqual(interface, load(plugin / '.codex-plugin/plugin.json')['interface'])

                    filename = f"{manifest['name']}-{manifest['version']}.zip"
                    expected_archives.add(filename)
                    with ZipFile(output / filename) as archive:
                        expected_files = ['plugin.json', 'LICENSE']
                        for name in skill_names:
                            expected_files.extend([
                                f'skills/{name}/SKILL.md',
                                f'skills/{name}/agents/openai.yaml',
                            ])
                        self.assertCountEqual(archive.namelist(), expected_files)
                        for path in expected_files:
                            self.assertEqual(archive.read(path), (plugin / path).read_bytes(), path)
            self.assertCountEqual([path.name for path in output.iterdir()], expected_archives)

            # Every entry has the fixed metadata, so that a second build of the same
            # files gives the same bytes.
            for filename in expected_archives:
                with ZipFile(output / filename) as archive:
                    for info in archive.infolist():
                        self.assertEqual(
                            (info.date_time, info.create_system, info.external_attr),
                            ((1980, 1, 1, 0, 0, 0), 3, 0o644 << 16), info.filename)
            with tempfile.TemporaryDirectory() as again:
                subprocess.run(
                    [sys.executable, str(ROOT / 'scripts/package_plugins.py'),
                     '--output-dir', again],
                    check=True, capture_output=True,
                )
                for filename in expected_archives:
                    self.assertEqual((Path(again) / filename).read_bytes(),
                                     (output / filename).read_bytes(), filename)

            # The READMEs link to the ZIPs committed in release/, so those must be the
            # current build and no older one may be left beside them.
            committed = ROOT / 'release'
            self.assertCountEqual([path.name for path in committed.glob('*.zip')], expected_archives)
            for filename in expected_archives:
                with ZipFile(output / filename) as built, ZipFile(committed / filename) as kept:
                    self.assertCountEqual(kept.namelist(), built.namelist(), filename)
                    for name in built.namelist():
                        self.assertEqual(kept.read(name), built.read(name), f'{filename}: {name}')


if __name__ == '__main__':
    unittest.main()
