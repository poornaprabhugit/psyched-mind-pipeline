"""Number/study cards for the 2026-12-19 tied Shorts (post-render overlay; render.py has no per-line card).
Black on #FFE600 like the hook card, near the top, shown while the matching words are spoken.
Timing: word position in the script × spoken length (video length − end hold), which is close enough for a TTS voice.
Usage: python tools/shorts_cards.py <in.mp4> <id> <out.mp4>"""
import json, os, re, subprocess, sys

SCRIPTS = os.path.join(os.path.dirname(__file__), "..", "jobs/2026-12-19-shortsr2/render.json")
# id: (first words of the span start, first words of the span end (exclusive), [card lines])
CARDS = {
    "t01": ("In one study", "So what pulls", ["1 FRIEND: 86% got her best pick", "2 FRIENDS: only 43%"]),
    "t02": ("Asked to choose", "So why does", ["GIVERS: 65% favorite-store card", "RECEIVERS: 26%"]),
    "t03": ("In six studies", "So what kind", ["Givers pick the bigger REACTION", "not the bigger enjoyment later"]),
    "t04": ("In one study", "So why do", ["Expected offense: 2.7 of 5", "Givers' actual: 1.9"]),
    "t05": ("In three studies", "So which gifts", ["Gift card → more treats", "3 studies"]),
    "t06": ("In a small", "So is a", ["\"I DON'T\": 8 of 10 kept going", "\"I CAN'T\": 1 of 10", "small study · 30 women · 10 days"]),
    "t07": ("In brain scans", "So what kind", ["small brain-scan study", "18 people"]),
}


def words(s): return re.findall(r"\S+", s)


def span(script, a, b):
    w = words(script); n = len(w)
    def find(p):
        pw = words(p)
        for i in range(n):
            if [x.lower().strip(',.?"') for x in w[i:i + len(pw)]] == [x.lower() for x in pw]: return i
        raise ValueError(p)
    return find(a) / n, find(b) / n


def main(src, vid, dst):
    job = json.load(open(SCRIPTS)); script = next(v["script"] for v in job["videos"] if v["id"] == vid)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    spoken = dur - 0.6
    a, b, lines = CARDS[vid]
    fa, fb = span(script, a, b)
    t0, t1 = max(2.6, fa * spoken + 0.2), fb * spoken
    font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    tmp = os.path.dirname(os.path.abspath(dst)); filt = []
    for i, ln in enumerate(lines):
        tf = os.path.join(tmp, f"_{vid}_card{i}.txt"); open(tf, "w").write(ln)
        size = 54 if i < 2 else 40
        filt.append(f"drawtext=fontfile={font}:textfile={tf}:expansion=none:fontsize={size}:fontcolor=black:box=1:boxcolor=0xFFE600:boxborderw=16"
                    f":x=(w-text_w)/2:y=h*0.20+{i * 92}:enable='between(t,{t0:.2f},{t1:.2f})'")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", ",".join(filt), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-c:a", "copy", dst], check=True)
    print(vid, f"card {t0:.1f}–{t1:.1f} s of {dur:.1f}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
