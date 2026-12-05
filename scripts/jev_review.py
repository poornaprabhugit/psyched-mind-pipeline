"""Jev review – one-off, read-only check of The Psyched Mind with TypeSafe's Jev.

Parts (all write to research/jev-review/<date>/):
  backtest  – Jev scores every released Short script (no outcome shown) -> compare with
              our predicted band and the real day-1 band.
  forward   – Jev predicts next week's Shorts (batches/2026-12-05) BEFORE release.
              Committed with a timestamp so nobody can adjust after the views come in.
  clips     – per line: does the picked Pixabay clip (by its tags) literally show the line?
  longs     – structure checklist for every rendered long video (+ code-counted metrics).
  titles    – same title checklist on our long titles and on top long-form channels
              (research/longform-2026-11-19.json): top vs bottom videos per channel.

Jev gives typed answers only (Noul = P(yes), Choice, Score). All counting/maths is done here.
Key: OPENROUTER_API_KEY (OpenRouter) or TYPESAFE_API_KEY (direct). PIXABAY_API_KEY for tags.
  python scripts/jev_review.py [--parts backtest,forward,clips,longs,titles] [--dry-run]
"""
import argparse, asyncio, csv, datetime as dt, glob, json, os, re, statistics, sys, time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = dt.date.today().isoformat()
OUT = os.path.join(ROOT, "research", "jev-review", TODAY)
FORWARD_BATCH = "2026-12-05"
MEDIAN_DAY1 = 50  # memory/predictions.md bands: low <50 · medium 50–200 · high >200

CHANNEL_CONTEXT = ("Small English psychology YouTube Shorts channel (about 12 subscribers). "
                   "Audience: US, India, UK. A typical Short gets about 50 views on day 1; "
                   "the best ones got 700-1,400.")

# ---------------------------------------------------------------- questions
def short_questions(Q):
    Noul, Choice, Score = Q
    return {
        "band": Choice(
            instructions="How many views will this Short get on its first day on this channel?",
            criteria={"low": "Under 50 day-1 views (typical or worse).",
                      "medium": "50 to 200 day-1 views.",
                      "high": "Over 200 day-1 views (a breakout for this channel)."}),
        "beats_median": Noul(instructions="This Short will get more than 50 views on its first day."),
        "hook_strength": Score(
            instructions="How strongly does the first line make a scrolling viewer stop and keep watching?",
            criteria=["Very weak: easy to swipe past.", "Weak.", "Average.", "Strong.",
                      "Very strong: hard not to keep watching."]),
        "action_open": Noul(instructions="The first line asks the viewer to do something right now (guess, try, say, picture)."),
        "everyday_moment": Noul(instructions="The script is about an everyday moment most viewers have personally felt."),
        "number_contrast": Noul(instructions="The script contains a simple, surprising number contrast."),
        "concrete_not_lab": Noul(instructions="The script stays concrete and relatable rather than abstract brain-scan or lab detail."),
        "clear_payoff": Noul(instructions="The script ends with a clear, satisfying payoff."),
    }

def long_questions(Q):
    Noul, Choice, Score = Q
    return {
        "opening_situation": Noul(instructions="The first lines put the viewer in a concrete everyday situation they recognize."),
        "opening_promise": Noul(instructions="The opening tells the viewer what they will understand by the end."),
        "one_story": Noul(instructions="The video follows one connected story rather than a list of separate facts."),
        "tied_to_viewer": Score(
            instructions="How consistently is each study tied back to the viewer's own life?",
            criteria=["Never.", "Rarely.", "About half the time.", "Mostly.", "Every time."]),
        "open_loops": Noul(instructions="The script raises questions early that it answers later, giving reasons to keep watching."),
        "try_today": Noul(instructions="The ending gives one small, concrete action the viewer can try today."),
        "clarity": Score(
            instructions="How easy is this to follow for a busy adult with no psychology background?",
            criteria=["Very hard.", "Hard.", "Okay.", "Easy.", "Very easy."]),
        "title_delivered": Noul(instructions="The script clearly answers the question or promise in the title."),
    }

