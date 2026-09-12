"""Kernel return codes. The Bot speaks only when escalate is true."""

SILENT = frozenset(
    {
        "injected",
        "retry_unpark",
        "blocked",
        "noop_running",
        "noop_gated",
        "noop_blocked",
        "noop",
        "cp_idle",
        "cas_held",
        "cas_won",
        "cas_same_attempt",
        "cas_expired",
    }
)

ESCALATE = frozenset(
    {
        "cas_split",
        "cas_missing",
        "cp_fork",
        "failed",
        "incomplete_template",
        "cp_idle",
        "cas_io",
        "escalate",
    }
)

REFUSE = frozenset(
    {
        "not_done",
        "no_evidence",
        "cp_fork",
        "no_worktree",
        "agentastic_down",
        "lane_running",
        "dirty_unrelated",
        "stale_packet",
        "incomplete_template",
        "gate_human",
        "gate_verify",
        "gate_merge",
        "session_alive",
        "kernel_busy",
        "cas_held",
        "cas_self_stale",
        "cas_state",
        "cas_version",
        "cas_split",
        "cas_io",
        "cas_missing",
    }
)
