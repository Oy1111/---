// scenes.js – én bane-zone eller spilskærm pr. linje. Verden = sidescroller (kamera panorerer), resten = spil-skærme.
const{R:pR,P:pP,line:pL,disc:pD,ell:pE,ring:pRing,poly:pPoly,dith:pDi,txt:pT,tw:pTW,win:pWin,burst:pB,star:pStar,rnd:pRnd}=PX;
const GY=WORLD.GY,INK=SPR.INK;
const W_=(i,s,n)=>wt(i,s,n);
const st=(t,f=12)=>Math.floor(t*f)/f;
// pop-ind: null før t0, ellers lodret forskydning (-3,-1,0) – pixel-hop
const pop=(t,t0)=>t<t0?null:t<t0+1/15?-3:t<t0+2/15?-1:0;
const blink=(t,f=4)=>Math.floor(t*f)%2===0;
const bi=t=>Math.max(0,Math.floor((t+.0001)/BEAT));
function dropY(t,t0,y0,y1,d=.3){if(t<t0)return null;const p=cl((t-t0)/d);if(p<1)return Math.round(y0+(y1-y0)*p*p);const a=t-t0-d;return Math.round(y1-(a<.12?Math.sin(a/.12*PI)*4:0))}
function bubble(g,x,y,w,h,tx,dir=1){x=Math.round(x);y=Math.round(y);pR(g,x+1,y,w-2,h,INK);pR(g,x,y+1,w,h-2,INK);pR(g,x+1,y+1,w-2,h-2,'#f2efe6');pR(g,x+2,y+1,w-4,1,'#ffffff');
 const bx=Math.round(tx);pR(g,bx-2,y+h-1,5,1,'#f2efe6');pR(g,bx-1+dir,y+h,3,1,'#f2efe6');pP(g,bx+dir*2,y+h+1,'#f2efe6');pP(g,bx-3,y+h-1,INK);pP(g,bx+3,y+h-1,INK);pP(g,bx-2+dir,y+h,INK);pP(g,bx+2+dir,y+h,INK);pP(g,bx+dir*2-1,y+h+1,INK);pP(g,bx+dir*2+1,y+h+1,INK);pP(g,bx+dir*2,y+h+2,INK)}
function thought(g,x,y,w,h,tx,ty){bubble(g,x,y,w,h,-99);for(const[k,r]of[[.35,2],[.7,1]]){const cx=x+w/2+(tx-x-w/2)*k,cy=y+h+(ty-y-h)*k;pD(g,cx,cy,r+1,INK);pD(g,cx,cy,r,'#f2efe6')}}
function big(g,s,x,y,col,sz=16){pT(g,s,x+sz/8,y+sz/8,INK,sz,'center',null);pT(g,s,x,y,col,sz,'center',INK)}
function dizzy(g,x,y,t){for(let k=0;k<3;k++){const a=t*7+k*2.1;pStar(g,x+Math.cos(a)*7,y+Math.sin(a)*2.5,1,k%2?'#ffd23f':'#f2efe6')}}
function sparkle(g,x,y,t,c='#ffe9a8'){const f=Math.floor(t*12)%4;if(f===3)return;pStar(g,x,y,f,c)}
function aura(g,x,y,t,c){const r=22+((Math.floor(t*10)%2)?1:0);for(let a=0;a<64;a++){const an=a/64*TAU;if((a+Math.floor(t*12))%3)continue;pP(g,x+Math.cos(an)*r*.6,y+Math.sin(an)*r,c)}}
// ---------------- verden: zoner ----------------
const ZONE={0:100,1:300,2:500,3:700,4:900,5:1100,6:1300,7:1500,8:1700,9:1900,10:2100,11:2300,12:2500,13:2500,14:2500,15:2700,19:2900,20:3100};
const ZDRAW={};// zx -> {back,mid,front}
let T_=[];// linje-tider (beregnes i buildScenes)
// butiksfacade i gadeniveau (bag figurerne): x = venstre kant
function shop(g,x,w,o){x=Math.round(x);const y=GY-74;pR(g,x,y,w,74,o.wall);pR(g,x,y,2,74,WORLD.shade(o.wall,.7));pR(g,x,y-4,w,4,'#2a2040');
 const sw=pTW(g,o.sign)+10,sx=x+Math.round(w/2-sw/2);pR(g,sx,y+4,sw,12,INK);pR(g,sx+1,y+5,sw-2,10,o.sc);pT(g,o.sign,sx+5,y+6,'#f2efe6',8,'left',null);
 for(let k=0;k<w;k+=6){pR(g,x+k,y+20,6,6,(k/6)%2?'#f2efe6':o.aw);pR(g,x+k,y+26,6,1,WORLD.shade(o.aw,.6))}
 const wx=x+6,wy=y+30,ww=w-30;pR(g,wx-1,wy-1,ww+2,36,'#2a2040');pR(g,wx,wy,ww,34,'#ffe7a0');pDi(g,wx,wy,ww,34,'#ffb84a',.3);o.inside&&o.inside(g,wx,wy,ww);
 pR(g,x+w-20,wy+4,14,40,'#2a1e30');pR(g,x+w-18,wy+6,10,24,'#5a4a3a');pP(g,x+w-10,wy+22,'#ffd23f')}
// ---- zone 0: KLINIK (L0) ----
ZDRAW[100]={back(g,t,x){WORLD.room(g,x-80,160,{wall:'#3e5a7a',floor:'#5a6a7a',sign:'KLINIK',sc:'#2a8a6a',wx:96});
  pR(g,x-70,GY-64,1,56,'#8aa0b8');pR(g,x-72,GY-64,40,1,'#8aa0b8');for(let k=0;k<4;k++){pR(g,x-66+k*8,GY-63,6,40,k%2?'#9ec8e0':'#b8dcf0')}pR(g,x-66,GY-24,30,1,'#7aa8c8');
  pR(g,x+20,GY-60,9,9,'#f2efe6');pR(g,x+23,GY-58,3,5,'#e02a3c');pR(g,x+21,GY-57,7,3,'#e02a3c')},
 mid(g,t,x){const L=T_[0];const s1=pop(t,L.set);if(s1!==null){const hx=x-40;const n=t<L.fis?0:Math.min(9999,Math.floor(Math.pow(lin(t,L.fis,L.fis+.42),2)*9999));const s=String(n).padStart(4,'0');const max=n>=9999;
   pWin(g,hx-19,176+s1,38,13,{bg:max&&blink(t,8)?'#5a3a00':'#0e0b26',e2:max?'#ffd23f':'#6b5bd6'});SPR.item(g,'eye',hx-16,180+s1,{out:false});pT(g,s,hx-3,179+s1,max?'#ffd23f':'#f2efe6',8,'left',null);if(max)sparkle(g,hx+18,175,t)}
  const dt=L.gyn,y=dropY(t,dt-.25,GY-70,GY,.25);if(y!==null){const dx=x+38;SPR.dude(g,{k:'doc',x:dx,y,f:-1,pose:t<dt?'jump':'idle',face:t>L.har?'shock':null});
   const s2=pop(t,dt+.05);if(s2!==null){pWin(g,dx-14,176+s2,28,13,{});SPR.item(g,'eye',dx-11,180+s2,{out:false});pT(g,'12',dx+1,179+s2,'#9a96b0',8,'left',null)}
   if(t>L.har){const k=Math.floor((t-L.har)*10)%6;pR(g,dx-7,GY-37+k,2,3,'#7ad8ff')}}}};
// ---- zone 1: OPERATION (L1) ----
ZDRAW[300]={back(g,t,x){WORLD.room(g,x-80,160,{wall:'#2e5a52',floor:'#4a5a5a',sign:'OPERATION',sc:'#e02a3c',wx:8});
  pR(g,x+2,GY-22,46,4,'#c9cfdc');pR(g,x+4,GY-18,2,10,'#8a8aa0');pR(g,x+44,GY-18,2,10,'#8a8aa0');pR(g,x+2,GY-22,46,1,'#f2efe6');
  for(let k=0;k<3;k++){pR(g,x+14+k*10,GY-70,6,3,'#f4f0d0')}pDi(g,x+8,GY-67,40,40,'#f4f0d0',.08)},
 mid(g,t,x){const L=T_[1];const ix=x-12;pR(g,ix,GY-56,1,56,'#b8b4c4');pR(g,ix-4,GY-2,9,2,'#8a88a0');pR(g,ix-5,GY-56,11,1,'#b8b4c4');
  const burst=L.blod;if(t<burst){const sw=t>L.spildt?Math.round(Math.sin(t*40)):0;pR(g,ix+2+sw,GY-55,7,11,'#a8182a');pR(g,ix+3+sw,GY-54,5,9,'#e02a3c');pR(g,ix+4+sw,GY-53,1,3,'#ff8a96');pR(g,ix+5+sw,GY-44,1,6,'#a8182a');
   if(t>L.spildt){const d=((t-L.spildt)*3)%1;pR(g,ix+5,GY-38+d*30,1,2,'#e02a3c')}}
  else{const a=t-burst;pR(g,ix+2,GY-55,7,3,'#a8182a');pR(g,ix+2,GY-52,2,4,'#a8182a');pR(g,ix+7,GY-52,2,3,'#a8182a');pB(g,ix+5,GY-50,a,26,{sp:70,gr:160,cols:['#e02a3c','#a8182a','#ff5a6a'],life:1.2,floor:GY-1,seed:3});
   const pw=Math.min(36,Math.round(a*70));pR(g,ix+5-pw/2,GY-1,pw,1,'#a8182a');pR(g,ix+5-pw/2+2,GY-2,Math.max(0,pw-4),1,'#e02a3c');if(a<.15)big(g,'SPLAT!',ix+6,GY-76,'#ff3b4a',8)}
  const sx=x+40,ko=t>L.har;SPR.dude(g,{k:'surg',x:ko?sx+12:sx,y:ko?GY-4:GY,f:-1,face:ko?'ko':t>L.kirurg?'shock':null,pose:ko?'lie':'idle',rot:ko?1:0});
  if(ko)dizzy(g,sx+30,GY-12,t);else if(t>L.kirurg&&t<L.har)pT(g,'!',sx-3,GY-56,'#ffd23f',8,'left')}};
