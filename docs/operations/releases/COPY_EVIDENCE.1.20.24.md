# Copy evidence reader 1.20.24

Scope: distinguish source export, peer-measured copy and guarded mirror apply.
The old surface called a local export a CopyToBox hop and classified freshness
using export time before copy time. A successful 11:54Z copy was therefore hidden
behind the older export clock. Both defects are corrected, not bypassed.

The Mini reader consumes `state/minilink/COPY_EVIDENCE.v1.json` containing a full
SHA256. The immutable receipt is `state/minilink/copy-evidence/<sha>.json`.
It requires the exact copy schema, confirmed tool result, matching source and
destination hashes/sizes and current export pin, and rehashes the source archive.
It rejects symlink paths, oversized input, absent/unparseable/future/stale clocks,
wrong hosts and destination paths. The existing 120-minute horizon is unchanged.
Pointers are installed only after receiver evidence is read back and verified.
No copied or synthetic FLAP/LATEST timestamp is used. Normal measurement derives
the host signal; resource/identity/admission and no-resend gates still apply.

This is peer-measured evidence under local same-UID custody, not a remote signature.
The box receives code only, not Mini state, identities, config, corpus, keys or
delegations. A box without the corresponding locally verifiable receipt fails
closed; installing this code does not manufacture box or Mini freshness.

The payload starts from the exact previously frozen 1.20.23 archive, with only
this repair, release metadata, and existing selected restored/renewed B6 relay
files overlaid. Unrelated dirty Mini files are excluded. Frozen B6 runtime files
and pinned `may_act.py` bytes are not edited by this repair.

Use SAFE_APPLY.py preflight, then the same manifest with --act only on success.
The installer backs up changed paths, guards concurrent changes and verifies
installed bytes. No service restart, broad spool drain, producer dispatch, new
resource window, Path-1 start or product GREEN/LIVE/B6 PASS follows this update.

Verification: focused receipt rejection cases plus the isolated tower suite.
Exact test counts, archive, manifest, member hashes and apply receipts are in the
create-once release handoff; offline PASS is not runtime or product PASS.
