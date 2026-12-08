"""Build jobs/<job>r/render.json for the 8–12 Dec package-test long videos from:
script (batches/2026-12-07-long/script-*.md), picks (batches/2026-12-07-long/picks-<vid>.json),
search candidates (<cand>) and optional gap candidates (<gapcand>).
Pick tokens: "n-i" = search line n, candidate i · "g:n-i" = gap search line n (n or 100+n), candidate i · "card:<name>" = repo asset.
Usage: python tools/build_long_2026_12_07.py <vid> <script.md> <cand.json> <gapcand.json|-> <out render.json> <job_note>"""
import json, re, sys

vid, script, cand, gapcand, out, note = sys.argv[1:7]
s = open(script).read()
C = json.load(open(cand))["lines"]
G = {l["n"]: l for l in json.load(open(gapcand))["lines"]} if gapcand != "-" else {}
P = json.load(open(f"batches/2026-12-07-long/picks-{vid}.json"))

segs, cur, n = [], None, 0
body = s[s.index("## 4 · Script"):]
body = body[:body.index("\n---")] if "\n---" in body else body
for line in body.splitlines():
    h = re.match(r"^### (.*?)(?: \(\d+:\d+\))?$", line)
    if h:
        title = re.sub(r"^\d+ · ", "", h.group(1)).strip()
        cur = {"id": f"L{len(segs)}", "subject": title, "chapter": title, "lines": []}
        segs.append(cur); continue
    m = re.match(r"^\*\*L\d+[bc]?\*\* `[\d:]+` (.*)$", line)
    if m:
        n += 1
        text = re.sub(r"\s*\[[^\]]*\]", "", m.group(1)).strip().replace('"', "").replace("“", "").replace("”", "")
        picks = P.get(f"L{n}")
        if not isinstance(picks, list) or not [p for p in picks if p != "GAP"]:
            sys.exit(f"line L{n} has no pick: {text[:60]}")
        clips = []
        for p in picks:
            if p == "GAP": continue
            if p.startswith("url:"):
                clips.append(p[4:]); continue
            if p.startswith("card:"):
                clips.append(f"repo:assets/2026-12-07-{vid}/{p[5:]}.mp4"); continue
            if p.startswith("g:"):
                ln, i = map(int, p[2:].split("-")); clips.append(G[ln]["candidates"][i]["url"]); continue
            ln, i = map(int, p.split("-")); clips.append(C[ln - 1]["candidates"][i]["url"])
        cur["lines"].append({"text": text, "clips": clips})

settings = {"video_aspect": "16:9", "video_clip_duration": 4, "subtitle_position": "bottom", "font_size": 64,
            "bgm_type": "", "bgm_volume": 0.0, "voice_rate": 1.1, "subtitle_display_mode": "sentence", "subtitle_animation": "none"}
for sg in segs: sg["settings"] = settings
job = {"videos": segs, "tighten": True, "tighten_gap": 0.6, "long": {"id": vid, "segments": [sg["id"] for sg in segs]}, "note": note}
json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
print(vid, len(segs), "segments", n, "lines", sum(len(l["clips"]) for sg in segs for l in sg["lines"]), "clips")
