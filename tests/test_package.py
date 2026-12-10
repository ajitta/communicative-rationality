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


if __name__ == '__main__':
    unittest.main()
