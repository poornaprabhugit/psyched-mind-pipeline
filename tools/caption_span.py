"""Burn one caption (white, black stroke, bottom centre) over a time span – for the last line spoken over the end card,
which the render leaves uncaptioned. Long text is split into two lines.
Usage: python tools/caption_span.py in.mp4 out.mp4 start end "text" """
import subprocess, sys, textwrap, tempfile, os
src, out, s, e, txt = sys.argv[1:6]
lines = textwrap.wrap(txt, 52)
with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f: f.write("\n".join(lines)); tf = f.name
vf = (f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:textfile={tf}:fontsize=54:fontcolor=white:"
      f"borderw=4:bordercolor=black:line_spacing=10:x=(w-text_w)/2:y=h-90-text_h:enable='between(t,{s},{e})'")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", vf, "-c:a", "copy", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "18", "-pix_fmt", "yuv420p", out], check=True)
os.remove(tf); print("done", out)
