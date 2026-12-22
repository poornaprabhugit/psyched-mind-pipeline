import json,subprocess,sys
S=json.load(open('/tmp/i.json'))['S'];K=[k for k in ('hook','pass','walk','hurt','closet','burst','test','front','scale','guess','said','why','say','yours','ring','go','who','fin','END')]
t=[]
for a,b in zip(K,K[1:]):d=S[b]-S[a];t+=[S[a]+d*.3,S[a]+d*.8]
t=[0]+[round(x,2) for x in t];subprocess.run(['python3','render.py','still',','.join(map(str,t))],stdout=subprocess.DEVNULL)
fs=[f'/tmp/st_{x:05.2f}.jpg' for x in t]
for i in (0,1):subprocess.run('cat '+' '.join(fs[i*18:i*18+19])+f' | ffmpeg -v error -y -f image2pipe -c:v mjpeg -i - -vf scale=300:-1,tile=7x3 -frames:v 1 /tmp/sheet{i}.jpg',shell=True)
