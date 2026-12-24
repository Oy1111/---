// HJEM-SCENE — Andreas Odbjerg "Hjem fra fabrikken" (54,0 s = 27 takter, 120 BPM). Én scene-fil til hjem.html (render.mjs)
// og Remotion (remotion/src/Hjem.tsx). Kræver fin.js (FIN) og hjem-tekst.js (HJEM_LY).
//   const sc=HjemScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Stil: PIKTOGRAM på fotograferet creme-papir (V1/N24-grammatik), men accentfarven er KOBOLTBLÅ fra coverets kedeldragt
// (i stedet for rød). Sorte papirklip-silhuetter med bløde skygger, stop-motion på 2'ere, Anton + kursiv Playfair,
// nøgleord slammes med spøgelses-smear, gamle linjer bliver grå/slørede og glider op, push-overgange med lodret smear.
// Én bogstavelig scene pr. linje: stempeluret 15:59 -> 16:00, skabet der pakkes, farvel ved fabriksporten,
// ruten hjem på kortet, sms'en "dagen er slut", supersonisk flyvning med lydmur-kegle, pop-up-byen i 3D, smilet,
// indkøbslisten, den dyre og tunge gave, firkløveret og døren der åbner, og til sidst medarbejderkortet med
// kunstnerens foto (coverets thumbnail, ikke fri: kun til brugerens egen fan-edit) som titel + outro.
// Udsnit: sang 0,20-6,70 + 14,70-22,70 + 26,70-66,20 (vers 1 uden de gentagne linjer + hele omkvæd 1), præcis 27 takter.
// LOOPER: titel/outro går ud, og et nyt ark papir med åbningsbilledet (uret) glider op -> sidste frame = første frame.
// INGEN SFX: lyden er kun sangen. Brugerens eget vandmærke RAPFRADK er med.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const bk=(x,s=1.9)=>1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2);

function HjemScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: 108 beats = 27 takter = 1620 frames. Video-tid 0 = sangens første anslag (3. slag i optakten), beat-fase B0.
const W=1080,H=1920,BPM=120.002,BEAT=60/BPM,B0=.04,TOTAL=1620/30;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');let X=M;
const LY=window.HJEM_LY||[];const R=FIN.R,mk=FIN.mk;
const BT=k=>B0+k*BEAT,bi=t=>Math.floor((t-B0)/BEAT+1e-4);
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:99;
const LT=li=>LY[li]?LY[li].t0:99,LE=li=>LY[li]?LY[li].t1:99;
const HV=[51.04,51.29,51.54,51.79],OUTX=53.29,WIPE0=53.36,WIPE1=53.94;
const INK='#141312',COB='#2c59c9',COB2='#1d3c90',COBL='#86a3e6',WP='#f7f2e8',CREAM='#efe8da',LINE='#8b867d',GREY='#8f8a82';
let TNOW=0,WL=[],WX=[],TL=[],TXC=[],PAPER,VIG,HT,HTD,HTL,COBP,PHOTO=null,STEP=0;
const stp=t=>FIN.step(t);
const pop=(ts,t0,d=.2)=>ts<t0?0:ts>=t0+d?1:bk((ts-t0)/d);
const jit=(id,a=1)=>(R(STEP*131+id*7919)()-.5)*2*a;

// ================= papirklip-byggeklodser =================
const cut=(on,o={})=>FIN.cut(X,on,SC,{col:'rgba(60,52,44,.42)',b:3.5,x:7,y:5,...o});
const rp=(pts,seed=1,amp=.8)=>FIN.rp(X,pts,amp,seed);
function fillP(pts,col,seed,sh=true,amp=.8){X.fillStyle=col;if(sh)cut(1);rp(pts,seed,amp);X.fill();if(sh)cut(0)}
function circ(x,y,r,col,sh=true){X.fillStyle=col;if(sh)cut(1);X.beginPath();X.arc(x,y,r,0,TAU);X.fill();if(sh)cut(0)}
function rrect(x,y,w,h,r){X.beginPath();X.moveTo(x+r,y);X.arcTo(x+w,y,x+w,y+h,r);X.arcTo(x+w,y+h,x,y+h,r);X.arcTo(x,y+h,x,y,r);X.arcTo(x,y,x+w,y,r);X.closePath()}
function paperBG(){X.drawImage(PAPER,-40,-40,W+80,H+80)}
function heartPath(cx,cy,s){X.beginPath();X.moveTo(cx,cy+s*.42);X.bezierCurveTo(cx-s*.1,cy+s*.32,cx-s*.56,cy+s*.02,cx-s*.5,cy-s*.26);X.bezierCurveTo(cx-s*.44,cy-s*.56,cx-s*.06,cy-s*.56,cx,cy-s*.28);X.bezierCurveTo(cx+s*.06,cy-s*.56,cx+s*.44,cy-s*.56,cx+s*.5,cy-s*.26);X.bezierCurveTo(cx+s*.56,cy+s*.02,cx+s*.1,cy+s*.32,cx,cy+s*.42);X.closePath()}
function heart(cx,cy,s,col=COBP,sh=true){X.fillStyle=col;if(sh)cut(1);heartPath(cx,cy,s);X.fill();if(sh)cut(0)}
function floorP(hz,gb){X.save();X.beginPath();X.rect(-40,hz,W+80,gb-hz+400);X.clip();X.strokeStyle=LINE;X.lineWidth=2.4;X.beginPath();const vx=540,vy=hz-520;
 for(let i=-10;i<=10;i++){const bx=540+i*250,by=gb+420,k=(hz-vy)/(by-vy);X.moveTo(vx+(bx-vx)*k,hz);X.lineTo(bx,by)}X.stroke();X.restore();
 X.fillStyle=HTD;rp([[-40,hz-4],[W+40,hz-4],[W+40,hz+5],[-40,hz+5]],91,1);X.fill()}
function groundBar(y,seed=92){cut(1,{b:4,x:3,y:5});X.fillStyle=INK;rp([[-40,y-8],[W+40,y-8],[W+40,y+9],[-40,y+9]],seed,.8);X.fill();cut(0)}
function steam(x,y,len,wid,ts,sd){X.save();X.fillStyle=HTL;X.globalAlpha=.9;rp(FIN.plume(x,y,len,wid,ts,sd),sd,1.2);X.fill();X.restore()}

// ---------- arbejderen: blå kedeldragt (COB), sort hoved/hænder/sko. Front: fødder i (0,0), ~700 høj ved s=1 ----------
function workerF(x,y,s,o={}){X.save();X.translate(x,y);const bo=o.nb?{sx:1,sy:1}:FIN.bounce(TNOW-B0,BEAT,.022);X.scale(s*(o.sx||1)*bo.sx,s*(o.sy||1)*bo.sy);const B=o.col||COBP,K=o.head||INK,sd=o.seed||1,sp=o.spread||0;
 X.save();X.translate(-40,-296);X.rotate(sp);fillP([[-33,0],[31,0],[21,280],[-25,280]],B,sd+1);fillP([[-30,274],[24,274],[27,296],[-40,296],[-43,287]],K,sd+3);X.restore();
 X.save();X.translate(41,-296);X.rotate(-sp);fillP([[-32,0],[35,0],[28,280],[-19,280]],B,sd+2);fillP([[-23,274],[31,274],[40,287],[37,296],[-25,296]],K,sd+4);X.restore();
 fillP([[-94,-566],[96,-566],[106,-540],[88,-430],[82,-290],[-80,-290],[-84,-430],[-100,-540]],B,sd+5);
 const arm=(px,a,side)=>{X.save();X.translate(px,-550);X.rotate(a);
  fillP(side<0?[[6,-16],[-6,-8],[-16,8],[-34,120],[-30,248],[8,248],[8,120],[16,50],[28,0]]:[[-6,-16],[7,-2],[14,16],[36,140],[30,248],[-8,248],[-10,125],[-16,50],[-28,0]],B,sd+10+side);
  circ(side<0?-11:11,266,22,K);if(o.hold&&side>0)o.hold();X.restore()};
 arm(-100,o.aL??.05,-1);arm(102,o.aR??-.05,1);
 if(o.back!==true){X.fillStyle=WP;rp([[-34,-564],[38,-564],[2,-512]],sd+6,.5);X.fill();X.strokeStyle=COB2;X.lineWidth=4;X.beginPath();X.moveTo(2,-512);X.lineTo(2,-300);X.moveTo(30,-470);X.lineTo(70,-470);X.lineTo(70,-420);X.lineTo(30,-420);X.closePath();X.stroke()}
 fillP([[-14,-602],[18,-602],[20,-556],[12,-548],[-2,-548],[-12,-556]],K,sd+8,false);
 fillP([[-16,-654],[-4,-668],[24,-668],[38,-652],[42,-622],[36,-596],[22,-582],[2,-582],[-10,-594],[-15,-608],[-21,-614],[-20,-630],[-15,-632]],K,sd+9);
 if(o.face){const f=o.face;X.strokeStyle=WP;X.lineWidth=5;X.lineCap='round';X.beginPath();X.arc(12,-626,14,.2*PI,.8*PI);X.stroke()}
 X.restore()}
// side (vendt mod højre), ~650 høj ved s=1. ph = gang-fase. o.carry = bærer en kasse foran sig
function workerS(x,y,s,ph,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);if(o.rot)X.rotate(o.rot);const B=o.col||COBP,K=INK,sd=o.seed||20,sw=Math.sin(ph)*(o.walk??1);
 const leg=(a,c)=>{X.save();X.translate(-2,-252);X.rotate(a);fillP([[-21,0],[21,0],[17,230],[-16,230]],c,sd+1,false);fillP([[-17,224],[18,224],[52,234],[54,250],[-18,250]],K,sd+2,false);X.restore()};
 leg(-sw*.4,COB2);leg(sw*.4,B);
 fillP([[-40,-560],[30,-560],[46,-520],[44,-380],[38,-246],[-36,-246],[-44,-380],[-48,-520]],B,sd+3);
 X.strokeStyle=COB2;X.lineWidth=4;X.beginPath();X.moveTo(26,-520);X.lineTo(30,-260);X.stroke();
 X.save();X.translate(-6,-540);X.rotate(o.arm??-sw*.32);fillP([[-18,-4],[18,-4],[20,206],[-16,206]],B,sd+4);circ(2,222,19,K);if(o.hold)o.hold();X.restore();
 fillP([[-14,-600],[16,-600],[18,-556],[-16,-556]],K,sd+5,false);
 fillP([[-34,-650],[4,-668],[34,-656],[46,-630],[44,-616],[52,-604],[42,-598],[40,-586],[20,-574],[-18,-576],[-36,-600],[-42,-626]],K,sd+6);
 X.restore()}
