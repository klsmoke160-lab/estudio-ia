# Documentos do vídeo JFK

> Data: 2026-12-06 · Tipo: projeto · Status: em uso no vídeo longo; falta o telegrama original de outubro de 1963

**Resumo:** documentos originais que entram na tela, com a fonte e a licença de cada um. As imagens (JPG, cerca de 4,7 MB) ficam em `/home/user/mk/jfk/docs-png/`, fora do git; os PDFs originais estão em `/home/user/mk/jfk/docs/` e `/home/user/mk/jfk/pdf/`. Todos são documentos do governo dos EUA, em domínio público.

| Arquivo | O que é | Capítulo | Fonte |
|---|---|---|---|
| `katzenbach-1963-11-25.jpg` | Memorando de Katzenbach a Moyers, 25/11/1963: "The public must be satisfied that Oswald was the assassin" (item 1); carimbo do Departamento de Justiça de 21/05/1965 | O público precisa se convencer | Internet Archive, item `nsia-KatzenbachMemo`, arquivo "Katzenbach Memo 07.pdf" |
| `joannides-1963-01-17.jpg` | Memorando da CIA de 17/01/1963 pedindo carteira de motorista de Washington com nome falso para Joannides: alias "Howard Mark GEBLER", nascido em 05/07/1922, profissão "Attorney"; o pedido veio de um telegrama da JM/WAVE | Howard | CIA Reading Room C07176723 (liberado em 27/05/2025), cópia no Internet Archive `cia-readingroom-document-07176723` |
| `joannides-1963-01-23-permit.jpg` | Memorando de 23/01/1963: segue anexa a carteira n.º 2385261; Joannides está na JM/WAVE | Howard | CIA Reading Room C07172804 (`cia-readingroom-document-07172804`) |
| `cia-1035-960-p1.jpg`, `-p2.jpg` | Despacho 1035-960, 01/04/1967, "Countering Criticism of the Warren Report". Página 1: "falsely alleging that Lee Harvey Oswald worked for us" e "countering and discrediting the claims of the conspiracy theorists". Página 2: usar "liaison and friendly elite contacts (especially politicians and editors)" e "propaganda assets" | A guerra da narrativa | CIA Reading Room C00352448 (`cia-readingroom-document-00352448`); carimbo "Release in full 1998" |
| `dimona-1963-06-15-p1.jpg` | Telegrama 938 do Departamento de Estado, 15/06/1963: a carta a Ben-Gurion | A estrela azul | NSArchive, Briefing Book 671, Doc 33 |
| `dimona-1963-07-04-p1.jpg`, `-p2.jpg` | Telegrama 193, 04/07/1963: a carta a Eshkol (cópia rosa, baixa resolução; usar como textura com zoom lento) | A estrela azul | NSArchive, Doc 35 |
| `dimona-1963-08-19-p1.jpg` | Telegrama 204 da embaixada em Israel, 19/08/1963: a resposta de Eshkol | A estrela azul | NSArchive, Doc 40 |
| `relatorio-capa.jpg` | Capa do relatório da Câmara, 30/11/2026 | Abertura e "Por que só agora" | oversight.house.gov |
| `relatorio-p30-maturing.jpg` | Página com o telegrama "maturing effect" | Abertura e "O homem que a CIA não conhecia" | Relatório, p. 30 do PDF |
| `relatorio-p31-angleton.jpg` | Diálogo de Angleton com Goldsmith (1978): "No." | As respostas dos chefes | Relatório, p. 31 do PDF |

## Fotos

Pasta: `/home/user/mk/jfk/img/` (fora do git).

