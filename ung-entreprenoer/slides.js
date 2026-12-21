// Gilli – Ung Entreprenør: diasene. Koordinater er diasets egne (0..940 × 0..1360). Overskriften (tekstlinjen) fylder y 130–440.
// Hvert dias: {label, lines:[linjenumre i LINES], draw(t)}; t er videotid (sidste overgang tegner forsiden med t-TOTAL, dvs. frame 0-tilstand).
// ---------- tegnede ting i deck-stil ----------
function bulbLit(x,y,s,k){X.save();X.translate(x,y);
 if(k>0){const g=X.createRadialGradient(0,-s*.3,0,0,-s*.3,s*1.7);g.addColorStop(0,`rgba(255,214,90,${.6*k})`);g.addColorStop(1,'rgba(255,214,90,0)');X.fillStyle=g;circ(0,-s*.3,s*1.7);X.fill()}
 X.beginPath();X.arc(0,-s*.35,s*.62,PI*.78,PI*.22);X.lineTo(s*.25,s*.42);X.lineTo(-s*.25,s*.42);X.closePath();
 const gg=X.createRadialGradient(-s*.18,-s*.55,s*.05,0,-s*.3,s*.75);gg.addColorStop(0,'#fffef4');gg.addColorStop(1,k>0?'#ffd256':'#dfe5ee');X.fillStyle=gg;X.shadowColor='rgba(13,27,42,.2)';X.shadowBlur=16*SC;X.shadowOffsetY=10*SC;X.fill();X.shadowColor='transparent';X.strokeStyle='rgba(13,27,42,.3)';X.lineWidth=3;X.stroke();
 X.strokeStyle=k>0?'#ff7a00':'#6b7480';X.lineWidth=3.5;X.lineJoin='round';X.beginPath();X.moveTo(-s*.12,s*.42);X.lineTo(-s*.12,-s*.18);for(let i=0;i<=6;i++)X.lineTo(-s*.12+i*s*.04,-s*.18-(i%2?s*.08:0));X.lineTo(s*.12,s*.42);X.stroke();
 for(let i=0;i<3;i++){rr(-s*.28,s*.42+i*s*.13,s*.56,s*.12,s*.05);X.fillStyle=i%2?'#9aa3ad':'#c9d0d8';X.fill()}X.fillStyle='#3a414a';rr(-s*.12,s*.81,s*.24,s*.1,s*.05);X.fill();X.restore()}
function shards(t,t0,x,y,n,sd){if(t<t0||t>t0+1.2)return;const r=R(sd),q=t-t0;X.save();for(let i=0;i<n;i++){const a=r()*TAU,v=300+r()*600,sz=8+r()*18,xx=x+Math.cos(a)*v*q,yy=y+Math.sin(a)*v*q+900*q*q;X.save();X.translate(xx,yy);X.rotate(q*(r()-.5)*20);X.globalAlpha=cl(1-q);
 X.beginPath();X.moveTo(0,-sz);X.lineTo(sz*.7,sz*.6);X.lineTo(-sz*.6,sz*.4);X.closePath();X.fillStyle='rgba(210,228,245,.85)';X.fill();X.strokeStyle='rgba(120,140,160,.7)';X.lineWidth=1.2;X.stroke();X.restore()}X.restore()}
function cloud(cx,cy,w,h,col='#eaf2ff',sh=true){const b=[[-.32,.12,.3],[-.12,-.14,.36],[.16,-.18,.33],[.36,.06,.28],[.12,.2,.32],[-.12,.24,.3]];X.save();X.beginPath();for(const [bx,by,br] of b){X.moveTo(cx+bx*w+br*w,cy+by*h);X.arc(cx+bx*w,cy+by*h,br*w,0,TAU)}
 if(sh){X.shadowColor='rgba(13,27,42,.16)';X.shadowBlur=26*SC;X.shadowOffsetY=14*SC}X.fillStyle=col;X.fill('nonzero');X.restore()}
function star5(x,y,r,col){X.save();X.beginPath();for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,rr_=i%2?r*.45:r;X.lineTo(x+Math.cos(a)*rr_,y+Math.sin(a)*rr_)}X.closePath();X.fillStyle=col;X.fill();X.restore()}
function tape(x,y,w,h,rot,k=1){if(k<=0)return;X.save();X.translate(x,y);X.rotate(rot);const s=lerp(1.18,1,eo(k));X.scale(s,s);X.globalAlpha*=cl(k*4);const r=R(Math.round(w+h*7+rot*100));
 X.beginPath();X.moveTo(-w/2,-h/2);X.lineTo(w/2,-h/2);for(let i=1;i<=6;i++)X.lineTo(w/2+(i%2?-10:0)*(.6+r()*.8),-h/2+h*i/6);X.lineTo(-w/2,h/2);for(let i=5;i>=0;i--)X.lineTo(-w/2+(i%2?10:0)*(.6+r()*.8),-h/2+h*i/6);X.closePath();
 const g=X.createLinearGradient(0,-h/2,0,h/2);g.addColorStop(0,'#bcc2c8');g.addColorStop(.35,'#eef0f2');g.addColorStop(.65,'#cfd4d9');g.addColorStop(1,'#9fa6ae');X.fillStyle=g;X.shadowColor='rgba(13,27,42,.3)';X.shadowBlur=10*SC;X.shadowOffsetY=6*SC;X.fill();X.shadowColor='transparent';
 X.clip();X.globalAlpha*=.25;X.strokeStyle='#7d858e';X.lineWidth=1;for(let j=-h/2+5;j<h/2;j+=6){X.beginPath();X.moveTo(-w/2,j);X.lineTo(w/2,j);X.stroke()}X.restore()}
