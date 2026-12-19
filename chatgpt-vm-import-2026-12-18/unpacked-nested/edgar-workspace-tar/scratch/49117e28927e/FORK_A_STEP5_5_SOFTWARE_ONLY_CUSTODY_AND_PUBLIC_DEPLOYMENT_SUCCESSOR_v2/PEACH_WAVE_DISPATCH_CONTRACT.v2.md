# PEACH wave dispatch contract

For every wave, G0 creates a dispatch record with:

- package manifest digest and v1 archive digest;
- wave ID and exact predecessor receipt digest;
- executor root and independent checker root;
- target repository/worktree and expected base commit/tree;
- exact writable paths and forbidden paths;
- admitted commands/capabilities and expiry;
- input artifact digests;
- required output class/status/path;
- COMMITTED, NOT_COMMITTED, and UNKNOWN result mapping;
- zero-secret and software-only predicates;
- retry/idempotency key and authoritative readback.

The executor may fan out bounded child tasks. It remains responsible for joining
their results and proving the wave's atomic invariant. A child result never
advances the root wave by itself.

The checker independently reads the committed result and authoritative
poststate. It must not reuse the implementation execution ID. A disagreement
produces `WAVE_AUDIT_MISMATCH_QUARANTINED`, freezes downstream effects, and
dispatches repair against the last green predecessor.

Green automatically dispatches the next applicable wave. A missing hardware
wallet is never a blocker. An active positive hardware dependency is a repair
item in the current wave. Narrow external dependencies are only provider
identity/terms/MFA, unapproved paid resources, or genuinely independent
validator participation.

