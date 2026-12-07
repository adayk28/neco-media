"""Excel vs Nexo carousel: hook, chaos, Nexo demo, takeaway, install."""
from nexo_v3 import *
import os
import post_excel as PE
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "excel-vs-nexo"); os.makedirs(OUT, exist_ok=True)
fM, fS, fX, fBo = PE.fM, PE.fS, PE.fX, PE.fBo
fB = lambda s: font("InterDisplay-Bold.otf", s)
N = 5
RED = (236, 96, 96)
put, shadowed, emoji = PE.put, PE.shadowed, PE.emoji


def bubble(name, text, time, ncol, emo=None):
    f, nf, tf = fM(27), fS(22), fM(18)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(max(tmp.textlength(text, font=f) + 100 + (42 if emo else 0), tmp.textlength(name, font=nf) + 60))
    c, pd = shadowed(w, 94, (31, 44, 52, 255), (58, 72, 82, 255))
    cd = ImageDraw.Draw(c)
    cd.text((pd + 22, pd + 12), name, font=nf, fill=ncol)
    cd.text((pd + 22, pd + 44), text, font=f, fill=(233, 237, 239))
    cd.text((pd + w - 60, pd + 66), time, font=tf, fill=(140, 150, 158))
    if emo:
        c.alpha_composite(emoji(emo, 36), (int(pd + 22 + cd.textlength(text, font=f) + 10), pd + 42))
    return c


def sticker(text, fill, col, edge, size=30):
    f = fX(size); tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(tmp.textlength(text, font=f)) + 52
    c, pd = shadowed(w, int(size * 1.95), fill, edge, radius=int(size), pad=20)
    ImageDraw.Draw(c).text((pd + 26, pd + int(size * 0.33)), text, font=f, fill=col)
    return c


def num(d, x, y, n, fill):
    d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=fill, outline=(16, 18, 22), width=4)
    f = fX(30)
    d.text((x - d.textlength(n, font=f) / 2, y - 20), n, font=f, fill=(255, 255, 255))


def legend(img, box, items, fill, title=None):
    img = glass(img, box, radius=30, alpha=20, edge=110)
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    yy = y0 + 26
    for n, t in items:
        d.ellipse([x0 + 26, yy, x0 + 66, yy + 40], fill=fill)
        f = fX(24); d.text((x0 + 46 - d.textlength(n, font=f) / 2, yy + 5), n, font=f, fill=(255, 255, 255))
        d.text((x0 + 84, yy + 4), t, font=fS(28), fill=SILVER)
        yy += 56
    return img


def bg(seed, side="both"):
    img = background(seed, (700, 700, 1150))
    if side in ("both", "nexo"):
        b = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(b).ellipse([520, 600, 1240, 1350], fill=(60, 90, 220))
        img = add(img, b.filter(ImageFilter.GaussianBlur(150)), 0.9 if side == "both" else 1.1)
    return img


S = []

# ---------- 1 hook: diagonal split ----------
img = bg(91)
d = ImageDraw.Draw(img); header(d, 0, N)
d.text((M, 172), "15 listů v Excelu", font=fX(80), fill=SILVER)
grad_text(img, (M, 262), "vs jedna appka.", fX(80), BLUE_L, (170, 190, 255), maxw=W - 2 * M)
# excel only in the upper left triangle
layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
exs = PE.ex.resize((int(PE.ex.width * 0.92), int(PE.ex.height * 0.92)), Image.LANCZOS).rotate(4, resample=Image.BICUBIC, expand=True)
layer.alpha_composite(exs, (-90, 380))
mask = Image.new("L", (W, H), 0); ImageDraw.Draw(mask).polygon([(0, 390), (900, 390), (380, H), (0, H)], fill=255)
a = Image.composite(layer.split()[3], Image.new("L", (W, H), 0), mask); layer.putalpha(a)
b = img.convert("RGBA"); b.alpha_composite(layer); img = b.convert("RGB")
ln = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(ln).line([(900, 390), (380, H)], fill=(160, 180, 255), width=5)
img = add(img, ln.filter(ImageFilter.GaussianBlur(3)), 0.8); img = add(img, ln.filter(ImageFilter.GaussianBlur(28)), 1.2)
img = place(img, phone("plan_full.jpg", 300), 700, 520, angle=7, glow=True)
img = put(img, sticker("BEZ NEXA", RED + (255,), (255, 255, 255), (255, 140, 140, 255)), 30, 360, 5)
img = put(img, sticker("S NEXEM", (74, 99, 184, 255), (255, 255, 255), (122, 148, 232, 255)), 760, 470, -5)
img = put(img, bubble("Honza", "já jen přidal sloupec", "22:01", (100, 170, 240), "grinning_face_with_sweat_3d.png"), 20, 1000, 3)
img = glass(img, (M, H - 130, M + 210, H - 64), radius=33, alpha=24, edge=120)
d = ImageDraw.Draw(img); d.text((M + 30, H - 117), "Posuň  →", font=fS(32), fill=SILVER)
S.append(img)

