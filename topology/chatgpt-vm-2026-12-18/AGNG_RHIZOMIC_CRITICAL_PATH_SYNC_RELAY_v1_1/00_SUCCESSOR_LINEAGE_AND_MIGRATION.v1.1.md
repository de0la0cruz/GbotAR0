# v1.1 successor lineage and migration

This package is the create-once successor to `AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_0`. It does not rewrite or invalidate the v1.0 archive.

## Exact predecessor anchors

```text
predecessorPackageId       AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_V1_0
predecessorArchiveSha256   04adcb5d5e836dafd30b1d87efc72ab7c04d2b9399c667c43d80bace8ee9a7d8
predecessorManifestSha256  4f20cf00395da69af15e73b76f613d5d904cc60d57582ae10aae77be1fed2dba
predecessorPayloadSha256   ece0c93cd827fa53e84a9e9809fae3029d6cf86cfd9fe9006f46f3a02a1e5e15
predecessorMapSha256       0a6a3d1e791727d982b06f3ac3f51c59aadcf016185516b546c2916484a4cdd3
```

The critical-path map bytes remain unchanged in v1.1. The successor hardens the execution bridge around that map.

## Why a successor exists

v1.0 proved the map, action-receipt boundary, joins, backoff, and RCA model. Final runtime stress testing found four operability edges that belong in a successor:

1. a logical relay intent and its physical retry attempt were one document;
2. repeated `record-event` calls could collide only because the current timestamp changed;
3. PEACH packet construction/publication was specified but not executable from this package; and
4. remote result events had no exact admission-and-settlement command.

v1.1 closes those edges without broadening substantive authority.

## Migration law

- Keep v1.0 artifacts and archive immutable.
- A v1.0 planning map may be reused because its exact digest is unchanged.
- Do not import v1.0 mutable intent-state files directly. Recompile coordination events first, then let v1.1 create new logical intents and delivery-attempt state.
- A v1.0 coordination event is admitted only after strict validation and exact sidecar verification. If its absolute subject path is no longer resolvable, preserve it as historical evidence but do not use it for a new effect.
- A v1.0 in-flight relay must be superseded by one v1.1 logical intent. Its predecessor key may be cited in the v1.1 admission receipt, but the old attempt counter is not silently inherited.
- Never run v1.0 and v1.1 relay daemons against the same mutable intent root.
- Switch the endpoint's active relay pointer only after v1.1 canary, PEACH publication, remote-event admission, settlement, restart, and rollback tests pass.

## Authority continuity

The Owner coordination authorization carries forward. Substantive work still requires its own exact current work order, executor, effect class, fence, and expiry. This successor does not authorize deployment, custody, handshake, provider mutation, signing, broadcast, or source work outside an admitted pen.

