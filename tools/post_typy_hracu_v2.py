"""Typy hracu v tymovem chatu v2: meme native. Real looking group chats on phones, plain spoken headlines."""
from nexo_v3 import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "typy-hracu"); os.makedirs(OUT, exist_ok=True)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fB = lambda s: font("InterDisplay-Bold.otf", s)
fX = lambda s: font("InterDisplay-ExtraBold.otf", s)
NC = {"Trenér": (110, 200, 140), "Petr": (240, 200, 90), "Honza": (100, 170, 240), "Kuba": (200, 120, 220),
      "Ondra": (230, 140, 90), "Marek": (240, 110, 120), "Tomáš": (120, 220, 210)}
EMO = {"💀": "skull_3d.png", "😅": "grinning_face_with_sweat_3d.png", "👍": "thumbs_up_3d_default.png", "🙄": "face_with_rolling_eyes_3d.png"}


def emoji(name, size):
    e = Image.open(os.path.join(HERE, "emoji", name)).convert("RGBA"); e = e.crop(e.getbbox())
    r = size / max(e.size); return e.resize((int(e.width * r), int(e.height * r)), Image.LANCZOS)


def chat_screen(fname, msgs, title="Florbal A tým"):
    """msgs: list of dicts: who, text, t, me(bool), kind: text|seen|day|file, emo"""
    CW, CHh = 780, 1688
    im = Image.new("RGB", (CW, CHh), (11, 20, 26)); d = ImageDraw.Draw(im)
    d.text((60, 34), "21:47", font=fS(30), fill=(230, 230, 230))
    d.rectangle([0, 100, CW, 250], fill=(22, 32, 40))
    d.text((40, 140), "<", font=fS(52), fill=(160, 170, 178))
    d.ellipse([90, 128, 182, 220], fill=(60, 74, 86)); d.text((118, 148), "FA", font=fS(34), fill=(220, 225, 230))
    d.text((204, 136), title, font=fS(38), fill=(235, 238, 240))
    d.text((204, 186), "Petr, Honza, Kuba a 19 dalších", font=fM(26), fill=(140, 150, 158))
    y = 270
    for m in msgs:
        k = m.get("kind", "text")
        if k == "day":
            f = fS(30); w = d.textlength(m["text"], font=f) + 44
            d.rounded_rectangle([(CW - w) / 2, y, (CW + w) / 2, y + 54], radius=16, fill=(30, 42, 50))
            d.text(((CW - w) / 2 + 22, y + 10), m["text"], font=f, fill=(150, 160, 168)); y += 76; continue
        if k == "seen":
            d.text((CW - 40 - d.textlength(m["text"], font=fM(32)), y - 6), m["text"], font=fM(32), fill=(160, 168, 176)); y += 60; continue
        me = m.get("me", False); f = fM(44); maxw = 660
        if k == "file":
            w, lines = 560, []
            h = 160
        elif k == "big":
            lines = [""]; w = 200; h = 150 if not me else 120
        else:
            lines = wrap(d, m["text"], f, maxw - 40)
            w = max(int(max(d.textlength(l, font=f) for l in lines)) + 60 + (62 if m.get("emo") else 0), 220)
            h = 58 * len(lines) + (112 if not me else 74)
        x = CW - 30 - w if me else 30
        d.rounded_rectangle([x, y, x + w, y + h], radius=22, fill=(0, 92, 75) if me else (31, 44, 52))
        yy = y + 14
        if not me:
            d.text((x + 24, yy), m["who"], font=fS(34), fill=NC[m["who"]]); yy += 46
        if k == "file":
            d.rounded_rectangle([x + 18, yy, x + w - 18, yy + 70], radius=12, fill=(22, 34, 42))
            d.rounded_rectangle([x + 30, yy + 12, x + 76, yy + 58], radius=8, fill=(33, 115, 70))
            d.text((x + 40, yy + 18), "X", font=fS(28), fill=(255, 255, 255))
            d.text((x + 92, yy + 10), m["text"], font=fS(28), fill=(233, 237, 239))
            d.text((x + 92, yy + 42), "Excel · 48 kB", font=fM(20), fill=(140, 150, 158))
        elif k == "big":
            e = emoji(EMO[m["text"]], 84); im.paste(e, (x + 24, yy), e)
        else:
            for l in lines:
                d.text((x + 24, yy), l, font=f, fill=(233, 237, 239)); yy += 58
            if m.get("emo"):
                e = emoji(EMO[m["emo"]], 46); im.paste(e, (int(x + 24 + d.textlength(lines[-1], font=f) + 12), int(yy - 56)), e)
        d.text((x + w - 24 - d.textlength(m["t"], font=fM(24)), y + h - 36), m["t"], font=fM(24), fill=(140, 150, 158))
        y += h + 22
    d.rectangle([0, CHh - 130, CW, CHh], fill=(22, 32, 40))
    d.rounded_rectangle([30, CHh - 108, CW - 130, CHh - 30], radius=40, fill=(31, 44, 52))
    d.text((70, CHh - 88), "Zpráva", font=fM(30), fill=(140, 150, 158))
    d.ellipse([CW - 110, CHh - 112, CW - 26, CHh - 28], fill=(0, 168, 132))
    im.save(SH + fname, quality=95)


