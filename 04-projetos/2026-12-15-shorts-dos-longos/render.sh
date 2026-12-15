#!/usr/bin/env bash
# Renderiza os 8 shorts a partir dos vídeos longos (versão final ou de envio).
# Uso: bash 04-projetos/2026-12-15-shorts-dos-longos/render.sh <pasta_com_os_videos> [nome ...]
# Os vídeos na pasta: tonkin.mp4 iceberg.mp4 testes.mp4 biblia.mp4 challenger.mp4 bohemian.mp4 koch.mp4 dyatlov.mp4
# Sem nomes, renderiza todos os que estiverem na pasta. Saída em <pasta_com_os_videos>/shorts/.
set -e
cd "$(dirname "$0")/../.."
V="$1"; shift || true; OUT="$V/shorts"; mkdir -p "$OUT"
um() { # nome projeto início fim linha1 linha2
  [ -n "$SO" ] && [[ " $SO " != *" $1 "* ]] && return 0
  [ -f "$V/$1.mp4" ] || { echo "falta $V/$1.mp4"; return 0; }
  python3 scripts/video/short_doc.py "04-projetos/$2" "$V/$1.mp4" "$3" "$4" "$OUT/$1-short.mp4" "$5" "$6" --cinema
}
SO="$*"
um tonkin     2026-11-22-golfo-de-tonkin           1.4   38.6  "GOLFO DE TONKIN, 1964"  "O ATAQUE QUE NÃO HOUVE"
um iceberg    2026-11-23-iceberg-das-conspiracoes  1.4   30.3  "ESTÁ ASSINADO"          "O PLANO PARA CULPAR CUBA"
um testes     2026-11-23-testes-biologicos         1.4   41.8  "O EXÉRCITO DOS EUA"     "SOLTOU BACTÉRIAS NAS CIDADES"
um biblia     2026-12-01-biblia-do-diabo           1.4   38.0  "A BÍBLIA DO DIABO"      "O LIVRO DE 75 QUILOS"
um challenger 2026-12-07-challenger-cabine         1.4   36.8  "CHALLENGER, 1986"       "O QUE A NASA ACHOU NO MAR"
um bohemian   2026-12-09-bohemian-grove            427.3 471.9 "NIXON NA FITA SECRETA"  "O QUE ELE DISSE DO GROVE"
um koch       2026-12-09-karl-koch                 2.7   44.7  "O HACKER DO NÚMERO 23"  "SUICÍDIO?"
um dyatlov    2026-12-11-passo-dyatlov             222.7 264.9 "PASSO DYATLOV, 1959"    "CORTARAM A BARRACA POR DENTRO"
