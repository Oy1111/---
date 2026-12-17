// PRÆSIDENT-SCENE — Carmon "Præsident" (54,6 s, 145 BPM). Én scene-fil til praesident.html (render.mjs) og Remotion (remotion/src/Praesident.tsx).
// Kræver fin.js (FIN) og praesident-tekst.js (PRES_LY).   const sc=PraesidentScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Stil: glat 404-nat-gradient (N11/N14). Navy-gradient-himmel, måne med glød, varme vinduer i København, bokeh,
// rim-light-silhuetter, marmor-Anton med rød-pink kursiv accent (#ff5b6e). Alt animeres på 1'ere, langsom dolly-in.
// Én bogstavelig scene pr. linje: stjernehimmel i bilens loft, rummet, døren der sparkes op, kalenderen (for days),
// stier gennem blokken, overvågningskameraet uden match, CPH CITY-neon, trapperne op til pengeskabet (skejs),
// nøgler på klaveret, direktør i en bando, slalom gennem keglerne, den sorte sedan på den røde løber (præsident),
// stakken i lommen, klubben, trend-grafen der er en trappe, kortegen over broen, talerstolen + titel/outro.
// Udsnit: sang 11,81–66,44 s (præcis 33 takter, takt 7–40) = vers 1 + omkvæd + uh-uh. LOOPER: sidste frame = første frame.
// INGEN SFX: lyden er kun sangen. Kunstneren vises IKKE (ingen fotos, ingen ligheder): alle figurer er anonyme silhuetter.
// Ingen våben eller stoffer: "varer", "trapper", "keys", "bando" og "squeeze" vises bogstaveligt (kasser, trapper, nøgler,
// klaver, et tilnagglet hus) — aldrig som stoffer. Sedler er stiliserede, aldrig 1:1. Bilen har intet logo.
// Brugerens eget vandmærke RAPFRADK er med.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const bk=(x,s=1.7)=>1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2);
const starP=(cx,cy,r,n=5,ir=.45,rot=-PI/2)=>{const P=[];for(let i=0;i<n*2;i++){const a=rot+i*PI/n,rr=i%2?r*ir:r;P.push([cx+Math.cos(a)*rr,cy+Math.sin(a)*rr])}return P};

function PraesidentScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: præcis 132 beats (33 takter) rundet til hele frames; video-tid 0 ligger på en downbeat, så beatet fortsætter rent.
const W=1080,H=1920,BPM=145.002,BEAT=60/BPM,B0=0,TOTAL=1639/30;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');let X=M;
const LY=window.PRES_LY||[];const R=FIN.R,mk=FIN.mk;
const BT=k=>B0+k*BEAT,bph=t=>(((t-B0)/BEAT)%1+1)%1,bi=t=>Math.floor((t-B0)/BEAT+1e-4);
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:99;
const LT=li=>LY[li]?LY[li].t0:99,LE=li=>LY[li]?LY[li].t1:99;
const TITLE=BT(112),HV=[BT(116),BT(117),BT(118),BT(119)];
// LOOP-slut: titel/outro går ud, og åbningsbilledet (havnen ved nat) glider ned med en rød baglygte-bjælke -> sidste frame = første frame
const OUTX=BT(128),WIPE0=OUTX+.15,WIPE1=WIPE0+.55;
let WLC,WLX,VIG,MARBLE,TR,TRX,TB,TBX;
const pop=(ts,t0,d=.22)=>ts<t0?0:ts>=t0+d?1:bk((ts-t0)/d);
const punch=(ts,t0,a=.2,d=.35)=>ts<t0?1:1+a*(1-eo(lin(ts,t0,t0+d)));
const ACC='#ff5b6e',GOLD='#f3c35a',RIM='rgba(190,205,255,.9)';