function sticky(x,y,rot,k,sd){if(k<=0)return;const r=R(sd);X.save();X.translate(x,y);X.rotate(rot+(1-eo(k))*.8);const s=lerp(1.6,1,eo(k));X.scale(s,s);X.globalAlpha*=cl(k*4);X.shadowColor='rgba(13,27,42,.25)';X.shadowBlur=14*SC;X.shadowOffsetY=8*SC;X.fillStyle=['#ffe066','#ffd43b','#ffec99','#ffc9c9'][sd%4];X.fillRect(-80,-80,160,160);X.shadowColor='transparent';
 X.strokeStyle='rgba(13,27,42,.55)';X.lineWidth=4;X.lineCap='round';for(let i=0;i<3;i++){X.beginPath();X.moveTo(-58,-40+i*34);for(let j=1;j<=8;j++)X.lineTo(-58+j*14,-40+i*34+(r()-.5)*14);X.stroke()}X.restore()}
function magazine(x,y,s,n,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.shadowColor='rgba(13,27,42,.25)';X.shadowBlur=20*SC;X.shadowOffsetY=12*SC;rr(-s*.55,-s*1.7,s*1.1,s*3.4,s*.16);X.fillStyle='rgba(222,228,236,.9)';X.fill();X.shadowColor='transparent';X.lineWidth=5;X.strokeStyle='#3a414a';X.stroke();
 rr(-s*.62,s*1.5,s*1.24,s*.34,s*.1);X.fillStyle='#2b313a';X.fill();X.save();rr(-s*.55,-s*1.7,s*1.1,s*3.4,s*.16);X.clip();
 for(let i=0;i<n;i++){const by=s*1.4-i*s*.21-(o.slide&&i===n-1?o.slide*s*1.2:0);X.save();X.translate(0,by);sprite('patron',s*.92,{sh:.15});X.restore()}X.restore();
 X.fillStyle='#3a414a';for(let i=0;i<5;i++){X.fillRect(s*.36,-s*1.3+i*s*.6,s*.12,4)}X.restore()}
function persona2(x,y,s,lab,col){X.save();X.translate(x,y);circ(0,0,s);X.fillStyle=col;X.shadowColor='rgba(13,27,42,.2)';X.shadowBlur=14*SC;X.shadowOffsetY=6*SC;X.fill();X.shadowColor='transparent';X.save();circ(0,0,s);X.clip();X.fillStyle='rgba(255,255,255,.9)';circ(0,-s*.2,s*.36);X.fill();X.beginPath();X.ellipse(0,s*.75,s*.68,s*.55,0,0,TAU);X.fill();X.restore();txt(lab,0,s+40,'800 26px Inter',NAVY,{ls:2});X.restore()}
function siren(t,t0,x,y,k=1){if(t<t0)return;const on=Math.floor((t-t0)*8)%2;X.save();X.globalCompositeOperation='multiply';const g=X.createRadialGradient(x,y,0,x,y,380);g.addColorStop(0,on?`rgba(229,72,77,${.35*k})`:`rgba(47,111,237,${.35*k})`);g.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=g;circ(x,y,380);X.fill();X.restore()}
function gauge(cx,cy,r,v,o={}){const a0=PI*.75,a1=PI*2.25,av=lerp(a0,a1,cl(v/300));X.save();X.translate(cx,cy);X.lineCap='round';X.lineWidth=34;X.strokeStyle=LINE;X.beginPath();X.arc(0,0,r,a0,a1);X.stroke();
 X.strokeStyle='rgba(229,72,77,.85)';X.beginPath();X.arc(0,0,r,lerp(a0,a1,.8),a1);X.stroke();X.strokeStyle=GREEN;X.beginPath();X.arc(0,0,r,a0,Math.min(av,lerp(a0,a1,.8)));X.stroke();
 for(let i=0;i<=15;i++){const a=lerp(a0,a1,i/15),big=i%3===0;X.strokeStyle=NAVY;X.lineWidth=big?5:2.5;X.beginPath();X.moveTo(Math.cos(a)*(r-46),Math.sin(a)*(r-46));X.lineTo(Math.cos(a)*(r-(big?78:62)),Math.sin(a)*(r-(big?78:62)));X.stroke();if(big)txt(String(i*20),Math.cos(a)*(r-118),Math.sin(a)*(r-118)+12,'700 32px Inter',NAVY)}
 X.save();X.rotate(av);X.shadowColor='rgba(13,27,42,.3)';X.shadowBlur=10*SC;X.fillStyle=RED;X.beginPath();X.moveTo(-26,-9);X.lineTo(r-60,-2);X.lineTo(r-60,2);X.lineTo(-26,9);X.closePath();X.fill();X.restore();circ(0,0,26);X.fillStyle=NAVY;X.fill();
 txt(String(Math.round(v)),0,r*.55,'900 92px Inter',v>240?RED:NAVY,{ls:-2});txt('km/t',0,r*.55+44,'600 28px Inter',GREY);X.restore()}
