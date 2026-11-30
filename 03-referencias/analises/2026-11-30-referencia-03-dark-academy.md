# Referência 03: edição "dark academy" sobre pinturas (bobo da corte)

> Data: 2026-11-30 · Tipo: análise · Status: vigente

**Resumo:** análise quadro a quadro de um vídeo de 5:08 (`referencia_03_dark_academy_editada.mp4`) narrado devagar sobre pinturas acadêmicas, gravuras, mapas e trechos de filme, todos tingidos de vermelho dentro de faixas de cinema. A montagem é **bimodal**: planos longos que respiram e rajadas de cortes de meio segundo. Não há texto na tela. É a referência mais próxima da identidade visual do Rasura, e a que mais mostra onde o motor ainda é mecânico.

## Como foi medido

- Cortes, rostos, texto e cor: `measure_reference.py` do editonny (`03-referencias/medicoes/03_dark_academy/`).
- Movimento, transições, cor por plano e áudio: `scripts/video/analisar_edicao.py`; cruzamento com a fala: `scripts/video/cruzar_edicao.py` (`medicoes/03_dark_academy/aprofundado/resumo.json`).
- Fala transcrita palavra por palavra com Whisper em português (`medicoes/03_dark_academy/palavras_pt.json`).
- Olhado a olho: um quadro a cada 3 s do vídeo inteiro e tiras de 10 quadros por segundo nas transições de 0:11, 0:13, 1:03 e 4:24.

**Limite da medição:** o detector de cortes não vê fusões longas nem passagens pelo preto. Os primeiros 33 s aparecem como "um plano só", mas são quatro imagens ligadas por fusão e escuro. O número de cortes é um piso.

## 1. Ficha técnica

| Medida | Valor |
|---|---|
| Duração | 5:08 (308 s), **24 quadros/s** |
| Formato | **faixas de cinema em 100% do vídeo** (2,39:1) |
| Cortes | 97 detectados, **18,9 por minuto** (piso; ver o limite acima) |
| Plano | **mediana 1,6 s, mas 25% abaixo de 0,55 s e 10% acima de 7,3 s**: duas velocidades, quase nada no meio |
| Transições | 50 cortes secos, 23 borrões, **16 passagens pelo preto**, 8 fusões |
| Movimento | **só 7 de 97 planos parados**. Aproximação mediana de 2,6% por segundo (10% dos planos acima de 15% por segundo); afastamento mediano de **5,4% por segundo** |
| Saltos de zoom | **13**, todos entre 3:37 e 4:33 (o clímax) |
| Narração | começa aos **15,6 s**; **141 palavras por minuto** (a mais lenta das referências); fala em 75% do tempo; pausa mediana de 0,6 s |
| Cor | brilho médio de 20%; **vinheta muito forte** (bordas com 11% do brilho do centro); saturação alta por tingimento |
| Volume | -18,4 LUFS, variação de 5,6 LU, com **mergulhos de até -38 dB** em janelas de 10 s |
| Texto na tela | **nenhum** nas folhas de contato a cada 3 s. O medidor acusou 54%, mas confundiu textura de pintura com letra |

## 2. A abertura, quadro a quadro

| Tempo | Imagem | Técnica |
|---|---|---|
| 0:00–0:03 | Abutres sobre uma carcaça | Corte seco, cor natural: o único plano sem tingimento |
| 0:03–0:06 | Onda do mar em ciano | Panorâmica rápida (borrão) |
| 0:06–0:12 | Pintura de um czar segurando o filho, vermelha | Aproximação lenta |
| 0:11,5–0:13 | **Fusão de 1,5 s** da pintura para um close de olhos | As duas imagens ficam sobrepostas por mais de um segundo |
| 0:13–0:16 | Close dos olhos, parado | Segura o olhar do espectador |
| 0:15,8–0:28 | **Quase preto por 12 s**, com um pedaço da próxima pintura aparecendo vermelho e fraco | **A voz entra aqui (15,6 s)**, descrevendo um salão de festa que o espectador ainda não vê |
| 0:27–0:39 | A pintura revelada: nobres e um bobo de chapéu | A imagem chega depois da descrição |
| 0:39–0:59 | **O bobo da corte sentado, 20 s**, com afastamento lento | O personagem central ganha o plano mais longo da abertura |

**Leitura:** a abertura troca o "gancho de frase" por um **gancho de atmosfera**: 15 s só de imagem e música, depois a voz descreve uma cena no escuro, e só então a imagem aparece. A curiosidade vem da imagem negada.

## 3. Linguagem visual

### 3.1 Cor: tingimento por plano, não por capítulo

- O vermelho domina (sombras com tom de 14° e luzes de 21°), mas **cada plano recebe o seu tom**: uma onda ciano, um retrato em preto e branco duro, um personagem de filme em verde, um mapa amarelo e rosa.
- **Retratos em preto e branco de alto contraste**, quase sem meio-tom, como gravura (2:06, 2:48).
- **Vinheta pesada** (11% nas bordas) em quase todos os planos, o que esconde a moldura das pinturas e concentra o olhar no centro.

