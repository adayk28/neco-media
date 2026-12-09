"""Instagram story (1080x1920) summarising the Push day carousel, with room at the bottom for the link sticker."""
from nexo_v3 import *
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "push-day"); os.makedirs(OUT, exist_ok=True)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fB = lambda s: font("InterDisplay-Bold.otf", s)
fX = lambda s: font("InterDisplay-ExtraBold.otf", s)
SW, SH2 = 1080, 1920
EX = [("Bench press", "4 × 8"), ("Dips", "3 × 10"), ("Cable fly", "3 × 12"),
      ("Tricep pushdown", "3 × 12"), ("Incline dumbbell press", "3 × 10"), ("Single arm tricep pushdown", "3 × 12")]

img = background(141, (520, 900, 1200)).resize((SW, SH2), Image.LANCZOS)
d = ImageDraw.Draw(img)

# header (safe zone: keep 220px free at the top for Instagram's own bar)
d.rounded_rectangle([M, 230, M + 252, 290], radius=30, fill=(37, 49, 96), outline=BLUE_L, width=2)
d.text((M + 28, 241), "Trénink týdne", font=fS(30), fill=SILVER)
d.text((M, 320), "PUSH DAY", font=fX(150), fill=SILVER)
grad_text(img, (M, 480), "by Nexo", fX(96), SILVER, BLUE_L)
d = ImageDraw.Draw(img)
d.text((M, 612), "6 cviků · zhruba 60 min · hrudník a triceps", font=fM(34), fill=BODY)

# the whole workout in one card
y0 = 700
img = glass(img, (M, y0, SW - M, y0 + 6 * 110 + 40), radius=36, alpha=20, edge=110)
d = ImageDraw.Draw(img)
y = y0 + 30
for k, (n, sr) in enumerate(EX):
    if k:
        d.line([(M + 30, y - 8), (SW - M - 30, y - 8)], fill=(60, 64, 78), width=2)
    d.text((M + 34, y + 14), f"0{k+1}", font=fX(44), fill=BLUE_L)
    d.text((M + 130, y + 20), n, font=fS(38 if len(n) < 22 else 33), fill=SILVER)
    tw = d.textlength(sr, font=fX(44))
    d.text((SW - M - 34 - tw, y + 14), sr, font=fX(44), fill=SILVER)
    y += 110

# call to action, pointing at the sticker area
cy = y0 + 6 * 110 + 110
d.text((M, cy), "Přidej si ho do Nexa", font=fB(58), fill=SILVER)
d.text((M, cy + 76), "jedním klepnutím na odkaz 👇".replace(" 👇", ""), font=fM(38), fill=BODY)
# arrow down
ax, ay = SW // 2, cy + 170
d.line([(ax, ay), (ax, ay + 90)], fill=BLUE_L, width=6)
d.polygon([(ax - 22, ay + 80), (ax + 22, ay + 80), (ax, ay + 112)], fill=BLUE_L)
# leave about y 1660-1780 empty for the link sticker; small brand line at the very bottom
d.text((M, SH2 - 110), "Train with Nexo", font=fS(30), fill=(150, 156, 170))
img.save(f"{OUT}/story.jpg", quality=92)
