# scripts/tier-a

Current: Supervisor Stage 1 safety boundary. Historical nightly authority does not renew itself.

| Script | Role |
|--------|------|
| `start-grok-tier-a.sh` | Compatibility entry; reports BLOCKED, never starts Grok |
| `seat-up.sh` | Compatibility entry; no kills, tmux changes, confirmations or provider launch |
| `briefs/TIER_A_BRIEF.LATEST.md` | Current Face→seat brief |

Both preserve existing running seats. `--help` is read-only; `--act` still denies.
The prior scripts are retained in the Stage 1 pre-change archive, not executable
fallbacks. A future scoped launch adapter needs exact owned-process identity,
normal permission controls, current authority, lease and measured budget.
See `docs/operations/SUPERVISED_AGENCY.BLUEPRINT.v2.md` and its pinned guiding bind.
