"""Long 13 (Mon 21 Dec 2026) – gift psychology. Animated motion-kit scenes (v6 style: no state held > ~4 s).
Line texts come from batches/2026-12-19-long/script-mon21-gifts.md (scene length = voice length + 1.5 s).
Usage: python tools/scenes_mon21_v6.py <outdir> [name ...]"""
import math, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa
from scenes_tue08_v5 import subscribe_short, dur_for
from scenes_mon14_v6 import words_in, wrap_in, kicker, count, stretched, source

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "batches/2026-12-19-long/script-mon21-gifts.md")
LINES = {}
for m in re.finditer(r"\*\*(L\d+[bc]?)\*\* `[\d:]+` ([^\n]*)", open(SCRIPT, encoding="utf-8").read()):
    LINES[m.group(1)] = re.sub(r"\s*(\*\*\[.*?\]\*\*|_\(.*?\)_).*$", "", m.group(2)).strip()


# ------------------------------------------------------------------ props
def box(d, c, cx, cy, s, a=1.0, col=GOLD, bow=True, lid=0.0):
    """Gift box with ribbon; lid lifts by `lid` (0..1)."""
    w, h = 120 * s, 100 * s
    d.rounded_rectangle((cx - w, cy - h, cx + w, cy + h), int(10 * s), fill=c.fade((48, 48, 56), a), outline=c.fade(col, a), width=max(2, int(5 * s)))
    d.rectangle((cx - 14 * s, cy - h, cx + 14 * s, cy + h), fill=c.fade(col, a))
    ly = cy - h - 26 * s - 120 * s * ease(lid)
    d.rounded_rectangle((cx - w - 14 * s, ly, cx + w + 14 * s, ly + 34 * s), int(8 * s), fill=c.fade((60, 60, 70), a), outline=c.fade(col, a), width=max(2, int(4 * s)))
    d.rectangle((cx - 14 * s, ly, cx + 14 * s, ly + 34 * s), fill=c.fade(col, a))
    if bow:
        for sx in (-1, 1):
            d.ellipse((cx + sx * 60 * s - 34 * s, ly - 40 * s, cx + sx * 60 * s + 34 * s, ly + 6 * s), outline=c.fade(col, a), width=max(2, int(7 * s)))


def face(d, c, cx, cy, s, smile, a=1.0, col=WHITE):
    r = 70 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c.fade(col, a), width=max(2, int(6 * s)))
    for dx in (-25, 25): d.ellipse((cx + dx * s - 7 * s, cy - 20 * s - 7 * s, cx + dx * s + 7 * s, cy - 20 * s + 7 * s), fill=c.fade(col, a))
    k = smile  # -1 frown … 1 big smile
    d.arc((cx - 34 * s, cy - (10 - 26 * k) * s - 26 * s * abs(k), cx + 34 * s, cy + (30 + 26 * k) * s), 20 if k >= 0 else 200, 160 if k >= 0 else 340, fill=c.fade(col, a), width=max(2, int(6 * s)))


def axes(d, c, x0, y0, x1, y1, a, xl, yl):
    d.line((x0, y1, x1, y1), fill=c.fade(GREY, a), width=4); d.line((x0, y0, x0, y1), fill=c.fade(GREY, a), width=4)
    text(d, (x1, y1 + 40), xl, 34, c.fade(GREY, a), b=False, anchor="ra"); text(d, (x0 - 20, y0), yl, 34, c.fade(GREY, a), b=False, anchor="rm")


