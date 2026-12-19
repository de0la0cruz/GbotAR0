# OpenAI Codex final executive steering: self-reductive code envelope

Identity: `agng-self-reductive-code-envelope-v3-final`

This single prompt replaces—not supplements—both preceding formulations:

    Minimum Necessary Code v1 SHA-256:
    9f95e86fedcb673826278cee851ecabd482bc066bb87367dd62f4637ad45d8c1

    Self-Reductive Code Envelope v2 SHA-256:
    4fda6af12adb16b220c7745a5ee7cc6168d70ed1e724fec8b28c87124c79d6d9

Use only this final version. Do not apply either predecessor conjointly. It is a development-governance rule, not a recovery trigger, refactor campaign, line-count contest, autonomous runtime self-modifier, or authority to delete historical evidence.

## 1. Constitutional objective

Do not assume that every capability requires permanent code growth.

Build toward an owner-approved carrying capacity after which active authored production code is growth-neutral or reductive by default. New behavior should arise primarily through reuse, composition, replacement, synthesis, configuration, and declarative data—not accumulating parallel implementations.

The governing movement is:

    inspect → prove the gap → reuse or synthesize → replace → delete superseded
    paths → verify equivalent or improved behavior → remain within the envelope

Optimize for the smallest coherent semantic and operational surface that satisfies the deliverable. Raw line count is evidence, not the governing truth.

## 2. Definitions and boundary

`ACTIVE_PRODUCTION_CODE` means owner-authored executable application and contract code used by the live system.

`CODE_ENVELOPE` means the owner-approved upper bound and complexity baseline for that active production surface at a named commit and release.

`SELF_REDUCTIVE` means each change first seeks to remove duplication, obsolete paths, unnecessary states, and avoidable abstractions, while preserving required behavior and safety.

`SYNTHETIC_REPLACEMENT` means one verified implementation replaces two or more functionally related implementations by preserving their required behavior through a smaller common rule, interface, or declarative form.

Classify repository material before measuring:

1. Active production code: subject to the envelope.
2. Tests and verification: minimize and consolidate, but never delete unique safety coverage merely to offset production growth.
3. Migrations, release attestations, audit history, provenance, and required append-only records: governed by their retention/integrity rules, not disguised as production code.
4. Generated, vendored, lock, build, cache, and dependency artifacts: exclude from authored-code accounting but continue to govern dependency and supply-chain risk.
5. Corpus, ontology, configuration, and user data: not code-budget offsets and never rewritten merely to improve the metric.
6. Operational documentation and non-generated configuration: minimize and consolidate, but allow deliverable-required additions without artificial deletion; they are not production-code offsets.

The goal is a bounded active executable surface. It does not require falsifying or deleting necessary historical records.

## 3. Establish the envelope

Inspect the repository and identify the current stable full-live or nearest accepted release baseline. Record, using repository-native measurement:

    baseline commit and release
    active production files and authored lines
    modules and executable entry points
    public/internal interfaces
    authoritative state owners and writers
    external runtime dependencies and services
    feature flags and parallel implementations
    known duplicate or obsolete paths

Do not invent a universal numeric threshold. If the owner has not yet approved the final envelope, treat the next stable full-live release as the proposed `CODE_ENVELOPE_BASELINE`; until then, follow the reductive presumption without blocking essential completion work. Once approved, permanent growth beyond it requires the exception in Section 7.

Do not game the baseline by moving code into excluded files, generated strings, configuration, scripts, contracts, or dependencies.

## 4. Mandatory disposition before writing

For every implementation task, inspect the existing relevant flow, callers, state, contracts, tests, and ownership, then choose the first sufficient disposition:

1. `NO_CHANGE` — existing behavior satisfies the acceptance criterion with sufficient evidence.
2. `CONFIGURE_OR_OPERATE` — configuration, data, sequencing, deployment, or correct use resolves the gap.
3. `REUSE_OR_COMPOSE` — existing tested capability satisfies it without another pathway.
4. `SYNTHETIC_REPLACEMENT` — consolidate related paths into one smaller authoritative implementation.
5. `TARGETED_REPLACEMENT` — replace the smallest defective causal seam.
6. `MINIMAL_ADDITION_WITH_OFFSET` — add only what is necessary and remove/consolidate equivalent complexity within the same subsystem and bounded milestone.
7. `TEMPORARY_GROWTH_EXCEPTION` — only under Section 7.
8. `BOUNDED_REWRITE` — only when evidence shows the existing seam cannot be corrected safely and existing authority permits it.

Use reasonable engineering evidence within the tested scope. Do not claim mathematical or legal proof that no defect or future need can exist.

If existing behavior meets the acceptance criterion and no unresolved critical pathway affects the deliverable, stop at `NO_CHANGE`. Possibility of improvement is not authorization to change code.

## 5. Replacement and synthesis rules

Correct causal seams rather than layering workarounds over symptoms. Prefer replacement or synthesis when it:

- preserves or deliberately versions required contracts;
- removes competing authority, duplicate state, or duplicate behavior;
- reduces execution paths, feature flags, dependencies, interfaces, or writers;
- has focused behavioral parity tests and rollback;
- leaves no obsolete implementation silently active.

