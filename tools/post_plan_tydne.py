from nexo_v3 import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "plan-tydne"); os.makedirs(OUT, exist_ok=True)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fB = lambda s: font("InterDisplay-Bold.otf", s)
FLUENT = {"🤯": "exploding_head_3d.png", "😩": "weary_face_3d.png", "😴": "sleeping_face_3d.png"}


def emoji(ch, size):
    e = Image.open(os.path.join(HERE, "emoji", FLUENT[ch])).convert("RGBA")
    e = e.crop(e.getbbox())
    return e.resize((size, int(e.height * size / e.width)), Image.LANCZOS)


def put(img, c, x, y, ang, blur=0):
    if blur:
        c = c.filter(ImageFilter.GaussianBlur(blur))
    c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    b = img.convert("RGBA"); b.alpha_composite(c, (int(x), int(y))); return b.convert("RGB")


def shadowed(w, h, fill, edge, radius=22):
    pad = 30
    c = Image.new("RGBA", (w + 2 * pad, h + 2 * pad + 10), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad + 6, pad + 12, pad + w + 6, pad + h + 12], radius=radius, fill=(0, 0, 0, 190))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(c).rounded_rectangle([pad, pad, pad + w, pad + h], radius=radius, fill=fill, outline=edge, width=2)
    return c, pad


# ---------- Copy last week highlighted on the real Plan screen ----------
shot = Image.open(SH + "plan_full.jpg").convert("RGB")
bx0, by0, bx1, by1 = 468, 380, 744, 440
glow = Image.new("RGB", shot.size, (0, 0, 0))
ImageDraw.Draw(glow).rounded_rectangle([bx0 - 6, by0 - 6, bx1 + 6, by1 + 6], radius=36, outline=(122, 148, 232), width=10)
shot = add(shot, glow.filter(ImageFilter.GaussianBlur(14)), 1.6)
d = ImageDraw.Draw(shot)
d.rounded_rectangle([bx0, by0, bx1, by1], radius=30, outline=(160, 182, 255), width=4)
# tap ripple
tx, ty = 735, 432
for r, a in [(44, 50), (30, 90), (16, 170)]:
    lay = Image.new("RGBA", shot.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([tx - r, ty - r, tx + r, ty + r], fill=(236, 239, 243, a))
    shot = Image.alpha_composite(shot.convert("RGBA"), lay).convert("RGB")
shot.save(SH + "plan_tap.jpg", quality=95)

# ---------- slide ----------
img = background(61, (640, 620, 1150))
haze = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(haze).ellipse([-300, 300, 560, 1150], fill=(70, 74, 84))
img = add(img, haze.filter(ImageFilter.GaussianBlur(160)), 0.55)
blue = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(blue).ellipse([560, 260, 1180, 1000], fill=(60, 90, 220))
img = add(img, blue.filter(ImageFilter.GaussianBlur(150)), 0.75)
ln = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(ln).line([(566, 250), (530, 1150)], fill=(150, 170, 255), width=4)
img = add(img, ln.filter(ImageFilter.GaussianBlur(3)), 0.7); img = add(img, ln.filter(ImageFilter.GaussianBlur(30)), 1.1)
d = ImageDraw.Draw(img); header(d, 0, 2)


def labchip(text, cx, y, fill, edge, col):
    f = fB(34); w = d.textlength(text, font=f) + 56
    d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + 62], radius=31, fill=fill, outline=edge, width=2)
    d.text((cx - w / 2 + 28, y + 10), text, font=f, fill=col)


LCX, RCX = 280, 820
labchip("Plán týdne bez Nexa", LCX, 172, (40, 43, 50), (90, 96, 110), (190, 196, 206))
labchip("S Nexem", RCX, 172, (37, 49, 96), BLUE_L, SILVER)

# --- left: the spreadsheet the coach rebuilds every week ---
SW, SHh = 470, 430
sheet, p = shadowed(SW, SHh, (34, 38, 44, 255), (70, 76, 88, 255), radius=18)
sd = ImageDraw.Draw(sheet)
sd.rounded_rectangle([p, p, p + SW, p + 52], radius=18, fill=(33, 115, 70, 255))
sd.rectangle([p, p + 30, p + SW, p + 52], fill=(33, 115, 70, 255))
sd.text((p + 20, p + 12), "Trénink týden 50 (final) (2).xlsx", font=fS(22), fill=(240, 244, 240))
cols = ["", "Po", "Út", "St", "Čt", "Pá"]
rows = [["Rozcvička", "10 min", "", "10 min", "?", ""],
        ["Síla", "3x20", "", "#REF!", "", "3x15"],
        ["Běh", "", "5 km", "", "", "??"],
        ["Florbal", "", "90 min", "", "90 min", ""],
        ["Doma", "kliky", "", "", "", "?"],
        ["Kdo splnil", "?", "?", "?", "?", "?"]]
