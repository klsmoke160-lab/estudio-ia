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

## Segunda lista: outros 5 temas (o dono recusou os 5 primeiros)

Mesmos dados (`outliers.json`), só casos históricos com documento oficial e que ainda não estão em `04-projetos/` nem na lista de 06/12. Fatos a conferir na pesquisa, como sempre.

1. **A fuga de Alcatraz (1962). Recomendado.**
   - Sinal: "AI Just Solved the Alcatraz Escape After 64 Years" (First Humans), 1,9 mi, 12x a mediana.
   - Formato Rasura: três presos saíram da ilha e nunca foram achados. O FBI fechou o caso em 1979, mas a polícia federal dos EUA (US Marshals) ainda mantém o caso aberto. O arquivo do FBI é público (FBI Vault), as fotos são do governo americano e há a carta de 2013, supostamente de John Anglin, que o FBI analisou sem conclusão.
   - Título (verdade oculta, 49 caracteres): "O Que o FBI Encontrou Depois da Fuga de Alcatraz". Capa: as cabeças falsas de papel machê com a pergunta "ELES MORRERAM?".
2. **D. B. Cooper (1971).**
   - Sinal: "He Stole $200,000… Jumped Into a Storm… and Vanished" (Westhaven Films), 57 mil, 8x.
   - Formato Rasura: sequestrou um avião, pegou 200 mil dólares, saltou de paraquedas e sumiu. Em 1980, 5.800 dólares do resgate apareceram enterrados num rio. O FBI parou a investigação ativa em 2016; o arquivo do caso (NORJAK) é público.
3. **O Passo Dyatlov (União Soviética, 1959).**
   - Sinal: o Relatório da Noite fez 60 mil (29x) com "Russia's WORST Mystery (It's Not Dyatlov Pass)", usando o Dyatlov como referência que o público conhece.
   - Formato Rasura: nove jovens mortos nos Urais, a barraca cortada por dentro, o processo soviético que concluiu "uma força natural irresistível", a revisão da promotoria russa em 2019 e 2020 (avalanche) e o estudo de 2021 na revista *Communications Earth & Environment*.
4. **Mallory e Irvine no Everest (1924).**
   - Sinal: "Climbers Who Became Landmarks on Everest" (SUBDESCENT), 429 mil, 45x; e o canal em espanhol do mesmo grupo, 159 mil.
   - Formato Rasura: os dois sumiram a poucos metros do topo, 29 anos antes da primeira subida oficial. O corpo de Mallory apareceu em 1999; um pé de Irvine, dentro da bota, em 2024. A câmera Kodak, que poderia provar se chegaram ao topo, nunca foi achada. Fotos da expedição de 1924.
5. **O sumiço de Belchior (2009).**
   - Sinal: "Belchior: o sumiço e os últimos anos do cantor" (BBC News Brasil), 718 mil.
   - É brasileiro e procurado, mas foge do estilo do canal: não tem governo nem documento secreto, e a família está viva. Fica como opção se o dono quiser um caso nacional diferente.
