# Publication readiness audit

Last reviewed: 2026-12-08

This document tracks the initial repository-structure and documentation review. It is not a certification that the complete Git history, every dependency, or every runtime environment is free of security issues.

## Current publication policy

- Do not change repository visibility until the full current-tree and Git-history review is complete.
- A README, a successful build, or a deployed URL does not establish production readiness.
- Never publish real customer, student, child, financial, or authentication data.
- Rotate any credential that may have been committed, even if the file is later removed.
- Keep private projects represented in the public portfolio through sanitized case studies.

## Repository inventory

| Repository | Current visibility at initial inventory | Initial review notes | Publication gate |
|---|---|---|---|
| `tiktok-shop-app` | Private | Environment example found; review provider configuration and frontend/server secret boundaries. | Pending full audit |
| `kovian-fitness` | Private | `src/main/resources/data-prod.sql` contains a hard-coded administrator identity and password hash, introduced in a dedicated bootstrap commit. It is not referenced by the checked-in application YAML, Dockerfile, or workflows; treat it as a manually invoked Render bootstrap until confirmed otherwise. | Blocked |
| `kovi-ai` | Private | Multiple environment examples; inspect provider keys, workspace isolation, tool authorization, and RAG data boundaries. | Pending full audit |
| `kovian-finance` | Public | Environment examples found. Review migrations, fixtures, logs, financial data handling, and upstream MIT attribution. | Public; ongoing review |
| `kovian` | Private | Backup script writes PostgreSQL custom dumps atomically with SHA-256 manifests; a separate script restores into a disposable PostgreSQL container and checks Flyway metadata. The script explicitly requires encrypted, access-controlled storage; confirm actual storage and restore drills. | Pending operational validation |
| `portifolio` | Public | Portfolio and recruiter documentation available. Private project links should point to public case studies rather than imply public source access. | Public |
| `rotina-magica` | Private | RLS is enabled on all 11 tables with service-role policies. The server also fails closed in production because the active store is still JSON even when Supabase credentials are present. Runtime tenant/family isolation, guardian authentication, retention/deletion, child media, and history still require validation. | Blocked pending privacy review |
| `projetos-google-studio` | Private | Shares 32 paths with `rotina-magica`, but only 2 file blobs are identical. Its tracked JSON snapshot (four family records, two child profiles, hashes, 12 expired session tokens) was removed from the current tree in commit `3f5b64eaa8f18603ac1b34044340012fca4dfd04`; history still contains it. The server is a local JSON prototype with demo seed accounts, not production persistence. | Blocked pending history cleanup and owner/deployment confirmation |
| `kovian-google-studio` | Private | Its 202 tracked paths are all present in `kovian`, with 168 identical file blobs; `kovian` is the 536-path superset and is the stronger canonical candidate. Confirm deployments before archiving the snapshot. | Candidate legacy snapshot |
| `Treinador_Ruan_IA` | Private | Review integration documentation, fixtures, and any student-related examples before publication. | Pending privacy review |
| `treinador-ruan-business` | Private | Contains an explicitly internal legal/compliance draft and WhatsApp/student feedback images in public assets. Require legal review, documented image/testimonial authorization, and anonymization before publication. Credential vault uses AES-256-GCM with HKDF and tenant/context AAD. | Blocked |
| `jarvis` | Private | Bridge defaults to loopback, validates Host/Origin, disables writes by default, and applies default-deny rules to external controllers. Still require full MCP inventory, command-execution tests, and audit/rollback verification. | Pending security review |
| `lili-personalizados` | Private | Static site. The inspected `script.js` builds WhatsApp links from a `WHATSAPP_NUMBER` runtime variable and contains no literal phone/email; still approve the deployed contact value, customer data, assets, image rights, and deployment configuration. | Pending final content review |

## Related repositories requiring comparison

- `rotina-magica` and `projetos-google-studio`
- `kovian` and `kovian-google-studio`

Do not merge, rename, or archive either pair based only on naming similarity. Compare commit history, file overlap, feature maturity, deployments, and the intended source of truth.

## Audit scope completed so far

- Repository inventory and initial visibility snapshot.
- Recursive file-tree review for all 13 repositories; all returned trees were complete (not truncated).
- Initial path-pattern scan for environment files, credentials-related filenames, database/dump files, backups, and likely private data.
- Review of selected README files and selected flagged files.
- Targeted review of auth, credential-vault, bridge-policy, Supabase persistence, and PostgreSQL backup/restore modules.
- Removal of the current-tree KOVIAN Fitness admin bootstrap identity and the old Rotina Mágica local database snapshot; both historical blobs still require Git-history cleanup.
- Bilingual project README documentation added.

