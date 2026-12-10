# Registro de falhas de CI e remediação

**Atualizado em:** 2026-12-09. Registro baseado nos logs de GitHub Actions consultados nesta revisão. Os resultados se referem aos SHAs dos PRs citados, não necessariamente ao HEAD atual de cada repositório.

| Projeto | Evidência observada | Causa identificada | Ação correta | Estado |
|---|---|---|---|---|
| Achados em 1 Min | [PR #56 CI](https://github.com/kovacsruan-stack/tiktok-shop-app/pull/56) | Setup Node tenta usar cache pnpm antes de pnpm estar no PATH; job de verificação também acusa entrada ausente para `@playwright/test@1.63.0` no `pnpm-lock.yaml` | Ajustar instalação do pnpm no workflow e regenerar/versionar lockfile com pnpm 10.30.3 em ambiente compatível; manter `--frozen-lockfile` | Pendente |
| Rotina Mágica | [PR #17 CI](https://github.com/kovacsruan-stack/rotina-magica/pull/17) | Workflow exige cache npm e não encontra `package-lock.json` | Gerar lockfile com npm na versão definida pelo projeto, revisar diff e manter `npm ci` | Pendente |
| Treinador Ruan Business | [PR #4 CI](https://github.com/kovacsruan-stack/treinador-ruan-business/pull/4) | `prettier --check` aponta `public/assets/site.js` como fora do padrão | Aplicar Prettier ao arquivo e revisar diff funcional antes de reexecutar pipeline | Pendente |
| JARVIS | [PR #3 CI](https://github.com/kovacsruan-stack/jarvis/pull/3) e [PR #4](https://github.com/kovacsruan-stack/jarvis/pull/4) | `npm ci` acusa `gcp-metadata@7.0.1`, `gaxios@7.3.1` e `google-logging-utils@1.2.0` ausentes do lockfile; teste de wake word teve amostra isolada de 57,5 ms contra 15 ms | Regenerar `package-lock.json` com npm e validar; PR #4 adiciona warm-up e mediana/p95 para reduzir jitter sem remover teste funcional | Lockfile pendente; PR de estabilidade em validação |

## Regras para remediar

1. Não trocar instalação congelada por instalação não determinística para deixar CI verde.
2. Regenerar lockfiles usando o package manager e a versão definidos pelo repositório.
3. Revisar mudanças transitivas, versões, licenças e advisories antes de aceitar lockfile atualizado.
4. Não remover testes ou ampliar limites sem justificativa técnica e evidência.
5. Reexecutar os workflows no SHA final e registrar o resultado.
6. Não mesclar PRs de documentação enquanto os checks obrigatórios aplicáveis estiverem falhando.

## Higiene da configuração GitHub

- Em 2026-12-09, a configuração do Dependabot foi ajustada para remover referências às labels `dependencies` e `ci`, que não existiam no repositório e geravam avisos nos PRs automáticos.
- Os formulários de issue foram adicionados sem depender de labels preexistentes; relatos de vulnerabilidade são direcionados à política `SECURITY.md` e não devem ser publicados com segredos ou dados pessoais.

## Limites

- Os logs acima foram obtidos em execuções de PR específicas.
- A causa pode mudar após alterações no branch principal ou nos workflows.
- Nenhum lockfile foi regenerado nesta etapa, pois a integração GitHub disponível não executa o package manager dentro de um checkout local.
