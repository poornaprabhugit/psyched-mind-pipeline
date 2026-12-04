"""Code-drawn cards + diagrams for long 07 (Sat 5 Dec 2026, "Why You Still Scroll When It's Not Fun").
Pillow frames -> ffmpeg mp4 (1920x1080, 30 fps). Numbers only from memory/facts.md (4 Dec entries).
Usage: python tools/diagrams_2026_12_05.py <outdir>"""
import os, subprocess, sys, random
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR, ANIM = 1920, 1080, 30, 14.0, 1.6
BG, Y, WHITE, GREY, RED, BLUE, GREEN = (17, 17, 20), (255, 230, 0), (240, 240, 240), (125, 125, 135), (235, 80, 70), (70, 140, 230), (70, 190, 110)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SAFE_BOTTOM = 840  # keep clear of the burned-in subtitles


def F(sz, b=True): return ImageFont.truetype(FB if b else FR, sz)
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ctext(d, xy, s, sz=48, fill=WHITE, b=True): d.text(xy, s, font=F(sz, b), fill=fill, anchor="mm")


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


# ---------- text cards ----------
def card(kicker, main, sub=None, source=None):
    def draw(p, d):
        a = ease(p * 1.5)
        if kicker: ctext(d, (W // 2, 230), kicker, 44, GREY)
        lines = wrap(d, main, 92, 1600)
        y0 = 470 - (len(lines) - 1) * 58
        for i, ln in enumerate(lines):
            col = tuple(int(c * a + b * (1 - a)) for c, b in zip(Y, BG))
            ctext(d, (W // 2, y0 + i * 116), ln, 92, col)
        if sub and p > 0.35:
            for i, ln in enumerate(wrap(d, sub, 50, 1500)):
                ctext(d, (W // 2, y0 + len(lines) * 116 + 40 + i * 66), ln, 50, WHITE, False)
    return draw, source


# ---------- diagrams ----------
def dots(p, d):  # L14: 100 phone uses, 11 notification vs 89 user-started
    ctext(d, (W // 2, 110), "What started each phone use?", 58)
    n = int(100 * ease(p * 1.3))
    for i in range(100):
        r, c = divmod(i, 20); x = 420 + c * 54; y = 250 + r * 90
        if i >= n: d.ellipse((x - 18, y - 18, x + 18, y + 18), outline=GREY, width=3); continue
        col = BLUE if i < 11 else Y
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=col)
    if p > 0.75:
        ctext(d, (700, 760), "11%  a notification", 52, BLUE)
        ctext(d, (1300, 760), "89%  the person", 52, Y)


def keys(day3):  # L22/L23: two keys, tired-of snack vs still-wanted snack
    def draw(p, d):
        ctext(d, (W // 2, 110), "After 3 days of practice" if day3 else "After 1 day of practice", 60, Y)
        labels = [("Snack they were\ntired of", RED), ("Snack they\nstill wanted", GREEN)]
        hs = [1.0, 1.0] if day3 else [0.45, 1.0]
        for i, ((lab, col), h) in enumerate(zip(labels, hs)):
            x = 620 + i * 560; hh = 360 * h * ease(p * 1.4 - i * 0.15)
            d.rectangle((x - 110, 600 - hh, x + 110, 600), fill=col)
            for j, ln in enumerate(lab.split("\n")): ctext(d, (x, 645 + j * 48), ln, 40)
        ctext(d, (W // 2, 185), "key presses (pattern only)", 34, GREY, False)
        if p > 0.7: ctext(d, (W // 2, 790), "Hands didn't check anymore" if day3 else "Pressed less for it", 50, WHITE)
    return draw


def tmaze(bars):  # L27 setup / L29 activity bunched at start and end
    def draw(p, d):
        ctext(d, (W // 2, 100), "Rats learning a T-shaped maze" if not bars else "Activity as the rats learned", 56, Y)
        d.rectangle((900, 300, 1020, 760), outline=WHITE, width=6)   # stem
        d.rectangle((520, 220, 1400, 320), outline=WHITE, width=6)   # top bar
        d.rectangle((903, 303, 1017, 317), fill=BG)
        ctext(d, (960, 800), "START", 40, GREY)
        ctext(d, (470, 180), "chocolate", 36, GREY); ctext(d, (1450, 180), "chocolate", 36, GREY)
        if not bars:
            q = ease(p * 1.3); y = 740 - 420 * min(1, q * 1.3)
            if p <= 0.6: d.ellipse((935, y - 25, 985, y + 25), fill=WHITE)
            if p > 0.35: ctext(d, (1260, 560), "♪ sound: left or right?", 44, Y)
            if p > 0.6:
                x = 960 - 380 * ease((p - 0.6) * 2.5)
                d.ellipse((x - 25, 245, x + 25, 295), fill=WHITE)
        else:
            pts = [(960, 720, 1.0), (960, 600, 0.25), (960, 480, 0.2), (960, 360, 0.3), (720, 270, 0.25), (560, 270, 1.0)]
            for i, (x, y, h) in enumerate(pts):
                hh = 115 * h * ease(p * 1.6 - i * 0.1)
                d.rectangle((x + 70, y - hh, x + 110, y), fill=Y if h > 0.9 else GREY)
            if p > 0.6:
                ctext(d, (1330, 700), "tall at the START", 44, Y); ctext(d, (560, 380), "and at the END", 44, Y)
                ctext(d, (1300, 470), "middle: weaker", 38, GREY, False)
    return draw


def search(p, d):  # L38: old 5c color grabs attention
    ctext(d, (W // 2, 100), "Find the odd shape. Ignore the colors.", 56, Y)
    random.seed(4)
    shapes = [(560, 420), (960, 300), (1360, 420), (1360, 640), (960, 740), (560, 640)]
    for i, (x, y) in enumerate(shapes):
        col = GREY
        if i == 2 and p > 0.3: col = RED  # the old 5-cent color appears
        if i == 4: d.rectangle((x - 50, y - 50, x + 50, y + 50), outline=WHITE, width=8)
        else: d.ellipse((x - 50, y - 50, x + 50, y + 50), outline=col, width=8)
    if p > 0.45:
        q = ease((p - 0.45) * 3)
        d.line((960, 520, 960 + (1360 - 960) * q, 520 + (420 - 520) * q), fill=Y, width=6)
        ctext(d, (960, 520), "◉", 60, Y)
    if p > 0.7:
        ctext(d, (1560, 300), "old 5¢ color", 40, RED)
        ctext(d, (W // 2, 820), "about 0.016 seconds slower", 48, WHITE)


def recap(p, d):  # L45
    items = [("SIGNAL", "couch, late hour, phone"), ("CHUNK", "start → … → end"), ("REWARD?", "not checked")]
    for i, (a, b) in enumerate(items):
        q = ease(p * 1.6 - i * 0.3)
        if q <= 0: continue
        x = 380 + i * 580
        col = GREY if i == 2 else Y
        d.rounded_rectangle((x - 230, 360, x + 230, 600), 24, outline=col, width=6)
        ctext(d, (x, 440), a, 64, col); ctext(d, (x, 530), b, 36, WHITE, False)
        if i < 2: ctext(d, (x + 290, 480), "→", 70, WHITE)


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


JOBS = {
    "c05_question": card("TONIGHT'S QUESTION", "Not fun anymore…", "so what is still pulling your hand?"),
    "c07_tuesday": card("TUESDAY", "Dopamine = wanting", "not liking"),
    "c08_thursday": card("THURSDAY", "A habit = what's left", "when you no longer need the pull"),
    "c10_four": card(None, "4 studies → 1 thing to try tonight"),
    "c12_cameras": card("STUDY 1", "37 young adults · wearable cameras", "about 200 hours of everyday life", "Heitmayer & Lahlou (2021)"),
    "d14_dots": (dots, "Heitmayer & Lahlou (2021)"),
    "c15_quote": card(None, "“I don't even remember picking it up.”", "– a participant", "Heitmayer & Lahlou (2021)"),
    "c17_pause": card("PAUSE", "Your last no-buzz pickup today", "Where were you?"),
    "c20_snacks": card("STUDY 2", "32 adults · keys → chocolate or chips", "1 day vs 3 days of practice", "Tricomi, Balleine & O'Doherty (2009)"),
    "d22_day1": (keys(False), "Tricomi et al. (2009)"),
    "d23_day3": (keys(True), "Tricomi et al. (2009)"),
    "d27_tmaze": (tmaze(False), "Jog et al. (1999)"),
    "c28_striatum": card("STUDY 3", "The striatum", "one of the areas in Tuesday's dopamine study", "Jog et al. (1999)"),
    "d29_bars": (tmaze(True), "Jog et al. (1999)"),
    "c32_chunk": card(None, "Pick up → unlock → scroll → put down", "= one chunk?"),
    "c36_colors": card("STUDY 4", "One color = 5¢ · the other = 1¢", "then the money stopped", "Anderson, Laurent & Yantis (2011)"),
    "d38_search": (search, "Anderson et al. (2011)"),
    "c39_weeks": card(None, "Still there days later", "for some, up to three weeks", "Anderson et al. (2011)"),
    "c42_signal": card(None, "Your moment = your signal"),
    "c43_question": card("BACK TO THE QUESTION", "Not fun anymore…", "so what is still pulling your hand?"),
    "d45_recap": (recap, None),
    "c46_both": card(None, "DOPAMINE starts it", "HABIT keeps it going"),
    "c48_diary": card("STUDY 5", "2 diary studies · 1–2 weeks", "college students and their unwanted habits", "Quinn, Pascoe, Wood & Neal (2010)"),
    "c49_dont": card(None, "“Don't do it.”", "linked to the most success with strong habits", "Quinn et al. (2010)"),
    "c50_try": card("TRY TONIGHT", "Catch the start.", "Think: “don't do it.”", "Quinn et al. (2010)"),
}

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "assets/2026-12-04-long"
    os.makedirs(out, exist_ok=True)
    only = sys.argv[2:]
    for name, spec in JOBS.items():
        if only and name not in only: continue
        draw, src = spec
        print(render(name, draw, out, src))
