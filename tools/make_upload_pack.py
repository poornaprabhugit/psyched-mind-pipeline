"""Build the upload pack for a Shorts week from its upload sheet, so the upload session is cheap.

Usage: python tools/make_upload_pack.py batches/<date>/upload-sheet.md <render_branch> [playlist_id]

Writes next to the sheet:
  upload.json        – for scripts/upload.py / the upload-videos workflow (API upload, private + publishAt)
  studio-pack.js     – paste once into a YouTube Studio Shorts-list tab (Chrome session fallback):
                       defines __D (titles/descriptions/slots), __open(id), __fill(), __toVis(), __done()
  meta-captions.json – IG/FB captions per Short, in slot order
and prints a check report (YouTube rejects < and > in titles/descriptions; title ≤ 100, description ≤ 5000).
Lesson 5 Dec 2026: the Chrome session spent most of its effort on typing/finding; this pack removes that.
"""
import json
import re
import sys
from datetime import datetime, timedelta

sheet_path, branch = sys.argv[1], sys.argv[2]
playlist = sys.argv[3] if len(sys.argv) > 3 else None
s = open(sheet_path, encoding="utf-8").read()
outdir = sheet_path.rsplit("/", 1)[0]
year = int(re.search(r"20\d\d", outdir).group(0))
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def sanitize(t):
    return t.replace("p<", "p below ").replace("P<", "P below ").replace("<", "under ").replace(">", "over ")


videos, studio, meta, problems = [], {}, [], []
parts = re.split(r"\n## (S\d\d) · ", s)[1:]
for key, body in zip(parts[0::2], parts[1::2]):
    head = body.split("\n")[0]                       # e.g. "Mon 7 Dec 12:00 · ACT"
    m = re.match(r"\w{3} (\d+) (\w{3}) (\d\d):(\d\d)", head)
    local = datetime(year, MONTHS[m.group(2)], int(m.group(1)), int(m.group(3)), int(m.group(4)))
    utc = local - timedelta(hours=1)                 # Amsterdam winter time (CET); adjust in summer
    title = re.search(r"\*\*Title:\*\* (.*)", body).group(1).strip()
    desc = re.search(r"\*\*Description:\*\*\n```\n(.*?)\n```", body, re.S).group(1)
    cap = re.search(r"\*\*Instagram/Facebook caption[^\n]*\n```\n(.*?)\n```", body, re.S).group(1)
    related = re.search(r"\*\*Related video:\*\* (.*)", body).group(1).strip()
    pinned = (re.search(r"\*\*Pinned comment:\*\* (.*)", body) or [None, ""])[1]
    t2, d2 = sanitize(title), sanitize(desc)
    if t2 != title or d2 != desc:
        problems.append(f"{key}: replaced < or > (YouTube rejects them)")
    if len(t2) > 100:
        problems.append(f"{key}: title {len(t2)} chars > 100")
    if len(d2) > 5000:
        problems.append(f"{key}: description {len(d2)} chars > 5000")
    fname = f"{key}_{local.strftime('%a')}{local.day:02d}{local.strftime('%b')}_{local.strftime('%H%M')}.mp4"
    v = {"key": key, "file": fname, "title": t2, "description": d2,
         "tags": ["psychology", "habits", "dopamine", "brain facts"], "category_id": "27",
         "synthetic": False, "publish_at": utc.strftime("%Y-%m-%dT%H:%M:%SZ")}
    if playlist:
        v["playlist_id"] = playlist
    videos.append(v)
    studio[key] = [t2, d2, local.strftime("%b %-d, %Y"), local.strftime("%-I:%M %p")]
    meta.append({"key": key, "file": fname.replace(".mp4", "_igfb.mp4"), "date": local.strftime("%d/%m/%Y"),
                 "hour": local.strftime("%H"), "caption": cap, "related": related, "pinned": pinned})

json.dump({"render_branch": branch, "videos": videos}, open(f"{outdir}/upload.json", "w"), ensure_ascii=False, indent=1)
json.dump(meta, open(f"{outdir}/meta-captions.json", "w"), ensure_ascii=False, indent=1)
helpers = open(__file__.rsplit("/", 1)[0] + "/studio_helpers.js", encoding="utf-8").read()
open(f"{outdir}/studio-pack.js", "w", encoding="utf-8").write("window.__D=" + json.dumps(studio, ensure_ascii=False) + ";\n" + helpers)
# Per-Short checklist: the session ticks EVERY box before it says "done" (5 Dec miss: thumbnails skipped)
cols = ["title", "description", "playlist", "AI: No", "paid promo: No", "schedule", "custom thumbnail", "Related video", "FB", "IG"]
rows = ["| Short | " + " | ".join(cols) + " |", "|" + "---|" * (len(cols) + 1)]
rows += [f"| {v['key']} |" + " ☐ |" * len(cols) for v in videos]
open(f"{outdir}/upload-checklist.md", "w").write("# Upload checklist – tick every box before reporting done\n\n" + "\n".join(rows) + "\n")
print(f"{len(videos)} Shorts → upload.json, studio-pack.js, meta-captions.json, upload-checklist.md")
print("\n".join(problems) or "checks OK")
