"""Reel v2 (1080x1920, 30 fps, ~10.5 s) with real motion: kinetic type, shake, glitch, whip pan,
3D-ish phone fly in, light sweeps, tap burst, zoom-through, pulsing CTA."""
from nexo_v3 import *
import os, math, subprocess, shutil, random
from PIL import ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "reel-chaos"); os.makedirs(OUT, exist_ok=True)
FR = "/tmp/reel2"; shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
VW, VH, FPS = 1080, 1920, 30
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fX = lambda s: font("InterDisplay-ExtraBold.otf", s)
RED = (236, 84, 84)
R = random.Random(7)

clamp = lambda t: max(0.0, min(1.0, t))
def eout(t): t = clamp(t); return 1 - (1 - t) ** 3
def ein(t): t = clamp(t); return t ** 3
def back(t, s=1.9):
    t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1
def spring(t):
    t = clamp(t); return 1 - math.exp(-6 * t) * math.cos(12 * t)

# ---------- assets ----------
NC = [(240, 200, 90), (100, 170, 240), (200, 120, 220), (230, 140, 90), (240, 110, 120), (120, 220, 210), (150, 210, 120)]
def bubble(name, text, ncol, time):
    f, nf = fM(44), fS(32)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(max(tmp.textlength(text, font=f) + 76, tmp.textlength(name, font=nf) + 60, 280)); h = 142
    pad = 30
    c = Image.new("RGBA", (w + 2 * pad, h + 2 * pad + 10), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad + 6, pad + 14, pad + w + 6, pad + h + 14], radius=28, fill=(0, 0, 0, 190))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=28, fill=(31, 44, 52, 255), outline=(62, 76, 86, 255), width=2)
    d.text((pad + 28, pad + 16), name, font=nf, fill=ncol)
    d.text((pad + 28, pad + 62), text, font=f, fill=(236, 239, 241))
    d.text((pad + w - 28 - d.textlength(time, font=fM(22)), pad + h - 32), time, font=fM(22), fill=(140, 150, 158))
    return c

MSG = [("Tomáš", "kde se hraje v sobotu?"), ("Kuba", "má někdo moji láhev?"), ("Honza", "je dneska posilovna?"),
       ("Ondra", "budu o 10 min později"), ("Marek", "je to povinný?"), ("Petr", "jaký dres?"),
       ("Vojta", "kdo jede autobusem?"), ("Tomáš", "kdo má klíče od šatny"), ("Kuba", "já dneska nemůžu"),
       ("Honza", "co jsme měli dělat doma?"), ("Ondra", "posílám fotku"), ("Petr", "co jsme měli dělat doma??")]
BUB = [bubble(n, t, NC[i % 7], f"21:{40 + i}") for i, (n, t) in enumerate(MSG)]
FLY = []
for i, b in enumerate(BUB):
    tx = R.randint(-30, VW - b.width + 30); ty = 470 + i * 102 + R.randint(-25, 25)
    side = R.choice(["l", "r", "b"])
    sx = -b.width - 50 if side == "l" else (VW + 50 if side == "r" else tx)
    sy = ty if side != "b" else VH + 100
    FLY.append((sx, sy, tx, ty, R.uniform(-8, 8), R.uniform(-25, 25)))

BG_RED = background(211, (520, 900, 1200)).resize((VW, VH), Image.LANCZOS)
vig = Image.new("RGB", (VW, VH), (0, 0, 0)); ImageDraw.Draw(vig).ellipse([-300, 300, VW + 300, VH + 400], fill=(120, 20, 24))
BG_RED = ImageChops.add(BG_RED, vig.filter(ImageFilter.GaussianBlur(220)).point(lambda v: int(v * 0.55)))
BG_BLUE = background(212, (640, 700, 1150)).resize((VW, VH), Image.LANCZOS)
blu = Image.new("RGB", (VW, VH), (0, 0, 0)); ImageDraw.Draw(blu).ellipse([-200, 500, VW + 200, VH + 300], fill=(50, 80, 200))
BG_BLUE = ImageChops.add(BG_BLUE, blu.filter(ImageFilter.GaussianBlur(220)).point(lambda v: int(v * 0.6)))

