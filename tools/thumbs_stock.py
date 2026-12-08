"""Stock-photo thumbnails (user 8 Dec): real frame from the final video + left dark gradient + bold white/gold text."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; G = (255, 214, 10)
def T(d, xy, s, sz, col):
    d.text(xy, s, font=ImageFont.truetype(FB, sz), fill=col, anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
def make(src, out, box, lines, flip=False, bright=1.0):
    im = Image.open(src).convert("RGB")
    if flip: im = ImageOps.mirror(im)
    im = im.crop(box).resize((1280, 720), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(bright); im = ImageEnhance.Contrast(im).enhance(1.12)
    grad = Image.new("L", (1280, 720), 0); gd = ImageDraw.Draw(grad)
    for x in range(1280): gd.line((x, 0, x, 720), fill=int(235 * max(0, 1 - x / 760) ** 1.3))
    im.paste(Image.new("RGB", (1280, 720), (8, 8, 10)), mask=grad)
    d = ImageDraw.Draw(im)
    for (s, sz, col, y) in lines: T(d, (56, y), s, sz, col)
    im.save(out, quality=92)
k = sys.argv[1]; o = sys.argv[2]
W = (255, 255, 255); GR = (215, 215, 215)
make(f"{k}/tueA.png", f"{o}/tue08-detox-A3.jpg", (0, 0, 1564, 880), [("IT'S NOT", 116, W, 250), ("DOPAMINE", 132, G, 390), ("3 studies", 54, GR, 500)], flip=True)
make(f"{k}/tueB.png", f"{o}/tue08-detox-B3.jpg", (0, 0, 1564, 880), [("10 MIN", 140, G, 260), ("A DAY", 140, W, 410), ("the part that works", 50, GR, 520)], bright=0.9)
make(f"{k}/thuA.png", f"{o}/thu10-lastminute-A3.jpg", (0, 0, 1564, 880), [("NOT", 150, W, 270), ("LAZY.", 150, G, 430), ("11:58 PM", 56, GR, 545)])
make(f"{k}/thuB.png", f"{o}/thu10-lastminute-B3.jpg", (300, 0, 1864, 880), [("FEELS", 104, W, 230), ("GOOD…", 104, W, 345), ("FOR NOW", 96, G, 460)], flip=True, bright=0.92)
make(f"{k}/satA.png", f"{o}/sat12-staysup-A3.jpg", (0, 0, 1564, 880), [("TIRED.", 140, W, 270), ("STILL UP.", 130, G, 420), ("12:40 AM", 56, GR, 535)])
make(f"{k}/satB.png", f"{o}/sat12-staysup-B3.jpg", (498, 0, 1920, 800), [("JUST ONE", 92, W, 270), ("MORE", 150, G, 410)])
