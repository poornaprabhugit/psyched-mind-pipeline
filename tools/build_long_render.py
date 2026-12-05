"""Build jobs/<name>/render.json for a stock long video from its script + picks + card map.
Usage: python tools/build_long_render.py <script.md> <picks.json> <cards_map.json> <map key> <assets dir> <long id> <out render.json>"""
import json, re, sys, os
script, picks, cmap, key, adir, lid, out = sys.argv[1:8]
P = json.load(open(picks)); C = json.load(open(cmap))[key]
s = open(script, encoding="utf-8").read(); s = s[s.index("## 4"):]
chap_names, lines, cur = [], [], -1
for ln in s.splitlines():
    m = re.match(r"^### (\d+) · (.+?)(?: \(\d+:\d\d\))?\s*$", ln)
    if m: cur += 1; chap_names.append(m.group(2).strip()); continue
    m = re.match(r"^\*\*L(\d+)\*\*\s*`[\d:]+`\s*(.+?)\s*$", ln)
    if m: lines.append((cur, int(m.group(1)), m.group(2).strip()))
FIRST = ("question", "pause", "try", "recap", "three", "four")
settings = {'video_aspect': '16:9', 'video_clip_duration': 4, 'subtitle_position': 'bottom', 'font_size': 64, 'bgm_type': '',
            'bgm_volume': 0.0, 'voice_rate': 1.1, 'subtitle_display_mode': 'sentence', 'subtitle_animation': 'none'}
vids, last, filled = {}, None, []
for c, n, txt in lines:
    clips = list(P.get(f"L{n}", []))
    card = C.get(f"L{n}")
    if card:
        cu = f"repo:{adir}/{card}.mp4"
        clips = [cu] + clips if any(k in card for k in FIRST) else clips + [cu]
    if not clips:
        clips = [last]; filled.append(n)
    last = [x for x in clips if not x.startswith("repo:")][-1] if any(not x.startswith("repo:") for x in clips) else last
    vids.setdefault(c, []).append({"text": txt, "clips": clips})
videos = []
for c in sorted(vids):
    v = {"id": f"L{c}", "subject": chap_names[c], "chapter": chap_names[c], "lines": vids[c], "settings": settings}
    if c > 0: v["title_card"] = chap_names[c]
    videos.append(v)
job = {"videos": videos, "tighten": True, "tighten_gap": 0.6, "long": {"id": lid, "segments": [v["id"] for v in videos]}}
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
print(out, len(lines), "lines;", sum(len(l["clips"]) for v in videos for l in v["lines"]), "clips; reused neighbor clip on lines", filled)
