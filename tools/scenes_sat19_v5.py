"""Long 12 (Fri 18 Dec) "Why Songs Get Stuck in Your Head (and Words Sound Weird)" – v5 hybrid scenes (motion kit).
Cards, data, studies, chapter openers and asks only. Numbers from memory/facts.md (Liikkanen 2012, Jakubowski 2017,
Killingly & Lacherez 2023, Tian & Huber 2010, Williamson 2014; Lambert & Jakobovits 1960 from our Short).
Scene texts (the voice line each scene sits under) are read from the script so durations match.
Usage: python tools/scenes_sat19_v5.py <outdir> [name ...]"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import *  # noqa
from scenes_tue08_v5 import subscribe_short, dur_for
from scenes_thu10_v5 import HOLD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(ROOT, "batches/2026-12-12-long/script-sat19-songs.md"), encoding="utf-8").read()
TXT = {int(m.group(1)): re.sub(r"\s*\*\*\[.*$", "", m.group(2)) for m in re.finditer(r"^\*\*L(\d+)\*\*\s*`[\d:]+`\s*(.+?)\s*$", S, re.M)}
def ln(*ns): return " ".join(TXT[n] for n in ns)

JK = "Jakubowski et al., 2017"; KL = "Killingly & Lacherez, 2023"; TH = "Tian & Huber, 2010"


def milk(t, T, d, im, c):
    text(d, (W // 2, 200), "KEEP SAYING IT", 36, c.fade(GREY, ease(t / 0.6)))
    word = "MILK"; n = 4
    for k in range(n):
        y = 330 + k * 120
        for j, ch in enumerate(word):
            drift = max(0.0, t - 2.0) * (6 + 5 * k) * (j - 1.5) / 1.5
            jit = max(0.0, t - 4.0) * 3 * ((j + k) % 3 - 1)
            text(d, (W // 2 - 150 + j * 100 + drift, y + jit), ch, 96, c.fade(GOLD if k == n - 1 else WHITE, ease((t - k * 0.4) / 0.4)))


def icons10(t, T, d, im, c):
    source(d, c, "Liikkanen, 2012 · 12,519 responses", t)
    text(d, (W // 2, 170), "ONLINE SURVEY · FINLAND", 36, c.fade(GREY, ease(t / 0.6)))
    for i in range(10):
        x = W // 2 + (i - 4.5) * 140; lit = i < 9 and t > 0.8 + i * 0.12
        person(d, x, 420, 4.0, c.fade(GOLD if lit else DIM, ease(t / 0.5)))
    text(d, (W // 2, 600), "almost 9 in 10", 80, c.fade(GOLD, ease((t - 2.0) / 0.5)))
    text(d, (W // 2, 690), "a song plays in their head by itself at least once a week", 42, c.fade(WHITE, ease((t - 2.3) / 0.5)), b=False)


def _arch(d, c, t, jump=False):
    xs = list(range(9)); ys = [0, 1, 2, 3, 3.5, 3, 2, 1, 0]
    pts = []
    for i in xs:
        x = W // 2 - 520 + i * 130; y = 620 - ys[i] * 80
        if jump and i == 5: y -= 170
        pts.append((x, y))
    k = int(min(len(pts), 1 + t / 0.25))
    for i in range(k):
        x, y = pts[i]; d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=c.fade(GOLD, 1))
        if i: d.line((pts[i - 1], pts[i]), fill=c.fade(GOLD2, 0.6), width=4)
    if jump and t > 2.4:
        for r in range(3):
            x = W // 2 + 280 + r * 60; d.ellipse((x - 14, 740 - 14, x + 14, 740 + 14), fill=c.fade(WHITE, ease((t - 2.4 - r * 0.2) / 0.3)))


def arch(t, T, d, im, c):
    source(d, c, JK, t); text(d, (W // 2, 170), "STUCK SONGS: FASTER + A COMMON SHAPE", 36, c.fade(GREY, ease(t / 0.6)))
    _arch(d, c, t); text(d, (W // 2, 760), "up, then back down – like \"Twinkle, Twinkle\"", 44, c.fade(WHITE, ease((t - 2.4) / 0.5)), b=False)


def archjump(t, T, d, im, c):
    source(d, c, JK, t); text(d, (W // 2, 170), "…WITH ONE SMALL SURPRISE", 36, c.fade(GREY, ease(t / 0.6)))
    _arch(d, c, t, True); text(d, (W // 2, 820), "a surprising jump · more repeated notes", 44, c.fade(WHITE, ease((t - 2.8) / 0.5)), b=False)


def bars4(t, T, d, im, c):
    source(d, c, KL, t); text(d, (W // 2, 170), "NEXT DAY · NUMBER MEMORY WHILE THE SONG PLAYED", 36, c.fade(GREY, ease(t / 0.6)))
    for i, h in enumerate([90, 130, 170, 230]):
        x = W // 2 - 360 + i * 240; hh = h * ease((t - 0.4 - i * 0.2) / 0.5)
        d.rectangle((x - 60, 640 - hh, x + 60, 640), fill=c.fade(GOLD if i == 3 else DIM, 1))
        text(d, (x, 690), f"played {i + 1}×", 38, c.fade(WHITE, ease((t - 0.3) / 0.5)), b=False)
    text(d, (W // 2, 770), "more repeats tended to get in the way more · varied by song · pattern only", 36, c.fade(GREY, ease((t - 1.6) / 0.5)), b=False)


def fruit(t, T, d, im, c):
    source(d, c, TH, t); text(d, (W // 2, 170), "AGAIN AND AGAIN: DOES THE WORD FIT?", 36, c.fade(GREY, ease(t / 0.6)))
    shimmer_text(d, im, c, (W // 2 - 260, 360), "FRUIT", 84, t, 0.1); text(d, (W // 2, 360), "→", 84, c.fade(WHITE, ease((t - 0.4) / 0.3)))
    shimmer_text(d, im, c, (W // 2 + 260, 360), "APPLE?", 84, t, 0.5)
    text(d, (W // 2, 520), "at first: faster", 52, c.fade(WHITE, ease((t - 1.5) / 0.5)))
    text(d, (W // 2, 610), "after many repeats: a little slower", 52, c.fade(GOLD, ease((t - 3.0) / 0.5)))


def noslow(t, T, d, im, c):
    source(d, c, TH, t); text(d, (W // 2, 170), "TWO CHANGES", 36, c.fade(GREY, ease(t / 0.6)))
    text(d, (W // 2, 330), "PEAR → FRUIT · GRAPE → FRUIT …", 60, c.fade(WHITE, ease((t - 0.3) / 0.5)))
    text(d, (W // 2, 410), "same meaning, new word = no slowdown", 44, c.fade(GOLD, ease((t - 0.9) / 0.5)), b=False)
    text(d, (W // 2, 540), "APPLE = APPLE ?", 60, c.fade(WHITE, ease((t - 2.0) / 0.5)))
    text(d, (W // 2, 620), "same word, no meaning check = no slowdown", 44, c.fade(GOLD, ease((t - 2.6) / 0.5)), b=False)


def link(t, T, d, im, c):
    source(d, c, TH, t); text(d, (W // 2, 170), "WHAT GOT TIRED", 36, c.fade(GREY, ease(t / 0.6)))
    shimmer_text(d, im, c, (W // 2 - 420, 420), "\"MILK\"", 84, t, 0.1)
    text(d, (W // 2 + 470, 420), "the meaning", 60, c.fade(WHITE, ease((t - 0.3) / 0.4)))
    a = 1.0 - 0.75 * ease((t - 1.5) / 2.0)
    d.line((W // 2 - 230, 420, W // 2 + 190, 420), fill=c.fade(GOLD, a), width=8)
    text(d, (W // 2, 520), "the link between them", 48, c.fade(GOLD, ease((t - 1.0) / 0.5)))
    text(d, (W // 2, 610), "slowed by ~2 hundredths of a second", 40, c.fade(GREY, ease((t - 2.5) / 0.5)), b=False)


def recap(t, T, d, im, c):
    text(d, (W // 2, 160), "PUTTING THE STUDIES TOGETHER", 36, c.fade(GREY, ease(t / 0.6)))
    shimmer_text(d, im, c, (W // 2, 300), "SLOW repeats → a LOOP (song)", 72, t, 0.2)
    gold_rule(d, c, W // 2, 400, 420, (t - 0.9) / 0.6, 3)
    shimmer_text(d, im, c, (W // 2, 500), "FAST repeats → a tired LINK (word)", 72, t, 1.2)
    text(d, (W // 2, 620), "our reading – may, not proven", 40, c.fade(GREY, ease((t - 2.0) / 0.5)), b=False)


L = {
    "title": (title_reveal("SAME BRAIN, OPPOSITE RESULTS", "Why songs get stuck", "and words sound weird"), ln(2)),
    "milk": (milk, ln(5, 6)),
    "icons": (icons10, ln(8)),
    "ch1": (chapter_opener("01", "What makes a song sticky", card_live("STUDY · 3,000 PEOPLE", "100 stuck songs vs 100 similar", None, JK), hold=HOLD), ln(11)),
    "arch": (arch, ln(12)),
    "archjump": (archjump, ln(13)),
    "badrom": (card_live("MOST NAMED", "\"Bad Romance\"", "song name only – no audio", JK), "and the song named most often was Lady Gaga's Bad Romance. one two"),
    "ch2": (chapter_opener("02", "New songs, on repeat", card_live("STUDY · 44 PEOPLE", "4 new songs · looped 1–4×", "next day: number memory test", KL), hold=HOLD), ln(16)),
    "p52": (card_live("BETWEEN VISITS", "52%", "said a song came back on its own between visits", KL), ln(17)),
    "bars": (bars4, ln(18)),
    "ch3": (chapter_opener("03", "Why \"milk\" falls apart", card_live("FROM OUR SHORT", "15 seconds out loud → less meaning", None, "Lambert & Jakobovits, 1960"), hold=HOLD), ln(22)),
    "fruit": (fruit, ln(24)),
    "noslow": (noslow, ln(25)),
    "link": (link, ln(28)),
    "sub": (subscribe_short, ln(31)),
    "answer": (card_live("THE ANSWER", "Song repeated → sticks · Word repeated → falls apart"), ln(32, 33)),
    "recap": (recap, ln(37)),
    "gum": (card_live("FROM OUR OTHER SHORT · LAB STUDY", "Chewing gum", "a stuck song came back less often", "Beaman, Powell & Rapley, 2015"), ln(38)),
    "will": (card_live("2 SURVEYS · 1,046 REPORTS", "Play the whole song", "to finish the piece that loops", "Williamson et al., 2014"), ln(39)),
    "end": (card_live(None, "Thanks for watching"), ln(44)),
    "try": (card_live("TRY TODAY", "Song stuck? Play it once – to the end.", "or chew gum · then notice"), ln(42)),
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
