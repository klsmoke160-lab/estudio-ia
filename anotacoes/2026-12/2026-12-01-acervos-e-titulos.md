# Acervos de imagem sem chave e títulos que estouraram no nicho

> Data: 2026-12-01 · Projeto: scripts/video e 03-referencias

- **Pedido:**
  1. Ligar acervos de imagem que pedem chave (Smithsonian, Pexels, Pixabay, Unsplash, DPLA) e, como o dono não tinha as chaves, achar substitutos;
  2. procurar títulos de vídeo com grande potência em inglês, espanhol e português.
- **Feito:**
  - `scripts/video/buscar_acervos.py`:
    - suporte aos cinco acervos com chave (pulados sem a chave);
    - quatro substitutos sem chave pelo Openverse: `smith` (Smithsonian), `foto` (StockSnap), `pd` (rawpixel) e `mus` (outros museus). Guia em `02-ferramentas/acervos-de-imagem.md`.
  - `03-referencias/analises/2026-12-01-titulos-que-estouraram-en-es-pt.md`:
    - 52 buscas no YouTube, cerca de 2.200 vídeos longos de 2026;
    - cada um medido contra a mediana do próprio canal;
    - fórmulas de título e exemplos para o Rasura.
  - `yt-dlp` reinstalado (registro em `02-ferramentas/last30days.md`).
- **Decisões:**
  - Não buscar nas páginas do Pexels, do Pixabay e do Unsplash nem nos endereços internos deles para fugir da chave: isso contorna o controle de acesso. O ambiente bloqueou a tentativa, com razão. Os substitutos usam só APIs oficiais e abertas.
  - O dono recusou o formulário seguro da chave do Smithsonian; não pedir de novo sem ele pedir.
- **Verificação:**
  - Cada acervo novo foi testado com busca real.
  - Os títulos foram coletados três vezes até virem no idioma certo: o `yt-dlp` força a interface em inglês e traduz os títulos estrangeiros. Corrigido com `--extractor-args "youtube:lang=pt"` (ou `es`).
  - Não medi capas nem a data exata dos vídeos (pede login).
- **Próximo:** testar uma fórmula da análise de títulos no próximo vídeo, com o recurso "Testar e comparar" do YouTube Studio.