// ---- zone 2: PSYKOLOG (L2) ----
ZDRAW[500]={back(g,t,x){WORLD.room(g,x-80,160,{wall:'#6a4258',floor:'#3a2a4a',sign:'PSYKOLOG',sc:'#9a6af0',wx:58});
  pR(g,x-70,GY-34,8,26,'#e6dcc2');pR(g,x-69,GY-40,6,6,'#3e8a4e');pR(g,x+56,GY-48,16,20,'#2a2040');pR(g,x+57,GY-47,14,18,'#c9a040');pR(g,x+59,GY-45,10,14,'#3e6a8a')},
 mid(g,t,x){const L=T_[2];// sofa + armstol
  pR(g,x-62,GY-16,52,10,'#7a2a3a');pR(g,x-62,GY-16,52,1,'#a8405a');pR(g,x-66,GY-24,8,18,'#7a2a3a');pR(g,x-60,GY-6,3,6,'#3a2a1a');pR(g,x-16,GY-6,3,6,'#3a2a1a');
  SPR.dude(g,{k:'hero',x:x-19,y:GY-16,rot:-1,pose:'lie',face:t>L.skore?'grin':null});
  const ax=x+40;pR(g,ax-8,GY-18,18,12,'#3a5a3a');pR(g,ax+6,GY-30,5,24,'#3a5a3a');pR(g,ax-8,GY-18,18,1,'#5a8a5a');pR(g,ax-7,GY-6,2,6,'#2a1a10');pR(g,ax+7,GY-6,2,6,'#2a1a10');
  const sh=t>L.psyk;const fl=sh?Math.min(1,(t-L.psyk)/.35):0;
  SPR.dude(g,{k:'psy',x:ax,y:GY-5,f:-1,pose:'sit',face:sh?'shock':null,item:sh?null:(c,hx,hy)=>{pR(c,hx-4,hy-2,5,6,'#f2efe6');pR(c,hx-3,hy-1,3,1,'#9a96b0');pR(c,hx-3,hy+1,3,1,'#9a96b0')}});
  if(sh){const nx=ax-6-fl*20,ny=GY-30-Math.sin(fl*PI)*26;pR(g,nx,ny,5,6,'#f2efe6');pR(g,nx+1,ny+1,3,1,'#9a96b0');if(t>L.har2)for(let k=0;k<5;k++)pR(g,ax-3+k*2,GY-48-(k%2)*2,1,3,'#b8b4c4');big(g,'?!',ax,GY-64+(blink(t,6)?0:-1),'#ffd23f',8)}
  if(t>L.skore&&t<L.psyk+.4){const bx=x-40,by=168;thought(g,bx-26,by,52,24,x-30,GY-26);const IC=['crown','skull','gift','coin','bolt','eye','potion','clock','heart'];const k=Math.floor((t-L.skore)*9);
      SPR.item(g,IC[k%IC.length],bx-16,by+12,{c:1});SPR.item(g,IC[(k+3)%IC.length],bx,by+12,{c:1});SPR.item(g,IC[(k+6)%IC.length],bx+16,by+12,{c:1})}}};
// ---- zone 3: SOVEVÆRELSE (L3) ----
ZDRAW[700]={back(g,t,x){const L=T_[3];WORLD.room(g,x-80,160,{wall:'#2e3a6a',floor:'#4a3a5a',sign:'MOWGLI',sc:'#2456b8',wx:30});
  if(t>L.over){const p=lin(t,L.over,L.over+.5);pD(g,x-16+p*4,GY-56-p*6,4,'#ffd23f')}},
 mid(g,t,x){const L=T_[3];const bx=x-20;const up=t>L.end-.1;// seng
  pR(g,bx-36,GY-30,6,24,'#6a4a2a');pR(g,bx+22,GY-20,5,14,'#6a4a2a');pR(g,bx-36,GY-18,62,8,'#e6dcc2');pR(g,bx-34,GY-10,58,4,'#6a4a2a');pR(g,bx-30,GY-22,12,5,'#f2efe6');
  if(!up){SPR.dude(g,{k:'hero',x:bx+16,y:GY-23,rot:-1,pose:'lie',face:'sleep'});pR(g,bx-20,GY-24,46,8,'#3e6ad8');pR(g,bx-20,GY-24,46,1,'#6a96f0');for(let k=bx-16;k<bx+24;k+=8)pR(g,k,GY-21,3,3,'#2a4aa8')}
  else{pR(g,bx-20,GY-20,46,4,'#3e6ad8')}
  const z=t>L.sover;if(!up&&t>L.mow-.3){for(let k=0;k<3;k++){const a=((t*1.2+k/3)%1);pT(g,'Z',bx-26+a*10+k*2,GY-40-a*24,'#c9c4ff',8,'left')}}
  const ny=pop(t,L.mow);if(ny!==null&&t<L.over+.2){pWin(g,bx-30,182+ny,60,13,{e2:'#ffd23f'});pT(g,'MOWGLI',bx,185+ny,'#ffd23f',8,'center',null)}
  // bord + vækkeur
  const cx=x+50;pR(g,cx-10,GY-22,22,3,'#6a4a2a');pR(g,cx-8,GY-19,2,13,'#5a3a1a');pR(g,cx+8,GY-19,2,13,'#5a3a1a');
  const ring=t>L.over,sh=ring?(blink(t,16)?1:-1):0;pR(g,cx-8+sh,GY-33,18,11,INK);pR(g,cx-7+sh,GY-32,16,9,'#2a2440');pT(g,ring?'14:37':'07:00',cx-6+sh,GY-31,ring?'#ff3b4a':'#3ee8ff',8,'left',null);
  if(ring){pT(g,'RING!',cx+1,GY-48+(blink(t,8)?-1:0),'#ffd23f',8,'center');pL(g,cx-10,GY-36,cx-14,GY-40,'#f2efe6');pL(g,cx+12,GY-36,cx+16,GY-40,'#f2efe6')}}};
// ---- zone 4: TOP G-platform (L4) ----
function blocks(g,x,y,n){for(let k=0;k<n;k++){const bx=x+k*10;pR(g,bx,y,10,8,'#7a3a8a');pR(g,bx,y,10,1,'#b070c8');pR(g,bx,y,1,8,'#a058b8');pR(g,bx+9,y,1,8,'#4a1a5a');pR(g,bx,y+7,10,1,'#4a1a5a');pP(g,bx+2,y+2,'#d8a0ec')}}
ZDRAW[900]={mid(g,t,x){const L=T_[4];const py=196;blocks(g,x-4,py,4);
  const got=t>L.top2;if(!got){const fy=py-10+(Math.floor(t*4)%2);SPR.item(g,'crown',x+10,fy);if(t>L.G-.05)sparkle(g,x+24,fy-2,t)}
  const lab=pop(t,L.G);if(lab!==null&&t<L.top2+.1)big(g,'TOP G',x+16,py-26+lab,'#ff3b4a',8);
  // rival hopper efter kronen og misser
  const rx=x+40;let ry=GY,rp='idle',rf=-1,face=null;if(t>L.Top&&t<L.Top+.7){const a=(t-L.Top)/.7;ry=GY-Math.round(Math.sin(a*PI)*44);rp='jump'}if(t>L.Top+.7){face='sad'}
  SPR.dude(g,{k:'rival',x:rx-Math.round(lin(t,L.Top,L.Top+.35)*10),y:ry,f:rf,pose:rp,face})},
 front(g,t,x){const L=T_[4];if(t>L.skadet-.05&&t<L.end+.3){const hx=x-40;aura(g,hx,GY-20,t,'#b070ff');const b=pop(t,L.skadet);if(b!==null){pWin(g,hx-30,172+b,60,13,{e2:'#b070ff',bg:'#2a0e3a'});SPR.item(g,'skull',hx-27,175+b,{out:false});pT(g,'SKADET',hx-17,175+b,'#e0a0ff',8,'left',null)}}}};
