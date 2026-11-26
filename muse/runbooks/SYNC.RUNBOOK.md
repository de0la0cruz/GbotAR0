# SYNC runbook — keep the two muse copies in agreement

Canonical: Mac `/Users/edgardelacruz/Desktop/GbotAR0/muse`.
Mirror: VM `~/workspace/gbotar0/muse`.

## VM -> Mac (I changed the VM copy)

1. For each changed file, `device.invoke files.write` the full new content to
   the matching Mac path (parent folder must exist; `files.mkdir` first if new).
2. Re-read the Mac file (`files.read`) and compare with the VM file.
3. Update `state/HOME.json` `last_sync` on both copies.

## Mac -> VM (the Mac copy changed, or I need the latest)

1. `device.invoke files.read` the Mac file.
2. `muse.write` the content to the matching VM path.
3. Update `state/HOME.json` `last_sync` on both copies.

## Rules

- Never claim sync from a write receipt alone; verify by re-reading.
- New files go to both copies in the same pass; update `INDEX.md` too.
- If the Mac is unreachable, work in the VM copy and sync on reconnect —
  say so plainly, don't silently diverge.
