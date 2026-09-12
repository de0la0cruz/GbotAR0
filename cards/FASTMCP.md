# FASTMCP — process card (≤40 lines)

**Name:** `fastmcp` · Home: this tower.  
**Ref:** `docs/infrastructure/FASTMCP.md` · **CLI:** `gbotar0 fastmcp`

Loopback MCP process. Same WRITE_FORWARD kernel. Not the writer of worktrees.

```
lib/wf/.venv + lib/wf/mcp_http.py
127.0.0.1:8787/mcp
Bearer: state/wf/mcp.bearer
tools: 12 (look + lane_* + triad_*). GET / = 200. Mini=loopback. Bot=Funnel.
```

`gbotar0 wf mcp status|start|stop`  
401 without Bearer is healthy. Do not bind 0.0.0.0. Do not add inject.

Twin name: `remote`. Product name: `relay`.
