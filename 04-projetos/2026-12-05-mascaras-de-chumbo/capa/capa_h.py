"""Capa H, modelada nas 20 capas mais vistas do caso (análise em 03-referencias/analises/2026-12-05-capas-mascaras-de-chumbo.md):
rostos grandes ocupando a capa + a máscara de chumbo sobre os olhos (o recurso mais repetido) + a diferença do Rasura:
a figura encapuzada no escuro entre os dois (o ritual e o "terceiro homem"). Sem letreiro, sem IA.
Máscaras: chapa de chumbo desenhada (polígono recortado à mão, textura de metal por ruído), não é foto."""
import random, math
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw, ImageChops
W, H = 1280, 720; IMG = "/home/user/mk/mascaras/img/"; OUT = "/home/user/estudio-ia/04-projetos/2026-12-05-mascaras-de-chumbo/render/"
random.seed(7)

def rosto(arq, h):
    im = ImageOps.grayscale(Image.open(IMG + arq)).crop((10, 0, 290, 395))
    im = ImageOps.autocontrast(im, cutoff=1); im = ImageEnhance.Contrast(im).enhance(1.4)
    s = h / 395; im = im.resize((int(im.width * s), h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 90, 2))
    return im, s

def rampa(w, h, lados=(1, 1), topo=0.0, larg=120):
    m = Image.new("L", (w, h), 255); px = m.load()
    for x in range(w):
        a = 1.0
        if lados[0]: a = min(a, x / larg)
        if lados[1]: a = min(a, (w - 1 - x) / larg)
        for y in range(h):
            b = min(1, y / (h * topo)) if topo else 1
            px[x, y] = int(255 * max(0, min(a, b)))
    return m

def chumbo(w, h):
    """chapa de chumbo: cinza azulado, manchas, riscos e brilho de metal"""
    base = Image.new("RGB", (w, h), (92, 96, 102))
    n = Image.effect_noise((w, h), 60).convert("L").filter(ImageFilter.GaussianBlur(2.5))
    n2 = Image.effect_noise((w // 6 + 1, h // 6 + 1), 90).convert("L").resize((w, h), Image.BICUBIC)
    tex = ImageChops.add(n.point(lambda p: p * 0.5), n2.point(lambda p: p * 0.5))
    tex = ImageOps.autocontrast(tex).filter(ImageFilter.EMBOSS).convert("L")
    met = Image.merge("RGB", [tex.point(lambda p, k=k: int(p * k)) for k in (0.42, 0.44, 0.47)])
    im = Image.blend(base, met, 0.55)
    d = ImageDraw.Draw(im)
    for _ in range(14):     # riscos de corte
        x = random.randint(0, w); y = random.randint(0, h); L = random.randint(20, 90); a = random.uniform(-0.4, 0.4)
        d.line((x, y, x + L * math.cos(a), y + L * math.sin(a)), fill=(150, 154, 160), width=1)
    g = Image.new("L", (w, h), 0); ImageDraw.Draw(g).ellipse((w * 0.1, -h * 0.6, w * 0.9, h * 0.55), fill=70)
    im = Image.composite(Image.new("RGB", (w, h), (190, 194, 200)), im, g.filter(ImageFilter.GaussianBlur(h * 0.25)))
    return im

def mascara(tela, cx, cy, w, h, giro):
    """polígono irregular, como chapa cortada com tesoura, com sombra no rosto"""
    pts = []
    for k in range(28):
        t = 2 * math.pi * k / 28; rx = w / 2 * (1 + random.uniform(-0.03, 0.03)); ry = h / 2 * (1 + random.uniform(-0.06, 0.06))
        x = rx * math.copysign(abs(math.cos(t)) ** 0.35, math.cos(t)); y = ry * math.copysign(abs(math.sin(t)) ** 0.7, math.sin(t))
        if y > 0 and abs(x) < w * 0.12: y -= h * 0.28 * (1 - abs(x) / (w * 0.12))          # recorte do nariz
        pts.append((x, y))
    c, s = math.cos(giro), math.sin(giro)
    P = [(cx + x * c - y * s, cy + x * s + y * c) for x, y in pts]
    som = Image.new("L", (W, H), 0); ImageDraw.Draw(som).polygon([(x + 10, y + 14) for x, y in P], fill=200)
    tela.paste((0, 0, 0), mask=som.filter(ImageFilter.GaussianBlur(12)))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(P, fill=255)
    tela.paste(chumbo(W, H), mask=m)
    ImageDraw.Draw(tela).line(P + [P[0]], fill=(40, 42, 46), width=2)

tela = Image.new("RGB", (W, H), (8, 8, 9))
# figura encapuzada (Mixkit 33858, licença gratuita) no centro, escura, avermelhada
fig = Image.open(IMG + "encapuzado_0.92.png").convert("RGB").resize((1280, 720)).crop((830, 0, 1250, 720))
fig = ImageEnhance.Brightness(fig).enhance(1.25); r, g, b = fig.split()
fig = Image.merge("RGB", (r.point(lambda p: int(p * 1.1)), g.point(lambda p: int(p * 0.55)), b.point(lambda p: int(p * 0.4))))
tela.paste(fig, (430, 0), rampa(fig.width, fig.height, larg=110))
# os dois rostos, grandes, saindo pelas bordas
for arq, x0, lado, olhos in (("miguel.jpg", -40, (0, 1), (145, 155, 190, 52)), ("manoel.jpg", 770, (1, 0), (157, 176, 205, 50))):
    f, s = rosto(arq, 760)
    tela.paste(ImageOps.colorize(f, (8, 8, 9), (236, 232, 224)), (x0, -10), rampa(f.width, f.height, lado, larg=170))
    cx, cy, w, h = olhos; mascara(tela, x0 + (cx - 10) * s, -10 + cy * s, w * s, h * s, random.uniform(-0.05, 0.05))
# vinheta, um traço de luz vermelha embaixo (velas) e grão
v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-W * 0.2, -H * 0.4, W * 1.2, H * 1.3), fill=255)
tela = Image.composite(tela, Image.blend(tela, Image.new("RGB", (W, H), (5, 5, 6)), 0.7), v.filter(ImageFilter.GaussianBlur(150)))
n = Image.effect_noise((W, H), 40).convert("L"); tela = Image.blend(tela, Image.merge("RGB", (n, n, n)), 0.04)
tela.save(OUT + "capa-H.jpg", quality=94); print("H ok")
