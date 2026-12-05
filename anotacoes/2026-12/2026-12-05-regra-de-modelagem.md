# Regra permanente de modelagem de canais

> Data: 2026-12-05 · Projeto: 06-metodo e scripts/video

- **Pedido:** toda vez que eu achar canais performando bem, analisar a estrutura inteira de título, capa e vídeo para aplicar a modelagem no canal do dono.
- **Feito:**
  - `06-metodo/modelagem.md`: o método. "Performando bem" é o múltiplo sobre a mediana do canal; a análise tem três camadas (título, capa e vídeo), com as saídas de cada uma e o que nunca copiar.
  - `scripts/video/modelar_canais.py`: coleta automática por busca (com idioma) ou por canal. Sai a tabela dos 30 maiores múltiplos, as capas e uma folha de capas numerada. Testado com "documentos secretos" e "declassified files".
  - A regra entrou no `AGENTS.md`, em "Regras de trabalho", e nos índices de `06-metodo/` e `scripts/`.
- **Decisões:** a regra vale sem pedido, como a dos ganchos. Copia-se a estrutura, nunca o conteúdo, a marca ou material com dono.
- **Verificação:** daqui o YouTube libera título, visualizações, duração e capa, mas pede login para baixar o vídeo. A camada do vídeo depende de o dono mandar o arquivo.
- **Próximo:** aplicar na próxima pesquisa ou no próximo vídeo.
- **Ajuste do dono (05/12):** a regra cobre só título e capa. A estrutura do vídeo e do canal fica de fora; a edição só é analisada quando ele mandar um vídeo pedindo isso.
