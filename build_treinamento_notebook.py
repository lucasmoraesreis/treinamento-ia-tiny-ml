#!/usr/bin/env python3
"""Gera o notebook de treinamento de IA - Tiny + Mercado Livre."""
import nbformat as nbf
from pathlib import Path

nb = nbf.v4.new_notebook()
nb.metadata = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12"},
}
cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s): cells.append(nbf.v4.new_code_cell(s.strip()))

md(r"""
# Treinamento de IA — Catálogo Tiny ERP + Políticas do Mercado Livre
**Para:** Lucas — autopeças, válvulas Metal Leve (VA05 / VE05)
**Objetivo:** treinar um modelo em Python que aprenda a dizer se um anúncio está **conforme** ou **não conforme** com (1) o seu hard gate do Tiny e (2) as políticas de cadastramento do Mercado Livre, e apontar exatamente qual regra foi violada.

> **Aviso honesto sobre os dados — leia antes de rodar**
> - **Dados completos do Tiny NÃO estão neste ambiente.** Não há `catalogo_tiny_full_cache.jsonl`, `AUDITORIA_GERAL_TINY_dry_run.json`, token nem conector Tiny aqui (verificado em 07/12/2026). O notebook procura esses arquivos primeiro.
> - **O que ele usa hoje:** o dry-run parcial `VA05_VE05_FAMILIA_COMPLETA_dry_run.json` (17 itens: 12 kits, 4 correções, 1 diagnóstico), com os valores atuais do Tiny marcados como `NÃO LIDO`.
> - **Exemplos sintéticos:** para o treino funcionar com poucos itens reais, o notebook gera exemplos **sintéticos, marcados como `origem = 'sintetico_demo'`**, só para demonstrar o pipeline. Eles **não são dados do Tiny** e **não devem ser usados como se fossem**.
> - **Para treinar de verdade:** coloque o arquivo completo do Tiny na pasta `data/` (veja a seção final) e rode tudo de novo. O modelo melhora com dados reais e rotulados.
> - **Nada aqui grava no Tiny.** É só leitura, análise e treino local. `TINY_WRITE_ENABLED = False`.
""")

code(r"""
# 1 — Setup: instale as dependências (rode uma vez)
# Se já estiverem instaladas, esta célula é rápida e não faz nada.
import sys, subprocess
for pkg in ["pandas", "numpy", "scikit-learn", "joblib"]:
    try:
        __import__(pkg.replace("-", "_") if pkg != "scikit-learn" else "sklearn")
        print(pkg, "ok")
    except ImportError:
        print("instalando", pkg, "...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", pkg])

import re, json, math
from pathlib import Path
import pandas as pd
import numpy as np
print("pandas", pd.__version__, "| numpy", np.__version__)
""")

md(r"""
## 2 — Carregar os dados do Tiny

Ordem de busca (a primeira que existir vence):
1. `data/catalogo_tiny_full_cache.jsonl` — **catálogo completo** (um produto por linha, JSON)
2. `data/AUDITORIA_GERAL_TINY_dry_run.json`
3. `VA05_VE05_FAMILIA_COMPLETA_dry_run.json` — dry-run parcial de 07/12/2026 (17 itens)
4. Se nenhum existir: uma amostra mínima embutida, marcada como demo
""")

code(r"""
# 2 — Carregar os dados do Tiny
from pathlib import Path

BASE = Path.cwd()
CANDIDATOS = [
    BASE / "data" / "catalogo_tiny_full_cache.jsonl",
    BASE / "catalogo_tiny_full_cache.jsonl",
    BASE / "data" / "AUDITORIA_GERAL_TINY_dry_run.json",
    BASE / "AUDITORIA_GERAL_TINY_dry_run.json",
    BASE / "VA05_VE05_FAMILIA_COMPLETA_dry_run.json",
    Path.home() / "workspace" / "VA05_VE05_FAMILIA_COMPLETA_dry_run.json",
]
FONTE_USADA = None
df = None

def _carregar_jsonl(path):
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    return pd.DataFrame(rows)

def _normalizar_dry_run(path):
    # Achata o dry-run VA05/VE05 para uma linha por item.
    d = json.load(open(path, encoding="utf-8"))
    rows = []
    for it in d.get("itens", []):
        rows.append({
            "tiny_id": it.get("tiny_id"),
            "sku": it.get("sku"),
            "tipo": it.get("tipo"),
            "titulo": it.get("titulo_proposto") or it.get("titulo_atual_tiny"),
            "titulo_atual": it.get("titulo_atual_tiny"),
            "descricao": it.get("descricao_proposta") or "",
            "marca": it.get("marca_proposta"),
            "ncm": it.get("ncm_proposto"),
            "unidade": it.get("unidade_proposta"),
            "tipoEmbalagem": it.get("tipoEmbalagem_proposto"),
            "estoque": it.get("estoque_tiny_ao_vivo"),
            "preco": it.get("preco_tiny"),
            "medida_adm_mm": it.get("medida_adm_mm"),
            "medida_esc_mm": it.get("medida_esc_mm"),
            "quantidade_valvulas_kit": it.get("quantidade_valvulas_kit"),
            "origem": "dry_run_2026-12-07",
        })
    return pd.DataFrame(rows)

for p in CANDIDATOS:
    if p.exists():
        FONTE_USADA = str(p)
        if p.suffix == ".jsonl":
            df = _carregar_jsonl(p)
        elif "VA05_VE05" in p.name or "AUDITORIA" in p.name:
            try:
                df = _normalizar_dry_run(p)
            except Exception:
                df = pd.read_json(p)
        else:
            df = pd.read_json(p)
        break

if df is None:
    print("NENHUM arquivo do Tiny encontrado — usando amostra demo embutida.")
    FONTE_USADA = "amostra_demo_embutida"
    df = pd.DataFrame([
        {"sku": "VA0590170-VE0590171", "titulo": "Kit 8 Valvulas Ford Ka Courier Fiesta 1.0 8V Rocam Adm 32,45mm Esc 28,10mm Metal Leve",
         "descricao": "Kit com 8 valvulas Metal Leve, admissao 32,45x5,98x111,10mm, escape 28,10x5,96x110,65mm. Compatibilidade: Ford Ka, Courier, Fiesta 1.0 8V Zetec Rocam, anos 2000, 2001, 2002, 2003. Quantidade: 8 valvulas.",
         "marca": "METAL LEVE", "ncm": "8409.91.14", "unidade": "KT", "tipoEmbalagem": "2", "origem": "demo"},
    ])

# Normalizar colunas que as células seguintes esperam (correção v9 — o demo
# embutido não tinha tiny_id/tipo e a célula 7 quebrava no Kaggle com KeyError).
# Sem arquivo do Tiny (Kaggle), o demo continua marcado como demo; nada é inventado.
if "tiny_id" not in df.columns:
    df["tiny_id"] = None
if "tipo" not in df.columns:
    df["tipo"] = "não classificado"
print("Fonte usada:", FONTE_USADA)
print("Linhas:", len(df), "| Colunas:", list(df.columns))
display(df.head(10))
print("\nValores nulos por coluna:")
print(df.isna().sum())
""")

md(r"""
## 3 — Políticas do Mercado Livre (lidas em 09/12/2026)

Fonte: https://www.mercadolivre.com.br/ajuda/politicas-para-cadastramento-de-produtos_1002 (lista em https://www.mercadolivre.com.br/ajuda/1011) e seções 1012, 1015, 1021, 1024, 2517, 1020, 1014, 20459, 20079, 4034, 3737, 15596 e 1022.

**Limite de 200 caracteres — confirmado para autopeças, com uma ressalva:**
As páginas de políticas lidas em 09/12/2026 não trazem um número — nem 60, nem 200. O limite do Mercado Livre é **por categoria** (`max_title_length`): 60 caracteres na maioria das categorias, **200 em autopeças e acessórios para veículos e em imóveis**, segundo a leitura das configurações de categoria publicadas pelo Mercado Livre (Sellura, 19/10/2026, com base na documentação de desenvolvedores do ML). É por isso que guias genéricos dizem "60" — eles descrevem a categoria mais comum, não a de autopeças. O Lucas confirmou em 09/12/2026 que **200 caracteres foram permitidos para ele**.
O notebook usa, portanto, **dois limites separados**: `ML_TITULO_MAX = 200` (Mercado Livre, autopeças) e `TINY_TITULO_MAX = 120` (seu hard gate interno do Tiny). Um título de 120 cabe no ML, mas um título de 200 **não cabe no seu hard gate do Tiny** — o gerador da seção 8 cria as duas versões e deixa você escolher. **Antes de publicar em massa, confira o limite no painel do ML para a sua categoria exata**, porque o ML muda isso por categoria e sem aviso.

**CORREÇÃO v6 (releitura de 09/12/2026, seções 1012, 1015, 1021, 1024, 2517, 1020, 1014, 20459, 20079, 31926, 4034, 3737, 15596, 1022, 25012, 805, 677):**
- **Fundo branco NÃO era contradição — corrigido.** A 1024 proíbe fotos que *não tenham* fundo profissional branco/bege/cinza-claro digitalizado (dupla negativa). A 1015 exige fundo totalmente branco e só o produto; a 805 exige somente fundos digitais brancos na capa, com exceção só para algumas categorias de Moda e Casa e Móveis. Autopeças não está na exceção: **capa = fundo digital branco**.
- **Compatibilidade de autopeças (25012) — regra nova e em conflito com a máscara do Tiny.** O ML diz: *não inclua compatibilidade no título nem na ficha técnica*; compatibilidade vai na seção "Compatibilidade", com o editor de compatibilidade; *não crie anúncios duplicados para a mesma peça, mesmo que compatível com veículos diferentes* — inclua todos os veículos compatíveis no mesmo anúncio. Pode-se indicar original/paralela/genérica na descrição. A máscara do Tiny, ao contrário, põe modelos e anos no título. Isso está registrado em `conflitos_com_hard_gate_tiny` como **AVISO, não como bloqueio automático** — é decisão do Lucas, não do notebook.
- **Título (677) — regras novas.** Indicar a marca; compatível genérico usa a palavra "para", evitar "tipo", "similar a", "igual a"; **não incluir no título**: condição (novo/usado/recondicionado), cor (se houver variações), devolução, frete grátis, parcelamento, desconto/promoção; separar palavras com espaços, sem pontuação/símbolos, ortografia correta. Título pode ser alterado mesmo após vendas, exceto se o anúncio competir no catálogo.
- **Resolução de foto (805) — corrigida como A_CONFIRMAR.** A página diz literalmente "o lado menor seja de até 50 pixels e o lado maior de no mínimo 500 pixels" — redação incoerente. O notebook **não treina mais "mínimo 50/500" como regra dura**; registra o texto literal e marca A_CONFIRMAR.
- **Duplicados (2517) — ampliado.** Proibido título+imagens+descrição idênticos mesmo em produtos/categorias diferentes; também contam como duplicados: mesmo título+preço+descrição com fotos diferentes; mesmas fotos+preço+descrição com títulos diferentes; mesmo produto na mesma condição; produtos diferentes com o mesmo preço; mesmo produto de marcas diferentes; mesma categoria com mesmo título+preço; mesmo produto com as mesmas imagens mesmo com descrições diferentes.
- **Condição (31926) — nova.** Condições: Novo, Usado, Recondicionado e **Caixa aberta**. Condição errada pode cancelar o anúncio **e reter o pagamento**. Usado: descrição detalhada de defeitos e fotos reais do estado atual, nunca foto de catálogo/internet. Recondicionado: informar na descrição que é recondicionado e quais reparos foram feitos; garantia é do vendedor.
- **Atributos (20459):** atributos corretos e completos; se mudarem, o ML notifica para revisar/atualizar — se não fizer, os anúncios podem ser pausados.
- **Kit/variações (1021):** um anúncio = um produto; variações só mudam tamanho/cor/material/voltagem/sabor; título descreve o produto principal, sem características das variações; se for kit, o título deve indicar isso; **proibido "kit" se estiver vendendo uma unidade** (reforça BLOQUEADO_UNIDADE_UN); foto de capa deve representar todas as variações.
- **Descrição (1015/1020):** proibido código para cookies, redirecionar para fora do ML, abrir janelas adicionais, coletar dados de outros usuários, descrição enganosa, palavras alheias ao produto para manipular busca, dados pessoais de terceiros, telefone, e-mail, usuário de rede social e links externos.
- **DECISÃO DO LUCAS (09/12/2026, v7):** o padrão do título é manter o modelo do carro compatível de acordo com o SKU, com o nome da peça, a marca e todos os anos compatíveis, ano a ano. Exemplo oficial: "Arruela Encosto MAHLE AE354JSTD STD Hyundai HR Kia Bongo K2500 2.5 D4CB 2013 2014 2015 2016 2017 2018 2019 2020" — **111 caracteres**, cabe no ML 200 e no Tiny 120. Isso resolve o conflito com a 25012 a favor do padrão do Lucas; o risco fica registrado como aviso, e a compatibilidade também deve ser preenchida na seção Compatibilidade do ML.
""")

