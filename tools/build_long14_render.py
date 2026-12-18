"""Build jobs/2026-12-19-long14r/render.json from the script, picks.json and the scene map (long 13, gifts)."""
import json, re
S = "batches/2026-12-19-long/script-sat26-resolutions.md"; A = "assets/2026-12-19-long14"
P = json.load(open("jobs/2026-12-19-long14r/picks.json"))
SC = {"L2": ["title"], "L4": ["stopstart"], "L6": ["ch1"], "L7": ["cats"], "L9": ["monthly"], "L9b": ["answered"], "L10": ["55"],
      "L11": ["ch2"], "L13": ["bars"], "L13b": ["two"], "L14": ["small"], "L17": ["ch3"], "L18": ["gbars"], "L19b": ["gtag"],
      "L20": ["sub"], "L22": ["ch4"], "L24": ["us"], "L27": ["arrows"], "L28": ["answer"], "L29": ["recap"], "L31": ["try"], "L32": ["@", "end"]}
MERGE = {}
s = open(S, encoding="utf-8").read(); s = s[s.index("\n## 4 · Script"):s.index("\n## 5 ·")]
segs, cur = [], None
for ln in s.splitlines():
    m = re.match(r"^### (\d+) · (.+?) \(\d+:\d\d\)", ln)
    if m: cur = {"id": f"L{m.group(1)}", "subject": m.group(2), "chapter": m.group(2), "lines": []}; segs.append(cur); continue
    m = re.match(r"^\*\*(L\d+[bc]?)\*\* `[\d:]+` (.+)$", ln)
    if not m: continue
    lid = m.group(1); txt = re.sub(r"\s*(\*\*\[.*?\]\*\*|_\(.*?\)_).*$", "", m.group(2)).strip()
    if lid in MERGE: cur["lines"][-1]["text"] += " " + txt; continue
    clips = []
    for x in SC.get(lid, ["@"]):
        if x == "@": clips += P[lid]
        else: clips.append(f"repo:{A}/{x}.mp4")
    assert clips, lid
    cur["lines"].append({"text": txt, "clips": clips})
st = {"video_aspect": "16:9", "video_clip_duration": 4, "subtitle_position": "bottom", "font_size": 64, "bgm_type": "", "bgm_volume": 0.0,
      "voice_rate": 0.92, "subtitle_display_mode": "sentence", "subtitle_animation": "none"}
for v in segs: v["settings"] = st
job = {"videos": segs, "tighten": True, "tighten_gap": 0.85, "long": {"id": "long14", "segments": [v["id"] for v in segs]},
       "note": "Long 14 resolutions (Sat 26 Dec 12:00) – hybrid v6 animated cards (tools/scenes_sat26_v6.py), picks 18 Dec"}
json.dump(job, open("jobs/2026-12-19-long14r/render.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(v["lines"]) for v in segs), "lines")

