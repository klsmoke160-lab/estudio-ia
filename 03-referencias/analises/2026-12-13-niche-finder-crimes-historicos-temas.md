# Niche finder de crimes históricos: temas para o Rasura

> Data: 2026-12-13 · Tipo: análise · Status: vigente

**Resumo:** o dono pediu o niche finder e deixou o assunto comigo; escolhi "crimes históricos sem culpado", que ainda não tinha rodado. Foram 20 termos em 5 idiomas, com corte de 60 dias: 160 canais conferidos e 8 canais novos passaram, nenhum em português. A parte útil são os vídeos que fizeram 3x ou mais a mediana do canal (`outliers.json`, 387 vídeos); cinco temas cabem no formato do Rasura, e o recomendado é a morte de PC Farias.

## Como rodei

- Comando: `python3 scripts/video/niche_finder.py 03-referencias/modelagem/2026-12-13-niche-finder-crimes-historicos --termos <pasta>/termos.txt --dias 60 --min-views 10000` (cerca de 1 minuto).
- O container novo não tinha o yt-dlp: instalei com `pip install --user yt-dlp` (versão 2026.12.12, em `~/.local/bin/yt-dlp`, onde o script procura).
- Termos: crime que chocou o mundo, caso nunca resolvido, assassinato misterioso, sequestro famoso, o maior roubo da história (PT); unsolved murder history, famous unsolved crime, historic kidnapping, greatest heist, FBI case files (EN); e equivalentes em ES, DE e FR. Lista em `termos.txt`.
- Outliers: vídeo longo com 50 mil views ou mais, pelo menos 3x a mediana do canal, publicado no último ano.
- Folhas: `capas.jpg` (melhor vídeo de cada canal novo) e `outliers-capas.jpg` (os vídeos citados abaixo).

## O que a busca trouxe

- **Muito ruído:** GTA 6 ("heist"), política americana do dia (Trump, Epstein), MMA, finanças. Descartado.
- **Crime real recente** domina em inglês: os canais "Cold Case Unmasked/Redemption/Reckoning" fazem 30x a 1.940x com a fórmula "ESTADO + ANO Cold Case Solved — Arrest Shocks Community". São casos de pessoas comuns resolvidos por DNA, sem documento histórico: não é o Rasura. A fórmula de título (lugar + ano + virada) serve de modelo.
- **Canais novos:** nenhum em português. The Missing Files (sequestro de Jayme Closs, 1 mi) e Casemapped (notas do FBI sobre Epstein, 470 mil) são casos atuais. Moor DE ("o maior roubo da Europa", 224x) usa capa de IA.
- **Alcatraz** apareceu de novo: "The Greatest Alcatraz Prison Escape" (Droomp Talks, 613 mil, 5x). O tema que estamos produzindo segue com sinal.

## Os sinais que importam

| Vídeo | Canal | Views | x mediana | O que mostra |
|---|---|---|---|---|
| "PC Farias: a morte que impediu a maior delação do Brasil" (capa "O QUE ELE SABIA?", recorte "MATARAM PC FARIAS") | Fundo Falso (BR) | 1,1 mi | 17x | caso político brasileiro com perícia contestada puxa muito |
| "Celso Daniel: o maior acobertamento da história do Brasil?" (capa "PERÍCIA 24 ANOS DEPOIS") | Fundo Falso (BR) | 230 mil | 3,6x | o mesmo canal repete a fórmula: morte + perícia + documento |
| "I Read 44,000 Pages of the FBI's D.B. Cooper File" (capa "44,000 PAGES. I READ THEM.") | America's Strangest History | 127 mil | 6x | arquivo do FBI lido página por página, o formato do Rasura |
| "What Happened to Dorothy Kilgallen?" (capa "SHE KNEW TOO MUCH") | The Conspirators | 66 mil | 71x | jornalista que investigava o caso Kennedy morre em 1965 |
| "The Keddie Cabin Murders… The Sheriff's Own File Says So" | America's Strangest History | 95 mil | 4,5x | crime de 1981 contado pelo arquivo do xerife |
| "Le casse le plus génial de l'histoire de France: Nice, 1976 — Albert Spaggiari" | Javier de Montervés | 61 mil | 6x | o roubo pelo esgoto da Société Générale, foto real do cofre |

O que as capas que funcionam têm em comum: rosto real de quem morreu ou de quem investigou, 2 a 3 palavras em vermelho com pergunta ("O QUE ELE SABIA?") e um pedaço de documento ou jornal na tela. É o padrão do Rasura.

## Cinco temas para o Rasura

Conferi `04-projetos/`: nenhum foi feito. Os fatos ainda precisam ser conferidos na pesquisa, como sempre.

