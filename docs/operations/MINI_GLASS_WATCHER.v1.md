# MINI_GLASS_WATCHER.v1

Current implementation amendment (1.20.18-evidence-lean): deterministic monitoring
is the default; model seats are optional, separately authorized interpreters.
Historical nightly windows below do not renew themselves. No automatic provider
rotation, watcher launch, mirror shipping or host activation follows from this SOP.
Count ALL watcher/relay/executor usage, not only Face tokens. See OWNER.MANUAL.md
and EFFICIENCY_ACCOUNTING.v1.md; those govern the current package default.

Owner **t2034u**. Pair with `BOX_KERNEL_FACE_POKER.v1`.

## Roles
- **One Mini external Terminal/CLI seat** (Codex→Grok→Claude rotate) = Tier B glass. Sees Agentastic panes, Capp0, worktree, Linode hops that Mini already has — because it **lives on Mini**.
- Not three Agentastic panes. Prefer external CLI/TUI. If Agentastic: one pane per provider, reuse only (t2007u).
- Face remains poker; Mini seat writes short receipts, does not Owner-chat.

## Tier B job
1. Keep exactly one Mini glass seat alive for the active provider.
2. Use `gbotar0` measure/look against live Mini worktree.
3. Write progress to `.agng/state/relay/watcher/LAST.json` (+ optional `PING.<id>.json`).
4. Drop wake only when Face should speak.
5. Advance Mini rotation each poke. Never accumulate seats.

## Bus paths (Mini SoT / worktree)
- `.agng/state/relay/watcher/LAST.json`
- `.agng/state/relay/watcher/PINGS/`
- Schema: `schemas/watcher-last.schema.json` in GbotAR0 package.

## Interaction with Tier A
Box seat ≠ Mini seat. Both may run (different hosts, different jobs). Per host: one provider at a time. Shared truth = measure digests + watcher LAST.json via mirror/CopyToBox.

## Hard rules
No invent GREEN/LIVE. INJECTED≠DONE. Paste-as-courier banned once Face is on the task.

## Peers / hop (t2046u)
Box reaches Mini SoT via Tailscale when CopyToBox flaps — `TAILSCALE_BOX_MINI_HOP.SOP.v1.md`. Tier B still writes watcher LAST.json on Mini; Face pulls digests/packs over hop. Full dual-tier map: `DUAL_TIER_TOPOLOGY.SOP.v1.md`.
