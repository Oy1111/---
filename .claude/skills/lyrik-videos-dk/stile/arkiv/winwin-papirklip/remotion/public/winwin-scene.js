// WIN-SCENE — Noah Carter "winwin" (54,0 s = 36 takter, 160 BPM). Én scene-fil til winwin.html (render.mjs)
// og Remotion (remotion/src/Winwin.tsx). Kræver fin.js (FIN), winwin-tekst.js (WIN_LY) og assets/winwin-foto.js (WIN_FOTO).
//   const sc=WinScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Stil: SORT-HVID REVET COLLAGE fra musikvideoens thumbnail (ansigtet i iturevne fotostrimler på sort, filmkorn, støv):
// rigtige fotostrimler af øjet og munden (thumbnail, ikke fri: kun til brugerens egen fan-edit) + papirklip i grå
// halftone-toner med hvide fiberkanter, løsesums-labels og stempler, ÉN rød accent (WIN-WIN, studenterhuens bånd,
// Dannebrog, boksehandskerne, lynet). Stop-motion på 2'ere, nøgleord slammes, gamle linjer grå/slørede og op,
// overgange som revne strimler der glider ind fra skiftevis venstre/højre (thumbnailens strimler), lodret push og hårde klip.
// Én bogstavelig scene pr. linje(par): øjet der åbnes + knappen der drejes til WIN-WIN, tilbage i seng + "Tak" + lys fra oven,
// kompasset, radioen og "shabsne", STOP-hænder + brikken der ikke passer, dørtelefonen og sandkassen, B.O + klassen,
// studenterhuen der passer, passet med ÓRALE-stempler, det trætte øje og munden der gaber, Noahs ark som kunst med
// Dannebrog, boksehandskerne, 2200-skiltet og stilen fra gulv op, døren og dem der venter, tom tegnebog + kalender,
// sovende -> instinkt-lyn -> op, øjet igen, og til sidst titlen som revne fotostrimler + outro.
// Udsnit: sang 29,823-83,823 (omkvæd 2. halvdel + vers 1 + omkvæd), præcis 36 takter. Akkorderne ved sømmen matcher (chroma 0,99).
// LOOPER: titel/outro går ud, og åbningsbilledet (øjet med det sorte låg) glider ind som revne strimler -> sidste frame = første frame.
// INGEN SFX: lyden er kun sangen. Brugerens eget vandmærke RAPFRADK er med.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const bk=(x,s=1.9)=>1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2);

function WinScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: 144 beats = 36 takter = 1620 frames. Video-tid 0 = sang 29,823 (lige før downbeat 29,873), beat-fase B0.
const W=1080,H=1920,BPM=160.003,BEAT=60/BPM,B0=.05,TOTAL=1620/30;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');let X=M;
const LY=window.WIN_LY||[];const R=FIN.R,mk=FIN.mk;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:99;
const HV=[51.30,51.55,51.80,52.05],OUTX=53.29,WIPE0=53.36,WIPE1=53.94;
const INK='#0b0b0b',WP='#ecebe6',G1='#c9c7c1',G2='#8e8c87',G3='#565451',G4='#2d2c2b',RED='#e0362c',RED2='#9c2219';
let TNOW=0,WL=[],WX=[],TL=[],TXC=[],PAPER,VIG,HTW,HTL,HT,HTD,HTK,REDP,EYE=null,LIPS=null,STEP=0;
const stp=t=>FIN.step(t);
const pop=(ts,t0,d=.2)=>ts<t0?0:ts>=t0+d?1:bk((ts-t0)/d);
const jit=(id,a=1)=>(R(STEP*131+id*7919)()-.5)*2*a;

// ================= papir-byggeklodser (mørk bund: sorte skygger + hvide fiberkanter) =================
const cut=(on,o={})=>FIN.cut(X,on,SC,{col:'rgba(0,0,0,.62)',b:6,x:8,y:7,...o});
const rp=(pts,seed=1,amp=.8)=>FIN.rp(X,pts,amp,seed);
function fillP(pts,col,seed,sh=true,amp=.9){X.fillStyle=col;if(sh)cut(1);rp(pts,seed,amp);X.fill();if(sh)cut(0)}
function circ(x,y,r,col,sh=true){X.fillStyle=col;if(sh)cut(1);X.beginPath();X.arc(x,y,r,0,TAU);X.fill();if(sh)cut(0)}
function rrect(x,y,w,h,r){X.beginPath();X.moveTo(x+r,y);X.arcTo(x+w,y,x+w,y+h,r);X.arcTo(x+w,y+h,x,y+h,r);X.arcTo(x,y+h,x,y,r);X.arcTo(x,y,x+w,y,r);X.closePath()}
const circlePts=(cx,cy,r,n=40)=>Array.from({length:n},(_,i)=>[cx+Math.cos(i/n*TAU)*r,cy+Math.sin(i/n*TAU)*r]);
function bg(){X.drawImage(PAPER,-40,-40,W+80,H+80)}
function path(P){X.beginPath();P.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath()}
// revet rektangel: takket top og bund, næsten lige sider
function tornPts(x,y,w,h,seed,amp=7,side=3){const r=R(seed),P=[];const n=Math.max(2,Math.round(w/16));
 for(let i=0;i<=n;i++)P.push([x+w*i/n,y+(r()-.5)*2*amp+Math.sin(i*.7+seed)*amp*.6]);
 const m=Math.max(1,Math.round(h/40));for(let i=1;i<m;i++)P.push([x+w+(r()-.5)*side,y+h*i/m]);
 for(let i=n;i>=0;i--)P.push([x+w*i/n,y+h+(r()-.5)*2*amp+Math.sin(i*.9+seed*2)*amp*.6]);
 for(let i=m-1;i>0;i--)P.push([x+(r()-.5)*side,y+h*i/m]);return P}
// papirstrimmel: hvid fiberkant (lidt større, anden seed) + indhold klippet til den inderste revne kant
function strip(x,y,w,h,seed,fill,o={}){const amp=o.amp??7;
 if(o.shadow!==false)cut(1,o.sh||{});X.fillStyle=o.rim||'#e2dfd7';path(tornPts(x-3,y-4,w+6,h+8,seed+17,amp));X.fill();cut(0);
 X.save();path(tornPts(x,y,w,h,seed,amp));X.clip();if(typeof fill==='function')fill();else{X.fillStyle=fill;X.fillRect(x-30,y-40,w+60,h+80)}X.restore()}
// løsesums-label: revet papirlap med tekst
function label(txt,x,y,s,bgc,fg,rot,seed,font){X.save();X.translate(x,y);X.rotate(rot);X.font=font||`${s}px Anton`;const w=X.measureText(txt).width;
 strip(-w/2-s*.17,-s*.66,w+s*.34,s*.9,seed,bgc,{amp:Math.max(2,s*.03)});X.fillStyle=fg;X.textAlign='center';X.textBaseline='alphabetic';X.fillText(txt,0,s*.1);X.restore()}
// gummistempel (pop fra stort til lille)
function stamp(txt,x,y,s,col,rot,k,o={}){if(k<=0)return;const sc=lerp(1.7,1,Math.min(1,k));X.save();X.translate(x,y);X.rotate(rot);X.scale(sc,sc);X.globalAlpha*=Math.min(1,k*1.6)*.93;
 X.font=o.font||`${s}px Anton`;const w=X.measureText(txt).width;X.strokeStyle=col;X.fillStyle=col;X.lineWidth=s*.07;
 if(o.round){const rr=w*.6+s*.2;X.beginPath();X.arc(0,-s*.36,rr,0,TAU);X.stroke();X.lineWidth=s*.03;X.beginPath();X.arc(0,-s*.36,rr-s*.14,0,TAU);X.stroke()}
 else{rrect(-w/2-s*.22,-s*.98,w+s*.44,s*1.16,s*.1);X.stroke()}
 X.textAlign='center';X.textBaseline='alphabetic';X.fillText(txt,0,0);
 // slidt blæk: små huller i papirets farve
 const r=R(Math.round(x*7+y));X.fillStyle=o.paper||WP;for(let i=0;i<40;i++){X.globalAlpha=.5;X.beginPath();X.arc((r()-.5)*(w+s*.4),-s*.36+(r()-.5)*s*1.1,1+r()*3.5,0,TAU);X.fill()}
 X.restore()}

// ---------- figurer: hættetrøje (lys halftone), mørke bukser, hvide sneakers, mørkegråt hoved. Front ~700 høj ved s=1 ----------
function guyF(x,y,s,o={}){X.save();X.translate(x,y);const bo=o.nb?{sx:1,sy:1}:FIN.bounce(TNOW-B0,BEAT*2,.022);X.scale(s*(o.sx||1)*bo.sx,s*bo.sy);
 const B=o.col||HTL,P=o.pants||HTD,K=o.head||G3,S=o.shoe||WP,sd=o.seed||1,sp=o.spread||0;
 X.save();X.translate(-40,-296);X.rotate(sp);fillP([[-33,0],[31,0],[21,276],[-25,276]],P,sd+1);fillP([[-30,262],[24,262],[30,296],[-46,296],[-48,282]],S,sd+3);X.restore();
 X.save();X.translate(41,-296);X.rotate(-sp);fillP([[-32,0],[35,0],[28,276],[-19,276]],P,sd+2);fillP([[-23,262],[31,262],[46,282],[44,296],[-28,296]],S,sd+4);X.restore();
 fillP([[-98,-566],[100,-566],[112,-536],[98,-420],[100,-280],[-98,-280],[-96,-420],[-108,-536]],B,sd+5);
 X.fillStyle='rgba(0,0,0,.2)';rp([[-62,-404],[64,-404],[74,-306],[-72,-306]],sd+15,.6);X.fill();
 const arm=(px,a,side)=>{X.save();X.translate(px,-550);X.rotate(a);
  fillP(side<0?[[6,-16],[-6,-8],[-16,8],[-34,120],[-30,248],[8,248],[8,120],[16,50],[28,0]]:[[-6,-16],[7,-2],[14,16],[36,140],[30,248],[-8,248],[-10,125],[-16,50],[-28,0]],B,sd+10+side);
  circ(side<0?-11:11,266,22,K);if(o.hold&&side>0)o.hold();X.restore()};
 arm(-102,o.aL??.05,-1);arm(104,o.aR??-.05,1);
 X.fillStyle=B;cut(1);X.beginPath();X.ellipse(0,-566,76,26,0,0,TAU);X.fill();cut(0);
 X.strokeStyle=WP;X.lineWidth=4;X.beginPath();X.moveTo(-16,-552);X.lineTo(-20,-482);X.moveTo(16,-552);X.lineTo(20,-486);X.stroke();
 fillP([[-14,-602],[18,-602],[20,-556],[12,-548],[-2,-548],[-12,-556]],K,sd+8,false);
 fillP([[-16,-654],[-4,-668],[24,-668],[38,-652],[42,-622],[36,-596],[22,-582],[2,-582],[-10,-594],[-15,-608],[-21,-614],[-20,-630],[-15,-632]],K,sd+9);
 if(o.cap){fillP([[-24,-650],[-14,-676],[10,-686],[34,-678],[44,-656],[40,-644],[-22,-640]],INK,sd+30,false);X.fillStyle=INK;rp([[30,-656],[86,-652],[84,-640],[30,-642]],sd+31,.4);X.fill()}
 if(o.face){X.strokeStyle=WP;X.lineWidth=5;X.lineCap='round';X.beginPath();X.arc(12,-626,14,.2*PI,.8*PI);X.stroke()}
 X.restore()}
// side (vendt mod højre), ~650 høj ved s=1. ph = løbe-fase
function guyS(x,y,s,ph,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);if(o.rot)X.rotate(o.rot);const B=o.col||HTL,P=o.pants||HTD,K=G3,sd=o.seed||20,sw=Math.sin(ph)*(o.walk??1);
 const leg=(a,c)=>{X.save();X.translate(-2,-252);X.rotate(a);fillP([[-21,0],[21,0],[17,230],[-16,230]],c,sd+1,false);fillP([[-18,222],[18,222],[56,234],[58,252],[-20,252]],WP,sd+2,false);X.restore()};
 leg(-sw*.7,G4);leg(sw*.7,P);
 fillP([[-44,-560],[32,-560],[48,-520],[46,-380],[40,-246],[-38,-246],[-46,-380],[-52,-520]],B,sd+3);
 X.fillStyle=B;X.beginPath();X.ellipse(-30,-556,34,22,-.3,0,TAU);X.fill();
 X.save();X.translate(-6,-540);X.rotate(o.arm??-sw*.6);fillP([[-18,-4],[18,-4],[20,206],[-16,206]],B,sd+4);circ(2,222,19,K);X.restore();
 fillP([[-14,-600],[16,-600],[18,-556],[-16,-556]],K,sd+5,false);
 fillP([[-34,-650],[4,-668],[34,-656],[46,-630],[44,-616],[52,-604],[42,-598],[40,-586],[20,-574],[-18,-576],[-36,-600],[-42,-626]],K,sd+6);
 if(o.cap){fillP([[-36,-640],[-26,-668],[6,-680],[34,-668],[42,-646]],INK,sd+7,false);X.fillStyle=INK;X.fillRect(30,-652,44,11)}
 X.restore()}
