# AG:NG Corpus Architect

## Activation, First-User Provisioning, Dropbox/OpenAI Setup, and Deployment Guide

Date: July 14, 2026

## The present stage

The application has been implemented and tested, but it has **not** yet been activated as a live application and it has **not** been deployed to a public website.

The Codex report establishes that:

- the source code exists locally on the Mac;
- the production build compiled;
- automated tests and a mock end-to-end browser test passed;
- the real Dropbox and OpenAI adapters exist;
- the real PostgreSQL/Redis runtime was not started in Codex's execution environment;
- no live database was migrated;
- no production user was provisioned;
- no real Dropbox account was connected;
- no public deployment URL was created.

Therefore, the project is at **post-build, pre-activation**. “Production build passed” means that the application can be built; it does not mean that it is already online.

The correct order is:

1. revoke the exposed OpenAI key;
2. preview the complete interface locally in mock mode, without live credentials;
3. verify the repository's exact authentication and environment contract;
4. create replacement credentials and configure a small live local test;
5. provision the first user through the existing authentication mechanism;
6. validate one small Dropbox/OpenAI workflow;
7. decide whether local use is sufficient or deploy it to hosted infrastructure.

Do not begin with Netlify or Supabase. First establish that the application works and that the interface is desirable.

## What runs where

| Component | Local preview | Later hosted deployment |
|---|---|---|
| Browser interface | `localhost` in Safari/Chrome | A generated HTTPS URL, optionally Netlify |
| Next.js web application | A Node process started by `pnpm dev` | Netlify or a persistent Node web service |
| PostgreSQL | Docker on the Mac | Supabase Postgres is suitable |
| Redis/BullMQ queue | Docker on the Mac | Managed Redis/Key Value service |
| BullMQ worker | A Node process started locally | A persistent background-worker service |
| Source and generated files | Dropbox after live connection | Dropbox |
| AI retrieval and synthesis | Deterministic mock before activation; OpenAI API afterward | OpenAI API |
| Repository | Folder on the Mac | Preferably a private GitHub repository plus the deployment platform |
| Secrets | Ignored local `.env` file | Each hosting platform's encrypted secret/environment settings |

The local application is still a website: it opens in a normal browser. The difference is that its address is something like `http://localhost:3000`, and it is available only while the application is running on the Mac.

A custom domain is not required. Netlify, Render, Railway, and similar platforms provide a generated HTTPS address. A custom domain may be added later.

## Phase 0 — Revoke the exposed OpenAI key immediately

Do this even if Codex says it never used or persisted the key. Exposure, rather than use, is the reason to revoke it.

1. Open the OpenAI Platform in a browser.
2. Open the project or organization in which the exposed key was created.
3. Go to the project's **API Keys** page.
4. Identify the exposed key by its name and creation date.
5. Delete or revoke it.
6. If its identity is uncertain, revoke every key that could plausibly be the exposed key and replace the needed ones separately.
7. Review project usage for activity that you do not recognize.

Do not paste the replacement key into ChatGPT, Codex chat, email, Dropbox, GitHub, a Word document, a Notes document, or a plain text document stored with the corpus.

You do not need the replacement key to see the mock interface. It can be created later, immediately before the small live test.

## Phase 1 — Preview the interface locally without credentials

### A. Open the repository

On the Mac, open Terminal and enter:

```bash
cd "/Users/edgardelacruz/Documents/Codex/2026-07-13/openai-codex-execution-prompt-ag-ng-2"
pwd
```

The `pwd` result should be the same repository path. If Terminal says that the directory does not exist, locate the folder in Finder and drag the folder into Terminal after typing `cd `.

### B. Confirm the required local software

The project needs:

- a supported Node.js version specified by the repository;
- pnpm 11.13.0;
- Docker Desktop, which supplies local PostgreSQL and Redis;
- a browser.

Check what is installed:

```bash
node --version
docker --version
docker compose version
```

If Docker is not installed, install Docker Desktop for Mac from Docker's official site, open it, and wait until it reports that the engine is running. Do not merely install the application and leave it closed.

Use the Node version named in `README.md`, `.nvmrc`, or `package.json`. Do not arbitrarily upgrade Node if the repository pins a version.

### C. Preferred activation method: let Codex inspect and launch the existing implementation

Open this exact repository in Codex and paste the following prompt. This is the safest method because Codex can read the actual `.env.example`, authentication code, scripts, and package layout.

