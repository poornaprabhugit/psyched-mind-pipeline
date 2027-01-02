# Muse clip with its OWN voices (real lip sync), re-cut; new top half, captions, sfx
import subprocess,sys,cv2,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
SRC='/mnt/user-data/uploads/fb6a10b6-1000180201.mp4';R=48000;FPS=24
nz=lambda s:''.join(c for c in s.lower() if c.isalnum())
# id, speaker, source in/out, [(text, start, end)], mute source
S=[('a','M',.30,2.16,[('Okay Arjun,',.42,1.16),('quick test.',1.33,2.04)]),
('b','M',2.50,5.42,[('Two faces.',2.57,3.36),('One is upside down.',3.87,5.29)]),
('c','M',5.86,7.26,[('Do they look the same to you?',5.96,7.12)]),
('d','A',8.42,10.88,[('Honestly?',8.52,9.05),('Yeah, both look normal.',9.54,10.74)]),
('e','A',11.12,12.92,[('A bit odd,',11.22,12.07),('but normal.',12.37,12.78)]),
('f','M',13.45,15.98,[('Pick one.',13.55,14.13),('Left',14.55,14.95),('or right?',15.2,15.85)]),
('g','A',18.62,20.62,[('Left.',18.70,19.12),('Final answer.',19.6,20.5)]),
('h','M',21.35,23.58,[('Now watch what happens when I flip them.',21.45,23.45)]),
('i','N',23.62,25.25,[]),
('j','A',27.30,30.60,[('Wait,',27.95,28.35),('that was hiding there the whole time?',28.84,30.47)]),
('k','M',31.02,36.72,[('Yes.',31.09,31.56),('Your brain checks upright faces in detail:',32.03,34.35),('eyes,',34.71,35.18),('mouth,',35.38,35.71),('spacing.',35.99,36.59)]),
('l','M',36.80,40.90,[('Upside down,',36.89,37.68),('it relaxes,',37.89,38.68),('so huge changes slip past.',38.96,40.75)]),
('m','A',41.03,42.84,[('So my brain was not broken,',41.13,41.95),('it was taking a shortcut?',41.95,42.71)]),
('n','M',45.27,46.16,[('Exactly.',45.37,46.02)]),
('o','A',42.88,44.40,[('Did you spot it before the flip?',42.97,44.21)])]
W=[];L={};T=0;PL=[]
for n,(i,who,a,b,ph) in enumerate(S):
    L[i]=T;PL.append((T,T+b-a,a,b,who,n))
    for tx,s,e in ph:
        ws=tx.split();c=np.cumsum([0]+[len(x)+1.2 for x in ws]);c=c/c[-1]
        for k,x in enumerate(ws):W.append(dict(w=x,id=i+str(s),l=i,s=T+s-a+(e-s)*c[k],e=T+s-a+(e-s)*c[k+1]))
    T+=b-a
END=T+.55;PL[-1]=(PL[-1][0],END,PL[-1][2],PL[-1][3]+.55,'A',PL[-1][5])
w=lambda l,x:next(q['s'] for q in W if q['l']==l and nz(q['w'])==x)
cap=cv2.VideoCapture(SRC);F=[]
while len(F)<47.7*24:
    r,f=cap.read();F.append(f[706:1086])
D='/usr/share/fonts/truetype/google-fonts/Poppins-'
@lru_cache(None)
def font(s,b='Bold'):return ImageFont.truetype(D+b+'.ttf',s)
NAVY=(7,17,52);GOLD=(255,203,46);WH=(255,255,255);RD=236;SS=2
def disc(n):
    im=Image.open(n).convert('RGBA');z=im.width/480;r=236*z;im=im.crop((int(240*z-r),int(262*z-r),int(240*z+r),int(262*z+r))).resize((RD*2*SS,)*2,Image.LANCZOS);bg=Image.new('RGBA',im.size,(214,226,246,255));bg.alpha_composite(im);return bg
