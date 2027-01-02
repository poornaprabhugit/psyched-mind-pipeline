// Arjun + Maya as fully drawn 2D characters, traced in the proportions of the user's own 3D ones (strip coordinates 720x388)
const TOON=(()=>{let c,T=0;const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,t)=>a+(b-a)*t,rnd=s=>()=>{s=(s*16807)%2147483647;return s/2147483647};
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mx=(a,b,t)=>{a=hex(a);b=hex(b);return'#'+a.map((v,i)=>Math.round(mix(v,b[i],cl(t))).toString(16).padStart(2,'0')).join('')};
const blur=(b,f)=>{c.save();c.filter=`blur(${b*K}px)`;f();c.restore()};let K=2;
const fill=s=>{c.fillStyle=s;c.fill()},S=(w,s)=>{c.lineWidth=w;c.strokeStyle=s;c.lineCap=c.lineJoin='round';c.stroke()},E=(x,y,a,b,f,r=0)=>{c.beginPath();c.ellipse(x,y,Math.abs(a),Math.abs(b),r,0,7);if(f)fill(f)};
// smooth curve through points
const sp=(p,closed)=>{const n=p.length,g=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)];c.moveTo(...p[0]);for(let i=0;i<(closed?n:n-1);i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2);c.bezierCurveTo(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,...d)}};
const blob=p=>{c.beginPath();sp(p,1);c.closePath()},line=(p,w,s)=>{c.beginPath();sp(p);S(w,s)};
const grad=(x0,y0,x1,y1,...st)=>{const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach((s,i)=>g.addColorStop(i/(st.length-1),s));return g},rad=(x,y,r0,r1,...st)=>{const g=c.createRadialGradient(x,y,r0,x,y,r1);st.forEach((s,i)=>g.addColorStop(i/(st.length-1),s));return g};
const inside=(path,f)=>{c.save();path();c.clip();f();c.restore()};
// sample a guide curve
const cr=(p,u)=>{const n=p.length-1,i=Math.min(n-1,Math.floor(u*n)),t=u*n-i,a=p[Math.max(0,i-1)],b=p[i],d=p[i+1],e=p[Math.min(n,i+2)];return[0,1].map(k=>.5*(2*b[k]+(d[k]-a[k])*t+(2*a[k]-5*b[k]+4*d[k]-e[k])*t*t+(3*b[k]-a[k]-3*d[k]+e[k])*t*t*t))};
function lock(g,w,col,hi,tip=.9){const N=18,L=[],R=[],M=[];for(let i=0;i<=N;i++){const u=i/N,[x,y]=cr(g,u),[p,q]=cr(g,Math.min(1,u+.02)),[r,s]=cr(g,Math.max(0,u-.02)),l=Math.hypot(p-r,q-s)||1,nx=-(q-s)/l,ny=(p-r)/l,t=w*Math.pow(Math.sin(Math.PI*(.20+.56*u)),.8)*Math.pow(1-Math.pow(u,2.6),.85)*Math.sqrt(Math.min(1,u/.16+.03));L.push([x+nx*t,y+ny*t]);R.unshift([x-nx*t,y-ny*t]);M.push([x+nx*t*.35,y+ny*t*.35])}
 c.beginPath();sp(L);R.forEach(q=>c.lineTo(...q));c.closePath();fill(col);if(hi){c.beginPath();sp(M.slice(2,14));S(w*.22,hi)}}
// fan of locks between neighbouring guides
function fan(G,n,w,base,lite,seed,lit){const r=rnd(seed),A=[];for(let i=0;i<G.length-1;i++)for(let k=0;k<n;k++){const t=(k+r()*.5)/n,g=G[i].map((p,j)=>[mix(p[0],G[i+1][j][0],t)+(r()-.5)*3,mix(p[1],G[i+1][j][1],t)+(r()-.5)*3]);A.push([g,(i+t)/(G.length-1),r()])}
 A.forEach(([g,u,q])=>{const l=lit(u);lock(g,w*1.1,mx(base,'#000000',.38));lock(g,w*(.9+.25*q),mx(base,lite,l*.45*q+.06),q>.5?mx(base,lite,.25+.5*l):0)})}
