# OpenAI Codex replacement steering: adaptive release-risk throttle

Identity: `agng-adaptive-release-risk-throttle-v2`

This replaces—not supplements—the prior Adaptive Fault Throttle:

    replaced SHA-256: f14772735a864d2612d6a7c3516663b06f1e85ff700691a114931d8c4a959f50

Use only this version. It changes mid-flight scheduling only. It is not a recovery trigger, global audit, new subsystem, authority grant, or permission to reopen the Recovery Antibody. Existing privacy, key-custody, affected-lane containment, release, rollback, and irreversible-action gates remain controlling.

## 1. Objective and definitions

Minimize elapsed time to a trustworthy blockchain/live decision. Use parallel investigations only when they are more likely to shorten that decision than the same capacity on the main path.

`MAIN` is the blockchain/live critical path. It includes mandatory build, integration, security, and release tests plus the minimum containment, correction, rollback, and focused regression required for a confirmed blocker.

`SAI` is a Significant Ancillary Investigation: a short parallel probe of a plausible but unconfirmed release-critical fault. SAI is a scheduling class, not P0/P1 and not automatically a blocker.

Ratios are approximate aggregate `MAIN / SAI` weights across currently controllable, safely parallelizable capacity. They are not quotas or claims of exact CPU, GPU, RAM, token, or wall-clock allocation. Count existing ancillary tests and child processes against SAI. Atomic or non-preemptible work is unavailable capacity. With few slots, round in favor of MAIN. Never invent work to fill a ratio.

One root coordinator owns one global throttle across all agents, descendants, tests, and background work. Only one elevated episode may exist at a time.

## 2. Safe adoption

Adopt at the next safe coordination boundary in one review targeted at five minutes and capped at ten. Do not interrupt an atomic write, migration, signer, chain-state action, or unknown/non-cancellable writer.

Reuse valid tests, race arms, fixtures, and evidence. Do not restart completed work, respawn agents, build scheduler software, create a datastore/dashboard, perform a global topology audit, or delay MAIN merely to install this rule.

## 3. SAI admission and priority

For the current milestone only, consider credible faults in components or state transitions; data, trust, control, authority, signer, or key paths; loops, retries, temporal races, partial failures, rollback, quorum, or synchronization; shared/common-mode dependencies; irreversible/public effects; and observability blind spots. Do not create a permanent topology inventory or test every relation.

A candidate qualifies only if all are true:

1. Evidence or a technically credible causal mechanism exists.
2. If true, it could materially affect keys, authority, signing, consensus, chain/data integrity, privacy, deployment, rollback, availability, or an irreversible/public effect.
3. Its result could change the immediate build or go-live decision.
4. A focused probe is likely to discriminate within fifteen minutes.
5. It is safely parallelizable, isolated from conflicting mutable state, and does not duplicate sufficient valid evidence.

A credible release-critical question that is serial or cannot be isolated belongs in MAIN as an affected-lane gate, not SAI.

Rank without numeric scoring:

1. consequence, blast radius, reversibility, and release proximity;
2. evidence-supported plausibility;
3. immediate decision dependence;
4. information expected per minute/resource.

Normally select at most three. Permit four or five only when independent, isolated, within measured headroom, and demonstrably faster together.

## 4. Episode contract and isolation

Before SAI exceeds 20%, record this compact contract in the existing plan/checkpoint:

    coordinator, milestone, affected lane
    pinned tree/lock/config/state snapshot
    fault mechanism and decision question
    focused probe and evidence oracle
    positive/negative/inconclusive thresholds and actions
    isolation plan and shared-state exclusions
    cancellation mode and possible side effects
    aggregate resource ceiling and MAIN health/progress guardrail
    monotonic start and T+5/T+10/T+15 deadlines

Without it, remain at 80/20 or 90/10.

Use isolated worktrees, caches, temp paths, ports, database schemas, devnets, accounts, fixtures, and artifacts as applicable. Never fault-inject against production, public chain state, real funds, or real signing keys. Do not test a surface another agent is editing.

Race arms are comparable only with the same pinned subject, fixtures, oracle, start condition, resource ceiling, and equivalent isolated state. Otherwise report `INCOMPARABLE`, select no winner, and do not merge from the race. If the tested surface changes, invalidate and rerun only the affected focused evidence.