FC={'g':disc('good.png'),'b':disc('bad.png')};MK=Image.new('L',(RD*2*SS,)*2,0);ImageDraw.Draw(MK).ellipse((0,0,RD*2*SS-1,RD*2*SS-1),fill=255)
@lru_cache(64)
def fc(k,a,z):
    im=(FC[k].rotate(a,Image.BICUBIC) if a%360 else FC[k]).copy();im.putalpha(MK);s=int(RD*2*z);return im.resize((s,s),Image.LANCZOS)
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)));back=lambda x:1+2.7*(min(1,max(0,x))-1)**3+1.7*(min(1,max(0,x))-1)**2
g=np.zeros((1920,1080,3),np.float32);yy,xx=np.mgrid[0:1920,0:1080];d=np.exp(-(((xx-540)/620)**2+((yy-600)/620)**2))
for c in range(3):g[...,c]=NAVY[c]+d*((24,48,104)[c])
BG=Image.fromarray(g.clip(0,255).astype(np.uint8));CM=Image.new('L',(1040,570),0);ImageDraw.Draw(CM).rounded_rectangle((0,0,1039,569),36,fill=255)
fl=L['i']+.05;tn=w('l','upside')+.05
H=[(0,'ONE FACE IS','HIDING SOMETHING'),(w('f','pick')-.05,'PICK ONE','LEFT OR RIGHT?'),(w('h','watch')-.05,'NOW WATCH','THE FLIP'),(fl+1.1,'IT WAS THERE','THE WHOLE TIME'),(w('k','your')-.05,'RIGHT WAY UP:','YOU SEE IT'),(tn,'UPSIDE DOWN:','YOU MISS IT'),(L['m'],"IT'S CALLED THE",'THATCHER ILLUSION'),(w('o','did')-.05,'DID YOU SPOT IT?','TELL US BELOW')]
RA=[(fl,180,360,1.15),(tn,360,540,.9),(L['m'],540,720,.8),(w('o','before'),720,900,.7)]
def ang(t):
    a=180
    for s,x,y,dd in RA:
        if t>=s:a=x+(y-x)*sm((t-s)/dd)
    return a%360
CH=[];cur=[]
for q in W:
    if cur and (q['id']!=cur[0]['id'] or len(cur)>=4 or sum(len(x['w'])+1 for x in cur)+len(q['w'])>23):CH.append(cur);cur=[]
    cur.append(q)
CH.append(cur);m=1
while m<len(CH):
    if len(CH[m])==1 and CH[m][0]['id']==CH[m-1][0]['id'] and sum(len(x['w'])+1 for x in CH[m-1]+CH[m])<=28:CH[m-1]+=CH.pop(m)
    else:m+=1
