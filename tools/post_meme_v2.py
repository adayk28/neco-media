from nexo_v3 import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "meme-whatsapp-v2"); os.makedirs(OUT, exist_ok=True)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fB = lambda s: font("InterDisplay-Bold.otf", s)
NAMES = {"Trenér": (110, 200, 140), "Ondra": (230, 140, 90), "Kuba": (200, 120, 220),
         "Honza": (100, 170, 240), "Petr": (240, 200, 90), "Marek": (240, 110, 120), "Tomáš": (120, 220, 210)}


EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
FLUENT = {"\U0001F914": "thinking_face_3d.png", "\U0001F602": "face_with_tears_of_joy_3d.png",
          "\U0001F605": "grinning_face_with_sweat_3d.png", "\U0001F697": "automobile_3d.png", "\U0001F480": "skull_3d.png"}
def emoji(ch, size):
    e = Image.open(os.path.join(HERE, "emoji", FLUENT[ch])).convert("RGBA")
    e = e.crop(e.getbbox())
    size = int(size * 1.15)
    return e.resize((size, int(e.height * size / e.width)), Image.LANCZOS)


def bubble(name, text, time, emo=None, react=None):
    """A floating group chat message, dark like the chat app."""
    f, nf, tf = fM(28), fS(23), fM(19)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    ew = 44 if emo else 0
    w = int(max(tmp.textlength(text, font=f) + 110 + ew, tmp.textlength(name, font=nf) + 60))
    h = 98
    pad = 30
    c = Image.new("RGBA", (w + 2 * pad, h + 2 * pad + 20), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad + 6, pad + 12, pad + w + 6, pad + h + 12], radius=22, fill=(0, 0, 0, 190))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=22, fill=(31, 44, 52, 255), outline=(58, 72, 82, 255), width=2)
    d.text((pad + 22, pad + 12), name, font=nf, fill=NAMES[name])
    d.text((pad + 22, pad + 46), text, font=f, fill=(233, 237, 239))
    d.text((pad + w - 64, pad + h - 30), time, font=tf, fill=(140, 150, 158))
    if emo:
        e = emoji(emo, 34)
        c.alpha_composite(e, (int(pad + 22 + d.textlength(text, font=f) + 10), int(pad + 50 + (30 - e.height) / 2)))
    if react:
        ch, n = react
        rx, ry = pad + 26, pad + h - 14
        d.rounded_rectangle([rx, ry, rx + 92, ry + 42], radius=21, fill=(31, 44, 52, 255), outline=(16, 18, 22, 255), width=3)
        c.alpha_composite(emoji(ch, 26), (rx + 14, ry + 8))
        d.text((rx + 50, ry + 7), n, font=fS(22), fill=(200, 206, 212))
    return c


def put(img, c, x, y, ang, blur=0):
    if blur:
        c = c.filter(ImageFilter.GaussianBlur(blur))
    c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    b = img.convert("RGBA"); b.alpha_composite(c, (int(x), int(y))); return b.convert("RGB")


img = background(52, (640, 620, 1150))
# a faint cool grey haze on the chat side so the two halves feel different
haze = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(haze).ellipse([-300, 300, 560, 1150], fill=(70, 74, 84))
img = add(img, haze.filter(ImageFilter.GaussianBlur(160)), 0.55)
blue = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(blue).ellipse([560, 260, 1180, 1000], fill=(60, 90, 220))
img = add(img, blue.filter(ImageFilter.GaussianBlur(150)), 0.75)
ln = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(ln).line([(566, 250), (530, 1150)], fill=(150, 170, 255), width=4)
img = add(img, ln.filter(ImageFilter.GaussianBlur(3)), 0.7); img = add(img, ln.filter(ImageFilter.GaussianBlur(30)), 1.1)
d = ImageDraw.Draw(img); header(d, 0, 2)


def centered(d, text, cx, yy, f, fill):
    d.text((cx - d.textlength(text, font=f) / 2, yy), text, font=f, fill=fill)


LCX, RCX = 280, 820
def labchip(text, cx, y, fill, edge, col):
    f = fB(34); w = d.textlength(text, font=f) + 56
    d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + 62], radius=31, fill=fill, outline=edge, width=2)
    d.text((cx - w / 2 + 28, y + 10), text, font=f, fill=col)
