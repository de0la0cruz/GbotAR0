# DUAL_TIER_TOPOLOGY.SOP.v1 — Face Tier A + Mini glass Tier B + hop

Current implementation amendment (1.20.18-evidence-lean): deterministic monitoring
is the default; model seats are optional, separately authorized interpreters.
Historical nightly windows below do not renew themselves. No automatic provider
rotation, watcher launch, mirror shipping or host activation follows from this SOP.
Count ALL watcher/relay/executor usage, not only Face tokens. See OWNER.MANUAL.md
and EFFICIENCY_ACCOUNTING.v1.md; those govern the current package default.

**Owner:** t2046u (topology night) · admit roots t2034u / t2040u  
**Kind:** Logistics + Face topology SOP · sequences not ninth routines  
**Version surface:** `1.20.17-dual-tier` (topology documented here; package bump optional)  
**Routine window:** `dual-tier-face-poker-till-2355` through **23:55 ET**

## Peers (read first)
- Tier A detail: `BOX_KERNEL_FACE_POKER.v1.md`
- Tier B detail: `MINI_GLASS_WATCHER.v1.md`
- Hop: `TAILSCALE_BOX_MINI_HOP.SOP.v1.md`
- Dayclose: `DAYCLOSE_BOX_MIRROR.SOP.v1.md`
- File-in: `FILE_IN_PACKAGE.SOP.v1.md`
- Admit fan: `OWNER_ADMIT_FAN.SOP.v1.md`

## Topology (2026-09-12 ET)

```text
Owner radio ── Face (poker) ──┬── Tier A: box + GbotAR0 mirror + ONE box CLI seat
                              │     scripts/tier-a/ · measure digests · silence on no change
                              ├── Tier B: ONE Mini external CLI glass
                              │     scripts/tier-b/briefs/ · watches Agentastic/Capp0/worktree
                              └── Bus: worktree .agng/state/relay/watcher/LAST.json (+ PINGS/)
Logistics hop (when CU_FLAP): Tailscale box↔Mini  (NOT a second SoT writer)
```

### Tier A — box kernel
- Face + box GbotAR0 measure digests
- **ONE** box CLI seat — Codex→Grok→Claude rotate; **never accumulate panes**
- Computer-use on **box desktop only**
- Scripts: `scripts/tier-a/`

### Tier B — Mini glass
- **ONE** Mini external CLI seat watching Agentastic / Capp0 / worktree
- Briefs: `scripts/tier-b/briefs/`
- Writes receipts to watcher bus; does not Owner-chat

### Bus
- SoT: worktree `.agng/state/relay/watcher/LAST.json` (+ `PINGS/`)
- Face diffs digests; **silence on no change**
- Shared truth reaches box via dayclose pack / hop / CopyToBox

### Hop (tonight)
- Box `gbotar0-box` `BOX_TAILSCALE_IP` ↔ Mini `edgars-mac-mini` `MINI_TAILSCALE_IP`
- Prefer CopyToBox; fallback Tailscale scp when `FLAP.json` = CU_FLAPPING
- Split: **mirror-flap** vs **inject-liveness** (SPINE.PLAYABLES gap #6)

## One-pane / one-seat law
- Per host: exactly one active provider seat
- Never three Agentastic panes as “watchers”
- Advance rotation after each poke

## Face poker
1. `gbotar0 look measure` (reuse TTL when fresh)
2. Diff digest vs last spoken → unchanged + no wake → **silence**
3. On delta/wake: one Face line; optionally brief current seat
4. Owed writes via CopyToBox or Tailscale hop — not paste-as-courier
5. Through **23:55 America/Detroit** the admit night (routine `dual-tier-face-poker-till-2355`)

## Topology changes table

| When | Change | Law |
|---|---|---|
| t2034u | Dual-tier Face + Mini glass admitted | one seat / host |
| t2040u | Dayclose box mirror sequence | COPYTOBOX≠DONE until receipt |
| t2046u | Tailscale hop + CU_FLAP split + admit-fan playables | hop ≠ second writer · mirror-flap ≠ inject-dead |

## Never
- Invent GREEN / LIVE
- Box as second Owner-canon writer
- Put `100.x` in public MCP/Funnel
- Treat ListMachines green as CopyToBox alive
- Ninth routine for hop / admit-fan / ir-clean