const SK={A:{s:'#DB9468',d:'#A95B3C',l:'#F6BE92'},M:{s:'#EDAE85',d:'#C2714F',l:'#FFD9B4'}};
function skin(path,k,bx){const[x0,y0,x1,y1]=bx,w=x1-x0,h=y1-y0;inside(path,()=>{c.fillStyle=rad(x0+w*.42,y0+h*.36,w*.06,w*.82,k.l,k.s,mx(k.s,k.d,.62));c.fillRect(x0-20,y0-20,w+40,h+40);blur(5,()=>{c.translate(-3,-4);path();S(9,k.d+'70')})});path();S(1,mx(k.d,'#5a2414',.35)+'90')}
function eye(x,y,rx,ry,ix,iy,ir,o,M,d){const op=cl(1-(o.lid||0)-(o.blink||0),.04,1),top=mix(y+ry*.55,y-ry,op);const p=()=>{c.beginPath();c.moveTo(x-rx,y+2);c.bezierCurveTo(x-rx*.72,top-ry*.28,x+rx*.72,top-ry*.28,x+rx,y+(M?-1:2));c.bezierCurveTo(x+rx*.66,y+ry*1.28,x-rx*.66,y+ry*1.28,x-rx,y+2);c.closePath()};
 blur(3,()=>{c.translate(0,1);p();S(5,'rgba(120,50,30,.35)')});
 inside(p,()=>{c.fillStyle=rad(x,y+3,2,rx*1.15,'#FFFFFF','#F8F3F2','#C9BCC6');c.fillRect(x-40,y-40,80,80);const X=ix+(o.look?o.look[0]*5:0),Y=iy+(o.look?o.look[1]*4:0);E(X,Y,ir,ir,'#1A0B06');E(X,Y,ir*.93,ir*.93,rad(X,Y+ir*.45,1,ir*1.05,'#D08A45','#7C4320','#3A1B0C'));E(X,Y,ir*.52,ir*.52,'#0A0403');E(X+ir*.36,Y-ir*.38,ir*.24,ir*.26,'#FFF');E(X-ir*.42,Y+ir*.42,ir*.11,ir*.11,'rgba(255,255,255,.7)');blur(3,()=>{c.beginPath();c.ellipse(x,top-ry*.18,rx*1.1,ry*.5,0,0,7);fill('rgba(45,20,40,.5)')})});
 c.beginPath();c.moveTo(x-rx-.5,y+2);c.bezierCurveTo(x-rx*.72,top-ry*.28,x+rx*.72,top-ry*.28,x+rx+.5,y+(M?-1:2));S(M?3:2.1,'#1C0E0B');
 if(M){const o2=d*rx;for(let i=0;i<5;i++){const u=.42+i*.14,bx=x+o2*u,by=mix(top-1,y-1,Math.pow(u,3.2));c.beginPath();c.moveTo(bx,by);c.quadraticCurveTo(bx+d*2,by-3,bx+d*(3+i*1.1),by-6+i*.9);S(1.7,'#1C0E0B')}}
 c.beginPath();c.moveTo(x-rx*.8,top-ry*.16);c.quadraticCurveTo(x,top-ry*.62,x+rx*.85,top-ry*.12);S(1,'rgba(120,55,35,.55)')}