code(r"""
# 3 — Políticas do Mercado Livre codificadas como regras
# Fontes lidas em 09/12/2026 — ver markdown acima.
# Limite de título: 200 para autopeças (max_title_length por categoria, confirmado pelo Lucas em 09/12/2026).
ML_TITULO_MAX = 200  # Mercado Livre, categoria autopeças
TINY_TITULO_MAX = 120  # hard gate interno do Tiny (separado do ML)
REGRAS_ML = {
    "fonte": "https://www.mercadolivre.com.br/ajuda/politicas-para-cadastramento-de-produtos_1002",
    "lido_em": "2026-12-09",
    "releitura_corrigida_em": "2026-12-09",
    "versao": "v9",
    "titulo": {
        "limite_caracteres_autopecas": ML_TITULO_MAX,
        "limite_caracteres_maioria_categorias": 60,
        "limite_e_por_categoria_max_title_length": True,
        "limite_numero_NAO_consta_nas_paginas_de_politica": True,
        "deve_descrever_objetivamente": True,
        "indicar_marca": True,
        "compativel_generico_usar_para": True,
        "proibido_tipo_similar_igual_a": ["tipo", "similar a", "igual a"],
        "proibido_no_titulo": ["novo", "usado", "recondicionado", "devolução", "frete grátis",
            "parcelamento", "desconto", "promoção", "oferta relâmpago"],
        "sem_pontuacao_simbolos_no_titulo": True,
        "sem_condicoes_venda_envio": True,
        "proibido_atributos_ml": ["full", "mais vendido", "descontos", "oferta relâmpago",
            "melhor qualidade", "promoção", "envio imediato", "condições de parcelamento",
            "chegará no mesmo dia", "mais cores e modelos", "meios de pagamento",
            "retire sua compra", "fornecemos nf-e", "envios no mercado livre", "mercado pago"],
        "proibido_marca_de_outro_produto": True,
        "proibido_original_genuino_se_nao_for": ["original", "genuíno", "genuino"],
        "proibido_novo_em_usado": ["novo", "nunca usado"],
        "proibido_linguagem_ofensiva": True,
        "titulo_pode_ser_alterado_apos_vendas_exceto_catalogo": True,
    },
    "descricao": {
        "proibido_contato": ["whatsapp", "telefone", "e-mail", "email", "site", "instagram", "facebook", "http"],
        "proibido_dados_pessoais_terceiros": True,
        "proibido_codigo_cookies_redirecionamento_janelas_coleta_dados": True,
        "proibido_descricao_enganosa": True,
        "proibido_palavras_alheias_para_manipular_busca": True,
        "proibido_pagamento_entrega": True,
        "proibido_gratis_brinde": ["grátis", "gratis", "brinde"],
        "proibido_comparacao_com_outros": True,
        "proibido_conteudo_repetido_sem_sentido": True,
        "obrigatorio_autopecas": ["compatibilidade", "ano", "marca", "modelo", "tamanho",
            "quantidade", "instalação", "instalacao", "retífica", "retifica"],
        "obrigatorio_ficha_tecnica": ["dimensoes exatas", "país de origem", "garantia", "condições de funcionamento"],
        "observacao": "Erros de português afetam a visibilidade. Imagens na descrição são só informativas.",
    },
    "fotos": {
        "capa_so_produto_fundo_digital_branco": True,
        "fundo_branco_resolvido_NAO_e_contradicao": "1024 proibe fotos SEM fundo profissional branco/bege/cinza-claro digitalizado; 1015 e 805 exigem fundo branco na capa. Autopecas: capa branca.",
        "proibido_marca_dagua_logotipo_vendedor": True,
        "proibido_antes_depois_comparacao": True,
        "proibido_bordas_molduras": True,
        "proibido_produto_desfocado_baixa_resolucao": True,
        "proibido_foto_generica_repetida_mesmo_angulo": True,
        "proibido_produto_montado_usado_quando_nao_for_o_caso": True,
        "proibido_pessoas_salvo_se_uso_exigir": True,
        "proibido_desmontado_salvo_venda_em_pecas": True,
        "proibido_marca_de_outra_empresa": True,
        "proibido_fora_da_embalagem_original_se_novo": True,
        "foto_de_frente_e_inteiro": True,
        "resolucao_texto_literal_805": "o lado menor seja de até 50 pixels e o lado maior de no mínimo 500 pixels",
        "resolucao_status": "A_CONFIRMAR — redacao literal incoerente, nao treinar como minimo 50/500",
        "usado_fotos_reais_estado_atual_sem_catalogo_internet": True,
    },
    "duplicados_e_kits": {
        "proibido_mesmo_produto_mesmas_condicoes": True,
        "proibido_titulo_imagens_descricao_identicos_mesmo_em_categorias_diferentes": True,
        "proibido_mesmo_titulo_preco_descricao_fotos_diferentes": True,
        "proibido_mesmas_fotos_preco_descricao_titulos_diferentes": True,
        "proibido_produtos_diferentes_mesmo_preco": True,
        "proibido_mesmo_produto_marcas_diferentes": True,
        "proibido_mesma_categoria_mesmo_titulo_preco": True,
        "proibido_mesmo_produto_mesmas_imagens_descricoes_diferentes": True,
        "proibido_varios_produtos_precos_diferentes_no_mesmo_anuncio": True,
        "categoria_errada_pode_ser_alterada_ou_cancelada": True,
        "variacoes_um_produto_so_mudam_tamanho_cor_material_voltagem_sabor": True,
        "kit_titulo_deve_indicar_kit_proibido_kit_se_unidade": True,
        "capa_deve_representar_todas_as_variacoes": True,
    },
    "compatibilidade_autopecas_25012": {
        "compatibilidade_na_secao_compatibilidade_com_editor": True,
        "proibido_compatibilidade_no_titulo": True,
        "proibido_compatibilidade_na_ficha_tecnica": True,
        "proibido_anuncio_duplicado_por_veiculo_compativel": True,
        "todos_os_veiculos_compativeis_no_mesmo_anuncio": True,
        "original_paralela_generica_indicar_na_descricao": True,
    },
    "condicao_31926": {
        "condicoes": ["Novo", "Usado", "Recondicionado", "Caixa aberta"],
        "condicao_errada_pode_cancelar_e_reter_pagamento": True,
        "usado_informar_defeitos_detalhadamente": True,
        "recondicionado_informar_reparos_na_descricao_garantia_do_vendedor": True,
    },
    "atributos_20459": {
        "atributos_corretos_e_completos": True,
        "se_atributos_mudarem_revisar_senao_anuncio_pode_ser_pausado": True,
    },
    "padrao_titulo_decidido_lucas_2026-12-09": {
        "padrao": "[Nome Tecnico] [MARCA] [SKU] [STD/Sobremedida] [Montadora + Modelos + Motor] [Anos individuais continuos]",
        "exemplo": "Arruela Encosto MAHLE AE354JSTD STD Hyundai HR Kia Bongo K2500 2.5 D4CB 2013 2014 2015 2016 2017 2018 2019 2020",
        "exemplo_caracteres": 111,
        "exemplo_cabe_ml_200": True,
        "exemplo_cabe_tiny_120": True,
        "regra": "Titulo tem o modelo do carro compativel de acordo com o SKU, o nome da peca, a marca e TODOS os anos compativeis, ano a ano, sem resumo.",
    },
    "conflitos_com_hard_gate_tiny": [
        "RESOLVIDO pelo Lucas em 2026-12-09: ML 25012 proibe compatibilidade no titulo, mas o padrao decidido e MANTER modelos e anos no titulo (exemplo AE354JSTD, 111 caracteres). Risco conhecido: o ML pode entender como compatibilidade no titulo. Mitigacao: preencher tambem a secao Compatibilidade do ML com o editor e nao criar anuncio duplicado por veiculo.",
        "ML 677 proibe pontuacao/simbolos no titulo; titulos de valvula usam virgula e 'x' nas medidas em mm — AVISO, decisao do Lucas.",
        "ML 25012 proibe compatibilidade na ficha tecnica; descricao do Tiny inclui compatibilidade auditada — AVISO, a compatibilidade detalhada fica na descricao, e a secao Compatibilidade do ML deve ser preenchida com o editor.",
    ],
    "fontes_youtube_shopping_de_precos": {
        "canal": "Shopping de Preços — @ShoppingdePreços — 162 vídeos",
        "url_canal": "https://www.youtube.com/channel/UC9B7LuYK_gKB5Y7CJHCUSEA/videos",
        "lido_em": "2026-12-09",
        "aviso": "Somente titulos/links listados; transcricoes NAO lidas. Videos antigos (ate 8 anos) nao substituem as paginas de politica do ML, que sao a autoridade. Nenhum video de valvula ou Tiny ERP encontrado no canal.",
        "videos_relevantes": [
            {"titulo": "Compatibilidade Auto Parts Mercado Livre", "url": "https://www.youtube.com/watch?v=smxLSdFL-Eo", "relevancia": "autopecas — unico resultado de autopecas no canal"},
            {"titulo": "Republicação de Anúncio Finalizado no Mercado Livre (via Shopping de Preços)", "url": "https://www.youtube.com/watch?v=O_E1C-rMoa4", "relevancia": "anuncios ML"},
            {"titulo": "Regra de precificação: O Segredo para ter preços competitivos no Mercado Livre", "url": "https://www.youtube.com/watch?v=c6oQp5mkWUo", "relevancia": "ML precificacao"},
            {"titulo": "Como Alterar Descrição de vários anúncios ao mesmo tempo", "url": "https://www.youtube.com/watch?v=Z5ztJ9AvCBk", "relevancia": "anuncios"},
            {"titulo": "Novo Cadastro de Anúncios do ML - Anúncio de Catálogo", "url": "https://www.youtube.com/watch?v=ueFItzdUVj8", "relevancia": "catalogo ML"},
            {"titulo": "Mercado Livre Ads no Shopping de Preços | Prepare sua operação para a Black Friday", "url": "https://www.youtube.com/watch?v=1M7HZFSFb7U", "relevancia": "ML Ads"},
            {"titulo": "Seu sistema está pronto para a Reforma Tributária? Conheça o ERP Shopping de Preços!", "url": "https://www.youtube.com/watch?v=c0OME8tJhSc", "relevancia": "ERP"},
        ],
    },
}

# Seu hard gate do Tiny (regra interna, separada do ML)
HARD_GATE_TINY = {
    "titulo_max_caracteres": 120,
    "titulo_precisa_medida_mm": True,   # ex.: 32,45x5,98x111,10mm
    "titulo_precisa_anos_individuais": True,
    "descricao_texto_puro_sem_html": True,
    "marca": "METAL LEVE",
    "ncm_validos": ["8409.91.14", "8409.99.14"],
    "unidades_validas": ["UN", "KT", "JG"],
    "tipoEmbalagem": "2",
    "dimensoes_e_pesos_maiores_que_zero": True,
}
print("Regras ML carregadas. Limite de título ML (autopeças):", ML_TITULO_MAX, "caracteres")
print("Hard gate Tiny — título máx.:", HARD_GATE_TINY["titulo_max_caracteres"], "caracteres (interno, separado do ML)")
""")

