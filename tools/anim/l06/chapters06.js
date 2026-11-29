// ================= long 06 props =================
function kitchen(){bg();
  // window with daylight
  ctx.fillStyle='#2C2766';rr(1330,120,420,300,20);ctx.fill();const g=ctx.createLinearGradient(0,140,0,400);g.addColorStop(0,'#7C83FD');g.addColorStop(1,'#B9B4E0');ctx.fillStyle=g;rr(1350,140,380,260,12);ctx.fill();
  ctx.strokeStyle='#2C2766';ctx.lineWidth=12;ctx.beginPath();ctx.moveTo(1540,140);ctx.lineTo(1540,400);ctx.stroke();
  // upper cabinets
  ctx.fillStyle='rgba(255,255,255,0.07)';rr(560,110,620,170,16);ctx.fill();ctx.strokeStyle='rgba(255,255,255,0.10)';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(870,110);ctx.lineTo(870,280);ctx.stroke();}
function fridge(x,y,s=1){ctx.save();ctx.translate(x,y);ctx.scale(s,s);ctx.fillStyle='#E6E9F5';rr(-150,-560,300,760,30);ctx.fill();ctx.fillStyle='#C9CDE0';ctx.fillRect(-150,-300,300,8);
  ctx.fillStyle='#9AA0C0';rr(110,-500,14,140,7);ctx.fill();rr(110,-250,14,180,7);ctx.fill();ctx.restore();}
function calendar(x,y,s,n,filled,missIdx=-1,hl=0){ctx.save();ctx.translate(x,y);ctx.scale(s,s);const cols=7,rows=Math.ceil(n/cols),cw=34,w=cols*cw+24,h=rows*cw+62;
  ctx.fillStyle='#FFFDF6';rr(-w/2,-h/2,w,h,10);ctx.fill();ctx.fillStyle=C.cor;rr(-w/2,-h/2,w,36,10);ctx.fill();txt(n+' DAYS',0,-h/2+19,20,'#fff','center','900');
  for(let i=0;i<n;i++){const r=Math.floor(i/cols),c=i%cols;const bx=-w/2+12+c*cw,by=-h/2+46+r*cw;ctx.strokeStyle='#C9C4D8';ctx.lineWidth=2;ctx.strokeRect(bx,by,cw-6,cw-6);
    if(i<filled&&i!==missIdx){ctx.strokeStyle=C.grn;ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(bx+5,by+14);ctx.lineTo(bx+12,by+21);ctx.lineTo(bx+24,by+6);ctx.stroke();}
    if(i===missIdx&&i<filled){ctx.fillStyle=`rgba(255,107,107,${0.3+0.4*hl})`;ctx.fillRect(bx,by,cw-6,cw-6);}}
  ctx.restore();}
function counter(){ctx.fillStyle='#8A6A55';rr(-20,930,W+40,40,10);ctx.fill();ctx.fillStyle='#6E5242';ctx.fillRect(0,966,W,120);ctx.fillStyle='rgba(0,0,0,0.12)';for(let i=1;i<6;i++)ctx.fillRect(i*320,966,4,120);}
function door(x,open=0){ctx.fillStyle='#3a3378';rr(x-130,300,260,640,12);ctx.fill();ctx.fillStyle='#FFD27A';ctx.globalAlpha=open*0.8;rr(x-120,310,240,620,8);ctx.fill();ctx.globalAlpha=1;
  ctx.fillStyle='#5A4DA6';ctx.save();ctx.translate(x-120,310);ctx.scale(1-open*0.7,1);rr(0,0,240,620,8);ctx.fill();ctx.fillStyle='#FFC94D';ctx.beginPath();ctx.arc(200,320,12,0,7);ctx.fill();ctx.restore();}
function homeScene(o){kitchen();if(o.fridge!==false)fridge(260,960,1);if(o.cal)calendar(260,520,1.05,o.cal.n,o.cal.f,o.cal.miss,o.cal.hl||0);if(o.door!=null)door(1640,o.door);
  const dr=o.drop||0;ctx.save();ctx.translate(0,150*dr);
  if(o.maya)human(Object.assign({x:820,y:1150,s:1.35,who:'woman',noPhone:true},o.maya));
  if(o.arjun)human(Object.assign({x:1320,y:1150,s:1.35,who:'man',noPhone:true},o.arjun));
  ctx.restore();counter();}
function miniHead(x,y,s,who,ex,look){ctx.save();ctx.beginPath();ctx.rect(x-140*s,y-420*s,280*s,360*s);ctx.clip();human({x,y:y+120*s,s,who,ex:ex||EX.calm,look:look||[0,0],noPhone:true,blink:false});ctx.restore();}
function speech(x,y,w,text,k,size=34){if(k<=0)return;ctx.save();ctx.globalAlpha=cl(k*2);ctx.fillStyle='#fff';rr(x-w/2,y-46,w,92,30);ctx.fill();ctx.beginPath();ctx.moveTo(x-16,y+44);ctx.lineTo(x,y+74);ctx.lineTo(x+14,y+44);ctx.fill();txt(text,x,y,size,'#1a1630','center','900');ctx.restore();}
function bookCover(x,y,s,k){if(k<=0)return;ctx.save();ctx.translate(x,y);ctx.scale(s*mix(0.8,1,eo(k)),s*mix(0.8,1,eo(k)));ctx.globalAlpha=cl(k*2);ctx.fillStyle='#C94F4F';rr(-150,-210,300,420,14);ctx.fill();ctx.fillStyle='#A23E3E';ctx.fillRect(-150,-210,26,420);
  txt('PSYCHO-',10,-90,40,'#FFF6E0','center','900');txt('CYBERNETICS',10,-40,36,'#FFF6E0','center','900');ctx.strokeStyle='#FFF6E0';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(-90,10);ctx.lineTo(110,10);ctx.stroke();txt('Maxwell Maltz',10,60,28,'#FFE0C0','center','bold');txt('1960',10,150,40,'#FFC94D','center','900');ctx.restore();}
function mirror(x,y,k){if(k<=0)return;ctx.save();ctx.globalAlpha=cl(k*2);ctx.fillStyle='#8F8AB8';ctx.beginPath();ctx.ellipse(x,y,150,200,0,0,7);ctx.fill();ctx.fillStyle='#CFE8FF';ctx.beginPath();ctx.ellipse(x,y,128,178,0,0,7);ctx.fill();
  ctx.fillStyle='rgba(255,255,255,0.5)';ctx.beginPath();ctx.ellipse(x-50,y-70,18,60,0.4,0,7);ctx.fill();ctx.restore();}
