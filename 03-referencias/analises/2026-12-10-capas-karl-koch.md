# Capas de referência: Karl Koch e hackers da Guerra Fria

> Data: 2026-12-10 · Tipo: análise · Status: vigente

**Resumo:** o dono achou ruins as capas J1 e J2 do Karl Koch, que seguiam o modelo do JFK, e pediu referências. Busquei no YouTube, em português, inglês e espanhol, as capas dos vídeos longos sobre o caso e sobre hackers que estouraram. As que mais funcionam no caso põem o rosto do Karl no centro, a pirâmide dos Illuminati ao lado e a floresta ao fundo, com pergunta curta ou sem texto. Folha de contato: `2026-12-10-capas-karl-koch-folha.jpg`.

## Busca

`yt-dlp ytsearch` com 6 buscas, só vídeos com mais de 4 minutos, ordenados por views. Termos: "karl koch hacker", "karl koch hacker kgb documentário", "cuckoo's egg clifford stoll hacker", "hacker kgb illuminati 23", "hacker que invadiu o pentágono" e "hacker alemão kgb".

## Vídeos do mesmo caso

| Vídeo | Canal | Views | O que a capa mostra |
|---|---|---|---|
| The Hacker Who Chased the Illuminati and Was Found Burned in a Forest (JpH7k7iVbNc) | File X | 1,69 mi | Rosto do Karl no centro, fundo vermelho-escuro com floresta e fogo, pirâmide com olho, papéis pregados, texto "WHAT DID HE KNOW?" embaixo |
| He tracked down KGB hackers… because of 75 cents (hhkFT0EgT6o) | Sylvqin | 1,34 mi | O apresentador, "-$0.75 KGB" grande. É a linha dos 75 centavos, centrada no Stoll |
| How 75 Cents Exposed a Russian Spy Operation (0NCqpRiprnQ) | Thinker | 626 mil | Maquete 3D com a etiqueta "SECRET SPY" |
| O caso Koch, versão em espanhol (4R7qw-ldCV0) | PeriodistaNoSoy | 522 mil | Rosto em close iluminado de vermelho, pirâmide com olho à esquerda, fogo à direita, "¿QUÉ SABÍA?" |
| The Hacker Who Hunted the Illuminati… (21MF8OMBcRE) | File Zero | 356 mil | Rosto no centro, pirâmide com círculo vermelho à esquerda, floresta escura com carro abandonado à direita, "THE HACKER OF THE ILLUMINATI" |
| Absolute Mad Lads - Karl Koch (Jg5b3Be-ldo) | Count Dankula | 385 mil | A foto real de 1985 (a mesma do Commons) ao lado da estrela soviética, "THE KGB HACKER" |

## O que se repete

1. **O rosto do Karl grande no centro.** Aparece em 4 das 5 capas do caso, sempre de frente e sério ou meio sorrindo, em cima de vermelho-escuro.
2. **A pirâmide com o olho** à esquerda, muitas vezes com um círculo vermelho. É o sinal visual dos Illuminati.
3. **A floresta**, com fogo ou o carro abandonado, sempre do lado oposto à pirâmide.
4. **Texto:** uma pergunta curta ("O QUE ELE SABIA?") ou nenhum texto. A linha dos 75 centavos usa o número grande.
5. O rosto das capas mais vistas parece retocado ou gerado. O Rasura não usa IA: entra a foto real de 1985 (Schnittwerk, CC BY-SA 4.0), recortada.

## Aplicado no Rasura

Padrão "rosto no centro" (`capa_rosto.py`), conforme `06-metodo/capa.md`:

- **R1 (principal):** Karl recortado da foto real no centro, sobre vermelho-escuro com textura de floresta. À esquerda, polaroide da pirâmide da nota de um dólar, com o olho circulado de vermelho. À direita, polaroide da floresta (*Redwood Saga*, 1940). Texto "O QUE ELE / SABIA?". O vídeo responde: ele já tinha contado tudo à polícia, e o roteiro discute quem ganharia com o silêncio dele.
- **R2 (teste):** o mesmo sem texto, com o recorte do artigo de Stoll ("nuclear, sdi, kh-11, norad") grifado embaixo à direita.

**Limite:** a foto de 1985 tem só 614 px, então o rosto não pode crescer muito sem borrar.

**Título:** o título escolhido tem a mesma estrutura do vídeo de 1,69 mi ("o hacker que caçava os Illuminati" + "encontrado queimado numa floresta"). Isso confirma a escolha. Vale a regra de levar a estrutura, nunca o conteúdo.