```text
You are operating inside the completed AG:NG Corpus Architect repository.

Goal: launch the existing application locally in fully deterministic mock mode so I can inspect the UI before creating live Dropbox/OpenAI credentials or making deployment changes.

Continuity and boundaries:
- Do not redesign, refactor, deploy, publish, or change the architecture.
- Do not use, request, reveal, or create real Dropbox or OpenAI credentials.
- Preserve all existing work and read every applicable AGENTS.md first.
- Read README.md, .env.example, package.json, pnpm-workspace.yaml, the Docker Compose file, docs/SECURITY.md, and the current authentication/seed implementation.
- Check whether Docker Desktop is running. If a manual GUI action is required, tell me exactly what to click and then wait.
- Confirm that the local environment file is ignored by Git before writing it.
- Create or update only the ignored local environment file required by this repository, with MOCK_EXTERNAL_SERVICES=true and securely generated local-only development values for required non-provider secrets. Never print secret values in chat or command output.
- Install with the frozen lockfile, start PostgreSQL and Redis, apply migrations, seed the mock data, verify the knowledge artifacts, and start the web app and worker using the repository's existing scripts.
- Determine the existing first-user or mock-user mechanism from source. Do not invent a login or weaken authentication. If a seed creates the mock user, identify the documented sign-in procedure. If the repository requires a provisioning command, use the existing command. If neither exists, stop and report the exact gap before changing authentication.
- Run the health check and one mock browser smoke check without modifying production code.

Done when:
- the application is running in mock mode;
- PostgreSQL, Redis, the web app, and worker are healthy;
- I have the exact local browser URL;
- I have the exact existing sign-in procedure, but no secret is exposed in the response;
- you tell me which terminal/process must remain running and the exact command to stop everything later.

Lead with the browser URL and sign-in action once the application is ready.
```

Codex should either launch the application or pause for the single unavoidable action of opening Docker Desktop.

### D. Manual command sequence

If you prefer to run the commands yourself, use the sequence reported by the original Codex task:

```bash
corepack prepare pnpm@11.13.0 --activate
pnpm install --frozen-lockfile
cp .env.example .env
```

Before editing `.env`, verify that Git ignores it:

```bash
git check-ignore .env
```

The expected output is `.env`. If the command prints nothing, stop: do not put secrets in that file until `.gitignore` is corrected.

Open `.env` locally with a code editor and ensure:

```text
MOCK_EXTERNAL_SERVICES=true
```

Do not paste a real OpenAI or Dropbox secret during this phase. Use the exact local-development requirements in `.env.example` and `docs/SECURITY.md` for non-provider secrets. Because the encoding expected for `TOKEN_ENCRYPTION_KEY` is implementation-specific, do not guess it from this guide.

Then run:

```bash
docker compose up -d --wait
pnpm db:migrate
pnpm db:seed
pnpm knowledge:verify
pnpm dev
```

Keep the final terminal window open. The terminal will print the browser address. It will commonly be `http://localhost:3000`, but use the address actually printed by this repository.

If `pnpm dev` starts both the web application and worker, one terminal is sufficient. If the README names a separate worker command, run that command in a second Terminal window.

### E. What to inspect in the interface

Use the mock application in this order:

1. **Corpus** — confirm that the three regex artifacts appear as mock documents. Open a document and inspect exact, regex, and semantic retrieval information.
2. **Chat** — select a source document, ask a source-bounded question, and open its citation and retrieval trace.
3. **Synthesize** — choose Synthetic Architecture, select the mock sources, create a draft, inspect the provenance, approve it, and save it to mock Dropbox.
4. **Runs** — verify that synchronization, retrieval, and synthesis runs appear with statuses.
5. **Settings** — inspect the Dropbox, model, corpus-root, and output-root controls without connecting a live service.
6. Inspect contextual-status labels for hypothetical, phenomenological, negated, cultural-linguistic, and indeterminate passages.

At this stage, nothing should be written to the real Dropbox or sent to OpenAI.

### F. Stop and restart the local application

To stop the foreground development process, return to its Terminal and press:

```text
Control-C
```

To stop the Docker services later:

```bash
docker compose down
```

Do not add `-v` unless you intentionally want to delete the local database volumes and their data.

To restart on another day:

