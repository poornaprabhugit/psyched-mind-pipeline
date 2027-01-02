const SCENE=(()=>{const L=400,S=205,a=62*Math.PI/180;const rot=(p,r)=>p.map(([X,Y])=>[X*Math.cos(r)-Y*Math.sin(r),X*Math.sin(r)+Y*Math.cos(r)]);
// one tabletop; the second is the same shape turned by 62 degrees
const T1=(()=>{const u=[Math.cos(a)*L,-Math.sin(a)*L],v=[S,0];return[[-u[0]/2-v[0]/2,-u[1]/2],[-u[0]/2+v[0]/2,-u[1]/2],[u[0]/2+v[0]/2,u[1]/2],[u[0]/2-v[0]/2,u[1]/2]]})();const T2=rot(T1,a);
const C1=[270,600],C2=[775,600];const mv=(p,[X,Y])=>p.map(q=>[q[0]+X,q[1]+Y]);
const leg=(X,Y,h)=>{x.fillStyle='#8A4B22';x.fillRect(X-11,Y,22,h);x.lineWidth=5;x.strokeStyle='#4A2510';x.strokeRect(X-11,Y,22,h)};
const table=(p,low)=>{const s=[...p].sort((q,r)=>q[1]-r[1]);for(const q of s.slice(0,2))leg(q[0]+(q[0]<(p[0][0]+p[2][0])/2?14:-14),q[1]+14,150);const lo=low;poly([lo[0],lo[1],[lo[1][0],lo[1][1]+34],[lo[0][0],lo[0][1]+34]],'#A65E2E','#4A2510',5);for(const q of lo)leg(q[0]+(q==lo[0]?13:-13),q[1]+34,150);poly(p,'#F2B872','#4A2510',7)};
const A=mv(T1,C1),B=mv(T2,C2);const lowA=[A[0],A[1]];const sb=[...B].sort((q,r)=>r[1]-q[1]).slice(0,2).sort((q,r)=>q[0]-r[0]);
PO={'02':[t=>({rest:1,R:up(t,a_('02'),116,24,'open')})],'07':[t=>({an:.6,up:1.7,look:[.4,-.9],pitch:-.6,shock:1})],'09':[t=>({an:.7,up:1.1})],'11':[t=>({rest:1,up:1.1,R:up(t,a_('11'),116,24,'point'),L:up(t,a_('11'),-116,24,'point')})],'12':[t=>({rest:2,an:.5}),t=>({lid:.35,rest:1})]};
return{bg:['#D8F8D0','#63CF7C'],low:['#FF9A76','#F0533F'],desk:['#4B7BEC','#2F55C0','#C9DAFF'],count:[520,330],
ev:[[.02,'pop'],[W('06','take'),'pop'],[W('06','turn'),'whoosh'],[W('06','drop')+.25,'thud'],[a_('08'),'ding'],[a_('11')-.05,'whoosh'],[a_('12')+.1,'boing']],
top(t){const T6=a_('06'),T11=a_('11'),out=sm((t-T11+.1)/.3);
 if(out<1){x.save();x.translate(0,-out*1000);x.fillStyle='rgba(255,255,255,.28)';x.beginPath();x.ellipse(270,905,230,40,0,0,7);x.ellipse(790,880,270,40,0,0,7);x.fill();
 const g=(s,w,c,id)=>1+(t<a_('02')?.05*bump(t-W('01',w),.45):0);at(...C1,g(0,'left'),0,()=>{x.translate(-C1[0],-C1[1]);table(A,lowA)});at(...C2,g(0,'right'),0,()=>{x.translate(-C2[0],-C2[1]);table(B,sb)});
 const k0=W('06','take'),k1=W('06','turn'),k2=W('06','drop');if(t>k0){const l=sm((t-k0)/.35),r=back((t-k1)/.6),d=sm((t-k2+.05)/.4),bk=sm((t-a_('09')+.0)/.5);let X=mix(C1[0],540,l),Y=mix(C1[1],430,l),R=a*r;X=mix(X,C2[0],d);Y=mix(Y,C2[1],d);const p=rot(T1,R).map(q=>[q[0]+X,q[1]+Y]);if(bk<1){x.save();x.globalAlpha=1-bk;x.shadowColor='rgba(0,30,0,.45)';x.shadowBlur=30*(1-d);x.shadowOffsetY=22*(1-d);poly(p,d>=1?'rgba(75,123,236,.78)':'#4B7BEC','#1B2A6B',8);x.restore()}}
 for(const[X,s,c]of[[270,'LEFT','#1F8FE0'],[800,'RIGHT','#FF5A3C']]){x.beginPath();x.roundRect(X-120,880,240,92,28);x.fillStyle=c;x.fill();x.lineWidth=8;x.strokeStyle='#1B2A6B';x.stroke();txt(s,X,946,56,'#fff')}x.restore();
 if(t<a_('03'))pl('WHICH TABLE IS LONGER?',80);else if(t>a_('07')&&t<a_('10'))pl('SAME SIZE!',100,pop(t,a_('07')));else if(t>=a_('10')&&t<T11-.1){pl('YOUR BRAIN ADDS DEPTH',78,pop(t,a_('10')));credit('Illusion: Roger Shepard, 1990')}}
 if(t>T11-.1){const k=sm((t-T11)/.4),p=sm((t-T11-.55)/.25)-.25*bump(t-T11-.85,.3);poly([[640,330],[960,330],[960,960],[640,960]],'#7A4A28','#4A2510',12);x.fillStyle='#2B1A10';x.fillRect(672,362,256,598);at(mix(-300,430,k)+p*55,800,1,p*-.07,()=>emo('🛋️',0,0,470));if(t>T11+.9){at(660,560,pop(t,T11+.9),.12,()=>emo('💥',0,0,190))}if(t>a_('12'))at(300,480,pop(t,a_('12')),-.2,()=>emo('📏',0,0,230));pl('IT WILL FIT!',100,pop(t,T11))}
}}})();
