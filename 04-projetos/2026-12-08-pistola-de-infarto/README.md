# A pistola de infarto da CIA

> Data: 2026-12-08 · Tipo: projeto · Status: roteiro pronto; aguardando a narração do dono no DarkPlanner

**Resumo:** documentário longo do Rasura sobre a pistola de dardos que a CIA mostrou no Senado americano em 16/09/1975 (Comitê Church), o veneno guardado contra a ordem de Nixon e as mortes que a internet atribuiu à arma, incluindo as suspeitas sobre JK, Jango e Lacerda (Frente Ampla), Neruda e Frei Montalva. O roteiro tem 3.820 palavras e 13 capítulos, cerca de 23 min na voz do DarkPlanner. Regra do vídeo: separar o que os documentos provam do que é lenda.

Pesquisa: [03-referencias/analises/2026-12-08-pistola-de-infarto-cia.md](../../03-referencias/analises/2026-12-08-pistola-de-infarto-cia.md) e [2026-12-08-outras-vitimas-envenenamento.md](../../03-referencias/analises/2026-12-08-outras-vitimas-envenenamento.md). Notas completas em `research_notes/Pistola de infarto da CIA/`.

## Critério de pronto

Mesmo do Challenger (o dono pediu "faz o vídeo" e foi dormir; segui o critério do projeto anterior):

- **Formato:** 16:9, 1920×1080, cerca de 23 min, YouTube do Rasura.
- **Motor:** `scripts/video/doc_motor.py`.
- **Narração:** o dono, no DarkPlanner, em duas partes (`roteiro-darkplanner-pausas-parte1.txt` e `-parte2.txt`, cada uma abaixo de 19 mil caracteres, porque o DarkPlanner corta em cerca de 20 mil).
- **Pronto quando:** o vídeo estiver montado com a narração do dono, conferido do começo ao fim, com capa no padrão do rosto no centro, título e descrição.

## Checklist

- [x] 1. Ideia e critério de pronto
- [x] 2. Roteiro (`roteiro-completo.txt`) e versões para o DarkPlanner
- [x] 3. Narração (dono, DarkPlanner, 2 partes; a 1ª cortou no Neruda, emenda em 18:55,6; tratada: 23:31)
- [x] 4. Aprovação do áudio (dono mandou os dois áudios e disse "Continua")
- [x] 5. Documentos, fotos e filmes com licença (`docs/LISTA.md`)
- [x] 6. Capa por referência (`render/capa-P1.jpg`)
- [x] 7. Trilha e sound design
- [x] 8. Montagem (`render/pistola-de-infarto-v2.mp4`)
- [ ] 9. Revisão e entrega
- [x] 10. Aprendizados registrados

## Gancho (regra em `06-metodo/ganchos.md`)

1. **A arma na mesa do Senado (escolhido):** "Dezesseis de setembro de mil novecentos e setenta e cinco. Numa sala do Senado americano, o diretor da CIA colocou uma pistola em cima da mesa." Termina com o diálogo da p. 17: "instrumento de assassinato" / "é uma arma, uma arma muito séria". Primeiro quadro: a p. 17 da transcrição com "works by electricity" grifado.
2. **Onze gramas:** "Onze gramas de veneno. O suficiente, segundo a estimativa apresentada ao Senado, para matar cinquenta e cinco mil pessoas. A CIA guardou isso escondido do próprio presidente por cinco anos." Virou o capítulo "O cofre".
3. **Três em nove meses:** "Em nove meses, entre 1976 e 1977, morreram os três líderes da Frente Ampla, a única frente que uniu a oposição contra a ditadura." Virou o capítulo "O Brasil de 1976" e entra como promessa na abertura.

O 1 ganhou porque é cena, é verificável palavra por palavra (Vol. 1, p. 17) e já entrega a promessa da lenda (matar sem aparecer na autópsia). O vídeo cumpre: mostra a arma, o veneno, quem a fez, se foi usada, por que "infarto" e onde cada suspeita para.

## Cuidados (não negociáveis)

- **"Pistola de infarto" não está no registro.** O vídeo diz isso. A saxitoxina mata por paralisia respiratória.
- **Não afirmar uso da arma.** Colby: "no record of any actual use" (p. 19); Livro I: "no evidence" (p. 361–362).
- **Data da pistola na mesa: 16/09/1975** (Helms, no dia 17, diz "yesterday", p. 101). Legendas da AP que dizem 17/09 estão erradas.
- **Foto da AP de Church com a pistola: copyright, não usar.**
- **Mary Embree:** sempre "segundo ela, num documentário de 1998". Sem prova documental.
- **Bob Marley:** falso (rastreado até site de notícias falsas).
- **JK:** CNV (2014) disse acidente; CEMDP (29/05/2026) concluiu morte pela ditadura. Não é sentença judicial. Não envolve veneno.
- **Jango:** laudo de 2014 "compatível com morte natural" e não permite negar envenenamento. Suspeito apontado: Operação Condor (troca de remédios), não a CIA.
- **Lacerda:** nenhuma comissão concluiu nada. Só suspeita da família.
- **Frei Montalva:** a condenação de 2019 foi derrubada (2021) e a absolvição confirmada pela Suprema Corte (08/2023).
- **Neruda:** caso aberto, sem sentença.

## Arquivos

- `roteiro-completo.txt`: com `# CAPÍTULO`, base do `tratar_narracao.py`.
- `roteiro-darkplanner.txt`: texto corrido.
- `roteiro-darkplanner-pausas-parte1.txt` (abertura até "Foi usada?") e `-parte2.txt` (de "Por que infarto" ao fim): com `<break time="…"/>`, 0,5 s entre frases, 0,8 s depois de frases curtas, 1,2 s nos quatro momentos de impacto e 1,5 s entre capítulos.
- Material fora do git: `/home/user/mk/pist/` (PDF do Vol. 1, páginas a 200 dpi, `bbox.html`, fotos).
