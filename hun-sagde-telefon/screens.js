// HUN SAGDE · TELEFONEN — skærmene (én pr. linje), kamera, glas, overgange, lys og SHAKES.
// Alt i skærmkoordinater (0..SW, 0..SH). T = videotid. Loop: slutningen spoler chatten tilbage til frame 0.
const ROT=T=>.022*Math.sin(TAU*3*T/TOTAL)+.007*Math.sin(TAU*8*T/TOTAL+1)+.005*Math.sin(TAU*29*T/TOTAL+2);
// håndholdt: telefonen ånder lidt (hele perioder over TOTAL, så loopet passer)
const HAND=T=>[7*Math.sin(TAU*23*T/TOTAL)+3*Math.sin(TAU*41*T/TOTAL+1),5*Math.sin(TAU*17*T/TOTAL+1)+2.5*Math.sin(TAU*37*T/TOTAL)];
// ---------- kamera: [t, ux, uy (skærmpunkt i fokus), zoom, sy (hvor punktet står i billedet)] ----------
const WIDE=[320,695,1,1345];
const CK=[[0,...WIDE],[.9,...WIDE],[2.1,320,860,1.3,1300],[5.2,320,860,1.3,1300],[5.9,320,800,1.2,1300],[7.3,320,800,1.2,1300],[8.35,330,900,1.36,1300],
 [8.85,320,700,1.16,1300],[9.5,320,640,1.32,1240],[10.2,320,640,1.32,1240],[10.55,320,700,1.12,1300],[11.1,420,620,1.36,1200],[11.7,420,620,1.36,1200],[12.4,320,660,1.12,1300],
 [13.3,320,700,1.12,1300],[14.0,320,760,1.3,1280],[15.2,320,760,1.3,1280],[15.75,320,860,1.2,1320],[17.2,330,900,1.34,1280],[17.9,330,900,1.4,1280],
 [18.35,...WIDE],[19.9,...WIDE],[20.45,320,700,1.25,1280],[23.7,320,700,1.18,1290],[24.5,320,695,1.04,1345],[25.5,320,695,1.04,1345],[27.9,320,700,1.18,1310],
 [28.7,320,640,1.28,1250],[31.1,320,660,1.32,1250],[31.75,320,700,1.12,1290],[34.9,320,640,1.22,1260],[35.45,320,600,1.3,1220],[38.25,320,600,1.3,1220],
 [38.8,320,760,1.26,1280],[40.0,320,760,1.26,1280],[40.6,320,660,1.12,1290],[41.7,320,660,1.12,1290],[42.2,320,700,1.2,1300],[47.7,320,720,1.24,1300],
 [48.35,320,700,1.12,1290],[50.2,320,700,1.12,1290],[50.75,320,700,1.28,1270],[51.5,320,700,1.28,1270],[52.2,320,860,1.22,1330],[54.0,320,860,1.22,1330],[54.8,...WIDE],[55.1,...WIDE]];
function camAt(T){let i=0;while(i<CK.length-2&&T>=CK[i+1][0])i++;const a=CK[i],b=CK[i+1],k=eio(lin(T,a[0],b[0]));
 const ux=lerp(a[1],b[1],k),uy=lerp(a[2],b[2],k),z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k)),sy=lerp(a[4],b[4],k);return{wx:PX+(ux-320)*PS,wy:PY+(uy-695)*PS,z,sy}}
// ---------- lysstyrke (skærmen dør, dæmpes, tænder) og lysfarve ----------
function bright(T){if(T>=24.33&&T<24.5)return .15;
 if(T>=25.43&&T<28.34){if(T<25.62)return 1-lin(T,25.43,25.62);const bl=[26.4,27.15].reduce((a,t0)=>Math.max(a,(T>=t0&&T<t0+.55)?.18*(1-lin(T,t0+.35,t0+.55)):0),0);return T>=28.3?.5:bl}
 if(T>=28.34&&T<28.7)return .5+.5*lin(T,28.55,28.7);
 if(T>=40.43&&T<41.78)return 1-.96*eo(lin(T,40.43,40.98));if(T>=41.78&&T<42.1)return .04+.96*lin(T,41.78,42.05);return 1}
const GLOWC=[[0,'#8f9dff'],[8.58,'#ff6f93'],[10.3,'#ffb36b'],[15.4,'#8f9dff'],[18.16,'#a77bff'],[20.05,'#6fb8ff'],[24.33,'#c27bff'],[28.27,'#ffd36b'],[31.42,'#ff9a50'],[35.13,'#8f9dff'],[38.49,'#9fb0ff'],[41.78,'#ff7fa6'],[48.05,'#ffa86b'],[51.62,'#8f9dff']];
const glowCol=T=>{let c=GLOWC[0][1];for(const [t,cc] of GLOWC)if(T>=t)c=cc;return c};
// ---------- chat ----------
const CHAT=[{id:'h1',t:-9,side:1,text:'Vi ses i weekenden?'},{id:'h2',t:-9,side:0,text:'Måske'},{id:'h3',t:-9,side:1,text:'Jeg savner dig'},
 {id:'ty1',t:-9,side:0,kind:'typing',until:1.16},{id:'q',t:1.16,side:0,text:'Er du min mand?'},{id:'ty2',t:2.05,side:0,kind:'typing',until:2.98},{id:'ov',t:2.98,side:0,text:'Det er ovre.'},
 {id:'m1',t:6.66,side:1,text:'hvad mener du??'},{id:'m2',t:7.42,side:1,text:'ring til mig'},{id:'m3',t:7.61,side:1,text:'svar nu'},{id:'m4',t:7.85,side:1,text:'?????',big:1},
 {id:'m5',t:8.08,side:1,text:'hallo'},{id:'m6',t:8.22,side:1,text:'HALLO'},{id:'m7',t:8.36,side:1,text:'!!!',big:1},
 {id:'st',t:10.12,side:1,kind:'sticker'},{id:'ph',t:15.45,side:1,kind:'photo'}];
function chatStatus(m,V){if(m.t<0)return{txt:'Læst',col:TX2};if(m.id==='ph')return V>=16.73?{txt:'Læst 23:52',col:TX2,pop:16.73}:{txt:'Leveret',col:TX2};return{txt:'Leveret',col:TX2}}
function chatLayout(V){const vis=CHAT.filter(m=>m.t<=V&&!(m.until<=V)),out=[];let y=SH-150,kPrev=1;
 const lm=vis.map(m=>m.side===1&&m.kind!=='typing').lastIndexOf(true);
 for(let i=vis.length-1;i>=0;i--){const m=vis[i],sz=msgSize(m),k=m.t<0?1:eo(lin(V,m.t,m.t+.22)),nx=vis[i+1];
  if(nx)y-=(nx.side!==m.side?24:10)*kPrev;let st=null;if(i===lm){st=chatStatus(m,V);y-=30*k;st.y=y+24}
  y-=sz[1]*k;out.push({m,x:m.side?SW-24-sz[0]:24,y,w:sz[0],h:sz[1],k,st});kPrev=k}return out}
const chatV=T=>T<51.62?T:T<53.95?20:20*(1-eio(lin(T,53.95,54.95)));
let CRK=null;function crackO(){if(!CRK){const it=chatLayout(17.85).find(q=>q.m.id==='ph');CRK=it?{x:it.x+it.w/2,y:it.y+it.h*.52}:{x:400,y:900}}return CRK}
function photoMat(x,y,w,h,T,pulse=0){X.save();X.translate(x,y);const g=X.createRadialGradient(w*.5,h*.48,8,w*.5,h*.5,h*.8);g.addColorStop(0,'#6a5a4c');g.addColorStop(.5,'#2e2620');g.addColorStop(1,'#0a0908');X.fillStyle=g;X.fillRect(0,0,w,h);
 X.save();X.translate(w/2,h*.56);X.transform(1,0,0,.6,0,0);rr(-w*.42,-h*.34,w*.84,h*.68,12,'#6b5236');X.strokeStyle='rgba(30,18,8,.35)';X.lineWidth=2;for(let i=0;i<34;i++){const xx=-w*.4+i*w*.8/34;X.beginPath();X.moveTo(xx,-h*.32);X.lineTo(xx+4,h*.32);X.stroke()}
 X.restore();uiT('VELKOMMEN',w/2,h*.78,w*.085,'#2b1d10',800,'center');
 X.save();X.translate(w/2,h*.5);X.scale(1+pulse,(1+pulse)*.82);X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=10*SC;X.shadowOffsetY=6*SC;miniHeart(0,0,w*.38,'#e3123f');X.shadowColor='transparent';
 X.fillStyle='rgba(255,255,255,.35)';X.beginPath();X.ellipse(-w*.08,-w*.07,w*.04,w*.022,-.6,0,TAU);X.fill();X.restore();
 const v=X.createRadialGradient(w/2,h/2,h*.2,w/2,h/2,h*.75);v.addColorStop(0,'rgba(255,240,220,.12)');v.addColorStop(1,'rgba(0,0,0,.45)');X.fillStyle=v;X.fillRect(0,0,w,h);X.restore()}
