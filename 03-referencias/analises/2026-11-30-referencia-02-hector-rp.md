# Referência 02: edição de compilação política (Hector RP)

> Data: 2026-11-30 · Tipo: análise · Status: vigente

**Resumo:** análise quadro a quadro de um vídeo de 6:07 (`referencia_02_hector_rp_editada.mp4`) montado quase só com material de arquivo: entrevistas de TV antigas, discursos, noticiário, trechos de série e de desenho. O narrador fala pouco, em frases curtas de ligação; a história é contada pela ordem dos trechos e por texto de comentário na tela. O que vale copiar é a técnica de justaposição e de comentário em texto; o conteúdo político e o material protegido não.

## Como foi medido

- Cortes, rostos, texto e cor: `measure_reference.py` do editonny (`03-referencias/medicoes/02_hector_rp/`).
- Movimento, transições, cor por plano e áudio: `scripts/video/analisar_edicao.py`; cruzamento com a fala: `scripts/video/cruzar_edicao.py` (`medicoes/02_hector_rp/aprofundado/resumo.json`).
- Fala transcrita palavra por palavra com Whisper em português (`medicoes/02_hector_rp/palavras_pt.json`).
- Olhado a olho: um quadro a cada 3 s do vídeo inteiro e tiras de 10 quadros por segundo nas transições.

## 1. Ficha técnica

| Medida | Valor |
|---|---|
| Duração | 6:07 (367 s), 30 quadros/s, 640×360 |
| Cortes | 109, **17,8 por minuto** (80 nítidos e 29 fracos) |
| Plano | mediana **2,6 s**, média 3,3 s; 10% abaixo de 1,1 s e 10% acima de 6,5 s |
| Plano mais longo | **36 s**, no fecho (5:31–6:07) |
| Transições | **92 cortes secos**, 15 borrões, 2 fusões. Nenhuma passagem pelo preto |
| Movimento | **41 de 109 planos parados**; 27 aproximando (mediana de 2,1% por segundo), 20 afastando (2,2% por segundo) |
| Fala | quase toda é a voz do próprio arquivo; o narrador entra só em ligações curtas (2:32–2:41) e na reflexão final (4:30–5:05). Fala em 73% do tempo, a 193 palavras por minuto |
| Volume | **-12,8 LUFS**, bem mais alto que as outras referências; variação de 7,3 LU |
| Marca d'água | "HECTOR RP" no canto inferior direito o tempo todo |

## 2. Estrutura

O vídeo é um argumento montado por **comparação**. Cada bloco põe um trecho ao lado de outro para o espectador tirar a conclusão sozinho.

| Tempo | Bloco | O que a montagem faz |
|---|---|---|
| 0:00–0:32 | **Abertura fria com o protagonista falando** | Começa no meio de uma frase de entrevista antiga ("…em 1989 eu era a mesma pessoa"). Sem vinheta, sem música de abertura |
| 0:14 | Primeiro comentário em texto | "*ESSE CARA FOI REJEITADO POR TODOS" em branco, maiúsculas, embaixo |
| 0:33–0:57 | **Paralelo histórico** | Discurso famoso dos anos 1960, com legenda amarela traduzida linha a linha, e plano aéreo da multidão |
| 1:00–1:42 | Volta ao protagonista | Entrevistas antigas, com **aproximação em degrau** no rosto na frase forte (1:39) |
| 1:12–2:30 | **O presente** | Trechos de noticiário atual com as tarjas das emissoras, colados em sequência rápida |
| 2:33–4:27 | **Sátira por metáfora** | Trechos de uma série de bonecos dos anos 1990 com as falas legendadas entre aspas ("Sou totalmente incompetente"), desenho em preto e branco e um **close borrado e ampliado** de um boneco como piada visual (4:06–4:27) |
| 4:30–5:05 | **Única fala longa do narrador** | A opinião do canal vem só aqui, sobre imagens de rua, ranking em tela vertical e trecho de filme. Depois de 4 minutos de prova, o espectador aceita ouvir a conclusão |
| 5:21–6:07 | **Fecho emocional sem cortes** | Cartela "1 DIA ANTES DA MORTE DE KING" e 36 s do último discurso, só com legenda amarela |

A curva de ritmo tem **picos de 27 a 30 cortes por minuto** (1:05–1:25, 1:40–2:00, 5:05) e **vales de 3 a 6** (0:35–1:00 no discurso, 4:10–4:30 na piada do close borrado, e o fecho).

## 3. Linguagem visual

### 3.1 Texto na tela (é o narrador do vídeo)

