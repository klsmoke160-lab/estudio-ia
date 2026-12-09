# YouTube Studio: os dois últimos vídeos longos (JFK e Challenger)

> Data: 2026-12-09 · Tipo: análise · Status: vigente

**Resumo:** insights "desde a publicação" dos dois últimos vídeos longos do Rasura, em 08/12 às 22:35. O de JFK (24:47, publicado em 06/12) teve 9 views, 93 impressões, CTR de 3,2% e duração média de 8:16 (33%). O do Challenger (publicado em 07/12) teve 3 views, 9 impressões e CTR de 0,0%. Nenhum dos dois tem gráfico de retenção ("não há dados suficientes"), então a análise de onde o público sai (`yt-retention`) ainda não é possível. Quem escolheu qual vídeo era qual foi o dono; a identificação aqui vem da capa (Challenger) e da duração (JFK: 8:16 é 33% de 24:47).

Prints: `prints/2026-12-09-studio-challenger.jpg`, `prints/2026-12-09-studio-jfk-1.jpg` e `-2.jpg`.

| | JFK | Challenger |
|---|---|---|
| Views | 9 | 3 |
| Impressões | 93 | 9 |
| CTR | 3,2% (≈3 cliques) | 0,0% |
| Tempo de exibição | 1,1 h | 0,0 h |
| Inscritos ganhos | 0 | 0 |
| Origem das views | vídeos sugeridos 4, pesquisa do YouTube 3, outro 2 | recursos de navegação 1, páginas do canal 1, outro 1 |
| Duração média | 8:16 (33%) | sem dados |

## Leitura

- **O gargalo é a entrega, não o clique:** o YouTube mostrou o JFK 93 vezes e o Challenger 9 em 1 a 2 dias. Com 7 inscritos, é o esperado: o vídeo só recebe tráfego de quem já o procura ou de sugestões que dependem de histórico. Nenhum CTR com 9 ou 93 impressões é confiável (3 cliques ou nenhum).
- **O dado que vale:** 33% de duração média num vídeo de quase 25 minutos. Quem clicou no JFK assistiu em média 8 minutos. Com 9 views a margem de erro é enorme, mas não é sinal de vídeo ruim.
- **Pesquisa e sugeridos no JFK:** 7 das 9 views vieram de pesquisa e de vídeos sugeridos. Título e tema com procura funcionam; o do Challenger ainda não foi encontrado por ninguém.
- **Challenger com 0 cliques em 9 impressões:** nem a capa nem o título foram testados de verdade.
- **Falta medir:** o gráfico de retenção só aparece com mais views. Reexportar quando o JFK passar de umas 50 views.

## O que fazer

1. Ligar os Shorts aos longos pelo "vídeo relacionado" (Studio → o Short → Detalhes), para os 600 views dos Shorts chegarem aos longos.
2. Não trocar capas e títulos antes de ter umas 500 a 1.000 impressões por vídeo; com 9 e 93 não dá para concluir.
3. Reexportar o CSV de retenção do JFK quando houver dados e rodar `yt-retention`.
