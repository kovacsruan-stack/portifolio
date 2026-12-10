# Security Policy

## Reporting a vulnerability

Do not publish exploitable vulnerabilities, credentials, personal information, production logs, or database exports in public issues.

Use GitHub's private vulnerability reporting / Security Advisories feature for this repository when available. Include the affected component, commit, impact, prerequisites, and a minimal reproduction using synthetic data.

## Secret handling

- Never commit API keys, access tokens, passwords, private keys, signing secrets, or production connection strings.
- Keep local credentials in environment variables or a dedicated secret manager.
- Keep only empty or clearly fake placeholders in environment example files.
- Treat any credential committed to Git as compromised. Revoke or rotate it even if the file is later removed.
- Do not include customer, student, child, financial, or other personal data in examples, fixtures, screenshots, or logs.
- Enable GitHub Secret Scanning and Push Protection when available, then verify their actual status in repository settings; this policy text does not mean the features are enabled.

## AI-assisted development

Treat model output, retrieved documents, prompts, and external tool results as untrusted input. Enforce authorization and confirmation in application code; never rely on model instructions as an access-control boundary.

## Dependency and workflow security

Dependabot is configured for monthly GitHub Actions dependency updates. Review every proposed version change and inspect upstream release notes before merging. Workflows should use least-privilege permissions, pin actions to immutable SHAs where practical, and avoid exposing secrets to untrusted pull-request code.

## Release readiness

A successful build or a public README does not establish production readiness. Review authentication, authorization, data isolation, dependencies, licenses, backups, logs, deployment configuration, and Git history before public release.
