"""prep4.py [expand=1.3] – connected voice passages -> wider pitch movement (PSOLA) -> per-line slices with timed pauses -> /tmp/voice.wav, words.js"""
import json,subprocess,sys,re,numpy as np,parselmouth
from parselmouth.praat import call
D='/home/claude/psyched-mind-pipeline/';J=sys.argv[2] if len(sys.argv)>2 else '2026-12-23-regift-flow';R=48000;K=float(sys.argv[1]) if len(sys.argv)>1 else 1.3
# silence after each line (s); None = keep the narrator's own pause
GAP=dict(hook=.3,**{'pass':None},walk=.85,closet=1.12,test=None,front=.4,scale=None,guess=None,said=.5,say=None,yours=.45,ring=None,go=.6,who=.45,fin=0)
SLOW=dict(front=1.35,hook=1.06,scale=1.06,yours=1.06)
import os
if os.path.exists(D+f'jobs/{J}/timing.json'):_c=json.load(open(D+f'jobs/{J}/timing.json'));GAP=_c['gap'];SLOW=_c['slow']
n=lambda s:re.sub('[^a-z0-9]','',s.lower())
def sd(s):
    f=s.to_pitch(.01,70,400).selected_array['frequency'];f=f[f>0];q=12*np.log2(f/np.median(f));q=q[abs(q)<14];return q.std()
def widen(a):
    s=parselmouth.Sound(a.astype(np.float64),R);m=call(s,'To Manipulation',.01,70,350);pt=call(m,'Extract pitch tier');N=call(pt,'Get number of points')
    P=[(call(pt,'Get time from index',i+1),call(pt,'Get value at index',i+1)) for i in range(N)];med=np.median([f for _,f in P])
    call(pt,'Remove points between',0,s.duration)
    for t,f in P:
        q=12*np.log2(f/med);q=float(np.clip(q*K,-9,11));call(pt,'Add point',t,float(med*2**(q/12)))
    call([pt,m],'Replace pitch tier');o=call(m,'Get resynthesis (overlap-add)');return o.values[0][:len(a)].astype(np.float32),sd(s),sd(o)
t=0;out=[];lines={};A=[];B0=[];B1=[]
for it in json.load(open(D+f'jobs/{J}/voice.json'))['items']:
    P=D+f"assets/voice/{J}/{it['id']}";a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P+'.mp3','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    a,x0,x1=widen(a);B0.append(x0);B1.append(x1);v=a[np.abs(a)>.02];a=a*(.11/np.sqrt((v**2).mean()))
    B=json.load(open(P+'.words.json'));k=0;LN=[]
    for i,txt in it['lines']:
        W=[]
        for w in txt.split():
            s='';st=B[k]['start']
            while s!=n(w):s+=n(B[k]['w']);e=B[k]['end'];k+=1;assert n(w).startswith(s),(i,w,s)
            W.append((w,st,e))
        LN.append((i,W))
    for q,(i,W) in enumerate(LN):
        s0=max(0,W[0][1]-.05);own=(LN[q+1][1][0][1]-W[-1][2]) if q+1<len(LN) else 0
        e0=W[-1][2]+min(.2,max(.06,own-.05) if q+1<len(LN) else .2);b=a[int(s0*R):int(e0*R)].copy();f=int(.03*R);b[-f:]*=np.linspace(1,0,f);b[:240]*=np.linspace(0,1,240)
        if i in SLOW:  # stretch a rushed line without touching its pitch
            x=SLOW[i];b=call(parselmouth.Sound(b.astype(np.float64),R),'Lengthen (overlap-add)',70,350,x).values[0].astype(np.float32);W=[(w,s0+(s-s0)*x,s0+(e-s0)*x) for w,s,e in W]
        cutt=0;W2=[W[0]]  # pauses inside a line: at most .42 s
        for (_,_,e1),(w1,s2,e2) in zip(W,W[1:]):
            h=s2-e1
            if h>.42:
                x=int((e1-s0-cutt+.21)*R);y=x+int((h-.42)*R);l=b[:x].copy();r=b[y:].copy();l[-240:]*=np.linspace(1,0,240);r[:240]*=np.linspace(0,1,240);b=np.concatenate([l,r]);cutt+=h-.42
            W2.append((w1,s2-cutt,e2-cutt))
        W=W2
        lines[i]=round(t,3)
        for w,s,e in W:out.append(dict(w=w,id=i,start=round(t+s-s0,3),end=round(t+e-s0,3)))
        A.append((t,b));last=out[-1]['end'];g=GAP.get(i)
        if i=='closet':lines['burst']=round(last+.12,3)
        t=last+(max(.15,min(.5,own)) if g is None else g)
lines.update(hook=0,END=round(last+.8,3))
if 'closet' in lines:lines.update(hurt=lines['closet'],why=lines['say'])
o=np.zeros(int((lines['END']+.3)*R),np.float32)
for s,b in A:q=int(s*R);b=b[:len(o)-q];o[q:q+len(b)]+=b
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','/tmp/voice.wav'],input=np.clip(o,-1,1).tobytes(),check=True)
open('words.js','w').write('const TEXT=%s,WORDS=%s,LINES=%s;'%(json.dumps(' '.join(w['w'] for w in out)),json.dumps(out),json.dumps(lines)))
g={}
for w in out:g.setdefault(w['id'],[]).append(w)
print({i:round(len(x)/(x[-1]['end']-x[0]['start'])*60) for i,x in g.items()});print('pitch SD (semitones) before %.2f after %.2f'%(np.mean(B0),np.mean(B1)),'length',lines['END'])
