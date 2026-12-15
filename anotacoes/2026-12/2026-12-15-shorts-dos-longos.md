# Shorts dos 8 vídeos longos sem Short

> Data: 2026-12-15 · Tipo: anotação · Status: esperando os vídeos do dono

**Resumo:** o dono pediu Shorts para todos os vídeos que ainda não tinham. Escolhi o trecho, o gancho, o texto do topo, o título e a descrição dos 8 e deixei um `render.sh` que faz todos de uma vez. Falta só o dono mandar os vídeos longos.

- **Obstáculo:** a sessão passou para um container novo, e os vídeos, narrações e imagens brutas (fora do git, em `render/` e `/home/user/mk/`) não vieram. Sobraram os roteiros, os planos e as linhas do tempo da narração (`audio/timeline_novo.json`), que bastam para escolher o trecho e sincronizar a legenda.
- **Mudança no `short_doc.py`:** agora aceita o vídeo em qualquer tamanho 16:9 (leva a 1920×1080 antes do recorte), para servir a versão de envio em 720p que o dono tem.
- **Teste:** vídeo falso de 720p → Short 1080×1920, 42,6 s, legenda no tempo da fala.
- **Projeto:** `04-projetos/2026-12-15-shorts-dos-longos/` (README com os 8 Shorts e `render.sh`).
- **Lição:** guardar a versão de envio de cada vídeo no Drive do dono, para não depender do container.
