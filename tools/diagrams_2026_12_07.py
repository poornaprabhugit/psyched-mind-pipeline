"""Code-drawn cards + diagrams for the package-test long videos 8–12 Dec 2026
(Tue 8 detox = long08d, Thu 10 last minute = long09l, Sat 12 stay up late = long10s).
Same look as tools/diagrams_2026_12_08.py (imports its helpers). Numbers only from the scripts + memory/facts.md (7 Dec entries).
Usage: python tools/diagrams_2026_12_07.py <video: long08d|long09l|long10s> <outdir> [name ...]"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from diagrams_2026_12_08 import (W, H, BG, Y, WHITE, GREY, RED, GREEN, DARK, DUR, LONG, F, ease, ctext, fade, wrap,
                                 card, two_lines, render, polyline, dashed)


def big_q(kicker, l1, l2=None, sub=None):
    def draw(p, d):
        ctext(d, (W // 2, 200), kicker, 44, GREY)
        a = ease(p * 1.5)
        ctext(d, (W // 2, 390), l1, 88, fade(Y, a))
        if l2: ctext(d, (W // 2, 505), l2, 88, fade(Y, a))
        if sub and p > 0.35: ctext(d, (W // 2, 640), sub, 50, WHITE, False)
    return draw


def subscribe(p, d):  # mid-video ask (≤ 8 s line)
    a = ease(p * 1.5)
    d.rounded_rectangle((560, 330, 1360, 470), 24, fill=fade(RED, a))
    ctext(d, (W // 2, 400), "SUBSCRIBE", 80, fade(WHITE, a))
    if p > 0.3:
        ctext(d, (W // 2, 560), "one everyday habit, checked against research", 50, WHITE, False)
        ctext(d, (W // 2, 630), "every week", 50, Y)


def endscreen(p, d):  # dark, calm frame – Studio end-screen elements sit on top
    ctext(d, (W // 2, 150), "Thanks for watching", 56, fade(Y, ease(p * 1.5)))
    for x0 in (260, 1060):
        d.rounded_rectangle((x0, 330, x0 + 600, 668), 20, outline=DARK, width=4)


def boxes_chain(labels, strike_from=None, colors=None, bw=None, fs=44):
    """Boxes with arrows, drawn left to right; optional red strike-through over the chain."""
    def draw(p, d):
        n = len(labels); gap = 120; bw_ = bw or (300 if n > 3 else 420)
        x0 = (W - (n * bw_ + (n - 1) * gap)) // 2
        for i, lb in enumerate(labels):
            q = ease(p * 1.6 - i * 0.25)
            if q <= 0: continue
            x = x0 + i * (bw_ + gap)
            col = (colors[i] if colors else Y)
            d.rounded_rectangle((x, 400, x + bw_, 620), 22, outline=fade(col, q), width=6)
            for j, ln in enumerate(wrap(d, lb, fs, bw_ - 30)):
                ctext(d, (x + bw_ // 2, 490 + j * (fs + 8) - (len(wrap(d, lb, fs, bw_ - 30)) - 1) * (fs + 8) // 2), ln, fs, fade(WHITE, q))
            if i < n - 1 and q > 0.6:
                ax = x + bw_ + 15; d.line((ax, 510, ax + gap - 30, 510), fill=GREY, width=6)
                d.polygon([(ax + gap - 30, 495), (ax + gap - 10, 510), (ax + gap - 30, 525)], fill=GREY)
        if strike_from is not None and p > 0.85:
            d.line((x0 - 30, 640, x0 + n * bw_ + (n - 1) * gap + 30, 380), fill=RED, width=14)
            ctext(d, (W // 2, 760), strike_from, 54, RED)
    return draw


def two_col(left_title, left_sub, left_ok, right_title, right_sub, right_ok, top=None):
    def draw(p, d):
        if top: ctext(d, (W // 2, 170), top, 50, GREY)
        for i, (t, s, ok) in enumerate(((left_title, left_sub, left_ok), (right_title, right_sub, right_ok))):
            q = ease(p * 1.6 - i * 0.4)
            if q <= 0: continue
            cx = 560 + i * 800; col = GREEN if ok else RED
            ctext(d, (cx, 330), "✓" if ok else "✗", 150, fade(col, q))
            for j, ln in enumerate(wrap(d, t, 60, 640)): ctext(d, (cx, 500 + j * 72), ln, 60, fade(WHITE, q))
            for j, ln in enumerate(wrap(d, s, 40, 640)): ctext(d, (cx, 640 + j * 52), ln, 40, fade(GREY, q), False)
        d.line((W // 2, 260, W // 2, 760), fill=DARK, width=3)
    return draw


def near_far(near, far):
    def draw(p, d):
        q = ease(p * 1.5)
        ctext(d, (560, 250), "NOW", 50, GREY); ctext(d, (1400, 250), "LATER", 50, GREY)
        ctext(d, (560, 470), near, int(40 + 70 * q), fade(Y, q))
        ctext(d, (1400, 470), far, 40, fade(GREY, q), False)
        if p > 0.5: ctext(d, (W // 2, 700), "close pulls harder than far", 48, WHITE, False)
    return draw


def use_before_after(p, d):  # Allcott: daily FB use before → break (0) → after (lower)
    ctext(d, (W // 2, 140), "Daily Facebook use (pattern only)", 46, GREY)
    xs = [260, 700, 1200, 1660]
    d.line((220, 760, 1700, 760), fill=GREY, width=4)
    for x, lb in zip((480, 950, 1430), ("BEFORE", "4-WEEK BREAK", "AFTER")): ctext(d, (x, 810), lb, 40, GREY)
    pts = [(260 + i * 2.75, 380) for i in range(80)] + [(480 + i * 4.5, 740) for i in range(100)] + [(930 + i * 7.3, 470) for i in range(100)]
    polyline(d, [(260, 380), (700, 380), (700, 740), (1200, 740), (1200, 470), (1660, 470)], min(1, p * 1.3), Y, 10)
    if p > 0.8:
        dashed(d, 1200, 380, 1660, 380, GREY, 4)
        ctext(d, (1430, 330), "≈ 12 min a day less (phone)", 40, WHITE, False)


def semester(p, d):  # Tice & Baumeister: stress early lower for procrastinators, higher late (pattern only)
    ctext(d, (W // 2, 130), "Reported stress over the semester (pattern only)", 44, GREY)
    d.line((240, 760, 1680, 760), fill=GREY, width=4); d.line((240, 260, 240, 760), fill=GREY, width=4)
    ctext(d, (330, 810), "EARLY", 40, GREY); ctext(d, (1590, 810), "LATE", 40, GREY)
    q = min(1, p * 1.3)
    polyline(d, [(240 + i * 18, 560 - i * 1.2) for i in range(81)], q, (70, 140, 230), 10)   # early starters: steady
    polyline(d, [(240 + i * 18, 680 - (i / 80) ** 2 * 440) for i in range(81)], q, Y, 10)   # procrastinators: low → high
    if p > 0.8:
        ctext(d, (1300, 200), "procrastinators", 44, Y); ctext(d, (1420, 570), "early starters", 44, (70, 140, 230))


def you_future(p, d):
    q = ease(p * 1.5)
    ctext(d, (520, 420), "YOU, NOW", 64, fade(Y, q)); ctext(d, (520, 520), "feels better", 44, fade(WHITE, q), False)
    if p > 0.35:
        d.line((800, 470, 1100, 470), fill=GREY, width=8); d.polygon([(1100, 445), (1140, 470), (1100, 495)], fill=GREY)
        ctext(d, (970, 420), "the cost", 40, GREY, False)
    if p > 0.55:
        ctext(d, (1420, 420), "FUTURE YOU", 64, fade(RED, ease((p - 0.55) * 2))); ctext(d, (1420, 520), "11 PM, deadline tomorrow", 40, WHITE, False)


def genes25(p, d):  # Jones 2019: most vs fewest morning variants → ≈ 25 min
    ctext(d, (W // 2, 150), "Sleep timing (activity monitors, 85,760 people)", 44, GREY)
    q = ease(p * 1.4)
    ctext(d, (180, 300), "earlier", 34, GREY, False); ctext(d, (180, 600), "later", 34, GREY, False)
    d.line((260, 280, 260, 620), fill=DARK, width=3)
    for i, (lb, x, col, ys) in enumerate((("MOST “morning” variants", 560, Y, 330), ("FEWEST", 1360, GREY, 470))):
        d.ellipse((x - 26, ys - 26, x + 26, ys + 26), fill=fade(col, q))
        ctext(d, (x, ys - 70), "falls asleep", 34, fade(WHITE, q), False)
        ctext(d, (x, 680), lb, 40, col)
    if p > 0.45:
        dashed(d, 560, 330, 1360, 330, GREY, 3); d.line((1360, 345, 1360, 455), fill=WHITE, width=4)
    if p > 0.6:
        ctext(d, (900, 420), "≈ 25 min", 64, Y)
        ctext(d, (960, 780), "difference in sleep timing", 40, WHITE, False)


def binge_chain(p, d):
    boxes_chain(["binge-watching", "mind still ON at bedtime", "worse sleep (reported)"], fs=40)(p, d)
    if p > 0.9: ctext(d, (W // 2, 780), "survey at one time point – a link, not proof", 40, GREY, False)


def gap_card(p, d):
    ctext(d, (W // 2, 200), "QUICK CHECK", 44, GREY)
    q = ease(p * 1.5)
    ctext(d, (W // 2, 380), "Planned bedtime: ____", 80, fade(WHITE, q))
    ctext(d, (W // 2, 500), "Actual bedtime: ____", 80, fade(WHITE, q))
    if p > 0.5: ctext(d, (W // 2, 660), "= your gap", 84, Y)


def recap(items, kicker):
    def draw(p, d):
        ctext(d, (W // 2, 170), kicker, 44, GREY)
        for i, it in enumerate(items):
            q = ease(p * 2 - i * 0.3)
            if q > 0: ctext(d, (W // 2, 320 + i * 110), it, 56, fade(Y if i == len(items) - 1 else WHITE, q))
    return draw


HH, WI, AL, HU = "Harvard Health (2020)", "Wilson et al. (2014)", "Allcott et al. (2020)", "Hunt et al. (2018)"
TB, SP, WO = "Tice & Baumeister (1997)", "Sirois & Pychyl (2013)", "Wohl, Pychyl & Bennett (2010)"
KR, JO, EX, VA = "Kroese et al. (2014)", "Jones et al. (2019)", "Exelmans & Van den Bulck (2017)", "Valshtein et al. (2020)"
END = 10.0

JOBS = {
"long08d": {
    "c02_title": (big_q("TONIGHT'S QUESTION", "Does a dopamine detox", "actually work?"), None),
    "d04_claim": (boxes_chain(["fun", "drains you", "stop it all", "brain resets"]), None),
    "c07_2019": card("A FEW YEARS AGO", "“Dopamine Fasting 2.0”", "an old idea with a catchy name", "Cleveland Clinic"),
    "d10_tank": (two_col("A tank you drain", "and refill", False, "A signal your brain", "makes all day", True), None),
    "c11_quote": card("HARVARD HEALTH", "“very little to do with either fasting or dopamine”", None, HH),
    "c12_wanting": card("REMEMBER", "Dopamine = wanting", "not liking"),
    "c12b_three": card(None, "3 studies", "why some people feel better after"),
    "c14_study1": card("STUDY 1", "15 minutes · just your thoughts", "no phone · no book", WI),
    "c18_shock": two_lines("PRESSED THE SHOCK BUTTON", "12 of 18 men", "6 of 24 women", "after saying they'd pay to avoid it", WI),
    "c22_study2": card("STUDY 2", "4 weeks without Facebook", "random groups", AL),
    "c24_hour": card(None, "≈ 60 minutes a day back", None, AL),
    "c26_wellbeing": card(None, "Well-being: a small rise", None, AL),
    "d28_after": (use_before_after, AL),
    "c29b_sub": (subscribe, None, 11.0),  # line runs ~9.5 s (review 8 Dec: card looped)
    "c31_study3": card("STUDY 3", "143 students · 3 weeks", "10 min per app per day (3 apps)", HU),
    "c34_ten": card("NO DRAWER · NO 100 HOURS", "10 minutes per app", "a day", HU),
    "c33_lonely": card("LIMITED GROUP", "Less lonely", "depression scores dropped more than the other group's", HU),
    "c37_q": (big_q("BACK TO THE QUESTION", "Does a dopamine detox", "actually work?"), None),
    "d39_verdict": (two_col("“Dopamine reset”", "can't drain or reset it", False, "Less social media", "time back · more offline · smaller habit", True), f"{AL} · {HU}"),
    "c42_try": two_lines("TRY TODAY", "Your most-used app", "10 minutes today", "then check your screen time tonight", HU) + (LONG,),
    "c44_end": (endscreen, None, END),
},
"long09l": {
    "c02_title": (big_q("TODAY", "Psychology of people who", "always wait until the last minute"), None),
    "c06_mood": card("1", "It's about a mood", "not a schedule", SP),
    "c10b_quote": card(None, "“Giving in to feel good”", None, "Tice & Bratslavsky (2000)"),
    "d10c_nearfar": (near_far("snack", "done"), None),
    "c12_works": card("2", "It works – for now", None, SP),
    "d15_future": (you_future, SP),
    "c17_study": card("STUDY", "Students followed for a semester", "stress · health · grades", TB),
    "c18_better": card("3", "Early on, they feel BETTER", "less stress · fewer symptoms", TB),
    "c24_bill": card("4", "Then the bill arrives", "more stress · more symptoms · lower grades", TB),
    "d26_semester": (semester, TB, LONG),
    "c27b_sub": (subscribe, None, 8.0),
    "c30_study": card("STUDY", "119 students · two exams", None, WO),
    "c32_forgive": card("AMONG THE BIGGEST PROCRASTINATORS", "More self-forgiveness", "went with less putting off next time", WO),
    "c33_q": (big_q("BACK TO THE QUESTION", "Why do we keep", "doing it?"), None),
    "d35_recap": (recap(["1 · fixing a mood", "2 · works – for now", "3 · feels better early", "4 · costs more later"], "RECAP"), None, LONG),
    "c36_try": two_lines("TRY TODAY", "Admit the last delay", "then forgive it", "“I put it off. I forgive myself.”", WO) + (LONG,),
    "c38_end": (endscreen, None, END),
},
"long10s": {
    "c02_title": (big_q("TODAY", "Psychology of people who", "stay up late (even when tired)"), None),
    "c05_q": (big_q("THE QUESTION", "Tired. Know you should sleep.", "What keeps you up?"), None),
    "c06_one": card("1", "No reason to stay up", "– and you do anyway", KR),
    "c07_def": card("“BEDTIME PROCRASTINATION”", "Later than you meant", "with nothing stopping you", KR),
    "c10_gap": (gap_card, None),
    "c11_genes": card("2", "Some are wired late", "– a little", JO),
    "c12_number": card("697,828 PEOPLE", "351 gene regions", "linked to being a morning person", JO),
    "d14_25min": (genes25, JO),
    "c17_yours": card("3", "The night feels like YOUR time", "the idea behind “revenge bedtime procrastination”"),
    "d21_nearfar": (near_far("next episode", "rested morning"), None),
    "c22_more": card("4", "Not the TV", "– the “one more”", EX),
    "c23_number": card("423 YOUNG ADULTS", "≈ 8 in 10 binge-watch", "several episodes in one sitting", EX),
    "d25_chain": (binge_chain, EX, LONG),
    "c26b_sub": (subscribe, None, 8.0),
    "c28_steps": card("2 EXPERIMENTS", "wish → best outcome → obstacle → plan", None, VA),
    "c29_ifthen": card("THE PLAN", "“If it's 11:00, then I stop and get ready for bed.”", None, VA),
    "c30_number": card("THE GAP SHRANK", "Study 1: −33 min vs −14", "Study 2: ≈ 38 min smaller than control", VA),
    "c31_recap": (recap(["1 · no reason – a plan put off", "2 · genes: a little", "3 · the night feels like yours", "4 · “one more” keeps you on"], "WHAT KEEPS YOU UP"), None, LONG),
    "c34_try": two_lines("TRY TODAY", "A bedtime you'll keep", "+ “If it's __, then I will __”", "name what usually keeps you up", VA) + (LONG,),
    "c36_end": (endscreen, None, END),
},
}

if __name__ == "__main__":
    vid, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    only = sys.argv[3:]
    for name, spec in JOBS[vid].items():
        if only and name not in only: continue
        draw, src = spec[0], spec[1]
        dur = spec[2] if len(spec) > 2 else DUR
        print(render(name, draw, out, src, dur))
