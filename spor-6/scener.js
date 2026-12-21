// scener.js – Ukendt Kunstner "Spor 6" i stilen LØSESUM: ægte fotos klippet fri (hvid sakse-kant) på en grøn skæremåtte.
// Én bogstavelig scene pr. linje. Tider = videotid (= mp3-tid, S0=0). Alt bygges i buildScenes(), når billeder og skrifter er hentet.
let ITEMS=[],DOODLES=[],RAIN=[],SHK=[],ACC=[],EXTRA_TEXT=[],TEXTTOP=170,PG=null,SCIS=null,PAGEC=null,PAGEH=null,POSTER=null,SHARDS=null;
const PAGE={x:540,y:1190,rot:-.03,w:860,h:1010},CUT0=.42,CUT1=3.18,FALL=3.22,PIN=53.2,SIN=53.5;
// ---------- bladsiden, som babyen klippes ud af (intro + loop) ----------
function buildPage(){const k=1.5,w=PAGE.w,h=PAGE.h,cv=FIN.mk(w*k,h*k),x=cv.getContext('2d');x.scale(k,k);
 x.fillStyle='#efe9dc';x.fillRect(0,0,w,h);x.globalAlpha=.18;x.globalCompositeOperation='multiply';x.drawImage(FIN.noise(w,h,3,12),0,0,w,h);x.globalCompositeOperation='source-over';x.globalAlpha=1;
 x.drawImage(TEX.baby,50,40,760,760*683/1024);
 x.fillStyle='#141414';x.font='900 66px PF';x.fillText('Nyfødt',50,628);x.fillStyle='#c3242c';x.fillRect(50,644,90,7);
 x.fillStyle='#333';x.font='24px SE';x.fillText('Han kom til verden helt uden manual.',50,684);
 const r=R(6);x.fillStyle='rgba(40,40,40,.55)';for(let col=0;col<3;col++)for(let i=0;i<9;i++){const lw=230-(i===8?r()*120:r()*18);x.fillRect(50+col*258,712+i*27,lw,9)}
 x.fillStyle='#141414';x.font='700 22px SM';x.textAlign='right';x.fillText('6',w-44,h-26);x.textAlign='left';x.font='18px SE';x.fillText('SIDE',w-128,h-27);
 PAGEC=cv;
 // samme side med hul, hvor klistermærket sad (den del falder væk efter klippet)
 const hc=FIN.mk(w*k,h*k),y=hc.getContext('2d');y.drawImage(cv,0,0);y.scale(k,k);y.globalCompositeOperation='destination-out';const B=babyRel();y.translate(w/2+B.cx,h/2+B.cy);y.drawImage(IMG.baby,-B.w/2,-B.h/2,B.w,B.h);PAGEH=hc}
function babyRel(){const m=META.baby,kk=760/1024,w=m.w/m.sc*kk,h=m.h/m.sc*kk,x0=-380+m.off[0]*kk,y0=-465+m.off[1]*kk;return{cx:x0+w/2,cy:y0+h/2,w,h,x0,y0,kk}}
function pageToWorld(px,py){const c=Math.cos(PAGE.rot),s=Math.sin(PAGE.rot);return[PAGE.x+px*c-py*s,PAGE.y+px*s+py*c]}
function contourPts(){const m=META.baby,B=babyRel();return m.contour.map(p=>[B.x0+p[0]/m.sc*B.kk,B.y0+p[1]/m.sc*B.kk])}
let CPTS=null,CLEN=null;
function scissorsPose(u){const n=CPTS.length,f=cl(u)*(n-1),i=Math.min(n-2,Math.floor(f)),q=f-i,p=[lerp(CPTS[i][0],CPTS[i+1][0],q),lerp(CPTS[i][1],CPTS[i+1][1],q)];
 const j=Math.min(n-1,i+3),h=Math.max(0,i-3),an=Math.atan2(CPTS[j][1]-CPTS[h][1],CPTS[j][0]-CPTS[h][0]);const [wx,wy]=pageToWorld(p[0],p[1]);return{x:wx,y:wy,rot:an+PAGE.rot,idx:f}}
function pageState(t){if(t<FALL)return{dx:0,dy:0,rot:0,a:1,hole:false};if(t<4)return{dx:-60*ei(lin(t,FALL,3.75)),dy:1500*ei(lin(t,FALL,3.75)),rot:-.35*ei(lin(t,FALL,3.75)),a:1,hole:true,gone:t>3.75};
 if(t>=PIN){const e=eo(lin(t,PIN,53.95));return{dx:0,dy:1500*(1-e),rot:.25*(1-e),a:1,hole:false}}return null}
function drawUnder(t){const ps=pageState(t);
 if(ps&&!ps.gone){X.save();X.translate(PAGE.x+ps.dx,PAGE.y+ps.dy);X.rotate(PAGE.rot+ps.rot);X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=26*SC;X.shadowOffsetX=10*SC;X.shadowOffsetY=18*SC;
  const pc=ps.hole?PAGEH:PAGEC;X.drawImage(pc,-PAGE.w/2,-PAGE.h/2,PAGE.w,PAGE.h);X.shadowColor='transparent';
  // klippelinjen bag saksen
  if(!ps.hole&&t>CUT0&&t<PIN){const u=lin(t,CUT0,CUT1),n=Math.floor(u*(CPTS.length-1));if(n>0){X.lineCap='round';X.lineJoin='round';X.beginPath();for(let i=0;i<=n;i++){const p=CPTS[i];i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])}
   X.strokeStyle='rgba(20,20,20,.55)';X.lineWidth=5;X.stroke();X.strokeStyle='#fbf8f0';X.lineWidth=2.4;X.stroke()}}
  X.restore()}
 drawChart(t)}
function drawOver(t){// saksen
 let p=null,a=1;if(t<CUT1+.4){const u=lin(t,CUT0,CUT1);p=scissorsPose(u);const sn=t>CUT0&&t<CUT1?Math.sin(t*TAU*7)*.07:0;p.rot+=sn;if(t>CUT1){const v=ei(lin(t,CUT1,CUT1+.4));p.x+=900*v;p.y-=300*v;p.rot+=.6*v}}
 else if(t>=SIN){const e=eo(lin(t,SIN,54.2)),p0=scissorsPose(0);p={x:p0.x+900*(1-e),y:p0.y-260*(1-e),rot:p0.rot+.7*(1-e)}}
 if(p){const w=360;X.save();X.globalAlpha=a;X.translate(p.x,p.y);X.rotate(p.rot);X.translate(-.12*w,0);sprite('saks',w,{lift:.25});X.restore()}}
