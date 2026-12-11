# Vídeo novo: Passo Dyatlov

> Data: 2026-12-11 · Tipo: anotação · Status: concluído

**Resumo:** o dono escolheu o Passo Dyatlov na segunda lista do niche finder de desaparecimentos. Pesquisa feita com a decisão original de 1959 e roteiro de 15 minutos pronto, em 3 partes para o DarkPlanner. A narração chegou no mesmo dia, e o vídeo foi montado, revisado e entregue com capa e texto de publicação.

## O que foi feito

- **Pesquisa:** `03-referencias/analises/2026-12-11-passo-dyatlov.md`. A base é a decisão de encerramento de 28/05/1959 (folhas 384 a 387 do volume 1 do processo, fac-símiles em domínio público no Commons), lida inteira no original russo. Ela confirma a frase da "força da natureza" (стихийная сила), os "dois erros de Dyatlov", a última foto por volta das 17h, o corte da barraca por dentro, as distâncias, os relógios e os ferimentos. Outras fontes: Wikipedia em inglês e russo (por um agente de leitura), TASS e Reuters (2020), Kommersant (demissão de Kuryakov), Gaume e Puzrin (2021), Moscow Times (artigo de Ivanov de 1990 e a frase de Yudin).
- **Cortado por falta de fonte:** "montanha morta" como tradução de Kholat Syakhl, "quadro 34" e o detalhe dos testes de batida de carro no estudo de 2021.
- **Projeto:** `04-projetos/2026-12-11-passo-dyatlov/`, com README (3 ganchos, 10 títulos, cuidados), `roteiro-completo.txt` (2.300 palavras, 12 capítulos) e as partes 1, 2 e 3 para o DarkPlanner no modo `--leve`.
- **Voz:** o `motor/darkplanner.py` do projeto ganhou um dicionário de pronúncia, que troca a grafia só no texto da voz (Thibeaux-Brignolle → Tibô-Brinhól e outros).

## Obstáculos

- O Commons voltou a limitar os pedidos (erro 429) no meio da busca de fotos; a busca das fotos do grupo fica para a etapa de imagens.
- O YouTube recusou o yt-dlp desde a rodada do niche finder; a pesquisa de capas de referência fica para depois da narração.

## Montagem (depois da narração)

- **Narração:** um áudio só, de 804,6 s. A transcrição (faster-whisper) bate 0,92 com o roteiro, e nenhuma frase falta.
- **OCR em russo:** instalei `tesseract-ocr-rus` pelo apt, porque o GitHub devolveu 403. Doc novo: `02-ferramentas/tesseract-ocr.md`. As caixas de cada linha das folhas 384–387, 370 e 301 viraram o marca-texto do `doc_motor`.
- **Filmes:** 6 do archive.org (Exército dos EUA). O "Arctic Night" era outro conteúdo (Berlim) e ficou de fora.
- **Erro achado na revisão:** a neve, com o tom forte de um canal só, virava um quadro vermelho ou azul liso. Troquei os filmes para preto e branco frio. Também tirei 3 rótulos que cobriam a lista de nomes.
- **Pegadinha do doc_motor:** `render` sem números refaz todos os planos. Para refazer só alguns, passe os índices (`render 23 24 25`).
- **Capa:** pesquisa das 16 capas mais vistas lendo a página de resultados do YouTube (o yt-dlp segue bloqueado). Feita com `capa_rosto.py`, com a barraca real circulada no lugar do rosto.
- **Pendente do dono:** copiar o autor dos mapas do Commons para a descrição (a API deu 429).
- **Capa minimalista (pedido do dono):** `capa-M1` (foto, círculo e "FUGIRAM / DE QUÊ?") virou a principal, e `capa-M2` (só foto e "DE QUÊ?") ficou para teste. Saíram o documento, a seta e a textura do fundo.