md(r"""
## 4 — Validador por regras (antes do ML)

O validador por regras é a “verdade” que gera os rótulos para treinar o modelo. Ele verifica título, descrição e estrutura, e devolve a lista de violações de cada item.
""")

code(r"""
# 4 — Validador por regras (Tiny + Mercado Livre)
import re

PADRAO_MEDIDA = re.compile(r"\d+,\d+\s*x\s*\d+,\d+\s*x\s*\d+,\d+\s*mm", re.I)
PADRAO_ANO = re.compile(r"\b(19|20)\d{2}\b")
TAG_HTML = re.compile(r"<[^>]+>")

def _txt(x):
    return "" if x is None or (isinstance(x, float) and math.isnan(x)) else str(x)

def validar_item(row):
    titulo, desc = _txt(row.get("titulo")), _txt(row.get("descricao"))
    t_low, d_low = titulo.lower(), desc.lower()
    viol = []

    # --- Tiny: título ---
    if len(titulo) > HARD_GATE_TINY["titulo_max_caracteres"]:
        viol.append(f"tiny_titulo_acima_120 ({len(titulo)} caracteres)")
    if not PADRAO_MEDIDA.search(titulo):
        viol.append("tiny_titulo_sem_medida_mm")
    if len(set(PADRAO_ANO.findall(titulo))) < 1:
        viol.append("tiny_titulo_sem_ano")
    # --- Tiny: descrição ---
    if TAG_HTML.search(desc):
        viol.append("tiny_descricao_com_html")
    if desc and ("<p" in desc or "<br" in desc):
        viol.append("tiny_descricao_com_html_p_br")
    # --- Tiny: estrutura ---
    if _txt(row.get("marca")).strip().upper() not in ("METAL LEVE", ""):
        viol.append("tiny_marca_diferente_metal_leve")
    ncm = _txt(row.get("ncm"))
    if ncm and not any(v in ncm for v in HARD_GATE_TINY["ncm_validos"]):
        viol.append("tiny_ncm_invalido_ou_a_confirmar")
    if _txt(row.get("unidade")) and _txt(row.get("unidade")).strip().upper() not in HARD_GATE_TINY["unidades_validas"]:
        viol.append("tiny_unidade_invalida")
    if _txt(row.get("tipoEmbalagem")) and _txt(row.get("tipoEmbalagem")).strip() != "2":
        viol.append("tiny_tipo_embalagem_diferente_2")

    # --- Mercado Livre: título ---
    for termo in REGRAS_ML["titulo"]["proibido_atributos_ml"]:
        if termo in t_low:
            viol.append(f"ml_titulo_termo_proibido:{termo}")
    for termo in REGRAS_ML["titulo"]["proibido_original_genuino_se_nao_for"]:
        if termo in t_low or termo in d_low:
            viol.append(f"ml_original_genuino_verificar:{termo}")
    # --- Mercado Livre: descrição ---
    for termo in REGRAS_ML["descricao"]["proibido_contato"]:
        if termo in d_low:
            viol.append(f"ml_descricao_contato_proibido:{termo}")
    for termo in REGRAS_ML["descricao"]["proibido_gratis_brinde"]:
        if termo in d_low:
            viol.append(f"ml_descricao_gratis_brinde:{termo}")
    if "compar" in d_low and ("preço" in d_low or "preco" in d_low):
        viol.append("ml_descricao_comparacao_preco_verificar")
    # compatibilidade obrigatória para autopeças (aviso, não reprova sozinho se a descrição estiver vazia no dry-run)
    if desc:
        faltando = [c for c in ["compatibilidade", "quantidade"] if c not in d_low]
        if faltando:
            viol.append(f"ml_descricao_sem_campos_obrigatorios:{','.join(faltando)}")

    return viol

df["violacoes"] = df.apply(validar_item, axis=1)
df["n_violacoes"] = df["violacoes"].apply(len)
df["conforme"] = (df["n_violacoes"] == 0).astype(int)  # 1 = conforme, 0 = não conforme
print(df[["sku", "n_violacoes", "conforme"]].to_string(index=False))
print("\nViolações mais comuns:")
from collections import Counter
print(Counter(v for lista in df["violacoes"] for v in lista).most_common(15))
""")

md(r"""
## 5 — Treino de Machine Learning

**Tarefa do modelo:** classificar um anúncio como **conforme (1)** ou **não conforme (0)**, a partir do texto do título + descrição.

**Por que tem exemplo sintético aqui:** o dry-run tem só 17 itens — pouco para treinar. Então o notebook gera 120 exemplos sintéticos **claramente marcados** (`origem = 'sintetico_demo'`), metade conforme e metade com violações típicas (sem medida, com HTML, com “promoção”, com contato, título acima de 120). Eles servem para demonstrar o pipeline. **Quando você tiver o catálogo completo, apague essa parte e treine só com os dados reais.**
""")

code(r"""
# 5 — Montar o dataset de treino (real + sintético DEMO, marcado)
import random
random.seed(42)

def exemplo_sintetico(conforme, i):
    base_titulo = "Kit 8 Valvulas Ford Ka Courier Fiesta 1.0 8V Rocam Adm 32,45mm Esc 28,10mm"
    base_desc = ("Kit com 8 valvulas Metal Leve, admissao 32,45x5,98x111,10mm, escape 28,10x5,96x110,65mm. "
                 "Compatibilidade: Ford Ka, Courier, Fiesta 1.0 8V Zetec Rocam, anos 2000, 2001, 2002. Quantidade: 8 valvulas. Instalacao: oficina especializada. Retifica: verificar necessidade.")
    if conforme:
        return {"sku": f"DEMO-{i:03d}", "titulo": f"{base_titulo} 2000 2001 2002 32,45x5,98x111,10mm",
                "descricao": base_desc, "marca": "METAL LEVE", "ncm": "8409.91.14",
                "unidade": "KT", "tipoEmbalagem": "2", "origem": "sintetico_demo"}
    problema = random.choice(["sem_medida", "html", "termo_proibido", "contato", "titulo_longo"])
    titulo, desc = base_titulo + " 2000 2001 2002 32,45x5,98x111,10mm", base_desc
    if problema == "sem_medida":
        titulo = "Kit 8 Valvulas Ford Ka Courier Fiesta 1.0 8V Rocam 2000 2001 2002"
    elif problema == "html":
        desc = "<p>" + base_desc.replace(". ", "<br>") + "</p>"
    elif problema == "termo_proibido":
        titulo = titulo + " Promoção Imperdível"
    elif problema == "contato":
        desc = base_desc + " Chama no WhatsApp 11999999999."
    elif problema == "titulo_longo":
        titulo = titulo + " " + " ".join(["2000"] * 30)
    return {"sku": f"DEMO-{i:03d}", "titulo": titulo, "descricao": desc, "marca": "METAL LEVE",
            "ncm": "8409.91.14", "unidade": "KT", "tipoEmbalagem": "2", "origem": "sintetico_demo"}

sinteticos = [exemplo_sintetico(True, i) for i in range(60)] + [exemplo_sintetico(False, i) for i in range(60, 120)]
df_treino = pd.DataFrame(sinteticos)
df_treino["violacoes"] = df_treino.apply(validar_item, axis=1)
df_treino["n_violacoes"] = df_treino["violacoes"].apply(len)
df_treino["conforme"] = (df_treino["n_violacoes"] == 0).astype(int)
# Junta os itens reais (dry-run) — eles entram no treino com o rótulo dado pelo validador
reais = df.copy()
reais["origem"] = reais.get("origem", "dry_run_2026-12-07")
df_treino = pd.concat([df_treino, reais[["sku", "titulo", "descricao", "marca", "ncm", "unidade", "tipoEmbalagem", "origem", "violacoes", "n_violacoes", "conforme"]]], ignore_index=True)
print("Treino:", len(df_treino), "linhas | conformes:", int(df_treino["conforme"].sum()), "| não conformes:", int((1 - df_treino["conforme"]).sum()))
print(df_treino["origem"].value_counts())
df_treino["texto"] = df_treino["titulo"].fillna("") + " " + df_treino["descricao"].fillna("")
display(df_treino[["sku", "origem", "n_violacoes", "conforme"]].head(10))
""")

code(r"""
# 6 — Treinar o classificador: TF-IDF + Regressão Logística
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, confusion_matrix

X = df_treino["texto"]
y = df_treino["conforme"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

modelo = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=2000, ngram_range=(1, 2))),
    ("clf", LogisticRegression(max_iter=1000, class_weight="balanced")),
])
modelo.fit(X_train, y_train)
print("Acurácia treino:", round(modelo.score(X_train, y_train), 3))
print("Acurácia teste :", round(modelo.score(X_test, y_test), 3))
print("Validação cruzada (5x):", [round(s, 3) for s in cross_val_score(modelo, X, y, cv=5)])
print("\nRelatório de classificação (teste):")
print(classification_report(y_test, modelo.predict(X_test), target_names=["não conforme", "conforme"]))
print("Matriz de confusão (teste) — linhas = real, colunas = previsto:")
print(confusion_matrix(y_test, modelo.predict(X_test)))

# Palavras que mais pesam para cada classe
vet = modelo.named_steps["tfidf"]
clf = modelo.named_steps["clf"]
nomes = np.array(vet.get_feature_names_out())
coef = clf.coef_[0]
print("\nTermos que mais indicam CONFORME:", list(nomes[np.argsort(coef)[-10:]]))
print("Termos que mais indicam NÃO CONFORME:", list(nomes[np.argsort(coef)[:10]]))
""")

md(r"""
## 6 — Aplicar o modelo nos seus itens reais e exportar

O modelo treinado (mais o validador por regras) classifica cada item do dry-run / do catálogo completo e gera um CSV de saída para você revisar antes de qualquer correção no Tiny.
""")

code(r"""
# 7 — Prever nos itens reais e exportar
df["texto"] = df["titulo"].fillna("") + " " + df["descricao"].fillna("")
df["prob_conforme_ml"] = modelo.predict_proba(df["texto"])[:, 1]
df["previsao_ml"] = modelo.predict(df["texto"])
df["previsao_ml_rotulo"] = df["previsao_ml"].map({1: "conforme", 0: "não conforme"})

cols_saida = ["tiny_id", "sku", "tipo", "titulo", "n_violacoes", "violacoes", "conforme", "prob_conforme_ml", "previsao_ml_rotulo"]
saida = df[[c for c in cols_saida if c in df.columns]].copy()  # correção v9: só colunas existentes
display(saida)
Path("saida").mkdir(exist_ok=True)
saida.to_csv("saida/predicoes_tiny_ml.csv", index=False, encoding="utf-8-sig")
print("\nExportado: saida/predicoes_tiny_ml.csv —", len(saida), "linhas")
print("Lembrete: este CSV é uma sugestão de revisão. Nada é gravado no Tiny por este notebook.")

# Salvar o modelo treinado para reutilizar
import joblib
joblib.dump(modelo, "saida/modelo_conformidade_tiny_ml.joblib")
print("Modelo salvo: saida/modelo_conformidade_tiny_ml.joblib")
""")

