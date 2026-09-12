# Update — sharded Mini → box mirror

**Problem:** Grok Bot’s own computer (`/home/box/GbotAR0`) has no easy path to the latest GbotAR0. Pasting `lib/` in chat is high-token and low-quality. The full `GbotAR0-mirror.tgz` works, but it is heavy and CopyToBox flaps. Mini already having the files does **not** update the box.

**Law:** reason once → write the forwarder → run the forwarder forever. Skills are names. Mini is SoT. Box is never a second writer. Bot names the hop. Mac/box scripts carry the bytes.

## Research — highest efficiency + quality

| Path | Tokens | Quality | Use |
|---|---|---|---|
| Paste files in chat / shard TTY | catastrophic | no sha, no apply receipt | NEVER |
| Full `GbotAR0-mirror.tgz` through Bot | high | works, Bot narrates a tree | cold box only |
| Silence because Mini wrote | zero | box stays stale | NEVER |
| **Name `update` → `update_card` JSON** | ~200 | Mini version + `needs_ship` + dest | **look** |
| **Mac `update ship` shard pack** | 0 Bot file tokens | size-capped shards + MANIFEST sha | **routine Mini→Desktop** |
| **CopyToBox + box `update apply`** | one name | APPLY.py verifies sha onto `/home/box/GbotAR0` | **routine box** |
| Pin skills once | 0 after pin | unshakeable names | setup |

Highest efficiency: **the Bot does not carry the app.** Cursor/Owner write on Mini. `update ship` writes `~/Desktop/GbotAR0-shard.tgz`. CopyToBox moves that one file. Box apply lands it. Bot compares Mini card `version` to box `gbotar0 version`.

Highest quality: **content-addressed shards.** Each `update ship` writes the **complete live referential set** as size-capped shards (not a 22MB tree tarball). `SHIPPED.json` is what Mini last staged. Apply fails closed if a shard file does not match the manifest. A delta-only wrapper is not used — a missed CopyToBox must not leave the box short. Full-tree export remains the cold-box fallback (`gbotar0 mirror-export --full`).

## Referential set (what is sharded)

`app.json` · `INDEX.md` · `PACKAGE.md` · `bin/` · `cards/` · `skills/` · `docs/operations/` · `config/` (includes `look.pin.json` — Mini look card for box hunt, not AGNG2) · `lib/` (no `.venv`, no `__pycache__`) · `daycycle/` close-only law + `run/` (SOP_CLOSE / SOP_RESUME / close-day / wake-check) · `aide/` (Face obedience substratum; LOOK only; `green: false`) · `schemas/` (version-surface · aide-load · ir-tty · compact)

Ship fails closed on `VERSION_SURFACE_STALE` when `INDEX.md` / `PACKAGE.md` banners ≠ `app.json` version.

Not shipped as routine: receipts history, measure runs, media, git, daycycle `archive/` `capsules/` `handoff/` `state/`.

Pinned names the Bot already has (do not re-ship in chat):

`wf_calibrate` · `operating` · `grill_me` · `update` · `RELAY` · `ROUTINES` · `EIGHT.ROUTINES` · `WRITE_FORWARD.BOT.PACKET`

## Mac / box commands

```
gbotar0 update                 # LOOK card (needs_ship, version)
gbotar0 update snapshot        # write INDEX after a material Mini write
gbotar0 update ship            # shard pack on Desktop (routine)
gbotar0 update ship --since <ver>  # delta only. box must already be <ver>
gbotar0 update apply <tgz> --dest /home/box/GbotAR0   # box; never Mini /Users dest
gbotar0 update pull            # apply default workspace/Desktop shard
gbotar0 mirror-export          # same as update ship
gbotar0 mirror-export --full   # full tree. cold box only
```

After this Cursor session (or any Mini write):

```
gbotar0 update ship
# CopyToBox ~/Desktop/GbotAR0-shard.tgz → /workspace/mirrors/gbotar0-shard.tgz
# on box:
gbotar0 update apply /workspace/mirrors/gbotar0-shard.tgz --dest /home/box/GbotAR0
gbotar0 version
```

## Bot loop (four beats — same as every skill)

```
1. SUMMON   gbotar0 measure          (or skip if this beat already summoned)
2. NAME     update
3. RUN      MCP update_card  OR  gbotar0 update
4. JUDGE    compare card.version to box `gbotar0 version`
            needs_ship=true → name update ship
            box version != Mini version → name CopyToBox + update apply
            versions match → silence
```

NEVER: paste `lib/` · paste OWNER.MANUAL · shard file bodies · treat the full tarball as the everyday path · silence because Mini already wrote · become a second writer on box · auto-resume `gbotar0-mini-mirror-pull`.

## MCP

`update_card` — LOOK only. Returns the card. Forbidden: inject, file bodies, run_shell.

Reload Relay so Bot sees the new `do` / `bot` lines.
