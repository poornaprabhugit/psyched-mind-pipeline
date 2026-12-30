"""Bouba/kiki Short (30 Dec 2026, user request) – code-drawn motion graphics, Emma voice.
Fact base: memory/facts.md line on Ćwiek et al. (2022), Phil Trans R Soc B 377:20200390.
Usage: python tools/bouba_short.py <voice.mp3> <words.json> <out.mp4> [--still t1,t2,...]
"""
import json, math, subprocess, sys, wave, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/truetype/google-fonts/"
def F(size, w="Bold"): return ImageFont.truetype(FD + f"Poppins-{w}.ttf", size)
GOLD = (255, 214, 10); WHITE = (245, 245, 250); GREY = (160, 160, 180); GREEN = (88, 214, 141)
BLUE = (77, 166, 255); PINK = (255, 133, 192); DARK = (14, 12, 26); BARBG = (60, 60, 78)

# ---------- timing ----------
def load_words(p):
    return [(w["w"], w["start"], w["end"]) for w in json.load(open(p))]

def find(words, token, after=0.0):
    for w, s, e in words:
        if s >= after - 1e-6 and w.lower().strip('.,!?…"').startswith(token.lower()):
            return s, e
    raise SystemExit(f"MISSING word {token!r} after {after}")

# ---------- helpers ----------
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def pop(x):  # 0..1 -> overshoot scale
    x = max(0.0, min(1.0, x)); return 1 + 0.25 * math.sin(x * math.pi) * (1 - x) if x < 1 else 1.0
def clamp01(x): return max(0.0, min(1.0, x))

def text_c(d, y, s, font, fill, stroke=0, sc=(0, 0, 0)):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=sc)

def text_rich_c(d, y, parts, font):
    """parts = [(text, colour), ...] on one centred line"""
    tw = sum(d.textlength(t, font=font) for t, _ in parts); x = (W - tw) / 2
    for t, c in parts:
        d.text((x, y), t, font=font, fill=c); x += d.textlength(t, font=font)

def pill(d, cx, cy, s, font, bg, fg, scale=1.0):
    tw = d.textlength(s, font=font); pw, ph = (tw + 70) * scale, 96 * scale
    d.rounded_rectangle((cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2), radius=ph / 2, fill=bg)
    f2 = F(int(font.size * scale)); tw2 = d.textlength(s, font=f2)
    d.text((cx - tw2 / 2, cy - f2.size * 0.62), s, font=f2, fill=fg)

BG = None
def background():
    y = np.linspace(0, 1, H)[:, None]
    top = np.array([12, 10, 24]); bot = np.array([30, 16, 50])
    g = top + (bot - top) * y[..., None]
    g = np.repeat(g, W, axis=1)
    yy, xx = np.mgrid[0:H, 0:W]
    glow = np.exp(-(((xx - W / 2) / 520) ** 2 + ((yy - 820) / 420) ** 2))[..., None] * np.array([28, 20, 60])
    return Image.fromarray(np.clip(g + glow, 0, 255).astype(np.uint8))

# ---------- shapes (drawn at 2x then downsampled) ----------
SS = 2
def blob_pts(cx, cy, R, t):
    pts = []
    for i in range(120):
        a = 2 * math.pi * i / 120
        r = R * (1 + 0.10 * math.sin(3 * a + 1.3 * t) + 0.07 * math.sin(5 * a - 0.9 * t) + 0.05 * math.sin(2 * a + 0.6 * t))
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def star_pts(cx, cy, R, t, spikes=14):
    pts = []; rot = 0.25 * math.sin(0.8 * t)
    for i in range(spikes * 2):
        a = rot + math.pi * i / spikes
        r = R if i % 2 == 0 else R * 0.48
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def eyes(d, cx, cy, sz, look, lid, kind):
    """look=(dx,dy) in -1..1, lid 0 open..1 closed; kind 'round' or 'sharp'"""
    for sx in (-1, 1):
        ex, ey = cx + sx * sz * 0.9, cy - sz * 0.2
        rw, rh = sz * 0.55, sz * (0.62 if kind == "round" else 0.42)
        d.ellipse((ex - rw, ey - rh, ex + rw, ey + rh), fill=(255, 255, 255))
        px, py = ex + look[0] * rw * 0.45, ey + look[1] * rh * 0.4
        pr = sz * 0.27
        d.ellipse((px - pr, py - pr, px + pr, py + pr), fill=(20, 20, 30))
        if lid > 0:
            col = BLUE if kind == "round" else PINK
            d.rectangle((ex - rw - 2, ey - rh - 2, ex + rw + 2, ey - rh + 2 * rh * lid), fill=col)

