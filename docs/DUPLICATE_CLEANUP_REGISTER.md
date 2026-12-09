# Registro de duplicatas e decisões de limpeza

Atualizado em 2026-12-09. Este registro separa duplicação binária de duplicação semântica e acompanha decisões por caminho. Hash de blob idêntico confirma bytes iguais no commit consultado, mas não prova que o arquivo seja dispensável em runtime.

## Resumo

- Grupos com blobs idênticos confirmados nesta rodada: 6 repositórios.
- Arquivos removidos nesta rodada: nenhum.
- Limpeza de configuração sem mudança funcional: 1 regra repetida de `.gitignore` removida em `kovian`.
- Motivo para preservar os demais: ainda é necessário provar que não há consumidores em runtime, deploy, manifestos, imports ou processos de publicação.

## Registro por repositório

### KOVIAN — `kovian`

| Caminhos com conteúdo idêntico | Hash | Decisão |
|---|---|---|
| `public/kovian-logo.jpg`, `public/logo.jpg`, `src/assets/kovian-logo.jpg` | `3 caminhos / mesmo blob` | **Limpeza aplicada:** removidos `public/logo.jpg` e `src/assets/kovian-logo.jpg` após varredura de referências em código, estilos, entrypoints, service worker, manifest e READMEs. Mantido `public/kovian-logo.jpg`, referenciado por `index.html` e `src/components/KovianLogo.tsx`. CI pós-remoção aprovado: [KOVIAN Platform Validation #1209](https://github.com/kovacsruan-stack/kovian/actions/runs/48314075234) concluiu com sucesso, incluindo build de produção e testes. |

A pasta `apps/web/` contém `package.json` com scripts e dependências iguais aos da raiz, mas o entrypoint Vite observado está na raiz (`index.html`, `src/main.tsx`, `vite.config.ts`). Não apagar o pacote de `apps/web/` sem verificar CI, Docker, deploy e instruções operacionais.

### KOVI AI — `kovi-ai`

| Caminhos | Decisão |
|---|---|
| `app/app/assets` e `public/app/assets` — bundles JS/CSS hashados idênticos | Preservar. `frontend/vite.config.ts` define `../public/app` como destino de build, e `public/app/index.html` aponta para `/app/assets`. A pasta `app/app` pode ser espelho de publicação ou artefato de deploy; consumidores não foram mapeados. |
| `frontend/public/icon.svg` e `public/app/icon.svg` | Preservar até verificar o build e o deploy da aplicação embutida. |
| `frontend/public/locales/{en,pt-BR}/common.json` e `public/app/locales/{en,pt-BR}/common.json` | Preservar: podem ser cópias de origem e distribuição. |
| `artifacts/typecheck-*.txt` | Candidato a consolidar, mas manter como evidência até verificar referências em CI, handoff e relatórios. |

### KOVIAN Finance — `kovian-finance`

| Caminhos | Decisão |
|---|---|
| `frontend/public/kovian-finance-icon.svg`, `src/main/resources/static/app/icon.svg`, `src/main/resources/static/app/kovian-finance-icon.svg` | Preservar até mapear manifestos PWA, HTML e distribuição do backend. |
| `src/main/resources/static/app/assets/index-BjOhlub7.js` e `index-PccrkwVH.js` | Conteúdo idêntico entre nomes hashados diferentes. Não remover: bundles podem ser referenciados por HTML/manifestos ou representar snapshots de release. Verificar HTML e pipeline de publicação. |

### KOVIAN Fitness — `kovian-fitness`

| Caminhos | Decisão |
|---|---|
| `frontend/public/locales/{en,pt-BR}/*.json` e `frontend/src/locales/{en,pt-BR}/*.json` — 28 pares | Preservar até conferir a inicialização i18n e o backend HTTP. Public pode ser servido em runtime enquanto src pode ser importado em testes ou bundles. |
| `frontend/public/kovian-fitness-logo.svg` e `frontend/public/team-rk-logo.svg` | Mesmo blob, nomes com significado de marca diferente. Não remover sem confirmar todos os usos e o propósito de cada marca. |
| `frontend/public/kovian-icon.svg`, `pwa-192.svg`, `pwa-512.svg`, `src/main/resources/static/app/icon.svg` | Mesmo blob, mas nomes e localizações indicam diferentes usos de PWA/servidor. Preservar até validar manifestos e deploy. |

### KOVIAN Google Studio — `kovian-google-studio`

| Caminhos | Decisão |
|---|---|
| `package.json` e `apps/web/package.json` | Conteúdo idêntico. Preservar: cada diretório pode ser um contexto de execução independente; verificar workflows e comandos antes de consolidar. |
| `vite.config.ts` e `apps/web/vite.config.ts` | Conteúdo idêntico. Preservar até entender o workspace e o diretório usado no deploy. |

### Treinador Ruan Business — `treinador-ruan-business`

| Caminhos | Decisão |
|---|---|
| `public/assets/ruan-hero-arms-crossed.png` e `public/assets/ruan-portrait.png` | Mesmo blob com nomes diferentes. Preservar até mapear referências nos templates, CSS, páginas e conteúdo externo. A escolha do nome canônico deve considerar o uso semântico. |

## Repositórios sem duplicatas binárias confirmadas nesta comparação

- `rotina-magica`: nenhum grupo de blobs idênticos na árvore principal consultada.
- `projetos-google-studio`: nenhum grupo de blobs idênticos na árvore principal consultada.
- Os demais repositórios não foram considerados livres de duplicação semântica; apenas não tiveram grupos binários reportados nesta rodada.

## Regras para fechar um item

Um grupo só pode ser removido quando houver evidência de todos os itens:

1. Busca de referências em todo o repositório (código, HTML, CSS, JSON, Markdown, manifests e scripts).
2. Inspeção dos workflows, Dockerfiles, configuração de hospedagem e comandos de build.
3. Escolha de caminho canônico e atualização de todos os consumidores.
4. Build e testes aplicáveis executados com sucesso.
5. Diff final revisado, com rollback simples.
6. Registro dos caminhos removidos, commit e evidências.

Busca vazia em índice de código não comprova ausência de uso. Arquivos com hashes diferentes podem ter conteúdo funcionalmente equivalente; exigem revisão semântica separada.

## Alterações confirmadas

- `kovian/.gitignore`: removida uma segunda ocorrência idêntica da regra `apps/web/.vite/`. A regra continua presente uma vez, portanto o comportamento de ignore não foi alterado.


## Atualização de execução — KOVIAN

Em 2026-12-09 foram removidos dois arquivos JPG duplicados e sem consumidores textuais identificados: `public/logo.jpg` e `src/assets/kovian-logo.jpg`. O arquivo canônico `public/kovian-logo.jpg` permanece e é referenciado pelo HTML e componente React. Commits de remoção: `e6fe082273b1a4c3a46fd74ca36df009da12724b` e `54e121c73d272518346888b85328e89fd170cb04`. O build/teste de CI deve ser consultado antes de marcar a limpeza como validada em runtime.

## Rastreamento técnico adicional — 2026-12-09

A inspeção dos consumidores permitiu classificar melhor alguns grupos:

- **KOVIAN Fitness — traduções:** `frontend/public/locales` é carregado pelo i18next HTTP backend em runtime; `frontend/src/locales` é lido por `frontend/src/test/locale-consistency.test.ts`. Ambos têm consumidores distintos. Preservar.
- **KOVIAN Finance — ícones:** frontend e backend possuem entrypoints e pipelines de publicação distintos (Netlify/Vercel e Spring Boot). Preservar as cópias em seus contextos.
- **KOVIAN Finance — bundles:** o HTML atual referencia `index-DAACrcoz.js`, não os dois bundles antigos idênticos. Mesmo assim, o service worker mantém cache runtime de recursos same-origin; preservar os bundles antigos até definir janela de expiração e compatibilidade offline.
- **KOVI AI — distribuição:** `frontend/vite.config.ts` gera para `../public/app` fora de Vercel e `public/app/index.html` referencia `/app/assets`. A cópia paralela em `app/app` ainda pode servir a uma publicação anterior ou pipeline não mapeado. Preservar.
- **KOVIAN Google Studio — configs:** há entrypoint raiz e workspace `apps/web`; sem provar os diretórios de trabalho de todos os pipelines, manter as duas configurações.

Os registros por repositório foram atualizados com esses achados. A limpeza física comprovada nesta rodada permanece limitada aos dois logos redundantes do KOVIAN, com CI aprovado.

## Segunda limpeza física — Treinador Ruan Business

`public/assets/ruan-hero-arms-crossed.png` e `public/assets/ruan-portrait.png` tinham o mesmo blob. Foram inspecionados os HTMLs públicos, CSS, JavaScript, páginas administrativas e páginas legais; nenhum consumidor para o nome `ruan-hero-arms-crossed.png` foi encontrado. O site usa outros assets para a área hero. Removido `public/assets/ruan-hero-arms-crossed.png`; mantido `public/assets/ruan-portrait.png` como cópia canônica disponível. Commit de remoção: `7ad4b3bfc70e52fb8bed3aa8101fa7f3afbb84df`. CI pós-remoção bloqueado no `format:check`; lint, testes e build foram ignorados. O mesmo estágio já falhava antes da remoção em [run anterior](https://github.com/kovacsruan-stack/treinador-ruan-business/actions/runs/48304758146), portanto é um bloqueio preexistente. A validação completa de runtime continua pendente.
