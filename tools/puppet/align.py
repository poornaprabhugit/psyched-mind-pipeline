import cv2,numpy as np,pickle
from lib import F,B,R
EYE={'A':(116,130,288,204),'M':(440,150,596,217)};MO={'A':(205,216),'M':(514,233)}
g=lambda f:cv2.GaussianBlur(cv2.cvtColor(np.array(f),cv2.COLOR_BGR2GRAY),(0,0),1.2)
S=2;out={}
for k in 'AM':
    b=g(F[B[k]['f']]);x0,y0,x1,y1=EYE[k];T=b[y0:y1,x0:x1];cand=[]
    fr=[i for a,c in R[k] for i in range(int(a*24),int(c*24)+1)]
    for i in fr:
        G=g(F[i]);best=(-1,)
        for s in (.9,.96,1,1.04,1.1,1.18):
            for an in (-10,-5,0,5,10):
                M=cv2.getRotationMatrix2D(((x1-x0)/2,(y1-y0)/2),an,s);t=cv2.warpAffine(T,M,(x1-x0,y1-y0),borderMode=cv2.BORDER_REFLECT)[6:-6,8:-8]
                X0=max(0,x0-110);X1=min(720,x1+110);r=cv2.matchTemplate(G[90:290,X0:X1],t,cv2.TM_CCOEFF_NORMED);_,v,_,p=cv2.minMaxLoc(r)
                if v>best[0]:best=(v,s,an,p[0]+X0-8,p[1]+90-6,M)
        if best[0]<.6:continue
        v,s,an,px,py,M=best
        W=np.vstack([M,[0,0,1]]);A=np.array([[1,0,px],[0,1,py],[0,0,1.]])@W@np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])   # base -> frame
        m=np.zeros(b.shape,np.uint8);cv2.rectangle(m,(x0,y0),(x1,y1),255,-1)
        try:cc,w=cv2.findTransformECC(b,G,A[:2].astype(np.float32),cv2.MOTION_AFFINE,(3,120,1e-5),m,3)
        except cv2.error:continue
        al=cv2.warpAffine(np.array(F[i]),w,(720*S//1,388*S) if 0 else (720,388),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
        # mouth numbers on the aligned face
        mx,my=MO[k];P=al[my-22:my+40,mx-48:mx+48].astype(int);dark=(P.sum(2)<150)&(P[...,2]<95);wh=(P.min(2)>150)
        col=np.where(dark.sum(0)+wh.sum(0)>1)[0];cand.append(dict(i=i,cc=cc,w=w,dark=int(dark.sum()),wh=int(wh.sum()),wid=int(np.ptp(col)) if len(col) else 0))
    out[k]=cand;cand=[c for c in cand if c['cc']>(.90 if k=='A' else .90)];print(k,len(cand),'aligned of',len(fr))
    T=[]
    for c in cand[::max(1,len(cand)//84)]:
        al=cv2.warpAffine(np.array(F[c['i']]),c['w'],(720,388),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP);mx,my=MO[k];p=cv2.resize(al[my-85:my+55,mx-85:mx+85],(170,140)).copy()
        cv2.putText(p,f"{c['i']} {c['cc']:.2f}",(2,11),0,.38,(0,255,255),1);T.append(p)
    while len(T)%14:T.append(np.zeros_like(T[0]))
    cv2.imwrite(f'al{k}.png',np.vstack([np.hstack(T[i:i+14]) for i in range(0,len(T),14)]))
pickle.dump(out,open('al.pkl','wb'))