# ---------- 2 the chaos ----------
img = bg(92, side="none")
red = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(red).ellipse([-200, 500, 900, 1300], fill=(120, 40, 40))
img = add(img, red.filter(ImageFilter.GaussianBlur(170)), 0.6)
d = ImageDraw.Draw(img); header(d, 1, N)
d.text((M, 168), "Takhle dnes vypadá", font=fX(62), fill=SILVER)
d.text((M, 238), "plánování týmu.", font=fX(62), fill=RED)
img = put(img, PE.ex, -50, 300, -3)
img = put(img, bubble("Trenér", "V kterým listu je docházka??", "21:58", (110, 200, 140)), 520, 300, 3)
img = put(img, bubble("Ondra", "kdo platí za halu?", "22:04", (230, 140, 90), "thinking_face_3d.png"), 560, 860, -4)
d = ImageDraw.Draw(img)
num(d, 600, 1110, "1", RED)   # tabs
num(d, 750, 700, "2", RED)    # locked dialog
num(d, 310, 560, "3", RED)    # #REF!
img = legend(img, (40, 1150, W - 40, 1330), [("1", "15 listů a nikdo neví, který platí"), ("2", "Soubor zamčený, upravuje ho Petr"), ("3", "Místo docházky #REF! a otazníky")], RED)
S.append(img)

# ---------- 3 the Nexo experience ----------
img = bg(93, side="nexo")
d = ImageDraw.Draw(img); header(d, 2, N)
d.text((M, 168), "V Nexu je všechno", font=fX(62), fill=SILVER)
grad_text(img, (M, 238), "na jednom místě.", fX(62), SILVER, BLUE_L, maxw=W - 2 * M)
img = place(img, phone("today.jpg", 290), 20, 400, angle=-8, glow=False)
img = place(img, phone("builder.jpg", 290), 760, 400, angle=8, glow=False)
img = place(img, phone("plan_full.jpg", 320), 380, 340, angle=0, glow=True)
d = ImageDraw.Draw(img)
num(d, 110, 420, "1", BLUE)
num(d, 540, 360, "2", BLUE)
num(d, 980, 420, "3", BLUE)
img = legend(img, (40, 1110, W - 40, 1330), [("1", "Co tě čeká, hned po otevření"), ("2", "Celý týden přehledně na jedné obrazovce"), ("3", "Každý trénink s cviky, sériemi a váhou")], BLUE)
S.append(img)

# ---------- 4 takeaway ----------
img = bg(94)
d = ImageDraw.Draw(img); header(d, 3, N)
d.text((M, 168), "Co se změní?", font=fX(70), fill=SILVER)
rows = [("15 listů v Excelu", "Jeden týdenní plán"),
        ("Soubor uzamčený", "Každý má plán v mobilu"),
        ("Kdo trénoval? ???", "Trenér vidí, kdo splnil"),
        ("Kopie (2) každý týden", "Copy last week, 1 klik"),
        ("Cviky v poznámkách", "Skoro 600 cviků v appce")]
img = glass(img, (40, 290, W - 40, 1080), radius=36, alpha=16, edge=100)
d = ImageDraw.Draw(img)
d.text((80, 320), "Excel", font=fS(30), fill=(175, 182, 194))
d.text((560, 320), "Nexo", font=fB(32), fill=BLUE_L)
yy = 380
for a_, b_ in rows:
    d.line([(70, yy), (W - 70, yy)], fill=(58, 62, 74), width=2)
    d.text((80, yy + 46), a_, font=fM(30), fill=(150, 156, 168))
    tw = d.textlength(a_, font=fM(30))
    d.line([(80, yy + 66), (80 + tw, yy + 66)], fill=RED, width=3)
    d.ellipse([520, yy + 44, 556, yy + 80], fill=BLUE)
    d.line([(529, yy + 62), (536, yy + 70), (548, yy + 54)], fill=(255, 255, 255), width=4)
    d.text((570, yy + 44), b_, font=fS(30), fill=SILVER)
    yy += 138
img = glass(img, (40, 1120, W - 40, 1310), radius=40, alpha=14, edge=90)
d = ImageDraw.Draw(img)
d.text((80, 1150), "Nekomplikuj si to.", font=fM(36), fill=BODY)
grad_text(img, (80, 1202), "Just train with Nexo.", fX(72), SILVER, BLUE_L, maxw=900)
S.append(img)

# ---------- 5 install ----------
S.append(Image.open(os.path.join(HERE, "..", "ig", "install-cz.jpg")).convert("RGB"))

for i, s in enumerate(S, 1):
    s.save(f"{OUT}/{i}.jpg", quality=92)
ims = [s.resize((432, 540)) for s in S]
c = Image.new("RGB", (442 * 5, 550), (255, 255, 255))
for i, im in enumerate(ims):
    c.paste(im, (i * 442, 0))
c.save("/tmp/excel_preview.jpg", quality=88)
