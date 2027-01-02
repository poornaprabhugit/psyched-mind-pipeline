const SCENE=(()=>{const c=document.createElement('canvas');c.width=900;c.height=660;const k=c.getContext('2d');
// board: 5x5 in simple perspective; light 195, dark 120; shadow multiplies by 157/255 -> light square in shadow = 120
const P=(u,v)=>{const s=.62+.38*v;return[450+(u-.5)*820*s,70+v*500]};const q=(i,j)=>[P(i/5,j/5),P((i+1)/5,j/5),P((i+1)/5,(j+1)/5),P(i/5,(j+1)/5)];
const pl2=(p,f)=>{k.beginPath();p.forEach((z,i)=>i?k.lineTo(...z):k.moveTo(...z));k.closePath();k.fillStyle=f;k.fill()};
pl2([P(0,1),P(1,1),[P(1,1)[0],P(1,1)[1]+46],[P(0,1)[0],P(0,1)[1]+46]],'#6b6257');
for(let j=0;j<5;j++)for(let i=0;i<5;i++)pl2(q(i,j),(i+j)%2?'rgb(195,195,195)':'rgb(120,120,120)');
// A = dark square in the light (1,1) ; B = light square in the shadow (2,3)
const s=document.createElement('canvas');s.width=900;s.height=660;const z=s.getContext('2d');z.fillStyle='#fff';z.fillRect(0,0,900,660);z.filter='blur(9px)';z.fillStyle='rgb(157,157,157)';z.beginPath();z.moveTo(770,235);z.lineTo(640,262);z.lineTo(200,392);z.lineTo(150,520);z.lineTo(420,600);z.lineTo(880,400);z.lineTo(860,240);z.closePath();z.fill();
k.save();k.beginPath();[P(0,0),P(1,0),P(1,1),P(0,1)].forEach((p,i)=>i?k.lineTo(...p):k.moveTo(...p));k.clip();k.globalCompositeOperation='multiply';k.drawImage(s,0,0);k.restore();
const A=q(1,1),B=q(2,3),ce=p=>[p.reduce((a,b)=>a+b[0],0)/4,p.reduce((a,b)=>a+b[1],0)/4];const cA=ce(A),cB=ce(B);const pa=k.getImageData(cA[0]|0,cA[1]|0,1,1).data,pb=k.getImageData(cB[0]|0,cB[1]|0,1,1).data;window.PX=[[...pa],[...pb]];
const cyl=()=>{const g=x.createLinearGradient(655,0,845,0);g.addColorStop(0,'#3E9E5B');g.addColorStop(.35,'#8FE0A3');g.addColorStop(1,'#256B3D');x.fillStyle=g;x.beginPath();x.moveTo(655,40);x.lineTo(655,255);x.ellipse(750,255,95,36,0,Math.PI,0,true);x.lineTo(845,40);x.fill();x.beginPath();x.ellipse(750,40,95,34,0,0,7);x.fillStyle='#B6F0C4';x.fill();x.lineWidth=4;x.strokeStyle='#1B2A6B';x.stroke()};
const OX=90,OY=345;
const back1=t=>{const r=t<a_('07')?0:t<a_('10')?sm((t-W('07','hide'))/.45):1-sm((t-a_('10'))/.4);return r};
PO={'01':[,t=>({look:[-.3,-.8],pitch:-.5,R:up(t,.5,118,20,'point')})],'02':[t=>({R:up(t,a_('02'),116,26,'point'),rest:1}),],'08':[t=>({up:1.6,an:.7,look:[.3,-.9],pitch:-.6,shock:1})],'10':[t=>({an:.6,up:1})],'12':[t=>({an:.6,rest:3}),t=>({rest:1,lid:.3})]};
return{bg:['#FFD3E4','#FF7FA8'],low:['#6C7BFF','#3D3FC4'],desk:['#FFC93C','#F0A500','#FFF0B5'],count:[540,250],
ev:[[.02,'pop'],[a_('07')+.1,'whoosh'],[a_('08')-.1,'slide'],[a_('08')+.35,'thud'],[a_('10'),'whoosh'],[a_('12')+.1,'pop'],[a_('12')+.8,'boing']],
top(t){const h=back1(t),L=sm((t-a_('12')+.1)/.25);
 if(L<1){x.save();x.globalAlpha=1-L;panel(540,660,960,640);x.save();x.beginPath();x.roundRect(68,348,944,624,34);x.clip();x.drawImage(c,OX,OY-10);x.save();x.translate(OX,OY-10);cyl();x.restore();
 if(h>0){x.globalAlpha=h*(1-L);x.fillStyle='#FFF6E6';x.fillRect(60,340,960,640);x.globalAlpha=1-L;x.save();x.translate(OX,OY-10);for(const p of[A,B])poly(p,'rgb(120,120,120)');
  const m=sm((t-a_('08')+.1)/.5);if(m>0){const w=mix(0,1,m);x.save();x.beginPath();x.fillStyle='rgb(120,120,120)';const dx=cB[0]-cA[0],dy=cB[1]-cA[1];x.lineWidth=70;x.strokeStyle='rgb(120,120,120)';x.lineCap='butt';x.moveTo(...cA);x.lineTo(cA[0]+dx*w,cA[1]+dy*w);x.stroke();x.restore()}x.restore()}
 x.globalAlpha=1-L;const o=t<a_('02')?1+.25*bump(t-W('01','a'),.4):1,o2=t<a_('02')?1+.25*bump(t-W('01','b'),.4):1;at(OX+cA[0],OY-10+cA[1]+14,o,0,()=>txt('A',0,0,62,'#fff','#1B2A6B',12));at(OX+cB[0],OY-10+cB[1]+18,o2,0,()=>txt('B',0,0,66,'#fff','#1B2A6B',12));x.restore();x.restore()}
 if(t<a_('04'))pl('WHICH IS DARKER: A OR B?',78);else if(t>a_('08')&&t<a_('10'))pl('THE SAME GRAY!',88,pop(t,a_('08')+.2));else if(t>=a_('10')&&t<a_('12')-.1){pl('YOUR BRAIN CORRECTS IT',76,pop(t,a_('10')));credit('Illusion: Edward H. Adelson, 1995')}
 if(t>=a_('12')-.1){pl('LUNCH STATUS',84,pop(t,a_('12')));const e=sm((t-a_('12')-.55)/.7);panel(540,650,760,520);at(440,660,1,-.05,()=>{emo('🥪',0,0,300);});x.save();x.beginPath();x.rect(mix(700,270,e),420,500,470);x.clip();panel(540,650,760,520);x.restore();at(mix(850,420,e),640,1,-.1+.08*Math.sin(t*16),()=>emo('🧠',0,0,260));if(e>=1)at(540,850,pop(t,a_('12')+1.25),-.06,()=>txt('EATEN BY BRAIN',0,0,70,'#FF4F7B','#fff',16))}
}}})();
