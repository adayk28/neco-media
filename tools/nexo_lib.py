from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math, os

W, H = 1080, 1350
OUT = "/tmp/launchpng"
F = "/usr/share/fonts/opentype/inter/"
BG = (18, 20, 24)
SILVER = (236, 239, 243)
MUTED = (150, 158, 172)
BLUE = (74, 99, 184)
BLUE_L = (111, 139, 224)


def font(name, size):
    return ImageFont.truetype(F + name, size)


def background(seed):
    img = Image.new("RGB", (W, H), BG)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    g = ImageDraw.Draw(glow)
    rnd = random.Random(seed)
    for (cx, cy, r, col) in [
        (rnd.randint(-100, 300), rnd.randint(900, 1400), 650, (43, 58, 120)),
        (rnd.randint(700, 1200), rnd.randint(-200, 300), 520, (40, 48, 70)),
        (rnd.randint(300, 800), rnd.randint(500, 900), 380, (30, 40, 90)),
    ]:
        g.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    glow = glow.filter(ImageFilter.GaussianBlur(220))
    img = Image.blend(img, glow, 0.0)
    img = Image.fromarray(__import__("numpy").clip(
        __import__("numpy").asarray(img, dtype="int16") + (__import__("numpy").asarray(glow, dtype="int16")*0.55).astype("int16"), 0, 255).astype("uint8"))
    # film grain
    np = __import__("numpy")
    noise = np.random.default_rng(seed).normal(0, 5, (H, W, 1))
    arr = np.clip(np.asarray(img, dtype="float32") + noise, 0, 255).astype("uint8")
    return Image.fromarray(arr)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def mark(draw, x, y, size):
    # Stride mark, original viewBox strokes on a 140 unit grid
    s = size / 140.0
    w = max(2, int(16 * s))
    def P(px, py):
        return (x + px * s, y + py * s)
    def seg(a, b, ca, cb, steps=40):
        for i in range(steps):
            t0, t1 = i / steps, (i + 1) / steps
            p0 = (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0)
            p1 = (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1)
            c = lerp(ca, cb, t0)
            draw.line([p0, p1], fill=c, width=w)
            r = w / 2
            draw.ellipse([p1[0] - r, p1[1] - r, p1[0] + r, p1[1] + r], fill=c)
        r = w / 2
        draw.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=ca)
    seg(P(32.5, 105), P(55.5, 35), BLUE, BLUE)
    seg(P(55.5, 35), P(92.5, 105), BLUE_L, (230, 234, 242))
    seg(P(92.5, 105), P(107.5, 62), (230, 234, 242), (230, 234, 242))


def wordmark(draw, x, y, size):
    f = font("InterDisplay-ExtraBold.otf", size)
    draw.text((x, y), "nexo", font=f, fill=SILVER)
    wdt = draw.textlength("nexo", font=f)
    r = size * 0.11
    cy = y + size * 0.93
    draw.ellipse([x + wdt + r * 0.6, cy - r, x + wdt + r * 2.6, cy + r], fill=BLUE)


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


def block(draw, text, f, x, y, maxw, fill, lh=1.18):
    for line in wrap(draw, text, f, maxw):
        draw.text((x, y), line, font=f, fill=fill)
        y += int(f.size * lh)
    return y


def frame(i, n):
    img = background(i * 7 + 3)
    d = ImageDraw.Draw(img)
    mark(d, 80, 78, 64)
    d.text((158, 92), "Train with Nexo", font=font("Inter-SemiBold.otf", 30), fill=MUTED)
    # progress dots
    for k in range(n):
        cx = W - 80 - (n - 1 - k) * 26
        col = SILVER if k == i else (70, 76, 90)
        d.ellipse([cx - 6, 104 - 6, cx + 6, 104 + 6], fill=col)
    return img, d


M = 88
MAXW = W - 2 * M
