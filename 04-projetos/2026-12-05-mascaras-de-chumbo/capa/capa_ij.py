"""Capas I e J: mesma estrutura das capas mais vistas (dois rostos grandes + chumbo nos olhos),
mas com tudo no MESMO tratamento, porque a H misturava três linguagens (foto gráfica, chapa desenhada e filmagem colorida).
I = tudo impresso em jornal (retícula sobre papel velho). J = tudo no escuro, luz de vela vinda de baixo. Sem letreiro, sem IA."""
import math, random
from PIL import Image, ImageOps, ImageEnhance, ImageFilter, ImageDraw, ImageChops
W, H = 1280, 720; IMG = "/home/user/mk/mascaras/img/"; OUT = "render/"; random.seed(3)
OLHOS = {"miguel.jpg": (148, 156, 200, 56), "manoel.jpg": (160, 175, 215, 54)}   # cx, cy, largura, altura (foto 300x400)

def rosto(arq, h):
    im = ImageOps.grayscale(Image.open(IMG + arq)).crop((10, 0, 290, 395))
    im = ImageEnhance.Contrast(ImageOps.autocontrast(im, cutoff=1)).enhance(1.3)
    s = h / 395; return im.resize((int(im.width * s), h), Image.LANCZOS), s

def chapa(cx, cy, w, h):
    """contorno de chapa cortada à mão, com o recorte do nariz"""
    P = []
    for k in range(36):
        t = 2 * math.pi * k / 36
        x = w / 2 * math.copysign(abs(math.cos(t)) ** 0.3, math.cos(t)) * (1 + random.uniform(-.02, .02))
        y = h / 2 * math.copysign(abs(math.sin(t)) ** 0.6, math.sin(t)) * (1 + random.uniform(-.05, .05))
        if y > 0 and abs(x) < w * .1: y -= h * .3 * (1 - abs(x) / (w * .1))
        P.append((cx + x, cy + y))
    return P

def reticula(g, passo=7, ang=45):
    """retícula de jornal: pontos pretos com raio pela escuridão"""
    big = g.rotate(ang, expand=1, fillcolor=255); bw, bh = big.size
    out = Image.new("L", big.size, 255); d = ImageDraw.Draw(out); px = big.resize((bw // passo + 1, bh // passo + 1), Image.BILINEAR).load()
    for j in range(bh // passo + 1):
        for i in range(bw // passo + 1):
            r = (1 - px[i, j] / 255) ** 0.8 * passo * 0.72
            if r > .4: x, y = i * passo + passo / 2, j * passo + passo / 2; d.ellipse((x - r, y - r, x + r, y + r), fill=0)
    out = out.rotate(-ang, fillcolor=255); return out.crop(((out.width - g.width) // 2, (out.height - g.height) // 2, (out.width - g.width) // 2 + g.width, (out.height - g.height) // 2 + g.height))

def montar(fundo_cinza, alto, xs):
    """tela cinza com os dois rostos e as chapas, antes do tratamento"""
    t = Image.new("L", (W, H), fundo_cinza); m = Image.new("L", (W, H), 0); pl = []
    for (arq, x0) in zip(("miguel.jpg", "manoel.jpg"), xs):
        f, s = rosto(arq, alto); y0 = H - alto + 40
        mk = Image.new("L", f.size, 0); ImageDraw.Draw(mk).rectangle((70, 30, f.width - 70, f.height + 99), fill=255)
        t.paste(f, (x0, y0), mk.filter(ImageFilter.GaussianBlur(45))); cx, cy, w, h = OLHOS[arq]   # bordas somem no fundo; cx, cy, w, h = OLHOS[arq]
        pl.append(chapa(x0 + (cx - 10) * s, y0 + cy * s, w * s * 1.05, h * s * 1.1))
    return t, pl

# ---------- I: jornal ----------
t, pl = montar(255, 780, (-30, 690))
papel = Image.new("RGB", (W, H), (226, 216, 194))
n = Image.effect_noise((W // 4, H // 4), 40).convert("L").resize((W, H), Image.BICUBIC)
papel = ImageChops.multiply(papel, Image.merge("RGB", [n.point(lambda p: 200 + p // 5)] * 3))
r = reticula(t.filter(ImageFilter.GaussianBlur(1)), 6)
tinta = Image.new("RGB", (W, H), (28, 26, 24)); I = Image.composite(papel, tinta, r)
d = ImageDraw.Draw(I)
for P in pl:   # chapa em tinta chapada com borda clara de corte, como foto retocada à mão no jornal
    d.polygon(P, fill=(24, 23, 22)); d.line(P + [P[0]], fill=(120, 116, 108), width=2)
d.line((640, 60, 640, 660), fill=(190, 30, 34), width=6)   # vinco vermelho entre os dois (único acento)
v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-W * .15, -H * .3, W * 1.15, H * 1.3), fill=255)
I = Image.composite(I, ImageChops.multiply(I, Image.new("RGB", (W, H), (150, 140, 125))), v.filter(ImageFilter.GaussianBlur(120)))
I.save(OUT + "capa-I.jpg", quality=94)

# ---------- J: escuro, luz de vela ----------
t, pl = montar(0, 800, (-20, 700))
luz = Image.linear_gradient("L").resize((W, H)).point(lambda p: int(60 + p * .75))      # mais luz embaixo
t = ImageChops.multiply(t, luz)
J = ImageOps.colorize(t, (6, 4, 4), (240, 196, 150), mid=(120, 62, 34))
for P in pl:
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(P, fill=255)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).polygon([(x + 6, y + 12) for x, y in P], fill=230)
    J.paste((0, 0, 0), mask=sh.filter(ImageFilter.GaussianBlur(10)))
    tex = Image.effect_noise((W, H), 50).convert("L").filter(ImageFilter.GaussianBlur(1.5)).filter(ImageFilter.EMBOSS)
    met = ImageOps.colorize(tex, (12, 12, 14), (78, 76, 76))
    bx = [p[0] for p in P]; by = [p[1] for p in P]
    g = Image.linear_gradient("L").resize((W, H)).point(lambda p: int(p * .5))
    met = ImageChops.add(met, Image.merge("RGB", [g.point(lambda p: int(p * k)) for k in (.5, .3, .15)]))   # reflexo quente da vela embaixo
    J.paste(met, mask=m); ImageDraw.Draw(J).line(P + [P[0]], fill=(170, 120, 80), width=2)
vela = Image.new("L", (W, H), 0); ImageDraw.Draw(vela).ellipse((470, 560, 810, 900), fill=160)
J = ImageChops.screen(J, Image.merge("RGB", [vela.filter(ImageFilter.GaussianBlur(90)).point(lambda p, k=k: int(p * k)) for k in (1, .45, .15)]))
v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-W * .2, -H * .2, W * 1.2, H * 1.4), fill=255)
J = Image.composite(J, Image.new("RGB", (W, H), (4, 3, 3)), v.filter(ImageFilter.GaussianBlur(160)))
n = Image.effect_noise((W, H), 50).convert("L"); J = Image.blend(J, Image.merge("RGB", (n, n, n)), .035)
J.save(OUT + "capa-J.jpg", quality=94); print("ok")
