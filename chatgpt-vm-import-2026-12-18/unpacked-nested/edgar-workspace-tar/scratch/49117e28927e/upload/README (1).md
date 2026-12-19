# AG:NG Corpus Architect

AG:NG Corpus Architect is a private, source-grounded Dropbox corpus application. It keeps source selection, revision boundaries, ontology matches, retrieval evidence, citations, synthesis approval, and Dropbox write-back visible. Dropbox source files are never modified; approved artifacts are written only beneath a separately configured output folder.

The repository includes a deterministic mock mode that exercises the complete connect → sync → find → chat → synthesize → preview → approve → write flow without Dropbox or OpenAI credentials. The same typed boundaries contain the production Dropbox OAuth/content adapter and OpenAI Responses/vector-store adapter.

## What is included

- A Next.js App Router application with Corpus, Chat, Synthesize, Runs, and Settings workspaces.
- A BullMQ worker for durable synchronization, ingestion, indexing, and synthesis work.
- PostgreSQL metadata, ownership, revision, citation, provenance, and audit schemas managed with Drizzle.
- Dropbox OAuth code flow with `state`, PKCE S256, offline refresh tokens, authenticated encryption, cursor synchronization, webhooks, and output containment.
- OpenAI Responses API orchestration with vector stores, `file_search`, pre-search authorization filters, streamed chat progress, result inspection, structured outputs, and deterministic mocks.
- Deterministic normalization for TXT, Markdown, JSON, CSV, text-bearing PDF, and DOCX sources.
- Exact/fuzzy name, path, extension, date, and Dropbox-ID search; the attached 14-category regex ontology plus separately checksummed field-modulation, audited seed, and Corpus-17 critical-correction components; lexical/typed-relation/semantic retrieval; and an auditable reciprocal-rank merge.
- Referentially aware passage inspection that separates lexical occurrence, contextual source posture, modality, transition patterns, and truth-neutral analysis without assigning a truth score.
- Seven legacy synthesis recipes plus the Phase 7 Corpus Artifact Studio with eight governed profiles, exact Corpus-17 bindings, citation/graph validation, separate owner approval and Dropbox save, read-back verification, and an adjacent `agng-provenance-v2` manifest.
- Unit, integration, epistemic, and Playwright mock-flow coverage, including durable chat/write history and provider-aware bounded retry behavior.

## Requirements

- Node.js `24.18.0` (see `.node-version`)
- pnpm `11.13.0` (see `packageManager` in `package.json`)
- Docker with Docker Compose for PostgreSQL `18.4` and Redis `8.2.7`

## Run the complete mock application

No external credentials are used by these steps.

```bash
corepack enable
corepack prepare pnpm@11.13.0 --activate
pnpm install --frozen-lockfile
cp .env.example .env
set -a
. ./.env
set +a
docker compose up -d --wait
pnpm db:migrate
pnpm terminology:install
pnpm db:seed
pnpm knowledge:verify
pnpm dev
```

Open `http://localhost:3000`, choose **Sign in to demo workspace**, then:

1. Connect the mock Dropbox account.
2. Keep `/AGNG Sources` as the source and `/AGNG Output` as the output.
3. Affirm the indexing privacy notice and synchronize the three files.
4. Use **Exact database** to resolve the JSON file deterministically.
5. Ask: “What is the canonical system name, and which forms are only inflections?”
6. Open a citation and inspect its revision and locator.
7. Create a **Synthetic Architecture** draft from the three selected revisions.
8. Inspect retrieval and regex provenance, approve the draft, and write both mock artifacts.

In mock mode, approval and saving are separate visible actions: first **Approve frozen draft**, then
**Save approved artifact**. See [Phase 7 Agentic Artifact Studio](docs/PHASE_7_AGENTIC_ARTIFACT_STUDIO.md)
for the exact live C01–C17 workflow and runtime proof.

The three attached ontology files are preserved byte-for-byte in `knowledge/regex/`; mock Dropbox copies live in `fixtures/dropbox/`. The bounded `field-modulation` overlay is independently versioned and checksummed beneath `knowledge/regex/calibration/`. `pnpm knowledge:verify` validates the authoritative JSON, its required counts, and the enabled overlay manifest without changing the base artifacts.

## Methodological calibration

The field-modulation calibration is an interpretive method, not a replacement ontology or a metaphysical, paranormal, or clinical claim. It treats differential changes in attention, salience, memory accessibility, affective charge, resonance, bodily/speech state, and action as describable evidence while remaining agnostic about hypothetical para-real structures. Its working scale is **relationally local**: the evolving neighborhood of relations through which experience reorganizes, neither an isolated individual nor a totalized social whole.

Retrieval may expand a relevant query around observable transitions and organize synthesis through:

```text
monad -> nodal capacity -> mode of nodalization
      -> observed field modulation -> historical archive / differential trace
```

and, as a search hypothesis only, `attention -> salience -> charge -> resonance -> action`. Neither ordering is asserted as an invisible causal mechanism or universal empirical law. Earlier, contrary, hypothetical, analogical, negated, quoted, cultural, and physics-specific source formulations remain distinguishable and cited.

The inspector therefore shows **Lexical match** separately from **Contextual status**. Status records how a passage speaks—using deterministic rules by default, with versioned structured-model or human review states where configured—not whether its referent exists. Exact evidence spans, reason codes, review state, annotation version, selected filters, and the query-expansion profile remain inspectable and reconstructable in provenance.

## Verify the repository

Install Playwright's browser once, then run the full definition-of-done check:

```bash
pnpm exec playwright install chromium
AUTH_SECRET="$(openssl rand -base64 48)" pnpm test:all
```

