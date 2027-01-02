import cv2,numpy as np,pickle,math
from lib import F
AL={k:{c['i']:c for c in v} for k,v in pickle.load(open('/home/claude/pup/al.pkl','rb')).items()}
BASE={'A':508,'M':487};MC={'A':(205,216),'M':(514,233)}
# mouth shape -> source frame
V={'A':dict(X=508,A=995,B=478,C=451,D=450,E=1008,F=1013,G=1010,H=1018),'M':dict(X=487,A=321,B=755,C=335,D=317,E=83,F=329,G=319,H=333)}
bg=lambda i:np.array(F[i]).astype(np.float32)
def ell(cx,cy,a,b,f,top=None):
    y,x=np.mgrid[0:388,0:720].astype(np.float32);d=np.sqrt(((x-cx)/a)**2+((y-cy)/b)**2);m=np.clip((1-d)*min(a,b)/f+.5,0,1)
    if top is not None:m*=np.clip((y-top)/5,0,1)
    return m[...,None]
# lower face: below the nose down to just under the chin
MM={'A':ell(204,226,80,46,20,197),'M':ell(516,234,74,42,18,203)}
SHIFT={}
def donor(k,i):
    c=AL[k][i];w=c['w'].copy();al=cv2.warpAffine(bg(i),w,(720,388),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);return al
def mouthx(k,al):   # centre of lips/opening: reddest or darkest column mass near the mouth
    if k=='M':
        mx,my=MC[k];P=al[my-14:my+22,mx-46:mx+46];d=P[...,2]-1.0*P[...,1];d=np.clip(d-np.percentile(d,80),0,None);return mx-46+(d.sum(0)*np.arange(92)).sum()/max(1,d.sum())
    mx,my=MC[k];P=al[my-10:my+26,mx-46:mx+46];L=P.mean(2);d=np.clip(np.median(L)*.62-L,0,None);d=d*(d>6);return mx-46+(d.sum(0)*np.arange(92)).sum()/max(1,d.sum())
B0=np.zeros((388,720,3),np.float32);a=bg(BASE['A']);m=bg(BASE['M']);q=np.clip((np.arange(720)-376)/12,0,1)[None,:,None];B0=a*(1-q)+m*q
LIB={}
def prep():
    for k in 'AM':
        b=B0;ring=(ell(MC[k][0],MC[k][1]+10,72,40,6)-ell(MC[k][0],MC[k][1]+10,54,30,6)).clip(0,1);ring=ring*(b[...,2:]>120)*(np.mgrid[0:388,0:720][0][...,None]<MC[k][1]+16);x0=mouthx(k,b)
        for v,i in V[k].items():
            d=donor(k,i) if i!=BASE[k] else b.copy()
            if i!=BASE[k]:
                dx=float(np.clip(x0-mouthx(k,d),-12,12)) if SHIFT.get((k,v)) is None else SHIFT[k,v];d=cv2.warpAffine(d,np.float32([[1,0,dx],[0,1,0]]),(720,388),borderMode=cv2.BORDER_REPLICATE)
                rr=ring*(d[...,2:]>120);g=(b*rr).sum((0,1))/rr.sum()/((d*rr).sum((0,1))/rr.sum());d=np.clip(d*g,0,255);print(k,v,i,'shift',round(dx,1),'tone',g.round(2))
            LIB[k,v]=d
    # blinks: consecutive frames, so the base alignment still holds
    for k,ref,fr,(cx,cy,a_,b_) in (('A',527,(528,529,530),(203,160,92,40)),('M',509,(510,511,512),(518,178,78,34))):
        w=AL[k][ref]['w'];LIB[k,'blink']=[cv2.warpAffine(bg(i),w,(720,388),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE) for i in fr];LIB[k,'eye']=ell(cx,cy,a_,b_,8)
