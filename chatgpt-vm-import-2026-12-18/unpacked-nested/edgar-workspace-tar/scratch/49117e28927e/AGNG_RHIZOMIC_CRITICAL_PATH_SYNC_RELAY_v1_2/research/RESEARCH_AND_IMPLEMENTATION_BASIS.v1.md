# Research and implementation basis

This design combines established distributed-systems patterns with the existing PEACH/ROOT layers. It does not import an external orchestration service or claim those standards directly govern AGNG.

## Durable execution and recorded progress

Temporal's official documentation describes durable workflow execution as persisting state across failures and resuming from recorded history. It also separates workflows from failure-prone activities and warns that retrying a whole unchanged workflow can waste resources without resolving the underlying defect. AGNG adopts the useful principles—append-only progress events, replayable compilation, and retry at the failing edge—without adding Temporal as a dependency.

Sources:

- https://docs.temporal.io/workflow-execution
- https://docs.temporal.io/encyclopedia/retry-policies

## Idempotency and retry safety

AWS's Builders' Library recommends caller-provided request identities so duplicates can be recognized and emphasizes atomically binding the idempotency token to the mutation. Its retry guidance recommends backoff and jitter to avoid synchronized retry amplification. AGNG therefore keeps one semantic idempotency key per logical intent and strategy epoch, separates transport attempts from semantic identity, caps the interval, and changes strategy instead of hot-looping after repeated unchanged failure.

Sources:

- https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/
- https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/

## Cross-domain correlation

The W3C Trace Context recommendation defines a globally unique trace ID for correlating one distributed operation across components. OpenTelemetry describes producer and consumer spans and context propagation across process boundaries. AGNG uses a 16-byte correlation ID to follow one critical-path request and join across roots, while excluding secrets or user data from the identifier.

Sources:

- https://www.w3.org/TR/trace-context/
- https://opentelemetry.io/docs/concepts/context-propagation/

## Duplicate event recognition

CloudEvents 1.0 requires producers to make `source + id` unique for distinct events and permits the same identity for duplicate redelivery so consumers can recognize it. PEACH already resembles a CloudEvents-style referential envelope. The relay preserves that duplicate-recognition property and never creates a new semantic outcome merely because an envelope was redelivered.

Source:

- https://github.com/cloudevents/spec/blob/main/cloudevents/spec.md

## Local implementation decisions

- No permanent central coordinator: every role is node-relative.
- Deterministic join membership: no inferred quorum.
- Read-before-effect: abbreviated or stale status never authorizes mutation.
- No interruption: ROOT co-reader safe edges remain the presentation mechanism.
- Logical persistence, physical backoff: “infinite retry” means no arbitrary attempt terminal, not infinite CPU use.
- Strategy epochs: unchanged repetition yields RCA, not softened validation.
- Evidence of action: delivery and awareness remain below semantic receipt.
- Exact recusals: nonparty verifier seats are mapped explicitly.
- Ledger backlog: coordination events are append-only now and may be anchored to the blockchain ledger only after an admitted typed adapter exists.

