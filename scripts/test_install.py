#!/usr/bin/env python3
"""Behavioral tests for installer boundaries, idempotence and recovery."""
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from install import ROOT, install
from validate import validate


class InstallationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='kw-test-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.project = self.root / 'project'
        self.project.mkdir()
        self.source = ROOT / '.agents/skills/kw'
        self.target = self.project / '.agents/skills/kw'

    def test_dry_run_does_not_write(self):
        result = install(self.project, dry_run=True)
        self.assertEqual(result['status'], 'dry-run')
        self.assertEqual(list(self.project.iterdir()), [])

    def test_install_idempotence_and_project_preservation(self):
        instructions = self.project / 'AGENTS.md'
        instructions.write_text('Keep these instructions\n')
        self.assertEqual(install(self.project)['status'], 'installed')
        validate(self.target)
        before = (self.target / 'SKILL.md').stat().st_mtime_ns
        self.assertEqual(install(self.project)['status'], 'already-current')
        self.assertEqual((self.target / 'SKILL.md').stat().st_mtime_ns, before)
        self.assertEqual(instructions.read_text(), 'Keep these instructions\n')

    def test_existing_change_is_preserved_without_flag(self):
        install(self.project)
        marker = self.target / 'user-notes.txt'
        marker.write_text('user work')
        with self.assertRaises(ValueError):
            install(self.project)
        self.assertEqual(marker.read_text(), 'user work')

    def test_backup_keeps_user_files_outside_skill_discovery(self):
        install(self.project)
        (self.target / 'user-notes.txt').write_text('user work')
        result = install(self.project, replace=True)
        backup = Path(result['backup'])
        self.assertEqual((backup / 'user-notes.txt').read_text(), 'user work')
        self.assertEqual(backup.parent, self.project / '.agents/kw-backups')
        self.assertFalse((self.target / 'user-notes.txt').exists())
        validate(self.target)

    def test_failed_rename_restores_previous_install(self):
        install(self.project)
        (self.target / 'user-notes.txt').write_text('must survive')
        original = Path.rename
        def fail_staged(path, dest):
            if path.parent.name.startswith('.kw-stage-'):
                raise OSError('simulated replacement failure')
            return original(path, dest)
        with patch.object(Path, 'rename', fail_staged):
            with self.assertRaises(OSError):
                install(self.project, replace=True)
        self.assertEqual((self.target / 'user-notes.txt').read_text(), 'must survive')

    def test_symlinked_destination_is_rejected(self):
        external = self.root / 'external'
        external.mkdir()
        (self.project / '.agents').symlink_to(external, target_is_directory=True)
        with self.assertRaises(ValueError):
            install(self.project)
        self.assertEqual(list(external.iterdir()), [])

    def test_modified_source_is_rejected_before_target_write(self):
        copy = self.root / 'bad-source'
        shutil.copytree(self.source, copy)
        (copy / 'SKILL.md').write_text('modified')
        with self.assertRaises(ValueError):
            install(self.project, source=copy)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_symlink_in_source_is_rejected(self):
        copy = self.root / 'linked-source'
        shutil.copytree(self.source, copy)
        (copy / 'linked.txt').symlink_to(self.source / 'SKILL.md')
        with self.assertRaises(ValueError):
            install(self.project, source=copy)


if __name__ == '__main__':
    unittest.main(verbosity=2)
