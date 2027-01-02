// "2.5D" Arjun + Maya: 2D canvas with soft light, head turns (yaw/pitch) and talking mouths. Head centre = 0,0.
const RICH=(()=>{let c,T=0;const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,t)=>a+(b-a)*t;
const rnd=s=>()=>{s=(s*16807)%2147483647;return s/2147483647};
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mx=(a,b,t)=>{a=hex(a);b=hex(b);return'#'+a.map((v,i)=>Math.round(mix(v,b[i],t)).toString(16).padStart(2,'0')).join('')};
const blur=(b,f)=>{c.save();c.filter=`blur(${b}px)`;f();c.restore()};
const E=(x,y,a,b,f,r=0)=>{c.beginPath();c.ellipse(x,y,Math.abs(a),Math.abs(b),r,0,7);c.fillStyle=f;c.fill()};
const S=(w,s)=>{c.lineWidth=w;c.strokeStyle=s;c.lineCap=c.lineJoin='round';c.stroke()};
// solid form: base colour, shade on the far side, glow on the light side, cool rim
function vol(path,col,o={}){const [x0,y0,x1,y1]=o.box,w=x1-x0,h=y1-y0,d=o.d||.45;c.save();path();c.clip();
 const g=c.createRadialGradient(x0+w*.34,y0+h*.28,Math.min(w,h)*.08,x0+w*.45,y0+h*.45,Math.max(w,h)*.78);g.addColorStop(0,mx(col,o.hi||'#ffffff',o.h||.2));g.addColorStop(.42,col);g.addColorStop(1,mx(col,o.lo||'#1a0a2e',d));c.fillStyle=g;c.fillRect(x0-40,y0-40,w+80,h+80);
 blur(o.b||9,()=>{c.translate(-(o.b||9)*.5,-(o.b||9)*.6);path();S((o.b||9)*1.7,`rgba(25,8,40,${o.ao||.3})`)});
 if(o.rim!==0)blur(3,()=>{const q=c.createLinearGradient(x0+w*.62,0,x1,0);q.addColorStop(0,'rgba(130,170,255,0)');q.addColorStop(1,`rgba(150,190,255,${o.rim||.55})`);path();S(8,q)});
 if(o.in)o.in();c.restore()}
// tapered lock of hair through points
function lock(p,w,col,hi){const n=p.length-1,L=[],R=[];for(let i=0;i<=n;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(n,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/l,ny=(b[0]-a[0])/l,q=i/n,t=w*(.55+.9*Math.sin(Math.PI*Math.min(1,q*.75+.18)))*(1-q*q*.75);L.push([p[i][0]+nx*t,p[i][1]+ny*t]);R.unshift([p[i][0]-nx*t,p[i][1]-ny*t])}
 const sm=(a,m)=>{if(m)c.moveTo(...a[0]);else c.lineTo(...a[0]);for(let i=1;i<a.length-1;i++)c.quadraticCurveTo(a[i][0],a[i][1],(a[i][0]+a[i+1][0])/2,(a[i][1]+a[i+1][1])/2);c.lineTo(...a[a.length-1])};
 c.beginPath();sm(L,1);sm(R);c.closePath();c.fillStyle=col;c.fill();
 if(hi){c.beginPath();const k=p.map((q,i)=>[q[0]+(L[i][0]-q[0])*.45,q[1]+(L[i][1]-q[1])*.45]);sm(k,1);S(Math.max(1,w*.28),hi)}}
const K={A:{skin:'#BE8257',lid:'#A66C46',lip:'#96564A',iris:'#5E3219',hair:'#17110F',hl:'#6A5146',top:'#F1E8DA',jac:'#2F5D4A'},M:{skin:'#EFB690',lid:'#CF8A6C',lip:'#C4405A',iris:'#7A451F',hair:'#3E2013',hl:'#B9743F',top:'#FBF4EA',jac:'#1F2D6B'}};
const R0=112;
function draw(ctx,t,who,x,y,s,o){c=ctx;T=t;const k=K[who],M=who=='M',ph=M?2.1:.4;c.save();c.translate(x,y);c.scale(s,s);
 const br=Math.sin(t*2.1+ph)*2.2,yaw=(o.yaw||0)+Math.sin(t*1.1+ph)*.035,pit=(o.pitch||0)+Math.sin(t*.9+ph)*.02,hop=-(o.jump||0);c.translate(0,hop);
 const hx=yaw*22,hy=br*.6+pit*-10;
 if(M){c.save();c.translate(hx*.5,hy);hairBack(k,yaw);c.restore()}
 body(k,M,br,yaw);
 c.save();c.translate(hx,hy);c.translate(0,110);c.rotate((o.tilt||0)+Math.sin(t*1.3+ph)*.012);c.translate(0,-110);head(k,M,o,yaw,pit,ph);c.restore();
 if(M)scarf(br);
 for(const sd of [-1,1]){const h=sd<0?o.L:o.R;if(h)armUp(k,M,sd,h,br)}
 c.restore()}
function body(k,M,br,yaw){const W=M?134:164,sh=M?182:176;
 const nk=()=>{c.beginPath();const n=M?30:41;c.moveTo(-n,70);c.bezierCurveTo(-n,130,-n-2,160,-n-16,200);c.lineTo(n+16,200);c.bezierCurveTo(n+2,160,n,130,n,70);c.closePath()};vol(nk,k.skin,{box:[-54,60,54,205],d:.48,rim:.25});blur(12,()=>E(5+yaw*8,122,50,24,'rgba(80,25,20,.55)'));
 const fold=a=>blur(4,()=>{for(const q of a){c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[2],q[3],q[4],q[5]);S(6,'rgba(8,5,30,.34)')}});
 // inner top: fine-knit turtleneck (Arjun) / silk blouse (Maya)
 const tp=()=>{c.beginPath();c.moveTo(-78,178+br);c.lineTo(-86,470);c.lineTo(86,470);c.lineTo(78,178+br);c.quadraticCurveTo(0,M?200:214,-78,178+br);c.closePath()};
 vol(tp,k.top,{box:[-88,185,88,470],d:.34,h:.3,lo:'#3a2a5a',b:12,rim:0,in:()=>{if(!M){c.globalAlpha=.16;for(let i=-9;i<10;i++){c.beginPath();c.moveTo(i*9,200);c.lineTo(i*9.4,470);S(1.6,'#5a4030')}c.globalAlpha=1}}});
 if(!M){const cn=()=>{c.beginPath();c.moveTo(-50,146+br);c.quadraticCurveTo(0,166+br,50,146+br);c.quadraticCurveTo(58,186+br,64,210+br);c.quadraticCurveTo(0,236+br,-64,210+br);c.quadraticCurveTo(-58,186+br,-50,146+br);c.closePath()};vol(cn,k.top,{box:[-64,144,64,232],d:.34,h:.32,lo:'#3a2a5a',b:8,rim:.2,in:()=>{c.globalAlpha=.2;for(let i=-9;i<10;i++){c.beginPath();c.moveTo(i*6,146);c.lineTo(i*7.4,236);S(1.6,'#5a4030')}c.globalAlpha=1;blur(5,()=>{c.beginPath();c.moveTo(-50,150+br);c.quadraticCurveTo(0,170+br,50,150+br);S(9,'rgba(60,25,30,.35)')})}})}
 // tailored blazer
 for(const q of [-1,1]){const jp=()=>{c.beginPath();c.moveTo(q*50,(M?184:170)+br);c.quadraticCurveTo(q*W*.7,sh+4+br,q*(W-6),sh+30+br);c.quadraticCurveTo(q*(W+12),sh+44+br,q*(W+18),sh+92+br);c.lineTo(q*(W+30),470);c.lineTo(q*16,470);c.quadraticCurveTo(q*30,350,q*72,214+br);c.closePath()};
  vol(jp,k.jac,{box:q<0?[-W-32,165,-10,470]:[10,165,W+32,470],d:q<0?.38:.55,h:q<0?.22:.09,b:12,in:()=>{fold([[q*(W-10),262,q*(W-26),330,q*(W-16),440]]);c.globalAlpha=.10;const r=rnd(8);for(let i=0;i<240;i++){const a=r()*(W+30)*q,b=180+r()*290;c.beginPath();c.moveTo(a,b);c.lineTo(a+5,b+5);S(1,r()<.5?'#fff':'#000')}c.globalAlpha=1;c.beginPath();c.moveTo(q*(W-4),sh+32+br);c.quadraticCurveTo(q*(W-18),sh+70,q*(W-14),470);S(1.8,'rgba(5,5,25,.45)')}});
  const lp=()=>{c.beginPath();c.moveTo(q*44,(M?180:164)+br);c.lineTo(q*84,(M?186:176)+br);c.lineTo(q*106,238+br);c.lineTo(q*88,246+br);c.lineTo(q*102,262+br);c.quadraticCurveTo(q*74,370,q*18,470);c.quadraticCurveTo(q*34,330,q*44,(M?180:164)+br);c.closePath()};
  blur(6,()=>{c.translate(4,6);lp();c.fillStyle='rgba(5,10,20,.5)';c.fill()});vol(lp,mx(k.jac,'#ffffff',.07),{box:q<0?[-106,160,-14,470]:[14,160,106,470],d:.4,h:.22,b:7,rim:.3});
  lp();S(M?2.2:1.2,M?'#E9B54A':'rgba(255,255,255,.18)')}
 if(!M){c.save();c.translate(-82,292+br);for(const [w,z] of [[5,'rgba(0,10,5,.5)'],[3.4,'#F3B93F'],[1,'#FFE9AE']]){c.beginPath();c.arc(0,0,10,Math.PI*.7,Math.PI*2.3);S(w,z);c.beginPath();c.moveTo(-4,13);c.lineTo(4,13);S(w,z)}c.restore();
  const ps=()=>{c.beginPath();c.moveTo(92,300+br);c.lineTo(104,270+br);c.lineTo(116,296+br);c.lineTo(130,274+br);c.lineTo(138,304+br);c.closePath()};vol(ps,'#F2C25A',{box:[90,268,140,306],b:4,d:.3});c.beginPath();c.moveTo(88,304+br);c.lineTo(142,308+br);S(3,'rgba(5,20,14,.7)')}}
function scarf(br){const P='#E8728F',pt=(f,b,ln)=>{blur(6,()=>{c.translate(3,7);f();c.fillStyle='rgba(40,10,50,.4)';c.fill()});vol(f,P,{box:b,d:.42,h:.42,lo:'#5a1140',b:7,rim:.4,in:()=>{for(const q of ln)blur(q[6]||1.6,()=>{c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[2],q[3],q[4],q[5]);S(q[7]||4,q[8]||'rgba(255,225,230,.55)')})}})};
 // silk neckerchief with a side knot
 pt(()=>{c.beginPath();c.moveTo(-50,140+br);c.quadraticCurveTo(-4,176+br,48,138+br);c.quadraticCurveTo(64,166+br,52,190+br);c.quadraticCurveTo(0,222+br,-54,186+br);c.quadraticCurveTo(-64,160+br,-50,140+br);c.closePath()},[-60,138,60,212],[[-48,156,0,188,44,160],[-46,176,0,204,40,182],[-50,166,0,196,46,170,1,2,'rgba(110,20,60,.4)']]);
 pt(()=>{c.beginPath();c.moveTo(34,186+br);c.quadraticCurveTo(20,236,34,268+br);c.lineTo(64,258+br);c.quadraticCurveTo(54,220,54,184+br);c.closePath()},[18,184,66,270],[[42,196,34,230,46,262,1.5,5],[50,200,48,230,56,256,1,2,'rgba(110,20,60,.4)']]);
 pt(()=>{c.beginPath();c.moveTo(46,184+br);c.quadraticCurveTo(70,214,96,222+br);c.lineTo(104,196+br);c.quadraticCurveTo(80,188,62,172+br);c.closePath()},[44,170,106,224],[[56,184,78,204,98,208,1.5,5]]);
 pt(()=>{c.beginPath();c.ellipse(47,182+br,15,18,.3,0,7)},[32,164,62,200],[[38,176,46,172,56,180,1.5,4]])}
