// ===== S3  "Drengene de cuttede og solgt' kilogram" – bordet set oppefra =====
function sKilo(T,t){blit('table',0,0,1080,1920,()=>{X.fillStyle='#8d5d36';X.fillRect(0,0,1080,1920);X.strokeStyle='rgba(23,18,14,.45)';X.lineWidth=4;
  for(let i=0;i<26;i++){X.beginPath();for(let x=0;x<=1080;x+=30){const y=i*78+Math.sin(x*.006+i)*18+Math.sin(x*.02+i*3)*5;x?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()}
  htField(0,0,1080,1920,13,'rgba(23,18,14,.7)',(x,y)=>Math.hypot(x-540,y-1150)/900-.3);
  X.save();X.globalCompositeOperation='screen';const g=X.createRadialGradient(540,1150,60,540,1150,700);g.addColorStop(0,'rgba(255,220,120,.55)');g.addColorStop(1,'rgba(255,220,120,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()});
 const tc=wt(3,'cuttede'),ts=wt(3,'solgt'),tk=wt(3,'kilogram');X.save();X.translate(540,1290);X.scale(1.25,1.25);X.translate(-540,-1290);
 const away=eo(cl((T-ts)/.4));brick(700+away*420,1060-away*80,.12+away*.3,1);
 brick(360,1200,-.14,1,{cut:cl((T-tc)/.4)});
 // vægt med pakke
 const sx=740,sy=1560;rr(sx-190,sy-120,380,240,22,'#c4c7cf',{lw:8,shade:()=>{X.globalAlpha=.4;dots(INK,10,3,30,sx-190,sy+20,380,120)}});rr(sx-160,sy-100,320,150,14,'#dfe2e8',{lw:6});
 brick(sx,sy-30,.04,.82);rr(sx-130,sy+62,260,50,8,'#16222e',{lw:5});const on=T>tk-.45,v=on?Math.min(1,(T-tk+.45)/.45):0;
 X.font='44px LG';X.textAlign='center';X.textBaseline='middle';X.fillStyle=v>=1?'#7dffb0':CL;X.fillText(on?(v*1).toFixed(3)+' KG':'0.000 KG',sx,sy+90);
 if(T>tk){const g=cl((T-tk)/.45);X.save();X.globalAlpha=1-g;X.lineWidth=12;X.strokeStyle=R;X.beginPath();X.ellipse(sx,sy+88,170+g*120,50+g*40,0,0,TAU);X.stroke();X.restore();glint(sx+140,sy+60,60*Math.sin(PI*g),1,YL)}
 // kniven skærer
 const kin=eo(cl((T-tc+.35)/.3)),kcut=eo(cl((T-tc)/.4)),kout=eo(cl((T-tc-.75)/.3)),kx=lerp(1300,560,kin)-kcut*280+kout*700,ky=1180-kout*200;
 if(kx<1300){knife(kx,ky,-.12,1);blob([[kx-170,ky-40],[kx-30,ky-60],[kx+20,ky+30],[kx-150,ky+70]],INK,{lw:0,mr:0});line([[kx-130,ky-30],[kx-60,ky-40]],4,'#4d5560')}
 if(T>tc){const g=cl((T-tc)/.8);X.save();X.globalAlpha=1-g;for(let i=0;i<9;i++){const a=i/9*TAU,r=40+g*150;ell(330+Math.cos(a)*r,1170+Math.sin(a)*r*.6,40+g*40,30+g*30,WH,{lw:3,mr:0})}X.restore()}
 // sedler smækkes på bordet
 if(T>ts-.12){const p=pop(T,ts-.12,.2);for(let i=0;i<4;i++)bill(300+i*8,1600-i*16-(1-p)*300,-.2+i*.07,.95)}
 if(T>ts-.2){const h=eo(cl((T-ts+.2)/.25));blob([[-60+h*140,1520],[100+h*140,1500],[140+h*140,1620],[-40+h*140,1660]],INK,{lw:0,mr:0})}X.restore()}

// ===== S4a  "Troede du var don Corleone" – kontoret, lænestolen, rosen =====
function sDon(T,t){blit('office',0,0,1080,1920,()=>{X.fillStyle='#3d2417';X.fillRect(0,0,1080,1920);X.save();X.globalAlpha=.35;dots(INK,11,3.4,30);X.restore();
  X.save();X.globalCompositeOperation='screen';for(let i=0;i<9;i++){const y=60+i*110;X.fillStyle='rgba(248,205,43,.42)';X.beginPath();X.moveTo(-100,y);X.lineTo(1180,y+520);X.lineTo(1180,y+580);X.lineTo(-100,y+56);X.fill()}X.restore()});
 const td=wt(4,'don'),tc=wt(4,'corleone');const pun=eo(cl((T-tc)/.25));
 // lænestol
 blob([[220,1500],[190,820],[260,640],[540,560],[820,640],[890,820],[860,1500]],'#7c1619',{lw:9,shade:()=>{X.globalAlpha=.45;dots(INK,10,3.2,30,560,500,400,1100)}});
 for(let i=0;i<14;i++){const x=300+(i%5)*120+(Math.floor(i/5)%2)*60,y=700+Math.floor(i/5)*130;ell(x,y,9,9,'#4a0b0d',{lw:3,mr:0})}
 // don: jakkesæt, skjorte, slips, rose, hat, cigar
 blob([[250,1480],[830,1480],[790,1150],[680,1070],[400,1070],[290,1150]],INK,{lw:0});
 poly([[488,1075],[592,1075],[540,1260]],WH,{lw:5});poly([[528,1095],[552,1095],[562,1240],[540,1268],[518,1240]],RD,{lw:4});
 line([[400,1080],[470,1250],[505,1460]],5,'#4a4650');line([[680,1080],[610,1250],[575,1460]],5,'#4a4650');
 const rx=430,ry=1150;ell(rx,ry,30,28,R,{lw:5});X.strokeStyle=INK;X.lineWidth=3;X.beginPath();for(let a=0;a<12;a+=.4)X.lineTo(rx+Math.cos(a)*a*2.2,ry+Math.sin(a)*a*2);X.stroke();blob([[rx+20,ry+20],[rx+60,ry+30],[rx+30,ry+50]],G,{lw:4});
 ell(540,960,74,90,SKIN,{lw:7});X.save();X.beginPath();X.ellipse(540,960,74,90,0,0,TAU);X.clip();X.fillStyle='#1d120d';X.fillRect(440,860,200,92);X.restore();
 X.fillStyle=WH;[[512,935],[568,935]].forEach(([x,y],i)=>{X.beginPath();X.ellipse(x,y,12,5,i?-.15:.15,0,TAU);X.fill()});
 poly([[430,900],[650,900],[632,770],[540,744],[448,770]],INK,{lw:0});rr(436,850,208,34,4,'#4b4652',{lw:4});ell(540,902,190,36,INK,{lw:0});
 if(T>tc-.05)glint(690,890,70*Math.sin(PI*cl((T-tc+.05)/.5)),1,WH);
 // cigar + røg
 poly([[568,1010],[668,994],[670,1012],[570,1026]],'#7a4a26',{lw:4});ell(672,1003,9,10,O,{lw:3});
 for(let i=0;i<5;i++){const k=((t*.5+i/5)%1),x=680+Math.sin(k*6+i)*40,y=990-k*600;X.save();X.globalAlpha=(1-k)*.8;blob([[x-40,y],[x,y-30],[x+44,y-4],[x+10,y+30]],'rgba(240,232,220,.9)',{lw:4,mr:0});X.restore()}
 // skrivebord + navneskilt
 poly([[24,1450],[1056,1450],[1056,1920],[24,1920]],BR,{lw:9,shade:()=>{X.globalAlpha=.4;dots(INK,10,3,30,24,1600,1032,400)}});rr(24,1440,1032,30,4,'#b47b48',{lw:6});
 for(let i=0;i<5;i++)line([[60,1520+i*70],[1020,1530+i*70]],3,'rgba(23,18,14,.5)',true);
 const np=pop(T,td-.1,.2);if(np>0){X.save();X.translate(540,1540-(1-np)*120);X.scale(np,np);rr(-170,-56,340,112,10,GOLD,{lw:7,shade:()=>{X.globalAlpha=.4;dots(O,9,3,20,-170,0,340,60)}});
  X.font='84px LG';X.textAlign='center';X.textBaseline='middle';X.fillStyle=INK;X.fillText('DON',0,6);X.restore();if(T<td+.5)glint(690,1500,60*Math.sin(PI*cl((T-td)/.5)),1,WH)}
 if(pun>0&&T<tc+.6){X.save();X.globalAlpha=.6*(1-cl((T-tc)/.6));focusLines(540,960,420,60,12);X.restore()}}

// ===== S4b+S5  "levede som om vi havde vinger / Indtil det drama det ramt, skudt ned med ni-millimeter" =====
function city(y){X.fillStyle=INK;const r=FIN.R(77);let x=0;while(x<1080){const w=60+r()*120,h=80+r()*260;X.fillRect(x,y-h,w,h+300);for(let yy=y-h+20;yy<y;yy+=30)for(let xx=x+12;xx<x+w-14;xx+=24)if(r()<.35){X.fillStyle=Y;X.fillRect(xx,yy,9,12);X.fillStyle=INK}x+=w+6}}
const FLY=[[540,1230,.7,0],[230,1470,.52,1.7],[850,1430,.55,3.1]];
function sVinger(T,t){sky('night',DK,NV,'#2a4fa0',{seed:13,d0:.35,extra:()=>{moon(870,400,80,{lw:6});city(1880)}});
 const tl=wt(4,'levede'),tv=wt(4,'vinger'),tdr=wt(5,'drama'),tr=wt(5,'ramt'),tsk=wt(5,'skudt'),tn=wt(5,'ni');
 cloud(300-t*18,700,1,WH);cloud(980-t*12,1450,.8,WH);cloud(120-t*10+700,300,.6,WH);
 // uvejr
 const st=cl((T-tdr+.6)/.6);if(st>0){X.save();X.globalAlpha=st*.92;cloud(240,260,1.5,'#4b4f63',{dot:INK});cloud(760,360,1.7,'#3d4154',{dot:INK});cloud(520,150,1.4,'#55596c',{dot:INK});X.restore()}
 const hitT=tn+.08;
 FLY.forEach(([x,y,s,ph],i)=>{let yy=y+16*Math.sin(t*3+ph),xx=x,rot=0;const w=T<tl-.2?.12:T<tv-.05?lerp(.15,.55,cl((T-tl)/(tv-tl))):1;
  if(T>hitT+.04){const d=T-hitT;if(i===0){rot=d*5;yy+=d*d*900;xx+=d*120}else{yy-=d*260;xx+=(i===1?-1:1)*d*320}}
  kid(PS.wide,{x:xx,y:yy+(1-s)*0,s,rot,wings:w,flap:t*7+ph,rim:CL,wingR:!(i===0&&T>hitT)})});
 if(T>tv-.05&&T<tv+.6){const g=cl((T-tv+.05)/.65);FLY.forEach(([x,y],i)=>{for(let k=0;k<5;k++){const a=k*1.3+i,r=60+g*260;X.save();X.globalAlpha=1-g;feather(x+Math.cos(a)*r,y-250+Math.sin(a)*r*.6,a,.7);X.restore()}})}
 // lyn
 if(T>tdr-.04&&T<tdr+.45){const P=[[760,30],[640,330],[720,350],[520,720],[610,735],[410,1100]];X.save();X.globalAlpha=1-cl((T-tdr-.25)/.2);poly([...P,...P.slice().reverse().map(([x,y])=>[x+46,y+8])],Y,{lw:8});X.restore();
  X.save();X.globalAlpha=.55*(1-cl((T-tdr)/.25));X.fillStyle=WH;X.fillRect(0,0,1080,1920);X.restore()}
 sfx('KRAK!',300,820,124,-.18,T-tdr,{life:.75,burst:Y,bw:1.4});
 // revne i ruden
 if(T>tr-.02){const g=eo(cl((T-tr+.02)/.15)),P=[[24,760],[220,820],[300,760],[470,900],[600,850],[760,1010],[880,960],[1056,1120]],n=Math.max(2,Math.ceil(P.length*g));line(P.slice(0,n),22,INK);line(P.slice(0,n),9,WH);
  if(g>=1){line([[470,900],[440,1010],[480,1080]],12,INK);line([[470,900],[440,1010],[480,1080]],5,WH);line([[760,1010],[800,900]],12,INK);line([[760,1010],[800,900]],5,WH)}}
 // fjer når vingen rammes
 if(T>hitT){const d=T-hitT,[x0,y0]=[FLY[0][0]+120,FLY[0][1]-300];for(let k=0;k<22;k++){const a=hs(k)*TAU,v=200+hs(k+5)*500,fx=x0+Math.cos(a)*v*d+d*120,fy=y0+Math.sin(a)*v*d*.7+d*d*500*.5+d*d*900;if(d<2)feather(fx,fy,a+d*4,.8)}}
 // indsat rude: pistol i handske
 const pin=eo(cl((T-tsk+.3)/.25)),pout=eo(cl((T-tn-.95)/.3));if(pin>0&&pout<1){const ix=380-(1-pin)*900-pout*900,iy=1460;X.save();X.translate(ix,iy);X.rotate(-.07);
  X.fillStyle=INK;X.fillRect(-330+14,-260+16,660,520);X.save();X.beginPath();X.rect(-330,-260,660,520);X.clip();X.fillStyle=R;X.fillRect(-330,-260,660,520);X.globalAlpha=.4;dots(RD,11,3.6,30,-330,-260,660,520);X.globalAlpha=1;
  focusLines(80,-60,140,46,9,{boil:1,a:.85});X.save();X.translate(-70,90);X.rotate(-.55);X.scale(1.3,1.3);gun({fire:T-tn});muzzleBurst(262,-58,0,T-tn,1.15);X.restore();X.restore();
  X.lineWidth=11;X.strokeStyle=INK;X.strokeRect(-330,-260,660,520);X.restore();
  if(T>tn){const d=T-tn;casing(ix-120-d*520,iy-200-d*700+d*d*900,d*14,1.4)}}
 sfx('BANG!',640,1180,150,-.12,T-tn,{life:.9,burst:Y,bw:1.35,seed:3});
 if(T>tn&&T<tn+.14){const m=[380+Math.cos(-.62)*170-60,1460+Math.sin(-.62)*170+20];line([m,[FLY[0][0]+120,FLY[0][1]-300]],12,INK);line([m,[FLY[0][0]+120,FLY[0][1]-300]],5,YL)}
 if(T>hitT+.6)speedLines(PI/2,14,21,{len:300,lw:5,a:.5})}

// ===== S6  "Og venner de ændre ved krig, flere para, flere problemer" – polaroiden rives over =====
function polaroid(war,side){X.fillStyle=INK;X.fillRect(204,800,700,830);rr(190,786,700,830,6,WH,{lw:7});X.save();X.beginPath();X.rect(226,820,628,630);X.clip();
 X.fillStyle=war?R:Y;X.fillRect(226,820,628,630);X.globalAlpha=.45;dots(war?RD:O,11,3.6,30,226,820,628,630);X.globalAlpha=1;
 if(war)focusLines(540,1100,200,50,31,{a:.5});
 const xs=[320,450,630,760];xs.forEach((x,i)=>{if(side&&((side<0)!==(i<2)))return;const left=i<2;
  if(!war){const P={...PS.stand,eL:[-150,-400],hL:[-210,-440],eR:[150,-400],hR:[210,-440]};kid(P,{x,y:1440,s:.6,rim:WH})}
  else kid(left?PS.machete:PS.gun,{x,y:1440,s:.6,flip:!left,rim:WH,mach:left,gun:!left,gunA:0})});
 X.restore();rr(226,820,628,630,0,null,{lw:5});X.font='70px BG';X.fillStyle=INK;X.textAlign='center';X.textBaseline='middle';X.save();X.translate(540,1530);X.rotate(-.03);X.fillText(war?'KRIG':'BRØDRE',0,0);X.restore()}
function sKrig(T,t){blit('bricks',0,0,1080,1920,()=>{X.fillStyle='#7d3022';X.fillRect(0,0,1080,1920);for(let r=0;r<40;r++)for(let k=-1;k<9;k++){const x=k*140+(r%2)*70,y=r*52;rr(x+4,y+4,132,44,4,'#a8432c',{lw:4})}
  htField(0,0,1080,1920,13,'rgba(23,18,14,.75)',(x,y)=>Math.hypot(x-540,y-1150)/950-.15)});
 const ta=wt(6,'ændre'),tk=wt(6,'krig'),tp=wt(6,'para'),tpr=wt(6,'problemer');const war=T>=tk;
 const rip=cl((T-ta)/(tk-ta)),sp2=eo(cl((T-tk)/.3));
 const tear=[[540,770],[520,880],[560,980],[525,1090],[565,1200],[520,1320],[560,1440],[530,1560],[545,1640]];
 if(war){X.save();X.globalCompositeOperation='screen';const g=X.createRadialGradient(540,1200,40,540,1200,500*sp2+1);g.addColorStop(0,'rgba(255,90,40,.9)');g.addColorStop(1,'rgba(255,90,40,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}
 if(!war&&rip<=0){polaroid(false,0)}
 else{for(const sd of[-1,1]){X.save();X.translate(sd*170*sp2,30*sp2);X.translate(540,1200);X.rotate(sd*.1*sp2);X.translate(-540,-1200);
   const P=[...tear.slice(0,war?tear.length:Math.max(2,Math.ceil(tear.length*rip)))];X.beginPath();X.moveTo(sd<0?-400:1480,600);
   if(war){tear.forEach(p=>X.lineTo(p[0],p[1]));}else{X.lineTo(540,600);P.forEach(p=>X.lineTo(p[0],p[1]));X.lineTo(540,1700)}X.lineTo(sd<0?-400:1480,1800);X.closePath();X.clip();polaroid(war,war?sd:0);X.restore()}
  if(!war){line(tear.slice(0,Math.max(2,Math.ceil(tear.length*rip))),6,INK)}}
 // tape
 [[260,800,-.4],[820,800,.4]].forEach(([x,y,a],i)=>{if(war)x+=(i?1:-1)*170*sp2;X.save();X.translate(x,y);X.rotate(a);X.fillStyle='rgba(235,220,170,.75)';X.fillRect(-70,-22,140,44);X.restore()});
 sfx('RIIIP!',540,700,120,.07,T-tk,{life:.9,c1:WH,c2:YL});
 // flere para: sedler regner
 if(T>tp-.15)for(let i=0;i<16;i++){const st=tp-.15+i*.07,d=T-st;if(d<0)continue;const x=80+hs(i*3)*920,y=-120+d*1300+hs(i)*60;if(y<2000)bill(x,y,d*3*(hs(i+1)-.5)+(hs(i+2)-.5),.7)}
 // flere problemer: blink + udråbstegn
 if(T>tpr-.05){const on=Math.floor((T-tpr)/.25)%2;X.save();X.globalCompositeOperation='screen';X.globalAlpha=.32;X.fillStyle=on?'#ff2a2a':'#2a6bff';X.fillRect(0,0,1080,1920);X.restore();
  rr(760,60,260,60,14,INK,{lw:0});rr(770,68,118,44,10,on?R:'#5a1414',{lw:4});rr(892,68,118,44,10,on?'#1b2c66':C,{lw:4});
  [[230,930,0],[860,880,.2],[780,1720,.4]].forEach(([x,y,d],i)=>{const p=pop(T,tpr+d,.2);if(p<=0)return;X.save();X.translate(x,y);X.scale(p,p);poly(burstPts(0,0,110,70,9,i+5),Y,{lw:7});X.font='120px LG';X.textAlign='center';X.textBaseline='middle';X.fillStyle=R;X.lineWidth=10;X.strokeStyle=INK;X.strokeText('!',0,8);X.fillText('!',0,8);X.restore()})}}

// ===== S7  "Og venner de vender fordi, ingen vil se når du skinner" =====
const FR=[[190,1770,.74],[345,1740,.8],[735,1740,.8],[890,1770,.74]];
function sSkinner(T,t){blit('street',0,0,1080,1920,()=>{X.fillStyle=vgrad(0,1920,[[0,DK],[.6,NV],[1,'#26305e']]);X.fillRect(0,0,1080,1920);htField(0,0,1080,1920,13,'rgba(47,166,217,.45)',(x,y)=>y/1920-.2);
  [[30,1000,220,700],[270,1120,180,600],[480,940,230,800],[740,1080,200,640],[920,980,180,740]].forEach(([x,y,w,h],i)=>{X.fillStyle=INK;X.fillRect(x,y,w,h+300);const r=FIN.R(i+90);for(let yy=y+24;yy<y+h;yy+=40)for(let xx=x+16;xx<x+w-20;xx+=34)if(r()<.4){X.fillStyle=Y;X.fillRect(xx,yy,14,18)}});
  X.fillStyle='#1c1d2b';X.fillRect(0,1640,1080,300);X.save();X.globalAlpha=.4;dots(C,12,3,30,0,1640,1080,300);X.restore();line([[0,1640],[1080,1640]],8,INK)});
 const tv=wt(7,'vender'),ti=wt(7,'ingen'),ts=wt(7,'skinner');const sh=T>ts-.05;
 if(sh){const g=eo(cl((T-ts+.05)/.35));X.save();X.beginPath();X.arc(540,1200,1800*g,0,TAU);X.clip();sunburst(540,1200,22,t*.25,Y,YL);htField(0,0,1080,1920,14,'rgba(242,138,34,.6)',(x,y)=>Math.hypot(x-540,y-1200)/1100);X.restore()}
 FR.forEach(([x,y,s],i)=>{const k=cl((T-tv-i*.07)/.22),back=k>.5,turn=Math.max(.08,Math.abs(Math.cos(PI*k)));const pose=T>ti+i*.06?PS.shield:PS.stand;
  kid(pose,{x,y,s,turn,back,flip:i<2,rim:sh?null:CL})});
 const g=sh?cl((T-ts+.05)/.3):0;if(g>0){X.save();X.globalAlpha=g*.8;kid(PS.wide,{x:540,y:1700,s:.95*1.05,col:WH,eyes:false});X.restore()}
 kid(sh?PS.wide:PS.stand,{x:540,y:1690,s:.95,chain:true,rim:sh?WH:CL});
 if(sh)[[480,1240],[610,1300],[540,1330]].forEach(([x,y],i)=>glint(x,y,50*Math.abs(Math.sin(t*5+i*2)),1,WH))}

// ===== S8  "Se hvor vi nået til, husk hvor langt nede vi var" – toppen af tårnet -> helt ned =====
const WH8=5400;
function world8(){X.fillStyle=vgrad(0,WH8,[[0,DK],[.35,NV],[1,'#1a2a5c']]);X.fillRect(0,0,1080,WH8);const r=FIN.R(55);X.fillStyle=WH;for(let i=0;i<70;i++){X.beginPath();X.arc(r()*1080,r()*1000,r()<.2?3.2:1.7,0,TAU);X.fill()}
 // byen langt nede (lys)
 X.fillStyle='#0e1430';X.fillRect(0,1500,1080,WH8);htField(0,1500,1080,WH8-1500,12,'rgba(248,205,43,.9)',(x,y)=>.55*hs(Math.floor(x/12)*7+Math.floor(y/12)*13)-.12);
 for(let i=0;i<12;i++){const x=i*96-20,h=200+hs(i)*240;X.fillStyle=INK;X.fillRect(x,1500-h,80,h+10)}
 // tårnet
 poly([[300,1150],[780,1150],[780,WH8],[300,WH8]],'#2b5fae',{lw:9});X.save();X.beginPath();X.rect(300,1150,480,WH8);X.clip();htField(300,1150,480,WH8,12,'rgba(169,220,240,.7)',(x,y)=>.6-Math.abs(((x+y*.3)%240)-120)/120);
 for(let y=1200;y<WH8;y+=90)line([[300,y],[780,y]],4,INK);for(let x=360;x<780;x+=60)line([[x,1150],[x,WH8]],3,INK);X.restore();
 poly([[290,1150],[790,1150],[790,1110],[290,1110]],INK,{lw:0});line([[540,1110],[540,800]],10,INK);
 // nede: den gamle blok + vej
 X.fillStyle='#22202a';X.fillRect(0,5200,1080,200);line([[0,5200],[1080,5200]],9,INK);blockFront(820,5200,230,460,6,3,8,{lit:.5});blockFront(30,5200,230,380,5,3,9,{lit:.4})}
function sToppen(T,t){const tn=wt(8,'nået'),th=wt(8,'husk'),tnd=wt(8,'nede');const pan=eio(cl((t-th+.15)/(tnd-th+.1))),cy=pan*(WH8-1920);
 X.save();X.translate(0,-cy);blit('w8',0,0,1080,WH8,world8);
 // antennens lys + to fra blokken på kanten
 const bl=Math.floor(t*2)%2;ell(540,792,14,14,bl?R:'#5a1414',{lw:4});
 [[470,.62],[610,.62]].forEach(([x,s],i)=>kid(PS.stand,{x,y:1108,s,back:true,rim:YL,rimV:[0,-6]}));
 if(T>tn-.05){crown(540,560,.75*pop(T,tn-.05,.25));glint(640,500,60*Math.sin(PI*cl((T-tn)/.5)),1,WH)}
 // lille dreng ved den gamle blok
 kid(PS.stand,{x:935,y:5196,s:.28,rim:CL});
 if(T>tnd-.1){const p=pop(T,tnd-.1,.22);X.save();X.translate(880,4560);X.scale(p,p);poly([[-150,-60],[60,-60],[60,-110],[170,0],[60,110],[60,60],[-150,60]],R,{lw:9});X.font='90px LG';X.fillStyle=WH;X.textAlign='center';X.textBaseline='middle';X.lineWidth=12;X.strokeStyle=INK;X.strokeText('HER',-30,6);X.fillText('HER',-30,6);X.restore()}
 X.restore();
 if(pan>.02&&pan<.98)speedLines(-PI/2,26,8,{len:520,lw:6,a:.75*Math.sin(PI*pan)})}

// ===== S9a  "Bror fuck verden" =====
function sVerden(T,t){blit('yb',0,0,1080,1920,()=>{X.fillStyle=Y;X.fillRect(0,0,1080,1920);htField(0,0,1080,1920,14,'rgba(242,138,34,.85)',(x,y)=>Math.hypot(x-540,y-820)/1000);focusLines(540,820,330,80,5,{a:.55})});
 const tf=wt(9,'fuck'),tv=wt(9,'verden');const wob=T>tv?Math.sin((T-tv)*30)*Math.exp(-(T-tv)*5)*30:0;
 globe(540+wob,800,270,t*.35);
 if(T>tv)for(let i=0;i<4;i++){const a=t*5+i*PI/2;glint(540+Math.cos(a)*330,560+Math.sin(a)*60,34,1,WH)}
 const p=pop(T,tf-.15,.22);if(p>0){X.save();X.translate(560,1960-p*60-(1-p)*600);X.rotate(.06);X.scale(1.5,1.5);fingerHand({rim:WH});X.restore()}}

// ===== S9b  "føl i hjertet, det det eneste vi har" =====
function palm(){X.beginPath();X.roundRect(-110,-120,220,250,70);X.fill();for(let i=0;i<4;i++){X.beginPath();X.roundRect(-104+i*56,-300+Math.abs(i-1.5)*26,48,220,24);X.fill()}X.beginPath();X.roundRect(-210,-40,140,56,28);X.fill()}
function sHjerte(T,t){blit('hood',0,0,1080,1920,()=>{X.fillStyle='#1a2c63';X.fillRect(0,0,1080,1920);X.save();X.globalAlpha=.45;dots(C,12,3,30);X.restore();
  X.strokeStyle=INK;X.lineWidth=7;[[100,300,300,1900],[980,240,820,1900],[420,0,500,700],[700,0,620,640]].forEach(([a,b,c,d])=>{X.beginPath();X.moveTo(a,b);X.quadraticCurveTo((a+c)/2+60,(b+d)/2,c,d);X.stroke()});
  [[440,60,470,760],[640,60,610,720]].forEach(([a,b,c,d])=>{line([[a,b],[c,d]],22,INK);line([[a,b],[c,d]],12,WH)});[[470,770],[610,730]].forEach(([x,y])=>rr(x-14,y-10,28,46,8,GR,{lw:5}))});
 const tfl=wt(9,'føl'),th=wt(9,'hjertet'),tH=wt(9,'har');const ws=LINES[9].w.filter(w=>w[1]>=th).map(w=>w[1]);
 let beat=0;ws.forEach(w=>{const d=T-w;if(d>=0&&d<.3)beat=Math.max(beat,Math.exp(-d*10))});
 const xr=T>th-.05,lift=eo(cl((T-wt(9,'det')+.05)/.3));
 if(xr){X.save();X.globalCompositeOperation='screen';const g=X.createRadialGradient(540,1160,20,540,1160,520+beat*120);g.addColorStop(0,'rgba(255,60,60,.95)');g.addColorStop(1,'rgba(255,60,60,0)');X.fillStyle=g;X.fillRect(0,0,1080,1920);X.restore()}
 const hs2=(1.6+.5*lift)*(1+beat*.12);if(xr){X.save();X.globalAlpha=lerp(.6,1,lift);heart(540,1160-lift*40,hs2,R,{lw:lerp(4,9,lift)});X.restore()}
 if(lift>0){X.save();X.translate(0,(1-lift)*400);X.fillStyle=INK;for(const s of[-1,1]){X.save();X.translate(540+s*190,1640);X.scale(s,1);X.rotate(-.42);palm();X.restore()}X.restore()}
 const hp=pop(T,tfl-.25,.25);if(hp>0&&lift<1){X.save();X.translate(560,1240+(1-hp)*700-lift*1400);X.rotate(-.15);X.scale(1.3,1.3);X.save();X.translate(-6,-5);X.fillStyle=CL;palm();X.restore();X.fillStyle=INK;palm();X.restore()}
 sfx('BA-DUM!',800,840,92,.12,T-th,{life:.8,c1:WH,c2:'#ffb3a6'})}

// ===== S10  "Vi ser ikk' tilbage mer', men glemmer ikk' hvor vi fra" – bilen, bakspejlet, vedhænget =====
const PEND=[540,1020];
function sBil(T,t){blit('road',0,0,1080,1920,()=>{X.fillStyle=vgrad(0,1200,[[0,DK],[1,'#2a3f86']]);X.fillRect(0,0,1080,1300);moon(800,640,60,{lw:5});
  for(let i=0;i<16;i++){const x=i*70-10,h=40+hs(i+4)*110;X.fillStyle=INK;X.fillRect(x,1150-h,64,h+10);X.fillStyle=Y;for(let k=0;k<4;k++)if(hs(i*4+k)>.5)X.fillRect(x+10+k*12,1150-h+16+k*14,7,9)}
  poly([[490,1140],[590,1140],[1500,1920],[-420,1920]],'#2a2933',{lw:7,shade:()=>{X.globalAlpha=.35;dots(C,12,3,30)}});X.fillStyle='#14131a';X.fillRect(0,1140,1080,8)});
 const ttb=wt(10,'tilbage'),tg=wt(10,'glemmer'),tf=wt(10,'fra');
 for(let k=0;k<7;k++){const z=((k/7)+t*.9)%1,y=lerp(1150,1960,z*z),w=lerp(4,60,z*z),h=lerp(6,150,z*z);poly([[540-w/2,y],[540+w/2,y],[540+w*.6,y+h],[540-w*.6,y+h]],Y,{lw:3})}
 // kabine
 poly([[0,0],[1080,0],[1080,300],[0,300]],INK,{lw:0});poly([[0,0],[200,300],[110,1500],[0,1500]],INK,{lw:0});poly([[1080,0],[880,300],[970,1500],[1080,1500]],INK,{lw:0});
 blob([[0,1560],[300,1500],[780,1490],[1080,1540],[1080,1920],[0,1920]],INK,{lw:0});[[330,1700],[500,1690]].forEach(([x,y])=>{ell(x,y,62,62,'#0f1b2c',{lw:6,ink:C});line([[x,y],[x+34,y-30]],5,'#ff6a4a')});
 X.lineWidth=62;X.strokeStyle=INK;X.beginPath();X.arc(250,1960,330,-PI*.95,-PI*.2);X.stroke();X.lineWidth=6;X.strokeStyle='#3d4a6a';X.beginPath();X.arc(250,1960,350,-PI*.9,-PI*.3);X.stroke();
 X.fillStyle=INK;X.save();X.translate(90,1650);X.rotate(.3);X.beginPath();X.roundRect(-50,-60,110,140,40);X.fill();X.restore();
 // bakspejl
 const fl=eo(cl((T-ttb+.05)/.22)),mh=lerp(170,40,fl);line([[540,300],[540,560-mh/2+20]],22,INK);
 X.save();X.translate(540,640);rr(-268,-mh/2-12,536,mh+24,22,INK,{lw:0});X.beginPath();X.roundRect(-250,-mh/2,500,mh,14);X.clip();
 if(fl<.6){X.fillStyle=vgrad(-mh/2,mh/2,[[0,'#2a3f86'],[1,'#121a3a']]);X.fillRect(-260,-mh/2,520,mh);const s=lerp(1,.35,cl((t-38.8)/1.3));
  X.save();X.scale(1,mh/170);poly([[-30,86],[30,86],[200,86],[-200,86]],'#2a2933',{lw:0});X.save();X.translate(0,86);X.scale(s,s);blockFront(-90,0,180,230,6,3,8,{lit:.6});X.restore();X.restore()}
 else{X.fillStyle='#1c2233';X.fillRect(-260,-mh/2,520,mh)}
 X.fillStyle='rgba(255,255,255,.25)';X.beginPath();X.moveTo(-200,-mh/2);X.lineTo(-120,-mh/2);X.lineTo(-210,mh/2);X.lineTo(-290,mh/2);X.fill();X.restore();
 sfx('KLIK',820,560,70,.1,T-ttb,{life:.6,c1:WH,c2:CL});
 // vedhæng: guld-blokken
 const sw=.28*Math.sin(t*2.6)*(T>tf?.4:1),L=300,top=[540,640+mh/2+8],px=top[0]+Math.sin(sw)*L,py=top[1]+Math.cos(sw)*L;
 line([top,[px,py-90]],5,GOLD);line([top,[px,py-90]],2,INK);X.save();X.translate(px,py);X.rotate(sw*.6);rr(-70,-96,140,192,10,GOLD,{lw:7,shade:()=>{X.globalAlpha=.4;dots(O,9,3,20,0,-96,70,192)}});
 for(let r=0;r<4;r++)for(let k=0;k<3;k++)rr(-48+k*36,-74+r*38,22,24,3,'#b07a12',{lw:3});X.font='30px BG';X.fillStyle=INK;X.textAlign='center';X.fillText('BLOKKEN',0,86);X.restore();
 if(T>tf-.05)glint(px+60,py-60,90*Math.sin(PI*cl((T-tf+.05)/.6)),1,WH)}
function camBil(t){const tg=wt(10,'glemmer');const z=eio(cl((t-tg+.1)/.6));return z>0?[540,1300,1+.5*z]:null}

// ===== S11  "Det alt eller intet, for det det eneste vi har" – mønten =====
function coin(x,y,r,ph){const c=Math.cos(ph),sx=Math.max(.05,Math.abs(c)),face=c>=0?'ALT':'INTET';X.save();X.translate(x,y);
 if(sx<.35){X.fillStyle='#b07a12';X.strokeStyle=INK;X.lineWidth=7;X.beginPath();X.roundRect(-r*sx-14,-r,r*sx*2+28,r*2,14);X.fill();X.stroke()}
 X.scale(sx,1);ell(0,0,r,r,GOLD,{lw:9,shade:()=>{X.globalAlpha=.45;dots(O,12,4,20,-r,0,r*2,r)}});ell(0,0,r*.82,r*.82,null,{lw:5,ink:'#9a6a10'});
 for(let i=0;i<40;i++){const a=i/40*TAU;line([[Math.cos(a)*r*.88,Math.sin(a)*r*.88],[Math.cos(a)*r*.96,Math.sin(a)*r*.96]],3,'#9a6a10')}
 X.font=`${face==='ALT'?r*.62:r*.44}px LG`;X.textAlign='center';X.textBaseline='middle';X.fillStyle='#9a6a10';X.fillText(face,6,10);X.fillStyle=INK;X.fillText(face,0,4);
 line([[-r*.5,-r*.55],[-r*.25,-r*.7]],12,'rgba(255,255,255,.75)');X.restore()}
function sMont(T,t){blit('coinbg',0,0,1080,1920,()=>{sunburst(540,1050,24,0,NV,'#1d3a86');htField(0,0,1080,1920,14,'rgba(248,205,43,.8)',(x,y)=>1-Math.hypot(x-540,y-1050)/620)});
 const ta=wt(11,'alt'),ti=wt(11,'intet'),th=wt(11,'har');
 let ph;if(T<ta)ph=lerp(-PI*1.5,0,eo(cl((T-SCENES[12].ts)/(ta-SCENES[12].ts))));else if(T<ta+.3)ph=0;else if(T<ti)ph=lerp(0,5*PI,eio(cl((T-ta-.3)/(ti-ta-.3))));else if(T<ti+.3)ph=5*PI;else ph=lerp(5*PI,24*PI,eio(cl((T-ti-.3)/(th-ti-.3))));
 const toss=T>ti+.3&&T<th?Math.sin(PI*cl((T-ti-.3)/(th-ti-.3))):0,caught=T>=th-.02;let cy=1050-toss*420,r=300;
 if(caught){const g=eo(cl((T-th)/.2));cy=lerp(1050,1360,g);r=lerp(300,150,g);X.save();X.globalAlpha=g;sunburst(540,1330,18,t*.4,'rgba(0,0,0,0)','rgba(248,205,43,.55)');X.restore()}
 if(!caught||T<th+.12)coin(540,cy,r,ph);
 if(T>th-.3){const p=eo(cl((T-th+.3)/.28));X.save();X.translate(540,1980-p*500);if(!caught){X.fillStyle=INK;X.save();X.translate(-6,-6);X.fillStyle=GOLD;palmUp();X.restore();X.fillStyle=INK;palmUp()}else{X.scale(1.05,1.05);ell(0,-150,60,22,GOLD,{lw:5});fist({rim:GOLD})}X.restore()}}
function palmUp(){X.beginPath();X.roundRect(-92,40,184,520,60);X.fill();X.beginPath();X.roundRect(-160,-110,320,200,80);X.fill();for(let i=0;i<4;i++){X.beginPath();X.roundRect(-150+i*78,-260+Math.abs(i-1.5)*20,66,200,33);X.fill()}X.beginPath();X.roundRect(-250,-60,140,64,32);X.fill()}

// ===== FORSIDE (instrumental pause): tegneseriehæftets forside =====
function sCover(T,t){blit('cover',0,0,1080,1920,()=>{X.fillStyle=Y;X.fillRect(0,0,1080,1920);htField(0,0,1080,1920,14,'rgba(226,48,42,.7)',(x,y)=>Math.hypot(x-540,y-1200)/1300);
  X.fillStyle=INK;X.fillRect(96,740,900,1060);X.save();X.beginPath();X.rect(80,724,900,1060);X.clip();X.drawImage(cached('sky0',1080,1920,()=>{}),80-90,724-560,1080,1920);moon(760,900,120,{lw:6});X.restore();
  X.lineWidth=9;X.strokeStyle=INK;X.strokeRect(80,724,900,1060);
  rr(60,70,170,110,6,WH,{lw:6});X.font='64px LG';X.fillStyle=INK;X.textAlign='center';X.textBaseline='middle';X.fillText('NR.1',145,130);
  rr(860,70,170,110,6,WH,{lw:6});X.font='46px BG';X.fillText('25 KR.',945,128);
  rr(110,1640,230,140,4,WH,{lw:6});for(let i=0;i<30;i++){const w=hs(i)>.6?6:3;X.fillRect(130+i*6.5,1660,w,90)}});
 const b0=SCENES[13].ts;const s1=pop(T,b0+.2,.22),s2=pop(T,b0+.7,.22),s3=pop(T,b0+1.2,.22),s4=pop(T,b0+1.7,.25);
 const logo=(txt,x,y,size,s,rot)=>{if(s<=0)return;X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.font=`${size}px LG`;X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';
  for(let i=16;i>0;i-=2){X.fillStyle=INK;X.fillText(txt,i,i)}X.lineWidth=size*.16;X.strokeStyle=INK;X.strokeText(txt,0,0);X.lineWidth=size*.07;X.strokeStyle=WH;X.strokeText(txt,0,0);
  const g=X.createLinearGradient(0,-size*.5,0,size*.5);g.addColorStop(0,R);g.addColorStop(1,'#b01c1c');X.fillStyle=g;X.fillText(txt,0,0);X.restore()};
 logo('ALT ELLER',540,330,150,s1,-.05);logo('INTET',540,540,250,s2,-.05);
 if(s3>0){X.save();X.translate(540,670);X.scale(s3,s3);X.font='68px BG';X.letterSpacing='3px';X.textAlign='center';X.textBaseline='middle';X.lineWidth=12;X.strokeStyle=INK;X.lineJoin='round';X.strokeText('SLEIMAN × GILLI',0,0);X.fillStyle=WH;X.fillText('SLEIMAN × GILLI',0,0);X.restore()}
 if(s4>0){X.save();X.translate(830,1560);X.rotate(.15);X.scale(s4,s4);poly(burstPts(0,0,190,130,12,3),R,{lw:8});X.font='54px LG';X.fillStyle=YL;X.textAlign='center';X.textBaseline='middle';X.lineWidth=10;X.strokeStyle=INK;
  X.strokeText('NYT',0,-30);X.fillText('NYT',0,-30);X.strokeText('NUMMER!',0,30);X.fillText('NUMMER!',0,30);X.restore()}}

// ===== S12  "Lalalalalalalala, vores drømme er det eneste vi har" – tilbage på taget =====
const MOON12=[560,640,300];
function sKor(T,t){sky('sky12',DK,NV,'#24448e',{seed:19,glow:[MOON12[0],MOON12[1],760],d0:.45,stars:40});
 const tl=LINES[12].w[0][1],tvo=wt(12,'vores'),td=wt(12,'drømme'),th=wt(12,'har');
 const mg=T>td?Math.exp(-(T-td)*2):0;if(mg>0){X.save();X.globalAlpha=mg*.7;ell(MOON12[0],MOON12[1],MOON12[2]+60+mg*40,MOON12[2]+60+mg*40,null,{lw:20,ink:YL});X.restore()}
 moon(...MOON12);cloud(240+t*12,860,.8,'#d6deea',{dot:NV});
 X.fillStyle='#1b1823';X.fillRect(0,1180,1080,800);X.save();X.globalAlpha=.3;dots(C,12,2.6,30,0,1180,1080,800);X.restore();
 const r=FIN.R(31);for(let f=0;f<6;f++)for(let k=0;k<6;k++){const lit=r()<.4;rr(80+k*165,1290+f*110,90,66,4,lit?Y:'#2c2a3a',{lw:4})}line([[0,1180],[1080,1180]],10,INK);
 // noder under la-la-la
 if(T>tl-.1&&T<tvo+1.5)for(let i=0;i<14;i++){const st=tl+i*.18,d=T-st;if(d<0||d>1.9)continue;const x=230+(i*137)%620+Math.sin(d*3+i)*30,y=1000-d*360;X.save();X.globalAlpha=1-cl((d-1.3)/.6);X.translate(x,y);X.rotate(Math.sin(d*4+i)*.2);
  ell(0,0,22,16,INK,{lw:0,rot:-.4});line([[18,-6],[18,-90]],7,INK);if(i%2)line([[18,-90],[48,-64]],8,INK);else{line([[18,-90],[70,-104]],8,INK);ell(52,-14,22,16,INK,{lw:0,rot:-.4});line([[70,-20],[70,-104]],7,INK)}X.restore()}
 [[250,.78,0],[440,.8,1],[640,.8,2],[830,.78,3]].forEach(([x,s,i])=>{const sw=Math.sin(PI*((t-BOFF)/BEAT/2+i*.25))*8;kid(PS.sit,{x:x+sw,y:1186,s,back:true,rim:YL,rimV:[0,-6]})})
 // drømmeboblen stiger op til månen
 if(T>tvo-.1){const u=eio(cl((T-tvo+.1)/(td-tvo+.1))),bx=lerp(560,MOON12[0],u),by=lerp(860,MOON12[1],u),rad=lerp(40,160,eo(cl((T-tvo+.1)/.6)))*(T>td?Math.max(0,1-(T-td)/.25):1);
  if(rad>2)thought(bx,by,rad,{});if(T>td-.05){const g=cl((T-td+.05)/.6);for(let i=0;i<8;i++){const a=i/8*TAU;glint(MOON12[0]+Math.cos(a)*(150+g*220),MOON12[1]+Math.sin(a)*(150+g*220),50*Math.sin(PI*g),1,YL)}}}}

// ===== rudeplan =====
const SCENES=[
 {f:sBund,ts:0},
 {f:sMaane,ts:3.72,tin:'up'},
 {f:sKoldVarm,ts:7.88,tin:'right',zc:[730,1480]},
 {f:sKilo,ts:11.78,tin:'zoom'},
 {f:sDon,ts:15.32,tin:'left'},
 {f:sVinger,ts:16.98,tin:'up'},
 {f:sKrig,ts:23.22,tin:'down'},
 {f:sSkinner,ts:27.16,tin:'right'},
 {f:sToppen,ts:30.75,tin:'flip'},
 {f:sVerden,ts:34.62,tin:'burst',bc:[540,820]},
 {f:sHjerte,ts:35.9,tin:'up'},
 {f:sBil,ts:38.6,tin:'right',cam:camBil,zc:[540,1300]},
 {f:sMont,ts:42.55,tin:'zoom'},
 {f:sCover,ts:46.45,tin:'flip',zc:[540,1250]},
 {f:sKor,ts:48.45,tin:'zoom'}];
function SHAKES(){const w=(i,s)=>wt(i,s);return[[w(0,'bunden'),6],[w(0,'drøm'),5],[w(1,'månen'),6],[w(1,'ghettobørn'),8],[w(2,'kold'),6],[w(2,'blokken'),10],[w(2,'varm'),6],
 [w(3,'cuttede'),5],[w(3,'solgt'),9],[w(3,'kilogram'),8],[w(4,'don'),7],[w(4,'corleone'),9],[w(4,'vinger'),8],[w(5,'drama'),12],[w(5,'ramt'),14],[w(5,'ni'),16],
 [w(6,'krig'),12],[w(6,'para'),5],[w(6,'problemer'),8],[w(7,'skinner'),10],[w(8,'nede'),12],[w(9,'fuck'),12],[w(9,'verden'),6],[w(9,'hjertet'),8],[w(9,'har'),5],
 [w(10,'tilbage'),6],[w(10,'fra'),7],[w(11,'alt'),8],[w(11,'intet'),8],[w(11,'har'),12],[46.68,10],[47.18,10],[47.68,6],[48.18,8],[w(12,'drømme'),8],[w(12,'har'),6]]}
