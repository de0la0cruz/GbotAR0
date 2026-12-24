# TAILSCALE_BOX_MINI_HOP.SOP.v1 — logistics hop box↔Mini

**Owner:** t2046u · **Kind:** Logistics SOP (sequence `mini-hop`, not a ninth routine)  
**Play:** `gbotar0 look sequence mini-hop` → inspect mode → Face hop  
**Peers:** `DUAL_TIER_TOPOLOGY.SOP.v1.md` · `DAYCLOSE_BOX_MIRROR.SOP.v1.md` · `FILE_IN_PACKAGE.SOP.v1.md`

## Intent
When CopyToBox / Mini local-exec **CU_FLAPS** (ListMachines green ≠ Shell/CopyToBox alive), Tailscale SSH is the **logistics hop**. Mini remains SoT. Box apply is mirror-only. Never a second writer for Owner canon.

## Peers (tonight 2026-09-12 ET)

| Host | Hostname | Tailscale IP | Role |
|---|---|---|---|
| Box | `gbotar0-box` | `BOX_TAILSCALE_IP` | one-way mirror · Face Tier A |
| Mini | `edgars-mac-mini` | `MINI_TAILSCALE_IP` | SoT · Tier B glass |
| Air | `agng-aen-rpc` | `AIR_TAILSCALE_IP` | visible peer (not SoT) |
| Tailnet | — | — | `de0la0cruz@` |

- Tailscale on box: **1.102.4** · `tailscaled` **manual start** (no systemd).
- Box ed25519 fingerprint: `SHA256:EQCNYnCMeWLXN80Xx1qRnYqkl+1ILkPklwhiC0kfx68`
- Pubkey comment: `gbotar0-box@tailscale` (authorized on Mini).

## When to use
- CopyToBox aged / `state/minilink/FLAP.json` = `CU_FLAPPING`
- Face needs dayclose pack, Owner stamp land, topology/docs pack on box
- `ListMachines` green but Shell/CopyToBox dead

**Split clocks (gap #6):** **mirror-flap** ≠ **inject-liveness**. Tailscale restores logistics without waiting CopyToBox. CU_FLAPPING may still block `may-act` lane-send — do not treat SSH-up as inject ALLOW.

## Install / start (box)
```text
# already installed tonight; recovery if sock missing:
sudo nohup tailscaled \
  --state=/var/lib/tailscale/tailscaled.state \
  --socket=/var/run/tailscale/tailscaled.sock \
  --port=41641 >/tmp/tailscaled.log 2>&1 &
# then: sudo tailscale up  (Owner auth once)
```

## Status → ping → hop mode
```text
scripts/hop/tailscale-box-status.sh
  → tailscaled up?
  → tailscale status
  → ping Mini MINI_TAILSCALE_IP
  → mode = copytobox | tailscale-scp | blocked
```

Sequence look: `gbotar0 look sequence mini-hop` → JSON with `mode` · never invent GREEN.

## SCP recipes (BatchMode)
```bash
# box → pull from Mini
scripts/hop/scp-from-mini.sh Desktop/GbotAR0-dayclose-mirror.tgz /workspace/mirrors/gbotar0-dayclose-mirror.tgz

# box → push to Mini
scripts/hop/scp-to-mini.sh /path/local.file Desktop/GbotAR0/state/relay/courier/...

# dayclose fallback
scripts/hop/dayclose-pull-via-ssh.sh
# → /workspace/mirrors/gbotar0-dayclose-mirror.tgz → sha check → box-apply → DAYCLOSE_PULL_RECEIPT via=tailscale-scp
```

SSH base (from box):
```text
ssh -o BatchMode=yes -o ConnectTimeout=10 edgardelacruz@MINI_TAILSCALE_IP
scp -o BatchMode=yes … edgardelacruz@MINI_TAILSCALE_IP:…
```

## Laws
- Never put `100.x` Tailscale addresses in public MCP / Funnel
- Funnel stays **look-only**
- Mini = SoT · Box = one-way mirror
- `COPYTOBOX≠DONE` until pull receipt — Tailscale scp **also** clears the owed hop (name may stay; receipt records `via`)
- Do not invent GREEN / LIVE
- Do not mutate Owner stamps over this hop — courier lands files Owner already authored
- Hop ≠ inject door · Hop ≠ second writer

## Recovery
1. `pgrep tailscaled` — if missing, restart per install block
2. `tailscale status` — Mini `active`?
3. `ssh -o BatchMode=yes edgardelacruz@MINI_TAILSCALE_IP true`
4. If key rejected: confirm pubkey comment `gbotar0-box@tailscale` on Mini `authorized_keys`
5. Still blocked → STOP · report · do not invent alternate writer

## Scripts
- `scripts/hop/tailscale-box-status.sh`
- `scripts/hop/scp-from-mini.sh` · `scp-to-mini.sh`
- `scripts/hop/dayclose-pull-via-ssh.sh`
- `scripts/hop/land-owner-stamp.sh`
