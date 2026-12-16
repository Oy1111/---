// SOMMER-SCENE — Jakob Theander "Sommer" (55 s, 105 BPM). Én scene-fil til sommer.html (render.mjs) og Remotion (remotion/src/Sommer.tsx).
// Kræver fin.js (FIN) og sommer-tekst.js (SOM_LY).   const sc=SommerScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Stil: lys sommer-filt-collage (N06). Alt er klippet ud af filt og papir med blå-grå papirskygge,
// papirdukker med led, en sol af filt-ringe, sticker-tekst (sort Anton med hvid kant), stop-motion på toere.
// Én bogstavelig scene pr. linje: vennerne letter fra bakken, solen, nonfirmation med flag og sedler i lommen,
// bilen mod "den gode tid", kalenderen, grill-aften, is-tårne, dans på bordet, drip, Nyhavn i 3D-filt med klassen,
// pomfritter og burger, Peter Pan-hat, FORÅR-skiltet der blæser af, strand, årstidshjul, pool, badebro, solsikke,
// hængekøje og hele banden på bakken i solnedgang.
// Udsnit: sang 18,5–73,37 s (præcis 24 takter) = vers 1 + omkvæd ×2. LOOPER: sidste frame = første frame, beatet fortsætter rent.
// INGEN SFX: lyden er kun sangen. Producer-tagget før verset er fjernet (instrumental-stem de første 2 s).
// Kunstneren vises IKKE (ingen fotos). Navne (Zeppy, Loke Lund, Anker) står kun som tekst. Ingen alkohol, ingen logoer.
// Sedler er stiliserede filt-sedler, aldrig 1:1. Brugerens eget vandmærke RAPFRADK er med.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const bk=(x,s=1.7)=>1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2);
const circP=(cx,cy,r,n=28)=>{const P=[];for(let i=0;i<n;i++){const a=i/n*TAU;P.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r])}return P};
const ellP=(cx,cy,rx,ry,n=28,a0=0,a1=TAU)=>{const P=[],full=Math.abs(a1-a0)>=TAU-1e-6,m=full?n:n+1;for(let i=0;i<m;i++){const a=a0+(a1-a0)*i/n;P.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry])}return P};
const starP=(cx,cy,r,n=5,ir=.45,rot=-PI/2)=>{const P=[];for(let i=0;i<n*2;i++){const a=rot+i*PI/n,rr=i%2?r*ir:r;P.push([cx+Math.cos(a)*rr,cy+Math.sin(a)*rr])}return P};
const CONF=['#e24c2e','#f3972c','#fac43e','#4aa0e0','#f4a0b4','#7cc36a','#fbfaf6'];

function SommerScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: længden er præcis 96 beats (24 takter) rundet til hele frames, så beatet fortsætter rent, når videoen starter forfra.
const W=1080,H=1920,BPM=105.001,BEAT=60/BPM,B0=.4425,TOTAL=1646/30;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');let X=M;
const LY=window.SOM_LY||[];const R=FIN.R,mk=FIN.mk;
const step=t=>Math.floor(t*15+1e-4)/15;
const BT=k=>B0+k*BEAT,bph=t=>(((t-B0)/BEAT)%1+1)%1,bi=t=>Math.floor((t-B0)/BEAT+1e-4);
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:99;
const LT=li=>LY[li]?LY[li].t0:99,LE=li=>LY[li]?LY[li].t1:99;
const TITLE=BT(89),HV=[BT(89.5),BT(90),BT(90.5),BT(91)];
// LOOP-slut: titel/outro flyver ud, så glider åbningsbilledet (bakken ved t=0) ned som et papirark -> sidste frame = første frame
const OUTX=BT(94),WIPE0=OUTX+.15,WIPE1=WIPE0+.4;
let WLC,WLX,VIG,CAMO,TS=0;const P={},TP={};let K=[];
let SHADOW={col:'rgba(20,40,70,.32)',b:10,x:5,y:9};
const cut=on=>FIN.cut(X,on,SC,SHADOW);
const rp=(pts,sd,amp=.8)=>FIN.rp(X,pts,amp,sd);
function fillP(pts,col,sd,sh=true,amp=.8){X.fillStyle=col;if(sh)cut(1);rp(pts,sd,amp);X.fill();if(sh)cut(0)}
const pop=(ts,t0,d=.2)=>ts<t0?0:ts>=t0+d?1:bk((ts-t0)/d);
const punch=(ts,t0,a=.2)=>ts<t0?1:1+a*(1-eo(lin(ts,t0,t0+.33)));
function bg(c){X.fillStyle=c;X.fillRect(-80,-80,W+160,H+160)}

// ================= materialer =================
function mats(){const T=(rgb,sp,sd,c=1,f=.5)=>FIN.tex(WLX,rgb,sp,sd,c,f);
 const D={sky:[132,190,234,11,21,1,.8],sky2:[150,203,240,10,22],grn:[150,198,118,10,23],grn2:[118,170,94,10,24],dgrn:[66,124,70,9,32],road:[104,106,112,9,25],
  wht:[244,243,238,4,26],navy:[30,36,58,7,27],skin:[232,178,140,6,28],skin2:[186,126,90,6,33],skin3:[124,82,58,6,34],ora:[243,151,44,9,29],yel:[250,196,62,9,30],
  redf:[226,76,46,9,31],red:[204,38,44,9,35],pink:[246,166,182,9,36],pink2:[236,104,140,9,37],blue:[60,136,206,10,38],blue2:[104,172,230,9,39],sand:[238,208,152,9,40],
  wood:[176,116,64,10,41,2],wood2:[124,78,44,9,42,2],blk:[44,44,50,6,43],grey:[164,166,172,8,44],purp:[124,100,178,9,45],cream:[247,234,204,6,46],brown:[112,68,40,8,47],
  mint:[150,222,190,8,48],hair2:[92,56,34,8,49],hair3:[38,32,30,5,50],denim:[72,98,152,9,51],leaf:[96,168,72,9,52],gold:[236,186,58,8,53]};
 for(const k in D){const d=D[k];P[k]=T([d[0],d[1],d[2]],d[3],d[4],d[5]||1,d[6]??.5)}
 CAMO=(()=>{const s=256,cc=mk(s,s),x=cc.getContext('2d'),r=R(41);x.fillStyle='#76804f';x.fillRect(0,0,s,s);
  for(const col of['#a49c6c','#3f4b2d','#2c3321','#5d6a3a'])for(let i=0;i<9;i++){x.fillStyle=col;x.beginPath();const cx=r()*s,cy=r()*s,rr=14+r()*26;for(let k=0;k<9;k++){const a=k/9*TAU,q=rr*(.6+r()*.6);x.lineTo(cx+Math.cos(a)*q*1.5,cy+Math.sin(a)*q)}x.fill();
   for(const[dx,dy]of[[s,0],[-s,0],[0,s],[0,-s]]){x.save();x.translate(dx,dy);x.fill();x.restore()}}
  const d=x.getImageData(0,0,s,s);for(let i=0;i<s*s;i++){const n=(r()-.5)*22;d.data[i*4]+=n;d.data[i*4+1]+=n;d.data[i*4+2]+=n}x.putImageData(d,0,0);return WLX.createPattern(cc,'repeat')})();
 TP.ora=FIN.tex(M,[243,151,44],7,60);TP.redf=FIN.tex(M,[226,76,46],7,61);TP.yel=FIN.tex(M,[250,196,62],7,62);
 K=[{jk:P.ora,pants:P.denim,skin:P.skin,hair:'strips',hairC:P.yel},{jk:CAMO,pants:P.navy,skin:P.skin2,hair:'short',hairC:P.hair3},
    {jk:P.blue2,pants:P.blk,skin:P.skin3,hair:'curly',hairC:P.hair3},{jk:P.redf,pants:P.navy,skin:P.skin,hair:'cap',hairC:P.hair2,capC:P.navy}]}

// ================= byggeklodser =================
// papirdukke med led. Fødder i (x,y). aL/aR = løft af armene (0 = ned, PI = lige op), lL/lR = ben, puff = bredere (is!)
function kid(x,y,s,o={}){const aL=o.aL??.16,aR=o.aR??.16,lL=o.lL??0,lR=o.lR??0,px=o.puff??1,hy=-720,sk=o.skin||P.skin,jk=o.jk||P.ora,pa=o.pants||P.denim,hc=o.hairC||P.yel;
 X.save();X.translate(x,y);if(o.rot)X.rotate(o.rot);X.scale(s,s);X.lineCap='round';
 cut(1);
 [[-36,lL],[36,-lR]].forEach(([ox,a],i)=>{X.save();X.translate(ox*px,-300);X.rotate(a);X.fillStyle=pa;rp([[-30,0],[30,0],[27,282],[-27,282]],11+i);X.fill();X.fillStyle=P.wht;rp(ellP(ox<0?-12:12,290,46,22,14),13+i,.5);X.fill();X.restore()});
 X.fillStyle=jk;rp([[-100*px,-562],[100*px,-562],[118*px,-292],[-118*px,-292]],15,.9);X.fill();
 cut(0);
 if(o.shirt){X.fillStyle=P.wht;rp([[-34,-560],[34,-560],[20,-300],[-20,-300]],16,.5);X.fill();X.fillStyle=o.tie||P.redf;X.beginPath();X.moveTo(0,-540);X.lineTo(-38,-564);X.lineTo(-38,-516);X.closePath();X.moveTo(0,-540);X.lineTo(38,-564);X.lineTo(38,-516);X.closePath();X.fill();X.beginPath();X.arc(0,-540,10,0,TAU);X.fill()}
 else{X.strokeStyle='rgba(0,0,0,.22)';X.lineWidth=4;X.beginPath();X.moveTo(0,-556);X.lineTo(0,-300);X.stroke();X.fillStyle='rgba(255,255,255,.14)';X.fillRect(-80*px,-530,26,200)}
 if(o.chain){X.strokeStyle='#f0c23a';X.lineWidth=12;X.beginPath();X.moveTo(-60*px,-558);X.quadraticCurveTo(0,-410,60*px,-558);X.stroke();X.fillStyle='#f6d052';X.beginPath();X.arc(0,-470,22,0,TAU);X.fill();X.fillStyle='rgba(255,255,255,.6)';X.beginPath();X.arc(-6,-476,6,0,TAU);X.fill()}
 cut(1);
 [[-1,aL],[1,aR]].forEach(([d,a],i)=>{X.save();X.translate(d*104*px,-540);X.rotate(-d*a);X.fillStyle=jk;rp([[-27,-8],[27,-8],[24,240],[-24,240]],17+i);X.fill();X.fillStyle=sk;rp(circP(0,262,30,12),19+i,.5);X.fill();X.restore()});
 X.fillStyle=sk;X.fillRect(-24,-614,48,62);
 if(o.hair==='strips'){X.fillStyle=hc;for(let i=-5;i<=5;i++){X.save();X.translate(i*20*px,hy-108);X.rotate(i*.05);X.fillRect(-11,0,22,120+Math.abs(i)*22);X.restore()}}
 else if(o.hair==='curly'){X.fillStyle=hc;for(let i=0;i<11;i++){const a=PI*.85+i/10*PI*1.3;X.beginPath();X.arc(Math.cos(a)*104*px,hy+Math.sin(a)*106,36,0,TAU);X.fill()}}
 [-1,1].forEach(d=>{X.fillStyle=sk;X.beginPath();X.arc(d*100*px,hy+12,20,0,TAU);X.fill()});
 X.fillStyle=sk;rp(ellP(0,hy,100*px,112,26),21,.7);X.fill();
 cut(0);
 if(o.hair==='strips'){X.fillStyle=hc;for(let i=-4;i<=4;i++){X.save();X.translate(i*23*px,hy-114);X.rotate(-i*.06);X.fillRect(-12,0,24,52+(i&1)*14);X.restore()}}
 else if(o.hair==='short'||o.hair==='cap'){X.fillStyle=hc;X.beginPath();X.ellipse(0,hy-34,104*px,82,0,PI,TAU);X.fill();X.beginPath();X.moveTo(-104*px,hy-34);for(let i=0;i<=8;i++)X.lineTo((-104+i*26)*px,hy-34+(i%2?22:4));X.lineTo(104*px,hy-34);X.fill()}
 else if(o.hair==='curly'){X.fillStyle=hc;for(let i=0;i<6;i++){X.beginPath();X.arc((-75+i*30)*px,hy-92+(i%2)*10,30,0,TAU);X.fill()}}
 if(o.hair==='cap'){cut(1);X.fillStyle=o.capC||P.navy;X.beginPath();X.ellipse(0,hy-50,108*px,80,0,PI,TAU);X.fill();X.beginPath();X.ellipse(58*px,hy-48,98,20,0,0,TAU);X.fill();cut(0);X.fillStyle='rgba(255,255,255,.22)';X.beginPath();X.arc(0,hy-128,10,0,TAU);X.fill()}
 const ey=hy+4;
 if((o.blink??0)>.5){X.lineWidth=6;X.strokeStyle='#1a1210';[-36,36].forEach(d=>{X.beginPath();X.arc(d*px,ey-6,13,.15*PI,.85*PI);X.stroke()})}
 else{X.fillStyle='#1a1210';[-36,36].forEach(d=>{X.beginPath();X.ellipse(d*px,ey,10,14,0,0,TAU);X.fill()});X.fillStyle='#fff';[-32,40].forEach(d=>{X.beginPath();X.arc(d*px,ey-5,4,0,TAU);X.fill()})}
 X.fillStyle='rgba(232,96,96,.45)';[-1,1].forEach(d=>{X.beginPath();X.ellipse(d*62*px,hy+40,18*px,10*px,0,0,TAU);X.fill()});
 const mo=o.mouth??0;X.fillStyle='#5a1a18';X.strokeStyle='#5a1a18';X.lineWidth=6;
 if(mo>.05){X.beginPath();X.ellipse(0,hy+56,20*px,6+mo*16,0,0,TAU);X.fill()}else{X.beginPath();X.arc(0,hy+36,26*px,.18*PI,.82*PI);X.stroke()}
 if((o.shades??0)>0){const k=o.shades;X.save();X.translate(0,(1-k)*-160);X.fillStyle='#121216';[-1,1].forEach(d=>{X.beginPath();X.roundRect(d*38*px-32,ey-16,64,34,12);X.fill()});X.fillRect(-10,ey-10,20,7);
  X.strokeStyle='#121216';X.lineWidth=6;[-1,1].forEach(d=>{X.beginPath();X.moveTo(d*68*px,ey-8);X.lineTo(d*98*px,ey-14);X.stroke()});
  X.fillStyle='rgba(255,255,255,.55)';[-1,1].forEach(d=>{const c=d*38*px;X.beginPath();X.moveTo(c-18,ey-11);X.lineTo(c-8,ey-11);X.lineTo(c-20,ey+11);X.lineTo(c-30,ey+11);X.fill()});X.restore()}
 if((o.pan??0)>0){X.save();X.translate(0,hy-60);X.scale(o.pan,o.pan);cut(1);X.fillStyle=P.leaf;rp([[-112,10],[-74,-64],[20,-96],[184,-152],[112,6]],25,.8);X.fill();cut(0);
  X.save();X.translate(50,-76);X.rotate(-.62);X.fillStyle=P.red;X.beginPath();X.ellipse(0,0,78,13,0,0,TAU);X.fill();X.strokeStyle='rgba(255,255,255,.45)';X.lineWidth=3;X.beginPath();X.moveTo(-72,0);X.lineTo(72,0);X.stroke();X.restore();X.restore()}
 X.restore()}
