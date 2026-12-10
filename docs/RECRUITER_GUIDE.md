# Guia para recrutadores

## Perfil em uma frase

Estudante de ADS e desenvolvedor em formação com foco em **Backend, Full Stack, IA aplicada, dados, automação e qualidade de software**, construindo projetos práticos com Java, TypeScript, React, PostgreSQL e Docker.

## Roteiro rápido de avaliação

1. Comece pelo [README principal](../README.md) para entender o perfil e os projetos.
2. Leia os [estudos de caso](CASE_STUDIES.md) para avaliar problema, decisões e trade-offs.
3. Consulte a [matriz de revisão](PORTFOLIO_REVIEW_MATRIX.md) e o [status dos projetos](PROJECT_STATUS.md) para identificar gates e limitações.
4. Escolha um repositório-fonte e confira código, testes, workflows e histórico de commits.
5. Use o [padrão de evidências](PORTFOLIO_EVIDENCE_STANDARD.md) para interpretar o que foi implementado, testado, integrado e implantado.

## O que observar nos projetos principais

### KOVI AI
- Integração de LLMs, APIs e tool calling.
- Segurança de IA, RAG, memória e roteamento/fallback.
- Separação entre modelo generativo e autoridade do sistema.

### KOVIAN Fitness
- Java/Spring Boot, REST APIs, autenticação e autorização.
- PostgreSQL, Redis, React, eventos e SSE.
- Separação entre fonte de verdade do domínio e camada de IA.

### KOVIAN Finance
- Modelagem de domínio e persistência transacional.
- Precisão monetária, idempotência, reconciliação, outbox e auditoria.
- Limites para automação generativa em operações financeiras.

## Projetos adicionais

- **JARVIS:** browser/bridge, WebSocket, voz e integração MCP. Avaliar permissões, dependências locais e isolamento de processos.
- **Rotina Mágica:** React/TypeScript, API Express e controles parentais. O adaptador JSON é protótipo; persistência durável e isolamento familiar são gates antes de dados reais.
- **Achados em 1 Min:** pipeline criativo e adapters de providers. Diferenciar modo mock de geração real e catálogo local de persistência multiusuário.
- **Treinador Ruan Business:** NestJS, Prisma, Stripe webhooks e WhatsApp. Checkout está desabilitado por padrão; integrações externas e worker exigem homologação.

## Vagas alinhadas

- Estágio em Desenvolvimento de Software, Backend ou Full Stack.
- Estágio em Dados / Analytics ou IA aplicada.
- Estágio em Automação ou QA / Engenharia de Software.
- Posições júnior em Backend, Full Stack ou Software Engineering.

## Transparência

Alguns projetos podem permanecer privados durante revisões de segurança, privacidade e licenças. O portfólio publica estudos de caso sanitizados, sem expor código ou credenciais que não devam ser públicos.

Vibecoding é utilizado como apoio ao desenvolvimento. A revisão do diff, decisões de arquitetura, validação, testes e responsabilidade pelo código final permanecem humanas.

## Limites das evidências

Um README, uma URL ou um workflow verde não comprovam isoladamente prontidão para produção. Consulte o commit, a execução dos testes, o ambiente implantado e as limitações documentadas antes de atribuir maturidade a uma funcionalidade.
