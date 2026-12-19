# PEACH v1.2 and ROOT co-reader executable adapter v1.2

The relay intentionally does not write directly to another ROOT's state. It hands each due intent to the already-admitted PEACH v1.2 publisher.

## Envelope mapping

Map one `RHIZOMIC_RELAY_INTENT` to PEACH v1.2 as follows:

```text
subject                         RHIZOMIC:<requestClass>:<nodeId>
sender / recipient              exact current endpoint configs
correlationId                   intent.correlationId
semantic intent                 stable intent semantic key per strategy epoch
packageReference                sealed per-intent packet beneath the shared trust root
messageEffectClass              READ_ONLY_AUDIT_OR_QUERY
requestedWorkflowEffectClass    READ_ONLY_AUDIT
maximumExternalEffectCount      0
bodyEmbedded                    false
```

The target uses its own already-current work order for any substantive effect. This coordination package cannot smuggle that authority through the message.

`publish-reference.mjs --attempt` constructs the packet and invokes the exact configured PEACH emitter. The packet contains the exact logical intent, the exact physical attempt, copied Owner coordination authority, a generated executor entrypoint, and a closed packet manifest. Replaying the same physical attempt produces byte-identical packet and message semantics. A later physical attempt—even in the same strategy—has a new attempt digest, packet, message, and PEACH semantic idempotency key while preserving the logical intent and trace correlation.

## Publication

Use only the verified `AGNG_ROOT_DESCENDANT_PEACH_INBOX_WATCHER_v1_2/bin/emit-peach-reference.mjs` and its exact current sender config. It validates current handshake/custody or delegated-child proof, package bytes, peer route, idempotency, and ready-last publication.

The destination must be the peer config's exact `incomingAbsolutePath`, whose basename is `incoming`. A flat-inbox-only write is not a successful relay.

## Presentation

The target watcher verifies and classifies the envelope. `AGNG_TRIAD_PEACH_ROOT_COREADER_v1_3` then presents it at a mandatory safe edge. Record `ROOT_AWARE` only after the target's digest-bound co-read acknowledgment exists.

## Action proof reply

The target records one of:

- `ACTION_STARTED` with exact working subject/readback;
- `BLOCKED_RCA_OPENED` with evidence, retryability, and next strategy;
- `NOT_APPLICABLE_PROVED` with exact proof.

It sends the event back with:

```sh
node bin/publish-reference.mjs --config "$CONFIG" \
  --event "$EVENT" --intent "$RECEIVED_INTENT"
```

The requester drains canonical ready-last result messages with:

```sh
node bin/drain-result-inbox.mjs --config "$CONFIG" \
  --incoming "$CANONICAL_INCOMING"
node bin/settle-intents.mjs --config "$CONFIG"
```

Admission independently rechecks ready-last bytes, sender route/epoch, current handshake/custody gate, shared trust root, packet manifest, source package manifest, Owner authority digest, caused-by intent, event actor, map/node/strategy/correlation, evidence type, timestamp, subject/readback roots, and transition legality. Only the admitted event crosses the semantic receipt boundary.

## Failure behavior

- missing or stale handshake/custody proof: hold and repair proof; do not bypass emitter;
- missing target child delegation: hold; ask accountable root for a lawful successor;
- empty ready: transport fail;
- digest mismatch or partial iCloud copy: quarantine;
- ROOT heartbeat absent: keep retrying with backoff and alert accountable root;
- recipient busy in atomic work: wait for next safe edge; do not inject TTY interruption;
- same idempotency key with changed parameters: hard conflict and RCA.
