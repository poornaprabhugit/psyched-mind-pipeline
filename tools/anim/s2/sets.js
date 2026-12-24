// shared sets for Shorts (from regift3.html): party, closetBox, doors, JUNK, burst, room, hand
function party(){wall('#143C5C','#1F6A80','#8A4B34');
 for(let i=0;i<9;i++){const x=i*140-20,y=300+Math.sin(i*1.9)*10+46*Math.sin((i%3)/2*3.14);el(x,y,19,25,['#FFD21F','#FF6B5E','#7BE0A0','#B69CFF'][i%4],6)}
 cu([-60,300],[540,420],[1140,300],5,O);
 pl([[870,1290],[1010,560],[1150,1290]],'#1E8A5A',9);for(let i=0;i<7;i++)el(930+((i*73)%130),850+i*62,20,20,['#FFD21F','#FF6B5E','#fff'][i%3],6);
 rr(80,560,230,250,14,'#F5E1BC',9);rr(108,588,174,194,6,'#5FB7D4',6);c.save();c.beginPath();c.rect(108,588,174,194);c.clip();for(let i=0;i<14;i++)el(110+(i*47)%172,590+((i*61+T*60)%196),6,6,'#fff',0);c.restore()}
function closetBox(op,bul=0){wall('#6C7BE8','#93A2FA','#3E3A78');rr(250,440,580,850,16,'#6A3B24',10);rr(285,475,510,780,6,'#3A2030',8);
 for(const y of [720,980])rr(285,y,510,24,0,'#A5653C',7);
 gift(380,718,.95,'#39B7C9','#FFD21F');gift(520,718,.85,'#FF9EC7','#7A5CFF',-.05);gift(680,718,.9,'#FF6B5E','#fff',.06);gift(385,978,.9,'#FFD21F','#2F7FD6',-.05);
 at(520,978,1,0,()=>{rr(-50,-90,100,90,12,'#fff',8);cu([50,-70],[95,-45],[50,-20],12,O);tx('#1',-0,-44,44,'#E0263F')});
 at(690,978,1,0,()=>{rr(-42,-52,84,52,8,'#C8683C',8);rr(-30,-150,60,105,30,'#3BAA5C',8);cu([30,-90],[70,-90],[62,-130],20,O);cu([30,-90],[70,-90],[62,-130],9,'#3BAA5C')});
 gift(400,1252,1.15,'#7A5CFF','#FFD21F');gift(640,1252,1.25,'#7BE0A0','#E0263F')}
const doors=op=>{const w=255*(1-op);if(w>4)for(const q of [0,1]){const x=q?795-w:285;rr(x,475,w,780,6,'#D9824A',9);rr(x+w*.18,540,w*.64,280,6,'#C46F3B',6);rr(x+w*.18,870,w*.64,300,6,'#C46F3B',6);el(q?x+w*.12:x+w*.88,850,12,12,'#FFD21F',6)}};
const JUNK=[];{const K=['g','g','g','g','g','g','g'],col=['#39B7C9','#FF6B5E','#7BE0A0','#7A5CFF','#FFD21F','#FF9EC7'];let i=0;for(const [y,n,x0,dx] of [[1462,6,150,150],[1345,5,235,150],[1235,2,235,600]])for(let j=0;j<n;j++,i++)JUNK.push({k:K[i%7],c:col[i%6],r:['#fff','#E0263F','#FFD21F'][i%3],x:x0+j*dx,y,x0:360+(i*97)%360,y0:560+(i*171)%560,d:.03*i,a:((i*37)%17-8)*.035})}
function burst(t,who1='sam'){const j=Math.exp(-t*7)*Math.sin(t*60)*22;at(j,j*.6,1,0,()=>{closetBox();const w=out(P(t,0,.16));for(const q of [0,1]){const x=q?795:285;c.save();c.translate(x,0);c.scale((q?1:-1)*mix(-1,.42,w),1);rr(0,475,255,780,6,'#D9824A',9);rr(46,540,163,280,6,'#C46F3B',6);rr(46,870,163,300,6,'#C46F3B',6);c.restore()}
 const dn=io(P(t,.05,.3)),cl2=P(t,.62,.25);c.save();who(who1,560,1420,1.25,{look:t<.95?[0,-1]:[0,.05],big:t<.8?1.35:1,mouth:t<.8?'o':'flat',mo:.5,up:t<.8?14:0,lid:t>.95?.35:0,L:[-268,-262],R:[268,-262]});c.restore();
 for(const g of JUNK){const u=P(t,g.d,.42),x=mix(g.x0,g.x,out(u)),y=mix(g.y0,g.y,u*u)-Math.sin(u*3.14)*170;(g.k=='g'?gift:null)?gift(x,y,1.05,g.c,g.r,g.a+(1-u)*3*(g.a>0?1:-1)):candle(x,y,1.05,g.a+(1-u)*3*(g.a>0?1:-1))}
 if(cl2>0)candle(560+Math.sin(t*7)*5*Math.exp(-(t-.8)*2),mix(120,662,cl2*cl2),.95,.08*Math.sin(t*9)*Math.exp(-(t-.85)*2.5))})}

const room=()=>{wall('#0F8F83','#2CC2AE','#5A3A6B');rr(70,560,190,240,12,'#F5E1BC',8);rr(94,584,142,192,4,'#FFB36B',5);el(165,650,34,34,'#FFE58A',5)};
// local hand target of a character (x,y,s) for a world point
const hand=(x,y,s,wx,wy)=>[(wx-x)/s,(wy-y)/s];