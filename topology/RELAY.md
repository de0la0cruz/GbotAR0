# Topology — Relay (FastMCP + Remote Server)

Mini origin. Funnel publishes loopback. Grok looks. Kernel writes.

```
Grok Bot / Mini Grok
        │  HTTPS + Bearer
        ▼
MINI_TAILNET_NAME/mcp     ← remote
        │  Tailscale Funnel
        ▼
127.0.0.1:8787/mcp                       ← fastmcp
        │
        ▼
WRITE_FORWARD kernel (this tower)
```

Names: `fastmcp` · `remote` · `relay`. Cards in `cards/`. Instruction: `docs/infrastructure/INSTRUCTION.md`.  
`MINI_TAILSCALE_IP` is Tailscale SSH, not a Grok MCP URL.
