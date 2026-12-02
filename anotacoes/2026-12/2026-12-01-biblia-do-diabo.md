# Vídeo novo: os segredos sombrios da Bíblia do Diabo

> Data: 2026-12-01 · Projeto: 04-projetos/2026-12-01-biblia-do-diabo

- **Pedido:** fazer um vídeo sobre o título da pesquisa de títulos que eu achasse melhor.
- **Feito:**
  - Tema: o Codex Gigas ("The Dark Secrets of the Devil's Bible", 740 vezes a média do canal). Escolhido por estar no nicho e porque o próprio livro é o documento: a digitalização completa é liberada pela Biblioteca Nacional da Suécia.
  - Roteiro de 1.644 palavras, 10 capítulos, fatos conferidos nas páginas oficiais da biblioteca (lista completa no README do projeto).
  - Plano de imagens com 153 frases, páginas do códice com aproximação até o detalhe, pinturas e gravuras de domínio público.
  - Ensaio de 12:37 montado e conferido, capa, título e descrição.
- **Decisões:**
  - O que é incerto vai como incerto: a causa das páginas escuras em volta do diabo, o homem atingido pelo livro em 1697 e se o Hermano do calendário foi o escriba.
  - A primeira página aparece inteira, sem apontar a linha da nota de 1295, porque não deu para confirmar qual é.
  - O livro de Kamil Boldan saiu das fontes da descrição: eu não o li.
- **Verificação:**
  - Planos de teste conferidos antes do render completo, o que mostrou o close das letras caindo na margem e a pintura do incêndio quase preta. Os dois foram corrigidos.
  - No ensaio completo, a foto da capa do livro aparecia umas 10 vezes; reduzida para 5 no plano, e a correção entra no render com a voz.
- **Aprendizados:**
  - **Wikimedia:** recusa downloads em série com erro 429 e manda usar as miniaturas de tamanho padrão (`/thumb/.../1920px-nome`). Mesmo assim, recusou alguns pedidos; o Museu Nacional da Suécia, pela Europeana, tinha as mesmas obras.
  - **Servidor IIIF do Museu Nacional:** entrega no máximo 1000 px por pedido. A imagem maior sai pedindo regiões e juntando (`scripts/video/iiif_mosaico.py`).
  - **Disco:** o modelo grande de transcrição (Whisper large-v3-turbo, 1,6 GB) era só cache e foi apagado; se algum script precisar dele, baixa de novo.
- **Narração (02/12):** o dono trocou de conta; voz Davi gerada e o vídeo final montado: `render/biblia-do-diabo-v1.mp4`, 10:53. Capa refeita no padrão das capas que estouraram no tema (foto de 1929 da biblioteca).
- **Próximo:** publicar com a capa A e testar a B no "Testar e comparar". A narração é de conta gratuita: regerar num plano pago antes de monetizar.
