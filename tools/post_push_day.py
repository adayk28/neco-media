"""Trenink tydne: Hrudnik by Nexo. Editorial layout: giant type, one exercise per slide, CTA to add it in Nexo."""
from nexo_v3 import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "push-day"); os.makedirs(OUT, exist_ok=True)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fB = lambda s: font("InterDisplay-Bold.otf", s)
fX = lambda s: font("InterDisplay-ExtraBold.otf", s)
EX = [
    ("Bench press", "4 × 8", "2 min", "Lopatky stáhni k sobě a dolů. Činku spouštěj pod kontrolou na spodní část hrudníku."),
    ("Dips", "3 × 10", "90 s", "Trup drž vzpřímeně a lokty u těla. Tak jde víc práce do tricepsu než do hrudníku."),
    ("Cable fly", "3 × 12", "60 s", "Lokty drž celou dobu lehce pokrčené. V nejužším bodě se na vteřinu zastav."),
    ("Tricep pushdown", "3 × 12", "60 s", "Lokty přilep k bokům a hýbej jen předloktím. Dole ruce úplně propni."),
    ("Incline dumbbell press", "3 × 10", "90 s", "Lavici nastav na 30 až 45 stupňů. Nahoře jednoručky nespojuj, ať hrudník zůstane pod napětím."),
    ("Single arm tricep pushdown", "3 × 12", "60 s", "Na každou ruku zvlášť. Slabší ruka se nemá kde schovat, tak jdi pomalu a čistě."),
]
N = len(EX) + 3


def outline_text(img, xy, text, f, color=(122, 148, 232), width=3, alpha=150):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text(xy, text, font=f, fill=(0, 0, 0, 0), stroke_width=width, stroke_fill=color + (alpha,))
    b = img.convert("RGBA"); b.alpha_composite(lay); return b.convert("RGB")


def chip_at(d, x, y, text, f, fill, col, edge=None, padx=26, h=56):
    w = d.textlength(text, font=f) + 2 * padx
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=fill, outline=edge, width=2 if edge else 0)
    d.text((x + padx, y + (h - f.size) / 2 - 3), text, font=f, fill=col)
    return x + w


S = []
# ---------- 1 cover: giant type ----------
img = background(111, (520, 640, 1100))
d = ImageDraw.Draw(img); header(d, 0, N)
d = ImageDraw.Draw(img)
chip_at(d, M, 176, "Trénink týdne", fS(28), (37, 49, 96), SILVER, BLUE_L)
img = outline_text(img, (M - 20, 230), "PUSH", fX(330), width=3, alpha=110)
grad_text(img, (M - 20, 520), "DAY", fX(330), SILVER, BLUE_L)
d = ImageDraw.Draw(img)
d.text((M, 900), "by Nexo", font=fB(56), fill=SILVER)
img = place(img, phone("library.jpg", 330), 640, 520, angle=8, glow=True)
d = ImageDraw.Draw(img)
x = M; y = 1000
for t in ["6 cviků", "zhruba 60 min", "Hrudník a triceps"]:
    x = chip_at(d, x, y, t, fS(28), (40, 44, 54), SILVER, (80, 86, 100)) + 12
d.text((M, 1090), "Celý trénink si přidáš do Nexa", font=fM(30), fill=BODY)
d.text((M, 1130), "jedním klepnutím. Odkaz je v popisku.", font=fM(30), fill=BODY)
img = glass(img, (M, H - 130, M + 210, H - 64), radius=33, alpha=24, edge=120)
d = ImageDraw.Draw(img); d.text((M + 30, H - 117), "Posuň  →", font=fS(32), fill=SILVER)
S.append(img)

