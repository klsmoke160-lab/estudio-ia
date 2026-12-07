# Capas do Mistère: o padrão do rosto no centro

> Data: 2026-12-07 · Tipo: análise · Status: vigente

**Resumo:** as 4 capas mais vistas do Mistère (prints `prints/2026-12-06-mistere-capas-1..8.jpg`) não usam foto em duotom nem grupo de pessoas: usam **um rosto real só, grande, em cor natural**, sobre fundo vermelho-escuro ou preto, com documentos e polaroides inclinados nos lados. Texto é pouco ou nenhum. Este doc complementa `2026-12-06-capas-mistere-canal.md`.

## As 4 capas do topo (aba "Em alta")

| Views | Título | O que tem na capa |
|---|---|---|
| 896 mil | O Que a Mídia Ignorou Dos Arquivos do Epstein | Rosto de Epstein grande no centro, cor natural; à direita um documento real inclinado com tarjas; à esquerda um símbolo em vermelho; legenda pequena embaixo ("Todos Arquivos Revelados"). Fundo vermelho. |
| 816 mil | Quando o Governo Encobriu Uma Seita Satânica | Militar à esquerda, cor natural, tarja preta nos olhos (é o vilão); à direita 2 linhas em serifa: "MUITO PIOR" branco, "QUE EPSTEIN" vermelho; símbolo vermelho embaixo. Fundo preto. |
| 799 mil | A Conspiração Mais Assustadora do Mundo | Rosto no centro, cor natural, recortado; um selo de cada lado. Sem texto. Fundo vermelho com faixas. |
| 654 mil | A CIA Encontrou um Fantasma no Brasil | Rosto (pintura) no centro, cor natural; duas polaroides inclinadas nos lados com fotos em preto e branco. Sem texto. Fundo vermelho. |

## O padrão

1. **Um rosto só**, grande (ocupa quase a altura toda), recortado e em **cor natural**. É o rosto que se lê a 336 px.
2. **Fundo vermelho-escuro** com borda preta (vinheta), ou preto puro.
3. **Lados:** documento real, polaroide inclinada (5° a 10°) ou símbolo. Podem passar por trás ou pela frente do rosto.
4. **Texto:** nenhum, ou 2 linhas curtas em serifa (branco em cima, vermelho embaixo), ou uma legenda pequena embaixo.
5. **Tarja nos olhos só em vilão.** Vítima nunca leva tarja.

## Como aplicamos

- Script: `scripts/video/capa_rosto.py` (recorte com rembg, fundo, polaroides, texto).
- Primeira capa feita assim: Challenger (`04-projetos/2026-12-07-challenger-cabine/capa/capa-R1.json` e `capa-R2.json`).
- Não usamos selos de agência (CIA, NASA) nas nossas capas: ver regra em `06-metodo/capa.md`.