function hairBack(k,yaw){const r=rnd(77);blur(14,()=>E(10,90,140,190,'rgba(10,5,40,.35)'));
 for(let i=0;i<120;i++){const q=r()*2-1,x=q*118,len=230+r()*70,a=r()*6.28,am=7+r()*12,p=[];for(let j=0;j<=9;j++){const u=j/9;p.push([x*(1+.22*Math.sin(u*2.6))+am*1.5*u*Math.sin(a*.3+u*10+Math.sin(T*1.4)*.25),-70+u*len])}
  lock(p,7+r()*6,mx(k.hair,'#160806',.25+.45*Math.max(0,q)+r()*.15),i%3?0:`rgba(190,120,80,${.10+.16*Math.max(0,-q)})`)}}
function head(k,M,o,yaw,pit,ph){const pr=(x,y)=>{const a=Math.asin(cl(x/R0,-.98,.98))+yaw*.62;return[R0*Math.sin(a),y-pit*26*Math.cos(x/R0),Math.cos(a)]};
 const tk=o.m,mo=tk?tk[1]:(o.grin?.16:0),jaw=mo*13,ww=M?91:96;
 const fp=()=>{c.beginPath();const jx=M?34:46,cw=M?13:22,jy=M?108:106;c.moveTo(-ww+2,-34);c.bezierCurveTo(-ww-2,30,-ww*(M?.80:.92),(M?76:78)+jaw*.5,-jx,jy+jaw);c.bezierCurveTo(-cw,(M?127:124)+jaw,cw,(M?127:124)+jaw,jx,jy+jaw);c.bezierCurveTo(ww*(M?.80:.92),(M?76:78)+jaw*.5,ww+2,30,ww-2,-34);c.bezierCurveTo(ww,-104,54,-134,0,-134);c.bezierCurveTo(-54,-134,-ww,-104,-ww+2,-34);c.closePath()};
 // ears slide opposite to the turn
 for(const d of [-1,1]){const ex=d*(ww+4)-yaw*16,sz=1-d*yaw*.5;if(M)continue;vol(()=>{c.beginPath();c.ellipse(ex,8,17*sz,26,d*.12,0,7)},k.skin,{box:[ex-18,-18,ex+18,34],d:.4,lo:'#5a1a18',b:5});E(ex+d*1,10,8*sz,15,'rgba(120,50,30,.4)')}
 vol(fp,k.skin,{box:[-ww,-134,ww,126+jaw],d:.42,h:.24,lo:'#5b1d2c',hi:'#FFE2B8',b:17,ao:.24,rim:.5,in:()=>{
  for(const d of [-1,1]){const [x,y]=pr(d*58,38);blur(13,()=>E(x,y-4,24,13,M?'rgba(232,90,90,.24)':'rgba(205,80,50,.16)'))}
  {const [x]=pr(-46,0);blur(10,()=>E(x,24-pit*20,17,10,'rgba(255,240,215,.45)'))}
  blur(14,()=>E(-26+yaw*50,-88,40,20,'rgba(255,240,215,.30)'));
  blur(12,()=>{c.beginPath();c.ellipse(4,-122,ww,M?26:34,0,0,7);c.fillStyle=M?'rgba(150,60,30,.34)':'rgba(70,22,14,.42)';c.fill()}); // shadow under the hair
  if(!M){const [bx]=pr(0,60),by=-pit*22;const bd=()=>{c.beginPath();c.moveTo(-ww-8,-6);c.lineTo(-ww+13,0);c.bezierCurveTo(-ww+18,44+by,bx-62,60+by,bx-43,58+by);c.bezierCurveTo(bx-34,42+by,bx-12,44+by,bx,49+by);c.bezierCurveTo(bx+12,44+by,bx+34,42+by,bx+43,58+by);c.bezierCurveTo(bx+62,60+by,ww-18,44+by,ww-13,0);c.lineTo(ww+8,-6);c.lineTo(ww+14,150);c.lineTo(-ww-14,150);c.closePath()};
   blur(3.2,()=>{bd();c.fillStyle='rgba(40,23,17,.66)';c.fill()});const r=rnd(5);for(let i=0;i<1100;i++){const a=(r()*2-1),x=a*ww,y=50+r()*76+jaw*.6;if(y<58+by-44*Math.pow(Math.abs(a),2))continue;c.beginPath();c.moveTo(x,y);c.lineTo(x+a*1.5,y+2.6);S(1,r()<.2?'rgba(150,100,70,.35)':'rgba(15,8,6,.42)')}
   blur(7,()=>E(bx,76+by+mo*8,27*(tk?tk[0]:1)+6,10+mo*15,'rgba(190,128,86,.8)'))}
 }});
 // nose
 {const [nx,ny]=pr(0,24);const a=M?.60:.92;blur(7,()=>E(nx+6,ny+13,21*a,11,'rgba(95,30,20,.40)'));blur(8,()=>E(nx+9+yaw*6,ny-22,8,26,'rgba(120,50,30,.24)'));
  const g=c.createRadialGradient(nx-6,ny-5,2,nx,ny,23*a);g.addColorStop(0,mx(k.skin,'#FFE9CC',.55));g.addColorStop(.55,mx(k.skin,'#FFB48A',.1));g.addColorStop(1,mx(k.skin,'#7a2c1c',.25)+'00');E(nx,ny,22*a,17*a,g);
  for(const d of [-1,1]){c.beginPath();c.moveTo(nx+d*17*a,ny-3);c.quadraticCurveTo(nx+d*23*a,ny+10,nx+d*11*a,ny+12);S(2,'rgba(110,45,28,.38)');E(nx+d*8*a+yaw*3,ny+12,4.4*a,M?1.7:2.5,M?'rgba(120,45,30,.5)':'rgba(70,22,14,.6)')}
  blur(2,()=>E(nx-6,ny-8,6,4,'rgba(255,255,255,.65)'));blur(4,()=>E(nx-4+yaw*3,ny-34,4,20,'rgba(255,240,215,.38)'))}
 eyes(k,M,o,pr,ph);mouth(k,M,o,pr,jaw);
 M?hairFrontM(k,yaw,pit):hairA(k,yaw,pit);
 if(M)for(const d of [-1,1]){const ex=d*(ww+1)-yaw*14;c.beginPath();c.arc(ex,58,10.5,0,7);S(4.6,'#9A6416');c.beginPath();c.arc(ex,58,10.5,0,7);S(3,'#F5BE45');c.beginPath();c.arc(ex,58,10.5,3.3,4.6);S(2,'#FFF3C4')}}
