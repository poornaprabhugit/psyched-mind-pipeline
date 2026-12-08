"""Tue 8 Dec detox long – animated upgrade (user, 8 Dec 10:10). Replaces every static card in the approved final video
with a motion-kit scene, ONLY in the band above the burned-in subtitles (y < 880) – voice, captions and stock clips
stay exactly as reviewed. Adds the subscribe + bell scene with a soft chime.
Numbers only from the script / memory/facts.md. Pattern-only diagrams say so.
Usage: python tools/upgrade_tue08.py <final.mp4> <workdir> <out.mp4> [scene ...]"""
import json, math, os, random, subprocess, sys
import numpy as np
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa

WI, AL, HU, HH = "Wilson et al. (2014)", "Allcott et al. (2020)", "Hunt et al. (2018)", "Harvard Health (2020)"


def claim(t, T, d, im, c):
    labels = ["fun", "drains you", "stop it all", "brain resets"]
    bw, gap = 350, 90; x0 = (W - (4 * bw + 3 * gap)) // 2
    for i, lb in enumerate(labels):
        q = ease((t - i * 0.45) / 0.5)
        if q <= 0: continue
        x = x0 + i * (bw + gap); y = 360 + int(30 * (1 - q))
        d.rounded_rectangle((x, y, x + bw, y + 150), 26, outline=c.fade(GOLD, q), width=5)
        text(d, (x + bw // 2, y + 75), lb, 44, c.fade(WHITE, q))
        if i < 3 and q > 0.8:
            ax = x + bw + 12; d.line((ax, y + 75, ax + gap - 24, y + 75), fill=c.fade(GREY, q), width=5)
            d.polygon([(ax + gap - 26, y + 62), (ax + gap - 8, y + 75), (ax + gap - 26, y + 88)], fill=c.fade(GREY, q))
    # a gold spark travelling along the chain, then looping
    if t > 1.9:
        u = ((t - 1.9) / 1.6) % 1
        px = x0 + u * (4 * bw + 3 * gap); py = 435
        for k in range(6):
            rr = 14 - k * 2
            d.ellipse((px - k * 14 - rr, py - rr, px - k * 14 + rr, py + rr), fill=c.fade(GOLD, 0.9 - k * 0.14))
    text(d, (W // 2, 640), "the claim", 38, c.fade(GREY, ease((t - 1.6) / 0.5)), b=False)


def fasting2(t, T, d, im, c):
    source(d, c, "Cleveland Clinic", t)
    text(d, (W // 2, 250), "A FEW YEARS AGO · A BLOG POST", 34, c.fade(GREY, ease(t / 0.5)))
    # a little 'post' panel slides up
    q = back(t / 0.7); y = 330 + int(60 * (1 - q))
    d.rounded_rectangle((460, y, 1460, y + 220), 24, fill=c.fade((32, 32, 38), ease(t / 0.4)), outline=c.fade(DIM, ease(t / 0.4)), width=3)
    shimmer_text(d, im, c, (W // 2, y + 110), "“Dopamine Fasting 2.0”", 80, t, 0.2)
    text(d, (W // 2, 640), "an old idea with a catchy name", 46, c.fade(WHITE, ease((t - 0.7) / 0.5)), b=False)


def tank(t, T, d, im, c):
    # left: a tank that drains and refills (✗)   right: a steady live signal (✓)
    cx = 560; x0, x1, y0, y1 = cx - 130, cx + 130, 250, 560
    d.rounded_rectangle((x0, y0, x1, y1), 30, outline=c.fade(WHITE, ease(t / 0.5)), width=6)
    lvl = 0.5 + 0.45 * math.cos(t * 1.6)
    top = y1 - 12 - (y1 - y0 - 24) * lvl
    d.rounded_rectangle((x0 + 12, top, x1 - 12, y1 - 12), 18, fill=c.fade((120, 120, 130), 0.7))
    text(d, (cx, 640), "a tank you drain and refill", 44, c.fade(WHITE, ease((t - 0.3) / 0.5)))
    if t > 1.2: text(d, (cx, 175), "✗", 120, c.fade(RED, ease((t - 1.2) / 0.3)))
    d.line((W // 2, 200, W // 2, 700), fill=c.fade(DIM, 0.8), width=3)
    # right: continuous pulse line scrolling
    rx0, rx1, ry = 1060, 1700, 410
    pts = []
    for i in range(160):
        x = rx0 + (rx1 - rx0) * i / 159
        ph = (i / 159) * 6 - t * 2.2
        y = ry - 70 * math.exp(-((ph % 1.5) - 0.75) ** 2 / 0.02) + 10 * math.sin(ph * 5)
        pts.append((x, y))
    k = int(len(pts) * ease((t - 0.4) / 0.8))
    if k > 2: d.line(pts[:k], fill=c.fade(GOLD, 1), width=7, joint="curve")
    text(d, (1380, 640), "a signal your brain makes all day", 44, c.fade(WHITE, ease((t - 0.7) / 0.5)))
    if t > 1.6: text(d, (1380, 175), "✓", 120, c.fade(GREEN, ease((t - 1.6) / 0.3)))


def quote(t, T, d, im, c):
    source(d, c, HH, t)
    text(d, (W // 2, 210), "HARVARD HEALTH", 34, c.fade(GREY, ease(t / 0.5)))
    words = "“very little to do with either fasting or dopamine”".split()
    lines = [words[:4], words[4:]]
    n = int(len(words) * clamp((t - 0.2) / 2.4)) + 1
    k = 0
    for li, ws in enumerate(lines):
        shown = []
        for w in ws:
            if k < n: shown.append(w)
            k += 1
        s = " ".join(shown); full = " ".join(ws)
        if s:
            tw = d.textlength(full, font=F(84)); x = W // 2 - tw / 2
            d.text((x, 380 + li * 115), s, font=F(84), fill=c.fade(GOLD, 1), anchor="lm")
    if t > 2.8:
        p = ease((t - 2.8) / 0.6)
        tw = d.textlength("either fasting or dopamine”", font=F(84))
        x = W // 2 - tw / 2
        d.line((x, 545, x + tw * p, 545), fill=c.fade(GOLD2, 0.9), width=5)


def wanting(t, T, d, im, c):
    text(d, (W // 2, 210), "REMEMBER", 34, c.fade(GREY, ease(t / 0.5)))
    pulse = 1 + 0.04 * math.sin(t * 4)
    a = ease((t - 0.2) / 0.5)
    text(d, (W // 2 - 300, 400), "WANTING", int(110 * pulse), c.fade(GOLD, a))
    # pull arrow reaching to the right
    p = ease((t - 0.8) / 0.8)
    x0 = W // 2 + 40; x1 = x0 + 420 * p
    if p > 0.05:
        d.line((x0, 400, x1, 400), fill=c.fade(GOLD, 0.9), width=10)
        d.polygon([(x1, 375), (x1 + 40, 400), (x1, 425)], fill=c.fade(GOLD, 0.9))
    text(d, (W // 2, 560), "the pull toward something", 46, c.fade(WHITE, ease((t - 1.0) / 0.5)), b=False)
    la = ease((t - 1.8) / 0.5)
    text(d, (W // 2, 660), "not the feeling of liking it", 40, c.fade(GREY, la), b=False)
    if la > 0.3:
        tw = d.textlength("not the feeling of liking it", font=F(40, False))
        d.line((W // 2 - tw / 2, 662, W // 2 - tw / 2 + tw * ease((t - 2.2) / 0.5), 662), fill=c.fade(RED, 0.8), width=3)


def three(t, T, d, im, c):
    text(d, (W // 2, 200), "WHY SOME PEOPLE FEEL BETTER AFTER", 34, c.fade(GREY, ease(t / 0.5)))
    labs = [("1", "15 minutes", "of nothing"), ("2", "a month off", "one app"), ("3", "10 minutes", "a day")]
    for i, (n, a1, a2) in enumerate(labs):
        q = back((t - 0.2 - i * 0.3) / 0.5)
        if q <= 0: continue
        cx = 560 + i * 400; y = 300 + int(50 * (1 - q))
        d.rounded_rectangle((cx - 170, y, cx + 170, y + 330), 26, outline=c.fade(GOLD, clamp(q)), width=4)
        text(d, (cx, y + 90), n, 110, c.fade(GOLD, clamp(q)))
        text(d, (cx, y + 205), a1, 40, c.fade(WHITE, clamp(q)))
        text(d, (cx, y + 255), a2, 36, c.fade(GREY, clamp(q)), b=False)


def clock15(t, T, d, im, c):
    source(d, c, WI, t)
    cx, cy, r = 700, 420, 190
    ring(d, cx, cy, r, 1, c.fade(DIM, 0.8), 18)
    frac = 1 - clamp((t - 0.3) / max(T - 0.8, 1.0))
    ring(d, cx, cy, r, frac, c.fade(GOLD, 1), 18)
    secs = int(round(15 * 60 * frac))
    text(d, (cx, cy), f"{secs // 60:02d}:{secs % 60:02d}", 92, c.fade(WHITE, 1))
    text(d, (1260, 330), "15 minutes", 84, c.fade(GOLD, ease((t - 0.2) / 0.5)))
    text(d, (1260, 440), "just your thoughts", 52, c.fade(WHITE, ease((t - 0.5) / 0.5)))
    text(d, (1260, 530), "no phone · no book", 42, c.fade(GREY, ease((t - 0.8) / 0.5)), b=False)


def shock(t, T, d, im, c):
    source(d, c, WI, t)
    text(d, (W // 2, 150), "PRESSED THE SHOCK BUTTON", 34, c.fade(GREY, ease(t / 0.5)))
    random.seed(3); men_on = set(random.sample(range(18), 12)); random.seed(5); wom_on = set(random.sample(range(24), 6))
    order_m = sorted(men_on); order_w = sorted(wom_on)
    groups = [("MEN", 18, 6, 520, order_m, "12 of 18"), ("WOMEN", 24, 6, 1400, order_w, "6 of 24")]
    for gi, (lab, n, cols, cx, on, tot) in enumerate(groups):
        rows = (n + cols - 1) // cols; sp = 78
        x0 = cx - (cols - 1) * sp / 2; y0 = 300
        for i in range(n):
            q = ease((t - 0.1 - i * 0.015) / 0.4)
            if q <= 0: continue
            x = x0 + (i % cols) * sp; y = y0 + (i // cols) * 92
            lit = i in on and t > 1.0 + on.index(i) * 0.12
            person(d, x, y, 1.15, c.fade(GOLD if lit else (95, 95, 105), q))
            if lit and t < 1.0 + on.index(i) * 0.12 + 0.3:
                rr = 40; d.ellipse((x - rr, y - rr - 10, x + rr, y + rr - 10), outline=c.fade(GOLD2, 0.7), width=3)
        cnt = sum(1 for k in range(len(on)) if t > 1.0 + k * 0.12)
        text(d, (cx, 230), lab, 38, c.fade(WHITE, ease((t - 0.2) / 0.5)))
        text(d, (cx, 300 + rows * 92 + 40), f"{cnt} of {n}", 64, c.fade(GOLD, ease((t - 1.0) / 0.4)))
    text(d, (W // 2, 790), "after saying they'd pay to avoid it", 38, c.fade(GREY, ease((t - 2.0) / 0.5)), b=False)


def calendar(t, T, d, im, c):
    source(d, c, AL, t)
    x0, y0, sz, g = 360, 250, 74, 14
    for i in range(28):
        q = ease((t - 0.2 - i * 0.04) / 0.3)
        if q <= 0: continue
        x = x0 + (i % 7) * (sz + g); y = y0 + (i // 7) * (sz + g)
        d.rounded_rectangle((x, y, x + sz, y + sz), 12, fill=c.fade(GOLD, q * 0.85))
    app_icon(d, 1320, 330, 1.3, c, ease((t - 0.3) / 0.5))
    if t > 1.0:
        p = ease((t - 1.0) / 0.4)
        d.line((1320 - 95, 330 - 95, 1320 - 95 + 190 * p, 330 - 95 + 190 * p), fill=c.fade(RED, 1), width=14)
    text(d, (1320, 500), "4 weeks off", 64, c.fade(GOLD, ease((t - 0.6) / 0.5)))
    text(d, (1320, 580), "chance decided who", 40, c.fade(GREY, ease((t - 0.9) / 0.5)), b=False)


def gauge(t, T, d, im, c):
    source(d, c, AL, t)
    cx, cy, r = W // 2, 560, 300
    d.arc((cx - r, cy - r, cx + r, cy + r), 180, 360, fill=c.fade(DIM, 0.9), width=26)
    v = 0.5 + 0.07 * ease((t - 0.6) / 1.2)
    d.arc((cx - r, cy - r, cx + r, cy + r), 180, 180 + 180 * v, fill=c.fade(GOLD, 0.95), width=26)
    ang = math.pi * (1 + v)
    d.line((cx, cy, cx + (r - 50) * math.cos(ang), cy + (r - 50) * math.sin(ang)), fill=c.fade(WHITE, 1), width=8)
    d.ellipse((cx - 18, cy - 18, cx + 18, cy + 18), fill=c.fade(WHITE, 1))
    text(d, (cx, 180), "WELL-BEING", 36, c.fade(GREY, ease(t / 0.5)))
    text(d, (cx, 680), "a small rise", 64, c.fade(GOLD, ease((t - 0.8) / 0.5)))


def after_line(t, T, d, im, c):
    source(d, c, AL, t)
    text(d, (W // 2, 150), "DAILY FACEBOOK USE · PATTERN ONLY", 34, c.fade(GREY, ease(t / 0.5)))
    base = 640
    d.line((240, base, 1680, base), fill=c.fade(DIM, 1), width=4)
    for x, lb in ((480, "BEFORE"), (950, "4-WEEK BREAK"), (1430, "AFTER")): text(d, (x, base + 50), lb, 36, c.fade(GREY, 1))
    pts = [(260, 300), (700, 300), (700, 620), (1200, 620), (1200, 380), (1660, 380)]
    segl = [math.dist(pts[i], pts[i + 1]) for i in range(5)]; L = sum(segl)
    q = ease((t - 0.2) / 2.0) * L; drawn = [pts[0]]; acc = 0
    for i in range(5):
        if acc + segl[i] <= q: drawn.append(pts[i + 1]); acc += segl[i]
        else:
            f = (q - acc) / segl[i]; drawn.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)); break
    d.line(drawn, fill=c.fade(GOLD, 1), width=10, joint="curve")
    hx, hy = drawn[-1]; d.ellipse((hx - 16, hy - 16, hx + 16, hy + 16), fill=c.fade(GOLD2, 1))
    if t > 2.3:
        a = ease((t - 2.3) / 0.5)
        for x in range(1200, 1660, 36): d.line((x, 300, x + 18, 300), fill=c.fade(GREY, a), width=4)
        d.line((1640, 305, 1640, 375), fill=c.fade(WHITE, a), width=4)
        text(d, (1190, 300), "other group", 32, c.fade(GREY, a), b=False, anchor="rm")
        text(d, (1420, 250), "≈ 12 min a day less than the other group", 36, c.fade(WHITE, a), b=False)


def dots143(t, T, d, im, c):
    source(d, c, HU, t)
    cols, rows, sp = 13, 11, 40
    x0, y0 = 300, 250
    random.seed(11); lim = set(random.sample(range(143), 71))
    for i in range(143):
        q = ease((t - 0.05 - i * 0.006) / 0.3)
        if q <= 0: continue
        x = x0 + (i % cols) * sp; y = y0 + (i // cols) * sp
        on = i in lim and t > 1.4
        col = GOLD if on else (110, 110, 120)
        r = 12 if on else 11
        d.ellipse((x - r, y - r, x + r, y + r), fill=c.fade(col, q))
    text(d, (1300, 300), "143 students", 72, c.fade(GOLD, ease((t - 0.3) / 0.5)))
    text(d, (1300, 390), "3 weeks", 56, c.fade(WHITE, ease((t - 0.6) / 0.5)))
    if t > 1.4:
        a = ease((t - 1.4) / 0.4)
        d.ellipse((1030, 470, 1056, 496), fill=c.fade(GOLD, a)); text(d, (1075, 483), "one group: 10 min per app a day", 38, c.fade(WHITE, a), b=False, anchor="lm")
        d.ellipse((1030, 530, 1056, 556), fill=c.fade((110, 110, 120), a)); text(d, (1075, 543), "other group: as normal", 38, c.fade(GREY, a), b=False, anchor="lm")


def lonely(t, T, d, im, c):
    source(d, c, HU, t)
    text(d, (W // 2, 150), "AFTER 3 WEEKS · PATTERN ONLY", 34, c.fade(GREY, ease(t / 0.5)))
    base = 640
    for i, (lab, drop, col) in enumerate((("as normal", 0.08, (120, 120, 130)), ("limited", 0.30, GOLD))):
        cx = 760 + i * 400
        h = 340 * (1 - drop * ease((t - 0.6) / 1.2))
        d.rounded_rectangle((cx - 90, base - h, cx + 90, base), 14, fill=c.fade(col, ease((t - 0.1) / 0.4)))
        text(d, (cx, base + 45), lab, 40, c.fade(WHITE, 1))
    text(d, (W // 2, 220), "loneliness", 46, c.fade(WHITE, ease((t - 0.2) / 0.5)), b=False)
    text(d, (W // 2, 760), "less lonely · depression scores dropped more", 40, c.fade(GOLD, ease((t - 1.2) / 0.5)), b=False)


def ten_min(t, T, d, im, c):
    source(d, c, HU, t)
    cx, cy = 700, 420
    app_icon(d, cx, cy, 1.25, c, ease(t / 0.4))
    frac = clamp((t - 0.3) / max(T - 0.8, 1))
    ring(d, cx, cy, 170, 1, c.fade(DIM, 0.9), 16); ring(d, cx, cy, 170, 1 - frac, c.fade(GOLD, 1), 16)
    secs = int(600 * (1 - frac))
    text(d, (cx, cy + 250), f"{secs // 60:02d}:{secs % 60:02d}", 60, c.fade(WHITE, 1))
    text(d, (1280, 330), "NO DRAWER · NO 100 HOURS", 34, c.fade(GREY, ease(t / 0.5)))
    text(d, (1280, 430), "10 minutes", 92, c.fade(GOLD, ease((t - 0.2) / 0.5)))
    text(d, (1280, 530), "per app, a day", 52, c.fade(WHITE, ease((t - 0.5) / 0.5)))


def verdict(t, T, d, im, c):
    source(d, c, f"{AL} · {HU}", t)
    d.line((W // 2, 200, W // 2, 720), fill=c.fade(DIM, 0.8), width=3)
    q = back((t - 0.1) / 0.45)
    if q > 0:
        s = int(150 * (1.6 - 0.6 * clamp(q)))
        text(d, (560, 320), "✗", s, c.fade(RED, clamp(q)))
        text(d, (560, 500), "“Dopamine reset”", 60, c.fade(WHITE, clamp(q)))
        text(d, (560, 580), "can't drain or reset it", 38, c.fade(GREY, clamp(q)), b=False)
    q2 = ease((t - 1.0) / 0.5)
    if q2 > 0:
        cx, cy = 1360, 320
        p1 = (cx - 60, cy); p2 = (cx - 15, cy + 50); p3 = (cx + 75, cy - 60)
        k = q2 * 2
        if k < 1: d.line((p1, (p1[0] + (p2[0] - p1[0]) * k, p1[1] + (p2[1] - p1[1]) * k)), fill=c.fade(GREEN, 1), width=20)
        else:
            k -= 1; d.line((p1, p2, (p2[0] + (p3[0] - p2[0]) * k, p2[1] + (p3[1] - p2[1]) * k)), fill=c.fade(GREEN, 1), width=20, joint="curve")
        text(d, (1360, 500), "Less social media", 60, c.fade(WHITE, q2))
        text(d, (1360, 580), "time back · more offline · smaller habit", 38, c.fade(GREY, q2), b=False)


def try_today(t, T, d, im, c):
    source(d, c, HU, t)
    # phone with app icon + 10-minute ring, then a moon = "check tonight"
    px, py = 560, 420
    d.rounded_rectangle((px - 150, py - 280, px + 150, py + 280), 40, outline=c.fade(WHITE, ease(t / 0.4)), width=6)
    app_icon(d, px, py - 40, 0.9, c, ease((t - 0.2) / 0.4))
    frac = clamp((t - 0.6) / 6.0)
    ring(d, px, py - 40, 110, 1, c.fade(DIM, 0.9), 10); ring(d, px, py - 40, 110, 1 - frac, c.fade(GOLD, 1), 10)
    text(d, (px, py + 150), "10:00", 48, c.fade(WHITE, ease((t - 0.4) / 0.4)))
    steps = [("1", "your most-used app"), ("2", "10 minutes today"), ("3", "check screen time tonight")]
    for i, (n, s) in enumerate(steps):
        q = ease((t - 0.6 - i * 0.6) / 0.5)
        if q <= 0: continue
        y = 270 + i * 140
        d.ellipse((900 - 38, y - 38, 900 + 38, y + 38), outline=c.fade(GOLD, q), width=4)
        text(d, (900, y), n, 44, c.fade(GOLD, q))
        text(d, (970, y), s, 50, c.fade(WHITE, q), anchor="lm")
    if t > 2.4:  # small moon next to step 3
        a = ease((t - 2.4) / 0.5); mx, my = 1800, 550
        d.ellipse((mx - 34, my - 34, mx + 34, my + 34), fill=c.fade(GOLD2, a)); d.ellipse((mx - 14, my - 44, mx + 46, my + 22), fill=c.bg)


CH = chapter_opener
SCENES = [  # (start, end, name, draw) – times from the card detection on the approved final (8 Dec)
    (6.3, 10.2, "title", title_reveal("TONIGHT'S QUESTION", "Does a dopamine detox", "actually work?")),
    (21.8, 25.0, "claim", claim),
    (30.3, 33.4, "ch1", CH("01", "The name is wrong", fasting2, hold=1.4)),
    (47.1, 53.8, "tank", tank),
    (53.8, 59.8, "quote", quote),
    (59.8, 68.2, "wanting", wanting),
    (71.6, 74.1, "three", three),
    (82.3, 87.3, "ch2", CH("02", "Fifteen minutes of nothing", clock15, hold=1.6)),
    (102.1, 107.4, "shock", shock),
    (127.1, 130.3, "ch3", CH("03", "A month without one app", calendar, hold=1.4)),
    (153.2, 155.6, "gauge", gauge),
    (162.7, 168.0, "after", after_line),
    (174.8, 184.3, "sub", subscribe_bell()),
    (188.2, 192.4, "ch4", CH("04", "Ten minutes a day", dots143, hold=1.4)),
    (202.8, 205.4, "lonely", lonely),
    (208.2, 212.7, "ten", ten_min),
    (223.5, 226.6, "answer", CH("?", "The answer", title_reveal("BACK TO THE QUESTION", "Does a dopamine detox", "actually work?"), hold=1.3)),
    (240.7, 245.5, "verdict", verdict),
    (255.5, 267.8, "try", CH("✓", "One thing to try today", try_today, hold=1.6)),
]


def bg_of(final, t):
    """Mean colour of the card's plain area just above the subtitles (y 860–900, x 20–300) at time t."""
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", final, "-frames:v", "1",
                                   "-vf", "crop=280:40:20:860", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    a = np.frombuffer(raw, np.uint8).reshape(-1, 3)
    return tuple(int(v) for v in np.median(a, 0))


if __name__ == "__main__":
    final, work, out = sys.argv[1:4]; only = sys.argv[4:]
    os.makedirs(work, exist_ok=True)
    meta = []
    for s, e, name, draw in SCENES:
        p = os.path.join(work, name + ".mp4")
        bg = bg_of(final, s + (e - s) / 2)
        if not only or name in only:
            render_scene(draw, e - s, p, bg=bg); print("scene", name, round(e - s, 2), bg, flush=True)
        meta.append((s, e, name, p))
    chime = write_chime(os.path.join(work, "chime.wav"))
    sub_start = [m for m in meta if m[2] == "sub"][0][0]
    # composite: overlay each scene in the band y<880, enabled only for its window
    inputs = ["-i", final]
    for s, e, name, p in meta: inputs += ["-itsoffset", f"{s:.3f}", "-i", p]
    inputs += ["-i", chime]
    fc, last = [], "0:v"
    for k, (s, e, name, p) in enumerate(meta, 1):
        o = f"v{k}"
        fc.append(f"[{last}][{k}:v]overlay=0:0:eof_action=pass:enable='between(t,{s:.3f},{e - 0.034:.3f})'[{o}]")
        last = o
    win = "+".join(f"between(t,{s:.3f},{e - 0.034:.3f})" for s, e, n, p in meta)
    fc.append(f"[{last}]vignette=angle=PI/4.5:enable='{win}'[vg]"); last = "vg"
    ch_i = len(meta) + 1
    delay = int((sub_start + BELL_RING_AT) * 1000)
    fc.append(f"[{ch_i}:a]volume=0.35,adelay={delay}|{delay}[ch];[0:a][ch]amix=inputs=2:duration=first:normalize=0[a]")
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "[a]",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True); print("done", out)
