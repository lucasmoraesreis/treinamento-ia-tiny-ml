# Comando Antigravity — Novo mapa offline + dry-run das bronzinas

**Pronto para colar no Antigravity. Não grava nada no Tiny. Somente leitura + dry-run.**

Contexto: anéis de segmento fechados 100% (63/63, lotes 1, 2 e 3, todos RAW_OK). Acumulado padronizado: 184 produtos (94 VA05*/VE05* + 5 BC733J* + 21 AE/BL + 63 anéis). Coletor PID 8492 em 3.092 / 14.461 (21,4%), grupo B. Cache saltou de 1.398 para 3.092 itens — há uma nova onda de METAL LEVE / METALLEVE com estoque positivo ainda não mapeada.

---

## Comando para colar

```
Execute uma varredura estritamente 100% OFFLINE (ZERO chamadas à API do Tiny para não disputar rate limit com o coletor PID 8492, TINY_WRITE_ENABLED=false, core/validator.py 100% intocado, METALPARTS: False), lendo exclusivamente catalogo_tiny_full_cache.jsonl, catalogo_tiny_progress.json, rotina_diaria_multimarca.json e AUDITORIA_GERAL_TINY_dry_run.json.

PASSO 1 — NOVO MAPA (cache com 3.092 itens)
Mapeie todo o estoque positivo novo no cache que ainda NÃO foi padronizado, por subfamília, nesta ordem de prioridade:
1. BRONZINAS DE BIELA (BB*)
2. BRONZINAS DE MANCAL (BC* e SBC*)
3. BUCHAS
4. CAMISAS
5. Eventuais novos ANÉIS DE SEGMENTO que tenham entrado no cache depois do Lote 3

Exclua do mapa tudo que já foi padronizado (184 produtos): 94 VA05*/VE05*, 5 BC733J*, 21 AE/BL e 63 anéis dos Lotes 1, 2 e 3. Confira a exclusão em rotina_diaria_multimarca.json e nos arquivos de apply_result já existentes. Não reprocesse item já gravado.
Para cada SKU mapeado, traga: id_tiny, sku, marca atual, saldo, preço, preço_custo, unidade atual, NCM atual, dimensões e pesos atuais, descrição atual (tem HTML? sim/não), e se é clone /PVK ou duplicado.

PASSO 2 — ATUALIZAR OS CSVs DE RISCO (sobre o cache atual, sem API)
Regere ESTOQUE_NEGATIVO.csv (todos os itens com saldo < 0, ordenados do menor saldo para o maior) e PRECO_ZERADO.csv (todos com preco == 0, com os de saldo != 0 no topo). Últimos valores conhecidos: 112 com estoque negativo e 208 com preço zerado — confirme se mudaram com o cache em 3.092 itens.
Isole fora de qualquer lote, em isolados_manual: todos os clones /PVK, produtos de teste (ex.: 9999999) e duplicados. Nunca inative nem exclua nada nesta etapa — só isolar e listar.

PASSO 3 — DRY-RUN DO LOTE 1 DE BRONZINAS (22 SKUs)
Monte o dry-run validado do primeiro lote: 22 SKUs de bronzinas (priorizar BB* de biela, depois BC*/SBC* de mancal) com estoque positivo, seguindo o padrão decidido pelo Lucas:
- Título: [Nome da peça] [MARCA] [SKU] [STD/Sobremedida] [Montadora + Modelos + Motor] [Todos os anos compatíveis, ano a ano, sem resumo], no máximo 120 caracteres, palavras inteiras. Exemplo oficial do padrão: "Arruela Encosto MAHLE AE354JSTD STD Hyundai HR Kia Bongo K2500 2.5 D4CB 2013 2014 2015 2016 2017 2018 2019 2020" (111 caracteres).
- Sobremedida logo depois do SKU: STD, 0,10mm, 0,25mm, 0,30mm, 0,50mm, 0,80mm, 1,00mm — nunca antes da marca. Atenção: motores Citroën/Peugeot 1.6 16V TU5JP4 usam escalonamento 0,30/0,80 (não 0,25/0,75), como já validado na família BC733J*.
- Medida em mm no título: bronzina = diâmetro do munhão (colo) ajustado à sobremedida — o diâmetro DIMINUI quando a sobremedida aumenta (ex.: BC733J* STD 49,98 mm até 1,00 mm 48,98 mm). Valide cada medida em catálogo oficial (Mahle/Metal Leve, KS, Takao). Sem 2 fontes consistentes, marque BLOQUEADO_REVISAO_MANUAL e NÃO invente medida, ano, aplicação ou compatibilidade.
- Descrição 100% texto puro, zero HTML/Markdown: ficha técnica completa (diâmetro do munhão, alojamento, quantidade de peças/mancais, equivalências OEM com a referência de família STD rotulada como "(ref. família STD)" quando for o caso), compatibilidade auditada ano a ano, conteúdo exato da embalagem.
- NCM bronzinas: 8483.30.29. Marca em maiúsculas, sem fundir palavras (METAL LEVE, nunca METALLEVE) — mas NUNCA altere a marca de um cadastro quando o GTIN provar outra marca (caso AE354JSTD: GTIN 7894766686829 = MAHLE, marca mantida MAHLE). Se houver divergência de marca, bloqueie o item e avise, não corrija por conta própria.
- Unidade coerente: JG para jogos, UN para unitários. Código de jogo (ex.: AE...J..., BC...J) cadastrado como UN trava em BLOQUEADO_UNIDADE_UN — sinalize a conversão UN → JG para aprovação humana.
- Embalagem tipoEmbalagem="2", dimensões e pesos acima de zero, caixa maior que a peça: referência bronzina 12.6 x 4.5 x 25.0 cm, peso líquido 0,220 kg / bruto 0,252 kg (padrão validado na BC733J*). Elimine cubos inflados (15x15x15, 10x10x10) que encarecem o frete.
- Campos intocados: nunca altere preco, preco_custo, codigo (SKU), gtin (EAN) nem localizacao.
- Alertas obrigatórios: preco <= 0, preco_custo <= 0, saldo < 0.

Valide os 22 payloads em core/validator.py (sem modificar o arquivo) e entregue tabela Antes x Depois completa. Salve METAL_LEVE_BRONZINAS_MAPA.json, METAL_LEVE_BRONZINAS_LOTE1_dry_run.json e METAL_LEVE_BRONZINAS_LOTE1_relatorio.md.

PARE AQUI. Não grave nada no Tiny. Aguarde minha confirmação explícita para gravar o Lote 1, com before_snapshot individual e READ-AFTER-WRITE (fresh=True) conferindo RAW_OK.
```

