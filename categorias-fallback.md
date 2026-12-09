# Regras de Fallback por Categoria Técnica

Guia de validação para marcas fora da lista dos 21 fabricantes prioritários (ex.: SKF, Sachs, Valeo, Schadek, Wega, KS/Kolbenschmidt, Taranto, Monroe, Denso, Contitech, INA, Hipper Freios, SYL, Viemar, Ecopads, Jurid, Corteco, Ajusa, Elring, etc.).

Quando a peça pertencer a um fabricante não listado em `references/fabricantes.md`, classifique-a imediatamente na **categoria técnica** abaixo e exija todos os parâmetros obrigatórios antes de aprovar ou alterar o cadastro:

---

## 1. Motor e Retífica
*(Pistões, Anéis de Segmento, Bronzinas de Biela e Mancal, Válvulas, Tuchos, Comandos de Válvula, Bielas, Camisas de Cilindro)*

- **Parâmetros Físicos Obrigatórios:**
  - Diâmetro nominal do cilindro (mm) e sobremedida (`STD`, `0,25`, `0,50`, `0,75`, `1,00`).
  - Largura, espessura e perfil de cada canaleta de anel (1ª, 2ª e 3ª canaleta).
  - Diâmetro do pino do pistão (mm) e sistema de fixação (flutuante com trava vs prensado/interferência).
  - Altura de compressão do pistão (distância do centro do pino ao topo da coroa).
  - Geometria da coroa do pistão (câmara de combustão, rebaixo de válvulas, taxa de compressão Gasolina vs Flex vs Diesel).
  - Válvulas: diâmetro da cabeça, diâmetro da haste, comprimento total e quantidade de ranhuras/chavetas.
- **Armadilhas e Contra-provas:**
  - Motores de mesma cilindrada com quantidade diferente de válvulas (8V vs 16V).
  - Motores de bloco idêntico mas com cursos de virabrequim e diâmetros de colo diferentes.
  - Variações entre combustível Flex e Gasolina pura na retífica.

---

## 2. Vedações e Juntas
*(Juntas de Cabeçote, Jogos de Juntas de Motor, Retentores de Virabrequim/Comando, Anéis O-Ring)*

- **Parâmetros Físicos Obrigatórios:**
  - Material da junta do cabeçote: chapa metálica multicamadas (MLS) vs fibra grafitada.
  - Diâmetro dos furos dos cilindros na junta (deve ser ligeiramente maior que o diâmetro nominal do pistão).
  - Espessura da junta montada (padrão nominal vs sobremedida de retífica `0,30 mm` ou picotes/entalhes no diesel).
  - Retentores: diâmetro interno (eixo) × diâmetro externo (alojamento) × altura/largura (mm).
  - Sentido de rotação do retentor: horário (`R`), anti-horário (`L`) ou bidirecional (`W`).
  - Tipo de lábio e material: borracha nitrílica (NBR), poliacrílico (ACM), fluoroelastômero (Viton/FPM) ou PTFE/Teflon.
- **Armadilhas e Contra-provas:**
  - Retentor com dimensões nominais idênticas mas ranhuras hidrodinâmicas invertidas (vazamento imediato).
  - Jogos de junta anunciados que não incluem os retentores de válvulas ou virabrequim.

---

