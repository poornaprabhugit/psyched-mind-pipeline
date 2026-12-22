// Arjun + Maya (approved look, 29 Nov) – face/hair code from ../l06/human.js, unchanged; wrapped so names don't clash. Built 22 Dec.
const HUM=(()=>{let ctx,NOW=0;const W=1920,H=1080,GROUND=900,F='Inter';const C={bg:'#17143A',bg2:'#221E52',ink:'#F6F1E7',dim:'#8F8AB8',yel:'#FFC94D',cor:'#FF6B6B',blu:'#7C83FD'};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),eo=x=>1-Math.pow(1-x,3),mix=(a,b,k)=>a+(b-a)*k,back=x=>x,lin=(t,a,b)=>cl((t-a)/(b-a));
function rr(x,y,w,h,r){ctx.beginPath();ctx.roundRect(x,y,w,h,r)}function txt(){}function bg(){}
// ---------- drawn humans: Arjun (man) and Maya (woman) ----------
const P={
  man:{skin:'#B07A52',skinD:'#94633F',hair:'#1E1510',shirt:'#E8A93A',shirtD:'#C98A1F',lip:'#7A3E2E',iris:'#3B2416',style:'man'},
  woman:{skin:'#E5B48F',skinD:'#CC9670',hair:'#5A3220',shirt:'#FF7A6B',shirtD:'#E05A4D',lip:'#C2455C',iris:'#4A3020',style:'woman'}
};
const EX={
  calm:     {by:0,  ti:0,  open:1.0, sq:0.1, cv:0.35,mo:0,  mw:1.0, asym:0,sm:0,mx:0},
  excited:  {by:-12,ti:0,  open:1.25,sq:0.25,cv:1.0, mo:0.65,mw:1.15,asym:0,sm:0,mx:0},
  surprised:{by:-18,ti:-2, open:1.4, sq:0,   cv:0.0, mo:0.85,mw:0.55,asym:0,sm:0,mx:0},
  letdown:  {by:2,  ti:9,  open:0.62,sq:0,   cv:-0.55,mo:0, mw:0.9, asym:0,sm:0,mx:0},
  bored:    {by:5,  ti:2,  open:0.48,sq:0,   cv:-0.1,mo:0,  mw:0.85,asym:0,sm:0,mx:0},
  thinking: {by:-10,ti:-3, open:1.05,sq:0,   cv:-0.08,mo:0,  mw:0.55,asym:1,sm:0,mx:12},
  happy:    {by:-6, ti:0,  open:0.9, sq:0.55,cv:1.0, mo:0.25,mw:1.1, asym:0,sm:0,mx:0},
  sad:      {by:0,  ti:12, open:0.75,sq:0,   cv:-0.9,mo:0,  mw:0.85,asym:0,sm:0,mx:0},
};
function mixEx(a,b,k){const o={};for(const key in a)o[key]=mix(a[key],b[key],k);return o;}
// timeline of expressions: [[t,name],...] -> blended
function exAt(tl,t,dur=0.35){let cur=EX[tl[0][1]];for(let i=1;i<tl.length;i++){const [tt,n]=tl[i];if(t>=tt){cur=mixEx(cur,EX[n],eo(cl((t-tt)/dur)));}}return cur;}

function face(p,e,lookX,lookY,blink){
  // head center at 0,0 (local)
  // eyes
  for(const d of [-1,1]){
    const ex=d*35,ey=-6,rx=23,ry=Math.max(1.5,17.5*e.open*(blink?0.08:1));
    ctx.save();ctx.beginPath();ctx.ellipse(ex,ey,rx,ry,0,0,7);ctx.fillStyle='#FBF7F2';ctx.fill();ctx.clip();
    const ix=ex+lookX*8,iy=ey+lookY*(lookY<0?10:5);
    ctx.fillStyle=p.iris;ctx.beginPath();ctx.arc(ix,iy,12.5,0,7);ctx.fill();
    ctx.fillStyle='#0d0806';ctx.beginPath();ctx.arc(ix,iy,5.5,0,7);ctx.fill();
    ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(ix+3.5,iy-3.5,3,0,7);ctx.fill();
    // smile squint: lower lid
    if(e.sq>0.02){ctx.fillStyle=p.skin;ctx.beginPath();ctx.ellipse(ex,ey+ry*1.9-e.sq*ry*1.1,rx*1.3,ry*1.2,0,0,7);ctx.fill();}
    ctx.restore();
    // upper lid line
    ctx.strokeStyle='#1a0f0a';ctx.lineWidth=4.5;ctx.lineCap='round';
    ctx.beginPath();ctx.ellipse(ex,ey,rx+1,ry+1,0,Math.PI*1.05,Math.PI*1.95);ctx.stroke();
    if(p.style==='woman'){ctx.lineWidth=3.5;ctx.beginPath();
      const ox=ex+d*(rx-2),oy=ey-ry*0.55;ctx.moveTo(ox,oy);ctx.lineTo(ox+d*9,oy-7);
      ctx.moveTo(ox-d*6,oy-ry*0.3);ctx.lineTo(ox-d*1+d*6,oy-ry*0.3-9);ctx.stroke();}
    // brows
    const asymLift=(e.asym>0&&d===-1)?-12*e.asym:0;
    const by=-46+e.by*1.3+asymLift;
    ctx.strokeStyle=p.hair;ctx.lineWidth=p.style==='man'?12:9;
    ctx.beginPath();ctx.moveTo(d*13,by-e.ti*1.1);ctx.quadraticCurveTo(d*35,by-9-e.ti*0.2,d*58,by+5+e.ti*0.6);ctx.stroke();
  }
  // nose
  ctx.strokeStyle=p.skinD;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(2,4);ctx.quadraticCurveTo(10,26,-2,30);ctx.stroke();
  // mouth
  ctx.save();ctx.translate(e.mx,0);const w=29*e.mw, cy=-e.cv*12+56, up=e.cv*3-e.mo*3+56, lo=e.cv*11+e.mo*34+56;
  const smirk=e.sm*7;
  const cL=cy+smirk, cR=cy-smirk;
  if(e.mo<0.08){ctx.strokeStyle=p.lip;ctx.lineWidth=5.5;ctx.beginPath();ctx.moveTo(-w,cL);ctx.quadraticCurveTo(0,2*lo-(cL+cR)/2,w,cR);ctx.stroke();}
  else{ctx.save();ctx.beginPath();ctx.moveTo(-w,cL);ctx.quadraticCurveTo(0,2*up-(cL+cR)/2,w,cR);ctx.quadraticCurveTo(0,2*lo-(cL+cR)/2,-w,cL);ctx.closePath();
    ctx.fillStyle='#3a1414';ctx.fill();ctx.clip();
    ctx.fillStyle='#fff';ctx.fillRect(-w,up-14,2*w,16+e.mo*2);
    ctx.fillStyle='#E0697A';ctx.beginPath();ctx.ellipse(0,lo+4,w*0.6,10,0,0,7);ctx.fill();ctx.restore();
    ctx.strokeStyle=p.lip;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-w,cL);ctx.quadraticCurveTo(0,2*up-(cL+cR)/2,w,cR);ctx.quadraticCurveTo(0,2*lo-(cL+cR)/2,-w,cL);ctx.stroke();}
  ctx.restore();
  // cheeks
  if(e.cv>0.6||p.style==='woman'){ctx.fillStyle='rgba(230,90,90,'+(0.10+0.12*cl(e.cv))+')';for(const d of [-1,1]){ctx.beginPath();ctx.ellipse(d*52,30,16,10,0,0,7);ctx.fill();}}
}

