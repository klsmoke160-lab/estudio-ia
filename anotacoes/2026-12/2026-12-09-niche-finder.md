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

## Áudio original sem tratamento

O dono pediu o áudio "original não tratado". O `doc_motor.py som` ganhou a opção `voz_original=True` no ESTILO: a voz vem de `narracao/voz_original.wav`, que junta as duas partes do DarkPlanner exatamente como chegaram (só com 1,5 s de silêncio no começo e entre elas, e reamostrada para 48 kHz), e a mixagem final não leva ganho, normalização nem limitador. A trilha e os efeitos continuam por baixo, nos mesmos níveis de antes. Resultado: −20,9 LUFS, pico −0,5 dB, sincronia conferida (0 ms de desvio em 4 pontos). A cópia de envio só trocou o áudio (vídeo copiado, AAC 256k).

## Capa nova do Bohemian Grove

O dono pediu a coruja como imagem principal, sobre fundo preto ou no lugar do ritual, e depois "olha a capa do JJ, quero igual quase". Li o pedido como a capa do JFK (`capa-A`: texto grande à esquerda, foto à direita sobre preto, recorte de documento grifado e carimbo) e montei com o `capa_doc.py`. A coruja é um quadro de *Birds of Prey* (1938, 4:35), porque o recorte automático com o rembg falhou nesse filme. O documento é a p. 75 do livro de 1908, com "The Bohemians invoke the Owl" grifado. Ficaram duas versões: `capa-J1` ("ELES INVOCAM / A CORUJA"), a principal, e `capa-J2` ("O QUE ELES / QUEIMAM?").

## Niche finder de seitas para achar temas

O dono pediu o niche finder para o título e depois para achar temas. Rodei 19 termos de seita e sociedade secreta em 5 idiomas, com corte de 60 dias. Os 6 canais novos que passaram e os vídeos que fizeram 3 vezes ou mais a mediana dos 141 canais conferidos estão em `03-referencias/analises/2026-12-09-niche-finder-seitas-temas.md`. O que rende é seita com caso fechado e tragédia (Jonestown, 5 mi; Templo Solar, 493x) e sociedade secreta com documento (os papéis dos Illuminati, os Rosacruzes). Sugeri 5 temas.

## Caso Karl Koch: pesquisa e roteiro

O dono escolheu o caso Karl Koch entre os temas do niche finder de seitas. A fonte primária é o artigo de Clifford Stoll na CACM de maio de 1988 (cópia do National Security Archive). As notícias de março e junho de 1989 vêm da Phrack (resumos de Klaus Brunnstein), mais as duas Wikipedias, o iX/heise e o geschichte-der-informatik. O Washington Post e o Worldcrunch deram 403. Resultado: `03-referencias/analises/2026-12-09-karl-koch.md` e o projeto `04-projetos/2026-12-09-karl-koch/` (roteiro com 11 capítulos e as duas partes para o DarkPlanner). Próximo passo: a narração do dono.
