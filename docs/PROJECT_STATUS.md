# Project Status

**Last portfolio review:** 2026-12-10. This is a documentation-level review based on repository READMEs, existing audit notes, and known CI results. It is not a fresh test execution or production certification.

This document separates **engineering implementation** from **integration, deployment, and operational readiness**. For detailed gates, see the [project review matrix](PORTFOLIO_REVIEW_MATRIX.md).

## Current project overview

| Project | Engineering focus | Current caveat / release gate |
|---|---|---|
| KOVI AI | LLM orchestration, tools, memory, RAG, telemetry, provider routing and domain federation | Revalidate authorization boundaries, provider integrations, current CI and deployed API before claiming production readiness |
| KOVIAN Fitness | Fitness management, Java/Spring, React, PostgreSQL, Redis, events, SSE and KOVI integration | Production database/Redis infrastructure and end-to-end integration need current verification |
| KOVIAN Finance | Financial domain modeling, persistence, reconciliation, idempotency, outbox and audit | Production data infrastructure and remaining frontend/product work are still evolving |
| KOVIAN | Multi-tenant operations platform, APIs, contracts and governance | Four ZIP archives were identified in the public repository audit; inspect contents, confirm extracted snapshot equivalence, and plan safe cleanup before publication claims |
| JARVIS | Local assistant, browser/bridge, WebSocket, voice, MCP and governed tool execution | CI has had a Python latency assertion failure and an out-of-sync Node lockfile; permissions and local process isolation require review |
| Rotina Mágica | Family routine experience, React/TypeScript, Express API and parental controls | JSON file adapter is a prototype; durable persistence, family isolation, backups and recovery are production gates |
| Achados em 1 Min | Creative content workflow, React/Vite, Node API, provider adapters and Playwright | CI has reported lockfile/provider validation failures; mock mode is not real generation and browser-local catalog is not multi-user persistence |
| Treinador Ruan Business | NestJS, Prisma, PostgreSQL, Stripe webhooks, WhatsApp and operational controls | CI format check reports `public/assets/site.js`; checkout is disabled by default and external integrations/worker require sandbox homologation |

## Evidence policy

Use the [evidence standard](PORTFOLIO_EVIDENCE_STANDARD.md) and attach a commit SHA, command/workflow, date, result, and limitations to important technical claims.

- **Implemented:** code exists and has been reviewed.
- **Locally tested:** relevant tests were executed locally on a known commit.
- **CI validated:** required workflow passed on the exact commit.
- **Integrated:** a real dependency contract was exercised in a controlled environment.
- **Deployed:** an environment was deployed and its current status checked.
- **Production-ready:** operational, security, privacy, monitoring, backup/restore, and support requirements were verified.

These labels are not interchangeable. A green CI run does not prove production readiness.

## Portfolio rule

Never describe a feature as production-ready only because its source code exists. When evidence is stale or unavailable, say so explicitly and revalidate before interviews, applications, or releases.
