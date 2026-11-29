#!/usr/bin/env python3
"""Regenerate hashes for Git-indexed release files after intentional edits.

Stage new files and removals first. Hashes describe working-tree bytes, not
staged bytes. Untracked files are never silently added to the release.
"""
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys


def update(root):
    root = Path(root).resolve()
    git_root = subprocess.check_output(
        ['git', '-C', str(root), 'rev-parse', '--show-toplevel'], text=True,
    ).strip()
    if Path(git_root).resolve() != root:
        raise ValueError('Run against the repository root')
    paths = subprocess.check_output(
        ['git', '-C', str(root), 'ls-files', '--cached', '-z'],
    ).decode('utf-8').split('\0')
    manifest_path = root / 'export-manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    records = []
    seen = set()
    for relative in sorted(path for path in paths if path):
        if relative == 'export-manifest.json':
            continue
        parsed = PurePosixPath(relative)
        if parsed.is_absolute() or '..' in parsed.parts or '\\' in relative:
            raise ValueError('Unsafe inventory path: ' + relative)
        if relative.casefold() in seen:
            raise ValueError('Duplicate/case-colliding inventory path: ' + relative)
        seen.add(relative.casefold())
        path = root / relative
        if path.is_symlink() or root not in path.resolve().parents:
            raise ValueError('Unsafe release file: ' + relative)
        if not path.is_file():
            raise ValueError('Tracked release file is missing: ' + relative)
        data = path.read_bytes()
        records.append({
            'path': relative, 'size_bytes': len(data),
            'sha256': hashlib.sha256(data).hexdigest(),
        })
    if not records:
        raise ValueError('No tracked release files')
    manifest['files'] = records
    # Compute and validate every record before replacing the manifest.
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    return len(records)


if __name__ == '__main__':
    try:
        count = update(Path(__file__).resolve().parents[1])
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print('Manifest update stopped: ' + str(error), file=sys.stderr)
        sys.exit(1)
    print('Updated hashes for ' + str(count) + ' tracked release files.')
    print('Review the diff, stage the manifest, then verify a clean snapshot.')
