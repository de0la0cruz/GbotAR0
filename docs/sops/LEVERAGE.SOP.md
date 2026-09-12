# SOP — leverage plane (last-state + jumps)

**DO NOW:** `gbotar0 play` then `gbotar0 next`. Jump is not act.  
**REFER:** `state/jumps/PLAY.md` · `state/mirror/TREE.md` · `axioms/MIXED_REGISTER.md` · `axioms/MIRROR_IS_NOT_CANON.md`

1. After `gbotar0 measure`, the tower also writes `state/mirror/LATEST.json` (worktree last-state inventory).
2. `gbotar0 tree` reprints that topology. `gbotar0 play` / `next` / `go <id>` print instruction then referents.
3. `gbotar0 open <id>` reveals the primary path in Finder. It does not edit, stamp, or send.
4. `gbotar0 graphify <question>` runs `graphify query` in the bound worktree. No rebuild.
5. `gbotar0 bridges` lists MCP server **names**, AEN triad CLI, app-triad windows, graphify graph. Listing ≠ starting.
5a. `gbotar0 windows` opens AG:NG-2 · GbotAR0 · Capp0 panes. Route to AG:NG-2 is read-only. Not `gbotar0 triad`.
6. Binding drift: if a later WORKFLOWS successor exists than the probe bind, the mirror flags it. Do not silently retarget the probe.
7. Mirror ≠ canon. Jump ≠ act. See `axioms/MIRROR_IS_NOT_CANON.md`.
8. Write-forward watch refreshes the mirror on ordinary worktree writes (debounce + M06). It does not clone the tree.
