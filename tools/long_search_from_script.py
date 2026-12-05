"""Build jobs/<name>/search.json from a long-video script (format of batches/2026-12-04-long/script-sat05.md).
Usage: python tools/long_search_from_script.py <script.md> <jobs/name/search.json>"""
import re, json, sys, os
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
s = s[s.index("## 4"):] if "## 4" in s else s
chap = -1; vids = {}
for line in s.splitlines():
    if re.match(r"^### ", line):
        chap += 1; continue
    m = re.match(r"^\*\*L(\d+)\*\*\s*`[\d:]+`\s*(.+?)\s*$", line)
    if m:
        cur = {"n": int(m.group(1)), "text": m.group(2).strip(), "queries": []}
        vids.setdefault(max(chap, 0), []).append(cur); continue
    if "🔎" in line and vids:
        qs = re.findall(r'"([^"]+)"', line)
        vids[max(chap, 0)][-1]["queries"] = qs[:3]
job = {"videos": [{"id": f"L{c}", "aspect": "16:9", "lines": v} for c, v in sorted(vids.items())]}
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
n = sum(len(v["lines"]) for v in job["videos"]); nq = sum(1 for v in job["videos"] for l in v["lines"] if not l["queries"])
print(out, len(job["videos"]), "segments", n, "lines", nq, "without queries")
