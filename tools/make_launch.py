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
slides = []

# 1
img, d = frame(0, 5)
y = 420
y = block(d, "Trenér pošle trénink do skupiny.", font("InterDisplay-Bold.otf", 84), M, y, MAXW, SILVER)
y += 40
y = block(d, "Kdo ho opravdu udělá?", font("InterDisplay-Bold.otf", 84), M, y, MAXW, BLUE_L)
d.text((M, H - 150), "Posuň", font=font("Inter-Medium.otf", 32), fill=MUTED)
d.line([(M + 112, H - 131), (M + 200, H - 131)], fill=MUTED, width=3)
d.polygon([(M + 200, H - 141), (M + 216, H - 131), (M + 200, H - 121)], fill=MUTED)
slides.append(img)

# 2
img, d = frame(1, 5)
y = 440
y = block(d, "Většinou nikdo neví.", font("InterDisplay-Bold.otf", 84), M, y, MAXW, SILVER)
y += 60
for line in ["Zpráva zapadne mezi ostatní.", "Hráči dají palec nahoru.", "Na tréninku všichni kývou, že jo."]:
    d.ellipse([M, y + 22, M + 14, y + 36], fill=BLUE)
    y = block(d, line, font("Inter-Medium.otf", 46), M + 40, y, MAXW - 40, (205, 210, 220))
    y += 26
slides.append(img)

# 3
img, d = frame(2, 5)
y = 360
y = block(d, "Nexo to mění.", font("InterDisplay-Bold.otf", 84), M, y, MAXW, SILVER)
y += 70
steps = [("1", "Trenér zadá trénink celému týmu nebo jednomu hráči."),
         ("2", "Hráč ho splní a odškrtne v mobilu."),
         ("3", "Trenér vidí, kdo ho opravdu udělal.")]
for num, txt in steps:
    d.rounded_rectangle([M, y, M + 76, y + 76], radius=20, outline=BLUE_L, width=3, fill=(28, 34, 56))
    nf = font("InterDisplay-Bold.otf", 40)
    tw = d.textlength(num, font=nf)
    d.text((M + 38 - tw / 2, y + 14), num, font=nf, fill=SILVER)
    yy = block(d, txt, font("Inter-Medium.otf", 44), M + 110, y + 6, MAXW - 110, (215, 220, 228))
    y = max(y + 76, yy) + 50
slides.append(img)

# 4
img, d = frame(3, 5)
y = 360
y = block(d, "Pro hráče i pro trenéra.", font("InterDisplay-Bold.otf", 80), M, y, MAXW, SILVER)
y += 70
items = ["Skoro 600 cviků pro posilovnu, venek a 29 sportů",
         "Presety a opakované tréninky",
         "Týmové logo a barvy přímo v appce",
         "Kamarádi, feed a reakce na tréninky"]
for txt in items:
    d.ellipse([M, y + 20, M + 14, y + 34], fill=BLUE)
    y = block(d, txt, font("Inter-Medium.otf", 44), M + 40, y, MAXW - 40, (215, 220, 228))
    y += 34
slides.append(img)

# 5
img, d = frame(4, 5)
mark(d, M - 10, 330, 220)
y = 600
y = block(d, "Hledáme první sportovní tým.", font("InterDisplay-Bold.otf", 80), M, y, MAXW, SILVER)
y += 40
y = block(d, "Trenéři, vyzkoušejte Nexo zdarma do konce sezóny.", font("Inter-Medium.otf", 44), M, y, MAXW, (205, 210, 220))
y = block(d, "Všechno nastavíme za vás.", font("Inter-Medium.otf", 44), M, y + 8, MAXW, (205, 210, 220))
y += 50
d.rounded_rectangle([M, y, M + 520, y + 96], radius=48, fill=(223, 227, 234))
d.text((M + 44, y + 24), "Napište nám do DM", font=font("Inter-SemiBold.otf", 40), fill=(18, 20, 24))
wordmark(d, M, H - 190, 72)
slides.append(img)

for i, s in enumerate(slides, 1):
    s.save(f"{OUT}/{i}.png", optimize=True)
print("ok")