CHAT.find(m=>m.id==='ph').draw=(x,y,w,h,T)=>photoMat(x,y,w,h,T,T<15.9?0:.07*Math.max(0,Math.sin(PI*lin(T,17.1,17.45)))+.1*eo(lin(T,17.55,17.85))*(T<17.85?1:0));
function scrChat(T){const V=chatV(T);const g=X.createLinearGradient(0,0,0,SH);g.addColorStop(0,'#101018');g.addColorStop(1,'#060609');X.fillStyle=g;X.fillRect(0,0,SW,SH);
 CHAT.forEach(m=>{m.dryK=m.id==='ov'?eo(lin(V,4.6,4.85)):0;m.hl=m.id==='q'&&T>51?eo(lin(T,52.42,52.6))*(1-lin(T,53.95,54.2)):0});
 const L=chatLayout(V);let sc=0;if(T>=51.62){const q=L.find(it=>it.m.id==='q');sc=(q?420-q.y:0)*eio(lin(T,51.72,52.45))*(1-eio(lin(T,53.95,54.4)))}
 X.save();X.beginPath();X.rect(0,182,SW,SH-302);X.clip();
 for(const it of L){const y=it.y+sc;if(y>SH-120||y+it.h<150)continue;const m=it.m,kk=backO(it.k,1.4);
  if(m.id==='q'&&m.hl>0){X.save();const p=1+.06*Math.sin(PI*lin(T,52.45,52.8));X.translate(it.x,y+it.h);X.scale(p,p);X.translate(-it.x,-(y+it.h));glow(it.x+it.w/2,y+it.h/2,260,CY,.35*m.hl);drawMsg(m,it.x,y,it.w,it.h,T,kk);X.restore()}
  else drawMsg(m,it.x,y,it.w,it.h,T,kk);
  if(m.dryK>0){X.save();rrect(it.x,y,it.w,it.h,32);X.clip();X.fillStyle=`rgba(156,124,82,${.92*m.dryK})`;X.fillRect(it.x,y,it.w,it.h);
   X.globalAlpha=m.dryK;uiT(m.text,it.x+26,y+40,CHATF,'#3a2814',400);X.strokeStyle='rgba(58,38,18,.8)';X.lineWidth=2;const r=R(55);
   for(let c=0;c<7;c++){let x=it.x+r()*it.w,yy=y+r()*it.h;X.beginPath();X.moveTo(x,yy);for(let s=0;s<4;s++){x+=(r()-.5)*50;yy+=(r()-.5)*30;X.lineTo(x,yy)}X.stroke()}X.restore();
   const dk=lin(V,4.62,5.5);if(dk>0&&dk<1){const r2=R(77);for(let p=0;p<22;p++){const a=r2()*TAU,d=(20+r2()*90)*eo(dk);circ(it.x+it.w*(.2+r2()*.6)+Math.cos(a)*d,y+it.h/2+Math.sin(a)*d*.6-dk*30,3+r2()*6,`rgba(190,160,115,${.7*(1-dk)})`)}}}
  if(it.st){const pk=it.st.pop?backO(lin(T,it.st.pop,it.st.pop+.2)):1;X.save();X.globalAlpha=it.k;X.translate(SW-34,it.st.y+sc);X.scale(pk,pk);uiT(it.st.txt,0,0,20,it.st.col,600,'right');X.restore()}
  if(m.id==='q'&&T>=53.4&&T<54.25){const k=lin(T,53.42,53.6),a=1-lin(T,53.95,54.2);X.save();X.globalAlpha=a;const py=y-30-60*(1-backO(k,2.2));pin(it.x+it.w-10,py+18,k);uiT('Fastgjort',it.x+6,y-14,20,CY,700);X.restore()}}
 X.restore();chatHeader({});inputBar({});
 if(T>=OUTRO-.05)ctaSheet(T)}
function pin(x,y,k){if(k<=0)return;X.save();X.translate(x,y);X.rotate(.5);circ(0,-26,15,ACC);rect(-3,-14,6,28,'#cfcfd6');X.fillStyle='rgba(255,255,255,.5)';X.beginPath();X.arc(-5,-31,5,0,TAU);X.fill();X.restore()}
// CTA som et ark i telefonen (LIKE / FØLG / SKRIV) — rækkerne kommer én ad gangen
function ctaSheet(T){const u=T-OUTRO,k=eio(lin(u,0,.35))*(1-eio(lin(T,TOTAL-.78,TOTAL-.48)));if(k<=0)return;const y0=700+(SH-700)*(1-k);
 X.save();X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=30*SC;rr(0,y0,SW,SH-y0+60,44,'rgba(20,20,26,.97)');X.shadowBlur=0;rr(SW/2-40,y0+16,80,8,4,'#4a4a55');
 [['heart','LIKE','hvis den ramte',.5],['plus','FØLG','for mere',.75],['bubble','SKRIV','hvad du synes',1.0]].forEach(([ic,a,b,t0],i)=>{const kk=lin(u,t0,t0+.16);if(kk<=0)return;const y=y0+98+i*104,s=backO(kk,1.8);
  X.save();X.translate(86,y-22);X.scale(s,s);if(ic==='heart')miniHeart(0,0,74,ACC);else if(ic==='plus'){circ(0,0,32,TX);rect(-15,-4,30,8,UIBG);rect(-4,-15,8,30,UIBG)}
  else{X.fillStyle=TX;rrect(-32,-26,64,42,12);X.fill();poly([[-14,14],[-24,32],[2,16]],TX);[-14,0,14].forEach(d=>circ(d,-5,4.5,UIBG))}X.restore();
  X.save();X.globalAlpha=Math.min(1,kk*2);X.font='76px Anton';X.fillStyle=TX;X.textAlign='left';X.fillText(a,140,y);const w=X.measureText(a).width;
  if(u>t0+.15){X.font='italic 34px Play';X.fillStyle='#b9b9c4';X.fillText(b,154+w,y-6)}X.restore()});
 if(u>1.3){X.save();X.globalAlpha=lin(u,1.3,1.5);X.font='italic 32px Play';X.fillStyle=TX2;X.textAlign='center';X.fillText('og ønsk det næste nummer',SW/2,y0+392);X.restore()}X.restore()}
// ---------- L3: klistermærke — saksen klipper hjertet ud og sender det ----------
const HEARTC=[320,560],HEARTS=400;
function scrSticker(T){rect(0,0,SW,SH,'#0c0c11');statusBar({});
 uiT('Annuller',34,128,26,TX2,400);uiT('Klistermærke',SW/2,128,26,TX,700,'center');
 const lift=eo(lin(T,9.7,9.86)),fly=eio(lin(T,10.02,10.3)),beat=Math.max(0,Math.sin(PI*lin(T,9.2,9.45)))*.08;
 // foto med hjertet
 X.save();rrect(30,190,SW-60,760,30);X.clip();const g=X.createLinearGradient(0,190,0,950);g.addColorStop(0,'#3a1820');g.addColorStop(1,'#140a0e');X.fillStyle=g;X.fillRect(30,190,SW-60,760);
 const r=R(5);for(let i=0;i<40;i++)circ(30+r()*580,190+r()*760,2+r()*30,`rgba(255,120,150,${.03+r()*.05})`);
 if(lift>0){X.fillStyle=`rgba(0,0,0,${.55*lift})`;X.fillRect(30,190,SW-60,760)}X.restore();
 const [hx,hy]=HEARTC;
 if(fly<1){X.save();const sx=lerp(hx,SW-120,fly),sy=lerp(hy,-160,fly),ss=(1+beat+.1*lift)*(1-.7*fly);X.translate(sx,sy);X.rotate(-.12*fly);X.scale(ss,ss);
  if(lift>0){X.shadowColor=`rgba(0,0,0,${.7*lift})`;X.shadowBlur=30*SC;X.shadowOffsetY=18*SC*lift;X.fillStyle='#fff';heartPath(0,0,HEARTS+26*lift);X.fill();X.shadowColor='transparent'}
  const hg=X.createLinearGradient(-150,-160,150,170);hg.addColorStop(0,'#ff5d7f');hg.addColorStop(1,'#b5082f');X.fillStyle=hg;heartPath(0,0,HEARTS);X.fill();
  X.fillStyle='rgba(255,255,255,.28)';X.beginPath();X.ellipse(-90,-70,40,20,-.6,0,TAU);X.fill();X.restore()}
 // klippelinjen + saksen
 const cut=lin(T,8.68,9.62);if(cut>0&&lift<1){const P=heartPts(hx,hy,HEARTS*1.06,180),n=Math.floor(cut*P.length);X.save();X.strokeStyle='#fff';X.lineWidth=5;X.setLineDash([16,10]);X.lineDashOffset=-T*80;
  X.beginPath();for(let i=0;i<n;i++)i?X.lineTo(P[i][0],P[i][1]):X.moveTo(P[i][0],P[i][1]);X.stroke();X.restore();
  if(cut<1){const p=P[Math.min(n,P.length-1)],q=P[Math.min(n+3,P.length-1)];scissors(p[0],p[1],.75,.5+.5*Math.sin(T*28),Math.atan2(q[1]-p[1],q[0]-p[0]))}}
 if(lift>0&&lift<1){const s=lin(T,9.72,9.95);X.save();X.globalAlpha=1-s;X.strokeStyle='#fff';X.lineWidth=10*(1-s);X.beginPath();heartPath(hx,hy,HEARTS*(1.1+.4*s));X.stroke();X.restore()}
 // værktøjer + send-knap
 ['Klip','Tekst','Tegn','Effekt'].forEach((l,i)=>{const x=95+i*150;circ(x,1030,36,i===0?'#2c2c36':'#1c1c24');uiT(l,x,1100,20,i===0?TX:TX2,600,'center')});
 const pr=T>=9.95&&T<10.15?.94:1;X.save();X.translate(SW/2,1200);X.scale(pr,pr);rr(-250,-42,500,84,42,ACC);uiT('Send til Hun',-24,12,30,'#fff',700,'center');miniHeart(102,2,30,'#fff');X.restore()}
