# Os segredos sombrios da Bíblia do Diabo

> Data: 2026-12-01 · Tipo: projeto · Status: v1 montada e conferida; narração de conta gratuita do ElevenLabs (sem licença comercial)

**Resumo:** documentário longo do Rasura (cerca de 11 min, 1.644 palavras, 10 capítulos) sobre o Codex Gigas, o maior manuscrito medieval que sobreviveu, conhecido como Bíblia do Diabo. O tema saiu da pesquisa de títulos de 01/12: "The Dark Secrets of the Devil's Bible" fez 740 vezes a média do próprio canal. O próprio livro é o documento: as 310 folhas estão digitalizadas e liberadas pela Biblioteca Nacional da Suécia.

## Critério de pronto

- 16:9, 1920×1080, motor `scripts/video/doc_motor.py`, formato de cinema, -16 LUFS.
- Pronto quando a narração chegar (voz Davi), for tratada por `scripts/som/tratar_narracao.py` e o vídeo for montado e conferido do começo ao fim.

## Gancho (regra em `06-metodo/ganchos.md`)

O dono pediu o vídeo, não o roteiro; os três foram comparados por dentro:

1. **O objeto (escolhido):** "Este livro pesa setenta e cinco quilos. Cada página tem quase um metro de altura. E perto do fim, numa página inteira, sozinho, está o retrato do diabo."
2. **A lenda:** abrir pelo monge emparedado que pede ajuda ao diabo para escrever o livro numa noite.
3. **A pergunta:** "Por que as páginas em volta do diabo são as mais escuras do livro?"

O 1 ganhou porque segue a fórmula que mais estourou na pesquisa de títulos (coisa concreta primeiro), é verificável no primeiro quadro (a página do diabo) e não promete nada que o vídeo não cumpra. A lenda (2) entra logo em seguida, ainda nos primeiros 30 s, como a promessa que o vídeo vai desmontar. A pergunta (3) virou o fim do capítulo da página do diabo, porque a resposta é incerta e o vídeo diz isso.

### Direção visual do gancho

- **Primeiro quadro:** a lombada do livro, de lado, mostrando a espessura; depois a página do diabo inteira, aproximando devagar. Planos longos: a abertura é o trecho mais lento do vídeo (correção apontada na comparação de edição de 30/11).
- **Texto na tela:** "75 QUILOS" na fonte de máquina de escrever.
- **Som:** só a trilha nos primeiros segundos; a voz entra sobre a lombada.

## O que está provado e o que não está

| Afirmação | Fonte |
|---|---|
| 75 kg, 310 folhas de pergaminho (provavelmente bezerro), 89 × 49 cm | Biblioteca Nacional da Suécia (KB), "Appearance of the Codex Gigas" |
| Escrito praticamente inteiro por um só escriba; 106 linhas por coluna; letras de 2,5 a 3 mm; letra já fora de moda | KB, "Script" |
| A conta dos 5, 10, 20 ou 30 anos | KB, "Script" ("How many years' work?") |
| Feito na Boêmia entre 1204 e 1230; terminado entre 1224 e 1230 (são Procópio, bispo André, rei Otacar I) | KB, "An unknown scribe" |
| Hermano, "inclusus", em 10 de novembro; não há prova de que foi o escriba | KB, "An unknown scribe" |
| Conteúdo: Bíblia, Josefo, Isidoro, medicina (Hipócrates), Cosmas; confissão de 5 páginas antes do diabo; 3 encantamentos e 2 fórmulas depois; "Dino" com 150 garras; 1.539 registros de morte | KB, "Content", "History and medicine", "Magic and scribblings" |
| Folhas cortadas continham a Regra de São Bento | KB, "Content of the Codex Gigas" |
| Descrição do diabo (4 dedos, tanga de arminho, duas línguas vermelhas) e a Jerusalém Celeste na página da frente | KB, "Ornamentation" |
| Páginas escuras em volta do diabo: visível na digitalização. **A causa (luz) é só a explicação mais repetida; não há estudo de conservação publicado** | Digitalização; fontes secundárias |
| Penhora de 1295 (Podlažice → Sedlec → Břevnov) | KB, "History" |
| Rudolfo II "pegou emprestado" em 1594 e "presumivelmente não tinha intenção de devolver" | KB, "History" |
| Saque de Praga em 16/07/1648: 100 soldados, depois 3.000, dois dias, plano e inventário; Bíblia de Prata | KB, "From Prague to Stockholm" |
| Estocolmo em 1649; Cristina levou os livros preciosos a Roma e deixou o Codex Gigas | KB, "From Prague to Stockholm" |
| Incêndio de 07/05/1697: de 24.500 livros e 1.400 manuscritos, sobraram 6.000 e 300; jogado pela janela; a pessoa ferida **é duvidosa segundo a própria KB** | KB, "History" (linha do tempo) |
| Zelador de 1858, Strindberg com fósforos, trenó de 1878 | KB, "Legends and anecdotes" e "History" |
| A lenda "não tem absolutamente nenhuma base na realidade"; variante de Teófilo; Fausto; Orderic Vitalis e a letra na balança | KB, "History" e "Legends and anecdotes" |

