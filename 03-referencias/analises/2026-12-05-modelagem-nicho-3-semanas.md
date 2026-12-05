# Modelagem: o nicho do Rasura nas últimas 3 semanas

> Data: 2026-12-05 · Tipo: análise · Status: concluída (título e capa); gancho pendente, falta o arquivo dos vídeos

**Resumo:** busca de vídeos longos publicados entre 14/11 e 05/12/2026 no nicho de mistério, história sombria e documentos, em português, espanhol e inglês (15 buscas, 536 vídeos, 187 dentro das 3 semanas). Separados os que mais passaram da média do próprio canal e analisados título e capa pelo método de `06-metodo/modelagem.md`. Saem três fórmulas de título, um padrão de capa e títulos do Rasura nessas fórmulas.

## Coleta

```bash
python3 scripts/video/modelar_canais.py 03-referencias/modelagem/2026-12-05-nicho-3-semanas --dias 21 --longos --por-busca 40 --min-views 20000 \
  --busca "pt:documentos secretos" --busca "pt:mistério não resolvido documentário" --busca "pt:o caso que ninguém explica" \
  --busca "pt:arquivos desclassificados" --busca "pt:história sombria documentário" --busca "pt:o que aconteceu com" \
  --busca "pt:segredo do governo revelado" --busca "es:documentos desclasificados" --busca "es:misterio sin resolver documental" \
  --busca "es:la historia oculta" --busca "en:declassified documents" --busca "en:unsolved mystery documentary" \
  --busca "en:the dark history of" --busca "en:what really happened" --busca "en:cia files"
```

A tabela completa (30 vídeos) está em `03-referencias/modelagem/2026-12-05-nicho-3-semanas/tabela.md`. A idade vem da página do canal ("há 2 sem."), então é aproximada em dias.

## Os que valem para o Rasura

Fora do nicho e deixados de lado: fofoca (Tinelli), marca (Billabong), futebol, relacionamento, episódio de TV (48 Hours), true crime de podcast e as capas "ÚLTIMA HORA" com imagem de IA (Costa Rica, Chapala).

| Múltiplo | Views | Idade | Canal | Título | Capa |
|---|---|---|---|---|---|
| 500x | 48 mil | 8 d | Beyond the Crime Scene (EN) | Groom Vanished on His Wedding Day in 1988 – 30 Years Later, His Bride Got a Call From His Old Number | cartaz "MISSING" com foto 3×4 + igreja |
| 317x | 53 mil | 7 d | Forgotten Ohio (EN) | What Really Happened Inside Ohio's Salt Mine Under Lake Erie | foto de satélite com círculo vermelho, "2,000 FT DOWN", mapa do estado |
| 225x | 225 mil | 21 d | World's Most (EN) | Inside The Dark History of The Illuminati | imagem de IA, "IN PLAIN SIGHT" |
| 173x | 21 mil | 8 d | TioMid (PT) | O ICEBERG DEFINITIVO DAS TEORIAS DA CONSPIRAÇÃO \| PARTE 1 | montagem de rostos e símbolos, muito texto |
| 94x | 90 mil | 8 d | Arquivos Proibidos (PT) | 7 Regras Absurdas que os Agentes do Mossad Precisam Seguir | rosto na sombra + "MOSSAD" |
| 53x | 124 mil | 13 d | Memória Das Cidades (PT) | Como a Milícia Nasceu no Rio de Janeiro - Documentário Completo | paisagem + palavra única "MILÍCIA" |
| 30x | 105 mil | 5 d | Voz dos Contos (PT) | Como Era REALMENTE Viver em uma Senzala em 1870? | imagem de IA, "DENTRO DA SENZALA" |
| 28x | 637 mil | 21 d | Dustmind (ES) | Josef Mengele: los 30 años que se escondió en Sudamérica \| Documental | cartaz "SE BUSCA" + navio + rosto, "¿POR QUÉ NUNCA LO ATRAPARON?" |
| 18x | 57 mil | 3 d | History Express (EN) | The Dark History of Dhanushkodi - The Horrifying Night of 1964 and the City That Sank… | trem na tempestade, nome + ano |
| 18x | 33 mil | 12 d | Relatório da Noite (PT) | O Homem Que Derreteu? O Mistério Brasileiro de João Prestes Filho | foto antiga + "ATACADO POR ETs?" |
| 17x | 31 mil | 14 d | Relatório da Noite (PT) | O Escoteiro Que Foi Buscar Ajuda e Nunca Mais Voltou | rosto + "41 ANOS SEM RESPOSTA" |
| 17x | 49 mil | 14 d | Sobering Stories (EN) | The Jim Jonestown Files: What The CIA Left Behind | foto P&B + "MK-ULTRA" em vermelho |
| 13x | 418 mil | 21 d | Memórias Western (PT) | A História Sombria de Reinhard Heydrich — O Único Nazista que Até Hitler Temia | foto P&B + "1942 HEYDRICH" amarelo + "O HOMEM QUE HITLER TEMIA" |
| 13x | 27 mil | 8 d | Último Registro (PT) | 3 Homens Desapareceram no Ártico. 33 Anos Depois, Encontraram Suas Fotografias | foto antiga dos três + balão + "33 ANOS DEPOIS" amarelo |

