import cv2, numpy as np, re
from PIL import Image, ImageDraw, ImageFont

SRC = "/mnt/user-data/uploads/8cf05fbd-image.png"
F = "/usr/share/fonts/opentype/inter/"
img = cv2.cvtColor(np.array(Image.open(SRC).convert("RGB")), cv2.COLOR_RGB2BGR)
mask = np.zeros(img.shape[:2], np.uint8)

# whole areas to rebuild
for x0, y0, x1, y1 in [(55, 150, 720, 338), (84, 905, 518, 1112), (576, 905, 1012, 1118), (160, 1182, 820, 1258)]:
    mask[y0:y1, x0:x1] = 255
# menu labels only (keep the menu boxes)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
for x0, y0, x1, y1 in [(236, 558, 424, 724), (664, 656, 912, 790)]:
    sub = (gray[y0:y1, x0:x1] > 120).astype(np.uint8) * 255
    sub = cv2.dilate(sub, np.ones((5, 5), np.uint8))
    mask[y0:y1, x0:x1] = np.maximum(mask[y0:y1, x0:x1], sub)
clean = cv2.inpaint(img, mask, 9, cv2.INPAINT_TELEA)
# smooth the big filled areas so they read as clean gradients
for x0, y0, x1, y1 in [(55, 150, 720, 338), (84, 905, 518, 1112), (576, 905, 1012, 1118), (160, 1182, 820, 1258)]:
    clean[y0:y1, x0:x1] = cv2.GaussianBlur(clean[y0:y1, x0:x1], (0, 0), 6)
im = Image.fromarray(cv2.cvtColor(clean, cv2.COLOR_BGR2RGB))
d = ImageDraw.Draw(im)

def f(name, s):
    return ImageFont.truetype(F + name, s)

WHITE = (244, 246, 250)
BODY = (206, 211, 220)
SUB = (160, 166, 178)

# title and subtitle
tf = f("InterDisplay-Bold.otf", 64)
d.text((60, 158), "Přidej si Nexo", font=tf, fill=WHITE)
d.text((60, 224), "na plochu", font=tf, fill=WHITE)
d.text((60, 300), "10 sekund a otevírá se jako normální appka.", font=f("Inter-Regular.otf", 27), fill=SUB)

# menus
mf = f("Inter-Medium.otf", 16)
mb = f("Inter-SemiBold.otf", 16)
for y, t, b in [(563, "Nová karta", 0), (607, "Záložky", 0), (651, "Nainstalovat aplikaci", 1), (695, "Nastavení", 0)]:
    d.text((244, y), t, font=mb if b else mf, fill=WHITE if b else (222, 226, 234))
for y, t, b in [(665, "Kopírovat", 0), (711, "Přidat záložku", 0), (760, "Přidat na plochu", 1)]:
    d.text((672, y), t, font=mb if b else mf, fill=WHITE if b else (222, 226, 234))

d.text((886, 756), "+", font=f("Inter-Medium.otf", 26), fill=WHITE)
# steps with **bold** parts
reg, bold = f("Inter-Regular.otf", 23), f("Inter-Bold.otf", 23)

def rich(x, y, text, maxw):
    # words keep attached punctuation; a space is added only where the source has one
    segs = []
    carry = False
    for i, part in enumerate(re.split(r"\*\*", text)):
        for m in re.finditer(r"(\s*)(\S+)", part):
            segs.append((m.group(2), i % 2 == 1, bool(m.group(1)) or carry))
            carry = False
        if part.endswith(" "):
            carry = True
    cx, cy, lh = x, y, 30
    sp = d.textlength(" ", font=reg)
    for w, b, space in segs:
        fn = bold if b else reg
        ww = d.textlength(w, font=fn) if w != "KEBAB" else 10
        if space and cx > x:
            cx += sp
        if cx + ww > x + maxw and cx > x:
            cx, cy = x, cy + lh
        if w == "KEBAB":
            for k in range(3):
                d.ellipse([cx + 2, cy + 6 + k * 7, cx + 7, cy + 11 + k * 7], fill=WHITE)
        else:
            d.text((cx, cy), w, font=fn, fill=WHITE if b else BODY)
        cx += ww
    return cy + lh

def num(x, y, n):
    d.ellipse([x, y, x + 37, y + 37], fill=(240, 242, 246))
    fn = f("Inter-Bold.otf", 19)
    d.text((x + 18.5 - d.textlength(n, font=fn) / 2, y + 7), n, font=fn, fill=(20, 22, 28))

def steps(x, y0, items, maxw):
    y = y0
    for i, t in enumerate(items, 1):
        num(x, y, str(i))
        y = rich(x + 52, y + 4, t, maxw) + 22

steps(90, 917, ["Otevři odkaz v **Chrome**", "Ťukni na KEBAB vpravo nahoře",
                "Ťukni na **Nainstalovat aplikaci** (nebo **Přidat na plochu**), pak **Nainstalovat**"], 365)
steps(583, 917, ["Otevři odkaz v **Safari**", "Ťukni dole na tlačítko **Sdílet**",
                 "Ťukni na **Přidat na plochu**, pak **Přidat**"], 365)

# bottom line
bf, bb = f("Inter-Regular.otf", 24), f("Inter-Bold.otf", 24)
x = 167
for w, fn in [("Pak už jen ťukni na ikonu ", bf), ("Nexo", bb), (" na ploše.", bf)]:
    d.text((x, 1195), w, font=fn, fill=BODY if fn is bf else WHITE)
    x += d.textlength(w, font=fn)
d.text((167, 1225), "Zaregistruj se přes email a jsi uvnitř.", font=bf, fill=BODY)

im.save("/home/claude/install_cz.jpg", quality=93)
print("ok")