// ---- zone 5: RÅDHUSTÅRN 85:00 (L5) ----
ZDRAW[1100]={back(g,t,x){const L=T_[5];const tx=x+30;pR(g,tx-14,104,28,148,'#6a2e2e');pR(g,tx-14,104,2,148,'#8a3e3e');pR(g,tx+12,104,2,148,'#4a1e22');pPoly(g,[[tx-16,104],[tx+16,104],[tx+1,70],[tx-1,70]],'#3a3a5a');pR(g,tx,62,1,8,'#c9a040');
  for(let k=0;k<6;k++)pR(g,tx-10,130+k*18,4,7,'#ffd36e'),pR(g,tx+6,130+k*18,4,7,'#ffd36e');
  const on=t>L.k85;pR(g,tx-17,108,34,15,INK);pR(g,tx-16,109,32,13,'#1a0a10');pT(g,on?'85:00':'23:59',tx,112,on&&blink(t,6)?'#ffffff':'#ff3b4a',8,'center',null);if(on&&t<L.k85+.4)pDi(g,tx-30,96,60,40,'#ff3b4a',.25)},
 mid(g,t,x){const L=T_[5];const b=L.ballade;if(t<b-.45)return;// banden løber ind
  if(t<b){const a=(t-b+.45)/.45;for(let k=0;k<3;k++)SPR.dude(g,{k:'gang',x:x+100-a*60+k*14,y:GY,f:-1,pose:'run',ph:t*3+k*.3})}
  else{const a=t-b,cx=x-6,cy=GY-22;// slagsmåls-sky
   const r=18+Math.floor(a*20)%3;for(let k=0;k<9;k++){const an=k/9*TAU+a*3,px=cx+Math.cos(an)*r*1.2,py=cy+Math.sin(an)*r*.7;pD(g,px,py,9,'#d8d0e8');pD(g,px-1,py-1,7,'#f2efe6')}pD(g,cx,cy,16,'#f2efe6');
   const f=Math.floor(a*12);for(let k=0;k<4;k++){const an=(f*1.7+k*1.6),px=cx+Math.cos(an)*18,py=cy+Math.sin(an)*12;if(k%2)pL(g,px,py,px+Math.cos(an)*8,py+Math.sin(an)*6,'#2a2838',3);else pL(g,px,py,px+Math.cos(an)*8,py+Math.sin(an)*6,'#efe6d2',3);pR(g,px+Math.cos(an)*8-1,py+Math.sin(an)*6-1,3,3,'#c78b66')}
   for(let k=0;k<5;k++){const an=a*5+k*1.3;pStar(g,cx+Math.cos(an)*22,cy-14+Math.sin(an)*6,1,k%2?'#ffd23f':'#ff3b4a')}
   const w=['POW!','BAM!','ZAP!'][Math.floor(a*4)%3];big(g,w,cx+((Math.floor(a*4)%2)?16:-14),cy-38,'#ffd23f',8)}}};
// ---- zone 6: LAB (L6) ----
ZDRAW[1300]={back(g,t,x){WORLD.room(g,x-80,160,{wall:'#244a46',floor:'#3a4a4a',sign:'LAB',sc:'#2c9c4c',wx:100});
  pR(g,x-66,GY-56,40,2,'#8a8aa0');for(let k=0;k<5;k++){pR(g,x-64+k*8,GY-66,4,10,'#cfe8ff');pR(g,x-63+k*8,GY-61,2,5,['#56e07a','#ff4fa3','#3ee8ff','#ffd23f','#56e07a'][k])}
  pR(g,x-10,GY-24,60,3,'#c9cfdc');pR(g,x-8,GY-21,2,15,'#8a8aa0');pR(g,x+46,GY-21,2,15,'#8a8aa0');pDi(g,x-20,GY-80,80,74,'#56e07a',.05)},
 mid(g,t,x){const L=T_[6];const rx=x+30;const up=t>L.find;
  for(let k=0;k<3;k++){pR(g,x+4+k*7,GY-31,3,7,'#cfe8ff');pR(g,x+5+k*7,GY-28,1,4,'#56e07a')}
  SPR.dude(g,{k:'rival',x:rx,y:GY,f:-1,pose:up?'hold':'idle',face:up?'shock':null,item:up?(c,hx,hy)=>{SPR.item(c,'tube',hx-2,hy-11,{out:false})}:null});
  const z=pop(t,L.glas);if(z!==null){const zx=rx-16,zy=170+z;pWin(g,zx-14,zy-2,30,40,{e2:'#56e07a'});const tb=SPR.item(g,'tube',0,0,{out:false});g.save();g.translate(zx-4,zy+3);g.scale(2,2);g.drawImage(tb,0,0);g.restore();
   for(let k=0;k<4;k++){const a=((t*1.5+k*.27)%1);pD(g,zx+2+(k%2)*3,zy+28-a*24,1,'#c8ffd8')}sparkle(g,zx+12,zy+2,t,'#56e07a')}}};
// ---- zone 7: BAR (L7) ----
ZDRAW[1500]={back(g,t,x){WORLD.room(g,x-80,160,{wall:'#3a1e3e',floor:'#2a1a2a',sign:'BAR',sc:'#ff4fa3',win:false});
  for(let r=0;r<2;r++){pR(g,x-70,GY-62+r*14,140,2,'#6a4a2a');for(let k=0;k<12;k++){const c=['#56e07a','#ff9a3c','#3ee8ff','#ff4fa3','#ffd23f','#cfe8ff'][(k+r*2)%6];pR(g,x-66+k*11,GY-72+r*14,4,10,c);pR(g,x-65+k*11,GY-75+r*14,2,3,c)}}
  const n=blink(t,2);pR(g,x-14,GY-88,28,1,n?'#ff4fa3':'#a8307a')},
 mid(g,t,x){const L=T_[7];// disk
  pR(g,x-74,GY-30,148,4,'#8a5a34');pR(g,x-74,GY-30,148,1,'#b07a4a');pR(g,x-74,GY-26,148,20,'#5a3820');for(let k=x-70;k<x+74;k+=12)pR(g,k,GY-24,1,16,'#4a2a18');
  const cl=t>L.bror?Math.min(1,(t-L.bror)/.12):0;const g1=x-14+Math.round(cl*5),g2=x+14-Math.round(cl*5);
  SPR.dude(g,{k:'hero',x:x-30,y:GY,pose:'hold',item:null});SPR.dude(g,{k:'gang',x:x+30,y:GY,f:-1,pose:'hold',head:'bf'});
  const lit=t>L.drinks;SPR.item(g,'glass',g1-4,GY-41,{pal:lit?{o:blink(t,8)?'#ff4fa3':'#9a6af0'}:null});SPR.item(g,'glass',g2-4,GY-41);
  const py=dropY(t,L.find-.05,150,GY-36,.45);if(py!==null&&t<L.drinks)SPR.item(g,'pill',g1-3,py);
  if(lit){for(let k=0;k<5;k++){const a=((t*2+k*.2)%1);pP(g,g1-2+k*1.2,GY-36-a*12,k%2?'#ff4fa3':'#ffe9a8')}if(t<L.drinks+.15)pDi(g,g1-12,GY-50,24,20,'#ff4fa3',.4)}
  if(cl>=1&&t<L.bror+.5){sparkle(g,x,GY-46,t);pT(g,'SKÅL!',x,GY-58,'#ffd23f',8,'center')}}};
