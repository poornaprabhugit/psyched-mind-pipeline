"""Finish a joined long video: replace the picture under the LAST line (the next-video pointer) with our
end card and hold its last frame so the end screen has ~8 s after the last word (YouTube end screens need 5–20 s).
Fixes the black tail that MPT leaves when the video track ends before the audio (Tue detox final review, 8 Dec 2026).
Step-by-step (cut head → build card tail → concat → remux original audio padded), robust to odd timestamps.
Usage: python tools/finish_long.py <joined.mp4> <last_segment.mp4> <last_segment_align.json> <endcard.mp4> <out.mp4> [hold_after_s=8]"""
import json, os, subprocess, sys, tempfile

joined, lastseg, align, card, out = sys.argv[1:6]
hold = float(sys.argv[6]) if len(sys.argv) > 6 else 8.0


def dur(p, stream=None):
    if stream:
        return float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries",
                                              "stream=duration", "-of", "csv=p=0", p]))
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


T, S = dur(joined, "a:0"), dur(lastseg)
A = json.load(open(align)); last = A[-1]
start = max(0.0, T - S + last["start"] / last["end"] * S - 0.3)
total = T + hold
run = lambda c: subprocess.run(["ffmpeg", "-y", "-v", "error"] + c, check=True)
enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30"]
with tempfile.TemporaryDirectory() as d:
    head, tail, lst, vid = (os.path.join(d, n) for n in ("head.mp4", "tail.mp4", "l.txt", "v.mp4"))
    run(["-i", joined, "-t", f"{start:.3f}", "-an", "-vf", "setparams=range=tv,fps=30,scale=1920:1080"] + enc + [head])
    run(["-i", card, "-an", "-vf", "setparams=range=tv,tpad=stop_mode=clone:stop_duration=60,fps=30,scale=1920:1080",
         "-t", f"{total - dur(head):.3f}"] + enc + [tail])
    open(lst, "w").write(f"file '{head}'\nfile '{tail}'\n")
    run(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid])
    run(["-i", vid, "-i", joined, "-map", "0:v:0", "-map", "1:a:0", "-af", f"apad=whole_dur={total:.3f}",
         "-t", f"{total:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
v = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "compact", out]).decode()
print(f"end card from {start:.2f}s, total {total:.2f}s (was {T:.2f}s)\n{v}")
