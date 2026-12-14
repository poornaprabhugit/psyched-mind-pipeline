"""T07 (Sun 20 Dec) – McGurk Short, fully code-drawn (user, 9 Dec: show the lips code-drawn, not stock).
The mouth makes a "gah" shape (jaw drops, lips never close) exactly on each spoken "bah" (word timings from
assets/voice/2026-12-12-t07voice/t07.words.json), so viewers can test the illusion.
Usage: python tools/t07_lips.py <voice.mp3> <words.json> <out_youtube.mp4> <out_meta_base.mp4>
  out_meta_base = same video without the spoken pointer and without cards (feed it to tools/meta_endcard.py)."""
import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BG = (17, 17, 20); GOLD = (255, 214, 10); WHITE = (244, 244, 244); GREY = (150, 150, 160)
SKIN = (196, 140, 110); LIP = (168, 72, 78); MOUTH = (40, 14, 18); TEETH = (238, 232, 220); TONGUE = (176, 84, 92)


def font(s): return ImageFont.truetype(FB, s)


def load_words(p):
    d = json.load(open(p))
    items = d if isinstance(d, list) else d.get("words", d.get("items", []))
    out = []
    for w in items:
        t = w.get("text") or w.get("word") or w.get("w")
        s = w.get("start", w.get("offset"))
        e = w.get("end")
        if s is None: continue
        s = float(s); s = s / 1e7 if s > 1e5 else s  # edge-tts offsets can be 100-ns ticks
        if e is None:
            du = float(w.get("duration", 0.3)); du = du / 1e7 if du > 1e5 else du; e = s + du
        else:
            e = float(e); e = e / 1e7 if e > 1e5 else e
        out.append((t, s, e))
    return out


def mouth(d, cx, cy, scale, openness):
    """A 'gah' mouth: lips stay apart (no closure), jaw drop = openness 0.25..1."""
    w = 300 * scale; h = (60 + 170 * openness) * scale
    hs = 160 * scale
    d.ellipse((cx - w * 1.35, cy - hs * 1.9, cx + w * 1.35, cy + hs * 1.6), fill=SKIN)  # lower face patch (fixed size)
    d.ellipse((cx - w, cy - h / 2 - 28 * scale, cx + w, cy + h / 2 + 34 * scale), fill=LIP)  # lips
    d.ellipse((cx - w * 0.82, cy - h / 2, cx + w * 0.82, cy + h / 2), fill=MOUTH)  # opening
    d.rectangle((cx - w * 0.6, cy - h / 2, cx + w * 0.6, cy - h / 2 + 22 * scale), fill=TEETH)  # upper teeth
    d.ellipse((cx - w * 0.5, cy + h * 0.05, cx + w * 0.5, cy + h / 2 + 10 * scale), fill=TONGUE)  # tongue (back, low)


def card(d, y, s, size, box=True):
    f = font(size); tw = d.textlength(s, font=f)
    if box:
        d.rectangle((W / 2 - tw / 2 - 22, y - size * 0.75, W / 2 + tw / 2 + 22, y + size * 0.75), fill=(255, 230, 0))
        d.text((W / 2, y), s, font=f, fill=(0, 0, 0), anchor="mm")
    else:
        d.text((W / 2, y), s, font=f, fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))


def main(mp3, words_p, out_yt, out_meta):
    words = load_words(words_p)
    bahs = [(s, e) for (t, s, e) in words if t.lower().strip('",.') == "bah"][:3]
    iful = next(i for i, (t, s, e) in enumerate(words) if t.lower() == "full")
    ptr = words[iful - 1][1] - 0.15 if words[iful - 1][0].lower() == "the" else words[iful][1] - 0.15
    end_voice = words[-1][2]
    t_sound = next(s for (t, s, e) in words if t.lower() == "sound")
    t_many = next(s for (t, s, e) in words if t.lower() == "many")
    t_of = next(s for (t, s, e) in words if t.lower() == "of")
    t_so = next(s for (t, s, e) in words if t.lower() == "so" and s > t_of)
    total_yt = end_voice + 2.8

    def frame(t, meta):
        im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
        # mouth: open on each "bah"
        op = 0.25
        for s, e in bahs:
            if s - 0.06 <= t <= e + 0.12:
                x = (t - (s - 0.06)) / max(0.15, (e + 0.12) - (s - 0.06)); op = 0.25 + 0.75 * math.sin(math.pi * min(1, x))
        if t < t_of:
            sc = 1.0 if t < t_sound else 0.62
            cy = 860 if t < t_sound else 620
            mouth(d, W / 2, cy, sc, op if t < t_sound else 0.55)
        if t < t_sound and not meta:
            card(d, 230, "Watch the lips.", 62); card(d, 330, "What do you hear?", 62)
        if t_sound <= t < t_of:
            d.text((W / 2, 980), "SOUND:  bah", font=font(70), fill=WHITE, anchor="mm")
            if t > t_sound + 1.0: d.text((W / 2, 1090), "LIPS:  gah", font=font(70), fill=WHITE, anchor="mm")
            if t > t_many: d.text((W / 2, 1220), "MANY HEAR:  dah", font=font(80), fill=GOLD, anchor="mm")
        if t_of <= t < t_so:
            d.text((W / 2, 700), "ONE STUDY · 360 PEOPLE", font=font(46), fill=GREY, anchor="mm")
            d.text((W / 2, 860), "some never heard it", font=font(70), fill=WHITE, anchor="mm")
            d.text((W / 2, 980), "others every time", font=font(70), fill=GOLD, anchor="mm")
            d.text((W - 40, 1840), "Basu Mallick et al., 2015", font=font(34), fill=GREY, anchor="rm")
        if t >= t_so:
            d.text((W / 2, 760), "Why does a word you", font=font(72), fill=GOLD, anchor="mm")
            d.text((W / 2, 860), "repeat start to", font=font(72), fill=GOLD, anchor="mm")
            d.text((W / 2, 960), "sound weird?", font=font(72), fill=GOLD, anchor="mm")
        if not meta and t >= ptr: card(d, 1380, "Full answer: video linked below", 50)
        if not meta and t >= end_voice + 0.1: card(d, 1500, "Like & subscribe for a new brain fact every day", 36)
        # word caption
        cur = [w for w in words if w[1] <= t <= w[2] + 0.08]
        if cur and not (meta and t >= ptr):
            d.text((W / 2, 1650), cur[-1][0].strip('"'), font=font(80), fill=GOLD, anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
        return im

    for out, meta, T in ((out_yt, False, total_yt), (out_meta, True, ptr)):
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-i", mp3, "-filter_complex", f"[1:a]atrim=0:{T},apad=whole_dur={T},loudnorm=I=-17:TP=-1.5[a]",
                              "-map", "0:v", "-map", "[a]", "-t", str(T), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for i in range(int(T * FPS)):
            p.stdin.write(frame(i / FPS, meta).tobytes())
        p.stdin.close(); p.wait(); print("done", out, round(T, 2))


if __name__ == "__main__":
    main(*sys.argv[1:5])