// overkrop (til sengen): hofte i (0,0), hoved opad (0,-330). Roteres om hoften.
function torso(x,y,rot,s=1){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 fillP([[-60,10],[60,10],[66,-200],[54,-250],[-54,-250],[-66,-200]],HTL,1901);
 circ(0,-300,62,G3);X.restore()}

// ================= fotostrimler og øjenlåg =================
const EYE_Y=760;
function eyeStrip(y,o={}){const x0=-30,w=W+60,h=330;X.save();X.translate(540,y+h/2);X.rotate(o.rot??-.018);if(o.s)X.scale(o.s,o.s);X.translate(-540,-(y+h/2));
 strip(x0,y,w,h,o.seed||51,()=>{if(EYE)X.drawImage(EYE,x0,y-6,w,w*322/1080);else{X.fillStyle=G4;X.fillRect(x0,y,w,h)}},{amp:8});X.restore()}
// øjet i strimlen sidder ved (645, y+216)
function eyelid(cx,cy,k,o={}){if(k>=1)return;const up=k<.35?lerp(0,46,eo(k/.35)):lerp(46,1000,eio((k-.35)/.65)),rot=k<.35?-.04*k:lerp(-.014,-.7,eio((k-.35)/.65));
 X.save();X.translate(cx,cy-up);X.rotate(rot+(o.rot||0));strip(-210,-100,420,200,o.seed||61,'#101010',{amp:6});
 if(o.closed!==false){X.strokeStyle=WP;X.lineCap='round';X.lineWidth=10;const P0=[-100,-6],P1=[0,58],P2=[100,-6];X.beginPath();X.moveTo(...P0);X.quadraticCurveTo(...P1,...P2);X.stroke();
  X.lineWidth=7;[.16,.33,.5,.67,.84].forEach(u=>{const a=(1-u)*(1-u),b=2*u*(1-u),c=u*u,px=a*P0[0]+b*P1[0]+c*P2[0],py=a*P0[1]+b*P1[1]+c*P2[1],dx=(u-.5)*40;X.beginPath();X.moveTo(px,py+2);X.lineTo(px+dx,py+30);X.stroke()})}
 X.restore()}
// munden: strimlen deles langs læbernes linje og åbnes (gab)
const LSPL=[[-40,300],[400,330],[700,380],[1120,452]];
function lipsStrip(y,open,o={}){const x0=-20,w=W+40,s=w/1080,h=o.h||560;const sp=LSPL.map(([px,py])=>[x0+px*s,y+py*s]);
 const part=(up)=>{X.save();X.translate(0,up?-open*.22:open);X.beginPath();if(up){X.moveTo(-80,y-60);X.lineTo(W+80,y-60);for(let i=sp.length-1;i>=0;i--)X.lineTo(sp[i][0],sp[i][1])}else{sp.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.lineTo(W+80,y+h+80);X.lineTo(-80,y+h+80)}X.closePath();X.clip();
  strip(x0,y,w,h,o.seed||71,()=>{if(LIPS)X.drawImage(LIPS,x0,y-(o.oy||0),w,w*573/1080);else{X.fillStyle=G3;X.fillRect(x0,y,w,h)}},{amp:8,shadow:false});X.restore()};
 cut(1,{b:10,x:8,y:10});X.fillStyle='#050505';path(tornPts(x0,y,w,h,(o.seed||71)+5,8));X.fill();cut(0);
 part(true);part(false)}

// ================= SCENER (ts = tid på 2'ere, lt = lokal tid) =================
// S0 / C3: "Fra jeg åbner min' øjn', er indstilling win-win": det sorte låg rives af øjet, knappen drejes til WIN-WIN
const DA={AF:-PI*.62,LOSE:-PI*.31,WIN:0,WW:PI*.5};
function dial(cx,cy,r,ang,k){if(k<=0)return;X.save();X.translate(cx,cy);X.scale(k,k);
 cut(1,{b:12,x:10,y:12});X.fillStyle=HTW;rp(circlePts(0,0,r,48),71,1.8);X.fill();cut(0);
 X.strokeStyle=INK;X.lineWidth=6;X.beginPath();X.arc(0,0,r-24,0,TAU);X.stroke();
 for(let i=0;i<=24;i++){const a=-PI*.75+i/24*PI*1.5;X.save();X.rotate(a);X.fillStyle=INK;X.fillRect(-2.5,-(r-30),5,i%4?16:32);X.restore()}
 X.textAlign='center';X.textBaseline='middle';
 [['AF',DA.AF,40],['LOSE',DA.LOSE,40],['WIN',DA.WIN,44],['WIN-WIN',DA.WW,34]].forEach(([s,a,fz])=>{const rr=r-92;X.font=`${fz}px Anton`;const px=Math.sin(a)*rr,py=-Math.cos(a)*rr;
  if(s==='WIN-WIN'){const w=X.measureText(s).width;X.save();X.translate(px-4,py+4);X.rotate(-.05);X.fillStyle=REDP;rrect(-w/2-10,-25,w+20,50,6);X.fill();X.fillStyle=WP;X.fillText(s,0,3);X.restore()}else{X.fillStyle=INK;X.fillText(s,px,py+2)}});
 // knappen
 cut(1,{b:10,x:8,y:10});X.fillStyle=HTK;X.beginPath();X.arc(0,0,r*.36,0,TAU);X.fill();cut(0);
 X.save();X.rotate(ang);X.fillStyle=G4;for(let i=0;i<18;i++){X.rotate(TAU/18);X.fillRect(-5,-r*.36-6,10,12)}X.restore();
 X.save();X.rotate(ang);X.fillStyle=REDP;rp([[-10,-r*.06],[10,-r*.06],[12,-r*.32],[0,-r*.4],[-12,-r*.32]],72,.3);X.fill();X.restore();
 circ(0,0,r*.07,G2,false);X.restore()}
function sEye(t,ts,lt,li){bg();const tA=WT(li,2),tO=WT(li,4),tI=WT(li,6),tW=WT(li,7),u=Math.max(lt,0);
 // svag lyskegle bag strimlen
 const z=1+.014*u;X.save();X.translate(540,925);X.scale(z,z);X.translate(-540,-925);
 // en tynd ekstra strimmel (som på thumbnailen) — forskudt på beatet
 const sh=u>0?((Math.floor((ts-B0)/(BEAT*2))%2)?14:-10):0;
 strip(-40+sh,EYE_Y+322,W+80,36,58,()=>{if(LIPS)X.drawImage(LIPS,-40+sh,EYE_Y+322-120,W+80,(W+80)*573/1080)},{amp:5});
 eyeStrip(EYE_Y);
 const k=ts<tA-.04?0:ts<tO-.06?.35*eo(lin(ts,tA-.04,tA+.12)):.35+.65*lin(ts,tO-.06,tO+.3);
 eyelid(648,EYE_Y+218,k);
 X.restore();
 // øjet blinker hvidt rundt om, når det åbnes
 if(ts>=tO-.02&&ts<tO+.4){const q=lin(ts,tO-.02,tO+.4);X.save();X.strokeStyle=WP;X.globalAlpha=(1-q)*.8;X.lineWidth=8;X.beginPath();X.ellipse(648,EYE_Y+218,120+q*300,60+q*150,0,0,TAU);X.stroke();X.restore()}
 const dk=pop(ts,tI-.32,.26);
 const a=ts<tW-.08?lerp(DA.AF,DA.WIN,eio(lin(ts,tI-.1,tW-.1))):lerp(DA.WIN,DA.WW,bk(lin(ts,tW-.08,tW+.14)));
 dial(540,1490,280,a,dk);
 // røde gnister ved WIN-WIN
 if(ts>=tW-.02){const q=lin(ts,tW-.02,tW+.6);if(q<1)for(let i=0;i<12;i++){const ang=i/12*TAU+.2,d=300+q*260;X.save();X.globalAlpha=1-q;X.fillStyle=i%2?REDP:WP;X.translate(540+Math.cos(ang)*d,1490+Math.sin(ang)*d);X.rotate(ang);X.fillRect(-26,-7,52,14);X.restore()}}}
const sEye0=(t,ts,lt)=>sEye(t,ts,lt,0),sEye1=(t,ts,lt)=>sEye(t,ts,lt,29);

// S1: "Hvis jeg når tilbage i seng / Siger jeg 'Tak' til Gud igen, okay"
const BEDX=140,BEDY=1520;
function bedBack(x,y){fillP([[x-40,y-230],[x+12,y-230],[x+12,y+170],[x-40,y+170]],HTD,801);fillP([[x+726,y-70],[x+770,y-70],[x+770,y+170],[x+726,y+170]],HTD,802);
 fillP([[x,y+60],[x+750,y+60],[x+750,y+112],[x,y+112]],HTD,803);fillP([[x+4,y],[x+730,y],[x+730,y+64],[x+4,y+64]],HTW,804);
 fillP([[x+26,y-58],[x+196,y-64],[x+212,y-4],[x+20,y+2]],WP,805)}
function blanket(x,y,k){const l=lerp(x+190,x+430,k);fillP([[l,y+16],[l+40,y-70+k*30],[x+460,y-98+k*36],[x+640,y-84+k*20],[x+712,y-22],[x+724,y+72],[l-14,y+80]],HTL,806,true,1.2);
 X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=5;X.beginPath();X.moveTo(l+60,y-30);X.quadraticCurveTo(x+520,y-60,x+700,y+10);X.stroke()}
function sleeper(sit){const hx=BEDX+430,hy=BEDY-10;torso(hx,hy,lerp(-PI/2,0,sit),1);blanket(BEDX,BEDY,sit)}
function moonWin(x,y,o={}){fillP([[x-150,y-180],[x+150,y-180],[x+150,y+180],[x-150,y+180]],HTK,811);
 if(o.sun!=null){X.save();X.beginPath();X.rect(x-130,y-160,260,320);X.clip();circ(x+40,o.sun,64,HTW,false);X.restore()}else circ(x+50,y-50,62,HTW,false);
 X.fillStyle=G4;X.fillRect(x-150,y-6,300,14);X.fillRect(x-6,y-180,14,360)}
function prayHands(x,y,s){X.save();X.translate(x,y);X.scale(s,s);fillP([[-6,0],[-46,-40],[-40,-170],[-10,-230],[0,-232]],G3,821,true,.4);fillP([[6,0],[46,-40],[40,-170],[10,-230],[0,-232]],G2,822,true,.4);
 X.strokeStyle=WP;X.lineWidth=4;[[-90,-180,-130,-220],[90,-180,130,-220],[0,-262,0,-310],[-70,-240,-100,-290],[70,-240,100,-290]].forEach(([a,b,c,d])=>{X.beginPath();X.moveTo(a,b);X.lineTo(c,d);X.stroke()});X.restore()}
function beam(k,ts){if(k<=0)return;X.save();X.globalAlpha=.3*k;X.fillStyle=HTW;X.beginPath();X.moveTo(440,640);X.lineTo(640,640);X.lineTo(960,1760);X.lineTo(120,1760);X.closePath();X.fill();
 X.globalAlpha=.18*k;X.beginPath();X.moveTo(500,640);X.lineTo(580,640);X.lineTo(760,1760);X.lineTo(320,1760);X.closePath();X.fill();
 const r=R(Math.floor(ts*15));X.fillStyle=WP;for(let i=0;i<14;i++){X.globalAlpha=.5*k*r();X.beginPath();X.arc(300+r()*480,760+r()*900,2+r()*3,0,TAU);X.fill()}X.restore()}
