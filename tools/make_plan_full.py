"""Build shots/plan_full.jpg: the real Plan screen with a fuller example week.
Only re-uses the app's own session card; every session type shown exists in the app."""
from PIL import Image, ImageDraw, ImageFont
import os
HERE = os.path.dirname(os.path.abspath(__file__))
F = "/usr/share/fonts/opentype/inter/"
im = Image.open(os.path.join(HERE, "shots", "plan.jpg")).convert("RGB").resize((780, 1688), Image.LANCZOS)
orig = im.copy()
d = ImageDraw.Draw(im)
ROW_BG = (43, 46, 55)
CARD_BG = (42, 46, 49)
tf = ImageFont.truetype(F + "Inter-Bold.otf", 25)
sf = ImageFont.truetype(F + "Inter-Medium.otf", 23)

# session card template from Thursday, text removed
tpl = im.crop((166, 960, 718, 1074)).copy()
td = ImageDraw.Draw(tpl)
td.rectangle([22, 10, 540, 104], fill=CARD_BG)

def card(title, sub, accent):
    c = tpl.copy(); cd = ImageDraw.Draw(c)
    if accent:  # recolour the left accent bar
        px = c.load()
        for x in range(0, 16):
            for y in range(c.height):
                r, g, b = px[x, y]
                if r > 120 and r > b + 40:
                    k = (r - 43) / (231 - 43)
                    px[x, y] = tuple(int(43 + (accent[i] - 43) * k) for i in range(3))
    cd.text((30, 22), title, font=tf, fill=(240, 243, 247))
    cd.text((30, 60), sub, font=sf, fill=(150, 155, 162))
    return c

ORANGE, BLUE, GREEN, PURPLE = None, (122, 148, 232), (110, 200, 150), (190, 140, 240)
rows = {  # day row top y at 2x
    466: ("Gym workout", "Legs and core · 60 min", BLUE),
    624: ("Floorball", "Team practice · 90 min", ORANGE),
    782: ("Outside workout", "Running · 40 min", GREEN),
    1162: ("Mobility", "Stretching · 20 min", PURPLE),
    1320: ("Floorball", "Match · 60 min", ORANGE),
}
for top, (t, s, a) in rows.items():
    patch = orig.crop((430, top + 10, 724, top + 150)).resize((584, 140), Image.LANCZOS)
    im.paste(patch, (146, top + 10))
    c = card(t, s, a)
    m = Image.new("L", c.size, 0); ImageDraw.Draw(m).rounded_rectangle([2, 2, c.width - 3, c.height - 3], radius=24, fill=255)
    im.paste(c, (166, top + 22), m)

# header chips
for x0, x1, text in [(38, 196, "6 sessions"), (206, 330, "2 done")]:
    pass
bg = orig.crop((345, 374, 465, 448)).resize((436, 74), Image.LANCZOS)
from PIL import ImageFilter
fm = Image.new("L", bg.size, 0); ImageDraw.Draw(fm).rectangle([14, 10, bg.width - 14, bg.height - 10], fill=255)
im.paste(bg, (30, 374), fm.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
cf = ImageFont.truetype(F + "Inter-Bold.otf", 25)
x = 38
for text in ["6 sessions", "2 done"]:
    w = d.textlength(text, font=cf) + 40
    d.rounded_rectangle([x, 384, x + w, 438], radius=27, fill=(30, 34, 46), outline=(70, 78, 100), width=2)
    d.text((x + 20, 396), text, font=cf, fill=(240, 244, 250))
    x += w + 14
im.save(os.path.join(HERE, "shots", "plan_full.jpg"), quality=95)
