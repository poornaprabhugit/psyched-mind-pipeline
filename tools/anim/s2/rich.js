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
const K={A:{skin:'#C08457',lid:'#A96E45',lip:'#8C4A38',iris:'#6A3A1E',hair:'#1B1413',hl:'#5C4740',top:'#1E2C66',jac:'#3E7245'},M:{skin:'#F0B48C',lid:'#E09A74',lip:'#D8506A',iris:'#6B3B1E',hair:'#4A2716',hl:'#A4683F',top:'#22306E'}};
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
function body(k,M,br,yaw){const W=M?142:160,sh=M?178:172;
 const nk=()=>{c.beginPath();c.moveTo(-36,70);c.lineTo(-40,190);c.lineTo(40,190);c.lineTo(36,70);c.closePath()};vol(nk,k.skin,{box:[-40,60,40,200],d:.5,rim:.25});blur(12,()=>E(4,122,52,26,'rgba(70,20,20,.55)'));
 const tp=()=>{c.beginPath();c.moveTo(-44,166+br);c.quadraticCurveTo(-W*.72,sh+6+br,-W,sh+62+br);c.quadraticCurveTo(-W-22,330,-W-16,460);c.lineTo(W+16,460);c.quadraticCurveTo(W+22,330,W,sh+62+br);c.quadraticCurveTo(W*.72,sh+6+br,44,166+br);c.quadraticCurveTo(0,200+br,-44,166+br);c.closePath()};
 const logo=(lx,ly)=>{c.save();c.translate(lx,ly+br);for(const [w,s,dy] of [[7,'rgba(10,8,40,.5)',2],[5,'#F3B93F',0],[1.6,'#FFE7A0',-1]]){c.save();c.translate(0,dy);c.beginPath();c.arc(0,0,23,Math.PI*.68,Math.PI*2.32);S(w,s);c.beginPath();c.moveTo(-10,26);c.lineTo(10,26);c.moveTo(-7,34);c.lineTo(7,34);c.moveTo(-9,2);c.lineTo(-4,-7);c.lineTo(0,2);c.lineTo(4,-7);c.lineTo(9,2);S(w*.8,s);c.restore()}c.restore()};
 const fold=(a)=>blur(5,()=>{for(const q of a){c.beginPath();c.moveTo(q[0],q[1]);c.quadraticCurveTo(q[2],q[3],q[4],q[5]);S(7,'rgba(8,5,35,.35)')}});
 vol(tp,k.top,{box:[-W-20,165,W+20,460],d:.55,h:.16,b:16,in:()=>{fold([[-W+30,260,-W+60,340,-W+44,440],[W-34,250,W-60,330,W-40,440],[-60,210,-30,240,0,246]]);
  // knit texture
  c.globalAlpha=.10;for(let i=0;i<26;i++){c.beginPath();c.moveTo(-W,190+i*11);c.quadraticCurveTo(0,204+i*11,W,190+i*11);S(2,'#fff')}c.globalAlpha=1;
  logo(M?-34:2,M?300:330);
  if(M)for(const q of [-1,1])for(const [w,s] of [[11,'#B97F22'],[8,'#F3BE4A'],[2.5,'#FFE9AE']]){c.beginPath();c.moveTo(q*62,184+br);c.quadraticCurveTo(q*(W-16),206+br,q*(W-4),290);c.lineTo(q*(W+2),470);S(w,s)}}});
 if(!M){for(const q of [-1,1]){const jp=()=>{c.beginPath();c.moveTo(q*46,160+br);c.quadraticCurveTo(q*W*.75,sh-4+br,q*(W+6),sh+60+br);c.quadraticCurveTo(q*(W+32),330,q*(W+26),465);c.lineTo(q*66,465);c.quadraticCurveTo(q*82,320,q*58,222+br);c.closePath()};
   vol(jp,k.jac,{box:q<0?[-W-30,160,-50,465]:[50,160,W+30,465],d:q<0?.42:.6,h:q<0?.24:.1,b:13,in:()=>{fold([[q*120,250,q*100,320,q*124,430],[q*(W-4),240,q*(W-26),300,q*(W-8),380]]);c.beginPath();c.moveTo(q*60,222);c.quadraticCurveTo(q*84,320,q*68,465);S(7,'rgba(10,25,15,.55)');c.beginPath();c.moveTo(q*64,232);c.quadraticCurveTo(q*87,320,q*72,465);c.setLineDash([3,5]);S(3.4,'#E2C36A');c.setLineDash([])}});
   const cp=()=>{c.beginPath();c.moveTo(q*30,150+br);c.quadraticCurveTo(q*84,128+br,q*96,176+br);c.quadraticCurveTo(q*94,214+br,q*60,250+br);c.quadraticCurveTo(q*52,200+br,q*30,150+br);c.closePath()};blur(7,()=>{c.translate(5,9);cp();c.fillStyle='rgba(8,18,14,.5)';c.fill()});vol(cp,mx(k.jac,'#ffffff',.06),{box:q<0?[-100,130,-26,250]:[26,130,100,250],d:.45,h:.25,b:7})}}}
