// The Psyched Mind cast v2 (22 Dec 2026): Sam (psi hair), Maya (curls), Zoe (bun). Original characters, canvas 1080x1920.
const O='#1d1a2b',W=1080,H=1920;let c,T=0;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,t)=>a+(b-a)*t;
const P=(t,a,d)=>cl((t-a)/d),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,3);
const back=x=>x<=0?0:x>=1?1:1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const at=(x,y,s,r,f)=>{c.save();c.translate(x,y);c.rotate(r||0);if(Array.isArray(s))c.scale(s[0],s[1]);else c.scale(s,s);f();c.restore()};
const fs=(f,l=7,s=O)=>{if(f){c.fillStyle=f;c.fill()}if(l){c.lineWidth=l;c.strokeStyle=s;c.lineJoin=c.lineCap='round';c.stroke()}};
const rr=(x,y,w,h,r,f,l=7,s)=>{c.beginPath();c.roundRect(x,y,w,h,r);fs(f,l,s)};
const el=(x,y,a,b,f,l=7,r=0,s)=>{c.beginPath();c.ellipse(x,y,a,b,r,0,7);fs(f,l,s)};
const pl=(p,f,l=7,s,z=1)=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));z&&c.closePath();fs(f,l,s)};
const ln=(p,w,s)=>{pl(p,0,w,s,0)};
const cu=(a,b,d,w,s)=>{c.beginPath();c.moveTo(...a);c.quadraticCurveTo(...b,...d);fs(0,w,s)};
const tx=(s,x,y,z,f='#fff',o=0,font='Anton',al='center')=>{c.font=`${z}px "${font}"`;c.textAlign=al;c.textBaseline='middle';c.lineJoin='round';if(o){c.lineWidth=o;c.strokeStyle=O;c.strokeText(s,x,y)}c.fillStyle=f;c.fillText(s,x,y)};
const CAST={sam:{p:'man',top:'#E8A93A',topD:'#C98A1F',skin:'#B07A52',leg:'#3A4B78'},maya:{p:'woman',top:'#FF7A6B',topD:'#E05A4D',skin:'#E5B48F',leg:'#46407A'},fut:{p:'old',top:'#8A7A5A',topD:'#6F6146',skin:'#A87450',leg:'#3E3A4E'},zoe:{p:'leo',top:'#2FA58C',topD:'#1F8470',skin:'#7A4B30',leg:'#4A4458'}};
HUM.P.old={skin:'#A87450',skinD:'#8A5C3C',hair:'#A9A9B8',shirt:'#8A7A5A',shirtD:'#6F6146',lip:'#7A4038',iris:'#2A1A12',style:'man'};
HUM.P.leo={skin:'#7A4B30',skinD:'#5F3821',hair:'#15100E',shirt:'#2FA58C',shirtD:'#1F8470',lip:'#5A2A22',iris:'#20130D',style:'man'};
// two real bones: shoulder -> elbow -> wrist. The elbow always points down/outward, like a person's.
function arm(sx,sy,hx,hy,k){const side=Math.sign(sx)||1,dx=hx-sx,dy=hy-sy,d=Math.max(1,Math.hypot(dx,dy)),B=Math.max(100,d/2+1.5),h=Math.sqrt(Math.max(0,B*B-d*d/4)),nx=-dy/d,ny=dx/d,mx=sx+dx/2,my=sy+dy/2;
 const sc=q=>q*(nx*side+ny*.9),q=sc(1)>=sc(-1)?1:-1,ex=mx+nx*h*q,ey=my+ny*h*q;
 const path=(w,s)=>{c.beginPath();c.moveTo(sx,sy);c.arcTo(ex,ey,hx,hy,26);c.lineTo(hx,hy);fs(0,w,s)};
 path(58,k.topD);path(47,k.top);el(sx-side*4,sy+2,27,27,k.top,0);
 const a=Math.atan2(hy-ey,hx-ex);at(hx,hy,1,a,()=>{rr(-20,-25,15,50,6,k.topD,0);el(9,0,25,23,k.skin,0);el(8,-side*19*(Math.cos(a)>=0?1:-1)*side,15,9,k.skin,0,-.5*(Math.cos(a)>=0?1:-1))});
 return[hx,hy]}