### 3.2 Movimento

- Nada fica parado: 90 de 97 planos se mexem.
- Planos longos com **aproximação lenta** (2 a 3% por segundo) sobre pinturas; planos curtos com movimento mais forte.
- **Afastamento é mais rápido que aproximação** (5,4% contra 2,6% por segundo): o afastamento funciona como "revelação" do quadro inteiro.
- **Saltos de zoom** concentrados no clímax (3:37–4:33): a imagem pula para mais perto no meio do plano.

### 3.3 Composição

- **Quadro dentro do quadro:** a pintura encolhe e aparece pequena, com moldura branca fina, sobre o preto (1:06–1:12; cartas de tarô em 4:36–4:42; um desenho em 4:12). Funciona como "objeto de arquivo sendo mostrado".
- **Motivo que volta:** o bobo da corte reaparece pelo menos 5 vezes (0:39, 1:00, 2:12, 2:39, 4:45 como sombra chinesa). A imagem-símbolo amarra o vídeo.
- **Recortes e sobreposições:** um personagem recortado em vermelho sobre o preto (4:33), uma espiral dourada desenhada sobre um camaleão (3:39), um retângulo de luz passando sobre a imagem (4:25).
- Mistura de pintura, gravura, mapa antigo e foto de filme, sempre com o mesmo tratamento de cor e de faixa, o que faz fontes diferentes parecerem um só filme.

### 3.4 Transições

| Tipo | Quantidade | Uso |
|---|---|---|
| Corte seco | 50 | Padrão nas rajadas |
| Passagem pelo preto | **16** | Respiros e revelações; inclui o preto de 12 s da abertura |
| Borrão | 23 | Panorâmicas rápidas e planos tremidos de filme |
| Fusão | 8 | **Longas**, de 1 a 1,5 s, entre imagens de mesmo assunto (pintura → olhos) |

### 3.5 Ritmo

- Rajadas de até **69 cortes por minuto** (4:25–4:45), com planos de 0,46 s.
- Vales de **0 cortes em 20 s** (abertura) e planos de 20 s no bobo.
- Não existe "ritmo médio": o vídeo alterna os dois extremos.

## 4. Som

- **Mergulhos de volume:** janelas de 10 s caem para -34 a -38 dB (0:10, 0:50, 2:30), contra -27 a -29 no resto. O silêncio relativo prepara a próxima revelação.
- **Cortes presos aos golpes de som:** 11,3% dos cortes têm um golpe forte a até 100 ms, contra 7,0% por acaso (1,6 vez). Os cortes também caem um pouco mais na batida (30,9% contra 27,0%).
- Volume integrado baixo (-18,4 LUFS) e variação moderada (5,6 LU).

## 5. Sincronia entre corte e fala

| Teste | Nos cortes | Por acaso | Leitura |
|---|---|---|---|
| Corte dentro de uma pausa | 29,9% | 20,9% | 1,4 vez o acaso |
| Corte a até 150 ms de fim de frase | 1,0% | 2,8% | **Evita** cortar no fim da frase |
| Corte a até 120 ms do início de uma palavra | 50,5% | — | Neutro |

**Leitura:** o oposto da referência 02. Aqui o corte é guiado pela **música e pelos golpes de som**, não pela frase. A narração lenta corre por cima de uma montagem que tem ritmo próprio.

## 6. O que levar para o Rasura

1. **Gancho de atmosfera, quando o tema pedir:** de 10 a 15 s de imagem e som antes da voz, e a primeira frase dita sobre um quase preto, com a imagem chegando depois.
2. **Fusões longas (1 a 1,5 s)** entre imagens do mesmo assunto, no lugar de corte seco, nos trechos lentos.
3. **Duas velocidades:** planos de 7 a 20 s nos momentos de peso e rajadas de 0,5 s no clímax, em vez de manter todo o vídeo entre 3 e 4 s.
4. **Afastamento como revelação:** começar fechado num detalhe e abrir mais depressa (5% por segundo) até mostrar o quadro inteiro.
5. **Quadro dentro do quadro:** documento ou foto pequeno, com borda branca fina, sobre preto, como peça de arquivo.
6. **Imagem-símbolo que volta:** escolher uma imagem por vídeo (no vídeo dos testes biológicos, a plataforma lotada) e fazê-la reaparecer de 3 a 5 vezes.
7. **Cor por plano dentro de uma paleta**, e não um tom único por capítulo: o vermelho como base e ciano ou preto e branco duro como contraste.
8. **Vinheta mais forte** sobre pinturas e fotos.
9. **Silêncio relativo antes de uma revelação** e corte preso ao golpe de som.

## 7. O que não copiar

- Fotos de filmes recentes (há pelo menos um vilão de cinema em 2:24): têm dono.
- Imagens com cara de gerada por IA (uma baleia voando sobre um campo, 2:27): o dono do Rasura não quer imagem de IA.
- O texto zero: no Rasura, o documento com marca-texto é a prova, e precisa continuar na tela.