// ---- zone 8: VIL DU SNAKKE? (L8) ----
function sneaker(g,x,y){pR(g,x-9,96,18,y-120,'#626878');pR(g,x-9,96,3,y-120,'#474c5e');pR(g,x+7,96,2,y-120,'#474c5e');pR(g,x-14,y-14,22,10,'#f2efe6');pR(g,x-14,y-14,22,1,'#ffffff');pR(g,x+8,y-10,10,6,'#f2efe6');pR(g,x-16,y-4,36,4,'#e02a3c');pR(g,x-16,y,36,2,'#a8182a');pR(g,x-10,y-14,2,10,'#c4b79a');pR(g,x-6,y-12,12,1,'#3e8ed8');pR(g,x-8,y-26,14,12,'#6a7080');pR(g,x-8,y-26,2,12,'#4c5164')}
ZDRAW[1700]={back(g,t,x){shop(g,x-84,74,{wall:'#3a5a7a',sign:'KIOSK',sc:'#e02a3c',aw:'#e02a3c',inside:(g,wx,wy,ww)=>{for(let r=0;r<3;r++){pR(g,wx+2,wy+9+r*10,ww-4,1,'#8a5a34');for(let k=wx+3;k<wx+ww-3;k+=3)pR(g,k,wy+4+r*10,2,5,['#e02a3c','#3e8ed8','#56e07a','#ffd23f','#ff4fa3'][(k+r)%5])}}})},mid(g,t,x){const L=T_[8];const rx=x+34;SPR.dude(g,{k:'rival',x:rx,y:GY,f:-1,face:t>L.talefod?'ko':null});
  const s=pop(t,L.snak);if(s!==null){const flat=t>L.talefod?Math.min(1,(t-L.talefod)/.08):0;const wy=176+s,h=Math.round(34-flat*28);
   if(flat<1){pWin(g,x-28,wy+(34-h),56,h,{e2:'#ffd23f',title:'SNAK?'});if(h>20){const cur=t<L.ikk?0:1;pT(g,'JA',x-8,wy+10,cur===0?'#f2efe6':'#6b6890',8,'left',null);pT(g,'NEJ',x-8,wy+21,cur===1?'#ff3b4a':'#6b6890',8,'left',null);if(blink(t,4))pT(g,'▶',x-20,wy+10+cur*11,'#ffd23f',8,'left',null)}}
   else{pR(g,x-30,GY-6+ (0),60,4,'#f2efe6');pR(g,x-30,GY-6,60,1,'#ffd23f')}}
  const fy=dropY(t,L.talefod-.12,90,GY-4,.12);if(fy!==null&&t<L.talefod+.7){const up=t>L.talefod+.4?Math.round((t-L.talefod-.4)*400):0;sneaker(g,x,fy-up);if(t<L.talefod+.15)big(g,'STAMP!',x,150,'#ff3b4a',8)}}};
// ---- zone 9: MIKROFONER + GAVEBOD (L9) ----
ZDRAW[1900]={back(g,t,x){shop(g,x-84,74,{wall:'#4a2e5a',sign:'PLADER',sc:'#9a6af0',aw:'#9a6af0',inside:(g,wx,wy,ww)=>{for(let k=0;k<3;k++){const cx=wx+8+k*14,cy=wy+14+(k%2)*8;pD(g,cx,cy,6,'#16121e');pD(g,cx,cy,2,['#ff3b4a','#ffd23f','#3ee8ff'][k]);pP(g,cx,cy,'#16121e')}}})},mid(g,t,x){const L=T_[9];const rx=x+42;const hit=t>L.mik;
  SPR.dude(g,{k:'rival',x:rx+(hit?Math.min(6,Math.round((t-L.mik)*40)):0),y:GY,f:-1,face:hit?'shock':null,flash:hit&&t<L.mik+.1?'#ffffff':null});
  if(t>L.komm&&t<L.gave+.1){for(let k=0;k<4;k++){const a=((t-L.komm)*1.6+k*.25)%1;const wx=x-30+a*64,r=4+a*10;for(let j=-3;j<=3;j++){const an=j*.28;pP(g,wx+Math.cos(an)*r,GY-34+Math.sin(an)*r*1.3,k%2?'#3ee8ff':'#ffd23f')}}}
  const gy=dropY(t,L.gave-.3,110,GY-11,.3);if(gy!==null){const open=t>L.gave+.25;const gx=x+6;if(!open)SPR.item(g,'gift',gx,gy);else{SPR.item(g,'gift',gx,GY-11);const a=t-L.gave-.25;SPR.item(g,'giftLid',gx-6-Math.round(a*20),GY-26-Math.round(Math.sin(Math.min(1,a*3))*12));
    const my=GY-24-Math.round(Math.min(1,a*4)*14);SPR.item(g,'mic',gx+3,my);sparkle(g,gx+12,my-2,t);const b=pop(t,L.gave+.3);if(b!==null)big(g,'+1 MIC',gx+6,my-14+b,'#56e07a',8)}
   if(t<L.gave+.05&&t>L.gave-.05)pB(g,gx+6,GY-6,t-L.gave+.05,10,{sp:30,gr:60,cols:['#f2efe6'],seed:9})}}};
// ---- zone 10: VÆRE NOGET (L10) ----
ZDRAW[2100]={mid(g,t,x){const L=T_[10];blocks(g,x-10,214,2);blocks(g,x+16,182,3);pR(g,x+28,164,2,18,'#8a8aa0');pR(g,x+30,164,22,9,'#ffd23f');pR(g,x+30,164,22,1,'#ffe9a8');pT(g,'NOGET',x+31,165,'#7a3a00',8,'left',null);sparkle(g,x+56,162,t);
  const rx0=x+8,j1=L.du,j2=L.noget;let rx=rx0,ry=GY,pose='idle',face=null,rot=0;
  if(t>j1&&t<j1+.35){const a=(t-j1)/.35;rx=rx0-8+a*4;ry=Math.round(GY-a*38+(-Math.sin(a*PI)*14));pose='jump'}else if(t>=j1+.35&&t<j2){rx=rx0-4;ry=214;pose='idle'}
  else if(t>=j2){const a=(t-j2);if(a<.25){rx=rx0-4+a*40;ry=Math.round(214-Math.sin(a/.25*PI*.5)*20);pose='jump'}else if(a<.55){const b=(a-.25)/.3;rx=rx0+6+b*4;ry=Math.round(194+b*b*58);pose='fall';face='shock'}else{rx=rx0+10;ry=GY;pose='lie';rot=1;face='ko'}}
  SPR.dude(g,{k:'rival',x:rot?rx+16:rx,y:rot?GY-4:ry,f:-1,pose,face,rot});if(t>j2+.55)dizzy(g,rx+30,GY-12,t)}};
// ---- zone 11: TIMER NOK (L11) ----
ZDRAW[2300]={back(g,t,x){shop(g,x-84,80,{wall:'#5a3a2a',sign:'URMAGER',sc:'#c9a040',aw:'#2a6a5a',inside:(g,wx,wy,ww)=>{for(let k=0;k<3;k++){const cx=wx+9+k*16,cy=wy+12+(k%2)*10,an=t*(2+k)*(t>T_[11].timer?8:1);pD(g,cx,cy,5,'#f2efe6');pRing(g,cx,cy,5,'#8a5a34');pL(g,cx,cy,cx+Math.round(Math.cos(an)*4),cy+Math.round(Math.sin(an)*4),INK);pL(g,cx,cy,cx,cy-3,INK)}}});pR(g,x-8,GY-96,1,12,'#2a2040');pD(g,x-8,GY-80,7,'#c9a040');pD(g,x-8,GY-80,5,'#f2efe6');const an=t*(t>T_[11].timer?30:.5);pL(g,x-8,GY-80,x-8+Math.round(Math.cos(an)*4),GY-80+Math.round(Math.sin(an)*4),INK)},mid(g,t,x){const L=T_[11];const rx=x+34;const emp=t>L.timer+.2;SPR.dude(g,{k:'rival',x:rx,y:GY,f:-1,pose:'hold',face:emp?'sad':null,item:(c,hx,hy)=>SPR.item(c,emp?'hourE':'hour',hx-5,hy-11,{out:false})});
  const b=pop(t,L.timer+.25);if(b!==null&&t<L.end+.05){big(g,'TIME UP!',x,150+b,blink(t,8)?'#ff3b4a':'#ffd23f',16)}}};
// ---- zone 12: KAMP / KO / BÆNK / TRIP (L12–L14) ----
function fightHud(g,t,hp1,hp2){pR(g,4,101,74,8,INK);pR(g,5,102,72,6,'#3a0e1a');pR(g,5,102,Math.round(72*hp1),6,'#ffd23f');pR(g,5,102,Math.round(72*hp1),1,'#fff4a0');
 pR(g,102,101,74,8,INK);pR(g,103,102,72,6,'#3a0e1a');const w=Math.round(72*hp2);pR(g,175-w,102,w,6,'#ff3b4a');pR(g,175-w,102,w,1,'#ff9aa4');
 pT(g,'MOWGLI',5,111,'#f2efe6',8,'left');pT(g,'DIG',175,111,'#f2efe6',8,'right');pR(g,80,99,20,13,INK);pT(g,'99',90,102,'#ffd23f',8,'center',null)}