function brow(p,w,col,up,an){c.save();c.translate(0,-(up||0)*5);const n=14,L=[],R=[];for(let i=0;i<=n;i++){const u=i/n,[x,y0]=cr(p,u),y=y0-(an||0)*9*(1-u),t=w*(u<.15?.75+u*1.6:1)*Math.pow(1-u*.86,.55);L.push([x,y-t*.5]);R.unshift([x,y+t*.5])}c.beginPath();sp(L);R.forEach(q=>c.lineTo(...q));c.closePath();fill(col);blur(.7,()=>S(.8,col));const r=rnd(3);for(let i=0;i<22;i++){const u=i/22,[x,y]=cr(p,u),[q]=cr(p,Math.min(1,u+.1)),d=Math.sign(q-x),t=w*Math.pow(1-u*.86,.55);c.beginPath();c.moveTo(x,y+t*.35);c.lineTo(x+d*3,y-t*.38);S(.8,'rgba(120,85,75,.35)')}c.restore()}
// mouth: w width, o opening, s smile, r rounding (all eased by the lip sync later)
function mouth(X,Y,W,m,M){const{w,o,s,r=0}=m,h=W*w,cy=Y-s*5,uy=Y+s*2.2-o*5,ly=Y+s*3.6+o*20,b=y=>y+(y-cy)/3;const th=M?3.6:2.4,lip=M?'#CE4A58':'#B86A55',dk=M?'#9C2A3C':'#7E3D2E';
 blur(3,()=>E(X,ly+7,h*.5,3,'rgba(110,40,25,.35)'));
 const out=()=>{c.beginPath();c.moveTo(X-h-1,cy);c.bezierCurveTo(X-h*.5,b(uy)-th*1.5,X-3,b(uy)-th*1.15,X,uy-th*(M?.7:.9));c.bezierCurveTo(X+3,b(uy)-th*1.15,X+h*.5,b(uy)-th*1.5,X+h+1,cy);c.bezierCurveTo(X+h*.62,b(ly)+th*(M?1.9:1.5),X-h*.62,b(ly)+th*(M?1.9:1.5),X-h-1,cy);c.closePath()};
 out();fill(grad(0,uy-th,0,ly+th,dk,lip,mx(lip,'#FFD2C8',.35)));
 if(o>.05){const p=()=>{c.beginPath();c.moveTo(X-h,cy);c.bezierCurveTo(X-h*.5,b(uy),X+h*.5,b(uy),X+h,cy);c.bezierCurveTo(X+h*.6,b(ly),X-h*.6,b(ly),X-h,cy);c.closePath()};inside(p,()=>{c.fillStyle='#3B0C12';c.fillRect(X-50,uy-20,100,70);E(X,ly+1,h*.62,3+o*6,'#DB6670');if(r<.5){c.beginPath();c.moveTo(X-h,cy-2);c.bezierCurveTo(X-h*.5,b(uy)-6,X+h*.5,b(uy)-6,X+h,cy-2);c.bezierCurveTo(X+h*.5,b(uy)+5+o*4,X-h*.5,b(uy)+5+o*4,X-h,cy-2);fill('#FFF9F3')}blur(1.5,()=>{p();S(2.4,'rgba(40,0,8,.55)')})})}
 else{c.beginPath();c.moveTo(X-h-1,cy);c.bezierCurveTo(X-h*.5,b((uy+ly)/2),X+h*.5,b((uy+ly)/2),X+h+1,cy);S(1.5,'rgba(95,22,24,.9)')}
 if(M)blur(.8,()=>E(X-h*.15,ly+th*.5,h*.24,.9,'rgba(255,255,255,.65)'));for(const e of[-1,1])blur(1.6,()=>E(X+e*(h+2),cy,2.2,2.4,'rgba(120,45,30,.45)'))}
