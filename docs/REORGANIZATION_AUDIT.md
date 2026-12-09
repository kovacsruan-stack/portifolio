> **Auditoria atualizada:** para o inventário vigente, contagem de arquivos, diretórios, duplicatas e decisões de limpeza, consulte [REPOSITORY_ORGANIZATION_AUDIT_2026-12-09.md](REPOSITORY_ORGANIZATION_AUDIT_2026-12-09.md). As contagens históricas abaixo registram etapas anteriores e não devem ser usadas como fotografia atual.

# Auditoria de estrutura e plano de reorganização

Revisão estrutural da conta `kovacsruan-stack`. Inventário obtido por árvore Git recursiva da branch `main` dos 13 repositórios; todas as respostas vieram completas, sem truncamento.

## Progresso

O percentual geral usa cinco etapas de mesmo peso, para evitar misturar documentação com reorganização de código:

| Etapa | Estado | Progresso |
|---|---|---:|
| Inventário dos 13 repositórios | Concluído | 100% |
| Catálogo, documentação bilíngue e critérios de organização | Concluído | 100% |
| Reorganização física segura por repositório | Iniciada: 1 de 13 repositórios recebeu uma limpeza reversível de documentação | 8% |
| Validação após mudanças (build, lint, testes e CI) | Em andamento; CI do Fitness ainda executando | 0% concluído |
| Revisão final de segurança, histórico e publicação | Pendente | 0% |

**Progresso global estimado: 42%.** É um indicador de etapas, não uma certificação de qualidade ou prontidão para produção.

A reorganização física está em **8% da etapa estrutural** (1 de 13 repositórios com uma mudança segura aplicada). Nenhum diretório de código foi movido; a primeira alteração removeu uma duplicidade documental e preservou o conteúdo no arquivo histórico.

## Inventário estrutural

| Repositório | Arquivos | Diretórios | Estrutura principal observada | Prioridade |
|---|---:|---:|---|---|
| `portifolio` | 34 | 8 | `docs/`, `projects/`, `.github/` | Baixa; índice central |
| `kovian-finance` | 445 | 189 | `backend/`, `frontend/`, `src/`, `docs/`, `scripts/`, `config/` | Alta; revisar fronteiras entre aplicações |
| `kovian-fitness` | 1.769 | 314 | `src/`, `backend/`, `frontend/`, `config/`, `docker/`, `scripts/`, `docs/` | Alta; grande volume e README duplicado por caixa |
| `kovi-ai` | 546 | 100 | `app/`, `artifacts/`, `backend/`, `frontend/`, `src/`, `supabase/`, `tests/` | Alta; validar sobreposição de camadas |
| `kovian` | 436 | 100 | `apps/`, `packages/`, `products/`, `runtime/`, `integrations/`, `contracts/`, `tests/` | Alta; manter como candidato a control plane |
| `rotina-magica` | 92 | 22 | `src/`, `server/`, `public/`, `scripts/`, `data/`, `tts-kokoro/` | Alta; privacidade infantil e separação frontend/backend |
| `treinador-ruan-business` | 361 | 105 | `src/`, `prisma/`, `public/`, `infra/`, `scripts/`, `test/`, `docs/` | Média; separar ativos públicos e material interno |
| `jarvis` | 351 | 61 | `core/`, `bridge/`, `desktop/`, `src/`, `test/`, `config/`, `scripts/` | Média; preservar limites de segurança da bridge |
| `tiktok-shop-app` | 238 | 18 | `src/`, `server/`, `api/`, `public/`, `tests/`, `e2e/`, `scripts/` | Média; revisar divisão server/API |
| `kovian-google-studio` | 175 | 27 | `apps/`, `products/`, `integrations/`, `contracts/`, `tests/`, `docs/` | Baixa; candidato a snapshot legado |
| `projetos-google-studio` | 38 | 14 | `src/`, `server/`, `db/`, `data/`, `.aistudio/` | Baixa; confirmar implantação antes de arquivar |
| `Treinador_Ruan_IA` | 29 | 3 | Documentação e configuração mínima | Média; validar se o código-fonte está em outro local |
| `lili-personalizados` | 19 | 1 | Site estático com `index.html`, `script.js`, `styles.css`, `assets/` | Baixa; estrutura simples e adequada ao porte |

