# Remediação da auditoria GitHub — 2026-12-09

## Escopo

A auditoria técnica consultou nove repositórios públicos atualmente visíveis na conexão GitHub e quatro snapshots de referência dentro de `kovian/migration/reference-projects/`. Esta contagem descreve o escopo acessível nesta conexão; não substitui o catálogo histórico de 13 repositórios nem prova que outros repositórios não existam.

A revisão incluiu árvores Git recursivas, manifests, workflows, arquivos de configuração, documentação e logs recentes do GitHub Actions. Não foi executado pentest dinâmico, não houve deploy e não houve rotação de credenciais.

## Correções concluídas em main

| Repositório | Alteração | Evidência |
|---|---|---|
| `portifolio` | Workflow automático de limpeza do histórico substituído por auditoria manual read-only, com `contents: read` e sem gatilho `push` | [PR #1](https://github.com/kovacsruan-stack/portifolio/pull/1) — merged |
| `projetos-google-studio` | Mesmo bloqueio do gatilho automático e remoção de permissão de escrita | [PR #5](https://github.com/kovacsruan-stack/projetos-google-studio/pull/5) — merged |

Os workflows `secure-history-rewrite.yml` foram mantidos separados, pois já exigiam execução manual e confirmação literal. Nenhuma branch ou tag foi reescrita.

## Correção em revisão

### KOVIAN

[PR #68](https://github.com/kovacsruan-stack/kovian/pull/68) foi mesclada em `main` após validação integral do CI. A alteração:

- Isolar o grupo de concorrência do workflow de validação para que ele não cancele o CI principal.
- Disparar validações quando `packages/`, `contracts/` ou `products/` forem alterados.
- Executar os testes nativos de `packages/kovian-domain`.
- Provisionar PostgreSQL 16 efêmero para a API e papéis Supabase compatíveis (`anon`, `authenticated`) somente no banco descartável do CI.

### Evidências atuais no commit da PR

- KOVIAN Control Plane CI: sucesso.
- KOVIAN Platform Validation: sucesso.
- Validate KOVIAN Control Plane: sucesso.
- Secret Scan: sucesso.
- Build/typecheck web: sucesso.
- Testes do pacote de domínio compartilhado: sucesso.
- Contratos e testes Python: sucesso.
- Containers web/API: sucesso após nova execução do job Docker. A primeira tentativa recebeu HTTP 429 do Maven Central; a segunda terminou com sucesso.
- Maven API + PostgreSQL 16: sucesso; migrations aplicadas e 191 testes executados sem falhas.

Resultado final: todos os jobs do workflow `Kovian Application CI`, além de control plane, platform validation, governance e secret scan, passaram no commit aprovado. O merge foi feito sem deploy de produção.

## Pendências abertas com evidência

| Projeto | Problema | Acompanhamento |
|---|---|---|
| Achados em 1 Min | `pnpm-lock.yaml` incompleto para `@playwright/test@1.63.0`; cache pnpm inicializado antes de pnpm estar disponível | [Issue #53](https://github.com/kovacsruan-stack/tiktok-shop-app/issues/53) |
| Rotina Mágica | Ausência de `package-lock.json`, impedindo `npm ci` e cache npm | [Issue #14](https://github.com/kovacsruan-stack/rotina-magica/issues/14) |
| Treinador Ruan Business | `public/assets/site.js` falha no Prettier; falta `.env.example` citado na documentação | [Issue #1](https://github.com/kovacsruan-stack/treinador-ruan-business/issues/1) |
| JARVIS | `package-lock.json` não contém dependências transitivas exigidas por `npm ci` | [Issue #1](https://github.com/kovacsruan-stack/jarvis/issues/1) |
| KOVIAN | Quatro ZIPs permanecem na árvore pública e precisam de quarentena, inspeção, rotação e limpeza histórica aprovada | [Issue #69](https://github.com/kovacsruan-stack/kovian/issues/69) |
| KOVIAN | Os quatro snapshots importados ainda não têm validação independente de build/test na raiz | [Issue #70](https://github.com/kovacsruan-stack/kovian/issues/70) |
| Portfólio | Branch protection e status checks obrigatórios ainda precisam ser confirmados manualmente | [Issue #3](https://github.com/kovacsruan-stack/portifolio/issues/3) |

## Arquivos ZIP públicos no KOVIAN

A árvore atual do repositório `kovian` contém:

- `kovian-fitness-main.zip`
- `kovian-finance-main.zip`
- `kovi-ai-main.zip`
- `kovian-google-studio-main.zip`

Os snapshots extraídos também existem em `migration/reference-projects/`, mas a equivalência completa dos arquivos ainda não foi comprovada. O conteúdo binário dos ZIPs não foi inspecionado nesta etapa; portanto, não afirmamos que cada arquivo contenha uma credencial ativa.

**Não remover os ZIPs nem reescrever o histórico antes de:**
1. Produzir backup criptografado em armazenamento privado, fora deste repositório público.
2. Inspecionar o conteúdo dos quatro arquivos com secret scan e revisão manual.
3. Revogar/rotacionar credenciais reais encontradas.
4. Comparar os snapshots extraídos e confirmar que não há perda de código.
5. Preparar a limpeza histórica em ação separada, com refs, rollback e coordenação de forks/clones.

Apagar arquivos apenas da branch atual não remove os blobs dos commits históricos.

## Limites e interpretação

- A API de branch protection/rulesets não foi acessível por esta conexão; exigência de PR, revisão obrigatória e bloqueio de force-push permanecem não confirmados.
- A inspeção da árvore atual não é uma auditoria forense de todos os objetos, branches, forks, releases, artifacts, caches e logs.
- A conclusão de um workflow não comprova homologação externa, configuração de produção, backup/restauração ou segurança operacional.
- Rotina Mágica continua bloqueado para produção com dados reais de crianças/famílias enquanto o armazenamento ativo for o JSON local.
- Treinador Ruan Business deve manter checkout e workers desabilitados até homologação externa.
- JARVIS deve manter a bridge local protegida por autenticação, política de execução e menor privilégio.

## Princípio de remediação

Mudanças são propostas em branches e pull requests, com evidências de CI. Lockfiles devem ser regenerados pelo gerenciador de pacotes correto e versionados; não substituir `npm ci`/`pnpm install --frozen-lockfile` por instalações não determinísticas apenas para tornar o pipeline verde.
