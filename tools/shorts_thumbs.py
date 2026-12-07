"""Shorts thumbnails (1080x1920): frame from the render + big 2-line text, burned caption word blurred out.
Usage: python tools/shorts_thumbs.py <frames_dir> <out_dir>   (frames: sNN.png, 1080x1920)
Text spec per Short below (≤ 4 words per line, line 2 = the payoff word in yellow)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
Y, W, K = (255, 230, 0), (255, 255, 255), (0, 0, 0)
TXT = {
 "01": ("YOU CHECK IT", "85x A DAY"), "02": ("PAID TO", "WORK OUT"), "03": ("MORE CHOICE,", "MORE FOOD"),
 "04": ("SKIP IT", "ENJOY MORE"), "05": ("BUSY BRAIN", "= CAKE"), "06": ("NO FACEBOOK", "4 WEEKS"),
 "07": ("A PRIZE =", "LESS DRAWING"), "08": ("PHONE AT", "DINNER?"), "09": ("HUNGRY?", "YOU BUY MORE"),
 "10": ("EMAIL", "3x A DAY"), "11": ("TONGS", "vs SPOON"), "12": ("TALKING ABOUT", "YOURSELF"),
 "13": ("KISS NOW", "OR LATER?"), "14": ("GRAY SCREEN", "-28 MIN"),
}
src, out = sys.argv[1], sys.argv[2]

def fit(d, s, maxw, size):
    while size > 60:
        f = ImageFont.truetype(FB, size)
        if d.textbbox((0, 0), s, font=f, stroke_width=12)[2] <= maxw: return f
        size -= 6
    return ImageFont.truetype(FB, size)

for k, (l1, l2) in TXT.items():
    import cv2, numpy as np
    a = cv2.imread(f"{src}/s{k}.png")
    # remove the burned-in caption word (yellow text + black outline, centre band) by inpainting
    hsv = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); m = np.zeros(a.shape[:2], np.uint8)
    band = hsv[840:1100]
    yellow = ((band[..., 0] > 18) & (band[..., 0] < 40) & (band[..., 1] > 120) & (band[..., 2] > 150)).astype(np.uint8) * 255
    m[840:1100] = cv2.dilate(yellow, np.ones((9, 9), np.uint8), iterations=3)
    a = cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA)
    im = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))
    im = ImageEnhance.Contrast(im).enhance(1.12)
    # dark gradient behind the text area
    g = Image.new("L", im.size); gd = ImageDraw.Draw(g)
    for y in range(0, 1000): gd.line([(0, y), (1080, y)], fill=int(255 if y < 560 else 235 * (1 - (y - 560) / 440)))
    im = Image.composite(Image.new("RGB", im.size, K), im, g)
    d = ImageDraw.Draw(im)
    f1 = fit(d, l1, 1000, 150); f2 = fit(d, l2, 1000, 190)
    d.text((540, 300), l1, font=f1, fill=W, anchor="mm", stroke_width=12, stroke_fill=K)
    d.text((540, 300 + f1.size // 2 + f2.size // 2 + 40), l2, font=f2, fill=Y, anchor="mm", stroke_width=14, stroke_fill=K)
    im.save(f"{out}/S{k}_thumb.jpg", quality=90)
print("ok")
