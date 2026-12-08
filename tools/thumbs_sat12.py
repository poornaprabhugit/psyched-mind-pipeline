"""Sat 12 Dec long video thumbnails (A/B). Frames from the final render, subtitles cropped off.
Usage: python3 tools/thumbs_sat12.py <frames_dir with hi_1.png, hi_166.png> <out_dir>"""
import sys
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
import importlib.util
from PIL import ImageDraw
spec = importlib.util.spec_from_file_location("t", "tools/thumbs_long07_v2.py")
src, out = sys.argv[1], sys.argv[2]
# reuse helpers without running long07's own output section
code = open("tools/thumbs_long07_v2.py").read().split("# 1 ·")[0]
g = {"__name__": "helpers"}; exec(code, g)
crop, shade, text, Y, W, g_FB = g["crop"], g["shade"], g["text"], g["Y"], g["W"], g["FB"]

# A · TIRED. STILL UP. · face lit by phone in the dark (man on the right)
im = shade(crop("hi_1.png", cx=880, top=0, h=940, bright=1.35), "left")
d = ImageDraw.Draw(im)
text(d, (60, 170), "TIRED.", 140, W, "la")
text(d, (60, 350), "STILL UP.", 124, Y, "la")
im.save(f"{out}/sat12-staysup-A.jpg", quality=92)

# B · JUST ONE MORE · glowing TV in a dark room; one line across the top, above the TV
from PIL import Image, ImageFont
im = crop("hi_166.png", cx=1520, top=0, h=940)
g = Image.new("L", (1280, 720)); gd = ImageDraw.Draw(g)
for y in range(260):
    gd.line([(0, y), (1280, y)], fill=int(190 * (1 - y / 260)))
im = Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, g)
d = ImageDraw.Draw(im)
f = ImageFont.truetype(g_FB, 128)
w1 = d.textlength("JUST ONE ", font=f); w2 = d.textlength("MORE", font=f)
x = (1280 - w1 - w2) / 2
text(d, (x, 40), "JUST ONE ", 128, W, "la")
text(d, (x + w1, 40), "MORE", 128, Y, "la")
im.save(f"{out}/sat12-staysup-B.jpg", quality=92)
