"""Render one cast-v2 Short. render.py still t1,t2.. | render.py video out.mp4"""
import sys,base64,subprocess,json,math,os
from multiprocessing import Process
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__));PG='file://'+D+'/'+os.environ.get('PAGE','regift3.html')
def op(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(PG);g.wait_for_function('window.READY');return b,g
fr=lambda g,t:base64.b64decode(g.evaluate("t=>{draw(t);return v.toDataURL('image/jpeg',.93).split(',')[1]}",t))
def part(a,b,o):
    with sync_playwright() as p:
        br,g=op(p);f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        for i in range(a,b):f.stdin.write(fr(g,i/30))
        f.stdin.close();f.wait();br.close()
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=op(p);I=g.evaluate('INFO()');print(json.dumps(I))
        if sys.argv[1]=='still':
            for t in sys.argv[2].split(','):open(f'/tmp/st_{float(t):05.2f}.jpg','wb').write(fr(g,float(t)))
        b.close()
    if sys.argv[1]=='video':
        n=math.ceil(I['S']['END']*30);o=sys.argv[2];h=n//2
        ps=[Process(target=part,args=(0,h,'/tmp/p0.mp4')),Process(target=part,args=(h,n,'/tmp/p1.mp4'))];[q.start() for q in ps];[q.join() for q in ps]
        open('/tmp/l.txt','w').write("file '/tmp/p0.mp4'\nfile '/tmp/p1.mp4'\n")
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/l.txt','-c','copy',o],check=True)