// o: L,R hand targets (local, feet at 0,0), look[-1..1,-1..1], brow, mouth, lid, tilt, bob, hold(fn at R hand), back(draw arms behind)
function who(n,x,y,s,o={}){const k=CAST[n],ph=n.length*1.7+n.charCodeAt(0),br=Math.sin(T*2.2+ph)*5;
 at(x,y,o.flip?[-s,s]:s,0,()=>{
  const J=o.jump||0,sq=o.sq||0,wk=o.walk!=null?Math.sin(o.walk*6.283):0;el(0,4,130*(1-J/500),20*(1-J/500),'rgba(20,10,40,.22)',0);c.translate(0,-J-Math.abs(wk)*14);c.scale(1+sq,1-sq);c.rotate((o.lean||0)+wk*.035);
  for(const q of [-44,44]){c.save();if(wk){c.translate(q*(1-.5*Math.abs(wk)),-140);c.rotate(wk*.42*Math.sign(q));c.translate(-q,140)}ln([[q,-140],[q+(o.step||0)*Math.sign(q),-34]],58,k.leg);c.beginPath();c.ellipse(q+10,-6,46,24,0,Math.PI,0);c.closePath();fs('#F6F1E7',0);c.fillStyle='rgba(20,10,40,.35)';c.fillRect(q-36,-9,92,7);c.restore()}
  // resting hands hang down; hands on hips only when annoyed (brow > .5)
  const rest=p=>(o.brow||0)<=.5&&Math.abs(p[0])>=100&&Math.abs(p[0])<=125&&p[1]>=-206&&p[1]<=-180?[Math.sign(p[0])*142,-150]:p,L=rest(o.L||[-122,-185]),R=rest(o.R||[122,-185]);
  c.save();c.translate(0,br*.5);
  if(o.back||o.behind)arm(-94,-338,L[0],L[1],k);
  const body=()=>{c.beginPath();c.moveTo(-106,-118);c.lineTo(-114,-320);c.quadraticCurveTo(-112,-384,-52,-390);c.lineTo(52,-390);c.quadraticCurveTo(112,-384,114,-320);c.lineTo(106,-118);c.closePath()};
  body();fs(k.top,0);c.save();c.clip();
  if(n=='maya'){c.fillStyle='rgba(255,255,255,.85)';for(let i=0;i<4;i++)c.fillRect(-130,-322+i*58,260,16)}
  c.fillStyle='rgba(30,0,60,.09)';c.fillRect(44,-420,100,340);
  if(n!='maya'){c.fillStyle=k.topD;c.fillRect(-120,-140,240,24)}c.restore();
  c.fillStyle=k.topD;c.beginPath();c.ellipse(0,-384,n=='maya'?48:64,n=='maya'?17:25,0,0,Math.PI);c.fill();
  if(n=='sam'){ln([[-15,-362],[-19,-290]],5,k.topD);ln([[15,-362],[19,-290]],5,k.topD);c.beginPath();c.roundRect(-58,-226,116,66,18);fs(k.topD,0)}
  c.beginPath();c.roundRect(-25,-436,50,58,14);fs(HUM.P[k.p].skinD,0);
  at(0,-512+br*.5,1.1,(o.tilt||0)+Math.sin(T*1.3+ph)*.018,()=>{head(k,o,ph)});
  if(!o.back&&!o.behind&&!o.noL)arm(-94,-338,L[0],L[1],k);
  if(o.hold){const L2=R;at(L2[0],L2[1],1,0,o.hold)}
  arm(94,-338,R[0],R[1],k);c.restore()})}
