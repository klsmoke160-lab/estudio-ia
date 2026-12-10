# Karl Koch: o hacker que caçava os Illuminati

> Data: 2026-12-09 · Tipo: projeto · Status: vídeo final pronto (14:10), aguardando aprovação do dono

**Resumo:** documentário longo do Rasura sobre Karl Koch, o hacker de Hannover que acreditava nos Illuminati, participou da venda de dados ao KGB, se entregou e foi achado carbonizado numa floresta em 1989. O roteiro tem cerca de 2.300 palavras e 11 capítulos (cerca de 15 min). Regra do vídeo: separar o que é documento do que é lenda. O tema saiu do niche finder de seitas de 09/12, escolhido pelo dono.

Pesquisa: [03-referencias/analises/2026-12-09-karl-koch.md](../../03-referencias/analises/2026-12-09-karl-koch.md).

## Critério de pronto

É o mesmo do Bohemian Grove:

- **Formato:** 16:9, 1920×1080, cerca de 15 min.
- **Motor:** `scripts/video/doc_motor.py`.
- **Narração:** gravada pelo dono no DarkPlanner, em 2 partes, usada sem tratamento (`voz_original=True`).
- **Capa:** no modelo da capa do JFK.

## Checklist

- [x] 1. Ideia e critério de pronto
- [x] 2. Roteiro (`roteiro-completo.txt`) e versões para o DarkPlanner (`-pausas-parte1.txt`, 7,9 mil caracteres; `-pausas-parte2.txt`, 9,7 mil, também dividida em `-parte2a.txt` e `-parte2b.txt`)
- [x] 3. Narração (dono, DarkPlanner): parte 1 leve (5:47), 2a (3:17) e 2b (4:57), conferidas por transcrição sem falta de frase
- [x] 4. Documentos, fotos e filmes com licença (`docs/LISTA.md`)
- [x] 5. Capa, título e descrição (`render/capa-J1.jpg`, `capa-J2.jpg`, `publicacao-youtube.md`)
- [x] 6. Montagem, som e revisão: `render/karl-koch.mp4` (envio: `karl-koch-envio.mp4`, vídeo a 3 Mbps para caber no limite de 400 MB), 226 planos, voz original −21 LUFS, sincronia conferida em 4 pontos, nenhum plano escuro

## Gancho (regra em `06-metodo/ganchos.md`)

1. **A floresta (escolhido):** "Junho de 1989. Uma floresta no norte da Alemanha Ocidental. A polícia encontra um carro abandonado entre as árvores. Perto dele, no chão, está um corpo queimado." Depois vêm o 23 (a idade, o dia em que sumiu e a obsessão), o KGB e a testemunha.
2. **Os 75 centavos:** "Tudo começou com uma conta que não fechava. Faltavam setenta e cinco centavos." Virou o capítulo "Setenta e cinco centavos" e entra como promessa na abertura.
3. **Os Illuminati:** "Ele tinha certeza de que uma sociedade secreta governava o mundo. E resolveu derrubá-la com um computador." Virou o capítulo "Hagbard" e o fecho.

O 1 ganhou porque é uma cena concreta com uma morte sem explicação, combina com o título de mistério e já carrega as três promessas que o vídeo cumpre: o 23, o KGB e os 75 centavos.

**Primeiro quadro:** um bosque alemão de arquivo, escuro, com a câmera entrando devagar. O texto "JUNHO, 1989" aparece. Na palavra "vinte e três", corte seco para o número.

## Cuidados

- Nada de "foi assassinado". A versão oficial é suicídio; as dúvidas entram como dúvidas.
- Os sapatos e o círculo de grama queimada entram como boato sem documento, e o roteiro diz isso.
- Chernobyl entra com "segundo o relato".
- Nenhuma imagem de IA. Capas de livro e cenas do filme *23* têm dono.

## Quando a narração chegar

1. Salvar as partes em `narracao/` (parte1 e parte2, ou parte1, parte2a e parte2b).
2. Juntar as partes como no Bohemian Grove, com 1,5 s de silêncio no começo e entre elas, em `narracao/voz_original.wav`. Depois alinhar o texto com `scripts/som/tratar_narracao.py <proj> <audio> --original`.
3. `doc_motor.py <proj> edl`, `render`, `juntar`, `som` e `final karl-koch.mp4`.
4. Trocar os tempos dos capítulos em `publicacao-youtube.md` pelos do áudio real.

## Parte 2b reescrita (10/12)

O DarkPlanner não aceitou a parte 2b. Ela concentrava as palavras sobre a morte ("corpo carbonizado", "queimado com gasolina", "ateado fogo ao próprio corpo", "suicídio", "matá-lo", "assassinato", "drogas") e tinha o apóstrofo de "Cuckoo's". Reescrevi 13 frases no `roteiro-completo.txt` com palavras mais leves e os mesmos fatos: "já sem vida", "havia gasolina no local", "nenhuma outra pessoa estava envolvida", "quem duvida da versão oficial", "O Ovo do Cuco". Os textos do DarkPlanner agora saem do `motor/darkplanner.py`, que segue a mesma regra de pausas (conferi contra as partes 1 e 2a). A 2b também ficou em duas: `-parte2b1.txt` (2,4 mil caracteres) e `-parte2b2.txt` (3,4 mil).

## Parte 1 com menos pausas (10/12)

O dono disse que a voz parava toda hora na parte 1. Saiu a `roteiro-darkplanner-parte1-leve.txt` (`motor/darkplanner.py --leve`): sem pausa entre frases, só 1,2 s entre capítulos (4 pausas no total, antes eram mais de 60). Corrige também o "Illuminatus! <pausa> ," da versão antiga, que o dono ainda estava usando.

## Vídeo final (10/12)

As três partes foram juntadas com 1,5 s de silêncio no começo e entre elas (`narracao/voz_juntada.wav`, 14:06). O `tratar_narracao.py --original` alinhou o texto e abriu os 3,5 s da cartela de título. O resultado (`narracao_tratada.wav`, 14:10) tem o mesmo nível da voz crua, −21 LUFS e pico −0,5 dB, e virou o `voz_original.wav`. Sem isso, a fala sairia do tempo depois do título. Os tempos dos capítulos da descrição saíram da linha do tempo real.
