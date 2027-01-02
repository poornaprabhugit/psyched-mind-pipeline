import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
D=json.load(open('tl.json'));L=D['lines'];R=48000;N=int(D['END']*R);rg=np.random.default_rng(4)
W=json.loads(open('data.js').read()[8:])['words'];w=lambda i,q:next(x['s'] for x in W if x['id']==i and x['w'].lower().strip('.,!?')==q)
v=np.zeros(N);fx=np.zeros(N);mu=np.zeros(N)
def add(b,t,x,g=1):
    i=int(max(0,t)*R);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
for l in L.values():
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(l['ss']),'-to',str(l['to']),'-i',l['file'],'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
    rms=np.sqrt(np.mean(a[np.abs(a)>.02]**2));a*=.16/rms;n=480;a[:n]*=np.linspace(0,1,n);a[-2400:]*=np.linspace(1,0,2400);add(v,l['off']+l['ss'],a)
T=lambda d:np.arange(int(d*R))/R
def pl(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(12.566*f*t)*np.exp(-t*9))*np.exp(-t*8)*np.minimum(1,t*400)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def wh(d=.4,a=500,b=3000):t=T(d);return bp(rg.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2
def th(f=85):t=T(.35);return np.sin(6.283*(f*t+18*(1-np.exp(-t*22))/4))*np.exp(-t*13)
def pop(f=520):t=T(.13);return np.sin(6.283*(f*t+f*2.2*t*t))*np.exp(-t*26)
m=lambda n:440*2**((n-69)/12)
f=w('flip','flip')
add(fx,.02,pop(430),.3);add(fx,w('01','left'),pop(480),.25);add(fx,w('01','right'),pop(600),.25)
for k,z in(('three',67),('two',67),('one',67)):add(fx,L[k]['a'],pl(m(z),.4),.22);add(fx,L[k]['a'],th(90),.25)
add(fx,f-.05,wh(.6),.45);add(fx,f+.55,th(70),.6)
for z in(58,61,64):add(fx,f+.58,pl(m(z),.9),.17)
for k,q in((w('05','eyes'),520),(w('05','mouth'),640)):add(fx,k,pop(q),.25)
add(fx,w('07','turn')-.02,wh(.55),.3);add(fx,L['08']['a']-.05,wh(.4,400,2000),.3)
s=w('08','selfies')
for d in(0,.07):t=T(.05);add(fx,s+d,bp(rg.normal(size=len(t)),2000,9000)*np.exp(-t*90),.9)
add(fx,w('08','upside')-.05,wh(.45),.35);t=T(.5);add(fx,w('08','upside')+.35,np.sin(6.283*(200*t+9*np.sin(t*38)/6.283))*np.exp(-t*7),.3)
# light plucked bed, ~112 bpm
b=60/112/1;C=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];k=0
while k*b<D['END']-.4:
    c=C[(k//4)%4];add(mu,k*b,pl(m(c[0]-12),.5),.5 if k%2==0 else .2);add(mu,k*b+b/2,pl(m(c[(k%3)]+12),.35),.22);add(mu,k*b+b/2,pl(m(c[(k+1)%3]),.3),.18);k+=1
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same');mu*=.13*(1-.5*np.minimum(1,env/.05))
mu[-int(.6*R):]*=np.linspace(1,0,int(.6*R))
x=(v+fx*.55+mu).astype(np.float32);open('mix.raw','wb').write(x.tobytes())
subprocess.run('ffmpeg -y -v error -f f32le -ar 48000 -ac 1 -i mix.raw -af loudnorm=I=-14:TP=-1.5:LRA=8 -ar 48000 -ac 2 mix.wav'.split(),check=True)
