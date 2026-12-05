# Modelagem de canais que estão performando bem

> Data: 2026-12-05 · Tipo: método · Status: vigente (título, capa e gancho, desde 05/12)

**Resumo:** regra permanente do dono. Toda vez que aparecer um canal ou um vídeo performando bem, analisar **o título, a capa e o gancho** (o primeiro minuto) dele e transformar o que funciona em modelo aplicado ao Rasura. O resto do vídeo e a estrutura do canal ficam de fora (decisão do dono em 05/12); a edição completa só é analisada quando ele mandar um vídeo pedindo isso. O que se copia é a estrutura; o conteúdo, a marca e o material com dono, nunca.

## Quando vale

- Sempre que uma pesquisa, uma busca de imagem ou uma análise trouxer um canal ou vídeo que passou muito da média do próprio canal. Não precisa de pedido.
- Sempre que o dono mandar um vídeo, um print ou um link de referência.

## "Performando bem" = múltiplo, não visualização

- **Múltiplo** = visualizações do vídeo ÷ mediana dos últimos 30 vídeos do canal.
  - 1x é normal; 10x é muito bom; acima de 50x é estouro.
  - Assim um canal pequeno que estourou entra ao lado de um gigante.
- Canal com mediana muito baixa infla o múltiplo: sempre mostrar as visualizações ao lado.
- Comparar sempre dentro do tema e do formato (longo com longo, Short com Short).

## Como coletar

```bash
python3 scripts/video/modelar_canais.py 03-referencias/modelagem/AAAA-MM-DD-tema \
  --busca "en:tema em inglês" --busca "es:tema em espanhol" --busca "pt:tema em português" \
  [--este-ano | --dias 21] [--longos | --curtos]
python3 scripts/video/modelar_canais.py 03-referencias/modelagem/AAAA-MM-DD-canal --canal https://www.youtube.com/@canal
```

Para achar **canais novos** que já estão performando (primeiro vídeo há até 3 semanas, só vídeos longos, 5 idiomas):

```bash
python3 scripts/video/niche_finder.py 03-referencias/modelagem/AAAA-MM-DD-niche-finder [--dias 21] [--min-views 10000]
```

Canal novo que estoura é o sinal mais forte de nicho com espaço: o público quer o tema e ainda não tem dono. Conferir cada canal antes de modelar (canal antigo que escondeu vídeos velhos passa como novo).

Do `modelar_canais.py` sai a tabela dos 30 maiores múltiplos, a capa de cada um e uma folha com as capas numeradas. Todo idioma vai com o prefixo (`pt:`, `es:`, `en:`): sem ele, o YouTube traduz os títulos estrangeiros para o inglês e a análise sai errada.

## As três camadas

### 1. Título

Para cada título que estourou, anotar:

- **Primeiras palavras:** coisa concreta (objeto, lugar, data, nome) ou adjetivo genérico?
- **Promessa:** o que o título diz que o vídeo vai mostrar (revelar o escondido, explicar, listar, comparar)?
- **Verbo de ocultação ou de revelação:** escondeu, nunca te contaram, desclassificado, ninguém conhece.
- **Número que dá escala:** anos, quilos, quantidade de itens, duração.
- **Formato:** pergunta de sim ou não, lista, "como X fez Y", "o dia em que", compilação longa.
- **Tamanho:** número de palavras e o que aparece antes do corte da tela do celular (cerca de 50 a 60 caracteres).

**Saída:** a fórmula ("[coisa concreta] + [promessa de revelar]") e de 3 a 5 títulos do Rasura nessa fórmula. Cada um promete só o que o documento prova (regra de `ganchos.md`).

### 2. Capa

Olhar a folha `capas.jpg` inteira antes de escrever, e anotar para as 5 a 10 maiores:

- **O que ocupa a capa:** objeto real, rosto, documento, cena, desenho ou imagem de IA.
- **Escala:** tem pessoa ou objeto conhecido para mostrar o tamanho?
- **Quantidade de texto:** nenhum, 2 a 4 palavras, frase longa. O texto repete o título ou acrescenta algo?
- **Cor:** a paleta dominante e a cor do destaque (vermelho, amarelo).
- **Direção do olhar:** seta, círculo, rosto olhando para o objeto.
- **Leitura em miniatura:** reduzir a 336×189 e ver se ainda se entende.

