# Tesseract (OCR: ler texto de imagem)

> Data: 2026-12-11 · Tipo: guia · Status: vigente

**Resumo:** lê o texto de páginas escaneadas e devolve onde cada palavra está, para marcar no documento original a frase exata que a narração cita. Instalado com os idiomas português e russo.

- **Como acessar:** linha de comando `tesseract`, no container. Roda local, sem chave.
- **Instalação:** `apt-get install -y tesseract-ocr tesseract-ocr-por tesseract-ocr-rus` (tesseract 5.3.4; dados de idioma 4.1.0). O download direto do `rus.traineddata` pelo GitHub foi barrado (403); o apt funcionou.
- **Credenciais:** nenhuma.
- **Comandos mais usados:**
  - `tesseract pagina.jpg saida -l rus --psm 4 tsv` gera `saida.tsv` com uma linha por palavra (`left top width height conf text`, em pixels da página).
  - Agrupar as palavras por `block_num/par_num/line_num` dá a caixa de cada linha. Essas caixas viram o marca-texto do `doc_motor` (`D[k] = (página, [[l,t,r,b],...], None, fonte)`). Exemplo pronto em `04-projetos/2026-12-11-passo-dyatlov/motor/plano.py` (lê `/home/user/mk/dyatlov/caixas.json`).
  - `tesseract --list-langs` mostra os idiomas instalados.
- **Pegadinhas:**
  - Datilografia antiga sai com letras trocadas (ex.: "Т.П.59" no lugar de "1.II.59"). Para a caixa isso não importa, mas o texto lido não serve como citação: confira sempre na imagem.
  - Rodar várias páginas ao mesmo tempo em segundo plano junto com um `rm` da pasta de trabalho gerou TSVs vazios em 11/12. Rode uma página por vez (cerca de 3 s cada).
  - Linhas com carimbo ou assinatura viram caixas tortas. Descarte as palavras com altura acima de ~120 px.
- **Log:** 2026-12-11: instalado com russo para o vídeo do Passo Dyatlov (decisão de 28/05/1959, folhas 384–387, 301 e 370).