// ================= byggeklodser =================
function grad(y0,y1,st){const g=X.createLinearGradient(0,y0,0,y1);st.forEach((c,i)=>g.addColorStop(i/(st.length-1),c));return g}
function bg(st){X.fillStyle=grad(0,H,st);X.fillRect(-120,-120,W+240,H+240)}
function glow(x,y,r,rgb,a){if(a<=0||r<=0)return;const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${rgb},${a})`);g.addColorStop(1,`rgba(${rgb},0)`);X.fillStyle=g;X.fillRect(x-r,y-r,r*2,r*2)}
function addGlow(x,y,r,rgb,a){X.save();X.globalCompositeOperation='lighter';glow(x,y,r,rgb,a);X.restore()}
function poly(P){X.beginPath();P.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath()}
function stars(sd,n,t,y0,y1,a=1,sz=3){const r=R(sd);for(let i=0;i<n;i++){const x=r()*W,y=y0+r()*(y1-y0),s=(.5+r())*sz,sp=1+r()*2.5,ph=r()*TAU,b=.25+r()*.75,tw=.5+.5*Math.sin(t*sp+ph);X.fillStyle=`rgba(255,250,240,${a*b*tw})`;X.fillRect(x-s/2,y-s/2,s,s)}}
function sparkle(x,y,s,rgb='255,244,225',a=1){if(a<=0||s<=0)return;X.save();X.globalCompositeOperation='lighter';glow(x,y,s*1.3,rgb,.3*a);X.fillStyle=`rgba(${rgb},${a})`;poly(starP(x,y,s,4,.13,-PI/2));X.fill();X.restore()}
function moon(x,y,r,a=1){glow(x,y,r*3.6,'220,225,255',.3*a);X.fillStyle='#ecebf3';X.beginPath();X.arc(x,y,r,0,TAU);X.fill();X.fillStyle='rgba(150,150,180,.32)';[[-.27,-.24,.22],[.32,.14,.16],[-.08,.38,.12],[.4,-.4,.1]].forEach(([a2,b,q])=>{X.beginPath();X.arc(x+a2*r,y+b*r,q*r,0,TAU);X.fill()})}
// lyskegle: fra (x,y) i retning ang (0 = ned), længde len, bredde w0 -> w1
function beam(x,y,ang,len,w0,w1,rgb,a){if(a<=0)return;X.save();X.globalCompositeOperation='lighter';X.translate(x,y);X.rotate(ang);const g=X.createLinearGradient(0,0,0,len);g.addColorStop(0,`rgba(${rgb},${a})`);g.addColorStop(1,`rgba(${rgb},0)`);X.fillStyle=g;X.beginPath();X.moveTo(-w0/2,0);X.lineTo(w0/2,0);X.lineTo(w1/2,len);X.lineTo(-w1/2,len);X.closePath();X.fill();X.restore()}
function bokeh(sd,n,cols,a,y0,y1,t,sz=1){const r=R(sd);X.save();X.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const x=r()*W,y=y0+r()*(y1-y0)+Math.sin(t*.6+i)*16,rr=(22+r()*60)*sz,cc=cols[i%cols.length],al=a*(.3+r()*.5)*(.65+.35*Math.sin(t*1.3+i));const g=X.createRadialGradient(x,y,rr*.55,x,y,rr);g.addColorStop(0,`rgba(${cc},${al})`);g.addColorStop(1,`rgba(${cc},0)`);X.fillStyle=g;X.beginPath();X.arc(x,y,rr,0,TAU);X.fill()}X.restore()}
function rain(t,a,sd=3,n=130){const r=R(Math.floor(t*30)*7+sd);X.save();X.strokeStyle=`rgba(190,200,255,${a})`;X.lineWidth=2;X.beginPath();for(let i=0;i<n;i++){const x=r()*1300-100,y=r()*2000-80;X.moveTo(x,y);X.lineTo(x-10,y+46)}X.stroke();X.restore()}

// København: to lag skyline med varme vinduer + et kobbergrønt spir og en kuppel
function mkCity(sd,hmin,hmax,wmin,wmax,land){const r=R(sd),A=[];let x=-70;while(x<W+90){const w=wmin+r()*(wmax-wmin),h=hmin+r()*(hmax-hmin),wins=[];for(let yy=22;yy<h-14;yy+=26)for(let xx=9;xx<w-12;xx+=20)if(r()<.3)wins.push([xx,yy,r()]);A.push({x,w,h,wins,k:r()});x+=w+3}
 if(land)for(const L of land){const i=A.findIndex(b=>b.x+b.w>L.x);A.splice(Math.max(0,i),0,L)}return A}
const CITYF=mkCity(61,170,470,70,150,[{x:705,w:86,h:600,wins:[],k:-1},{x:150,w:170,h:330,wins:[],k:-2}]);
const CITYB=mkCity(71,260,560,60,120);
function drawCity(C,base,t,o={}){const c0=o.c0||'#232456',c1=o.c1||'#14143a',wa=o.wa??1,s=o.s||1;X.save();X.translate(540+(o.dx||0),base);X.scale(s,s);X.translate(-540,0);
 for(const b of C){const y0=-b.h;X.fillStyle=grad(y0,0,[c0,c1]);
  if(b.k===-1){const bw=b.w,bh=b.h*.5,sp=[[b.x-6,-bh],[b.x+bw+6,-bh],[b.x+bw/2+7,-b.h],[b.x+bw/2-7,-b.h]];X.fillRect(b.x,-bh,bw,bh+60);poly(sp);X.fill();X.fillRect(b.x+bw/2-3,-b.h-80,6,82);
   X.fillStyle='rgba(110,190,170,.2)';poly(sp);X.fill();X.fillStyle='rgba(255,226,166,.85)';X.beginPath();X.arc(b.x+bw/2,-bh+60,15,0,TAU);X.fill();
   for(let i=0;i<5;i++){X.fillStyle='rgba(245,198,106,.8)';X.fillRect(b.x+18,-bh+110+i*48,12,16);X.fillRect(b.x+bw-30,-bh+110+i*48,12,16)}continue}
  if(b.k===-2){const bh=b.h*.6;X.fillRect(b.x,-bh,b.w,bh+60);X.beginPath();X.ellipse(b.x+b.w/2,-bh,b.w*.42,b.h*.36,0,PI,TAU);X.fill();X.fillStyle='rgba(110,190,170,.2)';X.beginPath();X.ellipse(b.x+b.w/2,-bh,b.w*.42,b.h*.36,0,PI,TAU);X.fill();
   X.fillStyle=c0;X.fillRect(b.x+b.w/2-4,-b.h-36,8,44);for(let i=0;i<4;i++){X.fillStyle='rgba(255,214,140,.85)';X.fillRect(b.x+20+i*(b.w-40)/3-8,-bh+40,16,42)}continue}
  X.fillRect(b.x,y0,b.w,b.h+60);
  if(b.k>.82){X.fillRect(b.x+b.w*.45,y0-50,4,50);if(Math.sin(t*4+b.x)>.55)addGlow(b.x+b.w*.45+2,y0-52,16,'255,70,90',.9)}
  if(wa>0)for(const[wx,wy,q]of b.wins){if(Math.sin(t*.7+q*40)<-.85)continue;X.globalAlpha=wa*(.7+q*.3);X.fillStyle=q<.6?'#f5c66a':q<.86?'#ffe2a6':'#8fb2ff';X.fillRect(b.x+wx,y0+wy,10,12)}X.globalAlpha=1}
 X.restore()}
// varme spejlinger i vandet (lodrette blinkende streger)
function water(y0,y1,t,sd=5,n=70){X.fillStyle=grad(y0,y1,['#141540','#08081c']);X.fillRect(-120,y0,W+240,y1-y0);const r=R(sd);X.save();X.globalCompositeOperation='lighter';
 for(let i=0;i<n;i++){const x=r()*W,y=y0+8+r()*(y1-y0-20)*.7,l=14+r()*60,c=r(),wob=Math.sin(t*2.2+i)*6,a=(.15+r()*.35)*(.6+.4*Math.sin(t*3+i*2));X.fillStyle=c<.7?`rgba(245,198,106,${a})`:`rgba(143,178,255,${a})`;X.fillRect(x+wob,y,3+r()*4,l)}X.restore()}

// figurer: hætte-figur bagfra (fødder i 0,0, ~1000 høj), jakkesæt forfra, dansende silhuet. Fyldes næsten sort med rim-light.
function hoodBack(){X.beginPath();X.moveTo(-70,-990);X.bezierCurveTo(-120,-985,-135,-900,-128,-830);X.bezierCurveTo(-130,-800,-150,-790,-190,-770);X.bezierCurveTo(-230,-750,-238,-700,-240,-640);
 X.lineTo(-250,-420);X.lineTo(-236,-330);X.lineTo(-206,-336);X.lineTo(-196,-420);X.lineTo(-180,-380);X.lineTo(-150,-360);X.lineTo(-140,-60);X.lineTo(-150,-8);X.lineTo(-36,-8);X.lineTo(-24,-330);X.lineTo(-8,-340);X.lineTo(8,-340);X.lineTo(24,-330);X.lineTo(36,-8);X.lineTo(150,-8);X.lineTo(140,-60);X.lineTo(150,-360);
 X.lineTo(180,-380);X.lineTo(196,-420);X.lineTo(206,-336);X.lineTo(236,-330);X.lineTo(250,-420);X.lineTo(240,-640);X.bezierCurveTo(238,-700,230,-750,190,-770);X.bezierCurveTo(150,-790,130,-800,128,-830);X.bezierCurveTo(135,-900,120,-985,70,-990);X.bezierCurveTo(30,-1010,-30,-1010,-70,-990);X.closePath()}
function suitPath(){X.beginPath();X.ellipse(0,-880,62,76,0,0,TAU);X.moveTo(-32,-830);X.lineTo(32,-830);X.lineTo(36,-760);X.lineTo(-36,-760);X.closePath();
 X.moveTo(-150,-765);X.quadraticCurveTo(0,-795,150,-765);X.lineTo(178,-700);X.lineTo(192,-380);X.lineTo(150,-368);X.lineTo(140,-470);X.lineTo(128,-420);X.lineTo(120,-60);X.lineTo(132,-8);X.lineTo(18,-8);X.lineTo(10,-400);X.lineTo(-10,-400);X.lineTo(-18,-8);X.lineTo(-132,-8);X.lineTo(-120,-60);X.lineTo(-128,-420);X.lineTo(-140,-470);X.lineTo(-150,-368);X.lineTo(-192,-380);X.lineTo(-178,-700);X.closePath()}
function rimFill(path,x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=o.fill||'#07071a';X.shadowColor=o.rim||RIM;X.shadowBlur=(o.blur??14)*SC;X.shadowOffsetX=(o.ox??6)*SC;X.shadowOffsetY=-2*SC;path();X.fill();X.shadowColor='transparent';
 X.save();path();X.clip();X.strokeStyle=o.edge||'rgba(205,215,255,.8)';X.lineWidth=3.4/s;X.translate(-3/s,2/s);path();X.stroke();X.restore();X.restore()}
function suitMan(x,y,s,o={}){rimFill(suitPath,x,y,s,{rim:o.rim});X.save();X.translate(x,y);X.scale(s,s);
 X.fillStyle='#e9e8f0';poly([[-42,-768],[42,-768],[0,-610]]);X.fill();X.fillStyle=ACC;poly([[-13,-748],[13,-748],[17,-640],[0,-606],[-17,-640]]);X.fill();
 X.strokeStyle='rgba(150,160,220,.35)';X.lineWidth=5;X.beginPath();X.moveTo(-46,-770);X.lineTo(-10,-560);X.moveTo(46,-770);X.lineTo(10,-560);X.stroke();
 X.fillStyle='#050508';[-1,1].forEach(d=>{X.beginPath();X.roundRect(d*30-27,-905,54,30,10);X.fill()});X.fillRect(-8,-898,16,6);
 X.fillStyle='rgba(255,255,255,.55)';[-1,1].forEach(d=>{X.beginPath();X.moveTo(d*30-16,-902);X.lineTo(d*30-8,-902);X.lineTo(d*30-18,-878);X.lineTo(d*30-26,-878);X.fill()});
 X.fillStyle='#1a1414';[-1,1].forEach(d=>{X.beginPath();X.arc(d*172,-366,20,0,TAU);X.fill()});X.restore()}
function runner(x,y,s,ph){const sw=Math.sin(ph),c=Math.cos(ph);X.save();X.translate(x,y);X.scale(s,s);X.lineCap='round';X.lineJoin='round';X.strokeStyle='#07071a';X.fillStyle='#07071a';X.shadowColor=RIM;X.shadowBlur=10*SC;X.shadowOffsetX=4*SC;
 X.lineWidth=30;X.beginPath();X.moveTo(0,-110);X.lineTo(-30+sw*40,-55+Math.max(0,c)*-20);X.lineTo(-20+sw*70,0);X.moveTo(0,-110);X.lineTo(20-sw*40,-55+Math.max(0,-c)*-20);X.lineTo(10-sw*70,0);
 X.moveTo(0,-110);X.lineTo(22,-215);X.moveTo(18,-195);X.lineTo(18+sw*-50,-140);X.moveTo(18,-195);X.lineTo(18+sw*50,-150);X.stroke();X.beginPath();X.arc(30,-245,30,0,TAU);X.fill();X.restore()}
function dancer(x,y,s,ts){const b=Math.sin(PI*2*bph(ts)*.5+PI*(bi(ts)%2)),hs=b*70,aL=-2.5+b*.35,aR=-.64+b*.35;X.save();X.translate(x,y);X.scale(s,s);
 const path=()=>{X.beginPath();X.ellipse(0,-880,56,68,0,0,TAU);X.moveTo(-50,-900);X.quadraticCurveTo(-80+hs*.3,-760,-60+hs,-640);X.lineTo(-20+hs*.8,-650);X.quadraticCurveTo(-30,-760,20,-930);X.closePath();
  X.moveTo(-22,-820);X.lineTo(22,-820);X.lineTo(26,-760);X.lineTo(-26,-760);X.closePath();
  X.moveTo(-105,-765);X.quadraticCurveTo(0,-785,105,-765);X.lineTo(72,-560);X.lineTo(130,-420);X.lineTo(165,-240);X.lineTo(-165,-240);X.lineTo(-130,-420);X.lineTo(-72,-560);X.closePath();
  X.moveTo(-70,-250);X.lineTo(-30,-250);X.lineTo(-38,-8);X.lineTo(-62,-8);X.closePath();X.moveTo(30,-250);X.lineTo(70,-250);X.lineTo(62+b*14,-8);X.lineTo(38+b*14,-8);X.closePath()};
 rimFill(path,0,0,1,{rim:'rgba(255,120,190,.95)',edge:'rgba(255,170,215,.8)',blur:18});
 X.lineCap='round';X.strokeStyle='#07071a';X.lineWidth=44;X.shadowColor='rgba(255,120,190,.9)';X.shadowBlur=14*SC;
 for(const[sx,a]of[[-95,aL],[95,aR]]){const ex=sx+Math.cos(a)*190,ey=-760+Math.sin(a)*190,hx=ex+Math.cos(a+(sx<0?.5:-.5))*180,hy=ey+Math.sin(a+(sx<0?.5:-.5))*180;X.beginPath();X.moveTo(sx,-750);X.lineTo(ex,ey);X.lineTo(hx,hy);X.stroke()}
 X.shadowColor='transparent';X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=6;for(const d of[-1,1]){X.beginPath();X.arc(0,-760,330,(d<0?PI*1.15:PI*1.6)+b*.15,(d<0?PI*1.4:PI*1.85)+b*.15);X.stroke()}
 X.restore()}
// publikum: én samlet sti (én skygge-operation), hænder i vejret på beatet
function crowd(y,n,sd,ts,rim,s=1){const r=R(sd);X.save();X.fillStyle='#05040c';X.shadowColor=rim;X.shadowBlur=12*SC;X.shadowOffsetY=-3*SC;X.beginPath();
 for(let i=0;i<n;i++){const x=(i+.5)/n*W+(r()-.5)*40,hh=(r()*40)*s,up=(bi(ts)+i)%3===0,bb=Math.abs(Math.sin(PI*bph(ts)+i))*10*s,yy=y-hh-bb;
  X.moveTo(x+36*s,yy-150*s);X.arc(x,yy-150*s,36*s,0,TAU);X.moveTo(x-80*s,yy+40);X.quadraticCurveTo(x-80*s,yy-100*s,x,yy-104*s);X.quadraticCurveTo(x+80*s,yy-100*s,x+80*s,yy+40);X.closePath();
  if(r()<.5){const d=r()<.5?-1:1,ax=x+d*60*s,lift=up?1:.55;X.moveTo(ax-14*s,yy-80*s);X.lineTo(ax+d*30*s-12*s,yy-(150+170*lift)*s);X.lineTo(ax+d*30*s+12*s,yy-(150+170*lift)*s);X.lineTo(ax+14*s,yy-80*s);X.closePath()}}
 X.fill();X.restore()}

// den sorte sedan (sidebillede, intet logo). Front mod +x. Hjul i y=0.
function carPath(){X.beginPath();X.moveTo(-500,-60);X.quadraticCurveTo(-506,-140,-470,-160);X.lineTo(-300,-186);X.quadraticCurveTo(-220,-290,-110,-300);X.lineTo(150,-298);X.quadraticCurveTo(250,-290,330,-200);X.lineTo(470,-176);X.quadraticCurveTo(512,-160,505,-80);X.lineTo(500,-50);X.lineTo(-500,-50);X.closePath()}
function flag(x,y,s,ts,ph=0){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle='#c9c9d4';X.lineWidth=5;X.beginPath();X.moveTo(0,0);X.lineTo(0,-130);X.stroke();
 const P=[];for(let i=0;i<=8;i++){const u=i/8;P.push([u*120,-128+Math.sin(ts*9+ph-u*4)*10*u])}for(let i=8;i>=0;i--){const u=i/8;P.push([u*120,-62+Math.sin(ts*9+ph-u*4)*10*u])}
 X.fillStyle=ACC;poly(P);X.fill();X.fillStyle='#fbfaf6';const m=P[4];poly(starP(m[0]-6,m[1]+30,16,5,.45));X.fill();X.restore()}
function car(x,y,s,o={}){X.save();X.translate(x,y);X.scale(o.flip?-s:s,s);const ts=o.ts||0;
 X.save();X.scale(1,.12);glow(0,0,580,'0,0,0',.75);X.restore();
 if(o.lights){beam(470,-150,-PI/2-.06,900,30,260,'230,235,255',.35);addGlow(-492,-140,70,'255,40,60',.8)}
 X.fillStyle='#0b0b14';X.shadowColor=o.rim||'rgba(190,205,255,.75)';X.shadowBlur=12*SC;X.shadowOffsetY=-3*SC;carPath();X.fill();X.shadowColor='transparent';
 X.save();carPath();X.clip();X.fillStyle=grad(-300,-50,['rgba(140,150,210,.45)','rgba(30,30,60,0)','rgba(20,20,40,0)','rgba(110,120,190,.3)']);X.fillRect(-520,-320,1040,280);
 if(o.glint!==undefined&&o.glint>0&&o.glint<1){const gx=lerp(-700,700,o.glint);const g=X.createLinearGradient(gx-120,0,gx+120,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.5,'rgba(255,255,255,.55)');g.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=g;X.fillRect(gx-140,-320,280,280)}X.restore();
 const GL=[[-282,-192],[-205,-276],[-110,-287],[140,-285],[238,-276],[312,-203]];X.fillStyle=grad(-290,-190,['#2a2f5c','#0d0f22']);poly(GL);X.fill();
 X.save();poly(GL);X.clip();X.globalCompositeOperation='lighter';const r=R(9);for(let i=0;i<14;i++){X.fillStyle=`rgba(245,198,106,${.15+r()*.25})`;X.fillRect(-270+r()*560,-270+r()*70,6,8)}X.fillStyle='rgba(255,255,255,.08)';poly([[-150,-300],[-60,-300],[-160,-180],[-250,-180]]);X.fill();X.restore();
 X.fillStyle='#0b0b14';X.fillRect(18,-290,22,100);X.fillRect(-48,-288,14,98);
 X.strokeStyle='rgba(215,220,235,.85)';X.lineWidth=5;X.beginPath();X.moveTo(-292,-188);X.lineTo(322,-199);X.stroke();X.strokeStyle='rgba(200,205,230,.5)';X.lineWidth=3;X.beginPath();X.moveTo(-488,-100);X.lineTo(492,-104);X.stroke();
 X.strokeStyle='rgba(0,0,0,.8)';X.lineWidth=3;X.beginPath();X.moveTo(-40,-188);X.lineTo(-44,-58);X.moveTo(230,-196);X.lineTo(236,-60);X.moveTo(-300,-186);X.lineTo(-296,-58);X.stroke();
 X.fillStyle='rgba(215,220,235,.85)';X.fillRect(-90,-160,40,7);X.fillRect(170,-162,40,7);
 const dr=o.door||0;if(dr>0){const a=dr*1.2,w=256*Math.cos(a),k=34*Math.sin(a);X.fillStyle=grad(-190,-58,['#ffcf8a','#a8542a']);poly([[-298,-186],[-42,-188],[-44,-58],[-296,-58]]);X.fill();addGlow(-170,-120,240,'255,190,120',.45*dr);
  X.fillStyle='#10101c';poly([[-42,-188],[-42-w,-188+k*.4],[-44-w,-50+k*1.6],[-44,-58]]);X.fill();X.strokeStyle='rgba(190,205,255,.55)';X.lineWidth=3;X.stroke()}
 if(o.lights!==false){X.fillStyle='#f3f6ff';X.beginPath();X.ellipse(486,-150,16,10,0,0,TAU);X.fill();addGlow(486,-150,60,'220,230,255',.7);X.fillStyle='#ff3046';X.fillRect(-506,-150,14,26);addGlow(-500,-138,50,'255,40,60',.55)}
 for(const wx of[-330,330]){X.fillStyle='#040407';X.beginPath();X.arc(wx,-52,80,0,TAU);X.fill();X.fillStyle=grad(-110,0,['#d7d9e4','#6d7088']);X.beginPath();X.arc(wx,-52,50,0,TAU);X.fill();
  X.strokeStyle='#2c2e40';X.lineWidth=7;X.beginPath();for(let i=0;i<6;i++){const a=(o.wheel||0)+i*PI/3;X.moveTo(wx,-52);X.lineTo(wx+Math.cos(a)*46,-52+Math.sin(a)*46)}X.stroke();X.fillStyle='#3a3c52';X.beginPath();X.arc(wx,-52,12,0,TAU);X.fill()}
 if(o.flags){flag(420,-176,.7,ts,0);flag(-380,-182,.7,ts,1.3)}
 if(o.blue){const on=Math.floor(ts*8)%2;addGlow(-60,-300,90,on?'60,110,255':'60,110,255',on?.9:.25);addGlow(60,-300,90,'60,110,255',on?.25:.9)}
 X.restore()}
function carTop(x,y,ang,s){X.save();X.translate(x,y);X.rotate(ang);X.scale(s,s);glow(0,10,230,'0,0,0',.55);
 X.fillStyle='#0c0c16';X.beginPath();X.roundRect(-82,-195,164,390,52);X.fill();X.strokeStyle='rgba(190,205,255,.6)';X.lineWidth=4;X.stroke();
 X.fillStyle='#1b2046';X.beginPath();X.roundRect(-64,-92,128,196,26);X.fill();X.fillStyle='rgba(160,180,255,.25)';X.fillRect(-56,-86,112,18);
 X.strokeStyle='rgba(215,220,235,.5)';X.lineWidth=3;X.beginPath();X.moveTo(-82,-120);X.lineTo(82,-120);X.stroke();
 X.fillStyle='#fff6dc';X.fillRect(-68,-197,32,10);X.fillRect(36,-197,32,10);X.fillStyle='#ff2a3a';X.fillRect(-72,186,42,10);X.fillRect(30,186,42,10);X.restore()}
function tcone(x,y,s,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.fillStyle='#16161e';X.fillRect(-46,-8,92,16);X.fillStyle='#ff7a1a';poly([[-34,-4],[34,-4],[8,-112],[-8,-112]]);X.fill();
 X.fillStyle='#f4f1ea';poly([[-24,-40],[24,-40],[19,-62],[-19,-62]]);X.fill();X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-5,-104,5,96);X.restore()}
// stiliseret seddel (aldrig 1:1): grøn/blå/gul med KR og et abstrakt mønster
function bill(x,y,rot,s,c=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);const C=[['#7cc09a','#3f7a5a'],['#86acdc','#4a6fa4'],['#e2ad66','#a8742f']][c%3];
 X.fillStyle=C[0];X.beginPath();X.roundRect(-80,-40,160,80,6);X.fill();X.strokeStyle=C[1];X.lineWidth=4;X.strokeRect(-70,-30,140,60);X.fillStyle=C[1];X.beginPath();X.arc(-34,0,18,0,TAU);X.fill();
 X.font='28px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('KR',34,2);X.restore()}
function flyingBills(ts,t0,n,ox,oy,sd,dur=1.4){const dt=ts-t0;if(dt<0)return;for(let j=0;j<n;j++){const r=R(sd*131+j),d=dt-r()*.25;if(d<0||d>dur)continue;const vx=(r()-.5)*1500,vy=-500-r()*700,x=ox+vx*d,y=oy+vy*d+700*d*d,s=.5+d*1.1;if(y>2100)continue;bill(x,y,r()*6+d*(r()-.5)*8,s,j)}}
function sparks(ts,t0,ox,oy,n,sd,o={}){const dt=ts-t0;if(dt<0)return;X.save();X.globalCompositeOperation='lighter';for(let j=0;j<n;j++){const r=R(sd*97+j),life=.4+r()*.5,d=(dt+r()*life)%life,a=1-d/life,ang=-PI/2+(r()-.5)*(o.spread??2.6),v=(o.v??520)*(.4+r()*.8);
  const x=ox+Math.cos(ang)*v*d,y=oy+Math.sin(ang)*v*d+500*d*d;X.strokeStyle=`rgba(255,${200+r()*55|0},${120+r()*80|0},${a})`;X.lineWidth=2.5;X.beginPath();X.moveTo(x,y);X.lineTo(x-Math.cos(ang)*14,y-Math.sin(ang)*14+8*d);X.stroke()}
 glow(ox,oy,46,'255,210,140',.55+.25*Math.sin(ts*40));X.restore()}

// ================= scener (én pr. linje) =================
// 0 · åbning: Københavns havn ved nat. Bruges også i loop-slutningen med negativ tid (bilen er endnu ude til venstre).
function opening(t,ts,lt){const u=Math.max(ts,0);bg(['#151842','#2a2c62','#1d1a48','#0b0c22']);
 X.save();const z=1+.012*u;X.translate(540,1150);X.scale(z,z);X.translate(-540,-1150);
 stars(11,170,ts,0,1050,1,3);moon(790,400,84);
 X.save();X.globalCompositeOperation='lighter';X.fillStyle=grad(450,1600,['rgba(200,210,255,.16)','rgba(200,210,255,.02)']);poly([[740,450],[840,450],[1000,1600],[560,1600]]);X.fill();X.restore();
 drawCity(CITYB,1170,ts,{c0:'#26285e',c1:'#1c1d4c',wa:.45,s:.9});drawCity(CITYF,1270,ts,{});
 X.save();X.filter=`blur(${10*SC}px)`;X.fillStyle='rgba(255,210,122,.55)';for(let i=0;i<9;i++)X.fillRect(30+i*118,1262,80,16);X.restore();
 water(1270,1640,ts,5,80);X.save();X.globalCompositeOperation='lighter';for(let j=0;j<12;j++){const w=60-j*3,y=1290+j*28;X.fillStyle=`rgba(220,225,255,${.22-j*.014})`;X.fillRect(790-w/2+Math.sin(ts*2+j)*8,y,w,5)}X.restore();
 X.fillStyle=grad(1630,H,['#0f0f26','#06060f']);X.fillRect(-120,1630,W+240,420);X.fillStyle='#1c1c3a';X.fillRect(-120,1630,W+240,10);
 for(let i=0;i<4;i++){const x=110+i*300;X.fillStyle='#090914';X.fillRect(x-5,1380,10,260);X.fillRect(x-24,1372,48,12);addGlow(x,1390,110,'255,205,130',.5);beam(x,1386,0,250,20,180,'255,205,130',.12)}
 car(-300+260*ts,1770,.3,{lights:true,ts,wheel:ts*9});
 bokeh(8,14,['255,200,120','190,170,255','255,120,170'],.45,1300,1900,ts);
 X.restore()}
// 1 · "En star som the ceiling, det' fuld panorama": stjernehimlen i bilens loft, panorama-taget glider op
function starRoof(t,ts,lt){const tS=WT(0,1),tP0=WT(0,5),tP=WT(0,7);X.fillStyle='#07060d';X.fillRect(-120,-120,W+240,H+240);
 X.save();X.translate(540,960);X.rotate(lt*.03);const zz=1+lt*.025;X.scale(zz,zz);X.translate(-540,-960);
 let g=X.createRadialGradient(540,900,80,540,960,1150);g.addColorStop(0,'#211c38');g.addColorStop(1,'#07060d');X.fillStyle=g;X.fillRect(-300,-300,W+600,H+600);
 X.strokeStyle='rgba(255,255,255,.035)';X.lineWidth=2;X.beginPath();for(let i=-24;i<24;i++){X.moveTo(i*110-300,-300);X.lineTo(i*110+2300,2300);X.moveTo(i*110+2300,-300);X.lineTo(i*110-300,2300)}X.stroke();
 const boost=1+1.6*(1-lin(ts,tS,tS+.7))*(ts>=tS?1:0);
 {const r=R(77);X.save();X.globalCompositeOperation='lighter';for(let i=0;i<380;i++){const x=r()*1400-160,y=r()*2200-140,s=2+r()*4.2,tw=.45+.55*Math.sin(ts*(1+r()*3)+i);X.fillStyle=`rgba(255,248,235,${Math.min(1,(.35+r()*.65)*tw*boost)})`;X.beginPath();X.arc(x,y,s/2,0,TAU);X.fill();if(r()<.12)sparkle(x,y,10+r()*14,'255,244,225',.7*tw*Math.min(1.5,boost))}X.restore()}
 if(lt>.25&&lt<1.1){const k=lin(lt,.25,1.1),x=lerp(-80,1100,k),y=lerp(300,900,k);X.save();X.globalCompositeOperation='lighter';const sg=X.createLinearGradient(x-260,y-130,x,y);sg.addColorStop(0,'rgba(255,255,255,0)');sg.addColorStop(1,'rgba(255,255,255,.85)');X.strokeStyle=sg;X.lineWidth=3;X.beginPath();X.moveTo(x-260,y-130);X.lineTo(x,y);X.stroke();X.restore()}
 const gx=190,gy=600,gw=700,gh=760,op=eio(lin(ts,tP0,tP+.35));
 X.save();X.beginPath();X.roundRect(gx,gy,gw,gh,60);X.clip();X.fillStyle=grad(gy,gy+gh,['#2f2870','#3c2b7a','#1a1442']);X.fillRect(gx,gy,gw,gh);stars(21,80,ts,gy,gy+gh,1,3.4);moon(gx+gw*.7,gy+gh*.28,58);
 glow(gx+gw*.3,gy+gh*.8,300,'255,90,150',.18);
 X.fillStyle='rgba(255,255,255,.07)';poly([[gx+90,gy],[gx+230,gy],[gx+40,gy+gh],[gx-100,gy+gh]]);X.fill();
 const cov=1-op;if(cov>0){const yy=gy+gh*(1-cov);X.fillStyle='#19152a';X.fillRect(gx,yy,gw,gh*cov+4);X.save();X.beginPath();X.rect(gx,yy,gw,gh*cov);X.clip();X.translate(gx-W*.1,0);X.scale(.8,1);stars(33,200,ts,gy,gy+gh,1,5);{const r=R(34);for(let i=0;i<9;i++){const x=r()*W,y=gy+r()*gh;sparkle(x,y,14+r()*16,'255,244,225',(.5+.5*Math.sin(ts*2+i))*Math.min(1.6,boost))}}X.restore();X.fillStyle='rgba(255,255,255,.18)';X.fillRect(gx,yy,gw,4)}
 X.restore();
 X.strokeStyle='#05040a';X.lineWidth=26;X.beginPath();X.roundRect(gx-8,gy-8,gw+16,gh+16,66);X.stroke();X.strokeStyle='rgba(200,205,255,.28)';X.lineWidth=3;X.beginPath();X.roundRect(gx-20,gy-20,gw+40,gh+40,76);X.stroke();
 if(ts>=tP){const k=1-lin(ts,tP,tP+.5);sparkle(gx+gw*.7,gy+gh*.28,120*k+20,'255,244,225',k)}
 X.restore();
 X.strokeStyle='#030307';X.lineWidth=150;X.beginPath();X.roundRect(-30,-80,W+60,H+160,180);X.stroke();X.strokeStyle='rgba(190,205,255,.22)';X.lineWidth=4;X.beginPath();X.roundRect(46,-4,W-92,H+8,120);X.stroke();
 X.fillStyle=grad(-120,90,['#3a3474','#120f22']);X.fillRect(-120,-120,W+240,200);X.fillStyle='#0a0812';X.fillRect(-120,70,W+240,26);for(const d of[-1,1]){X.save();X.translate(540+d*300,150);X.rotate(d*.04);X.fillStyle='#141120';X.shadowColor='rgba(190,205,255,.45)';X.shadowBlur=10*SC;X.beginPath();X.roundRect(-190,-60,380,150,40);X.fill();X.shadowColor='transparent';X.strokeStyle='rgba(255,255,255,.06)';X.lineWidth=3;X.beginPath();X.roundRect(-170,-44,340,118,30);X.stroke();X.restore()}X.fillStyle='#0a0812';X.fillRect(530,80,20,70);X.fillStyle='#16131f';X.shadowColor='rgba(190,205,255,.5)';X.shadowBlur=10*SC;X.beginPath();X.roundRect(420,140,240,84,30);X.fill();X.shadowColor='transparent';X.fillStyle='rgba(150,160,230,.18)';X.beginPath();X.roundRect(434,152,212,60,22);X.fill();addGlow(540,330,110,'255,220,170',.35);
 for(const hx of[300,780]){X.fillStyle='#050409';X.shadowColor='rgba(190,205,255,.6)';X.shadowBlur=12*SC;X.beginPath();X.roundRect(hx-120,1640,240,330,90);X.fill();X.shadowColor='transparent'}}
// 2 · "Kig op, og du kigger i space": op gennem taget og ud i rummet — warp-stjerner, ringplanet, raket
function planet(x,y,r,ts){X.save();X.translate(x,y);X.rotate(-.35);X.strokeStyle='rgba(255,180,220,.5)';X.lineWidth=24;X.beginPath();X.ellipse(0,0,r*1.75,r*.36,0,PI,TAU);X.stroke();
 const g=X.createRadialGradient(-r*.4,-r*.45,r*.1,0,0,r);g.addColorStop(0,'#ffb0d4');g.addColorStop(.45,'#9a4cc0');g.addColorStop(1,'#26104e');X.fillStyle=g;X.beginPath();X.arc(0,0,r,0,TAU);X.fill();
 X.save();X.beginPath();X.arc(0,0,r,0,TAU);X.clip();X.fillStyle='rgba(255,255,255,.08)';for(let i=-3;i<4;i++)X.fillRect(-r,i*r*.24+Math.sin(ts+i)*4,r*2,r*.09);X.restore();
 X.strokeStyle='rgba(255,180,220,.75)';X.lineWidth=24;X.beginPath();X.ellipse(0,0,r*1.75,r*.36,0,0,PI);X.stroke();X.restore()}
function rocket(x,y,ang,s,ts){X.save();X.translate(x,y);X.rotate(ang);X.scale(s,s);const fl=120+Math.sin(ts*40)*25;
 X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(0,40,0,40+fl);g.addColorStop(0,'rgba(255,220,140,.95)');g.addColorStop(.5,'rgba(255,110,90,.6)');g.addColorStop(1,'rgba(255,80,120,0)');X.fillStyle=g;poly([[-30,40],[30,40],[0,40+fl]]);X.fill();X.restore();
 X.fillStyle=ACC;poly([[-46,0],[-82,60],[-40,40]]);X.fill();poly([[46,0],[82,60],[40,40]]);X.fill();
 X.fillStyle='#ecebf4';X.beginPath();X.moveTo(0,-140);X.quadraticCurveTo(54,-80,46,44);X.lineTo(-46,44);X.quadraticCurveTo(-54,-80,0,-140);X.fill();
 X.fillStyle='rgba(20,20,60,.22)';X.beginPath();X.moveTo(0,-140);X.quadraticCurveTo(54,-80,46,44);X.lineTo(8,44);X.quadraticCurveTo(14,-60,0,-140);X.fill();
 X.fillStyle='#5a7bd8';X.beginPath();X.arc(0,-40,20,0,TAU);X.fill();X.strokeStyle='#c9c8d8';X.lineWidth=6;X.stroke();X.restore()}
function space(t,ts,lt){const tS=WT(1,6);bg(['#05041a','#120c34','#2a1650']);
 glow(820,520,520,'180,80,255',.2);glow(260,1000,420,'255,90,140',.12);
 const sp=lerp(3.2,.5,eo(cl(lt/1.1)));{const r=R(41);X.save();X.globalCompositeOperation='lighter';for(let i=0;i<230;i++){const a=r()*TAU,d0=r(),ph=(d0+lt*sp*.3)%1,dist=Math.pow(ph,2.1)*1300+20,len=sp*ph*90+2,x=540+Math.cos(a)*dist,y=780+Math.sin(a)*dist;
  X.strokeStyle=`rgba(230,225,255,${.2+.65*ph})`;X.lineWidth=1+ph*2.4;X.beginPath();X.moveTo(x,y);X.lineTo(x+Math.cos(a)*len,y+Math.sin(a)*len);X.stroke()}X.restore()}
 X.fillStyle='#d9d4ff';X.beginPath();X.arc(860,520,34,0,TAU);X.fill();glow(860,520,90,'210,200,255',.3);
 planet(230,1560+(1-eo(cl(lt/.8)))*300,330,ts);
 const k=lin(ts,LT(1)-.06,LE(1)+.3);rocket(lerp(980,360,k),lerp(1700,760,k),-.62,.85,ts);
 if(ts>=tS)for(let i=0;i<7;i++){const r=R(500+i),q=pop(ts,tS+i*.03,.25),a=1-lin(ts,tS+.4,tS+.9);sparkle(540+(r()-.5)*760,760+(r()-.5)*700,(40+r()*50)*q,'255,240,250',a)}}
// 3 · "Jeg hører, de sparkede hans dør op i går": opgangsdøren sparkes op, støvlespor, splinter, blåt lys i vinduet
function door(t,ts,lt){const tK=WT(2,3),tG=WT(2,8);bg(['#1d2040','#151733','#0c0d20']);
 X.fillStyle=grad(1640,H,['#1b1b30','#0a0a16']);X.fillRect(-120,1640,W+240,420);X.fillStyle='rgba(255,255,255,.06)';X.fillRect(-120,1640,W+240,6);
 const bl=.55+.45*Math.sin(ts*15)*(Math.sin(ts*2.7)>-.2?1:.25);X.fillStyle='#0c1030';X.fillRect(36,520,170,460);addGlow(121,750,440,'70,110,255',.3*bl);X.fillStyle=`rgba(90,140,255,${.35*bl})`;X.fillRect(36,520,170,460);
 X.strokeStyle='#05050c';X.lineWidth=12;X.strokeRect(36,520,170,460);X.beginPath();X.moveTo(121,520);X.lineTo(121,980);X.moveTo(36,750);X.lineTo(206,750);X.stroke();
 const dx=330,dy=650,dw=420,dh=990,op=eo(lin(ts,tK+.07,tK+.42));
 X.fillStyle='#262037';X.fillRect(dx-34,dy-34,dw+68,dh+34);
 if(op>0){X.fillStyle=grad(dy,dy+dh,['#ffd79a','#ff9e5a']);X.fillRect(dx,dy,dw,dh);X.save();X.globalCompositeOperation='lighter';X.fillStyle=grad(dy+dh,H,[`rgba(255,190,110,${.45*op})`,'rgba(255,190,110,0)']);poly([[dx,dy+dh],[dx+dw,dy+dh],[dx+dw+380,H+40],[dx-380,H+40]]);X.fill();X.restore();
  rimFill(hoodBack,dx+dw*.62,dy+dh-6,.36,{fill:'#140c10',rim:'rgba(255,200,140,.7)'})}
 const a=op*1.3,w=dw*Math.cos(a),k=70*Math.sin(a),P=(u,v)=>[dx+u*w,dy+k*u+v*(dh-2*k*u)];
 X.fillStyle=grad(dy,dy+dh,['#6a3530','#4a2422']);poly([P(0,0),P(1,0),P(1,1),P(0,1)]);X.fill();X.fillStyle=`rgba(0,0,0,${.45*op})`;X.fill();
 X.strokeStyle='rgba(20,8,8,.6)';X.lineWidth=6;for(const[v0,v1]of[[.07,.45],[.52,.93]]){poly([P(.14,v0),P(.86,v0),P(.86,v1),P(.14,v1)]);X.stroke()}
 X.fillStyle=GOLD;const hp=P(.88,.53);X.beginPath();X.arc(hp[0],hp[1],13*Math.max(.3,Math.cos(a)),0,TAU);X.fill();const np=P(.5,.2);
 if(op<.3){X.fillStyle=GOLD;X.fillRect(np[0]-50,np[1]-24,100,48);X.fillStyle='#2a1a10';X.font='34px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('3. TV',np[0],np[1]+2)}
 if(ts>=tK){const bp=P(.5,.66),q=pop(ts,tK,.16);X.save();X.translate(bp[0],bp[1]);X.scale(Math.max(.2,Math.cos(a))*q,q);X.rotate(-.25);X.fillStyle='rgba(12,8,10,.82)';X.beginPath();X.ellipse(0,-50,52,74,0,0,TAU);X.fill();X.beginPath();X.ellipse(0,90,40,46,0,0,TAU);X.fill();
  X.strokeStyle='rgba(60,40,40,.9)';X.lineWidth=6;for(let i=0;i<5;i++){X.beginPath();X.moveTo(-40,-100+i*26);X.lineTo(40,-100+i*26);X.stroke()}X.restore();
  const dt=ts-tK;for(let j=0;j<16;j++){const r=R(300+j),d=dt-r()*.06;if(d<0||d>1)continue;const x=dx+dw*.9+(r()*900+200)*d,y=dy+dh*.52+(-400-r()*500)*d+1500*d*d;X.save();X.translate(x,y);X.rotate(r()*6+d*12);X.fillStyle=r()<.5?'#8a5a3a':'#c08a5a';X.fillRect(-26,-5,52,10);X.restore()}
  for(let j=0;j<5;j++){const q2=lin(dt,0,.8),r=R(400+j);X.fillStyle=`rgba(200,190,210,${.3*(1-q2)})`;X.beginPath();X.arc(dx+dw*.85+(r()-.3)*200*q2,dy+dh*.5+(r()-.5)*200*q2,40+q2*130,0,TAU);X.fill()}}
 X.fillStyle='#0a0a14';X.fillRect(520,470,40,40);addGlow(540,510,170,'255,210,150',.55);beam(540,505,0,1200,60,700,'255,210,150',.09);
 if(ts>=tG-.06){const q=pop(ts,tG-.06,.22);X.save();X.translate(900,860);X.rotate(.08);X.scale(q,q);X.fillStyle='#f3f1ea';X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=16*SC;X.shadowOffsetY=8*SC;X.fillRect(-110,-110,220,230);X.shadowColor='transparent';
  X.fillStyle=ACC;X.fillRect(-110,-110,220,56);X.fillStyle='#fff';X.font='40px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('KALENDER',0,-80);X.fillStyle='#16162a';X.font='88px Anton';X.fillText('I GÅR',0,30);X.restore()}}
// 4 · "Men det' lige meget, for varerene, we got it for days": kasser med VARER stables, kalenderen river dage af -> uendeligt
function box(x,y,w,h,sd){X.fillStyle='#9c6e44';X.fillRect(x,y,w,h);X.fillStyle='rgba(0,0,0,.18)';X.fillRect(x+w*.72,y,w*.28,h);X.fillStyle='#c9965f';X.fillRect(x,y,w,10);X.fillStyle='rgba(225,190,130,.9)';X.fillRect(x+w*.42,y,w*.16,h*.45);
 X.fillStyle='#f1ece2';X.fillRect(x+w*.14,y+h*.52,w*.5,h*.3);X.fillStyle='#1b1b24';X.font=`${h*.2|0}px Anton`;X.textAlign='center';X.textBaseline='middle';X.fillText('VARER',x+w*.39,y+h*.675)}
function days(t,ts,lt){const tW=WT(3,7),tD=WT(3,10);bg(['#1b1a36','#121226','#09090f']);
 X.fillStyle=grad(1620,H,['#191828','#09090f']);X.fillRect(-120,1620,W+240,420);
 const sw=Math.sin(ts*1.6)*.05;X.save();X.translate(330,0);X.rotate(sw);X.strokeStyle='#05050a';X.lineWidth=4;X.beginPath();X.moveTo(0,0);X.lineTo(0,420);X.stroke();X.fillStyle='#14141e';poly([[-70,470],[70,470],[30,410],[-30,410]]);X.fill();addGlow(0,470,120,'255,214,150',.6);beam(0,468,0,1300,140,900,'255,214,150',.12);X.restore();
 const t0=LT(3)-.06;for(let i=0;i<9;i++){const q=pop(ts,t0+i*BEAT*.5,.2);if(q<=0)continue;const c=i%3,r=Math.floor(i/3),w=170,h=130,x=70+c*(w+12)+(r%2)*40,y=1620-(r+1)*(h+6);X.save();X.translate(x+w/2,y+h);X.scale(q,q);X.translate(-(x+w/2),-(y+h));box(x,y,w,h,i);X.restore()}
 const cx=730,cy=840,n=ts<tW?1:Math.min(31,1+Math.floor((ts-tW)/.065));
 X.fillStyle='#1a1a1e';X.fillRect(cx-6,cy-260,12,30);X.save();X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=22*SC;X.shadowOffsetY=12*SC;X.fillStyle='#f3f1ea';X.fillRect(cx-170,cy-230,340,420);X.restore();
 X.fillStyle=ACC;X.fillRect(cx-170,cy-230,340,90);X.fillStyle='#fff';X.font='58px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('DAGE',cx,cy-184);
 if(ts>=tD){const q=pop(ts,tD,.25);X.save();X.translate(cx,cy+30);X.scale(q,q);X.fillStyle=ACC;X.font='italic 700 250px Play7';X.fillText('∞',0,10);X.restore()}else{X.fillStyle='#16162a';X.font='230px Anton';X.fillText(String(n),cx,cy+40)}
 for(let k=0;k<n-1;k++){const tk=tW+k*.065+.065,d=ts-tk;if(d<0||d>.7)continue;const r=R(600+k);X.save();X.translate(cx+(200+r()*300)*d,cy-20+(-300-r()*200)*d+1400*d*d);X.rotate((r()-.3)*7*d);X.globalAlpha=1-d/.7;X.fillStyle='#f3f1ea';X.fillRect(-170,-200,340,330);X.fillStyle='#16162a';X.font='170px Anton';X.fillText(String(k+1),0,-10);X.restore()}}
// 5 · "Stier gennem blokken, han kender dem ind og ud": kort oppefra over blokken, en lysende sti snor sig ind og ud
const MZ=(()=>{const r=R(505),B=[];for(let c=-1;c<6;c++)for(let rr=-2;rr<10;rr++){if(r()<.1)continue;B.push({x:c*240-110,y:rr*240-110,w:180,h:180,k:r(),cy:r()<.5})}
 const N=(c,rr)=>[c*240-140,rr*240-140],P=[N(2,10),N(2,8),N(1,8),N(1,7),N(3,7),N(3,5),N(2,5),N(2,4),N(4,4),N(4,3),N(3,3),N(3,1),N(1,1),N(1,0),N(2,0),N(2,-2)];let L=0;const C=[0];for(let i=1;i<P.length;i++){L+=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);C.push(L)}return{B,P,C,L}})();
function mzAt(d){const{P,C}=MZ;let i=1;while(i<C.length-1&&C[i]<d)i++;const q=cl((d-C[i-1])/(C[i]-C[i-1]));return[lerp(P[i-1][0],P[i][0],q),lerp(P[i-1][1],P[i][1],q)]}
function maze(t,ts,lt){const u=eio(lin(ts,LT(4)-.06,LE(4)+.15)),d=u*MZ.L,hd=mzAt(d);X.fillStyle='#0b0c22';X.fillRect(-120,-120,W+240,H+240);
 X.save();X.translate(540,1060);X.rotate(-.22+lt*.03);X.scale(1.08,1.08);X.translate(-lerp(540,hd[0],.75),-lerp(960,hd[1],.75));
 X.fillStyle='#13153a';X.fillRect(-600,-900,2400,3400);X.strokeStyle='rgba(255,255,255,.07)';X.lineWidth=3;X.setLineDash([24,22]);X.beginPath();for(let c=-1;c<7;c++){X.moveTo(c*240-140,-900);X.lineTo(c*240-140,2500)}for(let rr=-3;rr<11;rr++){X.moveTo(-600,rr*240-140);X.lineTo(1800,rr*240-140)}X.stroke();X.setLineDash([]);
 for(let c=-1;c<7;c++)for(let rr=-3;rr<11;rr+=2)glow(c*240-140,rr*240-140,70,'255,200,120',.18);
 for(const b of MZ.B){X.fillStyle='#090a1c';X.fillRect(b.x+10,b.y+14,b.w,b.h);X.fillStyle=b.k<.5?'#262966':'#2e2f70';X.fillRect(b.x,b.y,b.w,b.h);X.strokeStyle='rgba(190,205,255,.25)';X.lineWidth=3;X.strokeRect(b.x,b.y,b.w,b.h);
  if(b.cy){X.fillStyle='#181a44';X.fillRect(b.x+45,b.y+45,b.w-90,b.h-90);glow(b.x+b.w/2,b.y+b.h/2,60,'255,200,120',.35)}else{X.fillStyle='#1c1e4c';X.fillRect(b.x+30,b.y+40,40,30);X.fillRect(b.x+110,b.y+110,36,36)}}
 X.save();X.globalCompositeOperation='lighter';X.strokeStyle='rgba(255,91,110,.95)';X.lineWidth=12;X.lineCap='round';X.lineJoin='round';X.setLineDash([2,24]);X.beginPath();let acc=0;const{P,C}=MZ;X.moveTo(P[0][0],P[0][1]);for(let i=1;i<P.length;i++){if(C[i]<=d)X.lineTo(P[i][0],P[i][1]);else{X.lineTo(hd[0],hd[1]);break}}X.stroke();X.setLineDash([]);
 X.strokeStyle='rgba(255,91,110,.25)';X.lineWidth=30;X.stroke();X.restore();
 glow(hd[0],hd[1],110,'255,91,110',.6);const pr=(ts*2)%1;X.strokeStyle=`rgba(255,180,190,${1-pr})`;X.lineWidth=4;X.beginPath();X.arc(hd[0],hd[1],20+pr*60,0,TAU);X.stroke();X.fillStyle='#fff';X.beginPath();X.arc(hd[0],hd[1],14,0,TAU);X.fill();
 X.restore()}
// 6 · "Nærmest umuligt at fange ham på MATE": overvågningskamera, skærmen fanger kun en sløret streg -> INGEN MATCH
function cctv(t,ts,lt){const tF=WT(5,3),tM=WT(5,6);X.fillStyle='#1a1830';X.fillRect(-120,-120,W+240,H+240);
 X.strokeStyle='rgba(0,0,0,.4)';X.lineWidth=4;X.beginPath();for(let y=-60,rw=0;y<2000;y+=64,rw++){X.moveTo(-120,y);X.lineTo(W+120,y);for(let x=(rw%2)*80-160;x<W+120;x+=160){X.moveTo(x,y);X.lineTo(x,y+64)}}X.stroke();
 glow(540,400,700,'90,100,200',.15);
 const sw=Math.sin(ts*1.5)*.32;X.save();X.translate(900,640);X.fillStyle='#0b0b14';X.fillRect(-20,-140,40,140);X.rotate(.35+sw);X.fillStyle='#d8d8e2';X.beginPath();X.roundRect(-150,-50,230,100,18);X.fill();X.fillStyle='#9a9aac';X.fillRect(-150,20,230,30);
 X.fillStyle='#0b0b14';X.beginPath();X.arc(-150,0,46,0,TAU);X.fill();X.fillStyle='#2a3a8a';X.beginPath();X.arc(-150,0,26,0,TAU);X.fill();if(Math.floor(ts*2.4)%2)addGlow(40,-24,30,'255,40,50',1);X.restore();
 beam(760,660,PI*.3+sw*.6,900,40,500,'150,180,255',.06);
 const mx=110,my=780,mw=860,mh=760;X.fillStyle='#08080e';X.beginPath();X.roundRect(mx,my,mw,mh,40);X.fill();X.strokeStyle='rgba(190,205,255,.35)';X.lineWidth=4;X.stroke();
 const sx=mx+34,sy=my+34,sw2=mw-68,sh2=mh-68;X.save();X.beginPath();X.roundRect(sx,sy,sw2,sh2,18);X.clip();X.fillStyle=grad(sy,sy+sh2,['#2b3a36','#1a2422','#0f1514']);X.fillRect(sx,sy,sw2,sh2);
 X.fillStyle='#38463f';poly([[sx+sw2*.42,sy+sh2*.42],[sx+sw2*.58,sy+sh2*.42],[sx+sw2,sy+sh2],[sx,sy+sh2]]);X.fill();X.fillStyle='#202c28';X.fillRect(sx,sy+sh2*.05,sw2*.3,sh2*.5);X.fillRect(sx+sw2*.7,sy,sw2*.3,sh2*.5);
 glow(sx+sw2*.75,sy+sh2*.38,140,'220,255,220',.18);X.fillStyle='#0d1210';X.fillRect(sx+sw2*.74,sy+sh2*.36,8,sh2*.5);
 if(ts>=tF&&ts<tF+.45){const k=lin(ts,tF,tF+.45);for(let j=0;j<14;j++){X.save();X.globalAlpha=.05+j*.012;X.translate(lerp(sx-160,sx+sw2+160,k)-j*16,sy+sh2*.9);X.scale(.42,.26);X.fillStyle='#050807';hoodBack();X.fill();X.restore()}X.save();X.globalCompositeOperation='lighter';X.fillStyle='rgba(220,255,230,.12)';X.fillRect(lerp(sx-160,sx+sw2+160,k)-260,sy+sh2*.62,280,10);X.restore()}
 const r=R(Math.floor(ts*30));X.fillStyle='rgba(220,255,230,.05)';for(let y=sy;y<sy+sh2;y+=6)X.fillRect(sx,y,sw2,2);for(let i=0;i<220;i++){X.fillStyle=`rgba(220,255,230,${r()*.12})`;X.fillRect(sx+r()*sw2,sy+r()*sh2,3,3)}
 X.fillStyle='rgba(235,245,240,.9)';X.font='40px Anton';X.textAlign='left';X.textBaseline='top';X.fillText('CAM 04',sx+30,sy+26);const sec=59-Math.floor(ts*1.0)%60;X.textAlign='right';X.fillText('23:59:'+String(Math.floor(ts*7)%60).padStart(2,'0'),sx+sw2-30,sy+26);
 if(Math.floor(ts*2.2)%2){X.fillStyle='#ff3346';X.beginPath();X.arc(sx+50,sy+sh2-56,13,0,TAU);X.fill();X.fillStyle='rgba(235,245,240,.9)';X.textAlign='left';X.fillText('REC',sx+74,sy+sh2-78)}
 X.strokeStyle='rgba(235,245,240,.75)';X.lineWidth=5;for(const[cx,cy,dx2,dy2]of[[sx+20,sy+100,1,1],[sx+sw2-20,sy+100,-1,1],[sx+20,sy+sh2-20,1,-1],[sx+sw2-20,sy+sh2-20,-1,-1]]){X.beginPath();X.moveTo(cx,cy+dy2*50);X.lineTo(cx,cy);X.lineTo(cx+dx2*50,cy);X.stroke()}
 X.restore();
 if(ts>=tM-.04){const a=ts-tM+.04,s=a<.12?lerp(1.7,1,eo(a/.12)):1;X.save();X.translate(540,1160);X.rotate(-.12);X.scale(s,s);X.globalAlpha=cl(a/.06);X.strokeStyle=ACC;X.lineWidth=14;X.strokeRect(-330,-90,660,180);X.fillStyle=ACC;X.font='118px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('INGEN MATCH',0,8);X.restore()}}
// 7 · "Brormand, det' CPH City, min' youngins er litty": CPH CITY-neon tænder på taget, crewet bagfra med stjernekastere
function cphCity(t,ts,lt){const tC=WT(6,2),tL=WT(6,7);bg(['#141640','#2a2c62','#1a1840']);stars(12,120,ts,0,900,1,3);moon(905,610,54);
 drawCity(CITYB,1180,ts,{c0:'#26285e',c1:'#1c1d4c',wa:.45,s:.85});drawCity(CITYF,1290,ts,{s:1.05,dx:-60});
 const on=ts<tC?0:([1,0,1,1,0,1][Math.floor((ts-tC)*20)]??1);X.save();X.translate(540,880);X.strokeStyle='#0a0a18';X.lineWidth=8;X.beginPath();for(let i=-3;i<=3;i++){X.moveTo(i*120,40);X.lineTo(i*120,260)}X.moveTo(-380,150);X.lineTo(380,150);X.stroke();
 X.font='190px Anton';X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';
 if(on){X.shadowColor='rgba(255,91,110,.95)';X.shadowBlur=40*SC;X.strokeStyle=ACC;X.lineWidth=14;X.strokeText('CPH CITY',0,0);X.shadowBlur=14*SC;X.strokeStyle='#ffd3da';X.lineWidth=4;X.strokeText('CPH CITY',0,0);X.shadowColor='transparent';addGlow(0,0,520,'255,91,110',.22)}
 else{X.strokeStyle='rgba(255,91,110,.22)';X.lineWidth=12;X.strokeText('CPH CITY',0,0)}X.restore();
 X.fillStyle=grad(1500,H,['#0e0e26','#05050e']);X.fillRect(-120,1500,W+240,520);X.fillStyle='#1d1d40';X.fillRect(-120,1500,W+240,8);
 const FX=[180,400,660,900];FX.forEach((x,i)=>{const b=Math.abs(Math.sin(PI*bph(ts)+i))*8,s=.5+(i%2)*.04;rimFill(hoodBack,x,1960-b,s,{});
  if(ts>=tL-.05){const hx=x+(i%2?60:-60)*s*2,hy=1960-b-1040*s;X.strokeStyle='#07071a';X.lineWidth=24*s*2;X.lineCap='round';X.beginPath();X.moveTo(x+(i%2?150:-150)*s,1960-b-760*s);X.lineTo(hx,hy+40);X.stroke();sparks(ts,tL-.05+i*.04,hx,hy,26,700+i,{v:600})}});
 bokeh(18,12,['255,200,120','190,170,255','255,120,170'],.4,200,1400,ts)}
// 8 + 9 · "De trapper, som om det var safe" + "Skejs": figurerne løber op ad trappen til pengeskabet, som springer op med sedler
function safe(x,y,s,op,ts){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle='rgba(0,0,0,.5)';X.fillRect(-150,-10,320,20);
 X.fillStyle=grad(-340,0,['#6d7898','#3a4262','#242a42']);X.shadowColor=RIM;X.shadowBlur=14*SC;X.beginPath();X.roundRect(-160,-340,320,340,22);X.fill();X.shadowColor='transparent';
 if(op>0){X.fillStyle=grad(-300,-40,['#ffd27a','#d48a2a']);X.fillRect(-126,-306,252,272);addGlow(0,-170,300,'255,200,110',.6*op)}
 const a=op*1.25,w=252*Math.cos(a),k=40*Math.sin(a);X.fillStyle=grad(-306,-34,['#7d88aa','#4a5274']);poly([[-126,-306],[-126+w,-306+k],[-126+w,-34-k],[-126,-34]]);X.fill();X.strokeStyle='rgba(20,24,40,.7)';X.lineWidth=5;X.stroke();
 const c=[-126+w*.55,-170],cs=Math.max(.15,Math.cos(a));X.save();X.translate(c[0],c[1]);X.scale(cs,1);X.fillStyle='#c9cee0';X.beginPath();X.arc(0,0,58,0,TAU);X.fill();X.fillStyle='#2a304c';X.beginPath();X.arc(0,0,40,0,TAU);X.fill();
 X.strokeStyle='#c9cee0';X.lineWidth=3;for(let i=0;i<24;i++){const an=i/24*TAU+ts*.5;X.beginPath();X.moveTo(Math.cos(an)*30,Math.sin(an)*30);X.lineTo(Math.cos(an)*38,Math.sin(an)*38);X.stroke()}
 X.strokeStyle='#d9dcea';X.lineWidth=10;X.lineCap='round';for(let i=0;i<3;i++){const an=i/3*TAU+op*2;X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(an)*90,Math.sin(an)*90);X.stroke()}X.restore();
 X.fillStyle='#1a1e30';X.fillRect(-150,0,40,20);X.fillRect(110,0,40,20);X.restore()}
function stairs(t,ts,lt){const tSf=WT(7,6),tK=LT(8);bg(['#1c1c40','#13132c','#0a0a18']);
 X.fillStyle='#202258';X.fillRect(640,180,300,420);X.strokeStyle='#0a0a1a';X.lineWidth=14;X.strokeRect(640,180,300,420);X.beginPath();X.moveTo(790,180);X.lineTo(790,600);X.moveTo(640,390);X.lineTo(940,390);X.stroke();moon(840,300,40,.7);
 beam(790,390,.55,1500,260,900,'200,210,255',.07);
 const N=11,run=60,rise=92,x0=-40,y0=2000,ST=k=>[x0+k*run,y0-k*rise];
 X.fillStyle='#11112a';X.beginPath();X.moveTo(x0,y0);for(let k=0;k<N;k++){const p=ST(k);X.lineTo(p[0],p[1]-rise);X.lineTo(p[0]+run,p[1]-rise)}X.lineTo(W+120,y0-N*rise);X.lineTo(W+120,2100);X.lineTo(x0,2100);X.closePath();X.fill();
 X.strokeStyle='rgba(245,198,106,.55)';X.lineWidth=5;X.beginPath();for(let k=0;k<N;k++){const p=ST(k);X.moveTo(p[0],p[1]-rise);X.lineTo(p[0]+run,p[1]-rise)}X.stroke();
 X.strokeStyle='rgba(190,205,255,.25)';X.lineWidth=3;X.beginPath();for(let k=0;k<N;k++){const p=ST(k);X.moveTo(p[0],p[1]);X.lineTo(p[0],p[1]-rise)}X.stroke();
 X.strokeStyle='#0a0a18';X.lineWidth=10;X.beginPath();X.moveTo(x0+40,y0-230);X.lineTo(x0+N*run+40,y0-N*rise-230);for(let k=0;k<N;k+=2){const p=ST(k);X.moveTo(p[0]+40,p[1]-rise);X.lineTo(p[0]+40,p[1]-rise-140)}X.stroke();
 const land=ST(N);safe(land[0]+210,land[1]-rise+4,.82,eo(lin(ts,tK,tK+.3)),ts);
 if(ts>=tSf){sparkle(land[0]+300,land[1]-rise-300,90*(1-lin(ts,tSf,tSf+.5)),'255,250,235',1-lin(ts,tSf,tSf+.5))}
 for(let i=0;i<3;i++){const pr=cl(lt*.42+.1-i*.12,0,.95)*N,k=Math.floor(pr),f=pr-k,p=ST(k),hop=Math.sin(PI*f)*30;runner(p[0]+f*run+24,p[1]-rise-hop,.85,lt*14+i*2)}
 if(ts>=tK){flyingBills(ts,tK+.05,26,land[0]+210,land[1]-rise-170,9,1.6);addGlow(land[0]+210,land[1]-rise-170,400*(1-lin(ts,tK,tK+.8)),'255,210,120',.5)}}
// 10 · "Brormand har pillet ved keys, men ved ikk', hvordan man spiller piano": nøgleringen falder ned på klaveret, skæve toner
function keyring(x,y,rot,s){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.strokeStyle='#cfd2de';X.lineWidth=8;X.beginPath();X.arc(0,0,44,0,TAU);X.stroke();
 for(let i=0;i<3;i++){X.save();X.rotate(.5+i*.55);X.translate(0,44);X.fillStyle=i===1?GOLD:'#c3c7d6';X.beginPath();X.arc(0,30,30,0,TAU);X.fill();X.fillStyle='#14141e';X.beginPath();X.arc(0,24,9,0,TAU);X.fill();
  X.fillStyle=i===1?GOLD:'#c3c7d6';X.beginPath();X.moveTo(-12,52);X.lineTo(12,52);X.lineTo(12,170);X.lineTo(-2,180);X.lineTo(-2,160);X.lineTo(-12,150);X.lineTo(-12,130);X.lineTo(-2,120);X.lineTo(-12,110);X.closePath();X.fill();X.restore()}
 X.save();X.rotate(-.6);X.translate(0,44);X.fillStyle=ACC;X.beginPath();X.roundRect(-34,10,68,100,14);X.fill();X.fillStyle='#fff';X.beginPath();X.arc(0,30,8,0,TAU);X.fill();X.restore();X.restore()}
function qnote(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.fillStyle='#f3f1ea';X.shadowColor='rgba(255,91,110,.7)';X.shadowBlur=12*SC;X.beginPath();X.ellipse(0,0,24,17,-.4,0,TAU);X.fill();X.fillRect(15,-96,8,96);X.beginPath();X.moveTo(23,-96);X.quadraticCurveTo(54,-74,46,-40);X.quadraticCurveTo(42,-64,23,-68);X.fill();
 X.shadowColor='transparent';X.fillStyle=ACC;X.font='italic 700 60px Play7';X.textAlign='center';X.textBaseline='middle';X.fillText('?',60,-110);X.restore()}
function piano(t,ts,lt){const tK=WT(9,4),tH=WT(9,8),tP=WT(9,11);bg(['#151226','#0b0a14']);glow(540,700,700,'120,90,200',.12);
 X.fillStyle=grad(520,1080,['#0d0c14','#1d1b28','#060509']);X.fillRect(-120,520,W+240,560);X.fillStyle='rgba(255,255,255,.12)';poly([[120,540],[360,540],[160,1070],[-80,1070]]);X.fill();
 X.strokeStyle=GOLD;X.lineWidth=4;X.beginPath();X.moveTo(-120,1060);X.lineTo(W+120,1060);X.stroke();
 const yb=1090,yf=1760,NK=13,kx=(i,f)=>lerp(lerp(70,1010,i/NK),lerp(-60,1140,i/NK),f);
 const pr=new Set();if(ts>=tH){const n=bi(ts*2);const r=R(n*13+5);pr.add(Math.floor(r()*NK));pr.add(Math.floor(r()*NK))}
 for(let i=0;i<NK;i++){const p=pr.has(i),dy=p?16:0;X.fillStyle=p?'#d8d4e8':'#f2f0ea';poly([[kx(i,0)+3,yb+dy],[kx(i+1,0)-3,yb+dy],[kx(i+1,1)-4,yf],[kx(i,1)+4,yf]]);X.fill();X.fillStyle='rgba(0,0,0,.18)';X.fillRect(kx(i,1)+4,yf-24,kx(i+1,1)-kx(i,1)-8,24);
  if(p){X.save();X.globalCompositeOperation='lighter';X.fillStyle='rgba(255,91,110,.35)';poly([[kx(i,0)+3,yb+dy],[kx(i+1,0)-3,yb+dy],[kx(i+1,1)-4,yf],[kx(i,1)+4,yf]]);X.fill();X.restore()}}
 for(let i=1;i<NK;i++){if(i%7===3||i%7===0)continue;const xa=kx(i,0),xb=kx(i,.6);X.fillStyle='#0b0a10';poly([[xa-24,yb],[xa+24,yb],[xb+30,yb+(yf-yb)*.6],[xb-30,yb+(yf-yb)*.6]]);X.fill();X.fillStyle='rgba(255,255,255,.18)';X.fillRect(xb-20,yb+(yf-yb)*.6-14,40,6)}
 X.fillStyle='#08070c';X.fillRect(-120,yf,W+240,300);
 const fall=lin(ts,tK-.05,tK+.18),ky=ts<tK-.05?640+Math.sin(ts*5)*10:lerp(640,1300,ei(fall))-(ts>tK+.18?Math.abs(Math.sin((ts-tK-.18)*14))*60*Math.exp(-(ts-tK-.18)*7):0),kr=ts<tK-.05?Math.sin(ts*3)*.4:-.3;
 if(ts<tK+.18){X.strokeStyle='rgba(220,220,235,.6)';X.lineWidth=3;X.beginPath();X.moveTo(560,-40);X.lineTo(560,ky-44);X.stroke()}keyring(560,ky,kr,1.1);
 if(ts>=tH){for(let j=0;j<6;j++){const ph=(ts-tH)*.8+j/6;const q=ph%1;if(ts-tH<j*.15)continue;qnote(200+j*140+Math.sin(q*7+j)*50,1000-q*620,.9,Math.sin(q*6+j)*.5)}}
 if(ts>=tP)for(let i=0;i<8;i++){const r=R(820+i),q=pop(ts,tP+i*.02,.2),a=1-lin(ts,tP+.3,tP+.8);X.save();X.globalAlpha=a;qnote(540+(r()-.5)*800,900+(r()-.5)*400,q*1.2,(r()-.5));X.restore()}}
// 11 · "Selvstændig direktør; første firma, det var bando": det tilnaglede hus får et DIREKTØR-skilt og FIRMA NR. 1-neon
function bando(t,ts,lt){const tD=WT(10,1),tF=WT(10,3),tB=WT(10,6);bg(['#16183e','#262860','#141530']);stars(14,110,ts,0,800,1,3);moon(900,700,64);
 X.fillStyle=grad(1560,H,['#15152c','#08080f']);X.fillRect(-120,1560,W+240,520);
 X.strokeStyle='#07071a';X.lineCap='round';X.lineWidth=26;X.beginPath();X.moveTo(110,1580);X.lineTo(120,900);X.stroke();X.lineWidth=10;X.beginPath();[[120,1100,-140,860],[120,1000,20,760],[118,950,260,780],[120,1200,300,1060]].forEach(([a,b,c,d])=>{X.moveTo(a,b);X.lineTo(c,d)});X.stroke();
 X.fillStyle='#2a2638';X.shadowColor='rgba(190,205,255,.55)';X.shadowBlur=14*SC;X.fillRect(250,820,580,740);poly([[220,830],[540,560],[860,830]]);X.fill();X.shadowColor='transparent';
 X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=3;X.beginPath();for(let y=850;y<1560;y+=34){X.moveTo(250,y);X.lineTo(830,y)}X.stroke();
 for(const[wx,wy]of[[300,900],[650,900],[300,1180],[650,1180]]){X.fillStyle='#0b0b16';X.fillRect(wx,wy,130,180);X.fillStyle='#7d5e40';for(let i=0;i<3;i++){X.save();X.translate(wx+65,wy+40+i*55);X.rotate((i%2?.18:-.14));X.fillRect(-80,-12,160,24);X.restore()}X.fillStyle='rgba(0,0,0,.4)';for(let i=0;i<3;i++){X.beginPath();X.arc(wx+12,wy+40+i*55,4,0,TAU);X.arc(wx+118,wy+40+i*55,4,0,TAU);X.fill()}}
 X.fillStyle='#120f18';X.fillRect(480,1300,120,260);X.fillStyle='#2e2a3a';X.fillRect(440,1540,200,22);X.fillRect(420,1560,240,22);
 X.fillStyle='#6a4428';X.beginPath();X.roundRect(650,1500,110,70,8);X.fill();X.strokeStyle='#3a2414';X.lineWidth=7;X.beginPath();X.arc(705,1500,22,PI,TAU);X.stroke();X.fillStyle=GOLD;X.fillRect(700,1522,10,12);
 if(ts>=tD-.04){const q=pop(ts,tD-.04,.22);X.save();X.translate(540,1370);X.scale(q,q);X.fillStyle=grad(-30,30,['#ffe39a','#c99530']);X.fillRect(-86,-28,172,56);X.strokeStyle='#8a6420';X.lineWidth=3;X.strokeRect(-80,-22,160,44);X.fillStyle='#2a1a08';X.font='38px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('DIREKTØR',0,2);X.restore();sparkle(610,1345,50*(1-lin(ts,tD,tD+.4)),'255,240,200',1-lin(ts,tD,tD+.4))}
 if(ts>=tF-.04){const on=[1,0,1,1,0,1][Math.floor((ts-tF+.04)*20)]??1;X.save();X.translate(540,1130);X.rotate(-.04);X.font='italic 700 92px Play7';X.textAlign='center';X.textBaseline='middle';
  if(on){X.shadowColor='rgba(255,91,110,.95)';X.shadowBlur=30*SC;X.fillStyle=ACC;X.fillText('Firma nr. 1',0,0);X.shadowBlur=8*SC;X.fillStyle='#ffd6dc';X.fillText('Firma nr. 1',0,0);X.shadowColor='transparent';addGlow(0,0,380,'255,91,110',.2)}else{X.fillStyle='rgba(255,91,110,.25)';X.fillText('Firma nr. 1',0,0)}X.restore()}
 if(ts>=tB)beam(540,-80,0,1700,80,900,'230,235,255',.16*(1-lin(ts,tB+.6,tB+1.4)*.5))}
// 12 · "Offroad gennem CPH, se young brother kører slalom, hah": bilen oppefra snor sig mellem keglerne, baglygte-spor, mudder
function slalom(t,ts,lt){const tS=WT(11,8),tH=WT(11,9);
 const v=lt=>{const th=tH-(LT(11)-.06);return lt<th?1050*lt:1050*th+1050*(1-Math.exp(-(lt-th)*3))/3},sc=v(lt);
 X.fillStyle='#0c0d1e';X.fillRect(-120,-120,W+240,H+240);X.fillStyle='#17182f';X.fillRect(200,-120,680,H+240);
 X.fillStyle='#232445';X.fillRect(150,-120,50,H+240);X.fillRect(880,-120,50,H+240);
 X.fillStyle='rgba(255,255,255,.35)';for(let i=-2;i<12;i++){const y=((i*220+sc)%2200+2200)%2200-200;X.fillRect(206,y,8,120);X.fillRect(866,y,8,120)}
 for(let i=-2;i<6;i++){const y=((i*560+sc)%3360+3360)%3360-600;glow(170,y,260,'255,200,120',.22);glow(910,y+280,260,'255,200,120',.22);X.fillStyle='#08080f';X.fillRect(120,y-4,30,8);X.fillRect(930,y+276,30,8)}
 const CY=1350,cx=l=>540+180*Math.cos(v(l)/300*PI);
 const knocked=ts>=tH;for(let k=-1;k<14;k++){const y=CY-(k*300-sc)-0;if(y<-200||y>2200)continue;const kk=Math.round(sc/300),hit=knocked&&k===kk+1;if(hit){const d=ts-tH;tcone(540+d*700,y-d*900+2000*d*d,1,d*10)}else tcone(540,y,1)}
 const hist=[];for(let k=0;k<26;k++){const l=Math.max(0,lt-k*.022);hist.push([cx(l),CY+(sc-v(l))])}
 X.save();X.globalCompositeOperation='lighter';X.lineCap='round';for(const side of[-1,1]){X.beginPath();hist.forEach((p,i)=>{const x=p[0]+side*40;i?X.lineTo(x,p[1]+180):X.moveTo(x,p[1]+180)});X.strokeStyle='rgba(255,40,60,.5)';X.lineWidth=14;X.stroke();X.strokeStyle='rgba(255,140,150,.7)';X.lineWidth=4;X.stroke()}X.restore();
 const x=cx(lt),dx=(cx(lt+.01)-x)/Math.max(1e-3,v(lt+.01)-v(lt)),dr=knocked?eo(lin(ts,tH,tH+.7))*1.25:0,ang=Math.atan(dx)+dr;
 beam(x,CY-190,PI+ang,800,60,520,'235,240,255',.22);
 {const r=R(Math.floor(ts*30)*5+1);for(let j=0;j<18;j++){const d=r()*.5,px=x+(r()-.5)*160,py=CY+190+d*600*(knocked?.4:1);X.fillStyle=`rgba(${r()<.5?'90,70,55':'150,140,160'},${.5*(1-d*2)})`;X.beginPath();X.arc(px+(r()-.5)*120*d,py,8+d*40,0,TAU);X.fill()}}
 carTop(x,CY,ang,1);if(ts>=tS)sparkle(x+90,CY-200,80*(1-lin(ts,tS,tS+.4)),'255,250,240',1-lin(ts,tS,tS+.4));
 rain(ts,.12,9,90)}
// 13 · "De så mig hop' ud af den Benz, som om jeg var præsident": rød løber, sort sedan med flag, døren åbner, jakkesættet stiger ud, blitz
function seal(x,y,r,a,ts){if(a<=0)return;X.save();X.translate(x,y);X.globalAlpha=a;X.strokeStyle=GOLD;X.lineWidth=6;X.beginPath();X.arc(0,0,r,0,TAU);X.stroke();X.lineWidth=2;X.beginPath();X.arc(0,0,r*.86,0,TAU);X.stroke();
 X.fillStyle=GOLD;for(let i=0;i<13;i++){const an=i/13*TAU+ts*.15;poly(starP(Math.cos(an)*r*.72,Math.sin(an)*r*.72,r*.07,5,.45));X.fill()}poly(starP(0,0,r*.36,5,.45));X.fill();X.restore()}
function benz(t,ts,lt){const tO=WT(12,3),tB=WT(12,7),tP=WT(12,12);bg(['#100f2a','#1c1d4a','#0b0b1e']);
 for(let i=0;i<6;i++){const x=110+i*172;X.fillStyle=grad(300,1300,['rgba(200,205,255,.13)','rgba(200,205,255,.03)']);X.fillRect(x-34,300,68,1000);X.fillStyle='rgba(200,205,255,.12)';X.fillRect(x-48,280,96,26)}
 X.fillStyle='rgba(200,205,255,.1)';poly([[40,280],[540,110],[1040,280]]);X.fill();
 seal(540,760,140,.25+.75*pop(ts,tP,.3),ts);if(ts>=tP)addGlow(540,760,420*(1-lin(ts,tP,tP+1)*.4),'255,210,120',.45);
 for(const d of[-1,1])beam(540+d*560,-60,-d*(.35+Math.sin(ts*1.2+d)*.18),2200,40,520,'230,235,255',.12);
 X.fillStyle=grad(1300,H,['#141430','#07070f']);X.fillRect(-120,1300,W+240,720);
 X.fillStyle=grad(1500,H,['#8e1424','#c42032']);poly([[430,1480],[650,1480],[900,H+40],[180,H+40]]);X.fill();X.fillStyle='rgba(255,255,255,.06)';poly([[520,1480],[560,1480],[600,H+40],[480,H+40]]);X.fill();
 for(const d of[-1,1])for(let i=0;i<3;i++){const px=540+d*(150+i*110),py=1530+i*130;X.fillStyle=GOLD;X.fillRect(px-5,py-90,10,90);X.beginPath();X.arc(px,py-94,11,0,TAU);X.fill()}
 const door=eo(lin(ts,tO-.12,tO+.22)),gl=lin(ts,tB-.05,tB+.5);car(560,1490,.78,{ts,flags:true,door,glint:gl>0&&gl<1?gl:undefined,wheel:0});
 if(ts>=tO){const k=eo(lin(ts,tO,tO+.55));suitMan(lerp(480,440,k),lerp(1460,1720,k),lerp(.36,.6,k),{});}
 crowd(2010,7,77,ts,'rgba(190,205,255,.8)',.9);
 for(let i=0;i<14;i++){const tb=BT(Math.ceil(LT(12)/BEAT*2)/2+i*.5),a=1-lin(ts,tb,tb+.18);if(ts>=tb&&a>0){const r=R(i*77+12);sparkle(r()<.5?60+r()*260:780+r()*260,1640+r()*220,(90+r()*60),'255,255,255',a)}}
 if(lt<.4){const k=eo(lin(lt,0,.4)),x=lerp(-300,1400,k);X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(x-300,0,x+300,0);g.addColorStop(0,'rgba(255,30,50,0)');g.addColorStop(.5,'rgba(255,40,60,.85)');g.addColorStop(1,'rgba(255,30,50,0)');X.fillStyle=g;X.fillRect(x-300,900,600,90);X.fillStyle='rgba(255,180,190,.8)';X.fillRect(x-200,935,400,18);X.restore()}}
// 14 · "Hev en lille stak op af min lomme, som jeg havde glemt": hånden trækker en lille rulle sedler op af jakkelommen
function pocket(t,ts,lt){const tS=WT(13,3),tG=WT(13,11);bg(['#17153a','#0c0b1a']);bokeh(28,12,['255,200,120','190,170,255','255,120,170'],.4,100,1900,ts,1.3);
 const jk=()=>{X.beginPath();X.moveTo(-640,2140);X.lineTo(-640,780);X.quadraticCurveTo(-570,560,-262,515);X.lineTo(262,515);X.quadraticCurveTo(570,560,640,780);X.lineTo(640,2140);X.closePath()};
 X.save();X.translate(540,0);X.fillStyle='#151840';X.shadowColor=RIM;X.shadowBlur=18*SC;jk();X.fill();X.shadowColor='transparent';
 X.save();jk();X.clip();X.strokeStyle='rgba(190,205,255,.08)';X.lineWidth=3;X.beginPath();for(let x=-660;x<660;x+=42){X.moveTo(x,500);X.lineTo(x+24,2140)}X.stroke();X.fillStyle=grad(500,2140,['rgba(255,255,255,.05)','rgba(0,0,0,.25)']);X.fillRect(-660,500,1320,1640);X.restore();
 X.fillStyle='#e9e8f0';poly([[-152,515],[152,515],[0,1060]]);X.fill();X.fillStyle=ACC;poly([[-34,556],[34,556],[46,900],[0,990],[-46,900]]);X.fill();X.fillStyle='#c93a4c';poly([[-34,556],[34,556],[22,624],[-22,624]]);X.fill();
 for(const d of[-1,1]){const L=[[-150,515],[0,1110],[-62,1140],[-338,790],[-286,712],[-318,650],[-252,515]].map(([x,y])=>[x*d,y]);X.fillStyle='#0e1134';poly(L);X.fill();X.strokeStyle='rgba(190,205,255,.32)';X.lineWidth=4;X.stroke()}
 X.fillStyle='#0a0c26';for(const y of[1200,1400]){X.beginPath();X.arc(0,y,16,0,TAU);X.fill()}
 X.fillStyle='#f1f0f6';poly([[300,860],[420,860],[380,800],[350,835],[320,790]]);X.fill();X.strokeStyle='rgba(190,205,255,.3)';X.lineWidth=4;X.beginPath();X.moveTo(270,862);X.lineTo(450,862);X.stroke();
 X.fillStyle='#05061a';X.fillRect(-480,1438,360,16);
 const up=eo(lin(ts,tS-.22,tS+.25)),hx=-300,hy=lerp(1640,1150,up);
 X.save();X.beginPath();X.rect(-700,-200,1400,1646);X.clip();X.save();X.translate(hx,hy);X.rotate(-.12);X.scale(1.55,1.55);
 for(let i=0;i<6;i++)bill((i-2.5)*6,-130+i*6,(i-2.5)*.05,1.05,i%3);X.strokeStyle=ACC;X.lineWidth=12;X.beginPath();X.moveTo(-6,-176);X.lineTo(-6,-88);X.stroke();
 X.fillStyle='#8a5a3c';X.shadowColor='rgba(255,200,160,.55)';X.shadowBlur=12*SC;X.beginPath();X.roundRect(-110,-90,220,170,60);X.fill();X.shadowColor='transparent';X.strokeStyle='rgba(60,30,20,.5)';X.lineWidth=5;X.beginPath();for(let i=0;i<3;i++){X.moveTo(-60+i*50,-88);X.lineTo(-56+i*50,-30)}X.stroke();
 X.fillStyle='#e9e8f0';X.fillRect(-120,70,240,46);X.fillStyle='#151840';X.fillRect(-130,114,260,500);X.restore();X.restore();
 X.fillStyle='#12153a';X.shadowColor=RIM;X.shadowBlur=10*SC;X.beginPath();X.roundRect(-500,1446,400,74,10);X.fill();X.shadowColor='transparent';X.restore();
 if(ts>=tS)for(let i=0;i<6;i++){const r=R(900+i),q=pop(ts,tS+i*.04,.25),a=1-lin(ts,tS+.4,tS+.9);sparkle(240+(r()-.5)*420,hy-300+(r()-.5)*260,48*q,'255,244,210',a)}
 if(ts>=tG-.04){const q=pop(ts,tG-.04,.25);X.save();X.translate(760,1180);X.rotate(.12);X.scale(q,q);X.fillStyle=ACC;X.shadowColor='rgba(255,91,110,.8)';X.shadowBlur=24*SC;X.beginPath();X.arc(0,0,96,0,TAU);X.fill();X.shadowColor='transparent';X.fillStyle='#fff';X.font='140px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('!',0,6);X.restore()}}
// 15 · "Baby inde på klubben, hun bevæger den intenst": klubben, discokugle, lyskegler, dansegulv, silhuet der danser
function club(t,ts,lt){const tI=WT(14,7);bg(['#1c0f32','#2d1446','#0c0714']);
 const CB=['255,91,140','120,130,255','255,200,120','190,90,255','255,91,140'];for(let i=0;i<5;i++){const a=Math.sin(ts*1.3+i*1.7)*.55+(ts>=tI?Math.sin(ts*8+i)*.25:0);beam(120+i*210,-40,a,2200,30,620,CB[i],.14+(ts>=tI&&bi(ts)%2?.08:0))}
 X.save();X.translate(540,660);X.rotate(ts*.4);X.fillStyle='#bfc2d6';X.beginPath();X.arc(0,0,86,0,TAU);X.fill();X.save();X.beginPath();X.arc(0,0,86,0,TAU);X.clip();for(let y=-90;y<90;y+=18)for(let x=-90;x<90;x+=18){const r=R(x*31+y);X.fillStyle=`rgba(${r()<.2?'255,255,255':'40,40,70'},${.25+r()*.5})`;X.fillRect(x+1,y+1,16,16)}X.restore();X.restore();X.strokeStyle='#888';X.lineWidth=3;X.beginPath();X.moveTo(540,-40);X.lineTo(540,574);X.stroke();
 {const r=R(66);X.save();X.globalCompositeOperation='lighter';for(let i=0;i<60;i++){const a=r()*TAU+ts*.4,dd=200+r()*900;X.fillStyle=`rgba(255,255,255,${.2+r()*.3})`;X.beginPath();X.arc(540+Math.cos(a)*dd,660+Math.sin(a)*dd*.9,3+r()*5,0,TAU);X.fill()}X.restore()}
 X.fillStyle='#0c0816';X.fillRect(-120,1420,W+240,700);const yb=1420,yf=1940;for(let rr=0;rr<5;rr++)for(let c=-6;c<7;c++){const v0=rr/5,v1=(rr+1)/5,y0=lerp(yb,yf,v0*v0),y1=lerp(yb,yf,v1*v1),xs=v=>lerp(.35,1.25,v),r=R((c+20)*7+rr*3+bi(ts)*91);
  const col=r()<.35?CB[Math.floor(r()*5)]:'40,30,70';X.fillStyle=`rgba(${col},${col==='40,30,70'?.6:.55})`;poly([[540+c*160*xs(v0*v0)+4,y0+3],[540+(c+1)*160*xs(v0*v0)-4,y0+3],[540+(c+1)*160*xs(v1*v1)-4,y1-3],[540+c*160*xs(v1*v1)+4,y1-3]]);X.fill()}
 dancer(540,1640,.62,ts);crowd(1990,8,55,ts,'rgba(255,120,190,.85)',1.05);
 if(ts>=tI)for(let i=0;i<4;i++){const tb=tI+i*BEAT*.5,a=1-lin(ts,tb,tb+.12);if(ts>=tb&&a>0)addGlow(540,900,1200,'255,255,255',.25*a)}}
// 16 · "De trapper ikk' for skejsen, men fordi det' blevet en trend": telefonen med #TREND — grafen ER en trappe
function heart(x,y,s,a){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha=a;X.fillStyle=ACC;X.beginPath();X.moveTo(0,22);X.bezierCurveTo(-36,-2,-27,-30,-12,-27);X.bezierCurveTo(-5,-25,0,-18,0,-12);X.bezierCurveTo(0,-18,5,-25,12,-27);X.bezierCurveTo(27,-30,36,-2,0,22);X.fill();X.restore()}
function trend(t,ts,lt){const tS=WT(15,4),tT=WT(15,10);bg(['#151744','#0c0d26']);bokeh(38,12,['255,200,120','190,170,255','255,120,170'],.35,100,1900,ts,1.2);
 X.save();X.translate(540,1150);X.rotate(-.05+Math.sin(ts*.9)*.015);const pw=640,ph=1220;X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=40*SC;X.shadowOffsetY=20*SC;X.fillStyle='#0a0a12';X.beginPath();X.roundRect(-pw/2,-ph/2,pw,ph,80);X.fill();X.shadowColor='transparent';X.strokeStyle='rgba(190,205,255,.45)';X.lineWidth=4;X.stroke();
 const sx=-pw/2+22,sy=-ph/2+22,sw=pw-44,sh=ph-44;X.save();X.beginPath();X.roundRect(sx,sy,sw,sh,62);X.clip();X.fillStyle=grad(sy,sy+sh,['#1d2050','#141634']);X.fillRect(sx,sy,sw,sh);
 X.fillStyle='#fff';X.font='76px Anton';X.textAlign='left';X.textBaseline='top';X.fillText('#TREND',sx+50,sy+110);X.fillStyle='rgba(255,255,255,.5)';X.font='36px Anton';X.fillText('I DAG · KØBENHAVN',sx+52,sy+200);
 const gx0=sx+60,gy0=sy+sh-220,gw=sw-120,ghh=sh-560,N=7,u=lin(ts,LT(15)-.06,tT+.1),steps=u*N;X.strokeStyle='rgba(255,255,255,.12)';X.lineWidth=2;for(let i=0;i<=4;i++){X.beginPath();X.moveTo(gx0,gy0-i*ghh/4);X.lineTo(gx0+gw,gy0-i*ghh/4);X.stroke()}
 X.save();X.globalCompositeOperation='lighter';X.strokeStyle=ACC;X.lineWidth=10;X.lineJoin='round';X.beginPath();X.moveTo(gx0,gy0);let px=gx0,py=gy0;for(let k=0;k<N;k++){const f=cl(steps-k);if(f<=0)break;const nx=gx0+(k+1)*gw/N,ny=gy0-(k+1)*ghh/N,fx=cl(f*2),fy=cl(f*2-1);X.lineTo(lerp(px,nx,fx),py);if(fy>0)X.lineTo(nx,lerp(py,ny,fy));px=nx;py=ny}X.stroke();X.strokeStyle='rgba(255,91,110,.3)';X.lineWidth=28;X.stroke();X.restore();
 for(let i=0;i<2;i++){const pr=cl(steps-.6-i*.8,0,N-.01),k=Math.floor(pr),f=pr-k;runner(gx0+(k+f)*gw/N+10,gy0-(k)*ghh/N-(f>.5?ghh/N:0)-4,.34,ts*14+i*2)}
 if(ts>=tT){const q=pop(ts,tT,.25);X.save();X.translate(gx0+gw-20,gy0-ghh-20);X.scale(q,q);X.fillStyle=ACC;poly([[0,-70],[56,0],[20,0],[20,60],[-20,60],[-20,0],[-56,0]]);X.fill();X.restore();sparkle(gx0+gw-20,gy0-ghh-60,120*(1-lin(ts,tT,tT+.6)),'255,240,245',1-lin(ts,tT,tT+.6))}
 for(let i=0;i<8;i++){const t0=LT(15)+i*.35,d=ts-t0;if(d<0||d>1.4)continue;heart(sx+sw-90+Math.sin(d*5+i)*30,sy+sh-140-d*500,1.6,1-d/1.4)}
 X.restore();X.restore();
 if(ts>=tS-.04){const q=pop(ts,tS-.04,.22),a=1-lin(ts,tT,tT+.4);X.save();X.globalAlpha=a;X.translate(170,1480);X.rotate(-.18);X.scale(q*1.4,q*1.4);bill(0,0,0,1,0);X.strokeStyle=ACC;X.lineWidth=14;X.lineCap='round';X.beginPath();X.moveTo(-96,-56);X.lineTo(96,56);X.stroke();X.restore()}}
// 17 · "Uh-uh-uhh-uh": kortegen af sorte biler med små flag over broen, søgelys over byen
function motorcade(t,ts,lt){bg(['#121440','#26285e','#151436']);stars(16,130,ts,0,900,1,3);moon(860,300,60);
 for(const[x0,ph]of[[260,0],[820,2]])beam(x0,1150,PI+Math.sin(ts*.9+ph)*.45,1500,30,300,'210,220,255',.12);
 drawCity(CITYB,1120,ts,{c0:'#26285e',c1:'#1c1d4c',wa:.45,s:.85});drawCity(CITYF,1200,ts,{s:.95,dx:40});water(1200,1560,ts,7,70);
 X.fillStyle='#07071a';X.fillRect(-120,1520,W+240,60);X.fillStyle='#0d0d22';X.fillRect(-120,1580,W+240,500);
 {const off=(lt*60)%460;X.strokeStyle='#07071a';X.lineWidth=16;X.beginPath();for(let i=-1;i<4;i++){const x=i*460-off+100;X.moveTo(x,1530);X.lineTo(x,1130)}X.stroke();X.lineWidth=6;X.beginPath();for(let i=-1;i<3;i++){const xa=i*460-off+100,xb=xa+460;X.moveTo(xa,1140);X.quadraticCurveTo((xa+xb)/2,1560,xb,1140);for(let j=1;j<10;j++){const u=j/10,cx=lerp(xa,xb,u),cy=(1-u)*(1-u)*1140+2*(1-u)*u*1560+u*u*1140;X.moveTo(cx,cy);X.lineTo(cx,1520)}}X.stroke();X.fillStyle='#ff3046';for(let i=-1;i<4;i++){const x=i*460-off+100;if(Math.floor(ts*1.5+i)%2)addGlow(x,1126,30,'255,48,70',.9)}}
 for(let i=0;i<3;i++){const x=-520+lt*520+i*470;if(x<-600||x>1700)continue;car(x,1540,.42,{ts,flags:true,lights:true,blue:i===0,wheel:ts*10})}
 for(let i=0;i<6;i++){const x=((i*230-lt*120)%1380+1380)%1380-150;X.fillStyle='#07071a';X.fillRect(x-4,1380,8,140);addGlow(x,1380,80,'255,205,130',.5)}
 bokeh(48,12,['255,200,120','190,170,255','255,120,170'],.4,1500,1900,ts)}
// 18 · finale (uh-uh + titel/outro): talerstolen med det gyldne segl, flag og søgelys foran byen, publikum med mobil-lys
function finale(t,ts,lt){bg(['#121440','#262860','#141436']);stars(19,130,ts,0,900,1,3);moon(860,280,54);
 for(const[x0,ph]of[[160,0],[920,2.2],[540,4]])beam(x0,1300,PI+Math.sin(ts*.8+ph)*.5,1700,40,340,'215,225,255',.13);
 drawCity(CITYB,1150,ts,{c0:'#26285e',c1:'#1c1d4c',wa:.4,s:.85});drawCity(CITYF,1240,ts,{s:1,dx:-20,wa:.8});
 X.fillStyle=grad(1240,H,['#13132e','#06060f']);X.fillRect(-120,1240,W+240,800);
 X.fillStyle=grad(1300,H,['#8e1424','#c42032']);poly([[470,1300],[610,1300],[820,H+40],[260,H+40]]);X.fill();
 for(const d of[-1,1]){X.save();X.translate(540+d*330,1300);X.scale(d<0?-1:1,1);X.strokeStyle='#c9c9d4';X.lineWidth=8;X.beginPath();X.moveTo(0,0);X.lineTo(0,-560);X.stroke();X.fillStyle=GOLD;X.beginPath();X.arc(0,-566,12,0,TAU);X.fill();
  const P=[];for(let i=0;i<=10;i++){const u=i/10;P.push([-u*260,-550+Math.sin(ts*4-u*4+d)*18*u])}for(let i=10;i>=0;i--){const u=i/10;P.push([-u*260,-380+Math.sin(ts*4-u*4+d)*18*u])}X.fillStyle=ACC;poly(P);X.fill();X.fillStyle='rgba(0,0,0,.18)';X.fillRect(-260,-470,260,4);X.fillStyle='#fbfaf6';poly(starP(-130,-466+Math.sin(ts*4-2+d)*9,34,5,.45));X.fill();X.restore()}
 X.fillStyle=grad(940,1320,['#4a2a24','#2a1612']);X.shadowColor=RIM;X.shadowBlur=16*SC;poly([[420,950],[660,950],[630,1320],[450,1320]]);X.fill();X.shadowColor='transparent';X.fillStyle='#5a3428';X.fillRect(400,930,280,34);
 seal(540,1120,78,1,ts);addGlow(540,1120,200,'255,210,120',.25+.1*Math.sin(ts*3));
 X.strokeStyle='#1a1a24';X.lineWidth=6;X.beginPath();X.moveTo(510,930);X.lineTo(490,850);X.moveTo(570,930);X.lineTo(590,850);X.stroke();X.fillStyle='#2a2a36';X.beginPath();X.ellipse(488,842,14,20,-.3,0,TAU);X.ellipse(592,842,14,20,.3,0,TAU);X.fill();
 crowd(2010,8,91,ts,'rgba(190,205,255,.75)',.9);{const r=R(93);for(let i=0;i<14;i++){const x=r()*W,y=1760+r()*120+Math.sin(ts*2+i)*8;addGlow(x,y,26,'235,240,255',.7);X.fillStyle='#e9ecff';X.fillRect(x-6,y-10,12,20)}}
 bokeh(58,10,['255,200,120','190,170,255','255,120,170'],.35,300,1500,ts)}

const SCN=[[0,opening],[LT(0)-.06,starRoof],[LT(1)-.06,space],[LT(2)-.06,door],[LT(3)-.06,days],[LT(4)-.06,maze],[LT(5)-.06,cctv],[LT(6)-.06,cphCity],[LT(7)-.06,stairs],[LT(9)-.06,piano],
 [LT(10)-.06,bando],[LT(11)-.06,slalom],[BT(64),benz],[LT(13)-.06,pocket],[LT(14)-.06,club],[LT(15)-.06,trend],[LT(16)-.06,motorcade],[LT(18)-.06,finale]];
function sceneIdx(t){let i=0;while(i<SCN.length-1&&t>=SCN[i+1][0])i++;return i}

// ================= tekst (404: marmor-Anton, accent-ord i kursiv Playfair rød-pink) =================
const KEYS=[[1,7],[6],[3],[10],[2],[1],[2,7],[6],[0],[4,11],[1,6],[8],[7,12],[3,11],[3,7],[10],[],[]];
let LINES=[];
function layout(){X=M;LINES=LY.slice(0,18).map((L,li)=>{const keys=KEYS[li]||[],n=L.w.length,base=n===1?190:n<=5?124:n<=8?108:94;let rows=null;
 const mkI=bs=>L.w.map((w,wi)=>{const key=keys.includes(wi),s=key?bs*1.18:bs;let txt=w[0].replace(/[,.;]/g,'');if(!key)txt=txt.toUpperCase();const font=key?`italic 700 ${s}px Play7`:`${s}px Anton`;X.font=font;return{txt,s,font,wd:X.measureText(txt).width+(key?s*.12:0),t0:w[1],key,li,wi}});
 for(const bs of[base,base*.9,base*.8,base*.72,base*.64]){const items=mkI(bs),gap=bs*.26;rows=[[]];let w=0;for(const it of items){if(w+it.wd>940&&rows[rows.length-1].length){rows.push([]);w=0}rows[rows.length-1].push(it);w+=it.wd+gap}if(rows.length<=(n>8?3:2)||bs<base*.66){rows.forEach(r=>{r.gap=gap});break}}
 return{li,t0:L.w[0][1],t1:L.t1,rows}});
 LINES.forEach((L,i)=>{const nx=LINES[i+1];L.ex=nx?Math.min(nx.t0-(nx.t0-L.t1>.6?.25:.03),L.t1+1.1):Math.min(L.t1+1.3,TITLE-.12)})}
function drawWord(it,x,y,age,ex){const a=cl(age/.09),sc=1+.24*(1-eo(cl(age/.17)));X.save();X.globalAlpha=a*(1-ex);const cx=x+it.wd/2,cy=y-it.s*.36;X.translate(cx,cy-ex*50);X.scale(sc,sc);X.translate(-cx,-cy);
 if(ex>0)X.filter=`blur(${(ex*8*SC).toFixed(1)}px)`;X.font=it.font;X.textAlign='left';X.textBaseline='alphabetic';X.shadowColor='rgba(0,0,0,.75)';X.shadowBlur=16*SC;X.shadowOffsetX=4*SC;X.shadowOffsetY=9*SC;
 if(it.key){x+=it.s*.03;X.fillStyle=ACC;X.fillText(it.txt,x,y);X.globalCompositeOperation='lighter';X.globalAlpha*=.32;X.shadowColor='rgba(255,91,110,.9)';X.shadowBlur=26*SC;X.shadowOffsetX=0;X.shadowOffsetY=0;X.fillText(it.txt,x,y)}
 else{X.fillStyle=MARBLE;X.fillText(it.txt,x,y)}X.restore()}
function drawLines(t){for(const L of LINES){if(t<L.t0-.06||t>=L.ex+.2)continue;const ex=t>=L.ex?eo(lin(t,L.ex,L.ex+.2)):0;let y=240;
 L.rows.forEach((row,ri)=>{const rs=Math.max(...row.map(i=>i.s));y+=ri===0?rs*.8:rs*1.06;const tw=row.reduce((a,i)=>a+i.wd,0)+row.gap*(row.length-1);let x=(W-tw)/2;
  for(const it of row){if(t>=it.t0-.04)drawWord(it,x,y,t-it.t0+.04,ex);x+=it.wd+row.gap}})}}
function icon(kind,x,y,age){const sc=1+.3*(1-eo(cl(age/.2)));X.save();X.globalAlpha*=cl(age/.08);X.translate(x,y);X.scale(sc,sc);
 X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=16*SC;X.shadowOffsetY=8*SC;X.fillStyle=kind==='hjerte'?ACC:'#f1f0f6';X.beginPath();X.arc(0,0,58,0,TAU);X.fill();X.shadowColor='transparent';
 const ic=kind==='hjerte'?'#fff':'#16173a';X.fillStyle=ic;X.strokeStyle=ic;X.lineWidth=7;X.lineCap='round';X.lineJoin='round';X.beginPath();
 if(kind==='hjerte'){X.moveTo(0,22);X.bezierCurveTo(-36,-2,-27,-30,-12,-27);X.bezierCurveTo(-5,-25,0,-18,0,-12);X.bezierCurveTo(0,-18,5,-25,12,-27);X.bezierCurveTo(27,-30,36,-2,0,22);X.fill()}
 else if(kind==='plus'){X.moveTo(-18,0);X.lineTo(18,0);X.moveTo(0,-18);X.lineTo(0,18);X.stroke()}
 else{X.moveTo(-26,-18);X.lineTo(26,-18);X.quadraticCurveTo(30,-18,30,-14);X.lineTo(30,8);X.quadraticCurveTo(30,12,26,12);X.lineTo(-4,12);X.lineTo(-16,24);X.lineTo(-15,12);X.lineTo(-26,12);X.quadraticCurveTo(-30,12,-30,8);X.lineTo(-30,-14);X.quadraticCurveTo(-30,-18,-26,-18);X.stroke();
  X.beginPath();[-12,0,12].forEach(d=>{X.moveTo(d+3,-3);X.arc(d,-3,3,0,TAU)});X.fill()}X.restore()}
const OUT=[['hjerte','LIKE','hvis den ramte',HV[0]],['plus','FØLG','for mere',HV[1]],['boble','SKRIV','hvad du synes',HV[2]]];
function outro(t){if(t<HV[0]-.05||t>=OUTX+.25)return;const xo=t>=OUTX?eo(lin(t,OUTX,OUTX+.25)):0;X.save();X.globalAlpha=1-xo;X.translate(0,-xo*90);if(xo>0)X.filter=`blur(${(xo*8*SC).toFixed(1)}px)`;
 OUT.forEach(([kd,a,b,t0],i)=>{if(t<t0-.03)return;const y=1420+i*132,age=t-t0+.03;icon(kd,165,y,age);const sc=1+.2*(1-eo(cl(age/.18)));X.save();X.globalAlpha*=cl(age/.08);X.translate(250,y);X.scale(sc,sc);
  X.shadowColor='rgba(0,0,0,.75)';X.shadowBlur=16*SC;X.shadowOffsetX=4*SC;X.shadowOffsetY=9*SC;X.textBaseline='middle';X.textAlign='left';X.font='100px Anton';const w=X.measureText(a).width;X.fillStyle=MARBLE;X.fillText(a,0,8);
  X.font='italic 700 56px Play7';X.fillStyle=i===0?ACC:'#e6e5f0';X.fillText(b,w+24,10);X.restore()});
 if(t>=HV[3]-.03){const age=t-HV[3]+.03;X.save();X.globalAlpha*=cl(age/.12);X.translate(540,1842+12*(1-eo(cl(age/.2))));X.textAlign='center';X.textBaseline='middle';X.shadowColor='rgba(0,0,0,.75)';X.shadowBlur=16*SC;X.shadowOffsetY=8*SC;X.font='italic 700 58px Play7';X.fillStyle=ACC;X.fillText('og ønsk det næste nummer',0,0);X.restore()}X.restore()}
function title(t){if(t<TITLE-.03||t>=OUTX+.25)return;const age=t-TITLE+.03,sc=1+.25*(1-eo(cl(age/.22))),xo=t>=OUTX?eo(lin(t,OUTX,OUTX+.25)):0;X.save();X.globalAlpha=cl(age/.12)*(1-xo);if(xo>0)X.filter=`blur(${(xo*8*SC).toFixed(1)}px)`;X.translate(540,560-xo*90);X.scale(sc,sc);
 X.textAlign='center';X.textBaseline='alphabetic';X.shadowColor='rgba(0,0,0,.78)';X.shadowBlur=18*SC;X.shadowOffsetX=4*SC;X.shadowOffsetY=10*SC;
 X.font='100px Anton';if('letterSpacing' in X)X.letterSpacing='16px';X.fillStyle=MARBLE;X.fillText('CARMON',8,-215);if('letterSpacing' in X)X.letterSpacing='0px';
 X.font='italic 700 200px Play7';const w=X.measureText('Præsident').width,k=Math.min(1,960/w);X.scale(k,k);X.fillStyle=ACC;X.fillText('Præsident',0,0);
 X.globalCompositeOperation='lighter';X.globalAlpha*=.32;X.shadowColor='rgba(255,91,110,.95)';X.shadowBlur=40*SC;X.shadowOffsetX=0;X.shadowOffsetY=0;X.fillText('Præsident',0,0);X.restore()}

// ================= rystelser, bob, blitz, RGB-split =================
const SHK=[[WT(0,1),6],[WT(0,7),9],[WT(1,6),10],[WT(2,3),16],[WT(3,10),9],[WT(4,2),6],[WT(5,1),6],[WT(5,6),12],[WT(6,2),8],[WT(6,7),10],[WT(7,6),10],[LT(8),14],[WT(9,4),10],[WT(9,11),9],
 [WT(10,1),7],[WT(10,6),11],[WT(11,8),10],[WT(11,9),8],[WT(12,3),8],[WT(12,7),9],[WT(12,12),16],[WT(13,3),8],[WT(13,11),8],[WT(14,3),7],[WT(14,7),12],[WT(15,4),7],[WT(15,10),12],[LT(16),8],[LT(17),8],[TITLE,10]].filter(s=>s[0]<90);
const KEYT=SHK.map(s=>s[0]);
const FL=[[WT(0,7),.22,.2],[WT(6,7),.28,.2],[LT(8),.35,.2],[WT(12,12),.5,.3],[WT(14,7),.35,.15],[WT(15,10),.25,.2],[TITLE,.3,.25]].filter(s=>s[0]<90);
const RGB=[[WT(2,3),.22],[LT(8),.22],[WT(11,8),.25],[WT(12,12),.3],[WT(14,7),.22],[WT(15,10),.2],[TITLE,.22]].filter(s=>s[0]<90);
function rgbSplit(d){const w=W*SC,h=H*SC;TRX.globalCompositeOperation='copy';TRX.drawImage(canvas,0,0);TRX.globalCompositeOperation='multiply';TRX.fillStyle='#ff0000';TRX.fillRect(0,0,w,h);
 TBX.globalCompositeOperation='copy';TBX.drawImage(canvas,0,0);TBX.globalCompositeOperation='multiply';TBX.fillStyle='#0000ff';TBX.fillRect(0,0,w,h);
 M.save();M.setTransform(1,0,0,1,0,0);M.globalCompositeOperation='multiply';M.fillStyle='#00ff00';M.fillRect(0,0,w,h);M.globalCompositeOperation='lighter';M.drawImage(TR,d*SC,0);M.drawImage(TB,-d*SC,0);M.restore()}

// ================= renderAt =================
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);const ts=t;
 X=WLX;WLX.setTransform(SC,0,0,SC,0,0);WLX.globalAlpha=1;WLX.globalCompositeOperation='source-over';WLX.filter='none';WLX.shadowColor='transparent';WLX.setLineDash([]);
 const si=sceneIdx(t),s0=SCN[si][0];SCN[si][1](t,ts,ts-s0);
 const kw=si===SCN.length-1?eio(lin(ts,WIPE0,WIPE1)):0;
 if(kw>0){X.save();X.translate(0,-(1-kw)*(H+240));opening(t,t-TOTAL,0);X.globalCompositeOperation='lighter';const g=X.createLinearGradient(0,H+110,0,H+200);g.addColorStop(0,'rgba(255,40,60,.9)');g.addColorStop(.35,'rgba(255,90,110,.55)');g.addColorStop(1,'rgba(255,40,60,0)');X.fillStyle=g;X.fillRect(-120,H+110,W+240,90);X.fillStyle='rgba(255,200,205,.85)';X.fillRect(-120,H+112,W+240,8);X.restore()}
 X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#0b0b1e';M.fillRect(0,0,W*SC,H*SC);
 const amp=.6*cl(t/.4)*(1-kw),b=FIN.bob(t,BEAT,KEYT,amp),sh=FIN.shake(t,SHK);let z=1.03*b.s;
 if(si>0){const a=t-s0;z*=lerp((1+.012*Math.min(a,4))*(1+.045*(1-eo(cl(a/.3)))),1,kw)}
 M.setTransform(SC,0,0,SC,0,0);M.translate(540+b.dx+sh.dx,960+b.dy+sh.dy);M.rotate(b.rot+sh.rot);M.scale(z,z);M.translate(-540,-960);M.drawImage(WLC,0,0,W,H);
 for(const[rt,d]of RGB){const u=lin(t,rt,rt+d);if(t>=rt&&u<1){rgbSplit(14*(1-eo(u)));break}}
 M.setTransform(SC,0,0,SC,0,0);for(const[ft,a,d]of FL){const u=lin(t,ft,ft+d);if(t>=ft&&u<1){M.fillStyle=`rgba(255,246,250,${a*(1-eo(u))})`;M.fillRect(-80,-80,W+160,H+160)}}
 M.setTransform(SC,0,0,SC,0,0);M.translate(b.dx*.5+sh.dx*.35,b.dy*.5+sh.dy*.35);drawLines(t);
 M.setTransform(SC,0,0,SC,0,0);title(t);outro(t);
 M.setTransform(1,0,0,1,0,0);
 FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.035,.13,SC);FIN.dust(M,t,W*SC,H*SC,true,.2);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{}],['Play','fonts/playfair-display-latin-400-italic.woff2',{style:'italic'}],['Play7','fonts/playfair-display-latin-700-italic.woff2',{style:'italic'}]];
const fontsP=Promise.all(FONTS.map(([fam,src,desc])=>{const f=new FontFace(fam,`url(${BASE}${src})`,desc);document.fonts.add(f);return f.load().catch(()=>null)}));
const ready=fontsP.then(()=>{WLC=mk(W*SC,H*SC);WLX=WLC.getContext('2d');TR=mk(W*SC,H*SC);TRX=TR.getContext('2d');TB=mk(W*SC,H*SC);TBX=TB.getContext('2d');
 MARBLE=(()=>{const s=512,cc=mk(s,s/2),x=cc.getContext('2d'),r=R(51);x.fillStyle='#e8e8ee';x.fillRect(0,0,s,s/2);x.globalCompositeOperation='soft-light';x.globalAlpha=.7;x.drawImage(FIN.noise(s,s/2,40,3),0,0);x.globalAlpha=.5;x.drawImage(FIN.noise(s,s/2,10,4),0,0);
  x.globalCompositeOperation='source-over';x.globalAlpha=1;for(let i=0;i<14;i++){x.strokeStyle=`rgba(120,118,135,${.2+r()*.35})`;x.lineWidth=.6+r()*1.6;x.beginPath();let px=r()*s,py=r()*s/2;x.moveTo(px,py);for(let k=0;k<6;k++){px+=(r()-.3)*90;py+=(r()-.5)*50;x.lineTo(px,py)}x.stroke()}return M.createPattern(cc,'repeat')})();
 VIG=FIN.vig(W*SC,H*SC,{stops:[[0,1],[.45,1],[.7,.86],[.88,.7],[1,.58]]});layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.PraesidentScene=PraesidentScene})();
