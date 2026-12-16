"""Build one ChatGPT account-upload ZIP per plugin."""

import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]


def package_plugin(plugin, output_dir):
    manifest = json.loads((plugin / 'plugin.json').read_text(encoding='utf-8'))
    archive_path = output_dir / f"{manifest['name']}-{manifest['version']}.zip"
    files = [plugin / 'plugin.json', plugin / 'LICENSE']
    for skill in sorted((plugin / 'skills').glob('*/SKILL.md')):
        files.append(skill)
        agent_metadata = skill.parent / 'agents/openai.yaml'
        if agent_metadata.is_file():
            files.append(agent_metadata)

    with ZipFile(archive_path, 'w', compression=ZIP_DEFLATED) as archive:
        for path in files:
            archive.writestr(path.relative_to(plugin).as_posix(), path.read_bytes())
    return archive_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'release')
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    for name in ('communicative-rationality', 'claim-routing'):
        print(package_plugin(ROOT / 'plugins' / name, args.output_dir))


if __name__ == '__main__':
    main()
