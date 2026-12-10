# Karl Koch: material, plano, capa e ensaio

> Data: 2026-12-10 · Tipo: anotação · Status: aberto, aguardando a narração

**Resumo:** o dono avisou que a parte 2 do texto do DarkPlanner veio com defeito e pediu o vídeo. Reenviei a parte 2, também dividida em 2a e 2b, e sem o "!" de "Illuminatus", que quebrava a pausa. Depois montei o vídeo inteiro em ensaio mudo, com a capa e o texto de publicação. Falta só a narração.

## O que foi feito

- **Texto do DarkPlanner:** o "Illuminatus!" fazia a pausa cair antes da vírgula. Saiu o "!" na versão de voz, e a parte 2 ganhou também uma versão em duas (2a com 3,8 mil caracteres, 2b com 5,8 mil).
- **Imagens:**
  - O artigo de Clifford Stoll na CACM (1988), com 15 trechos marcados: os 75 centavos, os 450 computadores, as palavras "nuclear, sdi, kh-11, norad", a isca, o milk-shake, a carta.
  - Cinco filmes de domínio público: o Muro, Berlim em 1961, computadores de 1960 e 1970, floresta.
  - 31 fotos do Commons com licença conferida, entre elas a foto real de Karl Koch (1985, CC BY-SA 4.0) e a de Clifford Stoll. Lista em `docs/LISTA.md`.
- **Plano:** `motor/plano.py`, com 238 planos sobre 209 frases e 13,9 cortes por minuto. Todas as regras acharam a frase delas.
- **Capa:** no modelo do JFK. Koch à direita, em preto e branco, e o recorte do artigo de Stoll com "nuclear, sdi, kh-11, norad" grifado. J1 diz "CAÇAVA OS ILLUMINATI"; J2, "MORREU NO DIA 23".
- **Publicação:** título "O Hacker Que Caçava os Illuminati Foi Encontrado Queimado numa Floresta", descrição, fontes e tags. Os tempos dos capítulos são provisórios.

## Obstáculos

- **Erro 429 do Wikimedia:** a API recusava pedidos por excesso. Resolvi com uma só consulta `prop=pageimages` na Wikipedia, que traz a imagem principal de 44 páginas de uma vez, e uma consulta `imageinfo` com `extmetadata` no Commons, que traz a licença e a miniatura de 20 arquivos de uma vez. O download de cada miniatura continuou lento, com novas tentativas.
- **Título no motor:** o `TITULO` precisa ser um documento (`doc`), não um filme; com filme o render quebrava com `KeyError: 'film'`.
- **Fotos que ficaram de fora:** a de Jülich (o arquivo veio cortado) e a de Wau Holland (200 px). A capa da Spiegel e a foto de Robert Shea também ficaram de fora, porque a licença é duvidosa.

## Próximo passo

O dono manda o áudio do DarkPlanner. Aí entram a voz original sem tratamento, o render final, a revisão do vídeo inteiro e os tempos dos capítulos.

## Revisão do ensaio

Assisti a uma folha de quadros do vídeo inteiro e corrigi três coisas:

- O filme *Vision in the Forest* (1957) mostrava a cartela "A Public Service Program" e uma família de camisa xadrez. Sobrou dele só uma cena de mata sem pessoas (136 s). As outras cenas de floresta vêm do *Redwood Saga*.
- Cinco cenas do filme de 1970 e uma do Muro (151 s) caíam em tela preta. Troquei pelas máquinas de dados, depois de medir o brilho de cada cena.
- Medi o brilho de todos os planos. Nenhum ficou preto; os mais escuros são os de floresta com o tom vermelho do capítulo.

## Capa refeita por referência

O dono achou ruins as capas J1 e J2 e pediu referências. Eu tinha pulado a etapa 1 de `06-metodo/capa.md`, que manda pesquisar as capas que funcionam no tema antes de criar.

Busquei as capas do caso no YouTube. As mais vistas são a de 1,69 mi, a de 522 mil e a de 356 mil, e todas repetem o rosto no centro, a pirâmide com o olho e a floresta. A análise está em `03-referencias/analises/2026-12-10-capas-karl-koch.md`.

Refiz a capa no padrão "rosto no centro" (`capa_rosto.py`). A R1 tem o texto "O QUE ELE SABIA?"; a R2 é a mesma sem texto, com o artigo de Stoll grifado.

**Lição:** mesmo com um modelo de capa pedido antes (o do JFK), cada tema novo começa pela pesquisa de capas dele.

## Parte 2b não passava no DarkPlanner

O dono avisou que a 2b "não tá indo". Como a parte 1, com 7,9 mil caracteres, passou, a suspeita é o filtro de conteúdo: a 2b concentra a descrição da morte. Suavizei 13 frases sem mudar os fatos, tirei o apóstrofo e dividi em 2b1 e 2b2. O plano e o ensaio foram atualizados; todas as regras continuam achando a frase delas.

**Lição:** no DarkPlanner, descrever morte e fogo com termos diretos ("carbonizado", "ateou fogo ao próprio corpo") pode travar. Escrever já pensando nisso.

## Vídeo final

- **Parte 1:** o dono reclamou que a voz parava toda hora. A parte 1 saiu no modo `--leve` (só 4 pausas, entre capítulos) e o áudio veio limpo.
- **Montagem:** juntei 1 + 2a + 2b e alinhei com `--original`. Cuidado: o alinhador abre 3,5 s para a cartela de título, então a voz do vídeo precisa ser a versão alinhada (mesmo nível da crua), não a junção direta.
- **Resultado:** `render/karl-koch.mp4`, 14:10, com 226 planos. Conferi a folha de quadros, o brilho de cada plano (nenhum escuro) e a sincronia em 4 pontos, com a fala ouvida batendo com a legenda. Os capítulos da descrição foram atualizados.

## Título novo e niche finder de espionagem

- **Título:** o anterior era quase igual ao do concorrente de 1,8 mi. O novo é "O Hacker Obcecado pelo Número 23 Sumiu no Dia 23". Corrigi uma opção antiga que dizia "morreu no dia 23"; ele sumiu nesse dia, e a data da morte não foi provada.
- **Niche finder:** 20 termos de hackers, espionagem, KGB, CIA e mortes misteriosas. Foram 279 canais conferidos e 24 novos passaram no filtro. Sugeri 5 temas, com o "The Thing" (a embaixada que era um microfone) em primeiro. Análise em `03-referencias/analises/2026-12-10-niche-finder-espionagem-temas.md`.
- **Detalhe técnico:** `pgrep -f` com caminho relativo não acha o processo iniciado com outro caminho; esperar pelo PID.
