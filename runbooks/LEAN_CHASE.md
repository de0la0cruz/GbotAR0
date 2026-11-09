# Runbook — lean chase

```bash
export PATH="$HOME/Desktop/GbotAR0/bin:$PATH"
gbotar0 lean register --file WATCHSET --expect FULL_SHA  # preview exact obligations
gbotar0 lean register --file WATCHSET --expect FULL_SHA --act
gbotar0 lean front-run     # primary post-inject tick; silence when unchanged
gbotar0 lean active
```

New IR delivery records register watches automatically. No guessed receipt SHA.
Clock STOP: `lean front-run --clock-stop`. No dispatch, repair or model call.
Legacy pin+ping still works. Provider-watch prepares a brief only, never a process.
Separate Face beats: `lean after-holds`, `lean second-look`, `lean close`.
See docs/operations/LEAN_CHASE.SOP.v1.md for exact contracts and proof boundaries.
