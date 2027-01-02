
const x=v.getContext('2d',{alpha:false}),cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,t)=>a+(b-a)*t,sm=t=>{t=cl(t);return t*t*(3-2*t)},back=t=>{t=cl(t);const k=1.5;return 1+(k+1)*Math.pow(t-1,3)+k*Math.pow(t-1,2)},bump=(t,d)=>t>0&&t<d?Math.sin(t/d*Math.PI):0;
const LN=D.lines,nz=s=>s.toLowerCase().replace(/[^a-z]/g,''),W=(id,w)=>{const z=D.words.find(q=>q.id==id&&nz(q.w)==w);if(!z)console.log('NOWORD',id,w);return z?z.s:0};
const MS={A:[.95,0,.55,0],B:[1.04,.21,.75,0],C:[1,.58,.6,0],D:[1.04,.95,.65,0],E:[.78,.6,.25,.4],F:[.5,.42,0,1],G:[1,.13,.55,0],H:[1,.55,.5,0],X:[1,0,.9,0]};
const CU={A:D.cues.filter(q=>q[3]=='A'),M:D.cues.filter(q=>q[3]=='M')};
function mouth(n,t,rest){const m=mouth0(n,t,rest),q=CU[n],c=q.find(z=>t+.05>=z[0]&&t+.05<z[1]);if(!c||c[2]=='X')return m;const e=D.env[Math.round((t+.035)*60)]||0,ga=c[2]=='A'?.0:c[2]=='G'?.10:c[2]=='F'?.2:.44;const k=sm(Math.min((t+.05-c[0])/.09,(c[1]-t-.05)/.07+.35));return[m[0],Math.min(1.12,m[1]*(.72+.3*e)+ga*e*k),m[2],m[3]]}
function mouth0(n,t,rest){const q=CU[n],R=rest||MS.X;t+=.05;let i=-1;while(i+1<q.length&&q[i+1][0]<=t)i++;const cur=i<0||t>q[i][1]+.02?'-':q[i][2];const val=s=>s=='-'||s=='X'?R:MS[s];
 if(i<0)return R;if(cur=='-'){const k=sm((t-q[i][1])/.16);return val(q[i][2]).map((m,j)=>mix(m,R[j],k))}
 const pr=i&&q[i][0]-q[i-1][1]<.03?q[i-1][2]:'-',k=sm((t-q[i][0])/.13);return val(pr).map((m,j)=>mix(m,val(cur)[j],k))}
const up=(t,a,X,Y,k)=>[X,mix(Y+230,Y,back((t-a)/.32)),k];
const WN=(id,w,n)=>D.words.filter(q=>q.id==id&&nz(q.w)==w)[n].s;
let PO={},NOW=0;
const KEY=Object.keys(D.lines).sort(),NUM=['yaw','pitch','up','an','lid'];
const AUTO=(k,j,t)=>{const L=LN[k],me=(L.who=='A'?0:1)==j,i=+k,s=j?1:-1;if(L.cnt)return j?{up:1,yaw:0,R:up(t,Object.values(LN).find(z=>z.cnt=='three').a,118,16,'point')}:{yaw:.25,pitch:-.7,look:[.1,-.9],up:.5};
 if(me){const q=(t-L.a)%2.6<1.5;return{yaw:q?0:-s*.45,look:q?[0,0]:[-s*.3,-.5],up:.6,[i%2?'R':'L']:L.b-L.a>.7?up(t,L.a+.05,(i%2?1:-1)*116,i%3?34:22,i%3?'open':'point'):null}}return{yaw:-s*.8,look:[-s*.75,0],lid:j?.14:.05,up:.15}};
