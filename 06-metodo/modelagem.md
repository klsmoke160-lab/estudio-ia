# Modelagem de canais que estão performando bem

> Data: 2026-12-05 · Tipo: método · Status: vigente

**Resumo:** regra permanente do dono. Toda vez que aparecer um canal ou um vídeo performando bem, analisar a estrutura inteira dele, em três camadas (título, capa e vídeo), e transformar o que funciona em modelo aplicado ao Rasura. O que se copia é a estrutura; o conteúdo, a marca e o material com dono, nunca.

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
  [--este-ano] [--longos | --curtos]
python3 scripts/video/modelar_canais.py 03-referencias/modelagem/AAAA-MM-DD-canal --canal https://www.youtube.com/@canal
```

Sai a tabela dos 30 maiores múltiplos, a capa de cada um e uma folha com as capas numeradas. Todo idioma vai com o prefixo (`pt:`, `es:`, `en:`): sem ele, o YouTube traduz os títulos estrangeiros para o inglês e a análise sai errada.

**Limite:** daqui, o YouTube libera título, visualizações, duração e capa, mas pede login para baixar o vídeo. A camada 3 depende de o dono mandar o arquivo (ou trechos dele), como já fez com as referências 01 a 08.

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

### 3. Vídeo

Com o arquivo em mãos, seguir o método das referências (`03-referencias/analises/2026-11-15-referencia-05-edicao-claude.md` e `2026-11-30-comparacao-edicao-referencias-x-rasura.md`):

- `measure_reference.py` do editonny, `scripts/video/analisar_edicao.py` e `scripts/video/cruzar_edicao.py`, com a transcrição palavra por palavra;
- folha de contato a cada 3 s e tiras de 10 quadros por segundo nas transições;
- **gancho:** os primeiros 30 s quadro a quadro. Quando entra a voz, quando entra o título, qual é a primeira imagem;
- **estrutura:** capítulos, onde acelera e onde desacelera, onde fica o clímax, como fecha;
- **sincronia:** o corte segue a frase, a ideia ou o som (sempre contra a base aleatória);
- **som:** volume, trilha, golpes e silêncios.

**Saída:** o que muda no `doc_motor.py` ou no plano do próximo vídeo, em ordem de importância.

## Onde registrar

- Pasta da coleta: `03-referencias/modelagem/AAAA-MM-DD-tema/` (a mídia fica fora do git; vão os `.md`).
- Análise: `03-referencias/analises/AAAA-MM-DD-modelagem-<tema>.md`, com as três camadas, o que levar e o que não copiar.
- Quando a modelagem virar regra de fato (testada em vídeo do Rasura e com resultado), passar para `06-metodo/regras.md` ou `aprendizados.md`.

## O que não copiar

- Material com dono: trecho de filme, série, noticiário recente, foto de agência.
- Imagem gerada por IA ou desenho que pareça IA.
- Promessa que o vídeo do Rasura não cumpre com documento.
- Marca, nome de quadro, bordão e identidade visual de outro canal.

## Exemplos já feitos

- Títulos do nicho em três idiomas: `03-referencias/analises/2026-12-01-titulos-que-estouraram-en-es-pt.md`.
- Capas do tema Codex Gigas → capa nova da Bíblia do Diabo: `04-projetos/2026-12-01-biblia-do-diabo/README.md` (seção Capa).
- Edição de quatro referências → falhas do motor: `03-referencias/analises/2026-11-30-comparacao-edicao-referencias-x-rasura.md`.