```bash
cd "/Users/edgardelacruz/Documents/Codex/2026-07-13/openai-codex-execution-prompt-ag-ng-2"
docker compose up -d --wait
pnpm dev
```

Use the repository's README if it specifies an additional worker command.

## Phase 2 — Establish the exact live configuration contract

Before creating credentials, have Codex report—without printing any secret values—the exact variables, callback paths, webhook paths, user-provisioning mechanism, and start commands implemented in the repository.

Paste this into the same Codex repository task:

```text
Perform a read-only live-activation audit of this completed repository. Do not configure credentials, change code, deploy, migrate a remote database, or call external APIs.

Read README.md, .env.example, docs/DROPBOX_SETUP.md, docs/OPENAI_SETUP.md, docs/SECURITY.md, all auth and provisioning code, package scripts, Docker Compose, deployment files, and the web/worker entry points.

Return one redacted activation sheet containing:
1. every required environment-variable NAME, grouped by web-only, worker-only, both, migration-only, local-only, and public/non-secret;
2. the exact local and production Dropbox OAuth callback path;
3. the exact Dropbox webhook path and verification behavior;
4. the exact scopes required by the Dropbox endpoints actually called;
5. the exact first-user provisioning mechanism and command or screen;
6. the exact web start command, worker start command, migration command, seed behavior, and health endpoint;
7. whether db:seed creates a mock user, live user, both, or neither;
8. whether the current database driver supports Supabase transaction pooling or requires a direct/session connection for migrations;
9. whether the Next.js web app can run on Netlify without modification;
10. every reason the persistent BullMQ worker cannot be hosted as an ordinary Netlify Function;
11. any filesystem assumptions that are unsafe on serverless hosting;
12. the smallest production topology that supports the code as written.

Never read or print existing secret values. Report names, paths, commands, and code locations only. Distinguish verified facts from recommendations.
```

This activation sheet resolves the few details that cannot be inferred safely from the final report.

## Phase 3 — Create the live credentials and local secrets

Do this only after the mock UI is satisfactory.

### A. OpenAI project and replacement API key

Create a dedicated OpenAI Platform project named something like `AGNG Corpus Architect`. A dedicated project separates this application's usage, permissions, limits, and billing visibility from unrelated work.

Within that project:

1. verify that API billing is available;
2. set a conservative project budget and usage alerts;
3. create a new **project API key**, not an organization admin key;
4. use the permissions required for Responses, Files, Vector Stores/File Search, and model discovery as documented by the repository;
5. copy the key once into the correct server-side secret location;
6. close the key display and do not reproduce it elsewhere.

For the local application, the repository reports that the environment-variable name is:

```text
OPENAI_API_KEY
```

The key belongs as the value of `OPENAI_API_KEY` in the ignored repository-root `.env` file. It is not a separate document. It must not be placed in the corpus or Dropbox.

If the OpenAI Developers integration in Codex offers secure project-key setup, it may create the replacement and write it to the confirmed ignored `.env` destination without exposing it in chat. Use that secure flow if available. You must still revoke the old key manually first.

The key is server-side. It must never use a browser-exposed variable name such as one beginning with `NEXT_PUBLIC_`.

### B. Authentication and token-encryption secrets

The final Codex report identifies:

```text
AUTH_SECRET
TOKEN_ENCRYPTION_KEY
```

`AUTH_SECRET` protects application sessions. `TOKEN_ENCRYPTION_KEY` protects stored Dropbox refresh tokens. They are unrelated to the OpenAI key and must be generated independently.

Use the exact generators and encodings specified in `docs/SECURITY.md`. Do not guess the encoding for `TOKEN_ENCRYPTION_KEY`.

Important invariants:

- each value must be random;
- neither value belongs in GitHub or Dropbox;
- the web application and worker must use the same `TOKEN_ENCRYPTION_KEY` when both decrypt Dropbox credentials;
- once live Dropbox tokens exist, do not casually rotate or lose `TOKEN_ENCRYPTION_KEY`; doing so may make the stored tokens unreadable and require reconnecting Dropbox;
- production secrets must be placed in the hosting services' secret/environment-variable controls, not committed in `.env`.

### C. Create the Dropbox application

Open the Dropbox App Console and create one scoped app.

For a private first deployment, prefer **App Folder** access. This creates a restricted folder under Dropbox's `Apps` area and avoids granting access to the whole account. Use **Full Dropbox** only if the application must index existing documents without copying them into the dedicated app folder.

