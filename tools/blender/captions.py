import json,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/home/claude/bl/s/results-blender/';F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s);S=json.load(open(D+'scene.json'));txt={'01':'One of these faces is very, very wrong. Can you tell which one?','02':"Easy! They're both upside down.",'03':'Besides that, Arjun.'}
CH=[]
for l in S['lines']:
    w=[dict(w=a,s=b['s'],e=b['e'],k=l['who']) for a,b in zip(txt[l['id']].split(),l['words'])];assert len(w)==len(l['words']);c=[]
    for q in w:
        if c and (len(c)>=4 or c[-1]['w'][-1] in '.!?,'):CH.append(c);c=[]
        c.append(q)
    CH.append(c)
v=cv2.VideoCapture(D+'scene.mp4');n=int(v.get(7));dur=n/24;print(n,dur)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1080','-r','24','-i','-','-i',D+'voice.wav','-c:v','libx264','-preset','medium','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','/home/claude/bl/blender-talking-test.mp4'],stdin=subprocess.PIPE)
for i in range(n):
    r,f=v.read();t=i/24;im=Image.new('RGB',(1080,1080),(7,17,52));im.paste(Image.fromarray(cv2.cvtColor(f,cv2.COLOR_BGR2RGB)),(0,0));d=ImageDraw.Draw(im);d.line((0,861,1080,861),fill=(255,203,46),width=4)
    ch=next((c for m,c in enumerate(CH) if c[0]['s']-.05<=t<min(CH[m+1][0]['s']-.05 if m+1<len(CH) else 99,c[-1]['e']+.5)),None)
    if ch:
        nm='ARJUN' if ch[0]['k']=='A' else 'MAYA';ft=F(34);w=ft.getlength(nm)+50;d.rounded_rectangle((540-w/2,884,540+w/2,934),25,fill=(255,203,46));d.text((540,910),nm,font=ft,fill=(7,17,52),anchor='mm')
        z=64
        while F(z).getlength(' '.join(q['w'] for q in ch))>1000:z-=2
        ft=F(z);x=540-ft.getlength(' '.join(q['w'] for q in ch))/2;ac=[q for q in ch if t>=q['s']-.04]
        for q in ch:d.text((x,1000),q['w'],font=ft,fill=(255,203,46) if ac and q is ac[-1] else (255,255,255),anchor='lm');x+=ft.getlength(q['w']+' ')
    p.stdin.write(im.tobytes())
p.stdin.close();p.wait()
