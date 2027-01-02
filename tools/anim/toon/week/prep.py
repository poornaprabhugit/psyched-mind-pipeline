import json,os,sys,subprocess,numpy as np
from lines import S
n=sys.argv[1];A='/home/claude/psyched-mind-pipeline/assets/voice/';F=A+f'2027-01-wk1-{n}/';C=A+'2027-01-02-count/'
GAP=json.load(open('gaps.json')).get(n,{})
P=dict(X=9,D=6,E=6,F=5,A=5,C=4,H=2,G=2,B=1);t=0;lines={};words=[];cues=[];caps=[]
for i,(who,txt) in enumerate(S[n]):
    id=f'{i+1:02d}';cnt=txt[0]=='#';f=C+txt[1:] if cnt else F+id;w=json.load(open(f+'.words.json'));a0=w[0]['start']
    gap=GAP.get(id,.28 if cnt else .15 if i else .12);t+=gap;off=t-a0;e=w[-1]['end']
    z=[]
    for y in w:
        u=y['w'].replace('\xa0',' ').split();d=(y['end']-y['start'])/max(1,len(u));z+=[dict(w=h,start=y['start']+d*r,end=y['start']+d*(r+1)) for r,h in enumerate(u)]
    w=z
    lines[id]=dict(who=who,a=t,b=off+e,file=f+'.mp3',off=off,ss=max(0,a0-.06),to=e+.12,cnt=txt[1:] if cnt else '')
    W=[dict(id=id,w=x['w'],s=off+x['start'],e=off+x['end']) for x in w];words+=W
    c=[[x['start'],x['end'],x['value']] for x in json.load(open(f+'.mouth.json'))['mouthCues']] if os.path.exists(f+'.mouth.json') else [[a0,e,'C']]
    if not os.path.exists(f+'.mouth.json'):print('NO MOUTH',id)
    while len(c)>1:
        k=min(range(len(c)),key=lambda i:(c[i][1]-c[i][0]))
        if c[k][1]-c[k][0]>=.13:break
        j=max([j for j in(k-1,k+1) if 0<=j<len(c)],key=lambda j:-(c[j][1]-c[j][0]));v=c[k][2] if P[c[k][2]]>P[c[j][2]] else c[j][2];lo,hi=min(k,j),max(k,j);c[lo:hi+1]=[[c[lo][0],c[hi][1],v]]
    cues+=[[off+x,off+y,v,who] for x,y,v in c]
    if not cnt:
        T=txt.split()
        if len(T)!=len(W):print('WORDS',id,T,[x['w'] for x in w]);T=[x['w'] for x in w]
        cur=[]
        for k,(tk,x) in enumerate(zip(T,W)):
            cur.append([tk,x['s'],x['e']]);left=len(T)-k-1
            if tk[-1] in '.,!?:' and not(left==1 and len(cur)<3) or len(cur)>=3 and left>1 and T[k+1][-1] not in '.,!?' or len(cur)>=4:caps.append(dict(who=who,w=cur));cur=[]
        if cur:caps.append(dict(who=who,w=cur))
    t=off+e
END=t+GAP.get('end',.6)
for i,c in enumerate(caps):c['a']=c['w'][0][1]-.04;c['b']=min(c['w'][-1][2]+.25,caps[i+1]['w'][0][1]-.04 if i+1<len(caps) else END)
env=np.zeros(int(END*60)+60)
for l in lines.values():
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',l['file'],'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    e=np.sqrt(np.convolve(a**2,np.ones(1200)/1200,'same'))[::400];e=np.clip(e/np.percentile(e[e>.01],88),0,1.15)**.9;i=int(round(l['off']*60))
    for k,z in enumerate(e):
        if 0<=i+k<len(env) and l['a']-.05<=(i+k)/60<=l['b']+.05:env[i+k]=max(env[i+k],z)
os.makedirs('out',exist_ok=True)
json.dump(dict(lines=lines,END=END),open(f'out/{n}.json','w'))
open(f'out/{n}.js','w').write('const D='+json.dumps(dict(lines=lines,words=words,cues=cues,caps=caps,END=END,env=[round(float(z),2) for z in env])))
print(n,round(END,1),{k:round(v['a'],1) for k,v in lines.items()})
