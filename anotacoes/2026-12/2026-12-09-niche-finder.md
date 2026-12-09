# Niche finder: rodada de 09/12

> Data: 2026-12-09 · Tipo: anotação · Status: concluída

**Resumo:** a pedido do dono, rodei o `niche_finder.py` de novo. Foram 1.714 canais conferidos e 40 passaram no filtro; 11 deles são inéditos. A análise está em `03-referencias/analises/2026-12-09-niche-finder-canais-novos.md`.

- Comando: `python3 scripts/video/niche_finder.py 03-referencias/modelagem/2026-12-09-niche-finder`, cerca de 30 minutos.
- Para achar os inéditos, comparei os `canais.json` desta rodada com os das rodadas de 05, 06 e 07/12.
- Destaques: ARCHIVO CLASIFICADO (CIA com documentos reais, mediana de 46,5 mil) e Raumzeitkapsel (Challenger, a cabine, 92 mil). Em português, todos os canais que passaram são de Segunda Guerra.
- Próximo passo: escolher a pauta do próximo vídeo a partir das 3 ideias do fim da análise.

## Depois: pauta e roteiro do Bohemian Grove

- O dono recusou 5 rodadas de sugestões de pauta: eram genéricas demais ou repetiam vídeos que ele já tem (MKUltra, Northwoods, Paperclip, Tonkin, Codex Gigas, Voynich). Lição: antes de sugerir, conferir a lista de `04-projetos/` para não repetir tema.
- O dono escolheu o Bohemian Grove. Pesquisa: `03-referencias/analises/2026-12-09-bohemian-grove.md`. Projeto: `04-projetos/2026-12-09-bohemian-grove/`, com o roteiro de 13 capítulos e as 2 partes para o DarkPlanner.
- Próximo passo: o dono grava a narração no DarkPlanner e aprova o áudio. Depois vêm documentos, capa e montagem.

## Vídeo do Bohemian Grove montado

- **Narração:** o dono ouviu a versão tratada e disse "ficou ruim, usa o original mesmo". O `tratar_narracao.py` ganhou a opção `--original`: só alinha o texto, sem filtro, sem alongar as pausas e sem normalizar. Ficou em 17:11.
- **Imagens:**
  - O livro do próprio clube, Porter Garnett, *The Bohemian Jinks* (1908, domínio público): 24 fotos e 3 páginas com trechos marcados.
  - Filmes do Prelinger: *Redwood Saga*, *Birds of Prey* e *A Trip Down Market Street*.
  - 28 fotos do Commons, com a licença conferida uma por uma (`docs/LISTA.md`).
- **Obstáculo:** a API do Wikimedia Commons recusava pedidos por excesso (erro 429). O caminho foi este:
  - buscar o nome do arquivo pelo resumo da Wikipedia (`rest_v1/page/summary` e `media-list`), com 6 s entre pedidos;
  - baixar a miniatura de 1280 px direto de upload.wikimedia.org;
  - ler a licença no HTML da página do arquivo.
- **Correções na revisão:** dois letreiros saíam da tela ("WEAVING SPIDERS COME NOT HERE" foi para duas linhas e "SEM IMPRENSA · SEM MULHERES · SEM REGISTRO" virou "SEM REGISTRO"). O Moloch saiu da lista geral do capítulo, porque aparecia durante o caso Bonacci.
- **Capa P1:** Nixon no centro, uma coruja real e a cerimônia de 1907, com o texto "O QUE ELES QUEIMAM?".
