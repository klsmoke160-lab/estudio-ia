"""Capa no padrão "rosto no centro" das capas mais vistas do Mistère (análise em 03-referencias/analises/2026-12-06-capas-mistere-canal.md
e 2026-12-07-capas-mistere-rosto.md): um rosto real só, grande, recortado (rembg) e em cor natural; fundo vermelho-escuro com borda preta;
fotos/documentos reais inclinados como polaroides dos lados; texto curto em serifa (opcional); seta vermelha (opcional).

Uso: python3 scripts/video/capa_rosto.py capa.json saida.jpg   (gera também saida-336.jpg, o tamanho da lista do YouTube)
capa.json:
{"rosto": {"arq": "recorte.png", "altura": 760, "cx": 640, "base": 760, "corte_y": [0, 0.62]},   (corte_y: faixa do recorte usada, em fração da altura)
 "fundo": {"cor": [120, 8, 10], "textura": "quadro.png"},                                          (textura opcional, entra escura e vermelha)
 "polaroides": [{"arq": "foto.png", "caixa": [x0,y0,x1,y1], "marcas": [[...]], "largura": 380, "pos": [x, y], "giro": -8, "borda": 14}],
 "linhas": [["A QUEDA", "branco", 96], ["DUROU 2:45", "vermelho", 110, true]], "texto_xy": [60, 70], "fonte": "serif-reta-negrito.ttf",   (4.º item true = tarja vermelha; fonte opcional)
 "simbolos": [{"arq": "selo.png", "largura": 330, "pos": [x, y], "giro": 12, "tira_branco": true, "frente": false}],   (logo ou emblema; tira_branco apaga o fundo branco ligado às bordas)
 "seta": [[x0, y0], [x1, y1], curva]}
"""
import json, sys, math, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance, ImageChops

F = pathlib.Path(__file__).resolve().parents[2] / "05-biblioteca/fontes"
W, H = 1280, 720
CORES = {"branco": (246, 240, 232), "vermelho": (226, 30, 36), "amarelo": (255, 214, 10)}

def fundo(c):
    cor = tuple(c.get("cor", [120, 8, 10]))
    yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W * 0.5) / (W * 0.62)) ** 2 + ((yy - H * 0.42) / (H * 0.78)) ** 2)
    k = np.clip(1 - d, 0, 1) ** 1.3
    a = (np.array(cor)[None, None, :] * k[..., None]).astype(np.float32)
    if c.get("textura"):
        t = ImageOps.grayscale(Image.open(c["textura"]).convert("RGB")).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
        t = np.asarray(ImageOps.autocontrast(t)).astype(np.float32) / 255
        a = a * (0.55 + 0.75 * t[..., None])
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def polaroide(tela, p):
    im = Image.open(p["arq"]).convert("RGB")
    if p.get("marcas"):
        hl = Image.new("RGB", im.size, CORES["amarelo"]); mk = Image.new("L", im.size); md = ImageDraw.Draw(mk)
        for b in p["marcas"]: md.rectangle(b, fill=255)
        im = Image.composite(ImageChops.multiply(im, hl), im, mk)
    if p.get("caixa"): im = im.crop(tuple(p["caixa"]))
    lw = p.get("largura", 380); im = im.resize((lw, int(lw * im.height / im.width)), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(p.get("contraste", 1.15))
    b = p.get("borda", 14); bb = p.get("borda_baixo", b * 3)
    card = Image.new("RGB", (im.width + 2 * b, im.height + b + bb), (238, 234, 226)); card.paste(im, (b, b))
    sh = Image.new("RGBA", (card.width + 80, card.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((40, 48, card.width + 40, card.height + 48), fill=(0, 0, 0, 210)); sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.paste(card, (40, 40)); sh = sh.rotate(p.get("giro", -6), expand=True, resample=Image.BICUBIC)
    tela.paste(sh, tuple(p["pos"]), sh)

def simbolo(tela, p):
    im = Image.open(p["arq"]).convert("RGBA")
    if p.get("tira_branco"):
        m = Image.new("L", (im.width + 2, im.height + 2), 0); base = Image.new("RGB", m.size, (255, 255, 255)); base.paste(im.convert("RGB"), (1, 1))
        ImageDraw.floodfill(base, (0, 0), (255, 0, 255), thresh=40)
        fora = np.all(np.asarray(base)[1:-1, 1:-1] == (255, 0, 255), axis=-1)
        a = np.asarray(im.getchannel("A")).copy(); a[fora] = 0; im.putalpha(Image.fromarray(a).filter(ImageFilter.GaussianBlur(0.8)))
        im = im.crop(im.getbbox())
    lw = p.get("largura", 320); im = im.resize((lw, int(lw * im.height / im.width)), Image.LANCZOS)
    cam = Image.new("RGBA", (im.width + 80, im.height + 80), (0, 0, 0, 0)); al = Image.new("L", cam.size); al.paste(im.getchannel("A"), (48, 52))
    cam.paste((0, 0, 0, 255), (0, 0), al.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.8))); cam.alpha_composite(im, (40, 40))
    cam = cam.rotate(p.get("giro", 0), expand=True, resample=Image.BICUBIC); tela.paste(cam, tuple(p["pos"]), cam)

def rosto(tela, r):
    im = Image.open(r["arq"]).convert("RGBA"); y0, y1 = r.get("corte_y", [0, 0.62])
    im = im.crop((0, int(im.height * y0), im.width, int(im.height * y1)))
    al = im.getchannel("A")
    rgb = ImageEnhance.Contrast(im.convert("RGB")).enhance(r.get("contraste", 1.18)); rgb = ImageEnhance.Color(rgb).enhance(r.get("cor", 1.05))
    rgb = ImageEnhance.Brightness(rgb).enhance(r.get("brilho", 1.0))
    # some embaixo: o corpo se dissolve no fundo, como nas referências
    g = Image.new("L", im.size, 255); gd = ImageDraw.Draw(g); fade = int(im.height * 0.22)
    for k in range(fade): gd.line([(0, im.height - fade + k), (im.width, im.height - fade + k)], fill=int(255 * (1 - k / fade)))
    al = ImageChops.multiply(al, g)
    h = r.get("altura", 760); s = h / im.height; rgb = rgb.resize((int(im.width * s), h), Image.LANCZOS); al = al.resize(rgb.size, Image.LANCZOS)
    x = int(r.get("cx", 640) - rgb.width / 2); y = int(r.get("base", H) - h)
    # brilho vermelho atrás do recorte (contorno), dá o destaque do rosto sobre o fundo
    glow = Image.new("L", (W, H)); glow.paste(al.filter(ImageFilter.MaxFilter(9)), (x, y)); glow = glow.filter(ImageFilter.GaussianBlur(18))
    tela.paste((255, 40, 40), (0, 0), glow.point(lambda v: int(v * 0.55)))
    sombra = Image.new("L", (W, H)); sombra.paste(al, (x + 10, y + 14)); sombra = sombra.filter(ImageFilter.GaussianBlur(16))
    tela.paste((0, 0, 0), (0, 0), sombra.point(lambda v: int(v * 0.6)))
    tela.paste(rgb, (x, y), al)

def texto(tela, c):
    x, y = c.get("texto_xy", [60, 70])
    for linha in c.get("linhas", []):
        txt, cor, tam = linha[:3]; tarja = len(linha) > 3 and linha[3]   # 4.º item true: texto branco sobre tarja vermelha
        fonte = ImageFont.truetype(str(F / c.get("fonte", "serif-reta.ttf")), tam); bb = fonte.getbbox(txt); tw, th = bb[2] - bb[0], bb[3]
        cam = Image.new("RGBA", (tw + 40, th + 40), (0, 0, 0, 0)); dc = ImageDraw.Draw(cam)
        if tarja: dc.rectangle((4, 20 + bb[1] - 14, tw + 36, 20 + th + 12), fill=CORES["vermelho"]); cor = "branco"
        dc.text((20 - bb[0], 20), txt, font=fonte, fill=CORES[cor])
        cam = cam.resize((int(cam.width * 0.86), cam.height), Image.LANCZOS)
        sh = cam.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, v * 2))
        tela.paste((0, 0, 0), (x - 20 + 5, y - 20 + 7), sh); tela.paste(cam, (x - 20, y - 20), cam); y += int(tam * 1.0)

