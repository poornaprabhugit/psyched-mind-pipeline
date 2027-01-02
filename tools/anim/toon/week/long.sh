cd /home/claude/week; while pgrep -f all.sh >/dev/null; do sleep 5; done
python3 render.py long 0 2 & python3 render.py long 1 2 & wait; python3 snd.py long
printf "file long.p0.mp4\nfile long.p1.mp4\n" > out/long.txt; O=out/why-time-speeds-up.mp4
ffmpeg -y -v error -f concat -i out/long.txt -i out/long.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $O
ls -la $O; ffmpeg -i $O -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1; ffmpeg -i $O -vf blackdetect=d=0.05:pix_th=0.1 -af silencedetect=n=-45dB:d=0.9 -f null - 2>&1 | grep -E 'black_|silence_start'; echo long done
