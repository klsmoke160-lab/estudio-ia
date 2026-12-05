# Niche finder: canais novos do nicho em 5 idiomas

> Data: 2026-12-05 · Tipo: análise · Status: concluída (título e capa); gancho pendente, falta o arquivo dos vídeos

**Resumo:** primeira rodada do `scripts/video/niche_finder.py`. Ele procura canais com o primeiro vídeo longo há 3 semanas ou menos, sem Shorts, com pelo menos um vídeo de 10 mil views, no nicho de documentário, mistério e segredos ocultos, em português, espanhol, inglês, alemão e francês. Foram 1.742 canais conferidos e 32 passaram. Os achados principais: o assunto mais quente é o acidente do Learjet com a copiloto brasileira, a Segunda Guerra rende em todos os idiomas e há redes de canais que repetem o mesmo molde em vários idiomas.

## Como rodar

```bash
python3 scripts/video/niche_finder.py 03-referencias/modelagem/AAAA-MM-DD-niche-finder            # busca tudo (cerca de 30 min)
python3 scripts/video/niche_finder.py 03-referencias/modelagem/AAAA-MM-DD-niche-finder --reusar   # só refiltra o que já baixou
```

Opções: `--dias 21`, `--min-views 10000`, `--idiomas pt,es,en,de,fr`, `--termos arquivo.txt` (linhas `idioma:termo`), `--max-shorts 0.25`.

Filtros, em ordem: primeiro vídeo longo com até 21 dias; menos de 30 vídeos longos e no máximo 45 envios no total (canal grande com vídeo novo fica de fora); Shorts até 25% dos envios; idioma dos títulos entre os 5; pelo menos 40% dos títulos com palavras do nicho; nenhum título de drama, filme, jogo ou esporte.

Tabela completa: `03-referencias/modelagem/2026-12-05-niche-finder/tabela.md`. Folha de capas: `capas.jpg` na mesma pasta (fora do git).

## Os canais, com a capa conferida

Legenda: **real** = foto real ou de arquivo; **IA** = imagem gerada ou render 3D; **desenho** = ilustração ou animação. Pela regra do dono, só os de capa real servem de modelo visual para o Rasura. O título vale para todos.

| Idioma | Canal | Inscritos | Melhor vídeo | Views | Capa |
|---|---|---|---|---|---|
| PT | orbis historias | 5.800 | A SEGUNDA GUERRA MUNDIAL: TUDO O QUE ACONTECEU | 604 mil | desenho |
| PT | Fita Final | 1.640 | O Melhor Piloto do Mundo Teria Salvado a Copiloto Brasileira do Learjet? | 456 mil | **real** |
| PT | Memórias Western | 2.410 | A História Sombria de Reinhard Heydrich — O Único Nazista que Até Hitler Temia | 418 mil | IA no fundo |
| PT | Filmado na Guerra | 1.650 | BRASILEIROS NA SEGUNDA GUERRA: as imagens reais que o Exército americano filmou! | 319 mil | **real** |
| PT | Rostos da Segunda Guerra | 1.840 | A História Sombria de Franz Stangl — O Comandante de Treblinka que Viveu no Brasil | 55 mil | rosto real, IA no fundo |
| PT | Mundo Registrado | 301 | A Segunda Guerra Mundial Inteira em 1 Hora | 40 mil | IA |
| ES | Enigmario | 572 | Esto es lo que la serie de Valentín Elizalde no te cuenta | 351 mil | **real** |
| ES | Inexplicato | 1.030 | Caso Debanhi Escobar: Lo Que Realmente Pasó 24 Horas Antes de Desaparecer | 105 mil | IA (3D) |
| ES | The Complete History | 2.170 | Así espiaba el KGB a medio mundo | 65 mil | desenho |
| ES | El Lado Prohibido | 971 | El Iceberg de la Internet Oscura que te Dejará Sin Palabras | 53 mil | duvidosa |
| ES | SoyCarcra | 162 | La OSCURA historia de GILLA VR | 47 mil | jogo (fora do nicho) |
| ES | Siglo de Hierro | 123 | Pearl Harbor: los 3 avisos que nadie escuchó | 42 mil | **real** |
| ES | Casos Sin Rostro | 87 | La Siguió Por el Canal… y Ya Había Matado Antes \| El Caso de Alice Gross | 24 mil | **real** |
| ES | VERSIÓN EXTRAOFICIAL | 19 | El avión que desapareció en los Andes y apareció 53 años después | 18 mil | IA |
| EN | Hadalogy | 5.690 | Challenger Disaster: What Navy Divers Found Inside the Crew Cabin | 2,2 mi | **real** |
| EN | Ember History | 2.070 | The ENTIRETY of World War II, Explained | 491 mil | desenho |
| EN | AfterRadar | 3.220 | The Learjet Mystery SOLVED? \| Reasons behind the Crash | 400 mil | **real** |
| EN | GENE OF NATIONS | 2.310 | HUNGARIANS: Where Are They REALLY From? DNA Unlocks the Origin Mystery | 269 mil | IA |
| EN | The Real Archive | 933 | The ENTIRE Story of D-Day in 17 Minutes | 247 mil | duvidosa |
| EN | Signal Avancé | 1.310 | Could a Pilot Have Saved This Learjet 60? What the Cockpit Really Reveals | 120 mil | **real** |
| EN | Forgotten Slave Stories | 495 | How Did Enslaved Women Stay Clean? The Dark Truth About Life on Plantations | 115 mil | IA |
| EN | Cold Case X | 629 | Killer Wife Has No Idea She's About to Spend Life in Prison For Murder | 88 mil | **real** |
| EN | Futuros Enterrados | 200 | Do you remember the Cumbres Killer? This is what really happened to him | 42 mil | **real** |
| EN | Grey Tide | 80 | The Last Men in Hitler's Bunker: Where Did They Go After WW2? | 13 mil | **real** |
| DE | Letzter Rückweg | 846 | Der letzte Weg des Bergsteigers: Ueli Stecks fatale Entscheidung | 195 mil | **real** |
| DE | Sekundengenau | 10 | Air France 447: Was in den letzten 4 Minuten WIRKLICH geschah | 32 mil | IA (3D) |
| DE | Kriegs Chronik | 71 | Was Soldaten im Zweiten Weltkrieg WIRKLICH den ganzen Tag machten | 22 mil | IA |
| FR | À la Seconde Près | 3.570 | Chute du Learjet en Floride : l'enquête complète | 247 mil | IA (3D) |
| FR | Archives du Nil | 572 | L'Autopsie d'Akhenaton : La Vérité derrière ses Statues Étranges | 55 mil | IA |
| FR | PapiersDeGuerre | 212 | L'histoire sombre de Heinrich Himmler — l'architecte de la terreur nazie | 30 mil | IA no fundo |
| FR | Enquêtes dans l'Ombre | 756 | Chroniques Criminelles: Meurtre familial… | 24 mil | **real** (compilação) |
| FR | ÉCHOS DU FRONT | 182 | Les premiers combats en Allemagne : pires que vous ne le pensez | 20 mil | IA |

