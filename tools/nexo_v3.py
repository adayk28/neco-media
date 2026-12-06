from nexo_v2 import *
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np

import os
SH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots/")


def phone(shot, width=470):
    """Return an RGBA phone mockup with the screenshot inside."""
    s = Image.open(SH + shot).convert("RGB")
    h = int(s.height * width / s.width)
    s = s.resize((width, h), Image.LANCZOS)
    rs = int(width * 0.13)
    bez = int(width * 0.035)
    W2, H2 = width + 2 * bez, h + 2 * bez
    ph = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    d = ImageDraw.Draw(ph)
    # titanium bezel with edge highlight
    d.rounded_rectangle([0, 0, W2 - 1, H2 - 1], radius=rs + bez, fill=(34, 37, 44, 255))
    d.rounded_rectangle([0, 0, W2 - 1, H2 - 1], radius=rs + bez, outline=(170, 178, 192, 255), width=3)
    d.rounded_rectangle([5, 5, W2 - 6, H2 - 6], radius=rs + bez - 5, outline=(70, 76, 88, 255), width=2)
    mask = Image.new("L", (width, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, width - 1, h - 1], radius=rs, fill=255)
    ph.paste(s, (bez, bez), mask)
    # dynamic island
    iw, ih = int(width * 0.27), int(width * 0.075)
    d.rounded_rectangle([W2 / 2 - iw / 2, bez + int(width * 0.025), W2 / 2 + iw / 2, bez + int(width * 0.025) + ih], radius=ih // 2, fill=(0, 0, 0, 255))
    return ph


def place(img, ph, x, y, angle=0, glow=True):
    """Paste a phone at (x, y) top left before rotation, with shadow and blue glow."""
    if angle:
        ph = ph.rotate(angle, resample=Image.BICUBIC, expand=True)
    base = img.convert("RGBA")
    a = ph.split()[3]
    if glow:
        g = Image.new("RGBA", base.size, (0, 0, 0, 0))
        gl = Image.new("RGBA", ph.size, (70, 100, 220, 0))
        gl.putalpha(a.point(lambda v: int(v * 0.75)))
        g.paste(gl, (x, y), gl)
        g = g.filter(ImageFilter.GaussianBlur(70))
        base = Image.alpha_composite(base, g)
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sl = Image.new("RGBA", ph.size, (0, 0, 0, 0))
    sl.putalpha(a.point(lambda v: int(v * 0.7)))
    sh.paste(sl, (x + 18, y + 30), sl)
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    base = Image.alpha_composite(base, sh)
    base.alpha_composite(ph, (max(0, x), max(0, y))) if x >= 0 and y >= 0 else base.paste(ph, (x, y), ph)
    return base.convert("RGB")


def grad_text(img, xy, text, f, c1=SILVER, c2=BLUE_L, maxw=None, lh=1.06):
    """Draw wrapped text filled with a vertical silver to blue gradient. Returns bottom y."""
    d = ImageDraw.Draw(img)
    lines = wrap(d, text, f, maxw or (W - 2 * M))
    x, y = xy
    total = int(f.size * lh) * len(lines)
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    yy = y
    for ln in lines:
        md.text((x, yy), ln, font=f, fill=255)
        yy += int(f.size * lh)
    grad = Image.new("RGB", img.size)
    gd = ImageDraw.Draw(grad)
    for row in range(y, y + total + 20):
        t = min(1, max(0, (row - y) / max(1, total)))
        gd.line([(0, row), (W, row)], fill=lerp(c1, c2, t ** 1.3))
    img.paste(grad, (0, 0), mask)
    return y + total


def callout(img, x, y, big, small=None, accent=True):
    d = ImageDraw.Draw(img)
    fb = font("InterDisplay-Bold.otf", 40)
    fs = font("Inter-Medium.otf", 26)
    w = int(max(d.textlength(big, font=fb), d.textlength(small or "", font=fs))) + 64
    h = 80 if not small else 118
    img = glass(img, (x, y, x + w, y + h), radius=28, alpha=26, edge=110)
    d = ImageDraw.Draw(img)
    d.ellipse([x + 22, y + 34 - (0 if small else 0), x + 34, y + 46], fill=BLUE_L if accent else SILVER)
    d.text((x + 46, y + 16), big, font=fb, fill=SILVER)
    if small:
        d.text((x + 46, y + 70), small, font=fs, fill=BODY)
    return img


def chat_bubble(img, x, y, text, me=False, name=None, maxw=520):
    d = ImageDraw.Draw(img)
    f = font("Inter-Medium.otf", 34)
    lines = wrap(d, text, f, maxw - 60)
    w = int(max(d.textlength(l, font=f) for l in lines)) + 56
    h = 44 * len(lines) + 40 + (34 if name else 0)
    if me:
        x = W - M - w
        d.rounded_rectangle([x, y, x + w, y + h], radius=30, fill=(64, 88, 176))
    else:
        img = glass(img, (x, y, x + w, y + h), radius=30, alpha=22, edge=70)
        d = ImageDraw.Draw(img)
    yy = y + 20
    if name:
        d.text((x + 28, yy), name, font=font("Inter-SemiBold.otf", 26), fill=BLUE_L if not me else (220, 228, 255))
        yy += 34
    for l in lines:
        d.text((x + 28, yy), l, font=f, fill=SILVER)
        yy += 44
    return img, y + h
