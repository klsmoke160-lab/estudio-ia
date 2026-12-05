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

# ---- F: rostos menores no alto e uma fileira de chamas reais embaixo (Mixkit, quadro em 8 s), luz misturada por "clarear"
from PIL import ImageChops
import subprocess, tempfile
tela = Image.new("RGB", (W, H), (8, 8, 9))
for arq, x in (("miguel.jpg", 200), ("manoel.jpg", 660)):
    f = rosto(arq, 600)
    tela.paste(ImageOps.colorize(f, (8, 8, 9), (232, 228, 220)), (x, -30), fundir(f, 60))
escurece = Image.new("L", (W, H), 0); de = ImageDraw.Draw(escurece)
for y in range(H): de.line((0, y, W, y), fill=int(255 * max(0, (y - 380) / 300)) if y > 380 else 0)
tela = Image.composite(Image.new("RGB", (W, H), (8, 8, 9)), tela, escurece)
q = tempfile.mktemp(suffix=".png")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "8", "-i", "/home/user/mk/raw2/mx17426.mp4", "-frames:v", "1", q], check=True)
v = Image.open(q).convert("RGB").resize((W, H)).crop((0, 20, W, 250))     # só as chamas
r, g, b = v.split(); v = Image.merge("RGB", (r, g.point(lambda p: int(p * 0.62)), b.point(lambda p: int(p * 0.3))))
m = Image.new("L", v.size, 0); dm = ImageDraw.Draw(m)
for y in range(v.height): dm.line((0, y, v.width, y), fill=int(255 * min(1, y / (v.height * 0.45))))
base = Image.new("RGB", (W, H), (0, 0, 0)); base.paste(v, (0, H - v.height), m)
tela = ImageChops.lighter(tela, base)
F_ = grao(vinheta(tela, 0.6)); F_.save(OUT + "capa-F.jpg", quality=94)
print("F ok")


# ---- G: figura de manto com capuz arredondado (filmagem real do Mixkit 33858, "young woman and hooded man around an altar
#         with candles", licença gratuita) à direita, no escuro, com o altar de velas; os dois rostos à esquerda
fundo = Image.open(IMG + "encapuzado_0.92.png").convert("RGB").resize((W, H), Image.LANCZOS)
fundo = ImageEnhance.Brightness(fundo).enhance(0.9); fundo = ImageEnhance.Color(fundo).enhance(0.6)
r, g, b = fundo.split(); fundo = Image.merge("RGB", (r, g.point(lambda p: int(p * 0.7)), b.point(lambda p: int(p * 0.5))))
tela = Image.new("RGB", (W, H), (8, 8, 9))
rampa = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(rampa)
for x in range(W): dr.line((x, 0, x, H), fill=int(255 * min(1, max(0, (x - 560) / 380))))
tela = Image.composite(fundo, tela, rampa)
for arq, x in (("miguel.jpg", 20), ("manoel.jpg", 380)):
    f = rosto(arq, 640)
    tela.paste(ImageOps.colorize(f, (8, 8, 9), (232, 228, 220)), (x, 20), fundir(f, 60))
G_ = grao(vinheta(tela, 0.55)); G_.save(OUT + "capa-G.jpg", quality=94)
print("G ok")