PH = phone("plan_full.jpg", 600); PH_TAP = phone("plan_tap.jpg", 600)

def badge(n):
    c = Image.new("RGBA", (460, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([5, 5, 455, 115], radius=55, fill=RED + (255,))
    t = f"{n} nepřečtených"; f = fX(46)
    d.text(((460 - d.textlength(t, font=f)) / 2, 30), t, font=f, fill=(255, 255, 255))
    return c

def notif(text):
    w, h = 900, 130
    c = Image.new("RGBA", (w + 40, h + 50), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 26, 20 + w, 26 + h], radius=34, fill=(0, 0, 0, 170))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(c)
    d.rounded_rectangle([20, 16, 20 + w, 16 + h], radius=34, fill=(52, 56, 64, 245), outline=(110, 116, 128, 255), width=2)
    d.rounded_rectangle([46, 42, 120, 116], radius=18, fill=(0, 168, 132)); d.rounded_rectangle([65, 62, 101, 94], radius=8, fill=(255, 255, 255))
    d.text((142, 40), "Florbal A tým", font=fS(30), fill=(240, 242, 246)); d.text((142, 80), text, font=fM(28), fill=(200, 204, 212))
    d.text((20 + w - 80, 40), "teď", font=fM(24), fill=(170, 176, 188))
    return c
NOTIFS = [notif(t) for t in ["Kuba: má někdo moji láhev?", "+23 nových zpráv", "Petr: co jsme měli dělat doma??"]]

def word_img(txt, size, col, stroke=0):
    f = fX(size); tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(tmp.textlength(txt, font=f)) + 40; h = int(size * 1.3)
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(c).text((20, 0), txt, font=f, fill=col + (255,), stroke_width=stroke, stroke_fill=(16, 18, 22, 255))
    return c

# ---------- frame helpers ----------
def comp(img, im, x, y, ang=0, alpha=1.0, scale=1.0, blur_x=0):
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if ang:
        im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    if blur_x > 1:
        im = hblur(im, blur_x)
    if alpha < 1:
        a = im.split()[3].point(lambda v: int(v * max(0, alpha))); im = im.copy(); im.putalpha(a)
    img.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))