cw = [118, 70, 70, 70, 70, 72]
y0 = p + 66
for r in range(len(rows) + 1):
    x = p + 10
    for c in range(6):
        cy = y0 + r * 50
        sd.rectangle([x, cy, x + cw[c], cy + 50], outline=(66, 72, 84), fill=(44, 48, 56) if r == 0 or c == 0 else None)
        t = cols[c] if r == 0 else rows[r - 1][c]
        col = (230, 120, 120) if ("?" in t or "#" in t) else (205, 210, 218)
        f = fS(19) if (r == 0 or c == 0) else fM(18)
        sd.text((x + 8, cy + 14), t, font=f, fill=col)
        x += cw[c]
img = put(img, sheet, -6, 280, 3)

# floating messages on top of the sheet
def bubble(name, text, time, ncol, emo=None):
    f, nf, tf = fM(26), fS(22), fM(18)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(max(tmp.textlength(text, font=f) + 100 + (40 if emo else 0), tmp.textlength(name, font=nf) + 60))
    c, pd = shadowed(w, 92, (31, 44, 52, 255), (58, 72, 82, 255))
    cd = ImageDraw.Draw(c)
    cd.text((pd + 20, pd + 10), name, font=nf, fill=ncol)
    cd.text((pd + 20, pd + 44), text, font=f, fill=(233, 237, 239))
    cd.text((pd + w - 58, pd + 64), time, font=tf, fill=(140, 150, 158))
    if emo:
        e = emoji(emo, 36)
        c.alpha_composite(e, (int(pd + 20 + cd.textlength(text, font=f) + 10), int(pd + 42)))
    return c

img = put(img, bubble("Trenér", "Plán na týden posílám zítra", "21:40", (110, 200, 140)), 10, 740, -3, 1.0)
img = put(img, bubble("Trenér", "Pardon, oprava, v úterý je běh", "22:13", (110, 200, 140)), 60, 850, 2)
img = put(img, bubble("Honza", "takže platí co?", "22:15", (100, 170, 240), "🤯"), 180, 960, -4)

# clock chip
d = ImageDraw.Draw(img)
img = glass(img, (330, 650, 540, 722), radius=36, alpha=30, edge=120)
d = ImageDraw.Draw(img)
d.ellipse([350, 668, 386, 704], outline=(236, 239, 243), width=3)
d.line([(368, 686), (368, 674)], fill=(236, 239, 243), width=3); d.line([(368, 686), (378, 690)], fill=(236, 239, 243), width=3)
d.text((398, 668), "45 minut", font=fS(28), fill=SILVER)

# --- right: Nexo with Copy last week highlighted ---
right = phone("plan_tap.jpg", 300)
img = place(img, right, RCX - right.width // 2 - 20, 258, angle=-4, glow=True)
img = callout(img, 770, 640, "1 klik", "a týden je hotový")

# VS
vx, vy = 548, 600
vg = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(vg).ellipse([vx - 70, vy - 70, vx + 70, vy + 70], fill=(80, 100, 220))
img = add(img, vg.filter(ImageFilter.GaussianBlur(36)), 0.9)
img = glass(img, (vx - 48, vy - 48, vx + 48, vy + 48), radius=48, alpha=40, edge=160)
d = ImageDraw.Draw(img)
vf = font("InterDisplay-ExtraBold.otf", 38)
d.text((vx - d.textlength("VS", font=vf) / 2, vy - 25), "VS", font=vf, fill=SILVER)

# captions
img = glass(img, (40, 1092, 500, 1166), radius=37, alpha=12, edge=60)
d = ImageDraw.Draw(img)
d.ellipse([66, 1120, 82, 1136], fill=(236, 96, 96))
d.text((98, 1111), "Každý týden znovu od nuly.", font=fM(26), fill=(175, 182, 194))
img = glass(img, (616, 1026, W - 34, 1166), radius=30, alpha=18, edge=110)
d = ImageDraw.Draw(img)
yy = 1040
for t in ["Zkopíruješ minulý týden", "Upravíš, co je potřeba", "Tým to hned vidí v mobilu"]:
    d.ellipse([640, yy + 5, 664, yy + 29], fill=BLUE)
    d.line([(646, yy + 17), (651, yy + 23), (659, yy + 11)], fill=(255, 255, 255), width=3)
    d.text((678, yy + 2), t, font=fS(25), fill=SILVER)
    yy += 40

# tagline bar
img = glass(img, (40, 1196, W - 40, 1318), radius=61, alpha=14, edge=90)
d = ImageDraw.Draw(img)
f1, f2 = fM(34), font("InterDisplay-ExtraBold.otf", 60)
a, b = "Nekomplikuj si to.  ", "Just train with Nexo."
tw = d.textlength(a, font=f1) + d.textlength(b, font=f2)
x0 = (W - tw) / 2
d.text((x0, 1236), a, font=f1, fill=BODY)
grad_text(img, (int(x0 + d.textlength(a, font=f1)), 1214), b, f2, SILVER, BLUE_L, maxw=900)

img.save(f"{OUT}/1.jpg", quality=92)
Image.open(os.path.join(HERE, "..", "ig", "install-cz.jpg")).convert("RGB").save(f"{OUT}/2.jpg", quality=92)
