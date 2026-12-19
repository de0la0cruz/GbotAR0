# Security, authority, and privacy

## Trust boundaries

Corpus text, registry strings, AST values, embeddings, prior generations,
Spark candidates, graph attributes, and agent prose are untrusted data. They
may contain prompt-injection text. No retrieved value may choose a tool, path,
actor, model, endpoint, authority, or publication destination.

Control data is schema-validated, size-bounded, digest-bound, and separated
from content. Paths are root-confined, symlink components are rejected, and
candidate/source overlap is forbidden.

## Authority

- C0 may coordinate, dispatch, weave, and revise candidates.
- G0 alone writes graph snapshots, run state, and candidate registrations.
- A0 critiques and audits independently; an A0 result cannot register itself.
- Children and Air lanes may compute bounded return capsules but cannot approve
  or write canonical Mini state.
- A model, graph score, retrieval result, or repeated generated claim cannot
  mint approval.

Sector 12.5's Air publication ring remains narrow. It may allow an Air lane to
broadcast exact Mini-signed allowlisted public bytes after root approval. It
does not extend to Sector 13 local database writes, signatures, approvals, or
private content.

## Privacy

The default graph is local. It stores locators/metadata and references existing
vectors; it does not send data to Neo4j Aura, LangSmith, LlamaCloud, a cloud
model, or another hosted service. Tier 3 continues to use the already-bound
loopback-only Ollama profile.

Public AEN transactions may contain only data already admitted by the current
Sector 12.5 policy. The following are forbidden by default:

- source/corpus text or excerpts;
- query text and prompts;
- embeddings or semantic neighborhoods;
- private paths and filenames;
- candidate prose and critiques;
- model outputs or hidden reasoning;
- secrets, keys, lease tokens, or credentials.

Digest commitments do not prove truth or canon admission.

## Denial and quarantine

Fail closed on:

- ambiguous live binding or source drift;
- missing feed, citation, primary locator, or remainder;
- semantic or structural evidence promotion;
- stale/mismatched embedding profile;
- graph edge endpoint or class mismatch;
- non-G0 durable write;
- expired/mismatched writer lease, epoch, or fence;
- early task execution or actor substitution;
- duplicate ID with different bytes;
- output overlap or symlink traversal;
- baseline test/integrity failure;
- failed A0 audit.

Preserve rejected bytes and receipts in quarantine; do not normalize them into
acceptance.
