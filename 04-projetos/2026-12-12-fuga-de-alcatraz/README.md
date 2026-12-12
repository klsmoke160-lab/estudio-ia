# Fuga de Alcatraz: o que o mar devolveu

> Data: 2026-12-12 · Tipo: projeto · Status: roteiro pronto, esperando a narração do dono

**Resumo:** documentário longo do Rasura sobre a fuga de Frank Morris e dos irmãos Anglin de Alcatraz, em junho de 1962. O fio do vídeo são os arquivos do FBI: o que o mar devolveu nos primeiros dias, a frase do diretor das prisões no quarto dia ("devem ter se afogado") e por que essa conclusão nunca fechou o caso. Tema escolhido por mim a pedido do dono ("vou deixar você escolher"), o recomendado da lista do niche finder (First Humans, 1,9 mi de views, 12× a mediana).

Pesquisa: [03-referencias/analises/2026-12-12-fuga-de-alcatraz.md](../../03-referencias/analises/2026-12-12-fuga-de-alcatraz.md).

## Critério de pronto

O mesmo do Karl Koch e do Dyatlov:

- **Formato:** 16:9, 1920×1080, cerca de 15 min (roteiro com 2.300 palavras e 13 capítulos).
- **Motor:** `scripts/video/doc_motor.py`.
- **Narração:** gravada pelo dono no DarkPlanner, em 3 partes, sem tratamento (`voz_original=True`), modo `--leve`.
- **Capa:** pesquisa de referências primeiro (`06-metodo/capa.md`), no estilo minimalista que o dono escolheu no Dyatlov (uma foto real, um círculo, duas palavras).
- **Título:** `06-metodo/titulos.md` (10 opções, 3 para o teste).

## Checklist

- [x] 1. Ideia e critério de pronto
- [x] 2. Roteiro (`roteiro-completo.txt`) e versões para o DarkPlanner: `roteiro-darkplanner-parte1.txt` (Abertura a Os buracos, 3,7 mil caracteres), `-parte2.txt` (A oficina no telhado a O que o mar devolveu, 4,5 mil) e `-parte3.txt` (O quarto dia ao Fecho, 4,9 mil)
- [ ] 3. Narração do dono
- [ ] 4. Documentos e fotos com licença (`docs/LISTA.md`)
- [ ] 5. Capa, título e descrição (`publicacao-youtube.md`)
- [ ] 6. Montagem (`motor/plano.py`), som e revisão quadro a quadro

## Gancho (regra em `06-metodo/ganchos.md`)

1. **A cabeça que caiu (escolhido):** "Sete e quinze da manhã… O guarda enfia a mão entre as grades e empurra a cabeça dele. A cabeça rola da cama e bate no chão. O nariz quebra. Era uma cabeça falsa." Escolhido porque a foto existe e está no arquivo do FBI (perfil da cabeça de Morris, com a legenda do nariz quebrado), e porque abre as três promessas que o vídeo cumpre: o que o mar devolveu, o que os agentes escreveram, por que a conclusão não fechou o caso.
2. **O quarto dia:** "Quatro dias depois da fuga, sem corpo, sem roupa, sem balsa, o diretor das prisões disse a um jornal que eles devem ter se afogado." Virou o capítulo "O quarto dia".
3. **O corpo de calça branca:** "Um mês depois, um navio norueguês viu um corpo boiando no mar, a trinta quilômetros da Golden Gate. E seguiu viagem." Virou o capítulo "O corpo de calça branca".

**Primeiro quadro:** a foto do FBI da cabeça falsa de perfil (parte 17, p. 34), de perto; na frase "o nariz quebra", a câmera vai até o nariz. Na frase "nenhum sinal… nem no continente, nem na água", a linha "no trace of them has been found on the mainland or in the water" do memorando de 12/06 (parte 1, p. 2) ganha o marca-texto.

## Título (fórmulas de `06-metodo/titulos.md`)

1. Fuga de Alcatraz: O Que o FBI Achou no Mar (41, lacuna) **← principal**
2. Alcatraz 1962: Por Que o FBI Disse Que Eles Se Afogaram? (54, pergunta) **← teste**
3. Os 3 Presos Que Sumiram de Alcatraz e Nunca Foram Achados (55, número) **← teste**
4. Fuga de Alcatraz: O Que os Arquivos do FBI Contam (47, verdade oculta)
5. Eles Fugiram de Alcatraz. O Mar Devolveu Só Isso (47, contraste)
6. A Cabeça de Cimento Que Enganou Alcatraz (39)
7. Fuga de Alcatraz: O Corpo Que Ninguém Recolheu (44, lacuna)
8. 3 Presos, 1 Balsa de Capa de Chuva e Nenhum Corpo (49, número)
9. O Que Realmente Aconteceu Com os Fugitivos de Alcatraz (52, verdade oculta)
10. Afogados ou Livres? O Caso Que o FBI Não Fechou (47, pergunta)

A capa não repete o título: com o 1, a capa mostra a cabeça falsa de cimento e duas palavras, por exemplo "AFOGADOS?" com o círculo no rosto. A capa definitiva sai da pesquisa de referências.

## Cuidados

- Nada de "eles sobreviveram" ou "eles morreram": o vídeo mostra as provas dos dois lados, com a frase do próprio FBI ("likewise").
- O corpo do Norefjell entra sem identificação: ninguém sabe quem era.
- Foto do Brasil e carta de 2013 entram como disputadas, com quem as contesta.
- Não dizer o estado atual do caso no US Marshals (a Wikipedia fala em lista "até setembro de 2026", sem confirmação depois).
- Imagens: só reais. Arquivo do FBI (domínio público), fotos do governo dos EUA (NPS, Bureau of Prisons, FBI), Commons com licença conferida. Nada do filme de 1979 (tem dono).
- Nomes em inglês: o `motor/darkplanner.py` troca a grafia só na voz (Anglin → Ênglin, Clarence → Clérens, Morris → Mórris, West → Uést, John → Djón, Golden Gate → Gôlden Gueit, Cronkhite → Crônkait, Norefjell → Nórefiel, Popular Mechanics, Chronicle, Marshals, Clint Eastwood). A legenda usa o nome certo.

## Quando a narração chegar

1. Salvar as partes em `narracao/` (`darkplanner-parte1.mp3`, `-parte2.mp3`, `-parte3.mp3`) ou o áudio único.
2. Conferir por transcrição se não faltou frase.
3. Juntar com 1,5 s de silêncio no começo e entre as partes, alinhar com `scripts/som/tratar_narracao.py <proj> <audio> --original` e usar a `narracao_tratada.wav` como `voz_original.wav`.
4. Imagens (páginas do FBI marcadas na análise), `motor/plano.py`, `doc_motor.py` (edl, render, juntar, som, final), capa e publicação.