function woman(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const C=o.col||INK,sd=o.seed||300;
 fillP([[-44,-240],[-10,-240],[-14,0],[-40,0]],C,sd+1);fillP([[10,-240],[44,-240],[40,0],[14,0]],C,sd+2);
 fillP([[-64,-560],[64,-560],[80,-440],[148,-218],[-148,-218],[-80,-440]],C,sd+3);
 const arm=(px,a,side)=>{X.save();X.translate(px,-546);X.rotate(a);fillP([[-15,0],[15,0],[14,220],[-13,220]],C,sd+5+side);circ(0,232,18,C);X.restore()};
 arm(-80,o.aL??.12,0);arm(80,o.aR??-.12,1);
 fillP([[-14,-600],[14,-600],[16,-556],[-16,-556]],C,sd+7,false);circ(0,-640,56,C);circ(0,-706,28,C,false);X.restore()}
// tidskort med blå stribe (og stempel)
function card(x,y,s,rot,stamp){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);fillP([[-46,-80],[46,-80],[46,80],[-46,80]],WP,701,true,.4);
 X.fillStyle=COBP;X.fillRect(-46,-80,92,22);X.strokeStyle='rgba(20,19,18,.45)';X.lineWidth=2;for(let i=0;i<6;i++){X.beginPath();X.moveTo(-34,-40+i*18);X.lineTo(34,-40+i*18);X.stroke()}
 if(stamp>0){X.save();X.globalAlpha=stamp;X.translate(0,8);X.rotate(-.12);X.fillStyle=COB;X.font='38px Anton';X.textAlign='center';X.fillText('16:00',0,14);X.restore()}X.restore()}

// ---------- ure ----------
function clockFace(cx,cy,r,mins,sec,o={}){X.save();X.translate(cx,cy);
 X.fillStyle='#f4eee2';cut(1,{b:9,x:10,y:10,col:'rgba(52,44,36,.4)'});X.beginPath();X.arc(0,0,r,0,TAU);X.fill();cut(0);
 X.strokeStyle=INK;X.lineWidth=r*.058;X.beginPath();X.arc(0,0,r-r*.028,0,TAU);X.stroke();
 X.fillStyle=INK;for(let i=0;i<60;i++){X.save();X.rotate(i/60*TAU);if(i%5)X.fillRect(-r*.006,-r*.9,r*.012,r*.05);else if(i%15)X.fillRect(-r*.012,-r*.88,r*.024,r*.08);else X.fillRect(-r*.016,-r*.9,r*.032,r*.12);X.restore()}
 X.font=`${Math.round(r*.26)}px Anton`;X.textAlign='center';X.textBaseline='middle';[['12',0,-r*.62],['3',r*.64,0],['6',0,r*.64],['9',-r*.64,0]].forEach(([s,x,y])=>X.fillText(s,x,y+r*.02));
 const ha=mins/720*TAU,ma=(mins%60)/60*TAU;
 X.save();X.rotate(ha);fillP([[-r*.04,r*.07],[r*.04,r*.07],[r*.025,-r*.48],[0,-r*.53],[-r*.025,-r*.48]],INK,61);X.restore();
 X.save();X.rotate(ma);fillP([[-r*.027,r*.08],[r*.027,r*.08],[r*.016,-r*.76],[0,-r*.81],[-r*.016,-r*.76]],INK,62);X.restore();
 X.save();X.rotate(sec);fillP([[-r*.012,r*.2],[r*.012,r*.2],[r*.007,-r*.78],[-r*.007,-r*.78]],COB,63,true,.3);circ(0,r*.16,r*.035,COB,false);X.restore();
 X.fillStyle=INK;X.beginPath();X.arc(0,0,r*.045,0,TAU);X.fill();X.fillStyle=COB;X.beginPath();X.arc(0,0,r*.018,0,TAU);X.fill();X.restore()}
// stempelur: kasse på væggen med ur foroven og kort-sprække
function timeClock(lt,ins,stampK,dip){X.save();X.translate(0,dip);
 fillP([[420,760],[780,760],[794,780],[794,1470],[780,1490],[420,1490],[406,1470],[406,780]],INK,301);
 X.fillStyle='#2a2826';X.fillRect(430,1110,340,8);X.fillRect(430,1380,340,8);
 X.fillStyle=WP;rp([[500,1290],[700,1290],[700,1306],[500,1306]],302,.3);X.fill();
 X.fillStyle=COBP;rp([[452,1150],[748,1150],[748,1236],[452,1236]],303,.4);X.fill();
 X.fillStyle=WP;X.font='54px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(stampK>0?'16:00':'15:59',600,1196);
 X.fillStyle='#3a3734';[470,730].forEach(x=>{X.beginPath();X.arc(x,1430,10,0,TAU);X.fill()});
 // stempel-hammeren
 const hd=stampK>0?Math.sin(PI*cl(stampK*2.2))*26:0;X.fillStyle='#2e2c29';X.fillRect(560,1240+hd,80,30);
 X.restore()}
function rack(){fillP([[120,880],[340,880],[340,1460],[120,1460]],HTD,311);for(let i=0;i<6;i++){const y=920+i*86;X.fillStyle=INK;X.fillRect(136,y+56,188,10);for(let j=0;j<3;j++){if(i===2&&j===1)continue;X.save();X.translate(170+j*60,y+18);X.scale(.5,.5);X.fillStyle=WP;X.fillRect(-46,-80,92,120);X.fillStyle=COBP;X.fillRect(-46,-80,92,22);X.restore()}}}
function pipes(y,seed){X.fillStyle=HT;rp([[-40,y],[W+40,y],[W+40,y+46],[-40,y+46]],seed,.6);X.fill();X.fillStyle=INK;for(let x=90;x<W;x+=260){X.fillRect(x,y-8,22,62)}X.fillStyle=HTD;rp([[-40,y+70],[W+40,y+70],[W+40,y+96],[-40,y+96]],seed+1,.6);X.fill()}
function wheel(x,y,r,a){X.save();X.translate(x,y);X.rotate(a);X.strokeStyle=INK;X.lineWidth=10;X.beginPath();X.arc(0,0,r,0,TAU);X.stroke();for(let i=0;i<3;i++){X.rotate(TAU/3);X.fillStyle=INK;X.fillRect(-4,0,8,r)}circ(0,0,10,INK,false);X.restore()}

// ================= SCENER (ts = tid på 2'ere, lt = lokal tid) =================
// S0+S1: uret (nærbillede) -> zoom ud til stempeluret, kortet stemples 16:00 på "dag"
function sClock(t,ts,lt){paperBG();const u=Math.max(ts,0);const tD=WT(1,8)-.03,tIn=WT(1,6)+.1;
 const beats=Math.max(0,Math.floor((u-B0)/BEAT+1e-4)),sec=Math.min(36+beats*2,60),secA=sec/60*TAU,mins=u>=tD?240:239;
 const z=eio(lin(u,2.55,3.75)),S=Math.pow(2.25,1-z),ax=lerp(540,600,z),ay=lerp(1160,940,z);
 X.save();X.translate(ax-600*S,ay-940*S);X.scale(S,S);
 pipes(1530,321);wheel(250,1560,46,u*.4);floorP(1640,1820);
 rack();
 const stampK=u>=tD?lin(u,tD,tD+.25):0,dip=u>=tD&&u<tD+.2?[10,-4,3,0,0,0][Math.floor((u-tD)*30)]||0:0;
 timeClock(lt,0,stampK,dip);
 clockFace(600,940+dip,150,mins,secA);
 // steam-fløjte: damp på "dag"
 if(u>=tD)steam(232,770,240*eo(lin(u,tD,tD+.6)),120,u,7);
 X.fillStyle=INK;X.fillRect(222,776,22,110);fillP([[206,770],[258,770],[250,736],[214,736]],INK,331);X.fillRect(200,880,64,14);
 // arbejderen + kortet
 const lift=lin(u,WT(1,3)-.1,WT(1,4)+.1),reach=eio(lin(u,tIn-.35,tIn+.15)),out=u>=tD+.35?eo(lin(u,tD+.35,tD+.75)):0;
 const aL=lerp(.1,1.2,Math.max(lift*.55,reach));
 workerF(930+jit(1,.6),1800,.95,{aL,aR:-.06,seed:5,face:u>=tD+.4});
 let cx,cy,cr,cs=1;if(u<tIn){const sx=930-100*.95,sy=1800-550*.95;cx=sx-Math.sin(aL)*260*.95;cy=sy+Math.cos(aL)*260*.95-60;cr=.4-aL*.3}
 else if(u<tD+.35){const k=eio(lin(u,tIn,tIn+.3));cx=lerp(720,600,Math.min(1,k*1.6));cy=lerp(1170,1262,k);cr=lerp(-.25,0,Math.min(1,k*1.6))}
 else{cx=lerp(600,560,out);cy=lerp(1262,1020,out);cr=lerp(0,-.15,out);cs=lerp(1,1.35,out)}
 if(u>=tIn&&u<tD+.35){X.save();X.beginPath();X.rect(0,0,W,1298+dip);X.clip();card(cx,cy+dip,1,cr,0);X.restore()}else card(cx,cy,cs,cr,u>=tD?1:0);
 X.restore()}