function personDot(x,y,s,col){ctx.fillStyle=col;ctx.beginPath();ctx.arc(x,y-18*s,10*s,0,7);ctx.fill();rr(x-12*s,y-6*s,24*s,22*s,10*s);ctx.fill();}
function icon(kind,x,y,s=1,col='#fff'){ctx.save();ctx.translate(x,y);ctx.scale(s,s);
  if(kind==='apple'){ctx.fillStyle=C.cor;ctx.beginPath();ctx.arc(-14,6,26,0,7);ctx.arc(14,6,26,0,7);ctx.fill();ctx.fillStyle=C.grn;ctx.beginPath();ctx.ellipse(10,-30,14,7,-0.5,0,7);ctx.fill();}
  else if(kind==='water'){ctx.fillStyle='#7FD3FF';rr(-18,-30,36,70,10);ctx.fill();ctx.fillStyle='#fff';rr(-10,-44,20,16,4);ctx.fill();}
  else if(kind==='shoe'){ctx.fillStyle=C.yel;ctx.beginPath();ctx.moveTo(-40,20);ctx.lineTo(-36,-16);ctx.lineTo(-4,-14);ctx.quadraticCurveTo(20,0,44,6);ctx.quadraticCurveTo(50,22,40,24);ctx.closePath();ctx.fill();ctx.fillStyle='#fff';ctx.fillRect(-42,18,88,8);}
  else if(kind==='tooth'){ctx.fillStyle='#7FD3FF';rr(-50,-6,100,12,6);ctx.fill();ctx.fillStyle='#fff';rr(30,-22,22,16,4);ctx.fill();}
  else if(kind==='bus'){ctx.fillStyle=C.yel;rr(-46,-30,92,56,10);ctx.fill();ctx.fillStyle='#CFE8FF';rr(-38,-22,76,20,4);ctx.fill();ctx.fillStyle='#1a1630';ctx.beginPath();ctx.arc(-26,28,9,0,7);ctx.arc(26,28,9,0,7);ctx.fill();}
  else if(kind==='phone'){ctx.fillStyle='#14121c';rr(-22,-38,44,76,8);ctx.fill();ctx.fillStyle='#FFE6A8';rr(-17,-31,34,60,5);ctx.fill();}
  else if(kind==='house'){ctx.fillStyle=C.yel;ctx.beginPath();ctx.moveTo(-50,0);ctx.lineTo(0,-44);ctx.lineTo(50,0);ctx.closePath();ctx.fill();ctx.fillStyle='#F6F1E7';rr(-38,0,76,52,4);ctx.fill();ctx.fillStyle=C.brn;rr(-10,18,20,34,3);ctx.fill();}
  else if(kind==='brief'){ctx.fillStyle=C.brn;rr(-44,-22,88,58,8);ctx.fill();ctx.strokeStyle=C.brn;ctx.lineWidth=7;rr(-16,-36,32,18,6);ctx.stroke();}
  else if(kind==='school'){ctx.fillStyle=C.blu;ctx.beginPath();ctx.moveTo(-50,-10);ctx.lineTo(0,-34);ctx.lineTo(50,-10);ctx.lineTo(0,14);ctx.closePath();ctx.fill();ctx.fillRect(28,-6,5,34);}
  ctx.restore();}
function graphHill(x0,y0,w,h,k,flag66,showRange,mayaDot){ctx.save();ctx.strokeStyle='rgba(255,255,255,0.3)';ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(x0,y0-h-20);ctx.lineTo(x0,y0);ctx.lineTo(x0+w+20,y0);ctx.stroke();
  txt('feels automatic',x0-10,y0-h-46,28,C.dim,'left','bold');txt('days',x0+w-20,y0+40,28,C.dim,'right','bold');
  const X=d=>x0+w*d/120,Y=d=>y0-h*(1-Math.exp(-d/22));
  ctx.strokeStyle=C.yel;ctx.lineWidth=10;ctx.lineCap='round';ctx.beginPath();for(let d=0;d<=120*k;d+=1){d?ctx.lineTo(X(d),Y(d)):ctx.moveTo(X(d),Y(d));}ctx.stroke();
  for(const d of [21,66]){if(k*120<d)continue;ctx.strokeStyle=d===21?'rgba(255,107,107,0.6)':'rgba(255,255,255,0.35)';ctx.setLineDash([10,10]);ctx.lineWidth=4;ctx.beginPath();ctx.moveTo(X(d),y0);ctx.lineTo(X(d),Y(d)-30);ctx.stroke();ctx.setLineDash([]);
    txt(d===21?'21':'66',X(d),y0+40,34,d===21?C.cor:C.ink,'center','900');}
  if(flag66>0){ctx.save();ctx.globalAlpha=flag66;ctx.strokeStyle=C.ink;ctx.lineWidth=5;ctx.beginPath();ctx.moveTo(X(66),Y(66)-10);ctx.lineTo(X(66),Y(66)-110);ctx.stroke();ctx.fillStyle=C.grn;ctx.beginPath();ctx.moveTo(X(66),Y(66)-110);ctx.lineTo(X(66)+70,Y(66)-90);ctx.lineTo(X(66),Y(66)-70);ctx.fill();txt('~66 days',X(66)+100,Y(66)-140,36,C.grn,'left','900');ctx.restore();}
  if(mayaDot>0){ctx.save();ctx.globalAlpha=mayaDot;miniHead(X(22),Y(22)+30,0.35,'woman',EX.thinking,[0.6,-1]);ctx.restore();}
  ctx.restore();}
