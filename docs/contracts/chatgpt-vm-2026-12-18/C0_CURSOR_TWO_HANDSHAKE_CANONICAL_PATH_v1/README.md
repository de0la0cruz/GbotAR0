# Package use

This package is analysis and template material only. It does not instantiate a Cursor root, open a pair, grant a pen, authorize a seal, or create any external effect.

The current recommended route is:

1. admit the non-CAS Owner bootstrap, independently verify and install the transactional control-plane readiness generation, then compile the program policy;
2. instantiate a distinct CU0 Cursor handshake root while preserving the existing Cursor auditor;
3. close the CLAUDE_CURSOR protocol, admit its exact bounded custody charter, and reach CLAUDE_CURSOR_OPERATIONAL_HANDSHAKE_GREEN;
4. re-attest CU0;
5. close the CURSOR_CODEX protocol, admit its exact bounded custody charter, and reach CURSOR_CODEX_OPERATIONAL_HANDSHAKE_GREEN;
6. commit the `TWO_PAIR_BOUNDED_CUSTODY_TERMINAL_RECEIPT`, then stop.

Here, handshake means both parties are standing-custody eligible for the exact named workflow and have proven context continuity and bidirectional failover. Live custody is active/standby only in v1. It does not mean both may mutate the same resource concurrently, that an active controller moved automatically, or that any secret/provider/effect authority was granted.

Bounded charter/readiness renewal must occur before expiry. A missed predecessor renewal after the later pair has opened, or any missed renewal after the final terminal, permanently fences the old program; this package deliberately forbids delegated cascade rollback in those phases. Resumption then requires a direct-Owner bootstrap under a distinct program/root/gate epoch and never reuses old live rows, leases, sessions, readiness, authority, nonces, or fences.

## Template law

Nothing under the templates directory is an admissible receipt or authority object.

These are fillable examples, not JSON Schema. Live execution must first compile and admit actual JSON Schema or a deterministic validator with required fields, exact enums/patterns, conditional constraints, and `additionalProperties=false`.

Before any template-derived record can be offered:

1. Copy it to a new create-once artifact outside the templates directory.
2. Set template=false and replace the template document class with the exact live record class.
3. Resolve every FILL marker, OR union, placeholder map key, and semantic choice to exactly one allowed value.
4. Remove no mandatory field.
5. Bind full hashes, full Git OIDs, native session identity, terminal epoch, source tuple, authority, expiry, fences, and actual effect counters.
6. Validate the completed bytes against the separately admitted schema.
7. Create the detached digest without writing a self-hash into the subject.
8. Deliver through the admitted transport.
9. Require a receiver-generated semantic receipt; a send ACK is not acceptance.
10. Admit only through the exact parent authority and transactional control plane.

Any unresolved placeholder, template flag, unknown effect, ambiguous CAS, stale session/config/source epoch, or actor-authentication gap is fail-closed.

## Integrity artifacts

`PACKAGE_MANIFEST.v1.json` inventories the frozen package sources and their byte lengths and SHA-256 digests. Detached `.sha256` files cover the three human-readable source documents and the manifest itself; the distributable archive and its detached digest are emitted beside this directory. The manifest deliberately excludes itself and its detached digest so no self-reference is required.
