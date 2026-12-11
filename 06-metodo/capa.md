# Capa de vídeo novo: referência primeiro, estilo do canal sempre

> Data: 2026-12-06 · Tipo: método · Status: vigente (regra do dono desde 06/12; estilo do Mistère desde 06/12, noite)

**Resumo:** regra permanente do dono. Toda vez que ele mandar o tema de um vídeo, a capa nasce de uma pesquisa de referências daquele tema e sai no estilo do canal Rasura. Nunca fazer capa sem antes olhar as capas que já funcionam no tema.

## Passo a passo

1. **Pesquisar as referências do tema** (antes de abrir qualquer editor):
   - `yt-dlp --flat-playlist --extractor-args youtube:lang=en -j "ytsearch40:<tema>"` em português e em inglês, só vídeos longos, ordenados por views;
   - baixar as capas das 20 maiores (`i.ytimg.com/vi/<id>/maxresdefault.jpg`) e montar a folha de contato;
   - anotar o que se repete (método da camada "Capa" em `modelagem.md`): o que ocupa a capa, quanto texto, cor, círculo ou seta, leitura em 336×189;
   - registrar em `03-referencias/analises/AAAA-MM-DD-capas-<tema>.md` (exemplo: `2026-12-05-capas-mascaras-de-chumbo.md`).
2. **Levar a estrutura, nunca o conteúdo:** o elemento que mais se repete nas capas que estouraram (ex.: chumbo nos olhos, o livro aberto na página do diabo) entra na capa do Rasura, feito com imagem própria e real.
3a. **Primeiro, o padrão do rosto no centro** (o das 4 capas mais vistas do Mistère, `03-referencias/analises/2026-12-07-capas-mistere-rosto.md`): um rosto real só, grande, recortado e em cor natural; fundo vermelho-escuro; polaroides e documentos inclinados nos lados; texto curto ou nenhum. Usar `scripts/video/capa_rosto.py`. O duotom do `capa_mistere.py` (abaixo) fica para quando não houver um rosto forte. Regra do dono desde 07/12.
   - **Caminho do Mistère, regra do dono desde 09/12:** o dono pediu para seguir o caminho das capas do Mistère no Rasura (análise de 09/12 em `03-referencias/analises/2026-12-06-capas-mistere-canal.md`). No centro, uma pessoa ou um documento real, com a montagem feita à mão (recorte, polaroides, grifo, seta, tarja); sem IA em nenhuma parte. O selo do órgão (CIA, NASA, FBI) atrás do rosto, como em "A CIA Encontrou um Fantasma no Brasil" (654 mil), pode entrar sem novo pedido. Nos maiores sucessos com selo, a capa vai sem texto.
   - **Símbolo de órgão nos lados:** o dono pediu em 07/12 o logo da NASA na capa do Challenger, como na capa de 799 mil views do Mistère. Pode entrar quando o dono pedir (chave `simbolos` do `capa_rosto.py`). Cuidado: o logo da NASA e o selo da CIA têm uso protegido por lei nos EUA (14 CFR 1221 e 50 U.S.C. 403m) e não podem sugerir que o órgão apoia o vídeo. Sem pedido do dono, preferir o emblema da missão ou o documento grifado.
3. **Montar no padrão do Mistère**, que o dono escolheu como referência das capas dele em 06/12 (análise em `03-referencias/analises/2026-12-06-capas-mistere-canal.md`). Usar `scripts/video/capa_mistere.py`:
   - foto real do caso em duotom vermelho e preto, com o rosto em close à direita;
   - de 1 a 4 palavras em serifa reta (`serif-reta.ttf`), com a 1.ª linha branca e a 2.ª vermelha, completando o título sem repetir;
   - seta vermelha desenhada à mão apontando a prova;
   - trecho do documento do caso com marca-texto amarelo (no lugar dos selos de agência, que o Rasura não usa);
   - tarja nos olhos só de vilão ou anônimo, nunca da vítima;
   - nada de imagem de IA; fonte e licença de cada imagem anotadas no projeto.
   - O estilo anterior (Anton creme e vermelho, `capa_doc.py`) fica só para comparar no "Testar e comparar".
4. **Conferir em 336×189** e entregar duas: a principal e uma para o "Testar e comparar".
5. **Texto da capa só com o que o documento prova** (regra de `ganchos.md`).
6. **Teste final antes de entregar** (aula de thumbnail do Project Dark, `03-referencias/analises/2026-12-11-aula-thumbnail-project-dark.md`):
   - **um ponto focal só:** o rosto e uma pista no máximo; polaroide que não serve à pergunta sai;
   - **texto de 3 a 4 palavras em fonte grossa** (`"fonte": "serif-reta-negrito.ttf"` no `capa_rosto.py`), com a palavra-chave em tarja vermelha (4.º item da linha `true`);
   - **seta ligando a pergunta à pista**, sem entregar a resposta;
   - **capa e título se completam:** a capa dá a emoção e a pergunta, o título dá o fato e as palavras da busca; nenhum repete o outro;
   - responder às 5 perguntas: entende em 1 segundo? um foco sem competição? lê no celular (336×189)? desperta curiosidade sem entregar? o vídeo cumpre a promessa?