function scarf(br){const P='#F08FA6';const tl=()=>{c.beginPath();c.moveTo(14,178);c.quadraticCurveTo(8,300,22,470);c.lineTo(92,470);c.quadraticCurveTo(74,300,74,176);c.closePath()};blur(9,()=>{c.translate(8,8);tl();c.fillStyle='rgba(20,8,45,.45)';c.fill()});
 vol(tl,P,{box:[8,170,92,470],d:.4,h:.25,lo:'#6a1440',b:9,in:()=>{for(let i=0;i<7;i++){c.beginPath();c.moveTo(18+i*9,175);c.quadraticCurveTo(14+i*9.6,300,26+i*10,470);S(2.2,'rgba(150,40,80,.33)')}}});
 [[166,86,23],[190,98,25],[147,70,19]].forEach(([y,w,h],i)=>{const p=()=>{c.beginPath();c.ellipse(0,y+br,w,h,.06*(i-1),0,7)};blur(6,()=>{c.translate(2,7);p();c.fillStyle='rgba(70,10,50,.35)';c.fill()});vol(p,P,{box:[-w,y-h,w,y+h],d:.38,h:.3,lo:'#6a1440',b:8,in:()=>{for(let j=-9;j<10;j++){c.beginPath();c.moveTo(j*11,y-h);c.quadraticCurveTo(j*11+7,y,j*11+2,y+h);S(2.2,'rgba(150,40,80,.28)')}}})})}
function hairBack(k,yaw){const r=rnd(77);blur(14,()=>E(10,90,140,190,'rgba(10,5,40,.35)'));
 for(let i=0;i<120;i++){const q=r()*2-1,x=q*118,len=230+r()*70,a=r()*6.28,am=7+r()*12,p=[];for(let j=0;j<=9;j++){const u=j/9;p.push([x*(1+.22*Math.sin(u*2.6))+am*1.5*u*Math.sin(a*.3+u*10+Math.sin(T*1.4)*.25),-70+u*len])}
  lock(p,7+r()*6,mx(k.hair,'#160806',.25+.45*Math.max(0,q)+r()*.15),i%3?0:`rgba(190,120,80,${.10+.16*Math.max(0,-q)})`)}}
