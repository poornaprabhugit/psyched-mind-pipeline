import cv2,numpy as np
F=np.load('/tmp/F.npy',mmap_mode='r')
# base frame index + eye/nose region (x0,y0,x1,y1) and mouth centre, in strip coordinates
B={'A':dict(f=int(21.2*24),x=(0,390)),'M':dict(f=int(20.3*24),x=(330,720))}
R={'A':[(11.1,12.7),(18.4,22.1),(28.8,29.6),(41.1,42.9),(46.2,47.6),(4.0,5.5),(9.5,9.9)],'M':[(0,.35),(2.2,4.4),(12.7,14.2),(19.2,21.4),(31,33.1),(36.6,37.9),(44.9,46.2)]}
if __name__=='__main__':
    for k in 'AM':
        b=np.array(F[B[k]['f']]);x0,x1=B[k]['x'];c=cv2.resize(b[:,x0:x1],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC)
        for i in range(0,390,30):
            cv2.line(c,(i*3,0),(i*3,1164),(0,255,255),1);cv2.putText(c,str(i+x0),(i*3+2,12),0,.4,(0,255,0),1);cv2.line(c,(0,i*3),(1170,i*3),(0,255,255),1);cv2.putText(c,str(i),(2,i*3+12),0,.4,(0,255,0),1)
        cv2.imwrite(f'base{k}.png',c)
