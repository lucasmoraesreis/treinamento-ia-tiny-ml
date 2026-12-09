# Regras de Negócio Automáticas — Auditoria de Catálogos (Tiny/Olist ERP)

Este documento consolida os **7 grupos de problemas** que o sistema (`core/validator.py`, `core/kit_auditor.py`, `core/ai_worker.py` e `app.py`) verifica automaticamente em todo ciclo 24/7, mantendo `TINY_WRITE_ENABLED=false` como padrão seguro:

1. **Kits sem baixa automática / classe incorreta / estoque negativo (`core/kit_auditor.py`):**
   - Detecta `KIT_COMO_SIMPLES` (`classe_produto != 'K'`), `KIT_SEM_COMPONENTES` (`kit` vazio) e estoque negativo/zerado (`BC405-BB223-025`, `VA0510227-VE0510228`, `KT5W30FGM`, `KT5W30GM`, `KITFILTROECOSP`). Nunca altera `S -> K` sem autorização explícita.
2. **Bomba d'água / NCM `8413.30.90` (`core/validator.py`):**
   - Bloqueia termos genéricos (`Bomba / Componente Mecânico`, `Componente Mecânico`, `Bomba /`, `Linha Leve Automotiva`, `Peça Reposição Qualidade OEM Nota Fiscal`) e exige tipo explícito (`Bomba d'Água`, `Bomba de Óleo`, etc. — ex.: `354009` INDISA).
3. **Kits de óleo e filtros (`core/validator.py` + `lote_quarentena_reparo_propostas.json`):**
   - Remove prefixos clonados (`Componente Motor STD TAKAO`), aplica Regra da Interseção (viscosidade `5W30` vs `0W20`, injeção direta vs indireta) e sinaliza divergências de marca.
4. **Juntas de cabeçote e jogos de juntas (`JCBCY20`, `JCBD*`):**
   - Bloqueia aplicação clonada (`Corsa Celta Prisma Classic Onix 1.0`) e incompatibilidade de bore (`JCBCY20` 79mm vs 83,5mm); sinaliza revisão em itens industriais (`JCBD23F`).
5. **Filtros BOSCH (`0986B00043*`, `0986B00044*`, `0986B00045*`):**
   - Mantém código oficial Bosch, remove `P43`/`P45`/`B7TOP34S` quando indevidos, remove boilerplate e templates clonados (`Gol Voyage... 1981` em `-AUDI`/`-FORD`).
6. **Anéis e pistões (`ASFO25B/*`, `PFO25B*`):**
   - Remove `Gasolina` redundante após `Flex`, confere coerência de medida (`0,50mm`, `1,00mm`, `STD`) e lista anos sem intervalos ou duplicações.
7. **Campos fiscais e cadastro divergentes (`5W30ACD`, `5W30OMN`):**
   - Sinaliza `origem` vazia (erro fiscal `codigo_erro 31` no Tiny) e divergência de marca/GTIN/fornecedor.
