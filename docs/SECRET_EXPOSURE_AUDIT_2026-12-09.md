# Auditoria de exposição de segredos — 2026-12-09

## Objetivo e escopo

Verificar a árvore atual da branch `main` dos 13 repositórios da conta `kovacsruan-stack`, procurando arquivos de credenciais e padrões comuns de chaves, tokens, senhas e URLs de conexão com credenciais.

A inspeção incluiu:
- Inventário recursivo das árvores Git dos 13 repositórios.
- Busca por nomes de arquivos e diretórios típicos de credenciais (`.env`, PEM/KEY/P12/PFX/JKS, service accounts, credentials, secrets, tokens, keystores, bancos e arquivos de estado).
- Revisão direcionada dos arquivos `.env.example` encontrados e de módulos de autenticação, criptografia, tokens e integração.
- Verificação por padrões de chaves OpenAI, Google, AWS, GitHub, JWTs, blocos de chave privada, tokens Bearer, credenciais de banco e atribuições literais de segredos.

**Importante:** esta auditoria é uma inspeção da árvore atual da branch padrão, não uma análise forense de todos os commits e objetos históricos. Não comprova que uma credencial nunca tenha sido publicada anteriormente nem que não exista em branches não examinadas, artifacts, releases, issues, logs ou serviços externos.

## Resultado resumido

- 13 repositórios tiveram suas árvores recursivas consultadas; nenhuma árvore retornou truncada.
- Não foi identificado arquivo com extensão típica de chave privada/certificado ou arquivo `.env` de produção na árvore atual. Os arquivos encontrados com esse padrão eram exemplos `.env.example`.
- A varredura direcionada de padrões conhecidos não encontrou correspondência confirmada de chave OpenAI, Google API, AWS, GitHub token, JWT completo, bloco PEM privado, token Bearer ou URL de banco com credenciais reais nos arquivos de código examinados.
- Foram identificados arquivos de exemplo com valores não vazios em variáveis destinadas a segredos. Mesmo quando alguns valores aparentavam ser placeholders de desenvolvimento, a política segura é não distribuir valores reutilizáveis em arquivos de exemplo.
- Um valor de `DATABASE_URL` de exemplo continha credenciais locais embutidas. Foi substituído por um exemplo local com senha explicitamente fictícia.

## Correções aplicadas

### `projetos-google-studio/.env.example`

Commit: `efce942e1b8f2b5f1c25b354dfce6f46b98671b0`

Foram removidos os valores preenchidos das variáveis:
- `GEMINI_API_KEY`
- `SESSION_SECRET`
- `SUPABASE_SERVICE_ROLE_KEY`
- `STRIPE_SECRET_KEY`
- `STRIPE_WEBHOOK_SECRET`
- `STRIPE_PRICE_MONTHLY_ID`
- `STRIPE_PRICE_YEARLY_ID`

A URL de banco foi substituída por um endereço local de exemplo com senha fictícia `change-me`. O arquivo continua documentando os nomes das variáveis sem carregar valores de autenticação.

### `kovi-ai/.env.ecosystem.example`

Commit: `7de941c1aec3ab18755a23206a744c235995a84e`

Foram esvaziadas as variáveis de credenciais de integração:
- `KOVI_INTERNAL_API_KEY`
- `KOVI_DOMAIN_FEDERATION_SECRET`
- `KOVIAN_FINANCE_INTERNAL_API_KEY`

Os valores de exemplo não devem ser utilizados como segredos de produção. Gere valores aleatórios independentes para cada ambiente e serviço.

## Repositórios incluídos

`tiktok-shop-app`, `kovian-fitness`, `kovi-ai`, `kovian-finance`, `kovian`, `portifolio`, `rotina-magica`, `projetos-google-studio`, `kovian-google-studio`, `Treinador_Ruan_IA`, `treinador-ruan-business`, `jarvis` e `lili-personalizados`.

## Observações específicas

- `kovian-fitness` e `kovian-finance`: os exemplos de banco e JWT usam marcadores explícitos de substituição/desenvolvimento; manter esses valores apenas como documentação e nunca copiar para produção.
- `kovi-ai`: `.env.example` mantém os campos de segredo vazios; o arquivo de ecossistema foi sanitizado nesta auditoria.
- `rotina-magica`: o exemplo mantém campos de chaves e tokens vazios.
- `jarvis`: o arquivo de exemplo não apresentou atribuições preenchidas de credenciais no trecho inspecionado.
- Os módulos de criptografia/autenticação revisados contêm lógica de gerenciamento de credenciais; não foi detectada chave estática pelos padrões aplicados.

## Risco residual e ações obrigatórias

1. **Histórico Git:** revisar o histórico completo dos repositórios públicos, especialmente arquivos que já foram removidos ou substituídos. Uma chave removida da branch atual pode continuar acessível em commits antigos.
2. **TikTok Shop:** há registro anterior de incidente/recomendação de rotação de credenciais de provedores. Confirmar a rotação no painel de cada provedor; não assumir que a remoção do código invalida uma chave.
3. **Rotação:** qualquer segredo real que tenha sido commitado deve ser revogado/rotacionado no serviço emissor, mesmo depois de removido do Git.
4. **GitHub:** habilitar Secret Scanning e Push Protection quando disponíveis para cada repositório e revisar os alertas no painel Security.
5. **CI:** adicionar Gitleaks ou ferramenta equivalente em pull requests e pushes, com baseline revisado para evitar falsos negativos.
6. **Exclusões:** manter `.env`, arquivos de credenciais, certificados, dumps e artefatos privados no `.gitignore`; versionar apenas modelos vazios e seguros.
7. **Frontend:** nunca colocar chaves privadas em variáveis `VITE_*`, pois elas são incorporadas ao bundle do navegador.

## Limitações

A ferramenta de leitura utilizada permite consultar o conteúdo versionado atual, mas não fornece acesso direto aos valores de secrets configurados no GitHub Actions nem a todos os alertas de Secret Scanning. A busca por padrões é heurística e não substitui Gitleaks/TruffleHog ou a revisão integral do histórico. Portanto, o resultado correto é **“nenhuma credencial ativa confirmada na amostra atual examinada”**, e não “garantia de ausência de segredos”.