function eyes(k,M,o,pr,ph){const up=o.up||0,ang=o.brow||0,big=o.big||1,bl=((T+ph)%3.3),bk=bl<.14?Math.sin(bl/.14*Math.PI):0,[lx,ly]=o.look||[0,0];
 for(const d of [-1,1]){const [x,y,z]=pr(d*42,-22),rx=(M?29:25.5)*(.42+.58*z)*Math.sqrt(big),ry=(M?24:21)*big,op=cl((1-(o.lid==null?.14:o.lid))*(1-bk),.02,1);
  blur(8,()=>E(x,y+1,rx+9,ry+9,M?'rgba(170,70,50,.30)':'rgba(95,40,20,.38)'));
  const sh=()=>{const ou=d*rx,tl=M?5:2.5;c.beginPath();c.moveTo(x-ou,y+5);c.bezierCurveTo(x-ou*.7,y-ry*1.12,x+ou*.55,y-ry*1.38,x+ou,y-tl);c.bezierCurveTo(x+ou*.75,y+ry*.98,x-ou*.45,y+ry*1.18,x-ou,y+5);c.closePath()};c.save();sh();c.clip();const g=c.createRadialGradient(x-5,y+4,4,x,y,ry*1.1);g.addColorStop(0,'#FFFFFF');g.addColorStop(.65,'#F4EEF2');g.addColorStop(1,'#B9AFC8');c.fillStyle=g;c.fillRect(x-40,y-40,80,80);
  const ix=x+lx*rx*.36,iy=y+ly*ry*.34,ir=ry*.80;const q=c.createRadialGradient(ix,iy+ir*.35,1,ix,iy,ir);q.addColorStop(0,mx(k.iris,'#FFB35C',.62));q.addColorStop(.6,k.iris);q.addColorStop(.9,mx(k.iris,'#120603',.65));q.addColorStop(1,'#120603');E(ix,iy,ir*(.5+.5*z),ir,q);
  for(let i=0;i<22;i++){const a=i/22*6.28;c.beginPath();c.moveTo(ix+Math.cos(a)*ir*.5,iy+Math.sin(a)*ir*.5);c.lineTo(ix+Math.cos(a)*ir*.84,iy+Math.sin(a)*ir*.84);S(1,'rgba(255,200,130,.28)')}
  E(ix,iy,ir*.47,ir*.47,'#090405');blur(6,()=>E(x,y-ry-2,rx*1.15,ry*.62,'rgba(50,20,50,.55)'));E(ix-ir*.34,iy-ir*.38,ir*.25,ir*.28,'#fff');E(ix+ir*.34,iy+ir*.36,ir*.11,ir*.11,'rgba(255,255,255,.8)');
  // lids close over the ball
  const ty=y-ry+2*ry*(1-op)*.92,sq=o.sq==null?(o.grin?.52:.34):o.sq;c.beginPath();c.moveTo(x-50,y-60);c.lineTo(x+50,y-60);c.lineTo(x+rx+3,mix(ty+ry*.62,y+4,1-op));c.quadraticCurveTo(x,ty-ry*.34+ (1-op)*ry*.9,x-rx-3,mix(ty+ry*.62,y+4,1-op));c.closePath();const lg=c.createLinearGradient(0,y-ry,0,y+ry);lg.addColorStop(0,k.lid);lg.addColorStop(1,mx(k.lid,'#FFE2B8',.25));c.fillStyle=lg;c.fill();
  if(sq){c.beginPath();c.ellipse(x,y+ry*(2.3-sq),rx*1.55,ry*1.2,0,0,7);c.fillStyle=mx(k.skin,'#FFE2B8',.12);c.fill();S(2,'rgba(110,40,25,.4)')}
  c.restore();
  // lash line
  const e0=mix(ty+ry*.62,y+4,1-op),mid=ty-ry*.34+(1-op)*ry*.9;const lp=()=>{c.beginPath();c.moveTo(x-rx-1,e0);c.quadraticCurveTo(x,mid,x+rx+1,e0)};lp();S(M?5:3.4,'#1B0E0C');if(M){c.beginPath();c.moveTo(x+d*rx*.7,mix(mid,e0,.62));c.quadraticCurveTo(x+d*rx*1.05,e0-1,x+d*(rx+9),e0-9);c.quadraticCurveTo(x+d*(rx+1),e0+3,x+d*rx*.8,e0+1);c.closePath();c.fillStyle='#1B0E0C';c.fill()}
  if(M)for(let i=0;i<5;i++){const u=.60+i*.095,X=x+d*rx*(2*u-1),Y=mix(mid,e0,.18+(u-.6)*1.7);c.beginPath();c.moveTo(X,Y);c.quadraticCurveTo(X+d*3,Y-4,X+d*(4+i*2.2),Y-10+i*1.3);S(1.9,'#1B0E0C')}
  c.beginPath();c.moveTo(x-rx*.9,mid-3+ry*.16);c.quadraticCurveTo(x,mid-9,x+rx*.9,mid-3+ry*.16);S(2,'rgba(90,35,22,.45)');
  // brow made of hairs
  const r=rnd(d+9),bw=M?6.5:10.5,n=M?44:56;for(let i=0;i<n;i++){const u=i/(n-1),[bx,by]=pr(d*(17+u*60),0),yy=by-(M?49:54)-up*1.5-(M?13:8)*Math.sin(Math.PI*Math.min(1,u*.8+.05))+(M?8:5)*u+ang*(1-u)*15-(ang<0?0:0),hh=bw*(.55+.6*Math.sin(Math.PI*(u*.78+.18)));c.beginPath();c.moveTo(bx,yy+hh*.5);c.lineTo(bx+d*(5+5*u),yy-hh*.5+u*5);S(M?2.6:3.4,r()<.2?mx(k.hair,'#8a5a40',.3):mx(k.hair,'#000000',.1))}}
 if(!M){const [x1,y1]=pr(-43,-20),[x2]=pr(43,-20),P=[];for(const d of [-1,1]){const [x,y,z]=pr(d*43,-20),rx=39*(.35+.65*z);P.push([x,y,rx]);blur(4,()=>{c.beginPath();c.roundRect(x-rx+3,y-26,2*rx,62,[18,18,26,26]);S(5,'rgba(50,15,15,.38)')});c.save();c.beginPath();c.roundRect(x-rx,y-31,2*rx,62,[18,18,26,26]);c.clip();c.globalAlpha=.16;c.fillStyle='#fff';c.beginPath();c.moveTo(x-rx*.5,y-50);c.lineTo(x-rx*.05,y-50);c.lineTo(x-rx*.7,y+50);c.lineTo(x-rx*1.15,y+50);c.fill();c.restore()}
  const fr=(w,s,dy)=>{for(const [x,y,rx] of P){c.beginPath();c.roundRect(x-rx,y-31+dy,2*rx,62,[18,18,26,26]);S(w,s)}c.beginPath();c.moveTo(P[0][0]+P[0][2]-2,y1-8+dy);c.quadraticCurveTo((P[0][0]+P[1][0])/2,y1-20+dy,P[1][0]-P[1][2]+2,y1-8+dy);S(w,s);for(const d of [0,1]){const q=d?1:-1;c.beginPath();c.moveTo(P[d][0]+q*P[d][2],y1-8+dy);c.lineTo(q*104-o0*0,y1-12+dy);S(w*.9,s)}};const o0=0;fr(5.2,'#1C1411',0);fr(2.6,'#7A4A22',-.6);fr(1,'rgba(255,214,150,.8)',-1.6)}}
