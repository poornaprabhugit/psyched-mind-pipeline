import cv2,numpy as np,pickle,math
from lib import F
AL={k:{c['i']:c for c in v} for k,v in pickle.load(open('/home/claude/pup/al.pkl','rb')).items()}
BASE={'A':508,'M':487};MC={'A':(205,216),'M':(514,233)}
# mouth shape -> source frame
V={'A':dict(X=508,A=995,B=458,C=1000,D=998,E=1009,F=1002,G=1010,H=997),'M':dict(X=487,A=321,B=755,C=335,D=1093,E=331,F=329,G=319,H=333)}
bg=lambda i:np.array(F[i]).astype(np.float32)
def ell(cx,cy,a,b,f,top=None):
    y,x=np.mgrid[0:388,0:720].astype(np.float32);d=np.sqrt(((x-cx)/a)**2+((y-cy)/b)**2);m=np.clip((1-d)*min(a,b)/f+.5,0,1)
    if top is not None:m*=np.clip((y-top)/5,0,1)
    return m[...,None]
# lower face: below the nose down to just under the chin
MM={'A':ell(205,229,60,40,9,199),'M':ell(515,239,58,35,9,216)}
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
Y,X=np.mgrid[0:388,0:720].astype(np.float32)
NK={'A':(203,250),'M':(520,262)};HD={'A':(203,140,150,150),'M':(524,150,140,150)}
WT={}
for k in 'AM':
    cx,cy,a_,b_=HD[k];d=np.sqrt(((X-cx)/a_)**2+((Y-cy)/b_)**2);w=np.clip((1.12-d)/.35,0,1);low=np.clip((NK[k][1]+26-Y)/46,0,1);WT[k]=w*w*(3-2*w)*low*low*(3-2*low)
def warp(img,pose):
    mx,my=X.copy(),Y.copy()
    for k in 'AM':
        tilt,dx,dy,sc=pose[k];nx,ny=NK[k];c,s=math.cos(-tilt),math.sin(-tilt);x=(X-dx-nx)/sc;y=(Y-dy-ny)/sc;w=WT[k];mx+=w*(nx+c*x-s*y-X);my+=w*(ny+s*x+c*y-Y)
    return cv2.remap(img,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def render(st):   # st[k]=dict(a=shape,b=shape,k=mix,blink=0..1,pose=(tilt,dx,dy,scale))
    im=B0.copy()
    for k in 'AM':
        s=st[k];d=LIB[k,s['b']] if s['k']>=1 else LIB[k,s['a']]*(1-s['k'])+LIB[k,s['b']]*s['k'];im=im*(1-MM[k])+d*MM[k]
        if s['blink']>0:
            e=LIB[k,'blink'];z=e[min(len(e)-1,int(s['blink']*len(e)))];m=LIB[k,'eye'];im=im*(1-m)+z*m
    im=warp(im,{k:st[k]['pose'] for k in 'AM'})[2:382]
    o=cv2.resize(np.clip(im,0,255),None,fx=1.5,fy=1.5,interpolation=cv2.INTER_LANCZOS4)[:,20:1060];o=o+.45*(o-cv2.GaussianBlur(o,(0,0),1.6));return np.clip(o,0,255).astype(np.uint8)
if __name__=='__main__':
    r=[]
    for v in 'XABCDEFGH':
        z=dict(a=v,b=v,k=1,blink=0,pose=(0,0,0,1));r.append(cv2.resize(render({'A':z,'M':z}),(780,428)));cv2.putText(r[-1],v,(10,30),0,1,(0,255,255),2)
    z=dict(a='X',b='X',k=1,blink=.99,pose=(.05,0,0,1));r[0]=np.vstack([r[0][:214],r[0][214:]]);r.append(cv2.resize(render({'A':z,'M':z}),(780,428)));r+= [r[0]*0]*2
    cv2.imwrite('shapes.png',np.vstack([np.hstack(r[i:i+3]) for i in range(0,12,3)]))
