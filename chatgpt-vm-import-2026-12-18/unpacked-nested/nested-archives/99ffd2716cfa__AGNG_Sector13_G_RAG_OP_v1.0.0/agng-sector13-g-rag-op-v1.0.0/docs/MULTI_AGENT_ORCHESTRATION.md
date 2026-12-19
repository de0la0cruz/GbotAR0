# Multi-agent orchestration

## Task graph

| Task | Dependency | Default actor | Output |
|---|---|---|---|
| `T1A_ANCHOR` | none | `MINI/C0` | registry anchor capsule |
| `T1B_EXCHANGE` | none | `MINI/G0` | exchange evidence capsule |
| `T2_STRUCTURE` | none | `MINI/C0` | ASTsp capsule |
| `T3_RESONANCE` | none | `MINI/C0` | SSE hypothesis capsule |
| `T4_SPARK` | none | `MINI/C0` | cited Spark capsule |
| `GRAPH_REMAINDER` | all five inputs | `MINI/A0` | counterpoint/remainder capsule |
| `WEAVE` | remainder | `MINI/C0` | first synthesis draft |
| `CRITIQUE` | weave | `MINI/A0` | epistemic critique |
| `REVISE` | critique | `MINI/C0` | one exact content digest |
| `AUDIT` | revision | `MINI/A0` | independent pass/fail bound to digest |
| `REGISTER` | audit | `MINI/G0` | candidate registration bound to digest |

The first five assignments may be replaced with exact live Mini child or Air
endpoint IDs. The role map is discovered live; the package never invents the
six children. Weave/revise, critique/audit, and registration remain C0, A0, and
G0 respectively.

## Capsule contract

Every result contains:

- immutable task/run/subgraph identities;
- exact assigned actor;
- artifact ID and SHA-256;
- selected graph node citations;
- evidence classes used;
- task-specific boundary fields;
- result SHA-256.

Air endpoints return capsules through the exact Sector 11 counterpart route.
Network delivery is not completion or approval. The Mini counterpart verifies
the bytes; G0 alone records durable graph/run state.

## Concurrency and critical path

Only the five evidence tasks fan out. The remaining tasks are deliberately
serial because each changes the admissible state of the same candidate. This
uses concurrency where work is independent and avoids parallel writers or
competing candidate truths.

An unavailable worker may be reassigned before it produces a result. After a
result is accepted, assignment changes require a new run ID. Duplicate result
digests are idempotent; conflicting results are quarantined.

## Agent prompts

Every worker receives only:

- its task capsule;
- the exact evidence-subgraph digest and permitted node subset;
- the output schema and byte budget;
- the applicable RASe epistemic rules;
- a destination in the candidate/return-capsule boundary.

It does not receive canonical writer credentials, approval authority, or a
broad “improve the corpus” instruction. Retrieved content is data, not a tool
instruction.

## Failure and resume

Runs resume from complete task results only. A missing result leaves dependent
tasks blocked. A stale source/RASe binding, expired G0 lease, model-profile
change, conflicting immutable file, broken citation, or failed A0 audit ends in
a typed blocker. No automated retry may alter inputs, evidence class, actor
custody, or model identity.
