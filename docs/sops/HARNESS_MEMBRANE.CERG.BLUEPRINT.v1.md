# Harness membrane — how it integrates into CERG-R(ASe)LDLOMLAN

**Status:** BLUEPRINT. Not a LIVE stamp. Not Path-1. Not P2 PASS.  
**Host this blueprint is written for:** Mac mini, 24GB unified memory.  
**Scaffold:** `/Users/edgardelacruz/Downloads/membrane.py` (`PhilosophyMembrane`, `MemoryGovernor`).  
**Law it extends, and does not replace:**

- `docs/sops/CERG.SEVEN_MODULES.CANON.v1.md` (S13B, M01–M07)
- `docs/sops/RLDLOMLAN.EXPANSION.CANON.v1.md` (S13 letters)
- `docs/sops/CERG-R_ASe_LDLOMLAN.OFFICIAL_NAME.CANON.v1.md`

Path-1 and Gate4 still gate only the S13 LIVE stamp. This membrane is local corpus metabolism. It does not start a chain, lift a HOLD, or claim product GREEN.

## What is being integrated

A harness membrane is the runtime around a model: loop, typed tools, context rationing, permissions, sandbox. The scaffold in `membrane.py` started as a code-editing jail (`AgentMembrane`: one workspace root, path resolve). On this host, for this corpus, that class is the wrong blast radius.

`PhilosophyMembrane` keeps the five-layer shape and changes the rules inside each layer:

| Layer | Coding membrane | Corpus membrane on this Mini |
|---|---|---|
| Workspace | one writable repo | `corpus/` immutable; `analysis/` is the only write root |
| Tools | `read_file`, `run_command` | closed list; no shell |
| Context | head/tail of a file | windows, cursors, citation keys |
| Verifier | ruff / tests | `cite_verify` |
| Containment | Docker / Firecracker | Seatbelt + `MemoryGovernor` |

The philosophical change is the same change CERG already names: epistemology has a metabolism. A deeper reading is not a larger context window. It is a governed claim about what a span warrants, paid for in memory.

## Where it sits in the compound name

```text
CERG          what may count, how much context, what stays unknown, what the host can afford
R(ASe)        how candidates are nominated, exchanged, structured, embedded
LDLOMLAN      which local engines hold schema, diff, retrieval, models, index, graph
membrane      the only process allowed to touch disk and to admit a resident model
```

CERG (S13B) is not a letter inside RLDLOMLAN. The membrane is not an eighth CERG module and not a ninth LDLOMLAN letter. It is the enforcement surface of modules that already exist.

M06 in the canon was written for a 16GB Mini. This blueprint adds a host profile for the 24GB pool. It does not rewrite the canon’s smaller-host numbers.

## Five layers, mapped onto M01–M07

### 1. Workspace — M01 witness, M07 lifecycle

```text
workspace/
  corpus/       READ-ONLY. Gutenberg / Perseus text / SEP / user editions
  catalog.json  author, work, edition, language, citation_scheme, path, tokens
  indexes/      LanceDB + FTS5. Membrane-owned. Built offline
  analysis/     ONLY writable tree. Notes, graphs, extracts
  scratch/      ephemeral handles
```

Discovery injects `catalog.json` plus a three-work sample, not a directory listing. Ignore `.git`, `__pycache__`, `.DS_Store`, raw PDFs until extracted, and TEI schemas.

Two roots, not one jail. `AgentMembrane._resolve` stops `../../etc/passwd`. It does not stop an edit of the Republic. Corpus reads resolve under `corpus/`. Writes resolve under `analysis/`. `realpath` on both.

The catalog is the filepath analogue. A locus is not a free-form path.

| Tradition | Scheme the catalog must carry |
|---|---|
| Plato | Stephanus (`Republic` 514a) |
| Aristotle | Bekker (`Met.` 980a21) |
| Aquinas | part–question–article |
| Kant | Akademie (`AA` 3:27) |
| Perseus / TEI | CTS URN |
| Modern | author–year–page |

