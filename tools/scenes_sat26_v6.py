"""Long 14 (Sat 26 Dec 2026) – New Year's resolutions. Animated motion-kit scenes (v6 style).
Line texts from batches/2026-12-19-long/script-sat26-resolutions.md. Usage: python tools/scenes_sat26_v6.py <outdir> [name ...]"""
import math, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa
from scenes_tue08_v5 import subscribe_short, dur_for
from scenes_mon14_v6 import words_in, wrap_in, kicker, count, stretched, source

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "batches/2026-12-19-long/script-sat26-resolutions.md")
LINES = {}
for m in re.finditer(r"\*\*(L\d+[bc]?)\*\* `[\d:]+` ([^\n]*)", open(SCRIPT, encoding="utf-8").read()):
    LINES[m.group(1)] = re.sub(r"\s*(\*\*\[.*?\]\*\*|_\(.*?\)_).*$", "", m.group(2)).strip()
OS = "Oscarsson et al., 2020 · PLOS ONE"


def note(d, c, x, y, s, a, lines=("STOP …", "START …"), strike=0.0, col2=GOLD):
    d.rounded_rectangle((x - 260 * s, y - 200 * s, x + 260 * s, y + 200 * s), int(18 * s), fill=c.fade((236, 232, 220), a))
    for k in range(5): d.line((x - 220 * s, y - 120 * s + k * 60 * s, x + 220 * s, y - 120 * s + k * 60 * s), fill=c.fade((200, 196, 186), a), width=2)
    text(d, (x - 200 * s, y - 70 * s), lines[0], int(60 * s), c.fade((40, 40, 44), a), anchor="lm")
    if strike > 0: d.line((x - 210 * s, y - 70 * s, x - 210 * s + 380 * s * ease(strike), y - 70 * s), fill=c.fade(RED, a), width=int(8 * s))
    text(d, (x - 200 * s, y + 50 * s), lines[1], int(60 * s), c.fade((150, 115, 0), a), anchor="lm")


