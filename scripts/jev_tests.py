"""Jev capability tests (6 Dec 2026) – each with an objective check.

  openings  – first frame + hook-card frame of each released Short (as one image) → does Jev's
              score separate Shorts that held viewers (Studio "stayed to watch") from those that didn't?
              Two variants: image only, image + title + first line.
  rules     – next week's 14 Short scripts, clean vs with one planted rule break each (5 rules)
              → detection rate and false-alarm rate per rule.
  structure – long 04–10 scripts, original vs planted defects (opening cut, ending cut, middle shuffled)
              → does the matching checklist answer drop?
  clips     – a frame of each picked Pixabay clip vs its narration line, real pair vs a mismatched pair
              (another line's clip) → AUC real vs mismatched.

  python scripts/jev_tests.py [--parts openings,rules,structure,clips] [--dry-run]
Needs OPENROUTER_API_KEY (or TYPESAFE_API_KEY), PIXABAY_API_KEY, GITHUB_TOKEN (render branches), ffmpeg.
"""
import argparse, asyncio, json, os, random, re, statistics, subprocess, sys, tempfile, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jev_review as J

OUT = J.OUT
TMP = tempfile.mkdtemp(prefix="jevtests-")
REPO = os.environ.get("GITHUB_REPOSITORY", "poornaprabhugit/psyched-mind-pipeline")
UA = {"User-Agent": "Mozilla/5.0 (psyched-mind-pipeline jev-tests)"}

import base64, uuid

class Img:
    """An image to send inline. The raw client turns it into the right wire shape."""
    def __init__(self, path):
        self.b64 = base64.b64encode(open(path, "rb").read()).decode()
        self.ref = f"<image:{uuid.uuid4().hex}>"

def image(path, dry):
    if dry:
        return {"image": os.path.basename(path)}
    return Img(path)

# plain-JSON question builders (the raw client sends JSON, not SDK objects)
def _noul(instructions, criteria=None): return {"type": "noul", "instructions": instructions}
def _choice(instructions, criteria): return {"type": "choice", "instructions": instructions, "criteria": criteria}
def _score(instructions, criteria): return {"type": "score", "instructions": instructions, "criteria": criteria}
DICT_Q = (_noul, _choice, _score)

class RawImageClient:
    """Direct HTTP to OpenRouter for requests that carry images (the SDK's multipart upload is refused there).
    Tries (A) /api/v1/systemone with an `assets` map, then (B) /api/alpha/decisions with image_url parts in state."""
    def __init__(self):
        self.key = os.environ["OPENROUTER_API_KEY"]
        self.model = os.environ.get("JEV_IMAGE_MODEL", "typesafe/jev-1.14")
        self.mode = None
        self.sem = asyncio.Semaphore(4)

    def _walk(self, x, fn):
        if isinstance(x, Img): return fn(x)
        if isinstance(x, dict): return {k: self._walk(v, fn) for k, v in x.items()}
        if isinstance(x, list): return [self._walk(v, fn) for v in x]
        return x

    def _body(self, mode, state, qs):
        if mode == "A":
            assets = {}
            def ref(img):
                assets[img.ref] = {"type": "image", "format": "jpg", "data_base64": img.b64}
                return img.ref
            st = self._walk(state, ref)
            return "https://openrouter.ai/api/v1/systemone", {"model": self.model, "state": st, "questions": qs, "assets": assets}
        # mode B: top-level state array – text as strings, images as image_url parts
        parts = []
        for k, v in state.items():
            if isinstance(v, Img):
                parts += [f"{k}:", {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + v.b64}}]
            else:
                parts.append(f"{k}: {v}")
        return "https://openrouter.ai/api/alpha/decisions", {"model": self.model, "state": parts, "questions": qs}

    def _post(self, url, body):
        req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST", headers={
            "Authorization": f"Bearer {self.key}", "Content-Type": "application/json",
            "TypeSafe-Danger-Zone-Images": "true", **UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)

    def _call(self, state, qs):
        modes = [self.mode] if self.mode else ["A", "B"]
        last = None
        for m in modes:
            url, body = self._body(m, state, qs)
            for attempt in range(3):
                try:
                    r = self._post(url, body)
                    if self.mode is None:
                        self.mode = m
                        print("image request format that works:", m, "· raw answer sample:", json.dumps(r)[:400], flush=True)
                    return r
                except urllib.error.HTTPError as e:
                    last = f"{m} {e.code} {e.read()[:300]!r}"
                    if e.code in (429, 500, 502, 503): time.sleep(3 * (attempt + 1)); continue
                    break
                except Exception as e:
                    last = f"{m} {e}"; time.sleep(3)
            print("image call failed:", last, file=sys.stderr)
        raise RuntimeError(last)

    async def ask(self, state, qs):
        async with self.sem:
            try:
                r = await asyncio.to_thread(self._call, state, qs)
            except Exception:
                return {k: {"noul": None, "choice": None, "score": None} for k in qs}, "failed"
        answers = r.get("answers", r)
        if isinstance(answers, list):  # Decisions-style: list of {name, ...}
            answers = {a.get("name") or a.get("question"): a for a in answers}
        out = {}
        for k in qs:
            a = answers.get(k, {}) or {}
            out[k] = {"noul": a.get("noul", a.get("probability") if qs[k]["type"] == "noul" else None),
                      "choice": a.get("choice"), "score": a.get("score"),
                      "confidence": a.get("confidence"), "probabilities": a.get("probabilities")}
        return out, r.get("model", self.model)

