"""Typy hracu v tymovem chatu: collectible character cards, one per slide, Nexo card at the end."""
from nexo_v3 import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "typy-hracu"); os.makedirs(OUT, exist_ok=True)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fB = lambda s: font("InterDisplay-Bold.otf", s)
fX = lambda s: font("InterDisplay-ExtraBold.otf", s)

CH = [
    dict(name="Nečtenář", sub="Nikdy nic nečetl", emo="sleeping_face_3d.png", col=(236, 96, 96), rar="Běžný", lvl=12,
         quote=("Petr", "jsem to nečetl, co se děje?", (240, 200, 90)),
         stats=[("Přečtené zprávy", 3), ("Výmluvy", 88), ("Pozdní příchody", 94)],
         ability="Zeptá se na všechno, co je o tři zprávy výš."),
    dict(name="Hodinář", sub="Kdy je ten trénink?", emo="thinking_face_3d.png", col=(240, 190, 80), rar="Běžný", lvl=21,
         quote=("Honza", "kdy je zítra trénink??", (100, 170, 240)),
         stats=[("Dotazy na čas", 99), ("Scroll nahoru", 2), ("Paměť", 12)],
         ability="Ptá se každý den. I když je trénink každý týden stejně."),
    dict(name="Palec", sub="Odpoví ok. Víc nic.", emo="thumbs_up_3d_default.png", col=(110, 200, 140), rar="Vzácný", lvl=34,
         quote=("Kuba", "ok", (200, 120, 220)),
         stats=[("Odpovědi ok", 100), ("Splněné tréninky", 0), ("Důvěryhodnost", 15)],
         ability="Potvrdí cokoli. Udělá něco? Nikdo neví."),
    dict(name="Tabulkář", sub="Já jen přidal sloupec", emo="grinning_face_with_sweat_3d.png", col=(90, 190, 200), rar="Vzácný", lvl=47,
         quote=("Ondra", "já jen přidal sloupec", (230, 140, 90)),
         stats=[("Rozbité vzorce", 97), ("Listy navíc", 85), ("Uzamčené soubory", 70)],
         ability="Každá jeho úprava vytvoří Docházka FINAL (3)."),
    dict(name="Duch", sub="Viděno. Žádná odpověď.", emo="ghost_3d.png", col=(176, 140, 240), rar="Epický", lvl=63,
         quote=("Marek", None, (240, 110, 120)),
         stats=[("Viděno", 100), ("Odpovědi", 0), ("Neviditelnost", 99)],
         ability="Všechno vidí, na nic nereaguje. Na trénink možná přijde."),
]
N = len(CH) + 3


def emoji(name, size):
    e = Image.open(os.path.join(HERE, "emoji", name)).convert("RGBA"); e = e.crop(e.getbbox())
    r = size / max(e.size)
    return e.resize((int(e.width * r), int(e.height * r)), Image.LANCZOS)


def put(img, c, x, y, ang=0):
    if ang:
        c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    b = img.convert("RGBA"); b.alpha_composite(c, (int(x), int(y))); return b.convert("RGB")


def card(ch, w=600, h=880, nexo=False):
    pad = 40
    col = ch["col"]
    c = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    # coloured glow + shadow
    g = Image.new("RGBA", c.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.rounded_rectangle([pad, pad, pad + w, pad + h], radius=44, fill=col + (150,))
    c = Image.alpha_composite(c, g.filter(ImageFilter.GaussianBlur(28)))
    # body: dark gradient with a coloured top
    body = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(body)
    for yy in range(h):
        t = yy / h
        top = tuple(int(col[i] * 0.55 + 26 * 0.45) for i in range(3))
        base = (26, 28, 34)
        k = max(0, 1 - t * 2.2)
        bd.line([(0, yy), (w, yy)], fill=tuple(int(top[i] * k + base[i] * (1 - k)) for i in range(3)) + (255,))
    if nexo:  # holographic sheen
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        for k2 in range(0, w + h, 6):
            a = int(26 * (1 + __import__("math").sin(k2 / 40)))
            sd.line([(k2, 0), (k2 - h, h)], fill=(200, 215, 255, a), width=3)
        body = Image.alpha_composite(body, sh)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=44, fill=255)
    c.paste(body, (pad, pad), m)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=44, outline=col + (255,), width=4)
    d.rounded_rectangle([pad + 12, pad + 12, pad + w - 12, pad + h - 12], radius=34, outline=(255, 255, 255, 40), width=2)
    # level + rarity
    d.text((pad + 36, pad + 30), str(ch["lvl"]), font=fX(84), fill=(245, 247, 250))
    d.text((pad + 40, pad + 120), "LVL", font=fS(24), fill=(230, 233, 240))
    rf = fS(24); rw = d.textlength(ch["rar"].upper(), font=rf) + 36
    d.rounded_rectangle([pad + w - 36 - rw, pad + 40, pad + w - 36, pad + 84], radius=22, fill=(16, 18, 22, 200), outline=col + (255,), width=2)
    d.text((pad + w - 36 - rw + 18, pad + 49), ch["rar"].upper(), font=rf, fill=col)
    # portrait
    e = emoji(ch["emo"], 270)
    c.alpha_composite(e, (pad + (w - e.width) // 2, pad + 110))
    # name
    nf = fX(66); d.text((pad + (w - d.textlength(ch["name"], font=nf)) / 2, pad + 400), ch["name"], font=nf, fill=(245, 247, 250))
    sf = fM(28); d.text((pad + (w - d.textlength(ch["sub"], font=sf)) / 2, pad + 482), ch["sub"], font=sf, fill=(190, 196, 208))
    # stats
    y = pad + 552
    for lab, v in ch["stats"]:
        d.text((pad + 44, y), lab, font=fS(26), fill=(225, 229, 236))
        vs = str(v) if isinstance(v, int) else v
        d.text((pad + w - 44 - d.textlength(vs, font=fX(30)), y - 4), vs, font=fX(30), fill=(245, 247, 250))
        d.rounded_rectangle([pad + 44, y + 40, pad + w - 44, y + 50], radius=5, fill=(255, 255, 255, 30))
        if isinstance(v, int) and v > 0:
            d.rounded_rectangle([pad + 44, y + 40, pad + 44 + (w - 88) * v / 100, y + 50], radius=5, fill=col + (255,))
        y += 78
    # ability
    d.line([(pad + 44, y + 10), (pad + w - 44, y + 10)], fill=(255, 255, 255, 40), width=2)
    block(d, ch["ability"], fM(24), pad + 44, y + 28, w - 88, (200, 205, 215), lh=1.3)
    return c


def bubble(name, text, ncol, seen=False):
    f, nf = fM(30), fS(24)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    if seen:
        w, h = 300, 80
    else:
        w = int(max(tmp.textlength(text, font=f) + 90, tmp.textlength(name, font=nf) + 60)); h = 104
    pad = 30
    c = Image.new("RGBA", (w + 2 * pad, h + 2 * pad + 10), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad + 6, pad + 12, pad + w + 6, pad + h + 12], radius=24, fill=(0, 0, 0, 190))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(c)
    if seen:
        d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=40, fill=(40, 44, 52, 255), outline=(70, 76, 88, 255), width=2)
        d.text((pad + 34, pad + 22), "Viděno 21:47", font=fS(28), fill=(170, 176, 188))
        return c
    d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=24, fill=(31, 44, 52, 255), outline=(58, 72, 82, 255), width=2)
    d.text((pad + 24, pad + 14), name, font=nf, fill=ncol)
    d.text((pad + 24, pad + 50), text, font=f, fill=(233, 237, 239))
    return c


