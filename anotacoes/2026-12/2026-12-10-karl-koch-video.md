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
