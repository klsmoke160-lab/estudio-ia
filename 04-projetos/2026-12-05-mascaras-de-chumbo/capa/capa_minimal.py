"""Capas minimalistas (sem letreiro): rostos reais em P&B, fundo escuro, um único destaque vermelho."""
import random
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw
W, H = 1280, 720; IMG = "/home/user/mk/mascaras/img/"; PAG = "/home/user/mk/mascaras/pag/"
OUT = "/home/user/estudio-ia/04-projetos/2026-12-05-mascaras-de-chumbo/render/"
RED = (214, 32, 38)

def rosto(arq, h):
    im = ImageOps.grayscale(Image.open(IMG + arq)).crop((10, 0, 290, 395))
    im = ImageOps.autocontrast(im, cutoff=1); im = ImageEnhance.Contrast(im).enhance(1.35)
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
    return im

def grao(tela, a=10):
    random.seed(1); n = Image.effect_noise((W, H), 40).convert("L")
    return Image.blend(tela, Image.merge("RGB", (n, n, n)), a / 255)

def vinheta(tela, forca=0.85):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    d.ellipse((-W * 0.15, -H * 0.35, W * 1.15, H * 1.35), fill=255); m = m.filter(ImageFilter.GaussianBlur(160))
    escuro = Image.new("RGB", (W, H), (6, 6, 7)); return Image.composite(tela, Image.blend(tela, escuro, forca), m)

def fundir(face, larg):
    """máscara que apaga as bordas do retrato no preto (rampa larga nos lados e no topo)"""
    w, h = face.size; m = Image.new("L", (w, h), 0); px = m.load()
    for x in range(w):
        ax = min(1, min(x, w - 1 - x) / (larg * 2.2))
        for y in range(h):
            px[x, y] = int(255 * ax * min(1, y / (larg * 1.5)) ** 0.8 * ax ** 0.4)
    return m

# ---- A: os dois rostos, olhos cobertos por uma faixa de chumbo, um traço vermelho
tela = Image.new("RGB", (W, H), (8, 8, 9))
for arq, x in (("miguel.jpg", 150), ("manoel.jpg", 650)):
    f = rosto(arq, 760); y = -40
    tela.paste(ImageOps.colorize(f, (8, 8, 9), (232, 228, 220)), (x, y), fundir(f, 60))
d = ImageDraw.Draw(tela)
# faixa cinza-chumbo sobre os olhos (a máscara), com borda vermelha fina embaixo
d.rectangle((150, 248, 1130, 318), fill=(58, 60, 64)); d.rectangle((150, 318, 1130, 324), fill=RED)
A = grao(vinheta(tela)); A.save(OUT + "capa-C.jpg", quality=94)

# ---- B: só um rosto (Manoel), enorme, metade no escuro, e o trecho do jornal pequeno com o marca-texto
tela = Image.new("RGB", (W, H), (8, 8, 9))
f = rosto("manoel.jpg", 900); x = W - f.width + 40
tela.paste(ImageOps.colorize(f, (8, 8, 9), (232, 228, 220)), (x, -120), fundir(f, 90))
pg = Image.open(PAG + "1966-08-24_p5-05.jpg").convert("RGB").crop((190, 1820, 590, 1945))
dd = ImageDraw.Draw(pg, "RGBA"); dd.rectangle((199 - 190, 1911 - 1820, 568 - 190, 1934 - 1820), fill=(214, 32, 38, 110))
pg = ImageEnhance.Contrast(pg).enhance(1.2).resize((440, int(125 * 440 / 400)), Image.LANCZOS).rotate(-2, expand=True, fillcolor=(8, 8, 9))
tela.paste(pg, (90, 470))
B = grao(vinheta(tela, 0.75)); B.save(OUT + "capa-D.jpg", quality=94)

# ---- E: os dois rostos sumindo no escuro, sem faixa; só um traço vermelho fino entre eles
tela = Image.new("RGB", (W, H), (8, 8, 9))
for arq, x in (("miguel.jpg", 110), ("manoel.jpg", 690)):
    f = rosto(arq, 780)
    tela.paste(ImageOps.colorize(f, (8, 8, 9), (232, 228, 220)), (x, -50), fundir(f, 70))
ImageDraw.Draw(tela).rectangle((636, 150, 643, 570), fill=RED)
E_ = grao(vinheta(tela, 0.8)); E_.save(OUT + "capa-E.jpg", quality=94)
print("ok")