## Audit scope still required

1. Scan current files for credential patterns and inspect all environment/configuration files.
2. Review Git history for secrets and sensitive data; removing a file from the latest commit does not erase prior exposure. This is still open for both the KOVIAN Fitness bootstrap and the old Rotina Mágica JSON snapshot.
3. Review dependencies, licenses, generated assets, binary files, and large files.
4. Review authentication, authorization, tenant/family isolation, uploads, logs, backups, and deployment settings.
5. Run the documented tests and builds where the environment permits.
6. Confirm each project owner-approved public description, screenshots, contact details, and demo URLs.
7. Re-check repository visibility immediately before any publication change.

## Required release gate

A repository can be considered for public release only after:
- no active secrets or personal/customer data remain in the current tree;
- Git history has been reviewed and any exposed credentials have been rotated;
- licenses and third-party assets have been checked;
- setup instructions work from a clean environment;
- tests and builds have been run or documented as unavailable;
- security and privacy limitations are clearly disclosed;
- the owner has reviewed the final public content.

No repository visibility was changed as part of this initial documentation and inventory pass.


## Audit update — 2026-12-08 (local date)

### Findings verified in source and Git metadata

- **KOVIAN Fitness — credential-bearing bootstrap:** `src/main/resources/data-prod.sql` contains a fixed administrator email and password hash. The file was introduced by commit `bba332d3bf212604e9d64ef40c4f78472ab3898b` (2026-09-16). The current `application.yaml`, Dockerfile, and inspected workflows did not reference it. In commit `3ff0a0d0469040c438aae36b942afe92d71eb220`, the file was removed and replaced by an interactive `psql` provisioning script plus documentation; the new script assigns `ADMIN` to an existing verified account and stores no password/hash. The original commit remains in Git history. Treat the old hash as exposed, reset the associated account credential if it was ever active, and scrub history before public release.
- **KOVIAN Fitness — CI regression:** two workflows on the prior head failed during Maven test compilation because test fixtures used obsolete constructors. The tests were adjusted in commit `25d5a56981d55c710250c0eb48590fdb13cabc48`, but the first correction supplied one excess null argument to two fixtures and CI caught it. Commit `dd1331ea3f9a7e86160cf402fcf05af0cfa5a0d4` corrected the arity. The workflows on commit `3ff0a0d0469040c438aae36b942afe92d71eb220` completed with failures after the constructor compilation issue was resolved. Tests now reach Flyway initialization but fail in `V189__align_professional_audit_columns_in_configured_schema.sql` with `column reference "table_name" is ambiguous`. The migration history shows a prior variable-rename fix in commit `0eac34996729bdb1ed08b8ffce226f31564803c5` was reverted by `acc85ee77ee653fe93b2a5f3821e87d7988a77d9` to restore an already-applied Flyway checksum. A fresh CI run then reproduced the ambiguity. The migration was corrected again in commits `8cebad14f472041808936b9a25d81f27b5d9fe14` and `e0d67cf1e8edc2133d8e11f73f67ae803e245875` by qualifying metadata columns and renaming the PL/pgSQL loop variable. This changes the migration checksum again. Before deploying to any environment where V189 may already be recorded as successful, inspect `flyway_schema_history`, verify the V189 DDL effects are already present, and run a controlled Flyway checksum repair; do not run `repair` blindly or apply the migration twice. CI for the corrected commit was still in progress at the time of this report update. The OWASP dependency job also failed at verification and has not produced a clean vulnerability report.
- **Rotina Mágica — children and family data:** the dedicated schema has 11 tables and all 11 have Row Level Security enabled. The visible policies are service-role policies. This is a sound server-side boundary, but it does not prove the production API's family scoping, privileged-key handling, guardian authorization, retention, deletion, or backup controls. Require runtime tests using anonymous/authenticated roles and cross-family access attempts.
- **JARVIS — local agent boundary:** the bridge defaults to `127.0.0.1`, validates request Host and browser Origin, requires an explicit write-mode switch for writes, and applies default-deny rules to external controllers. Credentials are intended to be read from Windows Credential Manager/process memory rather than committed files. Full MCP server inventory, command policy tests, and local-network threat testing remain release gates.
- **Treinador Ruan Business — private content:** the legal/compliance document is explicitly marked internal draft. The repository also contains WhatsApp/student-feedback images under public assets. Do not publish these until each person’s authorization is confirmed and identifying details are removed. The inspected credential vault uses AES-256-GCM, HKDF-derived keys, and tenant/context-bound additional authenticated data.
- **TikTok Shop App — token storage:** provider credentials are encrypted server-side with AES-256-GCM and a server-only key. The frontend access token is stored in `localStorage`; review whether it is a long-lived bearer credential and prefer a short-lived token with an HttpOnly, Secure, SameSite cookie or equivalent hardened session design to reduce XSS token theft impact.
- **KOVI AI and KOVIAN Finance — authentication baseline:** inspected auth modules use Argon2-backed password hashing and HS256 access tokens with a minimum 32-character JWT secret and a 30-minute lifetime. Rate limiting, account lifecycle, role assignment, tenant boundaries, and revocation still need broader endpoint-level testing.
- **KOVIAN repository lineage:** `kovian-google-studio` is a strict subset of `kovian` by path: 202 paths are shared, and 168 file blobs are identical; `kovian` contains 536 paths. Treat `kovian` as the canonical candidate and the smaller repository as a historical snapshot, subject to deployment confirmation.
- **Rotina Mágica repository lineage:** `projetos-google-studio` and `rotina-magica` share 32 paths but only 2 identical file blobs. They are divergent implementations. The former's tracked `data/rotina-magica-db.json` contained four family records, two child profiles, password/PIN hashes, and 12 expired session tokens. It was removed from the current tree in commit `3f5b64eaa8f18603ac1b34044340012fca4dfd04`; `.gitignore` now excludes local JSON data and the README clarifies that the current JSON store is a prototype, not a production database. The local store also seeds sample accounts, so this repository must not be deployed with that store. The historical blob remains in Git history, so history cleanup is still required before public release. Do not merge or archive until the active deployment and intended source of truth are confirmed.
- **Lili Personalizados:** the static site includes WhatsApp references and contact-like strings. Automated pattern counts are not enough to distinguish real contact details from ordinary numeric content; manually approve the exact public phone, email, and image assets before making the source public.

