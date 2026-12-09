# Mapa da estrutura do repositório

## Visão geral
Portfólio profissional e catálogo central dos projetos.

## Diretórios e arquivos principais
- `README*.md`: entrada multilíngue para recrutadores e colaboradores.
- `projects/`: estudos de caso e resumos dos projetos em destaque.
- `docs/`: catálogo, auditorias, padrões, governança, publicação e navegação.
- `.github/`: templates e workflows de manutenção.
- `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`: regras de colaboração, agentes e segurança.
- O portfólio conecta os produtos; não deve duplicar seus diretórios de código.

## Como navegar
1. Comece pelo README principal e escolha a versão em português ou inglês.
2. Leia os índices em [português](README.md) e [inglês](README.en.md).
3. Leia as [instruções para agentes e colaboradores](../AGENTS.md).
4. Consulte status, arquitetura, decisões e segurança antes de alterar.
5. Confirme comandos no manifesto real antes de executar.

## Regras de manutenção
- Esta página descreve a árvore observada; não substitui manifests, código ou configuração de deploy.
- Consulte READMEs e manifests de submódulos antes de mover arquivos.
- Não remova arquivos com hash idêntico sem rastrear consumidores em imports, HTML, CSS, manifests, CI, Docker, deploy e runtime.
- Preserve migrations aplicadas, contratos públicos e arquivos exigidos por ferramentas.
- Atualize este mapa quando diretórios ou responsabilidades mudarem.

## Estado da auditoria
Mapa baseado na árvore recursiva da branch main em 2026-12-09. Nenhum código foi movido ou excluído por esta documentação.
