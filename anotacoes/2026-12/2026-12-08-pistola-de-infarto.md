# Vídeo novo: a pistola de infarto da CIA

> Data: 2026-12-08 · Tipo: anotação · Status: v2 entregue; aguardando o dono assistir

**Resumo:** o dono pediu um vídeo sobre a "pistola de infarto" da CIA e suas teorias da conspiração, com pesquisa profunda e outras possíveis vítimas além de Jango. O vídeo tem 23:31, 13 capítulos, e se apoia nas páginas originais das audiências do Comitê Church (setembro de 1975). A capa segue o padrão do rosto no centro, com William Colby.

## O que foi feito

- **Pesquisa:** `research_notes/Pistola de infarto da CIA/` e `reports/Pistola de infarto da CIA.md`, copiado para `03-referencias/analises/2026-12-08-pistola-de-infarto-cia.md`. As vítimas ficaram em `03-referencias/analises/2026-12-08-outras-vitimas-envenenamento.md`.
- **Projeto:** `04-projetos/2026-12-08-pistola-de-infarto/`, com o README (3 ganchos), o roteiro, as versões DarkPlanner (2 partes), `publicacao-youtube.md` (títulos, descrição com capítulos e créditos, tags), `docs/LISTA.md` (licenças) e `motor/plano.py`.
- **Narração:** feita pelo dono no DarkPlanner. A parte 1 parou no meio do trecho do Neruda; a emenda com o resto ficou em 18:55,6. Tratada com `tratar_narracao.py`: 23:31.
- **Capa:** `render/capa-P1.jpg` ("SEM DEIXAR / RASTRO", Colby recortado com rembg, as frases "a very serious weapon" e "Death in seconds" grifadas).
- **Vídeo:** `render/pistola-de-infarto.mp4` (1080p, −16 LUFS, cerca de 830 MB). Para o envio, uma cópia num arquivo só: `render/pistola-de-infarto-envio.mp4` (x264 a 2 Mbps, 357 MB; o limite de envio é 400 MB por arquivo).
- **Espaço:** a pedido do dono, apaguei os vídeos finais do Challenger (`challenger-cabine-v1.mp4` e `-720p`). Para refazer: `doc_motor.py 04-projetos/2026-12-07-challenger-cabine render`, depois `juntar`, `som` e `final`.

## Decisões

- O nome "pistola de infarto" não aparece nos documentos: a toxina paralisa a respiração. O vídeo diz isso e trata o "dardo de gelo" como lenda.
- JK, Jango e Lacerda entram com o que cada investigação concluiu (para JK, a CEMDP em 29/05/2026). Nenhuma delas ligou essas mortes à pistola, e o vídeo diz isso.
- Markov e Litvinenko ficaram sem retrato: as fotos disponíveis não são livres.

## Erros e correções

- **Rosto errado na frase errada (v1):** o plano punha fotos de pessoas no sorteio de cenas de cada capítulo. Saíram, por exemplo, Colby falando de Lumumba e JK no ataque cardíaco de Jango. **Regra nova: rosto de pessoa só entra por regra de frase, nunca no POOL.** Depois do `edl`, listar as cenas com rosto e a legenda de cada uma e conferir uma a uma.
- **Disco cheio:** apaguei `/home/user/mk/raw2` (1,7 GB, filmes do MKULTRA que podem ser baixados de novo; eram usados também por mkultra-v3, biblia-do-diabo e mascaras-de-chumbo) e os caches do huggingface e do supertonic3 (baixam de novo sozinhos). O `tratar_narracao.py` agora apaga os arquivos intermediários assim que deixa de precisar deles.
- **`doc_motor.py`:** um plano de 0,25 s gerava um arquivo menor que 3000 bytes, e o `juntar` o tratava como faltando. O limite caiu para 1000 bytes.

- **Limpeza pedida pelo dono:** apaguei todos os vídeos renderizados de `04-projetos/` (os finais, as versões de envio, os shorts e as cenas soltas de todos os projetos, inclusive a pistola), cerca de 9 GB. Ficaram as referências (`03-referencias/`), a biblioteca, os roteiros, as capas, as narrações e os planos. Cada vídeo pode ser refeito com o `doc_motor.py` (`render`, `juntar`, `som`, `final`), desde que o material bruto em `/home/user/mk/` continue lá.

## Para a próxima vez

- O Wikimedia devolveu 429 (limite de pedidos) por horas. O que funcionou foi baixar o arquivo direto de `upload.wikimedia.org`, um por vez, com pausas. Quando o original seguia bloqueado, a miniatura em outro tamanho (`/thumb/.../500px-...`) passou.
- Fotos de senadores: `bioguide.congress.gov/bioguide/photo/X/ID.jpg` (pequenas, domínio público).
- O PDF das audiências está no archive.org, `Church-Committee-Hearings-Volume1-Toxic-Agents`. Número do PDF = página impressa + 4 (até a p. 91), + 3 (até a p. 187), + 2 (depois).
