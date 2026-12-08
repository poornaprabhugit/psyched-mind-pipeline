import math, sys
sys.path.insert(0, "/home/claude/psyched-mind-pipeline/tools")
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
G = (255, 214, 10); W, H = 1280, 720; BG = (10, 10, 12)
def base():
    im = Image.new("RGB", (W, H), BG)
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse((700, 40, 1260, 680), fill=70)
    im.paste(Image.new("RGB", (W, H), (60, 48, 8)), mask=glow.filter(ImageFilter.GaussianBlur(120))); return im
def T(d, xy, s, sz, col=G, anchor="lm"):
    d.text(xy, s, font=ImageFont.truetype(FB, sz), fill=col, anchor=anchor, stroke_width=3, stroke_fill=(0, 0, 0))
def clock(d, cx, cy, r, h, m):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(240, 240, 240), width=10)
    for k in range(12):
        a = math.radians(k * 30); d.line((cx + (r - 34) * math.sin(a), cy - (r - 34) * math.cos(a), cx + (r - 12) * math.sin(a), cy - (r - 12) * math.cos(a)), fill=(150, 150, 160), width=6)
    ah = math.radians((h % 12 + m / 60) * 30); am = math.radians(m * 6)
    d.line((cx, cy, cx + r * .5 * math.sin(ah), cy - r * .5 * math.cos(ah)), fill=(240, 240, 240), width=16)
    d.line((cx, cy, cx + r * .8 * math.sin(am), cy - r * .8 * math.cos(am)), fill=G, width=10)
    d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=G)
def phone(d, cx, cy, w=200, h=380):
    d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), 32, fill=(30, 30, 34), outline=(90, 90, 96), width=5)
    d.rounded_rectangle((cx - w // 2 + 14, cy - h // 2 + 36, cx + w // 2 - 14, cy + h // 2 - 36), 16, fill=(60, 54, 20))
out = sys.argv[1]
# Thu A
im = base(); d = ImageDraw.Draw(im); clock(d, 970, 360, 230, 11, 58)
T(d, (60, 300), "NOT", 150, (255, 255, 255)); T(d, (60, 460), "LAZY.", 150); T(d, (64, 580), "11:58 PM", 56, (200, 200, 200)); im.save(f"{out}/thu10-lastminute-A2.jpg", quality=92)
# Thu B
im = base(); d = ImageDraw.Draw(im)
pts = [(860 + i * 6, 470 - 260 * math.sin(i / 50 * math.pi * 0.85) if i <= 50 else 470 - 260 * math.sin(0.85 * math.pi) + (i - 50) * 14) for i in range(66)]
d.line(pts, fill=G, width=14, joint="curve"); d.line((860, 600, 1260, 600), fill=(70, 70, 80), width=4)
T(d, (1060, 650), "mood", 40, (200, 200, 200), "mm")
T(d, (60, 280), "FEELS GOOD…", 90, (255, 255, 255)); T(d, (60, 430), "FOR NOW", 120); im.save(f"{out}/thu10-lastminute-B2.jpg", quality=92)
# Sat A
im = base(); d = ImageDraw.Draw(im)
d.ellipse((1020, 70, 1180, 230), fill=G); d.ellipse((1080, 50, 1240, 210), fill=im.getpixel((1160, 40)))
phone(d, 960, 430)
for k, (x, y) in enumerate(((820, 120), (900, 260), (1200, 330), (760, 300))): d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(230, 230, 230))
T(d, (60, 280), "TIRED.", 140, (255, 255, 255)); T(d, (60, 440), "STILL UP.", 140); T(d, (64, 560), "12:40 AM", 56, (200, 200, 200)); im.save(f"{out}/sat12-staysup-A2.jpg", quality=92)
# Sat B
im = base(); d = ImageDraw.Draw(im); cx, cy = 1010, 360
d.rounded_rectangle((cx - 190, cy - 125, cx + 190, cy + 125), 24, outline=(240, 240, 240), width=6)
d.polygon([(cx - 45, cy - 70), (cx - 45, cy + 70), (cx + 70, cy)], fill=G)
d.arc((cx - 240, cy - 240, cx + 240, cy + 240), -90, 200, fill=G, width=18)
T(d, (cx - 20, cy + 300), "next episode in 5…", 36, (200, 200, 200), "mm")
T(d, (60, 280), "JUST ONE", 104, (255, 255, 255)); T(d, (60, 430), "MORE", 150); im.save(f"{out}/sat12-staysup-B2.jpg", quality=92)
