from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, random, math

W, H = 1080, 1350
F = "/usr/share/fonts/opentype/inter/"
BG = (16, 18, 22)
SILVER = (236, 239, 243)
MUTED = (150, 158, 172)
BODY = (212, 217, 226)
BLUE = (74, 99, 184)
BLUE_L = (122, 148, 232)
M = 84


def font(name, size):
    return ImageFont.truetype(F + name, size)


def add(img, layer, k=1.0):
    a = np.asarray(img, dtype="float32") + np.asarray(layer, dtype="float32") * k
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def stride(draw, x, y, size, alpha_mul=1.0, cols=None):
    s = size / 140.0
    w = max(2, int(16 * s))
    c1, c2, c3 = cols or (BLUE, (111, 139, 224), (230, 234, 242))
    def P(px, py):
        return (x + px * s, y + py * s)
    def seg(a, b, ca, cb, steps=60):
        r = w / 2
        for i in range(steps + 1):
            t = i / steps
            p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            c = lerp(ca, cb, t)
            draw.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=c)
    seg(P(32.5, 105), P(55.5, 35), c1, c1)
    seg(P(55.5, 35), P(92.5, 105), c2, c3)
    seg(P(92.5, 105), P(107.5, 62), c3, c3)


def background(seed, mark_pos=None):
    rnd = random.Random(seed)
    img = Image.new("RGB", (W, H), BG)
    # aurora streaks
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    g = ImageDraw.Draw(glow)
    for i in range(3):
        x0 = rnd.randint(-300, 600)
        y0 = rnd.randint(200, 1300)
        ang = math.radians(rnd.randint(-35, -15))
        L = 1700
        col = [(52, 74, 160), (38, 52, 110), (70, 80, 110)][i]
        g.line([(x0, y0), (x0 + L * math.cos(ang), y0 + L * math.sin(ang))], fill=col, width=rnd.randint(140, 260))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img = add(img, glow, 0.85)
    # giant ghost mark
    ghost = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(ghost)
    mx, my, ms = mark_pos or (380, 520, 1100)
    stride(gd, mx, my, ms, cols=((40, 54, 100), (46, 60, 108), (60, 66, 84)))
    ghost = ghost.filter(ImageFilter.GaussianBlur(2))
    img = add(img, ghost, 0.55)
    # grain
    noise = np.random.default_rng(seed).normal(0, 6, (H, W, 1))
    img = Image.fromarray(np.clip(np.asarray(img, dtype="float32") + noise, 0, 255).astype("uint8"))
    return img


def glass(img, box, radius=36, fill=(255, 255, 255), alpha=14, edge=60):
    over = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(over)
    od.rounded_rectangle(box, radius=radius, fill=fill + (alpha,), outline=(230, 236, 246, edge), width=2)
    # top highlight
    x0, y0, x1, y1 = box
    od.line([(x0 + radius, y0 + 1), (x1 - radius, y0 + 1)], fill=(255, 255, 255, 90), width=2)
    base = img.convert("RGBA")
    # blur behind for frosted look
    region = base.crop(box).filter(ImageFilter.GaussianBlur(18))
    mask = Image.new("L", (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, x1 - x0, y1 - y0], radius=radius, fill=255)
    base.paste(region, (x0, y0), mask)
    return Image.alpha_composite(base, over).convert("RGB")


def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def block(draw, text, f, x, y, maxw, fill, lh=1.14):
    for line in wrap(draw, text, f, maxw):
        draw.text((x, y), line, font=f, fill=fill)
        y += int(f.size * lh)
    return y


def header(d, i, n):
    stride(d, M, 72, 58)
    d.text((M + 70, 86), "Train with Nexo", font=font("Inter-SemiBold.otf", 28), fill=MUTED)
    f = font("Inter-SemiBold.otf", 26)
    t = f"{i + 1}/{n}"
    d.text((W - M - d.textlength(t, font=f), 88), t, font=f, fill=MUTED)


