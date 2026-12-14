"""Instagram / Facebook versions of a tied Short (user, 12 Dec 2026).
Input: a render of the Short WITHOUT the spoken pointer sentence (and without cards). Output: two files that hold the
last frame 3.5 s, dimmed, with a yellow "Full answer on YouTube" box + "Tap the link in our bio" (IG) /
"Tap the link on our Page" (FB) + a small follow line. No emoji (DejaVu can't draw them).
Usage: python tools/meta_endcard.py <in.mp4> <out_instagram.mp4> <out_facebook.mp4>"""
import subprocess, sys

F = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
HOLD = 3.5


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())


def make(src, out, line2):
    d = dur(src); t0 = d - 0.05
    fc = (f"[0:v]trim=0:{t0},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={HOLD},"
          f"drawbox=x=0:y=0:w=iw:h=ih:color=black@0.35:t=fill:enable='gte(t,{t0})',"
          f"drawtext=fontfile={F}:text='Full answer on YouTube':fontsize=64:fontcolor=black:box=1:boxcolor=0xFFE600:boxborderw=22:x=(w-text_w)/2:y=860:enable='gte(t,{t0})',"
          f"drawtext=fontfile={F}:text='{line2}':fontsize=58:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=990:enable='gte(t,{t0})',"
          f"drawtext=fontfile={F}:text='Follow for a new brain fact every day':fontsize=40:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=1150:enable='gte(t,{t0})'[v];"
          f"[0:a]atrim=0:{t0},asetpts=PTS-STARTPTS,afade=t=out:st={t0 - 0.3}:d=0.3,apad=pad_dur={HOLD}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(t0 + HOLD),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)


src, ig, fb = sys.argv[1:4]
make(src, ig, "Tap the link in our bio")
make(src, fb, "Tap the link on our Page")
print("done", ig, fb)
