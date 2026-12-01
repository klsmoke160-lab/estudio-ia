# Acervos de imagem: substitutos sem chave e acervos com chave

> Data: 2026-12-01 · Tipo: guia · Status: vigente

**Resumo:** cinco acervos que o `scripts/video/buscar_acervos.py` só consulta com uma chave gratuita de cada serviço: Smithsonian, Pexels, Pixabay, Unsplash e a Biblioteca Digital Pública dos EUA (DPLA). **Eles são opcionais:** desde 01/12 o buscador tem substitutos sem chave, pelo Openverse (tabela abaixo). Sem a chave, o acervo é pulado e fica fora do atalho `img`.

## Substitutos sem chave (já funcionam)

O Openverse é uma API oficial e aberta que reúne acervos com licença livre. O buscador consulta fontes dele em separado:

| No lugar de | Use | O que traz | Licença |
|---|---|---|---|
| Smithsonian | `smith` | 12 museus e o arquivo do Smithsonian (laboratórios antigos, retratos, aviação, história americana) | CC0 |
| Pexels, Pixabay e Unsplash | `foto` (StockSnap) | Fotos atuais em alta resolução: cidade, metrô, objetos, ambientes | CC0. O arquivo do resultado é uma prévia de 960 px; a resolução cheia se baixa na página do link |
| Pexels, Pixabay e Unsplash (fotos e pinturas antigas) | `pd` (rawpixel) | Pinturas, gravuras e fotos antigas restauradas | CC0 |
| DPLA | `mus` e `loc` | `mus`: Brooklyn Museum, Biblioteca Pública de Nova York, Galeria Nacional da Dinamarca e museus nórdicos. `loc`: Biblioteca do Congresso | Varia por item; o resultado diz qual |

**O que não fazer:** buscar direto nas páginas do Pexels, do Pixabay ou do Unsplash, ou usar os endereços internos dos sites deles, para fugir da chave. Isso contorna o controle de acesso dos serviços; o ambiente bloqueia, e com razão.

## Acervos com chave (opcionais)

- **Como acessar:** `python3 scripts/video/buscar_acervos.py --rapido "tema em inglês"` ou o campo `img` no `consultas.json`. Códigos: `si`, `pex`, `pix`, `uns`, `dpla`.
- **Credenciais:** nenhuma chave fica nesta pasta. Onde cada uma é guardada está na tabela abaixo.

## Onde tirar e onde guardar cada chave

| Acervo | O que tem | Onde tirar a chave | Onde fica guardada | Licença |
|---|---|---|---|---|
| Smithsonian Open Access (`si`) | Museus e arquivos do Smithsonian: história americana, ciência, guerra, aviação | Cadastro com e-mail em api.data.gov/signup (a chave chega na hora) | **Segredo de rede** do ambiente da nuvem, para o host `api.si.edu`, no cabeçalho `X-Api-Key`. A rede põe a chave em cada pedido; o script nunca a vê | CC0 em tudo que a busca devolve |
| Pexels (`pex`) | Fotos atuais de banco, boas para ambiente e objeto | Conta no Pexels, depois pexels.com/api ("Your API Key") | Variável de ambiente `PEXELS_API_KEY` | Pexels License: uso comercial, sem crédito obrigatório |
| Pixabay (`pix`) | Fotos e ilustrações atuais | Conta no Pixabay; a chave aparece em pixabay.com/api/docs com a sessão aberta | Variável de ambiente `PIXABAY_API_KEY` | Pixabay Content License: uso comercial, sem crédito obrigatório |
| Unsplash (`uns`) | Fotos atuais de alta qualidade | Conta de desenvolvedor em unsplash.com/developers → "New Application" → "Access Key" | Variável de ambiente `UNSPLASH_ACCESS_KEY` | Unsplash License: uso comercial; dar crédito ao fotógrafo é pedido |
| DPLA (`dpla`) | Reúne arquivos, bibliotecas e museus americanos | Pedido por e-mail na página pro.dp.la/developers (a chave chega por e-mail) | Variável de ambiente `DPLA_API_KEY` | Varia por item: o resultado traz o link da declaração de direitos |

**Por que duas formas de guardar:** o segredo de rede é a forma mais segura, porque a chave nunca aparece para os comandos. Mas ele só funciona quando o serviço lê a chave num cabeçalho com nome próprio. O Smithsonian lê. O Pexels e o Unsplash querem a chave num cabeçalho sem prefixo ou com um prefixo que o formulário não aceita, e o Pixabay e o DPLA a querem no endereço. Para esses quatro, a chave vai em variável de ambiente.

**Como pôr uma variável de ambiente:** no claude.ai/code, menu do ambiente na barra do título da sessão → Editar → Variáveis de ambiente, uma linha por chave (ex.: `PEXELS_API_KEY=...`). Vale a partir da próxima sessão. Toda sessão desse ambiente consegue ler a variável: só serve para chave gratuita de busca, nunca para senha ou chave paga.

## Pegadinhas

- **Unsplash:** a regra de uso da API pede crédito ao fotógrafo e que o download passe pelo link de download da própria Unsplash. Para vídeo, ponha o crédito na descrição.
- **Pexels e Pixabay:** pessoa identificável não pode aparecer de forma ofensiva nem como se fizesse algo que não fez.
- **Limites gratuitos:** o Unsplash começa com 50 pedidos por hora; o Pexels, com 200 por hora; o Smithsonian, com 1.000 por hora. Uma busca `--rapido` gasta um pedido por acervo.
