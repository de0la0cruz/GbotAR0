# FILE_IN_PACKAGE.SOP.v1 — Mini SoT paths · no scratch-only

**Owner:** t2046u · **Kind:** Logistics law  
**Peers:** `DAYCLOSE_BOX_MIRROR.SOP.v1.md` · `TAILSCALE_BOX_MINI_HOP.SOP.v1.md`

## Intent
Scripts, docs, and playables belong under Mini `Desktop/GbotAR0/`. Box is a **mirror**. `/workspace` on box is scratch — never the only copy.

## Where files live (Mini SoT)
| Kind | Path under `Desktop/GbotAR0/` |
|---|---|
| Ops SOPs | `docs/operations/` |
| Sequences catalog/runners | `lib/sequences/` |
| Daycycle / hop / inject / tier scripts | `scripts/daycycle/` · `scripts/hop/` · `scripts/inject/` · `scripts/tier-a/` · `scripts/tier-b/` |
| AIDE sequence cards | `aide/` |
| Mirror receipts | `state/mirror/` |
| Hop status | `state/minilink/` (e.g. `HOP.json`, `FLAP.json`) |

Worktree Owner stamps stay under worktree `.agng/state/owner/<sector>/` (not invented on box).

## Box mirror
- Prefer: dayclose pack → CopyToBox → `box-apply-dayclose-mirror.sh`
- Fallback: Tailscale scp pack / individual paths → same apply / extract
- Receipt: `state/mirror/*_PULL_RECEIPT.json` with sha256 + `via`

## Laws
- Never leave new SOPs/scripts **only** in `/workspace` scratch
- After Face authors on box: hop **to Mini first**, then mirror back (or author on Mini, then hop to box)
- `COPYTOBOX≠DONE` / hop≠DONE until pull receipt on the receiving side
- Mini = SoT · Box apply is mirror-only · no second writer

## Face checklist
1. Write under Mini `Desktop/GbotAR0/…` (or stage then scp into it)
2. `shasum -a 256 FILE | awk '{print $1}' > FILE.sha256` when house style wants sidecar
3. Pack or scp to box `/home/box/GbotAR0/` preserving paths
4. Quote receipt sha

## Face laws (pointer)

- **GbotAR0 first, then script:** `docs/operations/GBOTAR0_FIRST_THEN_SCRIPT.SOP.v1.md` (Owner **t2084u**). Before raw Shell/osascript, look Operating.Tree / Catalogue / `gbotar0 --help` / runbooks; prefer playables; on gap, implement under `scripts/` + wire `bin/gbotar0` + runbook — no Face-only one-offs for routine asks.