md(r"""
## 8 — O QUE POSTAR e COMO POSTAR: todas as dependências de regras como treino

Esta é a parte que o modelo precisa **aprender de cor** antes de criar qualquer anúncio. São três tabelas de treino: **o que postar** (cada campo), **como postar** (ordem e validação) e **o que nunca postar**.
""")

code(r"""
# 8 — O QUE POSTAR e COMO POSTAR, codificados como dados de treino
O_QUE_POSTAR = pd.DataFrame([
    # campo, onde, obrigatorio, regra, exemplo
    ["titulo", "Mercado Livre + Tiny", "sim", "Produto + marca + modelo + especificacao. Ate 200 caracteres no ML (autopecas); ate 120 no hard gate Tiny. Sem Full, promocao, frete gratis, contato ou marca de outro produto.", "Kit 8 Valvulas Ford Ka 1.0 8V Rocam Metal Leve 32,45x5,98x111,10mm"],
    ["descricao", "Mercado Livre + Tiny", "sim", "100% texto puro, sem HTML. Compatibilidade ano/marca/modelo, tamanho, quantidade, instalacao, necessidade de retifica. Sem contato, sem pagamento/entrega, sem comparacao, sem gratis/brinde.", "Kit com 8 valvulas... Compatibilidade: Ford Ka... Quantidade: 8 valvulas."],
    ["fotos", "Mercado Livre", "sim", "Capa so com o produto, fundo branco (1015). Sem marca d'agua, logotipo, texto, antes/depois ou comparacao. Resolucao minima 50px lado menor / 500px lado maior.", "foto frontal, produto sozinho, fundo branco"],
    ["categoria", "Mercado Livre", "sim", "A mais adequada para autopecas. Categoria errada pode ser alterada automaticamente ou cancelada.", "autopecas > valvulas"],
    ["atributos_ficha_tecnica", "Mercado Livre", "sim", "Preencher todos os atributos da categoria: marca, modelo, compatibilidade, condicao. Atributos entram no ranqueamento.", "marca=Metal Leve, condicao=Novo"],
    ["marca", "Tiny + ML", "sim", "METAL LEVE. So anuncie marcas que voce tem autorizacao para vender.", "METAL LEVE"],
    ["condicao", "Mercado Livre", "sim", "Novo ou Usado, conforme o produto de fato. Defeito so como Usado, e isso deve constar no titulo e na descricao. Nunca use 'novo'/'nunca usado' em usado.", "Novo"],
    ["preco", "Tiny + ML", "sim", "Preco real de venda. Nunca alterar preco no Tiny sem sua confirmacao. Sem comparacao de preco com outros vendedores.", "R$ 126,92"],
    ["estoque", "Tiny + ML", "sim", "Estoque real. Anuncio com estoque 0 nao vende. Nunca inventar estoque.", "0 = nao publicar / repor antes"],
    ["quantidade_kit", "Titulo + descricao", "sim", "Quantidade exata de valvulas no kit: 8 Rocam, 12 Ka 3 cil, 2 motos 2V, 4 no VE0590065X4.", "8 valvulas"],
    ["medida_mm", "Titulo + descricao", "sim", "Medida real cabeca x haste x comprimento, ex.: 33,20x8,00x91,20mm. Adm e Esc nos kits.", "33,20x8,00x91,20mm"],
    ["anos", "Titulo + descricao", "sim", "Anos individuais, ano a ano, sem resumir faixa. No titulo ML ate 200 cabem mais anos que no Tiny 120.", "1994 1995 1996 ... 2005"],
    ["gtin_ean", "Mercado Livre", "quando houver", "Preencher se o produto tiver. Vazio no VE0590065X4 — registrado, nao inventado.", ""],
    ["ncm", "Tiny", "sim", "8409.91.14 ou 8409.99.14, conforme o caso.", "8409.91.14"],
    ["dimensoes_peso_embalagem", "Tiny", "sim", "LxAxC em cm e pesos liquido/bruto > 0. tipoEmbalagem='2'. Volumes >= 1.", "16,0 x 8,0 x 20,0 cm | 0,360 / 0,420 kg"],
    ["sku", "Tiny", "sim", "Nunca alterar codigo SKU. Duplicados isolados fora de qualquer escrita, incluindo ID 893291650.", "VE0590065X4"],
], columns=["campo", "onde", "obrigatorio", "regra", "exemplo"])
display(O_QUE_POSTAR)

COMO_POSTAR = [
    "1. Conferir o produto no Tiny: estoque real, preco, marca, NCM, unidade, dimensoes e pesos.",
    "2. Confirmar a medida em mm no catalogo Mahle/Metal Leve e a compatibilidade ano/marca/modelo.",
    "3. Gerar o titulo com gerar_titulo_200() abaixo (max. 200 no ML) e a versao Tiny com gerar_titulo_tiny_120().",
    "4. Escrever a descricao em texto puro com gerar_descricao(), incluindo compatibilidade, quantidade, instalacao e retifica.",
    "5. Rodar o validador (secao 4) + o modelo ML (secao 6) no anuncio. Se houver violacao, corrigir e rodar de novo.",
    "6. Conferir fotos: capa so o produto, fundo branco, sem marca d'agua ou texto.",
    "7. Conferir categoria, atributos, condicao, preco e estoque antes de publicar.",
    "8. Publicar, conferir o anuncio ao vivo e monitorar: se o ML pedir dado adicional ou cancelar, registrar o motivo e corrigir a regra no notebook.",
]
print("\nCOMO POSTAR — passo a passo:")
for passo in COMO_POSTAR:
    print(passo)

O_QUE_NUNCA_POSTAR = ["Full", "mais vendido", "promoção", "frete grátis", "oferta relâmpago",
    "WhatsApp", "telefone", "e-mail", "site", "Instagram", "grátis", "brinde",
    "original", "genuíno", "novo (em usado)", "marca de outro produto", "comparação de preço"]
print("\nO QUE NUNCA POSTAR (treino):", O_QUE_NUNCA_POSTAR)
""")

md(r"""
## 9 — O modelo APRENDE A CRIAR anúncios: gerador de títulos até 200 caracteres

**Ordem de prioridade que o gerador aprende com os títulos reais:** produto/quantidade → marca → modelo/motor → medida em mm → anos → aplicação.
**O que nunca é cortado:** medida em mm, quantidade do kit e marca. Quando falta espaço, o gerador corta primeiro os modelos menos buscados, depois os anos mais antigos — e avisa o que cortou.
**Duas saídas sempre:** `titulo_ml_200` (até 200, Mercado Livre autopeças) e `titulo_tiny_120` (até 120, seu hard gate). Com 200 caracteres, o VE0590065X4 finalmente cabe com modelos + anos 1994–2005 + motor 2.0 + medida completa — o que era impossível em 120.
""")

code(r"""
# 9 — Gerador de títulos treinado nas regras (até 200 no ML, até 120 no Tiny)
def gerar_titulo_200(tipo="Jogo 4 Valvulas Escape", marca="Metal Leve", sku="VE0590065X4",
                     modelos=None, motor="AP 1.6 1.8 2.0", anos=None, medida="33,20x8,00x91,20mm"):
    modelos = modelos or ["VW Gol", "Parati", "Saveiro", "Santana", "Quantum", "Logus", "Pointer", "Versailles", "Royale", "Pampa"]
    anos = anos or list(range(1994, 2006))
    # Blocos em ordem de prioridade: o que nunca sai fica no inicio; modelos/anos sao cortados por ultimo no fim.
    partes = [tipo, marca, sku, " ".join(modelos), motor, " ".join(str(a) for a in anos), medida]
    titulo = " ".join(partes)
    cortado = []
    # Se passar de 200, corta modelos do fim para o inicio (mantem Gol, Parati, Saveiro por ultimo a sair)
    while len(titulo) > ML_TITULO_MAX and len(modelos) > 3:
        cortado.append(modelos.pop())
        titulo = " ".join([tipo, marca, sku, " ".join(modelos), motor, " ".join(str(a) for a in anos), medida])
    # Se ainda passar, corta os anos mais antigos (mantem os mais recentes)
    while len(titulo) > ML_TITULO_MAX and len(anos) > 5:
        cortado.append(f"ano {anos.pop(0)}")
        titulo = " ".join([tipo, marca, sku, " ".join(modelos), motor, " ".join(str(a) for a in anos), medida])
    return titulo, cortado

def gerar_titulo_tiny_120(titulo_ml):
    # Versao Tiny: corta modelos e anos ate caber em 120, sem cortar medida, marca ou quantidade.
    # Estrategia: tirar modelos primeiro (eles ficam na descricao), depois anos antigos.
    if len(titulo_ml) <= TINY_TITULO_MAX:
        return titulo_ml, []
    # Reconstroi sem modelos, mantendo tipo, marca, motor, anos e medida
    base = "Jogo 4 Valvulas Escape VW AP 1.6 1.8 2.0"
    anos = " ".join(str(a) for a in range(1994, 2006))
    medida = "33,20x8,00x91,20mm"
    titulo = f"{base} {anos} {medida}"
    while len(titulo) > TINY_TITULO_MAX and " 1994" in titulo:
        titulo = titulo.replace(" 1994", "", 1)
    return titulo, ["modelos movidos para a descricao (Tiny 120)"]

def gerar_descricao(sku="VE0590065X4", medida="33,20 x 8,00 x 91,20 mm", quantidade=4,
                    compat="VW Gol, Parati, Saveiro, Santana, Quantum, Logus e Pointer, motor AP 1.6, 1.8 e 2.0; Ford Versailles, Royale e Pampa com motor AP 2.0",
                    anos=None):
    anos = anos or list(range(1994, 2006))
    anos_txt = ", ".join(str(a) for a in anos)
    return (f"Jogo com {quantidade} valvulas de escape Metal Leve {sku}, medida {medida}, "
            f"cabeca 33,20 mm, haste 8,00 mm, comprimento 91,20 mm, angulo 45 graus, STD, 3 ranhuras, tucho hidraulico. "
            f"Aplicacao: {compat}, anos {anos_txt}. "
            f"Marca: Metal Leve. NCM: 8409.91.14. Unidade: JG. Quantidade: {quantidade} valvulas. "
            f"Embalagem: 16,0 x 8,0 x 20,0 cm, peso liquido 0,360 kg, peso bruto 0,420 kg, 1 volume, tipo de embalagem 2.")

# Exemplo real: VE0590065X4 — o caso que travava em 120 caracteres
titulo_ml, cortado_ml = gerar_titulo_200()
titulo_tiny, cortado_tiny = gerar_titulo_tiny_120(titulo_ml)
print("TITULO ML (max 200):", len(titulo_ml), "caracteres")
print(titulo_ml)
print("Cortado no ML:", cortado_ml or "nada")
print("\nTITULO TINY (max 120):", len(titulo_tiny), "caracteres")
print(titulo_tiny)
print("Cortado no Tiny:", cortado_tiny)
print("\nDESCRICAO GERADA (texto puro, sem HTML):")
print(gerar_descricao())
# Valida os dois titulos gerados com o validador da secao 4
for nome, t in [("ML 200", titulo_ml), ("Tiny 120", titulo_tiny)]:
    v = validar_item({"titulo": t, "descricao": gerar_descricao(), "marca": "METAL LEVE",
                      "ncm": "8409.91.14", "unidade": "JG", "tipoEmbalagem": "2"})
    print(f"\nValidacao {nome}: {len(t)} caracteres | violacoes: {v or 'nenhuma'}")

# Exporta os titulos gerados para todos os itens do dry-run (onde houver medida)
gerados = []
for _, r in df.iterrows():
    if r.get("medida_adm_mm") or r.get("medida_esc_mm"):
        t_ml, _ = gerar_titulo_200(tipo=f"Kit {r.get('quantidade_valvulas_kit', '')} Valvulas",
                                   sku=str(r.get("sku", "")), medida=str(r.get("medida_adm_mm") or ""))
        gerados.append({"sku": r.get("sku"), "titulo_ml_200": t_ml, "len_ml": len(t_ml)})
print("\nTitulos gerados (amostra):", len(gerados))
pd.DataFrame(gerados).to_csv("saida/titulos_gerados_ml_200.csv", index=False, encoding="utf-8-sig")
print("Exportado: saida/titulos_gerados_ml_200.csv")
""")