def title_questions(Q):
    Noul, Choice, Score = Q
    return {
        "search_phrase_first": Noul(instructions="The title starts with words people would type into YouTube search."),
        "concrete_words": Noul(instructions="The title uses concrete everyday words rather than vague or academic ones."),
        "curiosity_gap": Noul(instructions="The title creates a curiosity gap the video promises to close."),
        "fear_shock": Noul(instructions="The title uses fear, shock or alarm words."),
        "you_framing": Noul(instructions="The title speaks to the viewer directly about their own life."),
        "click_appeal": Score(
            instructions="How likely is a curious adult to click this title in their YouTube feed?",
            criteria=["Very unlikely.", "Unlikely.", "Maybe.", "Likely.", "Very likely."]),
    }

def clip_questions(Q):
    Noul, Choice, Score = Q
    return {
        "literal_match": Noul(instructions="A clip with these tags literally shows what the narration line says."),
        "fits_mood": Noul(instructions="A clip with these tags fits the meaning or mood of the line, even if not literal."),
    }

# ---------------------------------------------------------------- data
def load_json(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)

def render_jobs():
    """{job_folder: render.json} sorted so later fix folders override earlier ones."""
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "jobs", "*", "render.json"))):
        try:
            out[os.path.basename(os.path.dirname(f))] = json.load(open(f, encoding="utf-8"))
        except Exception:
            pass
    return out

def short_record(jobs, batch, vid):
    """Latest render entry for a Short id within folders of this batch (fix folders win)."""
    best = None
    for name in sorted(jobs):
        if name != batch and not name.startswith(batch + "-"):
            continue
        if "long" in name:
            continue
        for v in jobs[name].get("videos", []):
            if str(v.get("id", "")).lower() == vid.lower():
                best = (name, v)
    return best

def md_short(batch, vid):
    """Fallback for Shorts with no render.json entry (e.g. animated Q-Shorts): parse scripts.md."""
    for f in glob.glob(os.path.join(ROOT, "batches", batch, "*scripts*.md")):
        txt = open(f, encoding="utf-8").read()
        for blk in re.split(r"\n(?=## )", txt):
            head = blk.split("\n", 1)[0]
            if not re.match(rf"## {re.escape(vid)}\b", head, re.I):
                continue
            get = lambda k: (re.search(rf"\*\*{k}[^*]*:\*\*\s*(.+)", blk) or [None, ""])[1].strip()
            m = re.search(r"\*\*Script[^*]*:\*\*\s*\n?(.+?)(?:\n\n|\n\*\*|\n\|)", blk, re.S)
            script = m.group(1).strip() if m else ""
            if script:
                return ("md:" + os.path.relpath(f, ROOT), {"id": vid, "subject": get("Title"),
                        "hook_text": get("Hook card"), "script": script, "clips": []})
    return None

# Long videos: script file, section that holds the narration, live title (channel-status doc)
LONGS = [
    ("long04", "batches/2026-11-28-long/script.md", None, "8 Ways Your Brain Tricks You Into Wasting Money", "7HuBvQUJOg0", None),
    ("long05", "batches/2026-12-01-long/script-tue01.md", "FINAL NARRATION", "What Dopamine Really Does (It's Not Pleasure)", "rOEvsvAUwVU", None),
    ("long06", "batches/2026-12-01-long/script-thu03.md", "FINAL NARRATION", "How Long It Really Takes to Build a Habit (Not 21 Days)", "pJdT54vPlMg", None),
    ("long07", "batches/2026-12-04-long/script-sat05.md", "4 · Script", "Why You Can't Stop Scrolling (Dopamine vs Habit)", "", "2026-12-04-long07"),
    ("long08", "batches/2026-12-05-long/script-tue08.md", "4 · Script", "Why You Speed Up When You're Almost Done (Dopamine)", "", "2026-12-05-long08r"),
    ("long09", "batches/2026-12-05-long/script-thu10.md", "4 · Script", "How to Break a Bad Habit (It's Not Willpower)", "", "2026-12-05-long09r"),
    ("long10", "batches/2026-12-05-long/script-sat12.md", "4 · Script", "Why Songs Get Stuck in Your Head (and Words Sound Weird)", "", None),
]