// S2: skabet pakkes: kortet, termoen, madkassen, hjelmen
function thermos(x,y,s,r){X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);fillP([[-36,-120],[36,-120],[40,110],[-40,110]],INK,401);X.fillStyle=COBP;X.fillRect(-38,-40,76,34);X.fillStyle=WP;rp([[-30,-160],[30,-160],[34,-118],[-34,-118]],402,.4);X.fill();X.restore()}
function lunchbox(x,y,s,r){X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);fillP([[-110,-50],[110,-50],[110,70],[-110,70]],WP,411);X.fillStyle=INK;X.fillRect(-114,-62,228,30);X.strokeStyle=INK;X.lineWidth=10;X.beginPath();X.arc(0,-62,36,PI,TAU);X.stroke();X.restore()}
function hardhat(x,y,s,r){X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);X.fillStyle=COBP;cut(1);X.beginPath();X.arc(0,0,90,PI,TAU);X.lineTo(118,0);X.lineTo(118,18);X.lineTo(-118,18);X.lineTo(-118,0);X.closePath();X.fill();cut(0);X.fillStyle=COB2;X.fillRect(-12,-88,24,88);X.restore()}
function sPack(t,ts,lt){paperBG();floorP(1700,1880);groundBar(1700);
 // tre skabe
 [[300,0],[460,1],[620,2]].forEach(([x,i])=>{fillP([[x,800],[x+150,800],[x+150,1560],[x,1560]],i===1?HTD:INK,420+i);if(i!==1){X.fillStyle='#3b3936';for(let k=0;k<5;k++)X.fillRect(x+40,860+k*20,70,8);X.fillStyle=WP;X.fillRect(x+60,960,30,34);X.fillStyle=INK;X.font='26px Anton';X.textAlign='center';X.fillText(String(17+i),x+75,986)}});
 // åben dør (drejet) + hylde + hængende jakke
 X.fillStyle=INK;rp([[610,800],[690,770],[690,1590],[610,1560]],431,.5);X.fill();X.fillStyle=INK;X.fillRect(470,1000,130,12);
 fillP([[495,1030],[575,1030],[588,1200],[482,1200]],COBP,432);
 // bænk
 fillP([[150,1640],[930,1640],[930,1668],[150,1668]],INK,441);X.fillStyle=INK;X.fillRect(190,1668,22,40);X.fillRect(870,1668,22,40);
 // tasken (bag) — bagvæg
 fillP([[320,1420],[760,1420],[790,1640],[290,1640]],'#2a2826',451);
 const L=[[7.9,card,.7],[WT(2,1),thermos,.9],[WT(2,2),lunchbox,.85],[WT(2,3),hardhat,.8]];
 L.forEach(([t1,fn,s],i)=>{const t0=t1-.34,k=lin(ts,t0,t1);if(ts<t0)return;let x,y,r;const tx=[370,660,480,490][i],ty=[1450,1390,1490,1405][i],tr=[-.25,.1,-.04,.08][i];s=[.8,1.15,1.05,.95][i];
  if(i===0){x=lerp(560,tx,k);y=lerp(-200,ty,eo(k));r=lerp(-.6,tr,k)}else{x=lerp(540,tx,k);y=lerp(1120,ty,k)-Math.sin(PI*k)*260;r=lerp(0,tr,k)}
  const sq=ts>=t1&&ts<t1+.2?1-.08*Math.sin(PI*lin(ts,t1,t1+.2)):1;X.save();X.translate(x,y);X.scale(1/sq,sq);X.translate(-x,-y);
  if(fn===card)card(x,y,s,r,1);else fn(x,y,s,r);X.restore()});
 // tasken — forside
 fillP([[290,1540],[790,1540],[812,1640],[268,1640]],INK,452);X.strokeStyle=WP;X.lineWidth=3;X.setLineDash([12,10]);X.beginPath();X.moveTo(296,1560);X.lineTo(786,1560);X.stroke();X.setLineDash([]);
 X.strokeStyle=INK;X.lineWidth=14;X.beginPath();X.moveTo(330,1545);X.quadraticCurveTo(300,1660,380,1690);X.moveTo(750,1545);X.quadraticCurveTo(780,1660,700,1690);X.stroke()}
// S3: farvel ved fabriksporten, kollegerne vinker, solen går ned
function factory(x,y,s,ts,o={}){X.save();X.translate(x,y);X.scale(s,s);
 if(o.steam!==false){steam(290,-800,340,170,ts,3);steam(405,-730,300,150,ts+1.3,5)}
 fillP([[260,-800],[320,-800],[320,-440],[260,-440]],INK,501);fillP([[380,-730],[430,-730],[430,-440],[380,-440]],INK,502);X.fillStyle=WP;X.fillRect(260,-770,60,14);X.fillRect(380,-702,50,12);
 const P=[[-480,0],[-480,-380]];for(let i=0;i<4;i++){const x0=-480+i*150;P.push([x0+120,-520],[x0+120,-380])}P.push([120,-380],[120,-460],[480,-460],[480,0]);fillP(P,INK,503);
 X.fillStyle=WP;for(let i=0;i<4;i++){const x0=-480+i*150;X.beginPath();X.moveTo(x0+120,-512);X.lineTo(x0+120,-392);X.lineTo(x0+106,-392);X.lineTo(x0+106,-498);X.closePath();X.fill()}
 for(let i=0;i<9;i++)X.fillRect(-440+i*100,-300,50,60);for(let i=0;i<3;i++)X.fillRect(170+i*100,-400,50,60);
 X.fillStyle=HTD;X.fillRect(-150,-250,260,250);X.fillStyle=WP;rp([[-160,-330],[120,-330],[120,-268],[-160,-268]],504,.4);X.fill();X.fillStyle=INK;X.font='50px Anton';X.textAlign='center';X.textBaseline='middle';if('letterSpacing' in X)X.letterSpacing='10px';X.fillText('FABRIK',-15,-298);if('letterSpacing' in X)X.letterSpacing='0px';
 X.restore()}
function sGate(t,ts,lt){paperBG();const tF=WT(3,2),tV=WT(3,3),tS=WT(3,4),tI=WT(3,5),tG=WT(3,6);
 const sy=lerp(1090,1180,eio(lin(ts,tI-.2,tG+.4)));X.fillStyle=HTL;cut(1,{b:6});X.beginPath();X.arc(860,sy,190,0,TAU);X.fill();cut(0);
 factory(520,1500,1,ts);floorP(1500,1880);groundBar(1500);
 // kolleger i porten
 [[400,0],[470,1],[560,2]].forEach(([x,i])=>{const t0=[tV,tS,tS+.25][i]-.1,k=lin(ts,t0,t0+.2);if(k<=0)return;const wave=Math.sin((ts-t0)*12+i);X.save();X.beginPath();X.rect(0,0,W,1498);X.clip();
  workerF(x+jit(10+i,.5),1498+(1-bk(k))*260,.3,{col:i===1?INK:HT,head:i===1?INK:HTD,aR:-2.5+wave*.25,aL:.1,seed:520+i*20,back:false});X.restore()});
 // arbejderen går ud mod os og vinker på "farvel"
 const wk=eio(lin(ts,10.54,tF)),ws=lerp(.62,.92,wk),wx=lerp(560,740,wk),wv=ts>=tF-.05?Math.sin((ts-tF)*TAU*2)*.28:0,up=eo(lin(ts,tF-.12,tF+.05));
 workerF(wx+jit(2,.6),lerp(1560,1820,wk),ws,{aR:lerp(-.05,-2.55,up)+wv*up,aL:.08,seed:540,spread:Math.sin(ts*14)*.05*(1-wk)})}
