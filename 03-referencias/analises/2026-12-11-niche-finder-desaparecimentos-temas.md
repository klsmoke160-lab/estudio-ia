# Niche finder de desaparecimentos e casos sem solução: temas para o Rasura

> Data: 2026-12-11 · Tipo: análise · Status: vigente

**Resumo:** o dono pediu o niche finder com o assunto "desaparecimentos e casos sem solução". Rodei 20 termos em 5 idiomas, com corte de 60 dias: 299 canais conferidos e 14 canais novos passaram (`tabela.md`). A parte útil para escolher tema são os vídeos que fizeram 3x ou mais a mediana do próprio canal (`outliers.json`, 892 vídeos). Cinco temas cabem no formato do Rasura; o recomendado é a Operação Prato junto com o caso da Ilha dos Caranguejos.

## Como rodei

- Comando: `python3 scripts/video/niche_finder.py 03-referencias/modelagem/2026-12-11-niche-finder-desaparecimentos --termos <pasta>/termos.txt --dias 60 --min-views 10000`.
- Termos: desaparecimento misterioso, caso sem solução, sumiu sem deixar rastro, voo desaparecido, navio fantasma (PT); unsolved disappearance, vanished without a trace, missing plane, ghost ship, cold case (EN); e os equivalentes em ES, DE e FR. Lista em `termos.txt`.
- Outliers: vídeo longo com 50 mil views ou mais e pelo menos 3x a mediana do canal, publicado no último ano.
- Folhas: `capas.jpg` (melhor vídeo de cada canal novo) e `outliers-capas.jpg` (os vídeos citados abaixo).
- Depois da busca, o YouTube passou a recusar pedidos (erro 429 e "confirme que não é um robô"). Por isso não abri a descrição dos vídeos; as capas vieram direto do i.ytimg.com.

## Canais novos que passaram

Em português, só 2, e nenhum é do nicho: orbis historias (Segunda Guerra em animação, com cara de IA) e Sangue e Dinheiro (crime real atual). Em inglês, a maioria é crime real recente (DOCU., Cold Case Unmasked, UNK Files), reenvio de programa de TV (Nagorik, com o ABC 20/20) ou entretenimento (Punchmade, 13 mi com um desafio de "skin-walker"). Nenhum desses serve de modelo para o Rasura: são casos recentes, de pessoas comuns e sem documento histórico. O Maple Report (Algonquin Park, Tom Thomson, 44 mil) é o mais próximo do formato.

## Os sinais que importam (outliers)

| Vídeo | Canal | Views | x mediana | O que mostra |
|---|---|---|---|---|
| "The 7 Scariest Ghost Ships in the World" (capa "7 NAVIOS FANTASMAS REAIS") | Fim do Mapa (BR) | 980 mil | 169x | navio fantasma puxa público brasileiro |
| "The NEW Search for MH370" (capa "508 DAYS") | Crosswind Files | 575 mil | 230x | MH370 voltou à pauta com a nova busca |
| "Air France 447: el avión que el océano escondió dos años" | Latitud Prohibida | 137 mil | 125x | voo desaparecido no mar, em espanhol |
| "The Mysterious Brazilian Case That Was Never Explained, Crab Island" (capa "QUATRO ENTRARAM / TRÊS VOLTARAM") | Relatório da Noite (BR) | 134 mil | 64x | caso brasileiro, foto real antiga |
| "The Mystery the FAB Investigated and Never Explained, Operation Saucer" (capa "OPERAÇÃO PRATO") | Relatório da Noite (BR) | 97 mil | 46x | documento da FAB com "CONFIDENCIAL" |
| "5 Planes That Vanished 81 Years Ago…, Flight 19" | NightLore | 115 mil | 36x | voo 19, em animação de ficção |

Os dois vídeos do Relatório da Noite são do mesmo canal brasileiro e do mesmo ano (1977), e as capas dele já seguem o que a aula de thumbnail ensina: foto real, 3 a 4 palavras grossas, uma cor de destaque.

## Cinco temas para o Rasura

Conferi a lista de `04-projetos/`: nenhum deles foi feito. A Operação Prato apareceu na lista de 06/12 (`2026-12-06-temas-proximo-video.md`) e ficou de fora; agora tem sinal novo.

1. **Operação Prato e a Ilha dos Caranguejos (Pará e Maranhão, 1977). Recomendado.**
   - Sinal: dois outliers recentes de um canal brasileiro novo (64x e 46x); em 06/12, a busca já dava 2,1 mi, 1,1 mi e 578 mil em vídeos antigos.
   - Formato Rasura: a Aeronáutica abriu a operação, e os relatórios, as fotos e os croquis foram liberados ao Arquivo Nacional. Documento real, caso brasileiro, rosto real (o coronel Uyrangê Hollanda).
   - A conferir na pesquisa: o que diz o caso da Ilha dos Caranguejos (quatro pescadores, um não voltou, segundo a capa) e se ele aparece nos documentos oficiais.
   - Título (fórmula verdade oculta, 51 caracteres): "O Que a Aeronáutica Escreveu Sobre as Luzes de 1977". Capa: o relatório com "CONFIDENCIAL" e a pergunta curta "O QUE ERA AQUILO?".
2. **O navio fantasma Carroll A. Deering (EUA, 1921).**
   - Sinal: 980 mil (169x) num canal brasileiro com lista de navios fantasmas.
   - Formato Rasura: um navio só, achado encalhado sem nenhum tripulante, e a investigação de vários departamentos do governo americano, com papéis públicos. Lista de 7 navios não é o formato do canal; um caso com documento é.
3. **O Voo 19 (Flórida, 1945).**
   - Sinal: 115 mil (36x), mesmo em animação de ficção.
   - Formato Rasura: o relatório da Marinha americana culpou o líder do voo e depois foi trocado para "causas desconhecidas"; o avião de resgate também sumiu. Documento oficial e contradição no papel.
4. **MH370 (2014).**
   - Sinal: o maior (575 mil, 230x), com a nova busca no mar.
   - Risco: canais grandes de aviação dominam, e o caso ainda está aberto; o que for dito pode mudar.
5. **Air France 447 (2009).**
   - Sinal: 137 mil (125x) em espanhol.
   - Risco: o mesmo da lista de 06/12, canais grandes de aviação já cobrem bem; a causa foi achada, então o "sem solução" não vale.
