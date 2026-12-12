"""Long 11 (Mon 14 Dec) – v6 ANIMATED cards (user feedback 12 Dec: no static text that stays long).
Same voice lines as scenes_tue15_v5.py; every card changes state at least every ~3-4 s:
word-by-word reveals, count-ups, icons filling in, a small visual beat per card (TV glow, zzz, heart line, timer).
Usage: python tools/scenes_mon14_v6.py <outdir> [name ...]"""
import math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa
from scenes_tue08_v5 import subscribe_short
from scenes_tue15_v5 import L as L5

PK = "Park et al., 2019 · JAMA Internal Medicine"
DG = "Derrick, Gabriel & Hugenberg, 2009"
TVBLUE = (90, 150, 255)


def source(d, c, s, t):  # override motion_kit: 100 px from the edge, brighter
    if s: text(d, (W - 100, 40), s, 32, c.fade((175, 175, 185), ease(t / 0.8)), b=False, anchor="ra")


# ------------------------------------------------------------------ primitives
def words_in(d, c, xy, s, sz, t, t0, dur, col, b=True, rise=22):
    """Centered line whose words appear one by one between t0 and t0+dur (each rises + fades in)."""
    ws = s.split(); f = F(sz, b)
    sp = d.textlength(" ", font=f); wl = [d.textlength(w, font=f) for w in ws]
    x = xy[0] - (sum(wl) + sp * (len(ws) - 1)) / 2
    for i, w in enumerate(ws):
        a = ease((t - t0 - dur * i / max(1, len(ws))) / 0.35)
        if a > 0: d.text((x, xy[1] + rise * (1 - a)), w, font=f, fill=c.fade(col, a), anchor="lm")
        x += wl[i] + sp


def wrap_in(d, c, cx, y, s, sz, t, t0, dur, col, maxw=1600, b=True, lh=None):
    lines = wrap(d, s, sz, maxw, b); lh = lh or int(sz * 1.25)
    n = sum(len(l.split()) for l in lines); k = 0
    for i, ln in enumerate(lines):
        m = len(ln.split())
        words_in(d, c, (cx, y + i * lh), ln, sz, t, t0 + dur * k / n, dur * m / n, col, b)
        k += m
    return y + len(lines) * lh


