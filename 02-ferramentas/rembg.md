# rembg

> Data: 2026-12-07 · Tipo: guia · Status: vigente

**Resumo:** tira o fundo de uma foto (recorte de rosto e corpo) para as capas no padrão do rosto no centro.

- **Como acessar:** biblioteca Python (`from rembg import remove, new_session`) ou CLI `rembg i entrada.jpg saida.png`. Roda local, sem chave.
- **Instalação:** `pip install "rembg[cpu]"`, versão 2.0.89. O modelo usado é `u2net_human_seg` (fica em `/root/.rembg/models`, baixado sozinho no primeiro uso).
- **Credenciais:** nenhuma.
- **Comandos mais usados:**
  ```python
  from rembg import remove, new_session
  from PIL import Image
  s = new_session("u2net_human_seg")
  remove(Image.open("retrato.jpg"), session=s).save("recorte.png")
  ```
  Depois: `python3 scripts/video/capa_rosto.py capa.json saida.jpg`.
- **Pegadinhas:** `u2net_human_seg` acerta melhor em retrato que o modelo padrão; cabelo cacheado sai com borda levemente serrilhada (o brilho vermelho do `capa_rosto.py` disfarça). O contêiner da nuvem é reiniciado: o modelo pode precisar ser baixado de novo.
- **Log:** 2026-12-07, instalado para as capas do Challenger.
