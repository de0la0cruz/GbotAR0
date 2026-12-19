# Transactional outbox and result drain

## Request side

`relay-cycle.mjs --commit` first commits an immutable logical intent and immutable physical attempt. Mutable state is derived from those attempts and is reconstructed on the next cycle if a process dies before the state write.

`drain-outbox.mjs --publish` scans every sidecar-verified attempt. An attempt is complete for transport only when a publication receipt binds that exact attempt digest. Missing receipts are republished through the configured PEACH v1.2 emitter. The same attempt replays byte-for-byte; a later attempt has a different packet manifest, message digest, and PEACH semantic idempotency key while retaining the same logical correlation.

## Reply side

`drain-result-inbox.mjs` scans ready-last messages in the canonical PEACH `incoming/` directory. It ignores non-result messages, exact-admits only local `RESULT_OR_REPLY_REFERENCE` messages, validates the result packet, sender route, map, correlation, strategy, authority, subject/readback roots, and caused-by local intent, then settles the intent.

Transport publication, ready markers, ROOT awareness, and result packet presence are not semantic completion. Only exact-admitted event evidence can settle an intent.

## Recovery order

1. Run one relay cycle with `--commit`.
2. Drain the request outbox with `--publish`.
3. Drain the canonical result inbox.
4. Run settlement and health checks.
5. Repeat at bounded cadence with existing service supervision; never busy-loop.

Crash recovery is by deterministic rescan of immutable attempts and ready-last result messages, not by trusting a process-local queue.
