# Plano Gratuito Máximo — ficar ligado o máximo por semana, sem pagar

**Data:** 09/12/2026 — Lucas

## A conta

| Plataforma | Máximo grátis / semana | Por dia (média) | Limite que corta |
|---|---|---|---|
| Kaggle CPU | 168h (teórico) | 24h, em 2 sessões de 12h | Sessão máx. 12h; desliga com 20–60 min parado |
| Kaggle GPU T4x2 | 30h | 4h17min | Reset sábado 00:00 UTC; ver com `kaggle quota` |
| Kaggle TPU | 20h | 2h51min | Sessão máx. 9h |
| Hugging Face Space CPU Basic | Acordado com ping a cada 6h | — | Dorme após 48h sem visita |
| Hugging Face ZeroGPU | 5 min/dia | 5 min | Não serve para treino contínuo |

Total acelerador grátis: **50h/semana** (30h GPU + 20h TPU). CPU: **168h/semana com reinícios**.

## Rotina diária (grátis)

1. **08h–20h:** sessão Kaggle CPU (12h). Treino de regras, texto e imagem em CPU.
2. **20h–08h:** nova sessão Kaggle CPU (12h). Retomar do checkpoint — nunca reprocessar o que já foi aprovado.
3. **GPU/TPU só no treino pesado:** gastar as 30h GPU + 20h TPU ao longo da semana, em blocos de até 9–12h.
4. **Keep Alive do Space:** ping a cada 6h (já agendado aqui: vigia a cada 6h, próxima checagem hoje 11:10). Ping impede o sono de 48h, mas não conserta Space quebrado — se o health-check falhar, ver o log e reiniciar.
5. **Checkpoint a cada lote:** `saida/checkpoint_treino.json` + `saida/log_treino.jsonl` — é assim que você vê o que está sendo feito e conversa com a IA (`perguntar_ia()` no notebook).
6. **Regras do Mercado Livre:** revalidar toda semana (próxima: 16/12). Versão guardada em `saida/regras_ml_versao.json`.

## O que NÃO dá para fazer de graça

- Uma única sessão ligada 168h sem parar: não existe no Kaggle nem no HF grátis.
- Treino de GPU 24h/dia: só 30h/semana grátis.
- Space 24/7 sem ping e sem falha: o free dorme após 48h.

## Se um dia quiser pagar

- HF PRO US$ 9/mês + CPU Upgrade US$ 0,03/h = cerca de US$ 31/mês para 24/7 em CPU.
- GPU T4: US$ 0,40/h = US$ 288/mês + PRO.

## Arquivos

- Notebook v5 (32 células): `treinamento_ia_tiny_mercado_livre.ipynb`
- Vigia agendada: `keep-alive-max-free`, a cada 6h, avisa só se o Keep Alive falhar.
