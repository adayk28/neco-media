"""Reel: floorball coach chat chaos -> Nexo reveal. 1080x1920, 30 fps, 25 s, English.
Scenes 1-3 look like an organic screen recording with TikTok style captions; scene 4 switches to the clean Nexo brand look
and shows the real coach dashboard (rendered from the app's own code with a made up demo team)."""
from nexo_v3 import *
import os, math, random, subprocess, shutil, wave, glob
import numpy as np
from PIL import ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "ig", "reel-coach-chaos"); os.makedirs(OUT, exist_ok=True)
FR = "/tmp/reel3"; shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
SCROLL = sorted(glob.glob("/home/claude/demo-app/scroll/*.jpg"))
EMO = os.path.join(HERE, "emoji")
VW, VH, FPS, DUR = 1080, 1920, 30, 25.0
N = int(DUR * FPS)
fR = lambda s: font("Inter-Regular.otf", s)
fM = lambda s: font("Inter-Medium.otf", s)
fS = lambda s: font("Inter-SemiBold.otf", s)
fB = lambda s: font("Inter-Bold.otf", s)
fX = lambda s: font("InterDisplay-ExtraBold.otf", s)
R = random.Random(11)

clamp = lambda t: max(0.0, min(1.0, t))
def eout(t): t = clamp(t); return 1 - (1 - t) ** 3
def eio(t): t = clamp(t); return 3 * t * t - 2 * t * t * t
def ein(t): t = clamp(t); return t ** 3
def back(t, s=1.7): t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1
def spring(t): t = clamp(t); return 1 - math.exp(-6 * t) * math.cos(11 * t)

def emoji(name, size):
    return Image.open(os.path.join(EMO, name)).convert("RGBA").resize((size, size), Image.LANCZOS)

# ------------------------------------------------------------------ generic chat app (not any real brand)
CBG = (14, 17, 21); OTHER = (37, 42, 49); ME = (43, 95, 217)
NAMECOL = {"Tomáš": (240, 190, 90), "Kuba": (110, 180, 245), "Honza": (120, 215, 150), "Ondra": (215, 130, 230),
           "Marek": (245, 120, 120), "Petr": (120, 220, 215), "Vojta": (235, 160, 100), "Filip": (180, 170, 250),
           "Adam": (250, 210, 140), "Lukáš": (150, 230, 120)}

def bubble(text, who=None, me=False, time="18:02", big=None, read=False, scale=1.0):
    """RGBA bubble. who=None for own messages. big=emoji file for an emoji only bubble."""
    f, nf, tf = fR(46), fS(34), fR(24)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    if big:
        w, h = 210, 210 + (44 if who else 0)
    else:
        lines = wrap(tmp, text, f, 700)
        tw = max(tmp.textlength(l, font=f) for l in lines)
        w = int(max(tw + 120, (tmp.textlength(who, font=nf) + 60) if who else 0, 200))
        h = 60 * len(lines) + 56 + (46 if who else 0)
    pad = 24
    c = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad + 2, pad + 8, pad + w + 2, pad + h + 8], radius=30, fill=(0, 0, 0, 150))
    c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], radius=30, fill=(ME if me else OTHER) + (255,))
    y = pad + 16
    if who:
        d.text((pad + 28, y), who, font=nf, fill=NAMECOL.get(who, (200, 200, 200))); y += 46
    if big:
        c.alpha_composite(emoji(big, 150), (pad + 30, y + 4))
    else:
        for l in lines:
            d.text((pad + 28, y), l, font=f, fill=(244, 246, 248)); y += 60
    tcol = (205, 220, 255) if me else (150, 158, 168)
    tx = time + ("  ✓✓" if me and read else "")
    d.text((pad + w - 26 - d.textlength(tx, font=tf), pad + h - 38), tx, font=tf, fill=tcol)
    if scale != 1.0:
        c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
    return c

def pill_label(text, f=None, fill=(30, 36, 44), col=(160, 168, 178)):
    f = f or fS(30); tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(tmp.textlength(text, font=f)) + 50; h = int(f.size * 1.9)
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=fill + (255,))
    d.text((25, (h - f.size * 1.2) / 2), text, font=f, fill=col)
    return c