// ---------- tegnede rekvisitter ----------
function rrect(x,y,w,h,r){X.beginPath();X.roundRect(x,y,w,h,r)}
function boardDraw(w,h,t,lines){const f=26;X.save();X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=24*SC;X.shadowOffsetX=10*SC;X.shadowOffsetY=18*SC;rrect(-w/2-f-10,-h/2-f-10,w+2*f+20,h+2*f+20,10);X.fillStyle=WHITE;X.fill();X.restore();
 const g=X.createLinearGradient(0,-h/2-f,0,h/2+f);g.addColorStop(0,'#8a5a32');g.addColorStop(.5,'#6b4122');g.addColorStop(1,'#7b4c2a');rrect(-w/2-f,-h/2-f,w+2*f,h+2*f,8);X.fillStyle=g;X.fill();
 X.drawImage(TEX.tavle,-w/2,-h/2,w,h);X.fillStyle='rgba(20,30,28,.25)';X.fillRect(-w/2,-h/2,w,h);X.fillStyle='#5a361b';X.fillRect(-w*.42,h/2+f-8,w*.84,18);X.fillStyle='#f4f1e8';X.fillRect(-w*.2,h/2+f-18,70,12);
 for(const L of lines){const u=lin(t,L.t,L.t+(L.d||.4));if(u<=0)continue;X.save();X.globalAlpha*=.92;writeOn(L.s,L.x,L.y,L.font||'86px CB','#f3f1ea',u,L.rot||0);X.restore()}}
function brickDraw(w){const h=w*.52;X.save();X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=12*SC;X.shadowOffsetX=5*SC;X.shadowOffsetY=9*SC;rrect(-w/2,-h/2,w,h,6);X.fillStyle='#b48a58';X.fill();X.restore();
 X.save();rrect(-w/2,-h/2,w,h,6);X.clip();X.drawImage(TEX.pap,-w/2,-h/2,w,h);X.fillStyle='rgba(120,80,40,.45)';X.fillRect(-w*.08,-h/2,w*.16,h);X.fillRect(-w/2,-h*.08,w,h*.16);X.restore();
 txt('1 KG',w*.28,h*.36,`${w*.17}px PM`,'#141414')}
function hoopDraw(r,t,tw){X.save();X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=20*SC;X.shadowOffsetX=8*SC;X.shadowOffsetY=14*SC;circ(0,0,r+22);X.fillStyle='#c99c5e';X.fill();X.restore();
 circ(0,0,r);X.fillStyle='#f1ebdd';X.fill();X.save();circ(0,0,r);X.clip();X.fillStyle='rgba(80,70,50,.13)';for(let y=-r;y<r;y+=9)for(let x=-r;x<r;x+=9)X.fillRect(x,y,2,2);X.restore();
 circ(0,0,r+11);X.strokeStyle='#a87a40';X.lineWidth=7;X.stroke();X.fillStyle='#8a6232';X.fillRect(-14,-r-44,28,26);
 const st=(s,y,col,fs)=>{X.save();X.font=`700 ${fs}px SM`;X.textAlign='center';X.fillStyle=col;X.setLineDash([3,2]);X.strokeStyle=col;X.lineWidth=1;X.fillText(s,0,y);X.restore()};
 st('VERDENS',-r*.42,'#2a4c9c',r*.2);st('BEDSTE',-r*.12,'#2a4c9c',r*.24);st('BARNEBARN',r*.56,'#2a4c9c',r*.17);X.save();X.translate(0,r*.76);X.scale(.5,.5);X.fillStyle='#c71f24';X.beginPath();heartPts(0,0,r*.24).forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.fill();X.restore();
 const u=lin(t,tw,tw+.16);if(u>0){markerPath([[-r*.5,-r*.2],[-r*.1,-r*.18],[r*.52,-r*.23]],u,r*.075,RED);markerPath([[-r*.48,-r*.11],[r*.5,-r*.16]],lin(t,tw+.08,tw+.2),r*.06,RED)}
 writeOn('VÆRSTE',0,r*.3,`${r*.3}px PM`,RED,lin(t,tw+.12,tw+.4),-.08)}
function boxDraw(w,t,tTape,tLab){const h=w*.6,dx=w*.2,dy=-w*.17;X.save();X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=24*SC;X.shadowOffsetX=10*SC;X.shadowOffsetY=18*SC;X.fillStyle='#a77d4c';X.fillRect(-w/2,-h/2,w,h);X.restore();
 const face=(pts,shade)=>{X.save();X.beginPath();pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.clip();X.drawImage(TEX.pap,-w/2-10,-h/2+dy-10,w+dx+20,h-dy+20);X.fillStyle=shade;X.fillRect(-w,-w,w*3,w*3);X.restore()};
 face([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],'rgba(0,0,0,0)');face([[-w/2,-h/2],[-w/2+dx,-h/2+dy],[w/2+dx,-h/2+dy],[w/2,-h/2]],'rgba(255,240,210,.22)');face([[w/2,-h/2],[w/2+dx,-h/2+dy],[w/2+dx,h/2+dy],[w/2,h/2]],'rgba(0,0,0,.3)');
 const u=lin(t,tTape,tTape+.3);if(u>0){X.save();X.globalAlpha*=.88;X.fillStyle='#8a5e2c';const a=[-w/2+dx/2-10,-h/2+dy/2],b=[w/2+dx/2+10,-h/2+dy/2];X.beginPath();X.moveTo(a[0],a[1]-16);X.lineTo(lerp(a[0],b[0],u),lerp(a[1],b[1],u)-16);X.lineTo(lerp(a[0],b[0],u),lerp(a[1],b[1],u)+16);X.lineTo(a[0],a[1]+16);X.fill();
  if(u>=1){X.fillRect(-w/2-6,-h/2-2,w*.1,h*.36)}X.restore()}
 const q=lin(t,tLab,tLab+.14);if(q>0){X.save();X.translate(-w*.12,h*.08);X.rotate(-.04);const s=lerp(1.5,1,eo(q));X.scale(s,s);X.globalAlpha*=cl(q*4);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=8*SC;X.shadowOffsetY=5*SC;X.fillStyle='#fbfaf6';X.fillRect(-w*.26,-h*.26,w*.52,h*.52);X.shadowColor='transparent';
  txt('FRAGT',-w*.22,-h*.12,`700 ${w*.07}px SM`,'#141414',{al:'left'});txt('UPS',w*.22,-h*.12,`${w*.075}px AN`,'#5a3a1a',{al:'right'});const r=R(77);for(let i=0;i<34;i++){X.fillStyle='#141414';X.fillRect(-w*.22+i*w*.0128,-h*.06,(r()<.5?1:2.6),h*.2)}txt('MODTAGER: DIG',-w*.22,h*.22,`${w*.04}px SE`,'#141414',{al:'left'});X.restore()}}
