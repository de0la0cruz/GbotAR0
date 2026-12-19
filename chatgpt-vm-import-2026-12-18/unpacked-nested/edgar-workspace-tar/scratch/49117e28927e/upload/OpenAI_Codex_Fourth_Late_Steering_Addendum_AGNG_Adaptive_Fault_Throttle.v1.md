# OpenAI Codex fourth late steering addendum: adaptive fault throttle for rapid blockchain delivery

Addendum identity:

    agng-adaptive-fault-throttle-v1

Instruction class:

    MID_FLIGHT_SCHEDULING_STEERING

This is steering, not a recovery trigger, global audit, or new implementation phase:

    THIS_MESSAGE_IS_STEERING_NOT_RECOVERY_TRIGGER

It supplements:

1. Recovery Learning/RCA addendum — SHA-256:

       96e3854218b6b209a81be5b185754c99d2e5c2a12a96fe7628db7881af3753be

2. Antibody Acceleration and Blockchain Return addendum — SHA-256:

       c402c8fc719bdfa7ad311a8566605fdca998ba0e7c8e0b015915d41019837f66

The blockchain/live path remains primary. This addendum introduces a short, evidence-driven horizontal testing throttle so a plausible critical fault can be found early without allowing ancillary work to become another delay.

## 1. Adopt without interruption

Read and register this steering instruction at the next safe coordinator message boundary. Integrate it within one bounded scheduling assessment, targeted at five minutes and never exceeding ten minutes merely to understand or install the rule.

Do not:

- interrupt an atomic write, migration, signing action, chain-state transition, or non-cancellable test;
- restart, duplicate, or discard a test already producing valid evidence;
- reopen the Recovery Antibody;
- start a global architecture review;
- stop the blockchain critical path merely to install this scheduler;
- treat every topology or hypothetical connection as requiring a test.

## 2. Meaning of bandwidth

The ratios below are scheduling weights across safely parallelizable work. They may be implemented through task slots, agent assignments, test-worker counts, queue priority, CPU-safe concurrency, or equivalent repository-native controls.

Do not claim exact CPU, GPU, RAM, token, or wall-clock allocation unless it is actually measured and controllable. More agents or workers do not necessarily create more throughput. Before increasing parallelism, inspect available CPU, memory pressure, swap, disk I/O, thermal state, queue contention, and current worker load using existing non-sensitive tools.

If added concurrency reduces aggregate throughput, creates contention, or slows the main build, reduce it immediately.

## 3. Fault-surface map

Maintain a small, task-local fault-surface map rather than another permanent ontology. For the current blockchain/live milestone, consider only relations capable of changing that milestone’s safety or outcome:

- component or state nodes;
- data-flow edges;
- control and authority edges;
- trust and encryption boundaries;
- signer, wallet, validator, and key-custody paths;
- deployment and rollback paths;
- dependency origins and roots of trust;
- feedback loops and retry cycles;
- quorum, triadic, or multi-party dependencies;
- local/cloud/blockchain synchronization edges;
- irreversible or externally visible effects.

Rank each plausible fault locus using controlled ordinal values for:

    consequence_severity
    evidence_supported_likelihood
    blast_radius
    irreversibility
    detectability
    imminence
    uncertainty
    blockchain_or_live_dependency
    cheapest_discriminating_probe_cost
    decision_unblock_value

Do not multiply invented numbers into false precision. Use HIGH, MEDIUM, LOW, or UNKNOWN with a concise evidence reference. Prefer a fault with severe consequences, a credible path, a cheap discriminating probe, and immediate decision value.

## 4. Significant Ancillary Investigation threshold

Create the scheduling class:

    SAI = SIGNIFICANT_ANCILLARY_INVESTIGATION

SAI is not itself P0 or P1 and is not automatically a release blocker. It is a short investigation into a plausible fault that could become critical.

A candidate qualifies for elevated throttle only when all are true:

1. There is concrete evidence or a technically credible mechanism—not merely speculation.
2. Failure could materially affect security, privacy, keys, signing, consensus, chain state, data integrity, deployment, rollback, availability, or owner authority.
3. The result could change the immediate build, test, or go-live decision.
4. A bounded discriminating probe can produce useful evidence within the surge window.
5. The test is safely parallelizable and does not duplicate valid evidence.

Reject or defer candidates that are cosmetic, completeness-oriented, philosophically interesting but operationally remote, already covered, not decision-relevant, or too broad to discriminate within the timebox.

At one time, select only the top one to three SAI candidates. Permit four or five only if they are genuinely independent, host headroom is measured, and additional concurrency improves rather than degrades throughput.

## 5. Scheduling profiles

Use the least aggressive profile that can answer the decision question. Percentages are approximate scheduling weights, stated as MAIN PATH / ANCILLARY TESTS:

    FAST_PATH       90 / 10
    PARETO_DEFAULT  80 / 20
    ELEVATED        70 / 30
    HIGH_SUSPICION  60 / 40
    BALANCED_RACE   50 / 50
    MAX_TEST_SURGE  25 / 75

Rules:

- Begin at PARETO_DEFAULT unless actual load or risk supports another profile.
- Use FAST_PATH when no qualifying SAI exists or the host is resource-constrained.
- Move above 30% testing only for a qualifying SAI with a written decision question and stop condition.
- Use MAX_TEST_SURGE only for a short, high-consequence, high-information probe whose result can prevent immediate rework or unsafe deployment.
- Never starve the main path completely. Preserve at least one safe main-path task or 25% scheduling weight.
- Do not move more than one profile step per assessment unless new evidence indicates an imminent P0/P1.

