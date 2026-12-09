# Notebook pronto — como subir no Kaggle

**Arquivo do notebook:** `treinamento_ia_tiny_mercado_livre.ipynb` — v8, 34 células, testado de ponta a ponta com **0 erros** (última validação 09/12/2026).

## O que o notebook já tem pronto

- Treino com os dados do Tiny (usa `catalogo_tiny_full_cache.jsonl` ou o dry-run VA05/VE05 quando o catálogo completo não está junto) + políticas do Mercado Livre.
- Classificador de conformidade (TF-IDF + Regressão Logística) e gerador de títulos ML 200 / Tiny 120.
- Seu padrão de título decidido: `[Nome] [MARCA] [SKU] [STD] [Montadora + Modelos + Motor] [Anos ano a ano]` — exemplo AE354JSTD, 111 caracteres.
- Regras do ML corrigidas (v8), adaptação semanal automática e registro de adaptações em `saida/adaptacoes_ml.jsonl`.
- Treino visível: log em `saida/log_treino.jsonl`, `perguntar_ia()`, validação de fotos e checkpoint/resume.
- Nada escreve no Tiny. Tudo é dry-run.

## Para subir (quando o editor do Kaggle voltar a abrir)

1. No Kaggle, logado como lucasreis1: **Create → Notebook**.
2. No editor: **File → Import Notebook** e escolha o arquivo `treinamento_ia_tiny_mercado_livre.ipynb`.
3. Se aparecer o erro “Algo deu errado e esta página saiu do ar!”, recarregue a página e tente de novo. Se persistir, espere um pouco e tente mais tarde — o erro é do editor do Kaggle, não do arquivo (o arquivo foi validado aqui com 0 erros).
4. **Settings do notebook:** Accelerator = **None (CPU)** para o treino de regras (fica ligado o máximo de tempo grátis, até 12h por sessão). Use **GPU T4** só para o treino pesado do classificador — cota desta semana: GPU 0/30h, TPU 0/20h.
5. **Run All** e acompanhe o log. Os resultados caem na pasta `saida/` (títulos, previsões, modelo, lote dry-run, regras).
6. Antes de fechar a sessão, rode a célula de checkpoint (`salvar_checkpoint()`) para retomar de onde parou na próxima sessão.

## Quando tiver o catálogo completo do Tiny

Suba o arquivo `catalogo_tiny_full_cache.jsonl` como Dataset privado no Kaggle e anexe ao notebook (Add Data). O notebook passa a treinar com os seus dados completos no lugar dos exemplos de demonstração.

## Plano gratuito máximo (resumo)

- Kaggle CPU: até 168h/semana em sessões de 12h, com checkpoint e retomada.
- GPU 30h/semana + TPU 20h/semana só para treino pesado.
- Regras do ML: revalidação toda segunda, com adaptação automática do padrão.
- Detalhes em `plano_gratuito_maximo.md`.
