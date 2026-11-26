# GbotAR0 operating guide

Version: 1.20.22-referential-ir
Scope: Mini control-tower package; not the AGNG2 worktree, a signer, or an authority office.

## First minute

1. Name one task/run, its exact evidence, next predicate, responsible lane and authority.
2. Check the small capability surface: `gbotar0 --help`, then `can VERB` if needed.
3. For a named delivery, use `land MESSAGE_ID`; never resend a landed effect.
4. Use the supported adapter when it fits. A direct tool is permitted when simpler
   or unavailable through the tower, under the SAME scope/holds/identity checks.
5. Return an exact receipt to the task and account for every participant's usage.

Do not reread the long reference on every turn. State lives on disk.
[Prior full manual](history/OWNER.MANUAL.pre-evidence-lean.20260913.md)
is preserved for specialized procedures, not a current gate scoreboard.

## Compact operating surface

| Command | Effects / meaning |
|---|---|
| `gbotar0 play` | Samples evidence, writes tower-local next-action cards; no dispatch. |
| `gbotar0 land MESSAGE_ID` | Reads delivery/execution evidence; no repair by implication. |
| `gbotar0 pin PATH --expect SHA` | Exact-byte match, not authority or completion. |
| `gbotar0 chase` | Observation by default; may update tower-local observation state. |
| `gbotar0 chase --act` | Explicit gated successor act; all existing authority checks remain. |
| `gbotar0 lean poll --look` | No cursor write; inspect one exact chase. |
| `gbotar0 lean poll` | Persist notification cursor; stdout empty on unchanged successful state. |
| `gbotar0 lean front-run` | Primary post-inject tick: poll independent owed ERs; never resend. |
| `gbotar0 lean active` | Named active obligations; DONE watches leave this list. |
| `gbotar0 lean run --act --max 600` | Bounded deterministic monitoring, backoff; no model launch. |
| `gbotar0 efficiency report RUN` | Read-only tokens/time/coverage/completion report. |
| `gbotar0 efficiency compare BASE CANDIDATE` | Matched, audited, complete runs only. |
| `gbotar0 supervisor status` | Read rollout/tasks/observer state; no write or GREEN claim. |
| `gbotar0 ir build --spec FILE --task ID [--act]` | Compile a reference lens; --act writes tower objects, never sends. |
| `gbotar0 ir view --capsule FILE --expect SHA` | Verified bounded task view; referenced bodies stay on disk. |
| `gbotar0 route send LANE --capsule FILE --expect SHA [--act]` | Capsule mode previews; explicit act uses existing route and same-ID TTY. |

[IR capsule SOP](REFERENTIAL_IR.SOP.v1.md): reusable DAG lenses, exact references,
optional preserved message context, no model compilation or inferred admission.

The legacy `look` namespace is NOT a universal filesystem sandbox: some older
explicit-act sequences write or dispatch. This release enforces look/no-act for
chase, lean and efficiency. Inspect each legacy command's effect contract.

## Exact evidence watch

```bash
gbotar0 lean start --id WATCH --run-id RUN --pin /absolute/task.json --expect FULL_SHA \
  --receipt /absolute/future-receipt.json --terminal-class PASS --act
gbotar0 lean front-run                 # one bounded tick, all active IDs
gbotar0 lean front-run --clock-stop    # clock said STOP: no poll/cursor write
```

Receipt: JSON object with matching `runId`, `run_id`, `chaseId`, or the chase's
exact `message_id`; terminal status DONE/PASS/TERMINAL_PASS/success.
Missing, changed, wrong-subject and nonterminal evidence cannot close the watch.
Historical Markdown receipts need a separately warranted JSON wrapper with exact
subject binding; never relabel an old receipt as a new execution.

A new chase requires a matching pin and unique identity. Watches run independently;
new fans automatically enroll one IR/lane contract for a future ER (no guessed SHA).
`lean register --file WATCHSET --expect SHA` previews an explicit batch; --act registers.
Legacy ping watches still work. One watcher records each semantic event once, even under
concurrent polls. Cursor-before-output is at-most-once notification, not guaranteed
message delivery; `poll --look --verbose` recovers the durable event after a crash.
Invalid/corrupt-state errors remain visible. Correct only under appropriate scope.

## Models are escalations, not clocks

`lean provider-watch --id WATCH --act` prepares an interpretation brief only:
PREPARED_NOT_STARTED, processStarted=false, providerRotated=false.
Without --act it writes nothing. It never creates Agentastic tabs or launches a CLI.
A separately authorized operator may launch a provider when judgment is needed.
No opaque policy-bypass CLI defaults. Provider rotation is explicit, not simulated.
Do not keep expensive model sessions polling unchanged panes.

