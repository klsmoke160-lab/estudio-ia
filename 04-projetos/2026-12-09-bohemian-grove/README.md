# Bohemian Grove: a floresta, a coruja e a teoria

> Data: 2026-12-09 · Tipo: projeto · Status: pronto para publicar

**Resumo:** documentário longo do Rasura sobre o Bohemian Grove, o acampamento de verão só para homens do Bohemian Club, frequentado por presidentes americanos, e a teoria de que ali acontecem rituais de sacrifício e decisões secretas. O roteiro tem cerca de 2.700 palavras e 13 capítulos (cerca de 17 min). Regra do vídeo: separar o que os documentos provam do que é lenda.

Pesquisa: [03-referencias/analises/2026-12-09-bohemian-grove.md](../../03-referencias/analises/2026-12-09-bohemian-grove.md).

## Critério de pronto

É o mesmo da pistola de infarto:

- **Formato:** 16:9, 1920×1080, cerca de 17 min, para o YouTube do Rasura.
- **Motor:** `scripts/video/doc_motor.py`.
- **Narração:** gravada pelo dono no DarkPlanner, em 2 partes (abaixo de 19 mil caracteres cada).
- **Capa:** caminho do Mistère, com uma pessoa ou objeto real no centro e montagem feita à mão.

## Checklist

- [x] 1. Ideia e critério de pronto
- [x] 2. Roteiro (`roteiro-completo.txt`) e versões para o DarkPlanner
- [x] 3. Narração (dono, DarkPlanner, 2 partes completas: 8:05 + 9:01; tratada: 17:19, 92% das palavras reconhecidas; o resto é número escrito por extenso)
- [x] 4. Aprovação do áudio (o dono achou o tratado pior: "usa o original mesmo"; vale o áudio do DarkPlanner sem filtro, `tratar_narracao.py --original`; depois pediu sem tratamento nenhum: `voz_original=True` no ESTILO usa `narracao/voz_original.wav`, as duas partes como vieram, e o `som` não mexe no volume nem passa limitador: −20,9 LUFS, pico −0,5 dB)
- [x] 5. Documentos, fotos e filmes com licença (`docs/LISTA.md`)
- [x] 6. Capa por referência (principal `render/capa-J1.jpg`, no modelo da capa do JFK, com a coruja sobre fundo preto; teste `capa-J2.jpg`)
- [x] 7. Trilha e sound design
- [x] 8. Montagem (`render/bohemian-grove.mp4`, 17:11, −16 LUFS; cópia de envio `bohemian-grove-envio.mp4`)
- [x] 9. Revisão e entrega
- [x] 10. Aprendizados registrados

## Gancho (regra em `06-metodo/ganchos.md`)

1. **A cerimônia (escolhido):** "Julho. Uma floresta de sequoias no norte da Califórnia. Já é noite… Um barco atravessa a água devagar. Dentro dele vai um corpo enrolado em pano… E o corpo é queimado." A virada vem em seguida: "Essa cena é real. Ela foi filmada com uma câmera escondida no ano dois mil." O vídeo cumpre a promessa ao mostrar o que é a figura (a "Dull Care"), quem filmou e o que é prova e o que é lenda.
2. **O discurso de Nixon:** "O discurso de que Richard Nixon mais se orgulhou na vida não saiu em nenhum jornal. Ele foi feito no meio de uma floresta, para uma plateia só de homens." Virou o capítulo "Os presidentes" e a conclusão.
3. **O homem armado:** "Em janeiro de dois mil e dois, um homem com máscara de caveira entrou armado numa floresta da Califórnia para queimar uma coruja de pedra. Ele tinha certeza de que ali se matavam crianças." Virou o capítulo "O homem que acreditou" e entra como promessa no fim da abertura.

O 1 ganhou porque é cena e tem imagem real do primeiro segundo (a filmagem de 2000 e a coruja). Também já entrega a promessa da lenda e permite a virada logo depois: "é real, foi filmada".

## Cuidados (não negociáveis)

- **O insulto do Nixon (fita de 1971) não é dito.** O texto diz "um insulto homofóbico".
- **1942:** o Grove recebeu "uma das reuniões de planejamento". O Projeto Manhattan já existia desde agosto de 1942.
- **Altura da coruja:** as fontes divergem (9 ou 12 m). O texto diz "mais de nove metros" e "entre nove e doze metros".
- **Bonacci e o caso Franklin:** é só alegação. O grande júri de 1990 a chamou de farsa, e a sentença de 1999 saiu à revelia e não trata do Grove.
- **Sacrifício e Moloch:** não há prova nenhuma. A coruja é o símbolo do clube desde 1872.
- **Filmagem de Alex Jones (2000):** o material tem dono. Usar só trechos curtos, como citação e crítica, com crédito, ou trocar por fotos de domínio público e de licença livre. Conferir na etapa 5.
- **Foto de 1967 (Nixon, Reagan, Seaborg):** conferir a licença antes de usar.

## Arquivos

- `roteiro-completo.txt`: com os cabeçalhos `# CAPÍTULO`, que servem de base para o `tratar_narracao.py`.
- `roteiro-darkplanner.txt`: o texto corrido.
- `roteiro-darkplanner-pausas-parte1.txt` (da abertura até "A bomba", cerca de 10,5 mil caracteres) e `-parte2.txt` (de "Os infiltrados" até o fim, cerca de 9,3 mil caracteres): as duas com as marcações `<break time="…"/>`.
  - As pausas são de 0,5 s entre frases e 0,8 s depois de frases curtas.
  - Há 1,2 s em quatro momentos de impacto e 1,5 s entre capítulos.
- `roteiro-darkplanner-pausas-completo.txt`: o texto inteiro, com cerca de 19,8 mil caracteres.
