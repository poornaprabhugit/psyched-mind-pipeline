"""Sat 12 Dec "Psychology of People Who Stay Up Late (Even When Tired)" – v5 hybrid scenes (motion kit).
Animation only for cards, data, studies, chapter openers and asks (user rule 8 Dec). Numbers from memory/facts.md.
Usage: python tools/scenes_sat12_v5.py <outdir> [name ...]"""
import math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa
from scenes_tue08_v5 import subscribe_short, dur_for
from scenes_thu10_v5 import pills, clock, HOLD

KR = "Kroese et al., 2014"
JO = "Jones et al., 2019 · Nature Communications"
EX = "Exelmans & Van den Bulck, 2017"
VA = "Valshtein, Oettingen & Gollwitzer, 2020"


def moon(d, c, cx, cy, r, a):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c.fade(GOLD, a))
    d.ellipse((cx - r + r * 0.55, cy - r - r * 0.15, cx + r + r * 0.55, cy + r - r * 0.15), fill=c.bg)


def title(t, T, d, im, c):
    moon(d, c, 330, 400, 130, ease(t / 0.6))
    for k in range(5):
        a = 0.5 + 0.5 * math.sin(t * 3 + k)
        x, y = 160 + k * 90, 220 + (k * 53) % 90
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=c.fade(WHITE, a * ease(t / 0.6)))
    text(d, (1130, 250), "THE PSYCHOLOGY OF PEOPLE WHO", 36, c.fade(GREY, ease(t / 0.6)))
    gold_rule(d, c, 1130, 300, 300, (t - 0.1) / 0.6, 2)
    shimmer_text(d, im, c, (1130, 410), "stay up late", 90, t, 0.25)
    shimmer_text(d, im, c, (1130, 525), "(even when tired)", 70, t, 0.45, col=WHITE)
    pills(d, c, t, ["4 things that play a part", "1 plan that shrank the gap"], 700, 1.8, sz=36)


