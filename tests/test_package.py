import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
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
        market = load('.claude-plugin/marketplace.json')['plugins'][0]
        head, _ = frontmatter(SKILL.read_text(encoding='utf-8'))
        skill_version = re.search(r'version:\s*"([^"]+)"', head).group(1)
        versions = {claude['version'], codex['version'], portable['version'], market['version'], skill_version}
        self.assertEqual(len(versions), 1, versions)
        names = {claude['name'], codex['name'], portable['name'], market['name']}
        self.assertEqual(names, {'communicative-rationality'})
        for manifest in (claude, codex, portable):
            self.assertEqual(manifest['license'], 'MIT')
            self.assertEqual(manifest['description'], claude['description'])

    def test_marketplaces_point_at_the_plugin(self):
        self.assertEqual(load('.claude-plugin/marketplace.json')['plugins'][0]['source'],
                         './plugins/communicative-rationality')
        self.assertEqual(load('.agents/plugins/marketplace.json')['plugins'][0]['source']['path'],
                         './plugins/communicative-rationality')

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


class DocumentTests(unittest.TestCase):
    EVIDENCE = ROOT / 'docs/evidence.md'

    def test_evidence_names_the_current_versions(self):
        # A version change has to bring the evidence page up to date with it.
        text = self.EVIDENCE.read_text(encoding='utf-8')
        current = text.split('## What applies to the current text')[1].split('\n## ')[0]
        for plugin in (PLUGIN, ROUTING):
            manifest = load(plugin / 'plugin.json')
            self.assertIn(f"{manifest['name']} {manifest['version']}.", current)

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
        for name in ('README.md', 'README.ko.md', 'EXAMPLES.md', 'docs/evidence.md',
                     'docs/evals/README.md'):
            path = ROOT / name
            for link in re.findall(r'\]\(([^)#\s]+)', path.read_text(encoding='utf-8')):
                if not link.startswith('http'):
                    self.assertTrue((path.parent / link).exists(), f'{name}: {link}')

    def test_korean_stays_in_the_korean_readme(self):
        for name in ('README.md', 'EXAMPLES.md', 'AGENTS.md', 'docs/evidence.md',
                     'docs/evals/README.md'):
            text = (ROOT / name).read_text(encoding='utf-8')
            self.assertIsNone(re.search('[\uac00-\ud7a3]', text), name)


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


if __name__ == '__main__':
    unittest.main()