// S4: kortet: fabrikken -> ruten -> huset med hjertet (pop-up-blokke med skygge)
const ROUTE=[[170,1742],[297,1742],[297,1537],[552,1537],[552,1127],[807,1127],[807,922],[935,922]];
const RLEN=(()=>{let L=0;for(let i=1;i<ROUTE.length;i++)L+=Math.hypot(ROUTE[i][0]-ROUTE[i-1][0],ROUTE[i][1]-ROUTE[i-1][1]);return L})();
function routeAt(d){let acc=0;for(let i=1;i<ROUTE.length;i++){const a=ROUTE[i-1],b=ROUTE[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(acc+l>=d){const q=(d-acc)/l;return[lerp(a[0],b[0],q),lerp(a[1],b[1],q)]}acc+=l}return ROUTE[ROUTE.length-1]}
function houseIcon(x,y,s,lit){X.save();X.translate(x,y);X.scale(s,s);fillP([[-70,0],[-70,-90],[0,-150],[70,-90],[70,0]],INK,601);X.fillStyle=lit?COBP:WP;X.fillRect(-22,-60,44,60);X.restore()}
function factIcon(x,y,s){X.save();X.translate(x,y);X.scale(s,s);fillP([[-80,0],[-80,-70],[-40,-110],[-40,-70],[0,-110],[0,-70],[40,-110],[40,-150],[66,-150],[66,0]],INK,611);X.restore()}
function mapContent(ts,lt,full){const tD=WT(4,1),tS=WT(4,2),tH=WT(4,5),tT=WT(4,6);
 for(let c=0;c<4;c++)for(let r=0;r<6;r++){const x=70+c*255,y=740+r*205,k=full?1:pop(lt,.05+(c+r)*.045,.22);if(k<=0)continue;const sd=700+c*10+r,park=(c===1&&r===1)||(c===3&&r===3)||(c===0&&r===2);
  X.save();X.translate(x+100,y+80);X.scale(k,k);fillP([[-100,-80],[100,-80],[100,80],[-100,80]],park?HT:HTL,sd,true,1.2);
  if(park){X.fillStyle=INK;for(let i=0;i<5;i++){X.beginPath();X.arc(-60+i*30,(i%2?-20:24),16,0,TAU);X.fill()}}X.restore()}
 factIcon(170,1716,1);
 const dk=full?1:eio(lin(ts,tS-.05,tH+.35)),d=RLEN*dk;
 if(d>2){X.save();X.strokeStyle=COB;X.lineWidth=18;X.lineCap='round';X.lineJoin='round';X.setLineDash([2,30]);X.lineDashOffset=-ts*60;X.beginPath();X.moveTo(ROUTE[0][0],ROUTE[0][1]);let acc=0;
  for(let i=1;i<ROUTE.length;i++){const a=ROUTE[i-1],b=ROUTE[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(acc+l>=d){const q=(d-acc)/l;X.lineTo(lerp(a[0],b[0],q),lerp(a[1],b[1],q));break}X.lineTo(b[0],b[1]);acc+=l}X.stroke();X.restore()}
 const hk=full?1:pop(ts,tD-.06,.22);if(hk>0){X.save();X.translate(935,900);X.scale(hk,hk);houseIcon(0,0,1.1,full||ts>=tH);X.restore()}
 const pk=full?1:pop(ts,tT-.05,.24);if(pk>0){const bob=Math.sin(ts*6)*6;X.save();X.translate(935,650+bob);X.scale(pk,pk);heart(0,0,130);X.restore()}
 if(full||ts>=tT){const q=full?1:eio(lin(ts,tT,18.4)),p=routeAt(RLEN*q);X.save();X.translate(p[0],p[1]);X.scale(.17,.17);workerF(0,0,1,{seed:630+(STEP%2)});X.restore()}}
function sMap(t,ts,lt){paperBG();mapContent(ts,lt,false)}
// S5: telefonen (kortet var på skærmen) -> sms'er: "dagen er slut" / "på vej"
function bubble(x,y,w,h,col,txtCol,txt,right,k){if(k<=0)return;X.save();X.translate(x+(right?w:0),y+h);X.scale(k,k);X.translate(-(x+(right?w:0)),-(y+h));
 X.fillStyle=col;cut(1,{b:3,x:4,y:4});rrect(x,y,w,h,34);X.fill();X.beginPath();if(right){X.moveTo(x+w-30,y+h-10);X.lineTo(x+w+18,y+h+10);X.lineTo(x+w-6,y+h-34)}else{X.moveTo(x+30,y+h-10);X.lineTo(x-18,y+h+10);X.lineTo(x+6,y+h-34)}X.fill();cut(0);
 X.fillStyle=txtCol;X.font='50px Anton';X.textAlign='center';X.textBaseline='middle';const hs=(txt.match(/#/g)||[]).length,tx=txt.replace(/#/g,'').trim();
 const tw=tx?X.measureText(tx).width:0,tot=tw+hs*52+(tx&&hs?16:0);let px=x+w/2-tot/2;if(tx){X.textAlign='left';X.fillText(tx,px,y+h/2+3);px+=tw+16}
 for(let i=0;i<hs;i++){heart(px+24,y+h/2+2,46,right?WP:COBP,false);px+=52}X.restore()}
function sPhone(t,ts,lt){paperBG();const tS1=WT(5,7),tV=WT(5,12),tSk=WT(5,0);
 // solnedgang bag telefonen
 const sy=lerp(820,980,eio(lin(ts,WT(5,5),tS1+.3)));X.fillStyle=HTL;cut(1,{b:6});X.beginPath();X.arc(860,sy,170,0,TAU);X.fill();cut(0);
 X.save();X.strokeStyle=HTL;X.lineWidth=14;for(let i=0;i<9;i++){const a=-PI*.9+i*PI*.11+ts*.08;X.beginPath();X.moveTo(860+Math.cos(a)*200,sy+Math.sin(a)*200);X.lineTo(860+Math.cos(a)*270,sy+Math.sin(a)*270);X.stroke()}X.restore();
 const z=eio(lin(ts,18.54,19.2)),S=lerp(1080/500,1,z),ax=lerp(540,540,z),ay=lerp(960,1344.5,z);
 X.save();X.translate(ax-540*S,ay-1344.5*S);X.scale(S,S);
 // hånd bagved
 fillP([[200,1700],[300,1600],[330,1980],[180,1980]],INK,801);
 cut(1,{b:10,x:12,y:12});X.fillStyle=INK;rrect(262,780,556,1230,70);X.fill();cut(0);
 X.save();rrect(290,840,500,1150,30);X.clip();X.fillStyle=WP;X.fillRect(290,840,500,1150);
 X.save();X.translate(290,900);X.scale(500/1080,500/1080);X.drawImage(PAPER,0,0,W,H);mapContent(ts,lt,true);X.restore();
 const ck=lin(ts,19.15,19.6);if(ck>0){X.fillStyle=`rgba(247,242,232,${.86*ck})`;X.fillRect(290,840,500,1150)}
 if(ck>0){X.globalAlpha=ck;X.fillStyle=INK;X.fillRect(290,840,500,70);heart(340,876,46,COBP,false);X.fillStyle=WP;X.font='34px Anton';X.textAlign='left';X.textBaseline='middle';X.fillText('BABY',380,878);X.globalAlpha=1}
 // indtastningsfelt + bobler
 if(ck>0){X.fillStyle=HTL;rrect(310,1820,380,80,40);X.fill();X.fillStyle=COBP;X.beginPath();X.arc(735,1860,40,0,TAU);X.fill();X.fillStyle=WP;X.beginPath();X.moveTo(720,1840);X.lineTo(758,1860);X.lineTo(720,1880);X.closePath();X.fill();
  const typing=(a,b,txt)=>{if(ts<a||ts>=b)return;const n=Math.floor(txt.length*lin(ts,a,b-.15));X.fillStyle=INK;X.font='40px Anton';X.textAlign='left';X.fillText(txt.slice(0,n)+(STEP%2?'|':''),335,1863)};
  typing(19.35,WT(5,5),'dagen er slut');typing(WT(5,8),tV,'og jeg er på vej');
  const b1=pop(ts,WT(5,5),.22),b2=pop(ts,WT(5,8)-.1,.22),b3=pop(ts,tV,.22);
  const shift=b3>0?-150*eo(lin(ts,tV,tV+.2)):0;X.save();X.translate(0,shift);
  bubble(400,1250,360,110,COBP,WP,'DAGEN ER SLUT',true,b1);
  if(b2>0)bubble(320,1420,200,104,HTL,INK,'##',false,b2);
  X.restore();bubble(450,1580,310,110,COBP,WP,'PÅ VEJ #',true,b3)}
 X.restore();
 X.fillStyle='#2a2826';X.fillRect(490,808,100,12);
 // tommelfinger foran
 fillP([[812,1560],[870,1500],[900,1530],[846,1700],[812,1760]],INK,802);
 X.restore()}
// S6: supersonisk flyvning med lydmur-kegle
function cloud(x,y,s,sd){const r=R(sd);X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=HTL;cut(1,{b:5,x:5,y:6});X.beginPath();for(let i=0;i<5;i++){const cx=-140+i*70+r()*20,cy=-r()*50,rr=50+r()*40;X.moveTo(cx+rr,cy);X.arc(cx,cy,rr,0,TAU)}X.rect(-190,-10,380,40);X.fill();cut(0);X.restore()}
function skyline(off,y,sd,col){const r=R(sd);X.fillStyle=col;X.beginPath();X.moveTo(-60,H+40);let x=-60-off;while(x<W+60){const w=60+r()*90,h=80+r()*200;if(x+w>-80){X.lineTo(Math.max(x,-60),y-h);X.lineTo(x+w,y-h);X.lineTo(x+w,y-h*.4);X.lineTo(x+w+6,y-h*.4)}x+=w+6}X.lineTo(W+60,y-60);X.lineTo(W+60,H+40);X.closePath();X.fill()}
function sFly(t,ts,lt){paperBG();const tF=WT(6,2),tI=WT(6,7),tD=WT(6,8);const sp=ts>=tF?2.2:1;
 const off=lt*700+Math.max(0,ts-tF)*1100;
 for(let i=0;i<7;i++){const r=R(900+i),d=.35+r()*.9,x=((r()*1600-off*d*.8)%1600+1600)%1600-260,y=780+r()*700;cloud(x,y,.45+d*.5,910+i)}
 skyline(off*.25,1760,930,HTD);skyline(off*.5,1860,940,INK);
 // huset med hjerte i horisonten ved "imod dig"
 const hk=pop(ts,tI-.1,.3);if(hk>0){const hx=lerp(1200,860,eo(lin(ts,tI-.1,tD+.4)));X.save();X.translate(hx,1700);X.scale(hk,hk);houseIcon(0,0,.9,true);heart(0,-230,90);X.restore()}
 const fx=520+Math.sin(ts*3)*18,fy=1180+Math.sin(ts*4.4)*26;
 // fartstriber
 X.save();X.strokeStyle=INK;X.lineCap='round';const r=R(STEP*17+3);for(let i=0;i<10*sp;i++){const y=fy-200+r()*360,l=120+r()*300*sp,x=fx-140-r()*620;X.lineWidth=2+r()*4;X.globalAlpha=.25+r()*.5;X.beginPath();X.moveTo(x,y);X.lineTo(x-l,y);X.stroke()}X.restore();
 // lydmur: kegle + ringe
 if(ts>=tF){const k=eo(lin(ts,tF,tF+.35));X.save();X.translate(fx+330,fy);X.globalAlpha=.62;X.fillStyle=WP;X.strokeStyle=INK;X.lineWidth=4;cut(1,{b:12,x:0,y:10,col:'rgba(60,52,44,.35)'});X.beginPath();X.moveTo(0,-30);X.bezierCurveTo(-60,-200*k,-380*k,-260*k,-560*k,-250*k);X.lineTo(-560*k,250*k);X.bezierCurveTo(-380*k,260*k,-60,200*k,0,30);X.closePath();X.fill();cut(0);X.stroke();
  X.globalAlpha=.5;X.fillStyle=HTL;X.beginPath();X.moveTo(-40,-24);X.bezierCurveTo(-120,-150*k,-380*k,-200*k,-520*k,-190*k);X.lineTo(-520*k,-120*k);X.bezierCurveTo(-360*k,-120*k,-140,-80*k,-40,0);X.closePath();X.fill();X.restore();
  for(let j=0;j<3;j++){const t0=tF+j*.25,q=lin(ts,t0,t0+.7);if(q<=0||q>=1)continue;X.save();X.strokeStyle=INK;X.globalAlpha=(1-q)*.8;X.lineWidth=10*(1-q)+2;X.beginPath();X.ellipse(fx+300-q*200,fy,60+q*520,40+q*360,0,0,TAU);X.stroke();X.restore()}}
 workerS(fx-290,fy,.88,0,{rot:PI/2,walk:0,arm:PI*.98,seed:960});
 // hånden foran som en knyttet næve (allerede i arm), en lille kappe-flagren af dragtens skød
}
// S7a: gennem byen (pop-up 3D-gade), fabrikken først
const BLD=(()=>{const r=R(1001),A=[];let z=2.2;for(let i=0;i<26;i++){const side=i%2?1:-1;A.push({side,z:z+r()*.4,d:1.2+r()*1.2,w:200+r()*160,h:260+r()*430,k:r(),f:i===0});if(i%2)z+=1.6}return A})();
function sCity(t,ts,lt){paperBG();const tB=WT(7,4);const camz=lt*2.6,VX=540,VY=900,F=760,HC=300;
 // himmel-sol og vej
 X.fillStyle=HTL;cut(1,{b:6});X.beginPath();X.arc(540,820,140,0,TAU);X.fill();cut(0);
 const P=(x,y,z)=>[VX+x*F/(z*100),VY+(HC-y)*F/(z*100)];
 X.fillStyle='#e7dfcf';X.beginPath();const a=P(-260,0,.5),b=P(260,0,.5);X.moveTo(VX-2,VY);X.lineTo(VX+2,VY);X.lineTo(b[0],b[1]);X.lineTo(a[0],a[1]);X.closePath();X.fill();
 X.strokeStyle=INK;X.lineWidth=3;X.beginPath();X.moveTo(VX,VY);X.lineTo(a[0],a[1]);X.moveTo(VX,VY);X.lineTo(b[0],b[1]);X.stroke();
 X.fillStyle=COBP;for(let i=0;i<30;i++){const z0=((i*1.2-camz)%36+36)%36+.6,z1=z0+.5;if(z0<.6)continue;const p0=P(-10,0,z0),p1=P(10,0,z0),p2=P(10,0,z1),p3=P(-10,0,z1);X.beginPath();X.moveTo(p0[0],p0[1]);X.lineTo(p1[0],p1[1]);X.lineTo(p2[0],p2[1]);X.lineTo(p3[0],p3[1]);X.closePath();X.fill()}
 // huset for enden af gaden
 const hz=Math.max(2.5,24-camz*.6),hp=P(0,0,hz),hs=21.7/hz;X.save();X.translate(hp[0],hp[1]);X.scale(hs,hs);houseIcon(0,0,1,true);heart(0,-210,80);X.restore();
 // bygninger bagfra og frem
 const L=BLD.map(b=>({...b,zr:b.z-camz})).filter(b=>b.zr>.35&&b.zr<26).sort((p,q)=>q.zr-p.zr);
 for(const b of L){const pk=b.f?1:b.zr<14?bk(lin(ts,28.04+(b.z-2)*.06+(b.k*.12),28.04+(b.z-2)*.06+(b.k*.12)+.24)):0;const bb=ts>=tB?1+.2*Math.exp(-(ts-tB)*6)*Math.sin((ts-tB+b.k*.1)*18):1;const h=b.h*pk*bb;if(h<4)continue;
  const xi=b.side*260,xo=b.side*(260+b.w),z0=b.zr,z1=b.zr+b.d;
  const f0=P(xi,0,z0),f1=P(xo,0,z0),f2=P(xo,h,z0),f3=P(xi,h,z0),s0=P(xi,0,z1),s3=P(xi,h,z1);
  // side mod gaden
  X.fillStyle=HTD;X.beginPath();X.moveTo(f0[0],f0[1]);X.lineTo(s0[0],s0[1]);X.lineTo(s3[0],s3[1]);X.lineTo(f3[0],f3[1]);X.closePath();X.fill();
  // facade mod os
  X.fillStyle=INK;cut(1,{b:5,x:b.side*-6,y:4});X.beginPath();X.moveTo(f0[0],f0[1]);X.lineTo(f1[0],f1[1]);X.lineTo(f2[0],f2[1]);X.lineTo(f3[0],f3[1]);X.closePath();X.fill();cut(0);
  if(b.f){const sw=(f1[0]-f0[0]);X.fillStyle=INK;for(let i=0;i<3;i++){const x0=f0[0]+sw*(i/3);X.beginPath();X.moveTo(x0,f3[1]);X.lineTo(x0+sw/3*.8,f3[1]-(f0[1]-f3[1])*.25);X.lineTo(x0+sw/3*.8,f3[1]);X.closePath();X.fill()}}
  const fw=f1[0]-f0[0],fh=f0[1]-f3[1];X.fillStyle=WP;const nc=3,nr=Math.max(2,Math.floor(h/110));for(let c=0;c<nc;c++)for(let r=0;r<nr;r++){if(R(b.k*999+c*7+r)()<.3)continue;const wx=f0[0]+fw*(.14+c*.28),wy=f3[1]+fh*(.1+r*(.8/nr));X.fillRect(Math.min(wx,wx+fw*.16),wy,Math.abs(fw*.16),fh*.5/nr)}}
 // arbejderen flyver foran os (bagfra), armene frem
 const fy=1560+Math.sin(ts*5)*20;X.save();X.translate(540+Math.sin(ts*2.2)*40,fy);X.scale(.5,.5);workerF(0,0,1,{aL:2.75,aR:-2.75,back:true,seed:1100,spread:.08});X.restore()}
// S7b: smilet på mig (stor buste, smilet tegnes, blå smil-ringe på hvert "ig")
const IGS=[WT(7,8),32.42,33.58,34.42];
function sSmile(t,ts,lt){paperBG();const tS=WT(7,6);
 X.save();X.translate(540,1080);X.rotate(ts*.05);for(let i=0;i<16;i++){X.rotate(TAU/16);X.fillStyle=i%2?HTL:'rgba(0,0,0,0)';if(i%2){X.beginPath();X.moveTo(0,0);X.lineTo(-170,-1500);X.lineTo(170,-1500);X.closePath();X.fill()}}X.restore();
 let bnc=1;for(const g of IGS){if(ts>=g&&ts<g+.25)bnc=1+.05*Math.sin(PI*lin(ts,g,g+.25))}
 for(const g of IGS){const q=lin(ts,g,g+.9);if(ts<g||q>=1)continue;X.save();X.strokeStyle=COB;X.globalAlpha=1-q;X.lineWidth=26*(1-q)+4;X.lineCap='round';X.beginPath();X.arc(540,1080,250+q*480,0,TAU);X.stroke();X.restore()}
 X.save();X.translate(540,1960);X.scale(1/bnc,bnc);X.translate(-540,-1960);
 fillP([[150,1960],[190,1500],[300,1400],[440,1360],[640,1360],[780,1400],[890,1500],[930,1960]],COBP,1201);
 X.fillStyle=WP;rp([[440,1362],[640,1362],[540,1500]],1202,.5);X.fill();X.strokeStyle=COB2;X.lineWidth=6;X.beginPath();X.moveTo(540,1500);X.lineTo(540,1960);X.moveTo(640,1600);X.lineTo(760,1600);X.lineTo(760,1700);X.lineTo(640,1700);X.closePath();X.stroke();
 fillP([[480,1250],[600,1250],[608,1380],[472,1380]],INK,1203,false);
 X.fillStyle=INK;cut(1,{b:8,x:10,y:8});X.beginPath();X.ellipse(540,1080,200,226,0,0,TAU);X.fill();cut(0);
 const sk=eo(lin(ts,tS-.05,tS+.35));if(sk>0){X.strokeStyle=WP;X.lineCap='round';X.lineWidth=24;X.beginPath();X.arc(540,1110,100,(.5-.36*sk)*PI,(.5+.36*sk)*PI);X.stroke();
  X.lineWidth=16;X.globalAlpha=sk;[[468,1030],[612,1030]].forEach(([x,y])=>{X.beginPath();X.arc(x,y+14,26,1.15*PI,1.85*PI);X.stroke()});X.globalAlpha=1}
 X.restore();
 // små hjerter stiger op
 for(let i=0;i<10;i++){const r=R(1300+i),t0=IGS[0]+r()*3.2,q=lin(ts,t0,t0+1.4);if(ts<t0||q>=1)continue;const x=200+r()*680,y=1500-q*900;X.save();X.globalAlpha=1-q*q;heart(x+Math.sin(q*9+i)*30,y,50+r()*40);X.restore()}}
// S8: indkøbslisten + kurven: mælk, brød, blomster
function milk(x,y,s,r){X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);fillP([[-55,-100],[55,-100],[55,110],[-55,110]],WP,1401);X.fillStyle=COBP;X.fillRect(-55,-10,110,60);fillP([[-55,-100],[0,-160],[55,-100]],WP,1402);X.fillStyle=INK;X.fillRect(-10,-176,20,20);X.font='34px Anton';X.textAlign='center';X.fillStyle=WP;X.fillText('MÆLK',0,32);X.restore()}
function bread(x,y,s,r){X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);X.fillStyle=INK;cut(1);X.beginPath();X.ellipse(0,0,140,62,0,0,TAU);X.fill();cut(0);X.strokeStyle=WP;X.lineWidth=7;X.lineCap='round';for(let i=-2;i<=2;i++){X.beginPath();X.moveTo(i*44-14,-30);X.lineTo(i*44+14,24);X.stroke()}X.restore()}
function flowers(x,y,s,r){X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);X.strokeStyle=INK;X.lineWidth=8;[[-40,-200],[0,-230],[40,-195],[-70,-150],[70,-150]].forEach(([fx,fy],i)=>{X.beginPath();X.moveTo(0,40);X.quadraticCurveTo(fx*.3,fy*.5,fx,fy);X.stroke();X.fillStyle=i%2?COBP:COB2;for(let k=0;k<5;k++){const a=k/5*TAU;X.beginPath();X.arc(fx+Math.cos(a)*22,fy+Math.sin(a)*22,18,0,TAU);X.fill()}X.fillStyle=WP;X.beginPath();X.arc(fx,fy,12,0,TAU);X.fill()});
 fillP([[-80,-80],[80,-80],[30,120],[-30,120]],WP,1411);X.restore()}
function sShop(t,ts,lt){paperBG();const tU=WT(8,0),tM=WT(8,2),TK=[WT(8,6),WT(8,7),WT(8,9)];floorP(1780,1900);groundBar(1780);
 // sedlen med listen
 const nk=pop(ts,tU-.12,.26);if(nk>0){X.save();X.translate(770,1060);X.rotate(-.06+(1-nk)*.3);X.scale(nk,nk);fillP([[-210,-280],[210,-280],[210,280],[-210,280]],WP,1421,true,.5);circ(0,-262,20,COBP);
  X.strokeStyle='rgba(20,19,18,.18)';X.lineWidth=3;for(let i=0;i<8;i++){X.beginPath();X.moveTo(-180,-170+i*62);X.lineTo(180,-170+i*62);X.stroke()}
  const qk=pop(ts,tM,.2);if(qk>0){X.save();X.translate(150,-180);X.scale(qk,qk);X.fillStyle=COB;X.font='italic 700 150px Play7';X.textAlign='center';X.fillText('?',0,40);X.restore()}
  ['MÆLK','BRØD','BLOMSTER'].forEach((w,i)=>{const y=-70+i*120;X.strokeStyle=INK;X.lineWidth=6;X.strokeRect(-170,y-36,56,56);X.fillStyle=INK;X.font='64px Anton';X.textAlign='left';X.textBaseline='middle';X.fillText(w,-90,y-6);
   const ck=lin(ts,TK[i],TK[i]+.14);if(ck>0){X.strokeStyle=COB;X.lineWidth=14;X.lineCap='round';X.beginPath();X.moveTo(-164,y-10);X.lineTo(-146,y+10);X.lineTo(lerp(-146,-108,ck),lerp(y+10,y-58,ck));X.stroke()}});X.restore()}
 // kurven (bag) + varer + kurven (for)
 X.strokeStyle=INK;X.lineWidth=16;X.beginPath();X.moveTo(150,1500);X.quadraticCurveTo(380,1180,610,1500);X.stroke();
 fillP([[110,1500],[650,1500],[620,1780],[140,1780]],'#2a2826',1431);
 [[milk,240,1520,-.12,.9],[bread,420,1530,.15,.8],[flowers,520,1480,.25,.8]].forEach(([fn,x,y,r,s],i)=>{const t1=TK[i],t0=t1-.3;if(ts<t0)return;const k=lin(ts,t0,t1);fn(x,lerp(-300,y,eo(k)),s,lerp(r*3,r,k))});
 X.save();X.fillStyle=INK;cut(1);rp([[100,1560],[660,1560],[625,1784],[135,1784]],1432,.6);X.fill();cut(0);X.strokeStyle='#efe8da';X.globalAlpha=.55;X.lineWidth=5;for(let i=1;i<8;i++){X.beginPath();X.moveTo(100+i*70,1574);X.lineTo(110+i*66,1772);X.stroke()}for(let j=0;j<3;j++){X.beginPath();X.moveTo(120,1620+j*55);X.lineTo(640,1620+j*55);X.stroke()}X.restore()}
// S9: dyrt eller tungt: prisskiltet, den tunge gave, løftet, hjertet
function sHeavy(t,ts,lt){paperBG();floorP(1800,1900);groundBar(1800);const tM=WT(9,2),tDy=WT(9,6),tT=WT(9,8),tBa=WT(9,9),tG=WT(9,11);
 // prisskilt i snor fra toppen
 if(ts>=tDy-.1){const k=eo(lin(ts,tDy-.1,tDy+.1)),sw=Math.sin((ts-tDy)*7)*.22*Math.exp(-(ts-tDy)*1.2);X.save();X.translate(860,-40);X.rotate(sw);X.strokeStyle=INK;X.lineWidth=4;X.beginPath();X.moveTo(0,0);X.lineTo(0,lerp(-200,880,k));X.stroke();X.translate(0,lerp(-200,880,k));X.rotate(-.1);
  fillP([[-30,0],[30,0],[110,60],[110,240],[-110,240],[-110,60]],WP,1501);circ(0,40,12,'#efe8da',false);X.fillStyle=INK;X.font='86px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('999,-',0,150);X.restore()}
 // arbejderen: trækker på skuldrene, løfter
 const lift=eio(lin(ts,tBa-.1,tG)),shrug=ts>=tM&&ts<tT?Math.sin(PI*lin(ts,tM,tM+.6)):0;
 const aUp=lerp(0,1,lift);
 workerF(540+jit(3,.5),1800,.82,{aL:lerp(.1+shrug*.9,2.75,aUp),aR:lerp(-.1-shrug*.9,-2.75,aUp),seed:1510,spread:lift*.12,face:ts>=tG});
 // den tunge gave
 if(ts>=tT-.2){const k=lin(ts,tT-.2,tT),y0=lerp(-500,1800,k*k),y=ts<tT?y0:lerp(1800,1170,lift),sq=ts>=tT&&ts<tT+.2?1-.1*Math.sin(PI*lin(ts,tT,tT+.2)):1;X.save();X.translate(540,y);X.scale(.85/sq,.85*sq);
  fillP([[-230,-380],[230,-380],[230,0],[-230,0]],INK,1521);X.fillStyle=COBP;X.fillRect(-28,-380,56,380);X.fillRect(-230,-218,460,56);
  X.fillStyle=COBP;cut(1);X.beginPath();X.ellipse(-60,-410,70,36,-.4,0,TAU);X.ellipse(60,-410,70,36,.4,0,TAU);X.fill();cut(0);circ(0,-400,24,COB2,false);
  X.fillStyle=WP;X.font='74px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('100 KG',-118,-90);X.restore();
  if(ts>=tG){const hk=pop(ts,tG-.04,.25);X.save();X.translate(540,y-170);X.scale(hk,hk);heart(0,0,200);X.restore()}}}
// S10: hjem: gaden, huset, firkløveret, døren åbner, hun venter, tre hjerter
function clover(x,y,s){X.save();X.translate(x,y);X.scale(s,s);for(let i=0;i<4;i++){X.save();X.rotate(i*PI/2+PI/4);heart(0,-52,96,COBP,i===0);X.restore()}X.strokeStyle=COB2;X.lineWidth=10;X.lineCap='round';X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(20,60,60,100);X.stroke();X.restore()}
function sHome(t,ts,lt){paperBG();const tHe=WT(10,5),tV=WT(10,8),MG=[WT(10,10),WT(10,11),WT(10,12)];
 X.save();X.translate(170,1620);X.scale(.3,.3);factory(0,0,1,ts);X.restore();
 floorP(1620,1880);groundBar(1620);
 // huset
 fillP([[560,1620],[560,1140],[785,900],[1010,1140],[1010,1620]],INK,1601);fillP([[900,1010],[950,1010],[950,880],[900,880]],INK,1602);
 X.fillStyle=WP;[[600,1220],[880,1220],[600,1420],[880,1420]].forEach(([x,y],i)=>{if(i>=2)return;X.fillRect(x,y,90,110)});
 // døren + lys
 const dk=eio(lin(ts,tV-.12,tV+.25));X.fillStyle=WP;X.fillRect(720,1300,130,320);
 if(dk>0){X.save();X.globalAlpha=.85*dk;X.fillStyle='#fbf6ec';X.beginPath();X.moveTo(720,1620);X.lineTo(850,1620);X.lineTo(960,1760);X.lineTo(600,1760);X.closePath();X.fill();X.restore();
  woman(790+jit(7,.4),1618,.42,{aR:-.3-.5*dk,aL:.2,seed:1650})}
 X.fillStyle=COBP;cut(1);X.beginPath();X.moveTo(720,1300);X.lineTo(lerp(850,744,dk),lerp(1300,1280,dk));X.lineTo(lerp(850,744,dk),lerp(1620,1640,dk));X.lineTo(720,1620);X.closePath();X.fill();cut(0);
 if(dk<.5){circ(830,1470,8,WP,false)}
 // firkløver
 const ck=pop(ts,tHe-.05,.25);if(ck>0){X.save();X.translate(400,1010);X.rotate(Math.sin(ts*3)*.1);X.scale(ck*.8,ck*.8);clover(0,0,1);X.restore()}
 // tre hjerter over taget
 MG.forEach((g,i)=>{const k=pop(ts,g-.04,.22);if(k<=0)return;const pul=1+.06*Math.exp(-((ts-B0)%BEAT)*8);X.save();X.translate(650+i*135,740-(i===1?40:0));X.scale(k*pul,k*pul);heart(0,0,120);X.restore()});
 // arbejderen bærer gaven hjem
 const wk=lin(ts,44.04,tV-.15),wx=lerp(110,620,wk),walking=wk<1,ph=walking?ts*9:0;
 workerS(wx+jit(9,.4),1620,.5,ph,{seed:1660,arm:walking?-1.25:-1.25,hold:()=>{}});
 X.save();X.translate(wx+70,1620-330*.5*1.02);X.scale(.42,.42);fillP([[-150,-200],[150,-200],[150,40],[-150,40]],INK,1671);X.fillStyle=COBP;X.fillRect(-20,-200,40,240);X.fillRect(-150,-100,300,36);X.restore()}
// S11: medarbejderkortet (titel) i snor + outro
function badge(x,y,rot,s){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 X.fillStyle='#bdb8ad';X.fillRect(-44,-30,88,44);X.fillStyle=INK;X.fillRect(-26,-58,52,40);
 cut(1,{b:16,x:14,y:18,col:'rgba(52,44,36,.45)'});X.fillStyle=WP;rrect(-250,0,500,720,28);X.fill();cut(0);
 X.save();rrect(-250,0,500,720,28);X.clip();X.fillStyle=COBP;X.fillRect(-250,0,500,96);X.fillStyle=WP;rrect(-50,18,100,18,9);X.fill();
 X.fillStyle=WP;X.font='40px Anton';X.textAlign='center';X.textBaseline='middle';if('letterSpacing' in X)X.letterSpacing='12px';X.fillText('FABRIKKEN',6,66);if('letterSpacing' in X)X.letterSpacing='0px';
 if(PHOTO){X.drawImage(PHOTO,-150,126,300,400);X.save();X.globalCompositeOperation='multiply';X.globalAlpha=.18;X.fillStyle=HTL;X.fillRect(-150,126,300,400);X.restore()}
 X.strokeStyle=INK;X.lineWidth=5;X.strokeRect(-150,126,300,400);
 X.fillStyle=INK;X.font='58px Anton';X.fillText('ANDREAS ODBJERG',0,584);X.fillStyle=COB;X.font='italic 700 44px Play7';X.fillText('Hjem fra fabrikken',0,640);
 X.fillStyle=INK;const r=R(77);let bx=-130;while(bx<130){const w=2+Math.floor(r()*4)*2;X.fillRect(bx,672,w,30);bx+=w+2+Math.floor(r()*3)*2}
 X.restore();X.restore()}
function sBadge(t,ts,lt){paperBG();
 X.save();X.translate(540,980);X.rotate(ts*.04);for(let i=0;i<20;i++){X.rotate(TAU/20);if(i%2){X.fillStyle=HTL;X.beginPath();X.moveTo(0,0);X.lineTo(-150,-1500);X.lineTo(150,-1500);X.closePath();X.fill()}}X.restore();
 const xo=t>=OUTX?eio(lin(t,OUTX,OUTX+.3)):0,k=eo(lin(ts,50.54,50.84)),sw=ts>=50.84?.22*Math.exp(-(ts-50.84)*2.2)*Math.sin((ts-50.84)*6.5):0;
 const cy=lerp(-760,0,k)-xo*1400;const BX=700;
 X.save();X.translate(0,cy);X.translate(BX+375,-300);X.rotate(sw);X.translate(-BX-375,300);X.strokeStyle=COBP;X.lineWidth=34;X.lineCap='butt';cut(1,{b:6,x:6,y:6});X.beginPath();X.moveTo(BX+300,-300);X.lineTo(BX,440);X.moveTo(BX+450,-300);X.lineTo(BX,440);X.stroke();cut(0);
 X.strokeStyle=COB2;X.lineWidth=4;X.beginPath();X.moveTo(BX+300,-300);X.lineTo(BX,440);X.moveTo(BX+450,-300);X.lineTo(BX,440);X.stroke();
 badge(BX,470,0,.9);X.restore()}
// åbningsbilledet til loop-wipen
const opening=(t,ts)=>sClock(t,ts,ts);

const SCN=[[0,sClock],[7.54,sPack],[10.54,sGate],[14.54,sMap],[18.54,sPhone],[24.04,sFly],[28.04,sCity],[30.54,sSmile],[35.54,sShop],[40.04,sHeavy],[44.04,sHome],[50.54,sBadge]];
const PUSHI=[1,2,5,6,7,8,9,10,11];
function sceneIdx(t){let i=0;while(i<SCN.length-1&&t>=SCN[i+1][0])i++;return i}

// ================= tekst (piktogram: Anton + kursiv Playfair, nøgleord slammes, gamle linjer grå/blur/op) =================
const TX=96;
// rækker: [y, [[ordindeks, stil, størrelse], ...]]  stil: A=Anton, I=kursiv, K=nøgleord (slam), c=koboltblå
const BSPEC=[
 [0,[[300,[[0,'A',130],[1,'Kc',130]]],[440,[[2,'I',120]]]]],
 [1,[[300,[[0,'A',100],[1,'A',100],[2,'A',100]]],[420,[[3,'I',100],[4,'I',100],[5,'I',100]]],[650,[[6,'K',250],[7,'I',120],[8,'I',120]]]]],
 [2,[[300,[[0,'A',120],[1,'A',120]]],[560,[[2,'I',130],[3,'Kc',240]]]]],
 [3,[[290,[[0,'I',100],[1,'A',100]]],[480,[[2,'K',190]]],[600,[[3,'I',100],[4,'I',100],[5,'A',100]]],[710,[[6,'I',100]]]]],
 [4,[[300,[[0,'A',120],[1,'Ic',140]]],[420,[[2,'I',100],[3,'I',100],[4,'I',100]]],[660,[[5,'Kc',250],[6,'I',120]]]]],
 [5,[[300,[[0,'A',120],[1,'I',110],[2,'I',110]]],[430,[[3,'I',110],[4,'I',110]]]],0,4],
 [5,[[300,[[5,'A',110],[6,'I',100],[7,'A',110]]],[420,[[8,'I',100],[9,'I',100],[10,'I',100]]],[700,[[11,'Kc',230],[12,'Kc',230]]]],5,12],
 [6,[[290,[[0,'I',110]]],[480,[[1,'K',165]]],[600,[[2,'I',120]]]],0,2],
 [6,[[300,[[3,'I',100],[4,'A',120],[5,'I',100]]],[440,[[6,'A',120],[7,'A',120],[8,'Ic',140]]]],3,8],
 [7,[[300,[[0,'A',120],[1,'A',120]]],[480,[[2,'K',170]]],[600,[[3,'I',110],[4,'A',120]]]],0,4],
 [7,[[300,[[5,'I',110],[6,'A',120],[7,'I',110]]],[560,[[8,'Kc',150]]]],5,8],
 [8,[[300,[[0,'I',110],[1,'I',110]]],[420,[[2,'A',120],[3,'A',120]]],[620,[[4,'Kc',210]]]],0,4],
 [8,[[300,[[5,'I',110],[6,'A',120],[7,'I',110]]],[560,[[8,'K',240],[9,'Kc',240]]]],5,9],
 [9,[[300,[[0,'A',110],[1,'A',110],[2,'A',110]]],[420,[[3,'I',100],[4,'I',100],[5,'I',100]]]],0,5],
 [9,[[330,[[6,'K',190],[7,'I',110]]],[520,[[8,'K',190]]],[650,[[9,'I',110],[10,'I',110],[11,'Ac',130]]]],6,11],
 [10,[[300,[[0,'A',100],[1,'A',100],[2,'A',100]]],[420,[[3,'I',110],[4,'I',110]]],[650,[[5,'Kc',230]]]],0,5],
 [10,[[300,[[6,'I',110],[7,'I',110],[8,'A',120],[9,'I',110]]],[540,[[10,'K',160],[11,'K',160],[12,'Kc',160]]]],6,12],
 [11,[[290,[[0,'A',100],[1,'I',90],[2,'Ac',112]]]]]];
const fnt=it=>it.f==='I'?`italic ${it.s}px Play`:`${it.s}px Anton`;
let BLOCKS=[];
function layout(){X=M;BLOCKS=BSPEC.map(([li,rows])=>{const L=LY[li];if(!L)return null;const rws=rows.map(([y,its])=>{let items=its.map(([wi,st,s])=>{const w=L.w[wi];if(!w)return null;let txt=w[0];const it={t:w[1],s,f:st.includes('I')?'I':'A',key:st.includes('K'),col:st.includes('c')?COB:null};
   it.w=it.f==='I'?txt.toLowerCase():txt.toUpperCase();if(it.w==='MIG-IG-IG-IG')it.parts=[['MIG',IGS[0]],['-IG',IGS[1]],['-IG',IGS[2]],['-IG',IGS[3]]];return it}).filter(Boolean);
  // krymp rækken hvis den er for bred
  const meas=()=>items.reduce((a,it,i)=>{X.font=fnt(it);return a+X.measureText(it.w).width+(i?it.s*.24:0)},0);let wd=meas();if(wd>W-TX-56){const k=(W-TX-56)/wd;items.forEach(it=>it.s=Math.floor(it.s*k))}
  return{y,items}});const t0=Math.min(...rws.flatMap(r=>r.items.map(i=>i.t)));return{t0:t0-.06,rows:rws}}).filter(Boolean);
 BLOCKS.forEach((b,i)=>{const nx=BLOCKS[i+1];b.t1=nx?nx.t0-.02:OUTX})}
const EXIT=.2;
function mixc(a,b,k){const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16));const A=h(a),C=h(b);return'rgb('+A.map((v,i)=>Math.round(lerp(v,C[i],k))).join(',')+')'}
let PAL=0;
function paintWord(it,x,y,age,ex,txt){txt=txt||it.w;const f=Math.floor(age*30+1e-4);let col=PAL?(it.col?COBL:CREAM):(it.col||INK);
 X.save();let sc=1,gh=[];if(it.key){sc=[1.26,1.13,1.05][f]??1;gh=[[14,28,42,56],[9,18,27],[6],[]][f]??[]}else sc=[1.09,1.09,1.03,1.03][f]??1;
 if(ex>0){col=mixc(col.startsWith('#')?col:(PAL?CREAM:INK),PAL?'#6d6a64':'#8f8a82',cl(ex*2.5));X.globalAlpha=1-eo(ex);y-=70*eo(ex);X.filter=`blur(${(ex*11*SC).toFixed(1)}px)`}
 X.font=fnt(it);const w=X.measureText(txt).width;const cx=x+w/2,cy=y-it.s*.36;X.translate(cx,cy);X.scale(sc,sc);if(it.key&&f<2)X.rotate(-.025*(2-f));X.translate(-cx,-cy);
 X.textAlign='left';X.textBaseline='alphabetic';
 gh.forEach((d,i)=>{X.save();X.globalAlpha*=.34-i*.07;X.fillStyle=PAL?(it.col?COB:'#8a857c'):(it.col?COBL:'#77726a');X.fillText(txt,x,y+d);X.restore()});
 X.shadowColor=PAL?'rgba(0,0,0,.55)':'rgba(40,32,24,.32)';X.shadowBlur=4*SC;X.shadowOffsetX=4*SC;X.shadowOffsetY=6*SC;X.fillStyle=col;X.fillText(txt,x,y);X.restore()}
