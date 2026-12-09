"""Thu 10 Dec "Psychology of People Who Always Wait Until the Last Minute" – v5 animated scenes (motion kit),
same look as Tue v5d. Lessons from Tue applied: question cards animate, chapter cards readable ~2 s,
animation instead of loose stock around data points, source labels match the narration.
Usage: python tools/scenes_thu10_v5.py <outdir> [name ...]"""
import math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa
from scenes_tue08_v5 import subscribe_short, dur_for

SP = "Sirois & Pychyl, 2013"
TB = "Tice & Bratslavsky, 2000"
TBa = "Tice & Baumeister, 1997 · Psychological Science"
WO = "Wohl, Pychyl & Bennett, 2010"
HOLD = 2.6


def pills(d, c, t, labels, y, t0, gap=60, sz=40, col=GOLD):
    ws = [d.textlength(s, font=F(sz)) + 80 for s in labels]
    x = W // 2 - (sum(ws) + gap * (len(ws) - 1)) / 2
    for i, (s, w) in enumerate(zip(labels, ws)):
        q = back((t - t0 - i * 0.35) / 0.45)
        if q > 0:
            dy = int(30 * (1 - clamp(q)))
            d.rounded_rectangle((x, y - 40 + dy, x + w, y + 40 + dy), 40, outline=c.fade(col, clamp(q)), width=4)
            text(d, (x + w / 2, y + dy), s, sz, c.fade(WHITE, clamp(q)))
        x += w + gap


def clock(d, c, cx, cy, r, t, a=1.0, h=11, m=None):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c.fade(WHITE, a), width=6)
    for k in range(12):
        ang = math.radians(k * 30)
        d.line((cx + (r - 22) * math.sin(ang), cy - (r - 22) * math.cos(ang), cx + (r - 8) * math.sin(ang), cy - (r - 8) * math.cos(ang)), fill=c.fade(GREY, a), width=4)
    mm = (50 + 9 * t) % 60 if m is None else m
    ah = math.radians((h % 12 + mm / 60) * 30); am = math.radians(mm * 6)
    d.line((cx, cy, cx + r * 0.5 * math.sin(ah), cy - r * 0.5 * math.cos(ah)), fill=c.fade(WHITE, a), width=10)
    d.line((cx, cy, cx + r * 0.78 * math.sin(am), cy - r * 0.78 * math.cos(am)), fill=c.fade(GOLD, a), width=6)
    d.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=c.fade(GOLD, a))


# ---------------------------------------------------------------- 0 · opening
def title(t, T, d, im, c):
    clock(d, c, 330, 420, 150, t, ease(t / 0.6))
    text(d, (1130, 250), "THE PSYCHOLOGY OF PEOPLE WHO", 36, c.fade(GREY, ease(t / 0.6)))
    gold_rule(d, c, 1130, 300, 300, (t - 0.1) / 0.6, 2)
    shimmer_text(d, im, c, (1130, 410), "always wait until", 84, t, 0.25)
    shimmer_text(d, im, c, (1130, 520), "the last minute", 84, t, 0.45)
    pills(d, c, t, ["4 things research found", "1 thing that helps"], 700, 1.6, sz=36)