## 3. Arrefecimento e Termostatos
*(Bombas d'Água, Válvulas Termostáticas, Eletroventiladores, Radiadores)*

- **Parâmetros Físicos Obrigatórios:**
  - Bomba d'água: número de dentes da polia e perfil (dente redondo curvilíneo vs trapezoidal vs lisa vs poly-V).
  - Presença ou ausência da carcaça traseira de acoplamento no bloco.
  - Altura total do cubo da bomba e material do rotor (metal/ferro vs termoplástico técnico).
  - Válvula termostática: temperatura de abertura nominal (°C gravada no corpo), diâmetro do flange e curso de abertura.
  - Presença de carcaça plástica/alumínio integrada, quantidade de saídas/tubos e alojamento de sensor de temperatura.
- **Armadilhas e Contra-provas:**
  - Mesma motorização que alterou a quantidade de dentes da polia da bomba no meio do ano-modelo.
  - Válvula termostática com temperatura de abertura incompatível (motor Flex operando com termostato de Gasolina).

---

## 4. Filtragem
*(Filtros de Óleo, Filtros de Ar do Motor, Filtros de Combustível, Filtros de Cabine)*

- **Parâmetros Físicos Obrigatórios:**
  - Filtro blindado: rosca do cabeçote (milimétrica M20/M18 vs polegadas 3/4"-16), diâmetro externo e diâmetro da gaxeta.
  - Válvula bypass: pressão de abertura calibrada em bar e válvula anti-retorno/anti-dreno.
  - Filtro refil ecológico: diâmetro interno dos orifícios, altura e formato dos anéis O-Ring de vedação da tampa.
  - Filtro de combustível: tipo de bico (espigão liso vs engate rápido de 8 mm ou 9,5 mm) e aterramento elétrico.
  - Filtro de ar e cabine: Comprimento × Largura × Altura (mm) com tolerância máxima de 2 mm.
- **Armadilhas e Contra-provas:**
  - Filtros blindados com roscas muito próximas (M20 × 1,5 e 3/4"-16) que encaixam de forma frouxa e soltam sob pressão.
  - Transição de filtro blindado metálico para elemento filtrante ecológico no mesmo veículo.

---

## 5. Correias e Acionamentos
*(Correias Dentadas, Correias Micro-V / Poly-V, Tensores, Polias Guia)*

- **Parâmetros Físicos Obrigatórios:**
  - Correia dentada: número exato de dentes, perfil/passo do dente, largura em mm e composto (HNBR vs banhada a óleo PTFE).
  - Correia Poly-V: número de nervuras/estrias (`PK`) e comprimento útil em milímetros (ex.: `5PK1150`).
  - Tensores: diâmetro externo da polia, largura, tipo de acionamento (automático com mola/hidráulico vs manual excêntrico).
- **Armadilhas e Contra-provas:**
  - Não checar presença de ar-condicionado e tipo de direção (hidráulica vs elétrica) na definição do comprimento da correia de acessórios.
  - Aplicação de correia seca em motores que utilizam correia imersa em óleo.

---

## 6. Sistema de Freios
*(Pastilhas de Freio, Discos, Tambores, Cilindros de Freio, Sapatas, Flexíveis)*

- **Parâmetros Físicos Obrigatórios:**
  - Código universal de referência: número **WVA** ou código **FMSI**.
  - Sistema de pinça de freio correspondente (Teves/ATE, Bosch, TRW, Akebono, Bendix, Nissin).
  - Dimensões da pastilha (Comprimento × Altura × Espessura total).
  - Disco de freio: diâmetro externo total, espessura da pista (nominal e mínima `Min Th`), altura total do chapéu (offset), diâmetro do furo guia central e furação de parafusos da roda.
  - Cilindro de roda: diâmetro interno do pistão em polegadas e milímetros (ex.: 17,46 mm, 19,05 mm, 20,64 mm).
  - Eixo de montagem: dianteiro vs traseiro; presença de freio de estacionamento mecânico vs eletrônico (EPB); sensor de desgaste elétrico.
- **Armadilhas e Contra-provas:**
  - Veículos que saíram da mesma linha de montagem no mesmo ano equipados com pinças de fornecedores diferentes.
  - Variação do tamanho do disco/pastilha pelo aro da roda (aro 14" vs aro 15"/16").

---

## 7. Suspensão, Direção e Transmissão
*(Amortecedores, Molas, Bandejas, Pivôs, Terminais de Direção, Barras Axiais, Juntas Homocinéticas, Cubos de Roda)*

- **Parâmetros Físicos Obrigatórios:**
  - Posição e lado: dianteiro/traseiro, lado esquerdo (motorista/LE), lado direito (passageiro/LD) ou par.
  - Terminais e axiais: rosca de acoplamento na barra e na caixa, diâmetro maior e menor do cone do pino esférico.
  - Fabricante da caixa de direção instalada no veículo (TRW, DHB, JTEKT, SMI, etc.).
  - Junta homocinética: quantidade de estrias internas, estrias externas, diâmetro do assento do retentor e dentes da roda fônica do ABS.
  - Cubo de roda: quantidade de furos, diâmetro do rolamento integrado e presença de anel magnético encoder de ABS.
- **Armadilhas e Contra-provas:**
  - Veículos aventureiros ou com pacote fora de estrada (Stepway, Adventure, Trekking, Way, Cross) com suspensão elevada.
  - Variação do cone do pivô na mudança de ano-modelo (ex.: cone de 15 mm vs 17 mm).

---

## 8. Embreagem
*(Platôs, Discos de Embreagem, Rolamentos de Desengate, Atuadores Hidráulicos CSC, Volantes de Motor)*

- **Parâmetros Físicos Obrigatórios:**
  - Diâmetro externo da pista do disco e platô em milímetros.
  - Quantidade de estrias do cubo do disco e diâmetro do eixo piloto.
  - Tipo de acionamento: alavanca mecânica com cabo vs garfo com atuador externo vs atuador hidráulico central integrado (CSC).
  - Tipo de volante do motor: volante rígido convencional mono-massa vs volante de dupla massa bimassa (DMF).
- **Armadilhas e Contra-provas:**
  - Mesma montadora e motorização utilizando caixas de câmbio diferentes com estrias incompatíveis.
  - Venda de kit incompleto sem rolamento/atuador onde o veículo exige troca obrigatória do atuador hidráulico.

---

## 9. Ignição, Injeção e Elétrica
*(Velas de Ignição, Cabos de Vela, Bobinas de Ignição, Bicos Injetores, Bombas de Combustível, Sondas Lambda, Sensores de Rotação/Fase/MAP)*

- **Parâmetros Físicos Obrigatórios:**
  - Conector elétrico: quantidade de pinos/vias, guias de encaixe mecânico e cor da trava.
  - Parâmetros elétricos: resistência ôhmica (Ohms), tensão de operação (12V) e sinal (analógico vs PWM vs Hall vs Indutivo).
  - Bicos e bombas: vazão volumétrica (ml/min ou l/h) e pressão de calibração em bar (ex.: 3,0 bar gasolina vs 4,2 bar flex).
  - Velas: diâmetro da rosca, comprimento útil da rosca, tipo de assento (plano com gaxeta vs cônico), grau térmico e abertura dos eletrodos (gap em mm).
  - Sondas lambda: quantidade de fios de chicote, comprimento do cabo (cm) e posição (pré-catalisador reguladora vs pós-catalisador diagnóstica).
- **Armadilhas e Contra-provas:**
  - Peças com mesmo encaixe externo mas calibração de pressão/vazão ou resistência interna divergente.
  - Comprimento da rosca da vela inadequado colidindo com a cabeça do pistão.
