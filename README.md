# Treino IA — Catálogo Tiny ERP + Políticas do Mercado Livre

Ambiente de treino em Python (machine learning) para padronizar anúncios de
autopeças do Tiny ERP seguindo as políticas do Mercado Livre.

## O que tem aqui

- `treinamento_ia_tiny_mercado_livre.ipynb` — notebook v9, 34 células:
  treino do classificador de conformidade, gerador de títulos (ML 200
  caracteres / Tiny 120 caracteres), Hard Gates v3, treino interativo
  (`perguntar_ia()`), validação de imagens e atualização das regras do ML.
- `build_treinamento_notebook.py` — gerador do notebook (a fonte da verdade;
  edite aqui e regenere o `.ipynb`).
- `skills/` — skills de padronização usadas como base do treino.
- `VA05_VE05_FAMILIA_COMPLETA_dry_run.json` — dry-run parcial (17 itens) da
  família VA05/VE05, usado como dado real de treino até o catálogo completo
  estar disponível.
- `plano_gratuito_maximo.md` — plano de uso gratuito máximo (Kaggle +
  Codespaces).
- `como_subir_no_kaggle.md` — guia de upload do notebook no Kaggle.

## Como usar neste Codespaces

O ambiente já instala as dependências sozinho ao criar o Codespace
(`pip install -r requirements.txt`).

Rodar o treino completo:

```bash
jupyter nbconvert --to notebook --execute treinamento_ia_tiny_mercado_livre.ipynb --output treinamento_ia_tiny_mercado_livre.ipynb --allow-errors
```

Ou abra o `.ipynb` no VS Code e clique em Run All.

Os resultados ficam na pasta `saida/` (log, previsões, modelo, títulos,
lote dry-run e versão das regras).

## Cota gratuita

GitHub Codespaces (conta Free): 120 core-hours por mês = 60 horas numa
máquina de 2 núcleos, 15 GB de armazenamento. Sem cartão cadastrado, o uso
só é bloqueado quando a cota acaba — nunca é cobrado. O Codespace desliga
sozinho após 30 minutos sem uso; o trabalho fica salvo.

## Regras do projeto

- Treino é somente leitura / dry-run: nada é gravado no Tiny ERP.
- Títulos: padrão do Lucas — nome da peça, marca, SKU, modelo compatível e
  todos os anos ano a ano (ex.: AE354JSTD, 111 caracteres).
- Mercado Livre: título de autopeças até 200 caracteres; Tiny: até 120.