| Arquivo | O que é | Capítulo | Fonte e licença |
|---|---|---|---|
| `CE697-limusine.jpg` | Kennedy, Jacqueline e o casal Connally no carro aberto, em Dallas, cor (6202×5050) | Dallas | Arquivo Nacional, naId 488845519, "CE 697-698 Photographs of the Presidential limousine": prova oficial da Comissão Warren, marcada pelo Arquivo como sem restrição de uso. O autor da foto não está identificado no registro |
| `CE698-desfile-main-street.jpg` | O carro visto de cima, no meio da multidão, cor | Dallas | Mesmo registro (Commission Exhibit No. 698) |
| `CE698-pb-com-legenda.jpg` | A mesma foto em P&B, com a legenda "Presidential limousine in Dallas motorcade" | Dallas (mostrar como prova) | Mesmo registro |
| `lovefield-ST-C420-51-63.jpg` | O casal Kennedy desce do Air Force One em Love Field, na manhã de 22/11/1963, cor (3095×3150) | Dallas (primeira imagem) | Cecil Stoughton, fotógrafo da Casa Branca; Biblioteca Kennedy pelo Arquivo Nacional (naId 6816409), sem restrição. Obra do governo dos EUA: domínio público |
| `Lee_Harvey_Oswald_1963.jpg` | Oswald preso, 23/11/1963 | Vários | Polícia de Dallas / Comissão Warren, domínio público (Wikimedia Commons) |
| `John_F._Kennedy,_White_House_color_photo_portrait.jpg` | Retrato oficial de Kennedy | Vários | Casa Branca, domínio público |
| `dulles.jpg` | Allen Dulles (1280×1613) | O público precisa se convencer | Wikimedia Commons, "Allen w dulles.jpg", governo dos EUA, domínio público |
| `Jack_Ruby_1963_Mugshot.jpg` | Ficha policial de Jack Ruby, 1963 | Dallas; O psiquiatra de Ruby | Wikimedia Commons, fotógrafo da polícia sem crédito, domínio público |
| `Richard_M_Helms.jpg` | Richard Helms (321×450, pequena) | As respostas dos chefes | Wikimedia Commons, foto da CIA, domínio público |
| `Aerial_view_of_Dealey_Plaza,_CE876.jpg` | Vista aérea da praça Dealey (514×614, pequena) | Dallas; A cabeça | Comissão Warren, prova CE 876, domínio público |
| `James_Jesus_Angleton.jpg` | Angleton (238×305, muito pequena) | As respostas dos chefes | Wikimedia Commons; licença ainda não conferida |

Também no Arquivo Nacional, no registro "[Kennedy, John F.] 2-Motorcade" (naId 7460630, 235 páginas, sem restrição), estão os depoimentos ao FBI de testemunhas da praça: Jean Hill, Arnold Rowland (que viu um homem com rifle na janela), Victoria Adams e outras. Bom material para o capítulo "A cabeça".

## Páginas do relatório da Câmara

Pasta: `/home/user/mk/jfk/rel/pNN.jpg` (fora do git), páginas do PDF `house-task-force-2026.pdf` a 200 dpi (1700×2200). Os trechos grifados no vídeo foram achados com `/home/user/mk/jfk/acha.py`, que lê o texto com posição (`pdftotext -bbox`) e devolve a página e as caixas de cada linha. Páginas usadas: 1, 6, 10, 15, 16, 17, 21, 22, 23, 26, 27, 28, 29, 30, 31, 32, 33, 34, 36, 38 e 39. A lista completa de trechos e caixas está em `motor/plano.py`.

## Filmagens

| Arquivo | O que é | Fonte e licença |
|---|---|---|
| `/home/user/mk/jfk/film/*.mp4` (11 trechos, 720×480 recortados para 700×466, sem áudio) | Trechos do documentário "Years of Lightning, Day of Drums" (1964): posse de 1961, Casa Branca, discursos, crise dos mísseis (fotos aéreas, navios), Castro, desfile de Moscou, chegada a Love Field e carreata em Dallas, jornais do mundo com a notícia, velório no Capitólio, cortejo, enterro e chama eterna | Agência de Informação dos EUA (USIA), obra do governo dos EUA, domínio público. Internet Archive, item `gov.ntis.ava11312vnb1` (marcado como publicdomain). Traz crédito de distribuição da Embassy Pictures, mas a obra é do governo. Os pontos de cada cena estão em `motor/plano.py` e os cortes de cena em `film/*.cuts` |

Ficou de fora de propósito: o filme de Zapruder e fotos de agências (AP, UPI) e de jornais de Dallas, que têm dono.

## Faltando

- Telegrama original da CIA de outubro de 1963 ("maturing effect"): não foi achado no Internet Archive. Enquanto isso, usar a página 30 do relatório.
- Foto de Angleton em resolução boa, com licença conferida.
- O Wikimedia limita downloads em série (erro 429). O catálogo do Arquivo Nacional funciona: `catalog.archives.gov/proxy/records/search?q=...&limit=20` (com limite acima de 20, a busca falha).