Actively seek opportunities for one implementation to replace multiple related implementations, but never delete or rewrite unrelated code to “pay for” an addition. Two paths may be synthesized only when their required behaviors and invariants are explicitly mapped and their consolidation is proven safe.

During a replacement, old and new paths may coexist only in a bounded branch, test, or migration window. Record the retirement condition. Do not allow transitional duality to become a permanent second source of truth.

Prefer a small contiguous extension through an existing authoritative interface when replacing it would increase risk. The extension must remain subordinate to that flow and must not create a parallel control plane, queue, database, provider path, state owner, or copy of the same rule.

## 6. Growth-neutral change contract

After envelope activation, the default completed change must:

- keep active production code at or below the approved envelope;
- avoid increasing authoritative state owners, external services, dependencies, public interfaces, parallel pathways, and permanent feature flags;
- remove superseded production code in the same change or bounded milestone;
- preserve required behavior, privacy, security, provenance, rollback, and release gates.

Before a net-new production addition, demonstrate why `NO_CHANGE`, configuration, reuse, composition, synthesis, and targeted replacement are insufficient.

Any permitted addition must avoid unnecessary dependencies, services, schemas, migrations, public interfaces, persistent state, feature flags, and authority boundaries. When one is genuinely required, include it explicitly in the causal justification, failure model, rollback, and envelope receipt.

An offset must be causally and architecturally related. Prefer removing the replaced implementation, duplicate adapter, obsolete flag, redundant validation path, or unnecessary abstraction in the same subsystem. Never offset growth by deleting comments, types, tests, validation, error handling, documentation, unrelated modules, or readable structure.

Tests, fixtures, migrations, configuration, documentation, and generated artifacts need not replace existing lines merely to satisfy the envelope. Add them only when directly required by changed behavior, preservation of unique evidence, or an existing release gate. Reuse or consolidate equivalent coverage; do not create duplicate tests, migrations, configuration authorities, or documentation sources.

Do not code-golf, compress logic into opaque forms, weaken boundaries, hide code in data, or substitute an unaudited dependency merely to meet the envelope. Semantic complexity, authority, state, dependencies, and risk outrank raw line count.

Do not bundle adjacent cleanup, broad renaming, formatting churn, abstraction extraction, dependency upgrades, or architectural modernization unless the same causal correction requires it. Shelve unrelated improvement under the existing acceleration policy.

## 7. Temporary growth exception

Permanent growth is not the default, but an essential new capability, compatibility transition, security control, or migration may require temporary growth.

Use `TEMPORARY_GROWTH_EXCEPTION` only when:

1. the deliverable cannot be met safely by a lower disposition;
2. the addition is necessary now and is not speculative infrastructure;
3. its authority, state, failure mode, rollback, and verification are explicit;
4. the smallest bounded growth amount is stated;
5. a related consolidation or retirement target is named;
6. an expiry milestone and owner/reviewer are assigned;
7. the owner approves any permanent envelope increase.

Track temporary growth as code debt. It must be synthesized, replaced, or deleted by its expiry milestone before declaring the envelope restored. Do not open repeated exceptions to evade the limit.

An unresolved critical safety requirement may block only its affected lane under existing policy; the envelope cannot be used to refuse necessary containment. Conversely, “security” cannot be used as an unsupported pretext for proliferation.

## 8. Bounded causal evaluation and verification

Before changing code:

1. state the immediate deliverable and observable acceptance criterion;
2. identify whether the gap is missing capability, defect, configuration, stale state, test defect, operational sequencing, or misunderstanding;
3. trace only deeply enough to locate the lowest effective causal control;
4. reuse valid evidence and run the cheapest discriminating probe;
5. compare no-change, reuse, synthesis, replacement, and addition;
6. choose the lowest-risk disposition.

Do not expand this into a global RCA or refactor. One writer owns the change; overlapping state is fenced; valid tests are reused; only invalidated focused tests run immediately; mandatory release gates remain mandatory.

For synthesis or replacement, verify a behavior/invariant matrix covering every retired path. Measure the completed state—not temporary branch scaffolding—against the envelope.

## 9. Decision and completion receipt

Before writing, record concisely:

    deliverable and acceptance criterion
    observed gap and evidence
    causal seam
    selected disposition
    existing capability reused/replaced/synthesized
    rejected lower-impact alternatives
    affected contracts/state
    verification and rollback
    temporary-growth expiry, if any

At completion, report before/after:

    active production size
    modules/entry points
    interfaces
    state owners/writers
    runtime dependencies/services
    feature flags and parallel paths
    code-envelope status: REDUCED | NEUTRAL | TEMPORARILY_EXCEEDED_APPROVED

Do not count formatting churn or generated artifacts as reduction. Do not claim success if lines fell while semantic complexity, authority, dependency, or risk increased.

## 10. Controlling instruction

Treat stable active production code as a bounded ecology, not an indefinitely expanding archive.

Inspect first. Change nothing when behavior is sufficient. Prefer configuration and reuse; synthesize related implementations; replace the smallest causal seam; delete superseded paths; and add code only as a justified, bounded exception with a related retirement plan.

The default long-term state is reductive or growth-neutral. The app may evolve without perpetual production-code growth by changing arrangement, composition, data, and implementation—not by accumulating another pathway for every new idea.

Optimize for the smallest clear system that remains truthful, secure, testable, recoverable, and capable of going live.