def shapes_layer(t, st):
    """st: dict with blob_scale, star_scale, glow(0..1), look, star_lid, blob_lid, check(0..1)"""
    lw, lh = W * SS, 700 * SS
    L = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    bx, by, sx_, sy = 290 * SS, 330 * SS, 790 * SS, 330 * SS
    if st["glow"] > 0:
        g = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        r = 230 * SS * st["blob_scale"]
        gd.ellipse((bx - r, by - r, bx + r, by + r), fill=GREEN + (int(150 * st["glow"]),))
        g = g.filter(ImageFilter.GaussianBlur(40 * SS)); L = Image.alpha_composite(L, g); d = ImageDraw.Draw(L)
    d.polygon(blob_pts(bx, by, 165 * SS * st["blob_scale"], t), fill=BLUE)
    d.polygon(star_pts(sx_, sy, 175 * SS * st["star_scale"], t), fill=PINK)
    eyes(d, bx, by - 10 * SS, 46 * SS * st["blob_scale"], st["look_b"], st["blob_lid"], "round")
    eyes(d, sx_, sy - 6 * SS, 36 * SS * st["star_scale"], st["look_s"], st["star_lid"], "sharp")
    if st["check"] > 0:  # check mark badge on the blob
        c = st["check"]; cx, cy, r = bx + 140 * SS, by - 150 * SS, 46 * SS * pop(c)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREEN)
        d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.38)], fill=WHITE, width=int(12 * SS * pop(c)), joint="curve")
    return L.resize((W, 700), Image.LANCZOS)

# ---------- captions ----------
def caption_chunks(words):
    """split at pauses (> 0.22 s), then into balanced chunks of 2-3 words (no single leftovers)"""
    phrases, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        gap = words[i + 1][1] - w[2] if i + 1 < len(words) else 9
        if gap > 0.22: phrases.append(cur); cur = []
    if cur: phrases.append(cur)
    out = []
    for ph in phrases:
        n = len(ph); k = math.ceil(n / 3); base, extra = divmod(n, k); pos = 0
        for c in range(k):
            size = base + (1 if c < extra else 0); out.append(ph[pos:pos + size]); pos += size
    return out

def draw_caption(d, t, chunks):
    for c in chunks:
        if c[0][1] - 0.05 <= t < (c[-1][2] + 0.25):
            f = F(66); parts = [w[0].strip('"') for w in c]
            tw = sum(d.textlength(p + " ", font=f) for p in parts) - d.textlength(" ", font=f)
            x = (W - tw) / 2
            for (w, s, e), p in zip(c, parts):
                col = GOLD if s - 0.03 <= t < max(e, s + 0.15) + 0.05 else WHITE
                d.text((x, 1400), p, font=f, fill=col, stroke_width=5, stroke_fill=(0, 0, 0))
                x += d.textlength(p + " ", font=f)
            return

