"""Code-drawn cards + diagrams for long 08 (Tue 8 Dec 2026, "Why You Speed Up When You're Almost Done (Dopamine)").
Same method/look as tools/diagrams_2026_12_05.py (long 07).
Pillow frames -> ffmpeg mp4 (1920x1080, 30 fps). Numbers only from the script + memory/facts.md (4 Dec, long 08 entries).
Usage: python tools/diagrams_2026_12_08.py <outdir> [name ...]"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR, ANIM = 1920, 1080, 30, 14.0, 1.6
BG, Y, WHITE, GREY, RED, BLUE, GREEN = (17, 17, 20), (255, 230, 0), (240, 240, 240), (125, 125, 135), (235, 80, 70), (70, 140, 230), (70, 190, 110)
DARK = (45, 45, 52)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SAFE_BOTTOM = 840  # keep clear of the burned-in subtitles
LONG = 20.0        # lines longer than ~14 s (L8, L19, L24, L33, L42) – clip must outlast the line


def F(sz, b=True): return ImageFont.truetype(FB if b else FR, sz)
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ctext(d, xy, s, sz=48, fill=WHITE, b=True): d.text(xy, s, font=F(sz, b), fill=fill, anchor="mm")
def fade(col, a): return tuple(int(c * a + b * (1 - a)) for c, b in zip(col, BG))


def wrap(d, s, sz, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=F(sz)) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]


def base(source=None):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    if source: d.text((W - 50, 36), source, font=F(28, False), fill=GREY, anchor="ra")
    return im, d


# ---------- text cards (identical to long 07) ----------
def card(kicker, main, sub=None, source=None):
    def draw(p, d):
        a = ease(p * 1.5)
        if kicker: ctext(d, (W // 2, 230), kicker, 44, GREY)
        lines = wrap(d, main, 92, 1600)
        y0 = 470 - (len(lines) - 1) * 58
        for i, ln in enumerate(lines):
            ctext(d, (W // 2, y0 + i * 116), ln, 92, fade(Y, a))
        if sub and p > 0.35:
            for i, ln in enumerate(wrap(d, sub, 50, 1500)):
                ctext(d, (W // 2, y0 + len(lines) * 116 + 40 + i * 66), ln, 50, WHITE, False)
    return draw, source


def two_lines(kicker, l1, l2, sub=None, source=None):  # two equal big lines (TRY TODAY)
    def draw(p, d):
        if kicker: ctext(d, (W // 2, 230), kicker, 44, GREY)
        ctext(d, (W // 2, 400), l1, 84, fade(Y, ease(p * 1.5)))
        if p > 0.3: ctext(d, (W // 2, 530), l2, 84, fade(Y, ease((p - 0.3) * 2)))
        if sub and p > 0.6: ctext(d, (W // 2, 660), sub, 50, WHITE, False)
    return draw, source


# ---------- shared pieces ----------
def coffee_card(d, cx, cy, filled, scale=1.0, glow=(), dim_filled=False, title=True):
    """10-slot paper card. filled = number of stamps (float allowed: partial = popping in)."""
    cw, ch = int(860 * scale), int(400 * scale)
    d.rounded_rectangle((cx - cw // 2, cy - ch // 2, cx + cw // 2, cy + ch // 2), int(28 * scale), fill=(32, 32, 38), outline=WHITE, width=max(3, int(5 * scale)))
    if title: ctext(d, (cx, cy - ch // 2 + int(48 * scale)), "COFFEE CARD", int(38 * scale), GREY)
    r, gap = int(56 * scale), int(160 * scale)
    for i in range(10):
        row, col = divmod(i, 5)
        x = cx + (col - 2) * gap; y = cy + int((-20 + row * 150) * scale)
        if i in glow: d.ellipse((x - r - 14, y - r - 14, x + r + 14, y + r + 14), outline=Y, width=max(4, int(8 * scale)))
        k = filled - i
        if k > 0:
            rr = int(r * ease(min(1.0, k)) * (1.15 - 0.15 * ease(min(1.0, k))))
            col_ = GREY if dim_filled else Y
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=col_)
            if k >= 0.6: ctext(d, (x, y), "★", int(52 * scale), BG)
        else:
            d.ellipse((x - r, y - r, x + r, y + r), outline=GREY, width=max(3, int(5 * scale)))
            if i == 9: ctext(d, (x, y), "FREE", int(30 * scale), GREY)
            else: ctext(d, (x, y), str(i + 1), int(36 * scale), GREY, False)


def dashed(d, x0, y0, x1, y1, col, w=4, dash=18):
    import math
    L = math.hypot(x1 - x0, y1 - y0); n = int(L // (dash * 2)) + 1
    for k in range(n):
        a, b = k * 2 * dash / L, min(1, (k * 2 + 1) * dash / L)
        if a >= 1: break
        d.line((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=col, width=w)


def polyline(d, pts, q, col, w=10):
    """Draw the first fraction q of a polyline."""
    n = max(2, int(len(pts) * q))
    if q > 0: d.line(pts[:n], fill=col, width=w, joint="curve")
    return pts[n - 1]


def ramp_pts(x0, x1, yb, hgt, n=80):  # slow rise, steepest near the goal
    return [(x0 + (x1 - x0) * i / (n - 1), yb - 30 - (hgt - 30) * (i / (n - 1)) ** 1.8) for i in range(n)]


AX0, AX1, AXB = 360, 1560, 640  # graph area: x range, baseline y


def axes(d, ylabel="dopamine", xl="START", xr="GOAL", corridor=True):
    d.line((AX0, AXB, AX1, AXB), fill=WHITE, width=4)
    d.line((AX0, AXB, AX0, 230), fill=WHITE, width=4)
    d.text((AX0 - 24, 240), ylabel, font=F(36), fill=GREY, anchor="ra")
    if corridor:
        d.rectangle((AX0, AXB + 22, AX1, AXB + 72), outline=GREY, width=4)
        ctext(d, (AX0 + 10, AXB + 112), xl, 40, GREY)
        ctext(d, (AX1 - 10, AXB + 112), xr, 40, Y)


# ---------- diagrams ----------
def d03_fill(p, d):  # L3: 8 stamps fill in
    coffee_card(d, W // 2, 460, 8 * ease(p * 1.05) * 1.0 if p < 1 else 8)
    if p > 0.85: ctext(d, (W // 2, 760), "8 of 10", 64, Y)


def d05_q(kicker):
    def draw(p, d):
        ctext(d, (W // 2, 200), kicker, 44, GREY)
        a = ease(p * 1.5)
        ctext(d, (W // 2, 380), "Why does ALMOST DONE", 92, fade(Y, a))
        ctext(d, (W // 2, 500), "pull harder than halfway?", 92, fade(Y, a))
        if p > 0.35: ctext(d, (W // 2, 640), "…and what is dopamine doing?", 50, WHITE, False)
    return draw


def d08_three(p, d):  # L8: 3 studies -> 1 thing
    ctext(d, (W // 2, 150), "3 studies", 64, Y)
    items = [("COFFEE", "cards + a music site"), ("RATS", "dopamine sensors"), ("YOU", "your own progress")]
    for i, (a, b) in enumerate(items):
        q = ease(p * 1.6 - i * 0.25)
        if q <= 0: continue
        x = 380 + i * 580
        d.rounded_rectangle((x - 250, 290, x + 250, 520), 24, outline=fade(Y, q), width=6)
        ctext(d, (x, 370), a, 58, fade(Y, q)); ctext(d, (x, 455), b, 36, fade(WHITE, q), False)
    if p > 0.85: ctext(d, (W // 2, 680), "→ 1 thing to try today", 70, WHITE)


def bars_card(d, x0, slot, heights, q, col=Y, labels=True, bw=70, base_y=720, scale=360):
    for i, h in enumerate(heights):
        x = x0 + i * slot; hh = scale * h * ease(q * 1.6 - i * 0.08)
        d.rectangle((x - bw // 2, base_y - hh, x + bw // 2, base_y), fill=col)
        if labels: ctext(d, (x, base_y + 36), str(i + 1), 34, GREY, False)


def d13_gaps(p, d):  # L13: gaps shrink toward stamp 10, ~20% shorter (pattern only)
    ctext(d, (W // 2, 110), "Days until the next coffee", 58, Y)
    ctext(d, (W // 2, 180), "pattern only", 34, GREY, False)
    heights = [1.0 - 0.2 * i / 8 for i in range(9)]  # first -> last gap ≈ 20% shorter
    x0, slot = 470, 125
    bars_card(d, x0, slot, heights, p, Y)
    ctext(d, (x0 - 130, 756), "after stamp", 30, GREY, False)
    if p > 0.6:
        top = 720 - 360
        dashed(d, x0 - 35, top, x0 + 8 * slot + 35, top, WHITE, 3)
        xl = x0 + 8 * slot + 80; yl = 720 - 360 * 0.8
        d.line((xl, top, xl, yl), fill=WHITE, width=4)
        d.polygon([(xl - 12, yl - 18), (xl + 12, yl - 18), (xl, yl)], fill=WHITE)
        ctext(d, (xl + 160, (top + yl) // 2), "~20%", 56, Y)
        ctext(d, (xl + 160, (top + yl) // 2 + 54), "shorter", 40, WHITE, False)


def d19_reset(p, d):  # L19: old card end ~2 days -> new card start ~3 days (3.1, 2.7 vs 2.2, 2.1)
    ctext(d, (W // 2, 110), "Days until the next coffee", 58, Y)
    s = 100  # px per day
    base_y = 700
    old = [("8", 2.2), ("9", 2.1)]; new = [("1", 3.1), ("2", 2.7)]
    ctext(d, (560, 225), "END of old card", 44, WHITE)
    ctext(d, (1360, 225), "START of new card", 44, WHITE)
    for i, (lab, v) in enumerate(old):
        x = 470 + i * 180; hh = s * v * ease(p * 2 - i * 0.15)
        d.rectangle((x - 55, base_y - hh, x + 55, base_y), fill=GREY)
        ctext(d, (x, base_y + 36), "stamp " + lab, 30, GREY, False)
    # the free coffee in between
    if p > 0.3:
        d.ellipse((W // 2 - 60, 500, W // 2 + 60, 620), fill=Y); ctext(d, (W // 2, 560), "FREE", 34, BG)
        ctext(d, (W // 2, 655), "the free coffee", 32, Y, False)
    if p > 0.45:
        q = (p - 0.45) * 1.8
        for i, (lab, v) in enumerate(new):
            x = 1270 + i * 180; hh = s * v * ease(q * 1.6 - i * 0.15)
            d.rectangle((x - 55, base_y - hh, x + 55, base_y), fill=Y)
            ctext(d, (x, base_y + 36), "stamp " + lab, 30, GREY, False)
    d.line((360, base_y, 1560, base_y), fill=WHITE, width=3)
    if p > 0.5: ctext(d, (560, base_y - s * 2.2 - 50), "~2 days", 52, WHITE)
    if p > 0.85: ctext(d, (1360, base_y - s * 3.1 - 50), "~3 days", 52, Y)


def d26_expected(p, d):  # L26: what you might expect – one burst at START or at GOAL
    ctext(d, (W // 2, 110), "What you might expect", 58, Y)
    axes(d)
    yb = AXB - 4
    q = ease(p * 1.4)
    for x in (AX0 + 120, AX1 - 120):
        top = yb - 330 * q
        dashed(d, x - 60, yb, x, top, WHITE, 6, 14); dashed(d, x, top, x + 60, yb, WHITE, 6, 14)
        if p > 0.6: ctext(d, (x + (120 if x < W // 2 else -120), top + 10), "?", 80, Y)
    if p > 0.6: ctext(d, (W // 2, 440), "one quick burst?", 52, WHITE, False)


def d27_ramp(p, d):  # L27: rises slowly the whole way, highest at the goal
    ctext(d, (W // 2, 110), "What they saw", 58, Y)
    ctext(d, (W // 2, 180), "pattern only", 34, GREY, False)
    axes(d)
    pts = ramp_pts(AX0 + 10, AX1 - 20, AXB, 360)
    end = polyline(d, pts, ease(p * 1.2), Y, 12)
    # rat dot running down the corridor
    rx = AX0 + 30 + (AX1 - AX0 - 60) * ease(p * 1.2)
    d.ellipse((rx - 18, AXB + 29, rx + 18, AXB + 65), fill=WHITE)
    if p > 0.8:
        ctext(d, (AX0 + 520, 330), "a ramp", 70, Y)
        ctext(d, (AX0 + 520, 400), "rising all the way", 40, WHITE, False)


def d28_fastslow(p, d):  # L28: fast vs slow run, same peak – closeness, not time
    ctext(d, (W // 2, 110), "Fast run vs slow run", 58, Y)
    axes(d, xl="", xr="", corridor=False)
    ctext(d, (AX1 - 80, AXB + 50), "time →", 40, GREY, False)
    q = ease(p * 1.3)
    fast = ramp_pts(AX0 + 10, AX0 + 560, AXB, 360)
    slow = ramp_pts(AX0 + 10, AX1 - 40, AXB, 360)
    polyline(d, slow, q, WHITE, 10)
    polyline(d, fast, q, Y, 12)
    if p > 0.7:
        peak = AXB - 360
        dashed(d, AX0, peak, AX1 - 40, peak, GREY, 3)
        ctext(d, (AX0 + 560, peak - 40), "fast run", 40, Y)
        ctext(d, (AX1 - 140, peak - 40), "slow run", 40, WHITE)
        ctext(d, (W // 2, 760), "same peak → closeness, not time", 52, Y)


def d29_longer(p, d):  # L29: longer maze – same ramp stretched; reward size mattered too
    ctext(d, (W // 2, 110), "A longer maze", 58, Y)
    ctext(d, (W // 2, 180), "pattern only", 34, GREY, False)
    axes(d, xl="", xr="", corridor=False)
    ctext(d, (AX1 - 160, AXB + 50), "distance →", 40, GREY, False)
    q = ease(p * 1.3)
    short = ramp_pts(AX0 + 10, AX0 + 600, AXB, 330)
    long_ = ramp_pts(AX0 + 10, AX1 - 40, AXB, 330)
    polyline(d, short, q, GREY, 8)
    polyline(d, long_, q, Y, 12)
    if p > 0.7:
        ctext(d, (AX0 + 600, AXB - 380), "short maze", 38, GREY)
        ctext(d, (AX1 - 140, AXB - 380), "long maze", 40, Y)
        ctext(d, (W // 2, 760), "same rise, stretched · bigger reward, bigger rise", 46, WHITE, False)


def d32_stamp4(p, d):  # L32: stamp 4 of 10 … ?
    coffee_card(d, W // 2, 430, 4 * ease(p * 1.2) if p < 1 else 4)
    if p > 0.6: ctext(d, (W // 2, 730), "Stamp 4 of 10…  what pulls you now?", 60, Y)


def d34_smaller(p, d):  # L34: early → done stamps glow; late → empty slots glow
    ctext(d, (W // 2, 100), "Look at the smaller part", 60, Y)
    ctext(d, (W // 2, 168), "pattern only", 34, GREY, False)
    q1 = ease(p * 1.6); q2 = ease(p * 1.6 - 0.5)
    coffee_card(d, 500, 460, 2, scale=0.95 * 0.92, glow=(0, 1) if p > 0.3 else (), title=False)
    ctext(d, (500, 690), "EARLY", 50, fade(Y, q1))
    ctext(d, (500, 750), "count what's DONE (2)", 40, fade(WHITE, q1), False)
    if p > 0.3:
        coffee_card(d, 1420, 460, 8, scale=0.95 * 0.92, glow=(8, 9) if p > 0.6 else (), dim_filled=True, title=False)
        ctext(d, (1420, 690), "NEAR THE END", 50, fade(Y, q2))
        ctext(d, (1420, 750), "count what's LEFT (2)", 40, fade(WHITE, q2), False)


def d39_recap(p, d):  # L39: shrinking gaps (people) + dopamine ramp (rats)
    ctext(d, (W // 2, 110), "As the reward got closer…", 58, Y)
    q = ease(p * 1.3)
    # left: people
    heights = [1.0 - 0.2 * i / 8 for i in range(9)]
    for i, h in enumerate(heights):
        x = 260 + i * 72; hh = 300 * h * ease(p * 1.6 - i * 0.08)
        d.rectangle((x - 24, 640 - hh, x + 24, 640), fill=Y)
    d.line((220, 640, 900, 640), fill=WHITE, width=3)
    ctext(d, (560, 700), "PEOPLE", 46, Y)
    ctext(d, (560, 755), "shorter gaps between coffees", 36, WHITE, False)
    # right: rats
    d.line((1040, 640, 1720, 640), fill=WHITE, width=3); d.line((1040, 640, 1040, 300), fill=WHITE, width=3)
    polyline(d, ramp_pts(1050, 1700, 640, 300), q, Y, 10)
    ctext(d, (1380, 700), "RATS", 46, Y)
    ctext(d, (1380, 755), "dopamine rose step by step", 36, WHITE, False)
    d.line((960, 280, 960, 780), fill=DARK, width=3)


def render(name, draw, outdir, source=None, dur=DUR):
    path = os.path.join(outdir, name + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-crf", "18", path]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(int(dur * FPS)):
        im, d = base(source)
        draw(min(1.0, f / (ANIM * FPS)), d)
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait()
    return path


KUZ, HOWE, KF = "Kivetz, Urminsky & Zheng (2006)", "Howe et al. (2013)", "Koo & Fishbach (2012)"
# name: (draw, source[, duration])  – duration defaults to DUR; LONG for lines over ~14 s
JOBS = {
    "c03_card": (d03_fill, None),
    "c05_question": (d05_q("TONIGHT'S QUESTION"), None),
    "c06_tuesday": card("LAST TUESDAY", "Dopamine = wanting", "not liking"),
    "c08_three": (d08_three, None, LONG),
    "c10_gradient": card("AN OLD IDEA", "“The goal gradient”", "faster and faster as the goal gets closer", "Hull (1932)"),
    "c12_cafe": card("STUDY 1 · A CAMPUS CAFÉ", "949 cards · ~10,000 coffees", "10 stamps = 1 free coffee", KUZ),
    "d13_gaps": (d13_gaps, KUZ),
    "c16_music": card("SAME PAPER · A MUSIC WEBSITE", "Rate 51 songs → $25 gift card", "148 members", KUZ),
    "d19_reset": (d19_reset, KUZ, LONG),
    "c21_pause": card("PAUSE", "You rushed to finish it…", "a course, a project, a game – and the day after?"),
    "c24_rats": card("STUDY 2 · MIT", "9 rats · dopamine sensors", "a T-shaped maze → chocolate milk", HOWE) + (LONG,),
    "d26_expected": (d26_expected, HOWE),
    "d27_ramp": (d27_ramp, HOWE),
    "d28_fastslow": (d28_fastslow, HOWE),
    "d29_longer": (d29_longer, HOWE),
    "c30_close": card(None, "Not “how long?”", "but “how close?”", HOWE),
    "c32_stamp4": (d32_stamp4, None),
    "c33_progress": card("STUDY 3", "“Done so far” vs “still left”", "two ways to look at your progress", KF) + (LONG,),
    "d34_smaller": (d34_smaller, KF),
    "c38_question": (d05_q("BACK TO THE QUESTION"), None),
    "d39_recap": (d39_recap, f"{KUZ} · {HOWE}"),
    "c40_closer": card(None, "Closer reward → stronger pull", "your brain may track how close it is"),
    "c42_try": two_lines("TRY TODAY", "Early → count what's DONE", "Past halfway → count what's LEFT", "then notice how the next step feels", KF) + (LONG,),
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "assets/2026-12-05-long08"
    os.makedirs(out, exist_ok=True)
    only = sys.argv[2:]
    for name, spec in JOBS.items():
        if only and name not in only: continue
        draw, src = spec[0], spec[1]
        dur = spec[2] if len(spec) > 2 else DUR
        print(render(name, draw, out, src, dur))
