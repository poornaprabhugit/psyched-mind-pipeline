import numpy as np,wave,sys
SR=48000;dur=float(sys.argv[1]);n=int(dur*SR);t=np.arange(n)/SR
def mtof(m):return 440*2**((m-69)/12)
chords=[[48,55,64,71],[45,52,60,67],[41,48,57,64],[43,50,59,64]]  # Cmaj7 Am7 Fmaj7 G(add)
L=np.zeros(n);R=np.zeros(n);seg=4.0
for k in range(int(dur/seg)+2):
    ch=chords[k%4];s=int(k*seg*SR);e=min(n,int((k*seg+seg+1.5)*SR))
    if s>=n:break
    tt=np.arange(e-s)/SR;envp=np.minimum(1,tt/1.2)*np.minimum(1,np.maximum(0,(seg+1.5-tt))/1.5)
    for m in ch:
        f=mtof(m);L[s:e]+=envp*(np.sin(2*np.pi*f*1.002*tt)+0.3*np.sin(2*np.pi*2*f*tt))*0.05
        R[s:e]+=envp*(np.sin(2*np.pi*f*0.998*tt)+0.3*np.sin(2*np.pi*2*f*tt))*0.05
    # soft plucks (arpeggio)
    for j in range(8):
        ps=s+int(j*0.5*SR);m=ch[j%4]+12
        if ps>=n:break
        pl=min(n-ps,int(1.2*SR));pt=np.arange(pl)/SR;f=mtof(m)
        p=(np.sin(2*np.pi*f*pt)+0.25*np.sin(2*np.pi*3*f*pt))*np.exp(-pt/0.35)*0.035
        L[ps:ps+pl]+=p*(0.8 if j%2 else 1.0);R[ps:ps+pl]+=p*(1.0 if j%2 else 0.8)
# gentle lowpass + fade in/out
def lp(x,a=0.15):
    y=np.zeros_like(x);acc=0
    for i in range(0,len(x),1): pass
    return np.convolve(x,np.ones(6)/6,mode='same')
L=lp(L);R=lp(R);fade=np.minimum(1,t/2)*np.minimum(1,(dur-t)/3)
st=np.stack([L*fade,R*fade],1);st/=max(1e-9,np.abs(st).max());st*=0.5
with wave.open('music.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype(np.int16).tobytes())
print('ok',dur)
