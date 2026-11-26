# scripts/inject — IR clean / direct RPC (Face-supervised)

Owner **t2046u**. Pair with `OWNER_ADMIT_FAN.SOP.v1.md` · sequence `ir-clean`.

**Do not leave dangerous unattended auto-inject.** Face supervises every send.

## When
- Wrong body bound to mid (E1 standing-spool)
- `_latest` overwrite clobbered good `tty_path` (E2)
- `route send` TERMINAL_FAIL on stale `--instance` (E3)
- Need clean successor mid (E5) — never retype same mid / different body

## ir-clean chain
```text
archive bad IR.*.delivery.json / outbox tty away from receipts
  → mint successor mid (new IR.*.raw.tty.txt)
  → bind tty_path to THAT file only
  → inject (ir-tty if clean, else direct agent.send)
  → land → chase ER
```

## Direct Agentastic socket RPC (pattern)

```python
# Face-supervised sketch — resolve newest socket, agent.send with EXPLICIT body.
from pathlib import Path

def resolve_socket(dir=Path.home()/".agentastic/sockets"):
    socks = sorted(dir.glob("agentastic-*.sock"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not socks:
        raise SystemExit("no agentastic socket")
    return socks[0]

sock = resolve_socket()
body = Path("IR.C1.NEWMID.raw.tty.txt").read_text()
# Prefer house Agentastic client: agent.send with explicit body.
# terminal.focus may Unknown while agent.send ok — INJECTED≠DONE; chase ER; no tight-resend (E4)
print({"socket": str(sock), "body_bytes": len(body), "green": False})
```

## Prefer order
1. Archive bad receipts out of `_latest` path
2. Mint **new** mid + `.raw.tty.txt`
3. Try `gbotar0 sequence ir-tty --key <new mid> --act` if bind is clean
4. Else socket `agent.send` with explicit body · write delivery receipt yourself
5. `gbotar0 land <mid>` · chase ER · silence while moving

## Never
- Retype same `message_id` with different body
- Follow standing spool for new admit
- Auto-inject from watch / unattended cron
- Invent GREEN from `agent.send` ok