**Cuidado com o múltiplo:** os três primeiros vêm de canais com mediana de 95 a 1.000 views; o múltiplo alto é real, mas o número de views ainda é pequeno. Os mais seguros como modelo são os que juntam múltiplo e volume: Mengele (637 mil, 28x), Heydrich (418 mil, 13x), Milícia (124 mil, 53x), Mossad (90 mil, 94x).

## Título: três fórmulas

1. **Fato + "N anos depois" + descoberta concreta.** "Desapareceu em 1988 – 30 anos depois, a noiva recebeu uma ligação do número dele"; "3 homens desapareceram no Ártico. 33 anos depois, encontraram suas fotografias"; "Mengele: os 30 anos que se escondeu". A descoberta é um objeto (fotografia, ligação, documento), não um adjetivo. **É a fórmula mais repetida no topo e a mais natural para um canal de documentos.**
2. **"O que realmente aconteceu em / Por dentro de" + lugar ou coisa concreta.** Mina de sal sob o lago Erie, senzala em 1870, Illuminati. Promete entrar num lugar fechado.
3. **"Os arquivos de X: o que [órgão] deixou para trás" / "A história sombria de X — o único que…"** Jonestown Files, Heydrich. Nome próprio forte e um documento ou superlativo verificável.

Em comum: nome próprio, ano ou número nas primeiras palavras; 8 a 15 palavras; a parte que importa cabe antes de uns 60 caracteres. Listas ("7 regras", "25 lendas") aparecem, mas com volume menor.

## Capa: o padrão do topo

- **Documento como objeto:** cartaz de desaparecido (MISSING), cartaz de procurado (SE BUSCA), foto antiga com borda de papel, foto de satélite com círculo vermelho. É exatamente o material do Rasura.
- **Número grande em amarelo ou branco:** "2,000 FT DOWN", "33 ANOS DEPOIS", "41 ANOS SEM RESPOSTA", "1942". O número da capa não repete o título; completa.
- **2 a 4 palavras.** Exceção: a do iceberg (muito texto) e a do caso Nakashima.
- **Um rosto ou um lugar, não os dois competindo.** Quando há rosto, ele é de foto real antiga (Heydrich, os três do Ártico, Mengele).
- **Destaque vermelho em um ponto só:** círculo no mapa, etiqueta MISSING, palavra MK-ULTRA.
- Várias capas do topo são de IA (Illuminati, Senzala, Thanksgiving, Costa Rica, Chapala). **No Rasura não:** regra do dono, só imagem real.

## Aplicado ao Rasura

Títulos nas fórmulas (fatos já conferidos nos projetos do Rasura):

- Fórmula 1: **"Em 1950, Soltaram Bactérias sobre São Francisco de Propósito. 27 Anos Depois, o Exército Entregou a Lista ao Senado"** (versão curta: "Soltaram Bactérias numa Cidade em 1950. 27 Anos Depois, Veio a Lista").
- Fórmula 1: **"O Livro Foi Jogado de um Castelo em Chamas em 1697. 300 Anos Depois, Você Pode Ler Cada Página"** (Codex Gigas: incêndio de 1697 e digitalização da Biblioteca Nacional da Suécia).
- Fórmula 3: **"Os Arquivos do MKUltra: o Que a CIA Não Conseguiu Destruir"** (a ordem de destruir é de 1973; os papéis que sobraram apareceram em 1977). Conferir as datas no projeto antes de usar.
- Fórmula 2: **"O Que Realmente Aconteceu em [lugar]"** para o próximo caso com um lugar fechado (mina, base, hospital, arquivo).

Capa do Rasura no padrão: o documento real como objeto (lista, cartaz, página, mapa), um número grande em amarelo ("27 ANOS DEPOIS", "75 KG", "1697"), no máximo 4 palavras, um círculo ou etiqueta vermelha num ponto só. A capa-A da Bíblia do Diabo ("75 KG" + foto de 1929) já está nesse padrão; a dos testes biológicos pode ganhar a lista do Senado como objeto e "27 ANOS DEPOIS".

## Gancho (camada 3): pendente

O YouTube não deixa baixar vídeo deste servidor. Para analisar o gancho, os mais úteis para o dono mandar são: Mengele (Dustmind), Heydrich (Memórias Western), Ártico (Último Registro), mina de sal (Forgotten Ohio) e Jonestown Files (Sobering Stories). Com os arquivos: `uv run python scripts/video/gancho.py`.