T = [
    dict(h=["Ten, co ", "nic nečte."], hl="nic nečte.", note="Odpoví až večer. Na zprávu z rána.", f="typ1.jpg", col=(236, 96, 96),
         react=("💀", "14"), msgs=[
        dict(who="Trenér", text="Sraz 17:15 u vchodu, trénink od 17:30. S sebou bílý dres a pití.", t="08:12", me=True),
        dict(who="Honza", text="👍", t="08:20", kind="big"),
        dict(who="Ondra", text="budu", t="09:41"),
        dict(who="Petr", text="počkat, to je dneska??", t="18:52")]),
    dict(h=["Ten, co se ", "pořád ptá na čas."], hl="pořád ptá na čas.", note="Trénink je přitom celej rok ve stejnou dobu.", f="typ2.jpg", col=(240, 180, 70),
         react=("🙄", "9"), msgs=[
        dict(who="Honza", text="v kolik zítra?", t="Po 20:04"),
        dict(who="Honza", text="a dneska v kolik?", t="Út 11:30"),
        dict(who="Honza", text="zítra stejně?", t="St 22:10"),
        dict(who="Trenér", text="Honzo. Úterý a čtvrtek. 17:30. Celej rok.", t="St 22:11", me=True)]),
    dict(h=["Ten, co odpoví ", "jen palcem."], hl="jen palcem.", note="Udělal ty dřepy? To ví jen on.", f="typ3.jpg", col=(110, 200, 140),
         react=("😂", "11"), msgs=[
        dict(who="Trenér", text="Doma 3x20 dřepů a 3x15 kliků. Pošlete video.", t="Po 18:00", me=True),
        dict(who="Kuba", text="👍", t="Po 18:01", kind="big"),
        dict(who="Trenér", text="Kubo, kde je video?", t="Pá 21:30", me=True),
        dict(who="Kuba", text="👍", t="Pá 23:59", kind="big")]),
    dict(h=["Ten, co to všechno ", "\u201evylepší\u201c."], hl="\u201evylepší\u201c.", note="Po jeho úpravě nikdo nic nenajde.", f="typ4.jpg", col=(80, 190, 210),
         react=("😂", "7"), msgs=[
        dict(who="Ondra", text="Dochazka_upravena_NOVA.xlsx", t="20:40", kind="file"),
        dict(who="Ondra", text="trochu jsem to předělal, ať je to přehlednější", t="20:41"),
        dict(who="Trenér", text="kde jsou jména?", t="20:55", me=True),
        dict(who="Ondra", text="na druhým listu. asi", t="21:20")]),
    dict(h=["Ten, co dá ", "jen přečteno."], hl="jen přečteno.", note="A pak se zeptá, proč nehraje.", f="typ5.jpg", col=(176, 140, 240),
         react=("💀", "18"), msgs=[
        dict(who="Trenér", text="Marku, hraješ v sobotu?", t="Čt 18:30", me=True),
        dict(kind="seen", text="Přečteno 18:31"),
        dict(who="Trenér", text="Potřebuju to vědět do zítra.", t="Pá 12:00", me=True),
        dict(kind="seen", text="Přečteno 12:02"),
        dict(who="Marek", text="co je v sobotu?", t="Ne 21:47")]),
]
for t in T:
    chat_screen(t["f"], t["msgs"])
N = len(T) + 3


def put(img, c, x, y, ang=0):
    if ang:
        c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    b = img.convert("RGBA"); b.alpha_composite(c, (int(x), int(y))); return b.convert("RGB")


S = []
# ---------- cover: three chats ----------
img = background(181, (540, 700, 1150))
d = ImageDraw.Draw(img); header(d, 0, N)
d.text((M, 176), "Typy hráčů", font=fX(96), fill=SILVER)
grad_text(img, (M, 280), "v týmovém chatu.", fX(76), SILVER, BLUE_L)
d = ImageDraw.Draw(img)
d.text((M, 380), "Každý tým má aspoň tři z nich.", font=fM(34), fill=BODY)
img = place(img, phone("typ3.jpg", 290), 30, 520, angle=-9, glow=False)
img = place(img, phone("typ5.jpg", 290), 730, 520, angle=9, glow=False)
img = place(img, phone("typ1.jpg", 320), 370, 470, angle=0, glow=True)
img = glass(img, (M, H - 130, M + 210, H - 64), radius=33, alpha=24, edge=120)
d = ImageDraw.Draw(img); d.text((M + 30, H - 117), "Posuň  →", font=fS(32), fill=SILVER)
S.append(img)

