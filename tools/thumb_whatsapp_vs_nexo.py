from nexo_v3 import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "meme-whatsapp"); os.makedirs(OUT, exist_ok=True)

# ---- messy group chat screen, 780 x 1688 (2x of 390 x 844) ----
CW, CH = 780, 1688
chat = Image.new("RGB", (CW, CH), (11, 20, 26))
d = ImageDraw.Draw(chat)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
# status bar + header
d.text((60, 34), "21:47", font=fS(30), fill=(230, 230, 230))
d.rectangle([0, 100, CW, 250], fill=(22, 32, 40))
d.text((40, 140), "<", font=fS(52), fill=(160, 170, 178))
d.ellipse([90, 128, 182, 220], fill=(60, 74, 86))
d.text((118, 148), "FA", font=fS(34), fill=(220, 225, 230))
d.text((204, 136), "Florbal A tým", font=fS(38), fill=(235, 238, 240))
d.text((204, 186), "Petr, Honza, Kuba a 19 dalších", font=fM(26), fill=(140, 150, 158))
names = {"Trenér": (110, 200, 140), "Ondra": (230, 140, 90), "Kuba": (200, 120, 220),
         "Honza": (100, 170, 240), "Petr": (240, 200, 90), "Marek": (240, 110, 120), "Tomáš": (120, 220, 210)}
