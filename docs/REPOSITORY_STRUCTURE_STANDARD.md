# Padrão de estrutura e documentação dos repositórios

Este padrão orienta os repositórios kovacsruan-stack. Deve ser aplicado de forma proporcional à stack e ao tamanho do projeto; não é uma exigência para criar pastas artificiais.

## 1. Princípios

1. Uma fonte canônica por responsabilidade.
2. Estrutura previsível e fácil de navegar.
3. README orienta a entrada; detalhes profundos ficam em docs/.
4. Configuração e contratos são versionados quando necessários para reproduzir o projeto.
5. Arquivos gerados, caches, sessões e temporários ficam fora do Git sempre que regeneráveis.
6. Segurança, privacidade e rastreabilidade são critérios de organização.
7. Vibecoding é declarado com transparência e validação humana documentada.

## 2. Estruturas de referência

### Aplicação web simples
- README.md, README.pt-BR.md, README.en.md
- AGENTS.md, SECURITY.md, .gitignore
- docs/, public/, src/, tests/, .github/

### Aplicação full stack
- READMEs multilíngues, AGENTS.md, SECURITY.md
- docs/architecture/, docs/decisions/, docs/operations/, docs/qa/
- apps/ ou frontend/ e backend/
- packages/ ou shared/
- scripts/, tests/ ou test/, infra/, .github/

### Repositório documental ou protótipo
- READMEs multilíngues, AGENTS.md, SECURITY.md
- docs/README.md, docs/README.en.md
- docs/architecture/, docs/decisions/, docs/evidence/

Adapte à stack real. Não renomeie diretórios reconhecidos por ferramentas ou frameworks sem migração completa.

## 3. Conjunto mínimo de documentação

| Arquivo | Finalidade |
|---|---|
| README.md | Resumo, escopo, status, stack, início rápido e links |
| README.pt-BR.md | Versão em português |
| README.en.md | Versão em inglês |
| AGENTS.md | Instruções para agentes e colaboradores |
| SECURITY.md | Reporte de problemas e tratamento de segredos/dados |
| docs/README.md | Índice temático em português |
| docs/README.en.md | Índice temático em inglês |
| docs/PROJECT_STATUS.md | Estado observado, evidências e bloqueios |
| docs/ARCHITECTURE.md | Componentes, dependências e fluxos |
| docs/DEVELOPMENT_GUIDE.md | Setup, scripts, testes e depuração |

Não criar arquivos vazios nem duplicar informação que já tenha documento canônico. O índice deve apontar para a fonte existente.

## 4. Nomes e pastas

- Usar nomes descritivos e consistentes.
- Preferir minúsculas e kebab-case para novos diretórios, salvo convenção da linguagem.
- Preservar nomes especiais reconhecidos por ferramentas: README.md, Dockerfile, SECURITY.md, AGENTS.md e manifests.
- Agrupar documentos por tema somente quando a quantidade justificar.
- Evitar nomes como src2, new, final-final e old como destino permanente.
- Arquivos históricos úteis podem ir para docs/archive com contexto e data.

## 5. Política de duplicatas

Uma duplicata é um candidato à redução, não uma autorização para apagar.

Antes de remover um arquivo idêntico:
1. verificar referências em código, HTML, CSS, JSON, manifests e imports;
2. verificar scripts npm/pnpm, Docker, workflows, deploy e runtime;
3. verificar se é cópia de distribuição consumida por outro processo;
4. escolher caminho canônico e atualizar referências;
5. executar validações relevantes;
6. remover somente quando não houver consumidores e o rollback estiver claro.

Duplicatas podem ser intencionais: locales em public e src, assets PWA, bundles de publicação, configurações por workspace, imagens usadas por páginas diferentes e relatórios históricos.

## 6. Arquivos gerados e dados

Em geral, não versionar:
- node_modules, caches, logs e sessões locais;
- diretórios temporários de ferramentas de IA;
- builds reproduzíveis como dist, build e coverage;
- bancos locais, dumps, exports e dados pessoais;
- segredos, arquivos .env reais e credenciais.

Exceções precisam de justificativa, como bundles publicados como artefato de deploy ou fixtures sintéticas necessárias aos testes.

## 7. Fluxo de reorganização segura

1. Inventariar a árvore e identificar o owner de cada pasta.
2. Identificar consumidores de caminhos e contratos.
3. Escrever plano de mudança e rollback.
4. Fazer um bloco lógico por commit.
5. Atualizar imports, scripts, workflows, deploy, documentação e links.
6. Executar testes, lint, build e smoke tests.
7. Revisar diff e arquivos removidos.
8. Atualizar status, catálogo e índice.

## 8. Qualidade e segurança

- Segredos sempre server-side; .env.example contém somente placeholders falsos.
- Dados de crianças, alunos, clientes e finanças não aparecem em fixtures públicas.
- IA não é fronteira de autorização.
- Operações financeiras e escritas externas exigem idempotência, validação e auditoria.
- Não declarar produção por ter build ou interface funcional.
- Registrar versões de Node, Java e Python e comandos quando relevantes.

## 9. Transparência sobre Vibecoding

Documentar onde IA apoiou implementação, refatoração, testes ou documentação; quais decisões e revisões foram humanas; quais testes foram executados; e o que permanece como hipótese, protótipo ou integração não homologada.

Vibecoding não reduz a necessidade de autoria responsável, segurança, testes ou revisão.

## 10. Referências

- [Auditoria de organização atual](REPOSITORY_ORGANIZATION_AUDIT_2026-12-09.md)
- [Catálogo de repositórios](REPOSITORY_CATALOG.md)
- [GitHub — boas práticas para repositórios](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories)
- [GitHub — sobre READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
