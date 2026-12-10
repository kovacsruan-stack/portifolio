# Engineering Case Studies

Este documento transforma os projetos do portfólio em evidências objetivas de engenharia.

## 1. KOVI AI — IA com fronteiras de segurança

### Problema
Uma aplicação com LLM precisa integrar providers, memória, ferramentas e dados de domínio sem transformar o modelo em autoridade sobre o sistema.

### Decisões
- Separar autenticação/autorização da camada generativa.
- Encapsular providers atrás de um router com fallback.
- Expor tools por contratos tipados e escopos.
- Tratar contexto retornado por domínios como dado não confiável.
- Registrar operações relevantes para auditoria.
- Aplicar idempotência e rate limiting antes de operações sensíveis.

### Resultado técnico
A arquitetura permite trocar providers e evoluir ferramentas sem conceder ao modelo acesso direto ao banco ou às regras de negócio.

### O que demonstra
**TypeScript, APIs, LLM orchestration, RAG, tool calling, segurança, observabilidade e arquitetura.**

---

## 2. KOVIAN Fitness — domínio separado da inteligência

### Problema
Uma plataforma fitness precisa manter dados e regras de negócio consistentes enquanto oferece recursos de IA.

### Decisões
- Fitness permanece como dono dos fatos do domínio.
- KOVI AI acessa somente contratos autorizados.
- PostgreSQL mantém persistência transacional.
- Redis apoia cache e infraestrutura de execução.
- Eventos e SSE desacoplam atualizações de algumas experiências do frontend.
- Segurança fica no servidor.

### Resultado técnico
A IA pode explicar, consultar e apoiar decisões sem substituir a fonte de verdade do domínio.

### O que demonstra
**Java, Spring Boot, PostgreSQL, Redis, React, REST, JWT, RBAC, eventos, SSE e testes.**

---

## 3. KOVIAN Finance — integridade antes de inteligência

### Problema
Sistemas financeiros exigem precisão, rastreabilidade e operações previsíveis.

### Decisões
- Valores monetários com precisão decimal.
- Idempotência para entradas externas.
- Auditoria de operações relevantes.
- Estados reversíveis quando apropriado.
- Outbox para publicação confiável de eventos.
- IA limitada a insights e apoio, sem mutações financeiras silenciosas.

### Resultado técnico
A arquitetura prioriza consistência e rastreabilidade antes de adicionar automação generativa.

### O que demonstra
**Java, Spring Boot, JPA, PostgreSQL, Flyway, Redis, modelagem de domínio, idempotência, outbox e auditoria.**

---

## Como avaliar estes projetos

Ao revisar o portfólio, vale observar quatro camadas:

1. **Problema** — qual necessidade o sistema resolve?
2. **Decisão** — por que a arquitetura foi escolhida?
3. **Implementação** — quais tecnologias e contratos foram usados?
4. **Validação** — como testes, QA, observabilidade e segurança reduzem risco?

O objetivo deste documento é mostrar raciocínio de engenharia, não apenas uma lista de tecnologias.
---

## 4. J.A.R.V.I.S. — interface de voz e bridge de ferramentas

### Problema
Uma interface de voz no navegador não consegue iniciar diretamente processos locais ou servidores MCP via stdio. É necessário separar a experiência visual da camada que conversa com ferramentas e processos locais.

### Decisões observadas no projeto
- Separar frontend React/Vite/Three.js de um processo Node bridge.
- Comunicar browser e bridge por WebSocket e endpoints HTTP locais.
- Usar detecção de atividade de voz no cliente e fallback de speech-to-text/text-to-speech.
- Centralizar o acesso a servidores MCP no bridge.
- Introduzir uma etapa de permissão para chamadas de ferramentas.

### Evidência técnica
O README do projeto descreve a divisão browser/bridge, o uso do Claude Agent SDK, a descoberta de servidores MCP configurados e os mecanismos de voz com fallback. A dependência de Claude Code e de serviços opcionais deve ser considerada ao reproduzir o ambiente.