function drawText(t){for(const b of BLOCKS){if(t<b.t0||t>=b.t1+EXIT)continue;const ex=t>=b.t1?(t-b.t1)/EXIT:0;
 for(const row of b.rows){let x=TX;row.items.forEach((it,i)=>{X.font=fnt(it);const w=X.measureText(it.w).width;
  if(it.parts){let px=x;for(const[p,pt]of it.parts){X.font=fnt(it);const pw=X.measureText(p).width;if(t>=pt-.02)paintWord({...it,key:true},px,row.y,t-pt+.02,ex,p);px+=pw}}
  else if(t>=it.t-.02)paintWord(it,x,row.y,t-it.t+.02,ex);
  const nx=row.items[i+1];x+=w+it.s*(nx&&nx.f==='I'||it.f==='I'?.2:.24)})}}}

// ---------- outro (piktogram-ikoner, rækkerne kommer én ad gangen) ----------
function oIcon(type,x,y){X.save();X.translate(x,y);cut(1);
 if(type==='heart'){X.fillStyle=COBP;heartPath(0,0,92);X.fill()}
 else if(type==='plus'){X.fillStyle=PAL?CREAM:INK;X.beginPath();X.arc(0,0,40,0,TAU);X.fill();cut(0);X.fillStyle=PAL?INK:WP;X.fillRect(-20,-5,40,10);X.fillRect(-5,-20,10,40)}
 else{X.fillStyle=PAL?CREAM:INK;rp([[-42,-32],[42,-32],[42,22],[-6,22],[-26,42],[-22,22],[-42,22]],121,.6);X.fill();cut(0);X.fillStyle=PAL?INK:WP;[-18,0,18].forEach(d=>X.fillRect(d-4,-9,8,8))}
 cut(0);X.restore()}
