# Niche finder: canais novos em 5 idiomas

> Data: 2026-12-05 · Tipo: anotação · Status: concluída

**Resumo:** o dono pediu um niche finder: canais do nicho (documentário, mistério, segredos ocultos) com o primeiro vídeo há 3 semanas ou menos, só vídeos longos, performando bem, em PT, ES, EN, DE e FR. Criado `scripts/video/niche_finder.py`; a rodada achou 32 canais em 1.742 conferidos. Análise em `03-referencias/analises/2026-12-05-niche-finder-canais-novos.md`.

## O que foi feito

- O script lê a página pública de vídeos de cada canal: inscritos, total de envios, vídeos longos com views e idade. O caminho interno do YouTube (dados da aba "Sobre") foi bloqueado pelo classificador e não foi usado.
- Ajustes depois da primeira rodada: canal grande com total de envios desconhecido entrava (filtro de no máximo 45 envios); canal em outro idioma entrava (detector de idioma pelos títulos); temas fora do nicho entravam (palavras do nicho e lista de exclusão); alemão saía como inglês ("was" e "in" estavam no inglês).
- **Defeito sério:** com `youtube:lang=fr` ou `de`, o yt-dlp lia "68 k vues" como 68 views. O francês dava zero canais. Agora a busca lê os números em inglês.
- Opção `--reusar` para refiltrar sem repetir a busca (os dados ficam em `brutos.json`).
- Capas conferidas uma a uma: 13 com foto real, as outras com IA, 3D, desenho ou jogo.

## Para a próxima vez

- Rodar de novo daqui a 2 ou 3 semanas: o que é novo hoje já não passa no filtro de idade.
- Learjet e Segunda Guerra dominaram esta rodada; Challenger (2,2 mi) é o tema com documento mais forte para o Rasura.
