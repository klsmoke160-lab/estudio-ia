"""Capas no padrão das que mais estouraram no tema (pesquisa de 02/12): o livro real como objeto, uma pessoa
dando a escala, pouco texto. Foto: funcionário da Biblioteca Nacional da Suécia com o Codex Gigas aberto
na página do diabo, 1929 (publicada pela própria biblioteca).
Saídas: render/capa-A.jpg (com pergunta) e render/capa-B.jpg (sem texto, círculo no diabo)."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps, ImageChops
import pathlib

F = pathlib.Path("/home/user/estudio-ia/05-biblioteca/fontes")
OUT = pathlib.Path(__file__).resolve().parent.parent / "render"
FOTO = "/home/user/mk/codex/kb/homem1929a.jpg"
W, H = 1280, 720
anton = lambda s: ImageFont.truetype(str(F / "font1.ttf"), s)
maq = lambda s: ImageFont.truetype(str(F / "font2.ttf"), s)

def base():
    im = Image.open(FOTO).convert("L")
    w, h = im.size
    ch = int(w * 9 / 16); y0 = int((h - ch) * 0.45)
    im = im.crop((0, y0, w, y0 + ch)).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.35)
    im = im.point(lambda v: int(255 * (v / 255) ** 1.1))
    # sépia escuro, como foto de arquivo
    rgb = ImageOps.colorize(im, black=(10, 6, 4), mid=(118, 92, 66), white=(240, 226, 200), midpoint=120)
    # o diabo em vermelho: só a área da figura (x 0,66–0,81, y 0,36–0,79 do quadro), pela luminância
    dx0, dy0, dx1, dy1 = int(0.655 * W), int(0.35 * H), int(0.815 * W), int(0.80 * H)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse([dx0, dy0, dx1, dy1], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(18))
    # só o traço: pixels bem mais escuros que o pergaminho em volta (fundo local = desfoque grande)
    fundo = im.filter(ImageFilter.GaussianBlur(14))
    escuro = ImageChops.subtract(fundo, im).point(lambda v: min(255, int(max(0, v - 6) * 9)))
    m = ImageChops.multiply(m, escuro)
    vermelho = ImageOps.colorize(im, black=(70, 4, 2), mid=(215, 36, 24), white=(255, 120, 90), midpoint=100)
    rgb = Image.composite(vermelho, rgb, m)
    # vinheta
    v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse([-260, -220, W + 260, H + 220], fill=255)
    rgb = Image.composite(rgb, Image.new("RGB", (W, H), (4, 2, 1)), v.filter(ImageFilter.GaussianBlur(140)))
    return rgb, (dx0, dy0, dx1, dy1)

def tx(d, x, y, t, f, cor, s=7):
    for i in range(1, s): d.text((x + i, y + i), t, font=f, fill=(0, 0, 0))
    d.text((x, y), t, font=f, fill=cor)

# ---------- A: pergunta curta ----------
a, box = base()
# escurece o canto inferior esquerdo para o texto
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).rectangle([0, int(H * 0.52), int(W * 0.56), H], fill=210)
a = Image.composite(Image.new("RGB", (W, H), (6, 3, 2)), a, g.filter(ImageFilter.GaussianBlur(60)))
d = ImageDraw.Draw(a)
tx(d, 46, 438, "ESCRITA EM", anton(104), (250, 244, 230), 7)
tx(d, 46, 548, "UMA NOITE?", anton(104), (238, 44, 34), 7)
d.rounded_rectangle([46, 384, 196, 428], radius=6, fill=(238, 44, 34))
d.text((60, 386), "75 KG", font=maq(36), fill=(255, 250, 240))
a.save(OUT / "capa-A.jpg", quality=95)

# ---------- B: sem texto, círculo no diabo ----------
b, (x0, y0, x1, y1) = base()
d = ImageDraw.Draw(b)
cx, cy = (x0 + x1) // 2, (y0 + y1) // 2; rx, ry = (x1 - x0) // 2 + 26, (y1 - y0) // 2 + 18
for k in range(4):
    d.ellipse([cx - rx - k, cy - ry - k, cx + rx + k, cy + ry + k], outline=(238, 40, 32), width=4)
b.save(OUT / "capa-B.jpg", quality=95)

mini = Image.new("RGB", (336 * 2 + 12, 189), (20, 20, 20))
mini.paste(a.resize((336, 189), Image.LANCZOS), (0, 0)); mini.paste(b.resize((336, 189), Image.LANCZOS), (348, 0))
mini.save("/tmp/claude-0/-home-user/92c53595-123f-5f72-a2cb-8850314da34a/scratchpad/capas/mini_AB.png")
print("ok")
