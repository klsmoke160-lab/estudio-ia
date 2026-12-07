# Niche finder: terceira rodada (07/12)

> Data: 2026-12-07 · Tipo: análise · Status: concluída (título e capa); gancho pendente, falta o arquivo dos vídeos

**Resumo:** terceira rodada do `scripts/video/niche_finder.py`. Foram 1.743 canais conferidos e 40 passaram, 8 deles novos em relação às rodadas de 05/12 e 06/12. Duas pautas aparecem em vários canais ao mesmo tempo: a queda do Learjet na Flórida, com uma copiloto brasileira, em 4 canais e 3 idiomas, e o Challenger ("o que os mergulhadores acharam na cabine"), com 2,2 milhões de views. O Challenger é a melhor pauta para o Rasura, porque tem documentos e fotos oficiais da NASA em domínio público.

## Como foi rodado

```bash
python3 scripts/video/niche_finder.py 03-referencias/modelagem/2026-12-07-niche-finder
```

Os filtros e os termos são os mesmos das outras rodadas: canal com o primeiro vídeo longo há até 21 dias, sem Shorts, e pelo menos um vídeo com 10 mil views. Tabela completa em `03-referencias/modelagem/2026-12-07-niche-finder/tabela.md`.

## Os 8 canais que entraram hoje

| Idioma | Canal | Inscritos | Melhor vídeo | Views | Capa | Serve ao Rasura? |
|---|---|---|---|---|---|---|
| EN | nac | 2.100 | The Untold Story Of Family Friendly: What Really Happened? | 755 mil | real (o youtuber + logo) | Não: comentário de internet |
| EN | Velora True Crime | 2.040 | 90% Of People Couldn't Watch This Video Until The End | 754 mil | real (fichas policiais + foto da vítima) | Só o título (desafio ao espectador) |
| EN | Mensaje Interceptado | 348 | The COMPLETE History of the SS in 18 minutes | 98 mil | ilustração de IA | Não |
| ES | Verdad Alternativa | 107 | Un Camionero Argentino… Después Apareció Sin Memoria | 51 mil | IA | Só o título |
| DE | Was übrig blieb | 80 | Warum liegen noch immer 3 deutsche U-Boote… unter Hamburg? | 47 mil | IA | A pauta (resto de guerra escondido na cidade) |
| EN | Animal Secrets | 127 | The Mystery of Elephants… | 46 mil | IA | Não |
| ES | EL DÍA QUE TODO CAMBIÓ | 154 | Despegó sin flaps… Spanair JK5022 | 28 mil | parece IA | A fórmula do relatório de acidente |
| EN | Respectable on Tape | 333 | Killer Cop Has No Clue His Jail Visitor Is Wearing a Police Wire | 20 mil | IA | Não |

Dos 8, seis usam imagem de IA na capa, um padrão que o Rasura não segue.

## O que se repete na rodada inteira

1. **Queda do Learjet na Flórida com copiloto brasileira (notícia recente):** Fita Final (PT, 481 mil, "O melhor piloto do mundo teria salvado a copiloto brasileira?"), AfterRadar (EN, 400 mil), À la Seconde Près (FR, 249 mil) e Ainsi Ça S'est Passé 3D (FR, 23 mil). É pauta quente, mas ainda depende do relatório oficial de investigação. Só serve ao Rasura quando sair o relatório preliminar do NTSB.
2. **Challenger, "o que os mergulhadores acharam na cabine":** Hadalogy (EN, 2,2 milhões, canal de 21 dias), com cópia em alemão no Raumzeitkapsel (42 mil). A capa usa um quadro real da explosão, um círculo amarelo e a foto do astronauta. **É a pauta mais parecida com o Rasura:** os relatórios da NASA, as fotos e os filmes são domínio público, e há o documento oficial sobre a recuperação da cabine para grifar.
3. **Nazistas que viveram no Brasil:** Rostos da Segunda Guerra (PT, 56 mil, "Franz Stangl, o comandante de Treblinka que viveu no Brasil"). Há documentos de extradição e jornais da época.
4. **Fórmulas de título:** "o que realmente aconteceu", "o que X encontrou dentro de Y" e "os últimos N minutos" continuam em todos os idiomas.

## Próximo passo sugerido

Fazer um vídeo do Challenger no método do Rasura: "O que a NASA escreveu sobre a cabine do Challenger", com os documentos da NASA e da Comissão Rogers grifados e as fotos oficiais.