def long_text(path, section):
    txt = open(os.path.join(ROOT, path), encoding="utf-8").read()
    if section:
        i = txt.find(section)
        if i >= 0:
            txt = txt[txt.find("\n", i):]
            if section != "FINAL NARRATION":
                j = re.search(r"\n## \d", txt)
                txt = txt[: j.start()] if j else txt
    else:  # long04: everything from the cold open on
        i = txt.find("## 0")
        txt = txt[i:] if i >= 0 else txt
    rehooks = len(re.findall(r"RE-HOOK", txt))
    lines = txt.splitlines()
    if any(re.match(r"\*\*L\d+\*\*", l.strip()) for l in lines):      # long 07+: **L12** `1:05` narration
        lines = [re.sub(r"^\*\*L\d+\*\*\s*(`[^`]*`)?\s*", "", l.strip()) for l in lines if re.match(r"\*\*L\d+\*\*", l.strip())]
    elif sum(l.lstrip().startswith(">") for l in lines) > 5:            # long 04: > **VO:** narration
        lines = [re.sub(r"^>\s*(\*\*VO:\*\*)?\s*", "", l.strip()) for l in lines if l.lstrip().startswith(">")]
    out = []
    for ln in lines:
        s = ln.strip()
        if not s or s.startswith(("|", "---", "#", "Legend", "*Animation")) or "🔎" in s or "🟨" in s:
            continue
        s = re.sub(r"\[[^\]]*\]", "", s)           # stage marks [RE-HOOK …] [TRY TODAY] [card …]
        s = re.sub(r"[*_`>#]+", "", s).strip()
        s = re.sub(r"^ch\d+\s+", "", s)               # long 05 chapter tags
        if s and not re.match(r"^(On screen|Visual|Clip|Card|Shot|Image|B-roll)\b", s, re.I):
            out.append(s)
    return "\n".join(out), rehooks

def first_int(s):
    m = re.search(r"\d[\d,]*", s or "")
    return int(m.group(0).replace(",", "")) if m else None

def band(v):
    if v is None: return ""
    return "low" if v < 50 else ("medium" if v <= 200 else "high")

def outcomes():
    """youtube_id -> latest total views + avg view % from memory/stats/latest.json."""
    d = load_json("memory/stats/latest.json")
    pv = {r["video"]: r for r in d.get("per_video", [])}
    out = {}
    for v in d.get("videos", []):
        r = pv.get(v["id"], {})
        out[v["id"]] = {"views_now": int(v["statistics"].get("viewCount", 0)),
                        "avg_view_pct": r.get("averageViewPercentage", ""),
                        "title": v.get("title", ""), "published": v.get("published", "")}
    return out

def split_lines(script):
    return [s.strip() for s in re.split(r"(?<=[.!?…:])\s+", script or "") if s.strip()]

PIXA_ID = re.compile(r"/video/\d{4}/\d{2}/\d{2}/(\d+)[-_]")
_tag_cache = {}
def pixabay_tags(url):
    m = PIXA_ID.search(url or "")
    key = os.environ.get("PIXABAY_API_KEY", "")
    if not m or not key:
        return None
    pid = m.group(1)
    if pid in _tag_cache:
        return _tag_cache[pid]
    tags = None
    try:
        req = urllib.request.Request(f"https://pixabay.com/api/videos/?key={key}&id={pid}",
                                     headers={"User-Agent": "Mozilla/5.0 (psyched-mind-pipeline jev-review)"})
        with urllib.request.urlopen(req, timeout=20) as r:
            hits = json.load(r).get("hits", [])
            tags = hits[0]["tags"] if hits else None
    except Exception as e:
        print("pixabay", pid, e, file=sys.stderr)
    _tag_cache[pid] = tags
    time.sleep(0.7)  # Pixabay: 100 requests / 60 s
    return tags

# ---------------------------------------------------------------- Jev client
class DryClient:
    """Records requests; answers 0.5 / middle. Used for --dry-run and tests."""
    model = "dry-run"
    def __init__(self): self.calls = []
    async def ask(self, state, qs):
        self.calls.append({"state": state, "questions": list(qs)})
        return {k: {"noul": 0.5, "choice": "medium", "score": 2.0} for k in qs}, "dry-run"