function hand(x,y,s,d,a,px=1){return[x+(d*104*px+d*262*Math.sin(a))*s,y+(-540+262*Math.cos(a))*s]}
function cloud(x,y,s){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=P.wht;cut(1);X.beginPath();[[-70,10,46],[-22,-18,58],[42,-6,52],[88,14,36],[8,20,50]].forEach(([a,b,r])=>{X.moveTo(a+r,b);X.arc(a,b,r,0,TAU)});X.fill();cut(0);
 X.strokeStyle='rgba(150,160,175,.35)';X.lineWidth=3;X.beginPath();X.moveTo(-100,40);X.lineTo(110,40);X.stroke();X.restore()}
// filt-sol: ringe ora/gul/ora/rød. k = hvor mange ringe der er poppet ind (0..4)
function sun(x,y,r,o={}){X.save();X.translate(x,y);X.scale(o.s??1,o.s??1);
 if(o.rays){X.save();X.rotate(o.rot||0);X.fillStyle=P.ora;cut(1);X.beginPath();const n=14;for(let i=0;i<n;i++){const a=i/n*TAU;X.moveTo(Math.cos(a-.1)*r*1.06,Math.sin(a-.1)*r*1.06);X.lineTo(Math.cos(a)*r*1.5,Math.sin(a)*r*1.5);X.lineTo(Math.cos(a+.1)*r*1.06,Math.sin(a+.1)*r*1.06)}X.fill();cut(0);X.restore()}
 const C=[P.ora,P.yel,P.ora,P.redf],F=[1,.73,.48,.23],k=o.k??4;
 for(let i=0;i<4;i++){const q=cl(k-i);if(q<=0)break;const rr=r*F[i]*(q<1?bk(q):1);X.fillStyle=C[i];if(i===0)cut(1);rp(circP(0,0,rr,Math.max(14,rr/9|0)),40+i,.8);X.fill();if(i===0)cut(0)}
 if((o.shades??0)>0){X.save();X.translate(0,-(1-o.shades)*r*1.6);X.fillStyle='#121216';cut(1);[-1,1].forEach(d=>{X.beginPath();X.roundRect(d*r*.34-r*.3,-r*.24,r*.6,r*.34,r*.12);X.fill()});X.fillRect(-r*.08,-r*.18,r*.16,r*.07);cut(0);
  X.fillStyle='rgba(255,255,255,.5)';[-1,1].forEach(d=>{const c=d*r*.34;X.beginPath();X.moveTo(c-r*.18,-r*.18);X.lineTo(c-r*.08,-r*.18);X.lineTo(c-r*.2,r*.06);X.lineTo(c-r*.3,r*.06);X.fill()});
  X.strokeStyle='#5a1a18';X.lineWidth=r*.05;X.lineCap='round';X.beginPath();X.arc(0,r*.2,r*.22,.2*PI,.8*PI);X.stroke();X.restore()}
 X.restore()}
function hill(base,amp,ph,col,sd,fr=1.2){const pts=[];for(let i=0;i<=14;i++){const x=-80+i*1240/14;pts.push([x,base-amp*Math.sin(i/14*PI*fr+ph)])}pts.push([1160,2000],[-80,2000]);fillP(pts,col,sd,true,1.4)}
function hedge(y0,col,sd){const pts=[[-80,y0+20]];for(let i=0;i<=24;i++)pts.push([-80+i*52,y0-(i%2?34:6)-(R(sd+i)()*16)]);pts.push([1160,y0+20],[1160,2000],[-80,2000]);fillP(pts,col,sd,true,1.6)}
const FLW=(()=>{const r=R(55),a=[];for(let i=0;i<24;i++)a.push([r()*1080,1560+r()*340,10+r()*9,Math.floor(r()*3)]);return a})();
function daisy(x,y,r,c){const PC=['#fbfaf6','#f7b6c4','#fac43e'];X.fillStyle=PC[c];for(let i=0;i<6;i++){const a=i/6*TAU;X.beginPath();X.arc(x+Math.cos(a)*r*.8,y+Math.sin(a)*r*.8,r*.55,0,TAU);X.fill()}X.fillStyle=c===2?'#e24c2e':'#f3b52e';X.beginPath();X.arc(x,y,r*.45,0,TAU);X.fill()}
function wind(x,y,L,a=.85){X.save();X.strokeStyle=`rgba(255,255,255,${a})`;X.lineWidth=7;X.lineCap='round';X.beginPath();X.moveTo(x,y);X.lineTo(x+L,y);X.arc(x+L,y-20,20,PI/2,-PI*.85,true);X.stroke();X.restore()}
function thumb(x,y,s){X.save();X.translate(x,y);X.scale(s,s);cut(1);X.fillStyle=P.blue2;rp([[-74,92],[74,92],[66,200],[-66,200]],80);X.fill();
 X.fillStyle=P.skin;rp([[-92,-38],[84,-38],[94,100],[-92,100]],81,.6);X.fill();X.beginPath();X.roundRect(-42,-196,74,176,36);X.fill();cut(0);
 X.strokeStyle='rgba(150,80,60,.5)';X.lineWidth=5;X.lineCap='round';for(let i=0;i<3;i++){X.beginPath();X.moveTo(-86,4+i*32);X.lineTo(30,4+i*32);X.stroke()}X.restore()}
function mnote(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.lineJoin='round';const path=()=>{X.beginPath();X.ellipse(0,0,24,17,-.4,0,TAU);X.rect(15,-96,8,96);X.moveTo(23,-96);X.quadraticCurveTo(54,-74,46,-40);X.quadraticCurveTo(42,-64,23,-68)};
 path();X.strokeStyle='#fbfaf6';X.lineWidth=12;X.stroke();X.fillStyle='#141416';path();X.fill();X.restore()}
function burst(x,y,r,a){if(a<=0)return;X.save();X.globalAlpha=a;X.fillStyle='#fffdf2';X.beginPath();starP(x,y,r,8,.22,0).forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.fill();X.restore()}
function particles(ts,t0,ox,oy,n,sd,o={}){const dt=ts-t0;if(dt<0||dt>3)return;const g=o.g??1700;for(let j=0;j<n;j++){const r=R(sd*131+j),vx=(r()-.5)*(o.sx??900),vy=-(o.v0??700)-r()*(o.v1??800),d=dt-r()*(o.stag??.1);if(d<0)continue;
  const x=ox+(r()-.5)*(o.w??300)+vx*d,y=oy+vy*d+g*d*d;if(y>2000)continue;X.save();X.translate(x,y);X.rotate(r()*6+d*(r()-.5)*14);X.fillStyle=o.col?o.col:CONF[j%CONF.length];
  if(o.drop){X.beginPath();X.moveTo(0,-26);X.quadraticCurveTo(15,0,0,12);X.quadraticCurveTo(-15,0,0,-26);X.fill()}else X.fillRect(-12,-7,24,14);X.restore()}}
function sticker(txt,x,y,font,fill,lwk=.15,size=100){X.save();X.font=font;X.textAlign='center';X.textBaseline='alphabetic';X.lineJoin='round';X.lineWidth=size*lwk;X.strokeStyle='#fbfaf6';
 X.shadowColor='rgba(10,30,60,.42)';X.shadowBlur=10*SC;X.shadowOffsetX=5*SC;X.shadowOffsetY=10*SC;X.strokeText(txt,x,y);X.shadowColor='transparent';X.fillStyle=fill;X.fillText(txt,x,y);X.restore()}

// ================= scener (én pr. linje) =================
// 0 · intro + "Mig og vennerne er klar og flyvende": solen står op, vennerne hopper frem bag bakken og letter
function hills(t,ts,lt){bg(P.sky);const tf=WT(0,6);
 const sy=lerp(1470,1030,eo(lin(ts,0,BT(4)))),k=ts<BT(0)?0:(ts-BT(0))/(BEAT*.5)+1;
 sun(540,sy,200,{k,rays:ts>=BT(4),rot:ts*.3,s:punch(ts,tf,.18)*(ts>=BT(4)?punch(ts,BT(4),.1):1)});
 const dr=ts*16;cloud(240-dr*.5,770,1);cloud(880-dr*.35,650,.78);cloud(1180-dr*.8,910,.62);
 hill(1330,70,.4,P.grn2,301);
 const KX=[250,540,830],KT=[WT(0,0),WT(0,2),WT(0,4)];
 KX.forEach((x,i)=>{const t0=KT[i]-.05;if(ts<t0)return;const up=pop(ts,t0,.2),fly=eo(lin(ts,tf,tf+.7)),b=(bi(ts)+i)%2;
  const hp=ts<tf?Math.sin(PI*bph(ts))*40:Math.sin(ts*5+i)*14,y=lerp(1990,1545,up)-hp-fly*(360+i*50);
  kid(x,y,.46,{...K[i],aL:ts<tf?(b?2.5:.5):2.85,aR:ts<tf?(b?.5:2.5):2.85,lL:fly*.35,lR:fly*.25,mouth:ts>=tf?.7:0,blink:(bi(ts)+i)%7===3?1:0})});
 if(ts>=tf)for(let i=0;i<3;i++)wind(KX[i]-90,1700-(ts-tf)*500-i*30,110,.7*(1-lin(ts,tf+.5,tf+.9)));
 hill(1460,44,1.9,P.grn,302);for(const f of FLW)daisy(f[0],f[1]+20,f[2],f[3])}