## O que os 32 canais mostram

1. **Assunto quente agora: o acidente do Learjet com a copiloto brasileira.** Cinco canais novos, em quatro idiomas, nasceram ou cresceram com ele: Fita Final (PT, 456 mil), AfterRadar (EN, 400 mil), À la Seconde Près (FR, 247 mil), Signal Avancé (120 mil) e So Geschah Es 3D (DE, na busca extra). O formato é a investigação do acidente segundo a segundo: o que o piloto podia ter feito e o que a cabine mostra. Para o Rasura, só vale se houver documento oficial publicado (relatório preliminar do NTSB); notícia de agência fica de fora.
2. **Segunda Guerra rende em todos os idiomas**, nos formatos "a guerra inteira em X minutos" (604 mil, 491 mil, 247 mil) e "a história sombria de [nazista]" (Heydrich, Stangl, Himmler).
3. **Redes multilíngues.** O molde "1942 + NOME em amarelo + frase embaixo" aparece em Memórias Western e Rostos da Segunda Guerra (PT) e em PapiersDeGuerre (FR). A capa da copiloto com o avião caindo aparece quase igual em Fita Final (PT) e Signal Avancé (versão em francês na capa). É o mesmo dono testando o mesmo vídeo em vários idiomas. A informação pública não prova isso, mas o padrão é claro.
4. **Desastre investigado com documento.** Challenger (2,2 mi, Hadalogy, o maior da rodada), Air France 447, Ueli Steck, Pearl Harbor. É o nicho mais próximo do Rasura: um caso fechado, um relatório oficial e a pergunta "o que aconteceu nos últimos minutos".
5. **Título.** Mais uma vez, coisa concreta e número: "24 horas antes de desaparecer", "os 3 avisos que ninguém ouviu", "53 anos depois", "os últimos 4 minutos". Pergunta com sim ou não também aparece: "o melhor piloto teria salvado?", "Learjet mystery solved?".
6. **Capa.** Nas reais: rosto + objeto do caso + 2 a 4 palavras + um destaque vermelho (círculo, seta). Mais da metade das capas novas usa IA ou 3D; um canal de documento com foto real se diferencia.

## Aplicado ao Rasura

- **Tema com espaço:** desastres com relatório oficial público, como a cabine do Challenger (relatório da NASA e da Marinha), Air France 447 (relatório do BEA) e Pearl Harbor (os avisos estão nos documentos do Congresso dos EUA). Rende em vários idiomas e tem documento real para mostrar.
- **Fórmula de título:** "[Caso]: o que [documento] mostra sobre os últimos [N minutos/horas]" ou "[Caso]: os [N] avisos que ninguém ouviu".
- **Capa:** a página do relatório oficial como objeto, o rosto real de quem estava lá e o número grande ("4 MINUTOS", "3 AVISOS").
- **Idioma:** os mesmos assuntos funcionam em PT, EN, ES, DE e FR ao mesmo tempo. Vale considerar versões do Rasura em outros idiomas no futuro (decisão do dono).

## Limites

- A data de criação do canal não aparece na página pública. "Primeiro vídeo" = o vídeo longo mais antigo ainda no ar. Canal antigo que escondeu os vídeos velhos passa como novo.
- "Há 21 d" é o "3 weeks ago" do YouTube, que vale de 21 a 27 dias.
- A marcação de IA é a minha leitura das capas. "Duvidosa" quer dizer que não deu para decidir na miniatura.
- O gancho (camada 3) precisa do arquivo de cada vídeo. Os mais úteis para mandar: Hadalogy (Challenger), Fita Final (Learjet), Filmado na Guerra, Letzter Rückweg e Siglo de Hierro (Pearl Harbor).