In the app's permissions page, enable exactly the scopes listed in `docs/DROPBOX_SETUP.md` and confirmed by the read-only activation audit. The implemented operations are likely to require account identity, file metadata read, file content read, and file content write, but the repository's actual endpoint audit is authoritative.

In the app settings:

1. copy the app key into `DROPBOX_APP_KEY`;
2. copy the app secret into `DROPBOX_APP_SECRET` if the implemented server flow requires it;
3. register the exact local redirect URI from `docs/DROPBOX_SETUP.md`;
4. later register the exact hosted redirect URI after a production URL exists;
5. keep the app in development status while only your Dropbox account is connecting;
6. do not generate and paste a manual access token if the application already implements OAuth.

The redirect URI must match exactly, including `http` versus `https`, hostname, port, path, and trailing slash behavior.

For the first local live test, use the application's manual **Sync** action. A public Dropbox webhook generally cannot call `localhost`, so webhook configuration can wait until a hosted HTTPS URL exists. Do not introduce a tunneling service merely to preview the app unless the repository explicitly requires a webhook for manual sync.

### D. Recommended Dropbox folder layout

If using App Folder access, create a simple separation inside the app-visible folder:

```text
/Corpus/Input/
/Corpus/Output/
```

Place source documents in `Input`. Configure generated documents and provenance manifests to go only to `Output`.

Do not place `.env`, API keys, application source code, database files, or encryption keys in either folder.

Start with one or two non-sensitive test documents. Add the full corpus only after the complete live path is validated.

### E. Switch from mock to live mode

After all required values have been entered into the ignored local `.env`, set:

```text
MOCK_EXTERNAL_SERVICES=false
```

Restart the application so it reads the new environment:

```bash
docker compose up -d --wait
pnpm db:migrate
pnpm knowledge:verify
pnpm dev
```

Do not rerun a seed that creates test users in a production database unless the activation audit explicitly says it is production-safe.

## Phase 4 — Provision yourself as the first user

The final report says that first-user provisioning is required, but it does not state the mechanism. It would be unsafe to invent an email/password command.

Use the exact mechanism identified by the read-only activation audit. It should be one of:

- an existing one-time first-user setup screen;
- an existing CLI command;
- an allowlisted email plus a sign-in flow;
- a documented seed intended for private production use;
- an admin bootstrap token consumed once and then disabled.

It must **not** be:

- a publicly accessible “make me admin” route;
- a hardcoded password committed to source;
- an unrestricted production seed with public demo credentials;
- authentication disabled because the app is intended for one person.

If the repository has no secure provisioning mechanism, ask Codex to implement only the smallest missing operation:

```text
The live-activation audit found no secure first-user provisioning mechanism. Implement the smallest private bootstrap compatible with the existing auth architecture. Prefer a one-time CLI command that provisions one normalized email and assigns the minimum owner/admin role required. It must be idempotent, must not print or store a plaintext password, must not expose a public bootstrap endpoint, and must refuse a second owner unless an existing owner explicitly authorizes it. Add focused tests and documentation. Do not replace the auth stack or modify unrelated application behavior. Ask me for the email address only when required to execute the command.
```

Once provisioned, sign in and confirm that your user can access Corpus, Chat, Synthesize, Runs, and Settings while an unauthenticated browser cannot.

## Phase 5 — Validate one small live workflow

Do not begin by indexing the complete corpus.

1. Put one or two test documents in the Dropbox input folder.
2. Open the local live application.
3. Sign in as the provisioned first user.
4. Open **Settings** and choose **Connect Dropbox**.
5. Approve the Dropbox authorization page.
6. Confirm that Dropbox redirects back to the local application successfully.
7. Select the input and output roots.
8. Start a manual synchronization.
9. Confirm that **Corpus** shows the correct file and revision.
10. Inspect regex hits and contextual-status labels.
11. Ask one source-bounded question in **Chat** and open its citation.
12. Create one **Synthetic Architecture** draft.
13. Inspect the draft and provenance before approval.
14. Approve the draft.
15. Confirm that Dropbox contains both the generated document and its adjacent provenance manifest under the output folder.
16. Confirm that the original input document was not overwritten.
17. Review the OpenAI Platform project usage and vector-store/files area for the expected small test.

