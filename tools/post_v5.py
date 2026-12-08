"""Post-process a long video built with motion-kit scenes: mix the premium chime exactly when the bell rings.
Finds the subscribe scene by its red SUBSCRIBE button (only scene with that red in the upper band), chime at +BELL_RING_AT.
Usage: python tools/post_v5.py <in.mp4> <out.mp4>"""
import os, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from motion_kit import BELL_RING_AT, write_chime

src, out = sys.argv[1:3]
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", src, "-vf", "fps=10,scale=192:108", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
a = np.frombuffer(raw, np.uint8).reshape(-1, 108, 192, 3).astype(int)
# button region ~ x 480-1080, y 290-430 in 1080p -> x 48-108, y 29-43
reg = a[:, 29:43, 48:108]
red = ((reg[..., 0] > 180) & (reg[..., 1] < 90) & (reg[..., 2] < 90)).mean((1, 2))
hits = np.where(red > 0.25)[0]
if not len(hits): sys.exit("subscribe scene not found")
start = hits[0] / 10
# the scene's first ~0.3 s fades in: back up to the scene cut (first frame with the dark scene background after stock)
t_ring = start + BELL_RING_AT - 0.15
print(f"subscribe scene ~{start:.1f}s, chime at {t_ring:.2f}s")
with tempfile.TemporaryDirectory() as d:
    ch = write_chime(os.path.join(d, "c.wav"))
    ms = int(t_ring * 1000)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", ch, "-filter_complex",
                    f"[1:a]volume=0.35,adelay={ms}|{ms}[c];[0:a][c]amix=inputs=2:duration=first:normalize=0[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print("done", out)