// 1 · "Ligesom sommeren": solen helt tæt på, ringene popper, vennerne flyver forbi
function sunClose(t,ts,lt){bg(P.sky2);const t1=WT(1,1);
 sun(540,1180,330,{k:lt/.07,rays:true,rot:ts*.6,s:punch(ts,t1,.2)});
 cloud(150,1560,1.15);cloud(960,1720,1);cloud(1000,760,.6);
 for(let i=0;i<3;i++){const x=-420+lt*1500-i*230,y=1060+i*120+Math.sin(ts*6+i)*14;kid(x,y,.27,{...K[i],rot:1.35,aL:3,aR:3,lL:.2,lR:-.1,mouth:.6})}}
// 2 · "Er lige nonfirmert, har skejserne på lommerne": fest med flagranke, kage, sedler popper op af lommerne
function dkflag(x,y,s,a){X.save();X.translate(x,y);X.rotate(a);X.scale(s,s);cut(1);X.fillStyle=P.red;X.fillRect(-26,0,52,40);cut(0);X.fillStyle='#fbfaf6';X.fillRect(-26,15,52,10);X.fillRect(-12,0,10,40);X.restore()}
function garland(y0,ts,sd){X.strokeStyle='#5b4632';X.lineWidth=4;X.beginPath();for(let i=0;i<=24;i++){const u=i/24;X.lineTo(-40+u*1160,y0+110*Math.sin(PI*u))}X.stroke();
 for(let i=0;i<13;i++){const u=(i+.5+sd*.5)/13.5;dkflag(-40+u*1160,y0+110*Math.sin(PI*u),1,Math.sin(ts*5+i+sd)*.14)}}
function note(x,y,rot,s,col){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);cut(1);X.fillStyle=col;rp([[-64,-34],[64,-34],[64,34],[-64,34]],70,.5);X.fill();cut(0);
 X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=3;X.strokeRect(-54,-24,108,48);X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.ellipse(-24,0,16,18,0,0,TAU);X.fill();
 X.fillStyle='rgba(20,30,30,.75)';X.font='28px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('KR',28,2);X.restore()}
function party(t,ts,lt){bg(P.sky);hedge(1230,P.dgrn,211);fillP([[-80,1520],[1160,1500],[1160,2000],[-80,2000]],P.grn,212,true,1.2);
 garland(620,ts,0);garland(770,ts,1);
 // bord med lagkage
 fillP([[700,1560],[1080,1560],[1080,1600],[700,1600]],P.wht,213);X.fillStyle=P.wood2;X.fillRect(730,1600,22,260);X.fillRect(1040,1600,22,260);
 fillP([[790,1470],[990,1470],[990,1562],[790,1562]],P.wht,214);fillP([[820,1400],[960,1400],[960,1472],[820,1472]],P.pink,215);
 X.fillStyle=P.red;for(let i=0;i<7;i++){X.beginPath();X.arc(800+i*31,1470,12,0,PI);X.fill()}
 for(let i=0;i<5;i++){const x=838+i*26;X.fillStyle=['#4aa0e0','#fbfaf6','#e24c2e','#fac43e','#7cc36a'][i];X.fillRect(x-4,1352,8,48);X.fillStyle='#ffb52e';X.beginPath();X.ellipse(x,1340+((bi(ts)+i)%2)*2,6,11+((bi(ts)+i)%2)*3,0,0,TAU);X.fill()}
 const kx=540,ky=1890,s=.8,tN=WT(2,4),tL=WT(2,6),b=bi(ts)%2;
 kid(kx,ky,s,{...K[0],jk:P.navy,pants:P.navy,shirt:true,aL:ts>=tL?2.5:.3+b*.15,aR:ts>=tL?2.5:.3+(1-b)*.15,mouth:ts>=tN?.5:0,blink:bi(ts)%6===2?1:0});
 const NC=[P.mint,P.blue2,P.ora,P.purp,P.red];
 for(const d of[-1,1]){const k=pop(ts,tN+(d>0?.07:0),.2);if(k<=0)continue;for(let j=0;j<3;j++){const an=d*(.15+j*.32);note(kx+d*70+d*j*16,1640-k*(70+j*12),an,.72,NC[(j+(d>0?2:0))%5])}}
 if(ts>=tL){for(const d of[-1,1]){const hp=hand(kx,ky,s,d,2.5);for(let j=0;j<4;j++)note(hp[0]+d*(j-1.5)*26,hp[1]-30,d*(-.6+j*.4),.7*pop(ts,tL+j*.04,.15),NC[j])}
  particles(ts,tL+.1,540,1100,10,23,{sx:900,v0:300,v1:400,g:900,w:600,col:'#7fcfa8'})}}
// 3 + 16 · POV fra bilen mod solen, vejskilt glider forbi (16: match-zoom ind i solen)
function pov(t,ts,lt,o){bg(P.sky);let zm=1;if(o.z0!==undefined){const u=lin(ts,o.z0,o.z1);zm=Math.pow(18,ei(u))}
 X.save();X.translate(540,1040);X.scale(zm,zm);X.translate(-540,-1040);
 sun(540,1040,150,{s:o.pop?punch(ts,o.pop,.22):1});
 const dr=lt*16;cloud(250-dr,760,1);cloud(870-dr*.7,690,.8);cloud(1120-dr,880,.6);
 fillP([[-40,1100],[160,1040],[380,1060],[540,1100],[540,1300],[-40,1300]],P.grn,601,true,1.4);
 fillP([[540,1100],[720,1050],[930,1040],[1120,1090],[1120,1300],[540,1300]],P.grn2,602,true,1.4);
 fillP([[520,1100],[560,1100],[1000,1700],[80,1700]],P.road,603,true,.8);
 X.fillStyle=P.wht;const ph=(lt*2.4)%1;for(let i=0;i<7;i++){const u0=Math.pow((i+ph)/7,2.2),u1=Math.pow((i+ph+.45)/7,2.2),y0=1100+u0*600,y1=1100+u1*600,w0=2+u0*14,w1=2+u1*14;X.beginPath();X.moveTo(540-w0,y0);X.lineTo(540+w0,y0);X.lineTo(540+w1,y1);X.lineTo(540-w1,y1);X.fill()}
 X.strokeStyle=P.wht;X.lineWidth=5;X.beginPath();X.moveTo(530,1102);X.lineTo(120,1700);X.moveTo(550,1102);X.lineTo(960,1700);X.stroke();
 if(o.sign){const z=lerp(15,1.05,ei(lin(ts,o.s0,o.s1))*.35+lin(ts,o.s0,o.s1)*.65),F=600,gx=x=>540+F*x/z,gy=h=>1100-F*(h-1.2)/z;
  const xl=gx(1.5),xr=gx(4.5),yt=gy(3.1),yb=gy(1.9),u=F/z;X.fillStyle='#8a8d94';X.fillRect(gx(2.95)-u*.06,yb,u*.12,gy(0)-yb);
  cut(1);X.fillStyle=P.dgrn;rp([[xl,yt],[xr,yt],[xr,yb],[xl,yb]],620,.5);X.fill();cut(0);X.strokeStyle='#f4f3ee';X.lineWidth=u*.05;X.strokeRect(xl+u*.09,yt+u*.09,xr-xl-u*.18,yb-yt-u*.18);
  X.fillStyle='#f4f3ee';X.textAlign='center';X.textBaseline='middle';X.font=`${u*.4}px Anton`;X.fillText(o.sign[0],(xl+xr)/2,yt+(yb-yt)*.37);X.font=`${u*.32}px Anton`;X.fillText(o.sign[1],(xl+xr)/2,yt+(yb-yt)*.72)}
 fillP([[0,0],[120,0],[170,1700],[0,1720]],P.navy,604,true,1.2);fillP([[960,0],[1080,0],[1080,1720],[910,1700]],P.navy,605,true,1.2);
 const sw=Math.sin(lt*3.2)*.05;
 fillP([[-40,1640],[300,1560],[780,1560],[1120,1640],[1120,1960],[-40,1960]],P.wht,606,true,1.1);
 X.strokeStyle='rgba(120,120,130,.5)';X.lineWidth=3;X.beginPath();X.moveTo(380,1600);X.lineTo(300,1700);X.moveTo(700,1600);X.lineTo(780,1700);X.stroke();
 X.save();X.translate(540,1960);X.rotate(sw);cut(1);X.strokeStyle='#202327';X.lineWidth=40;X.beginPath();X.arc(0,0,330,PI*1.1,PI*1.9);X.stroke();cut(0);
 for(const sd of[-1,1]){X.save();X.translate(sd*300,-170);X.rotate(sd*.5);fillP([[-48,-40],[48,-40],[64,220],[-64,220]],CAMO,610+sd,true,1);X.fillStyle='#24262a';X.fillRect(-50,-46,100,22);
  fillP([[-44,-120],[40,-124],[52,-60],[30,-34],[-36,-34],[-52,-70]],P.skin,612+sd,true,.9);X.strokeStyle='rgba(120,70,50,.5)';X.lineWidth=2.5;X.beginPath();for(let f=0;f<3;f++){X.moveTo(-30+f*20,-118);X.lineTo(-28+f*20,-80)}X.stroke();X.restore()}
 X.restore();X.restore()}
// 4 · "Glæder mig så meget til det endelig bliver sommer": kalenderen krydses af, sommerferie-dagen får en sol
function calendar(t,ts,lt){bg(P.cream);X.fillStyle='rgba(240,210,150,.35)';for(let x=0;x<W;x+=90)X.fillRect(x,0,45,H);
 const x0=160,y0=700,w=760,h=920,cw=w/7,chh=(h-170)/5,tS=WT(4,8);
 fillP([[x0,y0],[x0+w,y0],[x0+w,y0+h],[x0,y0+h]],P.wht,401,true,.5);
 fillP([[x0,y0],[x0+w,y0],[x0+w,y0+150],[x0,y0+150]],P.redf,402,false,.4);
 X.fillStyle='#fbfaf6';X.font='112px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('JUNI',540,y0+82);
 X.fillStyle='#2c2c30';for(let i=0;i<6;i++){X.beginPath();X.arc(x0+80+i*120,y0-6,14,0,TAU);X.fill()}
 X.strokeStyle='rgba(60,60,70,.25)';X.lineWidth=3;for(let i=1;i<7;i++){X.beginPath();X.moveTo(x0+i*cw,y0+170);X.lineTo(x0+i*cw,y0+h-8);X.stroke()}for(let j=1;j<5;j++){X.beginPath();X.moveTo(x0+8,y0+170+j*chh);X.lineTo(x0+w-8,y0+170+j*chh);X.stroke()}
 const n=Math.floor(lin(ts,LT(4)-.06,tS-.12)*26+1e-4);
 X.font='40px Anton';X.textAlign='left';X.textBaseline='top';
 for(let d=1;d<=30;d++){const c=(d-1)%7,r=Math.floor((d-1)/7),cx=x0+c*cw,cy=y0+170+r*chh;X.fillStyle=d===27?'#e24c2e':'#232328';X.fillText(String(d),cx+12,cy+8);
  if(d<=n){X.strokeStyle='#e24c2e';X.lineWidth=11;X.lineCap='round';const m=16;X.beginPath();X.moveTo(cx+m+6,cy+m+30);X.lineTo(cx+cw-m,cy+chh-m);X.moveTo(cx+cw-m,cy+m+30);X.lineTo(cx+m+6,cy+chh-m);X.stroke()}}
 if(ts>=tS-.06){const c=26%7,r=Math.floor(26/7),cx=x0+c*cw+cw/2,cy=y0+170+r*chh+chh/2+12,k=pop(ts,tS-.06,.2);
  X.save();X.translate(cx,cy);X.rotate(-.12);X.scale(k,k);sun(0,0,62,{rays:true,rot:ts*.8});X.restore();
  X.strokeStyle='#e24c2e';X.lineWidth=9;X.beginPath();const P2=ellP(cx,cy-6,cw*.78*k,chh*.62*k,30,-.3,TAU*.95);P2.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.stroke()}
 const hp=Math.sin(PI*bph(ts))*50,ex=ts>=tS;kid(950,1960-hp-(ex?60:0),.55,{...K[3],aL:ex?2.8:(bi(ts)%2?2.4:1.2),aR:ex?2.8:(bi(ts)%2?1.2:2.4),mouth:ex?.8:.3,lL:.2,lR:.2})}