def seta(tela, s):
    (xa, ya), (xb, yb), curva = s[0], s[1], (s[2] if len(s) > 2 else 60)
    d = ImageDraw.Draw(tela); mx, my = (xa + xb) / 2, (ya + yb) / 2; dx, dy = xb - xa, yb - ya; L = math.hypot(dx, dy)
    cx, cy = mx - dy / L * curva, my + dx / L * curva
    pts = [((1 - t) ** 2 * xa + 2 * (1 - t) * t * cx + t * t * xb, (1 - t) ** 2 * ya + 2 * (1 - t) * t * cy + t * t * yb) for t in [i / 40 for i in range(41)]]
    for i in range(40): d.line([pts[i], pts[i + 1]], fill=CORES["vermelho"], width=int(5 + 7 * i / 40))
    ang = math.atan2(pts[-1][1] - pts[-4][1], pts[-1][0] - pts[-4][0])
    for a in (2.55, -2.55): d.line([(xb, yb), (xb + 46 * math.cos(ang + a), yb + 46 * math.sin(ang + a))], fill=CORES["vermelho"], width=12)

if __name__ == "__main__":
    c = json.load(open(sys.argv[1])); tela = fundo(c.get("fundo", {}))
    for p in c.get("simbolos", []):
        if not p.get("frente"): simbolo(tela, p)
    for p in c.get("polaroides", []):
        if not p.get("frente"): polaroide(tela, p)
    rosto(tela, c["rosto"])
    for p in c.get("polaroides", []):
        if p.get("frente"): polaroide(tela, p)
    for p in c.get("simbolos", []):
        if p.get("frente"): simbolo(tela, p)
    texto(tela, c)
    if "seta" in c: seta(tela, c["seta"])
    v = Image.new("L", (W, H)); ImageDraw.Draw(v).ellipse((-200, -160, W + 200, H + 160), fill=255); v = v.filter(ImageFilter.GaussianBlur(90))
    tela = Image.composite(tela, Image.new("RGB", (W, H)), v)
    a = np.asarray(tela).astype(np.int16) + np.random.normal(0, 6, (H, W, 1)).astype(np.int16); tela = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    tela.save(sys.argv[2], quality=92); tela.resize((336, 189), Image.LANCZOS).save(sys.argv[2].replace(".jpg", "-336.jpg"), quality=90)
    print("ok", sys.argv[2])
