# 1.20.25-existing-copy — scoped reader v2

Owner authorized exact existing destination hash/size readback, not PULL alone.
The v1 reader and receipts remain intact. Surface selects copy_evidence_v2.
COPY_VERIFIED keeps the v1 path. COPY_VERIFIED_EXISTING requires pinned exact
source/destination/expected hashes and integer sizes, known hosts, canonical
mirror destination, a matching current export, local archive rehash, fresh
timezone-aware measuredAtUtc, empty missList, and explicit no-copy readback fields.
PULL metadata is ignored. Output does not claim CopyToBox was invoked or applied.

Same-UID peer-measured receipt custody is the trust boundary, not remote signature.
No admission, identity, delegation, may-act policy, selected B6 runtime, resource
floor, task clock, dispatch or retry gate is changed. No receipt is relabelled.