const PP=(k,j)=>t=>({...AUTO(k,j,t),...(PO[k]&&PO[k][j]?PO[k][j](t):{})});
function pose(n,t){const j=n=='A'?0:1;let i=0;KEY.forEach((k,q)=>{if(LN[k].a<=t+.08)i=q});const G=q=>({yaw:0,pitch:0,up:0,an:0,lid:.04,look:[0,0],...PP(KEY[q],j)(t)});
 // average over a short window = smooth head, brow and eye moves
 const b=G(i);const S=14,H=.30;const ac=Object.fromEntries(NUM.map(k=>[k,0]));let lx=0,ly=0;for(let q=0;q<S;q++){const tt=t-H*q/S;let ii=0;KEY.forEach((k,z)=>{if(LN[k].a<=tt+.08)ii=z});const p={yaw:0,pitch:0,up:0,an:0,lid:.04,look:[0,0],...PP(KEY[ii],j)(tt)};for(const k of NUM)ac[k]+=p[k]/S;if(q<5){lx+=p.look[0]/5;ly+=p.look[1]/5}}
 Object.assign(b,ac,{look:[lx,ly]});
 // hands leaving the picture
 if(i){const p=G(i-1),e=(t-LN[KEY[i]].a+.08)/.22;for(const s of ['L','R'])if(!b[s]&&p[s]&&e<1)b[s]=[p[s][0],p[s][1]+230*sm(e),p[s][2]];else if(b[s]&&p[s]&&b[s][2]==p[s][2])b[s]=[mix(p[s][0],b[s][0],sm(e)),mix(p[s][1],PP(KEY[i],j)(t+2)[s]?PP(KEY[i],j)(t+2)[s][1]:b[s][1],sm(e)),b[s][2]]}
 const R=b.shock&&t>LN[KEY[i]].b?[.55,.45,0,1]:b.rest==1?[1.08,0,1.15,0]:b.rest==2?[.8,0,-.15,0]:b.rest==3?[.9,0,-.4,0]:null;const m=mouth(n,t,R);b.m={w:m[0],o:m[1],s:m[2],r:m[3]};
 const talk=D.words.filter(q=>LN[q.id].who==n&&q.s<=t&&q.e-q.s>.24).pop(),e=talk?bump(t-talk.s,.34):0;b.up+=.55*e;b.pitch-=.25*e;b.hop=5*e;b.tilt=.018*Math.sin(t*1.9+(j?2:0))+(j?-.01:.012)*e*2;
 const bt=(t+(j?1.1:0))%(j?2.9:3.3);b.blink=bt<.16?Math.sin(bt/.16*Math.PI):0;
 for(const s of ['L','R'])if(b[s])b[s]=[b[s][0]+2*Math.sin(t*5+j),b[s][1]-5*e+2*Math.sin(t*4),b[s][2]];return b}
function txt(s,X,Y,z,f,st,w=0,al='center'){x.font=`700 ${z}px Poppins`;x.textAlign=al;x.textBaseline='alphabetic';if(w){x.lineWidth=w;x.strokeStyle=st;x.lineJoin='round';x.strokeText(s,X,Y)}x.fillStyle=f;x.fillText(s,X,Y)}

