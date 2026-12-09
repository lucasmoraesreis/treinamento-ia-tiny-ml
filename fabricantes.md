# Mapa Técnico dos 21 Fabricantes Prioritários

Guia de consulta rápida por fabricante contendo decodificação de código, parâmetros físicos obrigatórios (impressão digital), pivôs OEM/equivalentes e contra-provas defensivas para evitar erros e devoluções.

---

## Grupo 1: Motor e Vedações (Retífica)

### 1. Takao
- **Decodificação:** Prefixo indica o tipo de peça (`AS` anel de segmento, `P` pistão, `BB` bronzina de biela, `BC` bronzina de mancal, `AE` arruela de encosto, `VL`/`CVAS` válvula admissão, `VE`/`CVES` válvula escape, `JG` junta, `TV` tucho, `CC` camisa, `BA` bomba d'água, `BD` bomba de óleo, `KC`/`KT` kit corrente). Seguido da montadora (`FO` Ford, `FI` Fiat, `VW` Volkswagen, `GM` Chevrolet, `TO` Toyota, `HO` Honda, `RN` Renault, `PG` Peugeot/Citroën) + cilindrada/família + letra de geração (`A`, `B`, `C`...).
- **Impressão Digital Física:** Diâmetro do cilindro, largura e perfil das canaletas (ex.: 1,2 / 1,2 / 2,0 mm), diâmetro do pino, altura de compressão e sobremedida (`STD`, `0,25`, `0,50`, `0,75`, `1,00`).
- **Pivôs OEM / Equivalentes:** Metal Leve (Mahle), OEM da montadora, Hastings, Kolbenschmidt (KS), Suloy.
- **Contra-prova Defensiva:** Verificar ausência de letra final (ex.: `PFO25` sem letra vs `PFO25B`). Sem letra refere-se ao motor antigo 8V (Ranger 2.5 8V 90,74 mm), enquanto `B` refere-se ao 16V Duratec moderno (89,00 mm).

### 2. Metal Leve (MAHLE)
- **Decodificação:** `PA` pistão com anel, `A`/`S`/`SNA` anéis, `BB` bronzina de biela, `BC` bronzina de mancal, `AE` arruela de encosto, `VA` válvula admissão, `VE` válvula escape, `K` kit camisa; linha filtros MAHLE: `OC`/`OX` (óleo), `LX` (ar), `KL` (combustível).
- **Impressão Digital Física:** Diâmetro do cilindro, perfil e altura das canaletas, geometria do topo/câmara do pistão (taxa de compressão Gasolina vs Flex), tipo de pino (flutuante com trava vs prensado).
- **Pivôs OEM / Equivalentes:** Kolbenschmidt (KS), Suloy, Takao, OEM global (Catálogo TecDoc / MAHLE Aftermarket).
- **Contra-prova Defensiva:** Pistões de mesma medida com taxa de compressão divergente (pistão de Gasolina montado em Flex causa detonação ou perda severa de potência) e anéis com espessura ou bisel diferente.

### 3. Sabó
- **Decodificação:** `0xxxx` retentores avulsos; `7xxxx` juntas avulsas; `8xxxx` jogos de juntas de motor. Sufixos técnicos: `BRG`, `BRAG`, `BRGF` indicam o tipo de lábio de vedação, mola e material (NBR, FPM/Viton, PTFE).
- **Impressão Digital Física:** Retentor: diâmetro do eixo × diâmetro do alojamento × altura (ex.: 35 × 48 × 7 mm) + sentido de rotação (horário `R`, anti-horário `L`, bidirecional `W`). Junta: material (chapa metálica MLS vs fibra/grafite) e diâmetro dos furos de cilindro.
- **Pivôs OEM / Equivalentes:** Elring, Corteco, Victor Reinz, Bastos, Taranto e OEM da montadora.
- **Contra-prova Defensiva:** Retentor com medidas idênticas mas sentido de rotação invertido vaza óleo imediatamente após a montagem. Conferir se jogo de junta `8xxxx` inclui ou exclui retentores (`c/ret` vs `s/ret`).

### 4. Bastos Juntas
- **Decodificação:** Prefixo numérico de montadora (`111xxx` VW, `121xxx` GM, `131xxx` Ford, `141xxx` Fiat, `151xxx` importados). Sufixos: `PK` (jogo fibra/sem retentor), `PKR` (com retentores), `PK30` (sobremedida retífica 0,30 mm), `MLS` (aço multi-folhas).
- **Impressão Digital Física:** Diâmetro dos furos dos cilindros, espessura da junta do cabeçote montada (nominal vs sobremedida) e material (fibra vs aço MLS).
- **Pivôs OEM / Equivalentes:** Sabó, Taranto, Elring, Ajusa e OEM da montadora.
- **Contra-prova Defensiva:** Nunca aplicar junta de fibra em motor concebido para cabeçote e bloco de alumínio com aperto angular (exige MLS), nem aplicar junta STD em bloco aplainado na retífica (exige sobremedida `PK30` ou picotes diesel).

---

## Grupo 2: Arrefecimento e Bombas

### 5. Indisa
- **Decodificação:** Séries numéricas por linha de produto (`25xxxx` / `35xxxx` / `45xxxx` / `7000xx` bombas d'água, `10xxxx` bombas de óleo, `40xxxx` bombas de direção).
- **Impressão Digital Física:** Número de dentes da polia (ou tipo: lisa, poly-V, dentada trapezoidal/redonda), material do rotor (termoplástico PPS vs ferro fundido vs alumínio), altura total do cubo e presença ou ausência da carcaça traseira de acoplamento.
- **Pivôs OEM / Equivalentes:** Urba, Schadek, SKF (`VKPC`), Dolz e OEM da montadora.
- **Contra-prova Defensiva:** Motores de mesmo bloco com variações de polia de correia dentada (ex.: 19 dentes vs 21 dentes vs 27 dentes); aplicar polia errada altera a rotação da bomba e causa superaquecimento ou interferência de correia.

### 6. Urba
- **Decodificação:** Prefixo `UB` (ex.: `UB0152`, `UB0630`, `UB0630A`). Letras sufixas `A`/`B` indicam alterações de furação, altura de polia ou bocal.
- **Impressão Digital Física:** Diâmetro e número de dentes da polia, formato e padrão de fixação da flange no bloco, posição e diâmetro do tubo de saída do fluxo de água.
- **Pivôs OEM / Equivalentes:** Indisa, Schadek, SKF, Dolz e OEM da montadora.
- **Contra-prova Defensiva:** Confundir bombas acionadas pela correia dentada vs correia de acessórios Poly-V no mesmo bloco (ex.: família GM 1.0/1.4/1.8 e VW EA111).

---

## Grupo 3: Filtragem

### 7. Mann-Filter
- **Decodificação:** `W` (filtro de óleo blindado), `HU` (filtro de óleo refil ecológico), `C` (ar do motor), `WK` (combustível blindado), `PU` (combustível refil), `CU` (cabine comum), `CUK` (cabine carvão ativado), `FP` (cabine biofuncional anti-alérgico).
- **Impressão Digital Física:** Rosca do bocal (ex.: M20 × 1,5 vs 3/4"-16 UNF), diâmetro interno e externo da gaxeta de vedação, altura total, pressão de abertura da válvula bypass em bar (ex.: 1.0 vs 2.5 bar) e válvula anti-retorno. Filtros de ar/cabine: Comprimento × Largura × Altura (mm).
- **Pivôs OEM / Equivalentes:** Tecfil, Fram, Wega, MAHLE (`OC`/`OX`/`LX`/`KL`) e OEM global (Catálogo Mann-Hummel).
- **Contra-prova Defensiva:** Filtros blindados com roscas milimétricas e polegadas parecidas (ex.: M20 entra folgado em 3/4" e espana/salta fora sob pressão do óleo) ou pressão de bypass incorreta gerando lubrificação deficiente.

### 8. Tecfil
- **Decodificação:** `PSL` (óleo blindado), `PEL` (óleo refil), `ARL` (ar leve), `GI` (combustível injeção eletrônica), `PEC` (combustível refil), `PSC` (combustível diesel), `ACP` (ar condicionado cabine).
- **Impressão Digital Física:** Rosca, altura, diâmetro externo, diâmetro dos bicos de engate rápido no `GI` (8,0 mm vs 9,5 mm / 5/16" vs 3/8") e medidas C × L × A.
- **Pivôs OEM / Equivalentes:** Mann-Filter, Wega, Fram, Bosch (`0 986 B0...`) e OEM.
- **Contra-prova Defensiva:** Filtro de injeção `GI` com diâmetro dos tubos de conexão incompatível com o conector da linha do veículo, ou transição de filtro blindado metálico para refil ecológico com copo plástico no mesmo ano-modelo.

---

## Grupo 4: Distribuição e Correias

### 9. Dayco
- **Decodificação:** O próprio código é a especificação: Correia dentada `111SP170H` = `111` dentes, perfil `SP`, `17,0 mm` de largura, composto `H` (HNBR reforçada). Poly-V `6PK1200` = `6` nervuras/canais, `1200 mm` de comprimento. Kits: `KTB` (correia + tensor) e `KBIO` (correia banhada a óleo).
- **Impressão Digital Física:** Número de dentes, passo e geometria do dente (curvilíneo redondo vs trapezoidal), largura em milímetros, quantidade de estrias `PK` e comprimento nominal.
- **Pivôs OEM / Equivalentes:** Gates, Continental / ContiTech (`CT`), INA, SKF e OEM.
- **Contra-prova Defensiva:** Utilizar correia dentada de borracha comum seca onde o motor exige correia banhada a óleo revestida de PTFE (`KBIO`/teflonada), ou errar o comprimento da correia Poly-V por variação de ar-condicionado e tipo de direção (hidráulica vs elétrica).

### 10. Gates
- **Decodificação:** Linha Poly-V padrão `6PK1200` no Brasil e padrão em polegadas `K060472` nos EUA. Dentadas: `5xxxXS` ou `Txxx`, kits `KS` e `K01...`.
- **Impressão Digital Física:** Quantidade de dentes, perfil/passo, largura em mm, comprimento e composto elastomérico (EPDM / HNBR).
- **Pivôs OEM / Equivalentes:** Dayco, ContiTech, OEM da montadora (Catálogo Gates Navigates).
- **Contra-prova Defensiva:** Diferença de 1 único dente ou 2 mm na largura entre gerações do mesmo motor (ex.: Fiat Fire antigo vs Evo; VW EA111) e erro na conversão de polegada para milímetro em veículos importados.

---

## Grupo 5: Sistema de Freios

### 11. Fras-le
- **Decodificação:** `PD/` (pastilha de freio), `FD/` (disco de freio), `FI/` ou `CB/` (sapatas e lonas). Letras sufixas indicam formulação (`CMAXX` cerâmica, etc.).
- **Impressão Digital Física:** Dimensões da pastilha (Comprimento × Altura × Espessura), sistema de pinça correspondente (Teves/ATE, Bosch, TRW, Akebono, Bendix, Nissin), eixo de montagem (dianteiro vs traseiro) e presença/tipo de sensor de desgaste.
- **Pivôs OEM / Equivalentes:** **Código universal WVA / FMSI**, Cobreq, SYL, Bosch (`0 986 BB`), TRW (`RCPT`/`GDB`) e OEM.
- **Contra-prova Defensiva:** Veículos do mesmo ano que saíram de linha com pinças diferentes (ex.: Chevrolet Agile/Cobalt com sistema Teves vs Bosch), ou variação de aro da roda (aro 14" pastilha menor vs aro 15" pastilha maior).

### 12. Cobreq
- **Decodificação:** `N-xxx` (pastilhas; terminação `C` = cerâmica), `0xxx-CP` (sapata de freio montada).
- **Impressão Digital Física:** Geometria da chapa de apoio, encaixes das orelhas nas guias do cavalete, molas e travas antirruído, alarme mecânico de desgaste sonoro ou fio sensor elétrico.
- **Pivôs OEM / Equivalentes:** **Código WVA / FMSI**, Fras-le (`PD/`), SYL, Ecopads, Jurid e OEM.
- **Contra-prova Defensiva:** Pastilha dianteira confundida com traseira (especialmente em veículos modernos com freio de estacionamento eletrônico EPB) ou modelos com sensor elétrico instalados em versões sem chicote.

### 13. Fremax
- **Decodificação:** `BD` (disco de freio), `BDN` (disco com cubo integrado, rolamento e anel magnético de ABS), `TD` (tambor de freio), `FHT` (cubo de roda).
- **Impressão Digital Física:** Diâmetro externo total, espessura da pista nominal e espessura mínima de descarte (`Min Th`), altura total do disco (offset/chapéu), diâmetro do furo central/guia, quantidade e furação dos parafusos (ex.: 4×100, 5×112) e tipo (sólido vs ventilado).
- **Pivôs OEM / Equivalentes:** Hipper Freios (`HF`), TRW (`RCDI`/`DF`), Bosch, MDS, Brembo e OEM.
- **Contra-prova Defensiva:** Mesmo modelo de veículo usando disco sólido na versão 1.0 e disco ventilado nas versões 1.4/1.6/turbo, ou variações de offset que fazem o disco raspar no suporte da pinça.

### 14. TRW
- **Decodificação:** `RCPT`/`RCPD` (pastilhas linha Brasil), `GDB` (pastilhas catálogo global), `RCDI`/`DF` (discos), `RCCR` (cilindro de roda), `RCCD` (cilindro mestre), `JTS`/`JBJ`/`JTE`/`JTC` (bieletas, pivôs, terminais e bandejas).
- **Impressão Digital Física:** Freios: código WVA + pinça + diâmetro do êmbolo interno nos cilindros de freio (ex.: 19,05 mm vs 20,64 mm). Suspensão: passo de rosca (M12 × 1,5 vs M14 × 1,5), conicidade do pino esférico e lado de montagem.
- **Pivôs OEM / Equivalentes:** Catálogo global ZF Aftermarket / TecDoc, Bosch, Fras-le, Nakata, Cofap e OEM.
- **Contra-prova Defensiva:** Cilindros de roda com diâmetro interno divergente montados no mesmo tambor (desbalanceia o freio traseiro) e peças de suspensão com diâmetro de cone diferente no ano de virada de modelo.

---

## Grupo 6: Suspensão, Direção e Transmissão

### 15. Cofap
- **Decodificação:** Amortecedores: `MP` (estrutural dianteiro McPherson), `GP` (pressurizado Turbogás), `GB` (convencional a óleo Super), `B47`/`GL`. Outros: `BJC` (bandeja), `BTC` (bieleta), `CRC` (cubo), `MC` (mola helicoidal).
- **Impressão Digital Física:** Posição (dianteiro/traseiro, esquerdo/direito), dimensões aberto e fechado, fixação inferior (olhal, forquilha ou suporte da manga) e diâmetro dos furos dos parafusos da manga (10 mm vs 12 mm).
- **Pivôs OEM / Equivalentes:** Nakata (`HG`/`AC`), Monroe, Kayaba (KYB), Magneti Marelli e OEM.
- **Contra-prova Defensiva:** Versões com suspensão elevada (ex.: Fiat Adventure/Way, VW CrossFox) usam amortecedores com haste e curso mais longos; aplicar o modelo padrão gera batida de fim de curso constante.

### 16. Nakata
- **Decodificação:** `HG` (amortecedor pressurizado), `AC` (óleo), `N 1xxx` / `N 9xxx` (terminais, barras axiais, pivôs, bandejas), `NJH` (junta homocinética), `NKF` (cubo de roda).
- **Impressão Digital Física:** Terminais e axiais: rosca macho/fêmea, comprimento total e diâmetro do cone. Homocinética: quantidade de estrias/dentes internos, externos e dentes do anel de ABS. Cubos: quantidade de estrias centrais e furação da roda.
- **Pivôs OEM / Equivalentes:** TRW (`JTE`/`JBJ`), Viemar, Cofap, SKF (`VKJA`/`VKBA`) e OEM.
- **Contra-prova Defensiva:** A barra axial de direção varia de acordo com o **fabricante da caixa de direção instalada na montadora** (ex.: caixa TRW vs caixa DHB vs caixa JTEKT/Koyo no mesmo veículo); é obrigatório cruzar pela marca da caixa.

### 17. LuK
- **Decodificação:** Código de 9 dígitos estruturado: 1º dígito indica a linha (`6` kit RepSet completo, `1` platô, `3` disco, `5` atuador hidráulico, `4` volante DMF); 2º e 3º dígitos indicam o diâmetro em cm (`620` = 200 mm); dígitos finais `00` (kit platô + disco + rolamento), `09` (kit sem rolamento), `33` (kit com atuador hidráulico CSC).
- **Impressão Digital Física:** Diâmetro do disco de embreagem (mm), quantidade de estrias do cubo central para o eixo piloto do câmbio, sistema de acionamento (alavanca a cabo vs atuador hidráulico central CSC) e tipo de volante (rígido mono-massa vs bi-massa DMF).
- **Pivôs OEM / Equivalentes:** Sachs, Valeo, Schaeffler TecDoc e OEM.
- **Contra-prova Defensiva:** Veículos com mesma motorização e câmbios diferentes possuem quantidade de estrias diferente (ex.: 18 estrias vs 20 estrias vs 28 estrias). Conferir também se o anúncio oferece kit com ou sem atuador hidráulico.

---

## Grupo 7: Ignição, Injeção e Multilinha Eletrônica

### 18. NGK (Niterra)
- **Decodificação:** O código da vela é uma fórmula técnica: ex. `BKR6E-11` (`B` rosca 14 mm, `K` sextavado 16 mm com isolador projetado, `R` resistor interno, `6` grau térmico, `E` alcance da rosca de 19 mm, `11` gap/abertura de 1,1 mm; letras `I` ou `P` indicam Iridium ou Platinum). Cabos: `SC-xxx`; Bobinas: `Uxxxx`; Sondas NTK: `OZA` / `OZD`.
- **Impressão Digital Física:** Diâmetro e comprimento útil da rosca, assento plano com junta vs assento cônico, grau térmico (quente vs fria), resistência elétrica e gap dos eletrodos. Sondas: quantidade de fios, cor do conector e posição (pré vs pós-catalisador).
- **Pivôs OEM / Equivalentes:** Bosch (`0 242` / código curto), Denso, ACDelco e OEM.
- **Contra-prova Defensiva:** Comprimento de rosca errado (rosca longa colocada no lugar de curta atinge e fura a cabeça do pistão) ou grau térmico inadequado (vela quente em motor Flex/Álcool causa pré-ignição e derretimento do eletrodo).

### 19. Bosch
- **Decodificação:** Código internacional de 10 dígitos com famílias fixas: `0 986 BB` (pastilhas e discos), `0 986 B0` (filtros América do Sul), `0 258` (sondas lambda), `0 280` (válvulas injetoras, corpos de borboleta TBI, medidores MAF), `0 221` (bobinas de ignição), `0 242` (velas), prefixos `F 000` (linhas fabricadas na América Latina).
- **Impressão Digital Física:** Número de vias/pinos e geometria das guias do conector elétrico, resistência ôhmica da bobina/sensor, vazão estática e pressão de trabalho em bar (bicos e bombas elétricas), sonda tipo finger vs planar.
- **Pivôs OEM / Equivalentes:** Bosch Automotive Catalog (pesquisa direta pelo código de 10 dígitos sem espaços), OEM da montadora, Delphi, Magneti Marelli e NGK.
- **Contra-prova Defensiva:** A alteração de um único dígito final no código de 10 dígitos muda completamente a calibração de pressão ou a pinagem do conector (ex.: bomba de combustível de 3,0 bar gasolina vs 4,2 bar flex).

### 20. Delphi
- **Decodificação:** `CE` ou `GN` (bobinas de ignição), `FJ` (válvulas injetoras), `FE` / `FG` / `BCD` (módulos e bombas de combustível), `ES` (sondas lambda), `SS` (sensores de rotação/fase), `CS` / `TSP` (compressores de ar-condicionado), `TC` / `TA` / `TD` (braços, pivôs e terminais de suspensão).
- **Impressão Digital Física:** Número de pinos do conector elétrico, pressão de trabalho em bar, impedância ôhmica, tipo de combustível compatível (Flex vs Gasolina pura) e furação/leque de injeção dos bicos.
- **Pivôs OEM / Equivalentes:** Bosch, Magneti Marelli, Denso, OEM e Delphi Technologies (TecDoc).
- **Contra-prova Defensiva:** Bicos injetores ou bombas com carcaça externa idêntica mas vazão volumétrica diferente geram falhas de injeção (código de mistura rica ou pobre) e bobinas com 3 vs 4 pinos (módulo de ignição integrado vs externo).

### 21. Magneti Marelli
- **Decodificação:** `IWP` ou `IPM` (bicos injetores), `BI` (bobinas de ignição), `MM` ou `MAM` (bombas elétricas, filtros e sensores), `404xxx` ou `SMG` (corpos de borboleta TBI), `AM` / `MP` / `GP` (amortecedores linha Cofap-Marelli), `IMM` ou `710...` (faróis e lanternas linha Automotive Lighting).
- **Impressão Digital Física:** Pinagem do conector, cor do anel plástico/trava do bico injetor `IWP` (a cor define a vazão e o ângulo do spray), número de vias de chicote, foco simples vs duplo (faróis).
- **Pivôs OEM / Equivalentes:** Bosch, Delphi, Cofap (suspensão), Valeo / Arteb (iluminação) e OEM (especialmente montadoras Fiat, VW, PSA e Renault).
- **Contra-prova Defensiva:** Bicos da família `IWP` que possuem o mesmo formato metálico mas cores de anel diferentes (ex.: `IWP 043` marrom vs `IWP 065` verde) possuem vazões completamente incompatíveis. Corpos de borboleta com acionamento por cabo vs acelerador eletrônico drive-by-wire.