function head(k,M,o,yaw,pit,ph){const pr=(x,y)=>{const a=Math.asin(cl(x/R0,-.98,.98))+yaw*.62;return[R0*Math.sin(a),y-pit*26*Math.cos(x/R0),Math.cos(a)]};
 const tk=o.m,mo=tk?tk[1]:(o.grin?.16:0),jaw=mo*13,ww=M?98:101;
 const fp=()=>{c.beginPath();c.moveTo(-ww+2,-34);c.bezierCurveTo(-ww-4,36,-ww*.86,86+jaw*.5,-44,112+jaw);c.bezierCurveTo(-18,126+jaw,18,126+jaw,44,112+jaw);c.bezierCurveTo(ww*.86,86+jaw*.5,ww+4,36,ww-2,-34);c.bezierCurveTo(ww,-104,54,-134,0,-134);c.bezierCurveTo(-54,-134,-ww,-104,-ww+2,-34);c.closePath()};
 // ears slide opposite to the turn
 for(const d of [-1,1]){const ex=d*(ww+4)-yaw*16,sz=1-d*yaw*.5;if(M)continue;vol(()=>{c.beginPath();c.ellipse(ex,8,17*sz,26,d*.12,0,7)},k.skin,{box:[ex-18,-18,ex+18,34],d:.4,lo:'#5a1a18',b:5});E(ex+d*1,10,8*sz,15,'rgba(120,50,30,.4)')}
 vol(fp,k.skin,{box:[-ww,-134,ww,126+jaw],d:.42,h:.24,lo:'#5b1d2c',hi:'#FFE2B8',b:17,ao:.24,rim:.5,in:()=>{
  for(const d of [-1,1]){const [x,y]=pr(d*58,38);blur(13,()=>E(x,y,26,17,M?'rgba(240,70,80,.42)':'rgba(205,70,45,.30)'))}
  {const [x]=pr(-46,0);blur(10,()=>E(x,24-pit*20,17,10,'rgba(255,240,215,.45)'))}
  blur(14,()=>E(-26+yaw*50,-88,40,20,'rgba(255,240,215,.30)'));
  blur(12,()=>{c.beginPath();c.ellipse(4,-122,ww,M?26:34,0,0,7);c.fillStyle=M?'rgba(150,60,30,.34)':'rgba(70,22,14,.42)';c.fill()}); // shadow under the hair
  if(!M){const [bx]=pr(0,60),by=-pit*22;const bd=()=>{c.beginPath();c.moveTo(-ww-8,4);c.bezierCurveTo(-ww+10,30+by,bx-64,40+by,bx-44,44+by);c.bezierCurveTo(bx-28,34+by,bx+28,34+by,bx+44,44+by);c.bezierCurveTo(bx+64,40+by,ww-10,30+by,ww+8,4);c.lineTo(ww+14,150);c.lineTo(-ww-14,150);c.closePath()};
   blur(6,()=>{bd();c.fillStyle='rgba(38,20,14,.80)';c.fill()});const r=rnd(5);for(let i=0;i<900;i++){const a=(r()*2-1),x=a*ww,y=40+r()*86+jaw*.6-22*Math.pow(Math.abs(a),3)*0;if(y<46+by-34*Math.pow(Math.abs(a),2.2)&&r()<.9)continue;c.beginPath();c.moveTo(x,y);c.lineTo(x+a*3+r()*2-1,y+4+r()*4);S(1.3,r()<.25?'rgba(150,100,70,.45)':'rgba(15,7,5,.55)')}
   blur(7,()=>E(bx,74+by+mo*8,31*(tk?tk[0]:1)+8,13+mo*15,'rgba(192,128,84,.85)'))}
 }});
 // nose
 {const [nx,ny]=pr(0,24);const a=M?.82:1.12;blur(7,()=>E(nx+6,ny+13,21*a,11,'rgba(95,30,20,.40)'));blur(8,()=>E(nx+9+yaw*6,ny-22,8,26,'rgba(120,50,30,.24)'));
  const g=c.createRadialGradient(nx-6,ny-5,2,nx,ny,23*a);g.addColorStop(0,mx(k.skin,'#FFE9CC',.55));g.addColorStop(.55,mx(k.skin,'#FFB48A',.1));g.addColorStop(1,mx(k.skin,'#7a2c1c',.25)+'00');E(nx,ny,22*a,17*a,g);
  for(const d of [-1,1]){c.beginPath();c.moveTo(nx+d*17*a,ny-3);c.quadraticCurveTo(nx+d*23*a,ny+10,nx+d*11*a,ny+12);S(2.6,'rgba(110,45,28,.55)');E(nx+d*8*a+yaw*3,ny+12,4.4*a,2.5,'rgba(70,22,14,.7)')}
  blur(2,()=>E(nx-6,ny-8,6,4,'rgba(255,255,255,.65)'));blur(4,()=>E(nx-4+yaw*3,ny-34,4,20,'rgba(255,240,215,.38)'))}
 eyes(k,M,o,pr,ph);mouth(k,M,o,pr,jaw);
 M?hairFrontM(k,yaw,pit):hairA(k,yaw,pit);
 if(M)for(const d of [-1,1]){const ex=d*(ww+1)-yaw*14;c.beginPath();c.arc(ex,62,13,0,7);S(6,'#9A6416');c.beginPath();c.arc(ex,62,13,0,7);S(4,'#F5BE45');c.beginPath();c.arc(ex,62,13,3.3,4.6);S(2,'#FFF3C4')}}