# ---------- one type per slide: colour wash, highlighted headline, big number, pops ----------
def stamp(text, col, size=40):
    f = fX(size); tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(tmp.textlength(text, font=f)) + 60; h = int(size * 1.9)
    c = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([10, 10, 10 + w, 10 + h], radius=16, fill=col + (255,), outline=(255, 255, 255, 230), width=4)
    d.text((40, 10 + (h - size) / 2 - 4), text, font=f, fill=(16, 18, 22))
    return c


def notif(text, sub):
    w, h = 640, 120
    c = Image.new("RGBA", (w + 40, h + 50), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 26, 20 + w, 26 + h], radius=32, fill=(0, 0, 0, 170))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([20, 16, 20 + w, 16 + h], radius=32, fill=(52, 56, 64, 245), outline=(110, 116, 128, 255), width=2)
    d.rounded_rectangle([44, 40, 116, 112], radius=18, fill=(0, 168, 132))
    d.rounded_rectangle([62, 60, 98, 90], radius=8, fill=(255, 255, 255))
    d.text((138, 38), text, font=fS(28), fill=(240, 242, 246))
    d.text((138, 76), sub, font=fM(26), fill=(200, 204, 212))
    d.text((20 + w - 90, 38), "teď", font=fM(22), fill=(170, 176, 188))
    return c