function mouth(k,M,o,pr,jaw){let w,mo,cv,rd=0;if(o.m)[w,mo,cv,rd]=o.m;else[w,mo,cv]=o.sad?[.8,0,-.5]:o.ooh?[.45,.5,0]:o.grin?[1.16,.24,.95]:[.95,0,.75];rd=rd||0;
 const [X,Y,z]=pr(0,76),W=36*w*(.7+.3*z),sk=(pr(20,0)[0]-X)/(X-pr(-20,0)[0]||1),xl=X-W*Math.min(1.15,1/sk),xr=X+W*Math.min(1.15,sk),cy=Y-cv*9,uy=Y+cv*5-mo*9,ly=Y+cv*7+mo*36;
 const up=(d=0)=>{c.bezierCurveTo(mix(xl,X,.4),uy*2-cy-d,mix(xr,X,.4),uy*2-cy-d,xr,cy)},q=(y)=>y+(y-cy)/3;
 const A=()=>{c.beginPath();c.moveTo(xl,cy);c.bezierCurveTo(mix(xl,X,.45),q(uy),mix(xr,X,.45),q(uy),xr,cy);c.bezierCurveTo(mix(xr,X,.35),q(ly),mix(xl,X,.35),q(ly),xl,cy);c.closePath()};
 blur(6,()=>E(X,ly+13,W*.55,6,M?'rgba(150,60,45,.35)':'rgba(20,8,5,.45)'));
 const th=M?6.8:5.2;
 if(mo>.04){ // open: lips around a dark mouth with teeth and tongue
  c.beginPath();c.moveTo(xl-3,cy);c.bezierCurveTo(mix(xl,X,.4),q(uy)-th*1.5,X-6,q(uy)-th*1.1,X,uy-th*(M?.75:.9));c.bezierCurveTo(X+6,q(uy)-th*1.1,mix(xr,X,.4),q(uy)-th*1.5,xr+3,cy);c.bezierCurveTo(mix(xr,X,.3),q(ly)+th*1.7,mix(xl,X,.3),q(ly)+th*1.7,xl-3,cy);c.closePath();const g=c.createLinearGradient(0,uy-th,0,ly+th);g.addColorStop(0,mx(k.lip,'#4a1020',.25));g.addColorStop(.6,k.lip);g.addColorStop(1,mx(k.lip,'#FFD0C8',.28));c.fillStyle=g;c.fill();
  c.save();A();c.clip();c.fillStyle='#35080E';c.fillRect(X-60,uy-30,120,120);blur(4,()=>E(X,ly+2,W*.62,8+mo*9,'#E2606E'));const tg=c.createLinearGradient(0,uy-4,0,uy+13);tg.addColorStop(0,'#CFC6CE');tg.addColorStop(.5,'#FFFFFF');c.beginPath();c.moveTo(xl+3,cy-3);c.bezierCurveTo(mix(xl,X,.45),q(uy)-9,mix(xr,X,.45),q(uy)-9,xr-3,cy-3);c.bezierCurveTo(mix(xr,X,.4),q(uy)+7+mo*8,mix(xl,X,.4),q(uy)+7+mo*8,xl+3,cy-3);c.fillStyle=tg;if(rd<.5)c.fill();blur(3,()=>{A();S(5,'rgba(30,0,8,.5)')});c.restore();
  blur(1.5,()=>E(X-W*.2,ly+th*.75,W*.24,1.8,'rgba(255,255,255,.6)'))}
 else{const my=(uy+ly)/2+cv*(M?.5:2);const t1=M?1.75:1,t2=M?2.1:1.35;const lp=()=>{c.beginPath();c.moveTo(xl,cy);c.bezierCurveTo(mix(xl,X,.45),q(my)-th*.9*t1,X-7,q(my)-th*t1,X,my-th*.5*t1);c.bezierCurveTo(X+7,q(my)-th*t1,mix(xr,X,.45),q(my)-th*.9*t1,xr,cy);c.bezierCurveTo(mix(xr,X,.4),q(my)+th*t2,mix(xl,X,.4),q(my)+th*t2,xl,cy);c.closePath()};lp();const g=c.createLinearGradient(0,my-th,0,my+th);g.addColorStop(0,mx(k.lip,'#4a1020',.2));g.addColorStop(1,mx(k.lip,'#FFD0C8',.25));c.fillStyle=g;c.fill();c.beginPath();c.moveTo(xl-2,cy);c.bezierCurveTo(mix(xl,X,.45),q(my),mix(xr,X,.45),q(my),xr+2,cy);S(2.8,'rgba(70,12,18,.85)');blur(1.5,()=>E(X-W*.2,my+th*.55,W*.26,1.8,'rgba(255,255,255,.55)'))}
 for(const e of [xl,xr])blur(3,()=>E(e,cy,4,4,'rgba(90,25,20,.5)'))}