def chat_chrome(sub="Coach, Tomáš, Kuba, Honza +18", clock="18:02", typing=None, input_text="", badge=None):
    """Static chat app frame: status bar, header, input bar. Returns RGBA overlay and background."""
    bg = Image.new("RGB", (VW, VH), CBG)
    # faint doodle pattern so it reads as a chat background
    pat = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); pd = ImageDraw.Draw(pat); rr = random.Random(3)
    for _ in range(90):
        x, y, s = rr.randint(0, VW), rr.randint(0, VH), rr.randint(14, 30)
        k = rr.randint(0, 2)
        if k == 0: pd.ellipse([x, y, x + s, y + s], outline=(255, 255, 255, 9), width=3)
        elif k == 1: pd.line([x, y, x + s, y + s], fill=(255, 255, 255, 9), width=3)
        else: pd.rectangle([x, y, x + s, y + s], outline=(255, 255, 255, 8), width=3)
    bg = Image.alpha_composite(bg.convert("RGBA"), pat).convert("RGB")
    ov = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, VW, 300], fill=(22, 26, 32, 255))
    d.text((70, 44), clock, font=fS(40), fill=(240, 240, 240))
    d.rounded_rectangle([900, 52, 984, 88], radius=10, outline=(220, 220, 220), width=3); d.rectangle([906, 58, 940, 82], fill=(240, 90, 80))
    d.rectangle([986, 62, 992, 78], fill=(220, 220, 220))
    d.text((40, 160), "‹", font=fS(90), fill=(120, 170, 255))
    d.ellipse([110, 150, 222, 262], fill=(58, 68, 82)); d.text((134, 178), "FA", font=fB(44), fill=(230, 234, 240))
    d.text((250, 152), "Floorball A Team", font=fB(46), fill=(242, 244, 247))
    st = typing or sub
    d.text((250, 214), st, font=fM(32), fill=(110, 200, 140) if typing else (140, 148, 158))
    if badge:
        b = pill_label(badge, fB(30), fill=(235, 72, 72), col=(255, 255, 255)); ov.alpha_composite(b, (VW - b.width - 40, 182))
    d.rectangle([0, VH - 170, VW, VH], fill=(22, 26, 32, 255))
    d.rounded_rectangle([40, VH - 140, VW - 170, VH - 46], radius=47, fill=(38, 44, 52, 255))
    if input_text:
        f = fM(40); txt = input_text
        while d.textlength(txt, font=f) > VW - 290: txt = txt[1:]
        d.text((86, VH - 117), txt, font=f, fill=(240, 242, 245))
        d.rectangle([86 + d.textlength(txt, font=f) + 4, VH - 118, 89 + d.textlength(txt, font=f) + 4, VH - 70], fill=(120, 170, 255))
    else:
        d.text((86, VH - 117), "Message", font=fM(40), fill=(120, 128, 138))
    d.ellipse([VW - 140, VH - 145, VW - 40, VH - 45], fill=ME + (255,))
    d.polygon([(VW - 108, VH - 120), (VW - 64, VH - 95), (VW - 108, VH - 70), (VW - 100, VH - 95)], fill=(255, 255, 255))
    return bg, ov

def stack(img, items, t, bottom=VH - 190, top=300):
    """items: list of (t_appear, rgba, side) side in 'l','r','c'. Newest at the bottom, pushes older ones up."""
    vis = [it for it in items if t >= it[0]]
    if not vis:
        return
    newest = vis[-1]; e = eout((t - newest[0]) / 0.18)
    push = (1 - e) * (newest[1].height - 30)
    y = bottom + push
    for k, (ta, im, side) in enumerate(reversed(vis)):
        y -= im.height - 30
        if y + im.height < top - 40:
            break
        x = 6 if side == "l" else (VW - im.width - 6 if side == "r" else (VW - im.width) // 2)
        if k == 0 and e < 1:
            s = 0.85 + 0.15 * back((t - ta) / 0.22)
            im2 = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
            ox = 0 if side == "l" else im.width - im2.width
            if side == "c": ox = (im.width - im2.width) // 2
            img.alpha_composite(im2, (int(x + ox), int(y + (im.height - im2.height))))
        else:
            img.alpha_composite(im, (int(x), int(y)))

# ------------------------------------------------------------------ captions (organic TikTok style)
def caption(lines, size=58, box=True):
    """White rounded boxes with black text, one per line, centred. Returns RGBA."""
    f = fB(size); tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    ws = [int(tmp.textlength(l, font=f)) for l in lines]; lh = int(size * 1.42)
    W2 = max(ws) + 80; H2 = lh * len(lines) + 20
    c = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    for i, (l, w) in enumerate(zip(lines, ws)):
        x = (W2 - w) // 2; y = 10 + i * lh
        if box:
            d.rounded_rectangle([x - 26, y - 4, x + w + 26, y + lh - 2], radius=18, fill=(255, 255, 255, 255))
            d.text((x, y + (lh - size * 1.2) / 2), l, font=f, fill=(12, 12, 14))
        else:
            d.text((x, y), l, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0))
    return c

def put(img, im, cx, cy, scale=1.0, alpha=1.0, ang=0):
    if scale <= 0.01 or alpha <= 0.01:
        return
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if ang:
        im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * alpha)))
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def pop_in(t, t0, d=0.28):
    return back((t - t0) / d, 2.2) if t >= t0 else 0

def zoom(frame, z, cx=VW / 2, cy=VH / 2):
    if abs(z - 1) < 1e-3: return frame
    w, h = VW / z, VH / z
    cx = min(max(cx, w / 2), VW - w / 2); cy = min(max(cy, h / 2), VH - h / 2)
    return frame.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((VW, VH), Image.BILINEAR)

def shake(frame, amt, t):
    if amt < 0.5: return frame
    return ImageChops.offset(frame, int(math.sin(t * 83) * amt + math.sin(t * 31) * amt * .5), int(math.cos(t * 71) * amt * .7))

