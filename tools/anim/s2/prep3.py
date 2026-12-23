"""prep3.py [fake] – join the separately recorded lines with timed pauses -> /tmp/voice.wav, words.js"""
import json,subprocess,sys,numpy as np
D='/home/claude/psyched-mind-pipeline/';J='2026-12-23-regift-v6';J4='2026-12-23-regift-v7';R=48000;fake=len(sys.argv)>1
GAP=dict(hook=.15,**{'pass':.0},walk=.8,closet=1.3,test=.0,front=.3,scale=.1,guess=.12,said=.4,say=.12,yours=.3,ring=.2,go=.35,who=.55,fin=.0)
import re;n=lambda s:re.sub('[^a-z0-9]','',s.lower())
t=.0;out=[];lines={};A=[]
ORDER='hook pass walk closet test front scale guess said say yours ring go who fin'.split();SRC={}
for jn in ('2026-12-23-regift-v6','2026-12-23-regift-v7','2026-12-23-regift-v8','2026-12-23-regift-v9','2026-12-23-regift-v10'):
    for q in json.load(open(D+f'jobs/{jn}/voice.json'))['items']:SRC[q['id']]=(jn,q)
for oid in ORDER:
    src,it=SRC[oid]
    i=it['id'];txt=it['text'].split()
    if fake:
        x=.05;W=[]
        for w in txt:d=.14+.04*len(w);W.append((w,x,x+d));x+=d+(.3 if w[-1] in '.?!,' else .02)
        a=np.zeros(int(x*R),np.float32);s0=0
    else:
        P=D+f'assets/voice/{src}/{i}';a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',P+'.mp3','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
        B=json.load(open(P+'.words.json'));W=[];k=0
        for w in txt:
            if not n(w):continue
            s='';st=B[k]['start']
            while s!=n(w):s+=n(B[k]['w']);e=B[k]['end'];k+=1;assert n(w).startswith(s),(i,w,s)
            W.append((w,st,e))
        s0=max(0,W[0][1]-.04);e0=W[-1][2]+.16;a=a[int(s0*R):int(e0*R)].copy();f=int(.05*R);a[-f:]*=np.linspace(1,0,f)
    if not fake:  # shorten pauses inside a line to at most .34 s
        cutt=0;W2=[W[0]]
        for (w0,s1,e1),(w1,s2,e2) in zip(W,W[1:]):
            g=s2-e1
            if g>.34:
                q=g-.34;x=int((e1-s0-cutt+.17)*R);y=x+int(q*R);f=240;l=a[:x].copy();r_=a[y:].copy();l[-f:]*=np.linspace(1,0,f);r_[:f]*=np.linspace(0,1,f);a=np.concatenate([l,r_]);cutt+=q
            W2.append((w1,s2-cutt,e2-cutt))
        W=W2
    lines[i]=round(t,3)
    for w,s,e in W:out.append(dict(w=w,id=i,start=round(t+s-s0,3),end=round(t+e-s0,3)))
    if not fake:
        v=a[np.abs(a)>.02];a=a*(.11/np.sqrt((v**2).mean()))
    A.append((t,a));last=out[-1]['end']
    if i=='closet':lines['burst']=round(last+.12,3)
    t=last+.1+GAP[i]
lines['hook']=0;lines['hurt']=lines['closet'];lines['why']=lines['say'];lines['END']=round(last+.75,3)
o=np.zeros(int((lines['END']+.2)*R),np.float32)
for s,a in A:q=int(s*R);a=a[:len(o)-q];o[q:q+len(a)]+=a
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','/tmp/voice.wav'],input=np.clip(o,-1,1).tobytes(),check=True)
open('words.js','w').write('const TEXT=%s,WORDS=%s,LINES=%s;'%(json.dumps(' '.join(w['w'] for w in out)),json.dumps(out),json.dumps(lines)))
sp=sum(w['end']-w['start'] for w in out);print(len(out),'words',lines['END'],'s; overall wpm',round(len(out)/lines['END']*60))
