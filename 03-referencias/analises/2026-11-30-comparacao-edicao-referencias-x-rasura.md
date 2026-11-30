# Comparação de edição: as quatro referências × o vídeo dos testes biológicos

> Data: 2026-11-30 · Tipo: análise · Status: vigente

**Resumo:** as referências 02, 03, 05 e 06 e o último vídeo do Rasura (`testes-biologicos-v1`, 11:08) foram medidos com as mesmas ferramentas e lidos lado a lado. O ritmo médio do Rasura já está na faixa das referências; o que denuncia a edição automática está nos extremos e na sincronia: todo corte cai no fim de uma frase, todos os planos têm duração parecida, a abertura é o trecho mais rápido do vídeo e a voz quase não para. Abaixo, as diferenças em ordem de importância e o que mudar em cada uma. Nada foi alterado no motor nem nos vídeos ainda.

## Como foi medido

- As quatro referências e o meu vídeo passaram pelo `measure_reference.py` do editonny, pelo `scripts/video/analisar_edicao.py` e pelo `scripts/video/cruzar_edicao.py`, em 640×360.
- As palavras das referências vêm do Whisper; as do meu vídeo, da timeline de alinhamento da narração (`audio/timeline_novo.json`).
- Análises completas de cada referência:
  - 02: `2026-11-30-referencia-02-hector-rp.md`
  - 03: `2026-11-30-referencia-03-dark-academy.md`
  - 05: `2026-11-15-referencia-05-edicao-claude.md`
  - 06: `2026-11-15-referencia-06-terror-lobisomem.md`
- Números do meu vídeo: `03-referencias/medicoes/meu_testes_biologicos_v1/`.

**Limites:** o detector de cortes conta 208 cortes no meu vídeo, contra 188 planos no plano de edição: os cartões de capítulo e os rótulos entram como cortes falsos. A vinheta não foi comparada, porque com faixas de cinema a medida pelos cantos dá errado.

## 1. Os números lado a lado

| Medida | 02 Hector | 03 Dark Academy | 05 Edição Claude | 06 Lobisomem | **Rasura v1** |
|---|---|---|---|---|---|
| Cortes por minuto | 17,8 | 18,9 | 25,9 | 14,0 | **18,7** |
| Cortes por minuto nos 45 s iniciais | 18,7 | **5,3** | **9,3** | **10,7** | **24,0** |
| Plano: 10% mais curtos abaixo de | 1,1 s | **0,46 s** | **0,47 s** | **0,5 s** | 1,2 s |
| Plano: mediana | 2,6 s | 1,6 s | 1,6 s | 2,3 s | 2,5 s |
| Plano: 10% mais longos acima de | 6,5 s | 7,3 s | 4,8 s | **11,2 s** | 6,2 s |
| Janela de 20 s mais rápida | 30/min | **69/min** | **66/min** | 45/min | 36/min |
| Janela de 20 s mais lenta | 3/min | 0 | 6/min | 0 | 6/min |
| Passagens pelo preto | 0 | 16 | 33 | 31 | 19 |
| Fusões | 2 | 8 | 74 | 22 | **4** |
| Aproximação (mediana, % por segundo) | 2,1 | 2,6 | 8,3* | 5,3* | **9,4** |
| Afastamento (mediana, % por segundo) | 2,2 | **5,4** | 7,9* | 5,0* | 1,9 |
| Palavras por minuto | 193 | **141** | 204 | 182 | 177 |
| Fala no vídeo | 73% | 75% | 83% | **54%** | 81% |
| Pausas acima de 1 s | 10 | 13 | 11 | **27** | 15 |
| Cortes dentro de uma pausa (acaso) | 38,5% (26,4) | 29,9% (20,9) | 28,2% (15,0) | 48,3% (42,1) | **64,4% (14,9)** |
| Cortes com golpe de som (acaso) | 7,3% (6,7) | **11,3% (7,0)** | 6,6% (6,8) | **12,2% (6,4)** | 6,7% (**9,9**) |
| Variação de volume (LU) | 7,3 | 5,6 | 3,6 | **9,8** | 4,1 |
| Legenda corrida da narração | não | não | não | não | **sim, o vídeo todo** |

