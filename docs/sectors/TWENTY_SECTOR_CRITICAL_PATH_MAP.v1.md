# TWENTY-SECTOR CRITICAL PATH MAP

**M-A0, 2026-08-31, attested seq 6007.** Phases enumerated from every `WORKFLOWS/` package's own
machine JSON; nodes from `critical-map.json`. Two namespaces, never merged.

---

## Four corrections to the record, all verified against files

**1. S11 HAS a package with 7 phases.** I had it as "no package."
`agng-sector11-dual-host-mirror-fabric-v1.0.0/machine/installation-plan.json`:
`S11-P0` PACKAGE_VERIFICATION → `S11-P1` DUAL_HOST_BINDING (`TOPOLOGY_BOUND_NOT_ACTIVE`) →
`S11-P2` PRIVATE_TRANSPORT_AND_ROOT_KEYS (`ROOT_TRANSPORT_PROVED_NOT_ACTIVE`) →
`S11-P3` AEN_ADOPTION → `S11-P4` PEACH_ROOT_LAUNCH (`ROOT_MIRROR_FABRIC_GREEN`) →
`S11-P5` CHILD_MIGRATION (`EIGHTEEN_ENDPOINT_FABRIC_GREEN`) → `S11-P6` MEASURED_CUTOVER.
Predecessors: S09 peer-fabric, S10 custody, AEN-TRIAD.
**`HOST_PROVED_NOT_ACTIVE` is not a terminal in that file** — the nearest are P1's and P2's. Which
one S11 actually sits at is **UNDETERMINED**.

**2. `B2_H2_BRANCH` and `B3_S1_SEAL` DO NOT EXIST.** I carried them for S01 from a binding note.
Measured: both ABSENT from the 43 node ids (positive control: `T5_LOCAL_TRIAD_CANONICAL_GREEN`
present). HOST_CONTINUITY's real nodes are **`H0_FACTUAL_BASELINE`,
`H1_POINTER_CONSUMPTION_CLASSIFIED`, `H2_POINTER_SAFE_FOR_RESTART`, `M0_C0_PEACH_PATH_CLASSIFIED`**.

**3. S12A has ZERO machine artifacts.** `WORKFLOWS/Sector 12 A/` holds exactly 2 files, both `.md`,
**0 JSON** (positive control: the S12 package has 144). Its phase list is **UNDETERMINED** — and
two packages hard-require it: S13 gate 3 `SECTOR12A_GENERATION_PATHS_BOUND`, and S14.2's
`required_parent_bindings`. **The only GREEN sector has no machine definition.**

**4. S15A v1.0.12's work package is internally stale.** It is *titled* "Sector 9 v1.0.7 A4/B3
installed-closure source successor," its work-order key is `sector9-v107-…`, and its only WRITE
scope points at the **v1.0.10** directory under `/Desktop/Codex/2026-07-13/…`. Auditing against
those paths audits the wrong tree.

---

## The critical path — 19 nodes, and ten lanes buy nothing on it

```
P4_COSMOS_CHAIN_ADMISSION_GREEN   ← Owner Ed25519 on csp_20260831T015455Z_d5867d7751e5
 → P5_SUCCESSOR_CHAIN_START        [authorized_by_this_package: false]
 → P6_COSMOS_FACTICITY_GREEN
 → J0_RELEASE_CONTRACT_SEALED      [6-way conjunction: T5,P6,S0,N0,R2,A2]
 → S1_SUPABASE_CONTROL_ADMISSION   [Owner permit]
 → S2_SUPABASE_PRODUCTION_APPLY    [unauthorized-by-package]
 → S3_SUPABASE_CONTROL_EFFECT_CLOSED
 → C7_COSMOS_PRODUCT_TX_CANDIDATE
 → C8_COSMOS_SIGN_ADMISSION        [Owner permit]
 → C9_COSMOS_SIGN_EFFECT           [unauthorized-by-package]
 → C10_COSMOS_SIGNED_BYTES_VERIFIED
 → C11_COSMOS_BROADCAST_ADMISSION  [Owner permit, separate from SIGN]
 → C12_COSMOS_BROADCAST_EFFECT     [unauthorized-by-package]
 → C13_AEN_COSMOS_EVENT_FINAL
 → A3_ARM_A_RELEASE_ADMISSION      [Owner permit]
 → A4_ARM_A_PRODUCTION_EFFECT      [unauthorized-by-package]
 → A5_POST_DEPLOY_CUSTODY_GREEN
 → J1_JOINED_RELEASE_MISMATCH_ZERO [5-way conjunction]
 → J2_JOINED_PRODUCT_GREEN         [Owner terminal]
```