function slabDraw(w){const h=250;X.save();X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=26*SC;X.shadowOffsetY=20*SC;X.beginPath();X.moveTo(-w/2+50,-h/2);X.lineTo(w/2-50,-h/2);X.lineTo(w/2,h/2);X.lineTo(-w/2,h/2);X.closePath();X.fillStyle='#4a2a14';X.fill();X.restore();
 X.save();X.beginPath();X.moveTo(-w/2+50,-h/2);X.lineTo(w/2-50,-h/2);X.lineTo(w/2,h/2);X.lineTo(-w/2,h/2);X.closePath();X.clip();X.drawImage(TEX.bardisk,-w/2,-h/2-60,w,h+120);X.fillStyle='rgba(30,12,4,.35)';X.fillRect(-w/2,-h/2,w,h);X.restore();
 X.fillStyle='#2e170a';X.fillRect(-w/2,h/2,w,44);X.fillStyle='rgba(255,220,170,.18)';X.fillRect(-w/2,h/2,w,4)}
function rolledNote(w){const h=w*.17;X.save();X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=10*SC;X.shadowOffsetY=8*SC;rrect(-w/2,-h/2,w,h,h/2);X.fillStyle='#c8553f';X.fill();X.restore();X.save();rrect(-w/2,-h/2,w,h,h/2);X.clip();X.drawImage(NOTE[1000],-w/2,-h*1.6,w,h*3.2);
 const g=X.createLinearGradient(0,-h/2,0,h/2);g.addColorStop(0,'rgba(0,0,0,.45)');g.addColorStop(.35,'rgba(255,255,255,.25)');g.addColorStop(.6,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.5)');X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);X.restore();
 X.beginPath();X.ellipse(w/2-h*.2,0,h*.22,h/2,0,0,TAU);X.fillStyle='#e9b9a6';X.fill();X.strokeStyle='#7d2a1c';X.lineWidth=1.5;X.beginPath();for(let i=0;i<30;i++){const a=i*.6,rr=i/30*h*.45;X.lineTo(w/2-h*.2+Math.cos(a)*rr*.45,Math.sin(a)*rr)}X.stroke()}
function bookDraw(w){const h=w*1.45;X.save();X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=20*SC;X.shadowOffsetX=8*SC;X.shadowOffsetY=14*SC;X.fillStyle='#ece5d3';X.fillRect(-w/2,-h/2,w,h);X.restore();
 X.fillStyle='rgba(0,0,0,.12)';X.fillRect(-w/2,-h/2,w*.06,h);X.save();X.globalAlpha=.15;X.globalCompositeOperation='multiply';X.fillStyle=NOISEP;X.fillRect(-w/2,-h/2,w,h);X.restore();
 txt('YAHYA',0,-h*.24,`${w*.27}px AN`,'#141414',{ls:2});txt('HASSAN',0,-h*.04,`${w*.27}px AN`,'#141414',{ls:2});txt('DIGTE',0,h*.38,`700 ${w*.08}px SM`,'#c3242c',{ls:4});X.fillStyle='#141414';X.fillRect(-w*.3,h*.05,w*.6,4)}
function glassesDraw(s){X.save();X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=8*SC;X.shadowOffsetY=6*SC;X.strokeStyle='#121212';X.lineWidth=s*.11;X.fillStyle='rgba(190,220,235,.35)';
 rrect(-s*.95,-s*.3,s*.8,s*.58,s*.16);X.fill();X.stroke();rrect(s*.15,-s*.3,s*.8,s*.58,s*.16);X.fill();X.stroke();X.beginPath();X.moveTo(-s*.15,-s*.08);X.quadraticCurveTo(0,-s*.2,s*.15,-s*.08);X.stroke();
 X.lineWidth=s*.07;X.beginPath();X.moveTo(-s*.95,-s*.2);X.lineTo(-s*1.25,-s*.28);X.moveTo(s*.95,-s*.2);X.lineTo(s*1.25,-s*.28);X.stroke();X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=3;X.beginPath();X.moveTo(-s*.75,-s*.16);X.lineTo(-s*.55,-s*.16);X.moveTo(s*.35,-s*.16);X.lineTo(s*.55,-s*.16);X.stroke();X.restore()}
function starPath(rx,ri,n,seed){const r=R(seed),o=[];for(let i=0;i<=n*2;i++){const a=i/(n*2)*TAU,rr=(i%2?ri:rx)*(1+(r()-.5)*.25);o.push([Math.cos(a)*rr,Math.sin(a)*rr])}return o}
function burst(x,y,s,u,word,seed){if(u<=0)return;const e=eb(u,2);X.save();X.translate(x,y);X.scale(e,e);X.rotate(-.1);X.beginPath();starPath(s,s*.55,11,seed).forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=10*SC;X.shadowOffsetY=6*SC;X.fillStyle=RED;X.fill();X.shadowColor='transparent';X.lineWidth=6;X.strokeStyle=WHITE;X.stroke();if(word)txt(word,0,s*.2,`${s*.62}px BG`,WHITE,{stroke:INK,sw:8,ls:2});X.restore()}
function planeDraw(s){X.save();X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=10*SC;X.shadowOffsetY=10*SC;X.fillStyle='#f4f1e8';X.beginPath();X.moveTo(s,0);X.lineTo(-s,-s*.55);X.lineTo(-s*.55,0);X.closePath();X.fill();X.shadowColor='transparent';
 X.fillStyle='#d9d3c4';X.beginPath();X.moveTo(s,0);X.lineTo(-s*.55,0);X.lineTo(-s*.8,s*.32);X.closePath();X.fill();X.strokeStyle='rgba(0,0,0,.2)';X.lineWidth=1.5;X.beginPath();X.moveTo(s,0);X.lineTo(-s*.55,0);X.stroke();X.restore()}