def flash(frame, a, col=(255, 255, 255)):
    return frame if a <= 0 else Image.blend(frame, Image.new("RGB", frame.size, col), min(1, a))

# ------------------------------------------------------------------ SCENE 1: the chaos (0 - 5 s)
S1_BG, _ = chat_chrome()
CAP1 = caption(["POV: you're trying to organize", "a floorball team in 2026"], 54)
s1_msgs = [(0.35, "Who's coming to training?", None)]
replies = [("Me", "Tomáš"), ("Can't today", "Kuba"), ("What time is it?", "Honza"), ("I might come", "Ondra"),
           ("Can someone send the location?", "Vojta"), ("Is there a match tomorrow?", "Petr"), ("Coach, I'm injured", "Marek")]
t0, gap = 1.0, 0.42
for txt, who in replies:
    s1_msgs.append((t0, txt, who)); t0 += gap; gap = max(0.2, gap * 0.86)
S1_ITEMS = []
for k, (ta, txt, who) in enumerate(s1_msgs):
    S1_ITEMS.append((ta, bubble(txt, who=who, me=who is None, time=f"18:{2 + k:02d}", read=False), "r" if who is None else "l"))
FLOOD_TXT = [("wait which training", "Filip"), ("me too", "Adam"), ("can I come late", "Lukáš"), ("is it outside??", "Kuba"),
             ("who has the balls", "Tomáš"), ("I'm sick", "Honza"), ("what time??", "Ondra"), ("?", "Petr"),
             ("can I bring my cousin", "Vojta"), ("same", "Filip"), (None, "Adam"), ("location pls", "Marek"),
             ("is it tomorrow?", "Lukáš"), ("I thought it was cancelled", "Kuba"), ("who's driving", "Honza"), (None, "Petr")]
FLOOD = []
tf = 3.55
for i, (txt, who) in enumerate(FLOOD_TXT):
    im = bubble(txt or "", who=who, big="thumbs_up_3d_default.png" if txt is None else None, time="18:1" + str(i % 10))
    FLOOD.append((tf, im, R.randint(-60, VW - im.width + 60), R.randint(330, 1560), R.uniform(-9, 9)))
    tf += 0.085
EXPLODE = emoji("exploding_head_3d.png", 300)

def scene1(t):
    typing = "Kuba is typing…" if 1.2 < t < 2.2 else ("12 people are typing…" if t >= 2.2 else None)
    n_new = 0 if t < 1.0 else min(99, int((t - 1.0) * 26))
    bg, ov = chat_chrome(typing=typing, badge=(f"{n_new}+" if n_new >= 99 else (str(n_new) if n_new else None)))
    img = bg.convert("RGBA"); img.alpha_composite(ov)
    stack(img, S1_ITEMS, t)
    for (ta, im, x, y, ang) in FLOOD:
        if t >= ta:
            put(img, im, x + im.width / 2, y + im.height / 2, scale=0.6 + 0.4 * back((t - ta) / 0.2, 2), ang=ang)
    if t > 4.15:
        p = pop_in(t, 4.15, 0.3)
        put(img, EXPLODE, VW - 210, VH - 420, scale=p, ang=8 * math.sin(t * 9))
    p = pop_in(t, 0.05, 0.3)
    put(img, CAP1, VW / 2, 470, scale=p)
    fr = img.convert("RGB")
    fr = zoom(fr, 1 + 0.12 * eio((t - 1.0) / 3.8), VW / 2, 1100)
    fr = shake(fr, 14 * clamp((t - 3.4) / 1.2), t)
    return fr

# ------------------------------------------------------------------ SCENE 2: make it worse (5 - 12 s)
CAP2 = caption(["And somehow, nobody knows", "who's actually coming."], 54)
def sticker(text, col=(255, 214, 64), tcol=(20, 20, 20), size=50, ang=-4):
    f = fX(size); tmp = ImageDraw.Draw(Image.new("L", (1, 1))); w = int(tmp.textlength(text, font=f)) + 60; h = int(size * 1.7)
    c = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([10, 14, w + 10, h + 14], radius=20, fill=(0, 0, 0, 120))
    d.rounded_rectangle([10, 10, w + 10, h + 10], radius=20, fill=col + (255,))
    d.text((40, 10 + (h - size * 1.2) / 2), text, font=f, fill=tcol)
    return c.rotate(ang, resample=Image.BICUBIC, expand=True)

def day(text):
    return pill_label(text, fS(30))

# cut A: left on read
A_BG, A_OV = chat_chrome(sub="Coach, Tomáš, Kuba, Honza +18", clock="17:15")
A_ITEMS = [(0, day("TODAY"), "c"), (0, bubble("Training tonight at 18:00. Who's coming?", me=True, time="17:12", read=True), "r")]
SEEN = pill_label("Seen by 14", fS(34), fill=(30, 36, 44), col=(185, 192, 202))
STK_A = sticker("14 seen. 0 replies.")
# cut B: three days later
B_BG, B_OV = chat_chrome(clock="20:41")
B_ITEMS = [(0, day("THURSDAY"), "c"), (0, bubble("Who's coming on Thursday?", me=True, time="09:30", read=True), "r"),
           (0.85, day("SUNDAY"), "c"), (1.0, bubble("yes I'm coming", who="Ondra", time="20:41"), "l")]
