import json,subprocess,sys,cv2,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
SRC='/mnt/user-data/uploads/fb6a10b6-1000180201.mp4';V='/home/claude/psyched-mind-pipeline/assets/voice/2027-01-01-face-sample/';R=48000;FPS=30
SLOW=.88
WHO={'02':'A','04':'A','06':'A','08':'A','10':'A','13':'A'}
TX={i['id']:i['text'] for i in json.load(open('/home/claude/psyched-mind-pipeline/jobs/2027-01-01-face-sample/voice.json'))['items']}
GAP={'01':.15,'02':.1,'03':.12,'04':.15,'05':.1,'06':.15,'07':1.0,'08':.2,'09':.3,'10':.15,'11':.25,'12':.2,'13':.35,'14':.6}
nz=lambda s:''.join(c for c in s.lower() if c.isalnum())
aud=[];W=[];L={};t=.05
def rd(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
def put(a,s,e,t):
    b=a[int(max(0,s)*R):int(e*R)].copy();b[:240]*=np.linspace(0,1,240);b[-720:]*=np.linspace(1,0,720);aud.append((t,b))
for i,g in GAP.items():
    a=rd(V+i+'.mp3')
    if i in WHO:a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af',f'atempo={SLOW}','-f','f32le','-'],input=a.tobytes(),capture_output=True,check=True).stdout,np.float32)
    q=a[abs(a)>.02];a=a*(.11/np.sqrt((q**2).mean()));B=json.load(open(V+i+'.words.json'))
    if i in WHO:B=[dict(z,start=z['start']/SLOW,end=z['end']/SLOW) for z in B]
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
# ---- drawn characters with lip sync
c3=w('05','three')-.1;fl=w('07','flip')+.25
import base64
S2='/home/claude/psyched-mind-pipeline/tools/anim/s2/';cues=[]
for i in ids:
    who='sam' if WHO.get(i) else 'maya';B=json.load(open(V+i+'.words.json'));mc=json.load(open(V+i+'.mouth.json'))['mouthCues'];wl=[q for q in W if q['id']==i]
    off=[(b0['start'],q['s']-b0['start']) for b0,q in zip(B,wl)] if len(B)==len(wl) else [(0,wl[0]['s']-B[0]['start'])]
    last=max(b['end'] for b in B)+.1
    for q in mc:
        o=off[0][1]
        for st,v in off:
            if q['start']>=st-.06:o=v
        cues.append([round(q['start']+o,3),who,q['value'] if q['start']<last else 'X'])
    cues.append([round(L[i+'e']+.1,3),who,'X'])
    if i=='05':
        for n in ('three','two'):cues.append([round(next(q['e'] for q in wl if nz(q['w'])==n)+.08,3),who,'X'])
cues.sort(key=lambda q:q[0])
open(S2+'talk-data.js','w').write('const TD='+json.dumps(dict(lines={i:dict(who='sam' if WHO.get(i) else 'maya',a=L[i] if i!='01' else 0,b=L[i+'e']) for i in ids},words=[dict(id=q['id'],w=q['w'],s=q['s']) for q in W],cues=cues,end=END,fl=fl)))
print('END',round(END,2),'cues',len(cues),'line5 at',round(L['05'],2))
sys.path.insert(0,'/home/claude/pup');import puppet
from scipy.ndimage import gaussian_filter1d as gf
CU={k:[q for q in cues if q[1]==n] for k,n in (('A','sam'),('M','maya'))}
PR=dict(X=9,D=6,E=6,F=5,A=5,C=4,H=2,G=2,B=1)
# Arjun: mouth shapes written by hand per word (the automatic ones were too few on his short lines)
AW=dict(easy='BHB',theyre='HC',both='AEH',upside='DADH',down='HDE',hmm='A',they='HB',look='HF',fine='GDH',to='F',me='AB',left='HCG',final='GDH',answer='DH',whoa='FE',what='FD',happened='DAH',her='E',so='HEF',why='FD',did='HB',she='FB',**{'from':'GDA'},now='HDE',on='DH',i='DB',only='EHB',take='HB',selfies='CGB')
CU['A']=[]
for n,z in enumerate([z for z in W if z['id'] in WHO]):
    sh=AW[nz(z['w'])];d=(z['e']-z['s'])/len(sh);CU['A']+=[[z['s']-.03+d*m,'sam',v] for m,v in enumerate(sh)]
    nxt=next((y for y in W if y['id']==z['id'] and y['s']>z['s']+.01),None)
    if nxt is None or nxt['s']-z['e']>.16:CU['A'].append([z['e']+.05,'sam','X'])
def calm(q,mn=.15):   # one mouth shape per syllable or so: fold very short shapes into their neighbours
    g=[]
    for n,(t,_,v) in enumerate(q):
        e=q[n+1][0] if n+1<len(q) else END+1
        if g and g[-1][2]==v:g[-1][1]=e
        else:g.append([t,e,v])
    if g[0][0]>0:g.insert(0,[0,g[0][0],'X'])
    while 1:
        sh=[(PR[x[2]],x[1]-x[0],n) for n,x in enumerate(g) if x[1]-x[0]<mn and 0<n<len(g)-1]
        if not sh:break
        n=min(sh)[2];a,b,c=g[n-1],g[n],g[n+1];m=(b[0]+b[1])/2
        if a[2]=='X' and c[2]!='X':m=b[0]
        if c[2]=='X' and a[2]!='X':m=b[1]
        a[1]=c[0]=m;g.pop(n)
        if g[n-1][2]==g[n][2]:g[n-1][1]=g[n][1];g.pop(n)
    return g
SG={'A':calm(CU['A'],.075),'M':calm(CU['M'])};TRK={'A':.10,'M':.15}
print('mouth shapes before/after',{k:(len(CU[k]),len(SG[k])) for k in 'AM'})
def shape(k,t):
    TR=TRK[k];g=SG[k];t+=.02;n=next((i for i,x in enumerate(g) if x[0]<=t<x[1]),len(g)-1);a=g[n]
    for p,q_,b in ((n-1,n,a[0]),(n,n+1,a[1])):
        if 0<=p and q_<len(g):
            d=min(TR,g[p][1]-g[p][0],g[q_][1]-g[q_][0])
            if abs(t-b)<d/2:u=(t-b)/d+.5;return g[p][2],g[q_][2],u*u*(3-2*u)
    return a[2],a[2],1
# slow acting tracks at 60 per second
RT=60;NT=int((END+1)*RT);tt=np.arange(NT)/RT;rng=np.random.default_rng(4);BL={k:list(np.cumsum(rng.uniform(2.0,3.8,30))+d) for k,d in (('A',-.5),('M',-1.3))}
OP=dict(X=0,A=0,B=.25,C=.6,D=1,E=.75,F=.3,G=.1,H=.55);AC={}
STRESS={'very','wrong','which','easy','both','upside','that','hmm','fine','pick','left','right','three','two','one','final','flip','whoa','what','nothing','whole','eyes','mouth','why','brain','great','over','miss','thatcher','selfies','good','tell'}
for k in 'AM':
    tk=np.zeros(NT);ea=np.zeros(NT);br=np.zeros(NT);yw=np.zeros(NT);pt=np.zeros(NT);sm=np.zeros(NT);ti=np.zeros(NT);jw=np.array([(lambda a,b,u:OP[a]*(1-u)+OP[b]*u)(*shape(k,x)) for x in tt]);sd=1 if k=='A' else -1
    for i in ids:
        a,b=int(max(0,L[i]-.12)*RT),int((L[i+'e']+.12)*RT);mine=WHO.get(i,'M')==k
        if mine:
            tk[a:b]=1;yw[a:b]=sd*.05;sm[a:b]=.25
            if TX[i].rstrip().endswith('?'):br[a:b]+=.55;ti[a:b]+=.035*sd
        else:yw[a:b]=sd*.95;sm[a:b]=.45;ti[a:b]+=.03*sd
    if k=='A':
        a,b=int(L['02']*RT),int(L['02e']*RT);sm[a:b]=.9;br[a:b]+=.5;a,b=int(L['04']*RT),int(L['04e']*RT);ti[a:b]+=.06;br[a:b]+=.35;yw[a:b]=.45;sm[a:b]=0
    else:
        a,b=int((L['03']-.25)*RT),int((L['03e']+.2)*RT);yw[a:b]=-.95;br[a:b]-=.7;ti[a:b]-=.05;sm[a:b]=.1
    for q in W:
        if WHO.get(q['id'],'M')==k and nz(q['w']) in STRESS:
            a=int(q['s']*RT);b=int((q['e']+.05)*RT);br[a:b]+=.65;pt[a:b]+=.9;ea[a:b]+=1
    noise=lambda sg,am:am*gf(rng.normal(size=NT),sg*RT)*math.sqrt(sg*RT*3.5)
    AC[k]=dict(cam=gf(tk,.22*RT),tilt=gf(ti,.20*RT)+noise(.7,.012)+gf(tk,.2*RT)*noise(.33,.014),dx=noise(.9,1.1),dy=-1.6*gf(tk,.25*RT)-2.2*gf(ea,.09*RT)+.9*np.sin(tt*2.0+sd),sc=1+.010*gf(tk,.25*RT)+.006*gf(ea,.1*RT),yaw=gf(yw,.16*RT)+gf(tk,.2*RT)*noise(.45,.22),pitch=gf(pt,.10*RT)*.8+noise(.8,.10),brow=np.clip(gf(br,.085*RT)+noise(.6,.12),-1,1.25),smile=gf(sm,.2*RT),jaw=gf(jw,.03*RT)*(1.7 if k=='A' else 1))
def talk2d(t):
    st={};n=min(NT-1,int(round(t*RT)))
    for k in 'AM':
        a,b,m=shape(k,t);bl=min([9]+[abs(t-x) for x in BL[k]]);st[k]=dict({q:float(v[n]) for q,v in AC[k].items()},a=a,b=b,k=m,blink=max(0,1-bl/.12)*.99 if bl<.12 else 0)
    za,zm=AC['A']['cam'][n],AC['M']['cam'][n];st['cam']=(1+.17*za+.05*zm,.27*za/(za+zm+1e-6)+.74*zm/(za+zm+1e-6) if za+zm>1e-3 else .5,.52)
    return puppet.render(st)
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
selfie=Image.new('RGB',(420,518))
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
    who=next((('A' if WHO.get(i) else 'M') for i in reversed(ids) if t>=L[i]-.05),'M');c=talk2d(t)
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
    X=L['05']-.05
    if sys.argv[1]=='grid':
        ts=[0,1.2,2.4,3.6,L['02']+.25,L['02']+1.3,L['03']+.6,L['04']+1.2];g=Image.new('RGB',(4*540,2*620))
        for n,t in enumerate(ts):g.paste(frame(t).crop((0,880,1080,1680)).resize((540,400)).convert('RGB'),((n%4)*540,(n//4)*620))
        g.crop((0,0,2160,1020)).save('grid2.png');frame(1.2).save('one.png')
    else:
        sound('a2.wav');p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','a2.wav','-t',str(X),'-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(int(X*30)):p.stdin.write(frame(i/30).tobytes())
        p.stdin.close();p.wait()