## Achados concretos

### 1. KOVIAN Fitness

- A raiz tinha `README.md` e `readme.md` com conteúdos diferentes. A cópia em minúsculas foi movida para `docs/archive/README_LEGACY.md`, preservando o texto, e removida da raiz no commit `8ac776551f89b1a498a2404ee4ad3bbdd9f53660`.
- A árvore foi verificada após a alteração: o arquivo duplicado não está mais na raiz e a cópia arquivada existe.
- A CI do commit `0f0c2b8b7b802ac573b528250885998114fcacf6` está em execução; ainda não há conclusão para registrar.
- Não mover diretórios Java/React sem mapear Maven, Vite, Docker, deploy e workflows.

### 2. Rotina Mágica

- O repositório contém `.aistudio/` e artefatos de mídia gerados, além de uma cópia de mídia em `public/assets/aistudio/`.
- A árvore atual também mantém `server.ts` e `server/` na raiz. Isso pode ser válido para o projeto atual, portanto não deve ser alterado sem revisar imports e scripts.
- A persistência JSON local continua sendo protótipo; a reorganização não deve ser confundida com aprovação para dados reais de crianças.

### 3. KOVIAN / KOVIAN Google Studio

- Há separação por domínios em `apps/`, `packages/`, `products/`, `integrations/` e `contracts/`.
- O snapshot Google Studio é menor e tem sobreposição substancial com o repositório principal.
- Não arquivar nem mesclar antes de confirmar deploys, integrações e dependências externas.

### 4. Portfólio

- A estrutura é pequena e já separa documentação de estudos de caso.
- Deve continuar como índice e não como cópia dos códigos-fonte dos produtos.

### 5. Repositórios de site e integração

- `lili-personalizados` tem uma estrutura plana coerente com um site estático pequeno.
- `tiktok-shop-app` já separa frontend, servidor, API, testes e E2E; não há motivo para criar camadas adicionais sem necessidade.

## Ordem de execução recomendada

1. **KOVIAN Fitness:** consolidar documentação duplicada e validar a migration Flyway e os scripts de build antes de qualquer movimentação de pastas.
2. **KOVIAN Finance:** confirmar a função de `kovian-gestao/` em relação a `frontend/`; verificar configuração Maven, Docker e deploy.
3. **KOVI AI:** mapear responsabilidades e dependências entre `app/`, `src/`, `backend/` e `frontend/`; separar artefatos gerados de código-fonte.
4. **KOVIAN:** documentar limites entre control plane, produtos, runtime, integrações e contratos.
5. **Rotina Mágica:** revisar artefatos do AI Studio, ativos duplicados e limites entre frontend e servidor sem comprometer privacidade.
6. **Jarvis e treinador-ruan-business:** manter bridge, execução local, infraestrutura e ativos internos isolados.
7. **Demais repositórios:** ajustes proporcionais ao tamanho e à stack; não criar complexidade artificial.
8. **Protótipos Google Studio:** confirmar deploys e dependências antes de arquivar.

## Regras para cada mudança

- Um commit por repositório e por bloco lógico.
- Antes de mover arquivos, localizar imports, aliases, scripts, Dockerfiles, workflows, deploy manifests e documentação que referenciem os caminhos.
- Atualizar todos os caminhos afetados no mesmo commit.
- Executar lint, testes e build documentados; registrar comandos não executáveis por falta de ambiente.
- Não reescrever migrations Flyway já aplicadas.
- Não apagar arquivos de dados, backups ou artefatos antes de verificar uso e retenção.
- Não alterar visibilidade, renomear, mesclar ou arquivar repositórios sem aprovação explícita.
- Não publicar dados pessoais, dados de crianças, credenciais ou material interno.