ZDRAW[2500]={back(g,t,x){const y=GY-62;pR(g,x-92,y,184,62,'#4a2234');for(let r=0;r<62;r+=5){pR(g,x-92,y+r,184,1,'#38182a');for(let k=(r/5%2)*6;k<184;k+=12)pR(g,x-92+k,y+r,1,5,'#38182a')}pR(g,x-92,y,184,2,'#6a3448');
  const gt=(s_,gx,gy,c1,c2)=>{pT(g,s_,gx+2,gy+2,INK,16,'left',null);pT(g,s_,gx,gy,c1,16,'left',c2)};gt('CPH',x-60,y+10,'#3ee8ff','#1c4a8a');gt('1V1',x+12,y+30,'#ff4fa3','#6a1a4a');
  for(let k=0;k<40;k++){const xx=x+30+k,yy=y+8;for(let j=0;j<22;j+=4)pP(g,xx,yy+((j+k)%8<4?j:j+2),'#8a88a0')}pR(g,x+29,y+6,1,26,'#5a586e');pR(g,x+70,y+6,1,26,'#5a586e');
  pR(g,x-86,GY-20,26,20,'#2e5a3a');pR(g,x-88,GY-22,30,3,'#3e7a4a');pR(g,x-80,GY-14,14,2,'#1e3a26')},
 mid(g,t,x){const L=T_[12],M=T_[13],N=T_[14];const bx=x+50;// bænk
  pR(g,bx-14,GY-10,30,3,'#8a5a34');pR(g,bx-14,GY-16,30,2,'#8a5a34');pR(g,bx-12,GY-7,2,7,'#3a2a1a');pR(g,bx+12,GY-7,2,7,'#3a2a1a');
  // rival-tilstand
  let rx=x+26,ry=GY,pose='guard',face='angry',rot=0,fl=null;const p1=L.fuck,p2=L.dig,up=L.op;
  if(t>p1&&t<p1+.08)fl='#ffffff';if(t>p2&&t<p2+.08)fl='#ffffff';if(t>p1)rx+=3;if(t>p2)rx+=3;
  let pv=0;if(t>up){const a=t-up;if(a<.45){ry=Math.round(GY-Math.sin(a/.45*PI)*70);rot=Math.floor(a*16)%4;pose='ko';face='ko';rx+=a*16;pv=20}else{ry=GY;rot=1;pose='lie';face='ko';rx=x+40}}
  if(t>M.sut+.0)face='ko';
  if(t>N.ned-.1){const a=t-N.ned+.1;if(a<.3){rx=x+30+a*60;ry=Math.round(GY-Math.sin(a/.3*PI)*22);rot=0;pose='jump';face=null}else{rx=bx;ry=GY-9;rot=0;pose='sit';face=t>N.trip?'shock':'sad'}}
  SPR.dude(g,{k:'rival',x:rot===1&&!pv?rx+16:rx,y:rot===1&&!pv?GY-4:ry,f:-1,pose,face,rot,flash:fl,pv});
  if(t>up+.45&&t<N.ned-.1)dizzy(g,rx+18,GY-14,t);
  if(t>M.sut&&t<N.ned-.1){const s=pop(t,M.sut);SPR.item(g,'sut',x+40-14,GY-15+s);const b=pop(t,M.sut+.05);if(b!==null&&t<M.end)big(g,'SUT!',x+28,200+b,'#3ee8ff',16)}
  // regnbue-pille (trip)
  if(t>N.trip-.5&&t<N.trip){const a=(t-N.trip+.5)/.5;const px=x-18+Math.round(Math.sin(a*PI*3)*4),py=Math.round(110+a*(GY-48-110));for(let k=0;k<6;k++)pR(g,px-5+k*2,py,2,4,['#ff3b4a','#ff9a3c','#ffd23f','#56e07a','#3ee8ff','#9a6af0'][k]);pR(g,px-5,py-1,12,1,'#f2efe6');sparkle(g,px+8,py-3,t)}
  if(t>L.t0&&t<L.end+.05)fightHud(g,t,1,t<p1?1:t<p2?.6:t<up?.3:0)},
 front(g,t,x){const L=T_[12];const ro=pop(t,L.en1);if(ro!==null&&t<L.en2)big(g,'ROUND 1',x,150+ro,'#f2efe6',16);const fi=pop(t,L.en2);if(fi!==null&&t<L.nok)big(g,'FIGHT!',x,150+fi,'#ffd23f',16);
  for(const[tt,k]of[[L.fuck,0],[L.dig,1],[L.op,2]]){if(t>tt&&t<tt+.12){const hx=x+16+k*2,hy=GY-28-k*8;pStar(g,hx,hy,4,'#ffffff');pStar(g,hx,hy,2,'#ffd23f')}}
  if(t>L.dig&&t<L.oh)pT(g,(t>L.op?3:2)+' HIT',x+40,188,'#ffd23f',8,'center');
  const ko=pop(t,L.oh);if(ko!==null&&t<L.end+.1){big(g,'K.O.',x,160+ko,blink(t,10)?'#ff3b4a':'#ffd23f',32)}}};
// ---- zone 13: DISS + TOILET (L15) ----
ZDRAW[2700]={back(g,t,x){const bx=x-80;pR(g,bx,GY-60,34,60,'#2e6a4a');pR(g,bx,GY-60,34,2,'#4a9a6a');pR(g,bx-2,GY-64,38,4,'#1e4a32');pR(g,bx+4,GY-52,26,12,INK);pR(g,bx+5,GY-51,24,10,'#1e4a32');pT(g,'WC',bx+17,GY-49,'#f2efe6',8,'center',null);pR(g,bx+9,GY-36,16,36,'#1e4a32');pP(g,bx+22,GY-18,'#ffd23f')},mid(g,t,x){const L=T_[15];const rx=x+44;SPR.dude(g,{k:'rival',x:rx,y:GY,f:-1,pose:t>L.diss1&&t<L.pis?'throw':'idle',ph:t*3,face:'angry'});
  const tx=x+6,ty=dropY(t,L.pis-.25,110,GY-12,.25);
  const ls=['D','I','S','S'];for(const[t0,o]of[[L.diss1,0],[L.diss2,1]]){for(let k=0;k<4;k++){const a=t-t0-k*.05;if(a<0)continue;let lx,ly,col='#ff3b4a';
    if(a<.3){lx=rx-6-a*170;ly=GY-34+o*6}else{const b=a-.3;lx=Math.min(x-28+b*30+k*3,x-6+k*7+o*3);ly=Math.min(GY-8,GY-34+o*6-b*60+b*b*140)}
    if(t>L.pis&&ty!==null){const c=Math.min(1,(t-L.pis)/.4),an=c*12+k;lx=lx+(tx+6-lx)*c+Math.cos(an)*(1-c)*6;ly=ly+(GY-14-ly)*c}if(t>L.pis+.4)continue;pT(g,ls[k],lx,ly,col,8,'left')}}
  if(t>L.diss1-.1){pDi(g,x-52,GY-44,24,42,'#3ee8ff',.12);for(let a=0;a<48;a++){const an=a/48*TAU;if((a+Math.floor(t*14))%3===0)continue;pR(g,x-40+Math.cos(an)*12,GY-22+Math.sin(an)*21,1,1,'#3ee8ff')}if(t>L.diss1+.3&&t<L.diss1+.4||t>L.diss2+.3&&t<L.diss2+.4)pStar(g,x-30,GY-34,3,'#ffffff')}
  if(ty!==null){SPR.item(g,'toilet',tx,ty);if(t>L.pis+.15){const a=t-L.pis;for(let k=0;k<6;k++){const an=a*14+k;pP(g,tx+6+Math.cos(an)*3,GY-10+Math.sin(an)*1,'#3ee8ff')}const b=pop(t,L.pis+.2);if(b!==null)big(g,'SKYL!',tx+6,190+b,'#3ee8ff',8)}}}};
// ---- zone 14: SCENE + BLITZ (L19) ----
ZDRAW[2900]={back(g,t,x){const L=T_[19];const on=t>L.scen;pR(g,x-80,120,160,3,'#3a3456');for(let k=0;k<5;k++){const lx=x-64+k*32;pR(g,lx-2,123,5,5,'#2a2440');if(on){const c=['#ff4fa3','#3ee8ff','#ffd23f','#9a6af0','#56e07a'][k];pPoly(g,[[lx-1,128],[lx+2,128],[lx+14-k*7,GY-14],[lx-14+ (4-k)*7,GY-14]],c);}}
  if(on){g.globalAlpha=1;}pR(g,x-80,GY-14,160,14,'#2a2440');pR(g,x-80,GY-14,160,1,'#5e5688');for(const sx of[-74,62]){pR(g,x+sx,GY-44,12,30,'#16141e');pD(g,x+sx+6,GY-36,3,'#3a3456');pD(g,x+sx+6,GY-23,4,'#3a3456')}},
 mid(g,t,x){},
 front(g,t,x){const L=T_[19];// publikum med telefoner
  for(let k=0;k<9;k++){const px=x-80+k*20+(k%2)*4,py=GY+2+(k%3)*2+((bi(t)+k)%2);pD(g,px,py,6,['#2a2838','#3a2e2a','#1c1822'][k%3]);pR(g,px-6,py+5,13,10,['#3e3a5a','#5a2a3a','#2a4a5a'][k%3]);
   if(t>L.scen&&k%2===0){const ph=PX.spr(SPR.MAPS.phone,SPR.PAL,'ph');const fl=t>L.blitz&&t<L.blitz+.4&&((k+Math.floor(t*16))%3===0);pR(g,px+4,py-14,5,7,INK);pR(g,px+5,py-13,3,5,fl?'#ffffff':'#3ee8ff');pR(g,px+5,py-7,2,4,'#c78b66')}}}};
