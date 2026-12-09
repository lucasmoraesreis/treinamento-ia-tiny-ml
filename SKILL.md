---
name: validacao-aplicacao-autopecas
description: Valida e cruza dados de aplicação e compatibilidade de autopeças antes de qualquer inserção, correção ou enriquecimento de títulos, descrições, fichas técnicas ou tabelas de compatibilidade em catálogos, planilhas, ERPs (Tiny ERP) ou marketplaces (Mercado Livre). Use sempre que o usuário pedir para alterar dados no catálogo, auditar planilhas ou cadastros de ERP, montar ou validar kits e conjuntos automotivos, enriquecer fichas técnicas, corrigir títulos/descrições de peças automotivas, consultar aplicações ou verificar todas as compatibilidades de um SKU ou código de fabricante automotivo (como Takao, Metal Leve, Bosch, Sabó, Indisa, Mann-Filter e similares).
---

# Validação e Cruzamento de Aplicações de Autopeças

Este fluxo garante precisão técnica absoluta antes de gravar, alterar ou publicar dados de autopeças em catálogos, planilhas, ERPs ou marketplaces. Ele impede erros de aplicação, devoluções e poluição de catálogo cruzando código exato, catálogo oficial do fabricante, referências OEM e especificações dimensionais.

Consulte os arquivos de referência conforme necessário:
- `references/fabricantes.md`: Mapa técnico detalhado dos 21 fabricantes prioritários (decodificação, impressão digital física, pivôs OEM e contra-provas).
- `references/categorias-fallback.md`: Regras por categoria técnica para qualquer fabricante fora da lista dos 21 (SKF, Sachs, Valeo, Contitech, Monroe, Denso, etc.).

---

## 1. Etapa 0: Triagem (Operação além de Peça Única)

Antes de pesquisar ou alterar qualquer registro, classifique a entrada em um dos 4 cenários:

### A. Peça Avulsa Simples
- Aplique diretamente o **Método dos 4 Saltos** (Seção 2).

### B. Família / Variações (Grade)
- Aplica-se a sobremedidas (`STD`, `0,25`, `0,50`, `1,00`), lados (`LE` / `LD` / `Par`), eixos (`Dianteiro` / `Traseiro`) ou quantidades (`Unidade` vs `Jogo`).
- **Procedimento:** Agrupe pelo **código-raiz**, execute a validação completa uma única vez e propague a aplicação para toda a grade, ajustando apenas o atributo específico da variação (ex.: diâmetro nominal + sobremedida, ou lado de montagem). Isso garante consistência entre anúncios irmãos e economiza tempo/requisições.