function eyes(k,M,o,pr,ph){const up=o.up||0,ang=o.brow||0,big=o.big||1,bl=((T+ph)%3.3),bk=bl<.14?Math.sin(bl/.14*Math.PI):0,[lx,ly]=o.look||[0,0];
 for(const d of [-1,1]){const [x,y,z]=pr(d*42,-22),rx=(M?31:28)*(.42+.58*z)*Math.sqrt(big),ry=(M?32:28)*big,op=cl((1-(o.lid==null?.14:o.lid))*(1-bk),.02,1);
  blur(8,()=>E(x,y+1,rx+9,ry+9,M?'rgba(170,70,50,.30)':'rgba(95,40,20,.38)'));
  const sh=()=>{c.beginPath();c.ellipse(x,y,rx,ry,0,0,7)};c.save();sh();c.clip();const g=c.createRadialGradient(x-5,y+4,4,x,y,ry*1.1);g.addColorStop(0,'#FFFFFF');g.addColorStop(.65,'#F4EEF2');g.addColorStop(1,'#B9AFC8');c.fillStyle=g;c.fillRect(x-40,y-40,80,80);
  const ix=x+lx*rx*.36,iy=y+ly*ry*.34,ir=ry*.70;const q=c.createRadialGradient(ix,iy+ir*.35,1,ix,iy,ir);q.addColorStop(0,mx(k.iris,'#FFB35C',.62));q.addColorStop(.6,k.iris);q.addColorStop(.9,mx(k.iris,'#120603',.65));q.addColorStop(1,'#120603');E(ix,iy,ir*(.5+.5*z),ir,q);
  for(let i=0;i<22;i++){const a=i/22*6.28;c.beginPath();c.moveTo(ix+Math.cos(a)*ir*.5,iy+Math.sin(a)*ir*.5);c.lineTo(ix+Math.cos(a)*ir*.84,iy+Math.sin(a)*ir*.84);S(1,'rgba(255,200,130,.28)')}
  E(ix,iy,ir*.47,ir*.47,'#090405');blur(6,()=>E(x,y-ry-2,rx*1.15,ry*.62,'rgba(50,20,50,.55)'));E(ix-ir*.34,iy-ir*.38,ir*.25,ir*.28,'#fff');E(ix+ir*.34,iy+ir*.36,ir*.11,ir*.11,'rgba(255,255,255,.8)');
  // lids close over the ball
  const ty=y-ry+2*ry*(1-op)*.92,sq=o.sq==null?(o.grin?.52:.34):o.sq;c.beginPath();c.moveTo(x-50,y-60);c.lineTo(x+50,y-60);c.lineTo(x+rx+3,mix(ty+ry*.62,y+4,1-op));c.quadraticCurveTo(x,ty-ry*.34+ (1-op)*ry*.9,x-rx-3,mix(ty+ry*.62,y+4,1-op));c.closePath();const lg=c.createLinearGradient(0,y-ry,0,y+ry);lg.addColorStop(0,k.lid);lg.addColorStop(1,mx(k.lid,'#FFE2B8',.25));c.fillStyle=lg;c.fill();
  if(sq){c.beginPath();c.ellipse(x,y+ry*(2.3-sq),rx*1.55,ry*1.2,0,0,7);c.fillStyle=mx(k.skin,'#FFE2B8',.12);c.fill();S(2,'rgba(110,40,25,.4)')}
  c.restore();
  // lash line
  const e0=mix(ty+ry*.62,y+4,1-op),mid=ty-ry*.34+(1-op)*ry*.9;const lp=()=>{c.beginPath();c.moveTo(x-rx-1,e0);c.quadraticCurveTo(x,mid,x+rx+1,e0)};lp();S(M?6:4.2,'#1B0E0C');
  if(M)for(let i=0;i<4;i++){const u=.66+i*.11,X=x+d*rx*(2*u-1),Y=mix(mix(e0,mid,2*u*(1-u)*1.0),e0,(u-.6)*1.3);c.beginPath();c.moveTo(X,Y);c.quadraticCurveTo(X+d*5,Y-5,X+d*(8+i*3),Y-15+i*2.6);S(3.4-i*.3,'#1B0E0C')}
  c.beginPath();c.moveTo(x-rx*.9,mid-3+ry*.16);c.quadraticCurveTo(x,mid-9,x+rx*.9,mid-3+ry*.16);S(2,'rgba(90,35,22,.45)');
  // brow made of hairs
  const r=rnd(d+9),bw=M?9:15,n=M?30:46;for(let i=0;i<n;i++){const u=i/(n-1),[bx,by]=pr(d*(17+u*60),0),yy=by-(M?57:63)-up*1.5-15*Math.sin(Math.PI*Math.min(1,u*.9+.12))+13*u+ang*(1-u)*15-(ang<0?0:0),hh=bw*(.55+.6*Math.sin(Math.PI*(u*.78+.18)));c.beginPath();c.moveTo(bx,yy+hh*.5);c.lineTo(bx+d*(5+5*u),yy-hh*.5+u*5);S(M?3.2:4.4,r()<.25?mx(k.hair,'#8a5a40',.35):mx(k.hair,'#000000',.15))}}
 if(!M){const [x1,y1]=pr(-43,-20),[x2]=pr(43,-20),P=[];for(const d of [-1,1]){const [x,y,z]=pr(d*43,-20),rx=42*(.35+.65*z);P.push([x,y,rx]);blur(4,()=>{c.beginPath();c.ellipse(x+3,y+6,rx,41,0,0,7);S(7,'rgba(50,15,15,.38)')});c.save();c.beginPath();c.ellipse(x,y,rx,41,0,0,7);c.clip();c.globalAlpha=.16;c.fillStyle='#fff';c.beginPath();c.moveTo(x-rx*.5,y-50);c.lineTo(x-rx*.05,y-50);c.lineTo(x-rx*.7,y+50);c.lineTo(x-rx*1.15,y+50);c.fill();c.restore()}
  const fr=(w,s,dy)=>{for(const [x,y,rx] of P){c.beginPath();c.ellipse(x,y+dy,rx,41,0,0,7);S(w,s)}c.beginPath();c.moveTo(P[0][0]+P[0][2]-2,y1-8+dy);c.quadraticCurveTo((P[0][0]+P[1][0])/2,y1-20+dy,P[1][0]-P[1][2]+2,y1-8+dy);S(w,s);for(const d of [0,1]){const q=d?1:-1;c.beginPath();c.moveTo(P[d][0]+q*P[d][2],y1-8+dy);c.lineTo(q*104-o0*0,y1-12+dy);S(w*.9,s)}};const o0=0;fr(7.5,'#17131A',0);fr(2,'rgba(170,170,205,.65)',-2)}}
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
 else{const my=(uy+ly)/2+cv*2;const lp=()=>{c.beginPath();c.moveTo(xl,cy);c.bezierCurveTo(mix(xl,X,.45),q(my)-th*.9,X-7,q(my)-th,X,my-th*.45);c.bezierCurveTo(X+7,q(my)-th,mix(xr,X,.45),q(my)-th*.9,xr,cy);c.bezierCurveTo(mix(xr,X,.4),q(my)+th*1.35,mix(xl,X,.4),q(my)+th*1.35,xl,cy);c.closePath()};lp();const g=c.createLinearGradient(0,my-th,0,my+th);g.addColorStop(0,mx(k.lip,'#4a1020',.2));g.addColorStop(1,mx(k.lip,'#FFD0C8',.25));c.fillStyle=g;c.fill();c.beginPath();c.moveTo(xl-2,cy);c.bezierCurveTo(mix(xl,X,.45),q(my),mix(xr,X,.45),q(my),xr+2,cy);S(2.8,'rgba(70,12,18,.85)');blur(1.5,()=>E(X-W*.2,my+th*.55,W*.26,1.8,'rgba(255,255,255,.55)'))}
 for(const e of [xl,xr])blur(3,()=>E(e,cy,4,4,'rgba(90,25,20,.5)'))}
