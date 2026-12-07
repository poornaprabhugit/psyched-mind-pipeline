"""Shorts thumbnails (1080x1920) in the channel's hook-card style: full real frame + big YELLOW card with
BLACK text at the top (same look as the in-video hook card, just larger). The burned-in caption word is
inpainted out. Usage: python tools/shorts_thumbs.py <frames_dir> <out_dir>   (frames: sNN.png)"""
import sys, textwrap
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
Y, K = (255, 230, 0), (0, 0, 0)
CARD = {
 "01": "Guess: how often do you check your phone?", "02": "Paid $100 for 8 gym visits. Then?",
 "03": "1 sandwich filling vs 4: who ate more?", "04": "Skip chocolate for a week. Enjoy it more?",
 "05": "Busy mind: cake or fruit?", "06": "$102 to quit Facebook for 4 weeks",
 "07": "Promised prize vs no prize: who drew more?", "08": "Your phone at dinner: on the table?",
 "09": "Shopping hungry: do you buy more?", "10": "Email 3 times a day vs anytime",
 "11": "Spoon vs tongs: who took less?", "12": "Why talking about yourself feels so good",
 "13": "Movie star kiss: now, or in 3 days?", "14": "Color screen vs gray screen: 28 minutes",
}
src, out = sys.argv[1], sys.argv[2]
for k, text in CARD.items():
    a = cv2.imread(f"{src}/s{k}.png")
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); m = np.zeros(a.shape[:2], np.uint8)
    band = hsv[840:1100]
    yel = ((band[..., 0] > 18) & (band[..., 0] < 40) & (band[..., 1] > 120) & (band[..., 2] > 150)).astype(np.uint8) * 255
    m[840:1100] = cv2.dilate(yel, np.ones((9, 9), np.uint8), iterations=3)
    a = cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA)
    im = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    size = 104
    while True:
        f = ImageFont.truetype(FB, size)
        lines = textwrap.wrap(text, width=max(8, int(930 / (size * 0.62))))
        wmax = max(d.textlength(l, font=f) for l in lines)
        if wmax <= 930 and len(lines) <= 3: break
        size -= 4
    lh = int(size * 1.18); h = max(lh * len(lines) + 70, 390); w = 990   # always covers the old in-video card
    x0, y0 = 45, 120
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=28, fill=Y)
    for i, l in enumerate(lines):
        d.text((540, y0 + (h - lh * len(lines)) // 2 + i * lh + lh // 2), l, font=f, fill=K, anchor="mm")
    im.save(f"{out}/S{k}_thumb.jpg", quality=90)
print("ok")
