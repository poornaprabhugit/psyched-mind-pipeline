"""EXPERIMENTAL – NOT RELIABLE YET (8 Dec: misses the known 2:00 repeat in Tue v4, false alarms on clean audio). Do not use as a gate. Find places where the same stretch of voice plays twice (TTS/join glitch) – added 8 Dec 2026 after an external
review caught a duplicated line in the Tue detox video that two internal reviews missed.
Method: log-spectrogram of 1.5 s windows every 0.25 s; flags a window that matches a later window 0.4–4 s away with
correlation >= THR. Prints suspects as m:ss. Exit code 1 if any suspect.
Usage: python tools/audio_repeat_check.py <video_or_audio> [thr=0.70]"""
import subprocess, sys
import numpy as np

src = sys.argv[1]; THR = float(sys.argv[2]) if len(sys.argv) > 2 else 0.74
sr = 16000
x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"]), np.int16).astype(np.float32)
hop, nfft = 160, 512
frames = np.lib.stride_tricks.sliding_window_view(x, nfft)[::hop] * np.hanning(nfft)
S = np.log1p(np.abs(np.fft.rfft(frames, axis=1))[:, 4:200])
energy = S.mean(1)
win, step = 150, 25  # 1.5 s windows, 0.25 s step (frames are 10 ms)
loud = energy > np.percentile(energy, 35)
res = []
for i in range(0, len(S) - win - 400, step):
    if loud[i:i + win].mean() < 0.6: res.append((i, 0, 0)); continue  # mostly silence: skip
    a = S[i:i + win]; a = (a - a.mean()) / (a.std() + 1e-6)
    best = (0, 0)
    for lag in range(40, 400, 2):
        b = S[i + lag:i + lag + win]; b = (b - b.mean()) / (b.std() + 1e-6)
        r = float((a * b).mean())
        if r > best[0]: best = (r, lag)
    res.append((i, best[0], best[1]))
# a real repeat = the SAME lag (±6 frames) with r >= THR on >= 4 consecutive windows
merged, run = [], []
for i, r, lag in res:
    if r >= THR and (not run or abs(lag - run[-1][2]) <= 6): run.append((i, r, lag)); continue
    if len(run) >= 4: merged.append((run[0][0] / 100, run[0][2] / 100, max(z[1] for z in run)))
    run = [(i, r, lag)] if r >= THR else []
if len(run) >= 4: merged.append((run[0][0] / 100, run[0][2] / 100, max(z[1] for z in run)))
for t, lag, r in merged: print(f"SUSPECT {int(t // 60)}:{t % 60:05.2f} – same audio again {lag:.2f}s later (corr {r:.2f})")
print(f"checked {len(x) / sr:.0f}s, {len(merged)} suspect(s)")
sys.exit(1 if merged else 0)