// curls: back to front, lit from the upper left
const CU=(()=>{const r=rnd(31),a=[];for(let i=0;i<260;i++){const t=Math.PI*(1.0+r()*1.0),R=Math.sqrt(r());const X=Math.cos(t)*124*(.25+.8*R),Y=-66+Math.sin(t)*100*(.34+.72*R);a.push([X,Y,13+r()*10,r()*6.28,r()<.5?1:-1,r()])}for(const d of [-1,1])for(let i=0;i<24;i++)a.push([d*(106+r()*9),-78+r()*52,8+r()*5,r()*6.28,d,r()]);for(let i=0;i<30;i++)a.push([-92+i*6.3,-108+Math.sin(i*1.7)*6+16*Math.pow((i-15)/15,2),15+r()*7,r()*6.28,r()<.5?1:-1,r()]);return a})();
function hairA(k,yaw,pit){const sx=yaw*9,sy=pit*8;c.save();c.translate(sx,sy);blur(8,()=>{c.beginPath();c.ellipse(0,-98,108,60,0,Math.PI,0);c.fillStyle=k.hair;c.fill()});c.beginPath();c.moveTo(-104,-30);c.bezierCurveTo(-128,-190,128,-190,104,-30);c.bezierCurveTo(98,-92,62,-112,0,-112);c.bezierCurveTo(-62,-112,-98,-92,-104,-30);c.fillStyle=mx(k.hair,'#000000',.2);c.fill();
 CU.forEach(([x,y,R,a,d,u])=>{const lit=cl(.55-x/260-(y+80)/190),sw=Math.sin(T*1.6+x*.03)*.05;const sp=(w,s,o)=>{c.beginPath();for(let j=0;j<=13;j++){const q=j/13,an=a+sw+d*q*5.1,rr=R*(1-.62*q);const X=x+Math.cos(an)*rr+o,Y=y+Math.sin(an)*rr*.9+o;j?c.lineTo(X,Y):c.moveTo(X,Y)}S(w,s)};sp(9.5,'rgba(5,2,3,.75)',1.6);sp(7.2,mx(k.hair,k.hl,lit*.45+u*.10),0);sp(1.9,mx(k.hair,'#C9A894',lit*.60),-1.5)});c.restore()}