y = 280
def bubble(name, text=None, kind="text", t="21:4x", out=False):
    global y
    f = fM(32)
    maxw = 520
    if kind == "text":
        lines = wrap(d, text, f, maxw - 40)
        w = max(int(max(d.textlength(l, font=f) for l in lines)) + 50, 230)
        h = 44 * len(lines) + 92
    elif kind == "voice":
        w, h = 460, 140
    elif kind == "photo":
        w, h = 420, 330
    elif kind == "deleted":
        w, h = 540, 110
    x = CW - 30 - w if out else 30
    d.rounded_rectangle([x, y, x + w, y + h], radius=22, fill=(0, 92, 75) if out else (31, 44, 52))
    yy = y + 14
    if not out:
        d.text((x + 22, yy), name, font=fS(26), fill=names[name]); yy += 36
    if kind == "text":
        for l in lines:
            d.text((x + 22, yy), l, font=f, fill=(233, 237, 239)); yy += 44
    elif kind == "voice":
        d.ellipse([x + 22, yy + 4, x + 74, yy + 56], fill=(150, 160, 168))
        d.polygon([(x + 42, yy + 16), (x + 42, yy + 44), (x + 62, yy + 30)], fill=(31, 44, 52))
        import random as _r; r = _r.Random(3)
        for k in range(26):
            hh = r.randint(6, 34); xx = x + 96 + k * 12
            d.rounded_rectangle([xx, yy + 30 - hh // 2, xx + 6, yy + 30 + hh // 2], radius=3, fill=(150, 160, 168))
        d.text((x + 22, yy + 66), "0:47", font=fM(22), fill=(140, 150, 158))
    elif kind == "photo":
        d.rounded_rectangle([x + 14, yy, x + w - 14, y + h - 40], radius=14, fill=(58, 70, 80))
        d.text((x + w / 2 - 70, yy + 110), "Fotka", font=fS(40), fill=(120, 132, 142))
    elif kind == "deleted":
        d.text((x + 22, yy), "Tato zpráva byla smazána", font=font("Inter-Italic.otf", 30), fill=(140, 150, 158))
    d.text((x + w - 90, y + h - 36), t, font=fM(22), fill=(140, 150, 158))
    y += h + 16

bubble("Trenér", "Ve čtvrtek doma každý 3x20 dřepů a 3x15 kliků. Bez výmluv!", t="21:40")
bubble("Ondra", "kdo jede v sobotu autem?", t="21:41")
bubble("Kuba", kind="voice", t="21:41")
bubble("Marek", kind="deleted", t="21:42")
bubble("Petr", "ok", t="21:43")
bubble("Ondra", "@všichni ???", t="21:43")
bubble("Tomáš", kind="photo", t="21:44")
bubble("Honza", "kdy je zítra trénink??", t="21:46")
bubble("Petr", "posílal to někdo nahoře", t="21:47")
# unread pill + input bar
d.rectangle([0, CH - 130, CW, CH], fill=(22, 32, 40))
d.rounded_rectangle([30, CH - 108, CW - 130, CH - 30], radius=40, fill=(31, 44, 52))
d.text((70, CH - 88), "Zpráva", font=fM(30), fill=(140, 150, 158))
d.ellipse([CW - 110, CH - 112, CW - 26, CH - 28], fill=(0, 168, 132))
d.rounded_rectangle([CW / 2 - 170, CH - 220, CW / 2 + 170, CH - 158], radius=31, fill=(0, 168, 132))
d.text((CW / 2 - 140, CH - 206), "147 nepřečtených", font=fS(30), fill=(255, 255, 255))
chat.save(SH + "chat_mess.jpg", quality=95)

# ---- meme slide v2 ----
RED = (236, 72, 72)
def sticker(w, h, draw_fn, fill=(28, 30, 36, 240), edge=(90, 96, 110, 255)):
    st = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", st.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 40, 30 + w, 40 + h], radius=26, fill=(0, 0, 0, 170))
    st = Image.alpha_composite(st, sh.filter(ImageFilter.GaussianBlur(12)))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([30, 30, 30 + w, 30 + h], radius=26, fill=fill, outline=edge, width=2)
    draw_fn(sd, 30, 30)
    return st

def stick(img, st, x, y, ang):
    st = st.rotate(ang, resample=Image.BICUBIC, expand=True)
    base = img.convert("RGBA"); base.alpha_composite(st, (int(x), int(y))); return base.convert("RGB")

def notif(name, text, col):
    f1, f2 = font("Inter-Bold.otf", 26), font("Inter-Medium.otf", 26)
    w = int(max(ImageDraw.Draw(Image.new("L", (1, 1))).textlength(t, font=f) for t, f in [(name, f1), (text, f2)])) + 120
    def fn(sd, x, y):
        sd.ellipse([x + 18, y + 22, x + 70, y + 74], fill=(0, 168, 132))
        sd.rounded_rectangle([x + 31, y + 36, x + 57, y + 58], radius=6, fill=(255, 255, 255))
        sd.text((x + 88, y + 16), name, font=f1, fill=col)
        sd.text((x + 88, y + 52), text, font=f2, fill=(230, 233, 238))
    return sticker(w, 96, fn, fill=(34, 26, 30, 245), edge=(150, 70, 74, 255))

def okchip(text):
    f = font("Inter-SemiBold.otf", 28)
    w = int(ImageDraw.Draw(Image.new("L", (1, 1))).textlength(text, font=f)) + 104
    def fn(sd, x, y):
        sd.ellipse([x + 18, y + 16, x + 62, y + 60], fill=BLUE)
        sd.line([(x + 29, y + 39), (x + 37, y + 48), (x + 52, y + 28)], fill=(255, 255, 255), width=5)
        sd.text((x + 80, y + 21), text, font=f, fill=SILVER)
    return sticker(w, 76, fn, fill=(30, 36, 58, 240), edge=(122, 148, 232, 255))

img = background(31, (600, 560, 1150))
# red chaos glow on the left half
red = Image.new("RGB", (W, H), (0, 0, 0)); rd = ImageDraw.Draw(red)
rd.ellipse([-260, 260, 520, 1100], fill=(150, 30, 34)); rd.ellipse([120, 600, 560, 1200], fill=(110, 30, 20))
img = add(img, red.filter(ImageFilter.GaussianBlur(140)), 0.9)
# diagonal split glow
ln = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(ln).line([(590, 150), (500, 1110)], fill=(160, 180, 255), width=6)
img = add(img, ln.filter(ImageFilter.GaussianBlur(10)), 1.4); img = add(img, ln.filter(ImageFilter.GaussianBlur(40)), 1.2)
d = ImageDraw.Draw(img); header(d, 0, 2)

# labels with numbers
def numlab(x, y, n, text, col, fill):
    d.ellipse([x, y, x + 60, y + 60], fill=fill)
    fn = font("InterDisplay-ExtraBold.otf", 40)
    d.text((x + 30 - d.textlength(n, font=fn) / 2, y + 5), n, font=fn, fill=(255, 255, 255))
    d.text((x + 76, y + 6), text, font=font("InterDisplay-ExtraBold.otf", 42), fill=col)
numlab(M - 20, 178, "1", "Přes WhatsApp", (255, 205, 205), RED)
numlab(620, 178, "2", "S Nexem", SILVER, BLUE)

left = phone("chat_mess.jpg", 330); right = phone("plan.jpg", 330)
img = place(img, left, 70, 300, angle=7, glow=False)
img = place(img, right, 640, 290, angle=-3, glow=True)

# chaos stickers around the left phone
for (nm, tx, col, x, y, a) in [
    ("Honza", "kdy je zítra trénink??", (120, 180, 255), 6, 262, 6),
    ("Ondra", "@všichni ???", (255, 160, 110), 250, 520, -9),
    ("Kuba", "Hlasová zpráva (2:13)", (220, 140, 240), -10, 840, 5),
    ("Petr", "jsem to nečetl, co?", (255, 210, 100), 200, 1010, -6),
]:
    img = stick(img, notif(nm, tx, col), x, y, a)
d = ImageDraw.Draw(img)
qf = font("InterDisplay-ExtraBold.otf", 120)
for t, x, y, a in [("???", 430, 700, 14), ("!!", 18, 620, -12)]:
    lay = Image.new("RGBA", (360, 200), (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((10, 10), t, font=qf, fill=RED + (255,))
    lay = lay.rotate(a, resample=Image.BICUBIC, expand=True)
    b = img.convert("RGBA"); b.alpha_composite(lay, (x, y)); img = b.convert("RGB")
# red badge
d = ImageDraw.Draw(img)
bx, by = 400, 318
d.ellipse([bx - 50, by - 50, bx + 50, by + 50], fill=RED, outline=(16, 18, 22), width=6)
bf = font("Inter-Black.otf", 36) if os.path.exists(F + "Inter-Black.otf") else font("Inter-Bold.otf", 36)
d.text((bx - d.textlength("99+", font=bf) / 2, by - 24), "99+", font=bf, fill=(255, 255, 255))

# calm checks around the right phone
for t, x, y, a in [("Trenér vidí, kdo splnil", 530, 470, 3), ("Kopíruj minulý týden", 560, 760, -2), ("Opakuj každý týden", 600, 960, 2)]:
    img = stick(img, okchip(t), x, y, a)

# VS
d = ImageDraw.Draw(img)
vx, vy = 548, 640
glowv = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(glowv).ellipse([vx - 80, vy - 80, vx + 80, vy + 80], fill=(90, 110, 230))
img = add(img, glowv.filter(ImageFilter.GaussianBlur(40)), 1.0); d = ImageDraw.Draw(img)
d.ellipse([vx - 62, vy - 62, vx + 62, vy + 62], fill=(236, 239, 243), outline=(16, 18, 22), width=6)
vf = font("InterDisplay-ExtraBold.otf", 56)
d.text((vx - d.textlength("VS", font=vf) / 2, vy - 36), "VS", font=vf, fill=(16, 18, 22))

# punchline
fade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
for k in range(280):
    fd.line([(0, H - 280 + k), (W, H - 280 + k)], fill=(14, 15, 19, int(250 * min(1, k / 110))))
img = Image.alpha_composite(img.convert("RGBA"), fade).convert("RGB")
d = ImageDraw.Draw(img)
def centered(text, cx, yy, f, fill):
    d.text((cx - d.textlength(text, font=f) / 2, yy), text, font=f, fill=fill)
centered("Nekomplikuj si to.", W / 2, 1128, font("InterDisplay-ExtraBold.otf", 52), (255, 205, 205))
f2 = font("InterDisplay-ExtraBold.otf", 92); t2 = "Just train with Nexo."
x2 = (W - d.textlength(t2, font=f2)) / 2
img = add(img, Image.new("RGB", (W, H)), 0)
uline = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(uline).rounded_rectangle([x2 + 10, 1288, W - x2 - 10, 1300], radius=6, fill=(122, 148, 232))
img = add(img, uline.filter(ImageFilter.GaussianBlur(14)), 1.5); img = add(img, uline, 1.0)
grad_text(img, (int(x2), 1190), t2, f2, SILVER, BLUE_L)
img.save(f"{OUT}/1.jpg", quality=92)
Image.open(os.path.join(HERE, "..", "ig", "install-cz.jpg")).convert("RGB").save(f"{OUT}/2.jpg", quality=92)
