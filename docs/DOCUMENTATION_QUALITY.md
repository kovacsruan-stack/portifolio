# Qualidade da documentação

## Verificação automática de links locais

O workflow `.github/workflows/docs-quality.yml` executa `scripts/check_markdown_links.py` em pull requests e pushes para `main` quando arquivos Markdown ou o próprio verificador mudam.

O script verifica destinos relativos em Markdown dentro dos READMEs principais, `docs/` e `projects/`. Ele não faz requisições externas: disponibilidade de sites, demos e serviços externos deve ser verificada separadamente.

## Limitações intencionais

- Links externos não são validados automaticamente.
- Fragmentos/âncoras de headings não são verificados.
- Links em sintaxes Markdown avançadas ou HTML podem exigir revisão manual.
- A aprovação do workflow não comprova que o conteúdo técnico está atualizado ou que uma aplicação está implantada.

## Execução local

Requer Python 3.12 ou compatível:

```bash
python scripts/check_markdown_links.py
```

Corrija links quebrados antes de mesclar alterações documentais.