# ---------- frame ----------
def frame(t, T, chunks):
    img = BG.copy(); d = ImageDraw.Draw(img)
    # top label + watermark
    text_c(d, 175, "TRY THIS ON YOUR BRAIN", F(34), GOLD)
    text_c(d, 1530, "THE PSYCHED MIND HQ", F(28, "Medium"), GREY)

    st = dict(blob_scale=1.0, star_scale=1.0, glow=0.0, look_b=(0.3 * math.sin(t * 1.7), 0), look_s=(-0.3 * math.sin(t * 1.5), 0),
              blob_lid=0.0, star_lid=0.0, check=0.0)
    # blinking
    for b in (2.1, 7.4, 13.0, 19.2):
        if abs(t - b) < 0.09: st["blob_lid"] = st["star_lid"] = 1.0
    zoom = 1.0

    if t < T["most"]:  # P1: point at bouba + countdown
        f = F(92); text_c(d, 290, "POINT AT BOUBA", f, GOLD)
        text_c(d, 420, "A or B?", F(58), WHITE)
        st["look_b"] = st["look_s"] = (0, -0.6)  # both look up at the question
        for lab, x in (("A", 290), ("B", 790)):
            fl = F(70); d.text((x - d.textlength(lab, font=fl) / 2, 520), lab, font=fl, fill=GOLD)
        # countdown ring
        cx, cy = W / 2, 1210
        for k, key in enumerate(("three", "two", "one")):
            s = T[key]; e = T[("two", "one", "now")[k]]
            if s <= t < e:
                prog = (t - s) / max(e - s, 0.01)
                d.ellipse((cx - 110, cy - 110, cx + 110, cy + 110), outline=BARBG, width=14)
                d.arc((cx - 110, cy - 110, cx + 110, cy + 110), -90, -90 + 360 * (1 - prog), fill=GOLD, width=14)
                n = str(3 - k); fn = F(int(150 * pop(prog * 2.5)))
                tw = d.textlength(n, font=fn); d.text((cx - tw / 2, cy - fn.size * 0.68), n, font=fn, fill=WHITE)
        if t >= T["now"]:
            pill(d, cx, cy, "NOW!", F(76), GOLD, DARK, scale=pop((t - T["now"]) / 0.35))
    else:
        for lab, x in (("A", 290), ("B", 790)):
            fl = F(56); d.text((x - d.textlength(lab, font=fl) / 2, 530), lab, font=fl, fill=GOLD)
        # word labels under shapes (from P2 on)
        a = clamp01((t - T["most"]) / 0.3)
        if a > 0:
            fl = F(int(64 * pop(a)))
            d.text((290 - d.textlength("bouba", font=fl) / 2, 1065), "bouba", font=fl, fill=GREEN)
            d.text((790 - d.textlength("kiki", font=fl) / 2, 1065), "kiki", font=fl, fill=PINK)

    if T["most"] <= t < T["research"]:  # P2: most pick round
        p = (t - T["most"]) / 0.4
        st["blob_scale"] = 1 + 0.12 * ease(p); st["glow"] = ease(p); st["check"] = clamp01(p)
        st["star_lid"] = 0.45; st["look_s"] = (-0.9, 0.2); st["look_b"] = (0, 0.4)  # star side-eyes the winner
        text_rich_c(d, 300, [("Most people pick ", WHITE), ("ROUND", GREEN)], F(68))

    if T["research"] <= t < T["72"]:  # P3: 917 people, 25 languages
        s, e = T["nine"], T["nine_end"]
        n = int(round(917 * ease((t - s) / max(e - s, 0.01)))) if t >= s else 0
        if t >= s: text_rich_c(d, 260, [(f"{n}", GOLD), (" people", WHITE)], F(86))
        else: text_c(d, 280, "Researchers tested...", F(70), WHITE)
        s2 = T["twenty"]; k = int(25 * clamp01((t - s2) / 0.9)) if t >= s2 else 0
        text_rich_c(d, 380, [(f"{k}" if k >= 2 else "", GOLD), (" languages" if k >= 2 else "", WHITE)], F(64))
        # 25 speech bubbles popping in two rows
        for i in range(k):
            row, col = (0, i) if i < 13 else (1, i - 13)
            n_in = 13 if row == 0 else 12
            bx = W / 2 + (col - (n_in - 1) / 2) * 74; by = 1190 + row * 86
            age = t - (s2 + i * 0.9 / 25); sc = pop(clamp01(age / 0.25)) * 30
            hue = [BLUE, PINK, GREEN, GOLD][i % 4]
            d.rounded_rectangle((bx - sc, by - sc * 0.75, bx + sc, by + sc * 0.75), radius=sc * 0.5, fill=hue)
            d.polygon([(bx - sc * 0.3, by + sc * 0.6), (bx - sc * 0.55, by + sc * 1.05), (bx + sc * 0.05, by + sc * 0.65)], fill=hue)
        text_c(d, 1325, "Ćwiek et al., 2022 · Phil. Trans. R. Soc. B", F(30, "Medium"), GREY)

    if T["72"] <= t < T["but"]:  # P4: 72% matched both
        s, e = T["72"], T["percent_end"]
        v = 72 * ease((t - s) / max(e - s, 0.01))
        text_rich_c(d, 260, [(f"{int(round(v))}%", GOLD), (" matched BOTH", WHITE)], F(84))
        text_c(d, 385, "917 people · 25 languages", F(46, "Medium"), GREY)
        x0, x1, y = 160, 920, 1215
        d.rounded_rectangle((x0, y - 22, x1, y + 22), radius=22, fill=BARBG)
        d.rounded_rectangle((x0, y - 22, x0 + max(44, (x1 - x0) * v / 100), y + 22), radius=22, fill=GREEN)
        text_c(d, 1280, "Not everyone – 72% overall", F(40, "Medium"), WHITE)
        if T["round"] <= t < T["round"] + 0.6: st["blob_scale"] = pop((t - T["round"]) / 0.6) * 1.05
        if T["kiki2"] <= t < T["kiki2"] + 0.6: st["star_scale"] = pop((t - T["kiki2"]) / 0.6) * 1.05

    if T["but"] <= t < T["hindi"]:  # P5: words mean nothing -> how did your brain know?
        text_rich_c(d, 260, [("These words mean ", WHITE)], F(70))
        text_rich_c(d, 355, [("NOTHING.", GOLD)], F(92))
        # gag: the shapes look at each other, then at the viewer
        if t < T["so"]: st["look_b"] = (1, 0); st["look_s"] = (-1, 0)
        else: st["look_b"] = st["look_s"] = (0, 0.2)
        if t >= T["how"]:
            a = (t - T["how"]) / 0.35
            fq = F(int(62 * pop(a)))
            text_c(d, 1180, "How did your brain know?", fq, GOLD)
        zoom = 1 + 0.035 * ease((t - T["so"]) / 1.5) if t >= T["so"] else 1.0

    if t >= T["hindi"]:  # P6: does it work in your language?
        text_rich_c(d, 260, [("Does it work in", WHITE)], F(70))
        text_rich_c(d, 350, [("YOUR", GOLD), (" language?", WHITE)], F(84))
        text_c(d, 1170, "Hindi wasn't in the study", F(44, "Medium"), WHITE)
        if t >= T["tell"]:
            a = (t - T["tell"]) / 0.35; puls = 1 + 0.04 * math.sin((t - T["tell"]) * 7)
            pill(d, W / 2, 1290, "COMMENT BELOW: ROUND OR SPIKY?", F(40), GOLD, DARK, scale=pop(a) * puls)
        st["look_b"] = st["look_s"] = (0, 0.5)

    L = shapes_layer(t, st)
    img.paste(L, (0, 470), L)
    draw_caption(d, t, chunks)
    if zoom > 1.0:
        cw, ch = W / zoom, H / zoom; x0, y0 = (W - cw) / 2, (820 - ch / 2 * 0.86) if False else (H - ch) / 2
        img = img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    return img