prep()
# 2) real in-between shapes: motion (optical flow) between every pair of mouths
BX={'A':(112,176,300,284),'M':(430,184,604,288)}
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);DIS.setFinestScale(0);FL={}
def flow(k,a,b):
    if (k,a,b) not in FL:
        x0,y0,x1,y1=BX[k];g=[cv2.resize(cv2.cvtColor(np.clip(LIB[k,v][y0:y1,x0:x1],0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),None,fx=2,fy=2) for v in (a,b)]
        f=DIS.calc(g[0],g[1],None);FL[k,a,b]=cv2.GaussianBlur(cv2.resize(f,(x1-x0,y1-y0))/2,(0,0),2.2)
    return FL[k,a,b]
def morph(k,a,b,t):
    if a==b or t<=.02:return LIB[k,a]
    if t>=.98:return LIB[k,b]
    x0,y0,x1,y1=BX[k];gy,gx=np.mgrid[0:y1-y0,0:x1-x0].astype(np.float32);fa,fb=flow(k,a,b),flow(k,b,a)
    A=cv2.remap(LIB[k,a][y0:y1,x0:x1],gx-t*fa[...,0],gy-t*fa[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);B=cv2.remap(LIB[k,b][y0:y1,x0:x1],gx-(1-t)*fb[...,0],gy-(1-t)*fb[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    u=np.clip((t-.25)/.5,0,1);o=LIB[k,a].copy();o[y0:y1,x0:x1]=A*(1-u)+B*u;return o
Y,X=np.mgrid[0:388,0:720].astype(np.float32);GA=lambda cx,cy,a,b:np.exp(-((X-cx)/a)**2-((Y-cy)/b)**2);SS=lambda a,b,v:(lambda q:q*q*(3-2*q))(np.clip((v-a)/(b-a),0,1))
NK={'A':(203,252),'M':(518,262)};HD={'A':(203,140,150,150),'M':(524,150,140,150)}
FC={'A':(204,176,100,98),'M':(516,188,92,94)}          # face ball: centre + radii, for turning the head
BR={'A':[(160,124),(243,121)],'M':[(486,142),(560,142)]};EYL={'A':[],'M':[(486,194),(558,194)]};CHK={'A':[(150,206),(262,204)],'M':[(470,214),(566,214)]}
CHIN={'A':(205,252),'M':(514,258)}
WT={};TW={}
for k in 'AM':
    cx,cy,a_,b_=HD[k];d=np.sqrt(((X-cx)/a_)**2+((Y-cy)/b_)**2);w=SS(0,1,(1.14-d)/.38);low=SS(0,1,(NK[k][1]+30-Y)/56);WT[k]=w*low
    cx,cy,a_,b_=FC[k];d2=((X-cx)/a_)**2+((Y-cy)/b_)**2;TW[k]=np.clip(1-d2,0,1)**.8
BRW={k:sum(GA(x,y,34,15) for x,y in BR[k]) for k in 'AM'};EYW={k:sum([GA(x,y,24,9) for x,y in EYL[k]],0*X) for k in 'AM'};CKW={k:sum(GA(x,y,22,18) for x,y in CHK[k]) for k in 'AM'};CNW={k:GA(CHIN[k][0],CHIN[k][1],58,24) for k in 'AM'}
def warp(img,P):
    mx,my=X.copy(),Y.copy()
    for k in 'AM':
        p=P[k];nx,ny=NK[k];c,s=math.cos(-p['tilt']),math.sin(-p['tilt']);x=(X-p['dx']-nx)/p['sc'];y=(Y-p['dy']-ny)/p['sc'];w=WT[k];mx+=w*(nx+c*x-s*y-X);my+=w*(ny+s*x+c*y-Y)
        mx-=TW[k]*p['yaw']*13;my-=TW[k]*p['pitch']*9                      # turn / nod
        my+=BRW[k]*p['brow']*5.5                                            # eyebrows up
        my+=EYW[k]*p['smile']*3.0+CKW[k]*p['smile']*3.2;mx+=CKW[k]*np.sign(FC[k][0]-X)*p['smile']*1.6   # cheeks + lower lids
        my-=CNW[k]*p['jaw']*3.5
    return cv2.remap(img,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def render(st):   # st[k]=dict(a,b=mouth shapes,k=mix,blink=0..1,tilt,dx,dy,sc,yaw,pitch,brow,smile,jaw)
    im=B0.copy()
    for k in 'AM':
        s=st[k];d=morph(k,s['a'],s['b'],s['k']);im=im*(1-MM[k])+d*MM[k]
        if s['blink']>0:
            e=LIB[k,'blink'];z=e[min(len(e)-1,int(s['blink']*len(e)))];m=LIB[k,'eye'];im=im*(1-m)+z*m
    im=warp(im,st)[2:382]
    z,cx,cy=st.get('cam',(1,.5,.5));S_=1.5*z;M=np.float32([[S_,0,-20*z-(z-1)*cx*1040],[0,S_,-(z-1)*cy*570]]);o=cv2.warpAffine(np.clip(im,0,255).astype(np.float32),M,(1040,570),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE);o=o+.45*(o-cv2.GaussianBlur(o,(0,0),1.6));return np.clip(o,0,255).astype(np.uint8)
Z=dict(tilt=0,dx=0,dy=0,sc=1,yaw=0,pitch=0,brow=0,smile=0,jaw=0,blink=0,a='X',b='X',k=1)
if __name__=='__main__':
    r=[]
    for z in (dict(a='D',b='D'),dict(a='X',b='D',k=.5),dict(a='E',b='E'),dict(a='D',b='E',k=.5),dict(a='F',b='F'),dict(a='A',b='C',k=.5),dict(yaw=1,brow=1,a='C',b='C'),dict(yaw=-1,a='D',b='D',jaw=1),dict(pitch=1,smile=1,brow=-.6)):
        z={**Z,**z};r.append(cv2.resize(render({'A':z,'M':z}),(780,428)))
    cv2.imwrite('shapes.png',np.vstack([np.hstack(r[i:i+3]) for i in range(0,9,3)]))