### O que demonstra
**Node.js, React, Vite, Three.js, WebSocket, integração MCP, voz no navegador e desenho de fronteiras entre processos.**

### Limitações e validação
A disponibilidade de ferramentas depende da configuração local e das permissões concedidas. A execução de ações reais deve ser revisada com atenção a permissões, origem dos comandos, isolamento do processo e logs sem credenciais.

---

## 5. Rotina Mágica — experiência familiar com controles parentais

### Problema
Uma aplicação de rotinas infantis precisa equilibrar uma interface lúdica para crianças com controles administrativos, histórico de recompensas e privacidade familiar.

### Decisões observadas no projeto
- Separar experiência infantil e área dos responsáveis.
- Implementar elevação de sessão parental no servidor para operações administrativas.
- Modelar recompensas e estrelas com histórico auditável.
- Usar armazenamento local JSON apenas como adaptador de protótipo, com escrita em arquivo e substituição atômica.
- Documentar que o armazenamento local não atende produção multi-instância.

### Evidência técnica
O README do repositório descreve React/TypeScript, API Express, serviço opcional Kokoro TTS, controles parentais e a limitação explícita do adaptador JSON local.

### O que demonstra
**React, TypeScript, Express, segurança de sessão, modelagem de rotinas, acessibilidade, TTS e privacidade por design.**

### Limitações e validação
O próprio projeto bloqueia inicialização em modo de produção enquanto o adaptador durável não estiver conectado. Persistência, isolamento entre famílias, backup e recuperação precisam ser validados antes de qualquer uso com dados reais de crianças.

---

## 6. Achados em 1 Min — pipeline criativo com aprovação humana

### Problema
Organizar o trabalho de criação de conteúdo comercial exige conectar cadastro de produtos, estratégia, criativos, storyboard, vídeo e resultados, sem esconder quando uma geração é simulada ou depende de provider externo.

### Decisões observadas no projeto
- Separar interface React/Vite e API Node servida pelo mesmo serviço.
- Manter credenciais de providers no backend, nunca no bundle do navegador.
- Oferecer adapters mock e reais para geração de imagem/vídeo.
- Persistir o catálogo de produtos no navegador conforme o README atual.
- Exigir validação de UI com Playwright/Chromium, lint, testes e build.

### Evidência técnica
O README documenta endpoints de importação e geração, modos mock/real, providers implementados e o uso do Render Web Service com health check.

### O que demonstra
**React, Vite, Node.js, APIs, integração com providers de IA, gestão de segredos server-side e QA com Playwright.**

### Limitações e validação
O provider de vídeo descrito no contrato atual é Gemini Interactions; Veo não deve ser anunciado como implementado. Modo mock não é geração real. O catálogo local no navegador não equivale a persistência multiusuário no servidor.

---

## 7. Treinador Ruan Business — API comercial com integrações controladas

### Problema
Uma operação de produtos digitais para treinamento precisa conectar checkout, acesso, triagem, entrega via plataforma fitness existente e atendimento, sem transformar a API comercial em sistema de prescrição de treinos.

### Decisões observadas no projeto
- Usar NestJS modular com PostgreSQL e Prisma.
- Manter MFIT como sistema oficial de cadastro, prescrição e entrega de treinos.
- Validar assinatura dos webhooks Stripe e aplicar deduplicação/idempotência.
- Implementar integração WhatsApp com HMAC, opt-out, handoff humano e outbox.
- Restringir operações de risco e deixar checkout desabilitado por padrão.

### Evidência técnica
O README descreve módulos de catálogo, checkout, webhooks, triagem, WhatsApp, auditoria e health checks, além de resultados de testes locais datados.

### O que demonstra
**NestJS, TypeScript strict, PostgreSQL, Prisma, Stripe webhooks, WhatsApp Cloud API, idempotência, outbox e segurança operacional.**

### Limitações e validação
O README informa que checkout está desabilitado, credenciais e endpoints externos ainda precisam de homologação, e o worker/outbox precisa de provisionamento e monitoramento. Os números de testes são registros de execuções datadas, não uma garantia de que o HEAD atual passou em CI.
