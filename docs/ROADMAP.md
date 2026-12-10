# Roadmap do portfólio

## P0 — Confiabilidade e segurança

- [ ] Tratar os quatro ZIPs públicos no KOVIAN: inspecionar conteúdo, confirmar snapshots extraídos, identificar segredos e planejar limpeza segura.
- [ ] Corrigir lockfiles e falhas determinísticas de CI em JARVIS, Rotina Mágica e Achados em 1 Min.
- [ ] Corrigir formatação no Treinador Ruan Business e executar novamente lint, testes e build.
- [ ] Confirmar branch protection, checks obrigatórios e push protection nos repositórios públicos.
- [ ] Verificar links de demonstração e remover ou marcar URLs indisponíveis.
- [ ] Revisar dependências, licenças, dados de teste e histórico Git antes de ampliar a publicação.

## P1 — Experiência do recrutador

- [x] README principal em PT-BR e inglês com projetos e tecnologias.
- [x] Estudos de caso para os projetos principais.
- [x] Guia de recrutador e matriz de revisão.
- [x] Padrão de maturidade e evidências técnicas.
- [x] Validação automatizada de links locais e contrato documental.
- [ ] Criar o repositório especial de perfil `kovacsruan-stack/kovacsruan-stack` e publicar o README preparado.
- [ ] Fixar os seis repositórios prioritários e revisar descrições/topics.
- [ ] Adicionar screenshots e demonstrações verificadas, sem dados reais.
- [ ] Confirmar e corrigir URLs de LinkedIn e currículo no perfil público.

## P2 — Profundidade técnica

- [ ] Adicionar diagramas de arquitetura por produto, com contratos e limites de confiança.
- [ ] Publicar ADRs curtos para decisões importantes.
- [ ] Adicionar exemplos sanitizados de API, SQL e integração.
- [ ] Documentar setup limpo e comandos reais por repositório.
- [ ] Criar um projeto de ADS focado em SQL/analytics com dataset público e reprodutível.
- [ ] Criar uma pequena API demonstrando autenticação, autorização, validação e testes.

## P3 — Operação e evolução

- [ ] Validar observabilidade, logs sem dados sensíveis e alertas.
- [ ] Demonstrar backup e restauração em ambiente descartável.
- [ ] Medir performance com cenários e limites explícitos.
- [ ] Publicar releases versionadas somente quando houver critérios de release cumpridos.

## Critério para adicionar projetos

Cada novo projeto deve responder: qual problema resolve, qual é o escopo, quais tecnologias usa, quais decisões foram tomadas, como foi validado e quais limitações permanecem.

O portfólio deve crescer em profundidade, não apenas em quantidade. Um item concluído precisa de evidência no commit/CI ou de confirmação manual documentada.