// 5 · "Det hedder grill-aftner musik og hygge": aftenhave, grill med pølser, højtaler, lyskæden tændes
function grill(t,ts,lt){bg(P.purp);fillP([[-80,820],[300,780],[700,830],[1160,790],[1160,2000],[-80,2000]],P.pink,501,false,2);fillP([[-80,1060],[400,1030],[800,1070],[1160,1040],[1160,2000],[-80,2000]],P.ora,502,false,2);
 sun(780,1250,150,{});hedge(1250,P.dgrn,503);fillP([[-80,1420],[1160,1400],[1160,2000],[-80,2000]],P.grn2,504,true,1.2);
 const tG=WT(5,2),tM=WT(5,3),tH=WT(5,5),lit=ts>=tH;
 const LC=['#fac43e','#e24c2e','#fbfaf6','#4aa0e0','#f3972c'];X.strokeStyle='#2a2430';X.lineWidth=4;X.beginPath();
 const lp=u=>{const seg=u<.5?u*2:(u-.5)*2,xa=u<.5?-40:540,xb=u<.5?540:1120,ya=u<.5?640:760,yb=u<.5?760:640;return[lerp(xa,xb,seg),lerp(ya,yb,seg)+70*Math.sin(PI*seg)]};
 for(let i=0;i<=40;i++){const p=lp(i/40);i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])}X.stroke();
 for(let i=0;i<18;i++){const p=lp((i+.5)/18),k=lit?pop(ts,tH+i*.012,.12):0;X.save();X.translate(p[0],p[1]+16);if(lit){X.shadowColor='rgba(255,214,110,.95)';X.shadowBlur=30*SC}
  X.globalAlpha=lit?1:.55;X.fillStyle=lit?LC[i%5]:'#9a93a8';X.beginPath();X.ellipse(0,0,14*(lit?Math.max(1,k):1),20*(lit?Math.max(1,k):1),0,0,TAU);X.fill();X.restore();X.fillStyle='#2a2430';X.fillRect(p[0]-7,p[1],14,9)}
 if(ts>=tG-.04){const k=pop(ts,tG-.04,.2);X.save();X.translate(370,1480);X.scale(k,k);
  for(let j=0;j<6;j++){const ph=((lt*.7+j/6)%1),a=(1-ph)*.85;X.save();X.globalAlpha=a;X.fillStyle=P.wht;X.beginPath();X.arc(Math.sin(ph*7+j)*40+ph*90,-90-ph*560,28+ph*64,0,TAU);X.fill();X.restore()}
  X.strokeStyle='#2c2c32';X.lineWidth=12;X.lineCap='round';X.beginPath();X.moveTo(-80,60);X.lineTo(-120,300);X.moveTo(80,60);X.lineTo(120,300);X.moveTo(0,90);X.lineTo(0,290);X.stroke();
  cut(1);X.fillStyle=P.blk;rp(ellP(0,0,170,120,30,0,PI),501,.6);X.fill();cut(0);X.fillStyle='#55555c';X.fillRect(-176,-10,352,14);
  for(let i=0;i<4;i++){X.fillStyle=i%2?'#b5452c':'#9c3a26';X.beginPath();X.roundRect(-140+i*70,-38,58,26,13);X.fill();X.strokeStyle='rgba(40,20,10,.5)';X.lineWidth=3;X.beginPath();X.moveTo(-128+i*70,-30);X.lineTo(-96+i*70,-30);X.stroke()}
  X.restore()}
 if(ts>=tM-.04){const k=pop(ts,tM-.04,.2),pu=1+.07*(1-bph(ts));X.save();X.translate(820,1620);X.scale(k,k);cut(1);X.fillStyle=P.blk;X.beginPath();X.roundRect(-150,-95,300,190,26);X.fill();cut(0);
  X.strokeStyle='#2c2c32';X.lineWidth=12;X.beginPath();X.moveTo(-90,-95);X.lineTo(-70,-150);X.lineTo(70,-150);X.lineTo(90,-95);X.stroke();
  for(const d of[-1,1]){X.fillStyle='#8e9098';X.beginPath();X.arc(d*75,6,62*pu,0,TAU);X.fill();X.fillStyle='#3a3a40';X.beginPath();X.arc(d*75,6,30*pu,0,TAU);X.fill()}X.restore();
  for(let j=0;j<4;j++){const ph=(ts-tM)*.9+j*.25;if(ph<0)continue;const q=ph%1;mnote(820+Math.sin(q*6+j)*80+(j-1.5)*60,1480-q*520,.9*(1-q*.3),Math.sin(q*5+j)*.3)}}
 const b=bi(ts)%2;kid(160,1920+(b?0:-10),.6,{...K[1],aL:.3,aR:b?1.9:1.6,mouth:ts>=tM?.5:0,blink:bi(ts)%5===1?1:0})}
// 6 · "Spiser alle is indtil vi bliver tykke": is-tårne vokser, og vennerne bliver runde
function cone(x,y,n,s,sd){X.save();X.translate(x,y);X.scale(s,s);const C=[P.pink,P.wht,P.brown,P.mint,P.yel,P.pink2];
 for(let k=0;k<n;k++){X.fillStyle=C[(k+sd)%C.length];cut(1);rp(circP(k%2?7:-7,-150-k*70,56,16),90+k+sd*7,.9);X.fill();cut(0)}
 cut(1);X.fillStyle=P.sand;rp([[-58,-150],[58,-150],[0,44]],95+sd,.6);X.fill();cut(0);
 X.save();X.beginPath();X.moveTo(-58,-150);X.lineTo(58,-150);X.lineTo(0,44);X.closePath();X.clip();X.strokeStyle='rgba(150,95,40,.55)';X.lineWidth=4;for(let i=-6;i<=6;i++){X.beginPath();X.moveTo(i*22-60,-160);X.lineTo(i*22+60,50);X.moveTo(i*22+60,-160);X.lineTo(i*22-60,50);X.stroke()}X.restore();X.restore()}
function icecream(t,ts,lt){bg(P.pink);X.fillStyle='rgba(255,255,255,.35)';for(let j=0;j<16;j++)for(let i=0;i<9;i++){X.beginPath();X.arc(i*130+(j%2)*65,j*130+40,14,0,TAU);X.fill()}
 const tI=WT(6,2),tT=WT(6,6),MX=[3,6,4],KX=[200,540,880];
 const puff=ts>=tT?1+.38*pop(ts,tT,.25):1;
 KX.forEach((x,i)=>{const n=ts<tI?0:Math.min(MX[i],1+Math.floor((ts-tI)/(BEAT/2)+1e-4)-(i===1?0:1)),hp=hand(x,2000,.7,1,2.9,puff);if(n>0)cone(hp[0],hp[1]+20,n,.86*pop(ts,tI-.04+i*.05,.2),i*2)});
 KX.forEach((x,i)=>kid(x,2000+(bi(ts)+i)%2*8,.7,{...K[[0,2,3][i]],aL:.5,aR:2.9,puff,mouth:ts>=tT?.9:(bi(ts)+i)%2*.6,blink:ts>=tT&&i===1?1:0}))}
// 7 · "Fyre den af på bordet, føler mig som Zeppy": dans på bordet, konfetti, stjerne-hop
function bunting(y0,ts){X.strokeStyle='#5b4632';X.lineWidth=4;X.beginPath();for(let i=0;i<=20;i++){const u=i/20;X.lineTo(-40+u*1160,y0+90*Math.sin(PI*u))}X.stroke();
 for(let i=0;i<14;i++){const u=(i+.5)/14,x=-40+u*1160,y=y0+90*Math.sin(PI*u);X.save();X.translate(x,y);X.rotate(Math.sin(ts*5+i)*.12);X.fillStyle=CONF[i%6];cut(1);X.beginPath();X.moveTo(-32,0);X.lineTo(32,0);X.lineTo(0,70);X.closePath();X.fill();cut(0);X.restore()}}
function tableDance(t,ts,lt){bg(P.yel);X.fillStyle='rgba(255,255,255,.22)';for(let x=-40;x<W;x+=120){X.beginPath();X.moveTo(x,0);X.lineTo(x+60,0);X.lineTo(x+260,H);X.lineTo(x+200,H);X.fill()}
 bunting(640,ts);fillP([[-80,1760],[1160,1740],[1160,2000],[-80,2000]],P.wood2,701,true,1);
 const tB=WT(7,4),tZ=WT(7,8),b=bi(ts)%2;
 if(ts>=tZ-.06){const k=pop(ts,tZ-.06,.25);X.save();X.translate(540,1060);X.rotate(ts*.8);X.scale(k,k);cut(1);X.fillStyle=P.ora;rp(starP(0,0,330,8,.62),702,.6);X.fill();cut(0);X.fillStyle=P.yel;rp(starP(0,0,230,8,.6),703,.5);X.fill();X.restore()}
 fillP([[220,1480],[860,1480],[860,1526],[220,1526]],P.wood,704,true,.6);X.fillStyle=P.wood2;X.fillRect(255,1526,30,330);X.fillRect(795,1526,30,330);
 const jz=ts>=tZ?Math.sin(PI*lin(ts,tZ,tZ+.5))*170:0,hp=Math.abs(Math.sin(PI*bph(ts)))*22;
 kid(540,1482-hp-jz,.62,{...K[2],rot:(b?.06:-.06)*(ts>=tZ?0:1),aL:ts>=tZ?2.9:(b?2.6:.5),aR:ts>=tZ?2.9:(b?.5:2.6),lL:b?.35:0,lR:b?0:.35,mouth:.7,shades:pop(ts,tZ,.15)});
 for(const[x,i]of[[120,0],[960,3]]){const c=(bi(ts)+i)%2;kid(x,1960,.58,{...K[i],aL:c?1.5:1.0,aR:c?1.0:1.5,mouth:.6})}
 particles(ts,tB,540,1450,40,71,{sx:1200,v0:900,v1:900,g:1500,w:620});
 particles(ts,tZ,540,1100,24,72,{sx:1500,v0:400,v1:700,g:1300,w:200})}
// 8 · "Føler mig som Loke Lund, han er mega drippy": rød løber, blitz, guldstjerne, outfittet drypper
function drip(t,ts,lt){bg(P.ora);X.fillStyle=P.yel;X.globalAlpha=.55;X.beginPath();X.ellipse(540,1250,430,640,0,0,TAU);X.fill();X.globalAlpha=1;
 fillP([[-80,1520],[1160,1510],[1160,2000],[-80,2000]],P.wood2,801,true,1);fillP([[440,1520],[640,1520],[1000,2000],[80,2000]],P.red,802,true,.8);
 const tL=WT(8,3),tD=WT(8,8);
 if(ts>=tL-.06){const k=pop(ts,tL-.06,.25);X.save();X.translate(540,1150);X.rotate(-.08);X.scale(k,k);cut(1);X.fillStyle=P.gold;rp(starP(0,0,300,5,.48),803,.5);X.fill();cut(0);X.fillStyle='rgba(255,255,255,.3)';rp(starP(0,0,200,5,.48),804,.4);X.fill();X.restore()}
 if(ts>=tD){const k=lin(ts,tD,tD+.9);X.fillStyle=P.blue2;X.globalAlpha=.85;rp(ellP(540,1905,220*eo(k)+20,36*eo(k)+6,24),805,.8);X.fill();X.globalAlpha=1}
 const b=bi(ts)%2,po=ts>=tD;kid(540,1890,.82,{...K[3],chain:true,shades:pop(ts,LT(8)-.06,.2),aL:po?2.2:(b?.5:.35),aR:po?.35:(b?1.3:.4),lL:po?.25:0,mouth:0});
 if(ts>=tD){const dt=ts-tD;for(let j=0;j<22;j++){const r=R(900+j),x=540+(r()-.5)*300,y0=1400+r()*260,d=(dt*1.6+r())%1;X.fillStyle=P.blue2;X.save();X.translate(x,y0+d*d*520);X.globalAlpha=1-d*.6;X.beginPath();X.moveTo(0,-26);X.quadraticCurveTo(16,0,0,14);X.quadraticCurveTo(-16,0,0,-26);X.fill();X.fillStyle='rgba(255,255,255,.6)';X.beginPath();X.arc(-4,0,4,0,TAU);X.fill();X.restore()}}
 for(let i=0;i<10;i++){const tb=BT(Math.ceil((LT(8)-B0)/BEAT)+i);const a=1-lin(ts,tb,tb+.2);if(ts>=tb&&a>0){const r=R(i*77+8);burst(r()<.5?60+r()*220:820+r()*200,900+r()*700,70+r()*60,a)}}}