### Scope and confidence limits

This is a targeted source review, not a complete secret-scanning certification. GitHub code search did not return an indexed result set for the private repository searches, so zero search results must not be interpreted as proof that all repositories are secret-free. The review covered selected sensitive files, complete recursive path inventories for the inspected repositories, selected commit metadata, and the KOVIAN Fitness CI logs. It did not execute every project locally, inspect every historical blob, enumerate external hosting dashboard commands, or validate every runtime deployment.

### Remaining release work

1. Retire or replace the KOVIAN Fitness hard-coded admin bootstrap; reset the account credential if active and plan a history cleanup before any public release.
2. Complete a full secret scan over current trees and Git history for all 13 repositories; inspect binaries, screenshots, backups, generated data, and fixtures.
3. Verify the KOVIAN Fitness V189 fix in CI. Before deployment, inspect `flyway_schema_history` in each database, verify the DDL effects, and coordinate a controlled checksum repair only where V189 was already applied; then deploy and rerun both workflows. The test constructor fixes are in `25d5a56` and `dd1331e`; they are not yet a passing build.
4. Run each repository's documented type-check, test, build, dependency/license scan, and runtime smoke tests where supported.
5. Review student/child data, WhatsApp images, consent evidence, contact details, and all legal/privacy content with the appropriate owner.
6. Confirm the canonical repository and deployment for each related pair before merging, archiving, or renaming.
7. Keep all 11 currently private repositories private until their individual release gates pass; do not change visibility as part of this audit.


## Follow-up update — 2026-12-09

- **KOVIAN Fitness V189:** fixed the PL/pgSQL variable/column ambiguity by using explicit metadata aliases and a distinct `target_table_name` loop variable. Commits: `8cebad14` and `e0d67cf1`. Because V189 had previously been reverted specifically to preserve an applied Flyway checksum, this edit must be treated as a migration-checksum change. Before deploying, inspect every target database's `flyway_schema_history` and verify the V189 schema effects; perform a controlled Flyway checksum repair only for environments where V189 is already marked successful. Never run `flyway repair` without confirming the schema state. CI runs triggered by `e0d67cf1` were pending when this note was written.
- **Rotina Mágica production boundary:** its current `server/supabase-client.ts` explicitly refuses startup in `NODE_ENV=production`, even when Supabase credentials exist, because `JsonDbStore` is still the active store. Updated the Portuguese and English READMEs to state that local JSON persistence is a single-instance development/test prototype and that production use is blocked until a real durable adapter and family-level authorization are implemented and tested.


