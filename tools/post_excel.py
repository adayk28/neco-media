"""15 listu v Excelu vs Nexo: one giant chaotic spreadsheet, the Nexo phone cutting through it."""
from nexo_v3 import *
import os, random
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "excel-vs-nexo"); os.makedirs(OUT, exist_ok=True)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fBo = lambda s: font("Inter-Bold.otf", s)
fX = lambda s: font("InterDisplay-ExtraBold.otf", s)
R = random.Random(7)


def emoji(name, size):
    e = Image.open(os.path.join(HERE, "emoji", name)).convert("RGBA"); e = e.crop(e.getbbox())
    return e.resize((size, int(e.height * size / e.width)), Image.LANCZOS)


def put(img, c, x, y, ang):
    c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    b = img.convert("RGBA"); b.alpha_composite(c, (int(x), int(y))); return b.convert("RGB")


def shadowed(w, h, fill, edge, radius=22, pad=34):
    c = Image.new("RGBA", (w + 2 * pad, h + 2 * pad + 10), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad + 8, pad + 14, pad + w + 8, pad + h + 14], radius=radius, fill=(0, 0, 0, 200))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(c).rounded_rectangle([pad, pad, pad + w, pad + h], radius=radius, fill=fill, outline=edge, width=2)
    return c, pad


# ---------------- the nightmare spreadsheet (light theme, so it screams "office") ----------------
EW, EH = 1000, 780
ex, p = shadowed(EW, EH, (250, 250, 250, 255), (180, 186, 194, 255), radius=16)
d = ImageDraw.Draw(ex)
X0, Y0 = p, p
# title bar
d.rounded_rectangle([X0, Y0, X0 + EW, Y0 + 50], radius=16, fill=(33, 115, 70, 255))
d.rectangle([X0, Y0 + 30, X0 + EW, Y0 + 50], fill=(33, 115, 70, 255))
for k, c in enumerate([(255, 95, 87), (255, 189, 46), (40, 200, 64)]):
    d.ellipse([X0 + 18 + k * 26, Y0 + 17, X0 + 34 + k * 26, Y0 + 33], fill=c)
d.text((X0 + 110, Y0 + 13), "Tým_Trénink_2026_FINAL_v7 (kopie) (2).xlsx", font=fS(22), fill=(240, 246, 240))
# toolbar + formula bar
d.rectangle([X0, Y0 + 50, X0 + EW, Y0 + 96], fill=(232, 234, 237))
for k in range(16):
    d.rounded_rectangle([X0 + 16 + k * 40, Y0 + 60, X0 + 44 + k * 40, Y0 + 86], radius=5, fill=(206, 210, 216))
d.rectangle([X0, Y0 + 96, X0 + EW, Y0 + 136], fill=(255, 255, 255), outline=(210, 214, 220))
d.text((X0 + 14, Y0 + 104), "fx", font=fBo(20), fill=(120, 126, 134))
d.text((X0 + 54, Y0 + 105), "=KDYŽ(SVYHLEDAT(B7;'Docházka FINAL (2)'!A:Z;17;0)=\"ano\";\"?\";#REF!)", font=fM(19), fill=(40, 44, 50))
# grid
cols = ["", "A", "B", "C", "D", "E", "F", "G", "H"]
cw = [44, 150, 104, 104, 104, 104, 120, 130, 120]
gy = Y0 + 136
head = ["Jméno", "Út 3.12.", "Čt 5.12.", "So 7.12.", "Doma", "Platba?", "POZOR", "pozn."]
names = ["Petr N.", "Honza", "Kuba K.", "Ondra", "Tomáš", "Marek (nový?)", "Petr N.", "Vojta", "Dan", "???", "Filip", "Kuba (brankář)"]
vals = ["1", "", "x", "ano", "ne", "?", "#REF!", "#N/A", "omluven", "nemoc?", "1", "0,5", "jo", "viz list 7"]
notes = ["NEMAZAT", "kdo to přepsal", "zjistit!!", "", "", "viz WhatsApp", "dluží", "", "??"]
fills = [None, None, None, (255, 236, 140), (255, 190, 190), (190, 235, 190), (190, 215, 255), (255, 210, 150)]
rh = 37
nrows = 13
for r in range(nrows + 1):
    x = X0
    for c in range(9):
        y = gy + r * rh
        if r == 0:
            fill = (236, 238, 241)
            t = cols[c]
        elif c == 0:
            fill = (236, 238, 241); t = str(r)
        else:
            fill = R.choice(fills) if R.random() < 0.35 else None
            if r == 1:
                t = head[c - 1]; fill = (210, 228, 214)
            elif c == 1:
                t = names[(r - 2) % len(names)]
            elif c == 8:
                t = R.choice(notes)
            else:
                t = R.choice(vals) if R.random() < 0.8 else ""
        d.rectangle([x, y, x + cw[c], y + rh], fill=fill, outline=(205, 209, 215))
        bad = t in ("#REF!", "#N/A", "???", "??", "zjistit!!", "POZOR")
        f = fBo(18) if (r <= 1 or bad) else fM(18)
        col = (196, 30, 30) if bad else (40, 44, 52)
        if c == 0 or r == 0:
            col = (110, 116, 126)
        d.text((x + 8, y + 9), t, font=f, fill=col)
        x += cw[c]