function posterDraw(w,h,t){const r=R(19);X.save();X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=26*SC;X.shadowOffsetX=10*SC;X.shadowOffsetY=18*SC;X.beginPath();X.moveTo(-w/2,-h/2+14);for(let i=0;i<=30;i++)X.lineTo(-w/2+i*w/30,-h/2+(r()*22));X.lineTo(w/2,h/2);X.lineTo(-w/2,h/2);X.closePath();X.fillStyle='#ece2c8';X.fill();X.restore();
 X.save();X.clip();X.globalAlpha=.22;X.globalCompositeOperation='multiply';X.fillStyle=NOISEP;X.fillRect(-w/2,-h/2,w,h);X.restore();
 const P=POSTER,k=w/760;X.save();X.scale(k,k);P.head.rows.forEach(rw=>rw.items.forEach(it=>it.chips.forEach(c=>drawChip(c,it.x0+c.x-540,rw.y-P.head.top-h/k/2+40,0,1,1))));
 X.fillStyle='#1b1b1b';X.fillRect(-250,-h/k/2+190,500,400);X.save();X.beginPath();X.rect(-250,-h/k/2+190,500,400);X.clip();X.translate(0,-h/k/2+410);sprite('ulv',380,{});X.restore();
 X.strokeStyle='#1b1b1b';X.lineWidth=6;X.strokeRect(-250,-h/k/2+190,500,400);
 P.dus.rows.forEach(rw=>rw.items.forEach(it=>it.chips.forEach(c=>drawChip(c,it.x0+c.x-540,rw.y-P.dus.top-h/k/2+640,0,1,1))));
 txt('MEST EFTERSØGTE · MESTERSKYTTE',0,h/k/2-120,'30px SE','#1b1b1b',{ls:1});txt('KONTAKT POLITIET – NÆRM DIG IKKE',0,h/k/2-72,'24px SE','#5a1a14',{ls:1});X.restore()}
function holes(t,list,s=1){for(const [th,ox,oy] of list){if(t<th)continue;const u=lin(t,th,th+.06);X.save();X.translate(ox,oy);X.scale(s,s);X.fillStyle='rgba(240,232,214,.95)';circ(0,0,15*u);X.fill();X.fillStyle='#0c0c0c';circ(0,0,10*u);X.fill();
 X.strokeStyle='rgba(20,20,20,.7)';X.lineWidth=1.6;const r=R(Math.round(th*100));for(let i=0;i<5;i++){const a=r()*TAU,l=14+r()*16;X.beginPath();X.moveTo(Math.cos(a)*10,Math.sin(a)*10);X.lineTo(Math.cos(a)*(10+l)*u,Math.sin(a)*(10+l)*u);X.stroke()}X.restore()}}
function glint(x,y,s,a=1){if(s<=0)return;X.save();X.globalAlpha*=a;X.translate(x,y);X.fillStyle='#fffbe8';X.shadowColor='rgba(255,240,180,.9)';X.shadowBlur=14*SC;X.beginPath();for(let i=0;i<8;i++){const an=i/8*TAU,rr=i%2?s*.14:s;X.lineTo(Math.cos(an)*rr,Math.sin(an)*rr)}X.closePath();X.fill();X.restore()}
function drawChart(t){const t0=22.45,t1=24.85;if(t<t0||t>t1+.3)return;const a=1-lin(t,t1,t1+.3);X.save();X.globalAlpha*=a*.85;for(let i=0;i<11;i++){const y=900+i*80,u=lin(t,t0+i*.02,t0+i*.02+.22);if(u<=0)continue;
 X.fillStyle='rgba(246,243,236,.75)';X.fillRect(90,y-(i%2?1:2),900*u,i%2?2:4);if(i%2===0&&u>.5)txt(String(200-i*10),68,y+9,'26px PM','rgba(246,243,236,.85)')}X.restore()}
function lightning(x,y,s,u,rot){const p=[[0,-s],[-s*.35,-s*.05],[s*.1,-s*.1],[-s*.3,s],[s*.4,-s*.25],[-s*.05,-s*.2],[s*.3,-s]].map(([a,b])=>[x+a*Math.cos(rot)-b*Math.sin(rot),y+a*Math.sin(rot)+b*Math.cos(rot)]);markerPath(p,u,9,RED)}
function spiralPts(cx,cy,r0,turns){const o=[];for(let i=0;i<=120;i++){const q=i/120,a=q*turns*TAU,rr=r0*q;o.push([cx+Math.cos(a)*rr,cy+Math.sin(a)*rr])}return o}
// ---------- kamera-effekter ----------
function camFx(t){let rot=0,z=1,dx=0,dy=0;const u=lin(t,38.07,38.95);if(u>0&&u<1){rot+=.2*Math.sin(PI*u)*Math.sin(u*TAU*1.5);z*=1+.1*Math.sin(PI*u)}
 const p=lin(t,35.19,35.5);if(p>0&&p<1)z*=1+.05*Math.sin(PI*p);return{rot,z,dx,dy}}