## CI and quality audit update — 2026-12-09

### Verified fixes and current pipeline state

- **KOVIAN Fitness — test and migration work:** the V189 metadata ambiguity was fixed in commits `8cebad14` and `e0d67cf1`. CI then advanced into 452 tests and exposed stale test fixtures plus a shared business-unit trigger that accessed table-specific columns on unrelated tables and ran after integrity guards. Commit `e168ff29` added a follow-up migration, test fixtures for required dates/timestamps and tenant scope, and unique exercise search criteria. The first run caught a duplicate Flyway version because V190 already exists; the new migration was renamed to V191 in commit `0f0c2b8b`. A new CI run was queued at that point; no passing result is confirmed yet.
- **KOVIAN Fitness — Flyway checksum caution:** V189 was previously reverted in September specifically to restore a checksum already recorded by at least one environment. The current V189 content changes that checksum again. Before deploying, inspect `flyway_schema_history` and verify the V189 schema effects in each target database; only then coordinate a controlled checksum repair where the old version is already marked successful. Do not run Flyway repair blindly.
- **JARVIS — Python CI:** the workflow previously installed only pytest/ruff despite tests importing declared runtime packages. Commit `ca216368` now installs `requirements-core.txt` and `requirements-voice.txt`. That run collected and executed 280 tests but exposed four Piper tests blocked by an unconditional on-disk model check and one file-search test coupled to the runner's user profile. Commit `db8df213` removes the redundant pre-check so injected voice loaders can be tested, and gives the file-search test its own temporary fixture. The next CI run was queued/in progress; Node CI still fails because `package-lock.json` is missing `gcp-metadata@7.0.1`, `gaxios@7.3.1`, and `google-logging-utils@1.2.0`.
- **KOVI AI:** its environment-file check incorrectly rejected the tracked sanitized `.env.ecosystem.example`; commit `d855a46e` now permits both `.env.example` and `.env.*.example` while continuing to reject real environment files. The dependency audit still fails at high severity; the report artifact could not be uploaded because the GitHub Actions artifact quota was exhausted. No clean post-fix pipeline result is confirmed.
- **KOVIAN control-plane snapshot (`kovian-google-studio`):** the registry assertions were changed in commit `abc1d6fb` to validate stable project IDs rather than GitHub URL strings that are not fields in the registry. The next run still fails because `scripts/validate_registry.rb` is absent; the platform-validation workflow also points to a missing `dev` working directory. This reinforces its status as a legacy snapshot candidate, not a release-ready canonical repository.
- **TikTok Shop App:** CI still fails at dependency installation because `pnpm-lock.yaml` has an importer entry for `@playwright/test@1.63.0` but lacks the corresponding package/snapshot lock entries. Do not bypass frozen-lockfile installation; regenerate and commit the lockfile with pnpm before release.
- **Rotina Mágica:** CI cannot start dependency installation because the repository has no npm lockfile while the workflow uses `npm ci` and setup-node npm caching. Generate and commit a lockfile from a trusted Node/npm environment; do not replace `npm ci` with an unpinned install merely to make CI green. Its README now accurately states that JSON persistence is a single-instance prototype and production startup is blocked until a durable adapter and family isolation are implemented.
- **Treinador Ruan Business:** CI reaches formatting and fails only on `public/assets/site.js` under the existing Prettier check. The internal legal draft and student feedback images remain publication blockers.
- **Healthy signals:** the canonical `kovian` repository's latest Platform Validation and Control Plane CI runs passed. `kovian-finance` had a successful Maven workflow on 2026-12-06, though a separate workflow failed. `Treinador_Ruan_IA` has successful historical CI runs on `feat/core-domain-foundation`; this does not certify its current `main` branch.

### Current release posture

No repository visibility was changed. The 11 private repositories remain private. The two already-public repositories (`portifolio` and `kovian-finance`) still require their own final content, history, dependency/license, and build reviews. No project with a known data-history exposure or failing release-critical CI should be promoted to public visibility.