# ---------- 2..6 one exercise per slide ----------
for k, (name, sr, rest, tip) in enumerate(EX):
    img = background(120 + k, (300 + k * 120, 500, 1100))
    d = ImageDraw.Draw(img); header(d, k + 1, N)
    img = outline_text(img, (W - 520, 120), f"0{k+1}", fX(400), width=3, alpha=90)
    d = ImageDraw.Draw(img)
    # progress dots
    for j in range(len(EX)):
        c = BLUE_L if j <= k else (60, 64, 78)
        d.rounded_rectangle([M + j * 74, 190, M + j * 74 + 62, 198], radius=4, fill=c)
    d.text((M, 240), f"Cvik {k+1} z {len(EX)}", font=fS(30), fill=BLUE_L)
    y = block(d, name, fX(84 if len(name) < 16 else 70), M, 290, W - 2 * M, SILVER, lh=1.04)
    # big numbers
    yy = 600
    grad_text(img, (M, yy), sr, fX(170), SILVER, BLUE_L)
    d = ImageDraw.Draw(img)
    d.text((M + 6, yy + 196), "série × opakování", font=fM(30), fill=BODY)
    img = glass(img, (700, yy + 20, W - M, yy + 200), radius=30, alpha=20, edge=110)
    d = ImageDraw.Draw(img)
    d.text((732, yy + 46), "Pauza", font=fS(28), fill=BODY)
    d.text((732, yy + 86), rest, font=fX(72), fill=SILVER)
    # tip card
    img = glass(img, (M, 900, W - M, 1130), radius=32, alpha=18, edge=100)
    d = ImageDraw.Draw(img)
    d.text((M + 34, 926), "TIP", font=fX(26), fill=BLUE_L)
    block(d, tip, fM(32), M + 34, 966, W - 2 * M - 68, SILVER, lh=1.32)
    nxt = f"Další: {EX[k+1][0]}  →" if k + 1 < len(EX) else "Hotovo? Ulož si celý trénink  →"
    d.text((M, 1200), nxt, font=fS(30), fill=BODY)
    S.append(img)

# ---------- 7 CTA: add it in Nexo ----------
img = background(131, (700, 600, 1150))
d = ImageDraw.Draw(img); header(d, N - 2, N)
d.text((M, 172), "Ulož si ho", font=fX(84), fill=SILVER)
grad_text(img, (M, 268), "do Nexa.", fX(84), SILVER, BLUE_L)
d = ImageDraw.Draw(img)
d.text((M, 380), "Žádné opisování z fotek.", font=fM(34), fill=BODY)
steps = [("01", "Otevři odkaz v popisku", "pod tímhle postem"),
         ("02", "Klepni na Přidat", "trénink se uloží do tvých šablon"),
         ("03", "Trénuj a zapisuj", "série, opakování a váhu")]
y = 470
for n, a, b in steps:
    img = glass(img, (M, y, 600, y + 170), radius=30, alpha=18, edge=100)
    d = ImageDraw.Draw(img)
    d.text((M + 30, y + 30), n, font=fX(60), fill=BLUE_L)
    d.text((M + 150, y + 40), a, font=fS(32), fill=SILVER)
    block(d, b, fM(25), M + 150, y + 88, 400, BODY, lh=1.25)
    y += 196
img = place(img, phone("builder.jpg", 330), 650, 470, angle=6, glow=True)
d = ImageDraw.Draw(img)
d.text((M, 1100), "Každý týden nový trénink.", font=fB(40), fill=SILVER)
d.text((M, 1156), "Sleduj, ať ti žádný neuteče.", font=fM(32), fill=BODY)
grad_text(img, (M, 1222), "Train with Nexo.", fX(52), SILVER, BLUE_L)
S.append(img)

# ---------- 8 install ----------
S.append(Image.open(os.path.join(HERE, "..", "ig", "install-cz.jpg")).convert("RGB"))

for i, s in enumerate(S, 1):
    s.save(f"{OUT}/{i}.jpg", quality=92)
ims = [s.resize((324, 405)) for s in S]
c = Image.new("RGB", (332 * 5, 413 * 2), (255, 255, 255))
for i, im in enumerate(ims):
    c.paste(im, ((i % 5) * 332, (i // 5) * 413))
c.save("/home/claude/push_preview.jpg", quality=88)
