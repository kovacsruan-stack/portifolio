# Auditoria de organização dos 13 repositórios — 2026-12-09

> Este relatório substitui contagens antigas não recalculadas. Os números são da árvore recursiva da branch main, coletada em 2026-12-09; representam arquivos e diretórios versionados, não objetos do histórico Git.

## Resumo executivo

- 13 repositórios inventariados; todas as árvores retornaram completas, sem truncamento.
- 4.561 arquivos, 963 diretórios e 527 documentos em docs/ versionados no conjunto.
- 84 grupos de blobs idênticos foram identificados em seis repositórios; seis arquivos temporários/relatórios redundantes já foram removidos com validação.
- Os 13 repositórios possuem três READMEs de entrada (principal, PT-BR e EN).
- Todos possuem índice documental em docs/README.md.
- Nove repositórios receberam AGENTS.md específico nesta etapa; os outros quatro já tinham instruções.
- Nenhum diretório de código foi movido nesta etapa. Remoções dependem de rastreamento de referências em runtime, build, testes e deploy.

## Inventário atual

| Repositório | Arquivos | Diretórios | Docs | Estrutura principal |
|---|---:|---:|---:|---|
| portifolio | 37 | 8 | 24 | docs/, projects/, .github/ |
| kovian-fitness | 1.771 | 314 | 79 | src/, backend/, frontend/, config/, docker/, scripts/ |
| kovi-ai | 545 | 100 | 88 | app/, artifacts/, backend/, frontend/, src/, supabase/, tests/ |
| kovian-finance | 447 | 189 | 45 | backend/, frontend/, kovian-gestao/, src/, docs/ |
| kovian | 437 | 99 | 76 | apps/, packages/, products/, runtime/, integrations/, contracts/, tests/ |
| rotina-magica | 94 | 22 | 2 | src/, server/, public/, scripts/, data/, tts-kokoro/ |
| treinador-ruan-business | 364 | 105 | 54 | src/, prisma/, public/, infra/, scripts/, test/ |
| jarvis | 354 | 61 | 41 | core/, bridge/, desktop/, src/, test/, config/ |
| tiktok-shop-app | 239 | 18 | 36 | src/, server/, api/, public/, tests/, e2e/, scripts/ |
| kovian-google-studio | 178 | 27 | 54 | apps/, products/, integrations/, contracts/, tests/, docs/ |
| projetos-google-studio | 41 | 15 | 2 | src/, server/, db/, data/, .aistudio/ |
| Treinador_Ruan_IA | 32 | 3 | 24 | Documentação e configuração mínima |
| lili-personalizados | 22 | 2 | 2 | Site estático |

## Instruções adicionadas

Nove repositórios receberam AGENTS.md na raiz:
- kovian
- portifolio
- rotina-magica
- projetos-google-studio
- kovian-google-studio
- Treinador_Ruan_IA
- treinador-ruan-business
- jarvis
- lili-personalizados

Os índices de documentação dos 13 projetos foram conectados às instruções AGENTS.md existentes ou recém-criadas.

## Duplicatas binárias identificadas

A auditoria comparou hashes Git dos blobs. Hash idêntico prova conteúdo idêntico, mas não prova que um caminho seja dispensável.

