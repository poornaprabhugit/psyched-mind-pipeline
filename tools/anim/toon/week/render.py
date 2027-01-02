import sys,base64,subprocess,json
from playwright.sync_api import sync_playwright
n=sys.argv[1];E=json.load(open(f'out/{n}.json'))['END']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',n,e));g.goto(f'file://{__import__("os").getcwd()}/{'pageL' if n=='long' else 'page'}.html?n={n}');g.evaluate('ready')
    json.dump(g.evaluate('SCENE.ev||[]'),open(f'out/{n}.ev.json','w'))
    if sys.argv[2]=='still':
        from PIL import Image;import io
        T=[float(t) for t in sys.argv[3:]] or [E*(i+.5)/10 for i in range(10)];C=min(6,len(T));S=Image.new('RGB',(C*320,-(-len(T)//C)*569))
        for i,t in enumerate(T):S.paste(Image.open(io.BytesIO(base64.b64decode(g.evaluate(f'frame({t})').split(',')[1]))).resize((320,569)),(i%C*320,i//C*569))
        S.save(f'out/{n}.png')
    else:
        i,N=int(sys.argv[2]),int(sys.argv[3]);M=int(E*30);ff=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p out/{n}.p{i}.mp4'.split(),stdin=subprocess.PIPE)
        for k in range(M*i//N,M*(i+1)//N):ff.stdin.write(base64.b64decode(g.evaluate(f'frame({k/30})').split(',')[1]))
        ff.stdin.close();ff.wait()