function lever(x,y,pressed){ctx.fillStyle='#4a4290';rr(x-90,y-160,180,160,14);ctx.fill();ctx.fillStyle='#8F8AB8';rr(x-70,y-60-(pressed?-10:0),120,22,8);ctx.fill();ctx.fillStyle='#2b2462';rr(x-30,y-140,60,40,8);ctx.fill();}
function pellet(x,y,col='#FFE9A8'){ctx.fillStyle=col;ctx.beginPath();ctx.arc(x,y,12,0,7);ctx.fill();}
function cinema(){ctx.fillStyle='#0d0b22';ctx.fillRect(0,0,W,H);const g=ctx.createRadialGradient(960,60,50,960,60,900);g.addColorStop(0,'rgba(180,200,255,0.35)');g.addColorStop(1,'rgba(180,200,255,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
  ctx.fillStyle='#CFE0FF';ctx.globalAlpha=0.6;rr(360,-40,1200,180,10);ctx.fill();ctx.globalAlpha=1;}
function seats(){ctx.fillStyle='#7A2238';for(let i=0;i<5;i++){rr(i*400-40,900,360,220,60);ctx.fill();}ctx.fillStyle='#5E1A2B';ctx.fillRect(0,1040,W,40);}
function donut(x,y,r,frac,k){ctx.save();ctx.lineWidth=60;ctx.strokeStyle='rgba(255,255,255,0.1)';ctx.beginPath();ctx.arc(x,y,r,0,7);ctx.stroke();ctx.strokeStyle=C.yel;ctx.beginPath();ctx.arc(x,y,r,-Math.PI/2,-Math.PI/2+Math.PI*2*frac*eo(k));ctx.stroke();
  txt(Math.round(43*eo(k))+'%',x,y,90,C.ink,'center','900');ctx.restore();}
function treadmill(){ctx.fillStyle='#2b2462';rr(500,860,920,120,20);ctx.fill();ctx.fillStyle='#14121c';rr(520,880,880,40,10);ctx.fill();ctx.strokeStyle='#8F8AB8';ctx.lineWidth=16;ctx.beginPath();ctx.moveTo(560,880);ctx.lineTo(600,620);ctx.lineTo(1320,620);ctx.lineTo(1360,880);ctx.stroke();}
function street(){bg();ctx.fillStyle='#3a3378';ctx.fillRect(0,780,W,300);ctx.fillStyle='#4a4290';for(let i=0;i<7;i++){rr(i*300-((NOW*60)%300),640,220,140,10);ctx.fill();}
  ctx.fillStyle='#2e7d5b';for(let i=0;i<8;i++){const x=i*280-((NOW*90)%280);ctx.beginPath();ctx.arc(x,840,90,0,7);ctx.fill();}
  ctx.fillStyle='#FFD27A';ctx.globalAlpha=0.25;ctx.beginPath();ctx.arc(1600,200,90,0,7);ctx.fill();ctx.globalAlpha=1;}
function hedge(){ctx.fillStyle='#2e7d5b';for(let i=0;i<9;i++){const x=i*240-((NOW*140)%240);ctx.beginPath();ctx.arc(x,1000,150,0,7);ctx.fill();}ctx.fillStyle='#25664a';ctx.fillRect(0,1000,W,80);}

const CHAPTERS=[];
// ---- 0: the 21-day plan ----
CHAPTERS[0]={label:'',draw(t){
  const tProm=A('makes a promise'),tWalk=A('a ten-minute walk'),tRead=A('shes read'),tDraws=A('so she draws'),tFridge=A('on the fridge'),tThree=A('three weeks'),
    tAuto=A('then itll be automatic'),tArjun=A('arjun has heard'),tStarted=A('he has started'),tFour=A('about four days'),t22=A('on day twenty-two'),tDoor=A('looks at the door'),
    tTalk=A('talk herself into it'),tLied=A('was she lied to'),tWhere=A('where does twenty-one'),tWhat=A('and what actually'),tTue=A('on tuesday'),tTonight=A('tonight well see');
  if(t<tLied-0.2){
    const fill=t<tDraws?0:(t<t22?Math.floor(mix(0,21,eo(lin(t,tThree,tArjun)))):21);
    const exM=exAt([[0,'calm'],[tProm,'happy'],[tAuto,'excited'],[t22,'calm'],[tDoor,'letdown'],[tTalk,'bored']],t);
    const exA=exAt([[0,'calm'],[tArjun,'thinking'],[tFour+0.6,'happy'],[t22,'calm']],t);
    homeScene({cal:t>tDraws-0.2?{n:21,f:fill}:null,door:t>t22?0:null,drop:Math.max(fadeK(t,tWalk,tRead),fadeK(t,tStarted,t22-0.3)),
      maya:{ex:exM,look:t<tDraws?[0.4,0.2]:(t<t22?[-1,0.2]:(t>tDoor?[1,0]:[0,0])),lookHead:t>tDraws&&t<t22?-0.5:(t>tDoor?0.6:0)},
      arjun:{ex:exA,look:t>tArjun&&t<tFour+0.6?[-0.5,-1.3]:[-0.8,0],lookHead:-0.3}});
    chip(820,200,'Walk after lunch · every day',C.yel,fadeK(t,tWalk,tRead),42);
    if(t>tStarted&&t<t22-0.3){const k=L(t,tStarted,0.4);ctx.save();ctx.globalAlpha=k*(1-L(t,t22-0.8,0.4));ctx.fillStyle='rgba(10,8,30,0.85)';rr(1000,110,820,250,30);ctx.fill();
      txt("Arjun's habits",1410,160,36,C.ink,'center','900');const hs=[['Gym',4],['Journal',3],['Wake up 6am',5],['No sugar',4]];
      hs.forEach(([n,d],i)=>{const kk=lin(t,tStarted+0.4+i*0.3,tStarted+1.2+i*0.3);txt(n,1060,215+i*36,26,C.dim,'left','bold');ctx.fillStyle=C.cor;rr(1260,202+i*36,Math.max(8,d*90*kk),24,12);ctx.fill();txt(d+' days',1280+d*90*kk,215+i*36,24,C.ink,'left','900');});ctx.restore();}
    chip(560,200,'Day 22',C.cor,fadeK(t,t22,tLied),46,'#fff');
  } else {
    bg();
    const k1=L(t,tLied,0.4);bigText(960,260,'Was she lied to?',72,C.yel,k1);
    bigText(960,400,'Where does "21 days" come from?',52,C.ink,L(t,tWhere,0.4));
    bigText(960,520,'What makes a habit stick?',52,C.ink,L(t,tWhat,0.4));
    if(t>tTue){const k=L(t,tTue,0.5);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.9)';ctx.fillRect(0,600,W,480);
      txt('Tuesday: dopamine = the PULL',960,720,52,C.yel,'center','900');ctx.restore();
      if(t>tTonight)bigText(960,860,'Tonight: when you no longer need the pull',50,C.ink,L(t,tTonight,0.5));}
  }}};
