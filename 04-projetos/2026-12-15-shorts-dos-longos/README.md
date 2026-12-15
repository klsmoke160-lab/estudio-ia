# Shorts dos 8 vídeos longos que ainda não tinham short

> Data: 2026-12-15 · Tipo: projeto · Status: trechos, ganchos e textos prontos; esperando os vídeos longos para renderizar

**Resumo:** um Short em pé (1080×1920) para cada vídeo longo pronto sem Short: Tonkin, Iceberg, Testes biológicos, Bíblia do Diabo, Challenger, Bohemian Grove, Karl Koch e Dyatlov. Cada um é um trecho da própria narração, cortado com `scripts/video/short_doc.py` (legenda grande no tempo de cada palavra, marca Rasura e gancho no topo, cartão "vídeo completo no canal"). Os vídeos longos não estão no container (mídia fica fora do git); o dono manda os arquivos e o `render.sh` faz os 8.

## Como renderizar

1. Pôr os vídeos numa pasta com estes nomes: `tonkin.mp4`, `iceberg.mp4`, `testes.mp4`, `biblia.mp4`, `challenger.mp4`, `bohemian.mp4`, `koch.mp4`, `dyatlov.mp4`. Serve a versão final ou a de envio (720p): o `short_doc.py` agora leva qualquer 16:9 a 1920×1080 antes do recorte.
2. `bash 04-projetos/2026-12-15-shorts-dos-longos/render.sh <pasta>` (ou com nomes, para fazer só alguns: `… <pasta> dyatlov koch`).
3. Conferir cada Short (primeiro quadro, legenda no tempo da fala, cartão final) antes de entregar.

Os tempos saem de `audio/timeline_novo.json` de cada projeto, que já estão no tempo do vídeo final. Teste feito em 15/12 com um vídeo falso de 720p: 1080×1920, 42,6 s, legenda sincronizada.

## Os 8 Shorts

O gancho é a primeira frase do trecho (regra de Shorts em `06-metodo/ganchos.md`: começa no acontecimento, se entende ouvindo uma vez). As alternativas ficam anotadas para um segundo Short do mesmo vídeo.

### 1. Golfo de Tonkin (1,4–38,6 s, 37 s)
- **Gancho escolhido:** "Naquela noite, não houve ataque nenhum." É a frase do estudo da NSA, e a contradição vem no primeiro segundo.
- Alternativas: "O sonar ouvia o som rápido de torpedos. Só que o som vinha dos próprios navios." (capítulo O que o sonar ouvia, 176–220 s); "Com aquela resolução, a guerra cresceu sem nunca ter sido declarada."
- **Topo:** GOLFO DE TONKIN, 1964 / O ATAQUE QUE NÃO HOUVE
- **Título:** O ataque que levou os EUA à guerra nunca aconteceu
- **Descrição:** Em 4 de agosto de 1964, dois navios americanos passaram horas atirando contra um inimigo no escuro. Um estudo secreto da própria NSA concluiu: não houve ataque nenhum. Vídeo completo no canal. #GolfoDeTonkin #Vietnã #DocumentosSecretos

### 2. Iceberg das conspirações (1,4–30,3 s, 29 s)
- **Gancho escolhido:** "Em 13 de março de 1962, o general mais graduado dos Estados Unidos assinou um plano para explodir um navio americano e culpar Cuba."
- Alternativas: "Isso não é teoria da conspiração. Está escrito, assinado e guardado no Arquivo Nacional."; o nível 5 do iceberg (530–559 s).
- **Topo:** ESTÁ ASSINADO / O PLANO PARA CULPAR CUBA
- **Título:** O plano assinado para explodir um navio americano e culpar Cuba
- **Descrição:** A Operação Northwoods existiu, foi assinada pelo chefe do Estado-Maior Conjunto e ficou 35 anos em segredo. Onde termina a conspiração verdadeira? Vídeo completo no canal. #Northwoods #TeoriaDaConspiração #Documentos

### 3. Testes biológicos (1,4–41,8 s, 40 s)
- **Gancho escolhido:** "Em 1977, o Exército dos Estados Unidos entregou ao Senado uma lista." E logo: "Não era uma lista de inimigos."
- Alternativas: "ninguém viu" no metrô de Nova York (454–516 s); "Em português simples: lugares onde havia gente."
- **Topo:** O EXÉRCITO DOS EUA / SOLTOU BACTÉRIAS NAS CIDADES
- **Título:** A lista de cidades onde o Exército dos EUA soltou bactérias
- **Descrição:** Washington, São Francisco, Key West, Nova York. Em 1977, o próprio Exército entregou ao Senado a lista de testes "envolvendo domínio público". Vídeo completo no canal. #GuerraBiológica #Documentos #EUA

