"""preflight.py [final.mp4] – checks from memory/shorts-standard.md that a script can do. Run in tools/anim/s2 after prep4.py; exit 1 if anything fails."""
import json,sys,re,subprocess
raw=open('words.js').read();W=json.loads(raw.split('WORDS=')[1].split(',LINES=')[0]);L=json.loads(raw.split('LINES=')[1].split(';')[0]);bad=[];g={}
for w in W:g.setdefault(w['id'],[]).append(w)
end=L['END']
if not 40<=end<=56:bad.append(f'length {end:.1f} s (want 40-55)')
if not 95<=len(W)<=135:bad.append(f'{len(W)} words (want 100-130)')
for i,x in g.items():
    r=len(x)/(x[-1]['end']-x[0]['start'])*60
    if len(x)>4 and r>205:bad.append(f'{i}: {r:.0f} wpm – too fast')
    for a,b in zip(x,x[1:]):
        if b['start']-a['end']>.46:bad.append(f"{i}: {b['start']-a['end']:.2f} s pause after '{a['w']}'")
for a,b in zip(W,W[1:]):
    p=b['start']-a['end']
    if a['id']!=b['id'] and p>1.0:print(f"note: {p:.2f} s without voice after {a['id']} at {a['end']:.1f} s – needs a gag there")
if re.search(r'full (answer|video)|link(ed)? below',raw,re.I):bad.append('"full video" pointer in the voice')
if len(sys.argv)>1:
    f=sys.argv[1];q=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,duration','-of','json',f],capture_output=True,text=True).stdout)['streams']
    v=next(s for s in q if s['codec_type']=='video');a=next(s for s in q if s['codec_type']=='audio')
    if (v['width'],v['height'])!=(1080,1920):bad.append('not 1080x1920')
    if abs(float(v['duration'])-float(a['duration']))>.05:bad.append('audio and video lengths differ')
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-vf','blackdetect=d=0.05','-f','null','-'],capture_output=True,text=True).stderr
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
    if abs(I+14)>1:bad.append(f'loudness {I} LUFS')
    if 'black_start' in o:bad.append('black frames')
print('\n'.join('FAIL '+b for b in bad) or 'PASS – now do the by-eye checklist in memory/shorts-standard.md');sys.exit(bool(bad))
