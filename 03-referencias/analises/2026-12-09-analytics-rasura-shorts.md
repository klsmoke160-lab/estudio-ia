# Analytics do Rasura em 09/12: as views vêm dos Shorts

> Data: 2026-12-09 · Tipo: análise · Status: vigente

**Resumo:** print do Analytics do canal (app do YouTube, 09/12, 22:32): 7 inscritos, 1,0 mil views no total, 605 nos últimos 7 dias (quase tudo num pico perto de 5/12), 32 likes e 1 comentário. Segundo o dono, quase todas as views vêm dos Shorts. O Short da pistola foi postado 49 minutos antes do print, e a capa dele saiu com a palavra "NUMA" da legenda sobre o rosto.

Print: `prints/2026-12-09-analytics-rasura.jpg`.

## Leitura

- É o padrão de canal novo: o feed dos Shorts entrega para quem não conhece o canal, mas quem assiste Short quase nunca clica num vídeo longo sozinho. O vídeo longo de um canal com 7 inscritos depende da busca e das sugestões, que só abrem depois que os primeiros espectadores clicam (CTR) e assistem (retenção).
- Com esses números não dá para saber se o problema dos longos é a capa e o título (pouco clique) ou o vídeo (pouca retenção). Para isso faltam, de cada vídeo longo: impressões, CTR, duração média e o gráfico de retenção (Studio → Analytics → Alcance e Engajamento).

## O que fazer

1. **Ligar cada Short ao vídeo longo** com o "vídeo relacionado" do Short (YouTube Studio → o Short → Detalhes → Vídeo relacionado). Vira um botão no próprio Short que leva ao longo. É a principal ponte entre os dois.
2. **Short como porta de entrada:** o Short resolve a promessa dele (regra de `06-metodo/ganchos.md`), e a última frase aponta a pergunta maior que só o longo responde (ex.: "e três líderes brasileiros morreram em nove meses").
3. **Título do longo pensado para a busca:** com poucos inscritos, quem acha o vídeo é quem pesquisa. "Pistola de infarto" tem procura (vídeos em espanhol e inglês com 75 mil a 3,9 mi). O termo precisa estar no título.
4. **Capa do Short:** escolher no app um quadro sem legenda ou subir uma capa feita com `scripts/video/capa_short.py`. A atual mostra "NUMA" sobre o rosto.
5. **Medir antes de mudar:** com o CSV de retenção de um longo, a skill `yt-retention` mostra onde as pessoas saem.