Only after this sequence succeeds should the full corpus be copied into the input folder and synchronized.

## Phase 6 — Decide how the application should ultimately run

### Option 1: Local-only use

This is sufficient if:

- you are the sole user;
- the Mac can remain on while you use the application;
- you do not need access away from that Mac;
- you are comfortable opening Terminal and Docker Desktop;
- background synchronization does not need to continue when the Mac sleeps.

Advantages:

- no domain;
- no public server;
- no Netlify or Supabase migration;
- smaller attack surface;
- lowest deployment complexity.

Limitations:

- the application stops when the process, Docker, or Mac stops;
- Dropbox webhooks cannot normally reach localhost;
- access from a phone or another computer requires additional networking that is not recommended as the first step.

### Option 2: Hosted private application

Hosting provides an HTTPS URL and continuous worker operation. A domain remains optional.

The existing architecture needs four runtime capabilities:

1. Next.js web compute;
2. PostgreSQL;
3. Redis;
4. a persistent BullMQ worker.

Netlify can host the Next.js web layer, and Supabase can host PostgreSQL. They do **not by themselves** provide the persistent Redis-backed BullMQ worker as implemented.

A normal Netlify Function is request-scoped and time-limited; a BullMQ worker is designed to maintain a persistent Redis connection and continuously consume jobs. Replacing the worker with Netlify Background Functions would be a new architectural adaptation, not a simple deployment setting. Do not make that change merely to avoid one worker host.

### Recommended production decision after the local preview

Choose one of these:

#### A. Fewest moving parts

- persistent Node host for both the web service and worker, as two processes/services;
- managed Redis on the same platform;
- Supabase Postgres;
- Dropbox;
- OpenAI API.

This does not require Netlify. The hosting platform supplies the HTTPS URL.

#### B. Reuse Netlify and Supabase

- Netlify: Next.js web application;
- Supabase: PostgreSQL;
- a separate persistent worker host: BullMQ worker;
- a managed Redis service reachable securely by both Netlify and the worker;
- Dropbox;
- OpenAI API.

This is viable but involves more platforms and duplicated secret configuration.

Do not choose between A and B until Codex completes the activation audit and the mock interface has been reviewed.

## Supabase-specific guidance

Supabase may replace only the PostgreSQL container in production. It does not replace Redis, BullMQ, or Dropbox.

When ready:

1. create a dedicated Supabase project;
2. retain the database password in a password manager;
3. obtain the connection strings from Supabase's **Connect** panel;
4. use a direct or session-pooler connection for migrations unless the repository explicitly supports migrations through transaction pooling;
5. use a serverless-appropriate pooled connection for Netlify runtime traffic only if the repository's database driver is configured for it;
6. never expose the database URL to the browser;
7. run the repository's Drizzle migrations once against the live database;
8. provision the first user afterward through the verified mechanism;
9. do not enable Supabase Auth or rewrite the application's existing auth merely because Supabase includes an auth product.

Supabase transaction pooling does not support prepared statements. The activation audit must confirm how the repository's Drizzle driver is configured before selecting the transaction-pooler URL.

## Netlify-specific guidance

Before deploying to Netlify:

1. push the repository to a **private** GitHub repository;
2. verify that `.env` is ignored and absent from Git history;
3. have Codex create or verify a `netlify.toml` appropriate to the monorepo and Next.js package;
4. connect the private GitHub repository in Netlify;
5. set the monorepo base/package directory and build command from the activation audit;
6. enter secrets in Netlify's environment-variable controls, never in GitHub files;
7. configure the web application to use the live Supabase and Redis endpoints;
8. deploy the worker separately;
9. register the generated Netlify HTTPS OAuth callback URI in Dropbox;
10. configure the public Dropbox webhook URI only after that route is live;
11. run database migrations as a controlled release/pre-deploy step rather than on every serverless request;
12. verify authentication before allowing the site URL to be shared.

Netlify will provide a `*.netlify.app` address. A custom domain is optional.

## Where every file and secret belongs