## 6. Five-minute control loop and fifteen-minute surge cap

For every elevated throttle episode, create one ephemeral control record:

    throttle_id
    milestone_id
    decision_question
    selected_fault_loci[]
    test_or_race_ids[]
    baseline_profile
    current_profile
    started_at
    next_assessment_at
    surge_deadline
    evidence_progress
    resource_effect
    exit_condition

Assess at intervals no longer than five minutes while above PARETO_DEFAULT. At each assessment ask only:

1. Did the probe produce new discriminating evidence?
2. Is it converging on a build or release decision?
3. Did added parallelism improve aggregate throughput?
4. Is it causing CPU, memory, swap, disk, thermal, queue, or coordination contention?
5. Is the remaining question still plausibly critical?
6. Is the next five-minute interval more valuable than returning that capacity to the main path?

Choose exactly one action:

    INCREASE_ONE_STEP
    HOLD
    DECREASE_ONE_STEP
    RETURN_TO_DEFAULT
    SAFE_CANCEL_AND_SHELVE
    CONFIRMED_CRITICAL_HANDOFF

The elevated surge has a hard cap of fifteen minutes from its start. At the cap:

- do not extend MAX_TEST_SURGE, HIGH_SUSPICION, or BALANCED_RACE for the same unchanged hypothesis;
- do not spawn replacement agents to evade the cap;
- if evidence is weak, static, duplicated, or non-discriminating, safely cancel/checkpoint and shelve the investigation;
- if the test remains useful but incomplete, remove the surge allocation and continue it only in the ordinary 10–20% ancillary lane when safe;
- if evidence is strongly converging on a serious fault, taper rather than abruptly destroy useful work: at most one five-minute interval at 50/50, then one at 70/30, then return to 80/20 or 90/10;
- a new surge for the same locus requires materially new evidence, not merely elapsed time or agent availability.

The fifteen-minute limit governs elevated resource allocation. It is not permission to force-kill a process in a way that corrupts evidence or state. A non-cancellable atomic test may finish at background priority; record it as continuing, do not feed it more workers, and do not block unrelated main-path work.

## 7. Evidence and exit states

The purpose is reasonable assurance against decision-relevant critical faults, not an impossible proof that no defect exists anywhere.

End the throttle immediately when any of these occurs:

- the suspected critical pathway is refuted by sufficient evidence;
- the result is already covered by valid evidence;
- the test cannot discriminate within the timebox;
- the test becomes noncritical or irrelevant to the immediate milestone;
- added capacity stops improving throughput;
- contention slows the main path;
- the investigation confirms a critical fault;
- the release/build decision no longer depends on the result.

Use these outcomes:

    CRITICAL_FAULT_CONFIRMED
    CRITICAL_PATHWAY_NOT_SUPPORTED
    NO_DECISION_RELEVANT_FAULT_FOUND_WITHIN_SCOPE
    INCONCLUSIVE_SHELVED
    TEST_CONTINUES_BACKGROUND
    EXISTING_EVIDENCE_SUFFICIENT

Never report “no critical errors exist.” State the tested scope, evidence, and residual uncertainty.

## 8. Confirmed faults and shelving

If a probe confirms P0/P1:

- preserve evidence;
- contain only the affected lane;
- determine whether it actually blocks the current blockchain/live operation;
- apply only the cheapest safe correction required for that operation;
- shelve broader remediation under the prior acceleration addendum;
- do not reopen the Recovery Antibody or a global audit.

If the finding is significant but noncritical, shelve it immediately with its exact evidence and resume the main path.

If inconclusive after the capped surge, it remains a nonblocking SAI record unless existing evidence independently meets P0/P1 criteria.

## 9. Test and agent controls

- Reuse active tests, race arms, fixtures, and completed evidence.
- Do not classify an interrupted or timeboxed test as a failure.
- Mark safe cancellation as CENSORED or INCONCLUSIVE, never PASS or FAIL.
- Do not duplicate a long test merely because it appears slow.
- Prefer the cheapest focused probe over a full suite.
- Run the full suite only at its existing canonical gate or when an actual cross-cutting change invalidates the prior gate.
- Assign agents only to independent, nonoverlapping work with one integration writer.
- Do not exceed measured host headroom.
- Stop or taper added workers before macOS resource pressure degrades the coordinator, database, node, or main build.
- Preserve an exact resume point for every shelved investigation.

## 10. Completion and reporting

This steering instruction is adopted when:

- the scheduler records its current profile;
- the immediate fault surface is bounded;
- zero to three qualifying SAI candidates are selected;
- any elevated episode has a decision question, five-minute checks, and fifteen-minute deadline;
- existing tests are reused rather than restarted;
- the blockchain main path retains capacity;
- nonconvergent investigations return to default or are shelved;
- confirmed critical faults follow affected-lane containment;
- no new antibody phase is created.

Report concisely:

    current_profile
    main_path_task
    selected_SAI_candidates
    throttle_start_and_deadline
    five_minute_assessment_result
    measured_resource_effect
    tests_reused_started_shelved
    critical_faults_confirmed
    affected_lane_action
    next_profile
    exact_next_blockchain_action

## 11. Controlling instruction

Continue the blockchain/live build at high tempo.

Use short horizontal test surges only when a credible, high-consequence, decision-relevant fault can be discriminated quickly. Reassess every five minutes, cap elevated allocation at fifteen minutes, taper only when evidence is actively converging, and otherwise restore the 80/20 or 90/10 main-path profile immediately.

The throttle exists to accelerate safe delivery. If it is not measurably accelerating a decision, remove it.