function brain(x,y,s){c.save();c.translate(x,y);c.scale(s,s);for(const[w,k]of[[4.4,'rgba(8,6,30,.55)'],[2.5,'#F0B640']]){c.beginPath();for(const d of[-1,1]){sp([[0,-20],[d*8,-23],[d*15,-17],[d*20,-8],[d*19,1],[d*14,8],[d*7,13],[d*6,17]]);sp([[d*3,-12],[d*9,-13],[d*11,-8]]);sp([[d*17,-3],[d*11,-4],[d*8,0]]);sp([[d*3,4],[d*8,6],[d*10,3]])}c.moveTo(0,-20);c.lineTo(0,14);c.moveTo(-6,19);c.lineTo(6,19);c.moveTo(-5,23);c.lineTo(5,23);c.moveTo(-3,27);c.lineTo(3,27);S(w,k)}c.restore()}
const cloth=(p,col,bx,f)=>{const path=()=>blob(p);inside(path,()=>{const[x0,y0,x1,y1]=bx;c.fillStyle=rad(x0+(x1-x0)*.35,y0+(y1-y0)*.18,4,Math.max(x1-x0,y1-y0)*.95,mx(col,'#FFFFFF',.20),col,mx(col,'#05051a',.5));c.fillRect(x0-20,y0-20,x1-x0+40,y1-y0+40);if(f)f();blur(4,()=>{c.translate(-2,-3);path();S(7,'rgba(5,5,25,.35)')})});path();S(.9,mx(col,'#000010',.6))};
const fold=a=>blur(1.8,()=>a.forEach(p=>{c.beginPath();sp(p);S(3.2,'rgba(3,5,20,.38)')}));
function arjun(o){const k=SK.A;
 // jacket back + neck + tee
 cloth([[160,262],[116,280],[97,305],[86,350],[82,400],[326,400],[320,350],[309,305],[290,280],[244,262]],'#2F5035',[84,262,324,400]);
 skin(()=>{blob([[168,238],[166,268],[160,290],[203,304],[246,290],[238,268],[236,238]])},k,[160,238,246,304]);blur(6,()=>E(204,262,40,14,'rgba(95,35,20,.5)'));
 cloth([[164,284],[184,294],[204,297],[224,293],[242,283],[246,340],[246,402],[160,402],[160,340]],'#262A63',[160,284,246,402],()=>fold([[[168,310],[174,345],[172,388]],[[238,306],[232,345],[236,390]]]));line([[165,285],[184,295],[204,298],[224,294],[241,284]],3,'#1B1E4C');brain(204,338,1.05);
 for(const d of[-1,1]){const q=x=>204+d*x;cloth([[q(38),262],[q(62),270],[q(92),282],[q(108),304],[q(119),350],[q(124),402],[q(44),402],[q(46),345],[q(44),300]],'#3F6B45',d<0?[78,262,166,402]:[242,262,330,402],()=>fold([[[q(78),300],[q(72),340],[q(80),392]],[[q(104),318],[q(94),345],[q(100),385]],[[q(60),290],[q(66),320],[q(58),350]]]));
  line([[q(45),296],[q(47),345],[q(45),400]],3.4,'#22382A');c.setLineDash([1.6,1.9]);line([[q(45),296],[q(47),345],[q(45),400]],1.8,'#C9CFC4');c.setLineDash([]);
  cloth([[q(33),254],[q(46),250],[q(60),262],[q(66),280],[q(58),300],[q(47),290],[q(40),275]],'#4A7A50',d<0?[138,250,172,300]:[236,250,270,300]);line([[q(62),282],[q(57),296],[q(49),288]],.9,'rgba(215,230,205,.5)')}
 c.fillStyle='#F0B640';for(const[a,b,w,h]of[[258,322,5,4],[264,322,4,4],[269,322,6,4],[276,321,3,5]])c.fillRect(a,b,w,h);line([[254,332],[268,334],[283,331]],1,'rgba(20,40,25,.6)');
 // head group
 c.save();c.translate(204,256);c.rotate(o.tilt||0);c.translate(-204,-256);
 blob([[108,70],[150,20],[230,16],[290,60],[300,120],[290,165],[270,178],[130,178],[104,160],[92,120]]);fill('#120D10');
 for(const[x,y,a,b,r]of[[108,192,15,26,-.12],[289,187,14,26,.12]]){skin(()=>{c.beginPath();c.ellipse(x,y,a,b,r,0,7)},{s:'#DC8862',d:'#9C4630',l:'#F0AC84'},[x-a,y-b,x+a,y+b]);E(x+(x<200?2:-2),y+2,a*.5,b*.58,'rgba(160,62,40,.5)',r)}
 const ya=(o.yaw||0)*8,pi=(o.pitch||0)*6,Jw=(o.m?o.m.o:0)*7;const F=()=>blob([[126,104],[121,150],[122,200],[133,229+Jw*.4],[156,247+Jw*.8],[182,256+Jw],[204,258+Jw],[227,255+Jw],[250,245+Jw*.8],[269,227+Jw*.4],[278,200],[280,150],[276,110],[240,76],[200,68],[155,74]]);
 skin(F,k,[121,68,280,258]);inside(F,()=>{c.translate(ya*.8,pi*.6);
  for(const x of[146,258])blur(9,()=>E(x,206,17,10,'rgba(222,85,55,.32)'));blur(7,()=>E(180,106,34,12,'rgba(255,232,200,.45)'));
  // stubble and trimmed beard
  blur(5,()=>{blob([[116,196],[130,206],[150,214],[166,222],[176,236],[204,239],[232,236],[243,221],[258,212],[272,204],[286,194],[290,270],[112,270]]);fill('rgba(64,36,28,.58)')});blur(3,()=>{c.translate(0,Jw);blob([[184,236],[204,232],[224,236],[222,256],[204,262],[186,256]]);fill('rgba(36,20,17,.55)')});const r=rnd(5);for(let i=0;i<420;i++){const x=122+r()*158,a=(x-201)/80,y=212+r()*(46+Jw)-14*a*a;if(Math.abs(x-204)<34&&y<234)continue;c.beginPath();c.moveTo(x,y);c.lineTo(x+a*.8,y+1.8);S(.6,'rgba(25,12,9,.42)')}
  blur(7,()=>{blob([[126,104],[150,80],[200,74],[245,82],[276,112],[262,118],[235,96],[200,88],[155,94],[136,120]]);fill('rgba(95,35,25,.5)')})});
 c.save();c.translate(ya,pi);
 // nose
 blur(4,()=>E(206,204,20,6,'rgba(140,55,35,.45)'));blur(4,()=>E(210,180,5,16,'rgba(165,80,50,.28)'));E(202,193,18,13.5,rad(197,188,1,21,'#FBC199','#E59A70','#D27B55'));for(const d of[-1,1]){c.beginPath();c.moveTo(202+d*17,190);c.quadraticCurveTo(202+d*20,200,202+d*10,203);S(1.3,'rgba(140,55,35,.6)');E(202+d*7,203,3.4,1.8,'rgba(85,28,18,.75)')}blur(1.6,()=>E(197,187,4,3,'rgba(255,255,255,.7)'));
 // moustache follows the mouth
 const m=o.m||{w:1,o:0,s:1},mw=33*m.w+7,my=204.5-m.o*1.5;for(const d of[-1,1]){lock([[204+d*9,my+1],[204+d*mw*.0-0+d*2,my+1],[204+d*mw*.55,my-.5],[204+d*(mw-2),my+6+m.o*4-m.s*1.5]],3.5,'#35201A')}E(204,my+1,15,2.5,'#35201A');
 mouth(204,214,33,m,0);blur(1.6,()=>{blob([[195,228+m.o*18],[204,226+m.o*18],[213,228+m.o*18],[209,236+m.o*18],[199,236+m.o*18]]);fill('rgba(40,22,18,.8)')});
 eye(160,166,22,16,164,165,14.5,o,0,-1);eye(241,165,22,16,236,165,14.5,o,0,1);
 brow([[184,125],[165,121],[147,126],[133,143]],13,'#1A1214',o.up,o.an);brow([[217,124],[236,119],[254,123],[268,139]],13,'#1A1214',o.up,o.an);
 // glasses
 const GL=[[158,168,33,29],[244,166,32,29]];blur(2.2,()=>{for(const[x,y,a,b]of GL){c.beginPath();c.ellipse(x+1.5,y+4,a,b,0,0,7);S(3,'rgba(110,45,25,.4)')}});for(const[x,y,a,b]of GL){inside(()=>{c.beginPath();c.ellipse(x,y,a,b,0,0,7)},()=>{c.beginPath();c.moveTo(x-a*.1,y-b);c.lineTo(x+a*.3,y-b);c.lineTo(x-a*.45,y+b);c.lineTo(x-a*.85,y+b);c.closePath();fill('rgba(255,255,255,.10)')});c.beginPath();c.ellipse(x,y,a,b,0,0,7);S(3.3,'#15100F');c.beginPath();c.ellipse(x,y-.6,a,b,0,3.6,5.2);S(.9,'rgba(210,200,215,.7)')}
 line([[190,158],[199,153],[211,158]],3.2,'#15100F');line([[120,160],[114,161],[109,170]],3.4,'#15100F');line([[277,158],[283,158],[288,166]],3.4,'#15100F');
 c.restore();c.save();c.translate(ya*.35,pi*.3);
 // swept hair: one big soft shape, then broad locks with pointed flicks
 const bs='#1A1315',lt='#75605F',HP=()=>{c.beginPath();c.moveTo(121,168);c.bezierCurveTo(118,150,124,132,126,118);c.bezierCurveTo(129,98,140,82,156,78);c.bezierCurveTo(176,70,214,74,232,84);c.bezierCurveTo(254,90,270,104,278,128);c.bezierCurveTo(282,142,281,156,283,172);c.bezierCurveTo(292,168,300,154,304,138);c.bezierCurveTo(314,110,312,80,296,58);c.bezierCurveTo(282,30,250,12,214,7);c.bezierCurveTo(178,2,140,8,118,34);c.bezierCurveTo(96,50,82,80,82,110);c.bezierCurveTo(82,138,92,162,108,172);c.closePath()};
 blur(4,()=>{c.translate(2,7);HP();fill('rgba(70,20,15,.45)')});HP();fill(rad(190,30,10,150,'#3B2E30','#211819','#0F0A0C'));
 const J=(g,w,a,b)=>{lock(g,w*1.12,'#0D080A');lock(g,w,mx(bs,lt,a),b?mx(bs,lt,b):0)};
 // flicks around the edge
 J([[104,70],[84,80],[76,98],[72,112]],9,.05,.3);J([[98,100],[82,112],[78,128],[70,138]],9,.05,.25);J([[106,126],[90,138],[90,152],[84,162]],9,.04,.2);J([[116,146],[104,158],[104,170],[98,180]],7,.03,0);
 J([[262,40],[290,44],[304,40],[306,24]],9,.12,.5);J([[280,62],[304,72],[318,70],[322,54]],10,.10,.45);J([[288,88],[308,104],[320,104],[328,92]],10,.08,.35);J([[286,112],[304,130],[316,132],[322,124]],9,.06,.25);J([[284,136],[298,154],[306,156],[312,150]],8,.05,.2);J([[224,14],[250,10],[262,0],[262,-10]],8,.12,.4);
 // left side, combed back
 J([[132,132],[118,126],[108,140],[104,166]],9,.08,.3);J([[132,114],[112,104],[98,118],[92,148]],11,.12,.45);J([[136,98],[112,80],[94,92],[84,120]],12,.16,.55);J([[146,86],[120,58],[100,66],[88,92]],13,.18,.6);
 // big quiff sweeping up and over to the right
 J([[270,108],[284,116],[292,134],[290,166]],10,.06,.25);J([[252,94],[276,94],[296,112],[304,138]],12,.10,.4);J([[238,86],[262,74],[290,86],[308,112]],13,.14,.5);J([[222,82],[246,58],[280,62],[306,88]],14,.18,.6);J([[206,80],[226,44],[264,38],[298,62]],15,.22,.7);J([[190,80],[200,32],[244,20],[286,38]],16,.26,.8);J([[174,82],[172,26],[214,8],[262,20]],16,.24,.75);J([[158,86],[144,36],[178,4],[228,6]],15,.18,.6);
 J([[150,92],[126,46],[146,14],[190,4]],12,.12,.4);
 // front waves over the hairline
 J([[134,106],[140,78],[164,62],[196,66]],9,.20,.7);J([[160,84],[170,58],[198,50],[232,66]],10,.24,.8);J([[196,80],[210,62],[238,66],[262,92]],10,.20,.7);J([[224,86],[246,80],[268,98],[281,136]],9.5,.16,.55);J([[238,90],[258,96],[272,116],[276,146]],7,.10,.4);
 c.restore();c.restore()}