# ------------------------------------------------------------------ scenes
def title(t, T, d, im, c):
    box(d, c, W // 2, 560, 1.0 - 0.05 * ease(t / 1.5), ease(t / 0.5), lid=0.1 + 0.06 * math.sin(t * 2))
    words_in(d, c, (W // 2, 170), "THE GIFT YOU LOVE GIVING", 70, t, 0.2, 0.9, GOLD)
    words_in(d, c, (W // 2, 260), "isn't the one they love getting", 56, t, 1.4, 0.9, WHITE, b=False)
    words_in(d, c, (W // 2, 790), "what people value instead", 44, t, 2.6, 0.8, GREY, b=False)


def twobox(t, T, d, im, c):
    a1 = ease((t - 0.2) / 0.5); a2 = ease((t - 1.2) / 0.5)
    box(d, c, 640, 470, 1.25 + 0.03 * math.sin(t * 3), a1, lid=0.08 * math.sin(t * 2) + 0.08)
    for k in range(8):  # sparkles around the impressive one
        ang = t * 0.8 + k * 0.785; x, y = 640 + 230 * math.cos(ang), 430 + 180 * math.sin(ang)
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=c.fade(GOLD, a1 * (0.5 + 0.5 * math.sin(t * 4 + k))))
    text(d, (640, 760), "looks amazing", 44, c.fade(GOLD, a1), b=False)
    box(d, c, 1300, 520, 0.7, a2, col=WHITE, bow=False)
    text(d, (1300, 760), "they'd actually use", 44, c.fade(WHITE, a2), b=False)


def picture(t, T, d, im, c):
    kicker(d, c, "PICTURE A GIFT YOU GAVE THIS YEAR", t)
    a1 = ease((t - 0.3) / 0.5); a2 = ease((t - 2.4) / 0.5)
    face(d, c, 600, 360, 1.2, 0.2 + 0.8 * ease((t - 0.8) / 1.0), a1, GOLD); box(d, c, 600, 640, 0.55, a1, lid=0.3 * ease((t - 0.6) / 1.2))
    words_in(d, c, (600, 790), "their face at the opening?", 44, t, 0.6, 0.8, GOLD)
    text(d, (W // 2, 470), "or", 60, c.fade(GREY, a2))
    if a2 > 0:
        cal_x, cal_y = 1320, 420
        d.rounded_rectangle((cal_x - 150, cal_y - 150, cal_x + 150, cal_y + 150), 20, outline=c.fade(WHITE, a2), width=5)
        d.rectangle((cal_x - 150, cal_y - 150, cal_x + 150, cal_y - 90), fill=c.fade(WHITE, a2))
        day = int(count(t, 2.6, 2.0, 1, 30))
        text(d, (cal_x, cal_y + 30), str(day), 120, c.fade(WHITE, a2))
        text(d, (cal_x, cal_y - 120), "DAY", 34, c.fade(c.bg, a2))
        words_in(d, c, (1320, 790), "them using it a month later?", 44, t, 2.8, 0.8, WHITE)


def ch1(t, T, d, im, c):
    # coins stack up after the opener: "how much you spend"
    for k in range(int(clamp((t - 0.2) / 2.0) * 8)):
        y = 600 - k * 34
        d.ellipse((W // 2 - 110, y - 22, W // 2 + 110, y + 22), fill=c.fade(GOLD, 1), outline=c.fade((140, 110, 0), 1), width=4)
    words_in(d, c, (W // 2, 230), "How much you spend", 80, t, 0.2, 0.8, WHITE)


def giver(t, T, d, im, c):
    source(d, c, "Flynn & Adams, 2009", t)
    kicker(d, c, "THREE STUDIES · GIVERS EXPECT", t)
    x0, y0, x1, y1 = 420, 230, 1500, 680
    a = ease((t - 0.2) / 0.5); axes(d, c, x0, y0, x1, y1, a, "price →", "thanks")
    p = ease_io((t - 0.8) / 2.2)
    d.line((x0, y1 - 40, x0 + (x1 - x0) * p, y1 - 40 - (y1 - y0 - 80) * p), fill=c.fade(GOLD, 1), width=10)
    if p > 0.2: text(d, (x0 + (x1 - x0) * p + 30, y1 - 40 - (y1 - y0 - 80) * p), "$" * (1 + int(p * 3)), 50, c.fade(GOLD, 1), anchor="lm")
    words_in(d, c, (W // 2, 770), "givers: spend more → more thanks", 50, t, 2.6, 1.0, GOLD)


def receiver(t, T, d, im, c):
    source(d, c, "Flynn & Adams, 2009", t)
    kicker(d, c, "WHAT RECEIVERS REPORTED", t)
    x0, y0, x1, y1 = 420, 230, 1500, 680
    axes(d, c, x0, y0, x1, y1, 1, "price →", "thanks")
    d.line((x0, y1 - 40, x1, y0 + 40), fill=c.fade(GOLD, 0.35), width=6)
    text(d, (x1 + 20, y0 + 40), "givers", 34, c.fade(GOLD, 0.6), b=False, anchor="lm")
    p = ease_io((t - 0.5) / 2.0)
    d.line((x0, 470, x0 + (x1 - x0) * p, 470), fill=c.fade(WHITE, 1), width=10)
    if p > 0.95: text(d, (x1 + 20, 470), "receivers", 34, c.fade(WHITE, 1), b=False, anchor="lm")
    words_in(d, c, (W // 2, 770), "no link between price and thanks", 50, t, 2.4, 1.0, WHITE)


def wald(t, T, d, im, c):
    source(d, c, "Waldfogel, 1993 · Yale students", t)
    kicker(d, c, "WHAT GIFTS WERE WORTH TO THEM · % OF PRICE", t)
    bars = (("aunts & uncles", 64.4, WHITE, 0.4), ("grandparents", 62.9, WHITE, 0.9), ("friends", 98.8, GOLD, T * 0.62))
    for i, (lab, v, col, t0) in enumerate(bars):
        y = 300 + i * 160; a = ease((t - t0) / 0.4)
        if a <= 0: continue
        w = 1000 * v / 100 * ease_io((t - t0) / 1.4)
        d.rounded_rectangle((560, y - 40, 560 + w, y + 40), 14, fill=c.fade(col, a))
        text(d, (530, y), lab, 44, c.fade(col, a), b=False, anchor="rm")
        text(d, (560 + w + 20, y), f"{count(t, t0, 1.4, 0, v):.0f}%", 48, c.fade(col, a), anchor="lm")
    d.line((1560, 240, 1560, 640), fill=c.fade(GREY, 0.6), width=3); text(d, (1560, 680), "full price", 32, c.fade(GREY, 0.8), b=False)


def scarf(t, T, d, im, c):
    source(d, c, "Hsee, 1998", t)
    kicker(d, c, "AN OLDER STUDY", t)
    a1 = ease((t - 0.2) / 0.5); a2 = ease((t - 1.2) / 0.5)
    text(d, (620, 380), "$45", 140, c.fade(GOLD, a1)); text(d, (620, 500), "scarf", 56, c.fade(WHITE, a1), b=False)
    text(d, (W // 2, 420), "vs", 60, c.fade(GREY, a2))
    text(d, (1300, 380), "$55", 140, c.fade(WHITE, a2)); text(d, (1300, 500), "coat", 56, c.fade(WHITE, a2), b=False)
    sa = back((t - 2.4) / 0.5)
    if sa > 0: d.rounded_rectangle((620 - 230, 560, 620 + 230, 630), 16, outline=c.fade(GOLD, clamp(sa)), width=4); text(d, (620, 595), "seemed more generous", 34, c.fade(GOLD, clamp(sa)))
    words_in(d, c, (W // 2, 760), "about how the giver looks – not how the receiver feels", 44, t, 3.6, 1.4, WHITE, b=False)


def study2(t, T, d, im, c):
    source(d, c, "Baskin et al., 2014", t)
    kicker(d, c, "STUDIES · GIVERS vs RECEIVERS", t)
    a = ease((t - 0.2) / 0.5)
    box(d, c, W // 2, 470, 0.9, a)
    face(d, c, 520, 440, 1.0, 1, ease((t - 0.8) / 0.4), GOLD); text(d, (520, 560), "GIVER", 40, c.fade(GOLD, ease((t - 0.8) / 0.4)))
    face(d, c, 1400, 440, 1.0, 0, ease((t - 1.4) / 0.4)); text(d, (1400, 560), "RECEIVER", 40, c.fade(WHITE, ease((t - 1.4) / 0.4)))
    words_in(d, c, (W // 2, 740), "same gift · judged on different things", 52, t, 2.0, 1.0, WHITE)


def scale(side):
    def draw(t, T, d, im, c):
        source(d, c, "Baskin et al., 2014", t)
        tilt = ease_io((t - 0.5) / 1.2) * (1 if side == "giver" else -1) * 0.22
        cx, cy = W // 2, 300
        d.polygon([(cx, cy), (cx - 40, cy + 380), (cx + 40, cy + 380)], fill=c.fade(DIM, 1))
        lx, ly = cx - 420 * math.cos(tilt), cy + 420 * math.sin(tilt); rx, ry = cx + 420 * math.cos(tilt), cy - 420 * math.sin(tilt)
        d.line((lx, ly, rx, ry), fill=c.fade(WHITE, 1), width=8)
        for x, y, lab, col in ((lx, ly, "DESIRABLE", GOLD), (rx, ry, "FEASIBLE", WHITE)):
            d.line((x, y, x, y + 120), fill=c.fade(GREY, 1), width=3)
            d.rounded_rectangle((x - 190, y + 120, x + 190, y + 200), 20, fill=c.fade(col, 0.9))
            text(d, (x, y + 160), lab, 44, c.fade(c.bg if col == GOLD else (20, 20, 24), 1))
        if side == "giver":
            kicker(d, c, "GIVERS LEAN TOWARD…", t); words_in(d, c, (W // 2, 790), "how good it is – the nicest, most exciting option", 46, t, 1.6, 1.2, GOLD, b=False)
        else:
            kicker(d, c, "RECEIVERS CARE MORE ABOUT…", t); words_in(d, c, (W // 2, 790), "how easy it is to use", 50, t, 1.6, 0.8, WHITE, b=False)
    return draw


def drive(t, T, d, im, c):
    kicker(d, c, "OUR EXAMPLE", t)
    y = 430; x0, x1 = 300, 1620
    d.line((x0, y, x1, y), fill=c.fade(GREY, ease(t / 0.4)), width=6)
    home = ease((t - 0.2) / 0.4); text(d, (x0, y - 80), "home", 40, c.fade(WHITE, home))
    d.ellipse((x0 - 16, y - 16, x0 + 16, y + 16), fill=c.fade(WHITE, home))
    a1 = ease((t - 0.8) / 0.4); d.ellipse((x0 + 260 - 20, y - 20, x0 + 260 + 20, y + 20), fill=c.fade(WHITE, a1))
    text(d, (x0 + 260, y + 80), "good place · 5 min", 38, c.fade(WHITE, a1), b=False)
    a2 = ease((t - 1.8) / 0.4); d.ellipse((x1 - 24, y - 24, x1 + 24, y + 24), fill=c.fade(GOLD, a2))
    text(d, (x1, y + 80), "famous place · 1 hour", 38, c.fade(GOLD, a2), b=False, anchor="ra")
    car = ease_io(((t - 3.0) % 4.0) / 3.5) if t > 3.0 else 0
    if t > 3.0: d.rounded_rectangle((x0 + (x1 - x0) * car - 40, y - 70, x0 + (x1 - x0) * car + 40, y - 34), 12, fill=c.fade(GOLD, 1))
    words_in(d, c, (W // 2, 700), "one sounds better · the other may get used", 50, t, 3.4, 1.0, WHITE)


def two_friends(t, T, d, im, c):
    source(d, c, "Steffel & LeBoeuf, 2014", t)
    kicker(d, c, "BUYING FOR TWO FRIENDS", t)
    sp = ease_io((t - 1.6) / 1.2)
    person(d, 760, 520, 7, c.fade(WHITE, ease(t / 0.4))); person(d, 1160, 520, 7, c.fade(WHITE, ease(t / 0.4)))
    box(d, c, 760, 240, 0.45, ease((t - 0.5) / 0.4))
    box(d, c, 1160, 240, 0.45, ease((t - 0.7) / 0.4), col=mix(RED, GOLD, sp) if sp > 0 else GOLD)
    words_in(d, c, (W // 2, 740), "different gifts – even when one would suit both", 50, t, 2.2, 1.2, GOLD)


def cards(t, T, d, im, c):
    source(d, c, "Steffel, Williams & LeBoeuf, 2015 · working paper", t)
    kicker(d, c, "FAVORITE-STORE CARD", t)
    for i, (lab, v, col, t0) in enumerate((("GIVERS", 65, GOLD, 0.3), ("RECEIVERS", 26, WHITE, 1.3))):
        cx = 700 + i * 520; a = ease((t - t0) / 0.4)
        ring(d, cx, 430, 150, 0, GOLD, 22, c.fade(DIM, a))
        ring(d, cx, 430, 150, v / 100 * ease_io((t - t0) / 1.4), c.fade(col, a), 22)
        text(d, (cx, 430), f"{count(t, t0, 1.4, 0, v):.0f}%", 80, c.fade(col, a)); text(d, (cx, 640), lab, 44, c.fade(col, a))
    words_in(d, c, (W // 2, 770), "most receivers wanted a card that works anywhere", 46, t, 2.8, 1.2, WHITE, b=False)


def review(t, T, d, im, c):
    source(d, c, "Galak, Givi & Williams, 2016", t)
    kicker(d, c, "A REVIEW OF GIFT RESEARCH", t)
    box(d, c, W // 2, 480, 0.9, ease(t / 0.4), lid=ease_io((t - 1.2) / 1.0))
    for k in range(10):  # sparkle burst = the moment of exchange
        tt = t - 2.0 - k * 0.05
        if 0 < tt < 1.2:
            ang = k / 10 * 2 * math.pi; r = 120 + 260 * ease(tt / 1.2)
            x, y = W // 2 + r * math.cos(ang), 330 + 0.6 * r * math.sin(ang)
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=c.fade(GOLD, 1 - tt / 1.2))
    words_in(d, c, (W // 2, 760), "givers focus on the moment of exchange", 54, t, 1.6, 1.0, GOLD)


def timeline(mode):
    def draw(t, T, d, im, c):
        y = 430; x0, x1 = 260, 1660
        dot_a = ease(t / 0.4)
        line_p = ease_io((t - 0.8) / 2.0) if mode == "own" else 1.0
        lit = mode == "use" and t > 1.0
        fade_line = mode == "flash" and t > 1.6
        lc = GOLD if lit else WHITE
        la = (1 - 0.75 * ease((t - 1.6) / 1.2)) if fade_line else 1
        d.line((x0 + 60, y, x0 + 60 + (x1 - x0 - 60) * line_p, y), fill=c.fade(lc, la), width=12)
        pulse = 1 + (0.25 * math.sin(t * 6) if mode == "flash" else 0)
        r = 40 * pulse
        d.ellipse((x0 - r, y - r, x0 + r, y + r), fill=c.fade(GOLD, dot_a))
        text(d, (x0, y - 90), "OPENING", 40, c.fade(GOLD, dot_a))
        text(d, (x0, y + 90), "givers", 34, c.fade(GOLD, dot_a), b=False)
        for m in range(1, 7):
            mx = x0 + 60 + (x1 - x0 - 60) * m / 6
            if line_p * 6 >= m - 0.01: d.line((mx, y - 22, mx, y + 22), fill=c.fade(lc, la), width=4); text(d, (mx, y + 60), f"month {m}", 30, c.fade(GREY, la), b=False)
        text(d, ((x0 + x1) // 2 + 100, y - 90), "MONTHS OF OWNING IT · receivers", 40, c.fade(lc, la * ease((t - 1.2) / 0.5)))
        if mode == "flash": words_in(d, c, (W // 2, 720), "the part givers rarely see", 56, t, 2.2, 0.8, WHITE)
        if mode == "use": words_in(d, c, (W // 2, 720), "closeness linked to feelings while USING it", 52, t, 1.4, 1.0, GOLD)
        if mode == "own": words_in(d, c, (W // 2, 720), "receivers: what it's worth while they own it", 50, t, 1.8, 1.0, WHITE)
    return draw


def exp_card(t, T, d, im, c):
    source(d, c, "Chan & Mogilner, 2017", t)
    kicker(d, c, "STUDIES · AN EXPERIENCE vs A THING", t)
    icons = (("concert", 560), ("class", 960), ("meal out", 1360))
    for i, (lab, x) in enumerate(icons):
        a = back((t - 0.3 - i * 0.4) / 0.5)
        if a <= 0: continue
        r = 90 * clamp(a)
        d.ellipse((x - r, 380 - r, x + r, 380 + r), outline=c.fade(GOLD, clamp(a)), width=6)
        text(d, (x, 380), ("♪", "✎", "◆")[i], int(80 * clamp(a)) + 1, c.fade(GOLD, clamp(a)))
        text(d, (x, 520), lab, 40, c.fade(WHITE, clamp(a)), b=False)
    hp = ease((t - 2.0) / 0.6)
    if hp > 0:  # two people move closer
        gap = 200 - 120 * hp
        person(d, W // 2 - gap, 640, 4, c.fade(WHITE, hp)); person(d, W // 2 + gap, 640, 4, c.fade(GOLD, hp))
    words_in(d, c, (W // 2, 810), "felt closer to the giver", 50, t, 2.4, 0.8, GOLD)


def survey(t, T, d, im, c):
    source(d, c, "Chan, 2014 · early version of the research", t)
    kicker(d, c, "LAST GIFT GIVEN · SURVEY OF 219 GIVERS", t)
    n = 10
    for k in range(n):
        x = 460 + k * 110; a = ease((t - 0.3 - k * 0.12) / 0.3)
        thing = k < 8
        if a > 0:
            if thing: box(d, c, x, 420, 0.32, a, col=GOLD, bow=False)
            else: text(d, (x, 420), "♪", 80, c.fade(WHITE, a))
    words_in(d, c, (W // 2, 640), "nearly 8 in 10 gave a thing", 76, t, 2.2, 0.8, GOLD)


def answer(t, T, d, im, c):
    kicker(d, c, "THE ANSWER", t)
    wrap_in(d, c, W // 2, 330, "Proud to give", 96, t, 0.1, 0.5, GOLD)
    text(d, (W // 2, 460), "≠", 110, c.fade(WHITE, ease((t - 0.9) / 0.3)))
    wrap_in(d, c, W // 2, 590, "happy to get", 96, t, 1.2, 0.5, WHITE)


def recap(t, T, d, im, c):
    kicker(d, c, "PUTTING IT TOGETHER", t)
    for i, (lab, col, t0) in enumerate((("price · wow · surprise", GOLD, 0.2), ("ease · use · memories", WHITE, 2.6))):
        x = 560 + i * 800
        text(d, (x, 300), ("AT THE OPENING", "THE MONTHS AFTER")[i], 44, c.fade(col, ease((t - t0) / 0.4)))
        words_in(d, c, (x, 420), lab, 50, t, t0 + 0.3, 1.0, col, b=False)
    text(d, (W // 2, 360), "→", 90, c.fade(GREY, ease((t - 2.2) / 0.4)))
    words_in(d, c, (W // 2, 680), "givers picture one moment · receivers live with the gift", 46, t, 4.0, 1.2, WHITE, b=False)


def tryit(t, T, d, im, c):
    kicker(d, c, "ONE IDEA TO TEST", t)
    words_in(d, c, (W // 2, 210), "Picture it a month from now", 84, t, 0.2, 0.9, GOLD)
    box(d, c, 640, 500, 0.7, ease((t - 0.6) / 0.4))
    p = ease_io((t - 1.8) / 1.6)
    d.line((800, 500, 800 + 380 * p, 500), fill=c.fade(GOLD, 1), width=8)
    if p > 0.95: d.polygon([(1190, 480), (1230, 500), (1190, 520)], fill=c.fade(GOLD, 1))
    qa = ease((t - 3.4) / 0.5)
    text(d, (1270, 500), "still useful?", 64, c.fade(WHITE, qa), anchor="lm")
    words_in(d, c, (W // 2, 760), "in their kitchen · their bag · their week", 46, t, 2.2, 1.2, WHITE, b=False)


def end(t, T, d, im, c):
    shimmer_text(d, im, c, (W // 2, 380), "Thanks for watching", 96, t, 0.1)
    box(d, c, W // 2, 620, 0.45, ease(t / 0.5), lid=0.2 + 0.1 * math.sin(t * 2))


def sub(t, T, d, im, c):
    subscribe_short(t, T, d, im, c)


BASE = {"title": 4.0, "picture": 5.0, "giver": 4.0, "receiver": 4.0, "wald": 4.5, "scarf": 5.6, "study2": 3.6, "sg": 3.2,
        "sr": 3.2, "drive": 5.0, "two": 4.0, "cards": 4.6, "review": 3.4, "own": 3.4, "flash": 3.6, "use": 3.0,
        "exp": 3.6, "survey": 3.6, "answer": 2.2, "recap": 5.6, "try": 4.4}
S = {"title": title, "picture": picture, "giver": giver, "receiver": receiver, "wald": wald, "scarf": scarf, "study2": study2,
     "sg": scale("giver"), "sr": scale("receiver"), "drive": drive, "two": two_friends, "cards": cards, "review": review,
     "own": timeline("own"), "flash": timeline("flash"), "use": timeline("use"), "exp": exp_card, "survey": survey,
     "answer": answer, "recap": recap, "try": tryit}
for k, b in BASE.items(): S[k] = stretched(S[k], b)

# scene name → (draw, script line, voice share): chapter openers wrap the first content scene of a chapter
SCENES = {
    "twobox": (stretched(twobox, 2.4), "L1"), "title": (S["title"], "L2"), "picture": (S["picture"], "L4"),
    "ch1": (chapter_opener("01", "The price trap", stretched(ch1, 2.0), hold=1.8), "L6"),
    "giver": (S["giver"], "L7"), "receiver": (S["receiver"], "L8"), "wald": (S["wald"], "L8b+L8c"), "scarf": (S["scarf"], "L9"),
    "ch2": (chapter_opener("02", "Two different gifts", S["study2"], hold=1.8), "L11"),
    "sg": (S["sg"], "L12"), "sr": (S["sr"], "L13"), "drive": (S["drive"], "L14"), "two": (S["two"], "L15b"), "cards": (S["cards"], "L15c"),
    "ch3": (chapter_opener("03", "The moment of opening", S["review"], hold=1.8), "L17"),
    "own": (S["own"], "L18"), "flash": (S["flash"], "L21"), "sub": (sub, "L22"),
    "ch4": (chapter_opener("04", "What keeps working", None, hold=2.4), "L23"),
    "exp": (S["exp"], "L24"), "use": (S["use"], "L26"), "survey": (S["survey"], "L26b"),
    "answer": (S["answer"], "L27"), "recap": (S["recap"], "L28"), "try": (S["try"], "L30"), "end": (end, "L33"),
}


def line_text(key): return " ".join(LINES[k] for k in key.split("+"))


if __name__ == "__main__":
    out = sys.argv[1]; only = sys.argv[2:]; os.makedirs(out, exist_ok=True)
    BG = (17, 17, 20)
    for name, (draw, key) in SCENES.items():
        if only and name not in only: continue
        T = len(line_text(key).split()) / 2.75 + 1.8 + (1.8 if name.startswith('ch') else 0)  # 19 Dec: voice 0.88 (~2.85 w/s); a scene shorter than its line LOOPS in MPT
        if name == "end": T = 7.0
        band = os.path.join(out, f"_{name}_band.mp4"); full = os.path.join(out, f"{name}.mp4")
        render_scene(draw, T, band, bg=BG)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", band, "-vf", f"pad=1920:1080:0:0:color=0x{BG[0]:02x}{BG[1]:02x}{BG[2]:02x},vignette=angle=PI/4.5",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", full], check=True)
        os.remove(band); print(name, round(T, 1), flush=True)
