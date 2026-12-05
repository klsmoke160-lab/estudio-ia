# Ganchos das referências: o primeiro minuto de 7 vídeos

> Data: 2026-12-05 · Tipo: análise · Status: concluída

**Resumo:** análise do primeiro minuto das referências enviadas pelo dono (01 a 08; a 05 e a 07 são o mesmo vídeo). Para cada uma: a primeira frase, quando a voz entra, o primeiro quadro, o texto na tela e a promessa. Saem cinco tipos de gancho que servem ao Rasura, quatro erros a evitar e um modelo de abertura para os próximos vídeos.

## Como foi feito

- Fonte: os arquivos de `03-referencias/_entrada/` (o YouTube bloqueia baixar vídeo e legenda deste servidor; ver `06-metodo/modelagem.md`, camada 3).
- `scripts/video/gancho.py`: primeiro minuto de áudio transcrito com Whisper ("small"), com o segundo em que a voz entra, e uma folha com um quadro a cada 3 s nos primeiros 30 s.
- A transcrição automática erra palavras (ex.: "para psicologia"). As frases abaixo foram conferidas no sentido, não letra por letra.
- **Não há números de desempenho destes vídeos** (múltiplo, retenção). A análise mostra como cada abertura é feita, não qual funcionou melhor.

## Vídeo por vídeo

| # | Voz entra | Primeiro quadro | Primeira frase (resumo) | Tipo de gancho | Texto na tela |
|---|---|---|---|---|---|
| 01 Poltergeist de Guarulhos | 0 s | página de documento | "…é de um fantasma no Brasil?" | pergunta | cartela com o título aos 6–9 s; "PARAPSICOLOGIA" depois |
| 02 Hector (médico) | 0 s | o próprio personagem falando, com legenda | "Em 1989 eu era a mesma pessoa… Por que a imprensa não foi perguntar pra mim?" | fala de arquivo com conflito | comentário escrito aos 15 s |
| 03 Dark Academy (bobo da corte) | 15,6 s | imagens soltas com música (urubus, onda, pintura, olhos) | "No meio de uma sala banhada por luzes douradas… um bufão… só que ele não está rindo." | cena descrita com contraste | nenhum |
| 04 Unabomber | 12 s | cartela "ATENÇÃO", fogo, fábricas | trecho do manifesto lido em voz alta, depois "entre 1978 e 1995… 16 bombas… três mortes e 23 feridos" | documento lido + números | "1978 e 1995" aos 27 s |
| 05/07 Prédio 7 | 0 s | entrevista de arquivo, cartaz do FBI | "Se você visitar o site do FBI, vai encontrar a lista dos mais procurados… o cartaz não menciona os ataques" | convite a conferir + contradição | cartela "AVISO" aos 18 s |
| 06 Lobisomem | ~40 s | criaturas com tinta vermelha até 18 s, depois preto | "Lobisomem sempre foi um tema que me fascinou desde a infância…" | memória pessoal | nenhum |
| 08 Short (casa na selva) | 0 s | soldado em 3D amarrando bambu (imagem gerada) | "Se você se perde na selva e amarra bambu no chão, você tem uma cama. Mas quando escurece…" | segunda pessoa + cadeia de "mas" | legenda palavra por palavra colorida; "ANIMAL MAIS MORTAL 700 MIL POR ANO" |

Observações por vídeo:

- **01:** a pergunta abre bem, mas os 50 s seguintes explicam termos ("psicocinese espontânea recorrente") antes de contar o caso. O caso de Guarulhos só é nomeado perto de 1 min. É o contexto antes do motivo para se importar.
- **02:** a melhor abertura do grupo para documentário. O espectador ouve o próprio personagem, em arquivo, com uma acusação e uma pergunta ("por que só cinco anos depois?"). O conflito está na primeira frase e a prova é a própria gravação.
- **03:** 15 s só de imagem e música é longo. A frase que entra é boa: uma cena concreta (festa, ouro, risadas) e um detalhe que contradiz a cena (o bobo não ri). A pergunta fica aberta sem ser dita.
- **04:** a abertura é o documento do caso (o manifesto), lido sobre imagens. Em 30 s chegam a data, a quantidade de bombas e de vítimas. É o modelo mais parecido com o Rasura. Os 12 s de cartela e imagem antes da voz pesam.
- **05/07:** o gancho é uma coisa que o espectador pode conferir sozinho hoje (o site do FBI) e uma contradição dentro dela (o cartaz sem os ataques). Funciona porque parece verificável. **A conclusão que o vídeo tira dessa contradição é teoria da conspiração; para o Rasura vale só a estrutura.**
- **06:** a voz entra perto de 40 s e começa pelo narrador ("me fascinou desde a infância"). É o caso oposto da regra de `06-metodo/ganchos.md`.
- **08:** cada frase resolve um problema e abre outro ("Então você… Mas…"), a cada 5 s, mais ou menos. Aos 25 s vem o número que vira o jogo: o mosquito mata 700 mil por ano, os tubarões uns 10. A imagem é gerada em 3D e não serve ao Rasura; a cadeia de frases serve.

