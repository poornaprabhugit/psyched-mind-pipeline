import json,os
from lines import S,LONG
R='/home/claude/psyched-mind-pipeline/'
V={'M':("en-US-EmmaMultilingualNeural","+6%","+6Hz"),'A':("en-US-AndrewMultilingualNeural","+4%","+0Hz")}
def job(n,L):
    os.makedirs(R+'jobs/'+n,exist_ok=True)
    json.dump({"volume":"+40%","items":[dict(id=f"{i+1:02d}",text=t,voice=V[w][0],rate=V[w][1],pitch=V[w][2]) for i,(w,t) in enumerate(L) if t[0]!='#']},open(R+f'jobs/{n}/voice.json','w'),indent=1)
for k,v in S.items():job('2027-01-wk1-'+k,v)
job('2027-01-wk1-long',[(a,b) for a,b,c in LONG])
print(len(LONG),sum(len(b.split()) for a,b,c in LONG))