function hairFrontM(k,yaw,pit){const r=rnd(55),px=-10+yaw*26,py=-136+pit*6;c.save();
 const cap=()=>{c.beginPath();c.moveTo(-110,10);c.bezierCurveTo(-128,-120,-70,-164,px,-156);c.bezierCurveTo(74,-166,128,-116,110,10);c.bezierCurveTo(108,-62,84,-112,px+4,-130);c.bezierCurveTo(-84,-112,-108,-62,-110,10);c.closePath()};blur(7,()=>{c.translate(3,9);cap();c.fillStyle='rgba(70,20,15,.45)';c.fill()});cap();c.fillStyle=mx(k.hair,'#160806',.2);c.fill();
 for(const d of [-1,1])for(let i=0;i<64;i++){const u=i/63,wob=r()*6.28,out=106+u*20,am=9+r()*13,len=190+r()*85,p=[];for(let j=0;j<=12;j++){const q=j/12;let X,Y;if(q<.42){const v=q/.42,an=v*Math.PI/2;X=px+(d*out-px)*Math.sin(an);Y=mix(py+6-u*26+Math.abs(X-px)*.0,-28,1-Math.cos(an))-(16+20*u)*Math.sin(an*2)*.5}else{const v=(q-.42)/.58;X=d*(out+10+20*Math.sin(v*2.7))-d*10*(1-v)+am*Math.min(1,v*2.2)*Math.sin(wob*.25+v*9.5+d+Math.sin(T*1.4)*.3);Y=-28+v*len}p.push([X,Y])}
  const lt=d<0?.36:.10;lock(p,5.2+r()*3.5,mx(k.hair,k.hl,lt*r()+(u>.3&&u<.7?.10:0)),r()<.6?`rgba(235,170,115,${(d<0?.34:.15)*r()+.04})`:0)}
 // soft shine band
 blur(9,()=>{c.globalAlpha=.34;for(const d of [-1,1]){c.beginPath();c.ellipse(d*62+px*.4,-112,40,13,d*.62,0,7);c.fillStyle='#F0B07C';c.fill()}c.globalAlpha=1});c.restore()}