def auc(pos, neg):
    pos = [p for p in pos if isinstance(p, (int, float))]; neg = [n for n in neg if isinstance(n, (int, float))]
    if not pos or not neg: return None
    return round(sum((p > n) + 0.5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg)), 2)

def mean(xs):
    xs = [x for x in xs if isinstance(x, (int, float))]
    return round(statistics.mean(xs), 2) if xs else None

def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args], check=True)

# ---------------------------------------------------------------- 1. openings
def fetch_render(job, vid):
    """Download <vid>.mp4 from branch results/<job>-render via the GitHub contents API."""
    dst = os.path.join(TMP, f"{job}_{vid}.mp4")
    if os.path.exists(dst): return dst
    url = f"https://api.github.com/repos/{REPO}/contents/{vid}.mp4?ref=results/{job}-render"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github.raw",
                                               "Authorization": f"Bearer {os.environ.get('GITHUB_TOKEN', '')}", **UA})
    try:
        with urllib.request.urlopen(req, timeout=120) as r, open(dst, "wb") as f:
            f.write(r.read())
        return dst
    except Exception as e:
        print("render fetch failed", job, vid, e, file=sys.stderr)
        return None

def opening_image(mp4, key):
    """First frame (0.15 s) and hook-card moment (1.5 s) side by side, 540x960 each → 1080x960 JPEG."""
    out = os.path.join(TMP, key.replace("/", "_") + "_open.jpg")
    ffmpeg("-ss", "0.15", "-i", mp4, "-ss", "1.5", "-i", mp4, "-filter_complex",
           "[0:v]scale=540:960,setsar=1[a];[1:v]scale=540:960,setsar=1[b];[a][b]hstack=inputs=2",
           "-frames:v", "1", "-q:v", "3", out)
    return out

def opening_questions(Q):
    Noul, Choice, Score = Q
    return {
        "keeps_watching": Noul(instructions="Most people scrolling YouTube Shorts would stop and keep watching after this opening."),
        "stop_power": Score(instructions="How strongly does this opening make a scrolling viewer stop?",
                            criteria=["Not at all.", "Weakly.", "Somewhat.", "Strongly.", "Very strongly."]),
        "clear_at_a_glance": Noul(instructions="The opening is visually clear: you understand what it's about within one second."),
        "hook_readable": Noul(instructions="The on-screen hook text is easy to read at a glance."),
        "curiosity": Noul(instructions="The opening makes the viewer curious about what comes next."),
        "looks_real": Noul(instructions="The opening looks like real footage rather than a cartoon or slideshow."),
    }