**Comparar o grupo de cima com o grupo de baixo da tabela:** o que as de 50x+ têm e as de 2x não têm. É isso que vale modelar, não a média.

**Saída:**
- duas capas do Rasura no padrão encontrado: uma principal e uma para o "Testar e comparar" do YouTube Studio;
- só imagem real, nunca imagem de IA nem desenho com cara de IA (regra do dono);
- a fonte e a licença de cada imagem usada.

### 3. Gancho (o primeiro minuto)

**De onde vem o vídeo:** o YouTube bloqueia baixar vídeo e legenda deste servidor. O gancho só é analisado com o arquivo: o dono manda o vídeo (ou o primeiro minuto gravado da tela), ou liga um computador dele pelo Remote Control. Sem o arquivo, registrar na análise que a camada 3 ficou pendente e seguir com título e capa.

```bash
uv run python scripts/video/gancho.py 03-referencias/modelagem/AAAA-MM-DD-tema/ganchos video1.mp4 video2.mp4
```

Sai o segundo em que a voz entra, o texto do primeiro minuto em blocos de 10 s e uma folha de quadros dos primeiros 30 s. Ver a folha e ouvir o começo antes de escrever. Para cada vídeo, anotar:

- **Primeira frase e o tipo:** prova primeiro (documento, objeto, gravação), contradição dentro do documento, convite a conferir ("se você abrir X hoje…"), cena com detalhe fora do lugar, cadeia de "mas", pergunta, memória do narrador.
- **Quando a voz entra** e quanto tempo passa sem nada que diga do que é o vídeo.
- **Primeiro quadro** e o texto na tela (cartela de título, aviso, número).
- **O que está em jogo e a pergunta aberta:** em que segundo aparecem.
- **A promessa bate com o título e a capa?**

**Saída:** o tipo de gancho que se repete nos que mais passaram da média, e a abertura do próximo vídeo do Rasura nesse tipo, dentro das regras de `ganchos.md` (três opções quando o dono pede roteiro, nada inventado). Modelo de abertura e tipos já levantados: `03-referencias/analises/2026-12-05-ganchos-referencias.md`.

### Fora da regra: o resto do vídeo

A edição depois do primeiro minuto (capítulos, ritmo, cortes, som) **não** entra na modelagem de rotina. Só quando o dono mandar um vídeo pedindo análise de edição, com o método de `03-referencias/analises/2026-11-15-referencia-05-edicao-claude.md`.

## Onde registrar

- Pasta da coleta: `03-referencias/modelagem/AAAA-MM-DD-tema/` (a mídia fica fora do git; vão os `.md`).
- Análise: `03-referencias/analises/AAAA-MM-DD-modelagem-<tema>.md`, com título, capa e gancho, o que levar e o que não copiar.
- Quando a modelagem virar regra de fato (testada em vídeo do Rasura e com resultado), passar para `06-metodo/regras.md` ou `aprendizados.md`.

## O que não copiar

- Material com dono: trecho de filme, série, noticiário recente, foto de agência.
- Imagem gerada por IA ou desenho que pareça IA.
- Promessa que o vídeo do Rasura não cumpre com documento.
- Marca, nome de quadro, bordão e identidade visual de outro canal.

## Exemplos já feitos

- Títulos do nicho em três idiomas: `03-referencias/analises/2026-12-01-titulos-que-estouraram-en-es-pt.md`.
- Capas do tema Codex Gigas → capa nova da Bíblia do Diabo: `04-projetos/2026-12-01-biblia-do-diabo/README.md` (seção Capa).
- Niche finder, 32 canais novos em 5 idiomas: `03-referencias/analises/2026-12-05-niche-finder-canais-novos.md`.
- O nicho nas últimas 3 semanas (3 fórmulas de título, padrão de capa): `03-referencias/analises/2026-12-05-modelagem-nicho-3-semanas.md`.
- Ganchos de sete referências → cinco tipos de gancho e um modelo de abertura: `03-referencias/analises/2026-12-05-ganchos-referencias.md`.
- Edição de quatro referências → falhas do motor: `03-referencias/analises/2026-11-30-comparacao-edicao-referencias-x-rasura.md`.
