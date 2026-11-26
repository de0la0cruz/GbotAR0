#!/usr/bin/env python3
"""Mirror regression checks: disposable fixtures, no network or lane effects."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class MirrorRegression(unittest.TestCase):
    def test_import_after_measure_render_and_stdlib_wave(self):
        # Reproduce the actual process order: sys.modules['render'] is already
        # measurement's module. Unqualified imports must not steal that object.
        code = """
import sys, wave
from pathlib import Path
from unittest.mock import patch
root = Path(sys.argv[1])
sys.path[:0] = [str(root/'lib/measure'), str(root/'lib')]
import render
original = render
from leverage import cli
from leverage import render as leverage_render
assert cli.render_all is leverage_render.render_all
assert sys.modules['render'] is original
assert cli.seed_wave.__module__ == 'leverage.wave'
with patch.object(cli, 'snapshot', return_value={}), patch.object(cli, 'write_snapshot'), \
     patch.object(cli, 'render_all', return_value={}), patch.object(cli, 'inventory', return_value={}), \
     patch.object(Path, 'write_text'):
    assert cli.refresh({'digest':'fixture'}) == {'snapshot':{}, 'info':{}, 'bridges':{}}
print('PACKAGE_IMPORT_AND_REFRESH_PASS')
"""
        result = subprocess.run([sys.executable, '-I', '-S', '-B', '-c', code, str(ROOT)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def fixture_apply(self, *, failing_shard=False):
        with tempfile.TemporaryDirectory(prefix='gbotar0-mirror-regression-') as tmp:
            root = Path(tmp)
            commands = root / 'commands'; commands.mkdir()
            # Deliberately omit rsync to exercise the box's missing-tool case.
            # GNU tar shells out to gzip; BSD tar may decode gzip internally.
            for name in ('mktemp', 'tar', 'gzip', 'mkdir', 'cp', 'rm'):
                (commands / name).symlink_to(shutil.which(name))
            (commands / 'python3').symlink_to(sys.executable)
            dest = root / 'box'; (dest / 'bin').mkdir(parents=True)
            (dest / 'preserved.txt').write_text('keep')
            cli = dest / 'bin/gbotar0'
            cli.write_text('#!/bin/bash\n' + ('exit 9\n' if failing_shard else 'echo fixture-version\n'))
            cli.chmod(0o755)
            payload = root / 'payload'
            (payload / 'GbotAR0').mkdir(parents=True)
            (payload / 'GbotAR0/.hidden').write_text('dotfile')
            (payload / 'GbotAR0/new.txt').write_text('fresh')
            (payload / 'daycycle').mkdir()
            (payload / 'daycycle/day.txt').write_text('day')
            if failing_shard:
                (payload / 'GbotAR0-shard.tgz').write_text('applier fixture rejects')
            pack = root / 'pack.tgz'
            with tarfile.open(pack, 'w:gz') as archive:
                for p in payload.iterdir():
                    archive.add(p, arcname=p.name)
            env = {**os.environ, 'PATH': str(commands), 'GBOTAR0_HOME': str(dest)}
            result = subprocess.run(['/bin/bash', str(ROOT / 'scripts/daycycle/box-apply-dayclose-mirror.sh'), str(pack)], env=env, capture_output=True, text=True)
            receipt = dest / 'state/mirror/DAYCLOSE_PULL_RECEIPT.json'
            self.assertEqual((dest / 'preserved.txt').read_text(), 'keep')
            if failing_shard:
                self.assertEqual(result.returncode, 9, result.stdout + result.stderr)
                self.assertFalse(receipt.exists())
                self.assertFalse((dest / 'new.txt').exists())
            else:
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual((dest / '.hidden').read_text(), 'dotfile')
                self.assertEqual((dest / 'new.txt').read_text(), 'fresh')
                self.assertEqual((dest / 'daycycle/day.txt').read_text(), 'day')
                self.assertTrue(receipt.is_file())

    def test_missing_rsync_merges_without_delete(self):
        self.fixture_apply()

    def test_failed_embedded_shard_never_claims_applied(self):
        self.fixture_apply(failing_shard=True)


if __name__ == '__main__':
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(MirrorRegression))
    print('MIRROR_TEST_PROOF=' + json.dumps({'success': result.wasSuccessful(), 'testsRun': result.testsRun, 'liveBoxApplied': False}))
    raise SystemExit(0 if result.wasSuccessful() else 1)