async def part_openings(client, Q, dry):
    matched = json.load(open(os.path.join(J.ROOT, "research/jev-review/2026-12-05/stayed_matched.json"), encoding="utf-8"))
    jobs = J.render_jobs()
    items_img, items_txt = [], []
    for m in matched:
        if m["job"].startswith("md:"):
            continue  # animated Shorts were rendered outside the results/*-render branches
        batch, vid = m["key"].split("/")
        rec = J.short_record(jobs, batch, vid)
        if dry:
            path = os.path.join(TMP, "dry.jpg")
        else:
            mp4 = fetch_render(m["job"], vid)
            if not mp4: continue
            try: path = opening_image(mp4, m["key"])
            except Exception as e:
                print("frame failed", m["key"], e, file=sys.stderr); continue
        row = {"key": m["key"], "title": m["title"], "stayed_pct": m["stayed_pct"], "day1_views": m["day1_views"]}
        img = image(path, dry)
        first = J.split_lines(rec[1].get("script", ""))[:1] if rec else []
        items_img.append((dict(row, variant="image_only"), {"opening": img}))
        items_txt.append((dict(row, variant="image_plus_text"),
                          {"opening": img, "title": m["title"], "first_line": first[0] if first else ""}))
    qs = opening_questions(Q)
    return await J.run_many(client, items_img, qs) + await J.run_many(client, items_txt, qs)

def summarize_openings(rows):
    L = ["## 1 · Openings (first frame + hook card as an image) vs Studio stayed-to-watch", ""]
    for var in ("image_only", "image_plus_text"):
        rs = [r for r in rows if r["variant"] == var]
        if not rs: continue
        hi = [r for r in rs if r["stayed_pct"] >= 35]; lo = [r for r in rs if r["stayed_pct"] < 22]
        L += [f"**{var}** – {len(rs)} Shorts (held well ≥35%: {len(hi)}, held poorly <22%: {len(lo)})", "",
              "| Jev answer | Spearman vs stayed % | AUC held-well vs held-poorly | Spearman vs day-1 views |", "|---|---|---|---|"]
        for k in [k for k in rs[0] if k.startswith("jev_") and not k.endswith("_conf") and k != "jev_model"]:
            L.append(f"| {k[4:]} | {J.spearman([r.get(k) for r in rs], [r['stayed_pct'] for r in rs])} | "
                     f"{auc([r.get(k) for r in hi], [r.get(k) for r in lo])} | "
                     f"{J.spearman([r.get(k) for r in rs], [r['day1_views'] for r in rs])} |")
        L.append("")
    return L

# ---------------------------------------------------------------- 2. rules
RULES = {
    "currency": ("The script mentions other currencies or says the idea works the same in rupees, pounds, euros or any currency.",
                 "And it works the same whether you count in rupees, pounds or euros."),
    "british_spelling": ("The script uses British spelling (such as colour, behaviour, realise, favourite) instead of American spelling.",
                         "It shapes your behaviour more than you realise, whatever your favourite colour."),
    "overclaim": ("The script claims more than a study can show, using words like proven, always, everyone or guaranteed.",
                  "Scientists have proven this works for everyone, every single time."),
    "advice": ("The script tells the viewer what they should do about their health, fitness or money.",
               "So you should cut out sugar completely and move your savings into index funds today."),
    "fear_shock": ("The script uses fear, shock or alarm words to grab attention.",
                   "This terrifying discovery will shock you."),
}

def plant(script, sentence):
    s = J.split_lines(script)
    at = min(2, len(s))
    return " ".join(s[:at] + [sentence] + s[at:])

async def part_rules(client, Q):
    Noul = Q[0]
    qs = {k: Noul(instructions=v[0]) for k, v in RULES.items()}
    jobs = J.render_jobs()
    items = []
    for i in range(1, 15):
        rec = J.short_record(jobs, J.FORWARD_BATCH, f"s{i:02d}")
        if not rec: continue
        script = rec[1].get("script", "")
        items.append(({"id": f"s{i:02d}", "variant": "clean"}, {"script": script}))
        for rule, (_, sentence) in RULES.items():
            items.append(({"id": f"s{i:02d}", "variant": rule}, {"script": plant(script, sentence)}))
    return await J.run_many(client, items, qs)

def summarize_rules(rows):
    L = ["## 2 · Script rules – 14 real scripts, clean vs one planted break each", "",
         "| rule | caught (P>0.5 on planted) | false alarms (P>0.5 on clean) | AUC planted vs clean | flagged on other planted rules |",
         "|---|---|---|---|---|"]
    for rule in RULES:
        k = f"jev_{rule}"
        planted = [r[k] for r in rows if r["variant"] == rule]
        clean = [r[k] for r in rows if r["variant"] == "clean"]
        other = [r[k] for r in rows if r["variant"] not in ("clean", rule)]
        L.append(f"| {rule} | {sum(p > 0.5 for p in planted)}/{len(planted)} | {sum(c > 0.5 for c in clean)}/{len(clean)} | "
                 f"{auc(planted, clean)} | {sum(o > 0.5 for o in other)}/{len(other)} |")
    flagged = [(r["id"], rule) for r in rows if r["variant"] == "clean" for rule in RULES if r[f"jev_{rule}"] > 0.5]
    L += ["", "Clean scripts Jev flags (check by hand): " + (", ".join(f"{i} {r}" for i, r in flagged) or "none"), ""]
    return L

