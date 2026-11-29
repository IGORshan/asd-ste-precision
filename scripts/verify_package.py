#!/usr/bin/env python3
"""Verify release inventory and SHA-256 bytes; does not prove safety or runtime behavior."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys


def verify(root):
    manifest = json.loads((root / 'export-manifest.json').read_text(encoding='utf-8'))
    seen = set()
    expected = set()
    for record in manifest['files']:
        relative = record['path']
        parsed = PurePosixPath(relative)
        if parsed.is_absolute() or '..' in parsed.parts or '\\' in relative:
            raise ValueError('Unsafe inventory path')
        if relative.casefold() in seen:
            raise ValueError('Duplicate/case-colliding inventory path')
        seen.add(relative.casefold())
        path = root / relative
        if path.is_symlink() or root.resolve() not in path.resolve().parents:
            raise ValueError('Inventory path escapes release')
        data = path.read_bytes()
        if len(data) != record['size_bytes'] or hashlib.sha256(data).hexdigest() != record['sha256']:
            raise ValueError('Changed release file: ' + relative)
        expected.add(relative)
    actual = set()
    for path in root.rglob('*'):
        rel = path.relative_to(root)
        if '.git' in rel.parts:
            continue
        if path.is_symlink():
            raise ValueError('Unexpected symlink')
        if path.is_file() and rel.as_posix() != 'export-manifest.json':
            actual.add(rel.as_posix())
    if actual != expected:
        raise ValueError('Release file inventory differs from manifest')
    return len(expected)


if __name__ == '__main__':
    try:
        count = verify(Path(__file__).resolve().parents[1])
    except (OSError, KeyError, ValueError) as error:
        print('Verification failed: ' + str(error), file=sys.stderr)
        sys.exit(1)
    print('Verified ' + str(count) + ' release files. Manifest excludes itself and Git history.')
