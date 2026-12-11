# Passo Dyatlov: a "força da natureza" de 1959

> Data: 2026-12-11 · Tipo: projeto · Status: vídeo montado, pronto para revisão do dono

**Resumo:** documentário longo do Rasura sobre os nove esquiadores que morreram nos Urais em fevereiro de 1959. O fio do vídeo é a decisão soviética que encerrou o caso (28/05/1959): o que ela diz, o que deixou de fora e o que a reabertura de 2019–2020 e o estudo de 2021 explicaram. Tema escolhido pelo dono na segunda lista do niche finder de desaparecimentos.

Pesquisa: [03-referencias/analises/2026-12-11-passo-dyatlov.md](../../03-referencias/analises/2026-12-11-passo-dyatlov.md).

## Critério de pronto

É o mesmo do Karl Koch:

- **Formato:** 16:9, 1920×1080, cerca de 15 min (roteiro com 2.300 palavras e 12 capítulos).
- **Motor:** `scripts/video/doc_motor.py`.
- **Narração:** gravada pelo dono no DarkPlanner, em 3 partes, sem tratamento (`voz_original=True`), com pausa só entre capítulos (modo `--leve`, pedido do dono em 10/12).
- **Capa:** pesquisa de referências primeiro (`06-metodo/capa.md`) e teste das 5 perguntas da aula de thumbnail.
- **Título:** `06-metodo/titulos.md` (10 opções, 3 para o teste).

## Checklist

- [x] 1. Ideia e critério de pronto
- [x] 2. Roteiro (`roteiro-completo.txt`) e versões para o DarkPlanner: `roteiro-darkplanner-parte1.txt` (Abertura a A barraca, 4,6 mil caracteres), `-parte2.txt` (O cedro a O que o documento não diz, 4,6 mil) e `-parte3.txt` (As explicações ao fim, 4,1 mil)
- [x] 3. Narração: o dono mandou um áudio único do DarkPlanner (804,6 s); a transcrição bate 92% com o roteiro, e as diferenças são só número escrito por extenso e grafia de nome. Tratada com `tratar_narracao.py --original`.
- [x] 4. Documentos, fotos e mapas com licença (`docs/LISTA.md`). As frases citadas foram marcadas na folha original por OCR em russo (`02-ferramentas/tesseract-ocr.md`).
- [x] 5. Capa por referência (`capa/capa-A.jpg` principal, `capa-B.jpg` teste; análise em `03-referencias/analises/2026-12-11-capas-passo-dyatlov.md`), título e descrição (`publicacao-youtube.md`)
- [x] 6. Montagem (`motor/plano.py`, 206 planos), som e revisão quadro a quadro: `render/passo-dyatlov.mp4` (13 min 32 s) e `render/passo-dyatlov-envio.mp4`

## Decisões da montagem

- **Cor dos filmes:** o tom forte de cada capítulo (vermelho, azul…) transformava a neve numa mancha de cor só. Os filmes vão em preto e branco frio (`GRADE` no plano). Os documentos mantêm o papel amarelado.
- **Lista dos dez nomes** no capítulo "Dez esquiadores", que cresce conforme a narração. Sem rótulos de data nesse trecho, porque sobrepunham a lista.
- **Volume:** voz original sem ganho, como o dono pede (−21,5 LUFS, igual ao Karl Koch).
- Sem fotos dos corpos e sem fotos do grupo (licença não conferida). Filmes do Exército dos EUA, ilustrativos, com aviso na abertura.

## Gancho (regra em `06-metodo/ganchos.md`)

1. **O documento (escolhido):** "Vinte e oito de maio de 1959. Um promotor assina um documento de quatro páginas…" e a frase da "força da natureza que eles não tinham condições de vencer". Escolhido porque é o próprio documento, real e na tela, e já carrega as três promessas que o vídeo cumpre: ler o documento, mostrar o que ficou de fora e o que a ciência achou.
2. **A barraca cortada:** "Eles não saíram pela porta. Abriram a parede da barraca com faca e saíram para a neve a trinta graus abaixo de zero." Virou o capítulo "A barraca".
3. **O único que voltou:** "Dez esquiadores saíram. Um voltou no começo da trilha, com dor no joelho. Foi o único que sobreviveu." Virou o fim de "Dez esquiadores" e o fecho, com a pergunta de Yudin.

**Primeiro quadro:** a folha 384 do processo, de perto, com o carimbo e a data "28 мая 1959"; a câmera desce até a assinatura de Ivanov. Na frase da "força da natureza", a linha "стихийная сила" ganha o marca-texto.

## Título (fórmulas de `06-metodo/titulos.md`)

1. Passo Dyatlov: Por Que Eles Cortaram a Própria Barraca? (55, pergunta) **← principal**
2. Passo Dyatlov: O Que o Documento de 1959 Não Contou (50, lacuna) **← teste**
3. A "Força da Natureza" Que Matou 9 Esquiadores em 1959 (53, verdade oculta) **← teste**
4. O Que Realmente Aconteceu no Passo Dyatlov (41, verdade oculta)
5. O Documento Soviético Que Fechou o Caso Dyatlov (47)
6. Nove Mortos, Nenhum Culpado: O Caso Dyatlov (43, contraste)
7. Eles Fugiram da Barraca Sem Sapatos a 30 Graus Negativos (56)
8. Passo Dyatlov: O Detalhe Que o Promotor Deixou de Fora (54, lacuna)
9. 9 Esquiadores, 1 Barraca Cortada e uma Força Sem Nome (52, número)
10. A Explicação Científica Para o Passo Dyatlov (44)

A capa não repete o título: com o 1, a capa mostra a barraca real de 26/02/1959 e a pergunta curta, por exemplo "POR DENTRO?" com seta para o corte. A capa definitiva sai da pesquisa de referências.

## Cuidados

- Nada de "foram assassinados". O documento diz que não havia outras pessoas; as teorias entram como hipóteses, com o que as derruba.
- Bolas de fogo só como relato, com a explicação dos mísseis R-7. Radiação sem números.
- Os ferimentos do rosto entram uma vez, sem detalhe a mais, com a explicação do legista.
- O DarkPlanner recusou a parte 2b do Karl Koch por palavras de morte e fogo. Aqui o texto evita "cadáver" e descrições longas; se recusar, suavizar só a frase que travou.
- Nomes difíceis: o `motor/darkplanner.py` troca a grafia só no texto da voz (Thibeaux-Brignolle → Tibô-Brinhól, Gaume → Gôme, Kolmogorova → Kolmogórova, o nome da revista em inglês). A legenda usa o nome certo.
- Nenhuma imagem de IA. Fotos do processo e do grupo: domínio público no Commons; mapas: CC BY-SA, com crédito.

## Quando a narração chegar

1. Salvar as partes em `narracao/` (`darkplanner-parte1.mp3`, `-parte2.mp3`, `-parte3.mp3`).
2. Conferir por transcrição se não faltou frase.
3. Juntar com 1,5 s de silêncio no começo e entre as partes, alinhar com `scripts/som/tratar_narracao.py <proj> <audio> --original` e usar a `narracao_tratada.wav` como `voz_original.wav`.
4. Imagens, `motor/plano.py`, `doc_motor.py` (edl, render, juntar, som, final), capa e publicação.