function head(k,o,ph){const p=HUM.P[k.p],[lx,ly]=o.look||[0,0],b=o.brow||0,m=o.mouth||'smile',big=o.big||1;HUM.set(c,T+ph);
 const M={smile:[.8,0,1],flat:[0,0,.8],sad:[-.85,0,.85],o:[0,.75+(o.mo||0)*.3,.55],wavy:[-.45,.3,1],grin:[1,.55,1.12],cry:[-1,.7,1.05]}[m];
 const e={by:-(o.up||0)*.9+(b>0?b*7:b*2),ti:b>0?-b*13:-b*11,open:(1+(big-1)*1.5)*(1-(o.lid||0)),sq:m=='grin'?.35:m=='smile'?.12:0,cv:M[0],mo:M[1],mw:M[2],asym:0,sm:0,mx:lx*5};
 HUM.hairBack(p);for(const d of [-1,1])el(d*84,4,14,22,p.skin,0);el(0,0,84,102,p.skin,0);
 if(k.p!='maya'&&p.style=='man')el(78,-46,13,34,p.hair,0,-.25);
 HUM.face(p,e,lx,ly,((T+ph)%3.7)<.11);HUM.hairFront(p);
 if(k.p=='leo'){for(let i=0;i<9;i++)el(-72+i*18,-96-Math.sin((i+.5)/9*3.14)*26,20,20,p.hair,0);for(const d of [-1,1]){c.beginPath();c.roundRect(d*35-31,-31,62,50,17);fs(0,6,'#F6D27A')}ln([[-5,-12],[5,-12]],6,'#F6D27A')}
 if(k.p=='old'){for(const d of [-1,1]){c.beginPath();c.moveTo(d*2,24);c.quadraticCurveTo(d*30,14,d*46,38);c.quadraticCurveTo(d*24,40,d*2,34);c.closePath();fs('#A9A9B8',0);ln([[d*62,-2],[d*72,-8]],3,'#8A5C3C');ln([[d*62,6],[d*73,6]],3,'#8A5C3C')}}
 if(o.sweat)for(let i=0;i<3;i++){const u=((T*1.1+i*.37)%1),sx=[-112,114,-100][i];at(sx,-95+u*110,1,0,()=>{c.globalAlpha*=1-u*u;c.beginPath();c.moveTo(0,-20);c.quadraticCurveTo(20,8,0,14);c.quadraticCurveTo(-20,8,0,-20);fs('#8fe0ff',4)})}
 if(o.tears)for(const q of [-1,1])for(let i=0;i<5;i++){const u=((T*1.6+i/5)%1);el(q*(48+u*85),8-Math.sin(u*3.1)*60+u*130,12,15,'#7fd6ff',4)}}
function tag(x,y,s,r,to,from,o={}){at(x,y,s,r,()=>{pl([[-150,0],[-105,-85],[190,-85],[190,85],[-105,85]],o.f||'#FFF6DE',8);el(-104,0,15,15,O,0);tx(o.raw?to:'TO: '+to,48,-34,48,O);tx(o.raw?from:'FROM: '+from,48,32,o.raw?64:48,o.hot||'#D8283C')})}
function candle(x,y,s,r=0,o={}){at(x,y,s,r,()=>{if(o.glow){const g=c.createRadialGradient(0,-60,20,0,-60,260);g.addColorStop(0,'rgba(255,225,120,.75)');g.addColorStop(1,'rgba(255,225,120,0)');c.fillStyle=g;c.fillRect(-260,-320,520,520)}
 // glass jar candle with wick and flame + gift bow
 rr(-64,-126,128,140,26,'#FBE7F0',8);c.save();c.beginPath();c.roundRect(-58,-120,116,128,20);c.clip();c.fillStyle='#FFB3CC';c.fillRect(-60,-88,120,110);c.beginPath();c.ellipse(0,-88,60,12,0,0,7);c.fillStyle='#FFD3E1';c.fill();c.fillStyle='rgba(255,255,255,.55)';c.fillRect(-46,-114,13,116);c.restore();
 ln([[0,-88],[0,-134]],8,O);const f=Math.sin(T*17+x*.1)*4;c.beginPath();c.moveTo(f,-212);c.quadraticCurveTo(34,-160,0,-132);c.quadraticCurveTo(-34,-160,f,-212);fs('#FFB52E',7);c.beginPath();c.moveTo(f*.6,-180);c.quadraticCurveTo(14,-152,0,-140);c.quadraticCurveTo(-14,-152,f*.6,-180);fs('#FFF3B0',0);
 rr(-64,-58,128,46,0,'#E0263F',6);tx('VANILLA',0,-33,30,'#fff');
 c.beginPath();c.moveTo(0,-62);c.bezierCurveTo(-62,-104,-62,-36,0,-62);c.bezierCurveTo(62,-104,62,-36,0,-62);fs('#E0263F',6);el(0,-62,11,10,'#E0263F',5)})}
