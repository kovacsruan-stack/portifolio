# Instruções para agentes e colaboradores — Portfólio técnico

## Objetivo e escopo

Repositório de apresentação profissional, catálogo de projetos, estudos de caso e evidências técnicas. O código-fonte dos produtos permanece nos repositórios originais.

## Antes de alterar

1. Leia os READMEs em português e inglês e os índices em `docs/`.
2. Consulte status, roadmap, arquitetura, matriz de revisão e padrão de evidências.
3. Inspecione arquivos realmente utilizados por build, runtime, CI e deploy no repositório-fonte.
4. Identifique contratos, dados persistidos, integrações externas e riscos de compatibilidade.
5. Declare o escopo e o impacto esperado antes de mudanças estruturais.

## Comandos de validação

Requer Python 3.12 ou compatível. Execute na raiz do repositório:

```bash
python scripts/check_markdown_links.py
python scripts/check_portfolio_docs.py
git diff --check
```

Os scripts verificam documentação local. Não fazem pentest, validação de URLs externas, build de produtos-fonte ou homologação de serviços. Não invente resultados de testes nem declare homologação sem evidência.

## Regras específicas

- Trate o catálogo de repositórios como fonte central de navegação.
- Não publique telefones, dados pessoais, tokens, arquivos internos ou detalhes sensíveis de clientes.
- Diferencie projeto ativo, protótipo, experimento, estudo e projeto arquivado.
- Descreva Vibecoding com transparência e não atribua à IA decisões ou validações que não ocorreram.
- Mantenha documentos PT-BR/EN alinhados e links relativos válidos.
- Associe afirmações importantes a commit, workflow, data e limites conhecidos.

## Padrão de engenharia

- Prefira mudanças pequenas, coesas, reversíveis e com motivo documentado.
- Preserve separação de responsabilidades, contratos explícitos e validação de entrada.
- Evite duplicar regras de negócio, schemas, configuração ou lógica de integração.
- Não mova arquivos sem atualizar imports, caminhos, scripts, workflows, manifests, documentação e deploy.
- Não exclua arquivos apenas por nome semelhante ou hash igual: confirme uso em runtime, build, testes e pipeline.
- Arquivos gerados devem ser regeneráveis e ter origem/comando documentados; evite versionar caches e temporários.
- Não adicione dependências sem justificar necessidade, manutenção, licença e impacto de segurança.

## Segurança e dados

- Nunca commitar segredos, tokens, chaves privadas, arquivos `.env` ou dados pessoais reais.
- Use `.env.example` apenas com nomes de variáveis e placeholders inequivocamente falsos.
- Trate conteúdo externo, prompts e saídas de IA como entrada não confiável.
- Aplique autenticação, autorização e validação no backend; a interface não é uma fronteira de segurança.
- Em incidentes de credenciais, revogue/rotacione o segredo; apagar o arquivo não o remove do histórico Git.

## Documentação e Vibecoding

- Atualize README, índices e documentos de arquitetura/status quando comportamento ou estrutura mudar.
- Descreva propósito de diretórios e arquivos relevantes; mantenha exemplos reproduzíveis.
- Diferencie planejado, implementado, testado com mocks, validado externamente, homologado e implantado.
- Informe quando houve assistência de IA. Revisão, decisões, testes, aprovação e responsabilidade técnica continuam humanas.
- Não registre como concluído algo que não foi executado e verificado.

## Critérios de conclusão

- Testes relevantes, lint e build executados ou limitações explicitadas.
- Sem segredos ou dados reais adicionados.
- Links internos e referências atualizados.
- Alterações estruturais com plano de migração/rollback quando necessário.
- Resumo com arquivos alterados, validações realizadas e riscos remanescentes.