// ---------- L3–L4: kameraet ved hendes røde dør ----------
function handPoint(x,y,ang,sc=1,hold=0){X.save();X.translate(x,y);X.rotate(ang);X.scale(sc,sc);const sk='#c99f86',sh='#9a7560';
 rr(150,-62,520,124,50,'#1b2030');rr(140,-66,40,132,16,'#262c40');
 X.fillStyle=sk;X.beginPath();X.moveTo(150,-56);X.bezierCurveTo(110,-62,70,-44,56,-24);X.lineTo(56,24);X.bezierCurveTo(80,58,120,62,150,56);X.closePath();X.fill();
 if(!hold){rr(-6,-22,90,36,18,sk);X.fillStyle='#e8cbbb';X.beginPath();X.ellipse(10,-6,13,9,0,0,TAU);X.fill();[[18,46],[34,40],[48,30]].forEach(([yy,l])=>rr(84-l,yy-12+(-8),l+26,30,15,sh))}
 else{[[-40,-6],[-28,18],[-14,40]].forEach(([dy,o],i)=>rr(20+i*6,-40+i*30,70,32,16,i?sh:sk));rr(10,-58,64,30,15,sk)}
 X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=3;X.beginPath();X.moveTo(120,-30);X.lineTo(140,20);X.stroke();X.restore()}
function doorScene(T,vy){const lamp=T<12.97?1:T<13.07?(Math.sin(T*120)>0?.8:.15):0;X.save();X.translate(0,-vy);
 X.fillStyle='#171a24';X.fillRect(-40,-200,SW+80,1700);X.save();X.globalAlpha=.4;X.fillStyle=BRICKD;X.fillRect(-40,-200,SW+80,1270);X.restore();
 if(lamp>0)glow(540,230,520,'#ffb36b',.6*lamp);
 rect(122,246,376,800,'#0a0b10');const dg=X.createLinearGradient(140,0,480,0);dg.addColorStop(0,'#6f0c1f');dg.addColorStop(.45,'#b8132f');dg.addColorStop(1,'#5e0918');X.fillStyle=dg;X.fillRect(140,266,340,780);
 X.strokeStyle='rgba(0,0,0,.38)';X.lineWidth=7;[[170,300,130,320],[330,300,120,320],[170,660,130,340],[330,660,120,340]].forEach(([x,y,w,h])=>X.strokeRect(x,y,w,h));
 X.strokeStyle='rgba(255,140,140,.12)';X.lineWidth=3;[[173,303,124,314],[333,303,114,314]].forEach(([x,y,w,h])=>X.strokeRect(x,y,w,h));
 circ(445,690,15,'#d6ae55');circ(441,686,5,'#fff2c0');circ(310,430,9,'#1a1a1a');
 rr(280,186,64,46,8,'#c9b58a');uiT('12',312,222,32,'#2a2012',800,'center');
 rect(528,150,24,60,'#1d1d22');circ(540,214,20,lamp>0?'#ffe7bd':'#2a2a30');
 const lit=(T>=10.46&&T<10.95)||(T>=11.22&&T<11.6);rr(512,566,52,84,10,'#25252b');circ(538,608,15,lit?'#a8ecff':'#4a4d58');if(lit)glow(538,608,90,'#7fe0ff',.8);
 if(T>=11.29&&T<11.95){const k=lin(T,11.29,11.95);X.strokeStyle=`rgba(168,236,255,${1-k})`;X.lineWidth=6;for(let i=0;i<3;i++){const rr2=40+k*170+i*34;X.beginPath();X.arc(538,608,rr2,-.7,.7);X.stroke();X.beginPath();X.arc(538,608,rr2,PI-.7,PI+.7);X.stroke()}}
 rect(100,1046,440,44,'#2b2c33');rect(-40,1090,SW+80,500,'#101116');
 X.save();X.translate(320,1180);X.transform(1,0,0,.55,0,0);rr(-210,-130,420,260,16,'#5d4830');X.strokeStyle='rgba(25,15,6,.4)';X.lineWidth=3;for(let i=0;i<50;i++){const xx=-200+i*8;X.beginPath();X.moveTo(xx,-125);X.lineTo(xx+5,125);X.stroke()}X.restore();
 uiT('VELKOMMEN',320,1205,50,'#2a1d10',800,'center');
 const put=lin(T,13.55,13.9),rel=lin(T,14.05,14.4);
 if(T>=13.55){const hx=320,hy=lerp(1500,1160,eo(put))+260*eio(rel);if(T>=14.05){X.save();X.translate(320,1168);X.scale(1,.62);X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=12*SC;X.shadowOffsetY=10*SC;miniHeart(0,0,170,'#e3123f');X.restore()}
  if(rel<1){if(T<14.05){X.save();X.translate(hx,hy-40);miniHeart(0,0,170,'#e3123f');X.restore()}handPoint(hx+6,hy+26,PI/2+.06,.9,1)}}
 const press=T>=10.3&&T<11.75?Math.max(eo(lin(T,10.3,10.46))*(1-eo(lin(T,10.9,11.1))),eo(lin(T,11.08,11.22))*(1-eo(lin(T,11.55,11.75)))):0;
 if(press>0)handPoint(lerp(SW+90,548,press),612,.12,.82,0);
 X.restore();
 if(lamp<1){const a=(1-lamp)*.82;const fg=X.createRadialGradient(320,620,80,320,620,760);fg.addColorStop(0,`rgba(0,0,0,${a*.15})`);fg.addColorStop(1,`rgba(0,0,0,${a})`);X.fillStyle=fg;X.fillRect(0,0,SW,SH);glow(320,620,420,'#dfe8ff',.18*(1-lamp))}}
function scrDoor(T){const vy=420*eio(lin(T,13.3,13.75));X.save();X.translate(320,700);X.rotate(.008*Math.sin(T*2.3));X.translate(-320,-700);doorScene(T,vy);X.restore();
 const fl=T>=14.66?1-lin(T,14.66,14.95):0;if(fl>0){X.fillStyle=`rgba(255,255,255,${.8*fl})`;X.fillRect(0,0,SW,SH)}
 cameraUI(T,{thumb:T>=14.75?(x,y,w,h)=>{X.save();rrect(x,y,w,h,12);X.clip();photoMat(x,y,w,h,T);X.restore()}:null,shut:T>=14.62&&T<14.8});
 banner(T,12.98,14.2,'Placering','Hun er ikke hjemme',ACC)}
// ---------- L6: hjemmeskærm — ikonerne ryster løs og falder ud som skruer ----------
const APPS=[['Billeder','photo','#f0eef5'],['Kort','map','#38b6e8'],['Noter','notes','#f5c400'],['Kalender','cal','#ff453a'],['Ur','clock','#1c1c1e'],['Vejr','sun','#0a84ff'],
 ['Indstillinger','gear','#8e8e93'],['Mail','mail','#0a84ff'],['Kontakter','person','#7d7d86'],['Sundhed','heart','#ff375f']],DOCK=[['','phone','#30d158'],['','chat','#34c759'],['','cam','#3a3a3c'],['','music','#ff2d55']];
const appPos=i=>i<10?[45+(i%4)*149,220+Math.floor(i/4)*178,104]:[56+(i-10)*140,SH-176,96];
const FALL0=19.57,fallT=i=>FALL0+((i*7)%14)*.022;
function wallpaper(T,seed=3){const g=X.createLinearGradient(0,0,SW,SH);g.addColorStop(0,'#1c1236');g.addColorStop(.6,'#0d1430');g.addColorStop(1,'#05060d');X.fillStyle=g;X.fillRect(0,0,SW,SH);
 const r=R(seed);X.globalCompositeOperation='screen';for(let i=0;i<14;i++){const x=r()*SW,y=r()*SH,rad=60+r()*160,c=['255,80,140','90,120,255','160,90,255'][i%3];const gg=X.createRadialGradient(x,y,0,x,y,rad);gg.addColorStop(0,`rgba(${c},.18)`);gg.addColorStop(1,`rgba(${c},0)`);X.fillStyle=gg;X.fillRect(x-rad,y-rad,2*rad,2*rad)}X.globalCompositeOperation='source-over'}
function drawApp(i,x,y,s,T){const a=i<10?APPS[i]:DOCK[i-10];appIcon(x,y,s,a[1],a[2]);if(a[1]==='photo'){}
 if(i===11||i===10){const n=i===11?'7':'3';circ(x+s-6,y+6,17,'#ff3b30');uiT(n,x+s-6,y+14,22,'#fff',700,'center')}
 if(a[0])uiT(a[0],x+s/2,y+s+28,19,'#f2f2f7',500,'center')}
function scrHome(T){wallpaper(T);statusBar({});X.save();X.globalAlpha=.9;rr(24,SH-200,SW-48,156,48,'rgba(255,255,255,.13)');X.restore();
 const jig=lin(T,19.22,19.3);for(let i=0;i<14;i++){if(T>=fallT(i))continue;const [x,y,s]=appPos(i);X.save();X.translate(x+s/2,y+s/2);X.rotate(jig*.06*Math.sin(T*26+i*1.7));X.translate(-x-s/2,-y-s/2);
  drawApp(i,x,y,s,T);if(jig>0){circ(x+4,y+4,14*jig,'rgba(90,90,96,.95)');rect(x-3,y+2.5,14*jig,3,'#fff')}X.restore()}
 if(T>=FALL0){for(let i=0;i<14;i++){const [x,y,s]=appPos(i);if(T>=fallT(i)){X.save();X.globalAlpha=.6*(1-lin(T,fallT(i),fallT(i)+.25));circ(x+s/2,y+s/2,10,'#000');X.restore();X.save();X.translate(x+s/2,y+s/2);X.rotate(T*3+i);X.scale(.7,.7);X.restore()}}}}