// curls: back to front, lit from the upper left
const CU=(()=>{const r=rnd(31),a=[];for(let i=0;i<420;i++){const t=Math.PI*(1.04+r()*.92),R=Math.sqrt(r());a.push([Math.cos(t)*104*(.15+.88*R)+6,-98+Math.sin(t)*74*(.12+.92*R),8+r()*7,r()*6.28,r()<.5?1:-1,r()])}a.sort((p,q)=>p[1]-q[1]);for(let i=0;i<34;i++)a.push([-86+i*5.4,-110+Math.sin(i*1.7)*4+20*Math.pow((i-16)/17,2)-7*Math.sin(i/34*3.1),10+r()*5,r()*6.28,r()<.5?1:-1,r()]);return a})();
function hairA(k,yaw,pit){const sx=yaw*9,sy=pit*8;c.save();
 // skin fade on the sides into the beard
 c.save();c.beginPath();c.ellipse(0,-34,96,100,0,0,7);c.clip();blur(6,()=>{for(const d of [-1,1]){c.beginPath();c.moveTo(d*99-yaw*3,-100);c.lineTo(d*72+yaw*10,-96);c.lineTo(d*80+yaw*8,-40);c.lineTo(d*88+yaw*4,2);c.lineTo(d*100,2);c.closePath();const g=c.createLinearGradient(0,-100,0,4);g.addColorStop(0,'rgba(23,17,15,.95)');g.addColorStop(.6,'rgba(30,20,16,.62)');g.addColorStop(1,'rgba(40,24,18,.38)');c.fillStyle=g;c.fill()}});c.restore();
 c.translate(sx,sy);c.beginPath();c.moveTo(-94,-84);c.bezierCurveTo(-112,-188,112,-196,98,-84);c.bezierCurveTo(84,-106,54,-120,0,-118);c.bezierCurveTo(-54,-120,-80,-106,-94,-84);c.fillStyle=mx(k.hair,'#000000',.25);c.fill();
 CU.forEach(([x,y,R,a,d,u])=>{const lit=cl(.62-x/230-(y+110)/150),sw=Math.sin(T*1.6+x*.03)*.05;const sp=(w,s,o)=>{c.beginPath();for(let j=0;j<=10;j++){const q=j/10,an=a+sw+d*q*4.4,rr=R*(1-.55*q),X=x+Math.cos(an)*rr+o,Y=y+Math.sin(an)*rr*.9+o;j?c.lineTo(X,Y):c.moveTo(X,Y)}S(w,s)};sp(6.4,'rgba(4,2,2,.7)',1.3);sp(4.8,mx(k.hair,k.hl,lit*.42+u*.08),0);sp(1.2,mx(k.hair,'#D9B69C',lit*.62),-1)});c.restore()}
