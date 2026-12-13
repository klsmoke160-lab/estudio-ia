# A Klan e a isca para Martin Luther King (Natchez, 1966)

> Data: 2026-12-13 · Tipo: projeto · Status: roteiro pronto, esperando a narração do dono

**Resumo:** documentário do Rasura sobre o assassinato de Ben Chester White por três homens da Ku Klux Klan, em junho de 1966, com o plano de atrair Martin Luther King a Natchez. O fio do vídeo é a decisão do tribunal federal de 2004: o crime, a absolvição de 1967 mesmo com confissão ao FBI, o prazo perdido de 1970 e a floresta federal que reabriu o caso em 2000. Tema escolhido pelo dono na segunda lista do niche finder de crimes históricos.

Pesquisa: [03-referencias/analises/2026-12-13-klan-armadilha-king.md](../../03-referencias/analises/2026-12-13-klan-armadilha-king.md).

## Critério de pronto

O mesmo do Dyatlov e do Alcatraz:

- **Formato:** 16:9, 1920×1080, cerca de 13 min (1.900 palavras, 14 capítulos).
- **Motor:** `scripts/video/doc_motor.py`.
- **Narração:** gravada pelo dono no DarkPlanner, em 3 partes, sem tratamento (`voz_original=True`), modo `--leve`.
- **Capa:** pesquisa de referências primeiro (`06-metodo/capa.md`), no estilo minimalista do Dyatlov.
- **Título:** `06-metodo/titulos.md`.

## Checklist

- [x] 1. Ideia e critério de pronto
- [x] 2. Roteiro (`roteiro-completo.txt`) e partes do DarkPlanner: `-parte1.txt` (Abertura a Os três homens, 3,1 mil caracteres), `-parte2.txt` (A ponte a O que Avants disse ao FBI, 3,7 mil) e `-parte3.txt` (O processo do filho ao Fecho, 4,3 mil)
- [ ] 3. Narração do dono
- [ ] 4. Documentos e fotos com licença (`docs/LISTA.md`)
- [ ] 5. Capa, título e descrição
- [ ] 6. Montagem, som e revisão

## Gancho (regra em `06-metodo/ganchos.md`)

1. **A isca (escolhido):** "Três homens da Ku Klux Klan decidem matar um homem negro de sessenta e sete anos. Ele não era líder de nada… Ele foi escolhido justamente por isso." É o que o título promete (o plano contra King), está na confissão de Jones lida ao júri e na frase do promotor, e abre as três promessas: como foi o crime, por que a justiça soltou os três, e o detalhe de mapa.
2. **A confissão e a absolvição:** "Em março de 1967, um homem contou a dois agentes do FBI que tinha atirado num homem negro. Nove meses depois, um júri do Mississippi o absolveu." Virou o capítulo "O que Avants disse ao FBI".
3. **O mapa:** "O que reabriu o caso depois de trinta e três anos não foi uma prova nova. Foi o lugar: uma ponte dentro de uma floresta federal." Virou o capítulo "A floresta" e o fecho.

**Primeiro quadro:** foto real de Natchez ou da Marcha de Meredith em junho de 1966, depois a p. 1 da decisão de 2004 ("UNITED STATES OF AMERICA versus ERNEST HENRY AVANTS"). Na frase da isca, o letreiro com a confissão de Jones lida em 2003.

## Título

1. A Armadilha da Ku Klux Klan Para Atrair Martin Luther King (57, verdade oculta) **← principal**
2. Eles Mataram um Inocente Para Atrair Martin Luther King (54) **← teste**
3. Ele Confessou ao FBI e Foi Absolvido: Mississippi, 1966 (54, contraste) **← teste**
4. O Plano da Klan Contra Martin Luther King Que Ninguém Conta (57, lacuna)
5. Ku Klux Klan: A Isca Para Martin Luther King (44)
6. 1966: O Crime da Klan Que Ficou 37 Anos Sem Condenação (54, número)
7. Por Que a Klan Matou Ben Chester White? (40, pergunta)
8. A Ponte Que Condenou a Ku Klux Klan 37 Anos Depois (50)
9. O Que a Klan Queria Com Martin Luther King em Natchez? (54, pergunta)
10. 3 Homens da Klan, 1 Isca e Martin Luther King (45, número)

A capa não repete o título: com o 1, a capa mostra King real e a palavra "ISCA", ou a ponte e "ISCA PARA KING". A capa definitiva sai da pesquisa de referências.

## Cuidados

- O insulto racial da declaração de Avants não é dito nem mostrado: cobrir a palavra na página do tribunal.
- "Matar King" só como alegação de autores; o que está nos documentos é a isca.
- Nada de imagem de violência ou do corpo. Sem foto de Ben Chester White sem licença conferida.
- DarkPlanner já recusou texto com palavras de morte (Karl Koch). Aqui o crime é contado pelo documento, sem detalhe a mais; se recusar, suavizar só a frase que travou.
- Nomes em inglês: o `motor/darkplanner.py` troca a grafia só na voz (Natchez → Nétchez, White → Uáit, Fuller → Fúler, Avants → Évants, Jones → Djôuns, Homochitto → Rômotchito e outros). A legenda usa o nome certo.

## Quando a narração chegar

1. Salvar as partes em `narracao/`.
2. Conferir por transcrição se não faltou frase.
3. Juntar com 1,5 s de silêncio no começo e entre as partes, `scripts/som/tratar_narracao.py <proj> <audio> --original`, e usar a `narracao_tratada.wav` como `voz_original.wav`.
4. Imagens, `motor/plano.py`, `doc_motor.py`, capa e publicação.
