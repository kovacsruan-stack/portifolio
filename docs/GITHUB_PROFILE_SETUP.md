# Configuração do perfil público do GitHub

## Objetivo

O perfil do GitHub usa um repositório especial cujo nome precisa ser idêntico ao nome de usuário. Para a conta `kovacsruan-stack`, o repositório de perfil esperado é:

`kovacsruan-stack/kovacsruan-stack`

A consulta realizada em 10/12/2026 retornou que esse repositório ainda não existe. A integração disponível nesta sessão permite editar repositórios existentes, mas não oferece criação de repositório. Por isso, o conteúdo pronto está mantido em `GITHUB_PROFILE_README.md` e `GITHUB_PROFILE_README.en.md`.

## Publicação manual

1. No GitHub, abra **New repository**.
2. Defina o nome exatamente como `kovacsruan-stack`.
3. Selecione **Public** e inicialize com README.
4. Abra o README criado e substitua o conteúdo pelo arquivo `docs/GITHUB_PROFILE_README.md`.
5. Para manter o perfil em inglês, use a versão `docs/GITHUB_PROFILE_README.en.md` ou mantenha as duas línguas no mesmo README.
6. Confirme se os links de repositórios e currículo abrem corretamente.
7. Fixe os repositórios em destaque no perfil.

## Ordem recomendada para projetos fixados

1. `portifolio` — entrada para recrutadores e estudos de caso.
2. `kovian-fitness` — Java, Spring Boot e full stack.
3. `kovi-ai` — IA aplicada, RAG e integração de ferramentas.
4. `kovian-finance` — modelagem de domínio e integridade transacional.
5. `kovian` — arquitetura multi-tenant e plataforma.
6. `jarvis` — automação local e integração de ferramentas.

A ordem deve ser ajustada conforme a visibilidade, qualidade dos READMEs, estado dos pipelines e disponibilidade de demonstrações.

## Descrições curtas sugeridas

| Repositório | Descrição |
|---|---|
| portifolio | Portfólio de engenharia de software, estudos de caso e evidências técnicas — PT-BR/EN. |
| kovian-fitness | Plataforma fitness full stack com Java, Spring Boot, React e PostgreSQL. |
| kovi-ai | Plataforma de IA aplicada com orquestração de LLMs, RAG e ferramentas. |
| kovian-finance | Aplicação financeira com foco em domínio, integridade transacional e auditoria. |
| kovian | Plataforma operacional multi-tenant para produtos e serviços digitais. |
| jarvis | Assistente local multimodal com automação e execução governada de ferramentas. |

## Topics recomendados

Use somente tecnologias realmente presentes e mantidas no repositório. Sugestões para o perfil principal:

`portfolio`, `software-engineering`, `java`, `spring-boot`, `typescript`, `react`, `nodejs`, `postgresql`, `artificial-intelligence`, `vibecoding`.

## Critérios antes de fixar um projeto

- README bilíngue ou resumo em inglês.
- Descrição curta e específica.
- Licença e direitos de uso revisados.
- Nenhum segredo ou dado pessoal no estado atual e no histórico relevante.
- CI e instruções de execução coerentes com o código.
- Limitações e maturidade claramente descritas.
- Screenshot ou demo somente quando verificadas e sanitizadas.

## Transparência

O perfil deve dizer que há uso de Vibecoding/desenvolvimento assistido por IA, sem sugerir que geração de código substitui entendimento, revisão, testes ou responsabilidade técnica humana.
