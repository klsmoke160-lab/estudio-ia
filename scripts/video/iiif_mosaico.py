"""Monta uma imagem grande a partir de um servidor IIIF que limita cada pedido a 1000 px."""
import json, sys, io, urllib.request
from PIL import Image
base, saida, largura = sys.argv[1], sys.argv[2], int(sys.argv[3])
g = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "RasuraResearch/1.0"}), timeout=60).read()
info = json.loads(g(base + "/info.json")); W, H = info["width"], info["height"]
esc = min(1.0, largura / W); w, h = int(W * esc), int(H * esc)
tile = int(1000 / esc) - 2          # região na escala original que vira <=1000 px
out = Image.new("RGB", (w, h))
for y in range(0, H, tile):
    for x in range(0, W, tile):
        rw, rh = min(tile, W - x), min(tile, H - y)
        pw, ph = max(1, round(rw * esc)), max(1, round(rh * esc))
        im = Image.open(io.BytesIO(g(f"{base}/{x},{y},{rw},{rh}/{pw},{ph}/0/default.jpg"))).convert("RGB")
        out.paste(im, (round(x * esc), round(y * esc)))
out.save(saida, quality=93); print(saida, out.size, "original", W, H)