function sBed(t,ts,lt){bg();const tS=WT(1,5),tT=WT(2,2),tG=WT(2,4),tOk=WT(2,6);
 moonWin(830,930);
 beam(eo(lin(ts,tG-.06,tG+.3)),ts);
 X.fillStyle=G4;X.fillRect(-40,BEDY+170,W+80,10);
 bedBack(BEDX,BEDY);
 const tD=tS-.3;
 if(ts<tD){const k=lin(ts,3.05,tD);guyS(lerp(1180,760,k)+jit(2,.6),BEDY+170,.62,ts*15,{flip:true,seed:830})}
 else if(ts<tS){const k=eio(lin(ts,tD,tS));X.save();guyS(lerp(760,BEDX+520,k),lerp(BEDY+170,BEDY-30,k)-Math.sin(PI*k)*170,.62,0,{flip:true,rot:lerp(0,PI/2,k),walk:0,arm:-2.6,seed:830});X.restore()}
 else{const sq=ts<tS+.2?1-.08*Math.sin(PI*lin(ts,tS,tS+.2)):1;X.save();X.translate(0,BEDY);X.scale(1,sq);X.translate(0,-BEDY);sleeper(0);X.restore()}
 const hk=pop(ts,tT-.06,.22);if(hk>0)prayHands(BEDX+470,BEDY-70,hk*.95);
 if(ts>=tOk-.05){const k=pop(ts,tOk-.05,.2);label('OK',BEDX+250,BEDY-260,90*k,WP,INK,-.1,881)}}

// V1: "Hvor' vi henne, hvor' vi henne? / Bølgelængde, tjek kompasset"
function needle(cx,cy,L,a){X.save();X.translate(cx,cy);X.rotate(a);cut(1,{b:6,x:6,y:8});X.fillStyle=REDP;X.beginPath();X.moveTo(0,-L);X.lineTo(30,0);X.lineTo(-30,0);X.closePath();X.fill();
 X.fillStyle=WP;X.beginPath();X.moveTo(0,L);X.lineTo(30,0);X.lineTo(-30,0);X.closePath();X.fill();cut(0);circ(0,0,20,INK,false);circ(0,0,8,G2,false);X.restore()}
function sCompass(t,ts,lt){bg();const tH2=WT(3,3),tB=WT(4,0),tT=WT(4,1),tK=WT(4,2);const cx=540,cy=1280,r=330;
 const wk=lin(ts,tB-.06,tB+.45);if(wk>0){X.save();X.strokeStyle=WP;X.lineCap='round';for(let j=0;j<2;j++){X.lineWidth=j?6:16;X.globalAlpha=j?.5:1;X.beginPath();
  const xe=lerp(-60,W+60,eo(wk));for(let x=-60;x<=xe;x+=8){const y=cy+(j?160:0)+Math.sin(x*.017-ts*(j?5:8))*(j?40:110);x===-60?X.moveTo(x,y):X.lineTo(x,y)}X.stroke()}X.restore()}
 cut(1,{b:16,x:12,y:16});X.fillStyle=HTD;rp(circlePts(cx,cy,r+40,60),91,2.2);X.fill();cut(0);
 X.fillStyle=G4;rp(circlePts(cx,cy,r+14,60),93,1.2);X.fill();
 X.fillStyle=HTW;rp(circlePts(cx,cy,r,60),92,1.6);X.fill();
 X.save();X.translate(cx,cy);for(let i=0;i<72;i++){X.save();X.rotate(i/72*TAU);X.fillStyle=INK;X.fillRect(-2,-r+14,4,i%9?16:30);X.restore()}
 X.fillStyle=G1;for(let i=0;i<4;i++){X.save();X.rotate(i*PI/2+PI/4);X.beginPath();X.moveTo(0,-r*.55);X.lineTo(28,0);X.lineTo(-28,0);X.closePath();X.fill();X.restore()}
 X.fillStyle=G2;for(let i=0;i<4;i++){X.save();X.rotate(i*PI/2);X.beginPath();X.moveTo(0,-r*.7);X.lineTo(40,0);X.lineTo(-40,0);X.closePath();X.fill();X.restore()}
 X.font='76px Anton';X.textAlign='center';X.textBaseline='middle';[['N',0],['Ø',PI/2],['S',PI],['V',PI*1.5]].forEach(([s,a])=>{X.fillStyle=s==='N'?RED:INK;X.fillText(s,Math.sin(a)*(r-80),-Math.cos(a)*(r-80)+4)});X.restore();
 let a;if(ts<tK-.05){a=Math.sin(ts*7.3)*1.25+Math.sin(ts*13.1)*.45+(ts>=tH2?(ts-tH2)*4:0)}else{const d=ts-(tK-.05);a=1.1*Math.exp(-d*5)*Math.cos(d*22)}
 needle(cx,cy,r*.78,a);
 // glas-glans
 X.save();X.globalAlpha=.16;X.fillStyle=WP;X.beginPath();X.ellipse(cx-110,cy-130,170,70,-.6,0,TAU);X.fill();X.restore();
 if(ts>=tT-.04){const k=pop(ts,tT-.04,.2);stamp('TJEK',cx+250,cy-300,70,RED,.12,k)}}