class JevClient:
    MODELS = [os.environ.get("JEV_MODEL") or "jev-latest", "~typesafe/jev-latest", "typesafe/jev-1.13", "jev-1.13"]
    def __init__(self):
        from typesafe_sdk import AsyncTypeSafeClient
        kw = {}
        if os.environ.get("OPENROUTER_API_KEY"):
            kw = {"api_key": os.environ["OPENROUTER_API_KEY"], "base_url": "https://openrouter.ai/api"}
        elif not os.environ.get("TYPESAFE_API_KEY"):
            sys.exit("No OPENROUTER_API_KEY or TYPESAFE_API_KEY secret")
        if os.environ.get("JEV_IMAGES"):  # TypeSafe marks image input as an opt-in "danger zone" feature
            kw["headers"] = {"TypeSafe-Danger-Zone-Images": "true"}
        self._make = lambda m: AsyncTypeSafeClient(model=m, **kw)
        self.client, self.model = None, None
        self.sem = asyncio.Semaphore(6)

    async def _connect(self, state, qs):
        last = None
        for m in dict.fromkeys(self.MODELS):
            c = self._make(m)
            try:
                r = await c.system_one(state=state, questions=qs)
                self.client, self.model = c, m
                print("Jev model id that works:", m, "-> answered by", getattr(r, "model", "?"))
                return r
            except Exception as e:
                last = e
                print("model", m, "failed:", type(e).__name__, str(e)[:200], file=sys.stderr)
        raise SystemExit(f"Jev not reachable with any model id: {last}")

    async def ask(self, state, qs):
        async with self.sem:
            for attempt in range(4):
                try:
                    r = (await self._connect(state, qs) if self.client is None
                         else await self.client.system_one(state=state, questions=qs))
                    break
                except SystemExit:
                    raise
                except Exception as e:
                    if attempt == 3: raise
                    print("retry", type(e).__name__, str(e)[:150], file=sys.stderr)
                    await asyncio.sleep(3 * (attempt + 1))
        ans = {}
        for k in qs:
            a = r.answers[k]
            ans[k] = {"noul": getattr(a, "noul", None), "choice": getattr(a, "choice", None),
                      "score": getattr(a, "score", None),
                      "confidence": getattr(a, "confidence", None),
                      "probabilities": _plain(getattr(a, "probabilities", None))}
        return ans, getattr(r, "model", self.model)

def _plain(x):
    if x is None: return None
    if hasattr(x, "model_dump"): return x.model_dump()
    try: return {str(k): v for k, v in dict(x).items()}
    except Exception: return str(x)

def sdk_questions(dry):
    if dry:
        mk = lambda **kw: kw
        return mk, mk, mk
    from typesafe_sdk import Noul, Choice, Score
    return Noul, Choice, Score

# ---------------------------------------------------------------- parts
RAW = []
async def run_many(client, items, qs):
    """items: list of (row_dict, state). Returns rows with Jev answers flattened in."""
    async def one(row, state):
        ans, model = await client.ask(state, qs)
        RAW.append({"row": row, "state": state.get("this_short", state) if isinstance(state, dict) and "past_shorts" in state else state,
                    "answers": ans, "model": model})
        for k, a in ans.items():
            row[f"jev_{k}"] = a["noul"] if a["noul"] is not None else (a["choice"] if a["choice"] is not None else a["score"])
            if a.get("confidence") is not None: row[f"jev_{k}_conf"] = a["confidence"]
        row["jev_model"] = model
        return row
    return await asyncio.gather(*(one(r, s) for r, s in items))

def short_state(v):
    return {"channel": CHANNEL_CONTEXT, "title": v.get("subject", ""),
            "on_screen_hook": v.get("hook_text", ""), "script": v.get("script", "")}

