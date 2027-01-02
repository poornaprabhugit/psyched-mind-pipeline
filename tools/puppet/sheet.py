import cv2,numpy as np
c=cv2.VideoCapture('/mnt/user-data/uploads/fb6a10b6-1000180201.mp4');fps=c.get(5);print(fps,c.get(7));F=[]
while 1:
    r,f=c.read()
    if not r:break
    F.append(f[704:1092])
np.save('/tmp/F.npy',np.array(F[:int(47.8*fps)]))
for n,x0 in (('A',0),('M',330)):
    T=[]
    for k in range(0,int(47.5*3)):
        f=F[int(k/3*fps)][:,x0:x0+390];f=cv2.resize(f[30:330],(195,150));cv2.putText(f,f'{k/3:.1f}',(3,14),0,.45,(0,255,255),1);T.append(f)
    while len(T)%13:T.append(np.zeros_like(T[0]))
    cv2.imwrite(f'pup/{n}.png',np.vstack([np.hstack(T[i:i+13]) for i in range(0,len(T),13)]))