// forearm coming up from below with a real hand: t = open | point | fist
function armUp(k,M,sd,h,br){const [x,y]=h,t=h[2]||'open',col=M?k.top:k.jac,ex=sd*(M?196:212),ey=400,a=Math.atan2(y-ey,x-ex),wx=x-Math.cos(a)*34,wy=y-Math.sin(a)*34;
 const ar=()=>{c.beginPath();c.moveTo(ex,ey+80);c.lineTo(ex,ey);c.lineTo(wx,wy)};blur(10,()=>{c.translate(10,12);ar();S(64,'rgba(10,5,35,.42)')});ar();S(66,mx(col,'#0a0a22',.55));c.save();c.translate(-2,-1);ar();S(58,mx(col,'#0a0a22',.15));c.restore();blur(7,()=>{c.translate(-11,-3);ar();S(20,mx(col,'#ffffff',.26))});
 if(M){ar();S(9,'#B97F22');ar();S(6,'#F3BE4A')}
 c.save();c.translate(wx,wy);c.rotate(a);const cu=()=>{c.beginPath();c.roundRect(-14,-36,24,72,10)};vol(cu,mx(col,'#ffffff',.05),{box:[-14,-36,10,36],d:.5,h:.25,b:6});
 c.translate(34,0);c.scale(1.12,1.12);const sk=k.skin,dk=mx(sk,'#6a2018',.52),f=(p,w)=>{const P=()=>{c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5])};P();S(w+4,dk);P();S(w,sk);c.save();c.translate(-1,sd<0?2.5:-2.5);P();S(w*.36,mx(sk,'#FFE9CC',.5));c.restore()};
 const th=-sd; // thumb side points to the body
 if(t=='open'){f([-6,th*16,6,th*34,20,th*40],15);for(let i=0;i<4;i++){const q=(i-1.5);f([10,-th*q*11,30,-th*q*14,49-Math.abs(q)*4+(i==3?-5:0),-th*q*18],14)}}
 if(t=='point'){for(let i=1;i<4;i++)f([10,-th*(i-1.5)*12,24,-th*(i-1.5)*13,14,-th*(i-1.5)*12],15);f([8,th*16,34,th*17,60,th*16],14)}
 if(t=='fist')for(let i=0;i<4;i++)f([8,-th*(i-1.5)*12,24,-th*(i-1.5)*12,16,-th*(i-1.5)*12],15);
 const pm=()=>{c.beginPath();c.ellipse(-2,0,24,26,0,0,7)};pm();S(3,dk);vol(pm,sk,{box:[-26,-26,22,26],d:.3,h:.25,lo:'#6a2018',b:7,rim:.2});
 if(t!='open')f([-8,th*18,10,th*26,20,th*8],14);c.restore()}
return{draw}})();
