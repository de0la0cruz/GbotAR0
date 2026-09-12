# REMOTE SERVER — publish card (≤40 lines)

**Name:** `remote` · Home: this tower.  
**Ref:** `docs/infrastructure/REMOTE_SERVER.md` · **CLI:** `gbotar0 remote`

Tailscale Funnel. How Grok reaches FastMCP. Not how work moves.

```
https://edgars-mac-mini.tail9ff217.ts.net/mcp
→ 127.0.0.1:8787
```

Grok rejects localhost / RFC1918 / `100.x`. Funnel `*.ts.net` is the URL.  
Mini Grok: loopback `127.0.0.1:8787/mcp`. Grok Bot: Funnel Plugins `relay`. Do not hairpin.  
Bearer from `state/wf/mcp.bearer` — cat once, never commit.

After reboot: `gbotar0 wf mcp start`. Mac asleep → blind.

Twin name: `fastmcp`. Product name: `relay`.
