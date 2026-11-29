#!/usr/bin/env python3
"""Copy the canonical skill to an explicitly selected project. No network calls.

Python 3.9+. Never overwrite an existing skill. Claude metadata is generated
from the canonical source; maintain only skills/ste-precision in this repo.
"""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

REPOSITORY = Path(__file__).resolve().parents[1]
REQUIRED = (
    'SKILL.md', 'agents/openai.yaml', 'assets/icon.svg',
    'references/core-rules.md', 'references/short-manual.md',
    'references/long-explain.md', 'references/calibration-examples.md',
    'tests/test-cases.md',
)


def install(platform, project):
    source = REPOSITORY / 'skills' / 'ste-precision'
    for relative in REQUIRED:
        if not (source / relative).is_file():
            raise ValueError('Missing required source file: ' + relative)
    for path in source.rglob('*'):
        if path.is_symlink():
            raise ValueError('Source contains a symlink; inspect it before copying')
    project = Path(project).resolve(strict=True)
    if not project.is_dir():
        raise ValueError('Project must be an existing directory')
    host_directory = {'codex': '.agents', 'claude': '.claude'}[platform]
    parent = project / host_directory / 'skills'
    target = parent / 'ste-precision'
    # Refuse redirected installation paths instead of writing outside the project.
    for path in (project / host_directory, parent, target):
        if path.is_symlink():
            raise ValueError('Installation path contains a symlink')
    if target.exists():
        raise ValueError('Target skill already exists; compare versions before updating')
    if project == source or source in project.parents:
        raise ValueError('Do not install inside the source skill')
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.ste-stage-', dir=parent) as stage:
        prepared = Path(stage) / 'ste-precision'
        shutil.copytree(source, prepared)
        if platform == 'claude':
            path = prepared / 'SKILL.md'
            content = path.read_text(encoding='utf-8')
            if not content.startswith('---\n'):
                raise ValueError('Expected YAML frontmatter')
            content = content.replace('---\n', '---\ndisable-model-invocation: true\n', 1)
            path.write_text(content, encoding='utf-8')
        # Reserve a new destination before copying; never overlay an existing one.
        target.mkdir(exist_ok=False)
        try:
            shutil.copytree(prepared, target, dirs_exist_ok=True)
        except Exception:
            shutil.rmtree(target)
            raise
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--platform', choices=('codex', 'claude'), required=True)
    parser.add_argument('--project', type=Path, required=True)
    args = parser.parse_args()
    try:
        target = install(args.platform, args.project)
    except (OSError, ValueError) as error:
        print('Installation stopped: ' + str(error), file=sys.stderr)
        return 1
    print('Prepared local skill at ' + str(target))
    print('Host discovery and model execution must be checked in the target application.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