function maya(o){const k=SK.M,bs='#33201B',lt='#9A6A55';
 // hair behind
 blob([[418,80],[470,28],[540,20],[610,55],[646,120],[662,190],[694,250],[690,330],[676,400],[600,402],[440,402],[398,360],[394,270],[404,190]]);fill('#1E110F');
 const r=rnd(77);for(const d of[-1,1])for(let i=0;i<44;i++){const q=r(),x0=d<0?424-q*16:612+q*36,x1=d<0?436-q*46:600+q*96,a=r()*6.28,g=[];for(let j=0;j<=7;j++){const u=j/7;g.push([mix(x0,x1,Math.pow(u,.6))+(5+5*u)*Math.sin(a*.3+u*13+d),150+u*(215+r()*25)])}const l=d<0?.55:.35;lock(g,6.6,mx(bs,'#000000',.45));lock(g,5,mx(bs,lt,l*r()*.5),r()<.6?mx(bs,lt,.25+l*.6*r()):0,.95)}
 skin(()=>blob([[492,240],[490,275],[480,300],[516,312],[552,300],[544,275],[542,240]]),k,[480,240,552,312]);blur(6,()=>E(518,266,34,12,'rgba(120,45,30,.5)'));
 cloth([[478,288],[446,300],[428,330],[416,402],[632,402],[622,335],[604,302],[566,288],[518,304]],'#232B66',[416,288,632,402],()=>{fold([[[452,320],[460,355],[452,398]],[[588,318],[580,352],[590,398]]])});
 line([[586,292],[604,312],[616,345],[624,402]],7,'#B97E1F');line([[586,292],[604,312],[616,345],[624,402]],5,'#F2BB45');line([[446,304],[434,335],[426,402]],3.6,'#F2BB45');brain(496,352,.98);
 // scarf
 const pk='#E8788F';cloth([[536,288],[566,284],[574,320],[576,360],[584,404],[530,404],[528,350],[530,315]],pk,[526,284,586,404],()=>fold([[[544,296],[542,345],[546,402]],[[557,294],[560,345],[564,402]]]));
 cloth([[466,268],[496,290],[530,294],[572,276],[596,258],[612,276],[602,300],[566,316],[520,322],[482,310],[462,290]],pk,[462,258,612,322],()=>fold([[[470,284],[510,306],[560,302],[602,278]],[[476,298],[516,316],[560,312],[598,292]]]));
 cloth([[474,262],[500,278],[532,280],[566,266],[588,250],[596,262],[572,284],[530,298],[490,290],[468,276]],mx(pk,'#FFFFFF',.08),[468,250,596,298],()=>fold([[[478,272],[510,288],[550,284],[590,260]]]));
 c.save();c.translate(518,264);c.rotate(o.tilt||0);c.translate(-518,-264);
 for(const[x,y,a,b,q]of[[440,198,11,20,-.1],[613,203,16,22,.15]]){skin(()=>{c.beginPath();c.ellipse(x,y,a,b,q,0,7)},{s:'#E79C78',d:'#B55E44',l:'#FBC6A0'},[x-a,y-b,x+a,y+b]);E(x+(x<500?1.5:-2),y+1,a*.5,b*.56,'rgba(185,85,60,.45)',q)}
 const ya=(o.yaw||0)*8,pi=(o.pitch||0)*6,Jw=(o.m?o.m.o:0)*7;const F=()=>blob([[452,128],[446,165],[445,203],[458,232+Jw*.3],[484,254+Jw*.8],[504,263+Jw],[519,266+Jw],[536,262+Jw],[560,250+Jw*.8],[584,230+Jw*.3],[598,202],[597,165],[586,125],[555,92],[513,84],[475,96]]);
 skin(F,k,[445,84,598,266]);inside(F,()=>{c.translate(ya*.8,pi*.6);for(const x of[468,574])blur(9,()=>E(x,212,19,12,'rgba(238,92,88,.42)'));blur(7,()=>E(508,124,32,14,'rgba(255,240,215,.5)'));for(const x of[466,566])blur(4,()=>E(x,203,9,4,'rgba(255,240,220,.5)'));blur(6,()=>{blob([[448,140],[462,110],[490,88],[545,86],[575,112],[598,168],[586,165],[566,128],[540,104],[490,104],[466,130],[456,160]]);fill('rgba(140,60,40,.42)')})});
 c.save();c.translate(ya,pi);blur(3,()=>E(516,217,12,4,'rgba(165,70,50,.45)'));E(513,209,11.5,9,rad(510,205,1,14,'#FFD9B6','#F2B18A','#DE8F6C'));for(const d of[-1,1]){c.beginPath();c.moveTo(513+d*10.5,208);c.quadraticCurveTo(513+d*12.5,214,513+d*6,216);S(1,'rgba(165,70,50,.55)');E(513+d*4.4,215.6,2.2,1.1,'rgba(125,45,32,.65)')}blur(1.2,()=>E(510,205,3,2.2,'rgba(255,255,255,.75)'));c.beginPath();c.arc(522.5,210,1.9,0,7);S(.9,'#8A6020');E(522.6,208.3,.9,.9,'#FFE9A8');
 mouth(515,229,27,o.m||{w:1,o:0,s:1},1);
 eye(477,178,21,18,482,179,15.5,o,1,-1);eye(560,177,23,18,554,179,15.5,o,1,1);
 brow([[494,142],[480,136],[466,139],[452,152]],8,'#2A1713',o.up,o.an);brow([[528,141],[544,135],[562,138],[583,154]],8,'#2A1713',o.up,o.an);
 c.restore();for(const[x,y,R]of[[437,230,10.5],[609,233,12]]){c.beginPath();c.ellipse(x,y,R*.72,R,0,0,7);S(4.6,'#8E5E16');c.beginPath();c.ellipse(x,y,R*.72,R,0,0,7);S(3.2,'#EBB13C');c.beginPath();c.ellipse(x,y,R*.72,R,0,3.4,4.8);S(1.1,'#FFF2BE')}
 c.save();c.translate(ya*.35,pi*.3);fan([[[486,97],[470,90],[456,110],[449,135],[444,160],[440,178]],[[496,94],[484,64],[458,70],[436,102],[424,140],[420,182]],[[506,94],[494,36],[462,30],[430,68],[410,118],[406,176]]],8,7.5,bs,lt,13,u=>.35+.4*u);
 fan([[[540,97],[560,102],[578,126],[592,152],[603,176],[612,186]],[[526,95],[548,74],[580,88],[604,122],[620,156],[632,182]],[[512,95],[526,50],[568,40],[610,70],[636,112],[646,166]],[[500,96],[500,38],[540,16],[592,32],[632,76],[652,140]]],9,8.5,bs,lt,17,u=>.15+.75*Math.sin(.4+u*2.3));
 blur(4,()=>{c.globalAlpha=.28;line([[540,52],[575,62],[604,92]],9,'#D9A083');line([[448,78],[434,100],[426,126]],7,'#D9A083')});
 c.restore();c.restore()}