| Item | Correct location |
|---|---|
| Application source code | Local repository; later private GitHub |
| Three regex artifacts and calibration overlay | Existing versioned repository knowledge directory |
| Source corpus documents | Dropbox input folder |
| Generated syntheses | Dropbox output folder |
| Provenance manifests | Beside generated syntheses in Dropbox output |
| Local development secrets | Ignored repository-root `.env` |
| Production secrets | Netlify/worker-host secret controls |
| OpenAI API key | `OPENAI_API_KEY` server-side only |
| Dropbox app secret | Server-side secret storage only |
| Dropbox refresh tokens | Encrypted records in PostgreSQL, managed by the app |
| `AUTH_SECRET` | Local `.env` and production secret storage |
| `TOKEN_ENCRYPTION_KEY` | Local `.env` and matching production web/worker secret storage |
| PostgreSQL data | Local Docker volume or Supabase |
| Redis job state | Local Docker Redis or managed production Redis |
| OpenAI indexed copies/vector-store data | The dedicated OpenAI project managed by the app |

The OpenAI key is a line in an environment file or a hosting secret control. It is **not** a document that should be stored with the corpus.

## Safe GitHub preparation

Before any push, have Codex perform a redacted secret check. At minimum:

```bash
git status
git check-ignore .env
git ls-files .env .env.local
```

The final command should not list a secret-bearing file. Do not use commands that print the contents of `.env`.

Create the GitHub repository as private. Push only after verifying that the source tree contains no secrets. GitHub is for code and non-secret configuration templates such as `.env.example`, not live `.env` values.

## Common misunderstandings resolved

### “Is the app already live?”

No. No hosted URL was reported. It is compiled and tested source code awaiting activation.

### “Does it run in Terminal?”

The server and worker run from Terminal. The user interface runs in the browser.

### “Do I need a domain?”

No. Local mode uses `localhost`; hosted platforms provide a generated HTTPS domain.

### “Do I need Netlify and Supabase to see it?”

No. Docker plus the repository is enough for a local mock preview.

### “Can Netlify and Supabase host everything?”

Not without another Redis/worker service or a deliberate queue architecture change. The current BullMQ worker is persistent.

### “Do I need a new OpenAI key?”

Yes, because the earlier key was exposed in a conversation. Revoke it and create a dedicated replacement project key.

### “Should the key go into a text document?”

No. It belongs only in the ignored local `.env` or the hosted platform's server-side secret manager.

### “Should the corpus documents be moved into the repository?”

No. The repository already contains its ontology artifacts. Live corpus documents should live in the configured Dropbox input folder.

### “How do I become the first user?”

Use the mechanism verified from the repository's authentication code. The final report does not identify it, so Codex must inspect the actual implementation before executing the provisioning step.

## Immediate checklist

Do these next, in this exact order:

- [ ] Revoke the exposed OpenAI API key.
- [ ] Open Docker Desktop on the Mac.
- [ ] Open the repository folder in Codex.
- [ ] Paste the Phase 1 activation prompt.
- [ ] Open the local URL that Codex reports.
- [ ] Inspect Corpus, Chat, Synthesize, Runs, and Settings in mock mode.
- [ ] Paste the Phase 2 read-only activation-audit prompt.
- [ ] Confirm the exact first-user and Dropbox callback mechanisms.
- [ ] Create the dedicated replacement OpenAI project key.
- [ ] Create the scoped Dropbox App Folder application.
- [ ] Generate the repository-specified auth/encryption secrets.
- [ ] Switch to live mode locally.
- [ ] Provision the first user.
- [ ] Run one small live synchronization and synthesis.
- [ ] Only then decide whether to remain local or deploy.

## Authoritative setup references

- OpenAI API-key safety: https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety
- OpenAI project management and project keys: https://help.openai.com/en/articles/9186755-managing-your-work-in-the-api-platform-with-projects
- OpenAI production best practices: https://developers.openai.com/api/docs/guides/production-best-practices
- Dropbox OAuth, scopes, App Folder versus Full Dropbox, PKCE, and refresh tokens: https://developers.dropbox.com/oauth-guide
- Dropbox change detection and webhooks: https://developers.dropbox.com/detecting-changes-guide
- Next.js on Netlify: https://docs.netlify.com/build/frameworks/framework-setup-guides/nextjs/overview/
- Netlify monorepos: https://docs.netlify.com/build/configure-builds/monorepos/
- Netlify environment variables: https://docs.netlify.com/build/configure-builds/environment-variables/
- Supabase Postgres connections and pooler modes: https://supabase.com/docs/guides/database/connecting-to-postgres
- BullMQ production Redis/worker requirements: https://docs.bullmq.io/guide/going-to-production
