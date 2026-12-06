"""Capa no padrão das capas que mais deram views no Mistère (análise em 03-referencias/analises/2026-12-06-capas-mistere-canal.md),
feita só com imagens reais: foto do caso em duotom vermelho (preto → vermelho → rosa-claro) ocupando a capa, escurecida
à esquerda; 1 ou 2 linhas em serifa reta (1.ª branca, 2.ª vermelha) com sombra; seta vermelha desenhada à mão apontando
a prova; documento inclinado com marca-texto (opcional); tarja preta nos olhos (opcional).

Uso: python3 scripts/video/capa_mistere.py capa.json saida.jpg
capa.json:
{"imagem": "foto.jpg", "foco": [0.5, 0.35], "zoom": 1.0, "cor": "vermelho" | "pb", "lado": 0.42,
 "linhas": [["A CIA", "branco"], ["MENTIU", "vermelho"]], "tam": 150, "texto_y": 90,
 "tarja": [x0, y0, x1, y1],                      (na capa 1280×720)
 "documento": {"arq": "pagina.jpg", "caixa": [x0,y0,x1,y1], "marcas": [[...]], "largura": 520, "pos": [x, y], "giro": -4},
 "seta": [[x0, y0], [x1, y1], curva]}            (curva: quanto a seta entorta, em px; negativo entorta para o outro lado)
"""
import json, sys, math, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance, ImageChops

F = pathlib.Path(__file__).resolve().parents[2] / "05-biblioteca/fontes"
W, H = 1280, 720
CORES = {"branco": (246, 240, 232), "vermelho": (226, 30, 36), "amarelo": (255, 214, 10)}

def foto(c):
    im = Image.open(c["imagem"]).convert("RGB"); fx, fy = c.get("foco", [0.5, 0.4]); z = c.get("zoom", 1.0)
    esc = max(W / im.width, H / im.height) * z
    im = im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS)
    if im.width >= W:
        x = min(max(0, int(im.width * fx - W * c.get("lado", 0.62))), im.width - W); y = min(max(0, int(im.height * fy - H / 2)), im.height - H)
        im = im.crop((x, y, x + W, y + H))
    else:   # foto estreita (retrato): encosta à direita e esfuma a borda esquerda no preto
        y = min(max(0, int(im.height * fy - H / 2)), im.height - H); im = im.crop((0, y, im.width, y + H))
        borda = Image.new("L", im.size, 255); bd = ImageDraw.Draw(borda)
        for x in range(220): bd.line([(x, 0), (x, H)], fill=int(255 * x / 220))
        t = Image.new("RGB", (W, H), (0, 0, 0)); t.paste(im, (W - im.width, 0), borda); im = t
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1); g = ImageEnhance.Contrast(g).enhance(1.3)
    if c.get("cor", "vermelho") == "vermelho": im = ImageOps.colorize(g, (6, 0, 0), (214, 92, 84), mid=(150, 12, 16), midpoint=120)
    else: im = ImageOps.colorize(g, (8, 7, 6), (238, 232, 222))
    # escurece a esquerda para o texto, e vinheta
    m = Image.new("L", (W, H)); d = ImageDraw.Draw(m)
    for x in range(W): d.line([(x, 0), (x, H)], fill=int(235 * max(0.0, 1 - x / (W * 0.55)) ** 1.4))
    im = Image.composite(Image.new("RGB", (W, H), (6, 0, 0)), im, m)
    vin = Image.new("L", (W, H)); ImageDraw.Draw(vin).ellipse((-260, -220, W + 260, H + 220), fill=255)
    return Image.composite(im, Image.new("RGB", (W, H)), vin.filter(ImageFilter.GaussianBlur(110)))

