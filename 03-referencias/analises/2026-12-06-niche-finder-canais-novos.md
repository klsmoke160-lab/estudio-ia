# Niche finder: segunda rodada (06/12)

> Data: 2026-12-06 · Tipo: análise · Status: concluída (título e capa); gancho pendente, falta o arquivo dos vídeos

**Resumo:** segunda rodada do `scripts/video/niche_finder.py`, um dia depois da primeira. Foram 1.777 canais conferidos e 39 passaram, 12 deles novos em relação a 05/12. A novidade é a fórmula "o que aconteceu nos últimos minutos", que se repete em três idiomas. O canal mais parecido com o Rasura é um canal novo que lê arquivos oficiais de OVNI do Pentágono.

## Como foi rodado

```bash
python3 scripts/video/niche_finder.py 03-referencias/modelagem/2026-12-06-niche-finder
```

Os filtros e os termos são os mesmos da primeira rodada (`03-referencias/analises/2026-12-05-niche-finder-canais-novos.md`). Tabela completa em `03-referencias/modelagem/2026-12-06-niche-finder/tabela.md`. A folha `capas.jpg` fica fora do git.

## Os 12 canais que entraram hoje, com a capa conferida

| Idioma | Canal | Inscritos | Melhor vídeo | Views | Capa | Serve ao Rasura? |
|---|---|---|---|---|---|---|
| EN | The Archivist Files | 147 | I Went Through All 8 Pentagon UFO Releases. Some Still Don't Add Up. | 23 mil (7 dias, 3 vídeos) | **real** (quadro do vídeo oficial, círculo vermelho, "2 OF 521") | **Sim, é o formato do Rasura** |
| DE | Hinter Dem Vertrag | 1.410 | Der wahre Grund, warum Deutschland 1990 Königsberg ablehnte – es war nicht nur das Geld | 277 mil | **real** (Kohl, mapa com X vermelho, "BONN SAGTE NEIN") | Sim: documento e diplomacia |
| DE | Raumzeitkapsel | 116 | Gagarins letzter Flug: Was in der letzten Minute wirklich geschah | 26 mil (5 dias) | **real** (Gagarin, "SEINE LETZTE MINUTE") | Sim: fórmula dos últimos minutos |
| EN | Past Fortress | 332 | When the Nazi from Schindler's List Was Hanged | 148 mil (4 vídeos, mediana 39,5 mil) | parece IA | Só o título |
| ES/EN | Secretos del Abismo | 3.130 | The Iceberg of Russia's Most Disturbing Mysteries… | 322 mil | mistura, rosto de IA | Não: mesma rede do El Lado Prohibido (iceberg) |
| DE | Wahre Ikonen Doku | 1.210 | Erzherzog Ludwig Viktor — Der vergessene Habsburger… | 34 mil | retrato pintado, fundo de IA | Só o título |
| FR | Mystères Oubliés | 238 | Le Comte de Saint-Germain : l'homme qui ne mourait jamais (2h) | 18 mil | IA | Não |
| EN | Williams History | 107 | What Investigators Discovered at the Florida Learjet Crash Site | 18 mil | IA | Não |
| FR | Ainsi Ça S'est Passé 3D | 179 | Ce que les 7 passagers du Learjet 60 ont ressenti… | 23 mil | render 3D | Não |
| EN | British Tools Uncovered | 5.280 | Why Is Lidl Selling £250 Power Tools for £49? | 658 mil | real | Não: fora do nicho (ferramentas) |
| EN | UNFOLDR STORIES | 990 | The Dark Story of Eetha | 541 mil | cena de filme | Não: filme indiano |
| DE | Erdkunde ohne Zensur | 2.009 | So ist das WAHRE LEBEN in RUSSLAND… | 152 mil | parece IA | Não: fora do nicho |

Os outros 27 já estavam na rodada de 05/12. Os destaques continuam: Hadalogy (Challenger, 2,2 milhões), Fita Final e AfterRadar (Learjet), orbis historias (Segunda Guerra, 636 mil). Cinco canais de ontem saíram porque passaram de 21 dias.

## O que se repete

1. **"Os últimos minutos" (novo nesta rodada).** Aparece em três idiomas, sempre em canal novo e com acidente real:
   - DE: "Air France 447: Was in den letzten 4 Minuten WIRKLICH geschah" (Sekundengenau);
   - DE: "Gagarins letzter Flug: Was in der letzten Minute wirklich geschah" (Raumzeitkapsel);
   - FR: À la Seconde Près (Learjet, 249 mil), cujo nome do canal já é a fórmula.

   Estrutura: [nome do caso] + "o que aconteceu nos últimos X minutos" + "de verdade". A capa traz a pessoa real, um relógio ou contagem e um círculo vermelho.
2. **"Eu li os arquivos oficiais" (The Archivist Files).** O narrador promete ter lido todos os lotes de um documento oficial e avisa que "alguns ainda não fecham". É exatamente a promessa do Rasura, com 23 mil views em 7 dias e 147 inscritos. Na capa, um número grande ("2 OF 521") e o quadro do próprio documento, com um círculo vermelho.
3. **"O verdadeiro motivo" com documento diplomático (Hinter Dem Vertrag).** "Der wahre Grund…, es war nicht nur das Geld": a explicação oficial e a escondida. Na capa, o rosto do político, um mapa e a frase curta da decisão.
4. **Segunda Guerra e Learjet seguem fortes** em todos os idiomas, como em 05/12.

## Como levar para o Rasura (estrutura, nunca o conteúdo)

As fórmulas abaixo servem para os próximos vídeos. Cada título só entra depois que os documentos do caso forem lidos (regra de `06-metodo/ganchos.md`):

- **Últimos minutos:** "[Caso]: o que os documentos dizem dos últimos [N] minutos". Serve para caso com relatório oficial com horário: transcrição de cabine, laudo, inquérito.
- **Li os arquivos:** "Li os [N] documentos de [caso]. [Número] ainda não fecham." O número na capa sai do que foi contado de verdade.
- **O verdadeiro motivo:** "O verdadeiro motivo de [decisão oficial], e não foi [motivo conhecido]", só quando um documento mostrar esse motivo.

## Para a próxima vez

- Rodar a cada 2 ou 3 semanas. Duas rodadas seguidas repetem 70% dos canais.
- Para o gancho, falta o arquivo dos vídeos (o YouTube bloqueia o download daqui). Prioridade: The Archivist Files e Raumzeitkapsel.
