# Research basis and calibrated design decisions

This package separates the Owner's system-specific governance decision from general technical evidence. Research does not establish that one branded AI product is universally autonomous and another is not. The Owner has made the role decision for this system; the sources below support the control architecture used to implement it.

## Identity and least implicit trust

[NIST SP 800-207, Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) states that trust should not arise merely from location or ownership and that authentication and authorization precede access to a resource. Applied here:

- being installed in an IDE or appearing in a historical root list does not grant current custody or deployment authority;
- every root and child acts under current identity, scope, epoch, and work-order evidence;
- Cursor output must be independently admitted by a canonical root before it becomes consumable;
- provider credentials are granted to exact operational identities, not to a tool category.

This is why the package uses an explicit three-root map and a bounded hard-pen contract rather than relying on ambient tool presence.

## Idempotent referential messaging

The [CloudEvents core specification](https://github.com/cloudevents/spec/blob/main/cloudevents/spec.md) defines required event identifiers and says consumers may treat identical `source` + `id` events as duplicates. PEACH is not declared CloudEvents-compatible, but it adopts the relevant interoperable pattern:

- unique message ID;
- producer/sender identity;
- semantic idempotency key;
- typed message class;
- immutable subject pointer and digest;
- duplicate-safe receiver handling.

The PEACH envelope remains a reference, not an executable body. Transport acceptance does not imply semantic completion or custody.

## Netlify preview-to-production controls

[Netlify's deploy documentation](https://docs.netlify.com/deploy/deploy-overview/) distinguishes production, deploy-preview, branch-deploy, preview-server, and local development contexts. The [Netlify Git workflow documentation](https://docs.netlify.com/build/git-workflows/overview/) documents Deploy Previews and an option to enforce Git-based production deployments so CLI, API, or agent actions cannot directly publish to production.

The package therefore assigns:

- build and source ownership to C0;
- provider operation to G0;
- preview and live verification to A0;
- preview before production;
- exact release/readback binding;
- no credential or production role for Cursor merely by being an editor.

The executor must calibrate the exact enforcement method to the Owner's Netlify plan and current site configuration. The package does not claim a setting is enabled until a live readback proves it.

## Supabase migration and production discipline

[Supabase Deployment & Branching](https://supabase.com/docs/guides/deployment) supports development, preview/staging, and production separation and allows GitHub integration, CLI-based CI/CD, or Terraform. [Supabase Database Migrations](https://supabase.com/docs/guides/deployment/database-migrations) instructs teams to track schema changes in migrations and coordinate one remote deployment at a time rather than directly mutating remote schema. The [Supabase Production Checklist](https://supabase.com/docs/guides/deployment/going-into-prod) calls out row-level security, SSL/network restrictions, account MFA, load testing, backups/PITR, and production deployment controls.

The package therefore requires:

- versioned migrations in source;
- a single G0 production deployment lane;
- C0 ownership of migration source and application compatibility;
- A0 verification of RLS/security/live readbacks;
- explicit Data API grants where the application needs them, separately from RLS;
- preview/staging before production;
- no Cursor service-role key or direct remote schema mutation.

The August 2026 calibration also found relevant current changes: Supabase is rolling out [explicit Data API exposure for newly created tables](https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically), and supported `supabase-js` packages have [dropped Node.js 20 support](https://supabase.com/changelog/45715-deprecation-notice-dropping-support-for-node-js-20). Before the real cloud wave, the executor must identify platform-hosted versus self-hosted Supabase, check current CLI/library versions, verify explicit table grants plus RLS, and use a supported Node runtime. If the project is self-hosted, it must also account for the [2026 default API-gateway change from Kong to Envoy](https://supabase.com/changelog/48048-self-hosted-supabase-envoy-becomes-the-default-api-gateway-b). None of those live conditions is assumed from this work-order package.

## Three-root convergence

The 3-of-3 convergence rule is an Owner governance choice, not a claim derived from the above standards. Its engineering purpose is to make high-impact green depend on independent evidence from source/integration, external operations, and audit viewpoints. It is deliberately limited to gates classified `TRIAD_HIGH_IMPACT`; ordinary bounded tasks remain asynchronous within their assigned lane.

## Historical evidence

Immutable history plus an explicit successor tip is safer than rewriting past receipts because it preserves auditability and prevents a new governance rule from fabricating the prior state. The package accordingly treats Cursor-era artifacts as preserved history and removes only their current consumability.

## Software-only custody continuity

This successor does not reopen the hardware-wallet question. Existing software-only custody contracts remain in force, except that Cursor is removed as a required executor, destination, or credential holder. Any change to actual chain addresses or an on-chain multisig still follows the applicable Step 1/3/4 repeat law from the custody package.