const pl=(s,z,k=1,Y=236,col='#FFFFFF')=>{x.save();x.translate(540,Y);x.scale(k,k);x.font=`700 ${z}px Poppins`;const w=x.measureText(s).width;if(w>980){x.scale(980/w,980/w)}txt(s,0,0,z,col,'#1B2A6B',26);x.restore()};
const pop=(t,a,d=.3)=>t<a?0:back((t-a)/d),vis=(t,a,b)=>t>=a&&t<b;
const emo=(s,X,Y,z,r=0)=>{x.save();x.translate(X,Y);x.rotate(r);x.font=`${z}px "Noto Color Emoji"`;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#000';x.fillText(s,0,0);x.restore()};
const at=(X,Y,s,r,f)=>{x.save();x.translate(X,Y);x.rotate(r||0);x.scale(s,s);f();x.restore()};
const panel=(X,Y,w,h,f='#FFFDF6',st='#1B2A6B',r=40)=>{x.save();x.shadowColor='rgba(40,20,60,.3)';x.shadowBlur=26;x.shadowOffsetY=10;x.beginPath();x.roundRect(X-w/2,Y-h/2,w,h,r);x.fillStyle=f;x.fill();x.shadowColor='transparent';x.lineWidth=11;x.strokeStyle=st;x.stroke();x.restore()};
const credit=(s,Y=306)=>txt(s,540,Y,34,SCENE.ink||'#1B2A6B');
const poly=(p,f,st,w)=>{x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.closePath();if(f){x.fillStyle=f;x.fill()}if(st){x.lineWidth=w||6;x.strokeStyle=st;x.lineJoin='round';x.stroke()}};
const a_=k=>LN[k].a,b_=k=>LN[k].b;

const BX=960,BY=430,BW=1120,BH=720;let cam=0;
const big=(s,z=78,Y=-262,col='#FFFFFF',k=1)=>{z=Math.min(z,80);x.save();x.translate(0,Y);x.scale(k,k);x.font=`700 ${z}px Poppins`;const w=x.measureText(s).width;if(w>1040)x.scale(1040/w,1040/w);txt(s,0,0,z,col,'#1B2A6B',24);x.restore()};
const src=s=>txt(s,0,342,26,'#1B2A6B');const lab=(s,X,Y,z=44,c='#1B2A6B')=>txt(s,X,Y,z,c);
const bar=(X,Y,w,h,c,r=18)=>{x.beginPath();x.roundRect(X,Y,Math.max(1,w),h,r);x.fillStyle=c;x.fill();x.lineWidth=6;x.strokeStyle='#1B2A6B';x.stroke()};
const TH={start:['#FFE985','#FFB81F','#48D3DD','#1698BA'],age:['#D9C8FF','#9A76F5','#FFC46B','#F2882E'],tuesday:['#FFD3E4','#FF8FB3','#6C7BFF','#3D3FC4'],vacation:['#CFF3FF','#58BDF2','#FFD98A','#F0A838'],fall:['#D8F8D0','#63CF7C','#FF9A76','#F0533F'],catch:['#FFE0C2','#FF9A5A','#5FE0B0','#16A27A'],try:['#FFF0B0','#FFC93C','#FFB3D1','#E85A95']};
function draw(t){const ids=Object.keys(LN).sort();let n=0;ids.forEach((k,i)=>{if(LN[k].a<=t+.12)n=i});const id=ids[n],C=CHS[n],th=TH[C];
 let g=x.createRadialGradient(960,420,60,960,480,1250);g.addColorStop(0,th[0]);g.addColorStop(1,th[1]);x.fillStyle=g;x.fillRect(0,0,1920,1080);x.save();x.translate(960,430);x.rotate(t*.03);x.fillStyle='rgba(255,255,255,.18)';for(let i=0;i<16;i++){x.beginPath();x.moveTo(0,0);x.arc(0,0,1500,i*Math.PI/8,i*Math.PI/8+.18);x.fill()}x.restore();
 const v=SCENE.view(id,t),on=v?1:0;cam+=0;// camera: 1 = board in the middle, 0 = the two of them close
 const ca=SCENE.cam(t);const z=mix(1.95,1.5,ca),ax=mix(620,255,ca),mx2=mix(1300,1665,ca),cy=mix(215,395,ca);
 g=x.createLinearGradient(0,700,0,1080);g.addColorStop(0,th[2]);g.addColorStop(1,th[3]);x.beginPath();x.moveTo(0,820);x.quadraticCurveTo(960,720,1920,820);x.lineTo(1920,1080);x.lineTo(0,1080);x.fillStyle=g;x.fill();x.lineWidth=10;x.strokeStyle='#FFFDF6';x.beginPath();x.moveTo(-10,822);x.quadraticCurveTo(960,720,1930,822);x.stroke();
 if(ca>.02){x.save();x.globalAlpha=sm(ca*1.5-.3);x.translate(BX,mix(-460,BY,ca));panel(0,0,BW,BH,'#FFFDF6','#1B2A6B',44);x.save();x.beginPath();x.roundRect(-BW/2+6,-BH/2+6,BW-12,BH-12,38);x.clip();if(v)v(t,t-LN[id].a);else SCENE.last(t);x.restore();x.restore()}
 const a=pose('A',t),m=pose('M',t);for(const[o,px,cx,w]of[[a,ax,204,'A'],[m,mx2,522,'M']]){x.save();const br=2.2*Math.sin(t*2.1+(w=='A'?0:1.4));x.translate(px-cx*z,cy+br-o.hop);x.scale(z,z);w=='A'?TOON.draw(x,t,o,null,z):TOON.draw(x,t,null,o,z);x.restore()}
 if(SCENE.over)SCENE.over(id,t,ax,mx2,ca);
 g=x.createLinearGradient(0,950,0,1080);g.addColorStop(0,'#24347E');g.addColorStop(1,'#141F55');x.fillStyle=g;x.fillRect(0,952,1920,130);x.fillStyle='#FFE04A';x.fillRect(0,944,1920,10);
 const cp=D.caps.find(q=>t>=q.a&&t<q.b);if(cp){x.font='700 62px Poppins';const sp=18,ws=cp.w.map(w=>x.measureText(w[0]).width),tot=ws.reduce((p,q)=>p+q,0)+sp*(ws.length-1),k=mix(.92,1,sm((t-cp.a)/.1));x.save();x.translate(960,1038);x.scale(k,k);let X=-tot/2;cp.w.forEach((w,i)=>{const o=t>=w[1]-.03&&(i==cp.w.length-1||t<cp.w[i+1][1]-.03);txt(w[0],X,0,62,o?'#FFE04A':'#FFFFFF','#0E1745',14,'left');X+=ws[i]+sp});x.restore()}
 const ff=sm((t-(D.END-.35))/.3);if(ff>0){x.fillStyle=`rgba(20,31,85,${ff*.0})`;x.fillRect(0,0,1920,1080)}}
window.frame=t=>{draw(t);return v.toDataURL('image/jpeg',.94)};window.ready=document.fonts.load('700 70px Poppins').then(()=>1)