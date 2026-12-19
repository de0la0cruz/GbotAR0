# AGNG Sector 12 — REGEX-ASTsp-SSE

Sector 12 adds a local three-tier evidence engine without modifying the existing
Regular Expression registry:

1. **REGEX — Regular Exchange:** a deterministic, one-to-one, digest-bound
   complement of the Regular Expression registry;
2. **ASTsp — Abstract Syntax Tree structural parsing:** source-positioned
   structure for prose/Markdown, with an integration boundary for code CST/AST
   adapters;
3. **SSE — Semantic Search and Embeddings:** locally generated, model-pinned,
   rebuildable similarity evidence.

The embedded base projection is reproduced from the authoritative registry with
SHA-256
`6282609efd8f88126b6cf4d7b81e82fa49b95d1125a98b21f51aacde7c5ee9d9`.
It preserves 724 curated terms, 96 alias surfaces, 564 explicitly defined
terms, 1,495 named phrases/headings, 926 high-specificity terms, 1,996
comprehensive entries, and fourteen categories. The original registry remains
the lexical authority and is never written by this package.

## Executable result

The zero-dependency Node 24 CLI can:

- reproduce and verify the independent Regular Exchange projection;
- build a source-positioned structural tree and AST-aware chunks;
- match the original controlled regex scopes without accepting arbitrary regex;
- generate local embeddings through a digest-pinned Ollama loopback endpoint;
- persist revisions, AST nodes, exact occurrences, vectors, and receipts in
  SQLite/FTS5;
- fuse exact, lexical, structural, and semantic ranks with Reciprocal Rank
  Fusion;
- create source-cited `SPARK_CANDIDATE` artifacts in a directory disjoint from
  the source corpus.

It does not silently install software, pull a model, alter a corpus, append a
critique to a note, activate an AEN sector, or authorize an external effect.
Its delivery state is `VERIFIED_CANDIDATE_NOT_ACTIVE`.

Read `AGENTS_READ_FIRST.md`, `docs/REGISTRY_SEPARATION.md`, and
`docs/INSTALL_MACOS_M4.md` before host integration.