const gift=(x,y,s,f,rb,r=0)=>at(x,y,s,r,()=>{rr(-80,-120,160,120,10,f,8);c.fillStyle=rb;c.fillRect(-14,-116,28,112);rr(-92,-146,184,38,8,f,8);c.fillStyle=rb;c.fillRect(-14,-142,28,30);c.beginPath();c.moveTo(0,-148);c.bezierCurveTo(-75,-215,-75,-130,0,-148);c.bezierCurveTo(75,-215,75,-130,0,-148);fs(rb,7)});
const wall=(a,b,fl,y=1290)=>{const g=c.createLinearGradient(0,0,0,y);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(-200,-200,W+400,H+400);c.fillStyle=fl;c.fillRect(-200,y,W+400,H);ln([[-200,y],[W+200,y]],9,O)};
const pop=(x,y,k,f)=>k>0&&at(x,y,back(k),0,f);
const rays=(x,y,col,a=.35)=>{c.save();c.globalAlpha=a;c.fillStyle=col;for(let i=0;i<14;i++){const q=i/14*6.283+T*.15;c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(q)*1800,y+Math.sin(q)*1800);c.lineTo(x+Math.cos(q+.224)*1800,y+Math.sin(q+.224)*1800);c.fill()}c.restore()};

const spr=(t,f=15,d=6)=>t<=0?0:1-Math.exp(-t*d)*Math.cos(t*f);
const bump=(t,d=.4)=>t>0&&t<d?Math.sin(t/d*Math.PI):0;
HUM.P.gran={skin:'#C48A62',skinD:'#A06C48',hair:'#D9D9E3',shirt:'#8E5AA8',shirtD:'#744790',lip:'#8A3A44',iris:'#2A1A12',style:'man'};
const pill=(s,x,y,f,col='#fff',z=64,w)=>{c.font=z+'px Anton';w=w||c.measureText(s).width+70;rr(x-w/2,y-z*.82,w,z*1.64,z*.4,f,9);tx(s,x,y+3,z,col)};
function book(x,y,s,r,f,a,b,disc){at(x,y,s,r,()=>{rr(-105,-250,210,250,10,f,8);if(disc){c.fillStyle='rgba(0,0,0,.25)';c.fillRect(-101,-246,16,242);el(4,-128,58,58,'#E9EEF5',6);el(4,-128,58,58,'rgba(120,200,255,.35)',0);el(4,-128,15,15,f,5)}else{c.fillStyle='rgba(255,255,255,.9)';c.fillRect(-78,-172,156,92);for(let q=0;q<3;q++){c.fillStyle='rgba(0,0,0,.25)';c.fillRect(-62,-156+q*24,q==2?80:124,10)}}
 const fit=(t,yy,z)=>{c.font=z+'px Anton';const w=c.measureText(t).width;tx(t,4,yy,Math.min(z,z*172/w),'#fff')};fit(a,-212,46);fit(b,-36,40)})}
function scissors(x,y,s,o,r=0){at(x,y,s,r,()=>{for(const q of [-1,1])at(0,0,1,q*o,()=>{pl([[-6,-9*1],[92,-3],[98,4],[-6,10]],'#E9EEF5',5);ln([[-6,0],[-34,q*13]],15,'#E0263F');c.beginPath();c.ellipse(-60,q*24,27,20,q*.3,0,7);fs(0,19,O);c.beginPath();c.ellipse(-60,q*24,27,20,q*.3,0,7);fs(0,10,'#E0263F')});el(0,0,7,7,'#C9A227',4)})}
function ringbox(x,y,s,r=0){at(x,y,s,r,()=>{pl([[-92,-60],[92,-60],[78,-178],[-78,-178]],'#5A3FD6',8);pl([[-66,-70],[66,-70],[58,-160],[-58,-160]],'#F2ECFF',0);c.beginPath();c.arc(0,-66,44,Math.PI*1.0,0);fs(0,24,O);c.beginPath();c.arc(0,-66,44,Math.PI*1.0,0);fs(0,13,'#FFC72E');pl([[-28,-128],[28,-128],[38,-148],[20,-168],[-20,-168],[-38,-148]],'#A9ECFF',7);ln([[-38,-148],[38,-148]],4,O);rr(-92,-62,184,84,12,'#7A5CFF',8);for(const q of [-1,1])ln([[q*62,-172-10],[q*78,-205]],6,'#fff');ln([[0,-190],[0,-222]],6,'#fff')})}