// 9 · "Hovedstaden med klassen, det var mega yuppie": Nyhavn bygget i 3D-filt, klassen går på kajen
const NH=(()=>{const r=R(909),cols=['red','yel','ora','blue2','cream','mint','pink','redf','sand'],a=[];for(const sd of[-1,1]){let z=2.4;for(let j=0;j<12;j++){const w=1.6+r()*.9,h=3.1+r()*1.7;a.push({sd,z0:z,z1:z+w,h,gh:.6+r()*.9,col:cols[Math.floor(r()*cols.length)],sd2:j*17+(sd>0?300:0)});z+=w}}return a})();
const BOATS=[[-1,4.5,'wht'],[1,7.2,'ora'],[-1,10.5,'blue2'],[1,13,'wht'],[-1,16.5,'red'],[1,19,'yel']];
function nyhavn(t,ts,lt){bg(P.sky);cloud(300,560,.8);cloud(820,470,.65);
 const F=760,HZ=1060,camH=1.5,cz=lt*1.7-.4,pr=(x,y,z)=>{const d=Math.max(.05,z-cz);return[540+F*x/d,HZ-F*(y-camH)/d]};
 X.fillStyle=P.blue;X.fillRect(-80,HZ-4,W+160,H);
 X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=4;for(let i=0;i<14;i++){const z=cz+.6+((i*1.3-lt*1.7)%18+18)%18,p=pr(0,-.3,z),wd=F*1.2/(z-cz);X.beginPath();X.moveTo(p[0]-wd,p[1]);X.lineTo(p[0]+wd*.3,p[1]);X.stroke()}
 for(const sd of[-1,1]){const pts=[pr(sd*2.5,0,cz+.35),pr(sd*2.5,0,40),pr(sd*4.6,0,40),pr(sd*4.6,0,cz+.35)];fillP(pts,P.grey,950+sd,false,.4);
  const qe=[pr(sd*2.5,0,cz+.35),pr(sd*2.5,0,40),pr(sd*2.5,-.3,40),pr(sd*2.5,-.3,cz+.35)];fillP(qe,P.wood2,952+sd,false,.4)}
 const hs=NH.filter(h=>h.z1>cz+.45).sort((a,b)=>b.z0-a.z0);
 for(const h of hs){const x=h.sd*4.4,z0=Math.max(h.z0,cz+.45),z1=h.z1,zm=(h.z0+h.z1)/2;
  const A=pr(x,0,z0),B=pr(x,0,z1),C=pr(x,h.h,z1),D=pr(x,h.h,z0),G=pr(x,h.h+h.gh,Math.max(zm,cz+.45));
  X.fillStyle=P[h.col];cut(1);X.beginPath();[A,B,C,G,D].forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();cut(0);
  for(let rw=0;rw<3;rw++)for(let c=0;c<2;c++){const wz0=h.z0+(h.z1-h.z0)*(.18+c*.42),wz1=wz0+(h.z1-h.z0)*.22;if(wz0<cz+.45)continue;const v=.9+rw*1.0;
   const q=[pr(x,v,wz0),pr(x,v,wz1),pr(x,v+.62,wz1),pr(x,v+.62,wz0)];X.fillStyle='#fbfaf4';X.beginPath();q.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.fill();X.strokeStyle='rgba(30,36,58,.55)';X.lineWidth=2;X.stroke()}
  X.strokeStyle='rgba(30,30,40,.25)';X.lineWidth=3;X.beginPath();X.moveTo(D[0],D[1]);X.lineTo(A[0],A[1]);X.stroke()}
 for(const[sd,bz,col]of BOATS.filter(b=>b[1]>cz+.5).sort((a,b)=>b[1]-a[1])){const x=sd*1.7,q=[pr(x,-.3,bz),pr(x,-.3,bz+2.6),pr(x,.38,bz+2.8),pr(x,.38,bz-.2)];
  X.fillStyle=P[col];cut(1);X.beginPath();q.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.fill();cut(0);
  const m0=pr(x,.38,bz+1.3),m1=pr(x,3.6,bz+1.3);X.strokeStyle='#6b4a30';X.lineWidth=Math.max(2,F*.06/(bz+1.3-cz));X.beginPath();X.moveTo(m0[0],m0[1]);X.lineTo(m1[0],m1[1]);X.stroke()}
 fillP([[-80,1770],[1160,1760],[1160,2000],[-80,2000]],P.grey,960,true,1);X.strokeStyle='rgba(80,80,90,.35)';X.lineWidth=3;for(let i=0;i<14;i++){X.beginPath();X.moveTo(i*90-((lt*260)%90),1772);X.lineTo(i*90-((lt*260)%90)-20,1920);X.stroke()}
 const tY=WT(9,6),sh=pop(ts,tY,.2);
 for(let i=0;i<5;i++){const x=-60+lt*240+(4-i)*150,c=(Math.floor(lt*7.5)+i)%2;if(x<-150||x>1250)continue;
  kid(x,1915,.36,{...K[i%4],aL:i===4?2.7:(c?.5:.2),aR:c?.2:.5,lL:c?.3:-.2,lR:c?-.2:.3,shades:sh,mouth:.3});
  if(i===4){const hp=hand(x,1915,.36,-1,2.7);X.strokeStyle='#5b4632';X.lineWidth=6;X.beginPath();X.moveTo(hp[0],hp[1]+20);X.lineTo(hp[0],hp[1]-150);X.stroke();X.save();X.translate(hp[0],hp[1]-150);X.rotate(Math.sin(ts*6)*.1);cut(1);X.fillStyle=P.yel;X.beginPath();X.moveTo(0,0);X.lineTo(120,26);X.lineTo(0,70);X.closePath();X.fill();cut(0);X.fillStyle='#141416';X.font='34px Anton';X.textAlign='left';X.textBaseline='middle';X.fillText('8.A',10,34);X.restore()}}}