// ---- zone 15: PIGEN (L20) ----
ZDRAW[3100]={back(g,t,x){pR(g,x+20,150,50,10,'#2a2440');pT(g,'BACKSTAGE',x+45,151,blink(t,2)?'#ff4fa3':'#a8307a',8,'center',null)},
 mid(g,t,x){const L=T_[20];const b=L.bitch;const bfx=x+60;SPR.dude(g,{k:'bf',x:bfx,y:GY,f:-1,face:t>b+.4?'shock':null});
  let gx=x+44,gp='idle',gf=-1;if(t>b-.1){const a=cl((t-b+.1)/.55);gx=Math.round(x+44-a*44);gp=a<1?'walk':'idle';gf=-1}
  SPR.dude(g,{k:'girl',x:gx,y:GY,f:gf,pose:gp,ph:t*2,face:t>b+.45?'love':null});
  if(t>L.rap&&t<b){for(let k=0;k<3;k++){const a=((t-L.rap)*1.5+k*.33)%1;SPR.item(g,'note',x-36+a*20+k*4,GY-50-a*20,{pal:{k:'#ffd23f'},out:false})}}
  const h=pop(t,b+.45);if(h!==null){SPR.item(g,'heart',x-6,GY-60+h);pT(g,'+1',x+4,GY-60+h,'#ff3b4a',8,'left')}if(t>b+.5)SPR.item(g,'heartE',bfx-3,GY-58,{out:false,pal:{X:'#9a96b0'}})}};
// ---------- helten pr. linje ----------
// dx = forskydning fra zonens midte; resten sendes til SPR.dude
const HERO={
 0:t=>({dx:-40,pose:'idle',face:t>T_[0].fis+.4?'grin':null}),
 1:t=>({dx:-50,pose:t>T_[1].blod?'shrug':'idle'}),
 2:t=>({hide:1,dx:-30}),
 3:t=>(t<T_[3].end-.1?{hide:1,dx:-4}:{dx:-4,pose:'jump'}),
 4:t=>{const L=T_[4];if(t>L.top2-.15&&t<L.top2+.25){const a=(t-L.top2+.15)/.4;return{dx:-40+a*8,dy:-Math.round(Math.sin(a*PI)*30),pose:'jump'}}return{dx:-40+(t>L.top2?8:0),pose:t>L.skadet?'cheer':'idle',face:t>L.skadet?'crazy':null,item:t>L.top2?(c,hx,hy)=>SPR.item(c,'crown',hx-5,hy-9,{out:false}):null}},
 5:t=>(t>T_[5].ballade?{hide:1,dx:-46}:{dx:-46,pose:'guard'}),
 6:t=>({dx:-48,pose:t>T_[6].glas?'point':'idle'}),
 7:t=>({hide:1,dx:-30}),
 8:t=>({dx:-44,pose:t>T_[8].talefod?'cheer':t>T_[8].ikk?'shrug':'idle',face:t>T_[8].talefod?'grin':null}),
 9:t=>({dx:-46,pose:'mic',ph:t,item:(c,hx,hy)=>SPR.item(c,'mic',hx-2,hy-6,{out:false})}),
 10:t=>({dx:-52,pose:t>T_[10].noget+.5?'shrug':'idle',face:t>T_[10].noget+.5?'grin':null}),
 11:t=>({dx:-48,pose:t>T_[11].timer?'point':'idle'}),
 12:t=>{const L=T_[12];if(t>L.nok-.05&&t<L.op+.3){const k=t<L.fuck?'run':t<L.op?'punch':'upper';return{dx:-8,pose:k,ph:t*3}}return{dx:-28,pose:t>L.oh?'cheer':'guard',face:t>L.oh?'grin':null}},
 13:t=>({dx:-20,pose:'idle',face:'grin'}),
 14:t=>{const N=T_[14];if(t>N.trip-.05){return{dx:-18,pose:'cheer',face:'crazy',rainbow:1}}return{dx:-20,pose:'point'}},
 15:t=>({dx:-40,pose:'guard'}),
 19:t=>{const L=T_[19];return{dx:-4,dy:-14,pose:t>L.blitz?'shrug':'mic',item:t>L.blitz?null:(c,hx,hy)=>SPR.item(c,'mic',hx-2,hy-6,{out:false})}},
 20:t=>({dx:-40,pose:t>T_[20].bitch+.5?'cheer':'mic',face:t>T_[20].bitch+.5?'grin':null,item:t>T_[20].bitch+.5?null:(c,hx,hy)=>SPR.item(c,'mic',hx-2,hy-6,{out:false})}),
};
const WL=Object.keys(ZONE).map(Number).sort((a,b)=>a-b);// verdens-linjer
// kamera: x for venstre kant. Panorering ind i linje i, hvis dens overgang er 'pan'
function camAt(t){let i=-1;for(const l of WL)if(t>=SCN[l].t0)i=l;if(i<0)return ZONE[0]-90;const tx=ZONE[i]-90;const pr=prevW(i);
 if(SCN[i].tin==='pan'&&pr!=null&&t<SCN[i].t0+SCN[i].td){const p=eio(lin(t,SCN[i].t0,SCN[i].t0+SCN[i].td));return Math.round(ZONE[pr]-90+(tx-ZONE[pr]+90)*p)}return tx}
function prevW(i){const k=WL.indexOf(i);return k>0?WL[k-1]:null}
function heroAt(t){let i=-1;for(const l of WL)if(t>=SCN[l].t0)i=l;if(i<0)i=0;const tt=Math.max(t,-1);const h=HERO[i](tt);const pr=prevW(i);
 if(SCN[i].tin==='pan'&&pr!=null&&t<SCN[i].t0+SCN[i].td){const a=HERO[pr](SCN[i].t0),b=h;const p=eio(lin(t,SCN[i].t0,SCN[i].t0+SCN[i].td));if(ZONE[pr]!==ZONE[i])return{x:Math.round(ZONE[pr]+a.dx+(ZONE[i]+b.dx-ZONE[pr]-a.dx)*p),pose:'run',ph:t*3.2}}
 return{...h,x:ZONE[i]+h.dx}}
function trainAt(t){for(const t0 of[4.6,21.0,42.6]){const a=t-t0;if(a>0&&a<1.1)return-20+a*380}return null}
function worldDraw(g,t){const cam=camAt(t);WORLD.bg(g,cam,{beat:bi(t),t});const vis=Object.keys(ZDRAW).map(Number).filter(zx=>Math.abs(zx-cam-90)<220);
 for(const zx of vis)ZDRAW[zx].back&&ZDRAW[zx].back(g,t,zx-cam);WORLD.street(g,cam,{tx:trainAt(t)});for(const zx of vis)ZDRAW[zx].mid&&ZDRAW[zx].mid(g,t,zx-cam);
 const h=heroAt(t);if(!h.hide){const o={k:'hero',x:h.x-cam,y:GY+(h.dy||0),pose:h.pose,ph:h.ph,face:h.face,item:h.item,f:h.f||1,rot:h.rot||0};if(h.rainbow)o.flash=['#ff3b4a','#ffd23f','#56e07a','#3ee8ff','#9a6af0'][Math.floor(t*15)%5];if(h.rainbow)g.globalAlpha=1;SPR.dude(g,o);if(h.rainbow){aura(g,h.x-cam,GY-20,t,'#ffffff')}}
 for(const zx of vis)ZDRAW[zx].front&&ZDRAW[zx].front(g,t,zx-cam)}
// ---------------- spil-skærme ----------------
function scrBg(g,c1,c2,t){pR(g,0,0,180,320,c1);for(let y=0;y<320;y+=8)for(let x=((y/8)%2)*8;x<180;x+=16)pR(g,x,y,8,8,c2)}
let PORT=null;// pixel-portræt af rapperen (fra brugerens foto)
function vsScreen(g,t){const L=T_[16];scrBg(g,'#120d2a','#160f32',t);const sl=Math.min(1,(t-L.t0)/.25);
 pPoly(g,[[0,96],[112-60*(1-sl),96],[68-60*(1-sl),262],[0,262]],'#ffd23f');pPoly(g,[[180,96],[112+60*(1-sl),96],[68+60*(1-sl),262],[180,262]],'#e02a3c');
 for(let y=96;y<262;y+=4){pR(g,0,y,180,1,'rgba(0,0,0,.12)')}
 if(PORT){const px=Math.round(-60+60*sl)+6;g.drawImage(PORT,px,124);pT(g,'MOWGLI',px+30,246,'#120d1c',8,'center',null)}
 const rx=Math.round(176-56*sl);const hm=PX.spr(SPR.HEADS.rival,{c:'#1a0a10',C:'#0a0408',s:'#1a0a10',S:'#0a0408',h:'#1a0a10',b:'#0a0408',e:'#ff3b4a',m:'#1a0a10'},'rivsil');g.save();g.translate(rx,134);g.scale(5,5);g.drawImage(hm,0,0);g.restore();pR(g,rx-4,189,58,60,'#1a0a10');pT(g,'DIG',rx+25,246,'#f2efe6',8,'center',null);
 const v=pop(t,L.t0+.2);if(v!==null){big(g,'VS',90,170+v,'#f2efe6',24)}
 const o=pop(t,L.v1);if(o!==null){big(g,'1V1',90,108+o,blink(t,10)?'#ffffff':'#ffd23f',16)}
 if(t>L.suck){const a=Math.min(1,(t-L.suck)/.15);const lc=PX.spr(SPR.MAPS.lolli,SPR.PAL,'lol');g.save();g.translate(rx+18,150-Math.round((1-a)*60));g.scale(2,2);g.drawImage(lc,0,0);g.restore();const b=pop(t,L.suck+.1);if(b!==null)big(g,'SUCKER!',120,212+b,'#ff4fa3',8)}}
