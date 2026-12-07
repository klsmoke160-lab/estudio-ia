# Vídeo novo: o que a NASA escreveu sobre a cabine do Challenger

> Data: 2026-12-07 · Tipo: anotação · Status: v1 montada; aguardando o dono assistir

**Resumo:** o dono pediu um vídeo sobre o Challenger, pauta achada pelo niche finder (um vídeo sobre a cabine com 2,2 mi de views). A pesquisa usou só documentos da NASA e da Comissão Rogers. O roteiro tem 3.556 palavras em 12 capítulos, cerca de 20 min no DarkPlanner, e já há as duas capas no padrão Mistère.

## O que foi feito

- **Pesquisa:** `03-referencias/analises/2026-12-07-challenger-cabine.md`, com a carta de Kerwin, a fita da cabine, o comunicado 86-100 e o relatório Rogers. Traz também a lista do que não usar.
- **Projeto:** `04-projetos/2026-12-07-challenger-cabine/`, com o README (3 ganchos), `roteiro-completo.txt`, `roteiro-darkplanner.txt` e `roteiro-darkplanner-pausas.txt`.
- **Capas:** `render/capa-M1.jpg` ("ELE / AVISOU", com o memorando de Boisjoly grifado) e `render/capa-M2.jpg` ("2 MIN / 45 S"). As duas foram feitas com `capa_mistere.py` sobre o retrato oficial S85-44253.
- **Publicação:** título, descrição e fontes em `publicacao-youtube.md`. A origem e a licença de cada imagem estão em `docs/LISTA.md`.

## Decisões

- Os interruptores do piloto e a válvula atrás do assento entram como relato de Mike Mullane, e não como dado da NASA.
- A transcrição "completa", com gritos, é falsa (Weekly World News, 1991). Ela só aparece para ser desmentida.
- Nada de imagem de restos humanos. A carta de Kerwin e a fita só existem como texto no site da NASA, então entram como citação na tela, e não como uma página simulada.

## Para a próxima vez

- O Wikimedia devolveu 429 (limite de pedidos). O acervo `images-api.nasa.gov` funcionou bem e é domínio público.
- O PDF do relatório Rogers está no archive.org, `reporttopreside00unit`. O memorando de Boisjoly fica na p. 261, "flawed" na p. 94 e "engineering hat" nas p. 105–106.
- **O DarkPlanner corta o texto em cerca de 20 mil caracteres, sem avisar.** A narração do Challenger parou no meio da frase "Neil Armstrong, o primeiro..." (18:15). Roteiro com mais de 19 mil caracteres (contando as tags de pausa): mandar em duas partes, com o corte numa troca de parágrafo. A parte 2 está em `roteiro-darkplanner-pausas-parte2.txt`.
- A montagem já está pronta para a narração: `motor/plano.py` (filme de documentação da NASA para a Comissão Rogers, páginas do relatório, capturas do nasa.gov com as caixas medidas no navegador e 17 fotos da NASA).
- **Montagem v1:** `render/challenger-cabine-v1.mp4` (1080p, 22:39, -16,1 LUFS, pico -0,9) e `-720p.mp4`. São 323 planos, e o render levou uns 45 min.
- **Filme colorido e o tom do capítulo:** o tom "vermelho" estourou o céu azul do filme da NASA, que virou mancha vermelha. O motor ganhou `ESTILO["grade_filme"]`, com cor natural levemente tratada. Conferir os 4 primeiros planos de filme antes do render inteiro.
- **A trilha usa o nome do capítulo na tela:** em `ESTILO["trilha"]`, o capítulo é escrito como em `NOMES_CAP` ("O AVISO DE 1985"), e não como no roteiro.
- **Disco:** o 1080p tem cerca de 740 MB. Apaguei os trechos do JFK, os do Challenger e `mix.wav` depois de usados; todos podem ser refeitos. Depois vêm `tratar_narracao.py`, os filmes, o `plano.py` e o `doc_motor`.
- **Capas refeitas pelas referências:** as M1/M2 (duotom, tripulação inteira) não seguiam as capas mais vistas do Mistère. O padrão certo é um rosto só, grande e em cor natural, com polaroides nos lados (`03-referencias/analises/2026-12-07-capas-mistere-rosto.md`). Novo script `scripts/video/capa_rosto.py` e ferramenta nova `rembg` (`02-ferramentas/rembg.md`). Principal `capa-R1` (McAuliffe, sem texto), teste `capa-R2` (Smith, "A QUEDA / DUROU 2:45").
- **Capa R3 com o logo da NASA (pedido do dono):** `capa_rosto.py` ganhou a chave `simbolos` (logo ou emblema com sombra e giro; `tira_branco` apaga o fundo branco). O emblema da missão veio da NASA (S85-46260); o Wikimedia deu 429 para o PNG, mas entregou o SVG do logo. `cairosvg` instalado por pip para virar PNG.
- **Capa R5 (Truly de traje amarelo):** o dono apontou a foto do Richard Truly de traje pressurizado amarelo, e ela virou a capa com o logo da NASA e o emblema da missão. Também saiu a R4 (McAuliffe de capacete). O recorte do McNair tinha um buraco no peito (o rembg apagou o crachá vermelho); consertado com `binary_fill_holes` do scipy. Para os próximos recortes: sempre preencher os buracos. A foto S86-25183, que está no vídeo, é de fotógrafo do New York Times: conferir o crédito na descrição da NASA antes de usar.