function hairFrontM(k,yaw,pit){const r=rnd(55),px=-34+yaw*24,py=-136+pit*6;c.save();
 const cap=()=>{c.beginPath();c.moveTo(-110,10);c.bezierCurveTo(-128,-120,-70,-164,px,-156);c.bezierCurveTo(74,-166,128,-116,110,10);c.bezierCurveTo(104,-50,84,-92,px+6,-114);c.bezierCurveTo(-78,-98,-100,-54,-110,10);c.closePath()};blur(7,()=>{c.translate(3,9);cap();c.fillStyle='rgba(70,20,15,.45)';c.fill()});cap();c.fillStyle=mx(k.hair,'#160806',.2);c.fill();
 for(const d of [-1,1])for(let i=0;i<96;i++){const u=i/95,wob=r()*6.28,out=97+u*24,am=9+r()*13,len=190+r()*85,p=[];for(let j=0;j<=12;j++){const q=j/12;let X,Y;if(q<.42){const v=q/.42,an=v*Math.PI/2;X=px+(1-u)*2*d+(d*out-px)*Math.sin(an);Y=mix(py+34-u*52+Math.abs(X-px)*.0,-28,1-Math.cos(an))-(16+20*u)*Math.sin(an*2)*.5}else{const v=(q-.42)/.58;X=d*(out+10+20*Math.sin(v*2.7))-d*10*(1-v)+am*Math.min(1,v*2.2)*Math.sin(wob*.25+v*9.5+d+Math.sin(T*1.4)*.3);Y=-28+v*len}p.push([X,Y])}
  const lt=d<0?.36:.10;lock(p,3.6+r()*2.6,mx(k.hair,k.hl,lt*1.25*r()+(u>.3&&u<.7?.14:0)),r()<.6?`rgba(245,185,125,${(d<0?.42:.20)*r()+.04})`:0)}
 // soft shine band
 blur(9,()=>{c.globalAlpha=.34;for(const d of [-1,1]){c.beginPath();c.ellipse(d*60+px*.4,-116,42,10,d*.62,0,7);c.fillStyle='#F0B07C';c.fill()}c.globalAlpha=1});c.restore()}
