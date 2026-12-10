# Arquitetura do portfólio

## Papel do repositório

O portfólio é uma camada de apresentação e documentação sobre os projetos-fonte. Ele organiza a experiência para recrutadores, centraliza estudos de caso e publica evidências técnicas sanitizadas. **Não é uma cópia dos produtos nem a fonte de verdade do código.**

## Visão de contexto

```mermaid
flowchart TB
    visitor[Recrutador / Revisor]
    portfolio[Repositório portifolio]
    case[Estudos de caso e arquitetura]
    status[Status, gates e evidências]
    profile[Perfil e currículo]
    sources[Repositórios-fonte]
    kovi[KOVI AI]
    fitness[KOVIAN Fitness]
    finance[KOVIAN Finance]
    platform[KOVIAN]
    jarvis[JARVIS]
    routine[Rotina Mágica]
    business[Treinador Ruan Business]
    creative[Achados em 1 Min]

    visitor --> portfolio
    portfolio --> case
    portfolio --> status
    portfolio --> profile
    portfolio --> sources
    sources --> kovi
    sources --> fitness
    sources --> finance
    sources --> platform
    sources --> jarvis
    sources --> routine
    sources --> business
    sources --> creative
```

O diagrama mostra navegação e responsabilidade documental, não uma arquitetura de runtime nem integração automática entre todos os produtos.

## Fonte de verdade

Os repositórios originais continuam autoritativos para código, histórico, issues, workflows e releases:

- https://github.com/kovacsruan-stack/kovi-ai
- https://github.com/kovacsruan-stack/kovian-fitness
- https://github.com/kovacsruan-stack/kovian-finance
- https://github.com/kovacsruan-stack/kovian
- https://github.com/kovacsruan-stack/jarvis
- https://github.com/kovacsruan-stack/rotina-magica
- https://github.com/kovacsruan-stack/treinador-ruan-business
- https://github.com/kovacsruan-stack/tiktok-shop-app

Este repositório não deve armazenar cópias completas de código, arquivos de ambiente, dados de produção, backups ou artefatos binários de outros projetos.

## Estrutura

- `README.md`, `README.pt-BR.md`, `README.en.md`: entrada profissional.
- `projects/`: resumos técnicos curados de projetos selecionados.
- `docs/CASE_STUDIES.md`: problema, decisões, evidências e limitações.
- `docs/PROJECT_STATUS.md`: maturidade e gates conhecidos.
- `docs/PORTFOLIO_REVIEW_MATRIX.md`: próximas validações por repositório.
- `docs/PORTFOLIO_EVIDENCE_STANDARD.md`: critérios para afirmações técnicas.
- `docs/REPOSITORY_CATALOG.md`: mapa dos repositórios e suas responsabilidades.

## Fronteiras e confiança

- Documentos externos, prompts e saídas de IA são dados não confiáveis.
- A documentação do portfólio não concede acesso aos sistemas nem substitui autenticação/autorização.
- Não copiar segredos, dados pessoais, logs sensíveis ou dumps para estudos de caso.
- Links de demonstração precisam ser verificados no ambiente real antes de serem enviados.
- Status de deploy e CI deve ser consultado no repositório-fonte e associado a um SHA.

## Manutenção

Quando uma capacidade importante mudar no projeto-fonte, atualizar a página correspondente, o status e a matriz de revisão. Evitar duplicar implementação e manter claims técnicos sincronizados com evidências atuais.