// ---- 1: where 21 days came from ----
CHAPTERS[1]={label:'Where "21 days" came from',draw(t){bg();
  const tBook=A('a book from'),tMaltz=A('maxwell maltz'),tPat=A('his patients needed'),tWrote=A('he wrote'),tMin=A('a minimum',2),tAbout=A('about',3),tTalk=A('he was talking about'),
    tRetold=A('retold again'),tFell=A('fell away'),tRule=A('it became a rule'),tEasy=A('its easy to believe'),tShort=A('short enough'),tLong=A('long enough'),tNobody=A('nobody had actually');
  if(t<tRetold-0.3){bookCover(560,540,1.2,L(t,tBook,0.5));
    mirror(1300,500,L(t,tPat,0.5));if(t>tPat)miniHead(1300,640,0.5,'man',t>tPat+1.5?EX.surprised:EX.calm,[0,0]);
    chip(1300,800,'≈ 3 weeks to get used to a new face',C.blu,L(t,tPat+0.8,0.4),32,'#fff');
    if(t>tWrote){const k=L(t,tWrote,0.5);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.88)';rr(160,860,1600,150,30);ctx.fill();
      txt('"a minimum of about 21 days"',960,935,56,C.ink,'center','900');
      if(t>tMin){ctx.strokeStyle=C.yel;ctx.lineWidth=6;ctx.beginPath();ctx.moveTo(470,970);ctx.lineTo(720,970);ctx.stroke();}
      if(t>tAbout){ctx.beginPath();ctx.moveTo(760,970);ctx.lineTo(900,970);ctx.stroke();}ctx.restore();}
    chip(1300,240,'about a new FACE, not a habit',C.cor,L(t,tTalk,0.4),34,'#fff');
  } else {
    // telephone game
    const words=['a minimum of about 21 days','about 21 days','21 days','21 DAYS = HABIT!'];
    const xs=[300,740,1180,1620];const kk=lin(t,tRetold,tRule+0.6);
    xs.forEach((x,i)=>{const k=cl(kk*4-i);if(k<=0)return;miniHead(x,780,0.55,i%2?'woman':'man',i===3?EX.excited:EX.calm,[0.6,0]);speech(x,450,i===0?420:360,words[i],k,i===0?28:34);});
    if(t>tFell)txt('"minimum" and "about" dropped out',960,180,40,C.dim,'center','bold');
    chip(560,1000,'short enough to excite',C.yel,L(t,tShort,0.4),36);chip(1360,1000,'long enough to sound serious',C.blu,L(t,tLong,0.4),36,'#fff');
    stamp(960,560,'NEVER TESTED',L(t,tNobody,0.5),C.cor,90,-0.1);
  }}};
// ---- 2: the 12-week experiment ----
CHAPTERS[2]={label:'The 12-week experiment',draw(t){bg();
  const tTeam=A('a team at'),tLally=A('phillippa lally'),t96=A('ninety-six volunteers'),tFruit=A('a piece of fruit'),tWater=A('a bottle of water'),tRun=A('going for a run'),
    tEvery=A('they did it every day'),tQ=A('every day they answered'),tDid=A('did you do it',1),tHow=A('how automatic'),tFirst=A('at first'),tSlow=A('it slowed down'),
    tAvg=A('on average'),tNot21=A('not twenty-one'),tRange=A('the range was huge'),t18=A('eighteen days'),t254=A('fifty-four days'),tIf=A('so if mayas walk');
  nameCard(t,tLally,'Phillippa Lally and team','University College London · 2009',960,150);
  if(t<tFirst-0.3){const kp=L(t,t96,0.5);if(kp>0){ctx.save();ctx.globalAlpha=kp;for(let i=0;i<96;i++){const r=Math.floor(i/16),c=i%16;const col=[C.blu,C.pnk,C.grn,C.yel][(i*7)%4];personDot(520+c*58,330+r*70,1.4,col);}ctx.restore();}
    icon('apple',600,820,1.3);bigText(600,900,'fruit with lunch',30,C.ink,L(t,tFruit,0.3));if(t<tFruit)ctx.clearRect(0,0,0,0);
    if(t>tWater)icon('water',960,810,1.2);bigText(960,900,'a bottle of water',30,C.ink,L(t,tWater,0.3));
    if(t>tRun)icon('shoe',1320,820,1.3);bigText(1320,900,'a run before dinner',30,C.ink,L(t,tRun,0.3));
    if(t>tEvery)chip(960,990,'every day · same situation · 12 weeks',C.yel,L(t,tEvery,0.4),36);
    if(t>tQ){const k=L(t,tQ,0.5);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.92)';rr(460,260,1000,420,30);ctx.fill();txt('Daily check-in',960,330,40,C.dim,'center','bold');
      txt('☐ Did you do it?',960,440,52,C.ink,'center','900');if(t>tHow)txt('☐ How automatic did it feel?',960,540,52,C.yel,'center','900');ctx.restore();}
  } else {
    const k=lin(t,tFirst,tAvg+1.5);graphHill(360,860,1200,480,k,L(t,tAvg,0.5),0,L(t,tIf,0.5));
    if(t>tNot21)stamp(700,300,'NOT 21',L(t,tNot21,0.4),C.cor,70,-0.1);
    if(t>tRange){const kr=L(t,tRange,0.5);ctx.save();ctx.globalAlpha=kr;ctx.fillStyle='rgba(10,8,30,0.9)';rr(1080,240,720,200,26);ctx.fill();ctx.fillStyle='rgba(255,255,255,0.15)';rr(1130,330,620,26,13);ctx.fill();
      ctx.fillStyle=C.grn;rr(1130,330,Math.max(26,620*eo(lin(t,t18,t254+0.5))),26,13);ctx.fill();if(t>t18)txt('18 days',1130,295,30,C.grn,'left','900');if(t>t254)txt('254 days',1750,295,30,C.cor,'right','900');
      txt('(longest ones estimated from the curve)',1440,400,24,C.dim,'center','bold');ctx.restore();}
    if(t>tIf)chip(960,180,'Day 22 = the steep part',C.yel,L(t,tIf+1,0.4),40);
  }}};