function hairBack(p){if(p.style!=='woman')return;ctx.fillStyle=p.hair;
  // high ponytail at the back: tail hangs behind the head and peeks out below the right ear
  const sw=Math.sin(NOW*3.1)*8;
  ctx.beginPath();ctx.moveTo(-20,-120);ctx.quadraticCurveTo(70,-130,96+sw,-20);ctx.quadraticCurveTo(112+sw*1.3,70,96+sw*1.6,150);
  ctx.quadraticCurveTo(80+sw,90,64,20);ctx.lineTo(-20,-60);ctx.closePath();ctx.fill();
  // short back hair behind ears
  ctx.beginPath();ctx.ellipse(0,-10,96,104,0,Math.PI*0.9,Math.PI*2.1);ctx.fill();}
function hairFront(p){ctx.fillStyle=p.hair;
  if(p.style==='man'){ctx.beginPath();ctx.moveTo(-86,-8);ctx.quadraticCurveTo(-96,-96,-30,-118);ctx.quadraticCurveTo(10,-132,50,-114);ctx.quadraticCurveTo(98,-92,86,-8);
    ctx.quadraticCurveTo(80,-50,64,-66);ctx.quadraticCurveTo(10,-90,-34,-74);ctx.quadraticCurveTo(-70,-62,-78,-30);ctx.closePath();ctx.fill();
    // quiff
    ctx.beginPath();ctx.moveTo(-40,-110);ctx.quadraticCurveTo(10,-150,70,-112);ctx.quadraticCurveTo(20,-122,-40,-110);ctx.fill();
  }
  else{ // pulled-back hair with playful bangs
    ctx.beginPath();ctx.moveTo(-90,-6);ctx.quadraticCurveTo(-100,-108,-10,-124);ctx.quadraticCurveTo(84,-128,96,-20);ctx.lineTo(90,-6);
    ctx.quadraticCurveTo(84,-60,60,-72);ctx.lineTo(-60,-72);ctx.quadraticCurveTo(-84,-60,-90,-6);ctx.closePath();ctx.fill();
    // bangs: three soft points above the brows
    ctx.beginPath();ctx.moveTo(-70,-70);
    ctx.quadraticCurveTo(-56,-58,-40,-64);ctx.quadraticCurveTo(-26,-56,-8,-66);ctx.quadraticCurveTo(10,-56,28,-66);ctx.quadraticCurveTo(46,-56,62,-66);ctx.quadraticCurveTo(74,-60,76,-74);
    ctx.lineTo(70,-100);ctx.lineTo(-70,-100);ctx.closePath();ctx.fill();
    ctx.beginPath();ctx.ellipse(8,-136,24,14,0,0,7);ctx.fill();
    // scrunchie
    ctx.fillStyle=C.yel;ctx.beginPath();ctx.ellipse(8,-126,26,13,0,0,7);ctx.fill();ctx.fillStyle='#E8A93A';ctx.beginPath();ctx.ellipse(8,-126,12,5,0,0,7);ctx.fill();
    ctx.fillStyle=p.hair;
    // freckles
    ctx.fillStyle='rgba(150,90,60,0.45)';for(const [fx,fy] of [[-46,22],[-36,28],[-52,30],[46,22],[36,28],[52,30]]){ctx.beginPath();ctx.arc(fx,fy,2.4,0,7);ctx.fill();}
    // earring
    ctx.fillStyle=C.yel;ctx.beginPath();ctx.arc(-84,40,5,0,7);ctx.arc(84,40,5,0,7);ctx.fill();}
}