## Atualização de execução — 2026-12-09

- Primeira limpeza estrutural aplicada em `kovian-fitness`: README legado arquivado e duplicata removida da raiz.
- Commit de arquivamento: `25f421a096a224a17da96691e399afcaa5d02622`.
- Commit de remoção da duplicata: `8ac776551f89b1a498a2404ee4ad3bbdd9f53660`.
- CI do Fitness: [run 48219262073](https://github.com/kovacsruan-stack/kovian-fitness/actions/runs/48219262073), em execução no momento desta revisão. Não contabilizar como aprovado até conclusão.

## Limites desta auditoria

Esta revisão inspecionou nomes e contagens da árvore Git. Ela não comprova que todos os imports, scripts, dependências, workflows, deploys ou testes estejam corretos. Cada mudança estrutural deve ser seguida por validação do projeto afetado.


## Atualização de execução — organização documental do portfólio

- Criados `docs/README.md` e `docs/README.en.md` como índices bilíngues da documentação, agrupando os arquivos por finalidade sem mover documentos ou alterar caminhos existentes.
- Corrigido o link quebrado do catálogo/auditoria no `README.md`.
- Adicionados links para o índice documental nos três READMEs de entrada (`README.md`, `README.pt-BR.md`, `README.en.md`).
- Atualizado o diagrama de estrutura do README principal para refletir os READMEs multilíngues, a pasta `projects/`, o índice de documentação e os workflows existentes.
- Commits: índices `8d6fdaa069e668fd72b58d94dc85389e9180592d` e `4e7e6c4b69754612bf43cc94d099f12b5c62b034`; README principal `2669fd79fa51b74d210dddbd97d55dfdfed0059e`; README inglês `1594ba00d937631bc153feee9ac56380485fd668`; README português `683f949b3a9b5b5edf2a4b56370fe9a59325db47`.
- Inventário atualizado pela árvore Git recursiva da branch `main`; as 13 árvores foram retornadas sem truncamento. Contagens da tabela representam arquivos e diretórios versionados, não incluem conteúdo de submódulos ou objetos históricos.
- Nenhum diretório de código foi movido. A reescrita de histórico dos três arquivos sensíveis permanece **em espera**, sem execução.


## Atualização de execução — índices de documentação nos produtos

A navegação documental foi organizada em três repositórios prioritários, sem movimentar arquivos-fonte ou alterar contratos:

| Repositório | Índices criados | READMEs atualizados |
|---|---|---|
| `kovian-fitness` | `docs/README.md`, `docs/README.en.md` | PT, EN e README principal |
| `kovian-finance` | `docs/README.md`, `docs/README.en.md` | PT, EN e README principal |
| `kovi-ai` | `docs/README.md`, `docs/README.en.md` | PT, EN e README principal |
| `portifolio` | `docs/README.md`, `docs/README.en.md` | PT, EN e README principal |

Os índices agrupam documentação existente por arquitetura/domínio, dados e integrações, IA, segurança, qualidade/operação, roadmap e decisões. Os arquivos mantêm seus caminhos originais para evitar quebrar referências.

Commits de criação dos índices:
- Fitness: `67b712f1813101d5c087ac801b54c7ba9d5375fd`, `95409f8f6ad23b06dac9f8fc9f1c824f113e2885`.
- Finance: `efa0667a08a9727336a1625c41705fb83d3d4841`, `0d7b02e9e6dccf538eb6fb254c3a1c133cf06389`.
- KOVI AI: `c6e2476b026065a3189495f69cf9c5345027975b`, `21b9674fe09ac857edb46962d451e0927fef5da9`.

Os três READMEs de cada repositório também receberam links para os índices bilíngues. Esta etapa organiza a navegação, mas **não equivale à reorganização física dos diretórios de código**. Movimentações de backend/frontend, módulos, dados ou artefatos continuam condicionadas ao mapeamento de dependências e à validação de build/testes.