S = []
# ---------- 1 cover: a fan of cards ----------
img = background(151, (540, 700, 1150))
d = ImageDraw.Draw(img); header(d, 0, N)
d.text((M, 176), "Typy hráčů", font=fX(96), fill=SILVER)
grad_text(img, (M, 280), "v týmovém chatu.", fX(76), SILVER, BLUE_L)
d = ImageDraw.Draw(img)
d.text((M, 380), "Který jsi ty? A kterého máte v týmu?", font=fM(34), fill=BODY)
for k, (i, x, y, a) in enumerate([(0, 30, 520, 12), (4, 640, 520, -12), (2, 300, 470, 0)]):
    cc = card(CH[i]).resize((int(680 * 0.62), int(960 * 0.62)), Image.LANCZOS)
    img = put(img, cc, x, y, a)
img = glass(img, (M, H - 130, M + 210, H - 64), radius=33, alpha=24, edge=120)
d = ImageDraw.Draw(img); d.text((M + 30, H - 117), "Posuň  →", font=fS(32), fill=SILVER)
S.append(img)

# ---------- 2..6 one character each, card alternates left/right ----------
for k, ch in enumerate(CH):
    img = background(160 + k, (700 if k % 2 == 0 else 400, 640, 1150))
    glow = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(glow).ellipse([100, 300, 980, 1200], fill=tuple(int(v * 0.35) for v in ch["col"]))
    img = add(img, glow.filter(ImageFilter.GaussianBlur(170)), 0.8)
    d = ImageDraw.Draw(img); header(d, k + 1, N)
    d.text((M, 172), f"Typ {k+1} z {len(CH)}", font=fS(30), fill=ch["col"])
    cc = card(ch)
    left = k % 2 == 0
    cx = 40 if left else W - cc.width - 40
    img = put(img, cc, cx, 230, 3 if left else -3)
    nm, tx, nc = ch["quote"]
    b = bubble(nm, tx, nc, seen=tx is None)
    bx = W - b.width - 10 if left else 10
    img = put(img, b, bx, 1110, -4 if left else 4)
    S.append(img)

# ---------- 7 the Nexo card ----------
img = background(170, (640, 600, 1150))
d = ImageDraw.Draw(img); header(d, N - 2, N)
d.text((M, 172), "Legendární karta", font=fS(30), fill=BLUE_L)
nexo = dict(name="Trenér s Nexem", sub="Ví, kdo opravdu trénoval", emo="trophy_3d.png", col=(122, 148, 232), rar="Legendární", lvl=99,
            stats=[("Ví, kdo trénoval", 100), ("Hledání v chatu", 0), ("Klidné nervy", 96)],
            ability="Plán týmu v mobilu, hotové tréninky odškrtnuté. Žádné ok.")
cc = card(nexo, nexo=True)
img = put(img, cc, 20, 230, 3)
img = place(img, phone("plan_full.jpg", 300), 700, 520, angle=-6, glow=True)
d = ImageDraw.Draw(img)
d.text((M, 1200), "Nekomplikuj si to.", font=fM(34), fill=BODY)
grad_text(img, (M, 1244), "Just train with Nexo.", fX(56), SILVER, BLUE_L)
S.append(img)

# ---------- 8 install ----------
S.append(Image.open(os.path.join(HERE, "..", "ig", "install-cz.jpg")).convert("RGB"))

for i, s in enumerate(S, 1):
    s.save(f"{OUT}/{i}.jpg", quality=92)
ims = [s.resize((324, 405)) for s in S]
c = Image.new("RGB", (332 * 4, 413 * 2), (255, 255, 255))
for i, im in enumerate(ims):
    c.paste(im, ((i % 4) * 332, (i // 4) * 413))
c.save("/home/claude/typy_preview.jpg", quality=88)
