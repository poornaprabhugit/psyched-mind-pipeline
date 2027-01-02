import json,subprocess,sys,numpy as np
from scipy.signal import butter,sosfilt
n=sys.argv[1];D=json.load(open(f'out/{n}.json'));L=D['lines'];EV=json.load(open(f'out/{n}.ev.json'));R=48000;N=int(D['END']*R);rg=np.random.default_rng(4)
v=np.zeros(N);fx=np.zeros(N);mu=np.zeros(N)
def add(b,t,x,g=1):
    i=int(max(0,t)*R);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
for l in L.values():
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(l['ss']),'-to',str(l['to']),'-i',l['file'],'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    a*=.16/np.sqrt(np.mean(a[np.abs(a)>.02]**2));a[:480]*=np.linspace(0,1,480);a[-2400:]*=np.linspace(1,0,2400);add(v,l['off']+l['ss'],a)
T=lambda d:np.arange(int(d*R))/R
def pl(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t)*np.exp(-t*9))*np.exp(-t*8)*np.minimum(1,t*400)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def wh(d=.45,a=500,b=3000):t=T(d);return bp(rg.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2
def th(f=80):t=T(.35);return np.sin(6.283*(f*t+18*(1-np.exp(-t*22))/4))*np.exp(-t*13)
m=lambda k:440*2**((k-69)/12);z=lambda d:np.exp(-T(d)*0)
def snd(k):
    if k=='pop':t=T(.13);return .3*np.sin(6.283*(480*t+1050*t*t))*np.exp(-t*26)
    if k=='whoosh':return .42*wh()
    if k=='slide':return .35*wh(.5,300,1600)
    if k=='thud':return .7*th()
    if k=='ding':
        x=np.zeros(int(1.1*R));
        for i,q in enumerate((72,76,79)):y=pl(m(q),.9);x[int(i*.07*R):int(i*.07*R)+len(y)]+=.22*y
        return x
    if k=='rise':t=T(.6);return .22*np.sin(6.283*(240*t+330*t*t))*np.minimum(1,t*30)*np.minimum(1,(.6-t)*20)
    if k=='boing':t=T(.5);return .34*np.sin(6.283*(200*t+9*np.sin(t*38)/6.283))*np.exp(-t*7)
    if k=='scratch':t=T(.4);return .5*bp(rg.normal(size=len(t)),700,5000)*np.sin(t*38)**2*np.exp(-t*5)
    if k=='honk':t=T(.5);return .16*(np.sign(np.sin(6.283*350*t))+np.sign(np.sin(6.283*440*t)))*((t<.16)|(t>.22))*np.minimum(1,(.5-t)*20)
for t,k in EV:add(fx,t,snd(k))
for l in L.values():
    if l['cnt']:add(fx,l['a'],pl(m(67),.4),.22);add(fx,l['a'],th(90),.25)
K={'gray':(108,[(62,65,69),(58,62,65),(60,64,67),(65,69,72)]),'ark':(116,[(60,64,67),(65,69,72),(67,71,74),(60,64,67)]),'seven':(120,[(57,60,64),(65,69,72),(60,64,67),(67,71,74)]),'pen':(104,[(64,67,71),(60,64,67),(67,71,74),(62,66,69)]),'table':(112,[(65,69,72),(62,65,69),(58,62,65),(60,64,67)]),'bear':(118,[(60,63,67),(56,60,63),(63,67,70),(58,62,65)])}
bpm,C=K.get(n,(100,[(60,64,67),(57,60,64),(65,69,72),(67,71,74)]));b=60/bpm;k=0
while k*b<D['END']-.4:
    c=C[(k//4)%4];add(mu,k*b,pl(m(c[0]-12),.5),.5 if k%2==0 else .2);add(mu,k*b+b/2,pl(m(c[(k%3)]+12),.35),.22);add(mu,k*b+b/2,pl(m(c[(k+1)%3]),.3),.18);k+=1
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same');mu*=.13*(1-.5*np.minimum(1,env/.05));e=int(.6*R);mu[-e:]*=np.linspace(1,0,e)
open(f'out/{n}.raw','wb').write((v+fx*.55+mu).astype(np.float32).tobytes())
subprocess.run(f'ffmpeg -y -v error -f f32le -ar 48000 -ac 1 -i out/{n}.raw -af loudnorm=I=-14:TP=-1.5:LRA=8 -ar 48000 -ac 2 out/{n}.wav'.split(),check=True)