| Repositório | Grupo de arquivos idênticos | Interpretação | Decisão |
|---|---|---|---|
| kovian-fitness | frontend/public/locales/{en,pt-BR}/*.json e frontend/src/locales/{en,pt-BR}/*.json | Traduções podem atender runtime ou estratégias de carregamento diferentes | Preservar até rastrear imports e configuração i18n |
| kovian-fitness | SVGs de ícone/PWA em public e recursos estáticos Java | Podem ser consumidos por PWA, frontend e backend | Preservar até validar manifests e referências |
| kovi-ai | app/app/* e public/app/assets/* | Bundles de distribuição espelhados | Não remover sem identificar deploy e origem do build |
| kovi-ai | artifacts/typecheck-*.txt | Relatórios de validação repetidos | Candidato a consolidação após verificar CI e handoff |
| kovi-ai | ícones em frontend/public e public/app | Possíveis aplicações distintas | Preservar até mapear cada aplicação |
| kovian-finance | ícones no frontend e recursos estáticos do backend | Podem servir a shells distintos | Preservar até mapear HTML e manifests |
| kovian | kovian-logo.jpg e logo.jpg em public/src/assets | Duplicação de branding | Candidato a unificar após rastrear referências |
| rotina-magica | mídia em .aistudio/.tempmediaStorage e asset público | Cópia temporária do AI Studio | Candidato a limpeza, mas verificar estado de sessão |
| kovian-google-studio | package.json e vite.config.ts na raiz e em apps/web | Configurações idênticas em dois níveis | Preservar até entender workspace e deploy |
| treinador-ruan-business | ruan-hero-arms-crossed.png e ruan-portrait.png | Mesma imagem com nomes distintos | Candidato a alias/unificação após mapear referências |

### Limpeza aplicada

Nenhum desses grupos foi apagado nesta etapa. As referências não puderam ser comprovadas de forma abrangente pela inspeção da árvore e busca disponível. Remover apenas por hash seria arriscado.

A duplicidade histórica README.md/readme.md do KOVIAN Fitness já foi tratada anteriormente: o conteúdo legado foi preservado em docs/archive e a cópia em minúsculas foi removida da raiz.

## Limpeza efetivamente aplicada — 2026-12-09

- KOVI AI: removidos três relatórios de typecheck byte a byte idênticos; mantidos artifacts/typecheck-current.txt e artifacts/typecheck-pass7.txt como cópias canônicas. Busca por referências textuais aos nomes removidos não encontrou consumidores.
- KOVIAN: removidas duas cópias temporárias de mídia em .aistudio/.../.tempmediaStorage, mantendo os assets públicos idênticos; adicionado padrão **/.tempmediaStorage/ ao .gitignore.
- Rotina Mágica: removida uma cópia temporária de mídia em .aistudio/.../.tempmediaStorage, mantendo o asset público; adicionado padrão **/.tempmediaStorage/ ao .gitignore.
- Total removido nesta etapa: seis arquivos duplicados. A árvore foi reconsultada após as alterações; os números do inventário acima refletem a árvore atual.
- Os bundles de distribuição, traduções, configurações de workspace e imagens de marca ainda permanecem preservados porque seus consumidores não foram mapeados de forma suficiente.

## Decisões entre repositórios

1. kovian e kovian-google-studio não devem ser fundidos por semelhança de nome. O primeiro contém aplicação e componentes; o segundo mantém especificações, contratos e registros do ecossistema.
2. rotina-magica e projetos-google-studio são repositórios separados com históricos e estados próprios. Comparar funcionalidades, persistência, autenticação, migrations e deploy antes de consolidar.
3. Treinador_Ruan_IA é uma base de especificação; treinador-ruan-business é a aplicação operacional.
4. portifolio é o catálogo central; não copiar os diretórios de código dos produtos para ele.

## Próxima rodada de redução de duplicatas

1. Gerar mapa de referências para cada arquivo candidato: imports, HTML, CSS, manifests, scripts, CI, Docker e deploy.
2. Identificar caminho canônico por aplicação e ambiente.
3. Atualizar referências em um único commit lógico.
4. Executar testes, lint, build e smoke tests aplicáveis.
5. Remover apenas caminhos comprovadamente sem consumidores.
6. Classificar relatórios temporários como artefatos de CI, evidências históricas ou arquivos regeneráveis.
7. Registrar caminho removido, evidência, commit e validações.

## Padrão de organização

- Código-fonte em diretórios de aplicação/domínio reconhecidos pela stack.
- Documentação em docs/, agrupada por tema quando o volume justificar.
- Decisões arquiteturais em ADRs; evidências de QA com data e ambiente.
- Testes próximos ao domínio ou na pasta adotada pelo projeto.
- Artefatos gerados fora do repositório quando reproduzíveis.
- Dados reais, exports, logs e segredos fora do Git.
- Não criar pastas vazias ou mover código apenas para uniformizar a árvore.

## Critérios de encerramento

- Todos os candidatos a duplicação têm decisão documentada.
- Links, imports, scripts, workflows e manifests estão válidos.
- Testes e builds relevantes possuem evidência.
- READMEs e status refletem o estado real.
- Riscos de privacidade e histórico foram revisados.
- Cada repositório tem caminho de entrada claro para recrutadores e colaboradores.

## Referências

- [Padrão de estrutura de repositórios](REPOSITORY_STRUCTURE_STANDARD.md)
- [Catálogo de repositórios](REPOSITORY_CATALOG.md)
- [Índice geral](README.md)
- [Instruções do portfólio](../AGENTS.md)

## Segunda rodada — mapas estruturais e limpeza de configuração

Em 2026-12-09 foram adicionados mapas de diretórios para cinco repositórios:

- [KOVIAN](https://github.com/kovacsruan-stack/kovian/blob/main/docs/REPOSITORY_MAP.md)
- [JARVIS](https://github.com/kovacsruan-stack/jarvis/blob/main/docs/REPOSITORY_MAP.md)
- [Treinador Ruan Business](https://github.com/kovacsruan-stack/treinador-ruan-business/blob/main/docs/REPOSITORY_MAP.md)
- [Rotina Mágica](https://github.com/kovacsruan-stack/rotina-magica/blob/main/docs/REPOSITORY_MAP.md)
- [Projetos Google AI Studio](https://github.com/kovacsruan-stack/projetos-google-studio/blob/main/docs/REPOSITORY_MAP.md)

Cada mapa descreve responsabilidades dos diretórios, pontos de entrada e riscos de movimentação. Os cinco índices `docs/README.md` foram atualizados para incluir os mapas.

### Limpeza efetivamente aplicada

- Em `kovian/.gitignore`, removida uma segunda ocorrência idêntica do bloco que ignorava `apps/web/.vite/`. A regra permanece uma vez; o comportamento de ignore não mudou.
- Nenhum asset, bundle, diretório de AI Studio, migration, código-fonte ou relatório de QA foi removido. Os grupos restantes exigem rastreamento de consumidores antes da remoção.

### Validação executada

- Árvores Git recursivas dos cinco repositórios consultadas sem truncamento.
- Links locais de `README.md`, `docs/README.md` e `docs/REPOSITORY_MAP.md` verificados nos cinco repositórios: **nenhum link local quebrado encontrado**.
- Não foram executados testes, lint ou builds; esta rodada alterou documentação e uma regra redundante do `.gitignore`.

### Próxima ação técnica

A próxima limpeza deve ser feita com busca de referências por conteúdo/caminho em cada candidato, seguida de validação por aplicação. A busca textual do GitHub não retornou resultados para alguns nomes de assets; resultado vazio não é evidência de ausência de uso. Portanto, esses arquivos permanecem preservados.

## Terceira rodada — registro detalhado de duplicatas

Em 2026-12-09 foram comparados os SHAs dos blobs das árvores recursivas de sete repositórios. Grupos idênticos foram encontrados em seis: `kovian`, `kovi-ai`, `kovian-finance`, `kovian-fitness`, `kovian-google-studio` e `treinador-ruan-business`. `rotina-magica` não apresentou grupo binário idêntico nesta comparação.

Foram criados registros específicos de decisão nos seis repositórios:
- [KOVIAN](https://github.com/kovacsruan-stack/kovian/blob/main/docs/DUPLICATE_CLEANUP.md)
- [KOVI AI](https://github.com/kovacsruan-stack/kovi-ai/blob/main/docs/DUPLICATE_CLEANUP.md)
- [KOVIAN Finance](https://github.com/kovacsruan-stack/kovian-finance/blob/main/docs/DUPLICATE_CLEANUP.md)
- [KOVIAN Fitness](https://github.com/kovacsruan-stack/kovian-fitness/blob/main/docs/DUPLICATE_CLEANUP.md)
- [KOVIAN Google Studio](https://github.com/kovacsruan-stack/kovian-google-studio/blob/main/docs/DUPLICATE_CLEANUP.md)
- [Treinador Ruan Business](https://github.com/kovacsruan-stack/treinador-ruan-business/blob/main/docs/DUPLICATE_CLEANUP.md)

O registro consolidado está em [DUPLICATE_CLEANUP_REGISTER.md](DUPLICATE_CLEANUP_REGISTER.md).

### Decisão de remoção

Nenhum arquivo binário foi apagado. As evidências atuais mostram duplicação de conteúdo, mas não demonstram ausência de consumidores. Exemplos: bundles do KOVI AI são gerados pelo Vite para `public/app`; logos e ícones são referenciados por HTML/React ou podem servir a manifests diferentes; locales do Fitness podem ser consumidos por caminhos de runtime distintos; manifests/configurações em workspaces podem ser necessários em pipelines independentes.

A busca de código não retornou resultados e foi tratada como inconclusiva, nunca como prova de ausência de uso. A remoção de arquivos sem essa prova poderia quebrar builds ou deploys. A única limpeza aplicada continua sendo a remoção de uma regra repetida de `.gitignore` no KOVIAN, sem alteração funcional.

### Próxima etapa técnica

Para avançar com remoções físicas, executar uma varredura local completa (ripgrep/AST para imports e referências textuais, inspeção de workflows/Docker/deploy e build/teste em ambiente de trabalho) nos seis repositórios. Após escolher o caminho canônico, atualizar referências, validar e remover somente os caminhos sem consumidores.

### Limpeza física validada — KOVIAN

A varredura de referências textuais em fontes React/TypeScript, CSS, entrypoints, service worker, manifest e READMEs não encontrou consumidores de `public/logo.jpg` ou `src/assets/kovian-logo.jpg`. Ambos tinham o mesmo blob de `public/kovian-logo.jpg`. Os dois caminhos redundantes foram removidos; o arquivo canônico permanece referenciado por `index.html` e `src/components/KovianLogo.tsx`.

A validação pós-remoção foi concluída com sucesso no [workflow KOVIAN Platform Validation #1209](https://github.com/kovacsruan-stack/kovian/actions/runs/48314075234), incluindo contratos, instalação, build de produção e testes de regressão. Detalhes em [DUPLICATE_CLEANUP.md](https://github.com/kovacsruan-stack/kovian/blob/main/docs/DUPLICATE_CLEANUP.md).

Outros grupos permanecem preservados até comprovação de ausência de consumidores, conforme o [registro consolidado](DUPLICATE_CLEANUP_REGISTER.md).

### Segunda limpeza física — Treinador Ruan Business

Foi removido `public/assets/ruan-hero-arms-crossed.png`, duplicata binária de `public/assets/ruan-portrait.png`, após inspeção dos HTMLs públicos, CSS, JavaScript e páginas administrativas/legais sem encontrar consumidores para o caminho removido. A cópia canônica `ruan-portrait.png` foi mantida. O CI pós-remoção está em execução: [workflow CI](https://github.com/kovacsruan-stack/treinador-ruan-business/actions/runs/48314736202). O registro detalhado está em [DUPLICATE_CLEANUP.md](https://github.com/kovacsruan-stack/treinador-ruan-business/blob/main/docs/DUPLICATE_CLEANUP.md).

**Status de CI do Treinador Ruan Business:** [run pós-remoção](https://github.com/kovacsruan-stack/treinador-ruan-business/actions/runs/48314736202) falhou no `format:check`, antes de lint/testes/build. O mesmo passo já falhava antes da alteração em [run 48304758146](https://github.com/kovacsruan-stack/treinador-ruan-business/actions/runs/48304758146); o bloqueio é preexistente. Não marcar a validação completa do repositório como aprovada.


## Quarta rodada — auditoria de artefatos, pipelines e qualidade de apresentação

### Treinador Ruan Business — correção de formatação

A inspeção dos logs identificou um único arquivo bloqueando o CI: `public/assets/site.js`. O Prettier apontou apenas esse arquivo; instalação, geração do Prisma Client, validação do schema e migrations PostgreSQL haviam passado.

Foram aplicados dois commits de formatação no arquivo:
- `d15ba1298dd28b5ae30c9ee9e979607d7f5316bd`
- `f53ec40235959bec4f99d176da36feb57f9db4e3`

O primeiro ajuste ainda não satisfez o Prettier. O segundo reorganizou a chamada do listener de FAQ; a validação completa do CI desse segundo commit deve ser consultada antes de marcar o repositório como aprovado. Nenhuma regra de qualidade foi desabilitada e nenhum teste foi removido.

### Rotina Mágica — artefato do AI Studio

O diretório `.aistudio/artifacts/brain/57def936-cc85-44f0-996e-51168a82a065/` contém um plano de implementação user-facing e seu arquivo de metadados. O plano registra requisitos de produto para loja da Lumi, cenários, efeitos sonoros e modelos de rotinas. Não é um cache descartável: é documentação de produto gerada no fluxo do AI Studio. Preservado.

### Projetos Google Studio — mídia temporária

O diretório `.aistudio/artifacts/brain/032d3e47-43df-4b54-abd3-c6ec3ffd4a6f/.tempmediaStorage/` contém três PNGs com nomes gerados automaticamente (aproximadamente 108–166 KB). A busca de código por cada nome não retornou referências textuais. Isso não comprova que as imagens não façam parte do estado recuperável do projeto no AI Studio. **Nenhum arquivo foi removido**; pendente inspeção visual e confirmação de que os artefatos podem ser regenerados sem perda.

### KOVI AI — bundles e relatórios typecheck

A configuração `frontend/vite.config.ts` define `outDir` como `../public/app` (ou `dist` no Vercel) e `emptyOutDir: false`. Os arquivos em `app/app/` e `public/app/assets/` incluem pares com SHA idêntico, indicando cópia de bundles, mas não foi comprovado qual processo mantém o diretório legado nem se clientes/hosts ainda o servem. Os relatórios `artifacts/typecheck-*.txt` têm conteúdos distintos e representam execuções históricas diferentes. **Todos permanecem preservados** até mapear hosts, caminhos de deploy, service workers e política de retenção.

O README do KOVI AI declara que GitHub Actions não está habilitado para esse projeto e orienta QA local. Essa restrição foi respeitada; nenhuma workflow foi criada ou disparada no KOVI AI.

### KOVIAN Google Studio — configurações raiz e workspace

Os pares `package.json` / `apps/web/package.json` e `vite.config.ts` / `apps/web/vite.config.ts` são idênticos. O workflow `kovian-apps.yml` executa build e testes a partir de `apps/web`, enquanto outros workflows validam o control plane na raiz. O workflow de aplicações também inclui API e imagens Docker em diretórios separados. A existência de contextos raiz e workspace é, portanto, intencional/possivelmente necessária; não consolidar nem remover configurações sem confirmar o deploy de produção e os comandos locais documentados.

### Decisões desta rodada

- Nenhuma mídia temporária ou bundle gerado foi apagado.
- Nenhum relatório histórico de typecheck foi apagado.
- Nenhuma configuração de workspace foi consolidada.
- Nenhum workflow foi adicionado ao KOVI AI.
- A reescrita do histórico sensível continua inativa.


## Quinta rodada — correção dos workflows e diagnóstico de CI

### Workflows de reescrita de histórico

Os três workflows de limpeza foram substituídos por versões YAML corrigidas e verificadas como workflows ativos no GitHub:
- `kovian-fitness`: commit `a3d7a09e53ed871ea55ce644d80ae0e6a2085e19`
- `projetos-google-studio`: commit `01a540aaf0f6e2ea0ec29ff4008111a88aee6672`
- `portifolio`: commit `810b9c09b7b2677ddb0df4ad5970b19c94e568d5`

A inspeção confirmou `workflow_dispatch` como único gatilho, sem `push`, uma única etapa de upload de backup e publicação de refs com `--atomic` e `--force-with-lease`. Os workflows permanecem manuais, com `execute=false` por padrão e confirmação literal. **Nenhum workflow de reescrita foi executado; nenhuma ref foi reescrita.**

### Treinador Ruan Business — status corrigido

O workflow [CI run 48329332151](https://github.com/kovacsruan-stack/treinador-ruan-business/actions/runs/48329332151), após os dois commits de formatação, voltou a apontar exclusivamente `public/assets/site.js` no Prettier. A tentativa de ajuste manual não resolveu o arquivo inteiro. Não marcar como aprovado; a correção exige executar o Prettier real no arquivo completo e enviar o resultado, sem relaxar o gate.

### KOVIAN Fitness — falhas reais de testes

A análise dos logs do [CI run 48314472486](https://github.com/kovacsruan-stack/kovian-fitness/actions/runs/48314472486) mostrou que não se trata apenas de falha de infraestrutura. A suíte executou 452 testes e terminou com **3 falhas e 6 erros**. Há fixtures de teste que violam novas constraints de banco:
- `ck_memberships_date_order`: fixture cria associação com término anterior ao início;
- `ck_notification_read_consistency`: fixture marca notificação como lida sem preencher `read_at`;
- `ck_payments_paid_at_consistency`: fixture de pagamento `PAID` não preenche `paid_at`.

Também há falhas de expectativa/consulta em `MembershipRepositoryTest` e `TrainingSessionRepositoryTest`. O próximo passo é alinhar fixtures e consultas às invariantes de domínio, não remover constraints de produção. O job de segurança falhou e precisa de leitura de seu diagnóstico específico; o job de upload de diagnósticos também encontrou limite de armazenamento de artifacts do GitHub Actions. Não declarar CI aprovado.

### KOVI AI, AI Studio e workspaces

- KOVI AI mantém QA local conforme o próprio README; não adicionar Actions.
- Plano de implementação do AI Studio em Rotina Mágica preservado.
- Três imagens temporárias do AI Studio em Projetos Google Studio preservadas até revisão visual/regenerabilidade.
- Bundles e relatórios typecheck do KOVI AI preservados até confirmar consumidores e política de retenção.
- Configurações raiz e workspace do KOVIAN Google Studio preservadas; workflows demonstram contextos de validação distintos.

### Resultado

A rodada melhorou a segurança operacional dos workflows e tornou os bloqueios de CI mais específicos. Ainda há trabalho de qualidade de software pendente: Prettier no Business, testes de domínio no Fitness e diagnóstico de segurança/artifact storage. Não houve remoção de código, mídia, bundles ou relatórios nesta rodada.