labchip("Trénink přes WhatsApp", LCX, 172, (40, 43, 50), (90, 96, 110), (190, 196, 206))
labchip("Trénink v Nexu", RCX, 172, (37, 49, 96), BLUE_L, SILVER)

# phones
left = phone("chat_mess.jpg", 300)
right = phone("plan_full.jpg", 300)
img = place(img, left, LCX - left.width // 2 - 10, 270, angle=5, glow=False)
img = place(img, right, RCX - right.width // 2 - 20, 258, angle=-4, glow=True)

# the confusing thread spilling out of the chat
EMO = {"v 17 nebo v 18?": ("\U0001F914", None), "Přesunuto na čtvrtek": (None, ("\U0001F602", "4")),
       "který čtvrtek?": ("\U0001F605", None), "@všichni kdo jede autem": ("\U0001F697", None),
       "jsem to nečetl, co se děje?": ("\U0001F480", None)}
for nm, tx, t, x, y, a, bl in [
    ("Trenér", "Trénink je zítra v 17:00", "21:40", 0, 300, 3, 1.6),
    ("Honza", "v 17 nebo v 18?", "21:41", 250, 410, -6, 0),
    ("Trenér", "Přesunuto na čtvrtek", "21:52", -14, 525, -2, 1.2),
    ("Kuba", "který čtvrtek?", "21:53", 196, 640, 7, 0),
    ("Ondra", "@všichni kdo jede autem", "22:04", -6, 755, 4, 0.8),
    ("Petr", "jsem to nečetl, co se děje?", "22:31", 30, 870, -4, 0),
]:
    em, rc = EMO.get(tx, (None, None))
    img = put(img, bubble(nm, tx, t, em, rc), x, y, a, bl)
# typing indicator
ty = Image.new("RGBA", (300, 120), (0, 0, 0, 0)); td = ImageDraw.Draw(ty)
td.rounded_rectangle([20, 20, 280, 92], radius=36, fill=(31, 44, 52, 255), outline=(58, 72, 82, 255), width=2)
td.text((44, 38), "Honza píše", font=fM(26), fill=(150, 160, 168))
for k in range(3):
    td.ellipse([200 + k * 22, 50, 214 + k * 22, 64], fill=(150 - k * 25, 160 - k * 25, 168 - k * 25))
img = put(img, ty, 300, 990, -3)
d = ImageDraw.Draw(img)
# unread badge on the chat phone
bx, by = 418, 300
d.ellipse([bx - 40, by - 40, bx + 40, by + 40], fill=(0, 168, 132), outline=(16, 18, 22), width=5)
bf = font("Inter-Bold.otf", 30)
d.text((bx - d.textlength("147", font=bf) / 2, by - 19), "147", font=bf, fill=(255, 255, 255))

vx, vy = 548, 700
vg = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(vg).ellipse([vx - 70, vy - 70, vx + 70, vy + 70], fill=(80, 100, 220))
img = add(img, vg.filter(ImageFilter.GaussianBlur(36)), 0.9)
img = glass(img, (vx - 48, vy - 48, vx + 48, vy + 48), radius=48, alpha=40, edge=160)
d = ImageDraw.Draw(img)
vf = font("InterDisplay-ExtraBold.otf", 38)
d.text((vx - d.textlength("VS", font=vf) / 2, vy - 25), "VS", font=vf, fill=SILVER)
# under each side: quiet caption vs calm checks
img = glass(img, (40, 1092, 500, 1166), radius=37, alpha=12, edge=60)
d = ImageDraw.Draw(img)
d.ellipse([66, 1120, 82, 1136], fill=(236, 96, 96))
d.text((98, 1111), "147 zpráv. A kdy je ten trénink?", font=fM(26), fill=(175, 182, 194))
img = glass(img, (616, 986, W - 34, 1166), radius=30, alpha=18, edge=110)
d = ImageDraw.Draw(img)
yy = 1000
for t in ["Plán týmu v mobilu", "Vidíš, kdo trénoval", "Týden zkopíruješ 1 klikem", "Skoro 600 cviků v appce"]:
    d.ellipse([640, yy + 5, 664, yy + 29], fill=BLUE)
    d.line([(646, yy + 17), (651, yy + 23), (659, yy + 11)], fill=(255, 255, 255), width=3)
    d.text((678, yy + 2), t, font=fS(25), fill=SILVER)
    yy += 40

# calm punchline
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
