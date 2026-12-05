#!/usr/bin/env python3
"""Disposable Linux-mirror simulations, including poisoned parent environment."""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lib"))
from update import safe_apply
import importlib
ship = importlib.import_module("update.ship")


class SafeApply(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix="gbotar0-safe-apply-tests-")
        cls.root = Path(cls.tmp.name).resolve()
        cls.base = cls.root / "baseline"
        # Match installer code-only staging, not runtime caches or data under lib.
        app = json.loads((ROOT / "app.json").read_text())
        release_path = app["codeReleaseManifest"]
        release = json.loads((ROOT / release_path).read_text())
        if release["version"] != app["version"]:
            raise ValueError("RELEASE_VERSION_MISMATCH")
        cls.rels = release["files"]
        # Deliberately remove release-owned code from baseline. Every required
        # new/changed module must come from the staged release, not a seed hack.
        for source in (ROOT / "lib").rglob("*"):
            if safe_apply.RUNTIME_DIRS.intersection(source.relative_to(ROOT).parts):
                continue
            if source.is_file() and not source.is_symlink() and source.suffix in {".py", ".sh"}:
                if source.relative_to(ROOT).as_posix() in cls.rels:
                    continue
                out = cls.base / source.relative_to(ROOT)
                out.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, out)
        for rel in safe_apply.TEST_INPUTS:
            out = cls.base / rel; out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, out)
        (cls.base / "app.json").write_text(json.dumps({"name": "GbotAR0", "version": "1.20.18-evidence-lean"}))
        (cls.base / ".venv").mkdir()
        (cls.base / ".venv/SENTINEL").write_text("never relocate")
        cls.pack = cls.root / "pack"
        cls.manifest = ship.pack_files(ROOT, cls.rels, cls.pack, version=json.loads((ROOT / "app.json").read_text())["version"], prior="1.20.18-evidence-lean", kind="test-only")
        cls.expect = safe_apply.sha((cls.pack / "MANIFEST.json").read_bytes())

    @classmethod
    def tearDownClass(cls):
        # TemporaryDirectory owns only this run's disposable fixtures.
        cls.tmp.cleanup()

    def setUp(self):
        self.dest = self.root / self._testMethodName
        shutil.copytree(self.base, self.dest)

    def invoke(self, **kw):
        with patch.object(safe_apply.sys, "platform", "linux"):
            return safe_apply.apply_pack(self.dest, self.pack, self.expect, **kw)

    def test_poisoned_env_dry_is_candidate_only(self):
        poison = self.dest / "lib/POISON.py"; poison.write_text("raise RuntimeError('LIVE LIB WAS READ')")
        with patch.dict(os.environ, {"GBOTAR0_HOME": str(self.dest), "PYTHONPATH": str(self.dest / "lib"),
                                     "PYTHONHOME": str(self.dest / "missing-python"), "VIRTUAL_ENV": str(self.dest / ".venv")}):
            result = self.invoke()
        rec = json.loads(Path(result["receipt"]).read_text())
        self.assertEqual(result["status"], "PREFLIGHT_PASS")
        self.assertEqual(rec["tests"]["proof"]["effectViolations"], 0)
        self.assertEqual(rec["applied"], [])
        self.assertEqual((self.dest / ".venv/SENTINEL").read_text(), "never relocate")
        self.assertFalse((self.dest / "backups").exists())
        self.assertTrue(all(str(self.dest) not in p for p in rec["tests"]["proof"]["moduleOrigins"].values()))

    def test_apply_backup_and_sentinels(self):
        original = (self.dest / "app.json").read_bytes()
        holds = self.dest / "state/HOLDS.json"; holds.parent.mkdir(); holds.write_text('{"held":true}')
        result = self.invoke(act=True)
        rec = json.loads(Path(result["receipt"]).read_text())
        self.assertEqual(result["status"], "APPLIED_BYTES_VERIFIED")
        self.assertEqual((Path(rec["backup"]) / "files/app.json").read_bytes(), original)
        self.assertEqual(holds.read_text(), '{"held":true}')
        self.assertTrue((self.dest / ".venv/SENTINEL").is_file())

    def test_nested_runtime_environment_is_never_baseline(self):
        env = self.dest / "lib/wf/.venv"
        (env / "bin").mkdir(parents=True)
        (env / "bin/python").symlink_to("/missing/macos/python")
        (env / "POISON.py").write_text("raise RuntimeError('RUNTIME MUST NOT BE COPIED')")
        result = self.invoke()
        rec = json.loads(Path(result["receipt"]).read_text())
        candidate = Path(rec["tests"]["proof"]["candidateRoot"])
        self.assertEqual(result["status"], "PREFLIGHT_PASS")
        self.assertFalse((candidate / "lib/wf/.venv").exists())
        self.assertTrue((env / "bin/python").is_symlink())
        self.assertTrue((env / "POISON.py").is_file())

    def test_ordinary_baseline_symlink_still_refused(self):
        (self.dest / "lib/unsafe.py").symlink_to("/missing/outside.py")
        with self.assertRaisesRegex(ValueError, "BASELINE_SYMLINK"):
            self.invoke()

    def test_runtime_path_refused_in_release(self):
        bad = self.root / "runtime-path-pack"
        bad.mkdir()
        body = json.dumps({"files": [{"path": "lib/wf/.venv/unsafe.py"}]}).encode()
        (bad / "MANIFEST.json").write_bytes(body)
        with self.assertRaisesRegex(ValueError, "RUNTIME_PATH_NOT_CODE_RELEASE"):
            safe_apply.load_payload(bad, safe_apply.sha(body))

    def test_bad_manifest_before_write(self):
        with patch.object(safe_apply.sys, "platform", "linux"), self.assertRaisesRegex(ValueError, "MANIFEST"):
            safe_apply.apply_pack(self.dest, self.pack, "0" * 64, act=True)
        self.assertFalse((self.dest / "backups").exists())

    def test_target_symlink_refused(self):
        # app is copied regular; test a payload script's parent link.
        (self.dest / "scripts").symlink_to(self.root / "nowhere")
        with self.assertRaisesRegex(ValueError, "SYMLINK"):
            self.invoke(act=True)

    def test_downgrade_refused(self):
        (self.dest / "app.json").write_text('{"name":"GbotAR0","version":"9.0.0"}')
        with self.assertRaisesRegex(ValueError, "DOWNGRADE"):
            self.invoke(act=True)

    def test_platform_refused(self):
        with patch.object(safe_apply.sys, "platform", "darwin"), self.assertRaisesRegex(ValueError, "LINUX"):
            safe_apply.apply_pack(self.dest, self.pack, self.expect, act=True)

    def test_missing_box_input_before_live_write(self):
        with patch.object(safe_apply, "TEST_INPUTS", ("config/MISSING.json",)), self.assertRaisesRegex(ValueError, "TEST_INPUT"):
            self.invoke(act=True)
        self.assertFalse((self.dest / "backups").exists())

    def test_preflight_failure_before_live_write(self):
        with patch.object(safe_apply, "isolated_preflight", side_effect=ValueError("fixture failure")), self.assertRaises(ValueError):
            self.invoke(act=True)
        self.assertFalse((self.dest / "backups").exists())

    def test_pack_uses_guarded_default(self):
        self.assertTrue(self.manifest["guardedApply"])
        self.assertTrue((self.pack / "SAFE_APPLY.py").is_file())
        self.assertIn("--expect-manifest", (self.pack / "PULL.sh").read_text())
        self.assertIn("SAFE_APPLY.py", ship.WRAPPER_KEEP)


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(SafeApply))
    print("APPLY_TEST_PROOF=" + json.dumps({"success": result.wasSuccessful(), "testsRun": result.testsRun,
                                          "fixtureRoot": str(SafeApply.root), "liveBoxApplied": False}))
    raise SystemExit(0 if result.wasSuccessful() else 1)
