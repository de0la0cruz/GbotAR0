# GbotAR0 1.20.23-delivery-evidence

Mini-source code packaging update requested by the Owner on 2026-09-15.
This freezes repairs already present after 1.20.22; it does not assert they were
newly implemented during packaging. No inherited package GREEN or B6 PASS.

## Included repair areas

- Confirmed delivery requires typed=true, cli_confirmed=true and rc=0; command
  success, inbox/spool records and old INJECTED labels are insufficient.
- Unconfirmed/spooled/failed records do not manufacture WHO_OWES_ER debt. Existing
  historical records are conservatively interpreted, not overwritten or ACKed.
- Sender-side tail observations bind the actual pane, message and body digest.
  Unknown outcomes require reconciliation, never blind resend or a changed ID.
- Existing exact-scope B6 continuation/correction/remaining-lens relay validators
  retain their pinned Owner, caller, admission and journal requirements. Old
  scope-specific pins are historical, not reusable fresh admissions.
- Existing child-aware MCP reload, receipt/front-run, CLI and test changes are
  packaged without changing their authorization or runtime selection.

No automatic outbox-drain daemon is installed. Old spool records may contain
expired authority. Configuration, machine identity, lanes, keys, secrets and
mutable state are deliberately excluded from the guarded Linux code payload.
The separate Mini route metadata repair is not a box identity binding.

## Apply and proof

Use the exact CopyToBox archive and inner MANIFEST.json hashes from its build
receipt. Run SAFE_APPLY.py without --act first on the existing Linux mirror;
then --act only after PREFLIGHT_PASS. It preserves box-owned inputs, uses an
isolated offline candidate, backs up changed code and verifies installed bytes.
Do not fall back to the unguarded APPLY.py if the guarded path rejects the pack.
Source hash verification and local offline tests are not remote installation
proof. Require the box APPLY_RECEIPT path and full SHA before saying applied.

The release source index deliberately excludes its own JSON and the version
metadata to avoid a hash cycle; the shard manifest binds the complete payload.
Prior metadata and root manifest are preserved in
state/update/pre-1.20.23-20260915T212930Z/. No services, models, stores, lease
consumption, Path-1, dispatch or GREEN/LIVE follows from this code update.
