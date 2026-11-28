import base64,subprocess,os,sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1920,'height':1080})
    msgs=[];pg.on('console',lambda m:msgs.append(m.text));pg.on('pageerror',lambda e:msgs.append('ERR '+str(e)))
    pg.goto('file:///home/claude/anim/human/human.html')
    if sys.argv[1]=='shots':
        for t in [float(x) for x in sys.argv[2:]]:
            d=pg.evaluate(f"frame({t})");open(f's_{t}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    else:
        N=int(27*30);ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30','tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(N):
            d=pg.evaluate(f"frame({i/30})");ff.stdin.write(base64.b64decode(d.split(',')[1]))
        ff.stdin.close()
        if ff.wait()==0: os.rename('tmp.mp4','sample_human_vs_pip.mp4')
    print('\n'.join(msgs))