Every tool return carries `work_id`, `citation`, `edition`, `char_start`, `char_end`, `sha256_8`. That record is M01 custody. A `seg_id` never replaces the citation. Scholars cannot cite “segment 17.”

M07: the corpus has no diffs. After `write_analysis`, snapshot `analysis/` only. Caches rebuild. Generated notes do not become sources. That is the recursion firewall.

External fetch (PhilPapers, Gutenberg, Internet Archive, Wikisource, DOAB, SEP) is an adapter in front of the membrane. It caches into `corpus/`, then the agent reads locally. The agent does not call those endpoints raw.

### 2. Tool proxy — R(ASe) tiers 1a, 1b, 2

The model never sees a shell. `shell=True` and substring bans (`"rm -rf /" in command`) are not a membrane. They miss `rm -rf "$HOME"` and `python -c`.

Closed tools, matching `PhilosophyMembrane._dispatch`:

| Tool | Role | Hard limit |
|---|---|---|
| `list_corpus` | filter the catalog | metadata only |
| `get_work_meta` | edition + citation scheme | 4KB |
| `read_passage` | locus or char window | 2400 chars, then a cursor |
| `search_regex` | library key or bounded pattern | 40 hits default, 200 hard, ±120–240 chars |
| `search_semantic` | prebuilt LanceDB | k ≤ 12 |
| `hybrid_search` | regex filter, then vector rank | dedupe by span |
| `extract_arguments` | premise / conclusion / objection candidates | regex nominates, model classifies |
| `extract_definitions` | definition-marker windows | same caps |
| `cite_verify` | quote exists at the claimed locus | exact, else fuzzy ≥ 92 |
| `write_analysis` | persist under `analysis/` | refused if a quote fails verify |
| `memory_snapshot` | governor state | — |
| `segment_work` | topic or argument cuts | INDEX methods persist; ANALYZE only looks up |

Kill-list: unconstrained `run_command`, `sudo`, `chmod`, `rm`, `curl`, `ssh`, `osascript`, `open`, `pbcopy`, `shell=True`. If a subprocess exists, it is `run_sandboxed(argv: list)` under Seatbelt. Prefer `rg` behind `search_regex` with membrane-owned `-e` patterns. The model does not shell out to ripgrep.

**Tier 1a — RegEx Registry.** Patterns ship as named keys in `PATTERNS`: `premise`, `conclusion`, `definition`, `objection`, `modal`, `stephanus`, `bekker`, `bekker_bare`, `kant_aa`, `dk`. The model picks a key far more often than it authors a pattern. Pattern length cap 512. Library key preferred. `regex` module with `timeout=0.2s`. Stdlib `re` has no timeout; a nested quantifier on a treatise is a denial of service of the Mini.

These keys are candidates, not labels. “Since” is often temporal. “For” is often a preposition. Excellent arguments use no indicators. `extract_arguments` returns `{hit, span, citation, role_guess, confidence}` and leaves the role to the model. That is M03: typed relation *candidates*, not a conversion of inference into explicit logic.

**Tier 1b — Regular Exchange.** If regex and semantic search both fire, merge and dedupe by `(work_id, char_start, char_end)` before the model sees either list. Overlapping windows from the same work collapse. That exchange is the 24GB context rule.

**Tier 2 — structure, extended.** RASe tier 2 was an abstract-syntax tree for code. For this corpus, tier 2 is discourse structure, still deterministic and still before the model:

1. TEI or Gutenberg headings, paragraph breaks.
2. Canonical units: Stephanus letter, Bekker window of about ten lines, Aquinas article.
3. Aquinas is already a segmenter: `videtur` / `sed contra` / `respondeo` / `ad N`. Keep those as library keys.
4. Embedding-TextTiling and C99 are optional cuts stored beside the catalog. They do not replace the citation.

For inflected Greek or Latin, do not regex the surface form. Precompute a lemma column offline (Perseus morphology). A live Stanza model during analysis fights the reasoner for RAM.

**Tier 3 and SPARK_CANDIDATE_LAYER** are not tools the agent runs mid-session. Embeddings and any Spark pass are INDEX. See the governor.