// V2: "Indadvendt, min frekvens / For du tror, du' én af shabsne"
function sRadio(t,ts,lt){bg();const tI=WT(5,0),tF=WT(5,2),tT=WT(6,2),tE=WT(6,4),tS=WT(6,6);const ry=840;
 X.save();const bo=FIN.bounce(TNOW-B0,BEAT,.012);X.translate(540,ry+500);X.scale(bo.sx,bo.sy);X.translate(-540,-(ry+500));
 const ay=ry-170+Math.sin(ts*3)*10;X.strokeStyle=G1;X.lineWidth=8;X.beginPath();X.moveTo(780,ry+10);X.lineTo(930,ay);X.stroke();circ(930,ay,13,G1,false);
 fillP([[130,ry],[950,ry],[970,ry+24],[970,ry+476],[950,ry+500],[130,ry+500],[110,ry+476],[110,ry+24]],HTD,1001);
 X.fillStyle=G4;X.fillRect(130,ry+470,820,12);
 X.fillStyle=HTK;X.beginPath();X.arc(320,ry+250,170,0,TAU);X.fill();
 X.fillStyle=G3;for(let i=-6;i<=6;i++)for(let j=-6;j<=6;j++){const px=320+i*24,py=ry+250+j*24;if(Math.hypot(i,j)*24<150){X.beginPath();X.arc(px,py,6,0,TAU);X.fill()}}
 // skala
 fillP([[540,ry+60],[920,ry+60],[920,ry+230],[540,ry+230]],HTW,1002,true,.4);
 X.fillStyle=INK;X.font='34px Anton';X.textAlign='center';X.textBaseline='middle';[88,92,96,100,104,108].forEach((f,i)=>{const x=570+i*64;X.fillText(String(f),x,ry+110);X.fillRect(x-1.5,ry+140,3,i%1?10:26)});
 for(let i=0;i<=30;i++)X.fillRect(560+i*11.2,ry+150,2,12);
 X.fillStyle=G3;X.font='26px Anton';X.fillText('MHz',880,ry+200);
 const nx=lerp(890,612,eio(lin(ts,tI-.05,tF+.12)))+(ts>=tF+.12?Math.sin((ts-tF)*30)*4*Math.exp(-(ts-tF)*4):0);X.fillStyle=REDP;X.fillRect(nx-5,ry+72,10,150);
 // oscilloskop
 fillP([[540,ry+262],[920,ry+262],[920,ry+440],[540,ry+440]],HTK,1003,true,.4);
 X.strokeStyle='rgba(236,235,230,.25)';X.lineWidth=2;for(let i=1;i<4;i++){X.beginPath();X.moveTo(540,ry+262+i*44.5);X.lineTo(920,ry+262+i*44.5);X.stroke()}
 const amp=ts<tF-.1?6:lerp(6,62,eo(lin(ts,tF-.1,tF+.2)));X.strokeStyle=WP;X.lineWidth=5;X.beginPath();for(let x=550;x<=910;x+=4){const y=ry+351+Math.sin(x*.09-ts*18)*amp*Math.sin((x-540)/380*PI);x===550?X.moveTo(x,y):X.lineTo(x,y)}X.stroke();
 X.restore();
 // drengene på række + papfiguren (du) der vælter
 const base=1862;X.fillStyle=G4;X.fillRect(-40,base,W+80,10);
 for(let i=0;i<4;i++){const k=pop(ts,tT-.12+i*.07,.22);if(k<=0)continue;X.save();X.translate(150+i*200,base+(1-k)*420);guyF(0,0,.52,{seed:900+i*10,col:i%2?HTL:HT,cap:i===1,aL:.1,aR:-.1});X.restore()}
 const pk=pop(ts,tE-.1,.22);if(pk>0){const fall=ts>=tS-.04?eio(lin(ts,tS-.04,tS+.32)):0;X.save();X.translate(925,base+(1-pk)*420);X.rotate(fall*1.48);X.scale(1.3,1.3);
  fillP([[-20,0],[20,0],[8,-120],[-8,-120]],G3,1011,false);
  fillP([[-62,-30],[62,-30],[70,-170],[40,-200],[-40,-200],[-70,-170]],HTW,1012);circ(0,-236,40,HTW);
  X.fillStyle=RED;X.font='110px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('?',0,-112);X.restore()}}

// V3: "Hallo, vent – hallo, vent / Ryk dig lige, du kan ikk' pas' ind"
function hand(x,y,s,rot,flip){X.save();X.translate(x,y);X.rotate(rot);X.scale(s*(flip?-1:1),s);
 fillP([[-100,170],[100,170],[118,460],[-118,460]],HTD,1101);
 cut(1,{b:14,x:12,y:14});X.fillStyle=HTL;rrect(-112,-60,224,250,64);X.fill();
 [[-104,-206,48,200],[-48,-250,52,240],[10,-242,52,232],[66,-204,46,186]].forEach(([fx,fy,fw,fh])=>{rrect(fx,fy,fw,fh,24);X.fill()});
 X.save();X.translate(-112,50);X.rotate(.75);rrect(-26,-120,54,160,27);X.fill();X.restore();cut(0);
 X.strokeStyle='rgba(0,0,0,.28)';X.lineWidth=5;X.lineCap='round';X.beginPath();X.moveTo(-84,26);X.quadraticCurveTo(0,64,94,8);X.moveTo(-70,96);X.quadraticCurveTo(10,118,64,70);X.moveTo(-20,150);X.quadraticCurveTo(-40,60,-80,0);X.stroke();X.restore()}
function sStop(t,ts,lt){bg();const tV1=WT(7,1),tH2=WT(7,2),tV2=WT(7,3),tR=WT(8,0),tP=WT(8,6),tN=WT(8,7);
 // puslespillet
 const pk=pop(ts,tR-.2,.3);if(pk>0){X.save();X.translate(540,1560);X.scale(pk,pk);X.translate(-540,-1560);
  for(let i=0;i<3;i++)for(let j=0;j<2;j++){const x=150+i*260,y=1300+j*260;if(i===1&&j===1){X.fillStyle='#070707';rp([[x+6,y+6],[x+254,y+6],[x+254,y+254],[x+6,y+254]],1150,.6);X.fill();continue}
   X.fillStyle=(i+j)%2?HTW:HTL;cut(1,{b:6,x:6,y:6});rp([[x+6,y+6],[x+254,y+6],[x+254,y+254],[x+6,y+254]],1151+i*3+j,.6);X.fill();
   if(i<2){X.beginPath();X.arc(x+258,y+130,34,0,TAU);X.fill()}if(j<1){X.beginPath();X.arc(x+130,y+258,34,0,TAU);X.fill()}cut(0)}
  X.restore()}
 // trekanten der ikke passer
 if(ts>=tR){let x=540,y=980,r=0;const hov=Math.sin(ts*9)*14;
  if(ts<tP-.12){x=lerp(1250,540,eo(lin(ts,tR,tR+.4)));y=1000+hov;r=Math.sin(ts*5)*.15}
  else if(ts<tN){const k=eio(lin(ts,tP-.12,tP+.05));y=lerp(1000,1420,k);r=lerp(.1,0,k)}
  else{const k=lin(ts,tN,tN+.45);y=1420-Math.sin(PI*Math.min(1,k*1.3))*260+k*120;x=540+k*720;r=k*2.2}
  X.save();X.translate(x,y);X.rotate(r);fillP([[0,-150],[140,105],[-140,105]],REDP,1160,true,.6);X.restore()}
 // STOP-hænderne
 const out=ts>=tR?eio(lin(ts,tR,tR+.3)):0;
 if(ts>=tV1-.14){const k=eo(lin(ts,tV1-.14,tV1)),wig=ts>=tH2&&ts<tH2+.3?Math.sin((ts-tH2)*30)*.06:0;hand(lerp(-560,320,k)-out*760,1130,1.15,.2+wig,false)}
 if(ts>=tV2-.14){const k=eo(lin(ts,tV2-.14,tV2));hand(lerp(1640,770,k)+out*760,1060,1.15,-.22,true)}}

// V4: "Recidiv, resident / Stadig de samm' fra sandkassen" — dørtelefonen, kameraet panorerer ned til sandkassen
function kid(x,y,s,sd,o={}){guyF(x,y,s,{seed:sd,col:o.col||HTL,aL:o.aL??.3,aR:o.aR??-.3,cap:o.cap})}
function sDoorSand(t,ts,lt){bg();const tRc=WT(9,0),tRs=WT(9,1),tSt=WT(10,0),tSa=WT(10,2),tSk=WT(10,4);
 const py=-1660*eio(lin(ts,16.2,16.72));X.save();X.translate(0,py);
 // dørtelefon
 fillP([[300,800],[780,800],[780,1600],[300,1600]],HT,1201);
 X.fillStyle=G4;for(let i=0;i<6;i++)X.fillRect(390,850+i*22,300,9);
 for(let r=0;r<4;r++)for(let c=0;c<2;c++){const x=340+c*220,y=1030+r*135;const isR=r===2&&c===1;
  const lk=isR?pop(ts,tRs-.06,.2):0;
  if(lk>0)label('RESIDENT',x+92,y+66,48,RED,WP,-.04,1220);else{X.fillStyle=WP;rp([[x,y+36],[x+150,y+36],[x+150,y+86],[x,y+86]],1210+r*2+c,.4);X.fill();X.fillStyle=G3;X.fillRect(x+16,y+56,60+((r*3+c*5)%4)*16,10)}
  const press=isR&&ts>=tRc-.05&&ts<tRs?Math.max(0,Math.sin((ts-tRc+.05)*PI*7)):0;circ(x+186,y+60,22-press*4,isR&&lk>0?REDP:G4,false)}
 // fingeren der trykker igen og igen (recidiv)
 if(ts>=tRc-.2&&ts<tRs+.3){const k=eo(lin(ts,tRc-.2,tRc)),press=ts<tRs?Math.max(0,Math.sin((ts-tRc+.05)*PI*7)):0,o2=eio(lin(ts,tRs,tRs+.3));X.save();X.translate(lerp(1200,820,k)-press*30+o2*500,1360);fillP([[0,-30],[400,-60],[420,70],[0,40]],HTD,1230);fillP([[-150,-24],[10,-34],[12,30],[-150,26]],G3,1231);circ(-150,1,27,G3,false);X.restore()}
 // sandkassen (ligger 1060 længere nede)
 const SY=1500;fillP([[110,1430+SY],[970,1430+SY],[1050,1830+SY],[30,1830+SY]],HTD,1240,true,1.4);
 X.fillStyle=HTL;rp([[160,1462+SY],[920,1462+SY],[990,1800+SY],[90,1800+SY]],1241,2.4);X.fill();
 X.fillStyle='rgba(0,0,0,.15)';const r0=R(1242);for(let i=0;i<60;i++){X.beginPath();X.arc(140+r0()*820,1480+SY+r0()*300,2+r0()*4,0,TAU);X.fill()}
 // sandslot + spand + skovl
 fillP([[640,1640+SY],[820,1640+SY],[820,1540+SY],[800,1540+SY],[800,1520+SY],[775,1520+SY],[775,1540+SY],[752,1540+SY],[752,1500+SY],[708,1500+SY],[708,1540+SY],[685,1540+SY],[685,1520+SY],[660,1520+SY],[660,1540+SY],[640,1540+SY]],G1,1250);
 X.fillStyle=REDP;X.fillRect(728,1450+SY,4,52);X.beginPath();X.moveTo(732,1452+SY);X.lineTo(770,1464+SY);X.lineTo(732,1476+SY);X.fill();
 fillP([[200,1600+SY],[300,1600+SY],[288,1700+SY],[212,1700+SY]],G2,1251);X.strokeStyle=G2;X.lineWidth=6;X.beginPath();X.arc(250,1600+SY,48,PI,TAU);X.stroke();
 X.save();X.translate(880,1700+SY);X.rotate(.5);fillP([[-8,-150],[8,-150],[8,0],[-8,0]],G2,1252,false);fillP([[-36,0],[36,0],[30,70],[-30,70]],G1,1253);X.restore();
 // de to venner: små -> store (stadig de samme)
 const gk=bk(lin(ts,tSk-.06,tSk+.2));[[420,0],[560,1]].forEach(([x,i])=>{const k=pop(ts,tSt-.05+i*.08,.22);if(k<=0)return;const s=lerp(.26,.5,ts>=tSk-.06?gk:0)*k;
  kid(x,1720+SY,s,1260+i*20,{col:i?HT:HTL,cap:i===0,aL:ts>=tSa?.9:.3,aR:ts>=tSa?-.9:-.3})});
 X.restore()}

// V5: "B.O, ah, B.O, ah / Se, din' drenge er forrest i klassen"
function desk(x,y,s){X.save();X.translate(x,y);X.scale(s,s);fillP([[-110,-40],[110,-40],[124,0],[-124,0]],HT,1301,true,.5);X.fillStyle=G3;X.fillRect(-100,0,16,110);X.fillRect(84,0,16,110);X.restore()}
function pupil(x,y,s,hand,sd){X.save();X.translate(x,y);X.scale(s,s);fillP([[-80,0],[80,0],[70,-110],[-70,-110]],sd%2?HTL:HT,sd);circ(0,-160,52,G3);
 if(hand>0){X.save();X.translate(60,-100);X.rotate(lerp(.9,-.25,hand));fillP([[-14,0],[14,0],[12,-170],[-12,-170]],sd%2?HTL:HT,sd+1,false);circ(0,-180,18,G3,false);X.restore()}X.restore()}
function sBO(t,ts,lt){bg();const tB1=WT(11,0),tA1=WT(11,1),tB2=WT(11,2),tSe=WT(12,0),tF=WT(12,4),tK=WT(12,6);
 const z=eio(lin(ts,tSe-.1,tSe+.3));
 // klassen kommer frem
 if(z>0){X.save();X.globalAlpha=z;
  fillP([[110,790],[970,790],[970,1190],[110,1190]],G4,1310,true,.8);X.strokeStyle='rgba(236,235,230,.12)';X.lineWidth=24;X.lineCap='round';const r=R(1311);for(let i=0;i<6;i++){X.beginPath();X.moveTo(160+r()*300,840+r()*300);X.lineTo(500+r()*400,850+r()*300);X.stroke()}
  X.fillStyle=G2;X.fillRect(110,1190,860,16);
  if(ts>=tK-.04){const q=eo(lin(ts,tK-.04,tK+.2));X.strokeStyle=WP;X.lineWidth=9;X.beginPath();X.moveTo(260,1130);X.lineTo(260+560*q,1124);X.stroke()}
  X.restore();
  const rows=[[1330,.55,[300,540,780]],[1500,.72,[250,540,830]],[1700,.95,[200,540,880]]];
  rows.forEach(([y,s,xs],ri)=>xs.forEach((x,i)=>{const k=pop(ts,tSe+.05+ri*.06+i*.03,.2);if(k<=0)return;const hk=ri===2?eo(lin(ts,tF-.1,tF+.12)):0;pupil(x,y-36*s+(1-k)*200,s*k,hk,1320+ri*10+i);desk(x,y+(1-k)*200,s*k)}))}
 // B . O (løsesums-bogstaver) -> skrumper op på tavlen
 const L=[['B',330,1180,-.08,WP,INK,360,0],['.',520,1300,.1,WP,INK,170,.1],['O',730,1170,.07,RED,WP,360,.2]];
 L.forEach(([c,x,y,r,b,f,s,dt],i)=>{const k=pop(ts,tB1-.04+dt,.16);if(k<=0)return;const p2=ts>=tB2-.04+dt?1+.12*Math.exp(-(ts-(tB2-.04+dt))*6):1,rr=ts>=tB2-.04+dt?-r*1.2:r;
  const sz=s*k*p2*lerp(1,.42,z),px=lerp(x,lerp(400,680,i/2),z),pyy=lerp(y,1000,z);label(c,px,pyy+(c==='.'?0:sz*.3),sz,b,f,rr,1330+i)})}

// V6: "Og jeg' spændt, som en student / Ja, jeg får, så hatten passer" — studenterhuen
function studHat(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 cut(1,{b:10,x:8,y:10});X.fillStyle=HTW;X.beginPath();X.moveTo(-190,0);X.bezierCurveTo(-200,-130,-60,-170,10,-168);X.bezierCurveTo(120,-166,210,-120,190,0);X.closePath();X.fill();cut(0);
 X.strokeStyle='rgba(0,0,0,.2)';X.lineWidth=4;X.beginPath();X.moveTo(-120,-20);X.quadraticCurveTo(-20,-150,80,-150);X.stroke();
 X.fillStyle=REDP;rp([[-192,-6],[192,-6],[192,44],[-192,44]],1401,.3);X.fill();
 X.fillStyle=INK;X.beginPath();X.moveTo(-160,40);X.quadraticCurveTo(-30,120,150,40);X.closePath();X.fill();
 circ(0,18,22,WP,false);X.fillStyle=RED;X.fillRect(-16,4,32,28);X.fillStyle=WP;X.fillRect(-16,15,32,6);X.fillRect(-6,4,6,28);X.restore()}
function sHat(t,ts,lt){bg();const tSp=WT(13,2),tSt=WT(13,5),tHa=WT(14,4),tP=WT(14,5);
 // konfetti-lapper efter "student"
 if(ts>=tSt-.05){const r=R(1410);for(let i=0;i<34;i++){const t0=tSt-.05+r()*.3,q=ts-t0;if(q<0)continue;const x=r()*W,y=-60+q*(260+r()*240)+r()*300,a=q*(3+r()*5);X.save();X.translate(x+Math.sin(q*4+i)*30,y);X.rotate(a);X.fillStyle=i%5===0?REDP:i%2?HTW:HTL;X.fillRect(-14,-8,28,16);X.restore()}}
 // små huer i luften
 if(ts>=tSt-.08){[[230,0],[850,1],[420,2]].forEach(([x,i])=>{const q=ts-(tSt-.08+i*.06);if(q<0)return;const y=1100-Math.sin(Math.min(q*1.6,PI*.5))*360+Math.max(0,q-1)*200;studHat(x,y,.38,q*(i%2?5:-4))})}
 // busten
 X.save();const bo=FIN.bounce(TNOW-B0,BEAT*2,.02);X.translate(540,1920);X.scale(bo.sx,bo.sy);X.translate(-540,-1920);
 fillP([[130,1980],[170,1640],[290,1540],[430,1500],[650,1500],[790,1540],[910,1640],[950,1980]],HTL,1420);
 X.fillStyle=HTL;cut(1);X.beginPath();X.ellipse(540,1508,150,40,0,0,TAU);X.fill();cut(0);
 fillP([[470,1380],[610,1380],[618,1510],[462,1510]],G3,1421,false);
 X.fillStyle=G3;cut(1,{b:10,x:10,y:10});X.beginPath();X.ellipse(540,1290,150,178,0,0,TAU);X.fill();cut(0);
 X.beginPath();X.ellipse(392,1300,22,40,0,0,TAU);X.ellipse(688,1300,22,40,0,0,TAU);X.fill();
 if(ts>=tP){X.strokeStyle=WP;X.lineWidth=12;X.lineCap='round';X.beginPath();X.arc(540,1320,60,.2*PI,.8*PI);X.stroke()}
 X.restore();
 // huen: kastes op på "spændt", svæver, lander på "passer"
 if(ts>=tSp-.1){let x,y,r,s=.95;const hy=1290-178+36;
  if(ts<tHa){const q=eo(lin(ts,tSp-.1,tSp+.45));x=lerp(980,560,q);y=lerp(2100,820,q)+Math.sin(ts*4)*16;r=lerp(2.4,0,q)+Math.sin(ts*5)*.12}
  else if(ts<tP){const q=eio(lin(ts,tHa,tP));x=lerp(560,540,q);y=lerp(820+Math.sin(tHa*4)*16,hy,q);r=lerp(Math.sin(tHa*5)*.12,-.04,q)}
  else{x=540;y=hy;r=-.04;s=.95*(ts<tP+.18?1+.06*Math.sin(PI*lin(ts,tP,tP+.18)):1)}
  studHat(x,y,s,r)}}

// V7: "Orale, orale / Man sku' tro, jeg' mexicaner" — passet med stempler
function sPass(t,ts,lt){bg();const tO1=WT(15,0),tO2=WT(15,1),tMx=WT(16,4);const op=eo(lin(ts,24.0,24.2));
 X.save();X.translate(540,1300);X.rotate(-.04);X.translate(-540,-1300);
 fillP([[120,940],[960,940],[960,1660],[120,1660]],HTK,1501,true,.6);
 // venstre side (fold ud)
 X.save();X.translate(540,0);X.scale(lerp(-.05,1,op),1);X.translate(-540,0);fillP([[146,962],[538,962],[538,1638],[146,1638]],HTW,1502,false,.4);
 X.fillStyle=G3;X.font='34px Anton';X.textAlign='left';X.fillText('PAS · PASSPORT',180,1020);
 fillP([[184,1060],[364,1060],[364,1290],[184,1290]],G2,1503,false,.3);circ(274,1150,44,G4,false);X.fillStyle=G4;X.beginPath();X.ellipse(274,1290,74,64,0,PI,TAU);X.fill();
 X.fillStyle=G1;for(let i=0;i<6;i++)X.fillRect(390,1080+i*36,110-(i%3)*20,12);
 X.fillStyle=G3;X.font='30px Anton';for(let i=0;i<2;i++)X.fillText('P<DNK<<<<<<<<<<<<<<<<<'.slice(0,22),180,1560+i*40);X.restore();
 fillP([[542,962],[934,962],[934,1638],[542,1638]],HTW,1504,false,.4);
 X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=4;X.beginPath();X.moveTo(540,962);X.lineTo(540,1638);X.stroke();
 stamp('¡ÓRALE!',740,1140,70,RED,-.16,pop(ts,tO1-.04,.14));
 stamp('¡ÓRALE!',730,1420,64,INK,.14,pop(ts,tO2-.04,.14));
 X.restore();
 stamp('MÉXICO?',560,1370,96,RED,-.1,pop(ts,tMx-.05,.16),{round:true})}

// V8: "Bror, jeg' træt, bror, jeg' træt / Du må undskylde, hvis jeg gaber" — det trætte øje og munden der gaber
function sTired(t,ts,lt){bg();const tT1=WT(17,2),tT2=WT(17,5),tU=WT(18,2),tG=WT(18,5);
 eyeStrip(EYE_Y-40,{rot:.012,seed:53});
 const d=ts<tT1?.12:ts<tT2?lerp(.12,.5,eo(lin(ts,tT1-.05,tT1+.2))):ts<tU?lerp(.5,.82,eo(lin(ts,tT2-.05,tT2+.2))):ts<tG-.2?lerp(.82,.35,eo(lin(ts,tU-.05,tU+.2))):lerp(.35,.96,eo(lin(ts,tG-.2,tG+.15)));
 X.save();X.beginPath();X.rect(-40,EYE_Y-60,W+80,380);X.clip();eyelid(648,EYE_Y-40+218-175*(1-d),0,{closed:false,seed:63});X.restore();
 const g=eio(lin(ts,tG-.18,tG+.22));lipsStrip(1190,g*190,{h:560,oy:0});
 // Z'er
 if(ts>=tT2){for(let i=0;i<4;i++){const t0=tT2+i*.55,q=lin(ts,t0,t0+1.4);if(ts<t0||q>=1)continue;X.save();X.globalAlpha=1-q*q;label('Z',840-i*30+Math.sin(q*6+i)*24,1260-q*520,lerp(110,210,q),i%2?WP:HTL,INK,(i%2?.2:-.2),1600+i);X.restore()}}}

// V9: "Noahs ark, fucking art / Folk, de troede ikk', jeg var dansker"
function wave(y,amp,ph,col,sd){X.fillStyle=col;cut(1,{b:8,x:0,y:-6});X.beginPath();X.moveTo(-60,H+60);for(let x=-60;x<=W+60;x+=20)X.lineTo(x,y+Math.sin(x*.012+ph)*amp+Math.sin(x*.031+ph*1.7)*amp*.35);X.lineTo(W+60,H+60);X.closePath();X.fill();cut(0)}
function giraffe(x,y,s,sd,ph){X.save();X.translate(x,y);X.scale(s,s);X.rotate(Math.sin(ph)*.06);fillP([[-16,0],[16,0],[12,-220],[-10,-220]],G1,sd,false);
 fillP([[-12,-210],[40,-232],[70,-214],[64,-196],[10,-190]],G1,sd+1);X.fillStyle=G3;[[0,-60],[4,-120],[-4,-170],[30,-212]].forEach(([a,b])=>{X.beginPath();X.arc(a,b,7,0,TAU);X.fill()});X.fillRect(-6,-250,4,22);X.fillRect(6,-252,4,24);X.restore()}
function elephant(x,y,s,sd,ph){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=G2;cut(1);X.beginPath();X.ellipse(0,0,60,52,0,0,TAU);X.ellipse(-56,-4,30,44,-.3,0,TAU);X.fill();cut(0);
 X.strokeStyle=G2;X.lineWidth=22;X.lineCap='round';X.beginPath();X.moveTo(40,20);X.quadraticCurveTo(90,60+Math.sin(ph)*10,70,100);X.stroke();X.fillStyle=INK;X.beginPath();X.arc(20,-14,6,0,TAU);X.fill();X.restore()}
function flag(x,y,s,ts,k){if(k<=0)return;X.save();X.translate(x,y);X.scale(k*s,k*s);X.strokeStyle=G1;X.lineWidth=8;X.beginPath();X.moveTo(0,0);X.lineTo(0,-280);X.stroke();
 const fw=190,fh=130;X.save();X.translate(0,-280);cut(1,{b:6,x:6,y:6});X.beginPath();for(let i=0;i<=10;i++){const u=i/10;X.lineTo(u*fw,Math.sin(u*4-ts*9)*10*u)}for(let i=10;i>=0;i--){const u=i/10;X.lineTo(u*fw,fh+Math.sin(u*4-ts*9)*10*u)}X.closePath();X.fillStyle=REDP;X.fill();cut(0);
 X.fillStyle=WP;X.beginPath();const vx=.36*fw,bw=22;for(let i=0;i<=10;i++){const u=i/10;X.lineTo(u*fw,fh/2-bw/2+Math.sin(u*4-ts*9)*10*u)}for(let i=10;i>=0;i--){const u=i/10;X.lineTo(u*fw,fh/2+bw/2+Math.sin(u*4-ts*9)*10*u)}X.closePath();X.fill();
 X.beginPath();const o=Math.sin(.36*4-ts*9)*10*.36;X.rect(vx-bw/2,o-2,bw,fh+4);X.fill();X.restore();X.restore()}
function sArk(t,ts,lt){bg();const tA=WT(19,1),tArt=WT(19,3),tF=WT(20,0),tD=WT(20,6);
 // fugle-par
 for(let i=0;i<2;i++){const x=((ts*120+i*90)%1300)-100,y=880+i*40+Math.sin(ts*3+i)*16,f=Math.sin(ts*14+i)*18;X.strokeStyle=WP;X.lineWidth=6;X.lineCap='round';X.beginPath();X.moveTo(x-30,y-f);X.lineTo(x,y);X.lineTo(x+30,y-f);X.stroke()}
 wave(1540,26,ts*2.2,HTL,1701);
 const ak=ts<tA-.1?0:bk(lin(ts,tA-.1,tA+.25)),ay=lerp(1760,1500,ak)+Math.sin(ts*2.6)*12,ar=Math.sin(ts*2)*.025;
 X.save();X.translate(540,ay);X.rotate(ar);X.translate(-540,-ay);
 giraffe(420,ay-270,1,1710,ts*2);giraffe(486,ay-262,.9,1712,ts*2+1);
 fillP([[300,ay-300],[790,ay-300],[760,ay-250],[330,ay-250]],G4,1720);
 fillP([[340,ay-256],[750,ay-256],[750,ay-90],[340,ay-90]],HTL,1721);
 X.fillStyle=HTK;[380,600].forEach(x=>X.fillRect(x,ay-220,110,90));
 elephant(445,ay-160,.62,1730,ts*3);elephant(655,ay-160,.58,1732,ts*3+1);
 X.fillStyle=HT;cut(1,{b:10,x:8,y:10});X.beginPath();X.moveTo(120,ay-110);X.lineTo(960,ay-110);X.quadraticCurveTo(900,ay+90,760,ay+110);X.lineTo(320,ay+110);X.quadraticCurveTo(180,ay+90,120,ay-110);X.closePath();X.fill();cut(0);
 X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=4;for(let i=0;i<4;i++){X.beginPath();X.moveTo(150+i*14,ay-70+i*44);X.lineTo(930-i*14,ay-70+i*44);X.stroke()}
 flag(545,ay-300,1,ts,pop(ts,tD-.06,.24));
 X.restore();
 wave(1640,30,ts*2.6+1,HT,1702);wave(1760,34,ts*3+2,HTD,1703);
 // guldrammen = kunst
 const fk=ts<tArt-.12?0:eo(lin(ts,tArt-.12,tArt));if(fk>0){const fy=lerp(-1100,0,fk);X.save();X.translate(0,fy);X.lineJoin='miter';
  X.fillStyle=HTL;cut(1,{b:16,x:10,y:14});X.beginPath();X.rect(60,820,960,1060);X.rect(140,900,800,900);X.fill('evenodd');cut(0);
  X.strokeStyle=G2;X.lineWidth=6;X.strokeRect(84,844,912,1012);X.strokeRect(130,890,820,920);X.strokeStyle=WP;X.lineWidth=3;X.strokeRect(106,866,868,968);
  [[100,860],[980,860],[100,1840],[980,1840]].forEach(([x,y])=>{circ(x,y,30,G1,false);circ(x,y,14,G2,false)});
  X.restore()}
 // folk der kigger
 if(ts>=tF-.1){[[170,0],[400,1],[650,2],[900,3]].forEach(([x,i])=>{const k=pop(ts,tF-.1+i*.06,.24);if(k<=0)return;const y=1980-k*170;X.fillStyle=i%2?HTD:G3;cut(1);X.beginPath();X.ellipse(x,y,70,84,0,0,TAU);X.fill();X.beginPath();X.ellipse(x,y+150,150,90,0,0,TAU);X.fill();cut(0)})}}

// V10: "Holder hovedet i min' handsker / Altid gjort, hva' der pas' mig" — røde boksehandsker
function glove(x,y,s,rot,flip){X.save();X.translate(x,y);X.rotate(rot);X.scale(s*(flip?-1:1),s);
 fillP([[-80,110],[80,110],[84,230],[-84,230]],WP,1801,true,.4);X.strokeStyle=INK;X.lineWidth=5;for(let i=0;i<4;i++){X.beginPath();X.moveTo(-30,128+i*24);X.lineTo(30,140+i*24);X.moveTo(30,128+i*24);X.lineTo(-30,140+i*24);X.stroke()}
 X.fillStyle=REDP;cut(1,{b:12,x:10,y:12});X.beginPath();X.ellipse(0,-10,118,140,0,0,TAU);X.fill();X.beginPath();X.ellipse(-96,40,46,78,.5,0,TAU);X.fill();cut(0);
 X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=5;X.beginPath();X.moveTo(-60,30);X.quadraticCurveTo(-90,-60,-40,-110);X.stroke();
 X.save();X.globalAlpha=.25;X.fillStyle=WP;X.beginPath();X.ellipse(30,-70,40,60,-.5,0,TAU);X.fill();X.restore();X.restore()}
function sGloves(t,ts,lt){bg();const tHv=WT(21,1),tHs=WT(21,4),J=[WT(22,1),WT(22,4),WT(22,5)];
 const duck=ts>=tHv-.1?eo(lin(ts,tHv-.1,tHv+.2))*40:0;
 X.save();const bo=FIN.bounce(TNOW-B0,BEAT*2,.02);X.translate(540,1920);X.scale(bo.sx,bo.sy);X.translate(-540,-1920);
 fillP([[110,1980],[160,1660],[300,1560],[440,1530],[640,1530],[780,1560],[920,1660],[970,1980]],HTD,1810);
 fillP([[480,1420],[600,1420],[606,1540],[474,1540]],G3,1811,false);
 X.fillStyle=G3;cut(1,{b:10,x:10,y:10});X.beginPath();X.ellipse(540,1300+duck,140,166,0,0,TAU);X.fill();cut(0);
 X.restore();
 // handskerne: op i garde på "handsker", jab på "gjort", "pas'", "mig"
 const up=eo(lin(ts,tHs-.45,tHs));
 const jab=(i)=>{const t0=J[i];if(ts<t0-.06||ts>t0+.26)return 0;return ts<t0?eo(lin(ts,t0-.06,t0)):1-eio(lin(ts,t0,t0+.26))};
 const jL=Math.max(jab(1),jab(2)),jR=Math.max(jab(0),jab(2));
 const gy=lerp(2200,1260,up)+Math.sin((TNOW-B0)/(BEAT*2)*PI)*10;
 glove(lerp(330,470,jL),lerp(gy,1180,jL),lerp(1,1.7,jL),lerp(-.25,0,jL),false);
 glove(lerp(750,610,jR),lerp(gy+20,1200,jR),lerp(1,1.7,jR),lerp(.25,0,jR),true);
 // fartstreger ved jab
 const jj=Math.max(jL,jR);if(jj>.5){X.save();X.strokeStyle=WP;X.globalAlpha=(jj-.5)*1.4;X.lineWidth=6;for(let i=0;i<10;i++){const a=i/10*TAU;X.beginPath();X.moveTo(540+Math.cos(a)*330,1200+Math.sin(a)*330);X.lineTo(540+Math.cos(a)*470,1200+Math.sin(a)*470);X.stroke()}X.restore()}}

// V11: "Ung 22-00'er / Stilet, det' fra gulv op" — 2200-skiltet og stilen der scannes fra gulvet og op
function s2200(t,ts,lt){bg();const tU=WT(23,0),tN=WT(23,1),tS=WT(24,0),tOp=WT(24,4);
 const pk=pop(ts,tU-.1,.24);if(pk>0){X.save();X.translate(540,950);X.scale(pk,pk);X.rotate(-.03);X.translate(-540,-950);
  fillP([[150,790],[930,790],[930,1110],[150,1110]],HTW,1901,true,.5);X.strokeStyle=INK;X.lineWidth=10;X.strokeRect(176,814,728,272);
  [[200,816],[880,816],[200,1084],[880,1084]].forEach(([x,y])=>circ(x,y,9,G2,false));
  X.fillStyle=G3;X.font='40px Anton';X.textAlign='center';X.fillText('KØBENHAVN N',540,1068);X.restore()}
 ['2','2','0','0'].forEach((c,i)=>{const k=pop(ts,tN-.16+i*.09,.14);if(k<=0)return;const st=[[INK,WP],[WP,INK],[RED,WP],[INK,WP]][i];label(c,300+i*160,985,180*k,st[0],st[1],[-.08,.06,-.04,.09][i],1910+i)});
 // gulvet + figuren der afsløres nedefra
 X.fillStyle=G4;X.fillRect(-40,1878,W+80,12);
 if(ts>=tS-.06){const ry=lerp(1890,1150,eio(lin(ts,tS-.06,tOp+.06)));X.save();X.beginPath();X.rect(-40,ry,W+80,H);X.clip();guyF(540,1880,.95,{seed:1920,cap:true,aL:.12,aR:-.12,col:HTL});X.restore();
  if(ts<tOp+.2){X.save();X.globalAlpha=.9*(1-lin(ts,tOp,tOp+.2));X.fillStyle=WP;X.fillRect(140,ry-4,800,8);X.globalAlpha*=.3;X.fillRect(140,ry-30,800,60);X.restore()}}}

// V12: "Skyndt' mig ud af døren, for jeg hørt', de ventede på mig, yeah"
function sDoor(t,ts,lt){bg();const tSk=WT(25,0),tD=WT(25,4),tV=WT(25,9),tY=WT(25,12);const fy=1700;
 const dk=eio(lin(ts,tD-.1,tD+.15));
 fillP([[350,940],[730,940],[730,fy],[350,fy]],HTD,2001);
 X.fillStyle=HTW;X.fillRect(380,970,320,fy-970);
 if(dk>0){X.save();X.globalAlpha=.4*dk;X.fillStyle=HTW;X.beginPath();X.moveTo(380,fy);X.lineTo(700,fy);X.lineTo(1000,1950);X.lineTo(160,1950);X.closePath();X.fill();X.restore()}
 X.fillStyle=G4;X.fillRect(-40,fy,W+80,10);
 // figuren løber ud
 if(ts>=tD){const k=lin(ts,tD,tD+.9);X.save();if(k<.2){X.beginPath();X.rect(0,0,W,fy+4);X.clip()}guyS(lerp(540,940,k),lerp(fy,1900,eo(k)),lerp(.5,.85,k),ts*16,{seed:2010,cap:true});X.restore()}
 // døren (svinger op mod os)
 const rat=ts>=tSk&&ts<tD-.1?jit(3,5):0,dw=lerp(320,-70,dk);X.save();X.translate(380+rat,0);
 X.fillStyle=HTL;cut(1,{b:10,x:dk>0?-10:8,y:8});X.beginPath();X.moveTo(0,970);X.lineTo(dw,970-dk*40);X.lineTo(dw,fy+dk*40);X.lineTo(0,fy);X.closePath();X.fill();cut(0);
 if(dk<.5){X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=5;X.strokeRect(30,1010,dw-60,260);X.strokeRect(30,1330,dw-60,320);circ(dw-34,1340,14,G2,false)}X.restore();
 // dem der venter
 const ppl=[[90,0],[250,1],[410,2],[560,3],[720,4],[880,5],[1020,6]];
 ppl.forEach(([x,i])=>{const k=pop(ts,tV-.1+(i%3)*.05,.24);if(k<=0)return;const y=2010-k*330+((i*37)%3)*18,hy=ts>=tY?Math.sin((ts-tY)*14+i)*8:0,c=i%2?HT:G2;
  X.save();X.translate(x,y+hy);X.scale(1.25,1.25);X.fillStyle=c;cut(1);X.beginPath();X.ellipse(0,0,58,68,0,0,TAU);X.fill();X.beginPath();X.ellipse(0,140,130,90,0,0,TAU);X.fill();
  [-1,1].forEach(sd=>{X.save();X.translate(sd*90,90);X.rotate(sd*.35);X.fillRect(-18,-190,36,190);X.beginPath();X.arc(0,-196,24,0,TAU);X.fill();X.restore()});cut(0);X.restore()})}

// C1: "Okay, tænk på de dage, hvor vi ikk' tjent' penge" — kalenderen river dage af, tom tegnebog med møl
function calPage(x,y,n,sd){fillP([[x,y],[x+300,y],[x+300,y+330],[x,y+330]],HTW,sd,true,.5);X.fillStyle=RED;X.fillRect(x,y,300,70);X.fillStyle=WP;X.font='44px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(['MAN','TIRS','ONS','TORS','FRE','LØR','SØN'][n%7],x+150,y+38);
 X.fillStyle=INK;X.font='180px Anton';X.fillText(String(n),x+150,y+212)}
function moth(x,y,s,ph){X.save();X.translate(x,y);X.scale(s,s);const f=.4+.6*Math.abs(Math.sin(ph));X.fillStyle=G1;X.save();X.scale(f,1);X.beginPath();X.ellipse(-46,-14,50,32,-.5,0,TAU);X.ellipse(46,-14,50,32,.5,0,TAU);X.ellipse(-34,22,30,22,.6,0,TAU);X.ellipse(34,22,30,22,-.6,0,TAU);X.fill();X.restore();
 X.fillStyle=G3;X.beginPath();X.ellipse(0,0,10,36,0,0,TAU);X.fill();X.strokeStyle=G3;X.lineWidth=3;X.beginPath();X.moveTo(-4,-34);X.lineTo(-20,-60);X.moveTo(4,-34);X.lineTo(20,-60);X.stroke();X.restore()}
function sBroke(t,ts,lt){bg();const tT=WT(26,1),tDa=WT(26,4),tI=WT(26,7),tP=WT(26,9);
 // kalender
 X.fillStyle=INK;X.fillRect(150,792,320,30);[200,420].forEach(x=>circ(x,800,14,G2,false));
 const nf=Math.max(0,Math.min(9,Math.floor((ts-(tT-.1))/.15)));calPage(160,820,1+nf+1,2101);
 if(ts>=tT-.1&&nf<9){const q=((ts-(tT-.1))/.15)%1;X.save();X.translate(160,820);X.translate(150*q*-1,-260*q);X.rotate(-.9*q);X.globalAlpha=1-q*.6;calPage(0,0,1+nf,2102);X.restore()}else if(ts<tT-.1)calPage(160,820,1,2102);
 // tegnebogen
 const ok=eio(lin(ts,tI-.1,tI+.2));X.save();X.translate(560,1520);X.rotate(-.05);
 fillP([[-230,-20],[230,-20],[230,170],[-230,170]],HTD,2110);
 X.fillStyle=HTK;rp([[-210,-10],[210,-10],[210,150],[-210,150]],2111,.4);X.fill();
 X.strokeStyle='rgba(236,235,230,.25)';X.lineWidth=3;[0,40,80].forEach(dy=>X.strokeRect(-180,dy,150,30));
 const fh=lerp(190,-170,ok);X.fillStyle=HT;cut(1,{b:10,x:8,y:10});X.beginPath();X.moveTo(-230,-20);X.lineTo(230,-20);X.lineTo(230-ok*6,-20+fh);X.lineTo(-230+ok*6,-20+fh);X.closePath();X.fill();cut(0);
 X.strokeStyle=WP;X.setLineDash([12,10]);X.lineWidth=3;X.beginPath();X.moveTo(-210,-20+fh*.92);X.lineTo(210,-20+fh*.92);X.stroke();X.setLineDash([]);X.restore();
 // møllet flyver ud + støv
 if(ts>=tP-.15){const q=lin(ts,tP-.15,tP+.95);moth(560+q*260+Math.sin(q*9)*60,1460-q*600,1.6,ts*22);
  const r=R(2120);for(let i=0;i<18;i++){const a=r()*PI+PI,d=q*(80+r()*200);X.save();X.globalAlpha=(1-q)*.7;X.fillStyle=G1;X.beginPath();X.arc(560+Math.cos(a)*d,1480+Math.sin(a)*d,3+r()*5,0,TAU);X.fill();X.restore()}}}

// C2: "Hvor vi stadig sov længe / La' instinkt kick ind" — solen står højt, Z'er, lynet slår ned, han sætter sig op
function alarm(x,y,s,ring,ts){X.save();X.translate(x+(ring?Math.sin(ts*90)*6:0),y);X.scale(s,s);[-1,1].forEach(sd=>{X.save();X.rotate(sd*.5);circ(0,-92,30,G2,false);X.restore()});
 circ(0,0,80,G4);circ(0,0,66,HTW,false);X.strokeStyle=INK;X.lineWidth=7;X.lineCap='round';const a=ts*(ring?0:9);X.beginPath();X.moveTo(0,0);X.lineTo(Math.sin(a)*48,-Math.cos(a)*48);X.moveTo(0,0);X.lineTo(Math.sin(a/12)*30,-Math.cos(a/12)*30);X.stroke();
 if(ring){X.strokeStyle=WP;X.lineWidth=6;[-1,1].forEach(sd=>{for(let i=0;i<3;i++){X.beginPath();X.arc(0,-10,110+i*26,sd>0?-.5:PI-.5+.0,sd>0?.5:PI+.5);X.stroke()}})}X.restore()}
function bolt(k){if(k<=0)return;X.save();X.globalAlpha=k;cut(1,{b:16,x:0,y:0,col:'rgba(224,54,44,.8)'});X.fillStyle=REDP;path([[560,640],[700,640],[610,960],[720,960],[520,1380],[570,1060],[460,1060]]);X.fill();cut(0);X.restore()}
function sSleep(t,ts,lt){bg();const tSv=WT(27,3),tL=WT(27,4),tIn=WT(28,1),tK=WT(28,2),tInd=WT(28,3);
 moonWin(820,930,{sun:lerp(1060,820,eio(lin(ts,45.05,tL+.4)))});
 X.fillStyle=G4;X.fillRect(-40,BEDY+170,W+80,10);
 bedBack(BEDX-30,BEDY);
 fillP([[880,1580],[1040,1580],[1040,1690],[880,1690]],HTD,2201);
 const sit=ts>=tInd-.08?bk(lin(ts,tInd-.08,tInd+.22)):0;X.save();X.translate(-30,0);sleeper(sit);X.restore();
 alarm(960,1500,.7,ts>=tK-.02,ts);
 // Z'er
 if(ts<tK){for(let i=0;i<5;i++){const t0=45.05+i*.42,q=lin(ts,t0,t0+1.3);if(ts<t0||q>=1)continue;X.save();X.globalAlpha=1-q*q;label('Z',BEDX+180+q*120+Math.sin(q*5+i)*20,BEDY-120-q*480,lerp(60,130,q),i%2?WP:HTL,INK,(i%2?.18:-.18),2210+i);X.restore()}}
 // instinkt: lynet
 bolt(ts>=tK-.08&&ts<tK+.35?1-lin(ts,tK+.15,tK+.35):0);
 if(ts>=tInd-.05){const q=lin(ts,tInd-.05,tInd+.4);if(q<1){X.save();X.strokeStyle=WP;X.globalAlpha=1-q;X.lineWidth=7;for(let i=0;i<8;i++){const a=-PI*.9+i*PI*.11;X.beginPath();X.moveTo(BEDX+400+Math.cos(a)*120,BEDY-340+Math.sin(a)*120);X.lineTo(BEDX+400+Math.cos(a)*(170+q*80),BEDY-340+Math.sin(a)*(170+q*80));X.stroke()}X.restore()}}}

// C4: titlen som revne fotostrimler (som thumbnailen) + outro
function sTitle(t,ts,lt){bg();const xo=t>=OUTX?eio(lin(t,OUTX,OUTX+.3)):0;
 const ek=eo(lin(ts,51.05,51.35)),mk2=eo(lin(ts,51.15,51.45));
 X.save();X.translate(lerp(-1200,0,ek)-xo*1300,0);eyeStrip(690,{rot:-.03,s:.94,seed:55});X.restore();
 X.save();X.translate(lerp(1200,0,mk2)+xo*1300,0);X.save();X.beginPath();X.rect(-100,1010,W+200,340);X.clip();lipsStrip(960,0,{h:420,seed:77});X.restore();X.restore();
 const lk=pop(ts,51.2,.2),wk=pop(ts,51.38,.22);
 X.save();X.translate(0,-xo*1400);
 if(lk>0)label('NOAH CARTER',520,1060,118*lk,WP,INK,-.04,2301);
 if(wk>0)label('winwin',650,1220,132*wk,RED,WP,.05,2302,`italic 700 ${Math.round(132*wk)}px Play7`);
 X.restore()}
// åbningsbilledet til loop-wipen
const opening=(t,ts)=>sEye(t,ts,ts,0);

const SCN=[[0,sEye0],[3.05,sBed],[6.05,sCompass],[9.05,sRadio],[12.05,sStop],[15.05,sDoorSand],[18.05,sBO],[21.05,sHat],[24.05,sPass],[27.05,sTired],[30.05,sArk],[33.05,sGloves],[36.05,s2200],[39.05,sDoor],[42.05,sBroke],[45.05,sSleep],[48.05,sEye1],[51.05,sTitle]];
// overgange: s = revne strimler, p = lodret push med smear, c = hårdt klip
const TRANS={1:'s',2:'p',3:'s',4:'c',5:'p',6:'c',7:'s',8:'p',9:'s',10:'p',11:'c',12:'s',13:'p',14:'s',15:'p',16:'s',17:'s'};
function sceneIdx(t){let i=0;while(i<SCN.length-1&&t>=SCN[i+1][0])i++;return i}

// ================= tekst (Anton + kursiv Playfair, nøgleord slammes, labels, gamle linjer grå/blur/op) =================
const TX=96;
// rækker: [y, [[ordindeks, stil, størrelse], ...]]  stil: A=Anton, I=kursiv, K=nøgleord (slam), r=rød, T=løsesums-label
const E0=[[0,[[300,[[0,'I',110],[1,'I',110],[2,'K',170]]],[490,[[3,'I',110],[4,'K',200]]]]],[0,[[300,[[5,'I',110],[6,'A',130]]],[540,[[7,'Kr',230]]]]]];
const L1=[[300,[[0,'A',120],[1,'A',120],[2,'I',120]]],[430,[[3,'A',130],[4,'I',120]]],[650,[[5,'K',250]]]];
const BSPEC=[
 ...E0,
 [1,L1],
 [2,[[300,[[0,'I',110],[1,'I',110],[2,'T',150]]],[480,[[3,'I',110],[4,'K',190]]],[620,[[5,'I',110],[6,'Ar',120]]]]],
 [3,[[300,[[0,'A',120],[1,'I',110],[2,'A',120]]],[480,[[3,'A',140],[4,'I',120],[5,'K',170]]]]],
 [4,[[300,[[0,'K',140]]],[480,[[1,'I',120],[2,'Kr',150]]]]],
 [5,[[300,[[0,'K',150]]],[470,[[1,'I',120],[2,'K',160]]]]],
 [6,[[300,[[0,'I',110],[1,'I',110],[2,'A',130]]],[430,[[3,'I',110],[4,'A',130],[5,'I',110]]],[620,[[6,'Tr',170]]]]],
 [7,[[300,[[0,'A',140],[1,'K',170]]],[500,[[2,'A',140],[3,'K',170]]]]],
 [8,[[300,[[0,'K',150],[1,'I',110],[2,'I',110]]],[430,[[3,'I',110],[4,'A',120],[5,'A',120]]],[630,[[6,'K',190],[7,'Kr',190]]]]],
 [9,[[300,[[0,'K',150]]],[490,[[1,'T',150]]]]],
 [10,[[300,[[0,'A',120],[1,'I',110],[2,'A',120],[3,'I',110]]],[500,[[4,'K',170]]]]],
 [11,[[300,[[0,'K',170],[1,'I',120]]],[500,[[2,'Kr',170],[3,'I',120]]]]],
 [12,[[300,[[0,'I',110],[1,'I',110],[2,'A',130],[3,'I',110]]],[470,[[4,'K',170],[5,'I',110]]],[650,[[6,'T',130]]]]],
 [13,[[300,[[0,'I',110],[1,'I',110],[2,'K',160]]],[470,[[3,'I',110],[4,'I',110],[5,'Kr',170]]]]],
 [14,[[300,[[0,'A',120],[1,'I',110],[2,'A',120]]],[430,[[3,'I',110],[4,'A',130]]],[620,[[5,'K',190]]]]],
 [15,[[310,[[0,'K',180]]],[510,[[1,'Kr',180]]]]],
 [16,[[300,[[0,'I',110],[1,'I',110],[2,'A',130],[3,'I',110]]],[480,[[4,'K',170]]]]],
 [17,[[300,[[0,'A',130],[1,'I',110],[2,'K',160]]],[490,[[3,'A',130],[4,'I',110],[5,'K',160]]]]],
 [18,[[300,[[0,'I',110],[1,'I',110],[2,'A',130]]],[430,[[3,'I',110],[4,'I',110]]],[630,[[5,'K',200]]]]],
 [19,[[300,[[0,'A',140],[1,'K',170]]],[490,[[2,'I',120],[3,'Tr',150]]]]],
 [20,[[300,[[0,'A',130],[1,'I',110],[2,'I',110],[3,'A',120]]],[430,[[4,'I',110],[5,'I',110]]],[630,[[6,'Kr',190]]]]],
 [21,[[300,[[0,'A',120],[1,'A',120]]],[430,[[2,'I',110],[3,'I',110]]],[630,[[4,'K',200]]]]],
 [22,[[300,[[0,'A',120],[1,'K',150]]],[460,[[2,'I',110],[3,'I',110],[4,'A',130],[5,'Ar',130]]]]],
 [23,[[310,[[0,'I',130]]],[540,[[1,'K',220]]]]],
 [24,[[300,[[0,'K',160],[1,'I',110]]],[470,[[2,'I',110],[3,'A',140],[4,'Kr',140]]]]],
 [25,[[300,[[0,'A',120],[1,'I',110],[2,'A',120]]],[460,[[3,'I',110],[4,'K',170]]]]],
 [25,[[300,[[5,'I',100],[6,'I',100],[7,'A',120],[8,'I',100]]],[460,[[9,'K',160],[10,'I',100]]],[600,[[11,'A',120],[12,'Ir',110]]]]],
 [26,[[300,[[0,'Ar',110]]],[450,[[1,'A',130],[2,'I',110],[3,'I',110],[4,'K',160]]]]],
 [26,[[300,[[5,'I',110],[6,'I',110],[7,'A',130],[8,'A',130]]],[520,[[9,'Tr',190]]]]],
 [27,[[300,[[0,'I',110],[1,'I',110],[2,'A',130]]],[480,[[3,'K',170],[4,'K',170]]]]],
 [28,[[300,[[0,'I',110],[1,'A',140]]],[500,[[2,'Kr',200],[3,'K',200]]]]],
 [29,E0[0][1]],[29,E0[1][1]],
 [30,L1],
 [31,[[300,[[0,'I',110],[1,'I',110],[2,'T',150]]],[480,[[3,'I',110],[4,'K',190],[5,'I',110]]]]]];
const fnt=it=>it.f==='I'?`italic ${it.s}px Play`:`${it.s}px Anton`;
let BLOCKS=[];
function layout(){X=M;BLOCKS=BSPEC.map(([li,rows])=>{const L=LY[li];if(!L)return null;const rws=rows.map(([y,its])=>{let items=its.map(([wi,st,s])=>{const w=L.w[wi];if(!w)return null;let txt=w[0].replace(/"/g,'');
   const it={t:w[1],s,f:st.includes('I')?'I':'A',key:st.includes('K'),lab:st.includes('T'),col:st.includes('r')?RED:null};it.w=it.f==='I'?txt.toLowerCase():txt.toUpperCase();return it}).filter(Boolean);
  const meas=()=>items.reduce((a,it,i)=>{X.font=fnt(it);return a+X.measureText(it.w).width+(it.lab?it.s*.34:0)+(i?it.s*.24:0)},0);let wd=meas();if(wd>W-TX-56){const k=(W-TX-56)/wd;items.forEach(it=>it.s=Math.floor(it.s*k))}
  return{y,items}});const t0=Math.min(...rws.flatMap(r=>r.items.map(i=>i.t)));return{t0:t0-.06,rows:rws}}).filter(Boolean);
 BLOCKS.forEach((b,i)=>{const nx=BLOCKS[i+1];b.t1=nx?nx.t0-.02:OUTX})}
const EXIT=.2;
function mixc(a,b,k){const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16));const A=h(a),C=h(b);return'rgb('+A.map((v,i)=>Math.round(lerp(v,C[i],k))).join(',')+')'}
let PAL=0;
function paintWord(it,x,y,age,ex,txt){txt=txt||it.w;const f=Math.floor(age*30+1e-4);let col=it.lab?(it.col?WP:INK):PAL?(it.col?RED:(it.f==='I'?G1:WP)):(it.col?RED2:(it.f==='I'?G4:INK));
 X.save();let sc=1,gh=[];if(it.key||it.lab){sc=[1.28,1.14,1.05][f]??1;gh=it.lab?[]:[[14,28,42,56],[9,18,27],[6],[]][f]??[]}else sc=[1.09,1.09,1.03,1.03][f]??1;
 if(ex>0){if(!it.lab)col=mixc(col.startsWith('#')?col:(PAL?WP:INK),PAL?'#6d6b67':'#8f8c86',cl(ex*2.5));X.globalAlpha=1-eo(ex);y-=70*eo(ex);X.filter=`blur(${(ex*11*SC).toFixed(1)}px)`}
 X.font=fnt(it);const w=X.measureText(txt).width;const cx=x+w/2,cy=y-it.s*.36;X.translate(cx,cy);X.scale(sc,sc);if((it.key||it.lab)&&f<2)X.rotate(-.025*(2-f));X.translate(-cx,-cy);
 if(it.lab){const s=it.s;X.save();X.translate(cx,cy);X.rotate(R(Math.round(it.t*100))()*.08-.04);strip(-w/2-s*.16,-s*.5,w+s*.32,s*.92,Math.round(it.t*100),it.col?REDP:HTW,{amp:Math.max(2,s*.03),sh:{b:8,x:6,y:8}});X.restore()}
 X.textAlign='left';X.textBaseline='alphabetic';
 gh.forEach((d,i)=>{X.save();X.globalAlpha*=.34-i*.07;X.fillStyle=PAL?(it.col?RED2:'#77756f'):(it.col?'#f08a80':'#9a978f');X.fillText(txt,x,y+d);X.restore()});
 if(!it.lab){X.shadowColor=PAL?'rgba(0,0,0,.7)':'rgba(0,0,0,.3)';X.shadowBlur=5*SC;X.shadowOffsetX=4*SC;X.shadowOffsetY=6*SC}X.fillStyle=col;X.fillText(txt,x,y);X.restore()}
function drawText(t){for(const b of BLOCKS){if(t<b.t0||t>=b.t1+EXIT)continue;const ex=t>=b.t1?(t-b.t1)/EXIT:0;
 for(const row of b.rows){let x=TX;row.items.forEach((it,i)=>{X.font=fnt(it);const w=X.measureText(it.w).width,pad=it.lab?it.s*.17:0;x+=pad;
  if(t>=it.t-.02)paintWord(it,x,row.y,t-it.t+.02,ex);
  const nx=row.items[i+1];x+=w+pad+it.s*(nx&&nx.f==='I'||it.f==='I'?.2:.24)})}}}

// ---------- outro (ikoner tegnet med paths, rækkerne kommer én ad gangen) ----------
function heartPath(cx,cy,s){X.beginPath();X.moveTo(cx,cy+s*.42);X.bezierCurveTo(cx-s*.1,cy+s*.32,cx-s*.56,cy+s*.02,cx-s*.5,cy-s*.26);X.bezierCurveTo(cx-s*.44,cy-s*.56,cx-s*.06,cy-s*.56,cx,cy-s*.28);X.bezierCurveTo(cx+s*.06,cy-s*.56,cx+s*.44,cy-s*.56,cx+s*.5,cy-s*.26);X.bezierCurveTo(cx+s*.56,cy+s*.02,cx+s*.1,cy+s*.32,cx,cy+s*.42);X.closePath()}
function oIcon(type,x,y){X.save();X.translate(x,y);cut(1);
 if(type==='heart'){X.fillStyle=REDP;heartPath(0,0,92);X.fill()}
 else if(type==='plus'){X.fillStyle=PAL?WP:INK;X.beginPath();X.arc(0,0,40,0,TAU);X.fill();cut(0);X.fillStyle=PAL?INK:WP;X.fillRect(-20,-5,40,10);X.fillRect(-5,-20,10,40)}
 else{X.fillStyle=PAL?WP:INK;rp([[-42,-32],[42,-32],[42,22],[-6,22],[-26,42],[-22,22],[-42,22]],121,.6);X.fill();cut(0);X.fillStyle=PAL?INK:WP;[-18,0,18].forEach(d=>X.fillRect(d-4,-9,8,8))}
 cut(0);X.restore()}
function outro(t){if(t<HV[0]-.05||t>=OUTX+EXIT)return;const ex=t>=OUTX?(t-OUTX)/EXIT:0;
 [['heart','LIKE','hvis den ramte'],['plus','FØLG','for mere'],['bubble','SKRIV','hvad du synes']].forEach(([ic,a,b],i)=>{const t0=HV[i];if(t<t0-.02)return;const y=1470+i*136,age=t-t0+.02,s=1+(1-bk(lin(age,0,.16)))*.25;
  X.save();X.globalAlpha=1-eo(ex);X.translate(170,y-36-70*eo(ex));X.scale(s,s);oIcon(ic,0,0);X.restore();
  paintWord({w:a,s:100,key:true,t:t0},250,y,age,ex);X.font='100px Anton';const w=X.measureText(a).width;if(age>.12)paintWord({w:b,s:52,f:'I',col:i===0?RED:null,t:t0},250+w+24,y-6,age-.12,ex)});
 if(t>=HV[3]-.02)paintWord({w:'og ønsk det næste nummer',s:50,f:'I',col:RED,t:HV[3]},250,1860,t-HV[3]+.02,ex)}

// ================= kamera, rystelser, overgange =================
const SHK=[[WT(0,2),5],[WT(0,4),10],[WT(0,7),12],[WT(1,5),12],[WT(2,2),6],[WT(2,4),7],[WT(2,6),5],[WT(3,2),5],[WT(3,5),6],[WT(4,0),6],[WT(4,2),10],
 [WT(5,0),6],[WT(5,2),7],[WT(6,2),5],[WT(6,6),8],[WT(7,1),13],[WT(7,3),13],[WT(8,6),9],[WT(8,7),7],[WT(9,0),5],[WT(9,1),8],[WT(10,4),9],
 [WT(11,0),12],[WT(11,1),4],[WT(11,2),12],[WT(11,3),4],[WT(12,4),7],[WT(13,2),5],[WT(13,5),8],[WT(14,5),12],[WT(15,0),9],[WT(15,1),9],[WT(16,4),13],
 [WT(17,2),5],[WT(17,5),6],[WT(18,5),9],[WT(19,1),9],[WT(19,3),15],[WT(20,6),10],[WT(21,4),12],[WT(22,1),11],[WT(22,4),11],[WT(22,5),13],
 [WT(23,1),10],[WT(24,4),8],[WT(25,4),12],[WT(25,9),9],[WT(25,12),6],[WT(26,4),5],[WT(26,9),8],[WT(28,2),15],[WT(28,3),9],
 [WT(29,2),5],[WT(29,4),10],[WT(29,7),12],[WT(30,5),10],[51.2,8],[51.38,7]].filter(s=>s[0]<53);
const KEYT=SHK.map(s=>s[0]);
const FL=[[WT(28,2),.5,.25],[WT(19,3),.18,.15]];
const PK=[0,.2,.5,.78,.94,1.035,1.05,1.0,.985,1];
const SP=[0,.12,.38,.66,.86,.97,1.02,1];
const EDG=[1,2,3].map(j=>{const r=R(j*977+5),P=[];for(let x=-80;x<=W+80;x+=24)P.push([x,H*j/4+(r()-.5)*26+Math.sin(x*.02+j*2)*12]);return P});
function transAt(t){for(const k in TRANS){const i=+k,P=SCN[i][0],f=(t-P)*30,ty=TRANS[k];if(ty==='c')continue;const n=ty==='p'?PK.length:SP.length+5;if(f>=0&&f<n)return{i,ty,f}}return null}
function stripPath(ctx,j,dx){const top=j===0?null:EDG[j-1],bot=j===3?null:EDG[j],s=SC;ctx.beginPath();
 if(!top){ctx.moveTo(-100*s+dx,-100*s);ctx.lineTo((W+100)*s+dx,-100*s)}else top.forEach((p,i)=>i?ctx.lineTo(p[0]*s+dx,p[1]*s):ctx.moveTo(p[0]*s+dx,p[1]*s));
 if(!bot){ctx.lineTo((W+100)*s+dx,(H+100)*s);ctx.lineTo(-100*s+dx,(H+100)*s)}else for(let i=bot.length-1;i>=0;i--)ctx.lineTo(bot[i][0]*s+dx,bot[i][1]*s);ctx.closePath()}
function stripCompose(ks){if(ks.every(k=>k>=1)){M.drawImage(WL[1],0,0);return}M.drawImage(WL[0],0,0);
 ks.forEach((k,j)=>{if(k<=0)return;const dx=(1-k)*(W+160)*SC*(j%2?1:-1);
  if(k<1){M.save();stripPath(M,j,dx);M.fillStyle='#000';M.shadowColor='rgba(0,0,0,.7)';M.shadowBlur=22*SC;M.shadowOffsetY=8*SC;M.fill();M.restore()}
  M.save();stripPath(M,j,dx);M.clip();M.drawImage(WL[1],dx,0);M.restore();
  if(k<1){M.save();stripPath(M,j,dx);M.strokeStyle='rgba(226,223,215,.85)';M.lineWidth=3.5*SC;M.stroke();M.restore()}})}
function drawScene(i,t,L,fn){const x=WX[L];x.setTransform(SC,0,0,SC,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';x.shadowColor='transparent';x.setLineDash([]);
 const keep=X;X=x;const ts=stp(t);(fn||SCN[i][1])(t,ts,ts-SCN[i][0]);return keep}
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);STEP=Math.floor(t*15+1e-4);TNOW=stp(t);
 const si=sceneIdx(t),s0=SCN[si][0];const wipe=si===SCN.length-1&&t>=WIPE0;const kw=wipe?eio(lin(t,WIPE0,WIPE0+.45)):0;
 const tr=wipe?null:transAt(t);
 if(tr){const keep=drawScene(tr.i-1,t,0);X=keep;drawScene(tr.i,t,1)}else drawScene(si,t,0);
 if(wipe){const keep=X;X=WX[1];X.setTransform(SC,0,0,SC,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.filter='none';X.shadowColor='transparent';X.setLineDash([]);opening(t,t-TOTAL);X=keep}
 X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#111';M.fillRect(0,0,W*SC,H*SC);
 const amp=.7*cl(t/.4)*(1-kw),b=FIN.bob(t,BEAT*2,KEYT,amp),sh=FIN.shake(t,SHK);let z=1.045*b.s;
 if(si>0){const a=t-s0;z*=lerp((1+.01*Math.min(a,5))*(1+.04*(1-eo(cl(a/.3)))),1,kw)}
 const wv=FIN.weave(t,.6*(1-kw)*cl(t/.4));
 M.setTransform(1,0,0,1,0,0);M.translate((540+b.dx+sh.dx+wv.dx)*SC,(960+b.dy+sh.dy+wv.dy)*SC);M.rotate(b.rot+sh.rot);M.scale(z,z);M.translate(-540*SC,-960*SC);
 if(wipe){stripCompose([0,1,2,3].map(j=>eo(lin(t,WIPE0+j*.05,WIPE0+j*.05+.3))))}
 else if(tr&&tr.ty==='p'){const fi=Math.floor(tr.f+1e-4),p=PK[fi],v=(PK[fi]-(PK[fi-1]??0))*H;const off=p*H*SC,vv=v*SC*.45;FIN.smear(M,WL[0],0,-off,W*SC,H*SC,-vv);FIN.smear(M,WL[1],0,H*SC-off,W*SC,H*SC,-vv)}
 else if(tr&&tr.ty==='s'){stripCompose([0,1,2,3].map(j=>{const f=tr.f-j*1.5;return f<0?0:SP[Math.min(SP.length-1,Math.floor(f+1e-4))]}))}
 else M.drawImage(WL[0],0,0);
 M.setTransform(SC,0,0,SC,0,0);for(const[ft,a,d]of FL){const u=lin(t,ft,ft+d);if(t>=ft&&u<1){M.fillStyle=`rgba(255,250,245,${a*(1-eo(u))})`;M.fillRect(-80,-80,W+160,H+160)}}
 // tekst: mørk version på lyst, lys version på mørkt (luminans-maske af billedet) -> ord deles over lyskanter (N21)
 const mask=FIN.lumMask(canvas,88,132);
 for(let p=0;p<2;p++){const x=TXC[p];x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;x.filter='none';x.clearRect(0,0,W*SC,H*SC);
  x.setTransform(SC,0,0,SC,0,0);x.translate(b.dx*.5+sh.dx*.35,b.dy*.5+sh.dy*.35);X=x;PAL=p;drawText(t);outro(t);
  x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.filter='none';x.globalCompositeOperation=p?'destination-in':'destination-out';x.drawImage(mask,0,0,W*SC,H*SC);x.globalCompositeOperation='source-over'}
 PAL=0;X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.filter='none';M.drawImage(TL[0],0,0);M.drawImage(TL[1],0,0);
 M.setTransform(1,0,0,1,0,0);
 FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.07,.26,SC);FIN.dust(M,t,W*SC,H*SC,true,1.1);FIN.film(M,t,W*SC,H*SC,{dark:true,flicker:.03,scratch:.35});
 M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{}],['Play','fonts/playfair-display-latin-400-italic.woff2',{style:'italic'}],['Play7','fonts/playfair-display-latin-700-italic.woff2',{style:'italic'}]];