// ikoner og skruer falder ud af skærmen og ned forbi hånden (tegnes uden for skærmklip, 2,5D)
function flyers(T){if(T<FALL0||T>20.9)return;for(let i=0;i<14;i++){const t0=fallT(i);if(T<t0)continue;const d=T-t0,r=R(300+i),[x,y,s]=appPos(i),vx=(r()-.5)*360,vy=-260-r()*200,g=4200;
  const px=x+s/2+vx*d,py=y+s/2+vy*d+.5*g*d*d,sz=1+.9*d;X.save();X.translate(px,py);X.rotate((r()-.5)*6*d);X.scale(sz,sz);X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=18*SC;X.shadowOffsetY=14*SC;drawApp(i,-s/2,-s/2,s,T);X.restore();
  const sd=d-.06;if(sd>0){const sx=x+s/2+(r()-.5)*40+vx*.5*sd,sy=y+s/2+(-180)*sd+.5*g*sd*sd;screw(sx,sy,.55+.5*sd,r()*6+sd*9)}}}
// ---------- L7: selfie-video — han kigger sig over skulderen; sort kat, hvide duer ----------
function street(T){const g=X.createLinearGradient(0,0,0,SH);g.addColorStop(0,'#0a0f22');g.addColorStop(.55,'#1a1530');g.addColorStop(1,'#07070c');X.fillStyle=g;X.fillRect(0,0,SW,SH);
 const r=R(41);for(let i=0;i<9;i++){const x=-40+i*82+r()*30,w=70+r()*70,h=260+r()*420,top=900-h;X.fillStyle='#0b0d18';X.fillRect(x,top,w,h);for(let wy=top+20;wy<880;wy+=36)for(let wx=x+10;wx<x+w-14;wx+=24)if(r()<.3)rect(wx,wy,10,16,`rgba(255,${180+r()*50},${100+r()*60},${.4+r()*.5})`)}
 glow(520,300,300,'#ffb36b',.55);rect(515,300,8,620,'#0a0a10');rect(470,292,60,12,'#0a0a10');
 rect(-20,880,SW+40,40,'#0d0f19');rect(-20,920,SW+40,SH,'#0a0b12');X.fillStyle='rgba(255,180,110,.08)';X.fillRect(480,930,90,500)}
function him(T){const tr=eio(lin(T,20.95,21.3))*(1-eio(lin(T,23.05,23.35))),blink=(T%3.1<.1)?.2:1;
 X.fillStyle='#14151c';X.beginPath();X.moveTo(-40,SH);X.bezierCurveTo(-20,1060,140,1000,200,960);X.lineTo(440,960);X.bezierCurveTo(500,1000,660,1060,680,SH);X.closePath();X.fill();
 X.save();X.strokeStyle='rgba(110,200,255,.55)';X.lineWidth=5;X.beginPath();X.moveTo(-10,1180);X.bezierCurveTo(10,1060,140,1000,200,962);X.stroke();X.restore();
 rect(250,880,140,40,'#101118');X.strokeStyle='rgba(200,200,210,.35)';X.lineWidth=4;X.beginPath();X.moveTo(290,960);X.lineTo(282,1110);X.moveTo(350,960);X.lineTo(358,1110);X.stroke();
 const hx=320+30*tr;X.fillStyle='#181922';X.beginPath();X.ellipse(hx,640,235,285,0,0,TAU);X.fill();
 X.save();X.strokeStyle='rgba(110,200,255,.6)';X.lineWidth=6;X.beginPath();X.ellipse(hx,640,235,285,0,PI*.62,PI*1.35);X.stroke();X.strokeStyle='rgba(255,110,160,.5)';X.beginPath();X.ellipse(hx,640,235,285,0,-PI*.42,PI*.25);X.stroke();X.restore();
 X.fillStyle='#0c0c12';X.beginPath();X.ellipse(hx,700,176,236,0,0,TAU);X.fill();
 const fa=1-cl(tr*1.7),pa=cl(tr*1.7-.7);
 if(fa>0){X.save();X.globalAlpha=fa;X.translate(320,0);X.scale(1-.45*tr,1);X.translate(-320,0);
  const fg=X.createRadialGradient(300,650,20,320,700,230);fg.addColorStop(0,'#7a5544');fg.addColorStop(.55,'#45302566');fg.addColorStop(0,'#7a5544');fg.addColorStop(.5,'#4a3328');fg.addColorStop(1,'#140d09');X.fillStyle=fg;X.beginPath();X.ellipse(320,690,150,198,0,0,TAU);X.fill();
  glow(318,690,190,'#a8d8ff',.16);
  X.strokeStyle='#1a100b';X.lineWidth=11;X.lineCap='round';X.beginPath();X.moveTo(238,614);X.quadraticCurveTo(268,598,300,610);X.moveTo(340,610);X.quadraticCurveTo(372,598,402,614);X.stroke();X.lineCap='butt';
  for(const ex of [270,370]){X.fillStyle='rgba(20,10,6,.45)';X.beginPath();X.ellipse(ex,642,36,18,0,0,TAU);X.fill();X.fillStyle='#e9e2d8';X.beginPath();X.ellipse(ex,648,27,11.5*blink,0,0,TAU);X.fill();
   circ(ex+3,648,10.5*blink,'#3a2414');circ(ex+3,648,5*blink,'#000');circ(ex-1,644,3*blink,'#fff')}
  X.strokeStyle='rgba(15,8,5,.6)';X.lineWidth=5;X.beginPath();X.moveTo(326,664);X.lineTo(334,728);X.quadraticCurveTo(322,746,302,738);X.stroke();X.fillStyle='rgba(15,8,5,.6)';X.beginPath();X.ellipse(306,738,7,4,0,0,TAU);X.ellipse(340,738,7,4,0,0,TAU);X.fill();
  X.fillStyle='rgba(255,230,210,.12)';X.beginPath();X.ellipse(330,700,8,34,0,0,TAU);X.fill();
  X.strokeStyle='#2a140e';X.lineWidth=8;X.lineCap='round';X.beginPath();X.moveTo(284,790);X.quadraticCurveTo(320,800,356,790);X.stroke();X.lineCap='butt';X.fillStyle='rgba(255,190,170,.14)';X.beginPath();X.ellipse(320,806,26,7,0,0,TAU);X.fill();
  X.restore()}
 if(pa>0){X.save();X.globalAlpha=pa;X.translate(-50,-118);X.scale(.52,.52);const P=HEADP.slice(0,-1);const pg=X.createLinearGradient(500,0,1010,0);pg.addColorStop(0,'#0c0807');pg.addColorStop(1,'#4a3226');X.fillStyle=pg;pathPts(P);X.fill();
  X.strokeStyle='rgba(120,210,255,.85)';X.lineWidth=9;X.lineJoin='round';X.beginPath();HEADP.slice(10,25).forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.stroke();
  X.fillStyle='#e9e2d8';X.beginPath();X.ellipse(905,1330,16,8*blink,-.1,0,TAU);X.fill();circ(912,1330,6*blink,'#000');X.restore()}}
function scrSelfie(T){street(T);
 if(T>=21.9&&T<24.4){const k=lin(T,21.9,24.0),x=-170+k*920;cat(x,880,.62,1,T*10,eo(lin(T,22.45,22.62)))}
 him(T);
 if(T>=23.25){for(let i=0;i<6;i++){const r=R(60+i),t0=23.25+i*.07,d=T-t0;if(d<0)continue;const x=SW+60-d*(420+r()*200)-i*40,y=1200-d*(520+r()*260)-r()*200;dove(x,y,.9+r()*.4,T*22+i,-1)}}
 cameraUI(T,{rec:20.05})}
// ---------- L8: låseskærm, lavt batteri, skærmen dør ----------
function lockContent(T){wallpaper(T,9);const r=R(13);for(let i=0;i<40;i++){const x=r()*SW,y=(r()*SH+T*(60+r()*50))%SH;X.strokeStyle='rgba(220,220,255,.12)';X.lineWidth=2;X.beginPath();X.moveTo(x,y);X.lineTo(x-3,y+30);X.stroke()}
 statusBar({batt:.01});X.save();X.strokeStyle=TX;X.lineWidth=4;X.beginPath();X.arc(SW/2,112,12,PI,0);X.stroke();rr(SW/2-18,112,36,28,6,TX);X.restore();
 uiT('lørdag 19. december',SW/2,230,28,'#e6e6ee',600,'center');uiT('23:52',SW/2,400,168,'#f4f4fa',700,'center');
 rr(30,540,SW-60,124,32,'rgba(45,40,58,.78)');avatarHer(96,602,34);uiT('Hun',150,590,24,TX,700);miniHeart(205,582,20,ACC);uiT('Er du min mand?',150,630,24,'#dadae2',400);uiT('9 min.',SW-56,590,20,TX2,400,'right');
 circ(100,1230,46,'rgba(40,40,52,.85)');circ(SW-100,1230,46,'rgba(40,40,52,.85)');rect(94,1206,12,36,TX);rr(SW-124,1214,48,34,8,TX);circ(SW-100,1231,9,'#333');
 const al=lin(T,24.66,24.82);if(al>0){X.save();X.globalAlpha=al;const s=.9+.1*backO(al);X.translate(SW/2,760);X.scale(s,s);rr(-220,-110,440,230,34,'rgba(48,48,56,.97)');
  uiT('Lavt batteri',0,-48,32,TX,700,'center');uiT('1 % batteri tilbage.',0,-6,24,'#cfcfd8',400,'center');rect(-220,40,440,1.5,'#555');uiT('Luk',0,90,28,CY,600,'center');X.restore()}}