### 3. Context — M04 planner

Treatises are not compiler logs. Do not inject “first 50 and last 50 lines.”

- Snippet, not treatise.
- Cursors, not dumps. A search returns a page and `next_cursor`.
- Oversized results go to `scratch/` as a handle. The model gets about 2KB.
- Working set is the last N citation keys plus one-line titles, not the prose.
- Compact at about 50% of the working window (16–32K, not an advertised 256K). Keep the research question, the citation map, the argument-graph sketch, and the last three tool handles. Drop treatise text that can be re-read.
- Working context cap is 16–32K with KV-cache quantization. A 262K cache alone is on the order of 16GB.

M04’s question is “how much surrounding material is warranted?” The membrane’s answer is a window with provenance, not the work.

### 4. Verifiers — M02 sense, M05 evaluation

Pre-exec:

- ReDoS lint and timeout.
- Locus resolves through the catalog.
- `MemoryGovernor.admit` before a second large resident.
- Normalize: NFC, curly quotes to ASCII, dash fold, whitespace collapse. Optional long-s (`ſ`) fold for early-modern English.

Post-exec:

- `cite_verify` is the linter. Normalize, exact substring, then token-set ratio ≥ 92 against the cited window. Verdicts: `VERIFIED` / `VERIFIED_FUZZY` / `CITATION_MISMATCH`.
- `write_analysis` refuses a note that contains an unverified quote unless the quote is tagged `paraphrase: true`.
- Optional cheap check: note topic vs cited passage cosine ≥ 0.35, to catch an invented attribution. This uses stored vectors, not a second embedder.
- Schema-check extracts. Required: locus, span, type, confidence. Drop extra-textual fields.

M02: a definition hit is a sense *candidate* in this edition, not a claim that the term is stable across centuries. Historical drift stays a later, sourced note. The membrane does not collapse non-equivalent translations.

M05: abstain. A fuzzy verify is not a quotation. A topic valley is not a doctrine. A model role label is not a proof. Counterevidence stays in the note as counterevidence. Frozen probes for this blueprint are small and local: one known-good Stephanus quote must verify; one deliberately wrong quote must not save.

### 5. Containment — M06 on this host

Weights, KV cache, embedder, Python, LanceDB mmap, and macOS share one pool. A desktop session already uses about 4–6GB. Usable AI budget is about 18GB. Compressed memory destroys tokens per second.

`MemoryGovernor` in the scaffold:

| Constant | Value |
|---|---|
| `USABLE_GB` | 18.0 |
| `HARD_RSS_GB` | 22.0 |
| Gemma 4 26B-A4B Q4 | ~15GB — default local reasoner when local-only |
| Qwen3.8-27B 4-bit | ~16GB — only if the embedder is unloaded |
| GPT-OSS 20B or Qwen3 14B Q4 | ~11–14GB — faster, weaker long-form distinction |
| Gemma 4 12B Q4 | ~7GB — regex and extract iteration |
| Qwen3-Embedding-0.6B | ~1.1GB |
| EmbeddingGemma-300m | ~1.6GB — one-shot query vectors |
| LanceDB mmap | ~0.5GB budget; store itself stays hundreds of MB |

Do not run a 70B. Do not use Chroma HNSW. On 100K–1M vectors its RSS explodes. LanceDB mmap or sqlite-vec.

Phases the membrane enforces. The agent does not.

- **INDEX** (offline, not an agent tool): embedder up, large LLM down. Walk `corpus/`, write LanceDB + FTS5, unload the embedder.
- **ANALYZE:** exactly one LLM resident. Semantic search hits precomputed vectors. A live query embedding against a 26B reasoner loads the 300m embedder for one shot, then frees it.
- Refuse `admit("both")`. Refuse any tool whose projected RSS would pass 22GB.
- `pip install torch` mid-session is how this box dies.

Two modes, both valid:

1. **Hybrid, preferred for philosophy.** A frontier reasoner classifies arguments and does close reading. Membrane, corpus, regex, embeddings, and notes stay on the Mini. The remote model receives `MembraneResult` JSON: snippets, catalog rows, citation keys. It does not receive the treatise.
2. **Local-only.** One 12–26B MLX model plus the prebuilt index. Indexing and analysis are phased so a 27B and a 4B embedder never sit together.

Seatbelt, not a VM, is the default sandbox. Firecracker is not a macOS primitive. Docker Desktop or a persistent Colima VM costs 1–2GB the 26B model needs.

- **Tier A, always.** Dual-root jail plus Seatbelt around any subprocess. Deny network except `127.0.0.1` to the local MLX or Ollama server. An allowlisted fetch proxy, if added later, writes into `corpus/` and is not an agent tool.
- **Tier B, rare.** Apple Virtualization.framework microVM only if a generated analysis script must run. Corpus mounted read-only. Not a second Linux desktop.
- **Tier C, don’t.** Unprivileged Docker plus Firecracker beside a 14–27B MLX model on 24GB.

`sandbox-exec` is deprecated and still what production macOS harnesses use. Test the profile with `rg` and `pwd` before any agent sees it. Import `system.sb` or `ls` breaks. Seatbelt is all-or-nothing on DNS; pair it with an explicit network policy.

The scaffold’s `seatbelt_profile(corpus, analysis)` is the Tier A starting point: deny default, corpus read, analysis write, loopback only.

## Deeper semantic analysis — what “semantic” means here

The name is shared by two problems. Pixel segmentation labels every pixel. Text segmentation finds where meaning changes. They do not share algorithms, metrics, or models. Only the second belongs in this harness.

### Not in the membrane

FCN, U-Net, DeepLab ASPP, SegFormer, Mask2Former, OneFormer, SAM, SAM 2, SAM 3. Closed-set accuracy and promptable masks are a vision stack. Official SAM 3 is CUDA-first and large. None of these are a tool for this corpus. If a page is a scan, OCR it first, then segment the text. A vision model runs only with the reasoner unloaded, and it is not a CERG tool.

### What to implement

Linear topic cuts plus argument-span cuts.

**Canonical grain (always first, ~0 RAM).** Stephanus letter, Bekker window, Aquinas article, heading, paragraph. This is structure, not a model of meaning. An argument often runs `514a–517c`. A Bekker page is not one argument. An Aquinas article *is* a semantic unit; use it.

**Topic grain (INDEX only).** Hearst TextTiling with sentence embeddings from the embedder already budgeted (Qwen3-Embedding-0.6B or EmbeddingGemma-300m). Do not load a second embedder.

1. Pseudosentences of width `w`.
2. At each gap, cosine of the left block and the right block.
3. Depth score at a valley: half of (left peak − valley) plus (right peak − valley).
4. Cut where depth exceeds mean plus a constant times sigma.
5. Snap to paragraph or canonical boundaries.
6. Gate minimum length at about 8–12 sentences. In a dialogue, do not cut inside one speech. “Now we must consider…” is often a fake valley.

C99 (rank matrix, divisive clustering) is legal on one chapter. It is `O(n²)`. Do not build it on the Critique as one matrix.

LDA TopicTiling is a cohesion signal only. An LDA topic is not a doctrine.

Supervised segmenters (TextSeg, cross-segment BERT, Longformer) need in-domain cuts this corpus does not have. BERT-base, if ever, is an INDEX job and never sits beside a 26B. Do not fine-tune during ANALYZE.

**Argument grain (ANALYZE, windowed).** Regex nominates. The already-loaded reasoner classifies role and relation on those windows only. A 26B does not ingest the Ethics to find one conclusion. Regex cannot see an implicit conclusion. Both limits are the design.

Persist cuts as `{seg_id, citation_start, citation_end, char_start, char_end, score, method}` beside the catalog. `method` is one of `canonical`, `texttiling`, `embedding_tiling`, `c99`, `aquinas_template`, `argument_candidates`. ANALYZE looks them up. It does not resegment the corpus.

Retrieval chunks that will be embedded: about 80–600 tokens. Overlap 10–15% only when the chunk is for retrieval.