STK_B = sticker("3 days later...", col=(255, 255, 255), size=96, ang=-3)
# cut C: answer right above
C_BG, C_OV = chat_chrome(clock="16:58")
C_ITEMS = [(0, bubble("Training today 18:00, sports hall B", me=True, time="16:50", read=True), "r"),
           (0, bubble("ok", who="Tomáš", time="16:52"), "l"),
           (0.25, bubble("what time is training today?", who="Kuba", time="16:58"), "l")]
STK_C = sticker("it's literally right there", col=(255, 90, 90), tcol=(255, 255, 255), size=44, ang=3)
# cut D: attempt #4
D_BG, _ = chat_chrome(clock="17:31")
D_MSG = "WHO IS COMING? YES OR NO"
D_ITEMS = [(0.95, bubble(D_MSG, me=True, time="17:31", read=True), "r"),
           (1.25, bubble("maybe", who="Honza", time="17:31"), "l"),
           (1.45, bubble("", who="Filip", big="thumbs_up_3d_default.png", time="17:32"), "l"),
           (1.65, bubble("what was the question", who="Vojta", time="17:32"), "l")]
STK_D = sticker("attempt #4", col=(255, 255, 255), ang=5)
# cut E: the "attendance list"
def notes_card():
    w, h = 900, 1060
    c = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([24, 30, w + 24, h + 30], radius=40, fill=(0, 0, 0, 140))
    c = c.filter(ImageFilter.GaussianBlur(14)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([20, 20, w + 20, h + 20], radius=40, fill=(250, 246, 232, 255))
    d.rounded_rectangle([20, 20, w + 20, 150], radius=40, fill=(246, 214, 92, 255)); d.rectangle([20, 110, w + 20, 150], fill=(246, 214, 92, 255))
    d.text((70, 52), "who's coming tonight??", font=fB(50), fill=(40, 34, 20))
    rows = [("Tomáš", "yes (I think)", False), ("Kuba", "asked what time", False), ("Honza", "maybe", False),
            ("Ondra", "said yes... on Sunday", True), ("Marek", "injured?? since when", False), ("Filip", "sent a thumbs up", False),
            ("11 others", "seen", False)]
    y = 200
    for name, note, strike in rows:
        d.text((70, y), name, font=fB(46), fill=(40, 40, 44)); nw = d.textlength(name, font=fB(46))
        d.text((70 + nw + 24, y + 4), note, font=fM(40), fill=(110, 104, 96))
        if strike:
            d.line([(64, y + 30), (90 + nw + 24 + d.textlength(note, font=fM(40)), y + 30)], fill=(220, 60, 60), width=6)
        y += 112
    d.text((70, y + 20), "total: ???", font=fX(64), fill=(220, 60, 60))
    return c
NOTES = notes_card()
THINK = emoji("thinking_face_3d.png", 260)

def cut_bg(bg, ov):
    img = bg.convert("RGBA"); img.alpha_composite(ov); return img

def scene2(t):
    # t is 0..7 within scene 2
    if t < 1.45:      # A
        lt = t; img = cut_bg(A_BG, A_OV); stack(img, A_ITEMS, lt)
        y = VH - 190 - 30
        put(img, SEEN, VW - SEEN.width / 2 - 30, y + 20)
        if lt > 0.75: put(img, STK_A, VW - 420, 1440, scale=pop_in(lt, 0.75))
        fr = img.convert("RGB"); z = 1 + 0.45 * eout((lt - 0.35) / 0.3) if lt > 0.35 else 1
        fr = zoom(fr, z, VW - 360, VH - 420)
    elif t < 2.9:     # B
        lt = t - 1.45; img = cut_bg(B_BG, B_OV); stack(img, B_ITEMS, lt)
        if 0.3 < lt < 0.85:
            blk = Image.new("RGBA", (VW, VH), (8, 8, 10, 255)); put(blk, STK_B, VW / 2, VH / 2, scale=pop_in(lt, 0.3, 0.2)); img = blk
        fr = img.convert("RGB"); fr = zoom(fr, 1 + 0.25 * eout((lt - 1.0) / 0.3) if lt > 1.0 else 1, 300, VH - 300)
    elif t < 4.3:     # C
        lt = t - 2.9; img = cut_bg(C_BG, C_OV); stack(img, C_ITEMS, lt)
        if lt > 0.55:   # red marker circle around 18:00 in the coach message
            p = clamp((lt - 0.55) / 0.3)
            lay = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            bub = C_ITEMS[0][1]; by = VH - 190 - sum(im.height - 30 for _, im, _ in C_ITEMS)
            cx, cy = VW - bub.width + 24 + 28 + 330 + 70, by + 24 + 16 + 30
            d.arc([cx - 120, cy - 60, cx + 120, cy + 60], 200, 200 + 360 * p, fill=(255, 70, 70), width=10)
            img.alpha_composite(lay)
        if lt > 0.8: put(img, STK_C, VW / 2, 1020, scale=pop_in(lt, 0.8))
        fr = img.convert("RGB")
    elif t < 5.7:     # D
        lt = t - 4.3; n = int(len(D_MSG) * clamp((lt - 0.05) / 0.8))
        bg, ov = chat_chrome(clock="17:31", input_text=D_MSG[:n] if lt < 0.95 else "",
                             typing=("Honza is typing…" if 0.95 < lt < 1.25 else None))
        img = bg.convert("RGBA"); img.alpha_composite(ov); stack(img, D_ITEMS, lt)
        if lt > 0.2: put(img, STK_D, 250, 1000, scale=pop_in(lt, 0.2))
        fr = img.convert("RGB"); fr = shake(fr, 9 if 0.95 < lt < 1.2 else 0, t)
    else:             # E
        lt = t - 5.7; img = Image.new("RGBA", (VW, VH), (30, 30, 34, 255)); img.alpha_composite(cut_bg(C_BG, C_OV).point(lambda v: v // 3))
        put(img, NOTES, VW / 2, 1200 + (1 - eout(lt / 0.3)) * 500, ang=-3 + 2 * math.sin(lt * 2))
        if lt > 0.45: put(img, THINK, VW - 200, 1650, scale=pop_in(lt, 0.45), ang=12 * math.sin(lt * 6))
        fr = img.convert("RGB"); fr = zoom(fr, 1 + 0.08 * lt, VW / 2, 1100)
    img = fr.convert("RGBA"); put(img, CAP2, VW / 2, 460, scale=pop_in(t, 0.0, 0.3) if t < 0.3 else 1)
    fr = img.convert("RGB")
    # hard cut punch: tiny zoom bump at each cut
    for c0 in (1.45, 2.9, 4.3, 5.7):
        if c0 <= t < c0 + 0.12: fr = zoom(fr, 1.06 - 0.5 * (t - c0))
    return fr

def word(txt, f, col=SILVER):
    tmp = ImageDraw.Draw(Image.new("L", (1, 1))); w = int(tmp.textlength(txt, font=f)) + 20
    c = Image.new("RGBA", (w, int(f.size * 1.3)), (0, 0, 0, 0)); ImageDraw.Draw(c).text((10, 0), txt, font=f, fill=col + (255,)); return c
def grad_word(txt, f):
    c = word(txt, f, (255, 255, 255)); g = Image.new("RGBA", c.size)
    for y in range(c.height):
        col = lerp(SILVER, BLUE_L, y / c.height); ImageDraw.Draw(g).line([(0, y), (c.width, y)], fill=col + (255,))
    g.putalpha(c.split()[3]); return g

# ------------------------------------------------------------------ SCENE 3: the breaking point (12 - 16 s)
# The chaos gets calm: scattered bubbles glide into neat aligned rows, fade, and the line fades in word by word.
LINE3 = "There has to be a better way..."
S3_SRC = [im for _, im, _ in S1_ITEMS] + [im for _, im, _, _, _ in FLOOD]
S3_SRC = S3_SRC[:24]
rr3 = random.Random(5)
PILL_W, PILL_H = 300, 104
def calm_pill():
    c = Image.new("RGBA", (PILL_W, PILL_H), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, PILL_W - 1, PILL_H - 1], radius=28, fill=(30, 35, 46, 255), outline=(78, 92, 130, 255), width=2)
    d.ellipse([22, 30, 66, 74], fill=(74, 99, 184, 255))
    d.rounded_rectangle([84, 34, 250, 46], radius=6, fill=(150, 162, 190, 255)); d.rounded_rectangle([84, 58, 200, 68], radius=5, fill=(90, 100, 124, 255))
    return c
PILL = calm_pill()
S3 = []
for k, im in enumerate(S3_SRC):
    col, row = k % 3, k // 3
    tx, ty = VW / 2 + (col - 1) * 330, 470 + row * 132
    sx, sy = rr3.randint(80, VW - 80), rr3.randint(380, 1600)
    S3.append((im, sx, sy, rr3.uniform(-14, 14), tx, ty, row, col))
S3_BG = Image.new("RGB", (VW, VH), (11, 12, 15))
glow3 = Image.new("RGB", (VW, VH), (0, 0, 0)); ImageDraw.Draw(glow3).ellipse([-200, 1250, VW + 200, VH + 500], fill=(40, 62, 160))
glow3 = glow3.filter(ImageFilter.GaussianBlur(200))
f3 = fX(86)
W3 = []
for li, line in enumerate(["There has to be", "a better way..."]):
    tmp = ImageDraw.Draw(Image.new("L", (1, 1))); words = line.split(" ")
    total = tmp.textlength(line, font=f3); x = (VW - total) / 2
    for w_ in words:
        im = word(w_, f3, SILVER); W3.append((im, x - 10 + im.width / 2, 900 + li * 112)); x += tmp.textlength(w_ + " ", font=f3)
W3B = [(im.filter(ImageFilter.GaussianBlur(10)), x, y) for im, x, y in W3]

def scene3(t, last2):
    img = S3_BG.copy()
    img = Image.blend(img, ImageChops.add(img, glow3), clamp((t - 2.6) / 1.4) * 0.9)
    img = img.convert("RGBA")
    if t < 0.35:   # soft hand off from the last chaos shot
        img = Image.blend(last2.convert("RGBA"), img, eio(t / 0.35))
    for k, (im, sx, sy, ang, tx, ty, row, col) in enumerate(S3):
        p = eio((t - 0.15 - k * 0.025) / 1.15)
        x, y = sx + (tx - sx) * p, sy + (ty - sy) * p
        fade = clamp((t - 1.75 - abs(row - 3.5) * 0.05) / 0.45)
        if fade >= 1:
            continue
        sc = (0.62 + (PILL_W / max(im.width, 1) - 0.62) * p) if p < 1 else PILL_W / im.width
        put(img, im, x, y, scale=0.62 * (1 - p) + (PILL_W / im.width) * p * 0.98, alpha=(1 - clamp((p - 0.55) / 0.35)) * (1 - fade), ang=ang * (1 - p))
        put(img, PILL, x, y - fade * 40, alpha=clamp((p - 0.55) / 0.35) * (1 - fade), scale=1 - 0.04 * fade)
    for k, ((im, x, y), (imb, _, _)) in enumerate(zip(W3, W3B)):
        q = eio((t - 2.0 - k * 0.11) / 0.6)
        if q <= 0:
            continue
        put(img, imb, x, y + (1 - q) * 34, alpha=(1 - q) * 0.8)
        put(img, im, x, y + (1 - q) * 34, alpha=q)
    fr = img.convert("RGB")
    return zoom(fr, 1 + 0.025 * eio(t / 4.0))

# ------------------------------------------------------------------ SCENE 4: Nexo (16 - 22 s) and the final frame (22 - 25 s)
BG4 = background(212, (600, 800, 1150)).resize((VW, VH), Image.LANCZOS)
blu = Image.new("RGB", (VW, VH), (0, 0, 0)); ImageDraw.Draw(blu).ellipse([-200, 600, VW + 200, VH + 300], fill=(50, 80, 200))
BG4 = ImageChops.add(BG4, blu.filter(ImageFilter.GaussianBlur(220)).point(lambda v: int(v * 0.5)))
SCR = [Image.open(p).convert("RGB") for p in SCROLL]
PW = 600; BEZ = int(PW * 0.035); PHH = int(1688 * PW / 780)
def phone_frame(screen, width=PW):
    h = int(screen.height * width / screen.width); s = screen.resize((width, h), Image.LANCZOS)
    rs = int(width * 0.13); bez = int(width * 0.035); W2, H2 = width + 2 * bez, h + 2 * bez
    ph = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); d = ImageDraw.Draw(ph)
    d.rounded_rectangle([0, 0, W2 - 1, H2 - 1], radius=rs + bez, fill=(34, 37, 44, 255))
    d.rounded_rectangle([0, 0, W2 - 1, H2 - 1], radius=rs + bez, outline=(170, 178, 192, 255), width=3)
    mask = Image.new("L", (width, h), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, width - 1, h - 1], radius=rs, fill=255)
    ph.paste(s, (bez, bez), mask)
    iw, ih = int(width * 0.27), int(width * 0.075)
    d.rounded_rectangle([W2 / 2 - iw / 2, bez + int(width * 0.025), W2 / 2 + iw / 2, bez + int(width * 0.025) + ih], radius=ih // 2, fill=(0, 0, 0, 255))
    return ph
PH_CACHE = {}
def phone_at(idx, width=PW):
    k = (idx, width)
    if k not in PH_CACHE: PH_CACHE[k] = phone_frame(SCR[idx], width)
    return PH_CACHE[k]
GLOW = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
ImageDraw.Draw(GLOW).rounded_rectangle([VW / 2 - 300, 520, VW / 2 + 300, 1860], radius=90, fill=(70, 100, 230, 150))
GLOW = GLOW.filter(ImageFilter.GaussianBlur(80))

def word(txt, f, col=SILVER):
    tmp = ImageDraw.Draw(Image.new("L", (1, 1))); w = int(tmp.textlength(txt, font=f)) + 20
    c = Image.new("RGBA", (w, int(f.size * 1.3)), (0, 0, 0, 0)); ImageDraw.Draw(c).text((10, 0), txt, font=f, fill=col + (255,)); return c
def grad_word(txt, f):
    c = word(txt, f, (255, 255, 255)); g = Image.new("RGBA", c.size)
    for y in range(c.height):
        col = lerp(SILVER, BLUE_L, y / c.height); ImageDraw.Draw(g).line([(0, y), (c.width, y)], fill=col + (255,))
    g.putalpha(c.split()[3]); return g
MEET = word("Meet Nexo.", fX(120)); TAG = grad_word("Less chaos. More game.", fX(76))

def callout_img(big, small):
    f1, f2 = fX(40), fM(30); tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = int(max(tmp.textlength(big, font=f1), tmp.textlength(small, font=f2))) + 120; h = 140
    c = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([24, 30, w + 24, h + 30], radius=36, fill=(0, 0, 0, 160)); c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([20, 20, w + 20, h + 20], radius=36, fill=(28, 32, 44, 235), outline=(150, 170, 235, 255), width=3)
    d.ellipse([44, 62, 100, 118], fill=BLUE + (255,)); d.line([(58, 90), (68, 100), (88, 78)], fill=(255, 255, 255), width=7)
    d.text((120, 40), big, font=f1, fill=SILVER); d.text((120, 96), small, font=f2, fill=(180, 190, 215))
    return c
_c1 = callout_img("Who did it. Who missed.", "Completion for every player")
_c2 = callout_img("The whole week, one view", "Every player, every day")
_c3 = callout_img("Plans and messages, one place", "Next team sessions + notes")
CALL = [(17.05, _c1, 24 + _c1.width / 2, 1000, -3),
        (18.75, _c2, VW - 24 - _c2.width / 2, 1230, 3),
        (20.15, _c3, 24 + _c3.width / 2, 1470, -2)]
# scroll keyframes (seconds -> scroll index)
SC_KEYS = [(16.0, 0), (17.6, 0), (18.4, 70), (19.7, 70), (20.4, 116), (22.0, 116)]
def scroll_idx(t):
    for (a, ia), (b, ib) in zip(SC_KEYS, SC_KEYS[1:]):
        if a <= t <= b: return int(round(ia + (ib - ia) * eio((t - a) / (b - a))))
    return SC_KEYS[-1][1]

def scene4(t):
    lt = t - 16.0
    img = BG4.copy().convert("RGBA"); img.alpha_composite(GLOW)
    q = clamp(lt / 0.7); e = back(q, 1.3)
    ph = phone_at(scroll_idx(t))
    put(img, ph, VW / 2, 520 + ph.height / 2 + (1 - e) * 1400, ang=-4 * (1 - eout(q)))
    put(img, MEET, VW / 2, 200, scale=1.6 - 0.6 * back((lt - 0.15) / 0.35, 1.5) if lt > 0.15 else 0)
    if lt > 0.55: put(img, TAG, VW / 2, 340, alpha=clamp((lt - 0.55) / 0.3), scale=0.9 + 0.1 * eout((lt - 0.55) / 0.3))
    for (ta, im, x, y, ang) in CALL:
        if t > ta:
            out = clamp((t - (ta + 1.55)) / 0.25) if ta < 20 else 0
            put(img, im, x, y, scale=spring((t - ta) / 0.5) * (1 - out), ang=ang)
    fr = img.convert("RGB")
    if lt < 0.35:
        fr = flash(fr, 1 - eout(lt / 0.35))
    return fr

def final(t):
    lt = t - 22.0
    img = BG4.copy().convert("RGBA")
    # logo: Stride mark + wordmark
    lay = Image.new("RGBA", (VW, VH), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    stride(d, VW / 2 - 300, 170, 170); d.text((VW / 2 - 110, 178), "nexo.", font=fX(132), fill=SILVER)
    put(img, lay, VW / 2, VH / 2, alpha=clamp(lt / 0.35), scale=0.94 + 0.06 * eout(lt / 0.4))
    ph = phone_at(0, 430)
    img.alpha_composite(GLOW.resize((VW, VH)).crop((0, 0, VW, VH)), (0, -60))
    put(img, ph, VW / 2, 470 + ph.height / 2 + (1 - eout(lt / 0.5)) * 200, alpha=clamp(lt / 0.3))
    l1 = word("Built for teams.", fX(78)); l2 = grad_word("Made for coaches.", fX(78))
    put(img, l1, VW / 2, 1490, alpha=clamp((lt - 0.25) / 0.3)); put(img, l2, VW / 2, 1590, alpha=clamp((lt - 0.45) / 0.3))
    if lt > 0.9:
        cta = pill_label("Follow us as we build Nexo", fB(40), fill=(236, 239, 243), col=(18, 20, 24))
        put(img, cta, VW / 2, 1745, scale=spring((lt - 0.9) / 0.5) * (1 + 0.03 * math.sin(lt * 6)))
    fr = img.convert("RGB")
    if lt < 0.25: fr = flash(fr, 0.6 * (1 - lt / 0.25))
    return fr

# ------------------------------------------------------------------ render
last2 = None
for fi in range(N):
    t = fi / FPS
    if t < 5.0:
        fr = scene1(t)
    elif t < 12.0:
        fr = scene2(t - 5.0); last2 = fr
    elif t < 16.0:
        fr = scene3(t - 12.0, last2)
    elif t < 22.0:
        fr = scene4(t)
    else:
        fr = final(t)
    if 4.93 <= t < 5.0: fr = flash(fr, (t - 4.93) / 0.07 * 0.7)
    fr.save(f"{FR}/{fi:04d}.jpg", quality=90)

# ------------------------------------------------------------------ sound effects (synthesised, no licensed audio)
SR = 44100; track = np.zeros(int(SR * DUR) + SR, dtype=np.float32)
def env(n, a=0.004, r=None):
    e = np.ones(n, np.float32); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    if r: e *= np.exp(-np.arange(n) / (r * SR))
    return e
def tone(f0, f1, dur, r=0.05, vol=0.4, kind="sine"):
    n = int(dur * SR); f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    w = np.sin(ph) if kind == "sine" else np.sign(np.sin(ph)) * 0.5
    return (w * env(n, r=r) * vol).astype(np.float32)
def noise(dur, vol=0.3, r=None, lp=1):
    n = int(dur * SR); x = np.random.default_rng(int(dur * 1000)).normal(0, 1, n).astype(np.float32)
    if lp > 1: x = np.convolve(x, np.ones(lp) / lp, mode="same")
    return x * env(n, r=r) * vol
def at(t, s):
    i = int(t * SR); track[i:i + len(s)] += s[:len(track) - i]
pop = tone(820, 520, 0.07, r=0.02, vol=0.35)
ding = np.concatenate([tone(1320, 1320, 0.09, r=0.05, vol=0.22), tone(1760, 1760, 0.16, r=0.07, vol=0.22)])
def whoosh(dur=0.45, vol=0.35):
    n = int(dur * SR); x = noise(dur, 1.0, lp=6); shape = np.sin(np.linspace(0, np.pi, n)) ** 2
    return (x * shape * vol).astype(np.float32)
def cricket(dur=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR; c = np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 28 * tt) > 0.3)
    gate = ((tt % 0.33) < 0.14).astype(np.float32); return (c * gate * 0.07).astype(np.float32)
click = noise(0.012, 0.25, r=0.004)
riser = (noise(0.9, 1, lp=3) * np.linspace(0, 0.18, int(0.9 * SR))).astype(np.float32)
chime = np.zeros(int(1.6 * SR), np.float32)
for k, fq in enumerate([523.3, 659.3, 784.0, 1046.5]):
    s_ = tone(fq, fq, 1.2, r=0.35, vol=0.16); i_ = int(k * 0.07 * SR); chime[i_:i_ + len(s_)] += s_
boom = tone(70, 45, 0.7, r=0.25, vol=0.7)

for ta, _, _ in S1_ITEMS: at(ta, pop if ta > 0.5 else ding)
for (ta, *_r) in FLOOD: at(ta, pop * 0.7)
for k in range(12): at(1.1 + k * 0.29, ding * 0.5)
at(4.15, boom * 0.6)
at(5.0, whoosh(0.25, 0.3)); at(5.4, whoosh(0.3, 0.3)); at(5.6, cricket(0.85))
at(6.45, whoosh(0.2, 0.3)); at(6.8, boom * 0.4); at(7.45, pop)
at(7.9, whoosh(0.2, 0.3)); at(8.15, pop); at(8.5, tone(500, 300, 0.25, r=0.1, vol=0.3, kind="sq"))
at(9.3, whoosh(0.2, 0.3))
for k in range(24): at(9.35 + k * 0.034, click)
at(10.25, pop); at(10.55, pop); at(10.75, pop); at(10.95, pop)
at(10.7, whoosh(0.25, 0.3)); at(11.2, tone(300, 200, 0.4, r=0.2, vol=0.25))
at(12.0, whoosh(1.2, 0.18))
pad = np.zeros(int(2.6 * SR), np.float32)
for fq in (220.0, 277.2, 329.6):
    tn = tone(fq, fq, 2.6, vol=0.05); pad += tn * np.sin(np.linspace(0, np.pi, len(tn))) ** 2
at(13.6, pad)
at(15.1, riser)
at(16.0, whoosh(0.5, 0.45)); at(16.0, chime)
for ta, *_r in CALL: at(ta, ding * 0.7)
at(16.15, boom * 0.5)
at(22.0, whoosh(0.4, 0.3)); at(22.9, chime * 0.8)
track = np.clip(track, -1, 1)
wav = "/tmp/reel3.wav"
with wave.open(wav, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((track[:int(SR * DUR)] * 32767).astype(np.int16).tobytes())

out = os.path.join(OUT, "reel.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", wav,
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                "-c:a", "aac", "-b:a", "160k", "-shortest", out], check=True)
keys = [int(s * FPS) for s in (0.6, 2.4, 4.5, 5.9, 6.9, 8.5, 10.4, 11.5, 14.5, 16.8, 18.9, 20.8, 23.5)]
sheet = Image.new("RGB", (216 * 7 + 12, 384 * 2 + 6), (255, 255, 255))
for k, fi in enumerate(keys):
    sheet.paste(Image.open(f"{FR}/{fi:04d}.jpg").resize((216, 384)), ((k % 7) * 218, (k // 7) * 390))
sheet.save("/home/claude/reel3_frames.jpg", quality=85)
print(out, os.path.getsize(out))
