# DAYCLOSE_BOX_MIRROR.SOP.v1 — playable day-close → box mirror

**Owner:** t2040u · hop fallback t2046u · **Kind:** sequence (not a ninth routine)  
**Play:** `gbotar0 look sequence box-mirror-day` → inspect → `… box-mirror-day --act`  
**Scripts:** `scripts/daycycle/box-mirror-day-close.sh` · `scripts/daycycle/box-apply-dayclose-mirror.sh` · `scripts/hop/dayclose-pull-via-ssh.sh`  
**Hop SOP:** `TAILSCALE_BOX_MINI_HOP.SOP.v1.md`

## Intent
At close of day, **all** Mini GbotAR0 updates from that day land on the box mirror. Mini wrote ≠ box has it. `COPYTOBOX≠DONE` until apply receipt — Tailscale scp **also** clears the owed hop (receipt `via`).

## Chain (`→` = inspect)

```text
close-day (or existing CLOSE_RECEIPT)
  → update ship
  → box-mirror-day-close.sh   # packs ~/Desktop/GbotAR0-dayclose-mirror.tgz + DAYCLOSE_MIRROR_RECEIPT
  → Face hop (prefer CopyToBox; fallback Tailscale scp)
  → box-apply-dayclose-mirror.sh
  → gbotar0 version / DAYCLOSE_PULL_RECEIPT
  → STOP
```

### Hop branch (tonight proved)
1. **Prefer** CopyToBox → `/workspace/mirrors/gbotar0-dayclose-mirror.tgz`
2. **If CU_FLAPPING / CopyToBox dead:**  
   `scp edgardelacruz@MINI_TAILSCALE_IP:Desktop/GbotAR0-dayclose-mirror.tgz /workspace/mirrors/gbotar0-dayclose-mirror.tgz`  
   or `scripts/hop/dayclose-pull-via-ssh.sh`
3. Verify sha (example tonight: `1e46b0e7…` — always rehash live pack)
4. Apply · write `state/mirror/DAYCLOSE_PULL_RECEIPT.json` with `via: copytobox | tailscale-scp`

Both branches end at the **same** apply receipt. Name `COPYTOBOX≠DONE` may stay; SCP clears the owed hop when receipt lands.

## When
- Standing: weekday **23:50 ET** Face routine `gbotar0-daycycle-close` (after `close-day`)
- Owner leave-seat close: same hop before you walk away
- Do **not** invent a second 23:55 AGNG2 clock
- Mid-day topology packs may reuse the hop scripts without running Close-day

## Pack includes
- `GbotAR0-shard.tgz` / shards from `update ship`
- `daycycle/archive/YYYY-MM-DD/` + `daycycle/handoff/`
- Playables/scripts/SOPs that must survive on box (`scripts/tier-a`, `scripts/tier-b`, `scripts/hop`, `scripts/daycycle`, dual-tier + hop docs, sequence catalog/cli, lean, `app.json`)

## Laws
- Box is never a second writer for Owner canon
- Close ≠ product GREEN / LIVE
- `INJECTED≠DONE` · `COPYTOBOX≠DONE` until pull receipt (scp counts)
- Prefer this dayclose pack over hoping the 15-min ship tick already covered archive
- Never put Tailscale `100.x` in public MCP/Funnel

## Face checklist (one breath)
1. Mini: `scripts/daycycle/box-mirror-day-close.sh` (or sequence `--act`)
2. Hop: CopyToBox **or** `scripts/hop/dayclose-pull-via-ssh.sh`
3. Box: apply (pull script calls apply) · quote sha from `DAYCLOSE_PULL_RECEIPT.json`

Peers: `docs/sops/BOX_MIRROR.SOP.md` · `daycycle/SOP_CLOSE.md` · `BOX_KERNEL_FACE_POKER.v1.md` · `TAILSCALE_BOX_MINI_HOP.SOP.v1.md`