// ---------- outro ----------
let CTA=[];
function drawCTA(t){for(const c of CTA){if(t<c.t-.1||t>53.1)continue;const ex=lin(t,52.72+c.k*.04,53.05+c.k*.04),u=eo(lin(t,c.t,c.t+.14));if(u<=0)continue;const rw=c.b.rows[0],x=rw.items[0].x0-62,y=rw.y;
  X.save();X.translate(x+ex*900,y-ex*400);X.rotate(-.06+ex*2+(1-u)*.4);const s=lerp(1.6,1,u);X.scale(s,s);X.globalAlpha*=cl(u*4)*(1-ex);X.beginPath();starPath(48,44,6,c.k+3).forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();
  X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=8*SC;X.shadowOffsetY=5*SC;X.fillStyle=WHITE;X.fill();X.shadowColor='transparent';X.fillStyle=RED;X.strokeStyle=RED;X.lineWidth=7;X.lineCap='round';X.lineJoin='round';
  if(c.k===0){X.beginPath();heartPts(0,4,30).forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.fill()}else if(c.k===1){circ(0,0,24);X.stroke();X.beginPath();X.moveTo(-12,0);X.lineTo(12,0);X.moveTo(0,-12);X.lineTo(0,12);X.stroke()}
  else{X.beginPath();X.moveTo(-26,-18);X.lineTo(26,-18);X.lineTo(26,12);X.lineTo(-2,12);X.lineTo(-14,26);X.lineTo(-12,12);X.lineTo(-26,12);X.closePath();X.stroke()}X.restore()}}