def title(t, T, d, im, c):
    note(d, c, W // 2, 470, 0.8, ease(t / 0.5), strike=(t - 2.0) / 0.8)
    words_in(d, c, (W // 2, 150), "WHY SOME NEW YEAR'S RESOLUTIONS LAST", 64, t, 0.2, 1.0, GOLD)
    words_in(d, c, (W // 2, 790), "a year-long study of 1,066 people", 44, t, 1.6, 0.8, WHITE, b=False)


def stopstart(t, T, d, im, c):
    kicker(d, c, "YOUR RESOLUTION", t)
    a1 = ease((t - 0.3) / 0.4); a2 = ease((t - 1.6) / 0.4)
    p1 = 1 + 0.05 * math.sin(t * 5) if 0.3 < t < 1.6 else 1
    text(d, (560, 430), "STOPPING", int(90 * p1), c.fade(WHITE, a1)); text(d, (560, 550), "something?", 48, c.fade(GREY, a1), b=False)
    text(d, (W // 2, 440), "or", 60, c.fade(GREY, a2))
    p2 = 1 + 0.05 * math.sin(t * 5) if t > 1.6 else 1
    text(d, (1360, 430), "STARTING", int(90 * p2), c.fade(GOLD, a2)); text(d, (1360, 550), "something?", 48, c.fade(GREY, a2), b=False)


def study(t, T, d, im, c):
    source(d, c, OS, t)
    kicker(d, c, "SWEDEN · LAST WEEK OF DECEMBER", t)
    shimmer_text(d, im, c, (W // 2, 330), f"{int(count(t, 0.2, 1.6, 0, 1066)):,} people", 110, t, 0.1)
    for k in range(12):  # 12 month dots light up = followed for a year
        x = 460 + k * 91; a = ease((t - 1.6 - k * 0.12) / 0.25)
        d.ellipse((x - 18, 520 - 18, x + 18, 520 + 18), fill=c.fade(GOLD if a > 0.5 else DIM, max(a, 0.4)))
        text(d, (x, 575), "JFMAMJJASOND"[k], 30, c.fade(GREY, 1), b=False)
    words_in(d, c, (W // 2, 700), "followed for a whole year", 54, t, 2.2, 0.8, WHITE)


def cats(t, T, d, im, c):
    source(d, c, OS, t)
    kicker(d, c, "MOST COMMON RESOLUTIONS", t)
    for i, (lab, v) in enumerate((("physical health", 33), ("weight", 20), ("eating habits", 13), ("everything else", 34))):
        y = 300 + i * 120; t0 = 0.3 + i * 0.5; a = ease((t - t0) / 0.3); col = GREY if i == 3 else GOLD
        w = 1000 * v / 40 * ease_io((t - t0) / 1.0)
        d.rounded_rectangle((640, y - 34, 640 + w, y + 34), 12, fill=c.fade(col, a))
        text(d, (610, y), lab, 42, c.fade(WHITE, a), b=False, anchor="rm"); text(d, (660 + w, y), f"{count(t, t0, 1.0, 0, v):.0f}%", 44, c.fade(col, a), anchor="lm")


MONTHS = [88.8, 80.9, 75.1, 74.4, 73.6, 67.8, 71.1, 71.6, 73.7, 69.4, 66.2, 54.7]
RESP = [88.5, None, None, None, None, None, None, None, None, 48.4, None, 68.7]


def monthly(answered):
    def draw(t, T, d, im, c):
        source(d, c, OS, t)
        kicker(d, c, "SAID THEY WERE ON TRACK · % OF THOSE WHO ANSWERED", t)
        x0, x1, y0, y1 = 360, 1560, 220, 680
        def xy(i, v): return x0 + (x1 - x0) * i / 11, y1 - (y1 - y0) * (v - 40) / 60
        for i in range(12): text(d, (x0 + (x1 - x0) * i / 11, y1 + 40), "JFMAMJJASOND"[i], 32, c.fade(GREY, 1), b=False)
        p = 11.0 if answered else ease_io((t - 0.3) / 3.0) * 11
        pts = [xy(i, v) for i, v in enumerate(MONTHS)]
        for i in range(11):
            f = clamp(p - i)
            if f <= 0: break
            (ax, ay), (bx, by) = pts[i], pts[i + 1]
            d.line((ax, ay, ax + (bx - ax) * f, ay + (by - ay) * f), fill=c.fade(GOLD, 1), width=8)
        for i, (x, y) in enumerate(pts):
            if p >= i - 0.01: d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=c.fade(GOLD, 1))
        if p >= 0: text(d, (pts[0][0], pts[0][1] - 50), "89%", 44, c.fade(GOLD, 1))
        if p >= 10.99: text(d, (pts[11][0], pts[11][1] - 50), "55%", 44, c.fade(GOLD, ease((t - 3.3) / 0.4) if not answered else 1))
        if answered:  # grey response-rate line falls (Jan → Oct), rises in Dec
            q = ease_io((t - 0.5) / 2.0)
            r = [(0, 88.5), (9, 48.4), (11, 68.7)]
            for (i0, v0), (i1, v1) in zip(r, r[1:]):
                (ax, ay), (bx, by) = xy(i0, v0), xy(i1, v1)
                d.line((ax, ay, ax + (bx - ax) * q, ay + (by - ay) * q), fill=c.fade(GREY, 1), width=5)
            words_in(d, c, (W // 2, 790), "grey: share of people still answering", 42, t, 1.0, 0.8, GREY, b=False)
    return draw


def fiftyfive(t, T, d, im, c):
    source(d, c, OS, t)
    kicker(d, c, "ONE YEAR LATER", t)
    ring(d, W // 2, 420, 200, 0, GOLD, 26, c.fade(DIM, 1))
    ring(d, W // 2, 420, 200, 0.55 * ease_io((t - 0.3) / 1.6), c.fade(GOLD, 1), 26)
    text(d, (W // 2, 420), f"{count(t, 0.3, 1.6, 0, 55):.0f}%", 120, c.fade(GOLD, 1))
    words_in(d, c, (W // 2, 720), "said they'd kept it · self-reported, of those still answering", 42, t, 1.6, 1.2, WHITE, b=False)


def ch2(t, T, d, im, c):
    stopstart(t, T, d, im, c)


def bars(t, T, d, im, c):
    source(d, c, OS + " · N = 730", t)
    kicker(d, c, "SAID THEY SUCCEEDED AFTER A YEAR", t)
    for i, (lab, v, col, t0) in enumerate((("START goals", 58.9, GOLD, 0.3), ("STOP goals", 47.1, WHITE, 1.2))):
        x = 760 + i * 400; a = ease((t - t0) / 0.3); h = 420 * v / 70 * ease_io((t - t0) / 1.2)
        d.rounded_rectangle((x - 110, 680 - h, x + 110, 680), 14, fill=c.fade(col, a))
        text(d, (x, 640 - h), f"{count(t, t0, 1.2, 0, v):.1f}%", 52, c.fade(col, a)); text(d, (x, 730), lab, 42, c.fade(col, a))


def twothirds(t, T, d, im, c):
    source(d, c, OS, t)
    kicker(d, c, "MAIN RESOLUTION", t)
    for k in range(3):
        a = back((t - 0.3 - k * 0.4) / 0.5); col = GOLD if k < 2 else WHITE
        if a > 0: person(d, 680 + k * 280, 470, 8 * clamp(a), c.fade(col, clamp(a)))
    words_in(d, c, (W // 2, 700), "nearly 2 in 3 wrote a START goal", 60, t, 1.6, 0.8, GOLD)


def small(t, T, d, im, c):
    bars(min(t, 2.6) + 0.0 * t, T, d, im, c)
    sa = back((t - 2.0) / 0.5)
    if sa > 0:
        d.rounded_rectangle((W // 2 - 640, 770, W // 2 + 640, 850), 18, outline=c.fade(GOLD, clamp(sa)), width=4, fill=c.bg)
        text(d, (W // 2, 810), "SMALL EFFECT · PEOPLE CHOSE THEIR GOALS · A LINK, NOT PROOF", 32, c.fade(GOLD, clamp(sa)))


def groups(t, T, d, im, c):
    source(d, c, OS, t)
    kicker(d, c, "3 GROUPS, CHOSEN AT RANDOM", t)
    for i, (lab, n) in enumerate((("basic info", 1), ("some support", 2), ("extended support", 4))):
        x = 520 + i * 440; a = ease((t - 0.3 - i * 0.6) / 0.4)
        for k in range(n):
            d.rounded_rectangle((x - 70 + k * 14, 400 - k * 20, x + 70 + k * 14, 560 - k * 20), 10, fill=c.fade((236, 232, 220), a), outline=c.fade(DIM, a), width=3)
        text(d, (x, 650), lab, 44, c.fade(WHITE, a))
    words_in(d, c, (W // 2, 760), "more papers = more help", 46, t, 2.2, 0.8, GREY, b=False)


def gbars(tag=False):
    def draw(t, T, d, im, c):
        source(d, c, OS + " · average across the year", t)
        kicker(d, c, "SAID THEY WERE ON TRACK", t)
        for i, (lab, v, col, t0) in enumerate((("basic", 55.9, WHITE, 0.3), ("some support", 62.3, GOLD, 1.0), ("extended", 52.5, WHITE, 1.7))):
            x = 560 + i * 400; a = ease((t - t0) / 0.3); h = 420 * v / 70 * ease_io((t - t0) / 1.0)
            d.rounded_rectangle((x - 110, 680 - h, x + 110, 680), 14, fill=c.fade(col, a))
            text(d, (x, 640 - h), f"{count(t, t0, 1.0, 0, v):.1f}%", 50, c.fade(col, a)); text(d, (x, 730), lab, 40, c.fade(col, a))
        if not tag and t > 2.8:
            words_in(d, c, (W // 2, 810), "some support = name one person to support you", 42, t, 2.8, 0.8, GOLD, b=False)
        if tag:
            sa = back((t - 1.6) / 0.5)
            if sa > 0:
                d.rounded_rectangle((1360 - 300, 150, 1360 + 300, 250), 16, outline=c.fade(GOLD, clamp(sa)), width=4, fill=c.bg)
                text(d, (1360, 200), "told to write START goals", 36, c.fade(GOLD, clamp(sa)))
            words_in(d, c, (W // 2, 110), "the wording alone isn't the whole story", 44, t, 2.6, 0.8, WHITE, b=False)
    return draw


def enjoy(t, T, d, im, c):
    source(d, c, "Woolley & Fishbach, 2017", t)
    kicker(d, c, "NEW YEAR'S RESOLUTIONS · WHAT PREDICTED STICKING WITH IT?", t)
    a1 = ease((t - 0.3) / 0.4); a2 = ease((t - 1.6) / 0.4)
    text(d, (640, 380), "long-term payoff", 64, c.fade(GREY, a1)); text(d, (1280, 380), "enjoying it now", 64, c.fade(GOLD, a2))
    xa = ease((t - 1.0) / 0.3)
    if xa > 0: text(d, (640, 500), "✗", 90, c.fade(RED, xa))
    ca = back((t - 2.2) / 0.4)
    if ca > 0: text(d, (1280, 500), "✓", int(90 * clamp(ca)) + 1, c.fade(GREEN, clamp(ca)))


def uschina(t, T, d, im, c):
    source(d, c, "Woolley, Giurge & Fishbach, 2025", t)
    kicker(d, c, "NEWER STUDIES", t)
    for i, (lab, sub_, t0) in enumerate((("US", "a whole year", 0.3), ("CHINA", "same pattern", 1.2))):
        x = 680 + i * 560; a = back((t - t0) / 0.5)
        if a > 0:
            ring(d, x, 420, 140, ease_io((t - t0) / 1.2), c.fade(GOLD, 1), 16, c.fade(DIM, 1))
            text(d, (x, 420), lab, 64, c.fade(GOLD, clamp(a))); text(d, (x, 610), sub_, 42, c.fade(WHITE, clamp(a)), b=False)
    words_in(d, c, (W // 2, 760), "enjoying it predicted sticking with it", 52, t, 2.2, 0.8, GOLD)


def arrows(t, T, d, im, c):
    kicker(d, c, "OUR READING", t)
    for i, (a_, b_, col, t0) in enumerate((("IMPORTANCE", "what you choose", WHITE, 0.3), ("ENJOYMENT", "what keeps you going", GOLD, 1.6))):
        y = 360 + i * 200; a = ease((t - t0) / 0.4); p = ease_io((t - t0 - 0.3) / 0.8)
        text(d, (620, y), a_, 60, c.fade(col, a), anchor="rm")
        d.line((660, y, 660 + 300 * p, y), fill=c.fade(col, a), width=8)
        if p > 0.95: d.polygon([(960, y - 18), (995, y), (960, y + 18)], fill=c.fade(col, a))
        text(d, (1030, y), b_, 56, c.fade(col, ease((t - t0 - 1.0) / 0.4)), b=False, anchor="lm")


def answer(t, T, d, im, c):
    kicker(d, c, "THE ANSWER", t)
    wrap_in(d, c, W // 2, 380, "Why some resolutions last", 92, t, 0.1, 0.8, GOLD)


def recap(t, T, d, im, c):
    kicker(d, c, "IN THESE STUDIES, THE ONES THAT LASTED…", t)
    for i, (s, t0) in enumerate((("START, not just stop", 0.4), ("a little support", 2.0), ("enjoy it now", 3.6))):
        y = 300 + i * 150; a = ease((t - t0) / 0.4)
        ck = back((t - t0) / 0.5)
        if ck > 0: text(d, (560, y), "✓", int(80 * clamp(ck)) + 1, c.fade(GOLD, clamp(ck)))
        words_in(d, c, (1000, y), s, 64, t, t0 + 0.1, 0.6, WHITE)


def tryit(t, T, d, im, c):
    kicker(d, c, "ONE IDEA TO TEST", t)
    note(d, c, 860, 450, 0.9, ease(t / 0.4), strike=(t - 1.0) / 0.8)
    words_in(d, c, (860, 760), "something you'd enjoy", 46, t, 1.8, 0.8, GOLD, b=False)
    a = ease((t - 2.8) / 0.4)
    person(d, 1500, 430, 8, c.fade(GOLD, a)); text(d, (1500, 640), "tell one person", 40, c.fade(GOLD, a), b=False)


def end(t, T, d, im, c):
    shimmer_text(d, im, c, (W // 2, 380), "Thanks for watching", 96, t, 0.1)


def sub(t, T, d, im, c): subscribe_short(t, T, d, im, c)


BASE = {"title": 3.6, "stopstart": 2.8, "study": 3.4, "cats": 3.4, "mA": 3.8, "mB": 3.2, "55": 3.2, "bars": 2.6, "two": 2.8, "small": 3.0,
        "groups": 3.4, "gb": 3.4, "gbt": 3.6, "enjoy": 3.0, "us": 3.2, "arrows": 3.2, "answer": 1.6, "recap": 4.6, "try": 3.6}
S = {"title": title, "stopstart": stopstart, "study": study, "cats": cats, "mA": monthly(False), "mB": monthly(True), "55": fiftyfive,
     "bars": bars, "two": twothirds, "small": small, "groups": groups, "gb": gbars(False), "gbt": gbars(True), "enjoy": enjoy,
     "us": uschina, "arrows": arrows, "answer": answer, "recap": recap, "try": tryit}
for k, b in BASE.items(): S[k] = stretched(S[k], b)
SCENES = {"title": (S["title"], "L2"), "stopstart": (S["stopstart"], "L4"),
          "ch1": (chapter_opener("01", "A year of resolutions", S["study"], hold=1.8), "L6"), "cats": (S["cats"], "L7"),
          "monthly": (S["mA"], "L9"), "answered": (S["mB"], "L9b"), "55": (S["55"], "L10"),
          "ch2": (chapter_opener("02", "Start or stop", None, hold=2.4), "L11"), "bars": (S["bars"], "L13"), "two": (S["two"], "L13b"),
          "small": (S["small"], "L14"), "ch3": (chapter_opener("03", "More help, less success?", S["groups"], hold=1.8), "L17"),
          "gbars": (S["gb"], "L18"), "gtag": (S["gbt"], "L19b"), "sub": (sub, "L20"),
          "ch4": (chapter_opener("04", "The part you enjoy", S["enjoy"], hold=1.8), "L22"), "us": (S["us"], "L24"),
          "arrows": (S["arrows"], "L27"), "answer": (S["answer"], "L28"), "recap": (S["recap"], "L29"), "try": (S["try"], "L31"), "end": (end, None)}

if __name__ == "__main__":
    out = sys.argv[1]; only = sys.argv[2:]; os.makedirs(out, exist_ok=True)
    BG = (17, 17, 20)
    for name, (draw, key) in SCENES.items():
        if only and name not in only: continue
        T = 7.0 if key is None else len(LINES[key].split()) / 2.75 + 1.8 + (1.8 if name.startswith('ch') else 0)  # voice 0.88; never shorter than the line (MPT loops)
        band = os.path.join(out, f"_{name}_band.mp4"); full = os.path.join(out, f"{name}.mp4")
        render_scene(draw, T, band, bg=BG)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", band, "-vf", f"pad=1920:1080:0:0:color=0x{BG[0]:02x}{BG[1]:02x}{BG[2]:02x},vignette=angle=PI/4.5",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", full], check=True)
        os.remove(band); print(name, round(T, 1), flush=True)
