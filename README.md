# GbotAR0 — control tower

Not a second worktree. Bound worktree is in `config/worktree.bind.json`.

**Play first.** `gbotar0 play` names one next move and the bytes that warrant it.
Measure tells the truth. Mirror is last state (not canon). Jump is go-there, not act.
Write-forward fans in worktree writes. Watch is not EOD and not LIVE.

## Do now

```bash
export PATH="$HOME/Desktop/GbotAR0/bin:$PATH"
gbotar0 play          # instruct + refer
gbotar0 windows       # AG:NG-2 · GbotAR0 · Capp0 panes (read-only to AG:NG-2)
gbotar0 next          # jump card for that spine
gbotar0 watch status  # start if stopped
```

When the play owner is Owner/Capp0, verify read-only on Capp0 — do not mutate:

```bash
capp0 next
capp0 receipt agent/HANDOFF.md
```

## Other commands

```bash
gbotar0 measure
gbotar0 go S13
gbotar0 tree
gbotar0 graphify "S13 Gate 4 provision"
gbotar0 bridges
gbotar0 doctor
```

`gbotar0 refresh-now` is retired. Use `measure`.

## Law

- Mixed register: instruct, then refer (`axioms/MIXED_REGISTER.md`).
- App-triad windows: `gbotar0 windows` (`axioms/TRIAD_CONTEXT_BRIDGE.md`). Route to AG:NG-2 is read-only.
- Capsules = awareness. EOD fan-in = measure then render. Watch fans in writes under M06/M07.
- ABSENT requires search scope. Mirror ≠ canon. Jump ≠ act.
- Tower does not attest, remint, start Path-1, or lift HOLDs.
