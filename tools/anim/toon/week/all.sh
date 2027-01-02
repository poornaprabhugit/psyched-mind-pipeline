cd /home/claude/week
declare -A N=([gray]=which-square-is-darker [ark]=3-seconds-to-answer [seven]=pick-a-number [pen]=one-pen-or-two [table]=which-table-is-longer [bear]=dont-think-of-a-white-bear)
for k in ${@:-gray ark seven pen table bear}; do python3 render.py $k 0 2 & python3 render.py $k 1 2 & wait; python3 snd.py $k
printf "file $k.p0.mp4\nfile $k.p1.mp4\n" > out/$k.txt; O=out/${N[$k]}.mp4
ffmpeg -y -v error -f concat -i out/$k.txt -i out/$k.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $O
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $O); B=$(python3 -c "print(int(3.55*8192/$D-112-8))")
ffmpeg -y -v error -i $O -c:v libx264 -b:v ${B}k -preset slow -tune animation -pass 1 -passlogfile out/$k -an -f mp4 /dev/null; ffmpeg -y -v error -i $O -c:v libx264 -b:v ${B}k -preset slow -tune animation -pass 2 -passlogfile out/$k -c:a aac -b:a 112k -movflags +faststart out/${N[$k]}-upload.mp4
echo "$k done $D $(ls -la out/${N[$k]}*.mp4 | awk '{print $5}' | tr '\n' ' ') $(ffmpeg -i $O -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1) $(ffmpeg -i $O -vf blackdetect=d=0.01:pix_th=0.1 -an -f null - 2>&1 | grep -c black_)"; done
