"""Release checks and manifest regeneration in disposable Git repositories."""
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / (name + '.py'))
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


updater = module('update_manifest')
verifier = module('verify_package')


class ReleaseTests(unittest.TestCase):
    def test_current_package_matches_manifest(self):
        # Catches omitted uploads, including dotfiles, in a clean checkout.
        self.assertGreater(verifier.verify(ROOT), 0)

    def test_installed_payload_contains_current_license(self):
        self.assertEqual((ROOT / 'LICENSE').read_bytes(),
                         (ROOT / 'skills/ste-precision/LICENSE').read_bytes())


class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.git('init', '-q')
        (self.root / '.gitignore').write_text('__pycache__/\n')
        (self.root / 'README.md').write_text('Original\n')
        (self.root / 'export-manifest.json').write_text(
            json.dumps({'export_version': 'test', 'files': []}))
        self.git('add', '.gitignore', 'README.md', 'export-manifest.json')

    def git(self, *args):
        subprocess.run(['git', '-C', str(self.root), *args], check=True,
                       capture_output=True)

    def test_changed_bytes_and_staged_new_file_round_trip(self):
        (self.root / 'README.md').write_text('Revised\n')
        (self.root / 'README_zh_CN.md').write_text('说明\n', encoding='utf-8')
        self.git('add', 'README_zh_CN.md')
        self.assertEqual(updater.update(self.root), 3)
        self.assertEqual(verifier.verify(self.root), 3)
        first = (self.root / 'export-manifest.json').read_bytes()
        updater.update(self.root)
        self.assertEqual(first, (self.root / 'export-manifest.json').read_bytes())
        self.assertEqual(json.loads(first)['export_version'], 'test')

    def test_missing_tracked_file_does_not_rewrite_manifest(self):
        before = (self.root / 'export-manifest.json').read_bytes()
        (self.root / '.gitignore').unlink()
        with self.assertRaisesRegex(ValueError, 'Tracked release file is missing'):
            updater.update(self.root)
        self.assertEqual(before, (self.root / 'export-manifest.json').read_bytes())

    def test_untracked_file_is_not_blessed_as_release_content(self):
        (self.root / 'private-notes.txt').write_text('Not for release\n')
        updater.update(self.root)
        manifest = json.loads((self.root / 'export-manifest.json').read_text())
        self.assertNotIn('private-notes.txt', [r['path'] for r in manifest['files']])
        with self.assertRaisesRegex(ValueError, 'inventory differs'):
            verifier.verify(self.root)

    def test_staged_removal_is_reflected(self):
        self.git('rm', '--cached', 'README.md')
        (self.root / 'README.md').unlink()
        self.assertEqual(updater.update(self.root), 1)
        self.assertEqual(verifier.verify(self.root), 1)

    def test_symlink_is_rejected_without_changing_manifest(self):
        before = (self.root / 'export-manifest.json').read_bytes()
        (self.root / 'README.md').unlink()
        (self.root / 'README.md').symlink_to(self.root / '.gitignore')
        with self.assertRaisesRegex(ValueError, 'Unsafe release file'):
            updater.update(self.root)
        self.assertEqual(before, (self.root / 'export-manifest.json').read_bytes())


if __name__ == '__main__':
    unittest.main()
