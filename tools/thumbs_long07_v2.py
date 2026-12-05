"""Long 07 thumbnail options v2 (5 Dec, user: old thumbs unclear).
Frames come from the final render (subtitles cropped off). Usage:
python3 tools/thumbs_long07_v2.py <frames_dir> <out_dir>
frames_dir holds hi_0.png, hi_6.png, hi_124.5.png (ffmpeg -ss T -frames:v 1)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
Y, W, R, K = (255, 230, 0), (255, 255, 255), (235, 30, 30), (0, 0, 0)
src, out = sys.argv[1], sys.argv[2]


def crop(name, cx, top=0, h=940, bright=1.0, contrast=1.15):
    im = Image.open(f"{src}/{name}").convert("RGB")
    w = int(h * 16 / 9)
    x0 = max(0, min(im.width - w, int(cx - w / 2)))
    im = im.crop((x0, top, x0 + w, top + h)).resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    return ImageEnhance.Brightness(im).enhance(bright)


def shade(im, side):
    # dark gradient behind the text side so it reads at phone size
    g = Image.new("L", (1280, 720))
    d = ImageDraw.Draw(g)
    for x in range(1280):
        t = x / 1279 if side == "right" else 1 - x / 1279
        d.line([(x, 0), (x, 720)], fill=int(200 * max(0, (t - 0.35) / 0.65)))
    return Image.composite(Image.new("RGB", im.size, K), im, g)


def text(d, xy, s, size, fill, anchor="ra"):
    f = ImageFont.truetype(FB, size)
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=9, stroke_fill=K)
    return d.textbbox(xy, s, font=f, anchor=anchor, stroke_width=9)


# 1 · DOPAMINE (struck) → HABIT · woman scrolling in bed
im = shade(crop("hi_124.5.png", cx=1180, top=60, h=880), "left")
d = ImageDraw.Draw(im)
bb = text(d, (60, 150), "DOPAMINE", 118, W, "la")
mid = (bb[1] + bb[3]) // 2 + 6
d.line([(bb[0] - 10, mid + 18), (bb[2] + 10, mid - 18)], fill=K, width=34)
d.line([(bb[0] - 10, mid + 18), (bb[2] + 10, mid - 18)], fill=R, width=22)
text(d, (60, 330), "IT'S", 100, Y, "la")
text(d, (60, 450), "HABIT", 170, Y, "la")
im.save(f"{out}/long07_thumb_v2_1_dopamine_habit.jpg", quality=92)

# 2 · NOT EVEN FUN ANYMORE · bored woman, phone in hand
im = shade(crop("hi_6.png", cx=1500, top=0, h=930), "left")
d = ImageDraw.Draw(im)
text(d, (55, 120), "NOT EVEN", 120, W, "la")
text(d, (55, 270), "FUN", 230, Y, "la")
text(d, (55, 520), "ANYMORE", 120, W, "la")
im.save(f"{out}/long07_thumb_v2_2_not_even_fun.jpg", quality=92)

# 3 · NOT DOPAMINE ANYMORE · night, face lit by phone
im = shade(crop("hi_0.png", cx=1250, top=0, h=860, bright=1.25), "right")
d = ImageDraw.Draw(im)
text(d, (1240, 130), "NOT", 150, W)
text(d, (1240, 300), "DOPAMINE", 128, Y)
text(d, (1240, 460), "ANYMORE", 128, W)
im.save(f"{out}/long07_thumb_v2_3_not_dopamine_anymore.jpg", quality=92)
