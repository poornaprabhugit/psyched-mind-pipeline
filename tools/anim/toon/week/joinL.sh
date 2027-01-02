cd /home/claude/week
python3 snd.py long
O=out/why-time-speeds-up.mp4
ffmpeg -y -v error -f concat -i out/long.txt -i out/long.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $O
ls -la $O; ffmpeg -i $O -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1; ffmpeg -i $O -vf blackdetect=d=0.05:pix_th=0.1 -af silencedetect=n=-45dB:d=0.9 -f null - 2>&1 | grep -E 'black_|silence_start'; echo long done
