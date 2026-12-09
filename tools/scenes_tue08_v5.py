"""Tue 8 Dec detox long – v5 scenes as FULL-FRAME clips (1920x1080) for the render job (MPT burns the captions on top
in the bottom band, so scenes keep y >= 880 empty). Reviewer fixes 8 Dec 10:39 + user's animation brief 10:10.
Usage: python tools/scenes_tue08_v5.py <outdir> [name ...]   (durations = spoken-line estimate at Christopher +10%)"""
import math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa
import upgrade_tue08 as U

WPS = 2.4  # 8 Dec: voice rate 1.0 (was 2.8 at 1.1)


def dur_for(text, extra=0.8, lo=3.0): return max(lo, len(text.split()) / WPS + extra)


def hook_drawer(t, T, d, im, c):
    # a phone slides into a drawer, the drawer closes, a gold lock clicks – "a whole day"
    dx0, dx1, dy = 560, 1360, 520
    d.rounded_rectangle((dx0 - 40, dy - 40, dx1 + 40, dy + 230), 26, fill=c.fade((34, 34, 40), 1), outline=c.fade(DIM, 1), width=4)
    open_ = 1 - ease((t - 1.3) / 0.5)
    front_y = dy + 40 + 150 * open_ * 0  # front panel stays, drawer box slides out (shown as a darker slot)
    slot_h = 170 * open_
    if slot_h > 4: d.rectangle((dx0, dy, dx1, dy + slot_h), fill=c.fade((12, 12, 14), 1))
    # phone falling in
    py = -260 + 700 * ease(t / 1.1)
    if t < 1.5:
        x = W // 2
        d.rounded_rectangle((x - 70, py, x + 70, py + 250), 26, fill=c.fade((40, 40, 48), 1), outline=c.fade(WHITE, 1), width=5)
        d.rounded_rectangle((x - 56, py + 16, x + 56, py + 234), 18, fill=c.fade((90, 80, 30), 0.8))
    d.rectangle((dx0 - 40, dy + 170, dx1 + 40, dy + 230), fill=c.fade((40, 40, 48), 1))
    d.rounded_rectangle((W // 2 - 70, dy + 188, W // 2 + 70, dy + 208), 10, fill=c.fade(GREY, 1))
    if t > 1.8:  # lock + "24 HOURS"
        a = back((t - 1.8) / 0.5)
        cx, cy = W // 2, 300
        d.arc((cx - 40, cy - 90, cx + 40, cy - 10), 180, 360, fill=c.fade(GOLD, clamp(a)), width=12)
        d.rounded_rectangle((cx - 60, cy - 40, cx + 60, cy + 50), 14, fill=c.fade(GOLD, clamp(a)))
        text(d, (cx, 150), "A WHOLE DAY OFF", 44, c.fade(WHITE, ease((t - 2.0) / 0.5)))
    if t > 2.6: text(d, (W // 2, 820), "to “reset” your dopamine?", 46, c.fade(GOLD2, ease((t - 2.6) / 0.5)), b=False)


def sepah(t, T, d, im, c):
    source(d, c, "Cleveland Clinic · New York Times", t)
    text(d, (W // 2, 210), "THE MAN WHO COINED IT", 36, c.fade(GREY, ease(t / 0.5)))
    gold_rule(d, c, W // 2, 262, 160, (t - 0.1) / 0.6, 2)
    shimmer_text(d, im, c, (W // 2, 390), "Cameron Sepah", 104, t, 0.2)
    text(d, (W // 2, 500), "clinical psychologist · California · 2019", 44, c.fade(WHITE, ease((t - 0.6) / 0.5)), b=False)
    if t > 1.6:
        a = ease((t - 1.6) / 0.5)
        d.rounded_rectangle((W // 2 - 560, 585, W // 2 + 560, 705), 22, outline=c.fade(RED, a), width=4)
        text(d, (W // 2, 632), "“The title's not to be taken literally.”", 50, c.fade(WHITE, a))
        text(d, (W // 2, 760), "Sepah to The New York Times, 2019", 32, c.fade(GREY, a), b=False)


def phone_flip(t, T, d, im, c):
    # a phone on a table flips face down; a soft gold "itch" pulse keeps tugging at it
    cx, cy = W // 2, 470
    p = ease((t - 0.4) / 0.8)
    wscale = abs(math.cos(math.pi * p))
    w2 = max(6, 150 * wscale)
    face_up = p < 0.5
    d.rounded_rectangle((cx - w2, cy - 260, cx + w2, cy + 260), 34, fill=c.fade((40, 40, 48) if face_up else (28, 28, 32), 1), outline=c.fade(WHITE, 1), width=5)
    if face_up and w2 > 30: d.rounded_rectangle((cx - w2 + 14, cy - 240, cx + w2 - 14, cy + 240), 24, fill=c.fade((120, 105, 30), 0.7))
    if not face_up and w2 > 30: d.ellipse((cx - 24, cy - 200, cx + 24, cy - 152), outline=c.fade(GREY, 1), width=4)
    if t > 1.4:
        for k in range(3):
            tt = (t - 1.4 - k * 0.45) % 1.35
            rr = 280 + 160 * tt / 1.35
            d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=c.fade(GOLD, 0.5 * (1 - tt / 1.35)), width=3)
        text(d, (cx + 520, cy), "the itch", 64, c.fade(GOLD, ease((t - 1.6) / 0.5)))
    text(d, (W // 2, 120), "TRY IT · 5 SECONDS", 40, c.fade(GREY, ease(t / 0.5)))


def shock_button(t, T, d, im, c):
    source(d, c, U.WI, t)
    cx, cy = W // 2, 470
    d.rounded_rectangle((cx - 260, cy - 40, cx + 260, cy + 140), 30, fill=c.fade((36, 36, 42), 1), outline=c.fade(DIM, 1), width=4)
    press = t > 1.6 and t < 2.0
    by = cy + (20 if press else 0)
    d.ellipse((cx - 120, by - 120 + 60, cx + 120, by + 60 + 60), fill=c.fade((120, 20, 20), 1))
    d.ellipse((cx - 110, by - 130 + 60, cx + 110, by + 50 + 60), fill=c.fade(RED, ease(t / 0.5)))
    text(d, (cx, 230), "ONE BUTTON IN THE ROOM", 40, c.fade(GREY, ease(t / 0.5)))
    if t > 1.6:  # zig-zag spark
        a = 1 - clamp((t - 1.6) / 0.8)
        for sx in (-1, 1):
            pts = [(cx + sx * 140, 330), (cx + sx * 190, 300), (cx + sx * 170, 270), (cx + sx * 230, 230)]
            d.line(pts, fill=c.fade(GOLD2, a), width=8)
    text(d, (cx, 790), "press it = a mild electric shock", 48, c.fade(WHITE, ease((t - 0.6) / 0.5)), b=False)


def pay_avoid(t, T, d, im, c):
    source(d, c, U.WI, t)
    text(d, (W // 2, 200), "EARLIER, EVERY ONE OF THEM SAID", 36, c.fade(GREY, ease(t / 0.5)))
    a = back((t - 0.2) / 0.5)
    cx, cy = 700, 470
    d.ellipse((cx - 150, cy - 150, cx + 150, cy + 150), outline=c.fade(GOLD, clamp(a)), width=10)
    text(d, (cx, cy), "$", 190, c.fade(GOLD, clamp(a)))
    if t > 0.9:
        p = ease((t - 0.9) / 0.5)
        d.line((1000, cy, 1000 + 160 * p, cy), fill=c.fade(WHITE, 1), width=8)
        if p > 0.9: d.polygon([(1160, cy - 22), (1195, cy), (1160, cy + 22)], fill=c.fade(WHITE, 1))
    if t > 1.3:
        a2 = ease((t - 1.3) / 0.5)
        text(d, (1440, cy - 40), "to AVOID", 70, c.fade(WHITE, a2))
        text(d, (1440, cy + 50), "the shock", 70, c.fade(RED, a2))
    text(d, (W // 2, 760), "they'd pay money not to feel it", 46, c.fade(WHITE, ease((t - 1.6) / 0.5)), b=False)


def shock_pct(t, T, d, im, c):
    U.shock(t, T, d, im, c)
    if t > 1.0 + 12 * 0.12:
        a = ease((t - 2.5) / 0.4)
        text(d, (520 + 175, 616), "67%", 52, c.fade(GOLD2, a), anchor="lm"); text(d, (1400 + 200, 708), "25%", 52, c.fade(GOLD2, a), anchor="lm")


def claim_struck(t, T, d, im, c):
    U.claim(1.86, T, d, im, c)  # the full chain, drawn, before the travelling spark starts
    if t > 0.6:
        p = ease((t - 0.6) / 0.5)
        x0, x1 = 300, 1620
        d.line((x0, 600, x0 + (x1 - x0) * p, 260 + 340 * (1 - p)), fill=c.fade(RED, 1), width=16)
    if t > 1.2: text(d, (W // 2, 760), "you can't drain it or reset it", 50, c.fade(RED, ease((t - 1.2) / 0.5)))


def try_today_v5(t, T, d, im, c):
    U.try_today(t, T, d, im, c)
    # relabel step 3 (reviewer): a quick self-check, not a cure
    if t > 0.6 + 2 * 0.6:
        d.rectangle((960, 490, 1880, 590), fill=c.bg)
        q = ease((t - 0.6 - 1.2) / 0.5)
        text(d, (970, 540), "tonight: a quick self-check", 50, c.fade(WHITE, q), anchor="lm")


def subscribe_short(t, T, d, im, c):
    subscribe_bell(line1="one everyday habit, checked against research", line2="every week")(t, T, d, im, c)


def promise_q(t, T, d, im, c):
    text(d, (W // 2, 200), "SO…", 40, c.fade(GREY, ease(t / 0.4)))
    shimmer_text(d, im, c, (W // 2, 330), "If a dopamine reset isn't real,", 88, t, 0.1)
    shimmer_text(d, im, c, (W // 2, 450), "why do people feel better?", 88, t, 0.4)
    for i, lb in enumerate(("3 studies", "1 part that helps")):
        q = back((t - 1.6 - i * 0.5) / 0.45)
        if q <= 0: continue
        cx = 700 + i * 520
        d.rounded_rectangle((cx - 230, 580, cx + 230, 680), 50, outline=c.fade(GOLD, clamp(q)), width=4)
        text(d, (cx, 630), lb, 44, c.fade(WHITE, clamp(q)))


def screentime(t, T, d, im, c):
    source(d, c, U.HU, t)
    text(d, (W // 2, 170), "BOTH GROUPS · EVERY WEEK", 36, c.fade(GREY, ease(t / 0.5)))
    for gi, (lab, col) in enumerate((("limited group", GOLD), ("changed nothing", (150, 150, 160)))):
        y = 330 + gi * 220
        text(d, (470, y), lab, 40, c.fade(col, ease((t - 0.2) / 0.5)), anchor="rm")
        for wk in range(3):
            q = back((t - 0.5 - wk * 0.45 - gi * 0.15) / 0.4)
            if q <= 0: continue
            x = 560 + wk * 300
            d.rounded_rectangle((x, y - 80, x + 90, y + 80), 16, outline=c.fade(WHITE, clamp(q)), width=4)
            for b in range(4):
                h = [50, 80, 40, 65][(b + wk) % 4]
                d.rectangle((x + 14 + b * 17, y + 55 - h, x + 26 + b * 17, y + 55), fill=c.fade(col, clamp(q)))
            text(d, (x + 45, y + 115), f"week {wk + 1}", 30, c.fade(GREY, clamp(q)), b=False)
    if t > 2.2:
        a = ease((t - 2.2) / 0.5)
        text(d, (1560, 540), "less anxious", 50, c.fade(GOLD2, a)); text(d, (1560, 605), "than at the start", 36, c.fade(WHITE, a), b=False)


def strict_hours(t, T, d, im, c):
    # a locked drawer while the hours tick by; the itch keeps pulsing
    cx = W // 2
    d.rounded_rectangle((cx - 420, 470, cx + 420, 640), 24, fill=c.fade((34, 34, 40), 1), outline=c.fade(DIM, 1), width=4)
    d.rounded_rectangle((cx - 70, 545, cx + 70, 565), 10, fill=c.fade(GREY, 1))
    d.arc((cx - 30, 380, cx + 30, 440), 180, 360, fill=c.fade(GOLD, 1), width=10)
    d.rounded_rectangle((cx - 45, 410, cx + 45, 470), 12, fill=c.fade(GOLD, 1))
    h = 1 + int(23 * clamp(t / max(T - 1.0, 1)))
    text(d, (cx, 250), f"hour {h}", 96, c.fade(WHITE, ease(t / 0.4)))
    for k in range(2):
        tt = (t - k * 0.6) % 1.2
        rr = 470 + 120 * tt / 1.2
        d.arc((cx - rr, 555 - rr * 0.5, cx + rr, 555 + rr * 0.5), 200, 340, fill=c.fade(GOLD, 0.45 * (1 - tt / 1.2)), width=3)
    text(d, (cx, 760), "sitting with the itch – for hours", 46, c.fade(GOLD2, ease((t - 0.8) / 0.5)), b=False)


def one_app(t, T, d, im, c):
    text(d, (W // 2, 200), "WHAT IF YOU TAKE AWAY JUST ONE?", 38, c.fade(GREY, ease(t / 0.5)))
    for i in range(6):
        cx = 460 + i * 200
        a = ease((t - 0.1 - i * 0.08) / 0.4)
        if i == 2: a *= 1 - 0.85 * ease((t - 1.3) / 0.6)
        app_icon(d, cx, 440, 0.95, c, a)
        if i == 2 and t > 1.3:
            q = ease((t - 1.3) / 0.6)
            d.rounded_rectangle((cx - 70, 370, cx + 70, 510), 28, outline=c.fade(GOLD, q), width=5)
    text(d, (W // 2, 640), "for a few weeks", 56, c.fade(GOLD, ease((t - 1.6) / 0.5)))


def routine(t, T, d, im, c):
    source(d, c, U.AL, t)
    cx, cy, r = W // 2, 440, 190
    gap = 70 * ease((t - 0.8) / 0.6)
    if gap < 5: d.arc((cx - r, cy - r, cx + r, cy + r), -90, 270, fill=c.fade(GOLD, 1), width=18)
    else: d.arc((cx - r, cy - r, cx + r, cy + r), -90 + gap / 2, 270 - gap / 2, fill=c.fade(GOLD, 1), width=18)
    for k, lb in enumerate(("cue", "open app", "scroll")):
        ang = math.radians(-90 + 120 * k + 60)
        text(d, (cx + (r + 110) * math.cos(ang), cy + (r + 70) * math.sin(ang)), lb, 40, c.fade(WHITE, ease((t - 0.2) / 0.5)), b=False)
    text(d, (cx, cy), "routine", 56, c.fade(WHITE, 1))
    text(d, (cx, 760), "a break interrupts the loop – part of it stays gone", 44, c.fade(GOLD2, ease((t - 1.4) / 0.5)), b=False)


L = {  # name: (draw, spoken line used for the duration estimate, extra seconds)
    "hook_drawer": (hook_drawer, "People lock their phones away for a whole day to reset their dopamine."),
    "sepah": (sepah, "But the man who coined the term says it was never really about dopamine."),
    "promise_q": (promise_q, "So if a dopamine reset isn't real, why do so many people say they feel better after? By the end of this video, you'll know – and the one part that research says does help."),
    "screentime": (screentime, "And here's the twist. Even the group that changed nothing felt less anxious, and less afraid of missing out, than when they started."),
    "strict_hours": (strict_hours, "And that's what a strict dopamine detox runs into. It isn't resetting anything. It's asking you to sit with that itch – for hours."),
    "one_app": (one_app, "So the strict version is hard. But what happens when people take away just one app – for a few weeks?"),
    "routine": (routine, "The study didn't measure brains. But it suggests the break interrupted a routine – and part of that routine stayed gone."),
    "claim": (U.claim, "The idea sounds simple. Too much fun drains your brain. So you stop everything, and it resets."),
    "ch1": (chapter_opener("01", "The name is wrong", U.fasting2, hold=1.4), "His post was called Dopamine Fasting 2.0. one two three"),
    "tank": (U.tank, "Here's the problem. Dopamine isn't a tank you empty and refill. Your brain makes it all day, every day."),
    "quote": (U.quote, "One medical article put it plainly: the dopamine fast has very little to do with either fasting or dopamine."),
    "wanting": (U.wanting, "And remember from our dopamine video: dopamine is the pull of wanting, not the feeling of fun. So too much fun drains it was never the right picture."),
    "three": (U.three, "Three studies help answer that."),
    "phone_flip": (phone_flip, "First, try this. Put your phone face down for five seconds. Feel that small itch to pick it back up? Hold on to that."),
    "ch2": (chapter_opener("02", "Fifteen minutes of nothing", U.clock15, hold=1.6), "Study one. Researchers asked people to sit alone in a plain room for fifteen minutes. No phone. No book. Just their thoughts."),
    "shock_button": (shock_button, "There was one thing they could do: press a button that gave them a mild electric shock."),
    "pay_avoid": (pay_avoid, "Earlier, every one of them had said they would pay money to avoid that shock."),
    "shock": (shock_pct, "Twelve of the eighteen men pressed it at least once. So did six of the twenty-four women."),
    "ch3": (chapter_opener("03", "A month without one app", U.calendar, hold=1.4), "Study two. Researchers paid people to switch off Facebook for four weeks. Would they just scroll somewhere else – or would something change?"),
    "gauge": (U.gauge, "They also said they felt a little better. A small change – but a real one."),
    "after": (U.after_line, "In the weeks after, they still used Facebook on their phones about twelve minutes a day less than the other group."),
    "sub": (subscribe_short, "If this is useful, subscribe – one everyday habit, checked against research, every week."),
    "ch4": (chapter_opener("04", "Ten minutes a day", U.dots143, hold=1.4), "Study three. A hundred and forty-three college students. For three weeks, one group got a limit: ten minutes a day on each of three apps."),
    "lonely": (U.lonely, "The limited group felt less lonely. And their depression scores dropped more than the other group's."),
    "ten": (U.ten_min, "No drawer. No hundred hours. Just ten minutes per app."),
    "answer": (title_reveal("BACK TO THE QUESTION", "Does a dopamine detox", "actually work?"), "So, does a dopamine detox actually work? one"),
    "claim_struck": (claim_struck, "The dopamine part – no. You can't drain it or reset it."),
    "verdict": (U.verdict, "The break part – yes, it can help. In these studies, less social media gave people back time, more time offline with others, and a smaller habit afterward."),
    "try": (chapter_opener("✓", "One thing to try today", try_today_v5, hold=1.6), "One thing to try today, from the third study. Students there kept each social app to ten minutes a day. For a small version, pick the app you open most, keep it to ten minutes today – and check your screen time tonight."),
}

if __name__ == "__main__":
    out = sys.argv[1]; only = sys.argv[2:]; os.makedirs(out, exist_ok=True)
    BG = (17, 17, 20)
    for name, (draw, line) in L.items():
        if only and name not in only: continue
        T = dur_for(line) + 1.5  # generous: the render cuts the clip at the line's end
        band = os.path.join(out, f"_{name}_band.mp4"); full = os.path.join(out, f"{name}.mp4")
        render_scene(draw, T, band, bg=BG)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", band, "-vf", f"pad=1920:1080:0:0:color=0x{BG[0]:02x}{BG[1]:02x}{BG[2]:02x},vignette=angle=PI/4.5",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", full], check=True)
        os.remove(band); print(name, round(T, 1), flush=True)


def comment_prompt(t, T, d, im, c):
    # a comment bubble types the question; a gold cursor blinks
    q = back(t / 0.5)
    x0, y0, x1, y1 = 420, 280, 1500, 560
    d.rounded_rectangle((x0, y0 + int(40 * (1 - clamp(q))), x1, y1 + int(40 * (1 - clamp(q)))), 40, outline=c.fade(GOLD, clamp(q)), width=5)
    d.polygon([(560, y1), (620, y1), (540, y1 + 70)], fill=c.fade(GOLD, clamp(q)))
    s = "Which app are you capping at 10 minutes today?"
    n = int(len(s) * clamp((t - 0.4) / 2.0))
    lines = wrap(d, s, 60, 960)
    k = 0; y = 370
    for ln in lines:
        part = ln[:max(0, n - k)]; k += len(ln) + 1
        if part: d.text((x0 + 60, y), part, font=F(60), fill=c.fade(WHITE, 1), anchor="lm")
        y += 85
    if int(t * 2) % 2 == 0: d.rectangle((x0 + 60 + d.textlength(lines[-1][:max(0, n - (k - len(lines[-1]) - 1))], font=F(60)) + 8, y - 85 - 30, x0 + 68 + d.textlength(lines[-1][:max(0, n - (k - len(lines[-1]) - 1))], font=F(60)) + 8, y - 85 + 30), fill=c.fade(GOLD, 1))
    text(d, (W // 2, 720), "tell us in the comments", 46, c.fade(GREY, ease((t - 2.2) / 0.5)), b=False)


L["comment"] = (comment_prompt, "In the study, three weeks of limits went with less loneliness – and just checking screen time went with less anxiety. Comment the one app you're capping at ten minutes today.")

if __name__ == "__main__" and sys.argv[2:] == ["comment"]:
    pass


def offline_hour(t, T, d, im, c):
    source(d, c, U.AL, t)
    cx, cy = 560, 430
    ring(d, cx, cy, 210, 1, c.fade(DIM, 0.9), 18)
    ring(d, cx, cy, 210, ease((t - 0.2) / 1.2), c.fade(GOLD, 1), 18)
    text(d, (cx, cy - 10), "≈ 1 hour", 54, c.fade(WHITE, ease(t / 0.5)))
    text(d, (cx, cy + 55), "back a day", 36, c.fade(GREY, ease(t / 0.5)), b=False)
    text(d, (1240, 250), "SPENT OFFLINE ON…", 36, c.fade(GREY, ease((t - 0.6) / 0.5)))
    for i, (lb, col) in enumerate((("more time with friends & family", GOLD), ("more TV alone", (150, 150, 160)))):
        q = back((t - 1.0 - i * 0.6) / 0.45)
        if q <= 0: continue
        y = 360 + i * 140
        d.rounded_rectangle((860, y - 50, 1720, y + 50), 50, outline=c.fade(col, clamp(q)), width=4)
        text(d, (1290, y), lb, 38, c.fade(WHITE, clamp(q)))
    text(d, (1270, 650), "not more time on other apps", 38, c.fade(GOLD2, ease((t - 2.4) / 0.5)), b=False)
