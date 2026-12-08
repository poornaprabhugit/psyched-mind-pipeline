"""Motion kit – premium black & gold animated scenes for The Psyched Mind long videos (user, 8 Dec 2026:
"small colorful animations … not static cards", distinct chapter openers, a subscribe + bell moment with a chime,
"make viewers feel luxurious"). Built once, reused in every long video.

Every scene is a function draw(t, T, d, im) on a 1920 x H canvas (H = 880: the band above the burned-in subtitles),
t = seconds into the scene, T = scene length. A shared "live" layer adds slow gold dust, a soft vignette and a slow
push-in so nothing on screen is ever still.

Usage (library): render_scene(draw, seconds, out_mp4, bg=(17,17,20))
Chime: write_chime(path) → 48 kHz wav, soft two-note premium chime (≈ 1.6 s)."""
import math, os, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 880, 30
GOLD, GOLD2, WHITE, GREY, DIM = (255, 214, 10), (255, 236, 140), (244, 244, 244), (140, 140, 150), (70, 70, 80)
RED, GREEN = (235, 80, 70), (80, 200, 120)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
_fc = {}


def F(sz, b=True):
    k = (sz, b)
    if k not in _fc: _fc[k] = ImageFont.truetype(FB if b else FR, sz)
    return _fc[k]


def clamp(x): return max(0.0, min(1.0, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_io(x): x = clamp(x); return 3 * x * x - 2 * x ** 3
def back(x): x = clamp(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def mix(c1, c2, a): return tuple(int(c1[i] * a + c2[i] * (1 - a)) for i in range(3))


class Ctx:
    def __init__(self, bg): self.bg = bg
    def fade(self, col, a): return mix(col, self.bg, clamp(a))


def text(d, xy, s, sz, col, b=True, anchor="mm"): d.text(xy, s, font=F(sz, b), fill=col, anchor=anchor)


def wrap(d, s, sz, maxw, b=True):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=F(sz, b)) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]


# ---------------------------------------------------------------- live layer
random.seed(7)
DUST = [(random.uniform(0, W), random.uniform(0, H), random.uniform(1.2, 3.2), random.uniform(8, 22), random.uniform(0, 6.28))
        for _ in range(46)]


def dust(d, t, c, strength=0.35):
    for x, y, r, v, ph in DUST:
        yy = (y - v * t) % H; xx = x + 14 * math.sin(t * 0.6 + ph)
        a = strength * (0.5 + 0.5 * math.sin(t * 1.3 + ph))
        col = c.fade(GOLD, a * 0.55)
        d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=col)


def vignette(bg):
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H * 0.9)) ** 2)
    k = np.clip((r - 0.55) / 0.6, 0, 1) * 0.55
    base = np.zeros((H, W, 3)); base[:] = bg
    return k[..., None], base


def render_scene(draw, seconds, out, bg=(17, 17, 20), push=0.035, dust_on=True, vig=False):
    """vig=False: apply the vignette to the WHOLE frame in the composite instead (no seam above the subtitles)."""
    c = Ctx(tuple(int(v) for v in bg))
    k, base = vignette(c.bg)
    n = max(1, int(round(seconds * FPS)))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "14", "-pix_fmt", "yuv420p", out]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        im = Image.new("RGB", (W, H), c.bg); d = ImageDraw.Draw(im)
        if dust_on: dust(d, t, c)
        draw(t, seconds, d, im, c)
        if push:
            s = 1 + push * ease_io(t / max(seconds, 0.1))
            big = im.resize((int(W * s), int(H * s)), Image.BILINEAR)
            x0, y0 = (big.width - W) // 2, (big.height - H) // 2
            im = big.crop((x0, y0, x0 + W, y0 + H))
        a = np.asarray(im).astype(np.float32)
        # vignette towards black, but keep the outer edge = bg so the band joins the subtitle area seamlessly
        if vig: a = a * (1 - k) + (base * 0.55) * k
        a[-24:] = a[-24:] * np.linspace(1, 0, 24)[:, None, None] + np.array(c.bg) * np.linspace(0, 1, 24)[:, None, None]
        pr.stdin.write(np.clip(a, 0, 255).astype(np.uint8).tobytes())
    pr.stdin.close(); pr.wait()
    return out


