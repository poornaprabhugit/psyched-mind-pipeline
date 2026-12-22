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
# sting at frame 0
for k in (58,64,67,70):add(fx,.02,pluck(m(k),1.1),.30)
add(fx,0,thud(70),.7);add(fx,S['b']-.12,whoosh(),.5);add(fx,S['b']+.1,thud(60),.55);add(fx,S['h'],popp(400),.5);add(fx,S['h']+.12,popp(560),.45)
for k,q in enumerate((72,70,68,65)):add(fx,S['h']+.7+k*.16,pluck(m(q),.35),.16)
add(fx,S['cl']+.1,whoosh(.5),.35);add(fx,S['cldoor'],thud(110),.9)
for k in range(5):add(fx,S['others']+k*.09,thud(130+k*20),.45*(.75**k))
add(fx,S['r'],whoosh(.4),.4);add(fx,S['r']+.15,popp(480),.4);add(fx,S['r']+.4,popp(620),.4)
add(fx,S['two'],rise(260,640,.6),.28);add(fx,S['two']+.55,pluck(m(76),.6),.35);add(fx,S['one'],rise(260,420,.45),.28);add(fx,S['one']+.45,pluck(m(79),.8),.4)
for d in (.1,1.0,2.3):add(fx,S['real']+d,popp(500+d*90),.4)
add(fx,S['real']+.4,whoosh(.6,400,2000),.3);add(fx,S['real']+1.8,whoosh(.6,400,2000),.3)
add(fx,S['same']+.1,popp(430),.4);add(fx,S['lot'],popp(660),.4);add(fx,S['lot']+.12,pluck(m(84),.7),.3)
add(fx,S['stamp'],thud(95),1.0);add(fx,S['yours']+.05,popp(500),.4);add(fx,S['pass'],popp(640),.4);add(fx,S['sm'],popp(380),.4)
add(fx,S['but']+.15,whoosh(.4),.35)
for k,q in enumerate((72,76,79,84)):add(fx,S['safe']+k*.09,pluck(m(q),.9),.2)
add(fx,S['may']-.15,scratch(),.55);add(fx,S['first']+.1,scratch(),.6)
for k in (57,63,66,69):add(fx,S['first']+.55,pluck(m(k),1.4),.32)
add(fx,S['first']+.55,thud(65),.8)
for j,k in enumerate((60,64,67,72)):add(fx,S['END']-1.25+j*.1,pluck(m(k),1.2),.3)
add(fx,S['END']-.4,whoosh(.4,600,5000),.4)
add(fx,S['imag'],popp(450),.4);add(fx,S['guess'],popp(330),.5)
def crash():t=T(1.1);return bp(rg.normal(size=len(t)),200,4500)*np.exp(-t*5)*(.6+.4*np.sin(t*70))
add(fx,S['burst'],crash(),1.3);add(fx,S['burst'],thud(60),1.1)
for k in range(9):add(fx,S['burst']+.2+k*.07,thud(90+(k*53)%90),.5)
add(fx,S['burst']+.86,pluck(m(91),.5),.45)
add(fx,S['fin']+.05,whoosh(.35),.35);add(fx,S['fin']+.35,popp(480),.4);add(fx,S['keep'],popp(560),.45);add(fx,S['pas2'],popp(700),.45);add(fx,S['END']-.95,rise(300,520,.5),.25)
# bed: plucked, bouncy, minor tension -> major release after "Why"
b=60/112;t=0;i=0
A_=[(45,57,60,64),(41,57,60,65),(43,55,59,62),(40,56,59,64)];B_=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,60,65,69)]
while t<S['END']-.3:
    if S['b']<=t<S['who']-.1 and not S['burst']-.05<t<S['r'] or t>=S['fin']:
        ch=(B_ if t>=S['why'] else A_)[(i//8)%4];s=i%8
        if s in(0,4):add(mu,t,pluck(m(ch[0]),.7),.9)
        if s in(2,5,6):add(mu,t,sum(pluck(m(q),.3) for q in ch[1:]),.26)
        if s in(1,3,7):add(mu,t,pluck(m(ch[1+(i*2+i//8)%3]+12),.25),.3)
        if s%2:add(mu,t,bp(rg.normal(size=int(.05*R)),6000,11000)*np.exp(-T(.05)*90),.25)
    t+=b/2;i+=1
V=np.zeros(N);V[:min(N,len(v))]=v[:N]
env=np.convolve(np.abs(V[::480]),np.ones(25)/25,'same');duck=1-.55*np.clip(np.interp(np.arange(N),np.arange(len(env))*480,env)*9,0,1)
mu*=.085*duck;out=V+fx*.17+mu;out=np.tanh(out*1.05)/1.05
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-ac','2',sys.argv[3]],input=out.astype(np.float32).tobytes(),check=True)