ct=lambda d,x,y,s,f,c:d.text((x,y),s,font=f,fill=c,anchor='mm')
def frame(t):
    im=BG.copy();d=ImageDraw.Draw(im);h=[x for x in H if t>=x[0]][-1];k=.8+.2*(back((t-h[0])/.22) if h[0] else 1)
    for y,s,c in ((205,h[1],WH),(292,h[2],GOLD)):
        z=86
        while font(z).getlength(s)>1000:z-=2
        ct(d,540,y,s,font(int(z*k)),c)
    P={'g':1.,'b':1.}
    for a,kk in ((w('f','left'),'g'),(w('f','or'),'b')):
        q=(t-a)/.45
        if 0<q<1:P[kk]+=.08*math.sin(q*math.pi)
    sh=9*math.sin(t*70)*max(0,1-(t-fl-1.1)/.5) if t>=fl+1.1 else 0;br=1+.012*math.sin(t*2.2)
    for cx,key,a in ((282,'g',0),(798,'b',ang(t))):
        z=P[key]*br;f=fc(key,round(a,1),round(z,3));x=int(cx+(sh if key=='b' else 0));im.paste(f,(x-f.width//2,620-f.height//2),f);r=int(RD*z);col=WH
        if key=='g' and w('g','left')-.05<=t<fl:col=GOLD
        if key=='b' and fl+1.1<=t<tn:col=(255,84,84)
        d.ellipse((x-r,620-r,x+r,620+r),outline=col,width=12 if col!=WH else 7);lb='LEFT' if key=='g' else 'RIGHT';ww=font(38).getlength(lb)+56;on=col!=WH;d.rounded_rectangle((cx-ww/2,868,cx+ww/2,924),28,fill=col if on else (34,62,140));ct(d,cx,897,lb,font(38),NAVY if on else WH)
    for a,cs in ((w('k','eyes')-.05,[(176,262,62,44),(304,262,62,44)]),(w('k','mouth')-.05,[(240,393,82,50)])):
        if a<=t<tn:
            q=back((t-a)/.25)
            for x,y,rx,ry in cs:X=798+(x-240)*br;Y=620+(y-262)*br;d.ellipse((X-rx*q,Y-ry*q,X+rx*q,Y+ry*q),outline=(255,60,60),width=8)
    if L['m']<=t<w('o','did')-.05:ct(d,540,358,'Peter Thompson, 1980, journal "Perception"',font(33,'Medium'),(200,214,245))
    a,b,p,q,who,n=next((s for s in PL if s[0]<=t<s[1]),PL[-1]);f=F[min(len(F)-1,int(round((p+t-a)*24)))] if t<PL[-1][0]+1.5 else F[int(round((p+1.48)*24))]
    z=1.0+(.055 if n%2 else 0)+.006*(t-a);cw=min(720/z,380*1040/570);hh=cw*570/1040;fx={'A':.2,'M':.8,'N':.5}[who];x0=(720-cw)*fx;y0=(380-hh)*.1
    c=cv2.warpAffine(f,np.float32([[1040/cw,0,-x0*1040/cw],[0,570/hh,-y0*570/hh]]),(1040,570),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);c=np.clip(c+.4*(c-cv2.GaussianBlur(c,(0,0),1.6)),0,255).astype(np.uint8)
    im.paste(Image.fromarray(cv2.cvtColor(c,cv2.COLOR_BGR2RGB)),(20,1052),CM);d=ImageDraw.Draw(im);d.rounded_rectangle((20,1052,1059,1621),36,outline=(70,104,190),width=5)
    for nm,x,kk in (('ARJUN',235,'A'),('MAYA',765,'M')):on=who==kk;ww=font(36).getlength(nm)+54;d.rounded_rectangle((x-ww/2,1594,x+ww/2,1650),28,fill=GOLD if on else (34,62,140));ct(d,x,1623,nm,font(36),NAVY if on else WH)
    ch=next((x for n,x in enumerate(CH) if x[0]['s']-.06<=t<min(CH[n+1][0]['s']-.06 if n+1<len(CH) else 99,x[-1]['e']+.35)),None)
    if ch:
        z=60;tx=' '.join(q['w'] for q in ch)
        while font(z).getlength(tx)>980:z-=2
        ft=font(z);x=540-ft.getlength(tx)/2;ac=[q for q in ch if t>=q['s']-.03]
        for q in ch:d.text((x,988),q['w'],font=ft,fill=GOLD if ac and q is ac[-1] else WH,anchor='lm',stroke_width=5,stroke_fill=(4,9,30));x+=ft.getlength(q['w']+' ')
    return im
def sound(out):
    from scipy.signal import butter,sosfilt
    src=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    N=int(END*R);v=np.zeros(N);fx=np.zeros(N);rg=np.random.default_rng(3);TT=lambda d:np.arange(int(d*R))/R
    def add(b,t,x,g=1):i=int(max(0,t)*R);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
    for a,b,p,q,who,n in PL:
        if who=='N':continue
        q=min(q,S[n][3]);x=src[int(p*R):int(q*R)].copy();k=int(.018*R);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k);add(v,a,x)
    wh=lambda d:sosfilt(butter(2,[400,2800],'band',fs=R,output='sos'),rg.normal(size=int(d*R)))*np.sin(np.pi*TT(d)/d)**2;pop=lambda f:np.sin(6.283*(f*TT(.13)+f*2.2*TT(.13)**2))*np.exp(-TT(.13)*26);pl=lambda f:np.sin(6.283*f*TT(1.2))*np.exp(-TT(1.2)*6);thud=np.sin(6.283*(75*TT(.35)+4*(1-np.exp(-TT(.35)*22))))*np.exp(-TT(.35)*12)
    for h in H[1:]:add(fx,h[0],pop(460),.3)
    add(fx,fl,wh(1.15),1);add(fx,fl+1.1,thud,1.1)
    for k in (57,60,63,66):add(fx,fl+1.1,pl(440*2**((k-69)/12)),.28)
    for s,_,_,dd in RA[1:]:add(fx,s,wh(dd),.45)
    for x in ('eyes','mouth'):add(fx,w('k',x),pop(640),.45)
    o=v+fx*.13;subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',out],input=o.astype(np.float32).tobytes(),check=True)
if __name__=='__main__':
    print('END',round(END,2));sound('o2.wav');p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-i','o2.wav','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(int(END*FPS)):p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close();p.wait()