function outro(t){if(t<HV[0]-.05||t>=OUTX+EXIT)return;const ex=t>=OUTX?(t-OUTX)/EXIT:0;
 [['heart','LIKE','hvis den ramte'],['plus','FØLG','for mere'],['bubble','SKRIV','hvad du synes']].forEach(([ic,a,b],i)=>{const t0=HV[i];if(t<t0-.02)return;const y=1430+i*140,age=t-t0+.02,s=1+(1-bk(lin(age,0,.16)))*.25;
  X.save();X.globalAlpha=1-eo(ex);X.translate(170,y-36-70*eo(ex));X.scale(s,s);oIcon(ic,0,0);X.restore();
  paintWord({w:a,s:104,key:true},250,y,age,ex);X.font='104px Anton';const w=X.measureText(a).width;if(age>.12)paintWord({w:b,s:52,f:'I',col:i===0?COB:null},250+w+24,y-6,age-.12,ex)});
 if(t>=HV[3]-.02)paintWord({w:'og ønsk det næste nummer',s:50,f:'I',col:COB},250,1840,t-HV[3]+.02,ex)}

// ================= kamera, rystelser, push =================
const SHK=[[WT(0,1),5],[WT(1,6),8],[WT(1,8),11],[WT(2,1),6],[WT(2,2),6],[WT(2,3),9],[WT(3,2),7],[WT(3,4),5],[WT(3,6),5],[WT(4,1),6],[WT(4,5),9],[WT(4,6),5],
 [WT(5,5),7],[WT(5,12),9],[WT(6,2),14],[WT(6,4),6],[WT(6,8),7],[WT(7,2),6],[WT(7,4),9],[WT(7,6),6],[IGS[0],7],[IGS[1],4],[IGS[2],4],[IGS[3],6],
 [WT(8,6),6],[WT(8,7),6],[WT(8,9),9],[WT(9,6),7],[WT(9,8),15],[WT(9,11),9],[WT(10,5),8],[WT(10,8),7],[WT(10,10),5],[WT(10,11),6],[WT(10,12),8],[50.84,8]].filter(s=>s[0]<53);