function loadScreen(g,t){const L=T_[17];pR(g,0,0,180,320,'#0a1a3a');for(let y=0;y<320;y+=2)pR(g,0,y,180,1,'#0c1e42');
 pWin(g,14,104,152,60,{title:'OPDATERING',e2:'#3ee8ff'});const p=t<L.opd?0:Math.min(.99,Math.pow(lin(t,L.opd,L.rapper+.1),.8)*.99);pR(g,24,124,132,10,INK);pR(g,25,125,Math.round(130*p),8,'#3ee8ff');for(let k=25;k<25+130*p;k+=6)pR(g,k,125,3,8,'#7af0ff');
 pT(g,Math.round(p*100)+'%',90,140,'#f2efe6',8,'center');pT(g,'RAPPER v2.0',90,150,'#9a96b0',8,'center',null);
 const d=pop(t,L.drop);if(d!==null){const cx=90,cy=210+d;const c='#2f6cf0',c2='#1a4ab8';const dia=(x,y)=>{pPoly(g,[[x,y-7],[x+11,y],[x,y+7],[x-11,y]],c);pPoly(g,[[x,y-7],[x+11,y],[x,y+1],[x-11,y]],'#4a86ff')};dia(cx-11,cy-14);dia(cx+11,cy-14);dia(cx-11,cy);dia(cx+11,cy);pPoly(g,[[cx,cy+9],[cx+11,cy+16],[cx,cy+23],[cx-11,cy+16]],c2);
  if(t>L.artist){const a=pop(t,L.artist);SPR.dude(g,{k:'hero',x:cx,y:cy-18+a,pose:'cheer',face:'grin'});big(g,'ARTIST',cx,cy+30+a,'#ffd23f',8)}}
 else pT(g,'HENTER...',90,200,blink(t,4)?'#3ee8ff':'#1c98b8',8,'center')}
function hiScreen(g,t){const L=T_[18];pR(g,0,0,180,320,'#0e0820');for(let k=0;k<40;k++)pP(g,pRnd(k)*180,100+pRnd(k*3)*160,'#3a2e6a');
 big(g,'CHARTEN',90,102,'#ffd23f',16);pT(g,'TOP 5',90,122,'#9a96b0',8,'center');
 const names=['DJ FLOP','RAPPER2','DIG','LABELBOY'],sc=['512000','430500','120000','009900'];const climb=t<L.chart?0:Math.min(1,(t-L.chart)/.35);const pos=4-eio(climb)*4;
 for(let k=0;k<4;k++){const y=Math.round(136+(k+cl(k-pos+1))*16);pT(g,names[k],30,y,'#c9c4ff',8,'left');pT(g,sc[k],172,y,'#c9c4ff',8,'right')}
 const my=Math.round(136+pos*16);pR(g,6,my-3,170,14,climb>=1&&blink(t,8)?'#4a3a00':'#2a1e4a');pR(g,6,my-3,170,1,'#ffd23f');pT(g,'MOWGLI',30,my,'#ffd23f',8,'left');pT(g,climb>=1?'999999':String(Math.round(300+climb*999699)).padStart(6,'0'),172,my,'#ffd23f',8,'right');if(climb>0&&climb<1)for(let k=0;k<4;k++)pR(g,24+k*40,my+12+k%2*3,2,4,'#ffd23f');if(climb>=1)sparkle(g,172,my-4,t);
 for(let k=0;k<5;k++)pT(g,(k+1)+'.',10,136+k*16,Math.abs(136+k*16-my)<8?'#ffd23f':'#9a96b0',8,'left');
 const l=dropY(t,L.label-.2,100,226,.2);if(l!==null){const tear=t>L.shit?Math.min(1,(t-L.shit)/.2):0;const ox=Math.round(tear*14);
  pR(g,64-ox,l,26,34,'#f2efe6');pR(g,90+ox,l,26,34,'#e6dcc2');pT(g,'LAB',66-ox,l+4,INK,8,'left',null);pT(g,'EL',92+ox,l+4,INK,8,'left',null);for(let k=0;k<4;k++){pR(g,68-ox,l+16+k*4,20,1,'#9a96b0');pR(g,92+ox,l+16+k*4,20,1,'#9a96b0')}
  if(tear>0){pL(g,90,l,90,l+34,INK);const x0=pop(t,L.shit);if(x0!==null){pL(g,60,l-4+x0,120,l+38+x0,'#ff3b4a',3);pL(g,120,l-4+x0,60,l+38+x0,'#ff3b4a',3)}}}}
function hallBg(g,t){pR(g,0,0,180,320,'#0c0818');for(let y=230;y<320;y+=6)for(let x=(y/6%2)*6;x<180;x+=12){pR(g,x,y,2,2,'#2a1e5a');pR(g,x+3,y+3,1,1,'#ff4fa3')}
 for(const sx of[-34,150]){pR(g,sx,120,60,190,'#16102a');pR(g,sx+8,140,44,60,'#0a1030');pDi(g,sx+8,140,44,60,['#3ee8ff','#ff4fa3'][sx>0?1:0],.18);pR(g,sx,112,60,10,'#2a1e4a')}
 pR(g,0,100,180,2,blink(t,2)?'#ff4fa3':'#a8307a');pR(g,0,104,180,1,'#3ee8ff')}
function cabinet(g,t,scr){const L=T_[21];// skab: skærm 54..126 x 118..246
 pR(g,38,96,104,224,'#1a1430');pR(g,38,96,104,2,'#3a2e6a');pR(g,40,100,100,16,INK);const on=t>L.gamet;pR(g,42,102,96,12,on&&blink(t,8)?'#ff4fa3':'#a8307a');pT(g,'CPH PLATFORM',90,104,'#fff4c0',8,'center',INK);
 pR(g,48,114,84,136,'#2a2040');pR(g,52,116,76,132,INK);if(scr)scr();pDi(g,54,118,72,128,'#ffffff',.04);
 pR(g,34,250,112,18,'#2a2048');pR(g,34,250,112,1,'#5a4a8a');const jx=t>L.fung?Math.round(Math.sin((t-L.fung)*18)*3):0;pR(g,62+jx,240,3,12,'#c9cfdc');pD(g,63+jx,239,3,'#ff3b4a');
 for(let k=0;k<4;k++){const lit=t>L.fung&&(Math.floor(t*10)+k)%4===0;pD(g,92+k*10,258,3,lit?'#ffffff':['#ff3b4a','#ffd23f','#56e07a','#3ee8ff'][k])}
 pR(g,78,276,24,10,INK);pR(g,86,279,8,4,on&&blink(t,4)?'#ffd23f':'#5a4a00')}
function saveScreen(g,t){const L=T_[22];pR(g,0,0,180,320,'#100c28');for(let y=0;y<320;y+=12)pR(g,0,y,180,1,'#16123a');
 pWin(g,16,104,148,130,{title:'GEM SPIL',e2:'#56e07a'});const c=PX.spr(SPR.MAPS.card,SPR.PAL,'card');g.save();g.translate(70,124);g.scale(4,4);g.drawImage(c,0,0);g.restore();
 if(t>L.taenk){const b=pop(t,L.taenk);pD(g,138,134+b,6,'#ffe9a8');pR(g,136,141+b,5,4,'#9a96b0');if(t>L.klart)for(let k=0;k<6;k++){const an=k/6*TAU;pP(g,138+Math.cos(an)*10,134+b+Math.sin(an)*10,'#ffd23f')}}
 const IC=['crown','eye','heart','clock','tube','glass','pill','mic','gift','hour','lolli','sut'];if(t>L.mem){for(let k=0;k<IC.length;k++){const a=t-L.mem-k*.06;if(a<0||a>.35)continue;const p=a/.35;const sx=k%2?190:-20,sy=110+k*9;SPR.item(g,IC[k],sx+(110-sx)*p,sy+(150-sy)*p,{c:1})}}
 const p=t<L.mem?0:Math.min(1,(t-L.mem)/1);pR(g,30,206,120,8,INK);pR(g,31,207,Math.round(118*p),6,'#56e07a');pT(g,p>=1?'GEMT!':'GEMMER...',90,218,p>=1?'#56e07a':'#f2efe6',8,'center')}