def q_doing(t, T, d, im, c):
    # "lazy?" gets struck, then the real question writes in
    a = ease(t / 0.4)
    shimmer_text(d, im, c, (W // 2, 270), "LAZY?", 120, t, 0.0, col=WHITE)
    p = ease((t - 0.8) / 0.5)
    if p > 0:
        w = d.textlength("LAZY?", font=F(120))
        d.line((W // 2 - w / 2 - 20, 275, W // 2 - w / 2 - 20 + (w + 40) * p, 265), fill=c.fade(RED, 1), width=12)
    text(d, (W // 2, 420), "mostly not", 48, c.fade(GREY, ease((t - 1.2) / 0.5)), b=False)
    if t > 1.8: shimmer_text(d, im, c, (W // 2, 580), "So what's really going on?", 76, t, 1.8)


# ---------------------------------------------------------------- 1 · mood
def mood_not_schedule(t, T, d, im, c):
    source(d, c, SP, t)
    # left: a calendar (schedule) fades and gets struck; right: a mood line dips then rises
    a = ease(t / 0.5)
    x0, y0 = 260, 260
    d.rounded_rectangle((x0, y0, x0 + 420, y0 + 360), 24, outline=c.fade(GREY, a), width=5)
    d.rectangle((x0, y0, x0 + 420, y0 + 70), fill=c.fade(DIM, a))
    for r_ in range(3):
        for k in range(5):
            d.rounded_rectangle((x0 + 30 + k * 76, y0 + 100 + r_ * 80, x0 + 86 + k * 76, y0 + 150 + r_ * 80), 8, fill=c.fade((45, 45, 52), a))
    text(d, (x0 + 210, y0 + 420), "schedule", 40, c.fade(GREY, a), b=False)
    p = ease((t - 0.9) / 0.4)
    if p > 0: d.line((x0 - 20, y0 + 380, x0 - 20 + 460 * p, y0 - 20), fill=c.fade(RED, 1), width=10)
    # mood line
    gx0, gx1, gy = 960, 1660, 460
    pts = []
    pr = ease((t - 0.6) / 1.6)
    for i in range(61):
        f = i / 60
        if f > pr: break
        y = gy + 110 * math.sin(f * 2 * math.pi) * (1 - 0.3 * f)
        pts.append((gx0 + (gx1 - gx0) * f, y))
    if len(pts) > 1: d.line(pts, fill=c.fade(GOLD, 1), width=8, joint="curve")
    d.line((gx0, gy + 200, gx1, gy + 200), fill=c.fade(DIM, a), width=3)
    text(d, ((gx0 + gx1) // 2, gy + 260), "mood", 40, c.fade(GOLD, a), b=False)
    text(d, (W // 2, 160), "IT'S ABOUT A MOOD", 52, c.fade(WHITE, ease((t - 1.3) / 0.5)))


def give_in(t, T, d, im, c):
    card_live("RESEARCHERS CALL IT", "“Giving in to feel good”", None, TB)(t, T, d, im, c)
    # a small mood meter needle swings up under the card
    a = ease((t - 0.8) / 0.5)
    cx, cy = W // 2, 720
    d.arc((cx - 120, cy - 120, cx + 120, cy + 120), 200, 340, fill=c.fade(DIM, a), width=14)
    ang = math.radians(200 + 140 * (0.15 + 0.7 * ease((t - 1.0) / 1.0)))
    d.line((cx, cy, cx + 105 * math.cos(ang), cy + 105 * math.sin(ang)), fill=c.fade(GOLD, a), width=8)
    text(d, (cx, cy + 40), "mood, right now", 30, c.fade(GREY, a), b=False)


def near_far(t, T, d, im, c):
    # NOW: a cookie big & close (left) – LATER: "done" tiny & far on a road (right)
    a = ease(t / 0.4)
    s = 1 + 0.06 * math.sin(t * 3)
    cx, cy, r = 470, 430, 190 * s
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c.fade((196, 140, 70), a))
    for k in range(7):
        ang = k * 0.9 + 0.3
        rr = r * (0.25 + 0.5 * ((k * 37) % 10) / 10)
        d.ellipse((cx + rr * math.cos(ang) - 18, cy + rr * math.sin(ang) - 18, cx + rr * math.cos(ang) + 18, cy + rr * math.sin(ang) + 18), fill=c.fade((80, 50, 25), a))
    text(d, (cx, 720), "NOW", 56, c.fade(GOLD, a))
    # road to a far flag
    p = ease((t - 0.7) / 1.2)
    vx, vy = 1450, 330
    d.polygon([(900, 800), (1700, 800), (vx + 18, vy), (vx - 18, vy)], fill=c.fade((34, 34, 40), p))
    for k in range(6):
        f0, f1 = k / 6, k / 6 + 0.07
        y0 = 800 - (800 - vy) * f0; y1 = 800 - (800 - vy) * f1
        x0 = 1300 + (vx - 1300) * f0; x1 = 1300 + (vx - 1300) * f1
        d.line((x0, y0, x1, y1), fill=c.fade(GOLD2, p * 0.7), width=max(2, int(10 * (1 - f0))))
    if p > 0.6:
        q = ease((t - 1.6) / 0.5)
        d.line((vx, vy, vx, vy - 70), fill=c.fade(WHITE, q), width=4)
        d.polygon([(vx, vy - 70), (vx + 44, vy - 56), (vx, vy - 42)], fill=c.fade(GOLD, q))
        text(d, (vx, vy - 110), "done", 32, c.fade(WHITE, q), b=False)
        text(d, (1180, 260), "LATER", 40, c.fade(GREY, q))
        text(d, (1180, 310), "days away", 32, c.fade(GREY, q), b=False)


# ---------------------------------------------------------------- 2 · it works
def works_now(t, T, d, im, c):
    source(d, c, SP, t)
    # mood bar jumps up when the task is swapped for a video
    a = ease(t / 0.4)
    x, yb, h = 760, 720, 420
    lvl = 0.25 + 0.55 * ease((t - 0.9) / 0.7)
    d.rounded_rectangle((x - 70, yb - h, x + 70, yb), 30, outline=c.fade(DIM, a), width=5)
    d.rounded_rectangle((x - 60, yb - h * lvl, x + 60, yb - 10), 24, fill=c.fade(GOLD, a))
    text(d, (x, yb + 50), "mood", 36, c.fade(GREY, a), b=False)
    lab = "task" if t < 0.9 else "video"
    q = ease((t - 0.9) / 0.4) if lab == "video" else a
    d.rounded_rectangle((1060, 360, 1460, 520), 26, outline=c.fade(GOLD if lab == "video" else GREY, q), width=5)
    text(d, (1260, 440), lab, 56, c.fade(WHITE, q))
    text(d, (1260, 600), "…for a while", 44, c.fade(GOLD2, ease((t - 1.8) / 0.5)), b=False)


def future_you(t, T, d, im, c):
    # "you now" hands a bill across an arrow to "future you · 11 PM"
    a = ease(t / 0.4)
    person(d, 480, 470, 9, c.fade(GOLD, a))
    text(d, (480, 680), "you, now", 42, c.fade(WHITE, a), b=False)
    person(d, 1440, 470, 9, c.fade((150, 150, 160), ease((t - 0.4) / 0.5)))
    text(d, (1440, 680), "future you · 11 PM", 50, c.fade(WHITE, ease((t - 0.4) / 0.5)), b=False)
    gold_rule(d, c, W // 2, 420, 300, (t - 0.6) / 0.6, 4)
    p = ease_io((t - 1.2) / 1.2)
    if t > 1.2:
        bx = 660 + (1250 - 660) * p
        by = 360 - 60 * math.sin(math.pi * p)
        d.rounded_rectangle((bx - 95, by - 45, bx + 95, by + 45), 10, fill=c.fade(WHITE, 1))
        text(d, (bx, by), "THE COST", 26, c.fade((17, 17, 20), 1))
    text(d, (W // 2, 180), "WHO PAYS?", 46, c.fade(GREY, ease((t - 0.2) / 0.5)))


def semester_study(t, T, d, im, c):
    source(d, c, TBa, t)
    text(d, (W // 2, 170), "STUDY · STUDENTS FOLLOWED FOR A SEMESTER", 40, c.fade(GREY, ease(t / 0.5)))
    x0, x1, y = 300, 1620, 330
    p = ease((t - 0.3) / 1.4)
    d.line((x0, y, x0 + (x1 - x0) * p, y), fill=c.fade(GOLD, 1), width=6)
    for k, lb in enumerate(("start", "", "", "end")):
        f = k / 3
        if p >= f:
            d.ellipse((x0 + (x1 - x0) * f - 12, y - 12, x0 + (x1 - x0) * f + 12, y + 12), fill=c.fade(GOLD, 1))
            if lb: text(d, (x0 + (x1 - x0) * f, y + 50), lb, 34, c.fade(GREY, 1), b=False)
    for i, lb in enumerate(("stress", "health", "grades")):
        q = back((t - 1.4 - i * 0.35) / 0.45)
        if q <= 0: continue
        cx = 560 + i * 400
        d.rounded_rectangle((cx - 150, 520 + int(30 * (1 - clamp(q))), cx + 150, 640 + int(30 * (1 - clamp(q)))), 60, outline=c.fade(GOLD, clamp(q)), width=4)
        text(d, (cx, 580 + int(30 * (1 - clamp(q)))), lb, 44, c.fade(WHITE, clamp(q)))


# ---------------------------------------------------------------- 3 · early on
def bars(d, c, t, left, right, title_, src, t0=0.3):
    # two groups, each with two bars (stress / symptoms); values relative only (no numbers on screen)
    source(d, c, src, t)
    text(d, (W // 2, 160), title_, 44, c.fade(GREY, ease(t / 0.5)))
    groups = (("put things off", left, GOLD), ("started early", right, (150, 150, 160)))
    base = 700
    for gi, (lab, vals, col) in enumerate(groups):
        gx = 640 + gi * 640
        text(d, (gx, base + 55), lab, 40, c.fade(WHITE, ease((t - t0) / 0.5)), b=False)
        for bi, (bl, v) in enumerate(zip(("stress", "symptoms"), vals)):
            bx = gx - 100 + bi * 200
            hgt = 380 * v * ease((t - t0 - 0.3 - bi * 0.15) / 0.9)
            d.rounded_rectangle((bx - 60, base - hgt, bx + 60, base), 14, fill=c.fade(col, 1))
            text(d, (bx, base - hgt - 34), bl, 30, c.fade(GREY, ease((t - t0 - 0.8) / 0.4)), b=False)
    d.line((300, base, 1620, base), fill=c.fade(DIM, 1), width=3)


def early_better(t, T, d, im, c):
    bars(d, c, t, (0.35, 0.3), (0.62, 0.55), "EARLY IN THE SEMESTER", TBa)


def late_worse(t, T, d, im, c):
    bars(d, c, t, (0.85, 0.8), (0.55, 0.45), "END OF THE SEMESTER", TBa)
    q = back((t - 1.8) / 0.5)
    if q > 0:
        d.rounded_rectangle((1480, 220, 1800, 330), 20, outline=c.fade(RED, clamp(q)), width=4)
        text(d, (1640, 260), "+ more visits to", 28, c.fade(WHITE, clamp(q)), b=False)
        text(d, (1640, 300), "the health center", 28, c.fade(WHITE, clamp(q)), b=False)


def semester_lines(t, T, d, im, c):
    source(d, c, TBa, t)
    text(d, (W // 2, 150), "STRESS OVER THE SEMESTER", 44, c.fade(GREY, ease(t / 0.5)))
    x0, x1, y0, y1 = 330, 1590, 230, 690
    d.line((x0, y1, x1, y1), fill=c.fade(DIM, 1), width=3)
    d.line((x0, y0, x0, y1), fill=c.fade(DIM, 1), width=3)
    text(d, (x0, y1 + 40), "start", 32, c.fade(GREY, 1), b=False)
    text(d, (x1, y1 + 40), "end", 32, c.fade(GREY, 1), b=False)
    p = ease_io((t - 0.4) / 1.8)
    for col, a0, a1, lab in ((GOLD, 0.25, 0.88, "put things off"), ((150, 150, 160), 0.55, 0.6, "started early")):
        pts = []
        for i in range(int(60 * p) + 1):
            f = i / 60
            v = a0 + (a1 - a0) * (f ** 1.6)
            pts.append((x0 + (x1 - x0) * f, y1 - (y1 - y0) * v))
        if len(pts) > 1: d.line(pts, fill=c.fade(col, 1), width=8, joint="curve")
        if p > 0.95: text(d, (x1 + 20, y1 - (y1 - y0) * a1), lab, 32, c.fade(col, ease((t - 2.2) / 0.4)), b=False, anchor="lm")
    if t > 2.4: text(d, (W // 2, 790), "+ lower grades · illustration of the direction", 38, c.fade(GOLD2, ease((t - 2.4) / 0.5)), b=False)


# ---------------------------------------------------------------- 5 · forgiving
def dots119(t, T, d, im, c):
    source(d, c, WO, t)
    text(d, (W // 2, 160), "STUDY · 119 STUDENTS · TWO EXAMS", 44, c.fade(GREY, ease(t / 0.5)))
    n = int(119 * ease((t - 0.2) / 1.4))
    for i in range(n):
        r_, k = divmod(i, 17)
        x = 300 + k * 50; y = 280 + r_ * 62
        person(d, x, y, 1.6, c.fade(GOLD if i % 3 else WHITE, 0.9))
    for j, lb in enumerate(("exam 1", "exam 2")):
        q = back((t - 1.6 - j * 0.4) / 0.45)
        if q <= 0: continue
        cx = 1400 + j * 260
        d.rounded_rectangle((cx - 100, 330, cx + 100, 560), 14, outline=c.fade(WHITE, clamp(q)), width=4)
        for k in range(4): d.line((cx - 60, 390 + k * 40, cx + 60, 390 + k * 40), fill=c.fade(GREY, clamp(q)), width=4)
        text(d, (cx, 610), lb, 36, c.fade(GOLD, clamp(q)), b=False)


def forgive_link(t, T, d, im, c):
    source(d, c, WO, t)
    text(d, (W // 2, 150), "AMONG THE BIGGEST PROCRASTINATORS", 40, c.fade(GREY, ease(t / 0.5)))
    p = ease_io((t - 0.6) / 1.6)
    for i, (lab, v, col) in enumerate((("forgave themselves", p, GOLD), ("put off studying (exam 2)", 1 - 0.55 * p, (150, 150, 160)))):
        y = 360 + i * 200
        text(d, (300, y - 55), lab, 40, c.fade(WHITE, ease((t - 0.2) / 0.5)), b=False, anchor="lm")
        d.rounded_rectangle((300, y - 20, 1620, y + 20), 20, fill=c.fade((40, 40, 46), 1))
        d.rounded_rectangle((300, y - 20, 300 + 1320 * max(0.05, v), y + 20), 20, fill=c.fade(col, 1))
        arrow = "▲" if i == 0 else "▼"
        if t > 1.2: text(d, (1700, y), arrow, 56, c.fade(col, ease((t - 1.2) / 0.4)))
    if t > 2.4: text(d, (W // 2, 790), "a link, not an experiment", 38, c.fade(GOLD2, ease((t - 2.4) / 0.5)), b=False)


# ---------------------------------------------------------------- the answer + try today
def recap(t, T, d, im, c):
    items = ("1 · it's about a mood", "2 · it works – for now", "3 · early on, they feel better", "4 · then the bill arrives")
    text(d, (W // 2, 160), "FOUR THINGS RESEARCH FOUND", 40, c.fade(GREY, ease(t / 0.5)))
    for i, s in enumerate(items):
        q = ease((t - 0.3 - i * 0.45) / 0.45)
        if q <= 0: continue
        y = 270 + i * 110
        d.text((560 - int(40 * (1 - q)), y), s, font=F(54), fill=c.fade(GOLD if i == 0 else WHITE, q), anchor="lm")
    if t > 2.6: text(d, (W // 2, 760), "the part to work on: how the task makes you feel", 40, c.fade(GOLD2, ease((t - 2.6) / 0.5)), b=False)


def try_steps(t, T, d, im, c):
    source(d, c, WO, t)
    text(d, (W // 2, 170), "THINK OF THE LAST TIME YOU PUT SOMETHING OFF", 38, c.fade(GREY, ease(t / 0.5)))
    for i, s in enumerate(("I put it off.", "I forgive myself.", "I'll do better next time.")):
        t0 = 0.5 + i * 1.1
        n = int(len(s) * clamp((t - t0) / 0.8))
        if n <= 0: continue
        y = 330 + i * 130
        d.ellipse((470, y - 22, 514, y + 22), outline=c.fade(GOLD, 1), width=4)
        if n == len(s): d.line((480, y, 490, y + 12, 506, y - 12), fill=c.fade(GOLD, 1), width=5)
        d.text((560, y), s[:n], font=F(64), fill=c.fade(WHITE, 1), anchor="lm")


def comment_putoff(t, T, d, im, c):
    q = back(t / 0.5)
    x0, y0, x1, y1 = 330, 260, 1590, 520
    off = int(40 * (1 - clamp(q)))
    d.rounded_rectangle((x0, y0 + off, x1, y1 + off), 40, outline=c.fade(GOLD, clamp(q)), width=5)
    d.polygon([(560, y1 + off), (620, y1 + off), (540, y1 + 70 + off)], fill=c.fade(GOLD, clamp(q)))
    s = "What have you been putting off?"
    n = int(len(s) * clamp((t - 0.4) / 1.6))
    d.text((x0 + 60, 390 + off), s[:n], font=F(64), fill=c.fade(WHITE, 1), anchor="lm")
    if int(t * 2) % 2 == 0 and n > 0:
        xx = x0 + 60 + d.textlength(s[:n], font=F(64)) + 10
        d.rectangle((xx, 360 + off, xx + 8, 420 + off), fill=c.fade(GOLD, 1))
    if t > 2.2:
        a = ease((t - 2.2) / 0.5)
        text(d, (W // 2, 660), "send this to the friend who always does it last minute", 42, c.fade(GOLD2, a), b=False)


def habit_loop(t, T, d, im, c):
    source(d, c, SP, t)
    text(d, (W // 2, 140), "WHY IT KEEPS HAPPENING", 40, c.fade(GREY, ease(t / 0.5)))
    labs = ("task shows up", "bad feeling", "do something else", "feel better")
    cx, cy, R = W // 2, 470, 260
    for i, lb in enumerate(labs):
        q = back((t - 0.3 - i * 0.5) / 0.45)
        if q <= 0: continue
        ang = -math.pi / 2 + i * math.pi / 2
        x, y = cx + R * 1.5 * math.cos(ang), cy + R * math.sin(ang)
        w = d.textlength(lb, font=F(38)) + 70
        d.rounded_rectangle((x - w / 2, y - 40, x + w / 2, y + 40), 40, outline=c.fade(GOLD if i == 3 else WHITE, clamp(q)), width=4)
        text(d, (x, y), lb, 38, c.fade(WHITE, clamp(q)))
    p = ease((t - 2.2) / 1.0)
    if p > 0:
        d.arc((cx - R * 1.5 + 160, cy - R + 60, cx + R * 1.5 - 160, cy + R - 60), -60, -60 + 300 * p, fill=c.fade(GOLD, 1), width=6)
    if t > 3.0:
        text(d, (cx, cy - 26), "the habit", 40, c.fade(GOLD2, ease((t - 3.0) / 0.5)))
        text(d, (cx, cy + 26), "can stick", 40, c.fade(GOLD2, ease((t - 3.0) / 0.5)))


def _fc(name, fn):
    return name, fn


L = {
    "title": (title, "This is the psychology of people who always wait until the last minute – four things research found, and the one thing linked to doing it less."),
    "q_doing": (q_doing, "But the research says it's mostly not about laziness. So what are they actually doing?"),
    "ch1": (chapter_opener("01", "It's about a mood", mood_not_schedule, hold=HOLD), "Number one. Putting things off is mostly about how you feel – not about your schedule. one two"),
    "give_in": (give_in, "Researchers have a name for it: giving in to feel good."),
    "near_far": (near_far, "The snack is right here. The good feeling of being done is days away."),
    "ch2": (chapter_opener("02", "It works – for now", works_now, hold=HOLD), "Number two. Here's the uncomfortable part: putting it off does make you feel better. For a while. one two"),
    "loop": (habit_loop, "That's why it keeps happening. Over time, the habit can stick: when this task shows up, doing something else helps."),
    "future": (future_you, "The problem is who pays for it. Not you, right now. The future you – the one at eleven at night."),
    "study": (semester_study, "Early on, they measured who tended to put things off. Then they tracked stress, health, and grades."),
    "ch3": (chapter_opener("03", "Early on, they feel better", early_better, hold=HOLD), "Number three. Early in the semester, the procrastinators were feeling better. one two three"),
    "early_bars": (early_better, "They reported less stress than the students who got started early. And fewer symptoms of illness."),
    "ch4": (chapter_opener("04", "Then the bill arrives", late_worse, hold=HOLD), "Number four. Then the bill arrives. one two three"),
    "late_bars": (late_worse, "By the end of the semester, the procrastinators reported more stress and more signs of being sick – and more trips to the campus health center."),
    "lines": (semester_lines, "Their grades were lower too. Overall, they came out worse than the people who started early."),
    "sub": (subscribe_short, "If this is useful, subscribe – one everyday habit, checked against research, every week."),
    "dots": (dots119, "Another team followed a hundred and nineteen students through two rounds of exams."),
    "forgive": (forgive_link, "Among the students who had put things off the most, the ones who forgave themselves put off studying less before the second exam."),
    "answer": (title_reveal("BACK TO THE QUESTION", "Why do we keep", "doing it?"), "So why do so many of us keep waiting until the last minute, even when it makes things worse?"),
    "recap": (recap, "That task you named a minute ago? It's probably not hard because you're lazy. It's hard because of how it makes you feel. That's the part to work on."),
    "try": (chapter_opener("✓", "One thing to try today", try_steps, hold=HOLD), "One thing to try today, based on that last study. Think of the last time you put something off. Admit it, then let it go: I put it off. I forgive myself. I'll do better next time."),
    "comment": (comment_putoff, "The study didn't test this as an exercise. It found that students who forgave themselves for putting off the first exam tended to put things off less before the next one. Tell us in the comments what you've been putting off. And send this to the friend who always does everything at the last minute."),
}

if __name__ == "__main__":
    out = sys.argv[1]; only = sys.argv[2:]; os.makedirs(out, exist_ok=True)
    BG = (17, 17, 20)
    for name, (draw, line) in L.items():
        if only and name not in only: continue
        T = dur_for(line) + 1.5
        band = os.path.join(out, f"_{name}_band.mp4"); full = os.path.join(out, f"{name}.mp4")
        render_scene(draw, T, band, bg=BG)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", band, "-vf", f"pad=1920:1080:0:0:color=0x{BG[0]:02x}{BG[1]:02x}{BG[2]:02x},vignette=angle=PI/4.5",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", full], check=True)
        os.remove(band); print(name, round(T, 1), flush=True)
