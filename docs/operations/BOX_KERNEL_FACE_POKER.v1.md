# BOX_KERNEL_FACE_POKER.v1

Current implementation amendment (1.20.18-evidence-lean): deterministic monitoring
is the default; model seats are optional, separately authorized interpreters.
Historical nightly windows below do not renew themselves. No automatic provider
rotation, watcher launch, mirror shipping or host activation follows from this SOP.
Count ALL watcher/relay/executor usage, not only Face tokens. See OWNER.MANUAL.md
and EFFICIENCY_ACCOUNTING.v1.md; those govern the current package default.

Owner **t2034u**. Dual-tier topology with `MINI_GLASS_WATCHER.v1`.

## Roles
- **Box + GbotAR0 mirror** = APPLICATION kernel (measure digests, lean poll, continuity when Mini local-exec is dark).
- **One box CLI seat** (Codex→Grok→Claude rotate) = Tier A large-AI interpreter. Computer-use on **box desktop only**.
- **Face** = POKER / Owner radio. Speaks only on digest delta, wake file, owed-write progress, or `OWNER_DECISION:*`.

## Tier A job
1. `gbotar0 look measure` on box mirror (reuse TTL when fresh).
2. Diff digest vs last spoken; unchanged + no wake → **silence**.
3. On delta/wake: one Face line to Owner; optionally brief the current box seat with the digest.
4. When Mini local-exec holds: journal/pin/CopyToBox owed file work without paste-as-courier.
5. Advance box rotation after each poke. Exactly **one** box watcher CLI — never three.

## Token law
Face is interrupt line, not continuous narrator. Measure digests are O(1). Large-model burn stays on the box seat.

## Bus
- Watcher/Face wake: `cli-portals/state/FACE_WAKE.json` (box) and worktree `.agng/state/relay/watcher/` (shared receipts when mirrored).
- Never invent GREEN/LIVE. INJECTED≠DONE.

## Until
Owner window: constantly on through **23:55 America/Detroit** the night of admit (t2034u).

## Scripts
- `scripts/tier-a/seat-up.sh` — one box/Mini CLI seat
- `scripts/tier-a/start-grok-tier-a.sh`
- `scripts/tier-a/briefs/TIER_A_BRIEF.LATEST.md`

## Peers / hop (t2046u)
When Mini local-exec / CopyToBox **CU_FLAPS**, logistics hop is Tailscale SSH box↔Mini — see `TAILSCALE_BOX_MINI_HOP.SOP.v1.md` and full map in `DUAL_TIER_TOPOLOGY.SOP.v1.md`. Hop ≠ second writer. Split **mirror-flap** vs **inject-liveness**; SSH-up does not auto-ALLOW `may-act` inject.