// o: x,y (seat center), s, who, ex (expression obj), look [x,y], headTilt, phoneUp (0..1), buzz(0..1), glow, slump(0..1), noPhone
function human(o){
  const p=P[o.who], s=o.s||1, e=o.ex||EX.calm;
  const br=Math.sin(NOW*2.2+o.x*0.01);
  ctx.save();ctx.translate(o.x,o.y);ctx.scale(s*(o.flip?-1:1),s);
  const slump=o.slump||0;
  // torso
  const sh=-330+slump*14;
  ctx.fillStyle=p.shirt;ctx.beginPath();ctx.moveTo(-120,40);ctx.lineTo(-128,sh+70);ctx.quadraticCurveTo(-126,sh,-60,sh-6);ctx.lineTo(60,sh-6);ctx.quadraticCurveTo(126,sh,128,sh+70);ctx.lineTo(120,40);ctx.closePath();ctx.fill();
  // hoodie / collar detail
  ctx.fillStyle=p.shirtD;
  if(p.style==='man'){ctx.beginPath();ctx.ellipse(0,sh+6,70,26,0,0,Math.PI);ctx.fill();ctx.strokeStyle=p.shirtD;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(-16,sh+30);ctx.lineTo(-20,sh+110);ctx.moveTo(16,sh+30);ctx.lineTo(20,sh+110);ctx.stroke();}
  else {ctx.fillStyle='rgba(255,255,255,0.85)';for(let k=0;k<4;k++){ctx.fillRect(-124,sh+70+k*70,248,18);}ctx.fillStyle=p.shirtD;ctx.beginPath();ctx.ellipse(0,sh+2,52,18,0,0,Math.PI);ctx.fill();}
  // neck
  ctx.fillStyle=p.skinD;rr(-26,sh-58,52,62,14);ctx.fill();
  // head
  const ht=(o.headTilt||0)+Math.sin(NOW*0.9+o.x)*0.015;
  ctx.save();ctx.translate((o.lookHead||0)*10,sh-150+br*1.5+slump*10);ctx.rotate(ht);
  hairBack(p);
  ctx.fillStyle=p.skin;for(const d of [-1,1]){ctx.beginPath();ctx.ellipse(d*84,4,14,22,0,0,7);ctx.fill();}
  ctx.beginPath();ctx.ellipse(0,0,84,102,0,0,7);ctx.fill();
  const blink=o.blink!=null?o.blink:((NOW+o.x*0.013)%3.7)<0.11;
  if(o.beard){ctx.save();ctx.fillStyle='rgba(28,18,12,0.38)';ctx.beginPath();
    ctx.moveTo(-84,10);ctx.quadraticCurveTo(-76,92,0,106);ctx.quadraticCurveTo(76,92,84,10);
    ctx.quadraticCurveTo(70,50,40,40);ctx.quadraticCurveTo(0,32,-40,40);ctx.quadraticCurveTo(-70,50,-84,10);ctx.closePath();ctx.fill();
    ctx.fillStyle='rgba(28,18,12,0.75)';ctx.beginPath();ctx.moveTo(-30,46);ctx.quadraticCurveTo(0,30,30,46);ctx.quadraticCurveTo(0,40,-30,46);ctx.fill();ctx.restore();}
  face(p,e,(o.look||[0,0])[0],(o.look||[0,0])[1],blink);
  hairFront(p);
  if(o.headphones){ctx.strokeStyle='#2b2840';ctx.lineWidth=16;ctx.beginPath();ctx.arc(0,-10,100,Math.PI*1.08,Math.PI*1.92);ctx.stroke();ctx.fillStyle=C.cor;for(const d of [-1,1]){rr(d*96-18,-20,36,64,16);ctx.fill();}}
  ctx.restore();
  // arms + phone
  const pu=0.6+0.4*(o.phoneUp||0);
  const shake=(o.buzz||0)>0?Math.sin(NOW*90)*7*o.buzz:0;
  const ph=[mix(30,58,pu)+shake, mix(-30,-250,pu)];
  const arm=(sx,hx,hy,ex_,ey_)=>{ctx.strokeStyle=p.shirtD;ctx.lineWidth=56;ctx.lineCap='round';ctx.lineJoin='round';ctx.beginPath();ctx.moveTo(sx,sh+50);ctx.quadraticCurveTo(ex_,ey_,hx,hy);ctx.stroke();ctx.strokeStyle=p.shirt;ctx.lineWidth=44;ctx.lineCap='round';ctx.lineJoin='round';ctx.beginPath();ctx.moveTo(sx,sh+50);ctx.quadraticCurveTo(ex_,ey_,hx,hy);ctx.stroke();
    ctx.fillStyle=p.skin;ctx.beginPath();ctx.arc(hx,hy,21,0,7);ctx.fill();};
  if(o.book){const bx=0,by=-235;arm(-104,bx-70,by+20,-170,-110);
    ctx.save();ctx.translate(bx,by);ctx.rotate(-0.05);ctx.fillStyle='#7C83FD';rr(-110,-70,220,140,10);ctx.fill();ctx.fillStyle='#FBF7F2';rr(-102,-62,98,124,6);ctx.fill();rr(4,-62,98,124,6);ctx.fill();
    ctx.strokeStyle='rgba(0,0,0,0.18)';ctx.lineWidth=3;for(let k=0;k<5;k++){ctx.beginPath();ctx.moveTo(-90,-40+k*22);ctx.lineTo(-16,-40+k*22);ctx.moveTo(16,-40+k*22);ctx.lineTo(90,-40+k*22);ctx.stroke();}ctx.restore();
    if(!(o.wave>0.3))arm(104,bx+70,by+20,170,-110);
  } else if(!o.noPhone){
    arm(-104,ph[0]-34,ph[1]+30,-170,mix(-60,-150,pu));
    // phone
    if(o.item==='popcorn'){ctx.save();ctx.translate(ph[0]*(o.itemSide||1)-10,ph[1]-20);
      ctx.fillStyle='#FFF6E0';for(const [bx,by,br] of [[-40,-70,22],[-10,-82,24],[22,-74,22],[46,-62,18],[-58,-56,16],[6,-60,22]]){ctx.beginPath();ctx.arc(bx,by,br,0,7);ctx.fill();}
      ctx.fillStyle=o.stale?'#D9CFA8':'#FFE9A8';for(const [bx,by] of [[-30,-80],[14,-88],[40,-70]]){ctx.beginPath();ctx.arc(bx,by,8,0,7);ctx.fill();}
      ctx.fillStyle='#E84C4C';ctx.beginPath();ctx.moveTo(-70,-56);ctx.lineTo(70,-56);ctx.lineTo(54,90);ctx.lineTo(-54,90);ctx.closePath();ctx.fill();
      ctx.fillStyle='#fff';for(const sx of [-40,-6,28])rr(sx,-56,16,146,4),ctx.fill();ctx.restore();}
    else {
    ctx.save();ctx.translate(ph[0],ph[1]);ctx.rotate(-0.12);
    if(o.glow>0){const g=ctx.createRadialGradient(0,0,10,0,0,150);g.addColorStop(0,'rgba(255,214,110,'+0.55*o.glow+')');g.addColorStop(1,'rgba(255,214,110,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,150,0,7);ctx.fill();}
    ctx.fillStyle='#14121c';rr(-34,-62,68,124,12);ctx.fill();
    ctx.fillStyle=o.glow>0?'#FFE6A8':'#2b2840';rr(-28,-54,56,104,8);ctx.fill();
    ctx.restore();}
    if(!(o.wave>0.3))arm(104,ph[0]+30,ph[1]+38,150,mix(-60,-140,pu));
    if((o.buzz||0)>0){ctx.strokeStyle=C.yel;ctx.lineWidth=6;ctx.globalAlpha=o.buzz;for(const d of [-1,1])for(let k=0;k<3;k++){ctx.beginPath();ctx.arc(ph[0],ph[1],80+k*22,d>0?-0.5:Math.PI-0.5,d>0?0.5:Math.PI+0.5);ctx.stroke();}ctx.globalAlpha=1;}
  } else {
    arm(-104,-60,10,-160,-100);arm(104,60,10,160,-100);
  }
  if(o.wave>0.3){const sw=Math.sin(NOW*8)*28*o.wave;arm(104,170+sw,mix(-40,-470,o.wave),230,mix(-120,-330,o.wave));}
  ctx.restore();
}
function couchBack(x,w){ctx.fillStyle='#4B3F8F';rr(x-w/2,600,w,330,60);ctx.fill();ctx.fillStyle='rgba(255,255,255,0.06)';rr(x-w/2+30,630,w-60,60,30);ctx.fill();}
function couchFront(x,w){ctx.fillStyle='#5A4DA6';rr(x-w/2-40,950,w+80,200,40);ctx.fill();
  ctx.fillStyle='#4B3F8F';rr(x-w/2-80,720,120,400,50);ctx.fill();rr(x+w/2-40,720,120,400,50);ctx.fill();}
function room(){bg();ctx.fillStyle='rgba(255,255,255,0.04)';rr(1380,120,300,220,16);ctx.fill();ctx.fillStyle='rgba(124,131,253,0.12)';rr(1398,138,264,184,10);ctx.fill();
  // lamp
  ctx.fillStyle='#2e2866';rr(272,520,16,400,8);ctx.fill();ctx.fillStyle='#FFC94D';ctx.beginPath();ctx.moveTo(212,530);ctx.lineTo(348,530);ctx.lineTo(318,440);ctx.lineTo(242,440);ctx.closePath();ctx.fill();
  const g=ctx.createRadialGradient(280,530,10,280,530,380);g.addColorStop(0,'rgba(255,201,77,0.16)');g.addColorStop(1,'rgba(255,201,77,0)');ctx.fillStyle=g;ctx.fillRect(0,150,700,800);}
function meter(x,y,v,label='RUSH'){ctx.fillStyle='rgba(255,255,255,0.10)';rr(x-26,y,52,320,26);ctx.fill();
  const h=320*cl(v);const col=v>0.6?C.yel:(v>0.3?C.blu:C.dim);ctx.fillStyle=col;rr(x-26,y+320-h,52,h,26);ctx.fill();txt(label,x,y+360,30,C.ink);}
function pkgCard(k,x=1430,y=330){if(k<=0)return;ctx.save();ctx.translate(x,y);const sc=back(cl(k));ctx.scale(sc,sc);ctx.globalAlpha=cl(k*2);
  ctx.fillStyle='#FBF7F2';rr(-250,-90,500,180,30);ctx.fill();
  ctx.fillStyle='#C98A4B';rr(-215,-50,100,100,10);ctx.fill();ctx.fillStyle='#E8C08A';ctx.fillRect(-175,-50,20,100);
  txt('Your package',60,-24,40,'#1a1630','center','bold');txt('is on its way',60,26,40,'#1a1630','center','bold');ctx.restore();}
function bzz(k){if(k<=0||k>=1)return;comic(0,0,'',0);}
function caption(t,list){for(const [a,b,s_] of list){if(t>=a&&t<b){ctx.font=`bold 44px ${F}`;const w=ctx.measureText(s_).width;ctx.fillStyle='rgba(10,8,30,0.78)';rr(960-w/2-30,968,w+60,76,20);ctx.fill();txt(s_,960,1006,44,'#fff');}}}
function label(s_){ctx.save();ctx.font=`bold 34px ${F}`;const w=ctx.measureText(s_).width;ctx.fillStyle='rgba(255,255,255,0.12)';rr(40,34,w+44,62,18);ctx.fill();txt(s_,62,65,34,C.ink,'left');ctx.restore();}
function bzzText(t,t0,x,y){const k=lin(t,t0,t0+0.8);if(k<=0||k>=1)return;ctx.save();ctx.translate(x,y);ctx.rotate(-0.15);const s=back(cl(k*3));ctx.scale(s,s);ctx.globalAlpha=1-Math.max(0,(k-0.7)/0.3);txt('BZZ!',0,0,84,C.yel,'center','900');ctx.restore();}


return{P,EX,face,hairBack,hairFront,set(c,n){ctx=c;NOW=n}}})();