### C. Kits e Conjuntos (Monomarca ou Multimarca)
- Ex.: Kit Retífica (pistão + anel + bronzina + junta), Kit Distribuição (correia + tensor + bomba d'água), Kit Revisão (filtros + velas) ou Kit Freio (disco + pastilha).
- **Regra da Interseção (Obrigatória):** A aplicação de um kit **NUNCA é a soma** das aplicações das peças; ela é estritamente a **interseção exata** de todos os componentes do kit.
  - *Exemplo:* Se o disco aplica de **2012 a 2020**, mas a pastilha do kit só aplica na pinça usada de **2014 a 2018**, o kit inteiro só pode ser validado para **2014 a 2018**.
  - **Bloqueio:** Se não houver interseção válida entre todos os itens do kit, classifique como **🔴 Bloqueado** e informe exatamente qual peça conflita com qual.

### D. Auditoria e Correção em Lote (Catálogo, Planilha ou ERP)
- Deduplique códigos repetidos e agrupe variações de grade antes de pesquisar.
- Cruze o cadastro atual contra os dados validados pelos 4 saltos.
- Gere um relatório de **Diff (Antes × Depois)** item a item acompanhado do status do Semáforo (Seção 3), nunca sobrescrevendo cegamente registros com conflito ou dúvida.

---

## 2. Núcleo da Pesquisa: Método dos 4 Saltos (Pivôs Encadeados)

Nunca confie em uma busca rasa nem em títulos repetidos de marketplaces. O dado descoberto em cada salto serve como chave de pesquisa para o salto seguinte:

### Salto 1 — Normalização e Decodificação do Código
- Decodifique prefixos, raízes e sufixos conforme o padrão do fabricante (`references/fabricantes.md`).
- Verifique letras finais, espaços, traços ou variantes omitidas (uma única letra ausente pode separar gerações totalmente diferentes do mesmo motor).
- Identifique a peça exata, o fabricante, a família do motor/sistema e peças irmãs do conjunto.
- *Exemplo de referência:* A entrada `"asfo25 takao"` se decodifica como `AS` (Anel de Segmento) + `FO` (Ford) + `25` (motor 2.5). Pesquisar a raiz revela que o código completo de catálogo é **`ASFO25B`** (`AS FO 25B`) e o pistão irmão é o **`PFO25B`**.

### Salto 2 — Extração da "Impressão Digital" Física (Catálogo Oficial Brasil)
- Levante a aplicação oficial para o mercado brasileiro registrando: **Montadora, Modelo, Motorização completa (cilindrada, válvulas e código/família do motor), Combustível (Gasolina, Flex, Diesel, Hybrid), Anos exatos (início e fim ano a ano) e Versões relevantes**.
- Extraia os **parâmetros físicos/elétricos obrigatórios** que provam a compatibilidade (ex.: diâmetro do cilindro e canaletas; rosca e válvula bypass; nº de dentes e largura; código WVA e sistema de pinça; diâmetro do disco e estrias; pinagem e pressão em bar).
- **Regra:** Medidas físicas funcionam como prova real; dois veículos só compartilham a peça se a especificação técnica bater integralmente.

### Salto 3 — Pivô por Código OEM e Equivalentes Globais
- Converta o código do fabricante para o **código original da montadora (OEM)** e para equivalentes reconhecidos de mercado (nacionais e internacionais, ex.: Hastings, Sealed Power, TecDoc, WVA/FMSI).
- Use o código OEM para verificar:
  1. Se existem anos adicionais, versões híbridas ou motorizações omitidas no catálogo resumido.
  2. Quais modelos importados/globais compartilham exatamente o mesmo conjunto técnico.
- **Separação obrigatória:** Mantenha em blocos distintos o que é **Aplicação Oficial Brasil** e o que veio **apenas via conversão OEM (importados/estendidos)**, para não poluir títulos e anúncios locais com veículos irrelevantes.

### Salto 4 — Caça a Falsos Positivos (Contra-prova Defensiva)
- Execute duas verificações obrigatórias para descobrir **"Onde NÃO aplicar"**:
  1. **Variação de código / motores homônimos:** Verifique se existe outro motor com mesma cilindrada, mas geração, quantidade de válvulas, câmbio, pinça ou caixa de direção diferente (ex.: no caso do `ASFO25B` do Ford 2.5 16V Duratec de 89,00 mm, verificar o código sem letra `PFO25` expõe a Ranger 2.5 8V 1998–2001 de 90,74 mm que usa o anel `ASFO23A` — evitando devolução garantida).
  2. **Busca inversa pelas medidas puras:** Pesquise apenas as medidas principais para detectar se distribuidoras citam a peça em outra montadora por coincidência parcial (ex.: mesmo diâmetro nominal, mas profundidade radial, pino ou encaixe diferente). Nunca aprove coincidência parcial como aplicação garantida — isole sempre como alerta técnico que exige conferência física.

---

## 3. Critério de Consenso e Semáforo de Decisão

Somente aprove a gravação ou inclusão de um veículo/ano quando confirmado por **pelo menos 2 fontes consistentes** (ex.: catálogo oficial do fabricante + especificação física ou código OEM). Classifique cada item validado antes de alterar o catálogo:

- 🟢 **Aprovado:** Confirmado por ≥ 2 fontes consistentes, medidas físicas fechadas e sem conflito com o SKU. Liberado para gravar/atualizar título, descrição e tabela de compatibilidade.
- 🟡 **Atenção / Revisão:** Peça válida, porém com condicionante que deve constar no anúncio ou exigir confirmação humana (ex.: ano de transição onde o OEM vai 1 ano além do catálogo BR; veículo que saiu de fábrica com 2 sistemas de pinça ou 2 fabricantes de caixa de direção; variação com/sem ABS; aplicação secundária apenas via OEM importado).
- 🔴 **Bloqueado (Não alterar):** Código incompleto/ambíguo sem confirmação única, divergência grave contra o cadastro atual (ex.: anúncio cadastrado em motor 8V quando o SKU é 16V), ausência de medidas mínimas para validação ou kit com interseção vazia entre componentes.

---

## 4. Estrutura Padrão de Saída (Antes de Alterar o Catálogo)

### A. Para Peça Única / Família
1. **Status do Semáforo:** `🟢 Aprovado` | `🟡 Atenção/Revisão` | `🔴 Bloqueado`
2. **Identificação da peça:** Código validado, fabricante, categoria/tipo e família de motor ou sistema.
3. **Aplicação oficial no Brasil:** Montadora, modelo, motorização completa, combustível, anos exatos (listados um a um) e versões.
4. **Outros modelos compatíveis (via OEM):** Modelos importados ou anos estendidos separados claramente da lista BR (quando existirem).
5. **Especificações técnicas e referências cruzadas:** Impressão digital física + códigos OEM e equivalentes confirmados.
6. **Restrições e alertas (Onde NÃO aplicar):** Falsos positivos, motores homônimos incompatíveis e pontos que exigem conferência física.

### B. Para Kits e Conjuntos
- Resumo técnico de cada componente individual.
- **Interseção Final Aprovada:** Faixa restrita de veículos e anos em que todos os componentes são comprovadamente compatíveis.
- Eventuais conflitos detectados que reduzem a faixa de compatibilidade ou bloqueiam o kit.

### C. Para Auditoria e Correção em Lote (ERP / Planilhas)
- Tabela Diff:
  `| SKU | Fabricante | Status Semáforo | Cadastro Atual | Proposta Validada | Motivo / Alerta Técnico |`
- Itens classificados como `🔴 Bloqueado` nunca recebem alteração automática e são mantidos para conferência humana.

---

## 5. Regras de Ouro (Invioláveis)

1. **Nunca confiar em um único anúncio de marketplace** como fonte de verdade.
2. **Nunca misturar Aplicação Oficial Brasil com compatibilidades importadas via OEM** no mesmo bloco sem distinção clara.
3. **Nunca somar aplicações em kits** — aplicar estritamente a **Regra da Interseção**.
4. **Atenção a ano de fabricação vs ano-modelo:** quando o OEM estender além do catálogo oficial BR, registrar a observação em vez de assumir compatibilidade cega.
5. **Coincidência parcial de medida ≠ encaixe garantido:** sinalizar sempre como alerta técnico e não cadastrar como compatibilidade confirmada.