function arm(k,M,sd,h,cx,cy){const[x,y,t]=h,col=M?'#232B66':'#3F6B45',sk=k.s,dk=mx(sk,'#6a2018',.5),ex=cx+sd*118,ey=cy+215,a=Math.atan2(cy+y-ey,cx+x-ex),X=cx+x,Y=cy+y,wx=X-Math.cos(a)*22,wy=Y-Math.sin(a)*22;
 const ar=()=>{c.beginPath();c.moveTo(ex,ey+60);c.lineTo(ex,ey);c.lineTo(wx,wy)};blur(5,()=>{c.translate(5,6);ar();S(38,'rgba(10,15,40,.3)')});ar();S(39,mx(col,'#05051a',.55));ar();S(36,col);blur(4,()=>{c.translate(-6,-2);ar();S(11,mx(col,'#ffffff',.25))});
 c.save();c.translate(wx,wy);c.rotate(a);c.beginPath();c.roundRect(-9,-21,14,42,6);fill(M?'#F2BB45':'#E0A53A');S(1,'rgba(60,30,0,.5)');c.translate(21,0);c.scale(.74,.74);
 const f=(p,w)=>{const P=()=>{c.beginPath();c.moveTo(p[0],p[1]);c.quadraticCurveTo(p[2],p[3],p[4],p[5])};P();S(w+3,dk);P();S(w,sk);c.save();c.translate(0,sd<0?2:-2);P();S(w*.34,mx(sk,'#FFE9CC',.55));c.restore()},th=-sd;
 if(t=='open'){f([-6,th*16,6,th*34,20,th*40],15);for(let i=0;i<4;i++){const q=i-1.5;f([10,-th*q*11,30,-th*q*14,49-Math.abs(q)*4+(i==3?-5:0),-th*q*18],14)}}
 if(t=='point'){for(let i=1;i<4;i++)f([10,-th*(i-1.5)*12,24,-th*(i-1.5)*13,14,-th*(i-1.5)*12],15);f([8,th*16,34,th*17,60,th*16],14)}
 if(t=='fist')for(let i=0;i<4;i++)f([8,-th*(i-1.5)*12,24,-th*(i-1.5)*12,16,-th*(i-1.5)*12],15);
 if(+t)for(let i=0;i<4;i++){const q=i-1.5,up=i>=4-+t-(+t<4&&+t>1?1:1)+1&&0;const on=[[1],[1,2],[1,2,3]][t-1].includes(i);on?f([10,-th*q*11,30,-th*q*14,52-Math.abs(q)*4,-th*q*17],14):f([10,-th*q*12,22,-th*q*12,14,-th*q*12],15)}
 c.beginPath();c.ellipse(-2,0,24,26,0,0,7);fill(sk);S(1.5,dk);blur(3,()=>E(-6,sd<0?6:-6,12,9,mx(sk,'#FFE9CC',.5)+'aa'));if(t!='open')f([-8,th*18,10,th*26,20,th*8],14);c.restore()}
return{draw(x,t,a,m,k=2){c=x;T=t;K=k;if(a){arjun(a);for(const d of[-1,1]){const h=d<0?a.L:a.R;if(h)arm(SK.A,0,d,h,204,170)}}if(m){maya(m);for(const d of[-1,1]){const h=d<0?m.L:m.R;if(h)arm(SK.M,1,d,h,518,175)}}}}})();