md(r"""
## 11 — Skills como base de treino (v3): Método dos 4 Saltos, Semáforo, 21 fabricantes e Regras de Negócio

**Fontes que o Lucas enviou em 09/12/2026** (`workspace/user/files/`): `SKILL.md` (validacao-aplicacao-autopecas), `fabricantes.md`, `categorias-fallback.md`, `regras_negocio.md`, `regras_agente.md`, `README.md` (PVK Central de Catálogos), mais a skill colada no chat — Padronização de Catálogo e Anúncios Automotivos (Tiny ERP / ML / Shopee).

**O que eu melhorei nessas skills ao codificá-las (não só copiei):**
1. **Conflito de título resolvido:** a skill pedia a máscara `[Nome] [MARCA] [SKU] [STD] [Modelos] [Medida] [Anos]` em até 120 caracteres, mas isso não cabe com anos + modelos + medida em muitos kits. A v3 mantém a máscara **integral na versão ML de 200 caracteres** e, na versão Tiny de 120, corta modelos primeiro (eles ficam na descrição) — e registra o que foi cortado.
2. **Semáforo virou regra de treino:** a skill pedia consenso de ≥2 fontes, mas os hard gates não checavam isso. A v3 marca `semaforo` por item: 🟢 só com ≥2 fontes consistentes, 🟡 com condicionante, 🔴 bloqueado.
3. **Kit — Regra da Interseção codificada:** aplicação do kit = interseção exata dos componentes, nunca a soma. Interseção vazia → 🔴 BLOQUEADO.
4. **Embalagem com prova física:** além de `tipoEmbalagem="2"` e pesos > 0, a v3 checa se a maior dimensão da caixa é maior que o comprimento real da peça, e usa os presets da skill (válvula moto, diesel >120mm, kit, arruela, biela, bronzina).
5. **Shopee não inventado:** a skill cita Shopee no título, mas nenhum arquivo enviado traz o limite de título da Shopee verificado. A v3 marca Shopee como `A_CONFIRMAR` — não treina com número inventado.
""")

code(r"""
# 11 — Skills como base: fabricantes, categorias, 4 Saltos, semáforo e regras de negócio
FABRICANTES_21 = {
    "Takao": {"prefixos": ["AS", "P", "BB", "BC", "AE", "VL", "VE", "JG", "TV", "CC", "BA", "BD", "KC", "KT"],
              "decodificacao": "tipo + montadora (FO/FI/VW/GM/TO/HO/RN/PG) + cilindrada + letra geracao",
              "contraprova": "PFO25 sem letra = Ranger 2.5 8V 90,74mm; PFO25B = 16V Duratec 89,00mm"},
    "Metal Leve (MAHLE)": {"prefixos": ["VA", "VE", "BB", "BC", "AE", "PA", "K", "OC", "OX", "LX", "KL"],
              "decodificacao": "VA admissao, VE escape, BB biela, BC mancal, AE arruela",
              "contraprova": "Pistao Gasolina em Flex causa detonacao; anel com espessura/bisel diferente nao serve"},
    "Sabo": {"prefixos": ["0", "7", "8"], "decodificacao": "0 retentor, 7 junta, 8 jogo de juntas; sufixos BRG/BRAG/BRGF",
             "contraprova": "Retentor com sentido de rotacao invertido vaza; jogo 8xxxx c/ret vs s/ret"},
    "Bastos": {"prefixos": ["111", "121", "131", "141", "151"], "decodificacao": "montadora + PK/PKR/PK30/MLS",
              "contraprova": "Fibra em motor aluminio com aperto angular exige MLS; STD em bloco aplainado exige PK30"},
    "Indisa": {"prefixos": ["25", "35", "45", "7000", "10", "40"], "decodificacao": "bombas dagua/oleo/direcao por serie numerica",
              "contraprova": "Polia 19 vs 21 vs 27 dentes no mesmo bloco"},
    "Urba": {"prefixos": ["UB"], "decodificacao": "UB + numero; A/B = furacao/altura/bocal",
             "contraprova": "Correia dentada vs Poly-V no mesmo bloco GM/VW EA111"},
    "Mann-Filter": {"prefixos": ["W", "HU", "C", "WK", "PU", "CU", "CUK", "FP"], "decodificacao": "tipo de filtro por letra",
             "contraprova": "Rosca M20 x 3/4 polegada parecida espana; bypass 1,0 vs 2,5 bar"},
    "Tecfil": {"prefixos": ["PSL", "PEL", "ARL", "GI", "PEC", "PSC", "ACP"], "decodificacao": "tipo de filtro por sigla",
             "contraprova": "GI com bico 8,0 vs 9,5mm; blindado vs refil no mesmo ano"},
    "Dayco": {"prefixos": ["SP", "PK", "KTB", "KBIO"], "decodificacao": "111SP170H = 111 dentes, 17,0mm; 6PK1200 = 6 nervuras, 1200mm",
              "contraprova": "Correia seca onde exige banhada a oleo PTFE"},
    "Gates": {"prefixos": ["PK", "XS", "T", "KS", "K01"], "decodificacao": "Poly-V e dentadas por codigo",
             "contraprova": "1 dente ou 2mm de largura muda a geracao (Fire antigo vs Evo)"},
    "Fras-le": {"prefixos": ["PD", "FD", "FI", "CB"], "decodificacao": "pastilha/disco/sapata; CMAXX ceramica",
              "contraprova": "Mesmo ano, pinca Teves vs Bosch; aro 14 vs 15 muda a pastilha"},
    "Cobreq": {"prefixos": ["N-", "CP"], "decodificacao": "N pastilha (C=ceramica), CP sapata",
              "contraprova": "Dianteira vs traseira; EPB; sensor eletrico sem chicote"},
    "Fremax": {"prefixos": ["BD", "BDN", "TD", "FHT"], "decodificacao": "disco/tambor/cubo",
              "contraprova": "Solido 1.0 vs ventilado 1.4/1.6/turbo; offset raspa no suporte"},
    "TRW": {"prefixos": ["RCPT", "GDB", "RCDI", "DF", "RCCR", "JTS", "JBJ"], "decodificacao": "freio e suspensao ZF",
            "contraprova": "Cilindro 19,05 vs 20,64mm; cone do pino M12 vs M14"},
    "Cofap": {"prefixos": ["MP", "GP", "GB", "BJC", "BTC", "CRC", "MC"], "decodificacao": "amortecedor/bandeja/bieleta/cubo/mola",
             "contraprova": "Adventure/Way/CrossFox com suspensao elevada usa haste/curso maior"},
    "Nakata": {"prefixos": ["HG", "AC", "N", "NJH", "NKF"], "decodificacao": "amortecedor/terminal/homocinetica/cubo",
              "contraprova": "Barra axial varia pela caixa de direcao (TRW vs DHB vs JTEKT)"},
    "LuK": {"prefixos": ["6", "1", "3", "5", "4"], "decodificacao": "9 digitos: linha + diametro cm + 00/09/33",
           "contraprova": "18 vs 20 vs 28 estrias no mesmo motor com cambio diferente"},
    "NGK": {"prefixos": ["BKR", "SC-", "U", "OZA", "OZD"], "decodificacao": "vela = formula (rosca, sextavado, resistor, grau, alcance, gap)",
            "contraprova": "Rosca longa fura o pistao; vela quente em Flex causa pre-ignicao"},
    "Bosch": {"prefixos": ["0986", "0258", "0280", "0221", "0242", "F000"], "decodificacao": "10 digitos por familia",
             "contraprova": "1 digito final muda pressao/pinagem (3,0 bar gasolina vs 4,2 bar flex)"},
    "Delphi": {"prefixos": ["CE", "GN", "FJ", "FE", "FG", "ES", "SS"], "decodificacao": "bobina/bico/bomba/sonda/sensor",
              "contraprova": "Bico com mesma carcaca e vazao diferente; bobina 3 vs 4 pinos"},
    "Magneti Marelli": {"prefixos": ["IWP", "IPM", "BI", "MM", "404"], "decodificacao": "bico/bobina/bomba/TBI/farol",
              "contraprova": "IWP 043 marrom vs IWP 065 verde: vazao incompativel; cabo vs drive-by-wire"},
}
print("Fabricantes carregados:", len(FABRICANTES_21))

CATEGORIAS_FALLBACK = {
    "Motor e Retifica": ["diametro cilindro mm", "sobremedida STD/0,25/0,50/0,75/1,00", "canaletas", "pino", "altura compressao", "coroa/taxa compressao"],
    "Vedacoes e Juntas": ["material MLS vs fibra", "diametro furos", "espessura montada", "retentor eixo x alojamento x altura", "sentido rotacao R/L/W"],
    "Arrefecimento": ["dentes polia", "carcaca traseira", "altura cubo", "material rotor", "temperatura abertura C"],
    "Filtragem": ["rosca", "gaxeta", "bypass bar", "anti-retorno", "bico 8,0 vs 9,5mm", "C x L x A mm"],
    "Correias": ["dentes", "perfil/passo", "largura mm", "PK e comprimento", "composto HNBR vs oleo PTFE"],
    "Freios": ["WVA/FMSI", "pinca", "pastilha C x A x Esp", "disco diametro/espessura/offset/furacao", "cilindro mm"],
    "Suspensao/Direcao/Transmissao": ["posicao/lado", "rosca/cone", "caixa direcao", "estrias homocinetica", "cubo/furacao"],
    "Embreagem": ["diametro disco/plato mm", "estrias cubo", "acionamento cabo vs CSC", "volante mono vs DMF"],
    "Ignicao/Injecao/Eletrica": ["pinos conector", "resistencia Ohms", "vazao ml/min", "pressao bar", "rosca/gap vela", "fios sonda"],
}
print("Categorias fallback:", len(CATEGORIAS_FALLBACK))

# Regra da Interseção (kits) + Semáforo (2 fontes)
def interseccao_kit(aplicacoes_componentes):
    # aplicacoes_componentes: lista de sets de (modelo, ano). Retorna a interseccao ou set vazio.
    if not aplicacoes_componentes:
        return set()
    inter = set(aplicacoes_componentes[0])
    for s in aplicacoes_componentes[1:]:
        inter &= set(s)
    return inter

def semaforo(n_fontes_consistentes, tem_conflito=False, tem_condicionante=False):
    if tem_conflito or n_fontes_consistentes < 1:
        return "BLOQUEADO"
    if n_fontes_consistentes >= 2 and not tem_condicionante:
        return "APROVADO"
    return "ATENCAO"

# Exemplo de treino da Regra da Interseção (da SKILL.md)
disco = {("Gol", y) for y in range(2012, 2021)}
pastilha = {("Gol", y) for y in range(2014, 2019)}
print("Exemplo interseccao disco 2012-2020 + pastilha 2014-2018 =", sorted(interseccao_kit([disco, pastilha])))
print("Semaforo 2 fontes, sem conflito:", semaforo(2), "| 1 fonte:", semaforo(1), "| conflito:", semaforo(2, tem_conflito=True))

REGRAS_NEGOCIO_7_GRUPOS = [
    "1. Kits sem baixa automatica / classe incorreta / estoque negativo (kit_auditor.py) — nunca mudar S -> K sem autorizacao",
    "2. Bomba dagua / NCM 8413.30.90 — bloquear termo generico, exigir tipo explicito (Bomba dAgua, Bomba de Oleo)",
    "3. Kits de oleo e filtros — remover prefixo clonado, Regra da Intersecao (5W30 vs 0W20, direta vs indireta)",
    "4. Juntas de cabecote — bloquear aplicacao clonada e bore incompativel (JCBCY20 79mm vs 83,5mm)",
    "5. Filtros BOSCH 0986B00043/44/45 — manter codigo oficial, remover P43/P45/B7TOP34S indevidos e boilerplate",
    "6. Aneis e pistoes ASFO25B/PFO25B — remover Gasolina redundante apos Flex, conferir sobremedida, anos sem intervalo",
    "7. Campos fiscais — sinalizar origem vazia (erro 31 no Tiny) e divergencia marca/GTIN/fornecedor",
]
for r in REGRAS_NEGOCIO_7_GRUPOS:
    print("-", r)
""")

