# AG:NG canonical application topology

Status: `DESIGNED_AND_PARTIALLY_WIRED_NOT_ACTIVATED`

This document is the navigation contract for the repository. It classifies the
existing folders without moving historical receipts, staged successors, or
generated files. The machine-readable companion is
`docs/operations/canonical-state.v1.json`; verify it with
`pnpm topology:verify`.

## Product topology

```text
REGEX SOURCE + knowledge/regex
        |
        v
packages/document-processing -> packages/db <- apps/web
        |                         ^             |
        v                         |             v
normalized storage -> apps/worker + Redis -> packages/retrieval
                                                  |
                         S12 lexical/ASTsp/SSE --+-- OpenAI file_search
                                                  |
                                                  v
                                      cited parable candidate
                                                  |
                                      A0 audit / C0 integration
                                                  |
                                  approved digest-bound envelope
                                                  |
                         apps/cloud-bridge (outbound only, disabled by default)
                                                  |
                         Supabase control plane + Netlify bounded portal
                                                  |
                                      opaque projection only
                                                  |
                                      AEN Path-1 commitment
                                                  |
                              four independent validators (future)
```

The local Owner Station remains the only place that may read Dropbox, call
OpenAI, retrieve corpus evidence, synthesize a parable, approve output, or
write to the configured Dropbox output root. The cloud plane may authenticate,
reserve quota, stage private opaque objects, persist job state, and render
bounded projections. It does not become a second retrieval or synthesis
runtime.

AEN receives only approved digest commitments. It must never receive source
text, Dropbox paths, OpenAI prompts or credentials, normalized corpus bodies,
Supabase mailbox contents, or Netlify control traffic. AEN finality is a
separate readback predicate, not a portal badge or a local UOL receipt.

The current `REGEX SOURCE` folder has a 293-file referential pin. The live
Edgar Registry and its 291-file calibration overlay remain separate, exact,
protected pins until a separately authorized registry successor is adopted.
The two counts must not be collapsed by a folder scan or by a generated
candidate.

## Folder authority map

| Classification             | Folders                                                         | Meaning                                                           |
| -------------------------- | --------------------------------------------------------------- | ----------------------------------------------------------------- |
| Canonical source           | `REGEX SOURCE/`, `knowledge/regex/`                             | Immutable corpus and registry inputs                              |
| Canonical local runtime    | `apps/web/`, `apps/worker/`, `packages/`                        | The local application and trusted processing boundaries           |
| Canonical cloud runtime    | `apps/cloud-web/`, `packages/cloud-db/`                         | Bounded portal and Supabase control plane                         |
| Outbound boundary          | `apps/cloud-bridge/`                                            | Disabled-by-default mailbox bridge; never a second worker         |
| Sector 12 protocol source  | `WORKFLOWS/agng-sector12-regex-astsp-sse-v1.0.0/`               | Reproducible workflow source and historical protocol material     |
| Sector 12 runtime join     | `packages/regex-astsp-sse/`                                     | Installable package mapped onto `packages/retrieval`              |
| Candidate chain source     | `aen/path1-node/`                                               | Four-validator Path-1 source candidate; not started               |
| Non-BFT candidate          | `aen/node/`                                                     | D1A one-validator loopback devnet; never the BFT target           |
| Coordination evidence      | `.agng/`, `.context/`, `.agentastic/`, `AIR-FROM-AIR-20260822/` | Receipts, custody, proposals, and mirrors; not runtime authority  |
| Derived candidates         | `REGEX GENERATIONS/`, `artifacts/`, `fixtures/`                 | Candidate or test material; never an immutable source replacement |
| Generated index            | `graphify-out/`                                                 | Query through Graphify; do not ingest raw graph snapshots         |
| Historical/staged material | Successor folders beneath `WORKFLOWS/` and `.agng/`             | Retained lineage, not current runtime configuration               |

Physical relocation is intentionally deferred. The repository has thousands
of untracked coordination artifacts and preserved source files; a manifest-led
classification prevents accidental deletion, authority promotion, or evidence
rewrite. A later cleanup may relocate only items with an explicit lineage and
owner-approved write order.

## Agent-family topology

Claude, Codex, and Grok are governance, implementation, audit, and evidence
lanes. They are not synonymous with AEN validator identities.

```text
Mini/C0  source integration, S12 runtime join, digest envelope
Mini/A0  independent audit, boundary and receipt verification
Mini/G0  registrar, route admission, operational verification

Air/C0   proposal to Mini/C0 only
Air/A0   audit evidence to Mini/A0 only
Air/G0   operations evidence to Mini/G0 only
```

Each Air lane remains disposable and non-canonical. It cannot approve,
publish into the Mini worktree, deploy, sign, broadcast, or declare AEN
finality. The exact Mini counterpart verifies an Air proposal before import.
No new broker or cross-family rerouting is introduced.

The future AEN validator set must use four independent infrastructure and key
domains. Claude/Codex/Grok may provide distinct approvals and audits, but
provider-family labels must not be used as consensus power or validator keys.

## Promotion states

The following states are authoritative until a later approved manifest replaces
them:

| Surface       | Current state                              | Meaning                                                                     |
| ------------- | ------------------------------------------ | --------------------------------------------------------------------------- |
| Sector 12     | `JOINED_AS_PACKAGE_NOT_ACTIVATED`          | Runtime join is gated and opt-in; no source rewrite or product activation   |
| S12 Spark     | `PROPOSED_NOT_CANONICAL_NOT_APPROVED`      | Candidate output only; disjoint from the corpus                             |
| Cloud portal  | `BOUNDED_CONTROL_PLANE_NOT_HOSTING_CORPUS` | Control/projection surface, not retrieval or synthesis                      |
| AEN D1A       | `DISABLED_SINGLE_OPERATOR_NON_BFT`         | Loopback development candidate only                                         |
| AEN Path-1    | `SOURCE_IMPLEMENTED_NOT_STARTED`           | Four-validator source candidate; no keys, signing, broadcast, or live chain |
| Product route | `INACTIVE`                                 | No functional product or chain route is activated                           |

An artifact filename containing `APPROVED`, `ACTIVE`, `GREEN`, or `FINAL` does
not promote a state. Promotion requires the current manifest, exact bytes,
current custody, independent audit, root approval, and—only for AEN—verified
block execution and readback.

## Approval-ready sequence

1. Pin the 293-file source corpus and registry identities.
2. Resolve the current Sector 12 promotion manifest.
3. Wire the S12 join into local retrieval using the exact frozen revisions.
4. Generate cited parable candidates locally through the existing OpenAI path.
5. Audit candidates independently with A0 and integrate with C0.
6. Project only bounded job/artifact metadata into Supabase and Netlify.
7. Keep the outbound bridge disabled until its current gates and receipts exist.
8. Prepare Path-1 public inputs and four independent validator domains.
9. Use separate Owner permits for sign and broadcast, one exact commitment.
10. Close only after block execution, AppHash/light-client evidence, state
    readback, and complete receipts. `CheckTx`, a tx hash, or a UI badge is
    insufficient.

The implementation in this change completes the manifest, documentation, and
local S12 join gate. Cloud deployment and Path-1 execution remain separately
gated effects.