Existing box/Mini dual-tier deployment remains supported topology, not a mandate
to launch two AI watchers. This local update neither ships mirrors nor reloads services.

## Routing and completion

- Every route send checks live instances, then exact terminals on the recorded PID.
  E3_INSTANCE_REBOUND stops; it never selects a new instance or rebinds a root.
- Recorded root UUID must match a fresh terminal inventory. Probe outage, drift,
  ambiguity or workspace mismatch blocks dispatch. No automatic root rebinding.
- Cached hints are explicitly unverified; title alone cannot establish a root.
- SPOOL_ONLY != typed != acknowledged != execution != independently audited product.
- A semantic measure digest omits only schema-owned sampling metadata. Source
  digests, evidence timestamps, expiry, holds and inbox facts remain significant.
- observation_digest identifies the full sample; measured_at remains visible.
- Path-1, signing, purchase, model/provider spend and live state remain independently
  scoped. Tower health, pin match and test success never lift those holds.

## Separate Face beats

- Capp0 send records a pinned courier watch. VERIFIED_BUBBLE is delivery only;
  FALSE_PASTE_LANDED is a blocker. Task execution needs a different receipt.
- After an authorized HOLDS.json edit: `lean after-holds --expect FULL_SHA --act`.
  One fresh read-only measure, bound before/after to the same HOLD bytes. It writes
  a tower receipt, not a HOLD lift; unchanged bytes reuse that receipt.
  Read its `observation.rows[].holds_applied`, not static sector `holds` metadata.
- After an exact matched wave: `lean second-look --wave ID --ids ID,ID --act`
  proposes one Face-only topology hunt. It does not run a model or redo an audit.
- `lean close --run-id RUN` and dayclose read the measured usage ledger. Missing
  usage remains unknown. ZERO_WRITES receipt completion is not durable admission.

## Efficiency acceptance

See [accounting contract](EFFICIENCY_ACCOUNTING.v1.md). Record an immutable run
manifest, then one evidence-backed aggregate usage summary per participating actor
(including watchers, relay, direct workers and auditor), then exact completion/audit
references. Unknown token usage is null, never zero. Cached input is not added twice.
Elapsed time is the union window, not summed overlapping agent duration.
The ledger imports measured evidence; it does not silently intercept provider billing.

Compare the same frozen workload and acceptance contract across two runs.
Require full participant coverage and independent exact-candidate audits for all
declared CP items. Report tokens/time per accepted completion, not Face brevity.
No actual savings are established by this package's fixture tests.

## Failure and rollback

Stage 1: `scripts/tier-a/seat-up.sh` and `start-grok-tier-a.sh` are disabled
compatibility doors. Help is read-only; `--act` returns BLOCKED, never kill/type/launch.
Automatic chase/parallel also requires a complete measured SLI snapshot, ≤900s old;
UNKNOWN≠0. No partial write may restamp old metrics. Clear budget alone is not authority.
[Guiding blueprint](SUPERVISED_AGENCY.BLUEPRINT.v2.md) and its
[pinned legacy bind](SUPERVISOR.GUIDING_BIND.v1.json) keep unsafe launchers off.
Later local adapters require the exact t2137u host-bound rollout authority and
sequential receipts. [Supervisor commands](SUPERVISOR.OPERATING.v1.md).
No new clock/service/model: reuse lean/front-run; automatic Grok wake remains unproved.
Owner dest-read Stage 4 acceptance is narrower. Face is operator, not permission or truth.
Domains: blueprint-gate1, capp0-courier, box-mirror; one coordinator lease per domain.
Partition means box observation only. A checkpoint is not an AEN attest/Owner stamp.
INJECTED≠DONE; RECEIVED≠DONE; PASTE_LANDED≠SIGNED; LIVE≠GREEN;
custody-bind≠consumable lease; front-run MATCH≠product PASS. Live Gate1 is unchanged.

Stop on exact identity/evidence/authority mismatch. Return one blocker and the
responsible next predicate; do not schedule repeated unchanged narration.
Package a reusable guardrail when a failure repeats; a one-off direct act need
only a durable receipt, not a new framework.
No source mutation, live dispatch or external effects occur during fixture tests.
Restore only changed package files from the build receipt's pre-change archive,
after checking for newer edits. Never reset the checkout or delete operational state.

[Blueprint](TOWER_RELIABILITY_TOKEN_EFFICIENCY.BLUEPRINT.v1.md) ·
[Face-loop update](FACE_RECEIPT_LOOP_AND_ISOLATED_APPLY.BLUEPRINT.v1.md) ·
[Catalogue](CATALOGUE.md) · [Command tree](OPERATING.TREE.COMMANDS.md)
