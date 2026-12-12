# Vídeo novo: a fuga de Alcatraz

> Data: 2026-12-12 · Tipo: anotação · Status: esperando a narração do dono

**Resumo:** o dono deixou a escolha do tema comigo, e escolhi a fuga de Alcatraz de 1962, o recomendado da lista do niche finder. A pesquisa saiu do arquivo do FBI (17 partes no archive.org) e o roteiro de 15 minutos está pronto, em 3 partes para o DarkPlanner.

## O que foi feito

- **Pesquisa:** `03-referencias/analises/2026-12-12-fuga-de-alcatraz.md`. O fbi.gov e o vault.fbi.gov bloqueiam acesso automático (403 e Cloudflare), mas o item `Alcatraz-FBI` do archive.org tem as 17 partes com OCR e PDF. Achei as páginas com o remo, os pacotes com 79 fotos, o colete inteiro de Cronkhite Beach, o teletipo em que o diretor das prisões diz que eles "devem ter se afogado" quatro dias depois, e o relatório do navio Norefjell. A análise lista a página de cada um para o marca-texto.
- **Para achar a página certa:** `pdftotext -f N -l N alcatrX_text.pdf -` em cada página do PDF com camada de texto do archive.org e busca por palavra-chave. O `_djvu.txt` não tem quebra de página.
- **Conferido em outras fontes:** Wikipedia (por um agente de leitura), FBI 2007, NPR, cobertura do estudo de Delft (2014) e da foto do Brasil e da carta de 2013.
- **Corrigido no roteiro depois da conferência:** 34 presos (não 36) em 14 tentativas; tirei a "arma de brinquedo" (a fonte não liga ao assalto de Columbia), o primeiro nome do agente Price (não confirmado), a "fazenda" da foto do Brasil e as datas de morte da carta de 2013 (as fontes divergem).
- **Projeto:** `04-projetos/2026-12-12-fuga-de-alcatraz/`, com README (3 ganchos, 10 títulos, cuidados), `roteiro-completo.txt` (2.300 palavras, 13 capítulos) e as partes 1, 2 e 3 para o DarkPlanner no modo `--leve`, com pronúncia dos nomes em inglês só na voz.

## Próximo passo

Esperar a narração do dono. Depois: baixar as partes 4, 5, 11 e 13 do arquivo (PDF), marcar as frases, buscar fotos do governo dos EUA (NPS, Bureau of Prisons), plano, render, capa minimalista e publicação.
