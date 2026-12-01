# Pesquisa de imagens para documentário

> Data: 2026-11-30 · Tipo: método · Status: vigente

**Resumo:** regra do dono, valendo desde 16/11/2026, para achar imagens de documentário no Rasura. Para cada trecho da narração, procure pelo menos três opções específicas em acervos especializados e confira se cada arquivo pode ser usado em vídeo monetizado. Escolha uma e explique por que ela combina com a fala.

## A regra

1. **Para cada trecho da narração, ache três opções, quando existirem.** Dê o link do arquivo ou da página do clipe, nunca só a página inicial do site.
2. **Escolha uma e diga por quê.** A justificativa liga a imagem à frase dita e diz o que ela acrescenta.
3. **Pesquise em português e em inglês.** Os nomes próprios (pessoas, prédios, operações) rendem mais que palavras genéricas.
4. **Confira o direito de uso de cada arquivo**, um por um. O que está na internet não é livre por estar lá. Escreva a licença ao lado do link.
5. **Não use:**
   - filme antigo sem relação com o fato (o "filme de arquivo aleatório");
   - imagem genérica de banco quando existe registro real do fato;
   - imagem gerada por IA;
   - imagem de vítima ou de corpo;
   - dramatização com atores apresentada como registro real.
6. **Ordem de preferência:**
   1. registro real do fato (filme, foto ou documento da época);
   2. o lugar real, mesmo filmado hoje;
   3. objeto ou ambiente que a frase cita, em filmagem de banco cinematográfica;
   4. gráfico ou animação feitos por nós.

## Onde procurar

| Para quê | Acervos | Como o estúdio acessa |
|---|---|---|
| Cena cinematográfica atual (fogo, papel, janela, lago, objeto) | Pexels Videos, Mixkit, Pixabay Videos | O Mixkit vai direto pelo `scripts/video/buscar_acervos.py`. O Pexels e o Pixabay bloqueiam acesso automático daqui: busque na web com `site:pexels.com` e confira a página do clipe |
| Filmagem histórica e registro real | Internet Archive (coleções `FedFlix`, `prelinger`, `universal_newsreels`), Wikimedia Commons, National Archives (NARA) | Internet Archive e Wikimedia pelo script. Muitos filmes do NARA estão copiados no Internet Archive como `gov.archives.arc.*`, `111-lc-*` (Exército) e `428-npc-*` (Marinha) |
| Foto histórica dos EUA (cidades, pessoas, guerra, política) | Biblioteca do Congresso dos EUA (catálogo de fotos e gravuras) | Script (`loc`). Traz o aviso de direitos de cada foto |
| Pintura, gravura, desenho e mapa antigo (o visual "dark academy" da referência 03) | Metropolitan, Art Institute of Chicago, Cleveland, Rijksmuseum, Europeana | Script (`met`, `aic`, `cle`, `rijks`, `eu`). Met, Art Institute e Cleveland só devolvem obra em domínio público; no Rijksmuseum, confira a página. Busque em inglês, pelo tema ("court jester", "plague", "execution") ou pelo nome do pintor |
| Medicina, ciência, doença, laboratório antigo | Wellcome Collection | Script (`wel`). Gravuras e fotos de história da medicina; licença por imagem |
| Espaço, foguete, Terra vista de cima | NASA Image Library | Script (`nasa`) |
| Foto atual com licença aberta | StockSnap (CC0) e Openverse (junta Flickr, museus e outros) | Script (`foto` para StockSnap; `ov` para tudo), só licenças que permitem uso comercial |
| Smithsonian, pinturas restauradas e outros museus | Smithsonian, rawpixel, Brooklyn, Biblioteca Pública de Nova York, Galeria Nacional da Dinamarca | Script (`smith`, `pd`, `mus`), pelo Openverse e sem chave |
| Documento e investigação | CIA Reading Room (`cia.gov/readingroom`), FBI Vault, Senado e Congresso dos EUA | Busca na web com `site:cia.gov/readingroom`. O FBI Vault bloqueia acesso automático daqui |
| Foto oficial de pessoa pública dos EUA | Wikimedia Commons (retratos da CIA, Marinha, Casa Branca), bibliotecas presidenciais (ex.: Ford Library) | Script, depois a página do arquivo |
| Reportagem profissional | AP Archive, British Pathé, Getty | Só com licença paga. Nunca baixar e usar sem comprar |

