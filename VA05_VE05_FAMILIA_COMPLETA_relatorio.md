# VA05 / VE05 — Família Completa — Dry-run (somente leitura)

**Data:** 2026-12-07 — America/Sao_Paulo  |  **Dry-run:** sim  |  **TINY_WRITE_ENABLED=false**  |  **METALPARTS: False**

**core/validator.py: 100% intocado — não localizado neste ambiente, não modificado, não executado, não simulado.**

## ⚠️ Bloqueio honesto — leitura ao vivo no Tiny NÃO foi executada

Neste ambiente não foram encontrados:

- `AUDITORIA_GERAL_TINY_dry_run.json`
- `catalogo_tiny_full_cache.jsonl`
- `core/validator.py`
- Conector Tiny ERP, token ou credencial Tiny
- Coletor PID 17680 rodando (não há disputa de rate limit porque não há coletor aqui)

Por isso **nenhuma chamada `produto.obter.php`, nenhuma pesquisa `VA05` / `VE05` na API e nenhuma escrita no Tiny foram feitas**. Nenhum estoque, preço, título atual, descrição atual, LxAxC ou peso foi inventado — todos estão como **NÃO LIDO** no JSON.

O que foi feito nesta rodada, somente leitura: pesquisa web no catálogo Mahle / Metal Leve para medidas e aplicações, e montagem da tabela Antes × Depois com **Antes = NÃO LIDO** e **Depois = PROPOSTA**.

Para completar: enviar o token / acesso ao Tiny, ou subir `AUDITORIA_GERAL_TINY_dry_run.json` + `catalogo_tiny_full_cache.jsonl` + `core/validator.py`. Só então a leitura ao vivo com `fresh=True` e espaçamento conservador pode rodar.

## Tabela consolidada — Antes × Depois