// ---------- tidslinjen ----------
function buildScenes(){ITEMS=[];DOODLES=[];RAIN=[];SHK=[];EXTRA_TEXT=[];CTA=[];
 buildPage();CPTS=contourPts();ACC=BEATS.filter((b,i)=>i%4===3);
 const B=babyRel(),[bx,by]=pageToWorld(B.cx,B.cy);
 const I=o=>{ITEMS.push(o);if(o.sh)SHK.push([o.t0,o.sh]);return o},D=(t0,draw,o={})=>DOODLES.push(Object.assign({t0,draw},o)),S=(t,a)=>SHK.push([t,a]);
 // INTRO: titel klippet ud
 EXTRA_TEXT.push({words:[{w:'UKENDT',t:.556},{w:'KUNSTNER',t:.85,after:true},{w:'SPOR',t:1.688,key:true},{w:'6',t:2.254,key:true,red:true}],seed:91,top:TEXTTOP,t0:.556,t1:3.45,seed2:1,dir:1});
 // 0–1 babyen (hovedpersonen) fra bladsiden til dørtrinnet og startstregen
 I({im:'baby',x:bx,y:by,w:B.w,rot:PAGE.rot,t0:FALL,inn:'none',t1:11.5,out:'l',z:5,
  kf:[[3.52,bx,by,B.w,PAGE.rot],[3.98,540,1200,660,.02],[5.3,540,1200,660,.02],[5.62,400,1330,540,-.05],[8.25,400,1330,540,-.05],[8.95,560,1466,250,.03],[10.8,560,1466,250,.03],[11.05,360,1450,300,-.02]],
  wob:[4.0,6.56,7.70,10.23],mot:t=>({lift:.45*Math.sin(PI*lin(t,FALL,3.75))+.25*Math.sin(PI*lin(t,3.52,3.98))+.25*Math.sin(PI*lin(t,8.25,8.95))})});
 S(4.0,7);D(4.0,u=>markerPath(circlePts(540,1200,390,330,1.1,70,4),u,11),{dur:.3,t1:5.3});
 D(4.12,u=>writeOn('0 ÅR',800,980,'70px PM',WHITE,u,-.18),{dur:.25,t1:5.3});
 // yeah ×4
 I({im:'sutsko',x:790,y:1580,w:380,rot:.1,t0:5.44,inn:'drop',sh:8,t1:7.95,out:'r',z:4,wob:[7.17]});
 S(6.56,5);S(7.17,5);S(7.70,6);
 D(6.56,u=>{for(let i=0;i<3;i++){const a=-2.2+i*.5;markerPath([[400+Math.cos(a)*300,1130+Math.sin(a)*300],[400+Math.cos(a)*390,1130+Math.sin(a)*390]],u,9)}},{dur:.12,t1:8.1});
 D(7.70,u=>{for(let i=0;i<3;i++){const a=-1.1+i*.45;markerPath([[400+Math.cos(a)*300,1200+Math.sin(a)*300],[400+Math.cos(a)*390,1200+Math.sin(a)*390]],u,9)}},{dur:.12,t1:8.1});
 // 2 efterladt på et dørtrin med et smørret grin
 I({im:'doer',x:540,y:1170,w:560,t0:8.3,inn:'up',sh:9,t1:10.85,out:'u',z:1});
 D(9.09,u=>{const p=arrowPts(900,1270,700,1450,.25);markerPath(p,u,10);arrowHead(p,u,10,RED)},{dur:.2,t1:10.85});
 D(9.15,u=>writeOn('HER!',905,1235,'72px PM',WHITE,u,-.12),{dur:.2,t1:10.85});
 D(10.23,u=>{markerPath([[503,1386],[488,1338],[523,1375]],u,9);markerPath([[575,1380],[598,1334],[606,1378]],lin(u,.3,1),9);
  markerPath([[678,1490],[730,1470],[722,1520],[770,1500],[760,1470],[792,1488],[768,1514]],lin(u,.45,1),8);writeOn('hehe',760,1360,'58px PM',WHITE,lin(u,.5,1),-.1)},{dur:.4,t1:10.85});
 // 3 var det klart fra start
 D(10.88,u=>{markerPath([[110,1650],[520,1644],[970,1652]],u,10,WHITE);const q=lin(u,.5,1);if(q<=0)return;X.save();X.globalAlpha*=q;X.fillStyle=WHITE;
  for(let i=0;i<4;i++)for(let j=0;j<2;j++)if((i+j)%2===0)X.fillRect(866+i*22,1560+j*22,22,22);X.strokeStyle=WHITE;X.lineWidth=6;X.beginPath();X.moveTo(862,1650);X.lineTo(862,1556);X.stroke();X.restore()},{dur:.22,t1:11.5});
 D(11.02,u=>writeOn('START',640,1730,'80px PM',WHITE,u,-.04),{dur:.18,t1:11.5});
 I({im:'sutsko',x:690,y:1560,w:300,rot:-.06,t0:11.1,inn:'drop',sh:7,t1:11.55,out:'r',z:4,seed:3});
 // 4 penge ... kaffebar
 RAIN.push({t0:12.42,t1:13.15,n:17,seed:5});S(12.51,5);
 I({im:'espresso',x:560,y:1330,w:520,t0:12.95,inn:'r',t1:13.7,out:'l',z:3,wob:[13.08]});
 D(13.08,u=>{markerPath([[320,1100],[800,1560]],cl(u*2),16);markerPath([[800,1100],[320,1560]],cl(u*2-1),16)},{dur:.2,t1:13.7});S(13.08,6);
 // 5 karatespark lige i fjæset på det smarte barn i børnehaveklassen
 I({im:'karate',x:390,y:1300,w:620,mir:true,t0:13.78,inn:'l',sh:10,t1:16.6,out:'l',z:6,wob:[14.69]});
 I({draw:(t,s)=>glassesDraw(110),x:800,y:1060,w:1,t0:14.69,inn:'none',t1:15.45,out:'fade',z:7,mot:t=>{const q=Math.max(0,t-14.69);return{dx:430*q,dy:-650*q+900*q*q,rot:8*q}}});
 D(14.69,u=>burst(760,1075,120,u,'POW!',3),{dur:.16,t1:15.25});S(14.69,13);
 I({draw:(t,s)=>boardDraw(440,320,t,[{s:'0.B',x:-110,y:-40,t:15.95,d:.2,font:'110px CB'},{s:'2+2=5',x:0,y:95,t:16.1,d:.25,font:'76px CB',rot:-.05}]),x:735,y:1440,w:1,rot:.04,t0:15.91,inn:'up',sh:8,t1:16.6,out:'u',z:2});
 // 6 støder massen som en gammel far
 const vognMot=t=>({dy:-Math.abs(Math.sin(t*TAU*1.6))*7,rot:Math.sin(t*3.2)*.025});
 I({im:'barnevogn',x:560,y:1340,w:600,t0:16.8,inn:'r',sh:6,t1:18.35,out:'r',z:3,mot:vognMot});
 [[17.03,500,1200,-.12],[17.15,640,1185,.1],[17.27,575,1130,.02]].forEach(([tt,x,y,r],i)=>I({draw:()=>brickDraw(170),x,y,w:1,rot:r,t0:tt,inn:'drop',sh:4,t1:18.35,out:'r',z:4,mot:vognMot,seed:20+i}));
 D(17.89,u=>{markerPath([[250,1640],[262,1300],[270,1180],[300,1150],[330,1170]],u,11,WHITE);const q=lin(u,.4,1);if(q>0){X.save();X.globalAlpha*=q;X.translate(290,1035);X.rotate(-.15);X.fillStyle='#6b5a46';X.beginPath();X.ellipse(0,0,95,34,0,PI,TAU);X.fill();X.fillRect(-95,-6,200,16);X.strokeStyle=WHITE;X.lineWidth=5;X.stroke();X.restore()}
  writeOn('morfar-stil',300,960,'56px PM',WHITE,lin(u,.5,1),-.1)},{dur:.35,t1:18.35});
 // 7 det smarte var ... harakat
 [[18.5,-200,980,.15],[18.78,1300,1120,-.1]].forEach(([tt,x0,y0,rr],i)=>I({draw:()=>planeDraw(70),x:x0,y:y0,w:1,rot:rr+(i?PI:0),t0:tt,inn:'none',t1:tt+1.15,out:'fade',z:7,mot:t=>{const q=t-tt;return{dx:(i?-1:1)*1300*q,dy:-120*q+Math.sin(q*6)*40,rot:Math.sin(q*6)*.12}}}));
 SHARDS=(()=>{const r=R(8),o=[];const n=9;for(let i=0;i<n;i++){const a0=i/n*TAU+(r()-.5)*.3,a1=(i+1)/n*TAU+(r()-.5)*.3;o.push({pts:[[0,0],[Math.cos(a0)*600,Math.sin(a0)*600],[Math.cos((a0+a1)/2)*640,Math.sin((a0+a1)/2)*640],[Math.cos(a1)*600,Math.sin(a1)*600]],a:(a0+a1)/2,sp:500+r()*500,rs:(r()-.5)*6})}return o})();
 I({draw:(t,s)=>{const w=s.w;if(t<19.88){sprite('kage',w,{lift:s.lift});return}const q=t-19.88;for(const sh of SHARDS){X.save();X.translate(Math.cos(sh.a)*sh.sp*q,Math.sin(sh.a)*sh.sp*q+700*q*q);X.rotate(sh.rs*q);X.beginPath();sh.pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.clip();sprite('kage',w,{lift:.3});X.restore()}},
  x:540,y:1330,w:560,t0:18.72,inn:'drop',sh:8,t1:20.15,out:'fade',z:3});
 D(19.88,u=>burst(540,1330,170,u,'',9),{dur:.14,t1:20.2});S(19.88,14);
 // 8 lærerne: "Hvad laver du?" – "Hvabehar?"
 I({draw:(t,s)=>boardDraw(820,500,t,[{s:'Hvad laver du?!',x:0,y:30,t:20.86,d:.45,font:'118px CB',rot:-.03}]),x:540,y:1210,w:1,rot:-.02,t0:20.3,inn:'up',sh:9,t1:22.42,out:'u',z:2});
 I({im:'baby',x:300,y:1650,w:330,t0:22.08,inn:'pop',sh:5,t1:24.85,out:'blow',z:6,kf:[[22.45,300,1650,330,0],[22.75,300,1330,430,-.02]],wob:[22.92,23.86],seed:44});
 I({draw:(t,s)=>{X.save();X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=12*SC;X.shadowOffsetY=8*SC;X.fillStyle=WHITE;X.beginPath();X.ellipse(0,0,230,95,0,0,TAU);X.fill();X.beginPath();X.moveTo(-150,50);X.lineTo(-240,130);X.lineTo(-90,70);X.fill();X.restore();txt('Hvabehar?',0,22,'64px PM',INK)},x:660,y:1500,w:1,rot:-.05,t0:22.13,inn:'pop',t1:22.46,out:'fade',z:8});
 // 9 jeg sværger … ikke mig … min kammerat (konfrontation med højdemål)
 I({im:'karate',x:770,y:1290,w:520,t0:22.75,inn:'r',sh:7,t1:24.85,out:'blow',z:5});
 D(23.86,u=>{writeOn('IKKE MIG',300,990,'64px PM',WHITE,u,-.06);markerPath([[160,1010],[440,1004]],lin(u,.6,1),8)},{dur:.3,t1:24.85});
 D(24.42,u=>{markerPath(circlePts(830,1020,150,140,1.1,50,7),u,10);const p=arrowPts(560,940,700,1000,-.3);markerPath(p,lin(u,.3,1),10);arrowHead(p,lin(u,.3,1),10,RED);writeOn('HAM!',520,900,'76px PM',RED,lin(u,.5,1),-.1)},{dur:.35,t1:24.85});S(24.42,6);
 // 10 mormor: verdens værste barnebarn
 I({im:'mormor',x:540,y:1180,w:430,t0:25.2,inn:'up',sh:8,t1:27.15,out:'blow',z:3,wob:[25.5]});
 I({im:'tekande',x:230,y:1590,w:330,rot:-.08,t0:25.45,inn:'l',sh:5,t1:27.15,out:'blow',z:4});
 I({draw:(t,s)=>hoopDraw(205,t,26.37),x:815,y:1590,w:1,rot:.06,t0:25.75,inn:'r',sh:5,t1:27.15,out:'blow',z:5});
 I({im:'baby',x:540,y:1730,w:230,t0:26.64,inn:'pop',sh:4,t1:27.15,out:'blow',z:6,seed:61});
 // 11 på rov med et strømdrevet apparat
 I({im:'ulv',x:540,y:1200,w:600,t0:27.8,inn:'l',sh:11,t1:31.6,out:'blow',z:3,kf:[[29.35,540,1200,600,0],[29.75,320,1300,450,-.04]],
  mot:t=>{const q=t-27.8;return q>0&&q<.6?{dx:Math.sin(q*80)*5*(1-q/.6),dy:Math.cos(q*70)*4*(1-q/.6)}:{}},
  fx:(t,s)=>{const q=lin(t,27.82,28.3);if(q>0&&q<1){const w=s.w,h=w*IMG.ulv.height/IMG.ulv.width;glint(-w*.06,-h*.12,40*Math.sin(PI*q));glint(w*.12,-h*.12,40*Math.sin(PI*q))}}});
 D(28.26,u=>{lightning(170,1420,110,u,-.2);lightning(920,1380,120,lin(u,.2,1),.25)},{dur:.25,t1:29.45});
 I({im:'motorsav',x:560,y:1640,w:720,rot:-.1,t0:28.96,inn:'drop',sh:14,t1:29.45,out:'r',z:5,
  mot:t=>t>28.96?{dx:Math.sin(t*95)*4.5,dy:Math.cos(t*83)*3.5}:{},
  fx:(t,s)=>{if(t<28.96)return;const w=s.w,h=w*IMG.motorsav.height/IMG.motorsav.width,r=R(3);for(let i=0;i<46;i++){const ph=r(),life=.5,q=((t-28.96)/life+ph)%1,a=PI*.85+(r()-.5)*.9,sp=200+r()*500;
   X.fillStyle=r()<.5?'#d9b98a':'#f0dcb4';X.globalAlpha=1-q;X.fillRect(-w*.46+Math.cos(a)*sp*q*life,h*.05+Math.sin(a)*sp*q*life+300*q*q*life,5+r()*6,3+r()*4)}X.globalAlpha=1}});
 // 12 mig og dødens engel – makkerpar
 I({im:'kranie',x:800,y:1640,w:270,rot:.08,t0:29.73,inn:'up',sh:7,t1:31.6,out:'blow',z:4});
 I({im:'engel',x:770,y:1180,w:440,t0:30.11,inn:'up',sh:8,t1:31.6,out:'blow',z:2});
 D(31.19,u=>markerPath(heartPts(545,1150,470),u,12),{dur:.45,t1:31.6});
 // 13 fanger, slagter, nakker, hakker
 I({im:'haandjern',x:540,y:1180,w:600,t0:32.01,inn:'drop',sh:11,t1:34.12,out:'blow',z:3,kf:[[32.4,540,1180,600,0],[32.6,300,990,390,-.22]]});
 I({im:'koed',x:700,y:1240,w:540,t0:32.53,inn:'drop',sh:12,t1:34.12,out:'blow',z:2,kf:[[32.95,700,1240,540,0],[33.15,780,1150,420,.07]]});
 const CH=[33.73,33.9,34.05];CH.forEach(c=>S(c,9));S(33.15,10);
 I({im:'slagterblok',x:690,y:1660,w:360,t0:33.55,inn:'up',sh:6,t1:34.12,out:'blow',z:3});
 I({im:'kniv',x:330,y:1420,w:120,rot:PI+.28,t0:33.15,inn:'stab',t1:34.12,out:'blow',z:6,kf:[[33.5,330,1420,120,PI+.28],[33.62,700,1330,120,PI/2+.12]],
  mot:t=>{if(t>33.15&&t<33.5){const q=t-33.15;return{rot:Math.sin(q*70)*.06*Math.exp(-q*8)}}let dy=0;for(const c of CH){if(t>c-.13&&t<=c)dy-=130*Math.sin(PI*lin(t,c-.13,c-.04)) }return{dy}}});
 D(33.73,u=>{for(let i=0;i<3;i++){const q=lin(u,i*.33,i*.33+.2);markerPath([[600+i*40,1385],[640+i*40,1420]],q,7)}},{dur:.45,t1:34.12});
 // 14 stopper ikke før jeg UPS fragter dig
 I({draw:(t,s)=>boxDraw(520,t,34.6,35.65),x:520,y:1380,w:1,rot:-.03,t0:34.35,inn:'drop',sh:9,t1:36.0,out:'u',z:3,wob:[35.65]});
 I({im:'ups',x:-350,y:1760,w:760,rot:-.42,t0:35.0,inn:'none',t1:35.95,out:'fade',z:6,mot:t=>{const q=eio(lin(t,35.0,35.95));return{dx:1750*q,dy:-1050*q,sc:1+.25*Math.sin(PI*q),lift:.6}}});
 S(35.19,6);S(35.65,6);
 // 15 tager streger i baren med Yahya Hassan
 I({draw:()=>slabDraw(900),x:540,y:1470,w:1,t0:36.2,inn:'up',sh:7,t1:38.88,out:'blow',z:1});
 D(36.5,u=>{const r=R(9);[[1395,370,690],[1445,345,680],[1495,365,705]].forEach(([y,x0,x1],i)=>{const q=lin(u,i*.25,i*.25+.5);if(q<=0)return;X.save();X.fillStyle='rgba(250,250,246,.95)';X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=4*SC;X.shadowOffsetY=2*SC;
  const xe=lerp(x0,x1,q);for(let k=x0;k<xe;k+=3){const hh=4+Math.sin(k*.08)*1.5+r()*2;X.fillRect(k,y-hh/2,3.4,hh)}for(let k=0;k<18;k++){X.fillRect(x0+r()*(xe-x0),y+(r()-.5)*22,2,2)}X.restore()})},{dur:.4,t1:38.88});
 I({draw:()=>rolledNote(240),x:800,y:1420,w:1,rot:-.32,t0:36.85,inn:'r',t1:38.88,out:'blow',z:4});
 I({draw:()=>bookDraw(330),x:790,y:1110,w:1,rot:.12,t0:37.62,inn:'drop',sh:8,t1:38.88,out:'blow',z:5});
 D(38.51,u=>markerPath(spiralPts(540,1200,330,3.2),u,11),{dur:.35,t1:38.88});
 // 17 ham der ejer bazaren
 I({im:'basar',x:540,y:1290,w:940,rot:-.04,t0:39.2,inn:'drop',sh:9,t1:40.6,out:'u',z:3,fx:(t,s)=>{const r=R(4);for(let i=0;i<7;i++){const t0=39.89+r()*.5,q=lin(t,t0,t0+.35);if(q>0&&q<1)glint((r()-.5)*s.w*.85,(r()-.5)*s.w*.3,46*Math.sin(PI*q))}}});
 D(39.89,u=>markerPath([[360,1100],[390,960],[460,1050],[540,930],[620,1050],[690,960],[720,1100],[360,1100]],u,12),{dur:.3,t1:40.6});
 // 18 løbe – vest og gøb
 I({im:'sko',x:540,y:1600,w:340,t0:41.0,inn:'none',t1:41.95,out:'fade',z:5,mot:t=>{const q=lin(t,41.0,41.9);return{dx:lerp(-950,950,q),dy:-Math.abs(Math.sin(q*PI*5))*110,rot:Math.sin(q*PI*10)*.16}}});
 D(41.05,(u,t)=>{const q=lin(t,41.0,41.9),x=lerp(-410,1490,q);for(let i=0;i<4;i++)markerPath([[x-220-i*10,1520+i*45],[x-420-i*30,1520+i*45]],1,8,WHITE,.8)},{dur:.01,t1:41.85});
 I({im:'vest',x:540,y:1290,w:600,t0:42.54,inn:'drop',sh:11,t1:43.08,out:'blow',z:3});
 I({im:'pistol',x:600,y:1380,w:470,rot:-.2,t0:42.78,inn:'drop',sh:13,t1:43.08,out:'blow',z:4});
 // 19 hvis ingen løslader den mest eftersøgte mesterskytte
 I({draw:(t,s)=>{const w=560,im=IMG.haandjern,h=w*im.height/im.width,q=t>43.37?eo(lin(t,43.37,43.8)):0;[-1,1].forEach(sd=>{X.save();X.translate(sd*420*q,-180*q);X.rotate(sd*.9*q);X.beginPath();sd<0?X.rect(-w/2-40,-h,w/2+40,h*2):X.rect(0,-h,w/2+40,h*2);X.clip();sprite('haandjern',w,{lift:.3*q});X.restore()})},
  x:540,y:1250,w:1,t0:43.12,inn:'pop',sh:6,t1:43.75,out:'fade',z:5});S(43.37,8);
 I({draw:(t,s)=>posterDraw(720,920,t),x:540,y:1345,w:1,rot:-.02,t0:44.2,inn:'up',sh:10,t1:52.7,out:'blow',z:2,kf:[[45.85,540,1345,1,-.02],[46.3,540,1000,1,-.02]],mot:t=>({sc:lerp(1,.78,eio(lin(t,45.85,46.3)))})});
 I({im:'skive',x:860,y:1765,w:230,rot:.08,t0:44.55,inn:'pop',sh:5,t1:45.85,out:'r',z:4,fx:t=>holes(t,[[44.76,0,0],[45.04,-18,12],[45.32,14,-16]])});
 I({im:'riffel',x:380,y:1800,w:640,rot:-.1,t0:44.76,inn:'drop',sh:14,t1:45.85,out:'l',z:6});S(45.04,6);S(45.32,6);
 // OUTRO: titel + LIKE / FØLG / SKRIV klippet ud
 EXTRA_TEXT.push({words:[{w:'UKENDT',t:46.1},{w:'KUNSTNER',t:46.25,after:true},{w:'SPOR',t:46.45,key:true},{w:'6',t:46.62,key:true,red:true}],seed:92,top:TEXTTOP,t0:46.1,t1:52.7,dir:1});
 [['LIKE','hvis den ramte',46.4],['FØLG','for mere',46.65],['SKRIV','hvad du synes',46.9]].forEach(([a,b,tt],k)=>{const ws=[{w:a,t:tt,key:true,red:k===0}].concat(b.split(' ').map((w,i)=>({w,t:tt+.1+i*.06})));
  const blk={words:ws,seed:200+k,top:1400+k*128,maxW:820,base:96,t0:tt,t1:52.72+k*.04,dir:1};EXTRA_TEXT.push(blk);CTA.push({k,t:tt,get b(){return BLOCKS.find(x=>x.seed===200+k)}})});
 EXTRA_TEXT.push({words:'og ønsk det næste nummer'.split(' ').map((w,i)=>({w,t:47.25+i*.06})),seed:210,top:1790,maxW:900,base:96,t0:47.25,t1:52.85,dir:1});
 SHK.sort((a,b)=>a[0]-b[0]);
 // plakaten: overskrift og dusør klippet ud
 const head=layoutBlock([{w:'EFTERLYST',key:true,red:true,t:0}],77,0,700,104);head.top=0;const dus=layoutBlock([{w:'DUSØR',key:true,t:0},{w:'1.000.000',key:true,t:0},{w:'KR',t:0}],78,0,700,70);dus.top=0;POSTER={head,dus}}