**Six of nineteen carry an Owner permit or `authorized_by_this_package: false`. The path is
Owner-latency-bound, not compute-bound. No amount of lane concurrency shortens it.** The last 14
are fixed in order by the map's own `joined_execution_order`; achievable width there is **1**.

**S12.5 is not on the critical path but is the highest-fan-out unblocker in the system** —
required by S13 gate 4, S14 wave 6, and S14.2's parent bindings. Its own P1 is blocked by the same
`P6` that starts the critical path.

**S13B is off the critical path** — Mode A PRELIVE's predicate is
`VERIFIED_SECTOR13_ACTIVATION_CANDIDATE_AND_NO_LIVE_RECEIPT`, which does not require a live S13
receipt. That is a real, file-grounded schedule win.

---

## Executable today — no Owner act, 6–8 of 10 lanes

| # | Work | Lane | Precondition evidence |
|---|---|---|---|
| 1 | `A0_ARM_A_READ_ONLY_AUDIT` | M-A1 | `depends_on:[H0]`, READ_VERIFY, no owner_gate, in `required_parallel_frontier` |
| 2 | `P0_PATH1_DOMAIN_EVIDENCE` | M-G1 | `depends_on:[H0]`, frontier member |
| 3 | `H1_POINTER_CONSUMPTION_CLASSIFIED` | M-C1 | `depends_on:[H0]`, READ_VERIFY, frontier member |
| 4 | **S13B-04 → -05 → -06** | M-C1 | all `mutates_live_state:false`; -02 and -03 already closed |
| 5 | S10 addendum `integrate-*` ×4 | M-AX, serialized | `AUDIT_EVIDENCE_CLOSED` met; no owner_gate on these four |
| 6 | S14.2 P0–P3 | M-GX | `mutates_live_state:false` |
| 7 | S15A wave 0 `G0_HOST_AGENTASTIC` | M-G4 | wave 0 is parallel — **repoint the stale paths first** |

**S13B-02→06 is the largest free run in the system** — five consecutive non-mutating steps, zero
Owner acts. -02 (parent binding) and -03 (mode selection) closed today; the run continues at -04.

**Not parallelizable, with evidence:** S15B wave 1 (`verdictPublicationId: null` in-file) ·
S12.5 P1 (`requiredInputs` has `LIVE_AEN_CHAIN_ADMISSION`) · S14 W1 (`DRAFT_UNBOUND_TEMPLATE`,
`owner_authorization_digest_sha256: null`) · S13 P9 (gates 4, 23, `failClosed: true`) ·
S13B-07 (`OWNER_OR_DELEGATED_HUMAN_REVIEW`) · S05 (closed, rejected).

**The real constraint today is not dependencies — it is that M-C2 and M-A3 are already held** (S07
child write-forward, S12 binding audit), and that the four S10 integrate tasks share one writer
resource so they take one lane rather than four.

---

## Writer resources that force serialization

- **W-G13** — Sector 13 durable writer. Held by S13 P9 and S13B-10. `tests/contracts.test.mjs:112`
  machine-asserts the only live-mutating S13B step belongs to `MINI_G0_CURRENT_SECTOR13_WRITER`.
- **W-IDX** — `authority-matrix.json` grants `indexWrite` to **MINI/G0 alone**; C0, A0, children
  and Air counterparts are all false.
- **W-AEN** — canonical ledger. S12 step 9, S12.5 P2/P5, S13 P9, S14.2 P7, S14 W6.
- **W-SRC** — the four S10 integrate tasks all write `shared:installed-v1-source`.

---

## One contradiction, surfaced not resolved

A chain-start permit `csp_20260831T015455Z_d5867d7751e5` is minted for `P4`. But
`critical-map.json` `reported_status_claims[3]` records: *"Path-1 external validator W8 is not
green and chain start is rejected"* — and `P4` depends on `P2_CHAIN_W8_VALIDATOR_DOMAIN_GREEN`.

**A permit exists for a node whose predecessor is recorded not-green.** Which is current is
**UNDETERMINED** and needs a live readback, not a file. This should be settled *before* the Ed25519
signature, not after.
