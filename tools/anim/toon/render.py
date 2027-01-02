import sys,base64,subprocess,json
from playwright.sync_api import sync_playwright
E=json.load(open('tl.json'))['END']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/short1/page.html');g.evaluate('ready')
    if sys.argv[1]=='still':
        for t in sys.argv[2:]:open(f's{t}.jpg','wb').write(base64.b64decode(g.evaluate(f'frame({t})').split(',')[1]))
    else:
        i,n=int(sys.argv[1]),int(sys.argv[2]);N=int(E*30);ff=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p part{i}.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(N*i//n,N*(i+1)//n):ff.stdin.write(base64.b64decode(g.evaluate(f'frame({k/30})').split(',')[1]))
        ff.stdin.close();ff.wait()
