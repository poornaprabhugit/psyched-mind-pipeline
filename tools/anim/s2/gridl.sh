# gridl.sh page times out – 16:9 sheet, 5 across
rm -f /tmp/st_*.jpg; PAGE=$1 python3 render.py still $2 >/tmp/grid.log; grep -a ERR /tmp/grid.log
ls /tmp/st_*.jpg | sort -V | xargs cat | ffmpeg -v error -y -f image2pipe -c:v mjpeg -i - -vf scale=480:-1,tile=4x9 -frames:v 1 $3
