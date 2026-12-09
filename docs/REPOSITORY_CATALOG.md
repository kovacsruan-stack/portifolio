# Catálogo de repositórios

Mapa central da conta @kovacsruan-stack. Cada produto deve ter um repositório canônico; protótipos e versões anteriores devem ser identificados como históricos.

## Portfólio público
| Repositório | Papel |
|---|---|
| [portifolio](https://github.com/kovacsruan-stack/portifolio) | Índice profissional, estudos de caso, arquitetura e currículo |
| [kovian-finance](https://github.com/kovacsruan-stack/kovian-finance) | Produto financeiro e evidência de backend/full stack |

## Ecossistema KOVIAN
| Repositório | Responsabilidade |
|---|---|
| [kovi-ai](https://github.com/kovacsruan-stack/kovi-ai) | Orquestração de IA, providers, tools, memória e RAG |
| [kovian-fitness](https://github.com/kovacsruan-stack/kovian-fitness) | Gestão fitness, treinos, avaliações e progresso |
| [kovian](https://github.com/kovacsruan-stack/kovian) | Plataforma operacional/white-label para negócios |
| [kovian-google-studio](https://github.com/kovacsruan-stack/kovian-google-studio) | Snapshot anterior; candidato a arquivo histórico após confirmar deploys |

Manter os três produtos principais separados por domínio e integrados por APIs/contratos explícitos.

## Produtos e soluções de negócio
| Repositório | Responsabilidade |
|---|---|
| [rotina-magica](https://github.com/kovacsruan-stack/rotina-magica) | Rotina infantil e familiar; privacidade e persistência são gates para produção |
| [treinador-ruan-business](https://github.com/kovacsruan-stack/treinador-ruan-business) | Gestão e operação de serviços de personal trainer |
| [lili-personalizados](https://github.com/kovacsruan-stack/lili-personalizados) | Presença digital e catálogo de personalizados |

## IA, automação e integrações
| Repositório | Responsabilidade |
|---|---|
| [jarvis](https://github.com/kovacsruan-stack/jarvis) | Assistente local, automações e bridge de ferramentas |
| [Treinador_Ruan_IA](https://github.com/kovacsruan-stack/Treinador_Ruan_IA) | Assistente de IA aplicado ao treinamento |
| [tiktok-shop-app](https://github.com/kovacsruan-stack/tiktok-shop-app) | Aplicação/integrador de comércio social |

## Protótipos e versões anteriores
| Repositório | Relação e decisão |
|---|---|
| [projetos-google-studio](https://github.com/kovacsruan-stack/projetos-google-studio) | Implementação divergente da Rotina Mágica; confirmar versão implantada e usuários antes de arquivar |
| [kovian-google-studio](https://github.com/kovacsruan-stack/kovian-google-studio) | Snapshot menor contido em kovian; confirmar deploys e dependências antes de arquivar |

Não renomear, mesclar ou arquivar apenas pela semelhança de nomes. Confirmar deploys, domínios, integrações, histórico, usuários e dependências.

## Convenções
- Produtos: nomes em kebab-case.
- Bibliotecas: produto-dominio.
- Protótipos: produto-prototype ou produto-lab.
- Arquivar versões antigas somente após confirmar que não atendem processos ativos.

## Estrutura recomendada
```text
/
├── README.md
├── README.pt-BR.md
├── README.en.md
├── SECURITY.md
├── LICENSE
├── docs/{architecture,decisions,operations,roadmap}/
├── src/
├── tests/
├── .github/workflows/
└── .env.example
```
Adaptar à stack real; não criar diretórios vazios só para preencher o modelo.

## Padrão de README
1. Objetivo e problema resolvido.
2. Estado real: protótipo, em desenvolvimento, validado ou implantado.
3. Funcionalidades implementadas, sem apresentar planos como concluídos.
4. Stack e arquitetura.
5. Execução local.
6. Testes, build e qualidade.
7. Segurança, privacidade e limitações.
8. Roadmap e contribuição.
9. Idiomas e Vibecoding com supervisão humana.

## Publicação
- Manter privado se houver dados pessoais, segredos no histórico, material interno ou revisão pendente.
- Publicar estudos de caso sanitizados antes do código-fonte.
- Abrir código após revisar árvore, histórico Git, licenças, assets e execução limpa.
- Nunca versionar dumps, bancos locais, backups, logs ou arquivos de ambiente.
- Remover um arquivo do último commit não limpa o histórico.

## Ordem de trabalho
1. Manter portifolio como índice central.
2. Estabilizar kovian-finance.
3. Concluir gates de kovi-ai, kovian-fitness, kovian e rotina-magica.
4. Revisar jarvis, Treinador_Ruan_IA, treinador-ruan-business, lili-personalizados e tiktok-shop-app.
5. Confirmar implantação dos dois repositórios Google Studio antes de arquivar.

*Este catálogo descreve relações entre repositórios; não declara que todos estejam prontos para produção.*
