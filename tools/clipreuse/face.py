# original cartoon face; eyes+mouth optionally turned 180 in place
def eye(cx,s):
    return f'''<g transform="translate({cx},262)"><path d="M-46,4 Q-4,-40 46,0 Q6,34 -46,4Z" fill="#fff"/><clipPath id="c{cx}{s}"><path d="M-46,4 Q-4,-40 46,0 Q6,34 -46,4Z"/></clipPath>
<g clip-path="url(#c{cx}{s})"><circle cx="0" cy="-2" r="21" fill="#3f7f8f"/><circle cx="0" cy="-2" r="11" fill="#111"/><circle cx="7" cy="-9" r="5" fill="#fff"/><path d="M-50,-4 Q-4,-50 50,-8 L50,-2 Q0,-34 -50,8Z" fill="#00000030"/></g>
<path d="M-50,6 Q-6,-46 50,-2" fill="none" stroke="#2a1712" stroke-width="8" stroke-linecap="round"/><path d="M-48,-14 Q-4,-60 46,-22" fill="none" stroke="#a8694f" stroke-width="4" stroke-linecap="round"/>
<path d="M-40,12 Q4,38 46,2" fill="none" stroke="#8a4f3c" stroke-width="3"/>
{"".join(f'<path d="M{x},{y} l{dx},{dy}" stroke="#2a1712" stroke-width="5" stroke-linecap="round"/>' for x,y,dx,dy in [(-44,-4,-12,-10),(-30,-18,-9,-13),(34,-16,8,-13),(46,-6,13,-9)])}
</g>'''
BROW='''<path d="M-54,-46 Q-6,-88 54,-52 Q0,-70 -54,-46Z" fill="#4a2a1c" stroke="#4a2a1c" stroke-width="5" stroke-linejoin="round"/>'''
MOUTH='''<path d="M-82,-16 Q-40,-34 0,-24 Q40,-34 82,-16 Q50,58 0,58 Q-50,58 -82,-16Z" fill="#c2343f"/><path d="M-66,-10 Q0,-18 66,-10 Q40,36 0,36 Q-40,36 -66,-10Z" fill="#5a1018"/><path d="M-64,-9 Q0,-18 64,-9 Q50,14 0,16 Q-50,14 -64,-9Z" fill="#fff"/>'''+''.join(f'<path d="M{x},-13 V{14-abs(x)*.12}" stroke="#d5d5dd" stroke-width="2"/>' for x in (-42,-22,0,22,42))+'<path d="M-30,31 Q0,16 30,31 Q0,40 -30,31Z" fill="#e0727a"/><path d="M-94,-26 Q-86,-18 -84,-8 M94,-26 Q86,-18 84,-8" stroke="#a8694f" stroke-width="4" fill="none" stroke-linecap="round"/>'
def face(bad,s):
    r=' rotate(180)' if bad else ''
    def turn(cx,cy,g):return f'<g transform="rotate({180 if bad else 0},{cx},{cy})">{g}</g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 540" width="480" height="540"><defs><linearGradient id="sk{s}" x1="0" x2="1"><stop offset="0" stop-color="#f3c3a0"/><stop offset=".6" stop-color="#eeb791"/><stop offset="1" stop-color="#d99a75"/></linearGradient></defs>
<path d="M84,300 Q40,60 240,46 Q440,60 396,300 Q410,400 372,420 L108,420 Q70,400 84,300Z" fill="#6b3a22"/>
<path d="M196,420 h88 v60 q70,14 104,60 H92 q34,-46 104,-60Z" fill="#dc9f7b"/><path d="M92,540 q34,-46 104,-60 q44,40 88,0 q70,14 104,60Z" fill="#2c6fb0"/>
<ellipse cx="108" cy="280" rx="20" ry="36" fill="#e3a680"/><ellipse cx="372" cy="280" rx="20" ry="36" fill="#d99a75"/>
<path d="M112,230 Q112,100 240,100 Q368,100 368,230 Q368,372 308,430 Q240,480 172,430 Q112,372 112,230Z" fill="url(#sk{s})"/>
<ellipse cx="152" cy="330" rx="34" ry="22" fill="#e8836f" opacity=".35"/><ellipse cx="328" cy="330" rx="34" ry="22" fill="#e8836f" opacity=".35"/>
<path d="M104,250 Q96,84 250,84 Q384,84 376,250 Q360,150 270,132 Q190,190 124,188 Q108,210 104,250Z" fill="#7d4629"/><path d="M270,132 Q200,120 130,178" stroke="#94593a" stroke-width="5" fill="none"/>
<path d="M232,262 Q222,310 214,326 Q222,342 240,340 Q258,342 266,326" fill="none" stroke="#b9755a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(176,268) scale(.9)">{BROW}</g><g transform="translate(304,268) scale(-.9,.9)">{BROW}</g>
{turn(176,262,f'<g transform="translate(176,262) scale(.92) translate(-176,-262)">'+eye(176,s)+'</g>')}{turn(304,262,'<g transform="translate(304,262) scale(-.92,.92) translate(-304,-262)">'+eye(304,s)+'</g>')}
{turn(240,393,f'<g transform="translate(240,384) scale(.76)">{MOUTH}</g>')}</svg>'''
if __name__=='__main__':
    for n,b in (('good',0),('bad',1)):open(n+'.svg','w').write(face(b,n))
    open('t.html','w').write('<body style="margin:0;background:#dfe7f5;display:flex">'+''.join(f'<div style="transform:rotate({a}deg)">{face(b,n+str(a))}</div>' for a in (180,0) for n,b in (('g',0),('b',1))))