// ---- 3: the missed day ----
CHAPTERS[3]={label:'The missed day',draw(t){
  const tGood=A('good news'),tMissed=A('some people missed'),tDid=A('did not really change'),tCurve=A('the curve kept going'),tReset=A('didnt reset'),tSkip=A('skipped often'),
    tChain=A('the chain'),tNext=A('coming back the next day'),tRain=A('it rains'),tTears=A('almost tears'),tTen=A('on day ten');
  if(t<tChain-0.3){bg();graphHill(360,860,1200,480,1,1,0,0);
    // gap marker on the curve
    if(t>tMissed){const X=d=>360+1200*d/120,Y=d=>860-480*(1-Math.exp(-d/22));ctx.fillStyle='rgba(255,107,107,0.85)';ctx.beginPath();ctx.arc(X(30),Y(30),18,0,7);ctx.fill();txt('missed a day',X(30)+30,Y(30)+50,30,C.cor,'left','900');}
    chip(1360,300,'Clock did NOT reset ✓',C.grn,L(t,tReset,0.4),40);
    if(t>tSkip){const k=L(t,tSkip,0.5);ctx.save();ctx.globalAlpha=k;ctx.strokeStyle=C.cor;ctx.lineWidth=8;ctx.setLineDash([16,14]);ctx.beginPath();for(let d=0;d<=120;d+=2){const X=360+1200*d/120,Y=860-160*(1-Math.exp(-d/30));d?ctx.lineTo(X,Y):ctx.moveTo(X,Y);}ctx.stroke();ctx.setLineDash([]);txt('skipped OFTEN',1500,640,32,C.cor,'right','900');ctx.restore();}
  } else {
    const miss=t>tRain?8:-1;const exM=exAt([[0,'calm'],[tRain,'letdown'],[tTears,'sad'],[tTen,'happy']],t);
    homeScene({cal:{n:21,f:t>tTen?10:(t>tRain?9:8),miss,hl:0.5+0.5*Math.sin(t*6)},door:t>tTen?eo(lin(t,tTen+0.5,tTen+1.5)):null,drop:0,
      maya:{ex:exM,look:t>tTen?[1,0]:[-1,0.2],lookHead:t>tTen?0.5:-0.5},arjun:null});
    chip(1300,220,'Coming back is what counts',C.yel,L(t,tNext,0.4)*(1-L(t,tRain-0.3,0.4)),42);
    if(t>tRain){for(let i=0;i<40;i++){const x=(i*137)%1920,y=((t*900)+i*97)%1080;ctx.strokeStyle='rgba(159,227,255,0.35)';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x-8,y+30);ctx.stroke();}}
    chip(560,180,'Day 9: rain',C.blu,fadeK(t,tRain,tTen),40,'#fff');chip(560,180,'Day 10: walk',C.grn,L(t,tTen,0.4),40);
  }}};
// ---- 4: the rat and the lever ----
CHAPTERS[4]={label:'What a habit is',draw(t){lab();
  const tClean=A('a clean way'),tLearn=A('a rat learns'),tPS=A('press sugar'),tPS2=A('press sugar',2),tLess=A('less appealing'),tUpset=A('mild stomach upset'),tOff=A('goes off the sugar'),
    tAdams=A('christopher adams'),tShort=A('for a short while'),tChecking=A('still checking'),tLongT=A('for a long time'),tNoLonger=A('no longer mattered'),tLever=A('the lever did'),
    tMean=A('scientists mean by a habit'),tFirst=A('at first'),tSit=A('it becomes about the situation'),tOwn=A('all on its own');
  nameCard(t,tAdams,'Christopher Adams','rat studies · 1982',960,150);
  if(t<tAdams-0.3){lever(1150,800,false);
    const presses=[tPS,tPS2];let pr=false;for(const p of presses){if(between(t,p,p+0.3))pr=true;const k=lin(t,p+0.3,p+0.9);if(k>0&&k<1)pellet(1150,700+k*90);}
    lever(1150,800,pr);rat(760,800,1.1,t>tOff?'calm':'happy',null,false);
    if(t>tUpset){const k=L(t,tUpset,0.4);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.88)';rr(1300,250,520,250,26);ctx.fill();pellet(1430,375,'#FFE9A8');txt('+',1510,375,60,C.ink);
      ctx.fillStyle='#A8E6A0';ctx.beginPath();ctx.arc(1640,375,48,0,7);ctx.fill();txt('ugh',1640,378,34,'#1a5a2a','center','900');ctx.restore();}
    chip(760,560,'"I\'m off the sugar now"',C.blu,L(t,tOff,0.4),34,'#fff');
    chip(500,260,'press → sugar',C.yel,fadeK(t,tPS,tLess),40);
  } else if(t<tMean-0.3){
    // two groups side by side
    const press=(p)=>Math.sin(t*9+p)>0.6;
    ctx.fillStyle='rgba(255,255,255,0.05)';rr(80,260,860,620,30);ctx.fill();rr(980,260,860,620,30);ctx.fill();
    txt('trained a SHORT while',510,320,36,C.blu,'center','900');txt('trained a LONG time',1410,320,36,C.yel,'center','900');
    if(t>tShort){lever(720,800,false);rat(380,800,0.85,'calm',null,false);if(t>tChecking)comic(380,520,'?',0.3,C.blu,90,0);chip(510,940,'pressed much less',C.blu,L(t,tShort+1.5,0.4),34,'#fff');}
    if(t>tLongT){const p=press(0);lever(1620,800,p);rat(1280,800,0.85,'calm',null,false);if(p)comic(1620,660,'click',0.3,C.yel,40,0);chip(1410,940,'kept on pressing',C.yel,L(t,tLongT+1.2,0.4),34);}
    if(t>tNoLonger)stamp(1410,520,'SUGAR? WHATEVER',L(t,tNoLonger,0.4),C.cor,46,-0.1);
    if(t>tLever)chip(1410,420,'the LEVER does it',C.grn,L(t,tLever,0.4),38);
  } else {
    const k1=L(t,tFirst,0.5),k2=L(t,tSit,0.5);
    card3(620,560,620,460,'AT FIRST',null,C.yel,k1);if(k1>0){ctx.save();ctx.globalAlpha=k1;txt('→',620,520,120,C.yel,'center','900');txt('about the reward',620,640,40,C.ink);txt('(the wanting)',620,690,34,C.dim);ctx.restore();}
    card3(1300,560,620,460,'WITH REPETITION',null,C.grn,k2,L(t,tOwn,0.4));if(k2>0){ctx.save();ctx.globalAlpha=k2;txt('⚙',1300,520,120,C.grn,'center','900');txt('about the situation',1300,640,40,C.ink);txt('(the cue starts it)',1300,690,34,C.dim);ctx.restore();}
    bigText(960,200,'What scientists call a habit',56,C.ink,L(t,tMean-0.2,0.5));
  }}};
