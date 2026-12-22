"""Join voice parts: main (slowed) + comic pause after 'others.' + pause + end line -> /tmp/voice.wav, words.js"""
import json,subprocess,sys,numpy as np
D='/home/claude/psyched-mind-pipeline/';R=48000
def rd(f,sp):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'atempo={sp}','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
W=json.load(open(D+'assets/voice/2026-12-22-sample-regift/andrew.words.json'));a=rd(D+'assets/voice/2026-12-22-sample-regift/andrew.mp3',.88)
for w in W:w['start']/=.88;w['end']/=.88
FAKE=len(sys.argv)>1
if FAKE:
    t0=.1;F=[];b=np.zeros(R*4,np.float32)
    for w in "Oh and this one's for you Keep it or pass it on".split():F.append({'w':w,'start':t0,'end':t0+.22});t0+=.27
else:F=json.load(open(D+'assets/voice/2026-12-22-sample-regift-end/fin.words.json'));b=rd(D+'assets/voice/2026-12-22-sample-regift-end/fin.mp3',1)
i=next(k for k,w in enumerate(W) if w['w'].lower().startswith('others'));cut=(W[i]['end']+W[i+1]['start'])/2;G=1.35
burst=W[i]['end']+.1
for w in W[i+1:]:w['start']+=G;w['end']+=G
c=int(cut*R);off=W[-1]['end']+1.35;a=np.concatenate([a[:c],np.zeros(int(G*R),np.float32),a[c:]]);a=a[:int((W[-1]['end']+.25)*R)]
o=np.zeros(int(off*R)+len(b),np.float32);o[:len(a)]=a
rm=lambda x:np.sqrt(np.mean(x[np.abs(x)>.02]**2)) if (np.abs(x)>.02).any() else 1
o[int(off*R):]+=b*(1 if FAKE else rm(a)/rm(b))
for w in F:w['start']+=off;w['end']+=off
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','/tmp/voice.wav'],input=o.tobytes(),check=True)
J=lambda n:json.load(open(D+f'jobs/{n}/voice.json'))['items'][0]['text']
json.dump({'items':[{'text':J('2026-12-22-sample-regift')+' '+J('2026-12-22-sample-regift-end')}]},open('/tmp/t.json','w'));json.dump(W+F,open('/tmp/w.json','w'))
subprocess.run(['python3','words.py','/tmp/t.json','/tmp/w.json'],check=True);open('words.js','a').write(f'const BURST={burst:.3f};')
