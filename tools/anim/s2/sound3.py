"""Code-made music bed + sound effects timed to the scenes. sound.py info.json voice.mp3 out.wav"""
import sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
S=json.load(open(sys.argv[1]))['S'];R=48000;N=int(S['END']*R)+R//2;rg=np.random.default_rng(4)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[2],'-af','loudnorm=I=-15:TP=-2:LRA=9','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
fx=np.zeros(N);mu=np.zeros(N)
def add(b,t,x,g=1):
    i=int(max(0,t)*R);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
T=lambda d:np.arange(int(d*R))/R
def pluck(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t)*np.exp(-t*9)+.15*np.sin(18.85*f*t)*np.exp(-t*16))*np.exp(-t*8)*np.minimum(1,t*400)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def whoosh(d=.35,a=500,b=3500):t=T(d);return bp(rg.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2
def thud(f=85):t=T(.35);return np.sin(6.283*(f*t+18*(1-np.exp(-t*22))/4))*np.exp(-t*13)+bp(rg.normal(size=len(t)),120,900)*np.exp(-t*45)*.6
def popp(f=520):t=T(.13);return np.sin(6.283*(f*t+f*2.2*t*t))*np.exp(-t*26)
def rise(a,b,d):t=T(d);return np.sin(6.283*(a*t+(b-a)*t*t/2/d))*np.minimum(1,t*30)*np.minimum(1,(d-t)*20)*.6
def scratch():t=T(.42);return bp(rg.normal(size=len(t)),700,5000)*(np.sin(t*38)**2)*np.exp(-t*5)
m=lambda n:440*2**((n-69)/12)

W=json.loads(open('words.js').read().split('WORDS=')[1].split(',LINES=')[0]);nw=lambda x:''.join(q for q in x.lower() if q.isalnum())
def w(i,x):return next(q['start'] for q in W if q['id']==i and nw(q['w'])==nw(x))
def crash():t=T(1.1);return bp(rg.normal(size=len(t)),180,2200)*np.exp(-t*4)*np.minimum(1,t*18)*(.6+.4*np.sin(t*70))
def snip():t=T(.09);x=bp(rg.normal(size=len(t)),3000,12000)*np.exp(-t*60);return x
def step(f=150):t=T(.09);return np.sin(6.283*f*t)*np.exp(-t*45)
def boing(f=190):t=T(.5);return np.sin(6.283*(f*t+9*np.sin(t*38)/6.283))*np.exp(-t*7)
for k in (58,64,67,70):add(fx,.02,pluck(m(k),1.1),.28)
add(fx,0,thud(70),.6);add(fx,.12,whoosh(.3),.5)
for k,z in enumerate((84,86,88,86,83)):add(fx,.65+k*.22,np.sin(6.283*m(z)*T(.17))*np.sin(np.pi*T(.17)/.17)**2,.10);add(fx,w('hook','may'),pluck(m(76),.7),.32)
g=w('pass','gave');add(fx,S['pass']+.02,popp(480),.4);add(fx,g,whoosh(.5,400,2200),.3);add(fx,w('pass','Arjun'),popp(560),.45);add(fx,w('pass','giving'),whoosh(.5,400,2200),.3);add(fx,w('pass','Leo'),popp(660),.45)
for k in range(4):add(fx,w('pass','Arjun')+.3+k*.19,step(),.5);add(fx,S['walk']+.05+k*.19,step(170),.6)
q=w('walk','walked');add(fx,q-.1,scratch(),.7);add(fx,q+.05,boing(),.45);add(fx,q+.42,thud(80),.7)
add(fx,S['hurt'],popp(400),.45)
for k,z in enumerate((72,70,68,65)):add(fx,w('hurt','hurt')+k*.15,pluck(m(z),.35),.17)
d=w('closet','closet')+.3
for k in range(3):add(fx,S['closet']+k*.15,step(),.4)
add(fx,d,thud(110),1.0)
for k in range(12):
    if d+.8+k*.1<S['burst']:add(fx,d+.8+k*.1,thud(140+(k%3)*25),.28)
add(fx,S['burst'],crash(),.95);add(fx,S['burst'],thud(75),.6)
for k in range(9):add(fx,S['burst']+.2+k*.07,thud(90+(k*53)%90),.5)
add(fx,S['burst']+.86,pluck(m(91),.5),.45)
add(fx,w('test','Researchers'),popp(420),.4);add(fx,w('test','real'),boing(260),.25)
for k,z in enumerate((67,71,74)):add(fx,w('test','bad')-.12+k*.07,pluck(m(z),.5),.25)
add(fx,w('test','gifts')+.3,boing(120),.4)
add(fx,w('front','passed'),whoosh(.6,400,2000),.3);add(fx,w('front','right')+.12,thud(85),.6)
add(fx,w('scale','One'),popp(400),.35);add(fx,w('scale','Five'),popp(620),.35)
add(fx,w('guess','two'),rise(260,640,.4),.28);add(fx,w('guess','two')+.4,pluck(m(75),.6),.35)
for k in range(6):add(fx,S['said']+.1+k*.12,step(300),.18)
add(fx,w('said','one'),pluck(m(72),.8),.35);add(fx,w('said','one')+.1,pluck(m(76),.8),.35);add(fx,w('said','one')+.2,pluck(m(79),1),.4)
add(fx,S['why'],popp(500),.45)
for k in range(2):add(fx,w('say','more')+k*.78,boing(230),.28)
cu=w('yours','givers')+.15;add(fx,cu-.02,snip(),1.2);add(fx,cu+.07,snip(),1.4);add(fx,w('yours','gift'),thud(95),1.0)
add(fx,S['ring'],popp(380),.35);gr=w('ring',"grandma's");add(fx,gr,thud(62),.8)
for k in (57,60,63):add(fx,gr+.02,pluck(m(k),.9),.22)
add(fx,gr+.35,whoosh(.3),.35);add(fx,S['go']+.15,whoosh(.4),.35)
for k,z in enumerate((72,76,79,84,88,91)):add(fx,w('go','Let')+k*.1,pluck(m(z),1),.18)
add(fx,w('who','maybe')-.1,scratch(),.5);add(fx,w('who','first')+.1,scratch(),.55)
f=w('who','first')+.5
for k in (57,63,66,69):add(fx,f,pluck(m(k),1.3),.3)
add(fx,f,boing(170),.4);add(fx,f+.36,thud(70),.7)
add(fx,S['fin']+.05,whoosh(.35),.35);add(fx,S['fin']+.35,popp(480),.4);add(fx,S['keep'],popp(560),.45);add(fx,S['pas2'],popp(700),.45);add(fx,S['pas2']+.55,pluck(m(84),.8),.3)
S['b']=S['pass'];mute=[(q-.12,S['hurt']),(S['burst']-.05,S['test']),(S['said'],w('said','one')),(cu-.1,cu+.25),(gr,S['go']),(w('who','maybe')-.2,S['fin'])]
# bed: plucked, bouncy, minor tension -> major release after "Why"
b=60/112;t=0;i=0
A_=[(45,57,60,64),(41,57,60,65),(43,55,59,62),(40,56,59,64)];B_=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,60,65,69)]
while t<S['END']-.3:
    if t>=S['b'] and not any(x<=t<y for x,y in mute):
        ch=(B_ if t>=S['said'] else A_)[(i//8)%4];s=i%8
        if s in(0,4):add(mu,t,pluck(m(ch[0]),.7),.3 if S['scale']-.1<t<S['why'] else .9)
        if s in(2,5,6):add(mu,t,sum(pluck(m(q),.3) for q in ch[1:]),.26)
        if s in(1,3,7):add(mu,t,pluck(m(ch[1+(i*2+i//8)%3]+12),.25),.3)
        if s%2:add(mu,t,bp(rg.normal(size=int(.05*R)),6000,11000)*np.exp(-T(.05)*90),.25)
    t+=b/2;i+=1
V=np.zeros(N);V[:min(N,len(v))]=v[:N]
env=np.convolve(np.abs(V[::480]),np.ones(25)/25,'same');duck=1-.55*np.clip(np.interp(np.arange(N),np.arange(len(env))*480,env)*9,0,1)
mu*=.085*duck;out=V+fx*.17+mu;out=np.tanh(out*1.05)/1.05
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',sys.argv[3]],input=out.astype(np.float32).tobytes(),check=True)