// ---- 5: stale popcorn ----
CHAPTERS[5]={label:'The stale popcorn',draw(t){
  const tSame=A('the same thing in people'),tUSC=A('university of southern'),tFresh=A('some got fresh'),tOld=A('a week old'),tStale=A('stale soft'),tDidnt=A('who didnt usually'),
    tTaste=A('it didnt taste good'),tAlways=A('always ate popcorn'),tHands=A('their hands kept going'),tSignal=A('the movie theater was the signal'),tSmall=A('something small'),
    tOther=A('their other hand'),tSudden=A('and suddenly'),tWrong=A('using the wrong hand'),tNoticed=A('noticed what they were eating');
  cinema();nameCard(t,tUSC,'Neal, Wood, Wu & Kurlander','movie-theater study · 2011',960,190);
  const stale=t>tOld;const other=t>tOther+0.3;
  const exA=exAt([[0,'calm'],[tAlways,'calm'],[tHands,'bored'],[tSudden,'surprised'],[tWrong,'letdown']],t);
  const exM=exAt([[0,'calm'],[tDidnt,'thinking'],[tTaste,'letdown'],[tAlways,'calm']],t);
  human({x:620,y:1150,s:1.3,who:'woman',item:'popcorn',stale,phoneUp:0.5,ex:exM,look:t>tDidnt&&t<tAlways?[0.3,0.9]:[0,-0.6],lookHead:0});
  human({x:1300,y:1150,s:1.3,who:'man',item:'popcorn',stale,itemSide:other?-1:1,phoneUp:0.5,ex:exA,look:t>tSudden?[0.3,0.9]:[0,-0.8],lookHead:0});
  seats();
  // hand-to-mouth popcorn for Arjun (autopilot)
  if(t>tAlways&&t<tSudden){const k=((t-tAlways)*1.4)%1;if(k<0.6){const x=mix(1340,1300,k/0.6),y=mix(900,560,k/0.6);pellet(x,y,'#FFF6E0');}
    chip(1300,300,'AUTOPILOT',C.grn,1,34);}
  if(t>tFresh){const k=L(t,tFresh,0.4);ctx.save();ctx.globalAlpha=k*(1-L(t,tDidnt-0.3,0.4));ctx.fillStyle='rgba(10,8,30,0.85)';rr(560,320,800,170,26);ctx.fill();
    txt('FRESH',760,405,54,C.yel,'center','900');if(t>tOld)txt('1 WEEK OLD',1160,405,54,C.dim,'center','900');ctx.restore();}
  chip(620,300,'Not a regular: ate less',C.blu,fadeK(t,tTaste,tSmall),32,'#fff');
  chip(1300,380,'Regular: same amount',C.yel,fadeK(t,tHands,tSmall),32);
  chip(960,250,'The THEATER is the signal',C.ink,fadeK(t,tSignal,tSmall),36);
  if(t>tOther){chip(1300,300,'other hand →',C.cor,fadeK(t,tOther,tWrong),36,'#fff');}
  if(t>tWrong)chip(1300,300,'autopilot OFF: "ew, stale!"',C.cor,L(t,tWrong,0.4),32,'#fff');
}};
// ---- 6: 43% ----
CHAPTERS[6]={label:'How much is autopilot?',draw(t){bg();
  const tWood=A('wendy wood'),tDiary=A('write down'),t43=A('forty-three percent'),tElse=A('something else'),tTeeth=A('brushing teeth'),tWay=A('the way to work'),tPhone=A('reaching for the phone'),
    tCuts=A('cuts both ways'),tGood=A('a good habit'),tBad=A('a bad one');
  nameCard(t,tWood,'Wendy Wood and colleagues','diary studies · 2002',960,150);
  if(t>tDiary&&t<t43){const k=L(t,tDiary,0.4);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='#FFFDF6';rr(660,300,600,520,20);ctx.fill();for(let i=0;i<7;i++){ctx.fillStyle='rgba(0,0,0,0.12)';rr(700,370+i*62,520*lin(t,tDiary+i*0.25,tDiary+i*0.25+0.5),12,6);ctx.fill();}ctx.restore();}
  if(t>t43){donut(560,560,200,0.43,lin(t,t43,t43+1.5));txt('done almost daily, same place',560,850,32,C.ink);}
  if(t>tElse)chip(560,940,'mind on something else',C.blu,L(t,tElse,0.4),32,'#fff');
  const items=[[tTeeth,'tooth','brushing teeth'],[tWay,'bus','the way to work'],[tPhone,'phone','reaching for the phone']];
  items.forEach(([a,ic,lab_],i)=>{const k=L(t,a,0.4);if(k<=0)return;ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(255,255,255,0.07)';rr(1040,300+i*170,760,140,24);ctx.fill();icon(ic,1130,370+i*170,1.2);txt(lab_,1220,370+i*170,40,C.ink,'left','900');txt('AUTO',1740,370+i*170,30,C.grn,'right','900');ctx.restore();});
  if(t>tCuts){const k=L(t,tCuts,0.5);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.92)';ctx.fillRect(0,0,W,H);
    txt('Autopilot cuts both ways',960,300,64,C.yel,'center','900');if(t>tGood)chip(620,560,'keeps good habits going',C.grn,L(t,tGood,0.4),44);if(t>tBad)chip(1300,700,'…and bad ones too',C.cor,L(t,tBad,0.4),44,'#fff');ctx.restore();}
}};
// ---- 7: build it on purpose ----
CHAPTERS[7]={label:'Building it on purpose',draw(t){
  const tTwo=A('two ideas'),tFirst=A('the first one'),tIfThen=A('if-then plan'),tNot=A('not i'),tIf=A('but if i finish'),tShoes=A('put on my shoes'),tG=A('peter gollwitzer'),t94=A('ninety-four tests'),
    t8000=A('eight thousand'),tHelped=A('helped people'),tMed=A('medium to large'),tSig=A('a habit needs a signal'),tPicks=A('picks the signal'),tSecond=A('the second idea'),
    tMilk=A('katherine milkman'),tAudio=A('gripping audiobooks'),t51=A('fifty-one percent'),tFaded=A('the effect faded'),tHoliday=A('a holiday break'),tClever=A('the idea is clever'),
    tPair=A('pair the thing'),tArjun=A('arjun tries it'),tPod=A('his favorite podcast');
  if(t<tSecond-0.3){
    if(t<tG-0.3){homeScene({cal:null,door:t>tShoes?0.15:null,drop:L(t,tIfThen,0.5),maya:{ex:t>tShoes?EX.happy:EX.calm,look:[0.6,0],lookHead:0.4},arjun:null});
      if(t>tIfThen){const k=L(t,tIfThen,0.5);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.9)';rr(260,110,1400,250,30);ctx.fill();
        txt('IF-THEN PLAN',960,160,36,C.dim,'center','900');
        if(t>tNot&&t<tIf){txt('"I\'ll walk more"',960,250,60,C.dim,'center','900');ctx.strokeStyle=C.cor;ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(700,250);ctx.lineTo(1220,250);ctx.stroke();}
        if(t>tIf){txt('IF',420,260,56,C.yel,'center','900');txt('I finish lunch',700,260,46,C.ink,'center','900');txt('THEN',1060,260,56,C.yel,'center','900');txt('I put on my shoes',1360,260,46,C.ink,'center','900');}
        ctx.restore();}
    } else {bg();nameCard(t,tG,'Gollwitzer & Sheeran','meta-analysis · 2006',960,150);
      const k=L(t,t94,0.4);if(k>0){ctx.save();ctx.globalAlpha=k;for(let i=0;i<94;i++){const r=Math.floor(i/19),c=i%19;ctx.fillStyle='#FFFDF6';rr(370+c*62,300+r*70,46,56,6);ctx.fill();ctx.fillStyle='rgba(0,0,0,0.15)';ctx.fillRect(378+c*62,312+r*70,30,4);ctx.fillRect(378+c*62,322+r*70,24,4);}ctx.restore();}
      bigText(960,720,'94 tests · 8,000+ people',48,C.ink,L(t,t8000,0.4));
      chip(960,820,'reached goals more often: medium-to-large effect',C.grn,L(t,tMed,0.4),36);
      if(t>tSig){ctx.save();ctx.globalAlpha=L(t,tSig,0.4);ctx.fillStyle='rgba(10,8,30,0.94)';ctx.fillRect(0,0,W,H);txt('A habit needs a signal.',960,450,66,C.ink,'center','900');if(t>tPicks)txt('An if-then plan picks it for you.',960,560,52,C.yel,'center','900');ctx.restore();}
    }
  } else if(t<tArjun-0.3){bg();nameCard(t,tMilk,'Milkman, Minson & Volpp','gym study · 2014',960,150);
    treadmill();human({x:960,y:1160,s:1.15,who:'man',noPhone:true,headphones:t>tAudio,ex:t>tAudio?EX.happy:EX.calm,look:[0,0]});treadmill();
    chip(500,320,'audiobooks ONLY at the gym',C.yel,L(t,tAudio,0.4),34);
    if(t>t51){const k=L(t,t51,0.5);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.9)';rr(1260,240,580,420,26);ctx.fill();txt('gym visits (at first)',1550,290,30,C.dim,'center','bold');
      ctx.fillStyle=C.dim;rr(1360,600-200,120,200,10);ctx.fill();txt('control',1420,630,26,C.dim);ctx.fillStyle=C.yel;const hh=302*eo(k);rr(1600,600-hh,120,hh,10);ctx.fill();txt('+51%',1660,600-hh-30,40,C.yel,'center','900');txt('audiobook',1660,630,26,C.yel);ctx.restore();}
    if(t>tFaded){const k=L(t,tFaded,0.5);ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.9)';rr(80,420,560,240,26);ctx.fill();txt('over the weeks',360,460,28,C.dim);ctx.strokeStyle=C.yel;ctx.lineWidth=8;ctx.beginPath();for(let i=0;i<=40;i++){const x=120+i*12,y=520+i*2.2+(i>30?(i-30)*4:0);i?ctx.lineTo(x,y):ctx.moveTo(x,y);}ctx.stroke();if(t>tHoliday){txt('holiday',520,640,26,C.cor,'center','900');}ctx.restore();}
    chip(960,230,'Pair a SHOULD with a WANT',C.grn,L(t,tPair,0.4),42);
  } else {street();human({x:960,y:1170,s:1.35,who:'man',noPhone:true,headphones:true,ex:EX.happy,look:[0.6,0],lookHead:0.2,headTilt:Math.sin(t*5)*0.03});hedge();
    for(let i=0;i<3;i++){const k=((t*0.8)+i/3)%1;txt('♪',1160+k*120,560-k*200,50,C.yel,'center','900');}
    chip(960,220,'Podcast: only on the evening walk',C.yel,L(t,tPod,0.4),40);}
}};
// ---- 8: fresh starts ----
CHAPTERS[8]={label:'Fresh starts',draw(t){bg();
  const tThird=A('a third idea'),tTied=A('habits are tied'),tBreaks=A('a routine breaks'),tVer=A('bas verplanken'),t800=A('eight hundred people'),tMoved=A('just moved'),tSome=A('some people got'),
    tOthers=A('others got nothing'),tEight=A('eight weeks later'),tBetter=A('worked better'),tWindow=A('the window'),tThree=A('three months'),tNew=A('a new home'),tJob=A('a new job'),tSchool=A('a new school year'),tLand=A('room to land');
  bigText(960,260,"It's about timing",64,C.yel,fadeK(t,tThird,tVer));
  if(t>tTied&&t<tVer){const k=L(t,tTied,0.4);ctx.save();ctx.globalAlpha=k;icon('house',700,560,2.2);ctx.strokeStyle=C.ink;ctx.lineWidth=6;ctx.setLineDash([12,10]);ctx.beginPath();ctx.moveTo(820,560);ctx.lineTo(1120,560);ctx.stroke();ctx.setLineDash([]);icon('shoe',1220,560,1.6);
    if(t>tBreaks){ctx.strokeStyle=C.cor;ctx.lineWidth=12;ctx.beginPath();ctx.moveTo(940,500);ctx.lineTo(1000,620);ctx.stroke();txt('old signals gone',960,700,40,C.cor,'center','900');}ctx.restore();}
  nameCard(t,tVer,'Verplanken & Roy','field experiment · 2016',960,150);
  if(t>t800&&t<tNew-0.3){const k=L(t,t800,0.4);ctx.save();ctx.globalAlpha=k;for(let i=0;i<80;i++){const r=Math.floor(i/20),c=i%20;const moved=c>=10;personDot(420+c*56+(moved?60:0),330+r*72,1.2,moved&&t>tMoved?C.yel:C.dim);}
    txt('800 people in England',960,640,36,C.ink);if(t>tMoved){icon('house',1360,700,1.0);txt('just moved',1360,760,30,C.yel,'center','900');}ctx.restore();
    if(t>tEight){const kb=L(t,tEight,0.4);ctx.save();ctx.globalAlpha=kb;ctx.fillStyle='rgba(10,8,30,0.92)';rr(360,620,1200,300,26);ctx.fill();txt('greener habits after 8 weeks (with the intervention)',960,670,30,C.dim,'center','bold');
      ctx.fillStyle=C.dim;rr(620,880-90,140,90,10);ctx.fill();txt('stayed',690,905,26,C.dim);ctx.fillStyle=C.yel;const hh=(t>tBetter?160:90)*eo(kb);rr(1160,880-hh,140,hh,10);ctx.fill();txt('just moved',1230,905,26,C.yel);
      if(t>tBetter)txt('worked better',1230,880-hh-30,30,C.yel,'center','900');ctx.restore();}
    if(t>tWindow){const kw=L(t,tWindow,0.4);ctx.save();ctx.globalAlpha=kw;ctx.fillStyle='rgba(10,8,30,0.95)';ctx.fillRect(0,0,W,H);txt('Window after a move:',960,420,56,C.ink,'center','900');if(t>tThree)txt('about 3 months',960,520,72,C.yel,'center','900');ctx.restore();}}
  if(t>tNew-0.3){const its=[[tNew,'house','a new home'],[tJob,'brief','a new job'],[tSchool,'school','a new school year']];
    its.forEach(([a,ic,lab_],i)=>{const k=L(t,a,0.4);if(k<=0)return;ctx.save();ctx.globalAlpha=k;card3(520+i*440,520,380,380,lab_.toUpperCase(),null,[C.yel,C.blu,C.grn][i],1);icon(ic,520+i*440,540,2.0);ctx.restore();});
    chip(960,860,'old signals gone → room for a new habit',C.yel,L(t,tLand-0.4,0.4),40);}
}};
// ---- 9: the answer ----
CHAPTERS[9]={label:'The answer',draw(t){
  const tSo=A('so was maya'),tNotP=A('not on purpose'),tNever=A('never tested'),tTwo=A('closer to two months'),tWhat=A('and what actually'),tNotBox=A('not the number of boxes'),
    tSame=A('the same action'),tStarts=A('starts it for you'),tRat=A('the lever for the rat'),tPop=A('the movie theater for the popcorn'),tTies=A('maya ties her walk'),tLunch=A('lunch ends'),
    tMiss=A('missing one day'),tBack=A('coming back the next'),tMay=A('it may take'),tNormal=A('thats normal'),tTue=A('on tuesday'),tTon=A('tonight we saw'),tSat=A('on saturday');
  const tEnd=DUR-8.6,wv=L(t,tEnd+0.3,0.6);
  const shoes=t>tLunch+0.6;
  homeScene({cal:{n:66,f:t>tTies?Math.floor(mix(22,40,lin(t,tTies,tNormal))):22},door:t>tLunch&&t<tMiss?eo(lin(t,tLunch+0.5,tLunch+1.3)):(t>tMiss?0:null),drop:1,
    maya:{ex:t>tEnd?EX.happy:exAt([[0,'thinking'],[tNotP,'calm'],[tTies,'happy']],t),look:t>tEnd?[0,0]:[0.6,0],lookHead:0.2,wave:L(t,tEnd+0.7,0.6)},
    arjun:{ex:t>tEnd?EX.happy:EX.calm,look:t>tEnd?[0,0]:[-0.6,0],lookHead:-0.2,wave:wv,headphones:true}});
  const panel=(a,b,draw)=>{const k=fadeK(t,a,b);if(k<=0)return;ctx.save();ctx.globalAlpha=k;ctx.fillStyle='rgba(10,8,30,0.88)';rr(160,110,1600,260,36);ctx.fill();draw();ctx.restore();};
  panel(tSo,tWhat-0.3,()=>{txt('21 days?',560,200,60,C.cor,'center','900');if(t>tNever)stamp(560,290,'never tested',1,C.cor,40,-0.05);if(t>tTwo){txt('→ first real test: ~2 months',1220,240,48,C.yel,'center','900');}});
  panel(tWhat,tTies-0.3,()=>{txt('What makes a habit stick?',960,170,40,C.dim,'center','bold');if(t>tSame)txt('same action + same situation + repeat',960,250,50,C.ink,'center','900');if(t>tStarts)txt('→ until the situation starts it for you',960,320,40,C.yel,'center','900');});
  chip(560,450,'lever → rat',C.blu,fadeK(t,tRat,tTies-0.3),34,'#fff');chip(1360,450,'theater → popcorn',C.cor,fadeK(t,tPop,tTies-0.3),34,'#fff');
  panel(tTies,tMay-0.3,()=>{txt('IF lunch ends',640,240,56,C.yel,'center','900');txt('THEN shoes go on',1280,240,56,C.ink,'center','900');if(t>tMiss)txt('missed a day? come back the next one',960,320,36,C.grn,'center','900');});
  panel(tMay,tTue-0.3,()=>{txt('21 days',640,240,64,C.cor,'center','900');ctx.strokeStyle=C.cor;ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(500,240);ctx.lineTo(780,240);ctx.stroke();txt('~66 days (18–254)',1240,240,60,C.grn,'center','900');});
  panel(tTue,tEnd,()=>{txt('dopamine = the PULL that starts you',960,190,46,C.yel,'center','900');if(t>tTon)txt('habit = what\'s left when you don\'t need the pull',960,270,42,C.ink,'center','900');if(t>tSat)txt('Saturday: putting the two together',960,340,32,C.dim,'center','bold');});
}};
// camera pushes and sound effects
Object.assign(CHAPTERS[0],{cam(){return [[A('arjun has heard'),2.6,1.18,1320,560],[A('on day twenty-two'),3.2,1.18,820,560]];},
  sfx(){return [[A('so she draws'),'pop'],[A('three weeks'),'ding'],[A('on day twenty-two'),'thud'],[A('was she lied to'),'boing']];}});
