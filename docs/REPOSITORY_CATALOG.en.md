# Repository catalog

Central map for the account @kovacsruan-stack. Each product should have one canonical repository; prototypes and earlier versions must be marked as historical.

## Public portfolio
| Repositório | Role |
|---|---|
| [portifolio](https://github.com/kovacsruan-stack/portifolio) | Índice profissional, estudos de caso, arquitetura e currículo |
| [kovian-finance](https://github.com/kovacsruan-stack/kovian-finance) | Produto financeiro e evidência de backend/full stack |

## KOVIAN ecosystem
| Repositório | Responsibility |
|---|---|
| [kovi-ai](https://github.com/kovacsruan-stack/kovi-ai) | Orquestração de IA, providers, tools, memória e RAG |
| [kovian-fitness](https://github.com/kovacsruan-stack/kovian-fitness) | Gestão fitness, treinos, avaliações e progresso |
| [kovian](https://github.com/kovacsruan-stack/kovian) | Plataforma operacional/white-label para negócios |
| [kovian-google-studio](https://github.com/kovacsruan-stack/kovian-google-studio) | Snapshot anterior; candidato a arquivo histórico após confirmar deploys |

Manter os três produtos principais separados por domínio e integrados por APIs/contratos explícitos.

## Products and business solutions
| Repositório | Responsabilidade |
|---|---|
| [rotina-magica](https://github.com/kovacsruan-stack/rotina-magica) | Children's and family routine app; privacy and persistence are production gates |
| [treinador-ruan-business](https://github.com/kovacsruan-stack/treinador-ruan-business) | Gestão e operação de serviços de personal trainer |
| [lili-personalizados](https://github.com/kovacsruan-stack/lili-personalizados) | Digital presence and personalized products catalog |

## AI, automation, and integrations
| Repositório | Responsabilidade |
|---|---|
| [jarvis](https://github.com/kovacsruan-stack/jarvis) | Local assistant, automation, and tool bridge |
| [Treinador_Ruan_IA](https://github.com/kovacsruan-stack/Treinador_Ruan_IA) | AI assistant for fitness/training |
| [tiktok-shop-app](https://github.com/kovacsruan-stack/tiktok-shop-app) | Social commerce application/integration |

## Prototypes and earlier versions
| Repositório | Relação e decisão |
|---|---|
| [projetos-google-studio](https://github.com/kovacsruan-stack/projetos-google-studio) | Implementação divergente da Rotina Mágica; confirmar versão implantada e usuários antes de arquivar |
| [kovian-google-studio](https://github.com/kovacsruan-stack/kovian-google-studio) | Snapshot menor contido em kovian; confirmar deploys e dependências antes de arquivar |

Não renomear, mesclar ou arquivar apenas pela semelhança de nomes. Confirmar deploys, domínios, integrações, histórico, usuários e dependências.

## Conventions
- Produtos: nomes em kebab-case.
- Bibliotecas: produto-dominio.
- Protótipos: produto-prototype ou produto-lab.
- Arquivar versões antigas somente após confirmar que não atendem processos ativos.

## Suggested structure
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

## README standard
1. Objetivo e problema resolvido.
2. Estado real: protótipo, em desenvolvimento, validado ou implantado.
3. Funcionalidades implementadas, sem apresentar planos como concluídos.
4. Stack e arquitetura.
5. Execução local.
6. Testes, build e qualidade.
7. Segurança, privacidade e limitações.
8. Roadmap e contribuição.
9. Idiomas e Vibecoding com supervisão humana.

## Public release
- Keep repositories private if they contain personal data, secrets in history, internal material, or unresolved review items.
- Publicar estudos de caso sanitizados antes do código-fonte.
- Abrir código após revisar árvore, histórico Git, licenças, assets e execução limpa.
- Nunca versionar dumps, bancos locais, backups, logs ou arquivos de ambiente.
- Remover um arquivo do último commit não limpa o histórico.

## Work order
1. Manter portifolio como índice central.
2. Estabilizar kovian-finance.
3. Concluir gates de kovi-ai, kovian-fitness, kovian e rotina-magica.
4. Revisar jarvis, Treinador_Ruan_IA, treinador-ruan-business, lili-personalizados e tiktok-shop-app.
5. Confirmar implantação dos dois repositórios Google Studio antes de arquivar.

*This catalog describes repository relationships; it does not claim every project is production-ready.*