def documento(tela, d):
    p = Image.open(d["arq"]).convert("RGB"); x0, y0, x1, y1 = d["caixa"]
    hl = Image.new("RGB", p.size, CORES["amarelo"]); mk = Image.new("L", p.size); md = ImageDraw.Draw(mk)
    for b in d.get("marcas", []): md.rectangle(b, fill=255)
    p = Image.composite(ImageChops.multiply(p, hl), p, mk).crop((x0, y0, x1, y1))
    lw = d.get("largura", 520); p = p.resize((lw, int(lw * p.height / p.width)), Image.LANCZOS)
    p = ImageEnhance.Contrast(p).enhance(1.1)
    sombra = Image.new("RGBA", (p.width + 60, p.height + 60), (0, 0, 0, 0)); ImageDraw.Draw(sombra).rectangle((30, 34, p.width + 30, p.height + 34), fill=(0, 0, 0, 200))
    sombra = sombra.filter(ImageFilter.GaussianBlur(12)); base = sombra.copy(); base.paste(p, (30, 30))
    base = base.rotate(d.get("giro", -4), expand=True, resample=Image.BICUBIC)
    tela.paste(base, tuple(d["pos"]), base)

def seta(tela, s):
    (xa, ya), (xb, yb), curva = s[0], s[1], (s[2] if len(s) > 2 else 60)
    d = ImageDraw.Draw(tela); mx, my = (xa + xb) / 2, (ya + yb) / 2; dx, dy = xb - xa, yb - ya; L = math.hypot(dx, dy)
    cx, cy = mx - dy / L * curva, my + dx / L * curva
    pts = [((1 - t) ** 2 * xa + 2 * (1 - t) * t * cx + t * t * xb, (1 - t) ** 2 * ya + 2 * (1 - t) * t * cy + t * t * yb) for t in [i / 40 for i in range(41)]]
    for i in range(40): d.line([pts[i], pts[i + 1]], fill=CORES["vermelho"], width=int(5 + 7 * i / 40))
    ang = math.atan2(pts[-1][1] - pts[-4][1], pts[-1][0] - pts[-4][0])
    for a in (2.55, -2.55): d.line([(xb, yb), (xb + 46 * math.cos(ang + a), yb + 46 * math.sin(ang + a))], fill=CORES["vermelho"], width=12)

def texto(tela, c):
    fonte = ImageFont.truetype(str(F / "serif-reta.ttf"), c.get("tam", 150)); y = c.get("texto_y", 80)
    for txt, cor in c["linhas"]:
        bb = fonte.getbbox(txt); tw, th = bb[2] - bb[0], bb[3]
        cam = Image.new("RGBA", (tw + 40, th + 40), (0, 0, 0, 0)); ImageDraw.Draw(cam).text((20 - bb[0], 20), txt, font=fonte, fill=CORES[cor])
        cam = cam.resize((int(cam.width * 0.86), cam.height), Image.LANCZOS)          # serifa um pouco condensada, como nas capas de referência
        sh = Image.new("RGBA", cam.size, (0, 0, 0, 0)); sh.putalpha(cam.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, v * 2)))
        tela.paste((0, 0, 0), (c.get("texto_x", 60) - 20 + 6, y - 20 + 8), sh.getchannel("A")); tela.paste(cam, (c.get("texto_x", 60) - 20, y - 20), cam)
        y += int(c.get("tam", 150) * 1.0)

if __name__ == "__main__":
    c = json.load(open(sys.argv[1])); tela = foto(c)
    if "tarja" in c: ImageDraw.Draw(tela).rectangle(c["tarja"], fill=(4, 4, 4))
    if "documento" in c: documento(tela, c["documento"])
    texto(tela, c)
    if "seta" in c: seta(tela, c["seta"])
    import numpy as np; a = np.asarray(tela).astype(np.int16) + np.random.normal(0, 7, (H, W, 1)).astype(np.int16); tela = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    tela.save(sys.argv[2], quality=92); tela.resize((336, 189), Image.LANCZOS).save(sys.argv[2].replace(".jpg", "-336.jpg"), quality=90)
    print("ok", sys.argv[2])