1. **A morte de PC Farias (Maceió, 1996). Recomendado.**
   - Sinal: o maior do assunto em português (1,1 mi, 17x) e o mesmo canal repetiu a fórmula com outro caso.
   - Formato Rasura: a primeira versão oficial foi crime passional seguido de suicídio; laudos diferentes discordaram, e o caso voltou à Justiça anos depois. O fio do vídeo são os laudos e o que cada um diz, como no Dyatlov.
   - Cuidado: pessoas vivas e caso político. Só o que está nos laudos, nas decisões judiciais e na imprensa da época; nada de apontar culpado.
   - Título (fórmula lacuna, 49 caracteres): "PC Farias: O Que os Laudos de 1996 Não Explicam". Capa: o rosto de PC Farias e "O QUE ELE SABIA?" já está tomado pelo concorrente; usar a pergunta do laudo, por exemplo "QUEM ATIROU?".
2. **D.B. Cooper (EUA, 1971).**
   - Sinal: 127 mil (6x) com o arquivo do FBI lido página por página.
   - Formato Rasura: o arquivo do FBI é público (como o de Alcatraz), há os desenhos do suspeito, a gravata deixada no avião e o dinheiro achado em 1980 na margem do rio. O FBI encerrou a investigação ativa em 2016.
   - Risco: é muito parecido com o vídeo de Alcatraz (FBI, fuga, nunca achado). Melhor deixar um intervalo entre os dois.
3. **Dorothy Kilgallen (Nova York, 1965).**
   - Sinal: 71x num canal pequeno de conspiração.
   - Formato Rasura: jornalista famosa que entrevistou Jack Ruby e morreu em casa em 1965; o laudo falou em álcool e barbitúricos. Tem documento (laudo, colunas dela) e encaixa no público do vídeo do JFK.
4. **O roubo de Nice (1976), Albert Spaggiari.**
   - Sinal: 61 mil (6x) em francês.
   - Formato Rasura: túnel pelo esgoto até o cofre do banco, a frase deixada na parede e a fuga pela janela do juiz em 1977. Nunca recuperaram o dinheiro. Imagem real existe (foto do cofre), mas documento oficial é mais difícil de achar.
5. **Celso Daniel (Santo André, 2002).**
   - Sinal: 230 mil (3,6x).
   - Formato Rasura: sequestro e morte de um prefeito, com versões diferentes da polícia e do Ministério Público. Mesmo cuidado do PC Farias (pessoas vivas, caso político). Se o 1 for bem, este é o segundo da série.

## Segunda lista: outros 5 temas (o dono pediu outros)

Mesmos dados (`outliers.json`), sem repetir a primeira lista nem `04-projetos/`. Fatos a conferir na pesquisa.

1. **Os superdólares da Coreia do Norte (anos 1990 a 2000s). Recomendado.**
   - Sinal: "North Korea Printed Better Dollars Than America. So How Did They Get Caught?" (Lume), 2 mi, 5,7x.
   - Formato Rasura: notas falsas de 100 dólares quase perfeitas, a Operação Royal Charm do FBI e do Serviço Secreto (2005) e a teoria, publicada por jornais suíços e alemães, de que as notas nem eram da Coreia. Documento do governo americano e uma teoria que o próprio vídeo pode testar.
2. **O massacre da cabana de Keddie (Califórnia, 1981).**
   - Sinal: 95 mil (4,5x), contado pelo arquivo do xerife.
   - Formato Rasura: quatro mortos numa cabana de resort, uma menina desaparecida cujo crânio apareceu três anos depois, e uma fita que o xerife tinha guardado. O arquivo do caso foi liberado em parte.
3. **A Klan e a armadilha para Martin Luther King (Mississippi, 1966).**
   - Sinal: "The Klan Killed Him to Lure Martin Luther King" (Cold Case Redemption), 149 mil, 7x.
   - Formato Rasura: o assassinato de Ben Chester White, que, segundo a acusação, era uma isca para atrair King ao Mississippi. Arquivos do FBI e do julgamento de 2003.
4. **JonBenét Ramsey (Colorado, 1996).**
   - Sinal: 223 mil (4,4x) com "30 anos depois: por que nunca foi resolvido".
   - Formato Rasura: o bilhete de resgate de duas páginas e meia, escrito com papel e caneta da própria casa, é o documento central. Risco: caso muito coberto e com família viva.
5. **O jornalista que cobria os próprios crimes (Macedônia, 2008).**
   - Sinal: 402 mil (3,2x) num canal grande.
   - Formato Rasura: Vlado Taneski escrevia reportagens sobre assassinatos com detalhes que só o assassino sabia. Risco: pouco documento público em língua acessível.

Descartados: os vídeos "ESTADO + ANO Cold Case Solved — Arrest Shocks Community" (até 1.940x) têm cara de canal automático e os títulos podem não bater com os fatos (Adam Walsh, 1981, foi encerrado em 2008 sem prisão, porque o suspeito já tinha morrido).