function digitStrip(x,y,w,h,val,blur){X.save();rr(x-w/2,y-h/2,w,h,16);X.fillStyle=NAVY;X.fill();X.clip();const v=((val%10)+10)%10,i0=Math.floor(v),f=v-i0;X.font='900 120px Inter';X.textAlign='center';X.fillStyle='#fff';
 if(blur){X.globalAlpha=.75;X.filter=`blur(${2*SC}px)`}for(let k=-1;k<=1;k++){X.fillText(String((i0+k+10)%10),x,y+42+(k-f)*h)}X.filter='none';X.globalAlpha=1;
 const g=X.createLinearGradient(0,y-h/2,0,y+h/2);g.addColorStop(0,'rgba(0,0,0,.45)');g.addColorStop(.25,'rgba(0,0,0,0)');g.addColorStop(.75,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.45)');X.fillStyle=g;X.fillRect(x-w/2,y-h/2,w,h);X.restore()}
function boardingPass(x,y,k){if(k<=0)return;X.save();X.translate(x,y+120*(1-eo(k)));X.globalAlpha*=cl(k*3);X.rotate(-.06);X.shadowColor='rgba(13,27,42,.25)';X.shadowBlur=24*SC;X.shadowOffsetY=12*SC;rr(-300,-120,600,240,22);X.fillStyle='#fff';X.fill();X.shadowColor='transparent';
 X.fillStyle=NAVY;rr(-300,-120,600,64,[22,22,0,0]);X.fill();txt('BOARDING PASS · FIRST CLASS',-270,-78,'800 22px Inter','#fff',{al:'left',ls:3});
 txt('CPH',-200,30,'900 74px Inter',NAVY);txt('DXB',150,30,'900 74px Inter',NAVY);txt('✈',-25,22,'700 48px Inter',GREEN);
 txt('PASSAGER: JETSET',-270,92,'700 22px Inter',GREY,{al:'left',ls:2});txt('SÆDE 1A',270,92,'800 22px Inter',GREEN,{al:'right',ls:2});
 X.setLineDash([8,8]);X.strokeStyle=LINE;X.lineWidth=3;X.beginPath();X.moveTo(170,-56);X.lineTo(170,120);X.stroke();X.setLineDash([]);X.restore()}
function pedal(x,y,k){X.save();X.translate(x,y);X.rotate(-.35+.3*k);X.shadowColor='rgba(13,27,42,.25)';X.shadowBlur=14*SC;X.shadowOffsetY=8*SC;rr(-60,-120,120,240,22);X.fillStyle='#2b313a';X.fill();X.shadowColor='transparent';X.fillStyle='#4a525d';for(let i=0;i<6;i++)rr(-44,-98+i*36,88,16,8),X.fill();X.restore()}
// ---------- diasene ----------
function buildSlides(){SLIDES=[];const sh=(a,b)=>SHK.push([a,b]);
// 1 FORSIDE / hook ("Ung entreprenør og jeg sørger for, vi får mer'")
SLIDES.push({label:'01 — FORSIDE',lines:[0],draw(t){
 rr(64,476,84,84,22);X.fillStyle=GREEN;X.fill();txt('UE',106,532,'900 38px Inter','#fff');txt('Ung Entreprenør ApS',172,510,'800 38px Inter',NAVY,{al:'left'});txt('Gilli · Founder & CEO',172,550,'500 27px Inter',GREY,{al:'left'});
 const x0=120,x1=860,y0=1200,y1=660;X.strokeStyle=LINE;X.lineWidth=2;for(let i=0;i<=4;i++){const y=lerp(y0,y1,i/4);X.beginPath();X.moveTo(x0,y);X.lineTo(x1,y);X.stroke();txt(['0','1M','2M','3M','4M'][i],x0-18,y+9,'600 22px Inter','#a3abb8',{al:'right'})}
 ['Q1','Q2','Q3','Q4'].forEach((q,i)=>txt(q,lerp(x0+90,x1-90,i/3),y0+42,'600 22px Inter','#a3abb8'));
 const P=[[120,1180],[250,1160],[380,1130],[510,1100],[640,1050],[760,980],[820,900]],u=lin(t,-1.6,2.4),k=lin(t,2.51,2.78);
 if(u>0){const pts=P.slice();if(k>0){pts.push([lerp(820,880,eo(k)),lerp(900,560,eo(k))])}
  const n=(pts.length-1)*(k>0?1:u*(P.length-1)/(pts.length-1)),cnt=Math.floor(n),fr=n-cnt;const vis=pts.slice(0,cnt+1);if(cnt<pts.length-1)vis.push([lerp(pts[cnt][0],pts[cnt+1][0],fr),lerp(pts[cnt][1],pts[cnt+1][1],fr)]);
  X.save();X.beginPath();X.moveTo(vis[0][0],y0);vis.forEach(p=>X.lineTo(p[0],p[1]));X.lineTo(vis[vis.length-1][0],y0);X.closePath();const g=X.createLinearGradient(0,y1,0,y0);g.addColorStop(0,'rgba(18,183,106,.35)');g.addColorStop(1,'rgba(18,183,106,0)');X.fillStyle=g;X.fill();
  X.beginPath();vis.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.strokeStyle=GREEN;X.lineWidth=9;X.lineCap='round';X.lineJoin='round';X.stroke();const e=vis[vis.length-1];circ(e[0],e[1],12);X.fillStyle='#fff';X.fill();X.lineWidth=6;X.stroke();X.restore();
  if(k>0){const e2=pts[pts.length-1];X.save();X.translate(e2[0],e2[1]);X.rotate(Math.atan2(-340,60)+PI/2);X.fillStyle=GREEN;X.beginPath();X.moveTo(0,-34);X.lineTo(26,10);X.lineTo(-26,10);X.closePath();X.fill();X.restore()}}
 const pb=pop(t,2.55);if(pb>0)pill('+1000%',690,640,{sc:pb,fs:40,bg:GREEN});
 moneyRain(t,2.51,3.3,9,11);if(t>2.51){const q=pop(t,2.51,.3);spr('n1000',330,930,470*q,-.18+.6*(1-q),{sh:.35})}}});
sh(2.51,8);
// 2 REGNSKAB ("De panser laver rav i mit regnskab" / "Så jeg laver rav i deres hoved")
SLIDES.push({label:'02 — REGNSKAB',lines:[1,2],draw(t){
 const rows=[['Omsætning','1.250.000'],['Udgifter','−85.000'],['Skat','0'],['Resultat','1.165.000']];txt('POST',64,498,'700 22px Inter','#a3abb8',{al:'left',ls:3});txt('BELØB (KR)',876,498,'700 22px Inter','#a3abb8',{al:'right',ls:3});
 const sc=lin(t,4.9,5.5),mess=t>5.5;rows.forEach(([a,b],i)=>{const y=566+i*70,r=R(Math.floor(t*30)*31+i);X.fillStyle=LINE;X.fillRect(64,y-46,812,2);let v=b;if(sc>0&&sc<1)v=b.replace(/[0-9]/g,()=>String(Math.floor(r()*10)));
  X.save();if(t>4.9){X.translate(470,y-16);X.rotate((i%2?1:-1)*.03*eo(sc));X.translate(-470,-(y-16))}txt(a,64,y,`${i===3?800:600} 34px Inter`,NAVY,{al:'left'});txt(mess?['???','−??.???','?','!?!'][i]:v,876,y,`${i===3?800:600} 34px Inter`,mess?RED:(i===3?GREEN:NAVY),{al:'right'});X.restore()});
 stamp('REVISION',540,660,-.16,t,5.53,{fs:66});
 // betjent med blink
 const ui=lin(t,3.95,4.28);if(ui>0){siren(t,4.0,250,870,.9);const wob=t>7.5?Math.sin((t-7.5)*30)*.12*Math.exp(-(t-7.5)*4):0;spr('betjent',lerp(-260,255,eo(ui)),1060,320,wob,{sh:.35})}
 spr('lommeregner',725,1105,270,.12,{sh:.35});
 const su=lin(t,6.86,7.25);if(su>0){const pts=[],r=R(17);let a=0;for(let i=0;i<=90;i++){a+=.55+r()*.9;const rad=40+r()*80;pts.push([255+Math.cos(a)*rad*1.25,790+Math.sin(a)*rad*.6])}marker(pts,su,6,RED)}
 const qq=pop(t,7.5,.22);if(qq>0)txt('?!',255,700+20*(1-qq),`900 ${Math.round(110*qq)}px Inter`,RED)}});
sh(4.0,5);sh(5.53,10);sh(7.5,6);
// 3 DIG vs DEM ("Du laver penge, de laver penge")
SLIDES.push({label:'03 — OMSÆTNING',lines:[3],draw(t){
 pill('DIG',250,520,{bg:NAVY,fs:30});pill('DEM',690,520,{bg:'#c9ced6',fg:NAVY,fs:30});
 const pile=(cx,t0,k,sd)=>{X.save();X.setLineDash([10,10]);X.strokeStyle='#c9ced6';X.lineWidth=3;X.beginPath();X.ellipse(cx,1150,170,38,0,0,TAU);X.stroke();X.restore();const r=R(sd);
  for(let i=0;i<9;i++){const tl=t0+i*.045,dx=(r()-.5)*26,rot=(r()-.5)*.14;if(t<tl-.3)continue;const q=eo(lin(t,tl-.3,tl));X.save();X.translate(cx+dx,lerp(560,1135-i*20,q));X.rotate(rot+(1-q)*.8);X.scale(1,lerp(1,.42,q));sprite(k,330,{sh:.3});X.restore()}
  const cnt=Math.round(lerp(0,1000000,eo(lin(t,t0,t0+.6))));txt(cnt.toLocaleString('da-DK')+' kr',cx,1245,'800 36px Inter',t>t0?NAVY:'#c9ced6')};
 pile(250,8.88,'n1000',3);pile(690,9.88,'n500',5);
 const q=pop(t,9.88);if(q>0)txt('=',470,1000,`900 ${Math.round(170*q)}px Inter`,GREEN);
 moneyRain(t,8.88,10.1,14,21)}});
sh(8.88,6);sh(9.88,8);
// 4 VÆKST ("Dine 100.000 er ikk' noget" ×3)
SLIDES.push({label:'04 — VÆKST',lines:[4,5,6],draw(t){
 const x0=100,x1=860,y0=1190,top=600,rs=lerp(1,.3,eio(lin(t,15.6,15.82)));X.strokeStyle=LINE;X.lineWidth=2;for(let i=0;i<=3;i++){const y=lerp(y0,top+60,i/3);X.beginPath();X.moveTo(x0,y);X.lineTo(x1,y);X.stroke()}
 const lab=rs<.99?['0','300K','600K','1M']:['0','100K','200K','300K'];lab.forEach((s,i)=>txt(s,x0-14,lerp(y0,top+60,i/3)+8,'600 22px Inter','#a3abb8',{al:'right'}));
 if(rs<.99){X.save();X.setLineDash([14,10]);X.strokeStyle=RED;X.lineWidth=3;X.beginPath();X.moveTo(x0,top+60);X.lineTo(x1,top+60);X.stroke();X.restore();pill('MÅL: 1.000.000',700,top+20,{bg:RED,fs:24,sc:pop(t,15.62)})}
 [[10.51,11.53,100],[12.25,13.51,200],[14.23,15.49,300]].forEach(([tg,tn,v],i)=>{const cx=250+i*240,hmax=530*v/300*rs,g=t<tg?0:eb(lin(t,tg,tg+.38),1.4),h=hmax*g,dead=t>=tn;
  if(h>0){const gr=X.createLinearGradient(0,y0-h,0,y0);gr.addColorStop(0,dead?'#c9ced6':'#2fd08a');gr.addColorStop(1,dead?'#b3bac6':GREEN);X.fillStyle=gr;rr(cx-85,y0-h,170,h,[14,14,0,0]);X.fill();
   txt(v+'.000',cx,y0-h-22,'800 34px Inter',dead?GREY:NAVY)}
  txt(['DINE','200K','300K'][i],cx,y0+44,'700 22px Inter','#a3abb8',{ls:2});
  stamp("IKK' NOGET",cx,y0-hmax*.5,-.22+i*.05,t,tn,{fs:40});if(t>=tn&&t<tn+.06)0;
  if(t>=tn)coinBurst(t,tn,cx,y0-hmax*.5,7,40+i,{w:64})})}});
sh(11.53,9);sh(13.51,10);sh(15.49,12);
// 5 GADEDRØM ("De gaffataper din gadedrøm" / "Til du' efterladt i dit rod")
SLIDES.push({label:'05 — RISIKO',lines:[7,8],draw(t){
 const fall=ei(lin(t,18.59,19.1));X.save();X.translate(470,760);X.rotate(.28*fall);X.translate(-470,-760+fall*330);
 cloud(470,760,620,420);cloud(240,1000,90,60,'#eaf2ff');cloud(180,1070,54,36,'#eaf2ff');
 X.fillStyle=NAVY;[[330,60,110],[380,44,150],[426,52,95],[478,40,190],[520,58,130],[578,46,105]].forEach(([x,w,h])=>{X.fillRect(x,890-h,w,h)});X.fillStyle='#ffd256';for(let i=0;i<14;i++){const r=R(i*7);X.fillRect(336+r()*270,890-r()*120,8,10)}
 star5(470,680,46,GOLD);
 [[16.49,-.32,0],[16.72,.3,0],[16.95,-.06,-40],[17.18,.12,50]].forEach(([tt,rot,dy],i)=>tape(470,800+dy,640,70,rot,lin(t,tt,tt+.12)));
 const gp=pop(t,17.51);if(gp>0)pill('GADEDRØM',470,1010,{bg:NAVY,fs:30,sc:gp,rot:-.04});X.restore();
 const gr=lin(t,16.3,16.75);if(gr>0){const gx=lerp(1120,760,eo(gr));spr('gaffa',gx,1180,250,-(1120-gx)/125,{sh:.35})}
 for(let i=0;i<6;i++){const r=R(90+i);sticky(140+r()*660,560+r()*620,(r()-.5)*.6,lin(t,19.52+i*.045,19.52+i*.045+.18),i)}}});
sh(16.49,5);sh(16.72,5);sh(16.95,5);sh(17.18,5);sh(19.1,8);sh(19.52,10);
// 6 FORMEL ("For de penge gør en klog mand dum" / "Og en gøb gør en dum mand rig")
SLIDES.push({label:'06 — FORRETNINGSMODEL',lines:[9,10],draw(t){
 txt('FORMEL 1',64,560,'700 22px Inter','#a3abb8',{al:'left',ls:3});txt('FORMEL 2',64,940,'700 22px Inter','#a3abb8',{al:'left',ls:3});X.fillStyle=LINE;X.fillRect(64,900,812,2);
 const op=(s,x,y,t0)=>{const q=pop(t,t0);if(q>0)txt(s,x,y,`900 ${Math.round(80*q)}px Inter`,'#a3abb8')};
 let q=pop(t,20.53);if(q>0)spr('n500',150,720,220*q,-.12,{sh:.3});op('+',290,750,20.53);
 q=pop(t,21.0);if(q>0){bulbLit(440,730,150*q,1);pill('KLOG',440,850,{bg:GREEN,fs:24,sc:q})}
 op('=',590,750,21.54);const q3=pop(t,21.54,.22);if(q3>0){spr('paere',760,715,118*q3,-.08,{sh:.3});pill('DUM',760,850,{bg:RED,fs:24,sc:q3})}shards(t,21.54,760,660,18,5)
 q=pop(t,22.52);if(q>0)spr('pistol',170,1110,240*q,-.06,{sh:.35});op('+',320,1135,22.52);
 q=pop(t,23.04);if(q>0){spr('paere',440,1100,80*q,.1,{sh:.3});pill('DUM',440,1215,{bg:RED,fs:22,sc:q})}op('=',590,1135,23.3);
 q=pop(t,23.54,.3);if(q>0){spr('bundt',760,1100,250*q,-.08,{sh:.35});pill('RIG',760,1215,{bg:GREEN,fs:24,sc:q})}coinBurst(t,23.54,760,1080,12,61,{w:70})}});
sh(21.54,12);sh(22.52,5);sh(23.54,10);
// 7 VISION ("De har drøm' om at leve" / "De vil hyg' sig i år, la'")
SLIDES.push({label:'07 — VISION',lines:[11,12],draw(t){
 const y=1060,xs=[160,470,780];X.strokeStyle=LINE;X.lineWidth=10;X.lineCap='round';X.beginPath();X.moveTo(100,y);X.lineTo(840,y);X.stroke();
 const fill=t<24.5?0:t<25.04?lerp(0,.0,1):t<25.54?lerp(0,.5,eo(lin(t,25.04,25.3))):lerp(.5,1,eo(lin(t,25.54,25.8)));X.strokeStyle=GREEN;X.beginPath();X.moveTo(160,y);X.lineTo(lerp(160,780,fill),y);if(fill>0)X.stroke();
 [[24.5,'DRØM'],[25.04,'LEVE'],[25.54,'HYGGE']].forEach(([t0,s],i)=>{const q=pop(t,t0),x=xs[i];circ(x,y,22);X.fillStyle=q>0?GREEN:'#fff';X.fill();X.lineWidth=5;X.strokeStyle=q>0?GREEN:'#c9ced6';X.stroke();
  if(q>0){X.save();X.translate(x,y-150);X.scale(q,q);if(i===0)cloud(0,0,170,110,'#eaf2ff');if(i===1){const g=X.createRadialGradient(0,0,0,0,0,90);g.addColorStop(0,'rgba(255,210,86,.9)');g.addColorStop(1,'rgba(255,210,86,0)');X.fillStyle=g;circ(0,0,90);X.fill();circ(0,0,44);X.fillStyle=GOLD;X.fill()}
   if(i===2){sprite('champagne',70,{sh:.3});const r=R(5);for(let k=0;k<10;k++){const ph=r(),yy=-((t*.9+ph)%1)*140;circ((r()-.5)*40,yy-30,3+r()*4);X.fillStyle='rgba(244,180,0,.6)';X.fill()}}X.restore();txt(s,x,y+66,'800 28px Inter',NAVY,{ls:2})}});
 const q=pop(t,26.08,.26);if(q>0){X.save();X.translate(470,720);X.scale(q,q);txt('I ÅR',0,-120,'800 34px Inter',GREEN,{ls:6});txt('2026',0,60,'900 210px Inter',NAVY,{ls:-6});X.restore()}}});
sh(26.08,9);
// 8 RISIKOANALYSE ("(La') os håb' han kan undvære ni" ×3)
SLIDES.push({label:'08 — RISIKOANALYSE',lines:[13,14,15],draw(t){
 const bn=[27.5,29.52,30.94].reduce((a,tn)=>a+(t>=tn&&t<tn+.4?Math.sin(lin(t,tn,tn+.4)*PI)*.1:0),0);X.save();X.translate(240,960);X.scale(1+bn,1+bn);
 X.font='900 560px Inter';X.textAlign='center';X.lineWidth=10;X.strokeStyle=NAVY;X.fillStyle='rgba(13,27,42,.06)';X.fillText('9',0,190);X.strokeText('9',0,190);X.restore();
 [[27.04,27.5],[29.06,29.52],[30.78,30.94]].forEach(([tu,tn])=>{const u=lin(t,tu,tu+.25),a=t<tn?1:1-lin(t,tn,tn+.15);if(u>0&&a>0)marker([[90,1160],[400,720]],u,14,RED,a)});
 txt('KAN HAN UNDVÆRE 9?',660,560,'800 30px Inter',NAVY,{ls:1});
 [[26.38,27.5],[28.27,29.52],[30.27,30.94]].forEach(([ta,tn],i)=>{const y=680+i*150,a=ap(t,ta,.15);if(a<=0)return;X.save();X.globalAlpha*=a;X.translate(30*(1-eo(a)),0);
  rr(470,y-50,380,100,20);X.fillStyle='#fff';X.shadowColor='rgba(13,27,42,.12)';X.shadowBlur=14*SC;X.shadowOffsetY=6*SC;X.fill();X.shadowColor='transparent';txt('Scenarie '+(i+1),500,y+11,'700 30px Inter',NAVY,{al:'left'});
  const q=pop(t,tn,.2);if(q>0)pill('NEJ',780,y,{bg:RED,fs:26,sc:q});else{rr(740,y-24,80,48,24);X.strokeStyle='#c9ced6';X.lineWidth=3;X.stroke()}X.restore()});
 [27.5,29.52,30.94].forEach((tn,i)=>{if(t<tn-.25)return;const q=eo(lin(t,tn-.25,tn));X.save();X.translate(150+i*150,lerp(520,1215,q));X.rotate((1-q)*2+(i-1)*.08);sprite('patron',190,{sh:.35,lift:1-q});X.restore()})}});
sh(27.5,6);sh(29.52,6);sh(30.94,8);
// 9 LAGER ("For det sus for dem" / "Til at fylde-fylde magasin" / "Bare i håb om at undvære krig, åhh")
SLIDES.push({label:'09 — LAGER',lines:[16,17,18],draw(t){
 const sw=lin(t,32.46,32.9);if(sw>0&&sw<1){X.save();X.strokeStyle='rgba(13,27,42,.5)';X.lineCap='round';const r=R(4);for(let i=0;i<9;i++){const y=520+r()*420,l=200+r()*300,x=lerp(-400,1300,sw)+r()*200;X.lineWidth=3+r()*5;X.beginPath();X.moveTo(x,y);X.lineTo(x-l,y);X.stroke()}X.restore()}
 const sq=pop(t,32.46);if(sq>0)pill('SUS',760,540,{bg:NAVY,fs:30,sc:sq,rot:.05});
 const n=t<33.24?2:t<33.5?Math.round(lerp(2,7,lin(t,33.24,33.4))):t<33.8?Math.round(lerp(7,11,lin(t,33.5,33.66))):Math.round(lerp(11,14,lin(t,33.8,33.92)));
 magazine(330,830,150,n,.1);const lq=pop(t,33.8);if(lq>0)pill('LAGER 100%',650,760,{bg:GREEN,fs:30,sc:lq});
 if(t>=33.24&&t<33.8){const s2=t<33.5?'FYLDT 40%':'FYLDT 80%',q=pop(t,t<33.5?33.24:33.5);pill(s2,650,760,{bg:NAVY,fs:28,sc:q})}
 const y=1170;txt('RISIKO FOR KRIG',64,y-40,'700 22px Inter','#a3abb8',{al:'left',ls:3});rr(64,y-18,812,40,20);X.fillStyle=LINE;X.fill();const kv=lerp(.18,.35,lin(t,34.3,35.3))+(t>35.53?.65*eb(lin(t,35.53,35.8)):0);
 rr(64,y-18,812*cl(kv),40,20);X.fillStyle=kv>.6?RED:'#f59f00';X.fill();
 if(t>35.53){siren(t,35.53,880,460,1);stamp('KRIG',650,980,-.14,t,35.53,{fs:76})}}});
sh(33.8,7);sh(35.53,12);
// 10 EXIT: JETSET ("Du vil flyve, du vil hyg', du vil jetset")
SLIDES.push({label:'10 — EXIT-STRATEGI',lines:[19],draw(t){
 X.save();rr(40,470,860,800,28);const g=X.createLinearGradient(0,470,0,1270);g.addColorStop(0,'#bcdcff');g.addColorStop(1,'#f4f9ff');X.fillStyle=g;X.fill();X.clip();
 const r=R(9);for(let i=0;i<6;i++){const x=((r()*1100+(t-36)*(40+r()*50))%1200)-130,y=520+r()*620;cloud(x,y,180+r()*120,90+r()*40,'rgba(255,255,255,.95)',false)}
 const f=lin(t,36.3,37.7);if(f>0&&f<1){const e=eio(f),x=lerp(-260,1220,e),y=lerp(1150,560,e);X.save();X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=10;X.lineCap='round';X.beginPath();X.moveTo(lerp(-260,1220,Math.max(0,e-.35)),lerp(1150,560,Math.max(0,e-.35)));X.lineTo(x-120,y+50);X.stroke();X.restore();spr('jet',x,y,420,-.36,{sh:.18})}
 X.restore();
 const q=pop(t,37.02);if(q>0){spr('champagne',190,1040,120*q,-.1,{sh:.3});const r2=R(3);for(let k=0;k<14;k++){const ph=r2(),yy=-((t*.9+ph)%1)*220;circ(190+(r2()-.5)*60,980+yy,3+r2()*5);X.fillStyle='rgba(244,180,0,.55)';X.fill()}}
 boardingPass(560,1110,lin(t,37.52,37.8))}});
sh(37.52,6);
// 11 TRUSLER ("De vil røve, de vil pløk' på din X6" / "De vil rul' op på siden af den bums")
SLIDES.push({label:'11 — TRUSLER',lines:[20,21],draw(t){
 X.fillStyle=LINE;X.fillRect(64,990,812,3);
 const c2=lin(t,40.6,41.05);if(c2>0)spr('x6side',lerp(-500,430,eo(c2)),745,520,0,{sh:.2,dark:.55});
 const H1=[[320,820,39.02],[470,800,39.14],[610,828,39.26]];spr('x6side',470,850,620,0,{sh:.4});H1.forEach(([x,y,th],i)=>hole(x,y,13,lin(t,th,th+.08),i+3));
 const pa=pop(t,38.55,.25),pg=1-lin(t,40.3,40.6);if(pa>0&&pg>0){X.save();X.globalAlpha*=pg;[[105,1090,1],[835,1090,-1]].forEach(([x,y,d],i)=>{X.save();X.translate(x,y+200*(1-pa));persona(96,{mask:true,gun:d,aim:-.4});X.restore();
  [39.02,39.14,39.26].forEach(th=>{const k=1-lin(t,th,th+.11);if(t>=th&&k>0){const [gx,gy]=gunTip(x,y,96,d,-.4);flash(gx,gy,d>0?-.4:PI+.4,40,k)}})});X.restore()}
 const lq=lin(t,39.61,39.85);if(lq>0){marker([[650,770],[740,600]],lq,4,NAVY);if(lq>=1)pill('BMW X6',740,570,{bg:NAVY,fs:26,sc:pop(t,39.85)})}
 const aq=lin(t,41.49,41.7);if(aq>0){const P=arrowPts(230,1160,400,930,.3);marker(P,aq,9,RED);arrowHead(P,aq,9,RED);if(aq>=1)pill('BUMS',230,1200,{bg:RED,fs:28,sc:pop(t,41.68)})}}});
sh(38.55,4);sh(39.02,7);sh(39.14,5);sh(39.26,5);sh(41.05,6);
// 12 LIKVIDITET ("Og bar' tøm' magasin til den" / "Gøb den bli'r gemt væk")
SLIDES.push({label:'12 — LIKVIDITET',lines:[22,23],draw(t){
 const back=eio(lin(t,42.9,43.15));X.save();X.globalAlpha*=1-.75*back;X.translate(470,880);X.scale(1-.25*back,1-.25*back);X.translate(-470,-880);
 spr('x6front',470,880,540,0,{sh:.4});const HS=[[380,780],[560,760],[470,840],[330,900],[610,900],[440,720],[520,960],[400,980]];
 HS.forEach(([x,y],i)=>{const th=42.01+i*.07;tracer(-40,1240,x,y,lin(t,th-.06,th+.02));hole(x,y,8,lin(t,th,th+.06),i+11)});X.restore();
 HS.forEach((_,i)=>{const th=42.01+i*.07,k=1-lin(t,th,th+.06);if(t>=th&&k>0)flash(30,1230,-.5,44,k)});
 const left=t<42.01?15:Math.max(0,15-Math.floor((t-42.01)/.04));X.save();rr(640,500,236,96,20);X.fillStyle=left===0?RED:NAVY;X.fill();txt('MAGASIN',758,535,'700 20px Inter','rgba(255,255,255,.75)',{ls:3});txt(left+' / 15',758,580,'900 40px Inter','#fff');X.restore();
 if(t>42.25){const q=lin(t,42.25,42.9);X.save();X.translate(lerp(150,110,q),lerp(620,1500,ei(q)));X.rotate(q*2.2);magazine(0,0,70,0);X.restore()}
 const gq=pop(t,43.01);const down=eio(lin(t,43.51,43.75));if(gq>0)spr('pistol',470,lerp(840,1080,down),470*gq*lerp(1,.7,down),-.08,{sh:.4});
 const tq=lin(t,43.35,43.6);if(tq>0)spr('taske',470,lerp(1700,1110,eo(tq)),440,0,{sh:.45});
 stamp('GEMT VÆK',470,1100,-.12,t,43.79,{fs:54})}});
sh(42.01,10);sh(43.01,5);sh(43.6,6);sh(43.79,8);
// 13 6 CIFRE ("De-de-de satser alt for 6 cifre" / "Vi skriver dyber' end rim")
SLIDES.push({label:'13 — MÅL',lines:[24,25],draw(t){
 const mv=eio(lin(t,46.1,46.5));X.save();X.translate(470,lerp(700,520,mv));X.scale(lerp(1,.62,mv),lerp(1,.62,mv));
 for(let i=0;i<6;i++){const x=(i-2.5)*136+(i>2?14:-14),tl=45.29+i*.044,spin=t>44.51&&t<tl,val=t<44.51?0:t<tl?(t-44.51)*24+i*3.3:9+0*(1-eb(lin(t,tl,tl+.2)));digitStrip(x,0,120,170,t>=tl?9+(1-eb(lin(t,tl,tl+.25),1.2))*-1:val,spin)}
 txt('.',0,60,'900 90px Inter',NAVY);txt('KR',0,150,'800 34px Inter',GREY,{ls:6});X.restore();
 const sq=pop(t,44.51);if(sq>0&&mv<1)pill('SATSER ALT',300,960,{bg:NAVY,fs:28,sc:sq*(1-mv)});const cq=pop(t,45.51);if(cq>0&&mv<1)pill('6 CIFRE',640,960,{bg:GREEN,fs:28,sc:cq*(1-mv)});
 if(mv>0){const y=700;X.save();X.globalAlpha*=mv;const g=X.createLinearGradient(0,y,0,1270);g.addColorStop(0,'#d6ecff');g.addColorStop(1,'#2b5fae');X.fillStyle=g;rr(64,y,812,570,[0,0,22,22]);X.fill();
  X.strokeStyle='#fff';X.lineWidth=4;X.beginPath();for(let x=64;x<=876;x+=8)X.lineTo(x,y+Math.sin(x*.05+t*6)*5);X.stroke();
  const d1=110*eo(lin(t,46.4,46.7)),d2=500*eb(lin(t,46.89,47.25),1.2);rr(220,y,150,d1,[0,0,14,14]);X.fillStyle='rgba(255,255,255,.85)';X.fill();
  rr(560,y,150,d2,[0,0,14,14]);X.fillStyle=NAVY;X.fill();
  txt('VI',635,y+d2+50,'900 40px Inter','#fff');if(d2>40)txt('−'+Math.round(d2/2.5)+' m',635,y+40,'800 28px Inter','#fff');
  const rq=pop(t,47.47);if(rq>0)pill('RIM',295,y+d1+56,{bg:RED,fs:28,sc:rq});X.restore()}}});
sh(45.51,10);sh(46.89,6);sh(47.47,6);
// 14 TEMPO ("De har foden nede på den speeder")
SLIDES.push({label:'14 — TEMPO',lines:[26],draw(t){
 let v=40+110*eo(lin(t,48.54,49.25));if(t>=49.41)v=150+150*eb(lin(t,49.41,49.62),1.3)+(t>49.62?Math.sin(t*60)*3:0);gauge(470,880,330,Math.min(v,306));
 pedal(760,1170,lin(t,48.54,48.7));const q=pop(t,49.41);if(q>0)pill('FULD GAS',300,1180,{bg:RED,fs:32,sc:q,rot:-.05})}});
sh(48.54,4);sh(49.41,14);
// 15 NÆSTE SKRIDT ("Min partner pakker problem" ×3) + CTA
SLIDES.push({label:'15 — NÆSTE SKRIDT',lines:[27,28,29],draw(t){
 const pq=pop(t,50.52);if(pq>0){X.save();X.globalAlpha*=cl(pq);persona2(150,515,52,'GILLI',NAVY);X.strokeStyle='#c9ced6';X.lineWidth=4;X.setLineDash([8,8]);X.beginPath();X.moveTo(215,515);X.lineTo(305,515);X.stroke();X.setLineDash([]);persona2(370,515,52,'PARTNER',GREEN);X.restore()}
 const IT=[[50.92,'bundt',220],[52.95,'gaffa',170],[54.96,'pistol',230]];IT.forEach(([tp,k,w],i)=>{const u=lin(t,tp-.3,tp+.12);if(u<=0||u>=1)return;X.save();X.translate(lerp(780,650,u),lerp(380,820,ei(u)));X.rotate(u*2.2);X.scale(lerp(1,.55,u),lerp(1,.55,u));sprite(k,w,{sh:.3,lift:1-u});X.restore()});
 const PR=[51.29,53.34,55.34];let sq=0;PR.forEach(tp=>{if(t>=tp&&t<tp+.35)sq=Math.sin(lin(t,tp,tp+.35)*PI)});spr('taske',650,820,380,0,{sh:.45,sc:1+.06*sq});
 const n=PR.filter(tp=>t>=tp).length;if(n>0){const sw=Math.sin((t-PR[n-1])*12)*.4*Math.exp(-(t-PR[n-1])*4);X.save();X.translate(560,700);X.rotate(.25+sw);X.strokeStyle='#3a414a';X.lineWidth=3;X.beginPath();X.moveTo(0,0);X.lineTo(0,60);X.stroke();X.translate(0,60);rr(-70,0,140,58,10);X.fillStyle=RED;X.fill();txt('PROBLEM',0,38,'900 22px Inter','#fff',{ls:1});X.restore();}
 txt('NÆSTE SKRIDT',64,960,'700 22px Inter','#a3abb8',{al:'left',ls:3});
 const CTA=[['♥','LIKE','hvis den ramte'],['+','FØLG','for mere'],['✎','SKRIV','hvad du synes · og ønsk det næste nummer']];
 CTA.forEach(([ic,a,b],i)=>{const ta=50.7+i*.25,u=ap(t,ta,.16);if(u<=0)return;const y=1030+i*84;X.save();X.globalAlpha*=u;X.translate(40*(1-eo(u)),0);
  rr(64,y-36,812,72,18);X.fillStyle='#fff';X.shadowColor='rgba(13,27,42,.1)';X.shadowBlur=12*SC;X.shadowOffsetY=5*SC;X.fill();X.shadowColor='transparent';
  check(108,y,22,lin(t,PR[i],PR[i]+.2));X.save();X.translate(160,y);circ(0,0,20);X.fillStyle=i===0?RED:i===1?GREEN:BLUE;X.fill();
  if(i===0){X.fillStyle='#fff';X.beginPath();X.moveTo(0,8);X.bezierCurveTo(-16,-2,-10,-14,0,-6);X.bezierCurveTo(10,-14,16,-2,0,8);X.fill()}
  if(i===1){X.fillStyle='#fff';X.fillRect(-9,-2.5,18,5);X.fillRect(-2.5,-9,5,18)}
  if(i===2){X.fillStyle='#fff';rr(-11,-8,22,14,4);X.fill();X.beginPath();X.moveTo(-4,6);X.lineTo(-8,11);X.lineTo(2,6);X.fill()}X.restore();
  txt(a,196,y+12,'900 32px Inter',NAVY,{al:'left',ls:1});txt(b,196+tw(a,'900 32px Inter',1)+16,y+11,'500 26px Inter',GREY,{al:'left'});X.restore()})}});
sh(51.29,8);sh(53.34,8);sh(55.34,8);
}