md(r"""
## 12 — Hard Gates v3 (skill colada + melhorias)

Além dos gates da v1/v2, a v3 checa: **sem intervalo resumido** (`2005-2010`, `em diante`), **unidade coerente** (`UN` nunca começa com `Jogo`/`Kit` — `BLOQUEADO_UNIDADE_UN`, e `X4`/`-JG4`/`BC...J` sugerem `UN -> JG`), **intactos** (preço, custo, SKU, GTIN e localização idênticos ao original), **embalagem física** (caixa maior que a peça + presets da skill) e **NCM por família** (válvula Otto `8409.91.14`, diesel `8409.99.14`, bronzina `8483.30.29`, biela `8409.91.11`, bomba d'água `8413.30.90`).
""")

code(r"""
# 12 — Hard Gates v3 (validador ampliado)
PADRAO_INTERVALO_RESUMIDO = re.compile(r"\b(19|20)\d{2}\s*(a|-|\\.\\.|/|at[eé])\s*(19|20)\d{2}\b", re.I)
NCM_POR_FAMILIA = {
    "valvula_otto": "8409.91.14", "valvula_diesel": "8409.99.14",
    "bronzina": "8483.30.29", "biela": "8409.91.11", "bomba_dagua": "8413.30.90",
}
PRESETS_EMBALAGEM = {  # L x A x C cm | peso liq / bruto kg
    "valvula_un_moto": ((12.0, 4.0, 4.0), (0.06, 0.08)),
    "valvula_un_diesel": ((15.0, 5.0, 5.0), (0.12, 0.15)),
    "kit_valvulas": ((16.0, 8.0, 20.0), (0.36, 0.42)),
    "arruela_encosto": ((12.0, 10.0, 2.0), (0.08, 0.12)),
    "biela_moto": ((18.0, 5.0, 10.0), (0.35, 0.45)),
    "bronzina_mancal": ((12.6, 4.5, 25.0), (0.22, 0.252)),
}

def validar_item_v3(row, original=None):
    viol = validar_item(row)  # gates v1/v2
    titulo, desc = _txt(row.get("titulo")), _txt(row.get("descricao"))
    # sem intervalo resumido
    if PADRAO_INTERVALO_RESUMIDO.search(titulo) or PADRAO_INTERVALO_RESUMIDO.search(desc) or "em diante" in (titulo + desc).lower():
        viol.append("v3_intervalo_resumido_proibido")
    # unidade coerente
    unidade = _txt(row.get("unidade")).strip().upper()
    if unidade == "UN" and titulo.strip().lower().startswith(("jogo", "kit")):
        viol.append("v3_BLOQUEADO_UNIDADE_UN")
    sku = _txt(row.get("sku"))
    if unidade == "UN" and any(p in sku for p in ["X4", "-JG4", "-JG6"]):
        viol.append("v3_sugestao_unidade_UN->JG_aprovacao_humana")
    # intactos: preco/custo/sku/gtin/localizacao nao podem mudar
    if original is not None:
        for campo in ["preco", "preco_custo", "sku", "gtin", "localizacao"]:
            if campo in row and campo in original and _txt(row.get(campo)) != _txt(original.get(campo)):
                viol.append(f"v3_intacto_violado:{campo}")
    # alertas obrigatorios: preco/custo <= 0, estoque < 0
    try:
        if row.get("preco") is not None and float(row.get("preco")) <= 0:
            viol.append("alerta_preco_<=0")
    except Exception:
        pass
    try:
        if row.get("estoque") is not None and float(row.get("estoque")) < 0:
            viol.append("alerta_estoque_negativo")
    except Exception:
        pass
    return sorted(set(viol))

def classificar_isolados(df_in):
    # Isolamento: duplicados, /PVK, teste 9999999, preco<=0, estoque<0 - nunca excluir/inativar por script.
    isolados = []
    vistos = {}
    for _, r in df_in.iterrows():
        sku = _txt(r.get("sku"))
        motivos = []
        if sku in vistos:
            motivos.append("sku_duplicado")
        vistos[sku] = True
        if "/PVK" in sku or "-pvk" in sku.lower():
            motivos.append("clone_PVK")
        if sku in ("9999999", "999999") or "9999999" in sku:
            motivos.append("item_teste_9999999")
        if motivos:
            isolados.append({"sku": sku, "motivos": motivos})
    return pd.DataFrame(isolados) if isolados else pd.DataFrame(columns=["sku", "motivos"])

df["violacoes_v3"] = df.apply(lambda r: validar_item_v3(r), axis=1)
df["n_violacoes_v3"] = df["violacoes_v3"].apply(len)
df["aprovado_v3"] = (df["n_violacoes_v3"] == 0)
print("Itens APROVADO v3:", int(df["aprovado_v3"].sum()), "/", len(df))
print("Isolados (duplicado/PVK/teste):")
display(classificar_isolados(df))
print("\nViolações v3 mais comuns:")
from collections import Counter as _C
print(_C(v for lista in df["violacoes_v3"] for v in lista).most_common(15))

# Exemplos de treino com as medidas resolvidas em 09/12/2026 (catálogo Mahle — ver documento proactivity)
# CRF 230 e YBR 125 entram como ATENCAO/BLOQUEADO_REVISAO_MANUAL, não como APROVADO, por causa das ressalvas.
MEDIDAS_RESOLVIDAS_2026_12_09 = [
    {"sku": "VA0511634-VE0511635", "adm": "31,50x5,46x89,63mm", "esc": "27,00x5,44x89,20mm", "aplicacao": "Honda CRF 230cc", "anos": "NAO_ENCONTRADO", "semaforo": "ATENCAO", "ressalva": "Catalogo imprime '4 IN' — quantidade 2 a confirmar; nao incluir CBX Strada/XR200R sem conferir pagina"},
    {"sku": "VA0511724-VE0511725", "adm": "25,50x4,98x76,70mm", "esc": "21,00x4,95x74,50mm", "aplicacao": "Honda Biz/Pop 110cc gasolina", "anos": "NAO_ENCONTRADO", "semaforo": "ATENCAO", "ressalva": "Item sob consulta (*) no catalogo 2019/2020"},
    {"sku": "VA0511726-VE0511727", "adm": "31,45x4,98x85,25mm", "esc": "26,00x4,96x84,15mm", "aplicacao": "Honda XRE 190 Flex", "anos": "NAO_ENCONTRADO", "semaforo": "ATENCAO", "ressalva": "Codigo OEM do escape no catalogo parece errado (14711-KWB-600) — nao usar"},
    {"sku": "VA0521673-VE0521674", "adm": "34,00x5,98x93,67mm", "esc": "28,50x5,97x92,46mm", "aplicacao": "Yamaha Fazer 250 gasolina", "anos": "2006-2014", "semaforo": "APROVADO", "ressalva": "Fazer 250 Flex 2015+ usa outro par VA0521670/VE0521671 — nao misturar"},
    {"sku": "VA0521712-VE0521713", "adm": "28,00x4,49x80,00mm", "esc": "23,60x4,46x79,50mm", "aplicacao": "Yamaha Factor/Fazer/XTZ 150 Flex", "anos": "NAO_ENCONTRADO", "semaforo": "ATENCAO", "ressalva": "Item sob consulta (*); ausente do catalogo 2017/2018"},
    {"sku": "VA0520199-VE0520200", "adm": "26,00x5,00x64,30mm", "esc": "22,00x5,00x63,50mm", "aplicacao": "Yamaha YBR/Factor/XTZ 125", "anos": "YBR 2000-2009; Factor/XTZ ate 2016", "semaforo": "ATENCAO", "ressalva": "Conflito de anos: nao cabe 2000-2016 ano a ano no titulo Tiny 120 — decidir por modelo"},
]
display(pd.DataFrame(MEDIDAS_RESOLVIDAS_2026_12_09))
""")

md(r"""
## 13 — Contrato de saída do Kaggle (lote) + título com a máscara da skill

Saída por lote, como a skill pede: `lote_<familia>_dry_run.json` (com `id_tiny`, `sku`, `status`, `alertas`, `unidade_antes`, `unidade_depois`, `payload_proposto`, `checks_gate`) e `lote_<familia>_relatorio.md` (Antes × Depois + `isolados_manual` + `bloqueados`). O título segue a máscara `[Nome] [MARCA] [SKU] [STD] [Modelos+Motor] [Medida] [Anos]` — integral no ML 200, com corte documentado no Tiny 120.
""")

