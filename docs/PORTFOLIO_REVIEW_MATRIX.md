# Matriz de revisão dos projetos

> Instrumento documental. Os gates abaixo refletem limitações já registradas nos READMEs e auditorias deste portfólio; não substituem nova execução de pipelines ou testes em cada repositório.

| Projeto | Evidência técnica | Gate conhecido / cuidado | Próxima validação prioritária |
|---|---|---|---|
| KOVI AI | Orquestração de LLMs, RAG, tools, providers e segurança | Confirmar limites de autorização e status real do deploy | Reexecutar testes, validar providers e registrar SHA |
| KOVIAN Fitness | Java/Spring, React, PostgreSQL, Redis e eventos | Distinguir infraestrutura de produção do código | Validar setup limpo, migrações, testes e integração |
| KOVIAN Finance | Domínio financeiro, precisão decimal, idempotência e outbox | Infraestrutura e funcionalidades de produto ainda evoluem | Validar consistência, reconciliação e testes de integração |
| KOVIAN | Plataforma multi-tenant, APIs e governança | Quatro ZIPs públicos constam na auditoria; inspeção e decisão de limpeza histórica pendentes | Inspecionar snapshots, confirmar equivalência e tratar risco dos arquivos |
| JARVIS | Bridge local, WebSocket, voz e integração MCP | Dependências locais e permissões exigem revisão; CI recente falhou | Corrigir instalação determinística e testes antes de declarar CI verde |
| Rotina Mágica | React/TypeScript, API Express e controles parentais | Adaptador JSON é protótipo; persistência durável e isolamento familiar são gates | Corrigir instalação determinística e validar persistência multi-instância |
| Achados em 1 Min | React/Vite, API Node, providers mock/real e Playwright | Mock não é geração real; catálogo local não é persistência multiusuário; CI recente falhou | Corrigir lockfile e validar CI, browser QA e providers |
| Treinador Ruan Business | NestJS, Prisma, Stripe e WhatsApp | Checkout desabilitado; integrações e worker dependem de homologação; CI recente falhou no Prettier | Corrigir formatação, lint, testes, build e validar integrações sandbox |

## Regras de atualização

- Atualizar somente após ler README e workflows do repositório fonte.
- Registrar SHA, workflow e data quando houver resultado de CI.
- Não inferir produção pronta a partir de URL, código ou badge.
- Diferenciar falha de código, runner e serviço externo.
- Reabrir a revisão quando o repositório fonte mudar materialmente.

## Prioridade de execução

1. Resolver riscos de segredo, privacidade e integridade de dados.
2. Restaurar pipelines determinísticos sem remover gates de qualidade.
3. Reproduzir instalação e execução em ambiente limpo.
4. Validar fluxos críticos com testes automatizados e serviços sandbox.
5. Verificar demos, screenshots, observabilidade e operação.
6. Atualizar estudos de caso e perfil público com evidências atuais.