---

## O que conferir quando o Antigravity responder

- [ ] Mapa cobre BB*, BC*/SBC*, buchas, camisas e novos anéis — e exclui os 184 já padronizados.
- [ ] CSVs de risco atualizados (estoque negativo e preço zerado) com os números novos.
- [ ] Dry-run do Lote 1 com 22 bronzinas, todos APROVADOS no validator, tabela Antes x Depois completa.
- [ ] Nenhum item com medida, ano ou aplicação inventada — os sem fonte oficial estão em BLOQUEADO_REVISAO_MANUAL.
- [ ] Nenhum clone /PVK dentro do lote; nenhum preço, custo, SKU, GTIN ou localização alterado.
- [ ] Coletor PID 8492 continua rodando sem erro de rate limit (progresso em catalogo_tiny_progress.json).
- [ ] TINY_WRITE_ENABLED=false confirmado ao final.

## Lembrete do painel web (em paralelo, sem disputar a API)

Inativar sem excluir, conferindo o saldo físico antes: 839535835 (STA7224-100-PVK, saldo 3, R$ 0,00 → principal 839535831), 873174113 (AE354JSTD/PVK, saldo 1 → principal 885105476), 888169539 (GA8146050-PVK → principal 839534025), 889018833 (GL7495-STD-PVK → principal 839534070). Depois: 3 NF-e pendentes em Vendas → Notas Fiscais e o teto de 25.000 anúncios.