# ---------- sound effects ----------
SR = 44100
def tone(f0, f1, dur, vol, decay=8.0):
    n = int(SR * dur); tt = np.arange(n) / SR
    f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    return vol * np.sin(ph) * np.exp(-decay * tt) * np.minimum(1, tt / 0.004)

def sfx(T, total):
    a = np.zeros(int(SR * (total + 1)))
    def add(at, s):
        i = int(at * SR); a[i:i + len(s)] += s[: len(a) - i]
    for k in ("three", "two", "one"): add(T[k], tone(1250, 1250, 0.07, 0.25, 40))
    add(T["now"], tone(700, 220, 0.14, 0.35, 18))
    add(T["most"], tone(1320, 1320, 0.6, 0.18, 6) + np.pad(tone(1980, 1980, 0.6, 0.08, 7), (0, 0)))
    for i in range(25): add(T["twenty"] + i * 0.9 / 25, tone(900 + 30 * (i % 6), 900, 0.04, 0.06, 60))
    add(T["how"], tone(500, 900, 0.18, 0.15, 10))
    return a

def main():
    voice, words_p, out = sys.argv[1:4]
    stills = sys.argv[sys.argv.index("--still") + 1].split(",") if "--still" in sys.argv else None
    words = load_words(words_p)
    T = {}
    T["three"] = find(words, "three")[0]; T["two"] = find(words, "two", T["three"])[0]
    T["one"] = find(words, "one", T["two"])[0]; T["now"] = find(words, "now", T["one"])[0]
    T["most"] = find(words, "most")[0]; T["research"] = find(words, "researchers")[0]
    T["nine"] = find(words, "nine")[0]; T["nine_end"] = find(words, "seventeen")[0]
    T["twenty"] = find(words, "twenty")[0]
    T["72"] = find(words, "seventy")[0]; T["percent_end"] = find(words, "percent")[0]
    T["round"] = find(words, "round", T["72"])[0]; T["kiki2"] = find(words, "kiki", T["72"])[0]
    T["but"] = find(words, "but")[0]; T["so"] = find(words, "so", T["but"])[0]
    T["how"] = find(words, "how", T["but"])[0]; T["hindi"] = find(words, "hindi")[0]
    T["tell"] = find(words, "so", T["hindi"])[0]
    total = words[-1][2] + 0.9
    print({k: round(v, 2) for k, v in T.items()}, "total", round(total, 2))
    chunks = caption_chunks(words)
    global BG; BG = background()
    if stills:
        os.makedirs(out, exist_ok=True)
        for s in stills:
            frame(float(s), T, chunks).save(os.path.join(out, f"still_{float(s):05.2f}.png"))
        return
    nfr = int(total * FPS)
    a = sfx(T, total); sfx_wav = out + ".sfx.wav"
    with wave.open(sfx_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
    silent = out + ".video.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for i in range(nfr):
        p.stdin.write(frame(i / FPS, T, chunks).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", voice, "-i", sfx_wav, "-filter_complex",
                    "[1:a]aresample=44100,apad[v];[2:a]volume=1.0[s];[v][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    os.remove(silent); os.remove(sfx_wav)
    print("wrote", out)

if __name__ == "__main__":
    main()
