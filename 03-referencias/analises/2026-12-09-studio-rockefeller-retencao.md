# YouTube Studio: o primeiro vídeo do Rasura (Rockefeller) e o gráfico de retenção

> Data: 2026-12-09 · Tipo: análise · Status: vigente

**Resumo:** insights "desde a publicação" do primeiro vídeo do canal ("A perfeita docilidade", capa "FEITA PARA OBEDECER?", publicado em 14/11, narração com áudio fraco, segundo o dono), em 08/12 às 22:39. Teve 59 views, 619 impressões, CTR de 2,3%, 1,2 h de exibição e +5 inscritos (5 dos 7 do canal), com duração média de 2:32 (25%) de um vídeo de cerca de 10 min. É o único vídeo com gráfico de retenção. Os números abaixo do gráfico são lidos a olho no print (não há CSV), então são aproximados.

Prints: `prints/2026-12-09-studio-rockefeller-1.jpg` e `-2.jpg`.

## Números

- Views: 59 (curva de crescimento com pico nos primeiros dias e 0 nas últimas 48 h).
- Origem: recursos de navegação 32, vídeos sugeridos 8, outro 19. Brasil: 23% das views (o restante, não detalhado no print).
- Impressões 619; CTR 2,3% (cerca de 14 cliques). O resto das views veio sem passar por impressão (canal, links, etc.).
- Duração média: 2:32 (25%).

## Gráfico de retenção (leitura aproximada)

- Começa em cerca de 100% e cai muito rápido: perto de 55% em uns 30 s e perto de 30% por volta de 1:30 a 2:00.
- Depois fica quase reto, entre 25% e 20%, e termina perto de 15% em 9:46. Sem degraus no meio.
- **Vazamento do gancho:** muito acima dos 25% considerados saudáveis para os primeiros 30 s (`yt-retention`).
- **Sem "slide" no meio:** quem passou do começo ficou até o fim. O conteúdo do meio segura o público; o problema está na abertura.
- O áudio fraco do vídeo (relato do dono) é a explicação mais provável para a saída rápida, mas só com o gráfico não dá para separar áudio, abertura e capa.

## Abertura do roteiro (`roteiro-completo.txt`)

Começa pela frase de 1913 lida em voz alta e logo depois diz que "essa página não é uma invenção da internet". É prova primeiro, mas demora para chegar à pergunta que o vídeo responde ("A frase é real. A pergunta é outra. O que ela prova?") e usa "Para responder, precisamos abrir os documentos" antes de entregar uma revelação.

## O que fazer

1. A mudança que mais pesa nos próximos vídeos continua sendo a voz: nada de narração fraca (já tratada em `scripts/som/tratar_narracao.py`).
2. Nos 15 primeiros segundos, o conflito antes da explicação (`06-metodo/ganchos.md`).
3. Pedir o CSV de retenção do Studio (Analytics → Engajamento → Retenção do público → baixar) para rodar `retention.py` com os segundos exatos.
