"""Code-drawn 9:16 clips for the 2026-12-19 Shorts (Pixabay has no gift-card or brain-scan footage).
Drawings sit in the lower part of the frame (y 1100–1700) so the hook card (top), the number card (h·0.20)
and the word-pop captions (center) stay clear. Usage: python tools/shorts_scenes_1219.py <outdir>"""
import math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import F, ease, ease_io, back, clamp, mix, GOLD, WHITE, GREY, DIM
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS = 1080, 1920, 30
BG = (17, 17, 20)


def fade(c, a): return mix(c, BG, clamp(a))


def txt(d, xy, s, sz, col, b=True, anchor="mm"): d.text(xy, s, font=F(sz, b), fill=col, anchor=anchor)


def card(d, cx, cy, w, h, col, label, sub, a, tilt=0):
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 28, fill=fade(col, a))
    d.rounded_rectangle((cx - w / 2 + 30, cy - h / 2 + 40, cx - w / 2 + 120, cy - h / 2 + 100), 10, fill=fade((200, 170, 60) if col != GOLD else (150, 115, 0), a))
    txt(d, (cx, cy + 10), label, 46, fade((20, 20, 24), a)); txt(d, (cx, cy + 70), sub, 32, fade((60, 60, 66), a), b=False)


def t02(t, d):
    a1 = ease((t - 0.1) / 0.5); a2 = ease((t - 0.9) / 0.5)
    card(d, 540, 1200 + 60 * (1 - a1), 640, 260, GOLD, "FAVORITE STORE", "gift card · one store", a1)
    card(d, 540, 1500 + 60 * (1 - a2), 640, 260, WHITE, "WORKS ANYWHERE", "gift card · any store", a2)
    q = ease((t - 1.8) / 0.4)
    txt(d, (540, 1730), "which would you buy?", 56, fade(GOLD, q))


def t05(t, d):
    a1 = ease((t - 0.1) / 0.5)
    card(d, 330, 1350, 420, 260, GOLD, "GIFT CARD", "from a friend", a1)
    a2 = ease((t - 0.6) / 0.5)
    d.rounded_rectangle((540, 1240, 960, 1460), 16, fill=fade((70, 120, 80), a2)); txt(d, (750, 1350), "CASH", 56, fade(WHITE, a2))
    for k in range(4):  # treats pop toward the gift card
        p = back((t - 1.4 - k * 0.3) / 0.5)
        if p > 0:
            x, y = 180 + k * 100, 1580
            r = 34 * clamp(p)
            d.ellipse((x - r, y - r, x + r, y + r), fill=fade((235, 120, 160) if k % 2 else (200, 130, 70), clamp(p)))
    txt(d, (330, 1680), "treats", 44, fade(GOLD, ease((t - 2.4) / 0.4)))


def brain(d, cx, cy, s, a, glow):
    d.ellipse((cx - 260 * s, cy - 190 * s, cx + 260 * s, cy + 190 * s), outline=fade(WHITE, a), width=6)
    d.line((cx, cy - 190 * s, cx, cy + 190 * s), fill=fade(GREY, a * 0.6), width=4)
    for k in range(4):
        d.arc((cx - 220 * s + k * 110 * s, cy - 120 * s, cx - 120 * s + k * 110 * s, cy + 20 * s), 200, 340, fill=fade(GREY, a * 0.6), width=4)
    r = 70 * s
    d.ellipse((cx - 40 * s - r, cy + 40 * s - r, cx - 40 * s + r, cy + 40 * s + r), fill=fade(GOLD, a * glow))


def t07(t, d):
    a = ease(t / 0.4)
    g1 = 0.95 + 0.05 * math.sin(t * 6); g2 = 0.25 + 0.05 * math.sin(t * 6)
    brain(d, 290, 1330, 0.85, a, g1); txt(d, (290, 1580), "YOU · NOW", 44, fade(GOLD, a))
    a2 = ease((t - 1.0) / 0.5)
    brain(d, 790, 1330, 0.85, a2, g2); txt(d, (790, 1580), "YOU · IN 10 YEARS", 40, fade(WHITE, a2))
    txt(d, (540, 1700), "self-region: less active", 40, fade(GREY, ease((t - 1.8) / 0.4)), b=False)


def render(fn, secs, out):
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(secs * FPS)):
        im = Image.new("RGB", (W, H), BG); fn(i / FPS, ImageDraw.Draw(im)); p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, fn in (("t02_cards", t02), ("t05_card", t05), ("t07_brain", t07)):
        render(fn, 4.5, os.path.join(out, name + ".mp4")); print(name)
