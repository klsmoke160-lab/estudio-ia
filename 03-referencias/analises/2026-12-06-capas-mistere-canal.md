# Capas do canal Mistère: o padrão dos vídeos que mais deram views

> Data: 2026-12-06 · Tipo: análise · Status: vigente

**Resumo:** 8 prints da aba Vídeos do Mistère (ordem "Em alta"), enviados pelo dono como referência das capas dos vídeos dele. Ao todo, cerca de 60 capas. O padrão é foto real em duotom vermelho e preto, de 1 a 4 palavras em serifa reta (a 1.ª linha branca e a 2.ª vermelha), uma seta vermelha desenhada à mão e, nos maiores sucessos, um documento ou selo como prova. O Rasura passa a seguir esse padrão com `scripts/video/capa_mistere.py`.

Prints: `03-referencias/analises/prints/2026-12-06-mistere-capas-1.jpg` a `-8.jpg`.

## Os mais vistos (views quando o print foi feito, em 06/12/2026)

| Views | Título | O que a capa mostra |
|---|---|---|
| 896 mil | O Que a Mídia Ignorou Dos Arquivos do Epstein | Rosto do Epstein em close, documento datilografado com tarjas pretas, ídolo em vermelho; texto pequeno "Todos Arquivos Revelados" |
| 816 mil | Quando o Governo Encobriu Uma Seita Satânica | General com tarja nos olhos; "MUITO PIOR / QUE EPSTEIN" em serifa (branco / vermelho); pentagrama vermelho |
| 799 mil | A Conspiração Mais Assustadora do Mundo | Rosto no centro, selos da NASA e da CIA dos lados; sem texto |
| 654 mil | A CIA Encontrou um Fantasma no Brasil | Rosto de soldado, selo da CIA, duas fotos polaroide; sem texto |
| 482 mil | A Religião do Anticristo | "SATURNO" vermelho, enorme, em serifa condensada |
| 466 mil / 419 mil | Icebergs (Brasil; teorias da conspiração) | Iceberg vermelho (ver referência 09) |
| 400 mil | MKULTRA: O Projeto Mais Macabro da CIA | "MKULTRA" vermelho gigante atrás, selo do projeto sobre a bandeira do Brasil |
| 387 mil | Ele Expôs Como o Governo Espiona Sua Vida | Snowden + bandeira dos EUA + selos de agências; sem texto |
| 380 mil | A Seita do Caso Máscaras de Chumbo | "SEITA" vermelho gigante, dois rostos em P&B, figura encapuzada |
| 355 mil | Blackrock | Logo vermelho + globo nas mãos |
| 301 mil | Os Documentos Proibidos do Massacre de Columbine | Foto em duotom vermelho; "Porque eles / mentiram?" em serifa branca |

Menos vistos (de 39 mil a 150 mil): mais texto, capa toda vermelha sem rosto ou só um símbolo ("MENTIRA" sobre as torres, a pirâmide, "BU_HA").

## O que se repete

1. **Paleta:** só preto, vermelho e branco. A foto vira duotom (sombras pretas, meios-tons vermelhos, luzes rosadas) ou fica em P&B sobre fundo vermelho.
2. **Rosto real em close**, à direita ou no centro, reconhecível em 336×189. Tarja preta nos olhos de quem é "vilão" ou anônimo, nunca da vítima.
3. **Texto curto em serifa reta**, estilo Times, às vezes condensada: de 1 a 4 palavras, com a 1.ª linha branca e a 2.ª vermelha ("MUITO PIOR / QUE EPSTEIN"). Uma palavra só, gigante e vermelha, quando ela é o tema ("SATURNO", "SEITA", "MKULTRA").
4. **Seta vermelha desenhada à mão**, curva, apontando para a prova ou o rosto ("O MAIOR JACK DA HISTÓRIA", "ELE É UM ELEFANTE", "ESSA P*RRA NÃO EXISTE").
5. **Prova na capa:** documento com tarja ou selo de agência (CIA, FBI, NASA). Os dois maiores sucessos têm prova visível.
6. Nada de fonte sem serifa grossa; o "creme + Anton" que o Rasura usava não aparece no Mistère.

## Como o Rasura aplica

- Script: `scripts/video/capa_mistere.py capa.json saida.jpg`. Ele gera a capa 1280×720 e a prévia em 336×189.
- Fonte: Liberation Serif (`05-biblioteca/fontes/serif-reta.ttf`, licença SIL OFL 1.1), condensada em 86%.
- **Selos de agências: não usar.** O selo da CIA é do governo, mas a lei dos EUA (50 U.S.C. 403m) proíbe usá-lo de forma que sugira aval da agência. No lugar dele vai o **documento real com marca-texto amarelo**, que é o diferencial do Rasura e cumpre o papel de prova.
- Nada de imagem de IA: o rosto é foto real, com fonte e licença anotadas no projeto.
- Primeira aplicação: capas `capa-M1` ("A CIA / MENTIU", Oswald e o "No." de Angleton) e `capa-M2` ("ELE / EXISTIA", Kennedy e o memorando com o nome falso "Howard Mark GEBLER") do vídeo do JFK.

## Foi feito à mão? (conferido em 09/12, pelos prints 1 a 4)

Sem os arquivos originais não dá para ter certeza. Pelo que se vê:

- **Montagem à mão com fotos e selos reais (a maioria, e os maiores sucessos):** Epstein com o documento datilografado com tarjas, o general com tarja ("MUITO PIOR QUE EPSTEIN"), o rosto entre os selos da NASA e da CIA, Snowden com a bandeira e os selos, as duas fotos P&B de "SEITA", o selo do MKULTRA sobre a bandeira, Columbine, o político com o pentagrama, Bin Laden ("ELE É UM ELEFANTE"), John Norman e o "MAIOR JACK DA HISTÓRIA". Texto em serifa, setas desenhadas e tarjas são feitos à mão.
- **Com cara de IA ou 3D:** o ídolo com chifres ao lado do Epstein, o soldado de "A CIA Encontrou um Fantasma no Brasil" (parece pintura), o cubo preto com o anel de "SATURNO", os icebergs vermelhos, a caveira com um computador no lugar do cérebro e o globo nas mãos de "BlackRock". Podem ser banco de imagens ou render 3D, mas o acabamento liso é típico de IA.
- **Diferença para o Acervo R:** no Mistère, a imagem central dos maiores sucessos é quase sempre uma foto real de pessoa ou documento. A IA fica nos elementos de fundo e nos icebergs. No Acervo R, a IA aparece no centro de várias capas (`2026-12-09-acervo-r-capas-e-titulos.md`).