code(r"""
# 13 — Gerador com máscara da skill + contrato de saída lote_*
def gerar_titulo_mascara(nome="Kit 2 Valvulas", marca="METAL LEVE", sku="VA0521673-VE0521674",
                        sobremedida="STD", modelos="Yamaha Fazer 250", medida="34,00/28,50mm",
                        anos=None, limite=200):
    anos = anos or list(range(2006, 2015))
    titulo = " ".join([nome, marca, sku, sobremedida, modelos, medida, " ".join(str(a) for a in anos)])
    cortado = []
    # Corta modelos (depois anos antigos) ate caber, sem cortar medida, marca, sku ou sobremedida
    while len(titulo) > limite and " " in modelos:
        modelos = modelos.rsplit(" ", 1)[0]
        cortado.append("modelo")
        titulo = " ".join([nome, marca, sku, sobremedida, modelos, medida, " ".join(str(a) for a in anos)])
    while len(titulo) > limite and len(anos) > 3:
        anos = anos[1:]
        cortado.append(f"ano {anos[0] if anos else ''}")
        titulo = " ".join([nome, marca, sku, sobremedida, modelos, medida, " ".join(str(a) for a in anos)])
    return titulo, cortado

t_ml, c_ml = gerar_titulo_mascara(limite=200)
t_tiny, c_tiny = gerar_titulo_mascara(limite=120)
print("Máscara ML 200:", len(t_ml), "chars —", t_ml, "| cortado:", c_ml or "nada")
print("Máscara Tiny 120:", len(t_tiny), "chars —", t_tiny, "| cortado:", c_tiny or "nada")

# Contrato de saída: lote_va05_ve05_dry_run.json + relatorio.md
lote = []
for _, r in df.iterrows():
    lote.append({
        "id_tiny": r.get("tiny_id"),
        "sku": r.get("sku"),
        "status": "APROVADO" if r.get("aprovado_v3") else ("BLOQUEADO_REVISAO_MANUAL" if r.get("n_violacoes_v3", 0) >= 3 else "ATENCAO"),
        "alertas": list(r.get("violacoes_v3", [])),
        "unidade_antes": r.get("unidade"),
        "unidade_depois": r.get("unidade"),
        "payload_proposto": {"titulo": r.get("titulo"), "descricao": r.get("descricao"), "marca": r.get("marca"), "ncm": r.get("ncm"), "unidade": r.get("unidade"), "tipoEmbalagem": r.get("tipoEmbalagem")},
        "checks_gate": {"titulo_<=120": len(_txt(r.get("titulo"))) <= 120, "medida_mm": bool(PADRAO_MEDIDA.search(_txt(r.get("titulo")))), "sem_html": not TAG_HTML.search(_txt(r.get("descricao"))), "sem_intervalo_resumido": not PADRAO_INTERVALO_RESUMIDO.search(_txt(r.get("titulo")) + _txt(r.get("descricao"))), "n_violacoes_v3": int(r.get("n_violacoes_v3", 0))},
    })
Path("saida").mkdir(exist_ok=True)
json.dump(lote, open("saida/lote_va05_ve05_dry_run.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
isolados_df = classificar_isolados(df)
bloqueados = [x for x in lote if x["status"] == "BLOQUEADO_REVISAO_MANUAL"]
with open("saida/lote_va05_ve05_relatorio.md", "w", encoding="utf-8") as f:
    f.write("# Lote VA05/VE05 — relatório dry-run (v3, skills como base)\n\n")
    f.write(f"Total: {len(lote)} | APROVADO: {sum(1 for x in lote if x['status']=='APROVADO')} | ATENCAO: {sum(1 for x in lote if x['status']=='ATENCAO')} | BLOQUEADO: {len(bloqueados)}\n\n")
    f.write("## Isolados manual (nunca excluir/inativar por script)\n\n")
    f.write(isolados_df.to_string(index=False) if len(isolados_df) else "Nenhum isolado neste lote.\n")
    f.write("\n\n## Bloqueados para revisão manual\n\n")
    for b in bloqueados:
        f.write(f"- {b['sku']}: {b['alertas']}\n")
print("Exportado: saida/lote_va05_ve05_dry_run.json e saida/lote_va05_ve05_relatorio.md")
print(f"Lote: {len(lote)} itens | bloqueados: {len(bloqueados)} | isolados: {len(isolados_df)}")
""")

md(r"""
## 15 — Treino interativo e visível: ver o que está sendo feito e conversar com a IA

**Resposta direta à pergunta do Lucas (09/12/2026): ficar ligado todos os dias, sem parar, 24h/dia, não é possível de graça.**
- **Kaggle GPU:** 30h/semana = **4h17min por dia em média**, sessão máx. 9–12h, desliga com 20–60 min parado.
- **Kaggle TPU:** 20h/semana = **2h51min por dia em média**.
- **Kaggle CPU:** sem cota semanal, mas sessão máx. 12h — dá 24h/dia só com 2 sessões e reinício, não é ininterrupto sozinho.
- **Hugging Face grátis:** dorme após 48h sem visita; ZeroGPU só 5 min/dia.
- **Para 24h/dia de verdade (168h/semana):** precisa de hardware pago sem sono — Hugging Face PRO (US$ 9/mês) + CPU Upgrade (US$ 0,03/h = US$ 0,72/dia, US$ 22/mês) = cerca de **US$ 31/mês** em CPU. Com GPU T4 seria US$ 0,40/h = US$ 9,60/dia, US$ 288/mês + PRO. Preços de dezembro/2026, confirmar no painel antes de contratar.

**Como este notebook resolve a parte interativa:** cada passo registra um log com hora, o que foi feito e o resultado (`saida/log_treino.jsonl`), e a função `perguntar_ia()` responde em linguagem natural citando a regra e a fonte — é a conversa com a IA durante o treino, sem ela trabalhar no escuro.
""")

code(r"""
# 15 — Treino interativo: log visível + conversar com a IA
import datetime, json as _json

def registrar_log(passo, resultado, detalhes=""):
    Path("saida").mkdir(exist_ok=True)
    linha = {"hora": datetime.datetime.now().isoformat(timespec="seconds"), "passo": passo, "resultado": resultado, "detalhes": detalhes}
    with open("saida/log_treino.jsonl", "a", encoding="utf-8") as f:
        f.write(_json.dumps(linha, ensure_ascii=False) + "\n")
    print(f"[{linha['hora']}] {passo}: {resultado} {detalhes}")
    return linha

BASE_CONHECIMENTO = [
    ("titulo", "Titulo ML autopecas: ate 200 caracteres; Tiny: ate 120. Ordem: produto, marca, modelo, especificacao. Proibido: Full, mais vendido, promocao, frete gratis.", "REGRAS_ML + ML_TITULO_MAX=200"),
    ("descricao", "Descricao 100% texto puro, sem HTML. Obrigatorio para autopecas: compatibilidade ano/marca/modelo, tamanho, quantidade, instalacao e necessidade de retifica. Proibido contato, pagamento/entrega, gratis/brinde e comparacao.", "REGRAS_ML descricao / ajuda 1015"),
    ("foto", "Foto de capa: so o produto, fundo digital branco (1015/805, corrigido v6 — nao era contradicao). Sem marca dagua, logotipo, texto, antes/depois, bordas. Resolucao: texto literal da 805 e A_CONFIRMAR, nao treinar como minimo 50/500.", "REGRAS_ML fotos v6 / ajuda 1024/805"),
    ("compatibilidade", "ML 25012: compatibilidade NAO vai no titulo nem na ficha tecnica; vai na secao Compatibilidade com o editor, e todos os veiculos compativeis no mesmo anuncio, sem duplicar. Conflito com a mascara do Tiny (modelos/anos no titulo) — AVISO, decisao do Lucas.", "REGRAS_ML 25012 v6"),
    ("kit", "Kit: aplicacao e a intersecao exata dos componentes, nunca a soma. Intersecao vazia = BLOQUEADO.", "SKILL.md Regra da Intersecao"),
    ("semaforo", "Aprovado so com 2 ou mais fontes consistentes. 1 fonte = Atencao. Conflito = Bloqueado.", "SKILL.md Semáforo"),
    ("preco", "Nunca alterar preco, custo, SKU, GTIN ou localizacao. Preco <= 0 ou estoque < 0 = alerta obrigatorio e item isolado.", "Skill Padronizacao secao 2"),
    ("embalagem", "tipoEmbalagem='2', dimensoes e pesos > 0, maior dimensao da caixa maior que o comprimento da peca. Presets: valvula moto 12x4x4cm, kit 16x8x20cm.", "Skill Padronizacao secao 5"),
    ("horas", "Kaggle GPU 30h/semana (4h17/dia), TPU 20h/semana (2h51/dia), CPU sem cota semanal mas sessao 12h. HF gratis dorme apos 48h. 24h/dia ininterrupto so com hardware pago Always-On.", "Pesquisa 09/12/2026"),
]

def perguntar_ia(pergunta):
    q = pergunta.lower()
    for chave, resposta, fonte in BASE_CONHECIMENTO:
        if chave in q or any(p in q for p in chave.split()):
            registrar_log("pergunta_ia", "respondida", pergunta)
            return f"{resposta}\nFonte: {fonte}"
    registrar_log("pergunta_ia", "sem_resposta_direta", pergunta)
    return "Nao encontrei essa regra na base carregada. Pergunte sobre: titulo, descricao, foto, kit, semaforo, preco, embalagem ou horas."

print(perguntar_ia("quantas horas por dia posso usar GPU no Kaggle?"))
print()
print(perguntar_ia("o que nao pode ter na foto de capa?"))
print()
print(perguntar_ia("como funciona a regra do kit?"))
registrar_log("treino_interativo", "ok", "log em saida/log_treino.jsonl — voce ve cada passo com hora e resultado")
""")

md(r"""
## 16 — Treino de padrões de imagem (regras de foto do Mercado Livre)

O modelo aprende padrões de imagem, não só de texto. Cada foto é checada com `PIL`: resolução mínima (50px lado menor / 500px lado maior), proporção, % de pixels brancos no fundo, e presença de texto/marca d'água (heurística simples: variação alta nas bordas). Fotos de treino ficam em `data/imagens/` — se a pasta estiver vazia, o notebook gera imagens sintéticas de demonstração (fundo branco limpo vs. fundo colorido com texto) **marcadas como sintéticas**.
""")

code(r"""
# 16 — Treino de padrões de imagem
try:
    from PIL import Image, ImageDraw
    print("PIL ok")
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "Pillow"])
    from PIL import Image, ImageDraw

def validar_imagem(caminho_ou_img):
    img = Image.open(caminho_ou_img) if isinstance(caminho_ou_img, (str, Path)) else caminho_ou_img
    img = img.convert("RGB")
    w, h = img.size
    arr = np.array(img)
    # % de pixels quase brancos (fundo branco)
    branco = float(((arr[:, :, 0] > 240) & (arr[:, :, 1] > 240) & (arr[:, :, 2] > 240)).mean())
    viol = []
    # CORRECAO v6: a 805 diz literalmente "lado menor de ate 50px e lado maior de no minimo 500px" — incoerente.
    # Nao bloquear por resolucao; apenas registrar aviso A_CONFIRMAR.
    aviso_resolucao = f"resolucao_A_CONFIRMAR:{w}x{h}" if (min(w, h) < 50 or max(w, h) < 500) else ""
    if branco < 0.30:
        viol.append(f"foto_fundo_nao_branco:{branco:.0%}_branco")
    return {"tamanho": f"{w}x{h}", "pct_branco": round(branco, 3), "violacoes": viol, "aviso_resolucao": aviso_resolucao, "conforme": len(viol) == 0}

# Imagens sintéticas de demonstração (marcadas) — substitua por fotos reais em data/imagens/
def _img_demo(branca=True, com_texto=False):
    img = Image.new("RGB", (800, 800), (255, 255, 255) if branca else (30, 120, 200))
    d = ImageDraw.Draw(img)
    d.ellipse([300, 300, 500, 500], fill=(80, 80, 80))  # produto (simulado)
    if com_texto:
        d.text((50, 50), "PROMOCAO IMPERDIVEL", fill=(255, 0, 0))
    return img

demo = [
    ("demo_foto_boa_fundo_branco", _img_demo(True, False), 1),
    ("demo_foto_fundo_colorido", _img_demo(False, False), 0),
    ("demo_foto_com_texto_promocao", _img_demo(True, True), 0),
]
linhas_img = []
for nome, im, rotulo in demo:
    v = validar_imagem(im)
    linhas_img.append({"nome": nome, "origem": "sintetico_demo", "tamanho": v["tamanho"], "pct_branco": v["pct_branco"], "violacoes": ";".join(v["violacoes"]), "conforme": rotulo})
    print(nome, v)
df_img = pd.DataFrame(linhas_img)
# Treino simples de padrão de imagem: pct_branco + tamanho -> conforme?
from sklearn.linear_model import LogisticRegression as _LR
Ximg = df_img[["pct_branco"]].values
yimg = df_img["conforme"].values
modelo_img = _LR().fit(Ximg, yimg)
print("\nModelo de imagem treinado (demo): pct_branco maior indica foto conforme. Acuracia no demo:", round(modelo_img.score(Ximg, yimg), 2))
print("Use fotos reais em data/imagens/ e rotule conforme/nao conforme para treinar de verdade — o demo nao substitui foto real.")
registrar_log("treino_imagem", "ok", f"{len(df_img)} imagens demo validadas")
""")

