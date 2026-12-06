#!/usr/bin/env python3
"""Check honest discovery and side-effect boundaries of the capability inventory."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / '.agents/skills/kw/scripts/preflight.py'
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('kw_preflight', SCRIPT)
preflight = importlib.util.module_from_spec(spec)
spec.loader.exec_module(preflight)


class PreflightTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='kw-preflight-')
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)

    def test_cli_detection_does_not_verify_daemon_or_browser(self):
        report = preflight.inventory(self.project, find=lambda name: '/tool' if name in {'docker', 'chromium'} else None)
        self.assertEqual(report['tools']['docker']['status'], 'DETECTADO')
        self.assertEqual(report['tools']['docker']['execution'], 'NÃO VERIFICADO')
        self.assertEqual(report['browser_binaries'], ['chromium'])
        self.assertEqual(report['capabilities']['docker_daemon'], 'NÃO VERIFICADO')
        self.assertEqual(report['capabilities']['browser_session'], 'NÃO VERIFICADO')

    def test_missing_tools_do_not_fabricate_capabilities_or_usage(self):
        report = preflight.inventory(self.project, find=lambda name: None)
        self.assertTrue(all(x['status'] == 'NÃO DETECTADO' for x in report['tools'].values()))
        self.assertTrue(all(x is None for x in report['limits'].values()))
        self.assertTrue(all(x == 'NÃO VERIFICADO' for x in report['capabilities'].values()))

    def test_inventory_does_not_read_contents_execute_or_connect(self):
        (self.project / '.env').write_text('PRIVATE_TEST_VALUE=never-read')
        (self.project / 'package.json').write_text('not even valid JSON')
        before = sorted(p.name for p in self.project.iterdir())
        with patch.object(Path, 'read_text', side_effect=AssertionError('must not read files')), \
             patch.object(subprocess, 'run', side_effect=AssertionError('must not execute')), \
             patch('socket.socket', side_effect=AssertionError('must not connect')):
            report = preflight.inventory(self.project, find=lambda name: None)
        self.assertEqual(report['project_file_names'], ['package.json'])
        self.assertNotIn('PRIVATE_TEST_VALUE', str(report))
        self.assertEqual(sorted(p.name for p in self.project.iterdir()), before)

    def test_nonexistent_project_is_rejected_without_creation(self):
        target = self.project / 'missing'
        with self.assertRaises(ValueError):
            preflight.inventory(target)
        self.assertFalse(target.exists())


if __name__ == '__main__':
    unittest.main(verbosity=2)