def react_chip(e, n):
    c = Image.new("RGBA", (220, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([10, 10, 200, 100], radius=45, fill=(40, 46, 54, 255), outline=(16, 18, 22, 255), width=5)
    em = emoji(EMO[e] if e in EMO else "face_with_tears_of_joy_3d.png", 60); c.paste(em, (34, 25), em)
    d.text((110, 30), n, font=fX(44), fill=(245, 247, 250))
    return c


EMO["😂"] = "face_with_tears_of_joy_3d.png"
for k, t in enumerate(T):
    col = t["col"]
    img = background(190 + k, (700 if k % 2 == 0 else 380, 640, 1150))
    wash = Image.new("RGB", (W, H), (0, 0, 0)); wd = ImageDraw.Draw(wash)
    wd.ellipse([-200, 500, 1280, 1700], fill=tuple(int(v * 0.55) for v in col))
    img = add(img, wash.filter(ImageFilter.GaussianBlur(170)), 0.9)
    # diagonal colour band behind the phone
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    bd.polygon([(0, 900), (W, 640), (W, 860), (0, 1120)], fill=col + (60,))
    img = Image.alpha_composite(img.convert("RGBA"), band.filter(ImageFilter.GaussianBlur(6))).convert("RGB")
    d = ImageDraw.Draw(img); header(d, k + 1, N)
    # giant number
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((W - 470, 380), f"#{k+1}", font=fX(380), fill=(0, 0, 0, 0), stroke_width=4, stroke_fill=col + (120,))
    img = Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")
    d = ImageDraw.Draw(img)
    d.text((M, 176), f"Typ {k+1} / {len(T)}", font=fX(30), fill=col)
    # headline with marker highlight on the key part
    hf = fX(76)
    y = 222
    d.text((M, y), t["h"][0].strip(), font=hf, fill=SILVER); y += 88
    hl = t["hl"]; tw = d.textlength(hl, font=hf)
    hlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(hlay).rounded_rectangle([M - 12, y + 18, M + tw + 14, y + 86], radius=10, fill=col + (235,))
    img = Image.alpha_composite(img.convert("RGBA"), hlay.rotate(-1.2, center=(M, y + 50), resample=Image.BICUBIC)).convert("RGB")
    d = ImageDraw.Draw(img)
    d.text((M, y), hl, font=hf, fill=(16, 18, 22)); y += 96
    block(d, t["note"], fM(32), M, y + 6, W - 2 * M, BODY, lh=1.3)
    left = k % 2 == 1
    ph = phone(t["f"], 540)
    px = 70 if left else W - ph.width - 70
    py = y + 80
    img = place(img, ph, px, py, angle=-4 if left else 4, glow=False)
    # pops: notification banner, reaction chip, stamp
    n = notif("Florbal A tým", ["47 nových zpráv", "Honza: v kolik?", "Kuba: 👍".replace(" 👍", " poslal palec"), "Ondra poslal soubor", "Trenér: Marku?"][k])
    nx = (px + 120) if left else (px - 150)
    img = put(img, n, max(10, min(W - n.width - 10, nx)), py + 40, -3 if left else 3)
    rc = react_chip(*t["react"])
    img = put(img, rc, (px + ph.width - 60) if left else (px - 120), H - 250, 8 if left else -8)
    st = stamp("ZNÁŠ HO?", col)
    img = put(img, st, (W - st.width - 30) if left else 30, H - 150, -7 if left else 7)
    S.append(img)

# ---------- Nexo slide ----------
img = background(199, (640, 600, 1150))
d = ImageDraw.Draw(img); header(d, N - 2, N)
d.text((M, 176), "A pak je trenér,", font=fX(74), fill=SILVER)
grad_text(img, (M, 260), "co má Nexo.", fX(74), SILVER, BLUE_L)
img = place(img, phone("plan_full.jpg", 360), 620, 380, angle=4, glow=True)
d = ImageDraw.Draw(img)
yy = 460
for a, b in [("Plán je v mobilu", "nikdo se nemusí ptát, kdy je trénink"), ("Hráč odškrtne hotovo", "žádné ok, které nic neznamená"), ("Trenér vidí, kdo trénoval", "bez tabulek a bez ptaní")]:
    img = glass(img, (M, yy, 590, yy + 150), radius=28, alpha=18, edge=100)
    d = ImageDraw.Draw(img)
    d.ellipse([M + 24, yy + 30, M + 64, yy + 70], fill=BLUE)
    d.line([(M + 34, yy + 50), (M + 42, yy + 58), (M + 55, yy + 41)], fill=(255, 255, 255), width=4)
    d.text((M + 84, yy + 28), a, font=fS(30), fill=SILVER)
    block(d, b, fM(24), M + 84, yy + 74, 430, BODY, lh=1.25)
    yy += 172
d.text((M, 1200), "Nekomplikuj si to.", font=fM(34), fill=BODY)
grad_text(img, (M, 1244), "Just train with Nexo.", fX(56), SILVER, BLUE_L)
S.append(img)
S.append(Image.open(os.path.join(HERE, "..", "ig", "install-cz.jpg")).convert("RGB"))

# ---------- energetic cover (built last so it can use the helpers) ----------
img = background(181, (540, 700, 1150))
wash = Image.new("RGB", (W, H), (0, 0, 0)); wd = ImageDraw.Draw(wash)
for (cx, cy, c) in [(200, 900, T[0]["col"]), (540, 760, T[2]["col"]), (900, 900, T[4]["col"])]:
    wd.ellipse([cx - 330, cy - 330, cx + 330, cy + 330], fill=tuple(int(v * 0.5) for v in c))
img = add(img, wash.filter(ImageFilter.GaussianBlur(150)), 0.9)
d = ImageDraw.Draw(img); header(d, 0, N)
d.text((M, 176), "Typy hráčů", font=fX(96), fill=SILVER)
hl = "v týmovém chatu."; hf = fX(76); tw = d.textlength(hl, font=hf)
hlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(hlay).rounded_rectangle([M - 12, 300, M + tw + 14, 368], radius=10, fill=BLUE_L + (235,))
img = Image.alpha_composite(img.convert("RGBA"), hlay.rotate(-1.2, center=(M, 334), resample=Image.BICUBIC)).convert("RGB")
d = ImageDraw.Draw(img); d.text((M, 282), hl, font=hf, fill=(16, 18, 22))
d.text((M, 392), "Každý tým má aspoň tři z nich.", font=fM(34), fill=BODY)
img = place(img, phone("typ3.jpg", 300), 20, 540, angle=-10, glow=False)
img = place(img, phone("typ5.jpg", 300), 740, 540, angle=10, glow=False)
img = place(img, phone("typ1.jpg", 340), 360, 480, angle=0, glow=True)
img = put(img, react_chip("💀", "32"), 640, 1050, -8)
img = put(img, react_chip("😂", "21"), 60, 960, 8)
st = stamp("ZNÁŠ JE VŠECHNY?", BLUE_L, 36)
img = put(img, st, W - st.width - 40, H - 150, -6)
img = glass(img, (M, H - 130, M + 210, H - 64), radius=33, alpha=24, edge=120)
d = ImageDraw.Draw(img); d.text((M + 30, H - 117), "Posuň  →", font=fS(32), fill=SILVER)
S[0] = img

for f in os.listdir(OUT):
    os.remove(os.path.join(OUT, f))
for i, s in enumerate(S, 1):
    s.save(f"{OUT}/{i}.jpg", quality=92)
ims = [s.resize((324, 405)) for s in S]
c = Image.new("RGB", (332 * 4, 413 * 2), (255, 255, 255))
for i, im in enumerate(ims):
    c.paste(im, ((i % 4) * 332, (i // 4) * 413))
c.save("/home/claude/typy_preview.jpg", quality=88)
