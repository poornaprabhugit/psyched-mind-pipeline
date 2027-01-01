# lines -> scene.json + voice.wav; cues from rhubarb json if present, else a rough guess from the words
import json,subprocess,os,sys
H=os.path.dirname(os.path.abspath(__file__));V=H+'/../../assets/voice/2027-01-01-face-sample/'
t=.35;L=[];fl=[]
for i,w,g,hits in (('01','M',.15,['very','tell']),('02','A',.12,['easy','both']),('03','M',.6,['that'])):
    W=json.load(open(V+i+'.words.json'));r=f'{H}/cues/{i}.json'
    c=json.load(open(r))['mouthCues'] if os.path.exists(r) else [dict(start=x['start']+k*(x['end']-x['start'])/4,end=x['end'],value=v) for x in W for k,v in enumerate('BDCE')]
    d=W[-1]['end']+.1;L.append(dict(id=i,who=w,t=t,dur=d,cues=c,words=[dict(w=x['w'],s=t+x['start'],e=t+x['end']) for x in W],hits=[x['start'] for x in W if x['w'].lower() in hits]));fl.append((V+i+'.mp3',t));t+=d+g
json.dump(dict(end=t,lines=L),open(H+'/scene.json','w'));print('end',t,'frames',int(t*24))
a=sum([['-i',f] for f,_ in fl],[]);fc=';'.join(f'[{n}]adelay={int(s*1000)}:all=1[a{n}]' for n,(_,s) in enumerate(fl))+';'+''.join(f'[a{n}]' for n in range(len(fl)))+f'amix={len(fl)}:normalize=0,apad=whole_dur={t},loudnorm=I=-14:TP=-1.5[o]'
subprocess.run(['ffmpeg','-v','error','-y',*a,'-filter_complex',fc,'-map','[o]','-ar','48000','-t',str(t),H+'/voice.wav'],check=True)