const fontsP=Promise.all(FONTS.map(([fam,src,desc])=>{const f=new FontFace(fam,`url(${BASE}${src})`,desc);document.fonts.add(f);return f.load().catch(()=>null)}));
const ld=(src,cb)=>new Promise(res=>{const im=new Image();im.onload=()=>{cb(im);res()};im.onerror=()=>res();im.src=src});
const F=window.WIN_FOTO||{};
const imgP=Promise.all([ld(F.eye||(BASE+'assets/winwin_oeje.jpg'),im=>EYE=im),ld(F.lips||(BASE+'assets/winwin_mund.jpg'),im=>LIPS=im)]);
const ready=Promise.all([fontsP,imgP]).then(()=>{for(let i=0;i<2;i++){WL[i]=mk(W*SC,H*SC);WX[i]=WL[i].getContext('2d');TL[i]=mk(W*SC,H*SC);TXC[i]=TL[i].getContext('2d')}
 PAPER=FIN.paper(W*SC,H*SC,{col:'#161616',dark:true,seed:4,mott:.9,specks:260});VIG=FIN.vig(W*SC,H*SC);
 HTW=FIN.halftone(M,226,14,5,2);HTL=FIN.halftone(M,190,26,9,2);HT=FIN.halftone(M,136,38,13,2);HTD=FIN.halftone(M,80,30,7,2);HTK=FIN.halftone(M,30,12,3,2);REDP=FIN.halftone(M,118,20,11,2,[106,-64,-74]);
 layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.WinScene=WinScene})();
