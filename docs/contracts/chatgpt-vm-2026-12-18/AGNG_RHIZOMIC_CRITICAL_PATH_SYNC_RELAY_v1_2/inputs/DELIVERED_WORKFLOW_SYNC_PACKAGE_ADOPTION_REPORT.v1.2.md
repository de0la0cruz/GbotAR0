# Delivered workflow-sync package adoption report

The delivered archive is a useful conceptual design package. It is not itself a sealed executable authority package: it has no package manifest or detached sidecars, its README names `emit_correlated.py` and `evidence_check.py` although neither file is present, and its provenance folder contains only a placeholder README. Its Python map query works, and both JSON files parse strictly without duplicate keys.

## Adopted and made executable

| Delivered idea | v1.2 implementation |
|---|---|
| Stable correlation across retries and strategies | Canonical trace correlation remains independent of strategy epoch. |
| Physical attempts distinct | Each attempt has an immutable record, digest, packet directory, manifest, and PEACH semantic identity. |
| Transactional outbox | `drain-outbox.mjs` republishes committed attempts that lack a publication receipt, including after restart. |
| Waiter initiative and nudges | Every due attempt creates a new physical nudge; the same attempt replays identically. |
| Last contributor follows through | Planner continues the join-ready consumer-action obligation until exact consumer evidence is admitted. |
| Evidence ladder | A closed machine state model and transition validator separate transport, awareness, action, contribution, join, integration, terminal, and RCA. |
| Event history and source provenance | Attachment hash/inventory, map hash, events, attempts, packets, admissions, and settlement remain reconstructable. |

## Preserved stricter v1.1 rules

- A folder or prompt is not substantive authority.
- Recency alone never overrides a stronger exact receipt, fence, cryptographic binding, recusal rule, or explicit supersession.
- A blocker/RCA is a semantic receipt but not successful completion and not an excuse for silence.
- Wave 3 remains three independent two-contributor pair joins followed by an exact six-contributor triad-current join; the delivered `cardinality: 3` summary is not used as executable topology.
- A1 remains explicitly non-gating, and Cursor/CUR0 remains a bounded optional pen with required dependency count zero.
- PEACH transport and ROOT awareness never settle an intent.

## Corrected gaps in the delivered input

- Missing runner claims are not repeated.
- The input's `newest evidence wins` phrase is replaced with typed evidence precedence plus explicit conflict quarantine.
- The input's `BLOCKED_RCA` terminal wording is split: RCA terminates one failed strategy but the coordination obligation continues under a successor strategy until exact action, not-applicable proof, or lawful impossibility disposition.
- The input is bound as design provenance rather than self-promoted into live status.