def predictions_rows():
    with open(os.path.join(ROOT, "memory/predictions.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

async def part_backtest(client, Q, jobs, outs):
    items = []
    for p in predictions_rows():
        yid = (p.get("youtube_id") or "").strip()
        if not re.fullmatch(r"[\w-]{11}", yid):
            continue
        rec = short_record(jobs, p["batch"], p["id"]) or md_short(p["batch"], p["id"])
        if not rec:
            print("no script found for", p["batch"], p["id"], file=sys.stderr); continue
        d1 = first_int(p.get("day1_views"))
        o = outs.get(yid, {})
        row = {"batch": p["batch"], "id": p["id"], "youtube_id": yid, "title": rec[1].get("subject", ""),
               "our_band": (p.get("predicted") or "").strip(),
               "day1_views": d1 if d1 is not None else "",
               "actual_band": (p.get("actual_band") or "").strip() or band(d1),
               "views_now": o.get("views_now", ""), "avg_view_pct": o.get("avg_view_pct", ""),
               "job": rec[0]}
        items.append((row, short_state(rec[1])))
    return await run_many(client, items, short_questions(Q))

async def part_forward(client, Q, jobs):
    preds = {(p["batch"], p["id"].lower()): p for p in predictions_rows()}
    items = []
    for i in range(1, 15):
        vid = f"s{i:02d}"
        rec = short_record(jobs, FORWARD_BATCH, vid)
        if not rec: continue
        p = preds.get((FORWARD_BATCH, vid), {})
        our = (p.get("predicted") or "").strip()
        if our not in ("low", "medium", "high"): our = ""
        items.append(({"batch": FORWARD_BATCH, "id": vid, "title": rec[1].get("subject", ""),
                       "our_band": our, "job": rec[0], "locked_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")},
                      short_state(rec[1])))
    return await run_many(client, items, short_questions(Q))  # long 08-10: see part_longs (status "upcoming")

def long_jobs(jobs):
    best = {}
    for name in sorted(jobs):
        lg = jobs[name].get("long")
        if isinstance(lg, dict) and lg.get("id"):
            best[lg["id"]] = name
    return best

def long_script(job):
    lines = []
    for seg in job.get("videos", []):
        for ln in seg.get("lines", []):
            if ln.get("text"): lines.append((seg.get("chapter") or seg.get("subject", ""), ln["text"], ln.get("clips", [])))
    return lines


async def part_longs(client, Q, jobs, outs):
    items = []
    for lid, path, section, title, yid, _job in LONGS:
        if not os.path.exists(os.path.join(ROOT, path)):
            continue
        text, rehooks = long_text(path, section)
        words = len(text.split())
        o = outs.get(yid, {})
        row = {"long": lid, "title": title, "script_file": path, "words": words,
               "est_minutes": round(words / 150, 1), "rehook_marks": rehooks,
               "status": "upcoming" if lid in ("long08", "long09", "long10") else "released",
               "views_now": o.get("views_now", ""), "avg_view_pct": o.get("avg_view_pct", "")}
        items.append((row, {"title": title, "script": text}))
    return await run_many(client, items, long_questions(Q))

async def part_clips(client, Q, jobs, only_released=False):
    items = []
    # Shorts: the clip list doesn't line up 1:1 with sentences (fast-open adds clips),
    # so each clip is judged against the whole script.
    for p in predictions_rows():
        yid = (p.get("youtube_id") or "").strip()
        if only_released and not re.fullmatch(r"[\w-]{11}", yid): continue
        if p["batch"] < "2026-11-28":  # real-look stock clip picking per line started with these batches
            continue
        rec = short_record(jobs, p["batch"], p["id"])
        if not rec: continue
        for i, c in enumerate(rec[1].get("clips", []), 1):
            tags = pixabay_tags(c)
            if tags:
                items.append(({"video": f"{p['batch']}/{p['id']}", "line_no": i, "line": "(whole script)", "clip": c, "tags": tags},
                              {"narration_line": rec[1].get("script", ""), "clip_tags": tags}))
    for lid, *_rest, job in LONGS:
        if not job or job not in jobs: continue
        for i, (_, s, clips) in enumerate(long_script(jobs[job]), 1):
            for c in clips[:2]:
                tags = pixabay_tags(c)
                if tags:
                    items.append(({"video": lid, "line_no": i, "line": s, "clip": c, "tags": tags},
                                  {"narration_line": s, "clip_tags": tags}))
    return await run_many(client, items, clip_questions(Q))

async def part_titles(client, Q, jobs):
    items = []
    for lid, _p, _s, t, _y, _j in LONGS:
        items.append(({"group": "ours", "channel": "ThePsychedMindHQ", "title": t, "views": "", "rank": lid}, {"title": t}))
    lf = load_json("research/longform-2026-11-19.json")
    for ch in lf.get("channels", []):
        ups = [u for u in ch.get("uploads", []) if (u.get("dur") or 0) >= 180 and u.get("lang", "en") in ("en", None)]
        if len(ups) < 8: continue
        ups.sort(key=lambda u: u.get("views") or 0, reverse=True)
        for grp, sel in (("top", ups[:5]), ("bottom", ups[-5:])):
            for u in sel:
                items.append(({"group": grp, "channel": ch.get("title", ""), "title": u["title"],
                               "views": u.get("views"), "rank": grp}, {"title": u["title"]}))
    return await run_many(client, items, title_questions(Q))

# ---------------------------------------------------------------- summary
def write_csv(name, rows):
    if not rows: return
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)