## Imagens e créditos

- **Codex Gigas:** digitalização da Biblioteca Nacional da Suécia (HS A 148), publicada na World Digital Library / Biblioteca do Congresso dos EUA. Uso livre com o crédito "foto Per B. Adolphson, The National Library of Sweden, HS A 148". Arquivos em `/home/user/mk/codex/pag/`.
- **Pinturas e gravuras (domínio público):** Rudolfo II por Hans von Aachen e círculo (Wikimedia); Salão Vladislav (1607) e Praga de Hollar (1649) (Wikimedia); Callot, "Misérias da guerra" (1633 e 1636, Metropolitan); rainha Cristina e o incêndio de 1697 de Höckert (Nationalmuseum de Estocolmo, via Europeana); ruínas do castelo (Wikimedia); gravura de monge no scriptorium (Wikimedia); monge escriba em bronze, tentação de Cristo, Dürer e Fausto (Metropolitan); dois diabos (Art Institute of Chicago); lenda de Teófilo (Koninklijke Bibliotheek, via Europeana). Lista com links em `/home/user/mk/codex/img/creditos.json` e `creditos_nm.txt`.
- **Fotos antigas da Biblioteca Nacional da Suécia** (publicadas no site dela): funcionário com o códice aberto (1929), foto estereoscópica (1906), gravura do incêndio (1697) e autorretrato de Strindberg (1886). Arquivos em `/home/user/mk/codex/kb/`.
- **Clima:** Mixkit e Pexels (licença gratuita), já usados no vídeo do MKUltra.

## Capa

Refeita em 02/12 a partir da pesquisa das capas do tema: as que mais passaram da média do canal (741x, 659x, 160x) mostram o livro real como objeto, aberto na página do diabo, com uma pessoa dando a escala e pouco texto. A capa nova usa a foto de 1929 da Biblioteca Nacional da Suécia, em sépia, com o traço do diabo em vermelho.

- `render/capa-A.jpg` (principal): "ESCRITA EM UMA NOITE?" e a etiqueta "75 KG". A pergunta é respondida no vídeo (não).
- `render/capa-B.jpg`: sem texto, com um círculo vermelho no diabo. Boa para o "Testar e comparar".
- `render/capa.jpg`: a primeira versão (rosto do diabo recortado e título grande).

## Versão final (02/12)

`render/biblia-do-diabo-v1.mp4`: **10:53, 171 planos, -16 LUFS**, voz Davi (`eleven_v4`), 9.257 caracteres em duas partes juntadas com 1,2 s de silêncio. Alinhamento com 89,7% das palavras reconhecidas; a diferença é quase toda número escrito em algarismo pelo transcritor. O alinhador perdeu o fim de "16 de julho de 1648" e "7 de maio de 1697"; ouvido no áudio que foram faladas inteiras, e os tempos corrigidos na timeline. Conferido: voz batendo com a legenda no começo e no meio, rótulos das datas no lugar.

## Montagem de ensaio

Montado com narração muda de tempos estimados (`motor/timeline_ensaio.py`): 12:37, 175 planos. Quando a voz chegar, rodar os comandos abaixo; o `tratar_narracao.py` substitui o ensaio.

```bash
cd /home/user/estudio-ia
uv run python scripts/som/tratar_narracao.py 04-projetos/2026-12-01-biblia-do-diabo <audio.mp3> --linha 0 --curta 0.9
python3 scripts/video/doc_motor.py 04-projetos/2026-12-01-biblia-do-diabo edl
python3 scripts/video/doc_motor.py 04-projetos/2026-12-01-biblia-do-diabo render
python3 scripts/video/doc_motor.py 04-projetos/2026-12-01-biblia-do-diabo juntar
python3 scripts/video/doc_motor.py 04-projetos/2026-12-01-biblia-do-diabo som
python3 scripts/video/doc_motor.py 04-projetos/2026-12-01-biblia-do-diabo final biblia-do-diabo-v1.mp4
```
