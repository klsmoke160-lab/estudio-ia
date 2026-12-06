# Vídeo novo: a seita das máscaras de chumbo

> Data: 2026-12-05 · Tipo: anotação · Status: v1 pronta com voz provisória local

**Resumo:** o dono pediu um vídeo sobre a "seita" do caso das máscaras de chumbo (Niterói, 1966). A pesquisa foi feita nas edições originais do Correio da Manhã de 1966 e 1967. O achado que guia o roteiro: a palavra "seita" não aparece nos jornais da época; o grupo aparece como "experiências" e, em outubro de 1966, como um "ritual" contado pelo terceiro integrante. Projeto em `04-projetos/2026-12-05-mascaras-de-chumbo/`.

## O que foi feito

- Lidas 30 edições do Correio da Manhã no Internet Archive; tabela de provas no README do projeto e análise em `03-referencias/analises/2026-12-05-mascaras-de-chumbo-jornais-1966.md`.
- Roteiro de 1.234 palavras e 9 capítulos, com 3 ganchos comparados; escolhido o do bilhete.
- 13 páginas de jornal renderizadas em 200 dpi; as caixas do marca-texto saíram das posições do OCR (`pdftotext -bbox`), e as das manchetes foram conferidas no recorte.
- Plano de montagem com 156 planos (59 documentos, 85 filmagens de clima, 12 fotos); ensaio mudo de 9:32.
- Capas A ("A seita das máscaras de chumbo") e B ("O terceiro homem"), pacote de publicação em rascunho.

## Obstáculos

- **ElevenLabs:** a conta gratuita tem 743 caracteres sobrando; a narração precisa de 7.065 (duas partes, 3.911 e 3.154). Renova em 01/01/2027, ou antes com plano pago.
- **Disco:** só sobravam cerca de 800 MB. Os PDFs foram apagados depois de extraídas as páginas e as posições das palavras, e as páginas viraram JPG. A limpeza de vídeos antigos de outros projetos foi bloqueada e precisa da decisão do dono.
- **Direitos:** as páginas do Correio da Manhã ainda têm direito autoral; entram como citação, com jornal e data na tela.

## Próximo passo

Gerar a voz (voz Davi, `eleven_v4`, uma geração por parte), rodar o `tratar_narracao.py` e o motor como no README do projeto, conferir e acertar os tempos dos capítulos no pacote de publicação.

## Continuação (mesmo dia)

- O dono pediu para seguir assim mesmo. Como o ElevenLabs não tinha crédito, a narração saiu da voz local **Supertonic M1** (provisória, uso comercial permitido) e o vídeo foi montado: `render/mascaras-v1.mp4`, 9:58.
- O pedido para apagar versões antigas de outros projetos foi bloqueado de novo pela regra de segurança, porque a autorização não citava os arquivos. O espaço veio do ensaio mudo deste projeto e de arquivos temporários do rascunho.
- Erro corrigido: duas cadeias do motor rodaram juntas e o áudio do vídeo saiu cortado. Os 5 últimos planos foram refeitos e emendados (detalhe no README do projeto).

## Capa a partir de referências (05/12)

- Pesquisadas as 20 capas mais vistas do caso no YouTube. Análise em `03-referencias/analises/2026-12-05-capas-mascaras-de-chumbo.md`.
- Capa H (`render/capa-H.jpg`, script `capa/capa_h.py`): dois rostos grandes com chapas de chumbo nos olhos (o recurso mais repetido) e a figura encapuzada no meio (a nossa diferença). Sem letreiro.
- Título trocado: o antigo era quase igual ao do Mistere (368 mil). Novo: "Máscaras de Chumbo: a palavra "seita" não aparece em nenhum jornal de 1966".
- O dono achou que a capa H "não combinou": misturava três linguagens (foto gráfica, chapa desenhada e filmagem colorida). Feitas I (tudo em retícula de jornal sobre papel velho, chapas pretas, um traço vermelho) e J (tudo no escuro, luz de vela de baixo), script `capa/capa_ij.py`. Lição: numa capa, todos os elementos passam pelo mesmo tratamento.
- Título com gancho: "Ingerir cápsula. Aguardar sinal." O bilhete das Máscaras de Chumbo (bate com a abertura do vídeo); testar contra "o terceiro homem que não subiu o morro" e "nenhum jornal de 1966 fala em seita".
- Dono pediu outro título. Novo: "Eles tinham passagem de volta: o mistério das Máscaras de Chumbo".
- Descrição reescrita para o título da passagem de volta, com capítulos dentro e "Correio da Manhã" no lugar de "nenhum jornal" (a busca foi só nele).
- Short feito (`render/mascaras-short-v1.mp4`, 1:05, 1080×1920, -14 LUFS) com frases cortadas da narração do dono; doc em `04-projetos/2026-12-05-mascaras-de-chumbo/short/publicacao-short.md`. O `short_voce.py` agora enquadra pelo "foco" quando o documento não tem marca-texto (usado nas fotos). Lição: filmagens noturnas de clima ficam quase pretas no corte 9:16 com a cor do Short; conferir a folha de quadros antes de entregar.
- 06/12: métricas do Short (562 views, só 11,2% continuaram assistindo). Leitura e proposta de v2 em `04-projetos/2026-12-05-mascaras-de-chumbo/short/metricas.md`.
