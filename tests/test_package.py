import json
import re
import unittest
from pathlib import Path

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

    def test_instructions_file_equals_the_measured_text(self):
        source = load('docs/provenance.json')['principles']['source']
        measured = (ROOT / source).read_text(encoding='utf-8').strip()
        standalone = (ROOT / 'instructions/communicative-rationality.md').read_text(encoding='utf-8').strip()
        self.assertEqual(standalone, measured)

    def test_cursor_rule_body_equals_the_measured_text(self):
        source = load('docs/provenance.json')['principles']['source']
        measured = (ROOT / source).read_text(encoding='utf-8').strip()
        _, body = frontmatter((ROOT / '.cursor/rules/communicative-rationality.mdc').read_text(encoding='utf-8'))
        self.assertEqual(body.strip(), measured)

    def test_readme_install_urls_use_the_current_version(self):
        version = load(PLUGIN / '.claude-plugin/plugin.json')['version']
        for name in ('README.md', 'README.ko.md'):
            text = (ROOT / name).read_text(encoding='utf-8')
            tags = set(re.findall(r'communicative-rationality/(v[0-9.]+)/instructions', text))
            self.assertEqual(tags, {'v' + version}, name)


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

    def test_provenance_lists_every_skill_and_says_unmeasured(self):
        record = load('docs/provenance-claim-routing.json')
        self.assertIs(record['measured'], False)
        self.assertEqual(record['version'], load(ROUTING / '.claude-plugin/plugin.json')['version'])
        listed = {s['name']: s['path'] for s in record['skills']}
        self.assertEqual(set(listed), set(ROUTING_SKILLS))
        for name, path in listed.items():
            self.assertTrue((ROOT / path).is_file(), path)


if __name__ == '__main__':
    unittest.main()