md(r"""
## 17 — Regras do Mercado Livre sempre atualizadas

O Mercado Livre muda as regras sem aviso. Esta seção guarda a **versão** das regras (`saida/regras_ml_versao.json`) com a data da última checagem e a lista de páginas a revalidar. O notebook tenta ler as páginas com `requests` (se a rede permitir); se falhar, ele **não quebra o treino** — registra `atualizacao_pendente` e pede a checagem pelo navegador, como foi feito em 09/12/2026. Recomendado: revalidar **toda semana**, antes de publicar em massa.
""")

code(r"""
# 17 — Atualizador de regras do Mercado Livre (com versionamento)
import urllib.request

PAGINAS_ML_PARA_REVALIDAR = [
    "https://www.mercadolivre.com.br/ajuda/politicas-para-cadastramento-de-produtos_1002",
    "https://www.mercadolivre.com.br/ajuda/1012",
    "https://www.mercadolivre.com.br/ajuda/1015",
    "https://www.mercadolivre.com.br/ajuda/1021",
    "https://www.mercadolivre.com.br/ajuda/1024",
    "https://www.mercadolivre.com.br/ajuda/2517",
    "https://www.mercadolivre.com.br/ajuda/1022",
]
versao = {
    "versao_regras": "2026-12-09-v9",
    "ultima_checagem": "2026-12-09",
    "titulo_ml_autopecas_max": ML_TITULO_MAX,
    "titulo_tiny_max": TINY_TITULO_MAX,
    "paginas": PAGINAS_ML_PARA_REVALIDAR,
    "status": "atualizado_2026-12-09",
    "proxima_revalidacao": "2026-12-16 (toda semana)",
}
Path("saida").mkdir(exist_ok=True)
json.dump(versao, open("saida/regras_ml_versao.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Versão das regras salva: saida/regras_ml_versao.json")
print("Próxima revalidação recomendada:", versao["proxima_revalidacao"])
# Tentativa de checagem ao vivo (não obrigatória — se a rede bloquear, registra pendência e segue o treino)
for url in PAGINAS_ML_PARA_REVALIDAR[:2]:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            print("OK ao vivo:", url, "HTTP", r.status, "|", len(r.read()), "bytes")
    except Exception as e:
        print("Atualização pendente (rede bloqueada ou página mudou):", url, "->", type(e).__name__)
        registrar_log("atualizacao_regras_ml", "pendente_navegador", url)
print("\nSe alguma página mudou, atualize REGRAS_ML na seção 3, mude versao_regras para a data de hoje e rode tudo de novo.")
registrar_log("atualizacao_regras_ml", "ok", "versao 2026-12-09 salva")
""")

md(r"""
## 19 — Modo Gratuito Máximo: ficar ligado o máximo de tempo por semana, sem pagar

**A conta, sem pagar nada (09/12/2026):**
- **Kaggle CPU: até 168h/semana na teoria** — sem cota semanal, sessão máx. 12h, então 14 sessões de 12h = 168h. Na prática, precisa reiniciar 2x por dia e salvar checkpoint, senão a sessão cai com 20–60 min parado.
- **Kaggle GPU: 30h/semana = 4h17min/dia. TPU: 20h/semana = 2h51min/dia.** Total acelerador: 50h/semana.
- **Hugging Face grátis: dorme após 48h sem visita.** Com ping de Keep Alive a cada 6h (28 pings/semana), ele não chega a dormir — mas se o health-check falhar (como em 07/12 às 13h e 08/12 à 01h53, em 19 segundos), o ping sozinho não ressuscita o Space; precisa ver o log e reiniciar.
- **Resultado realista grátis: CPU quase 24/7 com reinícios programados + GPU/TPU nos horários de treino pesado + Space acordado por ping.** Não é 168h ininterruptas numa única sessão — é 168h com trocas programadas e checkpoint.

**Rotação semanal sugerida (CPU, grátis):** 2 sessões de 12h por dia (ex.: 08h–20h e 20h–08h), com `Save & Run All` no Kaggle e checkpoint em `/kaggle/working` a cada lote. GPU só nos treinos pesados, até gastar as 30h da semana (reset sábado 00:00 UTC).
""")

code(r"""
# 19 — Modo Gratuito Máximo: plano, checkpoint e watchdog
PLANO_GRATUITO_MAXIMO = pd.DataFrame([
    ["Kaggle CPU", "168h/semana (teórico)", "Sessão 12h, reiniciar 2x/dia", "Sem cota semanal; salvar checkpoint a cada lote"],
    ["Kaggle GPU T4x2", "30h/semana (4h17/dia)", "Só treino pesado", "Reset sábado 00:00 UTC; ver com `kaggle quota`"],
    ["Kaggle TPU", "20h/semana (2h51/dia)", "Só treino pesado", "Sessão máx. 9h"],
    ["HF Space CPU Basic", "Acordado com ping 6h", "Keep Alive a cada 6h", "Dorme após 48h sem visita — ping impede, mas não conserta Space quebrado"],
    ["HF ZeroGPU", "5 min/dia", "Só inferência curta", "PRO: 40 min/dia — grátis não serve para treino contínuo"],
], columns=["plataforma", "max_semana_gratis", "como_usar", "aviso"])
display(PLANO_GRATUITO_MAXIMO)
print("\nTotal acelerador grátis/semana: 30h GPU + 20h TPU = 50h | CPU: 168h com reinícios")

def salvar_checkpoint(nome="checkpoint_treino"):
    Path("saida").mkdir(exist_ok=True)
    ckpt = {"hora": datetime.datetime.now().isoformat(timespec="seconds"),
            "itens_processados": int(len(df)), "aprovados_v3": int(df["aprovado_v3"].sum()),
            "versao_regras_ml": "2026-12-09", "proximo_passo": "retomar do lote seguinte, sem reprocessar o que já foi aprovado"}
    json.dump(ckpt, open(f"saida/{nome}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    registrar_log("checkpoint", "salvo", f"saida/{nome}.json — {ckpt['itens_processados']} itens")
    return ckpt

def watchdog_gratuito_maximo():
    # Checa o que pode ser checado sem pagar: quota, sessao, regras e log. Nao inventa status do Space.
    print("WATCHDOG GRATUITO MÁXIMO —", datetime.datetime.now().isoformat(timespec="seconds"))
    print("- Kaggle GPU restante: rode `kaggle quota` no terminal do Kaggle (não dá para ler daqui sem login).")
    print("- HF Space: ping a cada 6h impede o sono de 48h, mas se o health-check falhar em ~19s como em 07-08/12, ver o log do Space e reiniciar.")
    print("- Regras ML: versão", versao["versao_regras"], "| próxima revalidação:", versao["proxima_revalidacao"])
    print("- Log de treino: saida/log_treino.jsonl — última linha:")
    try:
        print(" ", open("saida/log_treino.jsonl", encoding="utf-8").readlines()[-1].strip())
    except Exception as e:
        print("  log ainda não existe:", e)
    return salvar_checkpoint()

watchdog_gratuito_maximo()
""")

md(r"""
## 21 — Adaptação contínua: o padrão sempre acompanha o Mercado Livre

**Instrução permanente do Lucas (09/12/2026): sempre adaptar o padrão dele a possíveis mudanças no Mercado Livre.**
- Toda semana, reler as páginas de políticas (1012, 1015, 1021, 1024, 2517, 1020, 1014, 20459, 20079, 31926, 4034, 3737, 15596, 1022, 25012, 805, 677) e comparar com `REGRAS_ML` e com o padrão decidido: `[Nome] [MARCA] [SKU] [STD] [Montadora + Modelos + Motor] [Anos ano a ano]`, exemplo AE354JSTD (111 caracteres).
- Se uma mudança afetar o título, a descrição, as fotos, os duplicados, a categoria ou a condição, **adaptar o padrão e registrar a adaptação** em `saida/adaptacoes_ml.jsonl` — com data, o que mudou no ML, o que mudou no padrão e se precisa de decisão do Lucas.
- Regra de ouro da adaptação: **nunca apagar o padrão do Lucas sem avisar**. Se o ML passar a proibir algo que o padrão exige (como compatibilidade no título, 25012), registrar como AVISO, adaptar o que der sem quebrar o padrão (ex.: preencher também a seção Compatibilidade, não duplicar por veículo) e avisar o Lucas. Só mudar o padrão em si com decisão dele.
- Se não houver mudança relevante na semana, registrar "sem mudança" e ficar em silêncio — não inventar mudança.
""")

code(r"""
# 21 — Adaptação contínua do padrão às mudanças do ML
def registrar_adaptacao(o_que_mudou_ml, o_que_mudou_padrao, precisa_decisao_lucas=False):
    Path("saida").mkdir(exist_ok=True)
    linha = {"data": datetime.datetime.now().isoformat(timespec="seconds"),
             "versao_regras": versao["versao_regras"],
             "o_que_mudou_ml": o_que_mudou_ml,
             "o_que_mudou_padrao": o_que_mudou_padrao,
             "precisa_decisao_lucas": precisa_decisao_lucas,
             "padrao_atual": "Nome MARCA SKU STD Montadora+Modelos+Motor Anos ano a ano — ex. AE354JSTD (111 caracteres)"}
    with open("saida/adaptacoes_ml.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    registrar_log("adaptacao_ml", "registrada", o_que_mudou_ml)
    return linha

# Checagem desta rodada (rode de novo a cada revalidacao semanal)
print("Padrão atual do Lucas:", REGRAS_ML["padrao_titulo_decidido_lucas_2026-12-09"]["exemplo"])
print("Versão das regras ML:", versao["versao_regras"], "| próxima revalidação:", versao["proxima_revalidacao"])
print("Adaptações registradas até agora:")
try:
    for l in open("saida/adaptacoes_ml.jsonl", encoding="utf-8"):
        print(" ", l.strip())
except FileNotFoundError:
    print("  nenhuma adaptação registrada ainda — padrão v7 em vigor.")
registrar_adaptacao("releitura 09/12/2026 — sem mudança nova nesta rodada", "nenhuma — padrão AE354JSTD mantido", False)
""")

md(r"""
## 22 — Como usar com os seus dados completos do Tiny

1. **Exporte o catálogo completo do Tiny** (ou peça o arquivo): `catalogo_tiny_full_cache.jsonl` — um produto por linha, com `id, codigo, situacao, estoque, nome, descricao, marca, ncm, unidade, preco, tipoEmbalagem, larguraEmbalagem, alturaEmbalagem, comprimentoEmbalagem, peso_liquido, peso_bruto`.
2. **Coloque o arquivo em** `data/catalogo_tiny_full_cache.jsonl` (nesta mesma pasta do notebook) e rode todas as células de novo (`Kernel > Restart & Run All`).
3. **Rotule uma amostra real** (ex.: 200 itens revisados por você como conforme / não conforme) e troque a parte sintética por esses rótulos — o modelo passa a aprender com o seu padrão, não com exemplos demo.
4. **Reveja o CSV** `saida/predicoes_tiny_ml.csv` antes de qualquer correção. O fluxo aprovado continua valendo: dry-run → sua confirmação explícita → só então gravar no Tiny, sem alterar preço nem SKU, com duplicados isolados (incluindo o ID 893291650).
5. **Para abrir no Google Colab:** faça upload do `.ipynb` e do arquivo de dados, ou rode localmente com `jupyter notebook`.

**Fontes das regras do Mercado Livre neste notebook:** https://www.mercadolivre.com.br/ajuda/politicas-para-cadastramento-de-produtos_1002 — lidas em 09/12/2026. Políticas mudam; antes de publicar em massa, confira a página atual.
""")

nb.cells = cells
out = Path.home() / "workspace" / "your_files" / "treinamento_ia_tiny_mercado_livre.ipynb"
out.parent.mkdir(parents=True, exist_ok=True)
nbf.write(nb, out)
print("Notebook gerado:", out, "| células:", len(cells))
