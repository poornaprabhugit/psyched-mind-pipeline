# build.sh <name> <out.mp4> : words-<name>.js + voice-<name>.wav -> mix -> film -> preflight
set -e;n=$1;cp words-$n.js words.js
PAGE=$n.html python3 render.py still 0 | tail -1 > /tmp/$n.json
python3 sound4.py /tmp/$n.json /tmp/voice-$n.wav /tmp/mix-$n.wav $n.events.py
PAGE=$n.html python3 render.py video /tmp/$n.mp4 | grep -a ERR || true
ffmpeg -v error -y -i /tmp/$n.mp4 -i /tmp/mix-$n.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $2
python3 preflight.py $2 || true
