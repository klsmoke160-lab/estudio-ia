# Aprendizados

> Data: 2026-10-22 · Tipo: dados · Status: vigente

**Como usar:** uma entrada por aprendizado, a mais nova no topo: data, projeto, o que aconteceu e o que fazer da próxima vez. Quando o aprendizado vira um número fixo, ele sobe para [regras.md](regras.md) e aqui fica só o link.

<!-- Modelo:
## AAAA-MM-DD — título curto
- **Projeto:** 04-projetos/AAAA-MM-DD-tema
- **O que aconteceu:**
- **Da próxima vez:**
-->

## 2026-12-08 — rosto de pessoa só por regra de frase
- **Projeto:** 04-projetos/2026-12-08-pistola-de-infarto
- **O que aconteceu:** no `doc_motor`, as fotos de pessoas estavam no POOL do capítulo, que é sorteado. Na v1 apareceu Colby quando a narração falava de Lumumba, JK no ataque cardíaco de Jango e Kilgallen na história de Marley. Para quem assiste, isso diz que a pessoa errada é a da história.
- **Da próxima vez:** no POOL, só documentos, filmes e fotos sem rosto conhecido. O rosto entra por uma regra `R` na frase que fala da pessoa. Depois do `edl`, liste as cenas com rosto e a legenda de cada uma e confira antes de renderizar.

## 2026-11-17: fundo sintético soa como zumbido

- O "fundo" do `doc_motor.py` (dois senos graves de 55 e 82,5 Hz mais ruído marrom) soa como um ronco contínuo no fone. O dono reclamou de "som de fundo ruim".
- Agora o plano aceita `ESTILO["trilha"]=[(arquivo, capítulo onde começa, ganho em dB), ...]`, com música de verdade. Cada faixa entra no seu capítulo, a passagem entre elas dura 3 s, e a música abaixa sozinha sob a voz (`sidechaincompress`).
- **Nível bom:** música nas pausas cerca de 17 dB abaixo da voz. Para uma faixa de -15 LUFS, o ganho fica perto de -15 a -19 dB.
- **Músicas:** `05-biblioteca/musica/mixkit/` (licença Mixkit, livre para vídeo monetizado).

## 2026-11-17: não mexer no timbre da voz da DarkPlanner

- O dono ouviu a voz "dobrada" de novo, mesmo sem o eco. No teste A/B/C, o original da DarkPlanner soou limpo, e as duas versões com de-esser e equalização soaram dobradas.
- A medição não acha cópia atrasada. O efeito vem do de-esser do ffmpeg, que muda cerca de 16% da energia o tempo todo, somado à equalização sobre uma voz sintética comprimida a 64 kbps.
- Regra: o `tratar_narracao.py` agora só faz `highpass=f=60`, as pausas e o volume. Não use eco, de-esser nem equalização na voz da DarkPlanner.
- Quando o dono reclamar do som e a medição não achar nada, mande trechos curtos A/B/C (original, atual e alternativa) e pergunte qual soa errado. Foi o que achou a causa aqui.

## 2026-11-17: limitador forte "dobra" a voz no vídeo

- Mesmo sem filtros na voz, o dono ouvia "duas vozes juntas" só no vídeo completo. Nos trechos de voz pura, não.
- **Causa provável:** a mixagem passava por um limitador a -6 dBFS (`alimiter=limit=0.5`), que agia em 27% da fala, cortando até 4,5 dB. Depois vinha outro limitador para chegar a -14 LUFS.
- **Agora:** sem limitador no meio da mixagem. No final há só um limitador suave em -1 dB, e o alvo de volume vem do plano (`ESTILO["lufs"]`). Para a voz da DarkPlanner, que já sai em -16 LUFS, use -16: quase nada é limitado.
- **Testes:** voz, música e efeitos isolados (vídeos de 45 s) soavam iguais, porque a música fica cerca de 28 dB abaixo da voz quando ela fala. A trilha não era a causa.

## 2026-12-09 — pauta: conferir o que já foi feito antes de sugerir

Antes de sugerir tema, listar `04-projetos/` e cortar o que já virou vídeo ou é variação dele. O dono recusou 5 rodadas porque repetiam MKUltra, Northwoods etc. ou eram amplas demais. O que ele aceita: mistério ou conspiração conhecida, com cerimônia ou cena forte, para o Rasura separar prova de lenda.

## 2026-12-09 — narração: o dono prefere o áudio do DarkPlanner sem tratamento

No Bohemian Grove, o dono ouviu a versão tratada (filtro de graves, pausas alongadas e loudnorm) e pediu o original. Por padrão, usar `tratar_narracao.py --original` (só alinha) e mandar a versão tratada apenas se ele pedir. Depois ele pediu o áudio "não tratado" de vez: o padrão para ele passa a ser `voz_original=True` no ESTILO do plano (voz como veio do DarkPlanner, sem normalizar nem limitar a mixagem final; trilha e efeitos por baixo). Também: letreiro de tela cheia com mais de cerca de 25 caracteres sai da tela na fonte do `doc_motor`; quebrar em duas linhas com `\n` ou encurtar.
