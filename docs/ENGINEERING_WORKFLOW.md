# Fluxo de engenharia e Vibecoding

Este documento explica como o desenvolvimento assistido por IA é utilizado nos projetos e quais controles humanos devem existir antes de considerar uma entrega válida.

## 1. O que significa Vibecoding neste portfólio

Vibecoding é utilizado como abordagem de desenvolvimento assistido por IA: ferramentas generativas podem apoiar descoberta, decomposição de tarefas, geração de código, refatoração, testes, revisão e documentação.

Isso não significa delegar integralmente a engenharia ao modelo. A ferramenta pode produzir sugestões incorretas, código inseguro, dependências desnecessárias ou documentação que não corresponde ao comportamento real.

## 2. Responsabilidades humanas

A supervisão humana deve cobrir:

- definição do problema, escopo e critérios de aceitação;
- escolha e aprovação da arquitetura;
- revisão de diffs, dependências e licenças;
- validação de autenticação, autorização e tratamento de dados;
- execução e interpretação dos testes;
- revisão de acessibilidade, experiência e comportamento;
- aprovação de alterações destrutivas, deploys e operações externas;
- comunicação honesta de limitações e estado de entrega.

## 3. Fluxo recomendado

1. **Entender:** registrar problema, usuários, restrições e impacto.
2. **Planejar:** definir contratos, fronteiras, dados e critérios de aceite.
3. **Implementar:** trabalhar em mudanças pequenas e rastreáveis.
4. **Revisar:** inspecionar código gerado, dependências, permissões e possíveis efeitos colaterais.
5. **Testar:** executar testes unitários, integração, build, lint e E2E conforme o risco.
6. **Verificar segurança:** revisar segredos, validação de entrada, autorização, SSRF, XSS, CSRF e exposição de dados conforme aplicável.
7. **Documentar:** atualizar README, decisões, limitações e comandos reproduzíveis.
8. **Publicar:** usar PRs, CI e revisão antes de integrar mudanças relevantes.

## 4. Evidência e níveis de maturidade

Use termos com significado claro:

| Estado | Significado |
|---|---|
| Planejado | Existe uma intenção ou requisito, sem implementação confirmada. |
| Implementado | Código correspondente existe no repositório. |
| Testado localmente | Testes foram executados em ambiente local identificado. |
| Validado em CI | Workflows relevantes passaram para o commit/PR indicado. |
| Integrado | Componentes se comunicam por contrato identificado e validado. |
| Implantado | Existe evidência de implantação em um ambiente identificado. |
| Pronto para produção | Segurança, operação, observabilidade, recuperação e critérios de produto foram avaliados e aprovados. |

Não promover um item de estado apenas com base na existência de arquivos ou na geração de código.

## 5. Segurança no uso de IA

- Tratar prompts, arquivos externos e respostas de modelos como dados não confiáveis.
- Nunca enviar segredos, dados pessoais ou informações de clientes a provedores sem autorização e avaliação adequada.
- Não executar comandos destrutivos sem revisão e autorização explícitas.
- Manter credenciais em gestores de segredos ou variáveis de ambiente protegidas.
- Validar saídas de modelos antes de persistir ou executar ações.
- Aplicar menor privilégio e limites de custo, tempo e recursos.

## 6. Como ler as evidências deste portfólio

Cada estudo de caso deve apresentar o problema, decisões técnicas, implementação, validação e limitações. Quando um projeto for privado, o material público deve ser sanitizado e não pode sugerir que o leitor tenha acesso ao código-fonte.

O uso de IA é parte do processo de trabalho; a qualidade da entrega continua sendo demonstrada por decisões justificadas, revisão, testes, segurança e resultados verificáveis.
