# Publicação de projetos — checklist

Este checklist descreve critérios gerais para avaliar se um projeto está pronto para ser apresentado publicamente.

## Qualidade técnica
- [ ] Instruções de instalação e execução validadas em ambiente limpo.
- [ ] Testes, lint, type-check e build executados com resultado documentado.
- [ ] Dependências diretas e transitivas revisadas, com versões reproduzíveis.
- [ ] Licenças de bibliotecas, fontes, imagens e demais assets verificadas.
- [ ] Limitações conhecidas e status de desenvolvimento descritos com transparência.

## Segurança e privacidade
- [ ] Nenhuma credencial, chave, token, senha ou arquivo de ambiente real no código ou histórico.
- [ ] Dados pessoais, dados de clientes, registros de teste e backups removidos ou anonimizados.
- [ ] Autenticação, autorização, isolamento de dados e tratamento de erros revisados.
- [ ] Segredos de produção armazenados fora do repositório.
- [ ] Política de reporte de vulnerabilidades disponível.

## Apresentação profissional
- [ ] README em português e inglês atualizado.
- [ ] Objetivo, arquitetura, stack, decisões técnicas e escopo claramente explicados.
- [ ] Demonstração ou screenshots autorizados e sem dados pessoais.
- [ ] Contribuições de ferramentas de IA/Vibecoding descritas com transparência e supervisão humana.
- [ ] Links públicos apontam para repositórios, demos e documentação acessíveis.

## Regra de publicação

Não torne um repositório público enquanto qualquer item crítico de segurança, privacidade, licença ou integridade de dados permanecer sem validação. Um pipeline verde é evidência útil, mas não substitui revisão de segurança, testes funcionais ou aprovação do responsável pelo projeto.
