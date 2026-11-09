#!/usr/bin/env python3
"""Scoped offline suite. All writes confined to disposable fixtures; no process/network effects."""
import contextlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
# Candidate code is authoritative even if the invoking box exports its live HOME.
os.environ["GBOTAR0_HOME"] = str(ROOT)
for key in ("PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV", "__PYVENV_LAUNCHER__", "PYTHONUSERBASE"):
    os.environ.pop(key, None)
sys.path.insert(0, str(ROOT / "lib"))
forbidden = [Path(p).resolve() for p in os.environ.get("GBOTAR0_TEST_FORBIDDEN_ROOTS", "").split(os.pathsep) if p]
fixture = Path(tempfile.mkdtemp(prefix="gbotar0-hardening-suite-")).resolve()
tempfile.tempdir = str(fixture)
violations = []
fd_paths = {}
original_open, original_close = os.open, os.close


def tracked_open(path, flags, mode=0o777, *, dir_fd=None):
    fd = original_open(path, flags, mode, dir_fd=dir_fd)
    resolved = Path(os.fsdecode(path))
    if not resolved.is_absolute() and dir_fd in fd_paths:
        resolved = fd_paths[dir_fd] / resolved
    fd_paths[fd] = resolved.resolve()
    return fd


def tracked_close(fd):
    original_close(fd)
    fd_paths.pop(fd, None)


def inside(path):
    if isinstance(path, int) or path is None:
        return True
    p = Path(os.fsdecode(path)).resolve()
    return p == fixture or fixture in p.parents


def audit(event, args):
    paths = []
    if event == "open":
        if not isinstance(args[0], int):
            read_path = Path(os.fsdecode(args[0])).resolve()
            if any(read_path == p or p in read_path.parents for p in forbidden):
                violations.append(("foreign_read", [str(read_path)]))
                raise PermissionError("FOREIGN_TREE_READ_BLOCKED")
        mode, flags = args[1], args[2]
        if (mode and any(x in mode for x in "wax+")) or (flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)):
            paths = [args[0]]
    elif event in {"os.mkdir", "os.remove", "os.rmdir", "os.chmod", "os.chown", "os.truncate"}:
        # Resolve tempfile cleanup's relative directory-descriptor paths.
        if event in {"os.remove", "os.rmdir"} and len(args) > 1 and args[1] not in {-1, None}:
            parent = fd_paths.get(args[1])
            paths = [parent / os.fsdecode(args[0])] if parent is not None else ["/UNBOUND_DIRECTORY_FD"]
        else:
            paths = [args[0]]
    elif event in {"os.rename", "os.link", "os.symlink"}:
        paths = [args[0], args[1]]
    elif event.startswith("sqlite3.connect") and args and event == "sqlite3.connect":
        raw = os.fsdecode(args[0])
        if raw.startswith("file:"):
            if "mode=ro" not in raw:
                paths = [raw.removeprefix("file:").split("?", 1)[0]]
        elif raw != ":memory:":
            paths = [raw]
    if event in {"subprocess.Popen", "os.system", "socket.connect", "socket.bind"} or any(not inside(p) for p in paths):
        violations.append((event, [str(p) for p in paths]))
        raise PermissionError("OFFLINE_SUITE_EFFECT_BLOCKED: " + event)


sys.addaudithook(audit)
os.open, os.close = tracked_open, tracked_close
names = [
    "ir_capsule.test_core",
    "tower.test_hardening", "tower.test_efficiency",
    "lean.test_face_loop", "router.test_send_health",
    "router.test_lane_send.PaneTests", "router.test_lane_send.CatalogTests", "router.test_lane_send.TtyTests",
    "router.test_decision_face.LandLook", "router.test_decision_face.PinLook",
    "router.test_decision_face.PaneBind", "router.test_decision_face.PaneKeyTerminal",
    "throughput.test_throughput", "supervisor.test_stage1",
    "measure.test_friction.TriadParse", "measure.test_friction.ParkedSectors",
    "measure.test_friction.InboxPlane", "measure.test_friction.InjectArgv", "measure.test_friction.MiniFlap",
    "measure.test_delivery_gate_current",
    "measure.test_situationship_courier_scope",
    "measure.test_copy_evidence",
    "measure.test_copy_evidence_v2",
    "update.test_update.ShardRoundtrip.test_pack_apply_roundtrip",
    "update.test_update.ShardRoundtrip.test_wrapper_tgz_apply",
    "update.test_update.ShardRoundtrip.test_unsafe_path_rejected",
]
stage = int(os.environ.get("GBOTAR0_SUPERVISOR_TEST_STAGE", "7"))
for number in range(2, stage + 1):
    names.append("supervisor.test_stage" + str(number))
if stage == 7:
    names.append("supervisor.test_holdouts")
with contextlib.ExitStack() as stack:
    stack.enter_context(patch("router.mcp_pane_reload.discover_pane", return_value=None))
    stack.enter_context(patch("spine.cursor.advance_after_land", return_value={"ok": True, "fixture": True}))
    stack.enter_context(patch("throughput.holds.load_holds", return_value=[{"id": "fixture-hold", "status": "binding", "effective": True, "applies_to": ["S13"]}]))
    suite = unittest.defaultTestLoader.loadTestsFromNames(names)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
print("offline_effect_violations=" + str(len(violations)))
print("first_violations=" + repr(violations[:5]))
print("sqlite_violations=" + repr([v for v in violations if v[0] == "sqlite3.connect"][:2]))
print("fixture_root=" + str(fixture))
origins = {}
local_names = {p.name.removesuffix(".py") for p in (ROOT / "lib").iterdir()}
for name, module in list(sys.modules.items()):
    raw = getattr(module, "__file__", None)
    if raw and name.split(".")[0] in local_names:
        path = Path(raw).resolve()
        origins[name] = str(path)
        if ROOT / "lib" not in path.parents:
            violations.append(("foreign_module", [name, str(path)]))
proof = {"schema": "gbotar0.offline-suite/1.0", "success": result.wasSuccessful() and not violations,
         "testsRun": result.testsRun, "failures": len(result.failures), "errors": len(result.errors),
         "effectViolations": len(violations), "candidateRoot": str(ROOT), "moduleOrigins": origins}
print("SUITE_PROOF=" + json.dumps(proof, sort_keys=True))
raise SystemExit(0 if proof["success"] else 1)