def chip(d, x, y, text, size=30):
    f = font("Inter-SemiBold.otf", size)
    w = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + w + 44, y + size + 30], radius=(size + 30) // 2, fill=(37, 49, 96), outline=BLUE_L, width=2)
    d.text((x + 22, y + 13), text, font=f, fill=SILVER)
    return y + size + 30


def share_icon(d, cx, cy, s, col):
    d.rounded_rectangle([cx - s, cy - s * 0.4, cx + s, cy + s * 1.2], radius=int(s * 0.25), outline=col, width=5)
    d.rectangle([cx - s * 0.35, cy - s * 0.5, cx + s * 0.35, cy - s * 0.3], fill=(28, 34, 56))
    d.line([(cx, cy - s * 1.2), (cx, cy + s * 0.5)], fill=col, width=5)
    d.line([(cx - s * 0.45, cy - s * 0.75), (cx, cy - s * 1.2), (cx + s * 0.45, cy - s * 0.75)], fill=col, width=5, joint="curve")


def kebab(d, cx, cy, s, col):
    for k in (-1, 0, 1):
        d.ellipse([cx - s * 0.22, cy + k * s * 0.7 - s * 0.22, cx + s * 0.22, cy + k * s * 0.7 + s * 0.22], fill=col)


def install_slide(i, n, seed=99):
    img = background(seed, (520, 820, 900))
    d = ImageDraw.Draw(img)
    header(d, i, n)
    y = 200
    y = block(d, "Přidej si Nexo na plochu.", font("InterDisplay-Bold.otf", 76), M, y, W - 2 * M, SILVER)
    y = block(d, "Bez App Store, za 20 sekund.", font("Inter-Medium.otf", 40), M, y + 12, W - 2 * M, BLUE_L)
    y += 40
    colw = (W - 2 * M - 28) // 2
    boxes = [(M, y, M + colw, y + 500), (M + colw + 28, y, W - M, y + 500)]
    for b in boxes:
        img = glass(img, b, radius=40, alpha=16, edge=70)
    d = ImageDraw.Draw(img)
    sf = font("Inter-SemiBold.otf", 34)
    tf = font("Inter-Medium.otf", 32)
    nf = font("InterDisplay-Bold.otf", 30)
    data = [
        ("iPhone", "Safari", [("1", "V biu ťukni na odkaz a dej Otevřít v Safari"), ("2", "Dole ťukni na Sdílet"), ("3", "Vyber Přidat na plochu")], "share"),
        ("Android", "Chrome", [("1", "V biu ťukni na odkaz a dej Otevřít v Chrome"), ("2", "Vpravo nahoře ťukni na menu"), ("3", "Vyber Nainstalovat aplikaci")], "kebab"),
    ]
    for (x0, y0, x1, y1), (os_, br, steps, ic) in zip(boxes, data):
        d.text((x0 + 36, y0 + 34), os_, font=font("InterDisplay-Bold.otf", 46), fill=SILVER)
        d.text((x0 + 36, y0 + 92), br, font=font("Inter-Medium.otf", 28), fill=MUTED)
        cx, cy = x1 - 70, y0 + 74
        if ic == "share":
            share_icon(d, cx, cy, 22, BLUE_L)
        else:
            kebab(d, cx, cy, 22, BLUE_L)
        yy = y0 + 160
        for num, t in steps:
            d.ellipse([x0 + 36, yy, x0 + 84, yy + 48], fill=(37, 49, 96), outline=BLUE_L, width=2)
            tw = d.textlength(num, font=nf)
            d.text((x0 + 60 - tw / 2, yy + 7), num, font=nf, fill=SILVER)
            yy = block(d, t, tf, x0 + 104, yy + 4, x1 - x0 - 140, BODY, lh=1.2) + 34
    y = y + 500 + 60
    d.text((M, y), "nexo-six-lake.vercel.app", font=font("Inter-SemiBold.otf", 34), fill=SILVER)
    d.text((M, y + 50), "Odkaz najdeš v biu @trainwithnexo", font=font("Inter-Medium.otf", 30), fill=MUTED)
    return img