function battIcon(a){if(a<=0)return;X.save();X.globalAlpha=a;X.strokeStyle='#ff453a';X.lineWidth=7;rrect(SW/2-90,SH/2-170,180,90,16);X.stroke();rect(SW/2+94,SH/2-140,10,30,'#ff453a');rect(SW/2-78,SH/2-158,12,66,'#ff453a');
 X.strokeStyle='#8e8e99';X.lineWidth=6;X.beginPath();X.moveTo(SW/2,SH/2-60);X.lineTo(SW/2,SH/2+10);X.quadraticCurveTo(SW/2,SH/2+50,SW/2+40,SH/2+60);X.stroke();rr(SW/2-14,SH/2-74,28,22,5,'#8e8e99');X.restore()}
function scrLock(T){if(T<24.45){rect(0,0,SW,SH,'#000');return}
 if(T<25.43){X.save();X.globalAlpha=lin(T,24.45,24.6);lockContent(T);X.restore();return}
 rect(0,0,SW,SH,'#000');
 if(T<25.53){const k=eo(lin(T,25.43,25.53));X.save();X.translate(0,SH/2);X.scale(1,1-k*.995);X.translate(0,-SH/2);lockContent(T);X.fillStyle=`rgba(255,255,255,${k*.9})`;X.fillRect(0,0,SW,SH);X.restore();return}
 if(T<25.64){const k=lin(T,25.53,25.64),w=SW*(1-eo(k))+8;rect(SW/2-w/2,SH/2-3,w,6,'#fff');glow(SW/2,SH/2,120*(1-k)+20,'#ffffff',.8);return}
 for(const t0 of [26.4,27.15])if(T>=t0&&T<t0+.55)battIcon(lin(T,t0,t0+.06)*(1-lin(T,t0+.35,t0+.55)));
 if(T>=27.9){const k=lin(T,27.9,28.27);X.save();X.globalAlpha=k*.0;X.restore()}}
// ---------- L9: genstart -> Noter "Tanker", der forsvinder ----------
const NOTE=[['hvorfor svarer hun ikke',28.69],['var det mig?',29.25],['hjertet ligger på måtten',29.65],['Er du min mand?',30.11]];
function keyboard(T,y0,active){rect(0,y0,SW,SH-y0,'#1b1b20');const rows=['QWERTYUIOPÅ','ASDFGHJKLÆØ','ZXCVBNM'];const hit=active?Math.floor(R(Math.floor(T*14))()*29):-1;let n=0;
 rows.forEach((row,ri)=>{const kw=52,gp=5,tw=row.length*kw+(row.length-1)*gp,x0=(SW-tw)/2,y=y0+12+ri*94;for(let i=0;i<row.length;i++){const x=x0+i*(kw+gp),on=n++===hit;rr(x,y,kw,76,9,on?'#6b6b78':'#3a3a42');uiT(row[i],x+kw/2,y+50,28,TX,400,'center')}});
 rr(8,y0+12+2*94,62,76,9,'#2a2a30');rr(SW-70,y0+12+2*94,62,76,9,'#2a2a30');rr(8,y0+12+3*94,110,76,9,'#2a2a30');uiT('123',63,y0+12+3*94+48,24,TX,400,'center');
 rr(126,y0+12+3*94,SW-252,76,9,'#3a3a42');uiT('mellemrum',SW/2,y0+12+3*94+48,24,TX2,400,'center');rr(SW-118,y0+12+3*94,110,76,9,'#2a2a30');uiT('retur',SW-63,y0+12+3*94+48,24,TX,400,'center')}
function scrNotes(T){rect(0,0,SW,SH,'#000');if(T<28.62){const a=lin(T,28.3,28.4)*(1-lin(T,28.52,28.62));X.save();X.globalAlpha=a;X.strokeStyle='#fff';X.lineWidth=8;heartPath(SW/2,SH/2-60,150);X.stroke();X.restore();return}
 X.save();X.globalAlpha=lin(T,28.62,28.72);rect(0,0,SW,SH,'#111114');statusBar({batt:.04});
 X.strokeStyle='#ffd60a';X.lineWidth=5;X.lineCap='round';X.beginPath();X.moveTo(42,104);X.lineTo(28,120);X.lineTo(42,136);X.stroke();X.lineCap='butt';uiT('Noter',54,130,28,'#ffd60a',400);uiT('Færdig',SW-34,130,28,'#ffd60a',700,'right');
 const sel=lin(T,30.46,30.55),gone=lin(T,30.83,31.3);
 if(sel>0&&gone<1){X.save();X.globalAlpha=(1-gone)*.85;rr(30,200,236*sel+10,78,8,'rgba(70,224,255,.35)');rect(28,196,4,86,CY);circ(30,194,8,CY);rect(36+236*sel,196,4,86,CY);circ(38+236*sel,290,8,CY);X.restore()}
 const ts=1+.08*Math.max(0,Math.sin(PI*lin(T,30.46,30.7)));X.save();X.translate(40,262);X.scale(ts,ts);X.globalAlpha=1-gone;uiT('Tanker',0,0,62,TX,800);X.restore();
 let cur=null;NOTE.forEach(([s,t0],i)=>{if(T<t0)return;const n=Math.min(s.length,Math.floor((T-t0)/.3*s.length+1)),y=370+i*70;
  if(gone>0){const r=R(i+7);X.font=F(400,34);let x=40;for(let c=0;c<n;c++){const ch=s[c],w=X.measureText(ch).width,d=cl(gone*1.6-r()*.6);if(d<1){X.save();X.globalAlpha=1-d;uiT(ch,x+(r()-.5)*80*d,y-d*(120+r()*160),34,TX,400);X.restore()}x+=w}}
  else{if(gone>0&&gone<.2)X.globalAlpha=1;uiT(s.slice(0,n),40,y,34,TX,400);X.font=F(400,34);cur=[40+X.measureText(s.slice(0,n)).width+4,y]}
  if(T>=30.83&&gone===0){}});
 if(cur&&Math.floor(T*3)%2===0)rect(cur[0],cur[1]-30,3,38,'#ffd60a');if(gone>=1&&Math.floor(T*3)%2===0)rect(42,340,3,38,'#ffd60a');
 keyboard(T,900,T>=28.69&&T<30.5);X.restore()}
// ---------- L10: på kanten af taget — svimmelhed, fakler, vind ----------
function flame(x,gy,T,wind,sd,lit){if(lit<=0)return;rect(x-5,gy-190,10,190,'#2a2a2e');poly([[x-16,gy-210],[x+16,gy-210],[x+10,gy-186],[x-10,gy-186]],'#4a4a50');
 const r=R(sd+Math.floor(T*15)%4);for(let i=0;i<3;i++){const h=(90-i*22)*(1+.2*Math.sin(T*19+i+sd))*lit,bend=wind*(60+i*10)+(r()-.5)*8,c=['#e8432a','#ff8a3d','#ffe1a8'][i];X.fillStyle=c;
  X.beginPath();X.moveTo(x-16+i*5,gy-208);X.quadraticCurveTo(x-14+bend*.5,gy-210-h*.6,x+bend,gy-210-h);X.quadraticCurveTo(x+14+bend*.4,gy-210-h*.5,x+16-i*5,gy-208);X.fill()}
 glow(x+wind*30,gy-250,220,'#ff9a50',.55*lit)}