The ephemeral secret is needed only because `test:all` includes a production Next.js build; mock requests still use the deterministic demo session and never call external services.

Focused commands:

```bash
pnpm format:check
pnpm lint
pnpm typecheck
pnpm test
pnpm build
pnpm test:e2e
pnpm knowledge:verify
pnpm terminology:install
pnpm terminology:reindex
```

Default tests never call Dropbox or OpenAI. The Playwright test launches the web app with `MOCK_EXTERNAL_SERVICES=true` and verifies the full approved-write flow.

## Database commands

```bash
docker compose up -d --wait
pnpm db:migrate
pnpm db:seed
read -r -s -p "Initial password: " AGNG_INITIAL_PASSWORD
export AGNG_INITIAL_PASSWORD
pnpm db:create-user --email owner@example.com --name "Corpus Owner" --workspace "Private Corpus"
unset AGNG_INITIAL_PASSWORD
```

The one-shot password must contain 12–128 characters. It is hashed with Better Auth's password routine; the CLI never prints or stores the plaintext value.

`db:seed` is deliberately restricted to mock mode. Migrations are explicit SQL in `packages/db/migrations/`. PostgreSQL stores tenant-owned metadata and bounded evidence; normalized document bodies are addressed by storage locators rather than stored as ordinary database text.

## Local normalized storage and proxy trust

The worker writes normalized Markdown to `NORMALIZED_STORAGE_DIR` using tenant/version-scoped, checksum-addressed files. Configure one absolute, private path that is identical for the web and worker processes; package scripts use different working directories, so a relative path can make worker-written evidence unavailable to web retrieval. Mount this directory on persistent, encrypted storage in production and back it up with PostgreSQL; the database locators are not useful without the corresponding files. A confirmed integration-data deletion removes the affected version directories after active synchronization stops and hosted retrieval cleanup succeeds.

`TRUST_PROXY_HEADERS` defaults to `false`. Leave it false when the application is directly reachable. Set it to `true` only behind a trusted ingress that removes client-supplied forwarding headers and sets `X-Real-IP` itself; the in-process limiter otherwise deliberately ignores that header. Multi-instance deployments still need a distributed ingress or Redis-backed rate limit.

The current normalization identity is `agng-normalizer-v2`. It omits human-readable Dropbox paths from hosted Markdown headers and neutralizes document text that resembles application locator markers. Deployments with older indexed revisions must run the revision-preserving reindex procedure in [Operations](docs/OPERATIONS.md).

## Configure a live deployment

Keep secrets in a deployment secret manager and inject them into the web and worker processes. Do not commit a populated `.env` file.

1. Follow [Dropbox setup](docs/DROPBOX_SETUP.md). Choose App Folder for a new isolated corpus, or Full Dropbox when pre-existing arbitrary folders must be selectable. Register the exact OAuth redirect and public HTTPS webhook URL.
2. Follow [OpenAI setup](docs/OPENAI_SETUP.md). Create a project-scoped server key and review project retention/data controls.
3. Generate independent secrets:

   ```bash
   openssl rand -base64 48
   openssl rand -base64 32
   ```

   Use the first output for `AUTH_SECRET`. Use the second for `TOKEN_ENCRYPTION_KEY`; it must decode to exactly 32 bytes.

4. Set all variables from `.env.example`, set `MOCK_EXTERNAL_SERVICES=false`, use production PostgreSQL/Redis URLs, and use HTTPS for `APP_BASE_URL` and `DROPBOX_REDIRECT_URI`.
5. Run `pnpm db:migrate`, provision the initial private workspace with the password-environment flow shown under **Database commands**, build with `pnpm build`, then run the web and worker as separately supervised services:

   ```bash
   pnpm --filter @agng/web start
   pnpm --filter @agng/worker start
   ```

6. Sign in, connect Dropbox, affirm the privacy notice, choose non-overlapping source/output roots, and start a small synchronization. Confirm the document becomes searchable before enabling a larger corpus.

Before production traffic, complete the validation gates in [Security](docs/SECURITY.md), [Operations](docs/OPERATIONS.md), and [Privacy](docs/PRIVACY.md). A pasted or exposed API key must be revoked and replaced; the application never needs a key in browser code.

## Documentation

- [Architecture and data flow](docs/ARCHITECTURE.md)
- [Data model](docs/DATA_MODEL.md)
- [Regex ontology](docs/REGEX_ONTOLOGY.md)
- [Corpus-17 critical correction](docs/CORPUS17_CORRECTION.md)
- [Dropbox setup](docs/DROPBOX_SETUP.md)
- [OpenAI setup](docs/OPENAI_SETUP.md)
- [Security and threat model](docs/SECURITY.md)
- [Operations and recovery](docs/OPERATIONS.md)
- [Privacy and deletion](docs/PRIVACY.md)
- [Current API/SDK decisions](docs/ADR-001-CURRENT-APIS.md)
- [Browser verification](docs/BROWSER_VERIFICATION.md)
- [Phase 5 live-workflow verification](docs/PHASE_5_LIVE_WORKFLOW_VERIFICATION.md)
- [Phase 6 hosted-private Option 2A decision](docs/PHASE_6_HOSTED_PRIVATE_DECISION.md)
- [Phase 7 Agentic Artifact Studio](docs/PHASE_7_AGENTIC_ARTIFACT_STUDIO.md)

## Canonical naming

`• AntiGod_:_NotGod •` is the standard axiomatic name and `AG:NG` is its standard acronym. `AntiGod_in_NotGod` and `Sir Aging` are inflections, not replacements. `AG|NG` is only the all-caps inflection marking transcendent difference.