const KEYT=SHK.map(s=>s[0]);
const FL=[[WT(6,2),.45,.25],[WT(9,8),.25,.2]];
const PK=[0,.2,.5,.78,.94,1.035,1.05,1.0,.985,1];
function pushAt(t){for(const i of PUSHI){const P=SCN[i][0],f=(t-P)*30;if(f>=0&&f<PK.length){const fi=Math.floor(f+1e-4);return{i,p:PK[fi],v:(PK[fi]-(PK[fi-1]??0))*H}}}return null}
function drawScene(i,t,L){const x=WX[L];x.setTransform(SC,0,0,SC,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';x.shadowColor='transparent';x.setLineDash([]);
 const keep=X;X=x;const ts=stp(t);SCN[i][1](t,ts,ts-SCN[i][0]);return keep}
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);STEP=Math.floor(t*15+1e-4);TNOW=stp(t);
 const si=sceneIdx(t),s0=SCN[si][0];const kw=si===SCN.length-1?eio(lin(t,WIPE0,WIPE1)):0;
 const pu=pushAt(t);
 if(pu){const keep=drawScene(pu.i-1,t,0);X=keep;drawScene(pu.i,t,1)}else drawScene(si,t,0);
 // loop-wipe: nyt ark papir med åbningsbilledet glider op (revet kant + skygge)
 if(kw>0){X=WX[0];const off=(1-kw)*(H+160);X.save();X.translate(0,off);
  const g=X.createLinearGradient(0,-70,0,10);g.addColorStop(0,'rgba(40,32,24,0)');g.addColorStop(1,'rgba(40,32,24,.35)');X.fillStyle=g;X.fillRect(-60,-70,W+120,80);
  const edge=[];const r=R(4242);for(let x=-60;x<=W+60;x+=36)edge.push([x,(r()-.5)*16-26]);edge.push([W+60,H+200],[-60,H+200]);X.save();X.beginPath();edge.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.clip();
  opening(t,t-TOTAL);X.restore();X.restore()}
 X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle=CREAM;M.fillRect(0,0,W*SC,H*SC);
 const amp=.7*cl(t/.4)*(1-kw),b=FIN.bob(t,BEAT,KEYT,amp),sh=FIN.shake(t,SHK);let z=1.045*b.s;
 if(si>0){const a=t-s0;z*=lerp((1+.01*Math.min(a,5))*(1+.04*(1-eo(cl(a/.3)))),1,kw)}
 const cam=()=>{M.setTransform(1,0,0,1,0,0);M.translate((540+b.dx+sh.dx)*SC,(960+b.dy+sh.dy)*SC);M.rotate(b.rot+sh.rot);M.scale(z,z);M.translate(-540*SC,-960*SC)};cam();
 if(pu){const off=pu.p*H*SC,v=pu.v*SC*.45;FIN.smear(M,WL[0],0,-off,W*SC,H*SC,-v);FIN.smear(M,WL[1],0,H*SC-off,W*SC,H*SC,-v)}else M.drawImage(WL[0],0,0);
 M.setTransform(SC,0,0,SC,0,0);for(const[ft,a,d]of FL){const u=lin(t,ft,ft+d);if(t>=ft&&u<1){M.fillStyle=`rgba(255,252,244,${a*(1-eo(u))})`;M.fillRect(-80,-80,W+160,H+160)}}
 // tekst: mørk version på lyst, lys version på mørkt (luminans-maske af billedet) -> ord deles over lyskanter (N21)
 const mask=FIN.lumMask(canvas,88,132);
 for(let p=0;p<2;p++){const x=TXC[p];x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;x.filter='none';x.clearRect(0,0,W*SC,H*SC);
  x.setTransform(SC,0,0,SC,0,0);x.translate(b.dx*.5+sh.dx*.35,b.dy*.5+sh.dy*.35);X=x;PAL=p;drawText(t);outro(t);
  x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.filter='none';x.globalCompositeOperation=p?'destination-in':'destination-out';x.drawImage(mask,0,0,W*SC,H*SC);x.globalCompositeOperation='source-over'}
 PAL=0;X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.filter='none';M.drawImage(TL[0],0,0);M.drawImage(TL[1],0,0);
 M.setTransform(1,0,0,1,0,0);
 FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.06,.24,SC);FIN.dust(M,t,W*SC,H*SC,false,.8);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{}],['Play','fonts/playfair-display-latin-400-italic.woff2',{style:'italic'}],['Play7','fonts/playfair-display-latin-700-italic.woff2',{style:'italic'}]];
const fontsP=Promise.all(FONTS.map(([fam,src,desc])=>{const f=new FontFace(fam,`url(${BASE}${src})`,desc);document.fonts.add(f);return f.load().catch(()=>null)}));
const imgP=new Promise(res=>{const im=new Image();im.onload=()=>{PHOTO=im;res()};im.onerror=()=>res();im.src=window.HJEM_FOTO||(BASE+'assets/andreas_badge.jpg')});
const ready=Promise.all([fontsP,imgP]).then(()=>{for(let i=0;i<2;i++){WL[i]=mk(W*SC,H*SC);WX[i]=WL[i].getContext('2d');TL[i]=mk(W*SC,H*SC);TXC[i]=TL[i].getContext('2d')}
 PAPER=FIN.paper(W*SC,H*SC,{col:'#efe8da',seed:3,mott:.5,specks:80});VIG=FIN.vig(W*SC,H*SC);
 HT=FIN.halftone(M,150,58,5,3);HTD=FIN.halftone(M,86,44,7,2);HTL=FIN.halftone(M,190,26,9,2);COBP=FIN.halftone(M,118,22,11,2,[-73,-28,82]);
 layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.HjemScene=HjemScene})();