## 5. Allocation

Use the least test-heavy ratio likely to answer the decision:

    MAIN / SAI
    90 / 10    no qualifying SAI or constrained host
    80 / 20    default
    70 / 30    qualified probe
    60 / 40    strong immediate decision value
    50 / 50    high-consequence, converging probe
    40 / 60    exceptional near-term release decision
    25 / 75    maximum; imminent unsafe release or major rework only

Choose the justified starting ratio directly. Later increases move at most one row per assessment unless new evidence indicates imminent P0/P1; decreases may return immediately to baseline.

Reserve measured capacity for the coordinator, MAIN, node, database, and required services. Admit added workers incrementally. Any material degradation in MAIN progress or health forces immediate reduction. Mandatory release tests remain MAIN even when long-running and are not subject to the SAI cap.

## 6. Five-minute loop and fifteen-minute hard cap

Use a monotonic clock beginning when SAI first exceeds 20%, including setup/warm-up. Retries, pauses, relabeling, profile changes, and replacement agents for the same hypothesis share the clock.

At T+5 and T+10—or earlier when evidence changes—ask:

1. What new discriminating evidence or objective progress appeared?
2. Can the probe still answer within the remaining window?
3. Is it shortening time to a trustworthy decision?
4. Is it degrading MAIN, shared state, compute, I/O, queues, or coordination?
5. Does it still qualify as SAI?

Activity alone is not progress. Choose: increase on new evidence, hold while converging, decrease, return to baseline, safely cancel/shelve, or critical handoff.

If no discriminating evidence exists at T+5, decrease. If not clearly converging by T+10, begin draining. Start early enough that aggregate controllable SAI is at or below 20% by T+15.

At T+15:

- no above-default SAI allocation remains;
- start no new worker, arm, retry, or replacement for that hypothesis;
- incomplete useful work may continue only inside the aggregate 10–20% background share;
- do not reset the clock by renaming or reassigning the hypothesis;
- a new surge for the same locus requires materially new evidence and a new decision dependency.

A missed assessment forces baseline at the next safe boundary. The timebox limits elevated allocation; it does not resolve risk, turn an inconclusive result into PASS, or authorize release.

## 7. Safe stop and risk disposition

Safe cancellation means: request supported graceful cancellation; verify the process tree and writers are quiescent; settle/reconcile locks, transactions, ports, services, and external effects; mark partial evidence `CENSORED` or `INCONCLUSIVE`; and preserve an exact resume point.

Never force-kill an unknown writer, migration, signer, chain transition, or shared-state process. If quiescence is unproved, contain and lower its priority; do not claim cancellation. Background continuation counts against SAI.

Disposition:

- Confirmed P0/P1 affecting the live path: end SAI; preserve evidence; invoke the existing affected-lane protocol; move only minimum containment/correction/rollback and focused regression into MAIN; shelve broader remediation.
- Refuted, covered, irrelevant, or noncritical: stop and return capacity to MAIN.
- Inconclusive without independently release-blocking risk: checkpoint and shelve.
- Inconclusive with a credible unresolved path to key, signing, consensus, chain/data-integrity, owner-authority, privacy, or irreversible/public harm and no verified containment: mark `AFFECTED_LANE_BLOCKED_PENDING_EVIDENCE`. Block only that action while unrelated MAIN continues. Proceed only after refutation, verified containment, or risk acceptance through existing owner authority.
- A late background confirmation enters the same affected-lane protocol immediately.

Never claim that no critical faults exist. State only tested scope, evidence, disposition, and residual uncertainty.

## 8. Minimal report and controlling instruction

Report only on a profile change, episode exit, or confirmed fault:

    MAIN/SAI ratio | MAIN action | hypothesis/probe | T+15 deadline |
    evidence delta | MAIN/resource effect | disposition | next MAIN action

Continue blockchain/live work at high tempo. Elevate SAI only when it demonstrably shortens a trustworthy release decision. Reassess every five minutes and restore SAI to at most 20% by minute fifteen. If testing is not accelerating the decision, remove the elevation. If it finds a blocker, promote only the minimum affected-lane response into MAIN. Do not reopen the Recovery Antibody or unrelated remediation.