// forearm coming up from below with a real hand: t = open | point | fist
function armUp(k,M,sd,h,br){const [x,y]=h,t=h[2]||'open',col=k.jac,ex=sd*(M?196:212),ey=400,a=Math.atan2(y-ey,x-ex),wx=x-Math.cos(a)*34,wy=y-Math.sin(a)*34;
 const ar=()=>{c.beginPath();c.moveTo(ex,ey+80);c.lineTo(ex,ey);c.lineTo(wx,wy)};blur(10,()=>{c.translate(10,12);ar();S(64,'rgba(10,5,35,.42)')});ar();S(66,mx(col,'#0a0a22',.55));c.save();c.translate(-2,-1);ar();S(58,mx(col,'#0a0a22',.15));c.restore();blur(7,()=>{c.translate(-11,-3);ar();S(20,mx(col,'#ffffff',.26))});
 
 c.save();c.translate(wx,wy);c.rotate(a);const cu=()=>{c.beginPath();c.roundRect(-14,-36,24,72,10)};vol(cu,M?'#FBF4EA':'#F1E8DA',{box:[-14,-36,10,36],d:.5,h:.25,b:6});
 c.translate(34,0);c.scale(1.12,1.12);const sk=k.skin,dk=mx(sk,'#6a2018',.52),f=(p,w)=>{const P=()=>{c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5])};P();S(w+4,dk);P();S(w,sk);c.save();c.translate(-1,sd<0?2.5:-2.5);P();S(w*.36,mx(sk,'#FFE9CC',.5));c.restore()};
 const th=-sd; // thumb side points to the body
 if(t=='open'){f([-6,th*16,6,th*34,20,th*40],15);for(let i=0;i<4;i++){const q=(i-1.5);f([10,-th*q*11,30,-th*q*14,49-Math.abs(q)*4+(i==3?-5:0),-th*q*18],14)}}
 if(t=='point'){for(let i=1;i<4;i++)f([10,-th*(i-1.5)*12,24,-th*(i-1.5)*13,14,-th*(i-1.5)*12],15);f([8,th*16,34,th*17,60,th*16],14)}
 if(t=='fist')for(let i=0;i<4;i++)f([8,-th*(i-1.5)*12,24,-th*(i-1.5)*12,16,-th*(i-1.5)*12],15);
 const pm=()=>{c.beginPath();c.ellipse(-2,0,24,26,0,0,7)};pm();S(3,dk);vol(pm,sk,{box:[-26,-26,22,26],d:.3,h:.25,lo:'#6a2018',b:7,rim:.2});
 if(t!='open')f([-8,th*18,10,th*26,20,th*8],14);c.restore()}
return{draw}})();
