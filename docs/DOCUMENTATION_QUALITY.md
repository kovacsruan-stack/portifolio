# Qualidade da documentação

## Verificação automática

O workflow `.github/workflows/docs-quality.yml` executa verificações em pull requests e pushes para `main` quando Markdown, scripts de validação ou o próprio workflow mudam.

- `scripts/check_markdown_links.py` valida destinos relativos em Markdown, sem requisições externas.
- `scripts/check_portfolio_docs.py` valida arquivos essenciais, referências nos READMEs e cobertura dos sete estudos de caso.

## Execução local

Requer Python 3.12 ou compatível:

- `python scripts/check_markdown_links.py`
- `python scripts/check_portfolio_docs.py`

## Limitações

- Links externos não são validados automaticamente.
- Fragmentos/âncoras de headings não são verificados.
- Sintaxes Markdown avançadas ou HTML podem exigir revisão manual.
- A aprovação do workflow não comprova que o conteúdo técnico está atualizado, que uma aplicação está implantada ou que seus controles de segurança foram auditados.
- O contrato documental verifica presença e referências mínimas; não substitui revisão humana de conteúdo.

Corrija links quebrados e inconsistências estruturais antes de mesclar alterações documentais.
