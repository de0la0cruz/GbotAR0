# BOX_MIRROR.SOP — Mini → Grok Bot computer (sharded)

## Canon
- **Source:** `/Users/edgardelacruz/Desktop/GbotAR0` (Mini)
- **Mirror:** `/home/box/GbotAR0` on Grok Bot’s own computer
- **Direction:** one-way Mini → box pull (Mini wins). Box is never a second writer.
- **Routine hop:** sharded tarball on Desktop → CopyToBox → box apply
- **Daycycle on box:** SOP_CLOSE / SOP_RESUME / `run/` ship. `archive/` `capsules/` `handoff/` `state/` stay Mini-only.
- **Cold-box fallback only:** full `~/Desktop/GbotAR0-mirror.tgz`

## Export (Mini) — leveraged shards
```bash
gbotar0 update ship
# or: gbotar0 mirror-export
# writes ~/Desktop/GbotAR0-shards/  (MANIFEST + APPLY.py + shard-*.tgz)
# writes ~/Desktop/GbotAR0-shard.tgz (one CopyToBox wrapper)
# writes state/update/SHIPPED.json + state/mirror/EXPORT_RECEIPT.json
```

15-min tick (`bin/gbotar0-mirror-export-tick.sh` / `com.gbotar0.mirror-export.plist`) calls `update ship`, not the full tree.

Cold box (no `/home/box/GbotAR0` tree yet):

```bash
gbotar0 mirror-export --full
# writes ~/Desktop/GbotAR0-mirror.tgz
```

## Pull (Grok Bot’s computer)
1. CopyToBox `~/Desktop/GbotAR0-shard.tgz` → `/workspace/mirrors/gbotar0-shard.tgz`
2. Box apply (tree already present):

```bash
gbotar0 update apply /workspace/mirrors/gbotar0-shard.tgz
# or: /home/box/GbotAR0/bin/gbotar0-mirror-pull.sh
```

3. First hop on an **old** box (no `lib/update/apply.py` yet):

```bash
mkdir -p /tmp/gbotar0-shard
tar xzf /workspace/mirrors/gbotar0-shard.tgz -C /tmp/gbotar0-shard
python3 /tmp/gbotar0-shard/APPLY.py --dest /home/box/GbotAR0 --pack /workspace/mirrors/gbotar0-shard.tgz
```

4. Verify: box `gbotar0 version` == Mini card `version`. Then `gbotar0 mirror-pull-receipt` if the apply script did not already write `state/mirror/PULL_RECEIPT.json`.

CopyToBox / machine Shell fail hard when Mini Grok Bot desktop app is offline. That is expected. Do not invent a second writer. Surface `MIRROR_STALE` once. Flap machine (`state/minilink/FLAP.json`): ListMachines green ≠ CopyToBox — states `DISCONNECTED` · `MACHINES_OK` · `CU_FLAPPING` · `COPY_FAIL` · `COPY_OK` · `CU_READY`.

## Day-close (Owner t2040u) — playable

At close of day, pack **all** day's updates (ship shard + day's `daycycle/archive` + handoff + playables/scripts) and CopyToBox:

- Play: `gbotar0 look sequence box-mirror-day` → `--act`
- SOP: `docs/operations/DAYCLOSE_BOX_MIRROR.SOP.v1.md`
- Artifacts: `~/Desktop/GbotAR0-dayclose-mirror.tgz` · `state/mirror/DAYCLOSE_MIRROR_RECEIPT.json`

This is the end-of-day hop. Mid-day still uses `update ship` + small shard.

## Cadence
Standing Relay routine `gbotar0-mini-mirror-pull` remains **Owner-paused 2026-09-02**. This package does **not** resume it. The new lever is `gbotar0 update ship` (Mini) + box `update apply`. Owner/Relay still run CopyToBox when Mini is up. On material Mini writes (especially `app.json` version bump), ship + CopyToBox + apply in the same Mini-online beat.

## Stale alarm
`gbotar0 doctor` prints `MIRROR_STALE` when:
- box `app.json` version ≠ last export / pull receipt version, or
- Mini export is newer than last pull.

Bot judge (stronger): MCP `update_card` `version` vs box `gbotar0 version`. Match → silence. Lag → name ship / CopyToBox / apply. Never paste `lib/`.

## Do not
- Treat box mirror as a second writer for Owner-facing canon
- Shard AGNG2 or rsync the Mini worktree because WF_CP moved
- Add a 23:55 AGNG2 clock. Close-day writes `config/look.pin.json` (look card). Existing `update ship` carries it. Box hunt uses the pin; acts stay Mini.
- Nested-tar the export inside the package `var/`
- Auto-resume the paused Relay routine from this tree
- Silence because Mini already wrote — the box still needs the shard
- Paste file bodies or treat the full tarball as the everyday path
