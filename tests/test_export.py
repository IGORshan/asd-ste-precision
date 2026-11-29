"""Packaging/installation regression tests. These do not invoke an LLM."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
import shutil

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('prepare_install', ROOT / 'scripts/prepare_install.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.tmp.name).resolve()

    def tearDown(self):
        self.tmp.cleanup()

    def test_codex_preserves_complete_payload(self):
        target = installer.install('codex', self.project)
        source = ROOT / 'skills/ste-precision'
        self.assertEqual(target, self.project / '.agents/skills/ste-precision')
        for path in source.rglob('*'):
            if path.is_file():
                self.assertEqual(path.read_bytes(), (target / path.relative_to(source)).read_bytes())

    def test_claude_changes_only_invocation_metadata(self):
        target = installer.install('claude', self.project)
        source = ROOT / 'skills/ste-precision'
        for path in source.rglob('*'):
            if path.is_file():
                actual = (target / path.relative_to(source)).read_text(encoding='utf-8')
                if path.name == 'SKILL.md':
                    self.assertIn('disable-model-invocation: true\n', actual)
                    actual = actual.replace('disable-model-invocation: true\n', '', 1)
                self.assertEqual(actual, path.read_text(encoding='utf-8'))

    def test_existing_install_is_not_overwritten(self):
        target = installer.install('codex', self.project)
        (target / 'SKILL.md').write_text('User customization', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'already exists'):
            installer.install('codex', self.project)
        self.assertEqual((target / 'SKILL.md').read_text(), 'User customization')

    def test_missing_resource_fails_before_install(self):
        original = installer.REPOSITORY
        copy = self.project / 'skills/ste-precision'
        shutil.copytree(ROOT / 'skills/ste-precision', copy)
        (copy / 'references/core-rules.md').unlink()
        installer.REPOSITORY = self.project
        try:
            with self.assertRaisesRegex(ValueError, 'Missing required source file: references/core-rules.md'):
                installer.install('codex', self.project)
            self.assertFalse((self.project / '.agents').exists())
        finally:
            installer.REPOSITORY = original

    def test_redirected_install_path_is_rejected(self):
        outside = self.project / 'outside'
        outside.mkdir()
        (self.project / '.agents').symlink_to(outside, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, 'symlink'):
            installer.install('codex', self.project)
        self.assertEqual(list(outside.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