def hblur(im, k):
    k = int(k)
    if k < 2:
        return im
    w, h = im.size
    return im.resize((max(1, w // k), h), Image.BILINEAR).resize((w, h), Image.BILINEAR)

def shake(img, amt, t):
    if amt <= 0:
        return img
    dx = int(math.sin(t * 91) * amt + math.sin(t * 37) * amt * 0.5); dy = int(math.cos(t * 77) * amt * 0.7)
    return ImageChops.offset(img, dx, dy)

def zoom(img, z, cx=VW / 2, cy=VH / 2):
    if abs(z - 1) < 1e-3:
        return img
    w, h = VW / z, VH / z
    box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    return img.crop(tuple(int(v) for v in box)).resize((VW, VH), Image.BILINEAR)

def rgb_split(img, amt):
    if amt < 1:
        return img
    r, g, b = img.split()
    return Image.merge("RGB", (ImageChops.offset(r, int(amt), 0), g, ImageChops.offset(b, -int(amt), 0)))

def glitch(img, t, amt):
    if amt <= 0:
        return img
    out = img.copy(); rr = random.Random(int(t * 1000))
    for _ in range(int(6 * amt)):
        y = rr.randint(0, VH - 80); h = rr.randint(20, 120); dx = rr.randint(-120, 120)
        strip = img.crop((0, y, VW, y + h)); out.paste(ImageChops.offset(strip, int(dx * amt), 0), (0, y))
    return rgb_split(out, 18 * amt)

def flash(img, a):
    if a <= 0:
        return img
    return Image.blend(img, Image.new("RGB", img.size, (255, 255, 255)), min(1, a))

def sweep_light(im, p):
    """diagonal light band moving across an RGBA image (only where it is opaque)"""
    w, h = im.size
    band = Image.new("L", (w, h), 0); d = ImageDraw.Draw(band)
    x = -w * 0.6 + p * w * 2.2
    d.polygon([(x, 0), (x + 120, 0), (x + 120 - h * 0.4, h), (x - h * 0.4, h)], fill=110)
    band = band.filter(ImageFilter.GaussianBlur(30))
    band = ImageChops.multiply(band, im.split()[3])
    white = Image.new("RGBA", (w, h), (255, 255, 255, 0)); white.putalpha(band)
    return Image.alpha_composite(im, white)

def skew_phone(im, k):
    """fake perspective: shrink one side vertically"""
    w, h = im.size
    if abs(k) < 0.01:
        return im
    s = abs(k) * 0.18
    if k > 0:
        coeffs = find_coeffs([(0, 0), (w, h * s), (w, h * (1 - s)), (0, h)], [(0, 0), (w, 0), (w, h), (0, h)])
    else:
        coeffs = find_coeffs([(0, h * s), (w, 0), (w, h), (0, h * (1 - s))], [(0, 0), (w, 0), (w, h), (0, h)])
    return im.transform((w, h), Image.PERSPECTIVE, coeffs, Image.BICUBIC)

def find_coeffs(pa, pb):
    import numpy as np
    m = []
    for p1, p2 in zip(pa, pb):
        m.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
        m.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
    A = np.array(m, dtype=float); B = np.array(pb).reshape(8)
    return np.linalg.solve(A, B).tolist()

PARTS = [(R.uniform(0, 2 * math.pi), R.uniform(500, 1300), R.uniform(6, 16)) for _ in range(46)]

# ---------- timeline ----------
T_TOTAL = 10.6; N = int(T_TOTAL * FPS)
H1, CH0, GL0, GL1, NB0, PH0, TAP, ZT0, END0 = 0.0, 0.55, 3.15, 3.55, 3.6, 4.35, 5.9, 7.35, 7.7
for fi in range(N):
    t = fi / FPS
    if t < GL1:   # ---------- chaos ----------
        img = BG_RED.copy().convert("RGBA")
        sw = eout((t - GL0) / 0.4)
        # headline slams in
        p = (t - H1) / 0.45
        if p > 0:
            sc = 2.6 - 1.6 * back(p, 1.4)
            comp(img, word_img("TRÉNINK PŘES", 92, (236, 239, 243)), VW / 2, 240, scale=sc, alpha=min(1, p * 2) * (1 - sw), blur_x=(1 - clamp(p)) * 18)
            comp(img, word_img("TÝMOVÝ CHAT", 120, RED), VW / 2, 360, scale=sc * 1.05, alpha=min(1, p * 2) * (1 - sw), blur_x=(1 - clamp(p)) * 18)
        for i, b in enumerate(BUB):
            q = (t - (CH0 + i * 0.2)) / 0.32
            if q <= 0:
                continue
            sx, sy, tx, ty, ang, spin = FLY[i]
            e = back(q, 1.6)
            x = sx + (tx - sx) * e + b.width / 2; y = sy + (ty - sy) * e + b.height / 2
            vib = math.sin(t * 60 + i) * 4 * clamp((t - 2.0) / 1.0)
            comp(img, b, x + vib - sw * 1600, y, ang + spin * (1 - clamp(q)), alpha=min(1, q * 3), blur_x=(1 - clamp(q)) * 10 + sw * 20)
        for k, nimg in enumerate(NOTIFS):
            q = (t - (1.3 + k * 0.55)) / 0.3
            if q <= 0:
                continue
            y = -120 + 280 * back(q, 1.3) if q < 1 else 160 - (t - (1.3 + k * 0.55) - 0.3) * 0
            if t > 1.3 + k * 0.55 + 0.45:
                y = 160 + (t - (1.3 + k * 0.55 + 0.45)) * -400
            comp(img, nimg, VW / 2, y + 400 * k * 0 , alpha=(1 - sw))
        if t > 1.0:
            n = min(147, int(12 + (t - 1.0) * 65))
            bump = 1 + 0.12 * abs(math.sin(t * 14))
            comp(img, badge(n), VW - 300, 1740, -5, scale=bump, alpha=1 - sw)
        frame = img.convert("RGB")
        frame = zoom(frame, 1 + 0.06 * clamp((t - 0.6) / 2.6))
        frame = shake(frame, 3 + 14 * clamp((t - 1.6) / 1.5), t)
        if t >= GL0:
            frame = glitch(frame, t, eout((t - GL0) / 0.25) * (1 - ein((t - GL0 - 0.25) / 0.15)) + 0.3)
            frame = flash(frame, ein((t - GL0 - 0.2) / 0.2))
    elif t < ZT0 + 0.35:   # ---------- Nexo ----------
        img = BG_BLUE.copy().convert("RGBA")
        wp = (t - GL1) / 0.35   # whip pan in
        # "NEBO." punch
        q = (t - NB0) / 0.3
        nebo_out = eout((t - (PH0 + 0.1)) / 0.35)
        if q > 0 and nebo_out < 1:
            comp(img, word_img("NEBO.", 260, (236, 239, 243)), VW / 2, VH / 2 - 80 - nebo_out * 600, scale=1.8 - 0.8 * back(q, 1.6), alpha=1 - nebo_out, blur_x=(1 - clamp(q)) * 20)
        # headline words
        if t > PH0:
            for k2, (w_, size, col) in enumerate([("S NEXEM:", 72, (200, 210, 235)), ("1 KLIK", 150, (236, 239, 243)), ("A TÝDEN JE HOTOVÝ.", 64, (160, 182, 255))]):
                q2 = (t - (PH0 + 0.15 + k2 * 0.18)) / 0.35
                if q2 > 0:
                    yy = [180, 300, 430][k2]
                    comp(img, word_img(w_, size, col), VW / 2, yy + (1 - eout(q2)) * 60, scale=0.85 + 0.15 * back(q2), alpha=min(1, q2 * 2) * (1 - ein((t - ZT0) / 0.3)))
        # phone flies in with fake 3D
        q3 = (t - PH0) / 0.75
        if q3 > 0:
            e = back(q3, 1.2)
            im = PH_TAP if t > TAP else PH
            im = skew_phone(im, (1 - eout(q3)) * 1.2)
            im = sweep_light(im, clamp((t - (PH0 + 0.5)) / 0.9))
            if TAP < t < TAP + 0.8:
                im = sweep_light(im, clamp((t - TAP) / 0.8))
            pop = 1 + 0.05 * math.exp(-8 * max(0, t - TAP)) * (1 if t > TAP else 0)
            cy = 1190 + (1 - e) * 1300
            comp(img, im, VW / 2 + 30, cy, -6 * (1 - eout(q3)) + 2, scale=0.92 * pop)
            # tap burst
            if t > TAP:
                b2 = clamp((t - TAP) / 0.6)
                bx, by = VW / 2 + 30 + (560 - 321) * 0.92, cy + (336 - 670) * 0.92
                lay = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
                r = 20 + 160 * eout(b2)
                d.ellipse([bx - r, by - r, bx + r, by + r], outline=(200, 214, 255, int(255 * (1 - b2))), width=8)
                for ang0, dist, sz in PARTS:
                    pd = dist * eout(b2) * 0.35
                    px, py = bx + math.cos(ang0) * pd, by + math.sin(ang0) * pd + 200 * b2 * b2
                    a = int(255 * (1 - b2))
                    d.ellipse([px - sz / 2, py - sz / 2, px + sz / 2, py + sz / 2], fill=(170, 190, 255, a))
                img.alpha_composite(lay)
                # confirmation chip springs in
                q4 = (t - (TAP + 0.2)) / 0.5
                if q4 > 0:
                    c = Image.new("RGBA", (620, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
                    d.rounded_rectangle([5, 5, 615, 115], radius=55, fill=(74, 99, 184, 255), outline=(180, 196, 255, 255), width=3)
                    d.ellipse([30, 28, 94, 92], fill=(255, 255, 255)); d.line([(46, 60), (58, 72), (80, 47)], fill=(74, 99, 184), width=8)
                    d.text((116, 30), "Týden zkopírován", font=fX(46), fill=(255, 255, 255))
                    comp(img, c, VW / 2, 1720, -2, scale=spring(q4), alpha=1 - ein((t - ZT0) / 0.3))
        frame = img.convert("RGB")
        if wp < 1:
            frame = hblur(frame, 60 * (1 - eout(wp)))
            frame = ImageChops.offset(frame, int(-600 * (1 - eout(wp))), 0)
            frame = flash(frame, 1 - eout(wp * 1.6))
        if t >= ZT0:   # zoom through into the phone
            zt = ein((t - ZT0) / 0.35)
            frame = zoom(frame, 1 + 3.5 * zt, VW / 2 + 30, 900)
            frame = flash(frame, zt * 0.9)
    else:   # ---------- end card ----------
        img = BG_BLUE.copy().convert("RGBA")
        lines = [("CHCEŠ TRÉNINK", 92, (236, 239, 243), 420), ("DO NEXA ZDARMA?", 92, (236, 239, 243), 530),
                 ("Napiš do komentářů", 54, (200, 208, 224), 720)]
        for k, (w_, size, col, yy) in enumerate(lines):
            q = (t - (END0 + k * 0.14)) / 0.4
            if q > 0:
                comp(img, word_img(w_, size, col), VW / 2, yy + (1 - eout(q)) * 80, scale=0.9 + 0.1 * back(q), alpha=min(1, q * 2))
        q = (t - (END0 + 0.5)) / 0.5
        if q > 0:
            kf = fX(150); tmp = ImageDraw.Draw(Image.new("L", (1, 1))); kw = int(tmp.textlength("TRÉNINK", font=kf))
            pill = Image.new("RGBA", (kw + 140, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
            d.rounded_rectangle([10, 10, kw + 130, 230], radius=60, fill=(74, 99, 184, 255), outline=(190, 205, 255, 255), width=4)
            d.text((70, 26), "TRÉNINK", font=kf, fill=(255, 255, 255))
            if t > END0 + 1.0:
                pill = sweep_light(pill, ((t - END0 - 1.0) % 1.4) / 1.4)
            pulse = 1 + 0.04 * math.sin((t - END0) * 7) * clamp((t - END0 - 1.0) * 2)
            # glow
            gl = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
            ImageDraw.Draw(gl).rounded_rectangle([VW / 2 - kw / 2 - 90, 820, VW / 2 + kw / 2 + 90, 1060], radius=80, fill=(90, 120, 240, int(120 * clamp(q))))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
            comp(img, pill, VW / 2, 940, scale=spring(q) * pulse)
        q = (t - (END0 + 0.8)) / 0.4
        if q > 0:
            comp(img, word_img("a pošleme ti Push day do DM.", 50, (200, 208, 224)), VW / 2, 1140, alpha=min(1, q * 2), scale=0.95 + 0.05 * eout(q))
            # bouncing arrow towards the comment button area
            by = 1330 + 30 * abs(math.sin((t - END0) * 5))
            lay = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.line([(VW / 2, by), (VW / 2, by + 110)], fill=(160, 182, 255, int(255 * clamp(q))), width=10)
            d.polygon([(VW / 2 - 34, by + 96), (VW / 2 + 34, by + 96), (VW / 2, by + 146)], fill=(160, 182, 255, int(255 * clamp(q))))
            d.text((M, VH - 230), "Train with Nexo", font=fS(40), fill=(170, 176, 190, int(255 * clamp(q))))
            img.alpha_composite(lay)
        frame = img.convert("RGB")
        if t < END0 + 0.3:
            frame = flash(frame, 1 - eout((t - END0 + 0.05) / 0.35))
            frame = zoom(frame, 1.25 - 0.25 * eout((t - END0 + 0.05) / 0.35))
    frame.save(f"{FR}/{fi:04d}.jpg", quality=90)

out = os.path.join(OUT, "reel.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg",
                "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                "-c:a", "aac", "-b:a", "128k", out], check=True)
keys = [8, 40, 85, 97, 110, 150, 185, 205, 240, 300]
sheet = Image.new("RGB", (216 * 5 + 20, 384 * 2 + 10), (255, 255, 255))
for k, fi in enumerate(keys):
    im = Image.open(f"{FR}/{min(fi, N - 1):04d}.jpg").resize((216, 384))
    sheet.paste(im, ((k % 5) * 218, (k // 5) * 386))
sheet.save("/home/claude/reel2_frames.jpg", quality=85)
print(out, os.path.getsize(out))
