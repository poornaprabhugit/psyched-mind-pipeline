import json,os
A='/home/claude/psyched-mind-pipeline/assets/voice/';F=A+'2027-01-02-face/';C=A+'2027-01-02-count/'
L=[('01','M',F+'01',.15,"One of these faces is very wrong. Left, or right?"),('02','A',F+'02',.16,"Easy! They're both upside down."),('pick','M',C+'pick',.18,"Pick one, now!"),('three','M',C+'three',.22,""),('two','M',C+'two',.30,""),('one','M',C+'one',.30,""),('flip','M',C+'flip',.26,"And... flip!"),('04','A',F+'04',.34,"Whoa! What happened to her?"),('05','M',F+'05',.14,"Nothing! Her eyes and mouth were like that the whole time."),('06','A',F+'06',.12,"She looked fine!"),('07','M',F+'07',.24,"Your brain reads faces best the right way up. Turn one over, and it can miss what doesn't fit."),('08','A',F+'08',.22,"New rule: I only take selfies upside down!")]
P=dict(X=9,D=6,E=6,F=5,A=5,C=4,H=2,G=2,B=1)
t=0;lines={};words=[];cues=[];caps=[]
for id,who,f,gap,txt in L:
    w=json.load(open(f+'.words.json'));a0=w[0]['start'];t+=gap;off=t-a0;e=w[-1]['end']
    lines[id]=dict(who=who,a=t,b=off+e,file=f+'.mp3',off=off,ss=max(0,a0-.06),to=e+.12)
    W=[dict(id=id,w=x['w'],s=off+x['start'],e=off+x['end']) for x in w];words+=W
    c=[[x['start'],x['end'],x['value']] for x in json.load(open(f+'.mouth.json'))['mouthCues']] if os.path.exists(f+'.mouth.json') else [[a0,e,'D']]
    while len(c)>1: # calm pace: fold very short shapes into a neighbour
        i=min(range(len(c)),key=lambda i:(c[i][1]-c[i][0]))
        if c[i][1]-c[i][0]>=.13:break
        n=[j for j in(i-1,i+1) if 0<=j<len(c)];j=max(n,key=lambda j:-(c[j][1]-c[j][0]));k=c[i][2] if P[c[i][2]]>P[c[j][2]] else c[j][2]
        lo,hi=min(i,j),max(i,j);c[lo:hi+1]=[[c[lo][0],c[hi][1],k]]
    cues+=[[off+x,off+y,v,who] for x,y,v in c]
    if txt:
        T=txt.split();assert len(T)==len(W),(T,w);cur=[]
        for k,(tk,x) in enumerate(zip(T,W)):
            cur.append([tk,x['s'],x['e']]);left=len(T)-k-1
            if tk in('is',) and id=='01' or tk=='best' or tk[-1] in '.,!?:' and not(left==1 and len(cur)<3) or len(cur)>=3 and left!=1 and T[k+1]!='up.':caps.append(dict(who=who,w=cur));cur=[]
        if cur:caps.append(dict(who=who,w=cur))
    t=off+e
END=t+.55
for i,c in enumerate(caps):c['a']=c['w'][0][1]-.04;c['b']=min(c['w'][-1][2]+.25,caps[i+1]['w'][0][1]-.04 if i+1<len(caps) else END)
json.dump(dict(lines=lines,END=END),open('tl.json','w'),indent=1)
import subprocess,numpy as np
env=np.zeros(int(END*60)+60)
for l in lines.values():
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',l['file'],'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    e=np.sqrt(np.convolve(a**2,np.ones(1200)/1200,'same'))[::400];e=np.clip(e/np.percentile(e[e>.01],88),0,1.15)**.9
    i=int(round(l['off']*60))
    for k,z in enumerate(e):
        if 0<=i+k<len(env) and l['a']-.05<=(i+k)/60<=l['b']+.05:env[i+k]=max(env[i+k],z)
open('data.js','w').write('const D='+json.dumps(dict(lines=lines,words=words,cues=cues,caps=caps,END=END,env=[round(float(z),2) for z in env])))
print(END,{k:round(v['a'],2) for k,v in lines.items()});print([' '.join(x[0] for x in c['w']) for c in caps])
