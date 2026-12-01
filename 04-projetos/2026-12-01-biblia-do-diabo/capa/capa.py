"""Capa: o retrato do diabo do Codex Gigas (página original, Biblioteca Nacional da Suécia), recortado no rosto,
com o livro inteiro ao lado para dar a escala. Só imagem real."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
import pathlib

F = pathlib.Path("/home/user/estudio-ia/05-biblioteca/fontes"); PAG = pathlib.Path("/home/user/mk/codex/pag")
OUT = pathlib.Path(__file__).resolve().parent.parent / "render"; OUT.mkdir(exist_ok=True)
W, H = 1280, 720
anton = lambda s: ImageFont.truetype(str(F / "font1.ttf"), s)
maq = lambda s: ImageFont.truetype(str(F / "font2.ttf"), s)

tela = Image.new("RGB", (W, H), (8, 3, 3))

# ---------- o diabo, grande, à direita ----------
pg = Image.open(PAG / "p0577.jpg").convert("RGB")
pw, ph = pg.size
# recorte do rosto e dos braços (o diabo ocupa x 0,10–0,56 e y 0,35–0,80 da página)
box = (int(0.07 * pw), int(0.33 * ph), int(0.58 * pw), int(0.66 * ph))
d = pg.crop(box)
d = ImageEnhance.Contrast(d).enhance(1.35)
d = d.point(lambda v: int(255 * (v / 255) ** 0.92))
d = ImageEnhance.Color(d).enhance(1.35)
k = H / d.height
d = d.resize((int(d.width * k), H), Image.LANCZOS)
x0 = W - d.width + 40
# máscara: some na esquerda para o texto
m = Image.new("L", d.size, 255)
gm = Image.new("L", (d.width, 1))
for x in range(d.width):
    gm.putpixel((x, 0), int(255 * min(1.0, max(0.0, (x - 30) / 260))))
m = gm.resize(d.size)
tela.paste(d, (x0, 0), m)

# vinheta vermelha
v = Image.new("L", (W, H), 0)
ImageDraw.Draw(v).ellipse([x0 - 120, -120, W + 260, H + 160], fill=255)
v = v.filter(ImageFilter.GaussianBlur(120))
escuro = Image.new("RGB", (W, H), (6, 2, 2))
tela = Image.composite(tela, escuro, v)
# leve tom vermelho nas sombras
r = ImageOps.colorize(tela.convert("L"), black=(6, 1, 1), mid=(120, 40, 28), white=(246, 228, 205), midpoint=110)
tela = Image.blend(tela, r, 0.45)

# ---------- o livro inteiro, pequeno, para a escala ----------
liv = Image.open(PAG / "p0627.jpg").convert("RGB")
liv = liv.crop((int(liv.width * 0.02), int(liv.height * 0.08), int(liv.width * 0.98), int(liv.height * 0.95)))
liv = liv.resize((330, int(330 * liv.height / liv.width)), Image.LANCZOS)
liv = ImageEnhance.Brightness(liv).enhance(0.9)
# bordas da foto somem no preto (o fundo cinza do estúdio fotográfico destoava)
# o fundo é cinza neutro (R≈G≈B, brilho médio): vira preto; o livro (creme e latão) fica
px = liv.load(); mv = Image.new("L", liv.size, 255); pm = mv.load()
for yy in range(liv.height):
    for xx in range(liv.width):
        r_, g_, b_ = px[xx, yy]
        if max(r_, g_, b_) - min(r_, g_, b_) < 14 and 60 < g_ < 150: pm[xx, yy] = 0
mv = mv.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(2))
liv = Image.composite(liv, Image.new("RGB", liv.size, (8, 3, 3)), mv)
sh = Image.new("L", (liv.width + 40, liv.height + 40), 0)
ImageDraw.Draw(sh).rectangle([20, 24, liv.width + 18, liv.height + 22], fill=200)
tela.paste(liv, (60, 500))

dr = ImageDraw.Draw(tela)
def tx(x, y, t, f, cor, s=7):
    for i in range(1, s): dr.text((x + i, y + i), t, font=f, fill=(0, 0, 0))
    dr.text((x, y), t, font=f, fill=cor)

tx(56, 70, "75 QUILOS · SÉCULO XIII", maq(36), (236, 196, 120), 4)
tx(48, 118, "A BÍBLIA", anton(150), (250, 244, 232), 8)
tx(48, 270, "DO DIABO", anton(150), (226, 38, 34), 8)
dr.rectangle([56, 466, 300, 472], fill=(226, 38, 34))

tela.save(OUT / "capa.jpg", quality=95)
tela.resize((336, 189), Image.LANCZOS).save("/tmp/claude-0/-home-user/92c53595-123f-5f72-a2cb-8850314da34a/scratchpad/codex/mini.png")
print("ok")