const INV=['crown','eye','heart','clock','tube','glass','pill','mic','gift','hour','lolli','sut','card','potion','coin','skull','bolt','toilet'];
function invScreen(g,t){const L=T_[23];pR(g,0,0,180,320,'#140a1e');pWin(g,10,102,160,94,{title:'INVENTAR',e2:'#ffd23f'});
 const shk=t>L.boll?(Math.floor(t*30)%2?2:-2)*(t<L.boll+.4?1:0):0;g.save();g.translate(shk,0);
 for(let k=0;k<18;k++){const cx=16+(k%6)*25,cy=110+Math.floor(k/6)*26;pR(g,cx,cy,22,22,'#2a1e3a');pR(g,cx,cy,22,1,'#4a3a5a');const a=t-L.t0-.12-k*.075;if(a>0){const c=SPR.item(g,INV[k],cx+11,cy+11+(a<.06?-2:0),{c:1})}}
 const f=pop(t,L.kap);if(f!==null){pWin(g,26,128+f,128,40,{bg:'#3a0612',e2:'#ff3b4a',e1:'#ffd0d4'});pT(g,'HUKOMMELSE',90,138+f,'#ffffff',8,'center',null);pT(g,'FULD!',90,150+f,blink(t,8)?'#ff3b4a':'#ffd23f',8,'center',null)}
 if(t>L.boll){const c='#ffffff';pL(g,60,128,74,148,c);pL(g,74,148,68,168,c);pL(g,74,148,96,142,c);pL(g,96,142,112,160,c);pL(g,96,142,104,126,c);pL(g,112,160,130,152,c)}g.restore()}
function eyeScreen(g,t){const L=T_[24];pR(g,0,0,180,320,'#08060f');const op=pop(t,L.oj);
 if(op!==null){const look=t>L.ser2?Math.round(Math.sin((t-L.ser2)*20)*5):t>L.ser1?4:0;for(const ex of[50,130]){const cy=128+op;pE(g,ex,cy,30,16,'#f2efe6');pE(g,ex,cy+10,30,6,'#d8d0e8');pD(g,ex+look,cy,11,'#7a4a2a');pD(g,ex+look,cy,6,INK);pR(g,ex+look-4,cy-5,3,3,'#ffffff');
   const lid=t>L.reg&&t<L.reg+.15?16:0;if(lid)pR(g,ex-32,cy-17,64,34,'#08060f');pR(g,ex-30,cy-18,60,2,'#3a2a2a')}}
 const e=pop(t,L.reg);if(e!==null&&t<L.fuck){pWin(g,20,160+e,140,30,{bg:'#2a0010',e2:'#ff3b4a',title:'FEJL'});pT(g,'IKKE',90,168+e,'#ffffff',8,'center',null);pT(g,'REGISTRERET',90,178+e,'#ff3b4a',8,'center',null)}
 if(t>L.fuck){const a=t-L.fuck;// sprite-korruption
  for(let k=0;k<24;k++){const y=96+Math.floor(pRnd(k+Math.floor(t*20)*31)*100),w=10+pRnd(k*7+Math.floor(t*20))*60,x=pRnd(k*3+Math.floor(t*20))*180;pR(g,x,y,w,2+pRnd(k)*4,['#ff3b4a','#3ee8ff','#ffd23f','#56e07a','#ff4fa3','#ffffff'][k%6])}
  const s=pop(t,L.fuck);big(g,'GAME',90,118+(s||0),'#ff3b4a',24);big(g,'OVER',90,146+(s||0),'#ff3b4a',24)}}
// ---------------- scene-tabel ----------------
let SCN=[];
function buildScenes(){const E=i=>LS(i+1);
 const L=(i,o)=>{const r={t0:LS(i),end:E(i)};for(const k in o)r[k]=o[k];return r};
 T_=[L(0,{set:W_(0,'set'),fis:W_(0,'fisser'),gyn:W_(0,'gynækologer'),har:W_(0,'har',1)}),
  L(1,{spildt:W_(1,'spildt'),blod:W_(1,'blod'),kirurg:W_(1,'kirurg'),har:W_(1,'har',1)}),
  L(2,{skore:W_(2,'skøre'),psyk:W_(2,'psykolog'),har2:W_(2,'har',1)}),
  L(3,{mow:W_(3,'mowgli'),sover:W_(3,'sover'),over:W_(3,'over')}),
  L(4,{Top:W_(4,'top'),G:W_(4,'g'),top2:W_(4,'top',1),skadet:W_(4,'skadet')}),
  L(5,{k85:W_(5,'8500'),ballade:W_(5,'ballade')}),
  L(6,{find:W_(6,'find'),glas:W_(6,'reagensglas')}),
  L(7,{find:W_(7,'find'),drinks:W_(7,'drinks'),bror:W_(7,'brormand')}),
  L(8,{snak:W_(8,'snak'),ikk:W_(8,'ikk'),talefod:W_(8,'talefod')}),
  L(9,{komm:W_(9,'kommunikerer'),mik:W_(9,'mikrofoner'),gave:W_(9,'gavebod')}),
  L(10,{du:W_(10,'du'),noget:W_(10,'noget')}),
  L(11,{timer:W_(11,'timer')}),
  L(12,{en1:W_(12,'n'),en2:W_(12,'n',1),nok:W_(12,'nok'),fuck:W_(12,'fuck'),dig:W_(12,'dig',1),op:W_(12,'op'),oh:W_(12,'oh')}),
  L(13,{sut:W_(13,'sut')}),
  L(14,{ned:W_(14,'ned'),sidd:W_(14,'siddende'),trip:W_(14,'trip')}),
  L(15,{diss1:W_(15,'diss'),diss2:W_(15,'diss',1),pis:W_(15,'pis')}),
  L(16,{v1:W_(16,'1v1'),suck:W_(16,'suckr')}),
  L(17,{opd:W_(17,'opdaterings'),rapper:W_(17,'rapper'),drop:W_(17,'dropbox'),artist:W_(17,'artist')}),
  L(18,{chart:W_(18,'charten'),label:W_(18,'label'),shit:W_(18,'shit')}),
  L(19,{scen:W_(19,'scener'),blitz:W_(19,'blitz')}),
  L(20,{rap:W_(20,'rapper'),bitch:W_(20,'bitch')}),
  L(21,{gamet:W_(21,'gamet'),fung:W_(21,'fungerer')}),
  L(22,{taenk:W_(22,'tænk'),klart:W_(22,'klart'),mem:W_(22,'memorise')}),
  L(23,{kap:W_(23,'kapaciteten'),boll:W_(23,'bollet')}),
  L(24,{oj:W_(24,'øjnene'),ser1:W_(24,'ser'),ser2:W_(24,'ser',1),reg:W_(24,'registrerer'),fuck:W_(24,'fucked')})];
 T_[3].end=LS(4);
 const wd=(g,t)=>worldDraw(g,t);
 const S=(tin,td,draw,lead=.3,hud=1)=>({tin,td,draw,lead,hud});
 const P_=(d=.42)=>S('pan',d,wd,.2);const tab=[S('cut',0,wd,0),P_(),P_(),P_(),P_(),P_(),P_(),P_(),P_(),P_(),P_(),P_(),
  S('flash',.3,wd,.08,0),S('none',0,wd,.05,0),S('none',0,wd,.05,0),P_(),
  S('wipe',.3,vsScreen,.25,0),S('dis',.3,loadScreen,.25,0),S('mosaic',.3,hiScreen,.25,0),S('wipe',.3,wd,.25),P_(),
  S('cut',0,(g,t)=>cabScene(g,t),.0,0),S('mosaic',.3,saveScreen,.2,0),S('dis',.3,invScreen,.2,0),S('glitch',.2,eyeScreen,.12,0)];
 SCN=tab.map((s,i)=>({...s,t0:LS(i)-s.lead}));SCN[0].t0=-99;
 // ZONE-linjer 13/14 deler kamera med 12
}
const LA_=FIN.mk(180,320),la_=LA_.getContext('2d'),LB_=FIN.mk(180,320),lb_=LB_.getContext('2d');
function cabScene(g,t){const L=T_[21],t0=SCN[21].t0;const p=eio(lin(t,t0,t0+.55));la_.imageSmoothingEnabled=false;la_.clearRect(0,0,180,320);worldDraw(la_,t);
 lb_.imageSmoothingEnabled=false;lb_.clearRect(0,0,180,320);hallBg(lb_,t);cabinet(lb_,t,null);
 const z=2.5+(1-2.5)*p,ox=-135+135*p,oy=-295+295*p;g.imageSmoothingEnabled=false;g.save();g.setTransform(z,0,0,z,ox,oy);g.drawImage(LB_,0,0);g.restore();
 g.imageSmoothingEnabled=z<2.3;g.drawImage(LA_,0,0,180,320,Math.round(54*z+ox),Math.round(118*z+oy),Math.round(72*z),Math.round(128*z));g.imageSmoothingEnabled=false;
 if(p>.9){pDi(g,54,118,72,128,'#ffffff',.04);for(let y=118;y<246;y+=2)pR(g,54,y,72,1,'rgba(0,0,0,.18)')}}
