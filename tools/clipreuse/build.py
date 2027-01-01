import json,subprocess,sys,cv2,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
SRC='/mnt/user-data/uploads/fb6a10b6-1000180201.mp4';V='/home/claude/psyched-mind-pipeline/assets/voice/2027-01-01-face-sample/';R=48000;FPS=30
WHO={'02':'A','04':'A','06':'A','08':'A','10':'A','13':'A'}
TX={i['id']:i['text'] for i in json.load(open('/home/claude/psyched-mind-pipeline/jobs/2027-01-01-face-sample/voice.json'))['items']}
GAP={'01':.15,'02':.1,'03':.12,'04':.15,'05':.1,'06':.15,'07':1.0,'08':.2,'09':.3,'10':.15,'11':.25,'12':.2,'13':.35,'14':.6}
nz=lambda s:''.join(c for c in s.lower() if c.isalnum())
aud=[];W=[];L={};t=.05
def rd(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
def put(a,s,e,t):
    b=a[int(max(0,s)*R):int(e*R)].copy();b[:240]*=np.linspace(0,1,240);b[-720:]*=np.linspace(1,0,720);aud.append((t,b))
for i,g in GAP.items():
    a=rd(V+i+'.mp3');q=a[abs(a)>.02];a=a*(.11/np.sqrt((q**2).mean()));B=json.load(open(V+i+'.words.json'))
    ws=[];k=0
    for w in TX[i].split():   # map punctuation back on
        s='';st=B[k]['start']
        while s!=nz(w):s+=nz(B[k]['w']);en=B[k]['end'];k+=1;assert nz(w).startswith(s),(i,w,s)
        ws.append([w,st,en])
    groups=[ws]
    if i=='05':groups=[ws[:-3],ws[-3:-2],ws[-2:-1],ws[-1:]]
    L[i]=t
    for n,gr in enumerate(groups):
        s=max(0,gr[0][1]-.05);e=gr[-1][2]+.14
        put(a,s,e,t)
        for w,x,y in gr:W.append(dict(w=w,id=i,s=t+x-s,e=t+y-s))
        t=W[-1]['e']+((.3 if n==0 else .42) if len(groups)>1 and n<3 else 0)
    L[i+'e']=W[-1]['e'];t=W[-1]['e']+g
END=t
def w(i,x,n=0):return [q['s'] for q in W if q['id']==i and nz(q['w'])==x][n]
ids=list(GAP)
# ---- character clips (source seconds) per line
CL={'01':[(2.45,4.6),(.45,2.15)],'02':[(41.05,43.0)],'03':[(5.9,7.3)],'04':[(10.9,12.9)],'05':[(13.3,15.7)],'cd':[(39.3,40.8)],'06':[(18.95,20.5)],'07':[(21.3,22.8)],'fl':[(23.4,24.9)],
'08':[(28.1,30.1)],'09':[(45.0,46.1),(31,33.2),(33.4,35.9)],'10':[(43.2,44.5)],'11':[(36.5,39.2),(4.4,5.6),(21.3,23.2)],'12':[(33.4,35.9),(31,33.2)],'13':[(8.5,10.7),(41.05,42.9)],'14':[(13.3,15.7),(46.3,47.55)]}
SEG=[]
c3=w('05','three')-.1;fl=w('07','flip')+.25
for n,i in enumerate(ids):
    a=L[i] if n else 0;b=L[ids[n+1]] if n+1<len(ids) else END
    parts=[(a,b,i)]
    if i=='05':parts=[(a,c3,i),(c3,b,'cd')]
    if i=='07':parts=[(a,fl,i),(fl,b,'fl')]
    for x,y,k in parts:
        T=sum(q-p for p,q in CL[k]);c=x
        for m,(p,q) in enumerate(CL[k]):
            d=(y-x)*(q-p)/T;SEG.append((c,c+d,p,q,(WHO.get(i,'M') if k not in('cd','fl') else 'N'),m));c+=d
print('END',round(END,2),'speeds',[round((q-p)/(b-a),2) for a,b,p,q,_,_ in SEG])
cap=cv2.VideoCapture(SRC);F=[]
while 1:
    r,f=cap.read()
    if not r:break
    F.append(f[706:1086] if len(F)<47.7*24 else None)
# ---- assets
D='/usr/share/fonts/truetype/google-fonts/Poppins-'
@lru_cache(None)
def font(s,b='Bold'):return ImageFont.truetype(D+b+'.ttf',s)
NAVY=(7,17,52);GOLD=(255,203,46);WH=(255,255,255);SS=2;RD=236
def disc(n):
    im=Image.open(n).convert('RGBA');z=im.width/480;c=(240*z,262*z);r=236*z
    im=im.crop((int(c[0]-r),int(c[1]-r),int(c[0]+r),int(c[1]+r))).resize((RD*2*SS,)*2,Image.LANCZOS)
    bg=Image.new('RGBA',im.size,(214,226,246,255));bg.alpha_composite(im);return bg
FC={'g':disc('good.png'),'b':disc('bad.png')}
MK=Image.new('L',(RD*2*SS,)*2,0);ImageDraw.Draw(MK).ellipse((0,0,RD*2*SS-1,RD*2*SS-1),fill=255)
@lru_cache(64)
def fc(k,a,z):
    im=FC[k].rotate(a,Image.BICUBIC) if a%360 else FC[k]
    im=im.copy();im.putalpha(MK);s=int(RD*2*z);return im.resize((s,s),Image.LANCZOS)
sm=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def ease(t,a,d):return sm((t-a)/d)
back=lambda x:1+2.7*(min(1,max(0,x))-1)**3+1.7*(min(1,max(0,x))-1)**2
BG=Image.new('RGB',(1080,1920),NAVY)
g=np.zeros((1920,1080,3),np.float32);yy,xx=np.mgrid[0:1920,0:1080];d=np.exp(-(((xx-540)/620)**2+((yy-600)/620)**2))
for c in range(3):g[...,c]=NAVY[c]+d*((24,48,104)[c])
BG=Image.fromarray(g.clip(0,255).astype(np.uint8))
CM=Image.new('L',(1040,570),0);ImageDraw.Draw(CM).rounded_rectangle((0,0,1039,569),36,fill=255)
# headlines
H=[(0,'ONE FACE IS','VERY WRONG'),(w('05','pick'),'PICK ONE','LEFT OR RIGHT?'),(w('07','lets'),"LET'S",'FLIP THEM'),(L['08'],'WAIT...','WHAT?!'),(w('09','she'),'SHE LOOKED LIKE THIS','THE WHOLE TIME'),
(w('09','her')-.05,'UPSIDE DOWN:','EYES + MOUTH'),(L['10'],'SO WHY DID SHE','LOOK FINE?'),(w('11','right')-.2,'RIGHT WAY UP','YOU SEE IT'),(w('11','turn'),'TURNED OVER','YOU MISS IT'),
(L['12'],'IT\'S CALLED THE','THATCHER ILLUSION'),(L['13'],'UPSIDE-DOWN','SELFIES ONLY'),(w('14','did')-.1,'LEFT OR RIGHT?','COMMENT BELOW')]
# right-face angle track (180 = upside down)
RA=[(fl,180,0,1.15),(w('10','fine')-.35,0,180,.8),(w('11','right')-.35,180,0,.8),(w('11','turn'),0,180,.9),(L['12'],180,0,.7)]
LA=[(fl,180,360,1.15)]
def ang(tr,t):
    a=180
    for s,x,y,d in tr:
        if t>=s:a=x+(y-x)*ease(t,s,d)
    return a
selfie=Image.fromarray(cv2.cvtColor(F[int(20.75*24)],cv2.COLOR_BGR2RGB)).crop((0,0,300,370)).resize((420,518),Image.LANCZOS)
sf,lf=L['13'],w('14','did')-.1
# captions: chunks of <=4 words / 24 chars, break at punctuation
CH=[];cur=[]
for n,q in enumerate(W):
    if cur and (q['id']!=cur[0]['id'] or len(cur)>=4 or sum(len(x['w'])+1 for x in cur)+len(q['w'])>23 or cur[-1]['w'][-1] in '.!?,'):CH.append(cur);cur=[]
    cur.append(q)
CH.append(cur)
m=1
while m<len(CH):   # no single leftover words in the same sentence
    if len(CH[m])==1 and CH[m][0]['id']==CH[m-1][0]['id'] and CH[m-1][-1]['w'][-1] not in '.!?' and sum(len(x['w'])+1 for x in CH[m-1]+CH[m])<=27:CH[m-1]+=CH.pop(m)
    else:m+=1
def ctext(d,x,y,s,f,fill,sw=0):d.text((x,y),s,font=f,fill=fill,anchor='mm',stroke_width=sw,stroke_fill=(4,9,30))
def frame(t):
    im=BG.copy();d=ImageDraw.Draw(im)
    h=[x for x in H if t>=x[0]][-1];k=back((t-h[0])/.22) if h[0]>0 else 1;k=.8+.2*k
    for y,s,c in ((205,h[1],WH),(292,h[2],GOLD)):
        z=86
        while font(z).getlength(s)>1000:z-=2
        ctext(d,540,y,s,font(int(z*k)),c)
    if sf<=t<lf:      # selfie gag
        u=back((t-sf)/.35);rot=180*ease(t,w('13','upside')-.35,.5)
        ph=Image.new('RGBA',(460,590),(0,0,0,0));p=ImageDraw.Draw(ph);p.rounded_rectangle((0,0,459,589),54,fill=(20,22,30,255),outline=(150,160,190,255),width=5)
        s2=selfie.rotate(rot,Image.BICUBIC,fillcolor=(12,26,80));mm=Image.new('L',s2.size,0);ImageDraw.Draw(mm).rounded_rectangle((0,0,419,517),36,fill=255);ph.paste(s2,(20,22),mm)
        p.ellipse((212,548,248,584),fill=(235,235,245,255));ph=ph.resize((int(460*max(.05,u)),int(590*max(.05,u))),Image.LANCZOS);im.paste(ph,(540-ph.width//2,640-ph.height//2),ph)
        q=t-w('13','down')-.25
        if 0<q<.16:im=Image.blend(im,Image.new('RGB',im.size,WH),.5*(1-q/.16))
    else:
        pl=pr=1.0
        for a,b in ((w('05','left'),0),(w('05','right'),1),(w('14','left'),0),(w('14','right'),1)):
            q=(t-a)/.4
            if 0<q<1:
                if b:pr+=.07*math.sin(q*math.pi)
                else:pl+=.07*math.sin(q*math.pi)
        la,ra=ang(LA,t),ang(RA,t)
        if t>=lf:la=ra=180
        sh=9*math.sin(t*70)*max(0,1-(t-L['08'])/.5) if t>=L['08'] else 0
        breathe=1+.012*math.sin(t*2.2)
        for cx,key,a,z in ((282,'g',la,pl),(798,'b',ra,pr)):
            f=fc(key,round(a,1),round(z*breathe,3));x=int(cx+(sh if key=='b' else 0));im.paste(f,(x-f.width//2,620-f.height//2),f)
            r=int(RD*z*breathe);col=WH
            if key=='g' and (L['06']-.05<=t<fl):col=GOLD
            if key=='b' and L['08']<=t<L['10']:col=(255,84,84)
            d.ellipse((x-r,620-r,x+r,620+r),outline=col,width=12 if col!=WH else 7)
            lb='LEFT' if key=='g' else 'RIGHT';fl2=font(38);ww=fl2.getlength(lb)+56
            on=col!=WH;d.rounded_rectangle((cx-ww/2,868,cx+ww/2,924),28,fill=col if on else (34,62,140));ctext(d,cx,897,lb,fl2,NAVY if on else WH)
        if w('09','eyes')-.05<=t<w('10','fine')-.35:   # rings on altered parts (face is upright here)
            zz=breathe;P=lambda x,y:(798+(x-240)*zz,620+(y-262)*zz)
            for a,cs in ((w('09','eyes'),[(176,262,62,44),(304,262,62,44)]),(w('09','mouth'),[(240,393,82,50)])):
                q=back((t-a)/.25)
                if t>=a-.02:
                    for x,y,rx,ry in cs:
                        X,Y=P(x,y);d.ellipse((X-rx*q,Y-ry*q,X+rx*q,Y+ry*q),outline=(255,60,60),width=8)
        for n in ('three','two','one'):
            a=w('05',n,0 if n!='one' else -1);q=t-a
            if -.03<=q<.62:
                z=int(150+110*(1-back(q/.25)) if q<.25 else 150);d.ellipse((540-112,620-112,540+112,620+112),fill=GOLD);ctext(d,540,622,{'three':'3','two':'2','one':'1'}[n],font(max(60,z)),NAVY)
        if L['12']<=t<L['13']:ctext(d,540,358,'Peter Thompson, 1980, journal "Perception"',font(33,'Medium'),(200,214,245))
    # characters
    a,b,p,q,who,m=next((s for s in SEG if s[0]<=t<s[1]),SEG[-1]);st=p+(q-p)*(t-a)/(b-a);f=F[min(int(st*24),int(q*24)-1)]
    z=1+.02*(t-a)+(.07 if m%2 else 0);H0,W0=f.shape[:2];cw,chh=720/z,W0*570/1040/z;chh=min(chh,380);cw=chh*1040/570
    fx={'A':.18,'M':.82,'N':.5}[who];x0=(720-cw)*fx;y0=(380-chh)*.2
    c=cv2.warpAffine(f,np.float32([[1040/cw,0,-x0*1040/cw],[0,570/chh,-y0*570/chh]]),(1040,570),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    im.paste(Image.fromarray(cv2.cvtColor(c,cv2.COLOR_BGR2RGB)),(20,1052),CM);d=ImageDraw.Draw(im);d.rounded_rectangle((20,1052,1059,1621),36,outline=(70,104,190),width=5)
    for n,x,k in (('ARJUN',235,'A'),('MAYA',765,'M')):
        on=who==k;ft=font(36);ww=ft.getlength(n)+54;d.rounded_rectangle((x-ww/2,1594,x+ww/2,1650),28,fill=GOLD if on else (34,62,140));ctext(d,x,1623,n,ft,NAVY if on else WH)
    ch=None
    for n,x in enumerate(CH):
        nx=CH[n+1][0]['s'] if n+1<len(CH) else 99
        if x[0]['s']-.06<=t<min(nx-.06,x[-1]['e']+.4):ch=x
    if ch:
        z=60;tx=' '.join(q['w'] for q in ch)
        while font(z).getlength(tx)>980:z-=2
        ft=font(z);x=540-ft.getlength(tx)/2;act=[q for q in ch if t>=q['s']-.04]
        for q in ch:
            d.text((x,988),q['w'],font=ft,fill=GOLD if act and q is act[-1] else WH,anchor='lm',stroke_width=5,stroke_fill=(4,9,30));x+=ft.getlength(q['w']+' ')
    return im
def sound(out):
    from scipy.signal import butter,sosfilt
    N=int(END*R);v=np.zeros(N);fxx=np.zeros(N);mu=np.zeros(N);rg=np.random.default_rng(3);T=lambda d:np.arange(int(d*R))/R
    def add(b,t,x,g=1):i=int(max(0,t)*R);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
    bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x);n=lambda k:440*2**((k-69)/12)
    def pl(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t)*np.exp(-t*9))*np.exp(-t*8)*np.minimum(1,t*400)
    def wh(d):t=T(d);return bp(rg.normal(size=len(t)),400,2800)*np.sin(np.pi*t/d)**2
    def pop(f=520):t=T(.13);return np.sin(6.283*(f*t+f*2.2*t*t))*np.exp(-t*26)
    def boing(f=170):t=T(.5);return np.sin(6.283*(f*t+9*np.sin(t*38)/6.283))*np.exp(-t*7)
    def thud():t=T(.35);return np.sin(6.283*(75*t+4*(1-np.exp(-t*22))))*np.exp(-t*12)
    for t0,b in aud:add(v,t0,b)
    for h in H[1:]:add(fxx,h[0],pop(460),.25)
    for a,k in ((w('05','three'),72),(w('05','two'),72),(w('05','one',-1),79)):add(fxx,a,pl(n(k),.5),.5)
    add(fxx,fl,wh(1.15),.9);add(fxx,fl+1.1,thud(),1)
    for k in (57,60,63,66):add(fxx,fl+1.1,pl(n(k),1.2),.25)
    add(fxx,w('09','eyes'),pop(600),.5);add(fxx,w('09','mouth'),pop(700),.5)
    for s,_,_,dd in RA[1:]:add(fxx,s,wh(dd),.5)
    add(fxx,sf,pop(380),.5);add(fxx,w('13','upside')-.35,wh(.5),.6);add(fxx,w('13','down')+.25,bp(rg.normal(size=int(.07*R)),2500,9000)*np.exp(-T(.07)*60),1.2);add(fxx,w('13','down')+.35,boing(),.5)
    t=0;i=0;b=60/108
    AA=[(45,57,60,64),(41,57,60,65),(43,55,59,62),(40,56,59,64)];BB=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,60,65,69)]
    while t<END-.1:
        if not(fl-.2<t<L['08e']):
            c=(BB if t>=L['11'] else AA)[(i//8)%4];s=i%8
            if s in(0,4):add(mu,t,pl(n(c[0]),.7),.8)
            if s in(2,5,6):add(mu,t,sum(pl(n(q),.3) for q in c[1:]),.26)
            if s in(1,3,7):add(mu,t,pl(n(c[1+(i*2)%3]+12),.25),.3)
        t+=b/2;i+=1
    env=np.convolve(np.abs(v[::480]),np.ones(25)/25,'same');du=1-.55*np.clip(np.interp(np.arange(N),np.arange(len(env))*480,env)*9,0,1)
    o=np.tanh(v*1.6+fxx*.15+mu*.075*du)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',out],input=o.astype(np.float32).tobytes(),check=True)
if __name__=='__main__':
    if sys.argv[1]=='grid':
        ts=[L[i]+.5*(L[i+'e']-L[i]) for i in ids]+[0,w('05','two')+.1,fl+.5,w('09','mouth')+.3,w('11','turn')+1.5,w('13','down')+.3,w('02','both'),END-.1,w('11','right')+.6,w('14','good')];ts.sort()
        g=Image.new('RGB',(6*340,4*604))
        for n,t in enumerate(ts[:24]):g.paste(frame(t).resize((336,598)),((n%6)*340,(n//6)*604))
        g.save('grid.png')
    else:
        n=int(END*FPS);h=int(sys.argv[2])
        r=range(0,n//2) if h==0 else range(n//2,n)
        if h==0:sound('a.wav')
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',f'p{h}.mp4'],stdin=subprocess.PIPE)
        for i in r:p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait()
