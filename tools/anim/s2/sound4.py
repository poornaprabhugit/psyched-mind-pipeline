"""Code-made music bed + sound effects timed to the scenes. sound4.py info.json voice.wav out.wav events.py – events.py adds fx and sets BED0, MAJ, QUIET, mute"""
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
exec(open(sys.argv[4]).read())
# bed: plucked, bouncy, minor tension -> major release after "Why"
b=60/112;t=0;i=0
A_=[(45,57,60,64),(41,57,60,65),(43,55,59,62),(40,56,59,64)];B_=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,60,65,69)]
while t<S['END']-.3:
    if t>=BED0 and not any(x<=t<y for x,y in mute):
        ch=(B_ if t>=MAJ else A_)[(i//8)%4];s=i%8
        if s in(0,4):add(mu,t,pluck(m(ch[0]),.7),.3 if QUIET[0]<t<QUIET[1] else .9)
        if s in(2,5,6):add(mu,t,sum(pluck(m(q),.3) for q in ch[1:]),.26)
        if s in(1,3,7):add(mu,t,pluck(m(ch[1+(i*2+i//8)%3]+12),.25),.3)
        if s%2:add(mu,t,bp(rg.normal(size=int(.05*R)),6000,11000)*np.exp(-T(.05)*90),.25)
    t+=b/2;i+=1
V=np.zeros(N);V[:min(N,len(v))]=v[:N]
env=np.convolve(np.abs(V[::480]),np.ones(25)/25,'same');duck=1-.55*np.clip(np.interp(np.arange(N),np.arange(len(env))*480,env)*9,0,1)
mu*=.085*duck;out=V+fx*.17+mu;out=np.tanh(out*1.05)/1.05
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',sys.argv[3]],input=out.astype(np.float32).tobytes(),check=True)
