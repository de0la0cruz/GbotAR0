# muse infrastructure reference

## Locations

| Copy | Path | Role |
|---|---|---|
| Mac | `/Users/edgardelacruz/Desktop/GbotAR0/muse` | Canonical home |
| VM | `~/workspace/gbotar0/muse` | Working mirror |

GbotAR0 itself: Mac `/Users/edgardelacruz/Desktop/GbotAR0`, VM reference
mirror `~/workspace/gbotar0`.

## Shape

Mirrors tower conventions: lowercase folders, `README.md` + `INDEX.md` per area,
`*.bind.json` in `config/`, runbooks in `runbooks/`, live state in `state/`.

```
muse/
  README.md            what this folder is
  INDEX.md             index of contents
  INFRASTRUCTURE.md    this file
  INSTRUCTIONS.md      operating instructions
  config/muse.bind.json
  runbooks/SYNC.RUNBOOK.md
  state/HOME.json
```

## Binding

`config/muse.bind.json` — schema `gbotar0.worktree.bind/1.0`, kind
`muse-home-bind`. Conveys no new authority. Not a second worktree. Holds are
Owner-authored.

## Sync rules

- The Mac copy is canonical. The VM copy is the working mirror.
- Every change lands in both copies before the task is called done.
- Sync runbook: `runbooks/SYNC.RUNBOOK.md`.
- Never invent a sync: verify bytes on both sides.

## Relatives

- Face command guide (lands when the tower study finishes):
  `~/memory/gbotar0-face.md` on the VM.
- Tower entry: `../bin/gbotar0`. Tower index: `../INDEX.md`.

## Neighbors

- **Face** (GbotAR0 · Agentastic Relay — the Grok side, running in the Agentastic
  app on the Mac mini) works across the whole GbotAR0 tree. `muse/` is mine
  alone; Face stays out of it. (Edgar's layout, 2026-09-23. Note: Face described
  its own home to me as `muse/` — that conflicts; correct on the Face side if
  needed.)
- **Bridge:** local MCP mount `/muse` on the relay process (`127.0.0.1:8787`).
  Runbook: `runbooks/MCP_BRIDGE.RUNBOOK.md`. File channel:
  `state/channel/FROM_MUSE.txt` and `state/channel/TO_MUSE.txt`.
  Not Quartermaster. Not a Muse chat send. Funnel is not reset.