## Os 5 tipos de gancho que servem ao Rasura

1. **A prova primeiro** (02, 04, 05). O primeiro quadro é o documento, a gravação ou o cartaz, e a primeira frase diz o que ele mostra. O Rasura já faz isso: "Em 1977, o Exército entregou ao Senado uma lista" e "Este livro pesa setenta e cinco quilos".
2. **A contradição dentro do documento** (05, 02). "O documento diz A, mas não diz B" ou "isso só apareceu cinco anos depois". É o tipo mais forte para um canal de documentos, porque a dúvida nasce do próprio papel.
3. **"Se você abrir X hoje, vai encontrar Y"** (05, 08). Põe o espectador dentro da história e mostra que dá para conferir. Ex.: "Se você abrir hoje o site da Biblioteca Nacional da Suécia, pode folhear página por página o livro que a lenda diz que o diabo terminou."
4. **Cena concreta com um detalhe fora do lugar** (03). Descrever a cena em duas frases e mostrar o que não combina com ela. Serve para casos em que existe foto, pintura ou relato de época da cena.
5. **Cadeia de "mas"** (08). Cada resposta abre um problema novo. Bom para Shorts e para o meio de vídeo longo (de uma descoberta para a próxima), sem prender a resposta de propósito.

## O que evitar (visto aqui)

- **Explicar termos antes do caso** (01). Primeiro o caso e o motivo para se importar; a definição entra quando for necessária.
- **Mais de 3 a 5 s sem voz nem texto que diga do que é o vídeo** (03 com 15 s, 04 com 12 s, 06 com quase 40 s). O Rasura já começa a voz sobre o primeiro quadro; manter.
- **Começar pelo narrador** (06): "eu sempre gostei", "hoje vou contar".
- **Cartela de "ATENÇÃO" ou "AVISO" antes da história** (04, 05). Se o tema pedir aviso de conteúdo, ele vai junto da primeira imagem, curto, sem parar a abertura.

## Comparação com as aberturas do Rasura

| Vídeo do Rasura | Tipo usado | O que já está certo | O que a análise sugere |
|---|---|---|---|
| Testes biológicos | prova primeiro | data, quem, documento oficial na primeira frase; o que está em jogo ("sem avisar ninguém") em 10 s | testar a contradição explícita: "a tabela chama isso de testes envolvendo domínio público. Domínio público eram pessoas." (já está no roteiro, pode subir para a segunda frase) |
| Bíblia do Diabo | prova primeiro (objeto e números) | coisa concreta, número que dá escala, lenda como promessa nos primeiros 30 s | fechar a abertura com o convite a conferir (tipo 3): o livro inteiro está digitalizado e qualquer um pode ver a página do diabo |

## Modelo de abertura para os próximos vídeos

Até 30 s, em quatro passos (ajustar à história):

1. **0–3 s:** o documento ou o objeto na tela e a frase que diz o que ele mostra (tipo 1). Voz já no primeiro quadro.
2. **3–15 s:** a contradição ou o detalhe fora do lugar (tipos 2 ou 4).
3. **15–25 s:** o que está em jogo, com um número real (pessoas, anos, quilos).
4. **25–30 s:** a pergunta que o vídeo vai responder, ou o convite a conferir (tipo 3). O título entra aqui, se entrar.

Continua valendo tudo de `06-metodo/ganchos.md`: três opções quando o dono pede roteiro, nada inventado, a promessa precisa ser cumprida pelo documento.