| Tipo | Como é | Exemplo |
|---|---|---|
| Legenda de tradução | Amarela, negrito, embaixo, uma linha, sem caixa | "Vamos poder transformar juntos" |
| Comentário do editor | Branco, **maiúsculas**, negrito com contorno escuro, embaixo, começando com **asterisco** | "*ESSE CARA FOI REJEITADO POR TODOS" |
| Comentário entre parênteses | Branco, maiúsculas, no **centro** da tela, sobre o rosto de quem fala | "(ELE ESTÁ FALANDO DE CARÁTER)" |
| Cartela de contexto | Branca, maiúsculas, no centro, sobre a imagem, antes de um trecho | "1 DIA ANTES DA MORTE DE KING" |
| Manchete no topo | Branca, maiúsculas, em duas linhas no alto | "DEPOIS DELE MORRER, QUE A MENSAGEM DELE AJUDARÁ ALGUÉM?" |
| Fala citada | Entre aspas, no centro-baixo | "Concordo que ele é incompetente" |

Texto aparece em **69% do tempo**. As cores têm papel fixo: **amarelo é a fala de outra pessoa traduzida**; **branco em maiúsculas é a voz do editor**.

### 3.2 Movimento

- Material de entrevista fica **parado** (41 planos): o rosto e a fala bastam.
- **Aproximação em degrau** na frase de impacto: o quadro salta de plano médio para close num corte invisível, no meio da fala (1:39), e continua aproximando devagar. O medidor de rostos estima o salto em cerca de 1,12×.
- Fotos e planos aéreos ganham aproximação ou afastamento lento, a ~2% por segundo.

### 3.3 Enquadramento e formato

- Vídeos verticais e 4:3 entram **com faixas pretas laterais**, sem esticar nem desfocar o fundo.
- Tarjas e logotipos das emissoras ficam visíveis: o material é apresentado como prova, "foi isso que a TV mostrou".

### 3.4 Transições

Praticamente **só corte seco** (92 de 109). Os 15 "borrões" são cortes para material tremido ou de baixa qualidade, não transições aplicadas. Não há passagem pelo preto nem cartão de capítulo.

## 4. Som

- **Alto e cheio** (-12,8 LUFS): o vídeo soa como TV.
- Sem trilha própria constante; o som é o do arquivo. O volume por janela de 10 s varia entre -16 e -25 dB, conforme a fonte.
- Os cortes **não seguem batida** (23,9% contra 23,8% por acaso) nem efeito sonoro.

## 5. Sincronia entre corte e fala

| Teste | Nos cortes | Por acaso | Leitura |
|---|---|---|---|
| Corte dentro de uma pausa | **38,5%** | 26,4% | 1,5 vez o acaso |
| Corte a até 150 ms de fim de frase | **22,0%** | 5,6% | **3,9 vezes o acaso**: o mais alto das quatro referências |
| Corte a até 120 ms do início de uma palavra | 46,8% | — | Não corta na sílaba |

**Leitura:** o editor deixa cada citação **terminar** antes de cortar. É o que faz um vídeo de arquivo soar como argumento, e não como colagem.

## 6. O que levar para o Rasura

1. **Abrir com a voz de arquivo do próprio assunto**, sem narrador, quando existir gravação (depoimento ao Senado, discurso, entrevista). Os primeiros 10 a 15 s com a fala original e legenda.
2. **Narrador como cola, não como dono do vídeo:** em trechos de prova, deixar o arquivo falar e usar o narrador só para ligar um trecho ao outro. A opinião do canal fica concentrada num bloco perto do fim.
3. **Texto como voz do editor:** um comentário curto em branco e maiúsculas, com asterisco ou entre parênteses, de 2 a 4 vezes por vídeo, nos pontos em que o Rasura quer apontar uma contradição. A narração não repete o comentário.
4. **Cores de texto com papel fixo:** amarelo para fala traduzida, branco para a voz do canal. Hoje o motor usa amarelo em toda legenda.
5. **Cortar no fim da frase** quando o plano é uma citação ou depoimento: o corte espera o ponto final.
6. **Aproximação em degrau** na frase-chave de um depoimento ou documento: salto de 1,12× num corte invisível e aproximação lenta depois.
7. **Fecho sem cortes:** os últimos 30 a 40 s num plano só, com a fala mais forte do arquivo.
8. **Formatos diferentes com faixa preta lateral**, sem esticar.

## 7. O que não copiar

- Trechos de série, desenho, filme e noticiário recente: têm dono e derrubam o vídeo por Content ID. No Rasura, a metáfora visual tem de vir de material de domínio público (cinejornal antigo, desenho de domínio público, filme educativo).
- Volume a -12,8 LUFS: o YouTube abaixa para -14 de qualquer jeito, e o estúdio mixa a -16.
- O tema político e o tom de militância.