def spearman(xs, ys):
    pairs = [(x, y) for x, y in zip(xs, ys) if isinstance(x, (int, float)) and isinstance(y, (int, float))]
    if len(pairs) < 5: return None
    def ranks(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
            for k in range(i, j + 1): r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    a, b = ranks([p[0] for p in pairs]), ranks([p[1] for p in pairs])
    ma, mb = statistics.mean(a), statistics.mean(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
    return round(num / den, 2) if den else None

# ---------------------------------------------------------------- context test (leave-one-out)
def ctx_questions(Q):
    Noul, Choice, Score = Q
    return {
        "ctx_band": Choice(
            instructions=("Compare this_short with past_shorts and their real day-1 views. "
                          "Which group will this_short most likely land in?"),
            criteria={"flop": "Like the past flops: under 50 day-1 views.",
                      "typical": "Like the typical ones: 50 to 200 day-1 views.",
                      "breakout": "Like the past breakouts: over 200 day-1 views."}),
        "like_breakouts": Noul(instructions="this_short is more similar to the past breakouts than to the past flops."),
        "similarity": Score(
            instructions="How closely does this_short match what the past breakouts have in common?",
            criteria=["Not at all.", "A little.", "Somewhat.", "Closely.", "Very closely."]),
    }

def label(v):
    return "flop" if v < 50 else ("typical" if v <= 200 else "breakout")

def short_card(v, day1=None):
    c = {"title": v.get("subject", ""), "on_screen_hook": v.get("hook_text", ""), "script": v.get("script", "")}
    if day1 is not None:
        c["day1_views"] = day1; c["result"] = label(day1)
    return c

def reference_set(jobs):
    refs = []
    for p in predictions_rows():
        yid = (p.get("youtube_id") or "").strip()
        d1 = first_int(p.get("day1_views"))
        if not re.fullmatch(r"[\w-]{11}", yid) or d1 is None:
            continue
        rec = short_record(jobs, p["batch"], p["id"]) or md_short(p["batch"], p["id"])
        if rec:
            refs.append({"key": f"{p['batch']}/{p['id']}", "batch": p["batch"], "id": p["id"], "title": rec[1].get("subject", ""),
                         "our_band": (p.get("predicted") or "").strip(), "day1": d1, "card": short_card(rec[1], d1),
                         "plain": short_card(rec[1])})
    return refs

def ctx_state(refs, this_card, exclude_key=None):
    past = [r["card"] for r in refs if r["key"] != exclude_key]
    past.sort(key=lambda c: -c["day1_views"])
    return {"channel": CHANNEL_CONTEXT, "how_to_read": ("past_shorts are this channel's earlier Shorts with their real "
            "day-1 views (breakout > 200, typical 50-200, flop < 50). Judge this_short against them."),
            "past_shorts": past, "this_short": this_card}

async def part_backtest_ctx(client, Q, jobs):
    refs = reference_set(jobs)
    items = [({"batch": r["batch"], "id": r["id"], "title": r["title"], "our_band": r["our_band"],
               "day1_views": r["day1"], "actual_band": band(r["day1"]), "n_examples": len(refs) - 1},
              ctx_state(refs, r["plain"], exclude_key=r["key"])) for r in refs]
    rows = await run_many(client, items, ctx_questions(Q))
    for r in rows:  # map to low/medium/high for comparison with our bands
        r["jev_ctx_band_lmh"] = {"flop": "low", "typical": "medium", "breakout": "high"}.get(r.get("jev_ctx_band"), "")
    return rows

async def part_forward_ctx(client, Q, jobs):
    refs = reference_set(jobs)
    items = []
    for i in range(1, 15):
        vid = f"s{i:02d}"
        rec = short_record(jobs, FORWARD_BATCH, vid)
        if rec:
            items.append(({"batch": FORWARD_BATCH, "id": vid, "title": rec[1].get("subject", ""), "n_examples": len(refs),
                           "locked_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")},
                          ctx_state(refs, short_card(rec[1]))))
    rows = await run_many(client, items, ctx_questions(Q))
    for r in rows:
        r["jev_ctx_band_lmh"] = {"flop": "low", "typical": "medium", "breakout": "high"}.get(r.get("jev_ctx_band"), "")
    return rows

def auc(pos, neg):
    if not pos or not neg: return None
    s = sum((p > n) + 0.5 * (p == n) for p in pos for n in neg)
    return round(s / (len(pos) * len(neg)), 2)

def summarize_ctx(res, base_rows):
    L = []
    bt = res.get("backtest_ctx") or []
    if bt:
        hit = lambda k: sum(r.get(k) == r["actual_band"] for r in bt)
        ours = [r for r in bt if r["our_band"] in ("low", "medium", "high")]
        pos = [r for r in bt if r["actual_band"] == "high"]; neg = [r for r in bt if r["actual_band"] == "low"]
        L += ["## Context test – leave-one-out backtest (Jev sees all other Shorts with their real day-1 views)",
              f"- Shorts: {len(bt)} (breakouts {len(pos)}, typical {sum(r['actual_band']=='medium' for r in bt)}, flops {len(neg)})",
              f"- Band hit rate: Jev with context {hit('jev_ctx_band_lmh')}/{len(bt)} · ours {sum(r['our_band']==r['actual_band'] for r in ours)}/{len(ours)} (chance ≈ 1/3)",
              f"- Jev band calls: " + ", ".join(f"{k} {sum(r.get('jev_ctx_band')==k for r in bt)}" for k in ("flop", "typical", "breakout")),
              f"- 'breakout' calls that were breakouts: {sum(r.get('jev_ctx_band')=='breakout' and r['actual_band']=='high' for r in bt)}/{sum(r.get('jev_ctx_band')=='breakout' for r in bt)}",
              f"- Spearman(P like breakouts, day-1 views) = {spearman([r.get('jev_like_breakouts') for r in bt], [r['day1_views'] for r in bt])}"
              f" · Spearman(similarity, day-1) = {spearman([r.get('jev_similarity') for r in bt], [r['day1_views'] for r in bt])}",
              f"- AUC breakouts vs flops (0.5 = coin flip, 1 = perfect): P like breakouts {auc([r['jev_like_breakouts'] for r in pos], [r['jev_like_breakouts'] for r in neg])}"
              f" · similarity {auc([r['jev_similarity'] for r in pos], [r['jev_similarity'] for r in neg])}"]
        if base_rows:
            b = {(r['batch'], r['id']): r for r in base_rows}
            bp = [float(b[(r['batch'], r['id'])]['jev_beats_median']) for r in pos if (r['batch'], r['id']) in b]
            bn = [float(b[(r['batch'], r['id'])]['jev_beats_median']) for r in neg if (r['batch'], r['id']) in b]
            L.append(f"- Same AUC for tonight's no-context run (P > 50 views): {auc(bp, bn)}")
        L.append("")
    fw = res.get("forward_ctx") or []
    if fw:
        L += ["## Context test – forward 7–13 Dec (locked before release)", "| id | title | Jev band | P like breakouts | similarity |", "|---|---|---|---|---|"]
        for r in sorted(fw, key=lambda r: -(r.get("jev_like_breakouts") or 0)):
            L.append(f"| {r['id']} | {r['title']} | {r.get('jev_ctx_band')} | {round(r.get('jev_like_breakouts') or 0, 2)} | {round(r.get('jev_similarity') or 0, 2)} |")
        L.append("")
    return "\n".join(L)

def summarize(res):
    L = [f"# Jev review – {TODAY}", "", "Generated by scripts/jev_review.py. Numbers computed in code; Jev only answered typed questions.", ""]
    bt = res.get("backtest") or []
    scored = [r for r in bt if r["actual_band"] in ("low", "medium", "high")]
    if scored:
        ours = [r for r in scored if r["our_band"] in ("low", "medium", "high")]
        hit = lambda rs, k: sum(r[k] == r["actual_band"] for r in rs)
        L += ["## Backtest – released Shorts", f"- Shorts with a known day-1 band: {len(scored)}",
              f"- Our hit rate: {hit(ours, 'our_band')}/{len(ours)} · Jev hit rate: {hit(scored, 'jev_band')}/{len(scored)} (chance ≈ 1/3)",
              f"- 'high' calls: ours {sum(r['our_band']=='high' and r['actual_band']=='high' for r in ours)}/{sum(r['our_band']=='high' for r in ours)} · "
              f"Jev {sum(r['jev_band']=='high' and r['actual_band']=='high' for r in scored)}/{sum(r['jev_band']=='high' for r in scored)}"]
        d1 = [r for r in scored if isinstance(r["day1_views"], int)]
        for k in ("jev_beats_median", "jev_hook_strength", "jev_action_open", "jev_everyday_moment", "jev_number_contrast", "jev_concrete_not_lab"):
            L.append(f"- Spearman({k}, day-1 views) = {spearman([r.get(k) for r in d1], [r['day1_views'] for r in d1])} (n={len(d1)})")
        L.append("")
    fw = res.get("forward") or []
    if fw:
        L += ["## Forward test – Shorts 7–13 Dec (locked before release)", "| id | title | ours | Jev band | P(>50 day-1) |", "|---|---|---|---|---|"]
        for r in fw:
            L.append(f"| {r['id']} | {r['title']} | {r['our_band']} | {r.get('jev_band')} | {r.get('jev_beats_median') if r.get('jev_beats_median') is None else round(r['jev_beats_median'], 2)} |")
        L.append("")
    cl = res.get("clips") or []
    if cl:
        by = {}
        for r in cl: by.setdefault(r["video"], []).append(r.get("jev_literal_match") or 0)
        L += ["## Clip relevance (Pixabay tags vs line)", f"- Clip-line pairs checked: {len(cl)} · mean P(literal) {round(statistics.mean(x for v in by.values() for x in v), 2)}",
              "| video | pairs | mean P(literal) | share < 0.3 |", "|---|---|---|---|"]
        for v, xs in sorted(by.items()):
            L.append(f"| {v} | {len(xs)} | {round(statistics.mean(xs), 2)} | {round(sum(x < 0.3 for x in xs) / len(xs), 2)} |")
        L.append("")
    lg = res.get("longs") or []
    if lg:
        keys = [k for k in lg[0] if k.startswith("jev_") and not k.endswith("_conf") and k != "jev_model"]
        L += ["## Long videos – structure checklist", "| long | " + " | ".join(k[4:] for k in keys) + " | words |", "|---" * (len(keys) + 2) + "|"]
        for r in lg:
            L.append(f"| {r['long']} | " + " | ".join(str(round(r[k], 2)) if isinstance(r.get(k), float) else str(r.get(k)) for k in keys) + f" | {r['words']} |")
        L.append("")
    tt = res.get("titles") or []
    if tt:
        keys = [k for k in tt[0] if k.startswith("jev_") and not k.endswith("_conf") and k != "jev_model"]
        L += ["## Titles – ours vs top long-form channels (top 5 vs bottom 5 per channel)", "| group | n | " + " | ".join(k[4:] for k in keys) + " |", "|---" * (len(keys) + 2) + "|"]
        for g in ("ours", "top", "bottom"):
            rs = [r for r in tt if r["group"] == g]
            if rs:
                L.append(f"| {g} | {len(rs)} | " + " | ".join(str(round(statistics.mean(r[k] for r in rs if isinstance(r.get(k), (int, float))), 2)) if any(isinstance(r.get(k), (int, float)) for r in rs) else "" for k in keys) + " |")
        L.append("")
    return "\n".join(L)

# ---------------------------------------------------------------- main
async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts", default="forward,backtest,longs,titles,clips")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    client = DryClient() if a.dry_run else JevClient()
    Q = sdk_questions(a.dry_run)
    jobs, outs = render_jobs(), outcomes()
    res = {}
    for part in a.parts.split(","):
        t = time.time()
        if part == "backtest": res[part] = await part_backtest(client, Q, jobs, outs)
        elif part == "forward": res[part] = await part_forward(client, Q, jobs)
        elif part == "longs": res[part] = await part_longs(client, Q, jobs, outs)
        elif part == "titles": res[part] = await part_titles(client, Q, jobs)
        elif part == "clips": res[part] = await part_clips(client, Q, jobs)
        elif part == "backtest_ctx": res[part] = await part_backtest_ctx(client, Q, jobs)
        elif part == "forward_ctx": res[part] = await part_forward_ctx(client, Q, jobs)
        write_csv(f"{part}.csv", res.get(part))
        print(f"{part}: {len(res.get(part) or [])} rows in {time.time() - t:.0f}s")
    tag = a.parts.replace(",", "+")
    with open(os.path.join(OUT, f"raw-{tag}.jsonl"), "w", encoding="utf-8") as f:
        for r in RAW: f.write(json.dumps(r, ensure_ascii=False, default=str) + "\n")
    base = []
    bp = os.path.join(OUT, "backtest.csv")
    if "backtest_ctx" in res and os.path.exists(bp):
        base = list(csv.DictReader(open(bp, encoding="utf-8")))
    text = summarize(res) + "\n" + summarize_ctx(res, base)
    with open(os.path.join(OUT, f"summary-{tag}.md"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)

if __name__ == "__main__":
    asyncio.run(main())