# a red comment triangle + comment box
d.polygon([(X0 + 44 + 150 + 104 - 12, gy + 3 * rh), (X0 + 44 + 150 + 104, gy + 3 * rh), (X0 + 44 + 150 + 104, gy + 3 * rh + 12)], fill=(220, 40, 40))
d.rounded_rectangle([X0 + 560, gy + 9 * rh + 6, X0 + 860, gy + 11 * rh], radius=6, fill=(255, 250, 200), outline=(200, 190, 120))
d.text((X0 + 574, gy + 9 * rh + 16), "Petr: kdo smazal sloupec", font=fM(18), fill=(60, 56, 30))
d.text((X0 + 574, gy + 9 * rh + 42), "s brankáři??? NEMAZAT", font=fM(18), fill=(60, 56, 30))
# sheet tabs, way too many
ty = Y0 + EH - 46
d.rectangle([X0, ty, X0 + EW, Y0 + EH - 14], fill=(236, 238, 241))
d.text((X0 + 12, ty + 10), "◀  ▶", font=fM(18), fill=(110, 116, 126))
tabs = ["Docházka", "Docházka FINAL", "Docházka FINAL (2)", "Plán říjen", "Plán NOVÝ", "List1", "NEMAZAT!!!",
        "Platby", "kopie", "Brankáři", "Turnaj??", "List7", "staré", "Plán (Petr)", "List15"]
tx = X0 + 76
for k, t in enumerate(tabs):
    w = d.textlength(t, font=fM(17)) + 24
    if tx + w > X0 + EW - 10:
        break
    act = t == "Docházka FINAL (2)"
    d.rectangle([tx, ty + 4, tx + w, ty + 32], fill=(255, 255, 255) if act else (222, 225, 230), outline=(196, 200, 206))
    d.text((tx + 12, ty + 9), t, font=fS(17) if act else fM(17), fill=(33, 115, 70) if act else (90, 96, 106))
    tx += w + 2
d.text((X0 + EW - 54, ty + 8), "+15", font=fBo(18), fill=(196, 30, 30))

# locked file dialog on top (classic)
DW, DH = 470, 200
dlg, dp = shadowed(DW, DH, (248, 248, 250, 255), (170, 176, 186, 255), radius=14, pad=24)
dd = ImageDraw.Draw(dlg)
dd.ellipse([dp + 24, dp + 30, dp + 70, dp + 76], fill=(240, 180, 40))
dd.text((dp + 41, dp + 34), "!", font=fBo(32), fill=(255, 255, 255))
dd.text((dp + 90, dp + 26), "Soubor je uzamčen", font=fBo(26), fill=(30, 32, 36))
dd.text((dp + 90, dp + 66), "Právě ho upravuje: Petr N.", font=fM(21), fill=(80, 86, 96))
dd.text((dp + 90, dp + 94), "(od úterý)", font=fM(21), fill=(80, 86, 96))
dd.rounded_rectangle([dp + 150, dp + 140, dp + 300, dp + 182], radius=8, fill=(225, 228, 232), outline=(190, 194, 200))
dd.text((dp + 166, dp + 150), "Jen pro čtení", font=fM(19), fill=(40, 44, 50))
dd.rounded_rectangle([dp + 314, dp + 140, dp + 450, dp + 182], radius=8, fill=(33, 115, 70))
dd.text((dp + 342, dp + 150), "Brečet", font=fS(19), fill=(255, 255, 255))
ex.alpha_composite(dlg, (X0 + 250, Y0 + 300))

if __name__ == '__main__':
    # ---------------- slide ----------------
    img = background(88, (700, 700, 1150))
    blue = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(blue).ellipse([560, 640, 1240, 1350], fill=(60, 90, 220))
    img = add(img, blue.filter(ImageFilter.GaussianBlur(150)), 0.9)
    d = ImageDraw.Draw(img); header(d, 0, 2)

    img = put(img, ex, -70, 122, 4)

    # label stickers
    def sticker(text, fill, col, edge):
        f = fX(30); tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
        w = int(tmp.textlength(text, font=f)) + 52
        c, pd = shadowed(w, 58, fill, edge, radius=29, pad=20)
        ImageDraw.Draw(c).text((pd + 26, pd + 10), text, font=f, fill=col)
        return c

    img = put(img, sticker("BEZ NEXA", (236, 96, 96, 255), (255, 255, 255), (255, 140, 140, 255)), 36, 140, 6)

    # chat pops over the chaos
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

    img = put(img, bubble("Trenér", "V kterým listu je docházka??", "21:58", (110, 200, 140)), 560, 120, -3)
    img = put(img, bubble("Honza", "já jen přidal sloupec", "22:01", (100, 170, 240), "grinning_face_with_sweat_3d.png"), 20, 770, 3)

    # Nexo cuts through
    ph = phone("plan_full.jpg", 300)
    img = place(img, ph, 710, 590, angle=6, glow=True)
    img = put(img, sticker("S NEXEM", (74, 99, 184, 255), (255, 255, 255), (122, 148, 232, 255)), 770, 548, -5)

    # message, bottom left
    img = glass(img, (40, 1012, 640, 1310), radius=34, alpha=20, edge=110)
    d = ImageDraw.Draw(img)
    d.text((72, 1040), "Proč 15 listů v Excelu,", font=fX(48), fill=SILVER)
    grad_text(img, (72, 1100), "když stačí Nexo?", fX(64), SILVER, BLUE_L, maxw=560)
    d = ImageDraw.Draw(img)
    d.text((74, 1192), "Plán, cviky a kdo trénoval.", font=fM(29), fill=BODY)
    d.text((74, 1232), "Všechno v jedné appce.", font=fM(29), fill=BODY)

    img.save(f"{OUT}/1.jpg", quality=92)
    Image.open(os.path.join(HERE, "..", "ig", "install-cz.jpg")).convert("RGB").save(f"{OUT}/2.jpg", quality=92)