// 10 · "Maccen hele dagen, sammen med Anker var sagen": pomfritter, burger, uret drøner rundt, ANKER-mærkat
function fastfood(t,ts,lt){bg(P.wht);X.strokeStyle='rgba(150,160,175,.35)';X.lineWidth=3;for(let x=0;x<W;x+=90){X.beginPath();X.moveTo(x,0);X.lineTo(x,H);X.stroke()}for(let y=0;y<H;y+=90){X.beginPath();X.moveTo(0,y);X.lineTo(W,y);X.stroke()}
 fillP([[-80,1300],[1160,1300],[1160,1370],[-80,1370]],P.red,1001,false,.4);fillP([[-80,1540],[1160,1520],[1160,2000],[-80,2000]],P.redf,1002,true,1);
 const tM=WT(10,0),tA=WT(10,5);
 X.save();X.translate(230,820);cut(1);X.fillStyle=P.red;X.beginPath();X.arc(0,0,124,0,TAU);X.fill();cut(0);X.fillStyle='#fbfaf6';X.beginPath();X.arc(0,0,104,0,TAU);X.fill();X.fillStyle='#232328';for(let i=0;i<12;i++){const a=i/12*TAU;X.fillRect(Math.cos(a)*86-4,Math.sin(a)*86-4,8,8)}
 X.strokeStyle='#232328';X.lineCap='round';X.lineWidth=10;X.save();X.rotate(ts*2.2);X.beginPath();X.moveTo(0,0);X.lineTo(0,-56);X.stroke();X.restore();X.lineWidth=7;X.save();X.rotate(ts*16);X.beginPath();X.moveTo(0,0);X.lineTo(0,-86);X.stroke();X.restore();X.restore();
 const FX=[-96,-72,-48,-24,0,24,48,72,96],FH=[200,250,220,270,240,262,214,248,196];
 FX.forEach((fx,i)=>{const k=pop(ts,tM+i*.045,.18);if(k<=0)return;X.fillStyle=P.yel;cut(1);X.save();X.translate(540+fx,1230);X.rotate((i-4)*.045);X.fillRect(-12,-FH[i]*k+40,24,FH[i]*k);X.restore();cut(0)});
 cut(1);X.fillStyle=P.red;rp([[392,1220],[688,1220],[650,1540],[430,1540]],1003,.5);X.fill();cut(0);X.fillStyle='rgba(255,255,255,.16)';X.beginPath();X.moveTo(420,1240);X.lineTo(470,1240);X.lineTo(470,1520);X.lineTo(448,1520);X.fill();
 const LAY=[[P.sand,[[-130,0],[130,0],[120,46],[-120,46]]],[P.brown,[[-140,-50],[140,-50],[140,0],[-140,0]]],[P.yel,[[-150,-64],[150,-64],[120,-30],[0,-10],[-120,-30]]],[P.leaf,[[-152,-84],[152,-84],[140,-56],[100,-70],[60,-54],[20,-70],[-20,-54],[-60,-70],[-100,-54],[-140,-70]]],[P.redf,[[-120,-104],[120,-104],[120,-82],[-120,-82]]],[P.ora,ellP(0,-104,140,110,24,PI,TAU)]];
 X.save();X.translate(830,1560);LAY.forEach(([c,pts],i)=>{const k=pop(ts,WT(10,1)+i*.06,.16);if(k<=0)return;X.save();X.translate(0,-(1-k)*160);fillP(pts,c,1010+i,true,.6);if(i===5){X.fillStyle='#fbf3dc';for(let j=0;j<9;j++){const r=R(1020+j);X.beginPath();X.ellipse(-90+r()*180,-150-r()*50,7,4,r()*3,0,TAU);X.fill()}}X.restore()});X.restore();
 kid(150,1990,.62,{...K[0],aR:1.25,aL:.3,mouth:(bi(ts)%2)*.8});
 if(ts>=tA-.06){const k=pop(ts,tA-.06,.2),c=bi(ts)%2;kid(lerp(1260,960,eo(lin(ts,tA-.06,tA+.2))),1990,.62,{...K[2],aL:c?2.6:2.1,aR:.3,mouth:.6});
  X.save();X.translate(880,1050);X.rotate(.06);X.scale(k,k);cut(1);X.fillStyle='#fbfaf6';X.beginPath();X.roundRect(-150,-60,300,120,22);X.fill();cut(0);X.strokeStyle='#e24c2e';X.lineWidth=8;X.strokeRect(-138,-48,276,96);
  X.fillStyle='#141416';X.font='76px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('ANKER',0,4);X.fillStyle='#fbfaf6';cut(1);X.beginPath();X.moveTo(30,58);X.lineTo(90,58);X.lineTo(60,120);X.closePath();X.fill();cut(0);X.restore()}}
// 11 · "Føler at jeg flyver, har det som Peter Pan": flyver over skyerne, grøn hat med rød fjer
function fly(t,ts,lt){bg(P.sky2);const tP=WT(11,7);
 fillP([[-80,1800],[1160,1780],[1160,2000],[-80,2000]],P.grn2,1101,true,1.4);
 for(let i=0;i<10;i++){const x=((i*170-lt*80)%1700+1700)%1700-200;X.fillStyle=[P.red,P.yel,P.wht,P.blue2][i%4];X.fillRect(x,1760,46,34);X.fillStyle=P.wood2;X.beginPath();X.moveTo(x-6,1762);X.lineTo(x+23,1736);X.lineTo(x+52,1762);X.fill()}
 const CL=[[.45,200,700],[.5,260,1580],[.8,500,960],[.75,520,1450],[1.3,1100,1680],[1.2,1050,830]];
 CL.forEach(([s,sp,y],i)=>{const x=((1300+i*360-lt*sp)%1700+1700)%1700-300;if(s>1)return;cloud(x,y,s)});
 const fy=1250+Math.sin(ts*5)*18,fx=300;
 for(let j=0;j<16;j++){const x=fx-60-j*44-((lt*300)%44),y=fy-420+Math.sin(j*.9+ts*3)*36;X.save();X.globalAlpha=1-j/16;X.fillStyle=j%3?'#fff3a8':'#fbfaf6';X.beginPath();starP(x,y,14-j*.5,4,.4,ts*3+j).forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.fill();X.restore()}
 for(let j=0;j<5;j++){const y=fy-560+j*70,x=((j*260-lt*1400)%1300+1300)%1300-100;X.save();X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=6;X.lineCap='round';X.beginPath();X.moveTo(x,y);X.lineTo(x+180,y);X.stroke();X.restore()}
 kid(fx,fy,.62,{...K[0],rot:1.42,aL:2.95,aR:2.95,lL:.12,lR:-.08,mouth:.6,pan:pop(ts,tP-.04,.2)});
 if(ts>=tP-.04)burst(fx+520,fy-470,110,1-lin(ts,tP,tP+.25));
 CL.forEach(([s,sp,y],i)=>{const x=((1300+i*360-lt*sp)%1700+1700)%1700-300;if(s>1)cloud(x,y,s)})}
// 12 · "Der røg foråret, kun sommeren tilbage": FORÅR-skiltet blæser af og afslører SOMMER
function signScene(t,ts,lt){bg(P.sky);cloud(900,640,.7);fillP([[-80,1650],[1160,1630],[1160,2000],[-80,2000]],P.grn,1201,true,1.4);
 const tR=WT(12,1),tS=WT(12,4),gone=ts>=tR,summer=ts>=tS;
 X.fillStyle=P.wood2;X.fillRect(110,1080,46,640);cut(1);X.fillStyle=summer?P.leaf:P.dgrn;[[60,1000,130],[170,930,150],[250,1060,110],[90,1130,100]].forEach(([x,y,r],i)=>{rp(circP(x,y,r,20),1210+i,1.2);X.fill()});cut(0);
 if(!gone)for(let i=0;i<22;i++){const r=R(1230+i);daisy(20+r()*300,900+r()*300,14,1)}
 else for(let i=0;i<22;i++){const r=R(1230+i),d=ts-tR-r()*.2;if(d<0){daisy(20+r()*300,900+r()*300,14,1);continue}const x=20+r()*300+d*(700+r()*500),y=900+r()*300-d*(250+r()*300)+d*d*120;if(x<1200)daisy(x,y,14,1)}
 if(summer)for(let i=0;i<5;i++){const r=R(1250+i);X.fillStyle=P.red;X.beginPath();X.arc(40+r()*230,950+r()*200,16*pop(ts,tS+i*.04,.15),0,TAU);X.fill()}
 X.fillStyle=P.wood2;X.fillRect(300,1180,40,520);X.fillRect(740,1180,40,520);
 fillP([[200,800],[880,800],[880,1270],[200,1270]],P.wood,1202,true,.6);
 X.save();X.translate(540,1035);X.scale(punch(ts,tS,.12),punch(ts,tS,.12));fillP([[-310,-205],[310,-205],[310,205],[-310,205]],P.yel,1203,false,.5);
 sun(-190,-40,90,{rays:summer,rot:ts*.6,k:summer?(ts-tS)/.07:4});sticker('SOMMER',75,60,'150px Anton','#141416',.15,150);X.restore();
 if(!gone||ts<tR+.8){const k=gone?lin(ts,tR,tR+.8):0;X.save();X.translate(540-k*900,1035-k*760+k*k*200);X.rotate(-k*2.4);X.scale(1-k*.35,1-k*.35);
  if(gone){cut(1)}fillP([[-310,-205],[310,-205],[310,205],[-310,205]],P.pink,1204,false,.5);if(gone)cut(0);
  for(let i=0;i<7;i++){const r=R(1260+i);daisy(-270+r()*540,-170+r()*340,22,i%2?0:1)}sticker('FORÅR',0,60,'150px Anton','#141416',.15,150);X.restore()}
 if(gone&&ts<tS+.4)for(let i=0;i<4;i++)wind(80+i*60+(ts-tR)*600,760+i*170,240,.85*(1-lin(ts,tS,tS+.4)))}
// 13 · "Ayy, kun sommeren tilbage": stranden, solen tager solbriller på
function beach(t,ts,lt){bg(P.sky);const tA=WT(13,0);
 sun(560,870,170,{rays:true,rot:ts*.4,shades:pop(ts,tA-.02,.25),s:punch(ts,tA,.15)});cloud(150,700,.7);
 fillP([[-80,1180],[300,1165],[700,1190],[1160,1170],[1160,2000],[-80,2000]],P.blue,1301,true,1);
 X.fillStyle='rgba(255,255,255,.7)';for(let i=0;i<8;i++){const x=((i*170+lt*90)%1300)-100,y=1230+(i%3)*60;X.beginPath();X.roundRect(x,y,110,10,5);X.fill()}
 fillP([[-80,1420],[260,1390],[620,1430],[1160,1400],[1160,2000],[-80,2000]],P.sand,1302,true,1.6);
 X.strokeStyle='#fbfaf6';X.lineWidth=10;X.beginPath();X.moveTo(240,1170);X.lineTo(200,1820);X.stroke();
 X.save();X.translate(240,1170);X.rotate(-.15);for(let i=0;i<8;i++){X.fillStyle=i%2?P.wht:P.red;if(!i)cut(1);X.beginPath();X.moveTo(0,0);X.arc(0,0,250,PI+i*PI/8,PI+(i+1)*PI/8);X.closePath();X.fill();if(!i)cut(0)}X.restore();
 fillP([[640,1700],[960,1680],[1000,1820],[680,1840]],P.blue2,1303,true,.6);X.fillStyle='rgba(255,255,255,.8)';for(let i=0;i<3;i++)X.fillRect(700+i*90,1690,36,150);
 const by=1560-Math.abs(Math.sin(PI*bph(ts)))*260;X.save();X.translate(880,by);X.rotate(ts*2);for(let i=0;i<6;i++){X.fillStyle=[P.red,P.wht,P.blue2,P.yel,P.wht,P.ora][i];if(!i)cut(1);X.beginPath();X.moveTo(0,0);X.arc(0,0,72,i*TAU/6,(i+1)*TAU/6);X.closePath();X.fill();if(!i)cut(0)}X.restore();
 const j=ts>=tA?Math.sin(PI*lin(ts,tA,tA+.5))*140:0,hp=ts>=tA+.5?Math.sin(PI*bph(ts))*40:0;
 kid(520,1830-j-hp,.66,{...K[1],aL:ts>=tA?2.8:.4,aR:ts>=tA?2.8:.4,mouth:ts>=tA?.9:0,lL:j>0?.3:0,lR:j>0?.3:0,shades:pop(ts,tA+.1,.2)})}
// 14 · "Der røg foråret, kun sommer tilbage": årstidshjulet drejer fra FORÅR til SOMMER
function wheel(t,ts,lt){bg(P.sky2);cloud(160,1750,.9);cloud(930,1800,.8);const tR=WT(14,1),tS=WT(14,4);
 const k=lin(ts,tR,tS),rot=lerp(-PI/2,-PI-TAU,k<1?eio(k):1)+(ts>=tS?Math.sin((ts-tS)*24)*.05*Math.exp(-(ts-tS)*6):0),cx=540,cy=1250,r=430;
 const Q=[['VINTER',P.wht,'snow'],['FORÅR',P.pink,'flower'],['SOMMER',P.yel,'sun'],['EFTERÅR',P.ora,'leaf']];
 cut(1);X.fillStyle=P.wood2;X.beginPath();X.arc(cx,cy,r+26,0,TAU);X.fill();cut(0);
 Q.forEach(([lab,col,ic],i)=>{const c=rot-PI/2+i*PI/2;X.fillStyle=col;X.beginPath();X.moveTo(cx,cy);X.arc(cx,cy,r,c-PI/4,c+PI/4);X.closePath();X.fill();X.strokeStyle='rgba(60,40,30,.35)';X.lineWidth=5;X.stroke();
  X.save();X.translate(cx+Math.cos(c)*r*.64,cy+Math.sin(c)*r*.64);X.rotate(c+PI/2);
  if(ic==='sun')sun(0,0,62,{rays:true,rot:ts});else if(ic==='flower')daisy(0,0,46,1);else if(ic==='snow'){X.strokeStyle='#4aa0e0';X.lineWidth=10;X.lineCap='round';for(let a=0;a<3;a++){X.save();X.rotate(a*PI/3);X.beginPath();X.moveTo(0,-56);X.lineTo(0,56);X.stroke();X.restore()}}
  else{X.fillStyle=P.redf;X.beginPath();X.ellipse(0,0,30,54,.5,0,TAU);X.fill();X.strokeStyle='rgba(90,40,20,.6)';X.lineWidth=4;X.beginPath();X.moveTo(-24,40);X.lineTo(24,-40);X.stroke()}
  X.restore();X.save();X.translate(cx+Math.cos(c)*r*.3,cy+Math.sin(c)*r*.3);X.rotate(c+PI/2);X.fillStyle='#141416';X.font='60px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(lab,0,0);X.restore()});
 X.fillStyle=P.wht;cut(1);X.beginPath();X.arc(cx,cy,46,0,TAU);X.fill();X.fillStyle=P.redf;X.beginPath();X.moveTo(cx-54,cy-r-96);X.lineTo(cx+54,cy-r-96);X.lineTo(cx,cy-r+40);X.closePath();X.fill();cut(0);
 if(ts>=tS)burst(cx,cy-r-40,140,1-lin(ts,tS,tS+.3))}
// 15 · "Livet det er godt, behøver ikke at klage": pool set oppefra, luftmadras, tommel op, KLAGER-kassen er lukket
function pool(t,ts,lt){bg(P.wht);X.strokeStyle='rgba(120,150,180,.35)';X.lineWidth=3;for(let x=0;x<W;x+=80){X.beginPath();X.moveTo(x,0);X.lineTo(x,H);X.stroke()}for(let y=0;y<H;y+=80){X.beginPath();X.moveTo(0,y);X.lineTo(W,y);X.stroke()}
 const tG=WT(15,3),tK=WT(15,7);fillP([[60,620],[1020,620],[1020,1590],[60,1590]],P.blue2,1501,true,.6);
 X.save();X.beginPath();X.rect(60,620,960,970);X.clip();X.strokeStyle='rgba(255,255,255,.45)';X.lineWidth=6;X.lineCap='round';for(let j=0;j<12;j++){const y=660+j*92+Math.sin(ts*2+j)*8;X.beginPath();for(let x=40;x<=1040;x+=40)X.lineTo(x,y+Math.sin(x*.02+ts*3+j)*12);X.stroke()}X.restore();
 const bob=Math.sin(PI*bph(ts))*8;X.save();X.translate(540,1150+bob);X.rotate(-.1+Math.sin(ts*1.5)*.03);fillP([[-190,-370],[190,-370],[190,370],[-190,370]],P.pink2,1502,true,.6);
 X.strokeStyle='rgba(255,255,255,.4)';X.lineWidth=6;for(let i=1;i<6;i++){X.beginPath();X.moveTo(-180,-380+i*127);X.lineTo(180,-380+i*127);X.stroke()}
 kid(0,320,.68,{...K[3],hair:'short',aL:2.75,aR:2.75,shades:1,mouth:0,blink:1});X.restore();
 if(ts>=tG-.06){const k=pop(ts,tG-.06,.22);X.save();X.translate(850,880);X.rotate(.12+Math.sin(ts*6)*.04);X.scale(k,k);thumb(0,0,1.15);X.restore()}
 X.save();X.translate(230,1720);cut(1);X.fillStyle=P.red;X.beginPath();X.roundRect(-120,-110,240,190,18);X.fill();cut(0);X.fillStyle='#2b2b30';X.fillRect(-70,-80,140,16);
 X.fillStyle='#fbfaf6';X.font='50px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('KLAGER',0,10);
 X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=2;for(let i=0;i<5;i++){X.beginPath();X.moveTo(120,-110);X.lineTo(120-Math.cos(i*.38)*90,-110+Math.sin(i*.38)*90);X.stroke()}for(let j=1;j<4;j++){X.beginPath();X.arc(120,-110,j*26,PI/2,PI);X.stroke()}
 if(ts>=tK-.04){const k=ts<tK+.12?1.5-lin(ts,tK-.04,tK+.12)*.5:1;X.save();X.rotate(-.22);X.scale(k,k);X.strokeStyle='#1e2a5a';X.lineWidth=8;X.strokeRect(-130,-46,260,92);X.fillStyle='#1e2a5a';X.font='70px Anton';X.fillText('LUKKET',0,6);X.restore()}
 X.restore()}
// 17 · "Ayy, kun sommeren tilbage" (omkvæd 2): badebro, hop i søen, plask
function jetty(t,ts,lt){bg(P.sky);sun(860,760,110,{rays:true,rot:ts*.3});
 hedge(1180,P.dgrn,1701);fillP([[-80,1230],[1160,1220],[1160,2000],[-80,2000]],P.blue,1702,true,1);
 X.strokeStyle='rgba(255,255,255,.4)';X.lineWidth=5;for(let j=0;j<9;j++){const y=1280+j*72,x=((j*210+lt*60)%1300)-150;X.beginPath();X.moveTo(x,y);X.lineTo(x+160,y);X.stroke()}
 const tJ=WT(17,1),tS=WT(17,3);
 X.fillStyle=P.wood2;for(let i=0;i<4;i++)X.fillRect(20+i*150,1470,26,260);fillP([[-80,1430],[560,1430],[560,1480],[-80,1480]],P.wood,1703,true,.5);
 X.strokeStyle='rgba(70,40,20,.4)';X.lineWidth=3;for(let i=0;i<12;i++){X.beginPath();X.moveTo(i*52-60,1432);X.lineTo(i*52-60,1478);X.stroke()}
 if(ts<tS){const run=lin(ts,LT(17)-.06,tJ),u=lin(ts,tJ,tS),x=ts<tJ?lerp(220,500,run):lerp(500,800,u),y=ts<tJ?1434-Math.abs(Math.sin(ts*14))*14:1434-Math.sin(PI*u)*440+u*u*300,c=Math.floor(ts*15)%2;
  kid(x,y,.5,{...K[1],rot:ts<tJ?.08:u*.5,aL:ts<tJ?(c?1.2:.3):2.9,aR:ts<tJ?(c?.3:1.2):2.9,lL:ts<tJ?(c?.5:-.3):.5,lR:ts<tJ?(c?-.3:.5):.5,mouth:ts>=tJ?.9:.3})}
 else{const d=ts-tS;for(let i=0;i<3;i++){const q=d*1.3-i*.25;if(q<=0||q>1)continue;X.strokeStyle=`rgba(255,255,255,${.8*(1-q)})`;X.lineWidth=7;X.beginPath();X.ellipse(820,1760,60+q*360,14+q*80,0,0,TAU);X.stroke()}
  const k=lin(ts,tS,tS+.5);if(k<1){X.fillStyle=P.wht;X.beginPath();for(let i=0;i<9;i++){const a=PI+i/8*PI,rr=(i%2?110:200)*eo(k)*(1-k*.6);X.lineTo(820+Math.cos(a)*rr*1.1,1760+Math.sin(a)*rr*1.4)}X.closePath();X.fill()}
  particles(ts,tS,820,1740,30,1704,{sx:900,v0:700,v1:900,g:2400,w:140,col:'#cfe9fb',drop:true});
  if(d>.7){const k2=pop(ts,tS+.7,.2);X.save();X.beginPath();X.rect(0,0,W,1770);X.clip();kid(820,1770+260*(1-k2)+150,.5,{...K[1],aL:2.6,aR:2.6,mouth:.9});X.restore();fillP([[600,1760],[1040,1760],[1040,1790],[600,1790]],P.blue,1705,false,.6)}}}
// 18 · "Der røg foråret, kun sommer tilbage" (omkvæd 2): tulipanen blæser væk, en kæmpe solsikke skyder op
function flower(t,ts,lt){bg(P.sky);cloud(220,700,.75);cloud(900,820,.6);fillP([[-80,1560],[1160,1540],[1160,2000],[-80,2000]],P.grn,1801,true,1.3);
 fillP(ellP(540,1660,330,70,30),P.brown,1802,true,1);const tR=WT(18,1),tS=WT(18,4);
 if(ts<tS+.3){const k=lin(ts,tR,tR+.35),droop=eo(k)*.9;X.save();X.translate(470,1650);X.rotate(droop);X.strokeStyle='#5ea04a';X.lineWidth=14;X.lineCap='round';X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(-20,-200,0,-420);X.stroke();
  X.fillStyle=P.leaf;X.beginPath();X.ellipse(-50,-140,26,90,-.5,0,TAU);X.fill();if(ts<tR){fillP([[-70,-470],[-40,-560],[0,-500],[40,-560],[70,-470],[50,-410],[-50,-410]],P.pink2,1803,true,.6)}X.restore();
  if(ts>=tR)for(let i=0;i<5;i++){const r=R(1810+i),d=ts-tR;const x=470+d*(500+r()*400)+i*20,y=1180-d*(300+r()*260)+d*d*160;X.save();X.translate(x,y);X.rotate(d*(4+i));X.fillStyle=P.pink2;X.beginPath();X.ellipse(0,0,24,42,0,0,TAU);X.fill();X.restore()}
  if(ts>=tR&&ts<tS)for(let i=0;i<4;i++)wind(60+(ts-tR)*500,900+i*160,260,.8)}
 if(ts>=tS-.06){const g=eo(lin(ts,tS-.06,tS+.35)),top=lerp(1650,900,g),sw=Math.sin(ts*2)*.04,k=pop(ts,tS+.15,.25);X.save();X.translate(600,1650);X.rotate(sw);X.strokeStyle='#4f9640';X.lineWidth=26;X.lineCap='round';X.beginPath();X.moveTo(0,0);X.lineTo(0,top-1650);X.stroke();
  X.fillStyle=P.leaf;for(const d of[-1,1]){X.save();X.translate(0,(top-1650)*.45);X.rotate(d*.9);X.scale(g,g);X.beginPath();X.ellipse(0,-70,40,90,0,0,TAU);X.fill();X.restore()}
  if(k>0){X.translate(0,top-1650);X.scale(k,k);X.rotate(ts*.4);for(let i=0;i<18;i++){X.save();X.rotate(i/18*TAU);X.fillStyle=i%2?P.yel:P.ora;if(!i)cut(1);X.beginPath();X.ellipse(0,-170,34,80,0,0,TAU);X.fill();if(!i)cut(0);X.restore()}
   X.fillStyle=P.brown;cut(1);rp(circP(0,0,110,20),1820,.6);X.fill();cut(0);X.fillStyle='rgba(40,20,10,.5)';for(let i=0;i<30;i++){const a=i*2.4,rr=Math.sqrt(i/30)*95;X.beginPath();X.arc(Math.cos(a)*rr,Math.sin(a)*rr,6,0,TAU);X.fill()}}X.restore()}
 const up=ts>=tS;kid(910,1950-(up?Math.sin(PI*bph(ts))*30:0),.56,{...K[3],aL:up?2.7:.4,aR:up?2.7:.4,mouth:up?.9:0})}
// 19 · "Livet det er godt, behøver ikke at klage" (omkvæd 2): hængekøje mellem to træer
function hammock(t,ts,lt){bg(P.sky);sun(540,820,120,{rays:true,rot:ts*.3});hill(1520,40,.6,P.grn,1901);
 const tG=WT(19,3),tK=WT(19,7),sw=Math.sin(ts*2.4)*22;
 for(const[x,cx]of[[120,150],[930,940]]){X.fillStyle=P.wood2;X.fillRect(x-30,1040,60,900);cut(1);X.fillStyle=P.dgrn;[[cx-90,950,170],[cx+60,900,190],[cx,1060,150]].forEach(([a,b,r],i)=>{rp(circP(a,b,r,22),1910+i+x,1.3);X.fill()});cut(0)}
 const top=(u,o=0)=>{const x=lerp(180,890,u);return[x+sw*Math.sin(PI*u),1320+o+Math.sin(PI*u)*(190+o*.4)]};
 X.strokeStyle='#e0d6c0';X.lineWidth=5;X.beginPath();X.moveTo(150,1290);X.lineTo(180,1320);X.moveTo(930,1290);X.lineTo(890,1320);X.stroke();
 const BK=[];for(let i=0;i<=20;i++)BK.push(top(i/20,-60));for(let i=20;i>=0;i--)BK.push(top(i/20,0));fillP(BK,P.yel,1920,true,.5);
 kid(783+sw*.45,1432,.5,{...K[0],rot:-1.5,aL:2.9,aR:.25,shades:1,mouth:ts>=tG?.5:0});
 const FR=[];for(let i=0;i<=20;i++)FR.push(top(i/20,0));for(let i=20;i>=0;i--)FR.push(top(i/20,72));fillP(FR,P.redf,1921,true,.5);
 X.save();X.beginPath();FR.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.clip();X.fillStyle=P.yel;for(let i=0;i<8;i++){const p=top(i/7.5,0);X.fillRect(p[0]-12,p[1]-80,24,160)}X.restore();
 if(ts>=tG-.06){const k=pop(ts,tG-.06,.22);X.save();X.translate(820,1010);X.rotate(.1);X.scale(k,k);thumb(0,0,.95);X.restore()}
 if(ts>=tK-.06){const k=pop(ts,tK-.06,.22);X.save();X.translate(330,1010);X.scale(k,k);X.fillStyle='#fbfaf6';cut(1);X.beginPath();[[-80,0,70],[-10,-30,84],[70,-6,70],[10,40,66]].forEach(([a,b,r])=>{X.moveTo(a+r,b);X.arc(a,b,r,0,TAU)});X.fill();[[60,140,20],[90,190,12]].forEach(([a,b,r])=>{X.beginPath();X.arc(a,b,r,0,TAU);X.fill()});cut(0);
  X.fillStyle='#1a1210';X.beginPath();X.arc(-28,-14,9,0,TAU);X.arc(28,-14,9,0,TAU);X.fill();X.strokeStyle='#1a1210';X.lineWidth=7;X.lineCap='round';X.beginPath();X.arc(0,46,30,1.15*PI,1.85*PI);X.stroke();
  const k2=lin(ts,tK+.08,tK+.25);X.strokeStyle='#e24c2e';X.lineWidth=16;X.beginPath();X.moveTo(-90,-80);X.lineTo(-90+180*k2,-80+170*k2);if(k2>.5){X.moveTo(90,-80);X.lineTo(90-180*(k2-.5)*2,-80+170*(k2-.5)*2)}X.stroke();X.restore()}}
// 20 · "Glæder mig så meget, for nu' sommeren tilbage" (omkvæd 2) + titel/outro: hele banden på bakken i solnedgang
function sunset(t,ts,lt){bg(P.purp);fillP([[-80,760],[400,730],[800,770],[1160,740],[1160,2000],[-80,2000]],P.pink,2001,false,2);fillP([[-80,960],[400,990],[800,950],[1160,980],[1160,2000],[-80,2000]],P.ora,2002,false,2);
 const tS=WT(20,6);sun(540,1010+lt*6,270,{rays:true,rot:ts*.25,s:punch(ts,tS,.18)});
 hill(1330,40,.2,P.grn2,2003,1);for(const f of FLW)if(f[1]>1640)daisy(f[0],f[1],f[2],f[3]);
 const KX=[270,440,640,810],j=ts>=tS?Math.sin(PI*lin(ts,tS,tS+.5))*120:0,sway=Math.sin(PI*2*bph(ts))*.04;
 KX.forEach((x,i)=>kid(x,1335-j*(i%2?1:.8),.5,{...K[i],rot:sway,aL:ts>=tS&&ts<tS+.5?2.8:(i===0?.3:1.15),aR:ts>=tS&&ts<tS+.5?2.8:(i===3?.3:1.15),mouth:ts>=tS?.8:.2,shades:i===3?1:0,blink:(bi(ts)+i)%6===0?1:0}))}

const SCN=[hills,sunClose,party,(t,ts,lt)=>pov(t,ts,lt,{sign:['DEN GODE TID','2 KM →'],s0:LT(3)-.06,s1:WT(3,9)+.25,pop:WT(3,9)}),calendar,grill,icecream,tableDance,drip,nyhavn,fastfood,fly,signScene,beach,wheel,pool,
 (t,ts,lt)=>pov(t,ts,lt,{sign:['SOMMER','0 KM'],s0:LT(16)-.06,s1:WT(16,6)+.2,pop:WT(16,6),z0:LE(16),z1:LT(17)-.06}),jetty,flower,hammock,sunset];
const SS=LY.map((L,i)=>i===0?0:L.t0-.06);
function sceneIdx(t){let i=0;while(i<SS.length-1&&t>=SS[i+1])i++;return i}

// ================= tekst (sticker: sort Anton med hvid kant, nøgleord i orange/rød filt) =================
const TAGS=['w i w i w i K','i K','i i K i K i w','w i w w i i i K K w','w i i w i i w i K','i i K w i K','w i K i i i K','w i w i K i i i K','w i i K K i i w K','K i w i i w K','K i w i i K i w','w i i K i i i K K','i w K i K w','K i K w','i w K i K w','w i i K w i i K','w i i w i i K w','K i K w','i w K i K w','w i i K w i i K','w i i w i i K w'];
let LINES=[];
function layout(){X=M;LINES=LY.map((L,li)=>{const tg=(TAGS[li]||'').split(' '),base=L.w.length<=6?122:100;let rows=null;
 const mkI=bs=>L.w.map((w,wi)=>{const tag=tg[wi]||'w',it=tag==='i',key=tag==='K';const s=it?bs*.84:key?bs*1.12:bs;let txt=w[0].replace(/[,.]/g,'');txt=it?txt.toLowerCase():txt.toUpperCase();
  const font=it?`italic 700 ${s}px Play7`:`${s}px Anton`;X.font=font;return{txt,s,font,wd:X.measureText(txt).width,t0:w[1],it,key,li,wi}});
 for(const bs of[base,base*.9,base*.8,base*.72,base*.64]){const items=mkI(bs),gap=bs*.24;rows=[[]];let w=0;for(const it of items){if(w+it.wd>930&&rows[rows.length-1].length){rows.push([]);w=0}rows[rows.length-1].push(it);w+=it.wd+gap}if(rows.length<=2||bs<base*.66){rows.forEach(r=>{r.gap=gap});break}}
 return{li,t0:L.w[0][1],t1:L.t1,rows}});
 LINES.forEach((L,i)=>{const nx=LINES[i+1];L.ex=nx?Math.min(nx.t0-(nx.t0-L.t1>.6?.3:.02),L.t1+1.3):Math.min(L.t1+1.3,TITLE-.12)})}
function drawWord(it,x,y,age,ex){const f=Math.floor(age*15+1e-4),sc=it.key?([1.32,1.12,1.04][f]??1):([1.14,1.04][f]??1);
 X.save();X.globalAlpha=1-ex;const cx=x+it.wd/2,cy=y-it.s*.36;X.translate(cx,cy-ex*60);X.scale(sc,sc);if(it.key)X.rotate((R(it.li*31+it.wi*7+3)()-.5)*.07);X.translate(-cx,-cy);
 if(ex>0)X.filter=`blur(${(ex*8*SC).toFixed(1)}px)`;X.font=it.font;X.textAlign='left';X.textBaseline='alphabetic';X.lineJoin='round';
 X.lineWidth=it.s*(it.key?.17:.14);X.strokeStyle='#fbfaf6';X.shadowColor='rgba(10,30,60,.42)';X.shadowBlur=10*SC;X.shadowOffsetX=5*SC;X.shadowOffsetY=10*SC;X.strokeText(it.txt,x,y);
 X.shadowColor='transparent';X.fillStyle=it.key?((it.wi+it.li)%2?TP.redf:TP.ora):'#141416';X.fillText(it.txt,x,y);X.restore()}
function drawLines(t){for(const L of LINES){if(t<L.t0-.06||t>=L.ex+.2)continue;const ex=t>=L.ex?eo(lin(t,L.ex,L.ex+.2)):0;let y=290;
 L.rows.forEach((row,ri)=>{const rs=Math.max(...row.map(i=>i.s));y+=ri===0?rs*.8:rs*1.08;const tw=row.reduce((a,i)=>a+i.wd,0)+row.gap*(row.length-1);let x=(W-tw)/2;
  for(const it of row){if(t>=it.t0-.04)drawWord(it,x,y,t-it.t0+.04,ex);x+=it.wd+row.gap}})}}
function introTitle(t){if(t>4.66)return;const ts=step(t),out=lin(ts,4.3,4.64);X.save();X.globalAlpha=1-out;X.translate(0,-out*90);if(out>0)X.filter=`blur(${(out*8*SC).toFixed(1)}px)`;
 if(ts>=BT(0)-.02){const s=([1.3,1.1,1.03][Math.floor((ts-BT(0)+.02)*15+1e-4)]??1);X.save();X.translate(540,330);X.scale(s,s);sticker('JAKOB THEANDER',0,0,'74px Anton','#141416',.17,74);X.restore()}
 const word='SOMMER',t1=BT(1),dt=(BT(5)-t1)/word.length;X.font='220px Anton';const tw=X.measureText(word).width+5*14;let x=540-tw/2;
 for(let i=0;i<word.length;i++){const ch=word[i];X.font='220px Anton';const cw=X.measureText(ch).width,age=ts-(t1+i*dt);if(age>=-.01){const s=[1.45,1.15,1.04][Math.floor((age+.01)*15+1e-4)]??1;X.save();X.translate(x+cw/2,560);X.rotate((i%2?.05:-.05));X.scale(s,s);sticker(ch,0,0,'220px Anton',i%2?TP.redf:TP.ora,.16,220);X.restore()}x+=cw+14}
 X.restore()}
function icon(kind,x,y,age){const f=Math.floor(age*15+1e-4),sc=[1.45,1.16,1.04][f]??1;X.save();X.translate(x,y);X.scale(sc,sc);
 X.shadowColor='rgba(10,30,60,.42)';X.shadowBlur=10*SC;X.shadowOffsetX=4*SC;X.shadowOffsetY=8*SC;X.fillStyle='#fbfaf6';X.beginPath();X.arc(0,0,60,0,TAU);X.fill();X.shadowColor='transparent';
 X.fillStyle=kind==='hjerte'?TP.redf:'#141416';X.beginPath();X.arc(0,0,50,0,TAU);X.fill();
 const ic='#fbfaf6';X.fillStyle=ic;X.strokeStyle=ic;X.lineWidth=7;X.lineCap='round';X.lineJoin='round';X.beginPath();
 if(kind==='hjerte'){X.moveTo(0,22);X.bezierCurveTo(-36,-2,-27,-30,-12,-27);X.bezierCurveTo(-5,-25,0,-18,0,-12);X.bezierCurveTo(0,-18,5,-25,12,-27);X.bezierCurveTo(27,-30,36,-2,0,22);X.fill()}
 else if(kind==='plus'){X.moveTo(-18,0);X.lineTo(18,0);X.moveTo(0,-18);X.lineTo(0,18);X.stroke()}
 else{X.moveTo(-26,-18);X.lineTo(26,-18);X.quadraticCurveTo(30,-18,30,-14);X.lineTo(30,8);X.quadraticCurveTo(30,12,26,12);X.lineTo(-4,12);X.lineTo(-16,24);X.lineTo(-15,12);X.lineTo(-26,12);X.quadraticCurveTo(-30,12,-30,8);X.lineTo(-30,-14);X.quadraticCurveTo(-30,-18,-26,-18);X.stroke();
  X.beginPath();[-12,0,12].forEach(d=>{X.moveTo(d+3,-3);X.arc(d,-3,3,0,TAU)});X.fill()}X.restore()}
const OUT=[['hjerte','LIKE','hvis den ramte',HV[0]],['plus','FØLG','for mere',HV[1]],['boble','SKRIV','hvad du synes',HV[2]]];
function outro(t){if(t<HV[0]-.05||t>=OUTX+.25)return;const xo=t>=OUTX?eo(lin(t,OUTX,OUTX+.25)):0;X.save();X.globalAlpha=1-xo;X.translate(0,-xo*90);if(xo>0)X.filter=`blur(${(xo*8*SC).toFixed(1)}px)`;
 OUT.forEach(([kd,a,b,t0],i)=>{if(t<t0-.03)return;const y=1430+i*130,age=t-t0+.03;icon(kd,165,y,age);const sc=[1.3,1.1,1.03][Math.floor(age*15)]??1;X.save();X.translate(250,y);X.scale(sc,sc);
  X.font='100px Anton';const w=X.measureText(a).width;X.textBaseline='middle';X.textAlign='left';X.lineJoin='round';X.lineWidth=15;X.strokeStyle='#fbfaf6';X.shadowColor='rgba(10,30,60,.42)';X.shadowBlur=10*SC;X.shadowOffsetX=5*SC;X.shadowOffsetY=9*SC;X.strokeText(a,0,8);
  X.font='italic 700 54px Play7';X.lineWidth=10;X.strokeText(b,w+24,10);X.shadowColor='transparent';X.font='100px Anton';X.fillStyle='#141416';X.fillText(a,0,8);X.font='italic 700 54px Play7';X.fillStyle=i===0?TP.redf:'#141416';X.fillText(b,w+24,10);X.restore()});
 if(t>=HV[3]-.03){const age=t-HV[3]+.03;X.save();X.globalAlpha=cl(age/.12);X.translate(0,12*(1-eo(cl(age/.2))));sticker('og ønsk det næste nummer',540,1838,'italic 700 54px Play7',TP.redf,.2,54);X.restore()}X.restore()}
function title(t){if(t<TITLE-.03||t>=OUTX+.25)return;const age=t-TITLE+.03,f=Math.floor(age*15),sc=[1.35,1.12,1.03][f]??1,xo=t>=OUTX?eo(lin(t,OUTX,OUTX+.25)):0;X.save();X.globalAlpha=1-xo;if(xo>0)X.filter=`blur(${(xo*8*SC).toFixed(1)}px)`;X.translate(540,560-xo*90);X.scale(sc,sc);
 sticker('JAKOB THEANDER',0,-235,'76px Anton','#141416',.17,76);X.rotate(-.03);sticker('SOMMER',0,0,'240px Anton',TP.ora,.15,240);X.restore()}

// ================= rystelser, bob, blitz =================
const SHK=[[WT(0,0),6],[WT(0,6),10],[WT(1,1),13],[WT(2,4),10],[WT(2,6),7],[WT(3,9),9],[WT(4,8),12],[WT(5,2),7],[WT(5,3),6],[WT(5,5),8],[WT(6,2),6],[WT(6,6),13],[WT(7,4),10],[WT(7,8),12],
 [WT(8,3),8],[WT(8,8),11],[WT(9,0),8],[WT(9,6),9],[WT(10,0),9],[WT(10,5),8],[WT(11,3),7],[WT(11,7),11],[WT(12,1),9],[WT(12,4),13],[WT(13,0),16],[WT(14,4),11],[WT(15,3),9],[WT(15,7),9],
 [WT(16,6),11],[LT(17),15],[WT(17,3),13],[WT(18,1),7],[WT(18,4),12],[WT(19,3),9],[WT(19,7),8],[WT(20,6),13],[TITLE,10]].filter(s=>s[0]<90);
const KEYT=SHK.map(s=>s[0]);
const FL=[[WT(1,1),.35,.18],[WT(4,8),.25,.15],[WT(12,4),.3,.16],[WT(13,0),.6,.3],[TITLE,.35,.2]].filter(s=>s[0]<90);

// ================= renderAt =================
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);const ts=step(t);TS=ts;
 X=WLX;WLX.setTransform(SC,0,0,SC,0,0);WLX.globalAlpha=1;WLX.globalCompositeOperation='source-over';WLX.filter='none';WLX.shadowColor='transparent';WLX.setLineDash([]);
 const si=sceneIdx(t);SHADOW={col:'rgba(20,40,70,.32)',b:10,x:5,y:9};SCN[si](t,ts,ts-SS[si]);
 const kw=si===SCN.length-1?eio(lin(ts,WIPE0,WIPE1)):0;
 if(kw>0){X.save();X.translate(0,-(1-kw)*(H+220));const g=X.createLinearGradient(0,H+80,0,H+150);g.addColorStop(0,'rgba(20,40,70,.38)');g.addColorStop(1,'rgba(20,40,70,0)');X.fillStyle=g;X.fillRect(-80,H+80,W+160,70);hills(0,0,0);X.restore()}
 X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#8dc5ea';M.fillRect(0,0,W*SC,H*SC);
 const b=FIN.bob(t,BEAT/2,KEYT,.7),sh=FIN.shake(t,SHK);let z=1.035*b.s;
 if(si>0){const a=t-SS[si];z*=lerp((1+.02*Math.min(a,3.6))*([1.08,1.08,1.03,1.03,1.01][Math.floor(a*30+1e-4)]??1),1,kw)}else if(t>=LT(0)-.06)z*=1+.02*(t-LT(0)+.06);
 M.setTransform(SC,0,0,SC,0,0);M.translate(540+b.dx+sh.dx,960+b.dy+sh.dy);M.rotate(b.rot+sh.rot);M.scale(z,z);M.translate(-540,-960);M.drawImage(WLC,0,0,W,H);
 if(si>0){const a=t-SS[si];if(a<.067){M.fillStyle=`rgba(255,253,244,${a<.034?.28:.1})`;M.fillRect(-80,-80,W+160,H+160)}}
 if(si===17){const a=t-SS[17];if(a<.45){M.fillStyle=`rgba(250,200,70,${.95*(1-eo(a/.45))})`;M.fillRect(-80,-80,W+160,H+160)}}
 for(const[ft,a,d]of FL){const u=lin(t,ft,ft+d);if(t>=ft&&u<1){M.fillStyle=`rgba(255,252,236,${a*(1-eo(u))})`;M.fillRect(-80,-80,W+160,H+160)}}
 M.setTransform(SC,0,0,SC,0,0);M.translate(b.dx*.5+sh.dx*.35,b.dy*.5+sh.dy*.35);drawLines(t);introTitle(t);
 M.setTransform(SC,0,0,SC,0,0);title(t);outro(t);
 M.setTransform(1,0,0,1,0,0);
 FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.04,.15,SC);FIN.dust(M,t,W*SC,H*SC,false,.35);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{}],['Play','fonts/playfair-display-latin-400-italic.woff2',{style:'italic'}],['Play7','fonts/playfair-display-latin-700-italic.woff2',{style:'italic'}]];
const fontsP=Promise.all(FONTS.map(([fam,src,desc])=>{const f=new FontFace(fam,`url(${BASE}${src})`,desc);document.fonts.add(f);return f.load().catch(()=>null)}));
const ready=fontsP.then(()=>{WLC=mk(W*SC,H*SC);WLX=WLC.getContext('2d');mats();VIG=FIN.vig(W*SC,H*SC,{stops:[[0,1],[.5,1],[.74,.93],[.9,.84],[1,.74]]});layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.SommerScene=SommerScene})();
