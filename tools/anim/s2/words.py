"""words.py text voice.words.json -> words.js, one entry per spoken word of the script text"""
import json,sys,re
t=json.load(open(sys.argv[1]))['items'][0]['text'];W=json.load(open(sys.argv[2]))
n=lambda s:re.sub(r'[^a-z0-9]','',s.lower());out=[];i=0
for w in t.split():
    a=''; st=None
    while a!=n(w):
        x=W[i];i+=1
        if st is None:st=x['start']
        a+=n(x['w']);e=x['end']
        assert n(w).startswith(a),(w,a)
    out.append({'w':w,'start':st,'end':e})
open('words.js','w').write('const TEXT=%s,WORDS=%s;'%(json.dumps(t),json.dumps(out)));print(len(out),out[-1])