| Item | SKU / Tiny ID | Estoque | Antes (Tiny) | Depois — título proposto | Medida mm | Status |
|---|---|---|---|---|---|---|
| kit | VA0590170-VE0590171 / ID — | NÃO LIDO | NÃO LIDO | Kit 8 Valvulas Ford Ka Courier Fiesta 1.0 8V Rocam Adm 32,45mm Esc 28,10mm Metal Leve (85 chars) | Adm 32,45x5,98x111,10mm / Esc 28,10x5,96x110,65mm | PROPOSTA_PARCIAL - aguardar leitura ao vivo |
| kit | VA0590174-VE0590175 / ID — | NÃO LIDO | NÃO LIDO | Kit 8 Valvulas Ford Courier Ecosport Fiesta 1.6 8V Rocam Adm 40,00mm Esc 34,00mm Metal Leve (91 chars) | Adm 40,00x5,97x109,50mm / Esc 34,00x5,96x109,86mm | PROPOSTA_PARCIAL - aguardar leitura ao vivo |
| kit | VA0591722-VE0591723 / ID — | NÃO LIDO | NÃO LIDO | Kit 12 Valvulas Ford Ka 1.0 12V 2014 2015 2016 2017 2018 2019 2020 Adm 27,20mm Esc 22,95mm (90 chars) | Adm 27,20x4,96x96,20mm / Esc 22,95x4,95x98,50mm | PROPOSTA_PARCIAL - aguardar leitura ao vivo |
| kit | VA0511425-VE0511426 / ID — | NÃO LIDO | NÃO LIDO | Kit 2 Valvulas Honda Titan Fan Bros 150 2009 2010 2011 2012 2013 2014 2015 Adm 30,00mm Esc 26,00mm (98 chars) | Adm 30,00x4,99x83,40mm / Esc 26,00x4,97x82,60mm | PROPOSTA_PARCIAL - aguardar leitura ao vivo |
| kit | VA0511477-VE0511478 / ID — | NÃO LIDO | NÃO LIDO | Kit 2 Valvulas Honda CG Fan 125 Adm 26,99mm Esc 23,03mm Metal Leve (66 chars) | Adm 26,99x4,98x83,61mm / Esc 23,03x4,96x82,48mm | PROPOSTA_PARCIAL - aguardar leitura ao vivo |
| kit | VA0511634-VE0511635 / ID — | NÃO LIDO | NÃO LIDO | PENDENTE — sem medida real | Adm ? / Esc ? | BLOQUEADO - aguardar pesquisa Mahle + leitura ao vivo |
| kit | VA0511696-VE0511697 / ID — | NÃO LIDO | NÃO LIDO | Kit 2 Valvulas Honda Titan Fan Bros Start 160 Adm 30,00mm Esc 26,00mm Metal Leve (80 chars) | Adm 30,00x4,98x87,15mm / Esc 26,00x4,96x86,50mm | PROPOSTA_PARCIAL - aguardar leitura ao vivo |
| kit | VA0511724-VE0511725 / ID — | NÃO LIDO | NÃO LIDO | PENDENTE — sem medida real | Adm ? / Esc ? | BLOQUEADO - aguardar pesquisa Mahle + leitura ao vivo |
| kit | VA0511726-VE0511727 / ID — | NÃO LIDO | NÃO LIDO | PENDENTE — sem medida real | Adm ? / Esc ? | BLOQUEADO - aguardar pesquisa Mahle + leitura ao vivo |
| kit | VA0521673-VE0521674 / ID — | NÃO LIDO | NÃO LIDO | PENDENTE — sem medida real | Adm ? / Esc ? | BLOQUEADO - aguardar pesquisa Mahle + leitura ao vivo |
| kit | VA0521712-VE0521713 / ID — | NÃO LIDO | NÃO LIDO | PENDENTE — sem medida real | Adm ? / Esc ? | BLOQUEADO - aguardar pesquisa Mahle + leitura ao vivo |
| kit | VA0520199-VE0520200 / ID — | NÃO LIDO | NÃO LIDO | Kit 2 Valvulas Yamaha YBR Factor XTZ 125 Esc 22,00mm Adm a confirmar Metal Leve (79 chars) | Adm ? / Esc 22,00x5,00x63,50mm | PROPOSTA_PARCIAL - aguardar VA0520199 + leitura ao vivo |
| correcao_unitario | VE0510196 / ID 839536765 | NÃO LIDO | NÃO LIDO | Valvula Escape Honda Titan 125 2002 2003 2004 2005 2006 2007 2008 24,94x5,00x92,30mm (84 chars) | 24,94x5,00x92,30mm | PROPOSTA_PRONTA_PARA_APROVACAO - aguardar leitura ao vivo para confirmar titulo atual |
| correcao_unitario | VA0510195 / ID 839536346 | NÃO LIDO | NÃO LIDO | Valvula Admissao Honda Titan 125 2002 2003 2004 2005 2006 2007 2008 29,00x5,00x93,40mm (86 chars) | 29,00x5,00x93,40mm | PROPOSTA_PRONTA_PARA_APROVACAO - aguardar leitura ao vivo |
| correcao_unitario | VE0591472 / ID 839536867 | NÃO LIDO | NÃO LIDO | Valvula Escape Ford Sigma 1.5 1.6 16V 2009 2010 2011 2012 2013 2014 2015 2016 2017 2018 2019 2020 24,10x5,96x101,40mm (117 chars) | 24,10x5,96x101,40mm | PROPOSTA_PRONTA_PARA_APROVACAO - aguardar leitura ao vivo |
| correcao_unitario | VE0590065X4 / ID 841944243 | 0,00 JG (ao vivo) | Jogo 4 Válvulas Escape METAL LEVE VE0590065X4 STD VW Gol Parati Saveiro AP 1.6 1.8 1994–2000 (117 chars, sem mm) | Jogo 4 Valvulas Escape VW AP 1.6 1.8 2.0 1994 1995 1996 1997 1998 1999 2000 2001 2002 2003 2004 2005 33,20x8,00x91,20mm (119 chars) | 33,20x8,00x91,20mm (Tiny ao vivo) | CORRECAO_PRONTA_PARA_APROVACAO - ver VE0590065X4_correcao_pronta.md; nada gravado |
| diagnostico | VE0570023 / ID 852785158 | 8 | NÃO LIDO | Valvula Escape Perkins 4236 4248 6354 Q20B 36,60x9,45x123,00mm Metal Leve VE0570023 (83 chars) | 36,60x9,45x123,00mm | DIAGNOSTICO_PRONTO - aguardar decisao marca/aplicacao + leitura ao vivo |

## Divergências que travam a gravação — decidir antes de aprovar

1. **VE0590065X4 — ID 841944243:** RESOLVIDO A FAVOR DO TINY. Descrição ao vivo confirma **33,20x8,00x91,20mm** (não 33,00x7,94x90,80mm do catálogo). Título corrigido pronto, **119 caracteres**, com 2.0 e anos 1994–2005: "Jogo 4 Valvulas Escape VW AP 1.6 1.8 2.0 1994 ... 2005 33,20x8,00x91,20mm". Para caber, os modelos (Gol, Parati, Saveiro etc.) saíram do título e ficam na descrição. Descrição em texto puro pronta. Ver `VE0590065X4_correcao_pronta.md`. Nada gravado — aguardando "aplica".

2. **VE0591472 — ID 839536867:** catálogo Mahle diz **24,10x5,96x101,40mm**. Riosulense indica 101,50mm (diferença de 0,10mm). Usei 101,40mm do catálogo. Título proposto com 12 anos individuais (2009–2020) + medida completa: **117 caracteres, dentro de 120**. Não resumi os anos sem sua aprovação.