function scrRoof(T){const vk=Math.sin(PI*lin(T,32.0,32.95)),wind=lin(T,33.7,33.85)*.5+lin(T,34.35,34.5)*.7+.15*Math.sin(T*7)*lin(T,33.7,33.9);
 const g=X.createLinearGradient(0,0,0,SH);g.addColorStop(0,'#090d20');g.addColorStop(.35,'#2a1a32');g.addColorStop(.6,'#120f1c');g.addColorStop(1,'#050508');X.fillStyle=g;X.fillRect(0,0,SW,SH);
 X.save();X.translate(320,760);X.scale(1+.45*vk,1+.45*vk);X.rotate(.035*vk);X.translate(-320,-760);
 const r=R(91);for(let i=0;i<12;i++){const x=-60+i*64+r()*20,w=50+r()*50,h=80+r()*200,top=470-h;X.fillStyle='#0e0d18';X.fillRect(x,top,w,h+10);for(let wy=top+10;wy<470;wy+=18)for(let wx=x+6;wx<x+w-8;wx+=14)if(r()<.35)rect(wx,wy,6,9,`rgba(255,200,130,${.35+r()*.5})`)}
 X.fillStyle='#16141f';X.beginPath();X.moveTo(-100,480);X.lineTo(220,480);X.lineTo(280,960);X.lineTo(-100,960);X.closePath();X.fill();X.beginPath();X.moveTo(740,480);X.lineTo(420,480);X.lineTo(360,960);X.lineTo(740,960);X.closePath();X.fill();
 for(let wy=0;wy<10;wy++){const f=wy/10,y=480+f*480;for(let s of[-1,1])for(let c=0;c<4;c++){const xx=s<0?(-80+c*70)*(1-f*.2)+f*60:(720-c*70)*(1-f*.2)+f*(-60)+f*128;if(r()<.45)rect(xx,y,22-f*6,14,`rgba(255,190,120,${.25+r()*.4})`)}}
 X.fillStyle='#0b0a10';X.beginPath();X.moveTo(220,480);X.lineTo(420,480);X.lineTo(360,960);X.lineTo(280,960);X.closePath();X.fill();
 for(let c=0;c<6;c++){const p=((T*.35+c/6)%1),y=lerp(500,940,p*p),x=lerp(310,320,p),w=lerp(2,14,p*p);rect(x-w-6,y,w,w*2.2,'rgba(255,240,200,.85)');glow(x-6,y,30+p*40,'#fff2c0',.5);rect(x+10,940-(y-500),w*.8,w*1.8,'rgba(255,60,60,.8)')}
 X.restore();
 const lg=X.createLinearGradient(0,940,0,SH);lg.addColorStop(0,'#5a5a64');lg.addColorStop(.08,'#34343c');lg.addColorStop(1,'#141418');X.fillStyle=lg;X.fillRect(0,950,SW,SH);rect(0,946,SW,8,'#7a7a86');
 for(const [sx,sk] of [[225,-1],[415,1]]){X.save();X.translate(sx,930);X.rotate(sk*.06);X.fillStyle='rgba(0,0,0,.45)';X.beginPath();X.ellipse(8,200,86,230,0,0,TAU);X.fill();
  X.fillStyle='#ececf0';X.beginPath();X.moveTo(-74,440);X.bezierCurveTo(-84,140,-74,-30,0,-52);X.bezierCurveTo(74,-30,86,140,76,440);X.closePath();X.fill();
  X.fillStyle='#2b2c35';X.beginPath();X.moveTo(-60,440);X.bezierCurveTo(-68,150,-60,-14,0,-34);X.bezierCurveTo(60,-14,70,150,62,440);X.closePath();X.fill();
  X.fillStyle='#3e3f4a';X.beginPath();X.moveTo(-54,40);X.bezierCurveTo(-56,-6,-30,-30,0,-32);X.bezierCurveTo(30,-30,56,-6,54,40);X.closePath();X.fill();
  X.strokeStyle='#f2f2f6';X.lineWidth=7;X.lineCap='round';for(let i=0;i<4;i++){const yy=110+i*46;X.beginPath();X.moveTo(-28,yy);X.lineTo(28,yy+22);X.moveTo(28,yy);X.lineTo(-28,yy+22);X.stroke()}X.lineCap='butt';
  X.fillStyle='rgba(255,255,255,.12)';X.beginPath();X.ellipse(-20,10,16,30,-.3,0,TAU);X.fill();X.restore()}
 const lit=eo(lin(T,32.9,33.1));flame(70,950,T,wind,3,lit);flame(570,950,T,wind,9,lit);
 const wk=lin(T,34.4,34.6);if(wk>0){X.save();X.globalAlpha=wk;rr(SW/2-150,186,300,64,32,'rgba(0,0,0,.6)');X.strokeStyle=TX;X.lineWidth=4;X.lineCap='round';
  for(let i=0;i<3;i++){X.beginPath();X.moveTo(SW/2-124,206+i*12);X.lineTo(SW/2-84+i*6,206+i*12);X.stroke()}X.lineCap='butt';uiT('Vind 17 m/s',SW/2+20,228,26,TX,700,'center');X.restore()}
 if(wind>.2){X.save();X.strokeStyle='rgba(220,220,255,.25)';X.lineWidth=2;const r2=R(Math.floor(T*15));for(let i=0;i<14;i++){const y=r2()*900,x=(r2()*SW+T*900)%(SW+200)-100;X.beginPath();X.moveTo(x,y);X.lineTo(x+90,y-6);X.stroke()}X.restore()}
 cameraUI(T,{})}
// ---------- L11: favoritter — han bliver mindre, hun forsvinder ----------
function scrFav(T){rect(0,0,SW,SH,UIBG);statusBar({});uiT('Favoritter',36,250,54,TX,800);
 const sm=1-.45*eo(lin(T,35.9,36.2)),pu=1+.06*Math.max(0,Math.sin(PI*lin(T,35.2,35.5))),gone=eo(lin(T,37.1,37.5)),unk=lin(T,37.7,37.82);
 X.save();X.translate(180,470);X.scale(sm*pu,sm*pu);avatarHim(0,0,118);X.restore();const ml=lin(T,36.25,36.45);uiT(ml>.5?'mig':'Mig',180,470+118*sm+48,lerp(28,20,ml),lerp(1,0,ml)>0?TX:TX2,600,'center');
 X.save();X.globalAlpha=1-gone;avatarHer(460,470,118);X.restore();
 if(gone>0){X.save();X.globalAlpha=gone;X.strokeStyle='#6a6a78';X.lineWidth=5;X.setLineDash([14,12]);X.beginPath();X.arc(460,470,118,0,TAU);X.stroke();X.restore();
  if(unk>0){X.save();X.translate(460,470);const s=backO(unk,2);X.scale(s,s);uiT('?',0,40,120,'#6a6a78',800,'center');X.restore()}}
 if(unk<.5){uiT('Hun',446,636,28,TX,600,'center');miniHeart(490,626,22,ACC)}else uiT('Ukendt',460,636,28,TX2,600,'center');
 uiT('Seneste',36,760,30,TX,700);[['Udgående (7)','23:51'],['Udgående (3)','23:44'],['Ubesvaret','23:12'],['Udgående (2)','22:58']].forEach(([s,tm],i)=>{const y=800+i*100;rect(36,y+98,SW-36,1.5,'#22222a');
  const k=i===0?1:1;uiT(unk>.5?'Ukendt':'Hun',36,y+44,28,'#ff5a6e',600);uiT(s,36,y+80,22,TX2,400);uiT(tm,SW-36,y+44,22,TX2,400,'right')});}
// ---------- L12: søger efter mening — ingen resultater; lysstyrken skrues ned, han famler i blinde ----------
function scrSearch(T){wallpaper(T,21);rect(0,0,SW,SH,'rgba(8,8,12,.72)');statusBar({});
 rr(28,790,SW-56,80,24,'rgba(60,60,70,.85)');X.strokeStyle=TX2;X.lineWidth=4;X.beginPath();X.arc(68,830,13,0,TAU);X.moveTo(78,840);X.lineTo(90,852);X.stroke();
 const word='mening',n=cl(Math.floor((T-38.7)/.14)+1,0,6),typed=word.slice(0,n);uiT(typed||'Søg',108,844,32,typed?TX:TX2,400);if(Math.floor(T*3)%2===0&&T<39.7){X.font=F(400,32);rect(110+X.measureText(typed).width,814,3,38,CY)}
 const nr=lin(T,39.6,39.75);if(nr>0){X.save();X.globalAlpha=nr;const s2=backO(nr,1.6);X.translate(SW/2,520);X.scale(s2,s2);X.strokeStyle='#6a6a76';X.lineWidth=11;X.beginPath();X.arc(-10,-120,56,0,TAU);X.moveTo(30,-80);X.lineTo(70,-40);X.stroke();
  uiT('Ingen resultater',0,60,44,TX,800,'center');uiT('for "mening"',0,112,32,TX2,400,'center');X.restore()}
 else if(n>=2){uiT('Forslag',40,470,24,TX2,600);['meningen med livet','mening med det hele','hvad betyder det'].forEach((s3,i)=>{const y=540+i*76;uiT(s3,96,y,30,'#dcdce4',400);X.strokeStyle=TX2;X.lineWidth=3;X.beginPath();X.arc(60,y-10,11,0,TAU);X.stroke()})}
 keyboard(T,900,T>=38.7&&T<39.6);
 const cc=eo(lin(T,40.0,40.25));if(cc>0){X.save();X.translate(0,-SH*(1-cc));rect(0,0,SW,SH,'rgba(10,10,16,.88)');
  [[40,140,'#2c2c34'],[200,140,'#0a84ff'],[40,300,'#2c2c34'],[200,300,'#2c2c34']].forEach(([x,y,c])=>rr(x,y,140,140,34,c));rr(40,460,300,140,34,'#2c2c34');
  const lv=1-eo(lin(T,40.43,40.95));rr(380,140,110,460,40,'#2c2c34');X.save();rrect(380,140,110,460,40);X.clip();rect(380,140+460*(1-lv),110,460*lv,'#f2f2f7');X.restore();
  circ(435,560,16,lv>.3?'#1c1c1e':'#8e8e99');rr(520,140,80,460,34,'#2c2c34');X.restore()}
 const dim=1-bright(T);if(dim>0){X.fillStyle=`rgba(0,0,0,${dim})`;X.fillRect(0,0,SW,SH)}
 for(const [t0,x,y] of [[41.06,210,520],[41.3,430,760],[41.52,300,1000]])if(T>=t0&&T<t0+.4){const k=lin(T,t0,t0+.4);X.strokeStyle=`rgba(120,220,255,${.8*(1-k)})`;X.lineWidth=4;X.beginPath();X.arc(x,y,20+k*80,0,TAU);X.stroke();circ(x,y,14*(1-k),`rgba(120,220,255,${.5*(1-k)})`)}}
