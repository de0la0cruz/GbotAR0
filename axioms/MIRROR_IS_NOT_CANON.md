# Mirror is not canon · Jump is not act

GbotAR0 **measures** sector predicates. It may also **mirror last state** of the bound worktree and **jump** to a path.

Those are three distinctions. Do not collapse them.

1. **Measure** (`state/measure/LATEST.json`) — who is PRESENT / NOT_LIVE / HELD. Truth of predicates.
2. **Mirror** (`state/mirror/LATEST.json`) — last observed worktree topology (folders, packages, git head, MCP names, binding drift). **Not a copy of the tree. Not canon.**
3. **Jump** (`state/jumps/`) — go to the path that measure + mirror just named. **Not an act.** HOLDs still bind. Tower still does not stamp LIVE, remint S12A, or start Path-1.

`mirror-export` / `update ship` stages a **sharded tarball of this package** for Grok Bot’s computer. `mirror-export --full` is the cold-box whole-tree tarball. Neither is the worktree last-state mirror.

Graphify query from the tower is orientation. Rebuild stays Owner-admitted in the worktree.

Empty graphify ≠ ABSENT. Mirror dirty-count ≠ a file list (secrets).

Write-forward watch may refresh this mirror as the worktree is written. Watch ≠ EOD. See `axioms/WRITE_FORWARD_IS_NOT_EOD.md`.