### 4. Bíblia do Diabo (1,4–38,0 s, 37 s)
- **Gancho escolhido:** "Este livro pesa setenta e cinco quilos." O primeiro quadro é o próprio livro.
- Alternativas: o incêndio de 1697 e o livro jogado pela janela (468–514 s); a página do diabo (267–346 s).
- **Topo:** A BÍBLIA DO DIABO / O LIVRO DE 75 QUILOS
- **Título:** O livro de 75 quilos com o retrato do diabo
- **Descrição:** O Codex Gigas tem páginas de quase um metro e, perto do fim, um retrato do diabo numa página inteira. A lenda diz que foi escrito numa noite. Os documentos contam outra coisa. Vídeo completo no canal. #CodexGigas #BíbliaDoDiabo #Mistério

### 5. Challenger (1,4–36,8 s, 35 s)
- **Gancho escolhido:** "Dois minutos e quarenta e cinco segundos." O número da carta da NASA, e termina em "Alguém precisa ligar cada um com a mão."
- Alternativas: a reunião da noite anterior (966–1093 s); a transcrição falsa (802–876 s).
- **Topo:** CHALLENGER, 1986 / O QUE A NASA ACHOU NO MAR
- **Título:** A carta da NASA sobre a cabine do Challenger
- **Descrição:** A cabine levou 2 minutos e 45 segundos para cair no mar. No fundo, os mergulhadores acharam 4 pacotes de ar de emergência: 3 tinham sido ligados. Vídeo completo no canal. #Challenger #NASA #Documentos
- Cuidado: o texto não diz que estavam conscientes; diz o que a carta registra.

### 6. Bohemian Grove (427,3–471,9 s, 45 s)
- **Gancho escolhido:** "Nixon gravava as conversas do Salão Oval." Cena e documento na mesma frase.
- Alternativas: a câmera escondida de 2000 (614–694 s); "Julho." (abertura).
- **Topo:** NIXON NA FITA SECRETA / O QUE ELE DISSE DO GROVE
- **Título:** O que Nixon disse do Bohemian Grove quando achava que ninguém ouvia
- **Descrição:** Numa fita de 1971, Nixon fala do clube que ele frequentava. Não é o que a teoria do ritual conta. Vídeo completo no canal. #BohemianGrove #Nixon #Documentos
- Cuidado: o trecho cita que houve um insulto, sem repetir a palavra.

### 7. Karl Koch (2,7–44,7 s, 42 s)
- **Gancho escolhido:** "Junho de 1989. Uma floresta no norte da Alemanha Ocidental. A polícia encontra um carro abandonado entre as árvores." Termina em "Muita gente até hoje não acredita."
- Alternativas: os 75 centavos de Clifford Stoll (273–350 s); "Karl não estava preso. Ele era a testemunha." (549–598 s).
- **Topo:** O HACKER DO NÚMERO 23 / SUICÍDIO?
- **Título:** O hacker que vendeu segredos ao KGB e apareceu morto numa floresta
- **Descrição:** Karl Koch, 23 anos, obcecado pelo número 23, foi testemunha do maior caso de espionagem da Alemanha em 15 anos. A polícia disse que foi suicídio. Vídeo completo no canal. #KarlKoch #KGB #Hacker

### 8. Passo Dyatlov (222,7–264,9 s, 42 s)
- **Gancho escolhido:** "No dia vinte e seis de fevereiro, os voluntários encontraram a barraca na encosta." Vai até as pegadas de meia e de pé descalço.
- Alternativas: a abertura com o documento de 1959 (3–52 s); a placa de neve de 2021 (674–750 s).
- **Topo:** PASSO DYATLOV, 1959 / CORTARAM A BARRACA POR DENTRO
- **Título:** Por que eles cortaram a própria barraca?
- **Descrição:** Nove esquiadores, 30 graus abaixo de zero. A barraca foi cortada por dentro e eles saíram quase sem roupa e sem sapato. O documento soviético de 1959 conta o resto. Vídeo completo no canal. #PassoDyatlov #Mistério #URSS