// ---------- L13–L14: kalender — fredag til søndag med hende, Barbie og Ken; resten af ugen: VENINDE ----------
const colX=i=>76+i*78.5;
function doll(x,y,s,ken,k){if(k<=0)return;X.save();X.translate(x,y);const b=backO(k,2.2);X.scale(s*b,s*b);X.rotate(ken?.08:-.08);X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=10*SC;X.shadowOffsetY=6*SC;
 X.fillStyle='#fff';X.beginPath();X.ellipse(0,-10,66,128,0,0,TAU);X.fill();X.shadowColor='transparent';const skin='#f1c6a8';
 if(!ken){X.fillStyle='#ffd65a';X.beginPath();X.ellipse(0,-78,44,52,0,0,TAU);X.fill();X.fillRect(-44,-78,88,70)}
 circ(0,-80,30,skin);if(ken){X.fillStyle='#e8c24a';X.beginPath();X.ellipse(0,-100,32,16,0,PI,TAU);X.fill();X.fillRect(-32,-102,64,10)}
 circ(-10,-82,3.5,'#2a4f8a');circ(10,-82,3.5,'#2a4f8a');X.strokeStyle='#d0505a';X.lineWidth=3;X.beginPath();X.arc(0,-72,7,.2,PI-.2);X.stroke();
 if(ken){rect(-34,-46,68,64,'#3a8fd8');rect(-30,18,26,74,'#22324d');rect(4,18,26,74,'#22324d')}else{poly([[-22,-48],[22,-48],[44,44],[-44,44]],'#ff4fa3');rect(-16,44,10,50,skin);rect(6,44,10,50,skin)}
 rect(-48,-40,14,58,skin);rect(34,-40,14,58,skin);X.restore()}
function scrCal(T){rect(0,0,SW,SH,UIBG);statusBar({});uiT('December',36,236,52,TX,800);rr(SW-170,196,134,50,25,'#22222b');uiT('Uge 51',SW-103,230,24,TX,600,'center');
 const days=['M','T','O','T','F','L','S'];days.forEach((d,i)=>{const x=colX(i)+39,fr=i===4?lin(T,42.05,42.2):0;uiT(d,x,296,20,TX2,600,'center');if(fr>0||(i>=4&&T>=42.7))circ(x,334,24,ACC);uiT(String(14+i),x,344,28,TX,700,'center')});
 for(let h=0;h<9;h++){const y=380+h*96;rect(70,y,SW-70,1.5,'#22222b');uiT(String(10+h*1.5|0).padStart(2,'0'),14,y+8,18,TX2,400)}
 for(let i=0;i<=7;i++)rect(colX(i),370,1,860,'#1a1a22');
 const span=eio(lin(T,42.15,42.75));if(T>=42.1){const x0=colX(4)+3,x1=lerp(colX(5)-3,colX(7)-3,span);X.save();const g=X.createLinearGradient(x0,0,x1,0);g.addColorStop(0,'#ff6f93');g.addColorStop(1,ACC);
  X.shadowColor='rgba(255,61,110,.5)';X.shadowBlur=20*SC;rr(x0,420,x1-x0,620,14,g);X.shadowBlur=0;uiT('Hun',x0+14,460,24,'#fff',700);miniHeart(x0+80,452,20,'#fff');uiT('fre–søn',x0+14,492,18,'rgba(255,255,255,.8)',400);X.restore()}
 doll(colX(5)+30,690,.62,0,lin(T,43.75,43.95));doll(colX(6)+28,860,.62,1,lin(T,44.36,44.56));
 [45.31,45.77,45.95,46.34].forEach((t0,i)=>{const k=lin(T,t0-.05,t0+.12);if(k<=0)return;const y=lerp(300,560,backO(k,1.6));rr(colX(i)+3,y,72,300,12,'#3a3a46');uiT('—',colX(i)+38,y+40,24,'#9a9aa6',700,'center')});
 const st=lin(T,47.45,47.6);if(st>0){X.save();X.translate(colX(2),720);X.rotate(-.14);const s=1+1.2*(1-eo(st));X.scale(s,s);X.globalAlpha=Math.min(1,st*2);X.strokeStyle=ACC;X.lineWidth=8;rrect(-200,-64,400,128,16);X.stroke();
  X.font='76px Anton';X.fillStyle=ACC;X.textAlign='center';X.fillText('VENINDE',0,28);X.globalCompositeOperation='destination-out';const r=R(88);for(let i=0;i<70;i++){X.fillStyle=`rgba(0,0,0,${.4+r()*.5})`;X.fillRect(-200+r()*400,-64+r()*128,2+r()*8,2+r()*5)}X.restore();
  uiT('BARE EN',colX(2)-110,628,24,ACC,800)}
 if(T<42.1){X.fillStyle=`rgba(0,0,0,${1-lin(T,41.78,42.05)})`;X.fillRect(0,0,SW,SH)}}
// ---------- L15: galleriet spoler tilbage til starten — det første billede af hende ----------
function sunsetPhoto(x,y,w,h,T,big){X.save();X.beginPath();X.rect(x,y,w,h);X.clip();const g=X.createLinearGradient(0,y,0,y+h);g.addColorStop(0,'#3a2a6a');g.addColorStop(.45,'#ff7a59');g.addColorStop(.62,'#ffc27a');g.addColorStop(.63,'#2b2346');g.addColorStop(1,'#120f22');X.fillStyle=g;X.fillRect(x,y,w,h);
 circ(x+w*.62,y+h*.6,w*.12,'#ffe7b0');glow(x+w*.62,y+h*.6,w*.5,'#ffb070',.5);X.fillStyle='rgba(255,200,140,.35)';for(let i=0;i<8;i++)X.fillRect(x+w*(.48+Math.sin(i*1.7+T)*.04),y+h*(.65+i*.035),w*(.28-i*.02),h*.008);
 const s=w/640*1.2,wv=big?Math.sin(T*2.2)*12:0;X.save();X.translate(x+w*.36,y+h*.98);X.scale(s,s);X.fillStyle='#140c1c';
 X.beginPath();X.moveTo(-38,-312);X.bezierCurveTo(-62,-270,-64,-212,-54-wv,-158);X.lineTo(56+wv*.4,-158);X.bezierCurveTo(64,-212,62,-270,38,-312);X.closePath();X.fill();
 X.beginPath();X.ellipse(0,-312,40,46,0,0,TAU);X.fill();rect(-14,-276,28,44,'#140c1c');
 X.beginPath();X.moveTo(-74,-232);X.quadraticCurveTo(0,-250,74,-232);X.lineTo(62,-120);X.lineTo(108,0);X.lineTo(-108,0);X.lineTo(-62,-120);X.closePath();X.fill();
 rr(-92,-226,24,140,12,'#140c1c');rr(68,-226,24,140,12,'#140c1c');X.strokeStyle='rgba(255,170,110,.45)';X.lineWidth=4;X.beginPath();X.ellipse(0,-312,41,47,0,-PI*.9,-PI*.1);X.stroke();X.restore();X.restore()}
function thumb(i,x,y,w,T){const r=R(500+i),kind=i%5;X.save();X.beginPath();X.rect(x,y,w,w);X.clip();
 const c=[['#1d2a4a','#ff7a59'],['#2a1030','#ff4f8a'],['#0c1424','#5fb6ff'],['#331a10','#ffb36b'],['#1a1a22','#d0d0e0']][(i*3+Math.floor(r()*5))%5];const g=X.createLinearGradient(x,y,x+w,y+w);g.addColorStop(0,c[0]);g.addColorStop(1,c[1]);X.fillStyle=g;X.fillRect(x,y,w,w);
 if(kind===0)miniHeart(x+w/2,y+w/2,w*.45,'rgba(255,255,255,.5)');else if(kind===1){circ(x+w*.5,y+w*.38,w*.14,'rgba(0,0,0,.55)');X.fillStyle='rgba(0,0,0,.55)';X.fillRect(x+w*.3,y+w*.52,w*.4,w*.5)}
 else if(kind===2){for(let k=0;k<6;k++)rect(x+r()*w,y+w*.5+r()*w*.4,w*.12,w*.5,'rgba(0,0,0,.4)')}else if(kind===3)circ(x+w*.6,y+w*.4,w*.16,'rgba(255,240,200,.6)');X.restore()}
