# Challenger: lista de documentos e imagens

> Data: 2026-12-07 · Tipo: projeto · Status: completa (v1)

**Resumo:** origem e licença de cada documento, foto e filme usado no vídeo do Challenger. Tudo é obra do governo dos EUA (NASA ou Comissão Presidencial), em domínio público. Não há imagem gerada por IA nem imagem de restos humanos.

## Filme

| Arquivo | O que é | Fonte | Licença |
|---|---|---|---|
| `/home/user/mk/chal/film/inv.mp4` (fora do git, 423 MB) | "STS-51L: Challenger Investigation", fita VTV-26 de documentação da NASA para a Comissão Rogers, 29 min. Mostra a plataforma, o lançamento, a fumaça na junta, a análise quadro a quadro, a ruptura, a busca no mar e os destroços no hangar. | archive.org `51-L_challenger_investigation` | Domínio público (NASA) |

## Documentos

| Arquivo | O que é | Fonte |
|---|---|---|
| `/home/user/mk/chal/pdf/pg/p*.jpg` | Páginas 1, 31, 32, 84, 94, 96, 102, 105, 106, 108, 151, 160 e 261 do PDF, a 200 dpi | Report of the Presidential Commission on the Space Shuttle Challenger Accident, vol. 1 (1986), archive.org `reporttopreside00unit` |
| `docs/rogers-p261-memo-boisjoly.jpg` | Memorando de R. M. Boisjoly a R. K. Lund, de 31/07/1985 | Idem, p. 261 do PDF |
| `/home/user/mk/chal/web/shot/kerwin-full.png` | Captura da página "Challenger Crew Report", com a carta de J. P. Kerwin a R. H. Truly | nasa.gov/missions/space-shuttle/sts-51l/challenger-crew-report |
| `/home/user/mk/chal/web/shot/trans-full.png` | Captura da transcrição da fita da cabine | nasa.gov/missions/space-shuttle/sts-51l/challenger-crew-transcript |
| `/home/user/mk/chal/web/shot/feyn-full.png` | Captura do apêndice F de R. P. Feynman | nasa.gov/history/rogersrep/v2appf.htm |

As caixas de marca-texto das capturas foram medidas no próprio navegador (Range.getClientRects) e as das páginas do PDF, com `motor/acha.py`.

## Fotos (NASA Image and Video Library)

| Código | O que é |
|---|---|
| S85-44253 | Retrato oficial da tripulação (`img/tripulacao-S85-44253.jpg`) |
| 51L-S-029 | Café da manhã antes do lançamento, 28/01/1986 |
| S86-30460 | Tripulação no Centro Espacial Kennedy, 09/01/1986 |
| 51L-10147 | Gelo na plataforma de lançamento, 28/01/1986 |
| 51L-10096 | Fumaça preta na decolagem (0,445 s) |
| 51L-S-156 | Decolagem |
| 51L-S-002 | Controle da missão em Houston |
| 51L-10162 | Recuperação da primeira peça do foguete esquerdo, março de 1986 |
| 51L-S-127 | Cerimônia em memória, Houston, 31/01/1986 |
| S86-28889 | Membros da Comissão Rogers no Centro Espacial Kennedy, 14/02/1986 |
| S71-52264 | Joseph P. Kerwin |
| S79-36527 | Richard H. Truly |
| S85-41239 | Christa McAuliffe |
| S85-36539 | Ronald McNair |
| S85-40173 | Dick Scobee |
| S85-40174 | Michael Smith |
| S86-25183 | Treino de fuga de emergência. **Atenção:** a NASA credita a foto a Keith Meyers, do New York Times; pode ter direito autoral. Está no vídeo v1; trocar por foto da NASA antes de publicar, se possível |
| S85-41447 | McAuliffe de capacete num T-38, 03/10/1985 (capa R4) |
| S85-46260 | Emblema da tripulação STS-51-L (capa R3; fundo branco recortado pelo `capa_rosto.py`) |
| KSC-2015-1214 | Memorial dos astronautas, Centro Espacial Kennedy, 28/01/2015 |

As fotos baixadas ficam em `/home/user/mk/chal/img/` (fora do git). Só o retrato da tripulação, usado nas capas, está no projeto.

## Logo

- Logo da NASA ("meatball"), arquivo vetorial `NASA_logo.svg` do Wikimedia Commons, só na capa R3, a pedido do dono. É domínio público como imagem, mas o uso é protegido (14 CFR 1221): não pode sugerir apoio da NASA. Fica em `/home/user/mk/chal/simb/` (fora do git).

## Música

Mixkit (licença livre do Mixkit), da `05-biblioteca/musica/mixkit`: echoes (Andrew Ev), piano horror (Francisco Alvear) e tapis (Eugenio Mininni).
