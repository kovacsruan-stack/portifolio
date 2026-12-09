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
| `kovian-fitness` | Private | `src/main/resources/data-prod.sql` contains an email address and password hash. Remove/sanitize the real bootstrap identity, inspect history, and rotate credentials if they were ever active. | Blocked |
| `kovi-ai` | Private | Multiple environment examples; inspect provider keys, workspace isolation, tool authorization, and RAG data boundaries. | Pending full audit |
| `kovian-finance` | Public | Environment examples found. Review migrations, fixtures, logs, financial data handling, and upstream MIT attribution. | Public; ongoing review |
| `kovian` | Private | Backup scripts and operational backup tests found. Verify that backups are encrypted, excluded from Git, and contain no production data. | Pending full audit |
| `portifolio` | Public | Portfolio and recruiter documentation available. Private project links should point to public case studies rather than imply public source access. | Public |
| `rotina-magica` | Private | Product handles children's data. Review guardian authentication, family isolation, data retention/deletion, media, and history. | Blocked pending privacy review |
| `projetos-google-studio` | Private | Appears related to Rotina Mágica. Compare code, history, and purpose before merging or archiving. | Pending comparison |
| `kovian-google-studio` | Private | Appears related to KOVIAN. Compare code, history, and purpose before merging or archiving. | Pending comparison |
| `Treinador_Ruan_IA` | Private | Review integration documentation, fixtures, and any student-related examples before publication. | Pending privacy review |
| `treinador-ruan-business` | Private | Contains an explicitly internal legal/compliance draft. Do not publish without legal review and owner approval. Review contact, payment, webhook, and support data. | Blocked |
| `jarvis` | Private | Local credential adapter references Windows Credential Manager and a shared environment file. Review bridge permissions, allowed tools, command execution, and network exposure. | Pending security review |
| `lili-personalizados` | Private | Static site. Review approved business contact details, customer data, assets, image rights, and deployment configuration. | Pending final content review |

## Related repositories requiring comparison

- `rotina-magica` and `projetos-google-studio`
- `kovian` and `kovian-google-studio`

Do not merge, rename, or archive either pair based only on naming similarity. Compare commit history, file overlap, feature maturity, deployments, and the intended source of truth.

## Audit scope completed so far

- Repository inventory and initial visibility snapshot.
- Recursive file-tree review for all 13 repositories; all returned trees were complete (not truncated).
- Initial path-pattern scan for environment files, credentials-related filenames, database/dump files, backups, and likely private data.
- Review of selected README files and selected flagged files.
- Bilingual project README documentation added.

## Audit scope still required

1. Scan current files for credential patterns and inspect all environment/configuration files.
2. Review Git history for secrets and sensitive data; removing a file from the latest commit does not erase prior exposure.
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