\* Na 05 e na 06 a medida inclui o movimento original dos filmes de arquivo. Nas fotos e documentos, as duas ficam perto de 2,5% por segundo.

## 2. O que denuncia a edição automática, em ordem

### 2.1 Todo corte cai no fim de uma frase

- **64% dos cortes** do Rasura caem numa pausa da voz, **4,3 vezes o acaso**. Nas referências, a proporção fica entre 1,1 e 1,9 vez.
- **Por quê:** o motor monta um plano por frase do roteiro (`R` em `plano.py`) e divide a frase em partes iguais. A imagem troca sempre que a frase troca, como slide.
- **O que fazem as referências:** a 05 e a 02 cortam **na ideia** (nome, número, lugar citado), dentro da frase. A 03 e a 06 cortam **no som** (golpe, batida), e a voz corre por cima sem mandar no corte.
- **O que mudar:**
  - permitir que a regra prenda o corte a uma **palavra** da frase (`("frase", [(palavra, plano), ...])`), usando o tempo de cada palavra que a timeline já tem;
  - quando a frase tiver um só plano, **atrasar ou adiantar o corte** em 0,3 a 0,8 s, sorteado, para não coincidir sempre com o respiro.

### 2.2 Todos os planos têm a mesma duração

- **O que medi:** 80% dos planos do Rasura duram entre 1,2 e 6,2 s.
- **Nas referências:** as de estilo mais próximo (03 e 06) têm planos de **meio segundo** e de **11 s ou mais** no mesmo vídeo. A rajada mais rápida das referências chega a 45 a 69 cortes por minuto; a do Rasura, a 36.
- **O que mudar:**
  - marcar no plano os **momentos de peso** e segurar um plano só por 8 a 20 s: na v1 seriam "Mesmo sobre áreas povoadas", "Edward Nevin morreu" e "Porque ninguém esperava";
  - marcar **uma rajada por vídeo** perto do clímax, com planos de 0,4 a 0,6 s. Na v1 caberia no "mapa" (Washington, Key West, Panama City, Pensilvânia, aeroporto), com um plano por cidade em menos de um segundo.

### 2.3 A abertura é o trecho mais rápido do vídeo

- **O que medi:** 24 cortes por minuto nos primeiros 45 s, contra 18 no resto.
- **Nas referências:** três das quatro fazem o contrário. A 03 abre com 5 cortes por minuto, a 05 com 9 e a 06 com 11; só depois aceleram.
- **Por quê importa:** o gancho de frase do Rasura é forte. Imagem trocando a cada 2 s em cima dele compete com a frase, em vez de deixá-la pesar.
- **O que mudar:** na abertura, segurar a primeira página (a lista de cidades) por 8 a 10 s com aproximação lenta, e só então soltar a sequência rápida das cidades.

### 2.4 A voz não para

- **O que medi:** fala em 81% do vídeo e só 15 pausas acima de 1 s em 11 minutos.
- **Nas referências:** a 06 fala em 54% do tempo e faz 27 pausas longas. A 03 abre com **15 s sem voz** e põe a primeira frase sobre o quase preto.
- **O que mudar:**
  - de 3 a 5 **respiros de 2 a 4 s** sem voz, só imagem e trilha, depois das revelações ("Edward Nevin morreu.", "Mesmo sobre áreas povoadas.", "Porque ninguém esperava.");
  - o `tratar_narracao.py` já alonga pausas; falta uma marca no roteiro (por exemplo `[respiro 3]`) para pedir uma pausa longa num ponto exato.

### 2.5 O documento corre para o marca-texto rápido demais

- **O que medi:** a aproximação mediana do Rasura é de **9,4% por segundo**, contra 2,1 a 2,6% nas referências, sobre imagem parada. Quem puxa a média são os documentos: o motor sai da página inteira e chega à linha destacada em poucos segundos.
- **Do outro lado:** o afastamento quase não existe (22 planos, 1,9% por segundo). Na 03 ele é a revelação: começa no detalhe e abre a 5% por segundo.
- **O que mudar:**
  - documento: aproximação de 2,5 a 3% por segundo até a linha, e a linha já perto do centro desde o primeiro quadro;
  - alternar, a cada dois ou três documentos, o movimento inverso: começar na linha marcada e **abrir** até a página inteira.