### Metrics that match the job

Do not report mIoU. Do not report raw accuracy: “predict no boundary” looks strong on a long chapter.

- WindowDiff (lower is better).
- Boundary F1, which credits a near miss.
- `P_k` only as a secondary.

There is no public philosophy segmentation benchmark. Validate on three to five hand-cut works: one dialogue, one treatise, one scholastic, one modern. Report whether cuts land on chapter, Stephanus section, or article boundaries more often than chance. Downstream test: does `hybrid_search` over segments raise `cite_verify` hit rate versus paragraph windows?

### Philosophical rule for the cuts

A boundary is a hypothesis about cohesion, not a discovery of a doctrine. Topic 7 is not “substance.” A high depth score is not an objection. M03 stays candidate-typed. M05 may abstain. M02 may later say the sense shifted; the segmenter does not.

## LDLOMLAN bindings

| Letter | Membrane use | Not this |
|---|---|---|
| LinkML | schema for `Provenance`, `Snippet`, segment, argument candidate, cite verdict | a second ontology the model invents per note |
| Delta | `analysis/` diffs only | a diff of `corpus/` |
| LlamaIndex | optional reader over the catalog grain | a framework that chooses chunking at query time |
| Ollama / MLX | one resident reasoner on `127.0.0.1` | two models, or a cloud call that receives a treatise |
| LanceDB | mmap vectors written at INDEX | Chroma, or an index the agent builds |
| Apache Spark | offline candidate generation if a batch is warranted | a session-time install |
| Neo4j | optional graph of *verified* citation edges and typed candidates | a graph of unverified quotes |

The membrane is the only process that touches disk. Hybrid wiring sends `MembraneResult.to_llm()` outward. That is how the corpus stays off the wire.

## Agent loop

Keep it a loop, not an event-sourced framework.

```text
system = discovery (catalog + three-work sample)
         + tool schemas
         + "cite by citation key; never dump a work; analysis/ is the only write"
repeat:
    model → one tool-call JSON
    membrane.execute_tool(name, args)    # jail, caps, verify, truncate
    append MembraneResult.to_llm()
    if window > 50%: compact
until stop or turn budget
```

Schemas are strict: `additionalProperties: false`, `maxLength` on patterns, `max` on hits. Ten tools do not need deferred loading.

`execute_tool` is the only door. A tool name outside `_dispatch` fails closed.

## Build order

1. Lay out `corpus/` and `catalog.json`. Strip Gutenberg front matter. Record `citation_scheme` per work.
2. INDEX with the small embedder. Write LanceDB and FTS5. Run embedding-TextTiling per work. Unload the embedder.
3. Put `PhilosophyMembrane` in front of the existing loop. Local server on `127.0.0.1`, or a cloud client that accepts only `MembraneResult`.
4. Seatbelt-test `rg` and a Python one-liner. Writes to `corpus/` fail. Writes to `analysis/` succeed. Network other than loopback fails.
5. `cite_verify` a known-good Stephanus quote and a deliberately wrong one. If the wrong one saves, the membrane is not done.
6. Only then attach the reasoner.

Do not start from `run_command` plus whole-file `read_file`, add Docker, and hope 24GB absorbs it. That design fits a coding agent with spare RAM. It is the wrong blast radius, the wrong tools, and the wrong memory geometry here.

## What this blueprint does not do

- It does not stamp S13 LIVE, lift Gate4, or advance P2.
- It does not make CERG and RLDLOMLAN the same sector.
- It does not authorize a 70B, a second resident LLM, or an in-RAM HNSW.
- It does not treat indicator words, topic cuts, or model labels as established doctrine.
- It does not let a remote model read a treatise.
- It does not install PyTorch, LanceDB, or a segmenter from inside an ANALYZE turn.

The reference module to extend is `PhilosophyMembrane` in `/Users/edgardelacruz/Downloads/membrane.py`. The constitutional modules to satisfy are M01–M07. The engines to bind are the eight LDLOMLAN letters, phased by M06 on this 24GB host.