const GROWS=40;function scrGal(T){rect(0,0,SW,SH,'#000');
 const sp=T<48.62?0:T<49.34?Math.pow(lin(T,48.62,49.34),.55)*(GROWS-4):(GROWS-4)+(-.08*Math.sin(PI*lin(T,49.34,49.6)));const rowH=214,off=sp*rowH;
 const blur=T>=48.7&&T<49.3?Math.sin(PI*lin(T,48.7,49.3)):0;
 const draw=(dy,a)=>{X.save();X.globalAlpha=a;for(let row=0;row<GROWS;row++){const y=1180-(GROWS-1-row)*rowH+off+dy;if(y<-220||y>SH)continue;for(let c=0;c<3;c++)thumb(row*3+c,c*214,y,210,T)}X.restore()};
 if(blur>0){for(let k=-3;k<=3;k++)draw(k*blur*40,.25)}else draw(0,1);
 const first=[0,1180-(GROWS-1)*rowH+off];
 rect(0,0,SW,180,'rgba(0,0,0,.75)');statusBar({});const months=['December 2026','November 2026','Oktober 2026','August 2026','Juni 2026','Marts 2026','December 2025','September 2025','Juni 2025','Februar 2025','Oktober 2024','Juni 2024'];
 const mi=Math.min(months.length-1,Math.floor(sp/(GROWS-4)*(months.length-1)+.001));uiT(months[mi],34,150,40,TX,800);
 if(T>=49.34&&T<50.42){const k=lin(T,49.4,49.6);X.save();X.globalAlpha=k;X.strokeStyle=CY;X.lineWidth=6;X.strokeRect(first[0]+3,first[1]+3,204,204);uiT('Første billede',SW/2,first[1]-24,24,CY,700,'center');X.restore()}
 if(T>=49.34)sunsetPhoto(first[0],first[1],210,210,T,0);
 const op=eio(lin(T,50.3,50.6));if(op>0){const x=lerp(first[0],0,op),y=lerp(first[1],180,op),w=lerp(210,SW,op),h=lerp(210,SH-360,op);rect(0,0,SW,SH,`rgba(0,0,0,${op})`);sunsetPhoto(x,y,w,h,T,1);
  if(op>.9){uiT('Juni 2024',SW/2,140,26,TX,700,'center')}}
 if(T>=51.06){const k=lin(T,51.06,51.5);X.save();X.globalAlpha=1-lin(T,51.35,51.6);const s=backO(lin(T,51.06,51.22),2.4)*(1+.15*k);X.translate(SW/2,560);X.scale(s,s);miniHeart(0,0,260,'#fff');X.restore();
  const r=R(4);for(let i=0;i<10;i++){const a=r()*TAU,d=k*(140+r()*160);X.save();X.globalAlpha=1-k;miniHeart(SW/2+Math.cos(a)*d,560+Math.sin(a)*d-k*60,30+r()*24,i%2?ACC:'#fff');X.restore()}}}
// ---------- overgange mellem apps ----------
const SEG=[[0,scrChat,'none'],[8.58,scrSticker,'up'],[10.3,scrDoor,'slide'],[15.4,scrChat,'slide'],[18.16,scrHome,'glitch'],[20.05,scrSelfie,'slide'],[24.33,scrLock,'cut'],
 [28.27,scrNotes,'cut'],[31.42,scrRoof,'slide'],[35.13,scrFav,'slide'],[38.49,scrSearch,'slide'],[41.78,scrCal,'cut'],[48.05,scrGal,'slide'],[51.62,scrChat,'slide']];
function bands(T,seed,fA,fB,n=9){const r=R(seed+Math.floor(T*30));let y=0;while(y<SH){const h=40+r()*160,off=(r()-.5)*90,use=r()<.5;X.save();X.beginPath();X.rect(0,y,SW,h);X.clip();X.translate(off,0);(use?fA:fB)(T);
  if(r()<.35){X.globalCompositeOperation='screen';X.fillStyle=r()<.5?'rgba(255,40,90,.35)':'rgba(40,200,255,.35)';X.fillRect(0,y,SW,h)}X.restore();y+=h}}
function screenAt(T){let si=0;for(let i=0;i<SEG.length;i++)if(T>=SEG[i][0])si=i;const [t0,fn,tr]=SEG[si],u=T-t0,prev=si?SEG[si-1][1]:SEG[SEG.length-1][1];
 if(tr==='slide'&&u<.3){const k=eio(u/.3);X.save();X.translate(-SW*.3*k,0);prev(T);rect(0,0,SW,SH,`rgba(0,0,0,${.55*k})`);X.restore();X.save();X.translate(SW*(1-k),0);rect(-30,0,30,SH,'rgba(0,0,0,.35)');fn(T);X.restore();return}
 if(tr==='up'&&u<.3){const k=eio(u/.3);prev(T);rect(0,0,SW,SH,`rgba(0,0,0,${.55*k})`);X.save();X.translate(0,SH*(1-k));fn(T);X.restore();return}
 if(tr==='glitch'&&u<.24){bands(T,71,fn,prev);return}
 if(T>=17.85&&T<18.1){bands(T,33,fn,fn);return}
 fn(T)}
// ---------- glas: tårer, revne, refleksion ----------
const TEARS=[...Array(8)].map((_,i)=>{const r=R(140+i);return{t:5.43+i*.1+r()*.05,x:90+r()*460,y:300+r()*700,s:28+r()*24,v:260+r()*260,run:6.26+r()*.35}});
function tears(T){if(T<5.43||T>9.9)return;const fade=1-lin(T,9.3,9.9);for(const d of TEARS){if(T<d.t)continue;const land=eo(lin(T,d.t,d.t+.08)),rd=Math.max(0,T-d.run),y=d.y+d.v*rd*rd*.9+d.v*rd*.4,x=d.x+Math.sin(rd*6+d.x)*6,s=d.s*land;
  X.save();X.globalAlpha=fade;if(rd>0){const tg=X.createLinearGradient(0,d.y,0,y);tg.addColorStop(0,'rgba(200,220,255,0)');tg.addColorStop(1,'rgba(200,220,255,.18)');X.fillStyle=tg;X.fillRect(x-s*.35,d.y,s*.7,y-d.y)}
  const g=X.createRadialGradient(x-s*.2,y-s*.25,s*.1,x,y,s);g.addColorStop(0,'rgba(255,255,255,.16)');g.addColorStop(.7,'rgba(200,220,255,.1)');g.addColorStop(.92,'rgba(230,240,255,.32)');g.addColorStop(1,'rgba(20,20,30,.25)');X.fillStyle=g;X.beginPath();X.ellipse(x,y+(rd>0?s*.15:0),s*(rd>0?.8:1),s*(rd>0?1.25:1),0,0,TAU);X.fill();
  X.fillStyle='rgba(255,255,255,.75)';X.beginPath();X.ellipse(x-s*.35,y-s*.38,s*.22,s*.12,-.6,0,TAU);X.fill();X.restore()}}
function glass(T){tears(T);if(T>=17.85&&T<28.45){const o=crackO();crackFX(o.x,o.y,eo(lin(T,17.85,17.95)),T<28.27?.95:1-lin(T,28.27,28.45))}
 if(T>=25.55&&T<28.4){const a=.08*lin(T,25.55,26.0)*(1-lin(T,28.2,28.4));X.save();X.globalAlpha=a;X.fillStyle='#cfd8ff';X.beginPath();X.ellipse(330,640,220,270,0,0,TAU);X.fill();X.beginPath();X.ellipse(320,1300,330,300,0,0,TAU);X.fill();X.restore()}}
// ---------- tryk (bølger hvor tommelen rammer) ----------
const TAPS=[[9.96,SW/2,1200],[14.6,SW/2,SH-110],[24.2,SW+40,400],[26.33,SW+40,400],[27.08,SW+40,400],[51.0,SW/2,560],[51.1,SW/2,560]];
function taps(T){for(const [t0,x,y] of TAPS){const k=lin(T,t0,t0+.35);if(k<=0||k>=1)continue;X.strokeStyle=`rgba(255,255,255,${.6*(1-k)})`;X.lineWidth=4;X.beginPath();X.arc(x,y,18+k*60,0,TAU);X.stroke()}}
// ---------- hele scenen: værelset, kameraet, telefonen, hånden ----------
function sideBtn(T){const p=[24.2,26.33,27.08].some(t0=>T>=t0&&T<t0+.18)?5:0;rect(SW+22-p,330,8,140,'#4a4c58')}
function phoneScene(T){const C=camAt(T),b=bright(T),gc=glowCol(T);
 X.fillStyle='#04050a';X.fillRect(-300,-300,W+600,H+600);
 X.save();const zr=Math.pow(C.z,.3);X.translate(W/2,H/2);X.scale(zr,zr);X.translate(-W/2-(C.wx-540)*.2,-H/2-(C.wy-1345)*.14);room(T,.5*b,gc);X.restore();
 X.save();X.translate(540,C.sy);X.scale(C.z,C.z);X.translate(-C.wx,-C.wy);
 if(b>0)glow(PX,PY-60,1000,gc,.35*b);
 const hd=HAND(T);X.translate(PX+hd[0],PY+hd[1]);X.rotate(ROT(T));X.scale(PS,PS);X.translate(-SW/2,-SH/2);
 palm(b);phoneBody();sideBtn(T);
 X.save();rrect(0,0,SW,SH,84);X.clip();screenAt(T);glass(T);taps(T);X.restore();
 glassFX();fingers(b,gc);flyers(T);X.restore()}
function SHAKES(){const s=[[wt(0,'mand'),6],[wt(1,'ovre'),5],[wt(1,'tørt'),4],[wt(2,'tårene'),3],[wt(2,'kørt'),4],[wt(2,'op'),6],[wt(3,'hjerte'),4],[wt(3,'ud'),8],[wt(3,'dørklokke'),6],
 [wt(4,'ikke'),5],[wt(4,'dørmåtte'),8],[wt(5,'går'),3],[wt(5,'itu'),15],[wt(6,'løse'),4],[wt(6,'skruer'),11],[wt(7,'skulderen'),4],[wt(7,'katte'),4],[wt(7,'duer'),5],[wt(8,'død'),12],[wt(8,'ingenting'),3],
 [wt(9,'tanker'),4],[wt(9,'forsvinde'),6],[wt(10,'kanten'),8],[wt(10,'faklerne'),6],[wt(10,'vinden'),5],[wt(11,'mindre'),5],[wt(11,'kvinde'),8],[wt(12,'mening'),5],[wt(12,'blinde'),6],
 [wt(13,'søndag'),5],[wt(13,'barbie'),4],[wt(13,'ken'),4],[wt(14,'dage'),3],[wt(14,'veninde'),10],[wt(15,'begynde'),4],[wt(15,'startede'),5],[wt(15,'hende'),8],[wt(16,'noget'),3],[wt(16,'glemme'),6]];return s}