Object.assign(CHAPTERS[1],{sfx(){return [[0.05,'whoosh'],[A('a book from'),'pop'],[A('a minimum',2),'ding'],[A('fell away'),'slide'],[A('nobody had actually'),'thud']];}});
Object.assign(CHAPTERS[2],{sfx(){return [[0.05,'whoosh'],[A('ninety-six volunteers'),'pop'],[A('on average'),'ding'],[A('not twenty-one'),'thud']];}});
Object.assign(CHAPTERS[3],{sfx(){return [[0.05,'whoosh'],[A('didnt reset'),'ding'],[A('it rains'),'brr'],[A('on day ten'),'ding']];}});
Object.assign(CHAPTERS[4],{sfx(){return [[0.05,'whoosh'],[A('press sugar'),'plink'],[A('press sugar',2),'plink'],[A('mild stomach upset'),'wah'],[A('for a long time')+0.8,'plink'],[A('no longer mattered'),'thud']];}});
Object.assign(CHAPTERS[5],{sfx(){return [[0.05,'whoosh'],[A('some got fresh'),'pop'],[A('their other hand'),'boing'],[A('and suddenly'),'wah']];}});
Object.assign(CHAPTERS[6],{sfx(){return [[0.05,'whoosh'],[A('forty-three percent'),'ding'],[A('cuts both ways'),'thud']];}});
Object.assign(CHAPTERS[7],{sfx(){return [[0.05,'whoosh'],[A('but if i finish'),'pop'],[A('medium to large'),'ding'],[A('fifty-one percent'),'ding'],[A('his favorite podcast'),'pop']];}});
Object.assign(CHAPTERS[8],{sfx(){return [[0.05,'whoosh'],[A('a routine breaks'),'thud'],[A('worked better'),'ding'],[A('room to land'),'pop']];}});
Object.assign(CHAPTERS[9],{sfx(){return [[0.05,'whoosh'],[A('never tested'),'thud'],[A('lunch ends'),'pop'],[A('on saturday'),'ding']];}});