## Direitos: o que costuma valer

| Origem | Monetizar? | Cuidado |
|---|---|---|
| Obra do governo federal dos EUA (CIA, Exército, Marinha, Casa Branca, NARA, Senado) | Sim, domínio público | Os acervos do governo **guardam também obras de terceiros**. A coleção de filmes da CIA no NARA (grupo 263) tem programas da NBC, da March of Time, de laboratórios e de governos estrangeiros. Leia quem produziu, não só a etiqueta "CC0" da digitalização |
| Prelinger (Internet Archive) com licença "publicdomain" | Sim | Os filmes caseiros (`prelingerhomemovies`) muitas vezes vêm sem licença declarada: confira antes |
| Wikimedia "Public domain" ou "CC0" | Sim | Leia o autor. "Autor desconhecido" numa foto de família de 1953 não prova domínio público |
| Wikimedia ou Internet Archive "CC BY" / "CC BY-SA" | Sim, com crédito | Crédito na descrição do vídeo (autor, licença, link) |
| Pexels License / Pixabay Content License | Sim, sem crédito obrigatório | Pessoa identificável não pode aparecer de forma ofensiva ou como se fizesse algo que não fez. Num documentário de crime, prefira mãos, objetos e ambientes, sem rosto |
| Mixkit Stock Video Free License | Sim | Não revender o clipe solto. Mesmo cuidado com rostos |
| Museus pelo script (`met`, `aic`, `cle`, `rijks`) | Sim, domínio público / CC0 | O script filtra no Met, no Art Institute e no Cleveland; no Rijksmuseum, confira a página. Fotografia de pintura antiga não gera direito novo; foto de escultura às vezes sim, e por isso o filtro vale |
| Biblioteca do Congresso | Depende do aviso: "No known restrictions on publication" = sim | "Publication may be restricted" = não use sem verificar o fotógrafo |
| Wellcome "Public Domain Mark" ou "CC0" | Sim | "CC BY" pede crédito. O script já tira as licenças não comerciais (NC) |
| Europeana | Depende da licença de cada item | O script só traz licenças reutilizáveis; "CC BY-SA" pede crédito |
| Openverse | Sim, com crédito quando for BY | O script já tira as licenças NC (não comercial). Confira na página do Flickr se a licença ainda é a mesma |
| Universal Newsreels | Sim, domínio público nos EUA | Confira o nome: "Dulles" nos cinejornais costuma ser **John Foster Dulles** (secretário de Estado), não Allen Dulles (diretor da CIA) |
| Emissoras de TV (CBC, ABC, CBS, NBC) e cópias de TV no Internet Archive (`tvarchive`) | Não | Mesmo dentro de acervo público |

**Content ID:** distribuidoras de banco às vezes reivindicam filmes de domínio público no YouTube. Guarde o link do acervo e a licença de cada clipe no `README` do projeto; é a prova para contestar.

## Como rodar a busca

```bash
python3 scripts/video/buscar_acervos.py consultas.json resultados.json
```

Para olhar rápido um tema em todos os acervos de imagem:

```bash
python3 scripts/video/buscar_acervos.py --rapido "court jester painting"
python3 scripts/video/buscar_acervos.py --rapido "subway crowd" loc,ov      # só os acervos escolhidos
```

O `consultas.json` lista os trechos com as buscas de cada acervo:
- filmes: `ia` (Internet Archive) e `mix` (Mixkit);
- imagens: `wm`, `met`, `aic`, `cle`, `rijks`, `loc`, `wel`, `eu`, `smith`, `mus`, `pd`, `foto`, `ov`, `nasa` (e, se houver chave, `si`, `pex`, `pix`, `uns`, `dpla`: ver `02-ferramentas/acervos-de-imagem.md`);
- `img` roda todos os acervos de imagem de uma vez. Ex.: `[{"id":"t01","ia":["subway 1960s"],"img":["plague doctor"]}]`.

O resultado traz título, data, link da página, link direto do arquivo e licença de cada achado. Depois:

1. filtre pela licença;
2. veja os quadros de cada filme candidato numa folha de 8 quadros (o ffmpeg precisa de `http_proxy=$HTTPS_PROXY` para ler direto do acervo);
3. escreva o plano visual do projeto, com o trecho, o tempo na narração, as três opções, a escolha e o motivo.

Exemplo completo: `04-projetos/2026-11-15-mkultra/pesquisa/plano-visual.md`.