# ---------------------------------------------------------------- shared pieces
def shimmer_text(d, im, c, xy, s, sz, t, t0=0.0, col=GOLD):
    """Gold text that fades up, with a light sweep passing across once."""
    a = ease((t - t0) / 0.6)
    if a <= 0: return
    text(d, (xy[0], xy[1] + int(18 * (1 - a))), s, sz, c.fade(col, a))
    sw = (t - t0 - 0.5) / 0.9
    if 0 < sw < 1:
        from PIL import ImageChops
        tw = int(d.textlength(s, font=F(sz))) + 40; th = int(sz * 1.5)
        bx, by = int(xy[0] - tw / 2), int(xy[1] - th / 2)
        m = Image.new("L", (tw, th), 0); ImageDraw.Draw(m).text((tw / 2, th / 2), s, font=F(sz), fill=255, anchor="mm")
        x = sw * (tw + 200) - 100
        band = Image.new("L", (tw, th), 0); ImageDraw.Draw(band).polygon([(x - 40, 0), (x + 30, 0), (x - 10, th), (x - 80, th)], fill=200)
        band = band.filter(ImageFilter.GaussianBlur(10))
        im.paste(Image.new("RGB", (tw, th), (255, 252, 230)), (bx, by), ImageChops.multiply(m, band))


def gold_rule(d, c, cx, y, half, p, w=3):
    hp = half * ease(p)
    if hp > 2: d.line((cx - hp, y, cx + hp, y), fill=c.fade(GOLD, 0.9), width=w)


def source(d, c, s, t):
    if s: text(d, (W - 50, 34), s, 26, c.fade(GREY, ease(t / 0.8)), b=False, anchor="ra")


def person(d, x, y, s, col):
    r = 9 * s
    d.ellipse((x - r, y - 2.6 * r, x + r, y - 0.6 * r), fill=col)
    d.rounded_rectangle((x - 1.5 * r, y - 0.3 * r, x + 1.5 * r, y + 2.4 * r), int(r), fill=col)


def ring(d, cx, cy, r, frac, col, w=14, back_col=None):
    if back_col: d.arc((cx - r, cy - r, cx + r, cy + r), 0, 360, fill=back_col, width=w)
    if frac > 0: d.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * frac, fill=col, width=w)


def app_icon(d, cx, cy, s, c, a=1.0):
    d.rounded_rectangle((cx - 60 * s, cy - 60 * s, cx + 60 * s, cy + 60 * s), int(26 * s), fill=c.fade((60, 60, 70), a))
    for i in range(3):
        y = cy - 22 * s + i * 22 * s
        d.rounded_rectangle((cx - 34 * s, y - 6 * s, cx + (34 - i * 14) * s, y + 6 * s), int(6 * s), fill=c.fade(WHITE, a * 0.85))


# ---------------------------------------------------------------- scene builders
def chapter_opener(num, title, then=None, hold=1.7):
    """Distinct chapter opener: a big outlined gold number, a gold rule, the chapter title in white small caps;
    after `hold` seconds it gives way to `then` (the chapter's first content scene)."""
    def draw(t, T, d, im, c):
        if then and t > hold:
            tt = t - hold
            then(tt, T - hold, d, im, c)
            if tt < 0.35:  # quick dissolve to content
                a = 1 - tt / 0.35
                ov = Image.new("RGB", (W, H), c.bg); od = ImageDraw.Draw(ov)
                _chapter_frame(od, ov, c, num, title, hold, hold)
                im.paste(Image.blend(im, ov, a))
            return
        _chapter_frame(d, im, c, num, title, t, hold)
    return draw


