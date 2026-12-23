# grid.sh page.html t1,t2,... out.jpg – contact sheet of exact moments
rm -f /tmp/st_*.jpg; PAGE=$1 python3 render.py still $2 >/tmp/grid.log; grep -a ERR /tmp/grid.log
ls /tmp/st_*.jpg | xargs cat | ffmpeg -v error -y -f image2pipe -c:v mjpeg -i - -vf scale=300:-1,tile=7x4 -frames:v 1 $3
