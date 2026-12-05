"""Code-drawn cards + diagrams for long 09 (Thu 10 Dec 2026, "How to Break a Bad Habit (It's Not Willpower)").
Pillow frames -> ffmpeg mp4 (1920x1080, 30 fps). Same method/style as tools/diagrams_2026_12_05.py (long 07).
Numbers only from the script VO/cards and memory/facts.md ("Added 4 Dec 2026 (long 09 ...)").
Hofmann 2012 + Galla & Duckworth 2015 are correlational: no cause arrows, "linked with" only.
Adriaanse 2011: abstract only, no numbers -> nothing quantified.
Usage: python tools/diagrams_2026_12_10.py <outdir> [job ...]"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR, ANIM = 1920, 1080, 30, 14.0, 1.6  # DUR >= line length; longer lines set their own (3rd tuple item)
BG, Y, WHITE, GREY, RED, BLUE, GREEN = (17, 17, 20), (255, 230, 0), (240, 240, 240), (125, 125, 135), (235, 80, 70), (70, 140, 230), (70, 190, 110)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SAFE_BOTTOM = 840  # keep clear of the burned-in subtitles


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


# ---------- text cards (as long 07; sz lets a long quote stay on 2 lines) ----------
def card(kicker, main, sub=None, source=None, sz=92):
    lh = int(sz * 116 / 92)
    def draw(p, d):
        a = ease(p * 1.5)
        if kicker: ctext(d, (W // 2, 230), kicker, 44, GREY)
        lines = wrap(d, main, sz, 1600)
        if len(lines) == 2:  # balance 2-line wraps (no one-word second line)
            mw = 1600
            while mw > 600 and len(wrap(d, main, sz, mw - 40)) == 2: mw -= 40
            lines = wrap(d, main, sz, mw)
        y0 = 470 - (len(lines) - 1) * lh // 2
        for i, ln in enumerate(lines):
            ctext(d, (W // 2, y0 + i * lh), ln, sz, fade(Y, a))
        if sub and p > 0.35:
            for i, ln in enumerate(wrap(d, sub, 50, 1500)):
                ctext(d, (W // 2, y0 + len(lines) * lh + 40 + i * 66), ln, 50, WHITE, False)
    return draw, source


# ---------- diagrams ----------
def resist(p, d):  # L13: Hofmann 2012 - HIGH self-control resisted less often. Pattern only (model estimates, no raw rates).
    ctext(d, (W // 2, 110), "How often they resisted a desire", 58, Y)
    ctext(d, (W // 2, 185), "pattern only · daily-life study: linked, not cause", 34, GREY, False)
    bars = [("HIGH", "self-control", 0.55, Y), ("LOW", "self-control", 1.0, GREY)]
    for i, (a, b, h, col) in enumerate(bars):
        x = 720 + i * 480; hh = 340 * h * ease(p * 1.4 - i * 0.15)
        d.rectangle((x - 120, 620 - hh, x + 120, 620), fill=col)
        ctext(d, (x, 665), a, 46, col); ctext(d, (x, 712), b, 38, WHITE, False)
    if p > 0.7: ctext(d, (W // 2, 795), "High self-control: resisted LESS often", 50, WHITE)


def middle(p, d):  # L21: Galla & Duckworth 2015 - habits in the middle of the link. Correlational: plain lines, "linked with".
    ctext(d, (W // 2, 110), "Part of the link ran through habits", 58, Y)
    ctext(d, (W // 2, 185), "surveys: linked, not shown to cause", 34, GREY, False)
    boxes = [(330, ["SELF-CONTROL"], WHITE), (960, ["GOOD", "HABITS"], Y), (1590, ["GRADES", "GOALS", "COLLEGE"], WHITE)]
    t, b = 360, 600
    for i, (x, lab, col) in enumerate(boxes):
        q = ease(p * 1.8 - i * 0.4)
        if q <= 0: continue
        c = fade(col, q)
        d.rounded_rectangle((x - 230, t, x + 230, b), 24, outline=c, width=8 if col == Y else 5)
        n = len(lab); sz = {1: 44, 2: 56}.get(n, 48); step = sz + 16
        for j, ln in enumerate(lab): ctext(d, (x, (t + b) // 2 - (n - 1) * step // 2 + j * step), ln, sz, c)
        if i < 2 and p * 1.8 - i * 0.4 > 0.6:
            x1, x2 = x + 240, x + 630 - 240
            d.line((x1, (t + b) // 2, x2, (t + b) // 2), fill=GREY, width=6)
            ctext(d, ((x1 + x2) // 2, t - 40), "linked with", 32, GREY, False)
    if p > 0.8: ctext(d, (W // 2, 720), "Self-control was linked with outcomes partly via good habits", 40, WHITE, False)


def bell_icon(d, x, y, s, col):
    d.pieslice((x - s, y - s, x + s, y + s), 180, 360, fill=col)
    d.rectangle((x - s, y - 2, x + s, y + s * 0.35), fill=col)
    d.rectangle((x - s * 1.35, y + s * 0.35, x + s * 1.35, y + s * 0.55), fill=col)
    d.ellipse((x - s * 0.25, y + s * 0.55, x + s * 0.25, y + s * 0.95), fill=col)
    d.ellipse((x - s * 0.18, y - s * 1.25, x + s * 0.18, y - s * 0.9), fill=col)


def bells(p, d):  # L27: Wegner Exp 1 - ~6.1 rings in 5 min while suppressing
    ctext(d, (W // 2, 110), "“Don't think of a white bear”", 58, Y)
    ctext(d, (W // 2, 185), "5 minutes · ring the bell each time", 36, GREY, False)
    x0, x1, yl = 260, 1660, 560
    q = ease(p * 1.1); xh = x0 + (x1 - x0) * q
    d.line((x0, yl, x1, yl), fill=GREY, width=6)
    d.line((x0, yl, xh, yl), fill=WHITE, width=8)
    for m in range(6):
        x = x0 + (x1 - x0) * m / 5
        d.line((x, yl - 16, x, yl + 16), fill=GREY, width=4)
        ctext(d, (x, yl + 55), f"{m} min", 34, GREY, False)
    rings = [0.12, 0.29, 0.46, 0.61, 0.79, 0.95]
    for r in rings:
        x = x0 + (x1 - x0) * r
        if x <= xh: bell_icon(d, x, yl - 140, 42, Y)
    if p > 0.75: ctext(d, (W // 2, 760), "≈ 6 rings · about once a minute", 54, WHITE)


def bears(p, d):  # L30: Wegner Exp 2 later-period bear thoughts 34.05 / 21.00 / 15.47
    ctext(d, (W // 2, 100), "Bear thoughts later", 60, Y)
    bars = [("pushed away", "", 34, WHITE), ("red car", "instead", 21, RED), ("allowed", "from the start", 15, GREY)]
    for i, (a, b, v, col) in enumerate(bars):
        x = 560 + i * 400; hh = 380 * v / 34 * ease(p * 1.4 - i * 0.15)
        d.rectangle((x - 110, 600 - hh, x + 110, 600), fill=col)
        if p > 0.55: ctext(d, (x, 600 - hh - 45), str(v), 56, col)
        ctext(d, (x, 645), a, 40, col)
        if b: ctext(d, (x, 690), b, 34, WHITE, False)
    if p > 0.75: ctext(d, (W // 2, 790), "Red car: about 21 instead of 34", 50, WHITE)


def recap(p, d):  # L42
    ctext(d, (W // 2, 110), "From these studies", 58, Y)
    q = ease(p * 1.6)
    if q > 0:
        d.rounded_rectangle((120, 300, 760, 640), 24, outline=fade(Y, q), width=6)
        ctext(d, (440, 420), "FEWER FIGHTS", 60, fade(Y, q))
        ctext(d, (440, 520), "good habits run first", 38, fade(WHITE, q), False)
    q = ease(p * 1.6 - 0.35)
    if q > 0:
        d.rounded_rectangle((900, 410, 1140, 530), 20, outline=fade(WHITE, q), width=5)
        ctext(d, (1020, 470), "URGE", 50, fade(WHITE, q))
    q = ease(p * 1.6 - 0.6)
    if q > 0:
        d.line((1150, 470, 1250, 370), fill=fade(GREEN, q), width=6)
        d.line((1150, 470, 1250, 570), fill=fade(GREY, q), width=6)
        ctext(d, (1530, 370), "“then I will…” ✔", 50, fade(GREEN, q))
        ctext(d, (1530, 570), "“then I won't…” ✘", 50, fade(GREY, q))
    if p > 0.8: ctext(d, (W // 2, 760), "give the urge somewhere else to go", 46, WHITE, False)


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


HOF, GD, WEG, ADR = "Hofmann et al. (2012)", "Galla & Duckworth (2015)", "Wegner et al. (1987)", "Adriaanse et al. (2011)"
JOBS = {
    "c05_question": card("TONIGHT'S QUESTION", "What breaks a habit?", "if fighting harder doesn't"),
    "c06_less": card(None, "Good self-control = LESS fighting", None, HOF),
    "c08_four": card(None, "4 studies → 1 plan to try tonight"),
    "c10_beeper": card("STUDY 1", "205 adults · 7 days", "beeped 7× a day: “Want something right now?”", HOF),
    "c11_half": card(None, "A desire in ~1 of every 2 beeps", "most often: eat · sleep · drink · watch", HOF),
    "d13_resist": (resist, HOF),
    "c15_quote": card(None, "“…may avoid temptations rather than resisting them.”", "daily life: can't show cause", HOF, sz=76),
    "c18_surveys": card("STUDY 2", "6 studies · 2,274 people", "surveys on self-control and daily habits", GD),
    "c19_linked": card("LINKED, NOT CAUSE", "More self-control ↔ stronger good habits", "exercise · sleep · snacks · studying · meditation", GD),
    "d21_middle": (middle, GD),
    "c24_pause": card("PAUSE · YOUR EVENING HABIT", "Your plan ahead: “Don't…”?"),
    "c26_whitebear": card("STUDY 3", "“Don't think of a white bear.”", "5 min · say every thought · ring a bell", WEG),
    "d27_bell": (bells, WEG),
    "d30_bears": (bears, WEG + ", study 2"),
    "c33_thennot": card("STUDY 4", "“If…, then I will NOT…”", "plans for snacking habits", ADR),
    "c35_rebound": card(None, "“Then NOT…” → rebound", "strongest for strong habits", ADR),
    "c39_bear": card(None, "A plan with only “don't…”", "= your white bear"),
    "c40_question": card("BACK TO THE QUESTION", "What breaks a habit?", "if fighting harder doesn't"),
    "d42_recap": (recap, None, 16.0),  # L42 ~13 s of VO

    "c43_will": card(None, "WON'T → WILL"),
    "c44_try": card("TRY TONIGHT", "“If ___, then I WILL ___.”", "not “then I won't…”") + (20.0,),  # L44 ~16 s of VO

}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "assets/2026-12-05-long09"
    os.makedirs(out, exist_ok=True)
    only = sys.argv[2:]
    for name, spec in JOBS.items():
        if only and name not in only: continue
        draw, src = spec[:2]
        print(render(name, draw, out, src, spec[2] if len(spec) > 2 else DUR))