### 2.6 Quase nenhuma fusão

- **O que medi:** 4 fusões no Rasura, contra 8 a 74 nas referências.
- **Na 03 e na 06:** as fusões são longas (1 a 1,5 s), entre imagens do mesmo assunto, e marcam os trechos lentos.
- **O que mudar:** fusão de 1 a 1,5 s entre dois planos consecutivos do mesmo assunto (dois filmes de laboratório, duas páginas do mesmo documento), só nos capítulos lentos.

### 2.7 Legenda corrida em todo o vídeo

- **O que vejo:** nenhuma das quatro referências legenda o narrador.
  - A 02 legenda a fala de arquivo (traduzida, ou em trechos-chave do protagonista), não o narrador.
  - A 05 legenda só as entrevistas estrangeiras.
  - A 03 e a 06 não legendam nada.
- **No Rasura:** a legenda amarela da narração fica na tela o vídeo inteiro e ocupa a faixa preta de baixo.
- **O que mudar (decisão do dono):** tirar a legenda corrida e deixar texto só onde é prova ou comentário:
  - a linha do documento;
  - a tradução de uma citação em inglês;
  - o rótulo de nome e data;
  - de 2 a 4 comentários em branco e maiúsculas, no estilo da 02 ("*O EXÉRCITO CONTINUOU").

  Se o dono quiser manter legenda por causa de quem assiste sem som, a alternativa é deixá-la menor e branca, e reservar o amarelo para o comentário.

### 2.8 O som não acompanha o corte

- **O que medi:** só 6,7% dos cortes do Rasura têm um golpe de som por perto, **abaixo** do acaso (9,9%). A variação de volume é de 4,1 LU.
- **Na 03 e na 06:** os cortes de peso caem num golpe (1,6 a 1,9 vez o acaso), e o volume mergulha antes das revelações (variação de 5,6 a 9,8 LU).
- **O que mudar:**
  - um golpe grave nos cortes marcados como peso (2.2) e nos cartões;
  - a trilha baixando de 6 a 10 dB nos 2 s antes de cada revelação e voltando depois.

### 2.9 Uma cor por capítulo, e não por plano

- **No Rasura:** o motor aplica um tom fixo por capítulo (petróleo, azul, verde, âmbar, vermelho).
- **Na 03:** a base é vermelha, mas cada plano ganha seu tom dentro de uma paleta curta, e há retratos em preto e branco de alto contraste como pontuação. A mudança de tom marca a mudança de imagem, não só a de capítulo.
- **O que mudar:**
  - manter o tom do capítulo como base e permitir que o plano peça outro (`("frase", plano, {"cor": "pb_duro"})`);
  - criar o tom "pb_duro" (preto e branco com contraste alto) para retratos e rostos.

## 3. O que o Rasura já faz bem

- **Ritmo médio na faixa das referências:** 18,7 cortes por minuto e plano mediano de 2,5 s, entre a 02 e a 06.
- **Formato de cinema em 100% do vídeo**, como a 03 e a 06.
- **Passagem pelo preto entre capítulos** (19), no padrão da 06.
- **Volume integrado a -16 LUFS**, igual à 05.
- **Documento com marca-texto como prova:** nenhuma das referências tem isso com essa clareza. É a assinatura do canal, e as mudanças acima não devem tirá-la da tela.

## 4. Ordem sugerida para mexer no motor

1. Corte preso à palavra e deslocamento do corte em relação ao respiro (2.1).
2. Marcas de peso e de rajada no plano (2.2), abertura segurada (2.3) e respiros na narração (2.4).
3. Velocidade do zoom nos documentos e afastamento como revelação (2.5).
4. Fusões longas nos capítulos lentos (2.6).
5. Golpe nos cortes de peso e mergulho da trilha antes das revelações (2.8).
6. Legenda (2.7) e cor por plano (2.9), que dependem de decisão do dono.
