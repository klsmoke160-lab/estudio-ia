# Challenger: o que a NASA escreveu sobre a cabine

> Data: 2026-12-07 · Tipo: projeto · Status: v1 montada (`render/challenger-cabine-v1.mp4`, 22:39, -16 LUFS); aguardando o dono assistir

**Resumo:** documentário longo do Rasura sobre a cabine do Challenger (28/01/1986). O roteiro tem 3.556 palavras e 12 capítulos, o que dá cerca de 20 min na voz do DarkPlanner. A base é a carta do Dr. Joseph Kerwin sobre a causa da morte, a fita da cabine e o relatório da Comissão Rogers. Achado central: três pacotes de ar foram acionados à mão depois da ruptura, e a cabine levou 2 min 45 s para cair, mas a NASA escreveu que a causa da morte "não pode ser determinada com certeza". A pauta veio do niche finder de 07/12 (um vídeo sobre a cabine com 2,2 mi de views).

Pesquisa completa, com citações e o que não usar: [03-referencias/analises/2026-12-07-challenger-cabine.md](../../03-referencias/analises/2026-12-07-challenger-cabine.md).

## Critério de pronto

- **Formato:** 16:9, 1920×1080, cerca de 20 min, para o YouTube do Rasura.
- **Motor:** `scripts/video/doc_motor.py`, como no JFK.
- **Narração:** feita pelo dono no DarkPlanner com `roteiro-darkplanner-pausas.txt`.
- **Pronto quando:** o vídeo estiver montado com a narração do dono e conferido do começo ao fim, com capa no padrão Mistère (principal e teste), título e descrição.

## Checklist

- [x] 1. Ideia e critério de pronto
- [x] 2. Roteiro (`roteiro-completo.txt`) e versões para o DarkPlanner
- [x] 3. Narração (dono, DarkPlanner, em duas partes: o DarkPlanner corta em cerca de 20 mil caracteres; juntas em `narracao/darkplanner-completo.mp3`, 22:20)
- [x] 4. Aprovação do áudio
- [x] 5. Documentos, fotos e filmagens com licença (`docs/LISTA.md`)
- [x] 6. Capa por referência (padrão Mistère, `scripts/video/capa_mistere.py`)
- [x] 7. Trilha e sound design
- [x] 8. Montagem (`motor/plano.py`: 323 planos, 219 de documento e foto e 104 de filme)
- [ ] 9. Revisão e entrega
- [ ] 10. Aprendizados registrados

## Gancho (regra em `06-metodo/ganchos.md`)

1. **2 min 45 s e os três pacotes de ar (escolhido):** "Dois minutos e quarenta e cinco segundos. Foi esse o tempo que a cabine do Challenger levou para cair no mar depois que a nave se partiu." A frase seguinte é a dos três pacotes de ar acionados à mão. Primeiro quadro: a carta de Kerwin com "about two minutes and forty-five seconds after breakup" grifado de amarelo.
2. **Os cintos:** "Um minuto e meio antes do lançamento, Judith Resnik perguntou: os cintos de vocês estão travados? O comandante respondeu que não ia travar o dele. No fundo do mar, todos os cintos estavam travados." Esse gancho entrou no capítulo dos pacotes de ar.
3. **O memorando:** "Seis meses antes do Challenger, um engenheiro escreveu que o resultado seria uma catástrofe da mais alta ordem: perda de vidas humanas." Virou o capítulo "O aviso de 1985".

O 1 ganhou porque é a pauta que performou no niche finder (o que aconteceu dentro da cabine), cabe numa frase e o número é da própria NASA. O vídeo cumpre a promessa: mostra a carta, a fita, o aviso, a noite anterior e onde a prova acaba.

## Estrutura (12 capítulos)

Abertura · Vinte e oito de janeiro · O que a TV não mostrou · A busca · A carta de Kerwin · Os três pacotes de ar · A transcrição falsa · O aviso de 1985 · A noite anterior · A comissão · O que ficou no fundo · O que dá para afirmar

## Cuidados

- O tema são mortes reais. Nada de imagem de restos humanos, nem de "reconstituição" dos gritos.
- A transcrição "completa", com gritos, é falsa (Weekly World News, 1991). O vídeo cita a falsa só para desmentir.
- Os interruptores do piloto e a válvula atrás do assento são relato de Mike Mullane ("Riding Rockets", 2006), e não da carta de Kerwin. O roteiro diz isso em voz alta.
- Não usar "obviously a major malfunction", nem a data exata da demonstração de Feynman (dizer só "fevereiro de 1986").
- A frase de Mulloy ("next April") vem com a ressalva dele de que foi tirada de contexto.

## Arquivos

- `roteiro-completo.txt`: com `# CAPÍTULO`, a base para tratar a narração (`scripts/som/tratar_narracao.py`).
- `roteiro-darkplanner.txt`: o texto corrido, sem títulos.
- `roteiro-darkplanner-pausas.txt`: com `<break time="…"/>`. Há 0,5 s entre frases, 0,8 s depois de frases curtas, 1,2 s nos três momentos de impacto e 1,5 s entre capítulos.