def q_up(t, T, d, im, c):
    pills(d, c, t, ["tired", "you know you should sleep"], 230, 0.0, sz=44, col=GREY)
    p = ease((t - 1.2) / 0.5)
    if p > 0: d.line((W // 2, 300, W // 2, 300 + 120 * p), fill=c.fade(GOLD, 1), width=6)
    if t > 1.6: shimmer_text(d, im, c, (W // 2, 520), "So what keeps you up?", 92, t, 1.6)


def no_reason(t, T, d, im, c):
    source(d, c, KR, t)
    for i, lb in enumerate(("work", "a baby", "an emergency")):
        q = back((t - 0.1 - i * 0.3) / 0.45)
        if q <= 0: continue
        cx = 560 + i * 400
        d.rounded_rectangle((cx - 185, 300, cx + 185, 420), 60, outline=c.fade(GREY, clamp(q)), width=4)
        text(d, (cx, 360), lb, 42, c.fade(WHITE, clamp(q)))
        s = ease((t - 1.2 - i * 0.2) / 0.3)
        if s > 0: d.line((cx - 195, 362, cx - 195 + 390 * s, 362), fill=c.fade(RED, 1), width=5)
    if t > 2.0: shimmer_text(d, im, c, (W // 2, 600), "nothing is keeping you up", 64, t, 2.0)


def defn(t, T, d, im, c):
    card_live("RESEARCHERS IN THE NETHERLANDS CALLED IT", "Bedtime procrastination",
              "going to bed later than you meant to, with nothing stopping you", KR)(t, T, d, im, c)


def gap_check(t, T, d, im, c):
    text(d, (W // 2, 150), "QUICK CHECK", 40, c.fade(GREY, ease(t / 0.5)))
    a = ease(t / 0.5); b = ease((t - 1.2) / 0.5)
    clock(d, c, 560, 430, 170, 0, a, h=11, m=0)
    text(d, (560, 660), "planned", 42, c.fade(WHITE, a), b=False)
    if b > 0:
        clock(d, c, 1360, 430, 170, 0, b, h=12, m=40 * b)
        text(d, (1360, 660), "actually", 42, c.fade(WHITE, b), b=False)
    if t > 2.2:
        q = ease((t - 2.2) / 0.5)
        gold_rule(d, c, W // 2, 430, 140 * q, 1, 5)
        text(d, (W // 2, 380), "your gap", 44, c.fade(GOLD, q))


def helix(t, T, d, im, c, x0=360, x1=1560, cy=430, amp=150, a=1.0):
    for i in range(48):
        f = i / 47
        x = x0 + (x1 - x0) * f
        ph = f * 4 * math.pi + t * 1.5
        y1 = cy + amp * math.sin(ph); y2 = cy - amp * math.sin(ph)
        d.line((x, y1, x, y2), fill=c.fade(DIM, a * 0.8), width=3)
        d.ellipse((x - 9, y1 - 9, x + 9, y1 + 9), fill=c.fade(GOLD, a))
        d.ellipse((x - 9, y2 - 9, x + 9, y2 + 9), fill=c.fade(WHITE, a * 0.8))


def genes(t, T, d, im, c):
    source(d, c, JO, t)
    helix(t, T, d, im, c, a=ease(t / 0.6))
    text(d, (W // 2, 720), "partly in your genes", 48, c.fade(GOLD2, ease((t - 0.8) / 0.5)), b=False)


def dna_number(t, T, d, im, c):
    source(d, c, JO, t)
    helix(t, T, d, im, c, cy=300, amp=90, a=0.5)
    n1 = int(697828 * ease((t - 0.1) / 0.5))
    text(d, (620, 560), f"{n1:,}", 96, c.fade(WHITE, ease(t / 0.4)))
    text(d, (620, 650), "people's genes", 40, c.fade(GREY, ease(t / 0.4)), b=False)
    if t > 1.6:
        n2 = int(351 * ease((t - 1.6) / 1.0))
        text(d, (1300, 560), f"{n2}", 96, c.fade(GOLD, 1))
        text(d, (1300, 650), "places linked to being a morning person", 36, c.fade(GREY, ease((t - 1.6) / 0.5)), b=False)


def min25(t, T, d, im, c):
    source(d, c, JO, t)
    text(d, (W // 2, 160), "SLEEP TIMING", 40, c.fade(GREY, ease(t / 0.5)))
    x0, x1 = 300, 1620
    sc = (x1 - x0) / 240  # 4 hours on the axis, 22:00–02:00
    for k, lb in enumerate(("10 PM", "11 PM", "midnight", "1 AM", "2 AM")):
        x = x0 + k * 60 * sc
        d.line((x, 640, x, 660), fill=c.fade(DIM, 1), width=3)
        text(d, (x, 700), lb, 30, c.fade(GREY, 1), b=False)
    d.line((x0, 640, x1, 640), fill=c.fade(DIM, 1), width=3)
    p = ease((t - 0.4) / 1.2)
    for i, (lab, start, col) in enumerate((("most morning genes", 85, GOLD), ("fewest", 110, (150, 150, 160)))):
        y = 330 + i * 150
        x = x0 + start * sc
        d.rounded_rectangle((x, y - 34, x + (x1 - x) * p, y + 34), 34, fill=c.fade(col, 1))
        text(d, (x - 20, y), lab, 34, c.fade(WHITE, ease((t - 0.2) / 0.5)), b=False, anchor="rm")
    if t > 1.8:
        q = ease((t - 1.8) / 0.5)
        xa, xb = x0 + 85 * sc, x0 + 110 * sc
        d.line((xa, 560, xb, 560), fill=c.fade(GOLD, q), width=5)
        text(d, ((xa + xb) / 2, 590), "≈ 25 min", 40, c.fade(GOLD, q))


def night_yours(t, T, d, im, c):
    text(d, (W // 2, 160), "WHO THE DAY BELONGS TO", 40, c.fade(GREY, ease(t / 0.5)))
    x0, x1, y = 200, 1720, 430
    blocks = (("work", 0.0, 0.32), ("school", 0.32, 0.45), ("family", 0.45, 0.62), ("messages", 0.62, 0.78))
    for i, (lb, a0, a1) in enumerate(blocks):
        q = ease((t - 0.2 - i * 0.3) / 0.4)
        if q <= 0: continue
        xa, xb = x0 + (x1 - x0) * a0 + 6, x0 + (x1 - x0) * a1 - 6
        d.rounded_rectangle((xa, y - 70, xb, y + 70), 18, fill=c.fade((60, 60, 70), q))
        text(d, ((xa + xb) / 2, y), lb, 36, c.fade(WHITE, q), b=False)
    q = back((t - 1.6) / 0.5)
    if q > 0:
        xa, xb = x0 + (x1 - x0) * 0.78 + 6, x1
        d.rounded_rectangle((xa, y - 70, xb, y + 70), 18, fill=c.fade(GOLD, clamp(q)))
        text(d, ((xa + xb) / 2, y), "11 PM", 36, c.fade((17, 17, 20), clamp(q)))
        text(d, ((xa + xb) / 2, y + 120), "yours", 48, c.fade(GOLD, clamp(q)))
    text(d, (x0 + (x1 - x0) * 0.39, y + 120), "everyone else", 40, c.fade(GREY, ease((t - 1.4) / 0.5)), b=False)


def near_far(t, T, d, im, c):
    a = ease(t / 0.4)
    s = 1 + 0.05 * math.sin(t * 3)
    cx, cy = 470, 420
    d.rounded_rectangle((cx - 230 * s, cy - 140 * s, cx + 230 * s, cy + 140 * s), 24, outline=c.fade(WHITE, a), width=5)
    d.polygon([(cx - 45 * s, cy - 65 * s), (cx - 45 * s, cy + 65 * s), (cx + 65 * s, cy)], fill=c.fade(GOLD, a))
    text(d, (cx, 640), "NEXT EPISODE", 44, c.fade(GOLD, a))
    text(d, (cx, 700), "one click away", 34, c.fade(GREY, a), b=False)
    p = ease((t - 0.8) / 1.0)
    vx, vy = 1450, 360
    d.polygon([(1000, 800), (1700, 800), (vx + 16, vy), (vx - 16, vy)], fill=c.fade((34, 34, 40), p))
    if p > 0.6:
        q = ease((t - 1.6) / 0.5)
        d.ellipse((vx - 28, vy - 80, vx + 28, vy - 24), fill=c.fade(GOLD2, q))
        for k in range(8):
            ang = k * math.pi / 4
            d.line((vx + 38 * math.cos(ang), vy - 52 + 38 * math.sin(ang), vx + 52 * math.cos(ang), vy - 52 + 52 * math.sin(ang)), fill=c.fade(GOLD2, q), width=3)
        text(d, (1130, 280), "A RESTED MORNING", 36, c.fade(GREY, q))
        text(d, (1130, 325), "hours away", 32, c.fade(GREY, q), b=False)


def autoplay(t, T, d, im, c):
    cx, cy = W // 2, 400
    d.rounded_rectangle((cx - 420, cy - 240, cx + 420, cy + 240), 24, outline=c.fade(DIM, ease(t / 0.4)), width=4)
    frac = clamp(t / 4.0)
    ring(d, cx, cy, 110, 1, c.fade(DIM, 1), 12)
    ring(d, cx, cy, 110, frac, c.fade(GOLD, 1), 12)
    n = max(1, 5 - int(t))
    text(d, (cx, cy), str(n), 80, c.fade(WHITE, 1))
    text(d, (cx, cy + 180), "next episode in…", 40, c.fade(GREY, ease(t / 0.5)), b=False)


def binge(t, T, d, im, c):
    source(d, c, EX, t)
    text(d, (W // 2, 160), "423 YOUNG ADULTS", 44, c.fade(GREY, ease(t / 0.5)))
    n = int(100 * ease((t - 0.2) / 1.2))
    for i in range(n):
        r_, k = divmod(i, 20)
        x = 400 + k * 56; y = 270 + r_ * 80
        person(d, x, y, 1.8, c.fade(GOLD if i < 81 else (90, 90, 100), 1))
    if t > 1.6: text(d, (W // 2, 720), "≈ 8 in 10 called themselves binge-watchers", 46, c.fade(GOLD2, ease((t - 1.6) / 0.5)), b=False)


def chain(t, T, d, im, c):
    source(d, c, EX, t)
    labs = ("more binge-watching", "mind switched on at bedtime", "worse sleep")
    for i, lb in enumerate(labs):
        q = back((t - 0.2 - i * 0.6) / 0.45)
        if q <= 0: continue
        cx = 380 + i * 580
        d.rounded_rectangle((cx - 250, 360, cx + 250, 500), 30, outline=c.fade(GOLD if i == 1 else WHITE, clamp(q)), width=5)
        for j, ln in enumerate(wrap(d, lb, 40, 440)):
            text(d, (cx, 410 + j * 50), ln, 40, c.fade(WHITE, clamp(q)))
        if i:
            d.line((cx - 330, 430, cx - 270, 430), fill=c.fade(GOLD, clamp(q)), width=6)
            d.polygon([(cx - 270, 415), (cx - 250, 430), (cx - 270, 445)], fill=c.fade(GOLD, clamp(q)))
    if t > 0.6: text(d, (W // 2, 640), "a survey at one point in time – a link, not proof", 38, c.fade(GREY, ease((t - 2.2) / 0.5)), b=False)


def steps(t, T, d, im, c):
    source(d, c, VA, t)
    text(d, (W // 2, 160), "A SHORT WRITING EXERCISE · EXAMPLE", 40, c.fade(GREY, ease(t / 0.5)))
    for i, (k, v) in enumerate((("WISH", "get to bed on time"), ("BEST PART", "waking up rested"), ("OBSTACLE", "…"), ("PLAN", "if… then…"))):
        q = back((t - 0.3 - i * 0.45) / 0.45)
        if q <= 0: continue
        cx = 330 + i * 420
        d.rounded_rectangle((cx - 180, 300, cx + 180, 520), 24, outline=c.fade(GOLD if i in (0, 3) else WHITE, clamp(q)), width=4)
        text(d, (cx, 350), k, 34, c.fade(GOLD, clamp(q)))
        for j, ln in enumerate(wrap(d, v, 34, 320, False)):
            text(d, (cx, 420 + j * 44), ln, 34, c.fade(WHITE, clamp(q)), b=False)


def ifthen(t, T, d, im, c):
    source(d, c, VA, t)
    s1 = "If it's 11 o'clock,"; s2 = "then I stop and get ready for bed."
    n1 = int(len(s1) * clamp((t - 0.3) / 0.9)); n2 = int(len(s2) * clamp((t - 1.4) / 1.2))
    d.text((300, 340), s1[:n1], font=F(76), fill=c.fade(GOLD, 1), anchor="lm")
    d.text((300, 470), s2[:n2], font=F(64), fill=c.fade(WHITE, 1), anchor="lm")
    text(d, (W // 2, 180), "OBSTACLE: THE URGE TO KEEP WATCHING", 38, c.fade(GREY, ease(t / 0.5)))


def gap_number(t, T, d, im, c):
    source(d, c, VA, t)
    text(d, (W // 2, 150), "EXPERIMENT 1 · GAP SHRANK PER NIGHT", 40, c.fade(GREY, ease(t / 0.5)))
    for i, (lab, v, col) in enumerate((("with the plan", 33, GOLD), ("other group", 14, (150, 150, 160)))):
        y = 320 + i * 160
        w = 1100 * v / 33 * ease((t - 0.4 - i * 0.2) / 1.0)
        text(d, (440, y), lab, 40, c.fade(WHITE, ease((t - 0.2) / 0.5)), b=False, anchor="rm")
        d.rounded_rectangle((470, y - 40, 470 + max(10, w), y + 40), 40, fill=c.fade(col, 1))
        if t > 1.4: text(d, (470 + w + 30, y), f"≈ {v} min", 44, c.fade(col, ease((t - 1.4) / 0.4)), anchor="lm")
    if t > 2.4: text(d, (W // 2, 700), "experiment 2: the gap ended up more than half an hour smaller", 38, c.fade(GOLD2, ease((t - 2.4) / 0.5)), b=False)


def try_plan(t, T, d, im, c):
    source(d, c, VA, t)
    rows = (("Bedtime tonight:", "____"), ("What will keep me up:", "____"), ("If it's that time,", "then I will…"))
    for i, (k, v) in enumerate(rows):
        q = ease((t - 0.3 - i * 0.9) / 0.5)
        if q <= 0: continue
        y = 300 + i * 140
        d.text((360 - int(30 * (1 - q)), y), k, font=F(58), fill=c.fade(WHITE, q), anchor="lm")
        d.text((360 + d.textlength(k + "  ", font=F(58)), y), v, font=F(58), fill=c.fade(GOLD, q), anchor="lm")


def comment_gap(t, T, d, im, c):
    q = back(t / 0.5)
    x0, y0, x1, y1 = 300, 260, 1620, 520
    off = int(40 * (1 - clamp(q)))
    d.rounded_rectangle((x0, y0 + off, x1, y1 + off), 40, outline=c.fade(GOLD, clamp(q)), width=5)
    d.polygon([(460, y1 + off), (520, y1 + off), (440, y1 + 70 + off)], fill=c.fade(GOLD, clamp(q)))
    s = "What's your gap – and what keeps you up?"
    n = int(len(s) * clamp((t - 0.4) / 1.6))
    d.text((x0 + 60, 390 + off), s[:n], font=F(50), fill=c.fade(WHITE, 1), anchor="lm")
    if t > 2.2: text(d, (W // 2, 660), "send this to the night owl in your life", 42, c.fade(GOLD2, ease((t - 2.2) / 0.5)), b=False)


def dose(t, T, d, im, c):
    source(d, c, EX, t)
    text(d, (W // 2, 150), "MORE BINGE-WATCHING · WORSE SLEEP (SURVEY)", 40, c.fade(GREY, ease(t / 0.5)))
    for i, (lb, h) in enumerate((("rarely", 0.25), ("sometimes", 0.5), ("often", 0.85))):
        x = 560 + i * 400; base = 700
        hh = 380 * h * ease((t - 0.4 - i * 0.3) / 0.8)
        d.rounded_rectangle((x - 80, base - hh, x + 80, base), 14, fill=c.fade(GOLD, 1))
        text(d, (x, base + 50), lb, 38, c.fade(WHITE, ease((t - 0.2) / 0.5)), b=False)
    d.line((340, 700, 1580, 700), fill=c.fade(DIM, 1), width=3)
    if t > 1.8: text(d, (W // 2, 790), "poorer sleep · more tired · more trouble sleeping", 38, c.fade(GOLD2, ease((t - 1.8) / 0.5)), b=False)
    text(d, (250, 470), "sleep problems", 32, c.fade(GREY, ease((t - 0.6) / 0.5)), b=False)


def honest(t, T, d, im, c):
    source(d, c, VA, t)
    text(d, (W // 2, 150), "THE HONEST PART", 42, c.fade(GREY, ease(t / 0.5)))
    rows = (("went to bed much earlier?", False), ("slept longer?", False), ("gap shrank?", True))
    for i, (lb, ok) in enumerate(rows):
        q = ease((t - 0.4 - i * 0.6) / 0.4)
        if q <= 0: continue
        y = 300 + i * 130
        d.text((520, y), lb, font=F(56), fill=c.fade(WHITE, q), anchor="lm")
        col = GOLD if ok else RED
        if ok: d.line((1420, y, 1445, y + 25, 1490, y - 25), fill=c.fade(col, q), width=10)
        else:
            d.line((1420, y - 25, 1470, y + 25), fill=c.fade(col, q), width=10); d.line((1470, y - 25, 1420, y + 25), fill=c.fade(col, q), width=10)
    if t > 2.4: text(d, (W // 2, 720), "they picked a bedtime they could actually keep", 42, c.fade(GOLD2, ease((t - 2.4) / 0.5)), b=False)


def min25b(t, T, d, im, c):
    source(d, c, JO, t)
    q = ease(t / 0.4)
    shimmer_text(d, im, c, (W // 2, 400), "≈ 25 min", 130, t, 0.0)
    text(d, (W // 2, 530), "a small nudge", 50, c.fade(WHITE, ease((t - 0.8) / 0.4)), b=False)
    text(d, (W // 2, 620), "the gap between the most and fewest morning genes", 38, c.fade(GOLD2, ease((t - 1.6) / 0.5)), b=False)


def ch_then(fn):  # first content of a chapter after the opener
    return fn


L = {
    "title": (title, "This is the psychology of people who stay up late – even when they're tired. Four things that play a part, and the one plan that shrank the gap in two experiments."),
    "q_up": (q_up, "So if you're tired, and you know you should sleep – what keeps you up?"),
    "ch1": (chapter_opener("01", "It has a name", no_reason, hold=HOLD), "Number one. There's no reason – and that's exactly what makes it a habit worth studying. one two"),
    "defn": (defn, "Researchers in the Netherlands gave it a name: bedtime procrastination. Going to bed later than you meant to, when nothing is stopping you."),
    "gap": (gap_check, "Quick check. What time did you plan to sleep last night? And what time did you actually sleep? Hold on to that gap."),
    "ch2": (chapter_opener("02", "Some are wired late (a little)", genes, hold=HOLD), "Number two. Some people really are night owls. It's partly in your genes. one two"),
    "dna": (dna_number, "One study looked at the genes of almost seven hundred thousand people and found three hundred and fifty-one places in our DNA linked to being a morning person."),
    "min25": (min25, "But here's the size of it. Even the people carrying the most of these morning variants slept only about twenty-five minutes earlier than the people carrying the fewest."),
    "min25b": (min25b, "That's a difference of about twenty-five minutes – a small nudge."),
    "ch3": (chapter_opener("03", "The night feels like yours", night_yours, hold=HOLD), "Number three. This one doesn't come from a lab. It comes from the people who gave it a name. The night is the only time that feels like theirs."),
    "near_far": (near_far, "And the next episode is one click away. A rested morning is hours away."),
    "ch4": (chapter_opener("04", "One more episode", autoplay, hold=HOLD), "Number four. It may not be the TV itself. It may be the way you watch it. one two"),
    "binge": (binge, "Researchers surveyed four hundred and twenty-three young adults. About eight in ten called themselves binge-watchers – several episodes in one sitting."),
    "chain": (chain, "The link ran through one thing: how switched on their mind was at bedtime. A story with a cliffhanger can keep you thinking – even after the screen goes dark."),
    "sub": (subscribe_short, "If this is useful, subscribe – one everyday habit, checked against research, every week."),
    "steps": (steps, "Hundreds of college students did a short writing exercise. Each picked their own wish – for example, get to bed on time – and the best part of it, like waking up rested."),
    "ifthen": (ifthen, "Then the obstacle – like the urge to keep watching videos. And a plan: If it's eleven o'clock, then I stop what I'm doing and get ready for bed."),
    "gapnum": (gap_number, "In the first experiment, the gap between their planned bedtime and their real one shrank by about thirty-three minutes a night, versus fourteen for the other group. In the second, it ended up more than half an hour smaller than the other group's."),
    "dose": (dose, "The more often people binge-watched, the worse they said they slept – more tired, more trouble sleeping."),
    "honest": (honest, "But here's the honest part: they didn't go to bed much earlier. The gap shrank mostly because they picked a bedtime they could actually keep."),
    "answer": (title_reveal("BACK TO THE QUESTION", "What keeps you up", "when you're tired?"), "So what keeps you up when you're tired? Not one thing. one two"),
    "try": (chapter_opener("✓", "One thing to try today", try_plan, hold=HOLD), "One thing to try today, from those experiments. Pick a bedtime for tonight that you'll really keep. Name the one thing most likely to keep you up. Then finish this sentence: If it's that time, then I will… – and put it where you'll see it."),
    "comment": (comment_gap, "Tell us in the comments: what's your gap – and what keeps you up? And send this to the night owl in your life."),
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
