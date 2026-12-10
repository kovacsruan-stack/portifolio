# Padrão de evidências do portfólio

## Objetivo

Este padrão evita confundir intenção, código existente, testes, homologação e operação real. Toda afirmação técnica relevante deve ser reproduzível e ter limites explícitos.

## Níveis de maturidade

| Nível | Estado | Evidência mínima | Não permite afirmar |
|---|---|---|---|
| E0 | Planejado | Escopo ou issue documentada | Que existe implementação |
| E1 | Implementado | Código revisado em commit identificado | Que compila ou funciona |
| E2 | Validado localmente | Comando reproduzível, resultado e data | Que integração externa funciona |
| E3 | CI validado | Workflow verde no SHA indicado | Que houve homologação externa |
| E4 | Integrado/homologado | Contrato e teste com dependência real em ambiente controlado | Que há operação contínua |
| E5 | Implantado | Ambiente e evidência de deploy atual | Que há confiabilidade operacional |
| E6 | Pronto para operação | Segurança, monitoramento, backup/restore, suporte e runbooks verificados | Garantia absoluta de ausência de falhas |

Um projeto pode ter componentes em níveis diferentes. Informe o nível por funcionalidade quando o status global esconder diferenças.

## Registro mínimo de evidência

- **Afirmação:** comportamento específico, sem linguagem promocional vaga.
- **Repositório/caminho:** localização exata do código ou configuração.
- **Commit:** SHA ou link para o commit.
- **Validação:** comando, workflow ou teste executado.
- **Resultado:** sucesso/falha e escopo coberto.
- **Data:** quando ocorreu.
- **Limites:** mocks, serviços indisponíveis, cenários não cobertos e dependências externas.

## Regras para testes e CI

- Não publique contagens de testes sem indicar commit e execução de origem.
- Testes com mock não comprovam integração com provider real.
- Build não comprova validação funcional.
- Workflow verde não comprova pentest, homologação, backup ou prontidão operacional.
- Não desative etapas para obter badge verde.
- Atualize a evidência quando o commit de referência mudar materialmente.

## Demos e screenshots

- Use somente URLs verificadas recentemente.
- Identifique ambientes de demonstração, staging e produção separadamente.
- Não inclua tokens, dados de clientes, crianças, alunos, pagamentos ou informações pessoais.
- Se a demo estiver indisponível, marque-a como indisponível ou remova o link.

## Vibecoding e responsabilidade

IA pode apoiar pesquisa, decomposição, implementação, refatoração, testes e documentação. A entrega responsável exige revisão humana do diff, entendimento das mudanças, execução das validações relevantes e responsabilidade pelo resultado. Código gerado não é evidência de correção.

## Revisão antes de publicar

1. Confirmar que a afirmação corresponde ao código atual.
2. Confirmar commit e resultado da validação.
3. Revisar limitações, licenças, dados e segredos.
4. Atualizar README, estudo de caso e status.
5. Remover claims sem evidência reproduzível.