def _chapter_frame(d, im, c, num, title, t, hold):
    # thin gold frame lines top + bottom (letterbox feel) – only chapter openers have this
    p = ease(t / 0.5)
    d.line((0, 120, W * p, 120), fill=c.fade(GOLD, 0.6), width=2)
    d.line((W - W * p, 760, W, 760), fill=c.fade(GOLD, 0.6), width=2)
    text(d, (W // 2, 230), "CHAPTER" if num.isdigit() else "", 34, c.fade(GREY, ease((t - 0.1) / 0.5)))
    a = ease((t - 0.05) / 0.55)
    sz = int(230 + 30 * (1 - a))
    # outlined number
    d.text((W // 2, 420), num, font=F(sz), fill=c.bg, stroke_width=5, stroke_fill=c.fade(GOLD, a), anchor="mm")
    gold_rule(d, c, W // 2, 575, 260, (t - 0.35) / 0.6)
    shimmer_text(d, im, c, (W // 2, 655), title.upper(), 60, t, 0.45, col=WHITE)


def title_reveal(kicker, l1, l2=None):
    def draw(t, T, d, im, c):
        text(d, (W // 2, 230), kicker, 36, c.fade(GREY, ease(t / 0.6)))
        gold_rule(d, c, W // 2, 285, 180, (t - 0.1) / 0.6, 2)
        shimmer_text(d, im, c, (W // 2, 420), l1, 96, t, 0.25)
        if l2: shimmer_text(d, im, c, (W // 2, 545), l2, 96, t, 0.45)
    return draw


def card_live(kicker, main, sub=None, src=None, main_col=GOLD):
    def draw(t, T, d, im, c):
        source(d, c, src, t)
        if kicker: text(d, (W // 2, 230), kicker, 36, c.fade(GREY, ease(t / 0.6)))
        lines = wrap(d, main, 88, 1600)
        y0 = 420 - (len(lines) - 1) * 55
        for i, ln in enumerate(lines): shimmer_text(d, im, c, (W // 2, y0 + i * 110), ln, 88, t, 0.15 + i * 0.12, main_col)
        if sub:
            for i, ln in enumerate(wrap(d, sub, 46, 1500, False)):
                text(d, (W // 2, y0 + len(lines) * 110 + 30 + i * 60), ln, 46, c.fade(WHITE, ease((t - 0.6) / 0.5)), b=False)
    return draw


# --- subscribe + bell (reusable) ---------------------------------------------
BELL_RING_AT = 2.2  # seconds into the scene – the chime is mixed here


def _bell(d, cx, cy, ang, col, s=1.0):
    def rot(x, y):
        ca, sa = math.cos(ang), math.sin(ang)
        x, y = x * s, y * s
        return (cx + x * ca - y * sa, cy + x * sa + y * ca)
    body = [(-70, 70), (-62, 20), (-52, -30), (-30, -62), (0, -72), (30, -62), (52, -30), (62, 20), (70, 70)]
    d.polygon([rot(x, y) for x, y in body] + [rot(80, 82), rot(-80, 82)], fill=col)
    cx2, cy2 = rot(0, 100); r = 18 * s
    d.ellipse((cx2 - r, cy2 - r, cx2 + r, cy2 + r), fill=col)
    tx, ty = rot(0, -86); r2 = 12 * s
    d.ellipse((tx - r2, ty - r2, tx + r2, ty + r2), fill=col)


def subscribe_bell(line1="one everyday habit, checked against research", line2="every week"):
    def draw(t, T, d, im, c):
        # button slides up, gets pressed at 1.1 s, turns to SUBSCRIBED ✓
        bx, by = 780, 360
        a = ease(t / 0.5); yoff = int(60 * (1 - back(t / 0.6)))
        pressed = t > 1.1
        sq = 1 - 0.06 * math.exp(-((t - 1.1) / 0.08) ** 2) if t > 0.9 else 1
        w2, h2 = 300 * sq, 70 * sq
        col = c.fade((70, 70, 78) if pressed else (225, 40, 40), a)
        d.rounded_rectangle((bx - w2, by - h2 + yoff, bx + w2, by + h2 + yoff), 26, fill=col)
        text(d, (bx, by + yoff), "SUBSCRIBED ✓" if pressed else "SUBSCRIBE", 64, c.fade(WHITE, a))
        # pointer tap
        if 0.6 < t < 1.6:
            pa = ease((t - 0.6) / 0.4) * (1 - ease((t - 1.3) / 0.3))
            px, py = bx + 120, by + 70 + int(40 * (1 - ease((t - 0.6) / 0.5)))
            d.ellipse((px - 26, py - 26, px + 26, py + 26), outline=c.fade(WHITE, pa), width=5)
            if 1.05 < t < 1.4:
                rr = 26 + 120 * ease((t - 1.05) / 0.35)
                d.ellipse((px - rr, py - rr, px + rr, py + rr), outline=c.fade(WHITE, 0.6 * (1 - (t - 1.05) / 0.35)), width=3)
        # bell appears at 1.4 s, swings and rings at BELL_RING_AT with gold rings + glow
        if t > 1.4:
            ba = ease((t - 1.4) / 0.4)
            ang = 0.0
            if t > BELL_RING_AT - 0.15:
                tt = t - (BELL_RING_AT - 0.15)
                ang = 0.42 * math.exp(-tt * 1.8) * math.sin(tt * 16)
            cx, cy = 1330, 340
            for k in range(3):
                tt = t - BELL_RING_AT - k * 0.25
                if 0 < tt < 1.3:
                    rr = 110 + 260 * ease(tt / 1.3)
                    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=c.fade(GOLD, 0.7 * (1 - tt / 1.3)), width=4)
            glow = 0.5 + 0.5 * math.sin(max(0, t - BELL_RING_AT) * 3) if t > BELL_RING_AT else 0
            if glow:
                g = Image.new("RGB", (W, H), (0, 0, 0)); ImageDraw.Draw(g).ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=(120, 95, 0))
                g = g.filter(ImageFilter.GaussianBlur(60))
                im.paste(Image.fromarray(np.clip(np.asarray(im).astype(int) + (np.asarray(g) * (0.4 + 0.3 * glow)).astype(int), 0, 255).astype(np.uint8)))
                d = ImageDraw.Draw(im)
            _bell(d, cx, cy - 10, ang, c.fade(GOLD, ba), 1.15)
            text(d, (cx, cy + 190), "turn on notifications", 34, c.fade(GREY, ba), b=False)
        text(d, (W // 2, 640), line1, 46, c.fade(WHITE, ease((t - 0.5) / 0.6)), b=False)
        text(d, (W // 2, 712), line2, 48, c.fade(GOLD, ease((t - 0.8) / 0.6)))
    return draw


def write_chime(path, sr=48000):
    """Soft premium two-note chime (G5 → D6), bell-like partials, gentle attack, long warm tail, light room."""
    dur = 2.4; n = int(sr * dur); out = np.zeros(n)
    t = np.arange(n) / sr
    for start, f0, amp in ((0.0, 783.99, 0.55), (0.16, 1174.66, 0.5)):
        tt = t - start; m = tt >= 0; tt = np.where(m, tt, 0)
        env = (1 - np.exp(-tt / 0.006)) * np.exp(-tt / 0.55) * m
        for mult, a in ((1, 1.0), (2.01, 0.35), (2.76, 0.18), (5.4, 0.06)):
            out += amp * a * env * np.sin(2 * np.pi * f0 * mult * tt)
    for dl, g in ((0.043, 0.35), (0.071, 0.25), (0.113, 0.18), (0.167, 0.12)):  # small room
        k = int(dl * sr); out[k:] += g * out[:-k]
    out = out / np.max(np.abs(out)) * 0.5
    st = np.stack([out, out], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    return path