def kicker(d, c, s, t, y=110):
    if s: text(d, (W // 2, y), s, 34, c.fade(GREY, ease(t / 0.5)))


def count(t, t0, dur, v0, v1): return v0 + (v1 - v0) * ease_io((t - t0) / dur)


def tv(d, c, cx, cy, s, t, on=1.0, a=1.0):
    """Old TV: screen glows and flickers when on."""
    w, h = 190 * s, 130 * s
    if on > 0:
        fl = 0.75 + 0.25 * math.sin(t * 9.1) * math.sin(t * 3.7)
        for k in range(6, 0, -1):
            r = k * 26 * s
            d.rounded_rectangle((cx - w - r, cy - h - r, cx + w + r, cy + h + r), int(30 * s + r),
                                fill=c.fade(TVBLUE, a * on * fl * 0.05))
    d.rounded_rectangle((cx - w - 14 * s, cy - h - 14 * s, cx + w + 14 * s, cy + h + 14 * s), int(26 * s), fill=c.fade((52, 52, 60), a))
    scr = mix(TVBLUE, (20, 20, 26), clamp(on * (0.55 + 0.25 * math.sin(t * 5.3)))) if on > 0 else (20, 20, 26)
    d.rounded_rectangle((cx - w, cy - h, cx + w, cy + h), int(18 * s), fill=c.fade(scr, a))
    d.line((cx - 60 * s, cy + h + 14 * s, cx - 90 * s, cy + h + 60 * s), fill=c.fade((52, 52, 60), a), width=int(8 * s))
    d.line((cx + 60 * s, cy + h + 14 * s, cx + 90 * s, cy + h + 60 * s), fill=c.fade((52, 52, 60), a), width=int(8 * s))


def zzz(d, c, x, y, t, t0=0.0, a=1.0, col=GOLD):
    for k in range(3):
        p = ((t - t0) * 0.55 + k / 3) % 1
        if t < t0: continue
        al = a * math.sin(math.pi * p)
        text(d, (x + 40 * k + 30 * p, y - 140 * p), "z", int(34 + 14 * k), c.fade(col, al))


def sleeper(d, c, x, y, s, t, awake=0.0, a=1.0, col=WHITE):
    """Head on a pillow under a blanket; eyes closed (line) or open (dots)."""
    d.rounded_rectangle((x - 150 * s, y + 10 * s, x + 20 * s, y + 70 * s), int(30 * s), fill=c.fade((70, 70, 82), a))      # pillow
    d.ellipse((x - 110 * s, y - 60 * s, x - 10 * s, y + 40 * s), fill=c.fade(col, a))                                       # head
    d.rounded_rectangle((x - 40 * s, y - 10 * s, x + 330 * s, y + 90 * s), int(40 * s), fill=c.fade(GOLD, a * 0.85))       # blanket
    ex = x - 45 * s
    if awake > 0.5:
        for dx in (0, 26):
            d.ellipse((ex + dx * s - 6 * s, y - 20 * s, ex + dx * s + 6 * s, y - 8 * s), fill=c.bg)
    else:
        for dx in (0, 26):
            d.arc((ex + dx * s - 9 * s, y - 24 * s, ex + dx * s + 9 * s, y - 8 * s), 20, 160, fill=c.bg, width=int(4 * s))


def bubble(d, c, x, y, r, a, col=WHITE):
    d.ellipse((x - r * 1.5, y - r, x + r * 1.5, y + r), outline=c.fade(col, a), width=4)
    d.ellipse((x - r * 1.4 - 30, y + r * 0.9, x - r * 1.4, y + r * 0.9 + 30), outline=c.fade(col, a), width=3)
    d.ellipse((x - r * 1.7 - 18, y + r * 1.3 + 14, x - r * 1.7, y + r * 1.3 + 32), outline=c.fade(col, a), width=3)


def stamp(d, c, xy, s, t, t0, col=GOLD, sz=48):
    p = (t - t0) / 0.35
    if p <= 0: return
    sc = 1 + 0.6 * (1 - ease(p)); a = ease(p)
    f = F(int(sz * sc)); tw = d.textlength(s, font=f)
    d.rounded_rectangle((xy[0] - tw / 2 - 24, xy[1] - sz * sc * 0.75, xy[0] + tw / 2 + 24, xy[1] + sz * sc * 0.75), 12,
                        outline=c.fade(col, a), width=5)
    d.text(xy, s, font=f, fill=c.fade(col, a), anchor="mm")


def bar(d, c, x, y, w, h, frac, col, a=1.0, label=None, lab_col=WHITE):
    d.rounded_rectangle((x, y, x + w, y + h), 10, fill=c.fade((40, 40, 48), a))
    if frac > 0.01: d.rounded_rectangle((x, y, x + max(20, w * frac), y + h), 10, fill=c.fade(col, a))
    if label: text(d, (x - 24, y + h / 2), label, 38, c.fade(lab_col, a), b=False, anchor="rm")


def heart_line(d, c, x0, y, w, t, speed, col, a=1.0, amp=60):
    pts = []
    for i in range(0, int(w), 6):
        ph = (i / w * 4 * speed - t * speed) % 1
        v = 0
        if 0.10 < ph < 0.13: v = -0.3
        elif 0.13 < ph < 0.16: v = 1.0
        elif 0.16 < ph < 0.19: v = -0.5
        pts.append((x0 + i, y - amp * v))
    d.line(pts, fill=c.fade(col, a), width=5)


# ------------------------------------------------------------------ scenes
def title(t, T, d, im, c):
    kicker(d, c, "THE QUESTION", t, 150)
    gold_rule(d, c, W // 2, 195, 180, (t - 0.1) / 0.6, 2)
    shimmer_text(d, im, c, (W // 2, 320), "Why does the TV", 96, t, 0.25)
    shimmer_text(d, im, c, (W // 2, 440), "feel like company?", 96, t, 0.55)
    # beat 2: the TV fades in and keeps flickering; beat 3: the sleeper and zzz
    a = ease((t - 1.8) / 0.6)
    if a > 0:
        tv(d, c, 620, 680, 0.55, t, 1, a)
        sleeper(d, c, 1180, 680, 0.8, t, 0, ease((t - 2.6) / 0.6))
        zzz(d, c, 1180, 600, t, 3.2, ease((t - 3.2) / 0.5))


def q(t, T, d, im, c):
    kicker(d, c, "THE QUESTION", t)
    wrap_in(d, c, W // 2, 230, "Not watching –", 92, t, 0.1, 0.7, GOLD)
    wrap_in(d, c, W // 2, 340, "so why does it help?", 92, t, 0.9, 0.9, GOLD)
    # beat: dark room – the TV switches OFF, the sleeper's eyes pop open, a "?" bounces
    off = t > T * 0.5
    tv(d, c, 640, 640, 0.55, t, 0 if off else 1, ease((t - 0.4) / 0.5))
    sleeper(d, c, 1150, 640, 0.8, t, 1 if off and t > T * 0.5 + 0.4 else 0, ease((t - 0.4) / 0.5))
    if off:
        qa = back((t - T * 0.5 - 0.6) / 0.5)
        if qa > 0: text(d, (1450, 520 - 20 * math.sin(t * 4)), "?", int(90 * clamp(qa)) + 1, c.fade(GOLD, clamp(qa)))
        words_in(d, c, (W // 2, 800), "quiet, dark room → harder to fall asleep?", 44, t, T * 0.5 + 0.2, 1.2, WHITE, b=False)
    else:
        zzz(d, c, 1150, 560, t, 1.0, 1.0)


def poll(t, T, d, im, c):
    source(d, c, "Gradisar et al., 2013 · Sleep in America poll", t)
    kicker(d, c, "US POLL · 1,508 PEOPLE", t)
    # 10 people appear one by one, then 6 light up gold as the number counts up
    for i in range(10):
        x = W // 2 + (i - 4.5) * 140
        a = ease((t - 0.2 - i * 0.12) / 0.3)
        lit = i < int(count(t, 2.0, 1.8, 0, 6) + 0.001)
        if a > 0:
            person(d, x, 300 + int(14 * (1 - a)), 4.0, c.fade(GOLD if lit else DIM, a))
            if lit: tv(d, c, x, 210, 0.12, t + i, 1, a)
    n = int(round(count(t, 2.0, 1.8, 0, 6)))
    if t > 1.9: text(d, (W // 2, 540), f"{n} in 10", 96, c.fade(GOLD, ease((t - 1.9) / 0.3)))
    wrap_in(d, c, W // 2, 660, "watched TV in the hour before bed,", 44, t, 4.0, 1.0, WHITE, b=False)
    wrap_in(d, c, W // 2, 720, "a few nights a week or more", 44, t, 5.0, 0.8, WHITE, b=False)


def icons(t, T, d, im, c):
    source(d, c, PK, t)
    kicker(d, c, "43,722 WOMEN · HOW THEY SLEPT", t)
    for i in range(9):
        x = W // 2 + (i - 4) * 150; a = ease((t - 0.2 - i * 0.15) / 0.3)
        lit = i == 4 and t > 2.0
        if a > 0: person(d, x, 330 + int(14 * (1 - a)), 4.2, c.fade(GOLD if lit else DIM, a))
    if t > 2.0:  # the lit one gets a small glowing TV beside it, everyone else dims a little
        tv(d, c, W // 2, 175, 0.18, t, 1, ease((t - 2.0) / 0.4))
        text(d, (W // 2, 540), "about 1 in 9", 84, c.fade(GOLD, ease((t - 2.2) / 0.4)))
    if t > 3.4:
        v = count(t, 3.4, 1.2, 0, 11.7)
        words_in(d, c, (W // 2, 650), "light or TV on in the room", 46, t, 3.4, 0.8, WHITE, b=False)
        text(d, (W // 2, 730), f"{v:.1f}%", 56, c.fade(GOLD2, ease((t - 3.4) / 0.4)))


def lonely(t, T, d, im, c):
    source(d, c, DG, t)
    kicker(d, c, "STUDY · 701 STUDENTS", t)
    # beat 1: a grey figure alone, a small rain cloud; beat 2: the TV switches on → figure turns gold, a heart pops
    on = ease((t - 2.0) / 0.5)
    person(d, 760, 430, 6, c.fade(mix(GOLD, DIM, on), ease(t / 0.4)))
    if on < 1:
        ca = (1 - on) * ease((t - 0.3) / 0.4)
        d.ellipse((690, 210, 830, 270), fill=c.fade(GREY, ca))
        for k in range(4):
            yy = 280 + ((t * 120 + k * 30) % 90)
            d.line((710 + k * 30, yy, 705 + k * 30, yy + 18), fill=c.fade(TVBLUE, ca), width=3)
    tv(d, c, 1160, 420, 0.7, t, on, ease((t - 1.2) / 0.5))
    if on > 0:
        hb = back((t - 2.4) / 0.4); hy = 250 - 10 * math.sin(t * 5)
        if hb > 0:
            s = 22 * clamp(hb)
            d.ellipse((930 - s * 2, hy - s, 930, hy + s), fill=c.fade(RED, clamp(hb)))
            d.ellipse((930, hy - s, 930 + s * 2, hy + s), fill=c.fade(RED, clamp(hb)))
            d.polygon([(930 - s * 2, hy + 4), (930 + s * 2, hy + 4), (930, hy + s * 2.6)], fill=c.fade(RED, clamp(hb)))
    words_in(d, c, (W // 2, 660), "Lonely → a favorite show", 72, t, 0.4, 1.4, GOLD)
    words_in(d, c, (W // 2, 760), "one of the top 2 things they do", 44, t, 3.2, 1.0, WHITE, b=False)


def s3(t, T, d, im, c):
    source(d, c, DG + ", Study 3", t)
    kicker(d, c, "EXPERIMENT · 116 PEOPLE", t)
    words_in(d, c, (W // 2, 210), "After a fight: write about your favorite show", 54, t, 0.2, 1.4, GOLD)
    # two arrows point down: a long one (comparison) and a short one (favorite show) – direction only, no scale
    a = ease((t - 1.5) / 0.4); drop = ease_io((t - 2.6) / 2.0)
    for x, ln, col, lab in ((720, 300, GREY, "comparison group"), (1200, 130, GOLD, "favorite show")):
        y0 = 320; y1 = y0 + 40 + ln * drop
        if a > 0:
            text(d, (x, 290), lab, 40, c.fade(col, a), b=False)
            d.line((x, y0, x, y1), fill=c.fade(col, a), width=14)
            d.polygon([(x - 30, y1), (x + 30, y1), (x, y1 + 40)], fill=c.fade(col, a))
    text(d, (960, 420), "MOOD ↓", 36, c.fade(GREY, a))
    words_in(d, c, (W // 2, 760), "mood and self-esteem dropped less", 50, t, 5.0, 1.0, WHITE, b=False)


def s4(t, T, d, im, c):
    source(d, c, DG + ", Study 4", t)
    kicker(d, c, "EXPERIMENT · 193 PEOPLE", t)
    words_in(d, c, (W // 2, 200), "Think of a favorite show…", 72, t, 0.2, 1.2, GOLD)
    # rejection words float up, then fade & blur out once the show is "on"
    show = ease((t - 2.4) / 1.2)
    for i, w in enumerate(("rejected", "alone", "left out", "ignored")):
        a = ease((t - 0.8 - i * 0.3) / 0.4) * (1 - 0.8 * show)
        x = 520 + i * 300; y = 420 + 30 * math.sin(t * 1.3 + i)
        if a > 0: text(d, (x, y), w, 54, c.fade(mix(GREY, WHITE, show), a), b=False)
    tv(d, c, W // 2, 300, 0.3, t, show, show)
    words_in(d, c, (W // 2, 660), "rejection words came to mind less easily", 48, t, 3.6, 1.2, WHITE, b=False)


def surr(t, T, d, im, c):
    source(d, c, DG, t)
    kicker(d, c, "SOCIAL SURROGACY", t)
    # two figures inside the TV "step out" and stand next to the viewer
    tv(d, c, 700, 380, 0.9, t, 1, ease(t / 0.4))
    out = ease_io((t - 1.6) / 1.4)
    for k, dx in enumerate((-60, 60)):
        x = 700 + dx + out * (420 + k * 120); y = 400 + out * 20
        person(d, x, y, 3.2 + 1.6 * out, c.fade(GOLD, 1))
    person(d, 1560, 420, 4.8, c.fade(WHITE, ease((t - 1.0) / 0.4)))
    words_in(d, c, (W // 2, 680), "Familiar characters ≈ people you know", 66, t, 0.5, 1.6, GOLD)


def zoc(t, T, d, im, c):
    source(d, c, "Zoccola, Dickerson & Lam, 2009", t)
    kicker(d, c, "STUDY · 70 PEOPLE", t)
    # a replay loop spins around a speech podium; then a clock's hand keeps going (longer to fall asleep)
    cx, cy = 650, 380; a = ease(t / 0.4)
    ang = t * 3.2
    d.arc((cx - 130, cy - 130, cx + 130, cy + 130), math.degrees(ang), math.degrees(ang) + 280, fill=c.fade(GOLD, a), width=10)
    ax, ay = cx + 130 * math.cos(ang), cy + 130 * math.sin(ang)
    d.polygon([(ax - 18, ay), (ax + 18, ay), (ax, ay + 26)], fill=c.fade(GOLD, a))
    d.rounded_rectangle((cx - 50, cy - 10, cx + 50, cy + 70), 8, fill=c.fade(DIM, a)); person(d, cx, cy - 40, 2.4, c.fade(WHITE, a))
    words_in(d, c, (cx, cy + 190), "replay… replay…", 40, t, 0.6, 1.0, GREY, b=False)
    ca = ease((t - 2.2) / 0.4); kx, ky = 1300, 380
    if ca > 0:
        d.ellipse((kx - 140, ky - 140, kx + 140, ky + 140), outline=c.fade(WHITE, ca), width=6)
        hand = -math.pi / 2 + (t - 2.2) * 2.4
        d.line((kx, ky, kx + 110 * math.cos(hand), ky + 110 * math.sin(hand)), fill=c.fade(GOLD, ca), width=8)
        d.line((kx, ky, kx + 70 * math.cos(hand / 12), ky + 70 * math.sin(hand / 12)), fill=c.fade(WHITE, ca), width=8)
    words_in(d, c, (W // 2, 660), "Replaying a stressful moment", 64, t, 0.3, 1.2, GOLD)
    words_in(d, c, (W // 2, 750), "linked to taking longer to fall asleep", 44, t, 3.0, 1.0, WHITE, b=False)


def hp(t, T, d, im, c):
    source(d, c, "Harvey & Payne, 2002", t)
    kicker(d, c, "SLEEP STUDY · 41 PEOPLE", t)
    # a thought bubble draws a calm scene stroke by stroke; then the sleeper's zzz arrive sooner
    a = ease(t / 0.4); bx, by = 820, 330
    bubble(d, c, bx, by, 150, a)
    p = clamp((t - 0.6) / 2.4)
    if p > 0:   # hills, sun, a tree – drawn progressively
        d.arc((bx - 200, by + 10, bx + 60, by + 230), 200, 200 + 140 * clamp(p / 0.4), fill=c.fade(GREEN, 1), width=8)
        if p > 0.35: d.arc((bx - 40, by + 30, bx + 220, by + 250), 200, 200 + 140 * clamp((p - 0.35) / 0.35), fill=c.fade(GREEN, 1), width=8)
        if p > 0.65:
            r = 40 * ease((p - 0.65) / 0.35); d.ellipse((bx + 60 - r, by - 80 - r, bx + 60 + r, by - 80 + r), fill=c.fade(GOLD, 1))
    sa = ease((t - 2.8) / 0.5)
    if sa > 0:
        sleeper(d, c, 1360, 420, 0.75, t, 0, sa); zzz(d, c, 1360, 340, t, 3.2, sa)
    words_in(d, c, (W // 2, 660), "Picture a scene in detail", 66, t, 0.3, 1.2, GOLD)
    words_in(d, c, (W // 2, 750), "fell asleep sooner than with no instructions", 44, t, 3.4, 1.2, WHITE, b=False)


def rr(t, T, d, im, c):
    source(d, c, PK, t)
    kicker(d, c, "OVER ~6 YEARS · GAINED 11 LB (5 KG) OR MORE", t)
    # raw bars grow first, then the adjusted number counts up, then the stamp
    a = ease((t - 0.3) / 0.4)
    bar(d, c, 760, 200, 800, 60, count(t, 0.6, 1.6, 0, 0.156 / 0.25), GREY, a, "no light (raw 15.6%)")
    bar(d, c, 760, 290, 800, 60, count(t, 0.6, 1.6, 0, 0.215 / 0.25), GOLD, a, "light or TV on (raw 21.5%)", GOLD)
    if t > 2.6:
        v = int(round(count(t, 2.6, 1.4, 0, 17)))
        shimmer_text(d, im, c, (W // 2, 470), f"{v}% more likely", 104, t, 2.6)
        words_in(d, c, (W // 2, 580), "after allowing for other differences", 44, t, 3.4, 1.0, WHITE, b=False)
    stamp(d, c, (W // 2, 720), "A LINK, NOT A CAUSE", t, max(5.0, T - 3.0))


def link(t, T, d, im, c):
    source(d, c, PK, t)
    kicker(d, c, "A LINK, NOT A CAUSE", t)
    # a 6-year timeline draws across; then "?" marks pop up beside the arrow = other explanations
    y = 330; x0, x1 = 360, 1560; p = ease_io((t - 0.3) / 2.2)
    d.line((x0, y, x0 + (x1 - x0) * p, y), fill=c.fade(GOLD, 1), width=6)
    for k in range(7):
        xx = x0 + (x1 - x0) * k / 6
        if p * 6 >= k - 0.01:
            d.ellipse((xx - 10, y - 10, xx + 10, y + 10), fill=c.fade(GOLD, 1))
            text(d, (xx, y + 50), f"yr {k}", 32, c.fade(GREY, 1), b=False)
    words_in(d, c, (W // 2, 210), "Survey over ~6 years", 70, t, 0.2, 1.0, GOLD)
    for k, (qx, qy) in enumerate(((560, 480), (960, 500), (1360, 470))):
        qa = back((t - 3.0 - k * 0.4) / 0.4)
        if qa > 0: text(d, (qx, qy + 8 * math.sin(t * 3 + k)), "?", int(80 * clamp(qa)) + 1, c.fade(WHITE, clamp(qa)))
    words_in(d, c, (W // 2, 680), "other explanations not ruled out", 50, t, 3.4, 1.0, WHITE, b=False)


def mason(t, T, d, im, c):
    source(d, c, "Mason et al., 2022 · PNAS", t)
    kicker(d, c, "ONE NIGHT · ROOM LIGHT", t)
    # heart line runs: dim night (slow) vs room light (faster); then the sleeper gives a thumbs-up = "slept the same"
    a = ease(t / 0.4)
    text(d, (300, 260), "dim light", 36, c.fade(GREY, a), b=False, anchor="lm")
    heart_line(d, c, 520, 270, 1100, t, 0.9, GREY, a, 40)
    la = ease((t - 1.2) / 0.4)
    text(d, (300, 400), "room light", 36, c.fade(GOLD, la), b=False, anchor="lm")
    heart_line(d, c, 520, 410, 1100, t, 1.25, GOLD, la, 40)
    words_in(d, c, (W // 2, 540), "Heart rate higher all night", 66, t, 1.4, 1.0, GOLD)
    sa = ease((t - 3.2) / 0.4)
    if sa > 0:
        sleeper(d, c, 560, 690, 0.6, t, 1, sa)
        words_in(d, c, (1180, 700), "…but felt they slept the same", 46, t, 3.4, 1.0, WHITE, b=False)


def answer(t, T, d, im, c):
    kicker(d, c, "THE ANSWER", t)
    wrap_in(d, c, W // 2, 260, "Not watching –", 88, t, 0.1, 0.6, GOLD)
    wrap_in(d, c, W // 2, 370, "so why does it help?", 88, t, 0.7, 0.8, GOLD)
    tv(d, c, W // 2, 640, 0.55, t, 1, ease((t - 1.2) / 0.5))
    zzz(d, c, W // 2 + 160, 560, t, 1.8, ease((t - 1.8) / 0.4))


def recap(t, T, d, im, c):
    kicker(d, c, "PUTTING THE STUDIES TOGETHER", t, 100)
    # COMPANY (TV + figure) + SOMETHING TO FOLLOW (story dots) = easier to drift off (zzz)
    a1 = ease((t - 0.2) / 0.5); a2 = ease((t - 2.0) / 0.5); a3 = ease((t - 4.0) / 0.5)
    tv(d, c, 420, 330, 0.5, t, 1, a1); person(d, 620, 340, 3.2, c.fade(GOLD, a1))
    shimmer_text(d, im, c, (500, 520), "COMPANY", 64, t, 0.3)
    text(d, (820, 340), "+", 80, c.fade(WHITE, a2))
    for k in range(5):
        p = ease((t - 2.1 - k * 0.15) / 0.3)
        if p > 0: d.ellipse((990 + k * 60 - 14, 340 - 14 + 20 * math.sin(t * 2 + k), 990 + k * 60 + 14, 340 + 14 + 20 * math.sin(t * 2 + k)), fill=c.fade(GOLD, p))
    shimmer_text(d, im, c, (1110, 520), "SOMETHING TO FOLLOW", 56, t, 2.2)
    text(d, (1420, 340), "=", 80, c.fade(WHITE, a3))
    if a3 > 0: sleeper(d, c, 1600, 360, 0.55, t, 0, a3); zzz(d, c, 1600, 300, t, 4.2, a3)
    words_in(d, c, (W // 2, 700), "easier to drift off", 64, t, 4.4, 0.8, WHITE)


def tryit(t, T, d, im, c):
    kicker(d, c, "ONE IDEA TO TRY TONIGHT", t)
    words_in(d, c, (W // 2, 210), "The sleep timer", 96, t, 0.2, 0.8, GOLD)
    # timer counts down fast, the TV dims and goes dark, the sleeper keeps sleeping
    left = max(0.0, 30 - count(t, 2.0, max(2.0, T - 5.0), 0, 30))
    on = clamp(left / 6)
    tv(d, c, 760, 470, 0.65, t, on, ease((t - 0.6) / 0.5))
    if t > 1.2: text(d, (760, 470), f"{int(left):02d}:{int((left % 1) * 60):02d}", 64, c.fade(WHITE if on > 0.05 else GREY, ease((t - 1.2) / 0.4)))
    sleeper(d, c, 1250, 500, 0.8, t, 0, ease((t - 0.8) / 0.5)); zzz(d, c, 1250, 420, t, 1.4, 1)
    words_in(d, c, (W // 2, 720), "company while you drift off · dark once you're asleep", 44, t, 2.4, 1.6, WHITE, b=False)


def end(t, T, d, im, c):
    shimmer_text(d, im, c, (W // 2, 380), "Thanks for watching", 96, t, 0.1)
    tv(d, c, W // 2, 600, 0.4, t, 1 - ease((t - 1.5) / 1.5), ease(t / 0.5))
    zzz(d, c, W // 2 + 120, 540, t, 2.2, ease((t - 2.2) / 0.4))


def sub(t, T, d, im, c):
    subscribe_short(t, T, d, im, c)
    gold_rule(d, c, W // 2, 750, 170, (t - 3.6) / 0.6, 4)            # beat 2: "every week" gets underlined
    for k in range(2):                                                   # beat 3: the bell pulses again every 3 s (silent)
        tt = ((t - 5.0) % 3.0) - k * 0.3 if t > 5.0 else -1
        if 0 < tt < 1.2:
            rr = 120 + 220 * ease(tt / 1.2)
            d.ellipse((1330 - rr, 330 - rr, 1330 + rr, 330 + rr), outline=c.fade(GOLD, 0.6 * (1 - tt / 1.2)), width=4)


def follow(t, T, d, im, c):
    """L23 (review 12 Dec: replaces 11 s of TV static): the TV sends an easy 'story' (gold dots) toward the sleeper;
    the day's worries around the head fade out as the story arrives. Caption says it is our reading, not measured."""
    kicker(d, c, "OUR READING · NOT TESTED WITH A TV", t)
    tv(d, c, 520, 420, 0.7, t, 1, ease(t / 0.4))
    sleeper(d, c, 1280, 470, 0.9, t, 0, ease((t - 0.3) / 0.4))
    hx, hy = 1225, 420
    for k in range(9):                       # story dots flow TV → head, a gentle wave
        p = ((t * 0.35) + k / 9) % 1
        if t < 1.0 + k * 0.2: continue
        x = 700 + (hx - 120 - 700) * p; y = 420 - 60 * math.sin(p * math.pi) + 12 * math.sin(t * 3 + k)
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=c.fade(GOLD, math.sin(math.pi * p)))
    calm = ease_io((t - 3.0) / 3.0)
    for i, (w, dx, dy) in enumerate((("that meeting", -120, -230), ("what you said", 200, -170), ("tomorrow", 330, -80))):
        a = ease((t - 0.4 - i * 0.3) / 0.4) * (1 - calm)
        if a > 0: text(d, (hx + dx, hy + dy + 6 * math.sin(t * 2 + i)), w, 40, c.fade(WHITE, a), b=False)
    if calm > 0.6: zzz(d, c, 1280, 400, t, 6.0, ease((t - 6.0) / 0.5))
    words_in(d, c, (W // 2, 720), "an easy story to follow → less room for worries", 50, t, 1.2, 1.6, GOLD)


def ch(num, title_s, then, hold=2.0):
    return chapter_opener(num, title_s, then, hold=hold)


DRAW = {"title": title, "q": q, "poll": poll, "icons": icons, "ch1": ch("01", "It feels like company", lonely), "s3": s3, "s4": s4,
        "surr": surr, "ch2": chapter_opener("02", "Something to follow", None, hold=1.7),
        "zoc": zoc, "hp": hp, "ch3": chapter_opener("03", "The catch you don't feel", None, hold=1.7), "rr": rr, "link": link,
        "mason": mason, "sub": sub, "answer": answer, "recap": recap, "try": tryit, "end": end, "follow": follow}
# Beats were designed on a short clock; stretch each scene so its LAST beat lands at ~80% of the voice line
# (reveals then follow the narration; the final state holds only ~20% of T, ~2-3 s). Flicker/zzz/drift keep moving.
BASE = {"title": 4.0, "poll": 6.5, "icons": 5.0, "s3": 6.5, "s4": 5.2, "surr": 3.6, "zoc": 4.5, "hp": 5.0, "rr": 6.0,
        "link": 4.8, "mason": 4.8, "answer": 2.6, "recap": 5.4, "end": 3.0}


def stretched(fn, base):
    def draw(t, T, d, im, c):
        # first second at normal speed (content appears immediately), the rest stretched so the last beat lands at ~0.8 T
        if 0.8 * T <= base or t <= 1.0: return fn(t, T, d, im, c)
        k = (base - 1.0) / (0.8 * T - 1.0)
        fn(1.0 + (t - 1.0) * k, base / 0.8, d, im, c)
    return draw


def ch_stretch(num, title_s, fn, base, hold=2.0):
    def draw(t, T, d, im, c):
        chapter_opener(num, title_s, stretched(fn, base), hold=hold)(t, T, d, im, c)
    return draw


for k, b in BASE.items(): DRAW[k] = stretched(DRAW[k], b)
DRAW["ch1"] = ch_stretch("01", "It feels like company", lonely, 4.4)
L = {k: (DRAW[k], L5[k][1]) for k in L5}
L["follow"] = (stretched(follow, 7.0), "A TV on low may work a bit like that, giving your attention an easy story to follow so the worries get less room. That part is our reading of these studies – nobody measured it with a TV.")

if __name__ == "__main__":
    from scenes_tue08_v5 import dur_for
    out = sys.argv[1]; only = sys.argv[2:]; os.makedirs(out, exist_ok=True)
    BG = (17, 17, 20)
    for name, (draw, line) in L.items():
        if only and name not in only: continue
        T = dur_for(line) / 0.92 + 1.5   # job voice_rate 0.92 → lines run ~9% longer than WPS assumes
        band = os.path.join(out, f"_{name}_band.mp4"); full = os.path.join(out, f"{name}.mp4")
        render_scene(draw, T, band, bg=BG)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", band, "-vf", f"pad=1920:1080:0:0:color=0x{BG[0]:02x}{BG[1]:02x}{BG[2]:02x},vignette=angle=PI/4.5",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", full], check=True)
        os.remove(band); print(name, round(T, 1), flush=True)
