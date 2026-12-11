# Aula de thumbnail: Project Dark 10K, módulo 9, aula 1

> Data: 2026-12-11 · Tipo: análise · Status: vigente

**Resumo:** o dono mandou prints dos slides 02 a 15 (o 08 não veio) de uma aula paga sobre thumbnail para canal dark. A aula ensina que a capa decide o clique, que o cérebro passa a capa por 4 filtros em 1 segundo e que capa e título contam metades diferentes da mesma história. Virou checklist no `06-metodo/capa.md` e foi aplicada na capa do Karl Koch (R3).

## Fonte

- Curso "PROJECT DARK 10K", módulo 9, aula 1 (15 slides). Prints enviados pelo dono em 11/12, sem texto junto.
- Slides recebidos: 02 a 07, 09 (só o fim) e 10 a 15. O slide 08 não veio; pelo 09, devia ser a primeira metade da "anatomia".
- Próxima aula do curso: "Como criar thumbnail no ChatGPT e Gemini". Essa parte não vale para o Rasura, que só usa imagem real (regra do `AGENTS.md`).

## O que cada slide diz

**02, os 4 pilares da aula:** por que o clique acontece; os gatilhos; a anatomia de uma boa capa; os erros que matam o CTR.

**03, a capa decide:** "ninguém assiste sem antes clicar". No canal dark, sem rosto e sem nome conhecido, a capa pesa mais que em canal de rosto.

**04, CTR:** CTR = cliques ÷ impressões. O comum fica entre 2% e 10%. O clique sozinho não basta: se a capa promete o que o vídeo não entrega, a retenção cai e o YouTube para de mostrar o vídeo. CTR e retenção andam juntos.

**05, os 4 filtros em 1 segundo:**
1. **Notar:** contraste, cor e tamanho fazem o olho parar.
2. **Entender:** uma ideia só, lida de relance.
3. **Sentir:** a capa provoca uma emoção.
4. **Querer saber:** fica uma pergunta aberta.

**06, gatilho da curiosidade:** mostrar a pergunta e esconder a resposta. Capa e título contam metades diferentes: a imagem mostra o "quê", o título dá o "por quê" (ou o contrário). Recursos: silhueta, área borrada, seta apontando para algo escondido. Nunca entregar o final na capa.

**07, gatilho da emoção (tabela):**

| Emoção | Como aparece na capa |
|---|---|
| Mistério | silhuetas, sombras, borrado |
| Medo | vermelho, sinais de alerta |
| Surpresa | números enormes, antes × depois |
| Ganância | valores em dinheiro |
| Injustiça | vilão em destaque, contraste entre lados |

**09, anatomia (itens 3 e 4, os únicos visíveis):** elemento de curiosidade (seta ou área borrada apontando a pergunta) e contraste com respiro (fundo escuro, uma cor viva, espaço vazio). Pelo resumo do slide 15, os itens 1 e 2 são ponto focal único e texto curto. Exemplo ilustrativo: "ELE / SUMIU" em caixa vermelha, com uma seta e uma caixa com "?".

**10, o texto, "menos é mais":**
- Funciona: 3 a 4 palavras no máximo; fonte grossa e fácil de ler; contraste alto com o fundo; complementa o título, não repete.
- Atrapalha: frase inteira ou parágrafo; letra fina ou cheia de enfeite; cor parecida com a do fundo; repetir o título.

**11, capa + título, um pacote só:** a capa dá a emoção (chama o olho, visual, rápido e instintivo); o título dá o contexto (o assunto, a promessa e as palavras-chave da busca). Exemplo: capa "ELE SUMIU" com silhueta e área borrada; título "O desaparecimento que ninguém conseguiu explicar". Uma metade provoca, a outra contextualiza, e nenhuma repete a outra.

**12, emoção sem mostrar o rosto (canal dark):** sem rosto do dono, a emoção vem de:
- personagem ou silhueta (emoção clara, mesmo de costas ou na sombra);
- objeto icônico (um item que conta a história sozinho: carta, chave, mapa, avião);
- cena de impacto (explosão, tempestade, multidão, ruína);
- número ou palavra-gatilho (valores, datas e palavras fortes viram o "rosto" da capa).

**13, erros que derrubam o CTR, com a troca certa:**

| Erro | Troca |
|---|---|
| Texto demais | até 3–4 palavras, grossas e legíveis |
| Várias ideias numa imagem | um ponto focal e uma mensagem |
| Cores apagadas, tudo igual ao fundo | contraste forte e uma cor de destaque |
| Clickbait que o vídeo não entrega | promessa que o vídeo cumpre |
| Repetir o título na capa | capa e título se completam |

**14, o teste final:**
1. Dá para entender a ideia em 1 segundo?
2. Tem um ponto focal claro, sem competição?
3. Lê bem no tamanho do celular?
4. Desperta curiosidade sem entregar a resposta?
5. O vídeo cumpre o que a capa promete?

**15, resumo:** a capa decide o clique; CTR e retenção andam juntos; o cérebro filtra em segundos (notar, entender, sentir, querer saber); um foco, texto curto, contraste forte e uma cor de destaque; sem rosto, usar silhueta, objeto, cena de impacto ou número.

## O que já batia com o método do Rasura

- Texto curto em duas cores, completando o título sem repetir (`capa.md`, passo 3).
- Conferir em 336×189 (`capa.md`, passo 4).
- Prometer só o que o vídeo cumpre (`ganchos.md`).
- Rosto real no centro: no Rasura, o "rosto" é o da pessoa do caso, não o do dono, o que já resolve o slide 12.

## O que muda

- **Um ponto focal só.** A R1 do Karl Koch tinha rosto, pirâmide e floresta disputando o olho. Polaroide a mais sai quando não serve à pergunta.
- **Fonte grossa.** A serifa reta normal ficava fina na miniatura. O `capa_rosto.py` passou a aceitar `"fonte"` (ex.: `serif-reta-negrito.ttf`).
- **A palavra-chave em tarja vermelha.** O 4.º item de uma linha (`true`) põe texto branco sobre tarja vermelha, como no exemplo "ELE SUMIU".
- **Seta ligando a pergunta à pista.** A seta sai do texto e aponta o objeto escondido, que fica em segundo plano.
- **O teste de 5 perguntas** entra no fim do `capa.md` e é feito em toda capa antes de entregar.

## Aplicação no Karl Koch

| Filtro | R1 (antiga principal) | R3 (nova) |
|---|---|---|
| Notar | rosto grande, vermelho; ok | igual, mais o bloco vermelho do "SABIA?" |
| Entender | três elementos competem | rosto + uma pista (a pirâmide) |
| Sentir | mistério | mistério e alerta (vermelho na palavra-chave) |
| Querer saber | pergunta solta | a seta liga a pergunta ao olho da pirâmide |
| Texto | 4 palavras, letra fina | 4 palavras, negrito, tarja |
| Título | "O Hacker Obcecado pelo Número 23 Sumiu no Dia 23": o título dá o fato (o 23), a capa dá a pergunta; nenhum repete o outro | igual |
| Promessa | o vídeo mostra o que Koch vendeu ao KGB e o que ele dizia saber dos Illuminati; não afirma além do que os documentos provam | igual |