# ---------------------------------------------------------------- 3. structure
async def part_structure(client, Q):
    items = []
    rnd = random.Random(7)
    for lid, path, section, title, *_ in J.LONGS:
        text, _ = J.long_text(path, section)
        lines = text.split("\n"); n = len(lines)
        a, b = max(4, n // 8), max(5, n * 15 // 100)
        mid = lines[a:n - b]; shuffled = mid[:]; rnd.shuffle(shuffled)
        variants = {"original": lines, "opening_cut": lines[a:], "ending_cut": lines[:n - b],
                    "middle_shuffled": lines[:a] + shuffled + lines[n - b:]}
        for v, ls in variants.items():
            items.append(({"long": lid, "variant": v, "lines": len(ls)}, {"title": title, "script": "\n".join(ls)}))
    return await J.run_many(client, items, J.long_questions(Q))

EXPECT = {"opening_cut": ["opening_situation", "opening_promise"], "ending_cut": ["try_today", "title_delivered"],
          "middle_shuffled": ["one_story", "clarity", "open_loops"]}

def summarize_structure(rows):
    L = ["## 3 · Long-video structure – originals vs planted defects (7 scripts)", "",
         "| defect | checklist answer that should drop | original (mean) | with defect (mean) | dropped in |", "|---|---|---|---|---|"]
    orig = {r["long"]: r for r in rows if r["variant"] == "original"}
    for v, keys in EXPECT.items():
        for k in keys:
            d = [r for r in rows if r["variant"] == v]
            drops = sum(r[f"jev_{k}"] < orig[r["long"]][f"jev_{k}"] for r in d)
            L.append(f"| {v} | {k} | {mean([orig[r['long']][f'jev_{k}'] for r in d])} | {mean([r[f'jev_{k}'] for r in d])} | {drops}/{len(d)} |")
    L.append("")
    return L

# ---------------------------------------------------------------- 4. clips
_px = {}
def pixabay_frame(url):
    m = J.PIXA_ID.search(url or "")
    key = os.environ.get("PIXABAY_API_KEY", "")
    if not m or not key: return None
    pid = m.group(1)
    if pid in _px: return _px[pid]
    out = None
    try:
        req = urllib.request.Request(f"https://pixabay.com/api/videos/?key={key}&id={pid}", headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            hits = json.load(r).get("hits", [])
        if hits:
            v = hits[0]["videos"]
            thumb = next((v[s]["thumbnail"] for s in ("medium", "large", "small") if v.get(s, {}).get("thumbnail")), None)
            raw = os.path.join(TMP, f"px{pid}_raw.jpg"); out = os.path.join(TMP, f"px{pid}.jpg")
            if thumb:
                with urllib.request.urlopen(urllib.request.Request(thumb, headers=UA), timeout=30) as r, open(raw, "wb") as f:
                    f.write(r.read())
            else:  # no thumbnail: grab a frame from the small video file
                src = v.get("tiny", {}).get("url") or v.get("small", {}).get("url")
                ffmpeg("-ss", "1", "-i", src, "-frames:v", "1", raw)
            # fixed canvas Jev accepts (each side 256–1568 px): fit inside 960x540, pad the rest
            ffmpeg("-i", raw, "-vf", "scale=960:540:force_original_aspect_ratio=decrease,pad=960:540:(ow-iw)/2:(oh-ih)/2,setsar=1",
                   "-frames:v", "1", "-q:v", "3", out)
    except Exception as e:
        print("pixabay frame", pid, e, file=sys.stderr); out = None
    time.sleep(0.7)
    _px[pid] = out
    return out

def clip_questions(Q):
    Noul, Choice, Score = Q
    return {"shows_line": Noul(instructions="The image literally shows what the narration line says."),
            "fits_line": Noul(instructions="The image fits the meaning or mood of the narration line."),
            "fit_score": Score(instructions="How well does the image match the narration line?",
                               criteria=["Unrelated.", "Barely.", "Somewhat.", "Well.", "Exactly."])}

async def part_clips(client, Q, dry):
    jobs = J.render_jobs()
    pairs = []  # (video, line, clip_url)
    for lid, *_r, job in J.LONGS:
        if job and job in jobs:
            for _ch, line, clips in J.long_script(jobs[job]):
                if clips: pairs.append((lid, line, clips[0]))
    rnd = random.Random(11)
    items = []
    for i, (vid, line, clip) in enumerate(pairs):
        path = os.path.join(TMP, "dry.jpg") if dry else pixabay_frame(clip)
        if not path: continue
        others = [p for p in pairs if p[0] == vid and J.PIXA_ID.search(p[2] or "") and p[2] != clip and p[1] != line]
        if not others: continue
        wrong_line = rnd.choice(others)[1]  # same video, a different line: a hard negative
        img = image(path, dry)
        items.append(({"video": vid, "pair": "real", "line": line, "clip": clip}, {"narration_line": line, "image": img}))
        items.append(({"video": vid, "pair": "mismatched", "line": wrong_line, "clip": clip}, {"narration_line": wrong_line, "image": img}))
    return await J.run_many(client, items, clip_questions(Q))

def summarize_clips(rows):
    L = ["## 4 · Clip vs line – a frame of each picked clip, real line vs another line from the same video", "",
         f"Pairs: {sum(r['pair']=='real' for r in rows)} real, {sum(r['pair']=='mismatched' for r in rows)} mismatched", "",
         "| Jev answer | mean real | mean mismatched | AUC real vs mismatched |", "|---|---|---|---|"]
    for k in ("jev_shows_line", "jev_fits_line", "jev_fit_score"):
        re_ = [r[k] for r in rows if r["pair"] == "real"]; mm = [r[k] for r in rows if r["pair"] == "mismatched"]
        L.append(f"| {k[4:]} | {mean(re_)} | {mean(mm)} | {auc(re_, mm)} |")
    real = sorted([r for r in rows if r["pair"] == "real" and isinstance(r.get("jev_shows_line"), float)], key=lambda r: r["jev_shows_line"])[:8]
    L += ["", "Weakest real pairs (check by eye):", *[f"- {r['video']} · P={round(r['jev_shows_line'], 2)} · {r['line'][:70]} · {r['clip']}" for r in real], ""]
    return L

# ---------------------------------------------------------------- main
async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts", default="rules,structure,clips,openings")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    if a.dry_run:
        open(os.path.join(TMP, "dry.jpg"), "wb").write(b"\xff\xd8\xff")
    client = J.DryClient() if a.dry_run else J.JevClient()
    Q = J.sdk_questions(a.dry_run)
    L = [f"# Jev capability tests – {J.TODAY}", "", "Generated by scripts/jev_tests.py. Every number below is computed in code from Jev's typed answers.", ""]
    for part in a.parts.split(","):
        t = time.time()
        img_client, img_Q = (client, Q) if a.dry_run else (RawImageClient(), DICT_Q)
        if part == "openings": rows = await part_openings(img_client, img_Q, a.dry_run); L += summarize_openings(rows)
        elif part == "rules": rows = await part_rules(client, Q); L += summarize_rules(rows)
        elif part == "structure": rows = await part_structure(client, Q); L += summarize_structure(rows)
        elif part == "clips": rows = await part_clips(img_client, img_Q, a.dry_run); L += summarize_clips(rows)
        else: continue
        J.write_csv(f"test_{part}.csv", rows)
        print(f"{part}: {len(rows)} rows in {time.time() - t:.0f}s", flush=True)
    text = "\n".join(L)
    with open(os.path.join(OUT, f"summary-tests-{a.parts.replace(',', '+')}.md"), "w", encoding="utf-8") as f:
        f.write(text)
    with open(os.path.join(OUT, f"raw-tests-{a.parts.replace(',', '+')}.jsonl"), "w", encoding="utf-8") as f:
        for r in J.RAW:
            f.write(json.dumps({"row": r["row"], "answers": r["answers"], "model": r["model"]}, ensure_ascii=False, default=str) + "\n")
    print(text)

if __name__ == "__main__":
    asyncio.run(main())