3. **VE0570023 — ID 852785158, estoque informado 8:** diagnóstico web indica **Perkins 4236 / 4248 / 6354 / Q20B, 36,60x9,45x123,00mm, MAHLE METAL LEVE**, aplicação agrícola (Massey Ferguson 265, 270, 272, 275, 285, 290, 296, 297, CBT 8240/8260). **Não é Ford/moto.** Par: VA0570024. NCM provável 8409.99.14 (diesel), a confirmar — não 8409.91.14 sem confirmação fiscal.

## Medidas Mahle verificadas nesta rodada

- VA0590170 32,45x5,98x111,10mm / VE0590171 28,10x5,96x110,65mm — Rocam 1.0 8V, kit 8 válvulas
- VA0590174 40,00x5,97x109,50mm / VE0590175 34,00x5,96x109,86mm — Rocam 1.6 8V, kit 8 válvulas
- VA0591722 27,20x4,96x96,20mm / VE0591723 22,95x4,95x98,50mm — Ka 1.0 12V 3 cil, kit 12 válvulas
- VA0511425 30,00x4,99x83,40mm / VE0511426 26,00x4,97x82,60mm — Titan/Fan/Bros 150 2009–2015, kit 2 válvulas
- VA0511477 26,99x4,98x83,61mm / VE0511478 23,03x4,96x82,48mm — CG Fan 125 2009->, kit 2 válvulas
- VA0511696 30,00x4,98x87,15mm / VE0511697 26,00x4,96x86,50mm — Titan/Fan/Bros/Start 160, kit 2 válvulas
- VA0510195 29,00x5,00x93,40mm / VE0510196 24,94x5,00x92,30mm — Titan 125 2002–2008
- VE0520200 22,00x5,00x63,50mm — YBR/Factor/XTZ 125 (VA0520199 pendente)
- VA0591471 30,10x5,97x99,00mm / VE0591472 24,10x5,96x101,40mm — Sigma 1.5/1.6 16V

## Pendentes — sem medida, não inventar

- VA0511634 / VE0511635
- VA0511724 / VE0511725
- VA0511726 / VE0511727
- VA0521673 / VE0521674
- VA0521712 / VE0521713
- VA0520199 (admissão do par com VE0520200)
- Todos os unitários VA05* além dos pares listados — não enumerável sem leitura ao vivo no Tiny

## Hard gate — status nesta rodada

- **medida_mm_no_titulo_ok:** parcial onde a medida Mahle foi verificada; bloqueado onde não foi.
- **anos_no_titulo_ok:** pendente na maioria — anos individuais só podem ser fechados após leitura ao vivo + catálogo.
- **descricao_ok:** pendente — descrição 100% texto puro só pode ser validada após leitura ao vivo.
- **estrutura_ok:** pendente — marca/NCM/unidade/embalagem/pesos só após leitura ao vivo.
- **validator.py:** NÃO EXECUTADO — arquivo não localizado, não simular aprovação.

## Duplicados isolados — fora de escrita

- 893291650 — isolado, sem escrita, conforme solicitado.

## Próximo passo — aguardando sua confirmação explícita

Nada foi gravado no Tiny. Para avançar, confirme:

1. Qual medida vale para VE0590065X4: 33,00x7,94x90,80mm (catálogo) ou 33,20x8,00mm (sua)?
2. VE0591472: manter 12 anos individuais mesmo que estoure 120 chars, ou autorizar encurtamento de outro trecho do título?
3. VE0570023: confirma Perkins agrícola + NCM 8409.99.14?
4. Como me dá acesso ao Tiny (token / arquivos / validator.py) para a leitura ao vivo?

Só após sua confirmação explícita eu rodo a leitura ao vivo e preparo a gravação.


## Verificação ao vivo — 2026-12-07 11:02 -03 — ID 841944243 VE0590065X4

Produto aberto no ERP da Olist a partir da lista de produtos. Somente leitura, nada alterado/salvo.

- Título atual (117 chars): Jogo 4 Válvulas Escape METAL LEVE VE0590065X4 STD VW Gol Parati Saveiro AP 1.6 1.8 1994 1995 1996 1997 1998 1999 2000
- Estoque: 0,00 JG | Preço venda: R$ 126,92 | Custo: R$ 75,99 | Marca: METAL LEVE | NCM: 8409.91.14 | Unidade: JG
- Dimensões: 16,0 x 8,0 x 20,0 cm | Peso líquido 0,360 kg / bruto 0,420 kg
- Medida ao vivo na descrição: cabeça 33,20mm, haste 8,00mm, comprimento 91,20mm — confirma a medida informada pelo Lucas (33,20x8,00mm) e diverge do catálogo Mahle (33,00x7,94x90,80mm).
- Incorreto: título sem medida em mm; título omite 2.0, 2001-2005 e vários modelos da descrição; descrição TEM HTML (<p> com <br>); Nº de volumes 0; estoque 0 com 3 anúncios ativos no Mercado Livre; ficha técnica vazia; GTIN vazio; preço de compra R$ 0,00.
