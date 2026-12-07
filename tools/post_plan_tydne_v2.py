"""Plan tydne: hero close up composition (different from the split VS memes)."""
from nexo_v3 import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "plan-tydne"); os.makedirs(OUT, exist_ok=True)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fB = lambda s: font("InterDisplay-Bold.otf", s)
fX = lambda s: font("InterDisplay-ExtraBold.otf", s)


def emoji(name, size):
    e = Image.open(os.path.join(HERE, "emoji", name)).convert("RGBA"); e = e.crop(e.getbbox())
    return e.resize((size, int(e.height * size / e.width)), Image.LANCZOS)


def put(img, c, x, y, ang, blur=0, dim=1.0):
    if blur:
        c = c.filter(ImageFilter.GaussianBlur(blur))
    if dim < 1:
        r, g, b, a = c.split()
        c = Image.merge("RGBA", (r.point(lambda v: int(v * dim)), g.point(lambda v: int(v * dim)), b.point(lambda v: int(v * dim)), a))
    c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    base = img.convert("RGBA"); base.alpha_composite(c, (int(x), int(y))); return base.convert("RGB")


def shadowed(w, h, fill, edge, radius=22):
    pad = 30
    c = Image.new("RGBA", (w + 2 * pad, h + 2 * pad + 10), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad + 6, pad + 12, pad + w + 6, pad + h + 12], radius=radius, fill=(0, 0, 0, 190))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(12)))
    ImageDraw.Draw(c).rounded_rectangle([pad, pad, pad + w, pad + h], radius=radius, fill=fill, outline=edge, width=2)
    return c, pad


def sheet_card():
    SW, SHh = 520, 400
    c, p = shadowed(SW, SHh, (34, 38, 44, 255), (70, 76, 88, 255), radius=18)
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([p, p, p + SW, p + 52], radius=18, fill=(33, 115, 70, 255))
    d.rectangle([p, p + 30, p + SW, p + 52], fill=(33, 115, 70, 255))
    d.text((p + 20, p + 12), "Trénink týden 50 (final) (2).xlsx", font=fS(22), fill=(240, 244, 240))
    cols = ["", "Po", "Út", "St", "Čt", "Pá"]
    rows = [["Rozcvička", "10 min", "", "10 min", "?", ""], ["Síla", "3x20", "", "#REF!", "", "3x15"],
            ["Běh", "", "5 km", "", "", "??"], ["Florbal", "", "90 min", "", "90 min", ""],
            ["Kdo splnil", "?", "?", "?", "?", "?"]]
    cw = [128, 78, 78, 78, 78, 78]
    for r in range(len(rows) + 1):
        x = p + 10
        for k in range(6):
            cy = p + 66 + r * 54
            d.rectangle([x, cy, x + cw[k], cy + 54], outline=(66, 72, 84), fill=(44, 48, 56) if r == 0 or k == 0 else None)
            t = cols[k] if r == 0 else rows[r - 1][k]
            d.text((x + 8, cy + 16), t, font=fS(19) if (r == 0 or k == 0) else fM(19),
                   fill=(230, 120, 120) if ("?" in t or "#" in t) else (205, 210, 218))
            x += cw[k]
    return c


def bubble(name, text, time, ncol, emo=None):
    f, nf, tf = fM(28), fS(23), fM(19)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(max(tmp.textlength(text, font=f) + 100 + (44 if emo else 0), tmp.textlength(name, font=nf) + 60))
    c, pd = shadowed(w, 98, (31, 44, 52, 255), (58, 72, 82, 255))
    cd = ImageDraw.Draw(c)
    cd.text((pd + 22, pd + 12), name, font=nf, fill=ncol)
    cd.text((pd + 22, pd + 46), text, font=f, fill=(233, 237, 239))
    cd.text((pd + w - 60, pd + 68), time, font=tf, fill=(140, 150, 158))
    if emo:
        c.alpha_composite(emoji(emo, 38), (int(pd + 22 + cd.textlength(text, font=f) + 10), pd + 42))
    return c


img = background(73, (-200, 900, 1200))
# chaos layer: big, blurred, dimmed, behind everything
img = put(img, sheet_card(), 420, 150, -9, blur=5, dim=0.55)
img = put(img, bubble("Trenér", "Pardon, oprava, v úterý je běh", "22:13", (110, 200, 140)), 470, 560, 6, blur=4, dim=0.5)
img = put(img, bubble("Trenér", "Plán na týden posílám zítra", "21:40", (110, 200, 140)), 560, 40, -4, blur=6, dim=0.45)

d = ImageDraw.Draw(img); header(d, 0, 2)

# headline, left aligned, two beats
y = block(d, "45 minut", fX(88), M, 200, 640, SILVER, lh=1.0)
y = block(d, "v tabulce.", fX(88), M, y, 640, SILVER, lh=1.0)
y = grad_text(img, (M, y + 6), "Nebo 1 klik.", fX(88), BLUE_L, (170, 190, 255), maxw=640)
d = ImageDraw.Draw(img)
block(d, "Copy last week zkopíruje celý týden. Upravíš, co je potřeba, a tým to hned vidí v mobilu.", fM(31), M, y + 26, 470, BODY, lh=1.3)

# sharp chat pops in the foreground, left side
img = put(img, bubble("Honza", "takže platí co?", "22:15", (100, 170, 240), "exploding_head_3d.png"), 40, 640, -4)

# hero phone, big and cropped by the bottom edge, Copy last week highlighted
ph = phone("plan_tap.jpg", 480)
img = place(img, ph, 500, 660, angle=-7, glow=True)

# tap label next to the button
img = glass(img, (250, 930, 560, 1010), radius=40, alpha=30, edge=140)
d = ImageDraw.Draw(img)
d.ellipse([272, 950, 312, 990], fill=BLUE)
d.line([(282, 970), (289, 978), (302, 962)], fill=(255, 255, 255), width=4)
d.text((326, 950), "Týden hotový", font=fS(30), fill=SILVER)
# little pointer line towards the glowing button
d.line([(560, 970), (896, 966)], fill=(160, 182, 255), width=3)
d.ellipse([890, 960, 902, 972], fill=(160, 182, 255))

# small quiet sign off bottom left
d.text((M, 1240), "Nekomplikuj si to.", font=fM(30), fill=BODY)
grad_text(img, (M, 1276), "Just train with Nexo.", fB(40), SILVER, BLUE_L, maxw=600)

img.save(f"{OUT}/1.jpg", quality=92)
Image.open(os.path.join(HERE, "..", "ig", "install-cz.jpg")).convert("RGB").save(f"{OUT}/2.jpg", quality=92)
