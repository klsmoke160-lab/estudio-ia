# Vídeo novo: o que a NASA escreveu sobre a cabine do Challenger

> Data: 2026-12-07 · Tipo: anotação · Status: roteiro, capas e descrição prontos; falta a narração do dono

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
- Próximo passo: o dono grava no DarkPlanner. Depois vêm `tratar_narracao.py`, os filmes, o `plano.py` e o `doc_motor`.
