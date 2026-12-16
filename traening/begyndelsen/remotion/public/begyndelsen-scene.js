// BEGYNDELSEN-SCENE — Ukendt Kunstner "Begyndelsen" (55 s, 87,5 BPM). Én scene-fil til begyndelsen.html (render.mjs) og Remotion (remotion/src/Begyndelsen.tsx).
// Kræver fin.js (FIN) og begyndelsen-tekst.js (BEG_LY).   const sc=BegyndelsenScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Idé: "kridt på coverets grå væg". Coveret er et sort-hvidt analogt foto af duoen foran en grå, plettet væg.
//  • intro: mørkekammer i rødt sikkerhedslys. Coveret fremkaldes i badet, og titlen skrives på beatet.
//    På droppet kører kameraet ind i væggen mellem de to, og væggen bliver tavlen, hvor resten af videoen tegnes i hvidt kridt.
//  • én bogstavelig kridt-scene pr. linje (jungle, panter, ulve, kirke + skole der synker, dukkefører med jordklode, rotteræs,
//    far og søn, dansker på kloden med Dannebrog, smertemåler, ANSVAR-sten, panser fra Sydkap til Svalbard, neon + plade, gaden,
//    sure ansigter, kulørte blade, sladderblad, mikrofoner + blitz). Én accentfarve: sikkerhedslysets rød.
//  • slut: coverfotoet kommer tilbage midt i blitzregnen, titel + LIKE/FØLG/SKRIV, så videoen looper.
// Udsnit: sang 40,75–95,75 s = vers-linje 1–18. Linjerne med n-ordet, stoffer, "kælling" og bordeller er IKKE med.
// Våben og stoffer tegnes ALDRIG. Ingen logoer, handles eller watermarks fra referencer. Brugerens eget vandmærke RAPFRADK er med.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2,D2R=PI/180;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const bk=(x,s=1.7)=>1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2);
function hash2(x,y){let h=(Math.imul(x|0,374761393)+Math.imul(y|0,668265263))|0;h=Math.imul(h^(h>>>13),1274126177);return ((h^(h>>>16))>>>0)/4294967296}
function vn(x,y){const xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi,u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf),a=hash2(xi,yi),b=hash2(xi+1,yi),c=hash2(xi,yi+1),d=hash2(xi+1,yi+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
const rgba=(c,a=1)=>`rgba(${c[0]|0},${c[1]|0},${c[2]|0},${a})`;

// grove verdenskort (lon, lat) til kridt-jordkloden
const CONT=[
 [[-17,21],[-16,12],[-12,7],[-8,4],[0,5],[9,4],[9,-1],[12,-6],[13,-12],[12,-17],[15,-27],[18,-34],[20,-35],[26,-34],[32,-28],[35,-24],[35,-18],[40,-15],[40,-10],[39,-5],[42,0],[48,4],[51,11],[44,11],[43,13],[39,16],[37,21],[33,28],[32,31],[25,32],[20,31],[11,33],[10,37],[3,37],[-5,36],[-10,30],[-13,27]],
 [[-9,37],[-9,43],[-2,44],[-4,48],[-1,49],[2,51],[5,53],[8,54],[8,57],[10,58],[11,55],[13,55],[14,54],[20,55],[21,57],[24,60],[22,61],[18,60],[19,63],[25,65],[22,66],[15,68],[20,70],[28,71],[31,70],[30,65],[34,65],[40,66],[44,68],[50,68],[60,69],[60,55],[50,45],[40,41],[28,41],[26,38],[23,37],[22,40],[19,40],[18,42],[13,45],[16,41],[18,40],[16,38],[12,42],[9,44],[3,43],[0,39],[-6,36]],
 [[10,78],[15,80],[22,80.5],[27,80],[22,77],[15,77]],
 [[60,69],[70,73],[80,73],[100,77],[115,74],[130,72],[140,72],[160,70],[180,68],[178,64],[163,60],[160,54],[156,51],[142,59],[136,54],[141,47],[135,43],[129,41],[127,35],[121,31],[122,25],[118,24],[110,20],[106,16],[109,11],[105,9],[103,1],[99,8],[98,16],[94,17],[91,22],[86,20],[80,15],[78,8],[73,17],[72,21],[67,25],[62,25],[57,26],[52,27],[48,30],[44,37],[40,41],[50,45],[60,55]],
 [[-80,9],[-77,1],[-81,-5],[-76,-14],[-71,-18],[-71,-30],[-74,-42],[-74,-52],[-68,-55],[-65,-55],[-69,-50],[-65,-41],[-57,-36],[-48,-26],[-41,-22],[-39,-14],[-35,-7],[-35,-5],[-44,-2],[-50,0],[-52,4],[-60,8],[-62,11],[-72,12],[-76,9]],
 [[-168,66],[-156,71],[-140,70],[-128,70],[-115,68],[-95,68],[-85,70],[-80,63],[-94,59],[-92,57],[-82,55],[-79,52],[-70,58],[-64,60],[-56,52],[-66,45],[-70,42],[-76,38],[-76,35],[-81,31],[-80,25],[-83,29],[-90,30],[-97,27],[-97,22],[-94,18],[-87,21],[-88,16],[-84,11],[-79,9],[-82,8],[-86,12],[-92,15],[-105,20],[-110,24],[-114,31],[-118,34],[-124,40],[-124,48],[-133,57],[-146,61],[-158,58],[-164,63]],
 [[114,-22],[114,-34],[122,-34],[131,-31],[138,-35],[141,-38],[147,-39],[150,-37],[153,-31],[153,-25],[146,-19],[143,-11],[136,-12],[131,-12],[125,-14],[121,-19]]];

function BegyndelsenScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'',CFG=Object.assign({cover:'assets/cover.jpg'},opt.cfg||{});
const W=1080,H=1920,BPM=87.459,BEAT=60/BPM,B0=.5292,TOTAL=55,DROP=B0+6*BEAT;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');let X=M;
const LY=window.BEG_LY||[];const R=FIN.R,mk=FIN.mk;
const BT=k=>B0+k*BEAT;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:99;
const LT=li=>LY[li]?LY[li].t0:99,LE=li=>LY[li]?LY[li].t1:99;
const HV=[BT(72),BT(73),BT(74),BT(75)],TITLE=BT(77);
const RED=[200,36,42],REDS=rgba(RED),INK='#101010',PAPER='#ebe8df';
const CHa=a=>`rgba(238,235,227,${a})`;
let COV=null,BG=null,CHC=null,CHP=null,WLC=null,WLX=null,VIG=null,TS=0,TN=0;

// ================= kridt =================
function mkChalk(){const s=256,c=mk(s,s),x=c.getContext('2d'),d=x.createImageData(s,s),r=R(91);
 for(let i=0;i<s*s;i++){const px=i%s,py=(i/s)|0,n=vn(px/2.3,py/2.3)*.55+vn(px/9,py/9)*.45;let a=.42+n*.68;if(r()<.08)a*=.25;d.data[i*4]=238;d.data[i*4+1]=235;d.data[i*4+2]=227;d.data[i*4+3]=Math.min(255,a*255)|0}
 x.putImageData(d,0,0);return c}
function sub(P,closed,st=34){const o=[],n=P.length,m=closed?n:n-1;for(let i=0;i<m;i++){const a=P[i],b=P[(i+1)%n],L=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.max(1,Math.ceil(L/st));for(let j=0;j<k;j++)o.push([a[0]+(b[0]-a[0])*j/k,a[1]+(b[1]-a[1])*j/k])}if(!closed)o.push(P[n-1]);return o}
function wob(P,amp,sd){const r=R(sd*7919+Math.floor(TS*15+1e-4)*31);return P.map(p=>[p[0]+(r()-.5)*amp,p[1]+(r()-.5)*amp])}
function poly(A,closed){X.beginPath();A.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));if(closed)X.closePath()}
// chalk(punkter, {w, k=afsløring 0..1, cl=lukket, fill, a, sd, amp, col, dbl})
function chalk(P,o={}){const k=o.k??1;if(k<=0||P.length<2)return;const closed=!!o.cl,w=o.w??6,amp=o.amp??2.2,sd=o.sd??1;
 const S=sub(P,closed,o.st||34),A=wob(S,amp,sd);X.save();X.globalAlpha*=(o.a??1);X.lineCap='round';X.lineJoin='round';
 if(o.fill){poly(A,true);X.fillStyle=o.fill;X.save();X.globalAlpha*=Math.min(1,k*1.6);X.fill();X.restore()}
 if(w>0){let L=0;for(let i=1;i<A.length;i++)L+=Math.hypot(A[i][0]-A[i-1][0],A[i][1]-A[i-1][1]);if(closed)L+=Math.hypot(A[0][0]-A[A.length-1][0],A[0][1]-A[A.length-1][1]);
  if(k<1)X.setLineDash([L*k,L+60]);poly(A,closed);X.strokeStyle=o.col||CHP;X.lineWidth=w;X.stroke();
  if(o.dbl!==false){const B=wob(S,amp*1.8,sd+5);poly(B,closed);X.globalAlpha*=.3;X.lineWidth=w*.5;X.stroke()}}
 X.restore()}
const circP=(cx,cy,r,n=40)=>{const P=[];for(let i=0;i<n;i++){const a=i/n*TAU;P.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r])}return P};
const ellP=(cx,cy,rx,ry,n=40,a0=0,a1=TAU)=>{const P=[];for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n;P.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry])}return P};
function ctext(txt,x,y,font,o={}){X.save();X.globalAlpha*=(o.a??1);X.font=font;X.textAlign=o.al||'center';X.textBaseline=o.bl||'middle';X.fillStyle=o.col||CHP;X.translate(x,y);if(o.rot)X.rotate(o.rot);if(o.s)X.scale(o.s,o.s);X.fillText(txt,0,0);X.restore()}
// silhuet med kridt-kant: tegnes først lyst forskudt (rim), så sort ovenpå
function sil(fn,ra=.8,col=INK){X.save();X.translate(-4,-3);fn(CHa(ra));X.restore();fn(col)}

// ================= figur (forfra/bagfra), fødder i (0,0), ca. 460 høj =================
function fig(x,y,s,o={}){X.save();X.translate(x,y);if(o.rot)X.rotate(o.rot);X.scale(s,s);if(o.lean)X.rotate(o.lean);
 const draw=c=>{X.fillStyle=c;X.strokeStyle=c;X.lineCap='round';X.lineJoin='round';
  const leg=(side,a,kn)=>{const hx=side*24,hy=-200,kx=hx+side*Math.sin(a)*100,ky=hy+Math.cos(a)*100,fa=a-(kn||0),fx=kx+side*Math.sin(fa)*100,fy=ky+Math.cos(fa)*100;X.lineWidth=44;X.beginPath();X.moveTo(hx,hy);X.lineTo(kx,ky);X.lineTo(fx,fy);X.stroke();X.beginPath();X.ellipse(fx+side*8,fy-6,26,13,0,0,TAU);X.fill()};
  leg(-1,o.lL??.06,o.kL);leg(1,o.lR??.06,o.kR);
  X.beginPath();X.moveTo(-62,-350);X.quadraticCurveTo(-76,-270,-52,-190);X.quadraticCurveTo(0,-176,52,-190);X.quadraticCurveTo(76,-270,62,-350);X.quadraticCurveTo(0,-372,-62,-350);X.fill();
  const arm=(side,a)=>{const sx=side*60,sy=-338,ex=sx+side*Math.sin(a[0])*118,ey=sy+Math.cos(a[0])*118,b=a[0]+a[1],hx=ex+side*Math.sin(b)*108,hy=ey+Math.cos(b)*108;X.lineWidth=32;X.beginPath();X.moveTo(sx,sy);X.lineTo(ex,ey);X.lineTo(hx,hy);X.stroke();X.beginPath();X.arc(hx,hy,19,0,TAU);X.fill()};
  arm(-1,o.aL||[.14,.06]);arm(1,o.aR||[.14,.06]);
  X.lineWidth=30;X.beginPath();X.moveTo(0,-360);X.lineTo(0,-392);X.stroke();
  if(o.hood){X.beginPath();X.ellipse(0,-414,50,56,0,0,TAU);X.fill();X.beginPath();X.moveTo(-50,-400);X.quadraticCurveTo(-66,-350,-40,-338);X.lineTo(40,-338);X.quadraticCurveTo(66,-350,50,-400);X.fill()}
  else{X.beginPath();X.arc(0,-416,40,0,TAU);X.fill();if(o.cap){X.beginPath();X.ellipse(0,-440,44,26,0,PI,TAU);X.fill();X.beginPath();X.ellipse(o.cap*26,-438,46,10,0,0,TAU);X.fill()}}
 };
 if(o.rim!==false){X.save();X.translate(-5,-4);draw(CHa(o.rimA??.8));X.restore()}draw(o.col||INK);X.restore()}

function eyes(x,y,s,a=1){if(a<=0)return;X.save();X.globalAlpha*=a;X.fillStyle='rgb(255,74,56)';X.shadowColor='rgba(255,40,30,.95)';X.shadowBlur=16*SC*s;for(const d of[-1,1]){X.beginPath();X.ellipse(x+d*17*s,y,8.5*s,4.4*s,d*.2,0,TAU);X.fill()}X.restore()}
function flashB(x,y,s,a){if(a<=0)return;X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(x,y,0,x,y,170*s);g.addColorStop(0,`rgba(255,255,250,${a})`);g.addColorStop(.22,`rgba(255,255,244,${a*.55})`);g.addColorStop(1,'rgba(255,255,240,0)');X.fillStyle=g;X.fillRect(x-170*s,y-170*s,340*s,340*s);
 X.strokeStyle=`rgba(255,255,250,${a})`;X.lineWidth=5*s;X.lineCap='round';X.beginPath();X.moveTo(x-120*s,y);X.lineTo(x+120*s,y);X.moveTo(x,y-120*s);X.lineTo(x,y+120*s);X.stroke();X.restore()}
function bubble(x,y,w,h,txt,k,tail){if(k<=0)return;X.save();X.translate(x,y);X.scale(k,k);chalk([...ellP(0,0,w/2,h/2,30,PI*.62,PI*2.38),[tail*w*.12,h*.75]],{cl:true,fill:'rgba(16,16,16,.95)',w:5,sd:x|0});ctext(txt,0,4,`italic 700 ${h*.42}px Play7`);X.restore()}

// ================= mørkekammer (intro) =================
function darkroom(t,ts){X.fillStyle='#0a0505';X.fillRect(0,0,W,H);
 const push=ei(lin(t,3.95,DROP)),z=1+push*7.6,px=220,py=740,ps=640,fx=px+360*ps/720,fy=py+140*ps/720;
 X.save();X.translate(fx,fy);X.scale(z,z);X.translate(-fx,-fy);
 const fl=1+.05*Math.sin(t*19)*Math.sin(t*5.3);
 let g=X.createRadialGradient(540,40,30,540,320,1500);g.addColorStop(0,`rgba(255,66,46,${.62*fl})`);g.addColorStop(.38,'rgba(140,18,12,.32)');g.addColorStop(1,'rgba(20,2,2,0)');X.fillStyle=g;X.fillRect(-200,-200,W+400,H+400);
 X.fillStyle='#1a0d0b';X.fillRect(380,30,320,96);X.fillStyle='rgba(255,96,70,.95)';X.shadowColor='rgba(255,60,40,1)';X.shadowBlur=46*SC;X.fillRect(400,58,280,50);X.shadowColor='transparent';X.shadowBlur=0;
 X.fillStyle='#211613';X.beginPath();X.roundRect(90,610,900,1010,44);X.fill();X.strokeStyle='rgba(255,90,66,.32)';X.lineWidth=6;X.stroke();
 X.fillStyle='#140b0a';X.beginPath();X.roundRect(124,644,832,942,30);X.fill();
 // lampens spejling i væsken
 X.save();X.globalCompositeOperation='lighter';g=X.createRadialGradient(540,700,10,540,760,420);g.addColorStop(0,'rgba(255,80,60,.22)');g.addColorStop(1,'rgba(255,80,60,0)');X.fillStyle=g;X.fillRect(124,644,832,600);X.restore();
 const dev=eo(lin(t,.25,3.7));
 X.save();X.translate(540,1060);X.rotate(-.025+.006*Math.sin(t*1.7));X.translate(-540,-1060);
 X.fillStyle='#f3efe8';X.fillRect(px,py,ps,ps);X.globalAlpha=dev*dev*(3-2*dev);X.drawImage(COV,px,py,ps,ps);X.globalAlpha=1;
 X.globalCompositeOperation='multiply';X.fillStyle=`rgb(255,${lerp(118,255,push)|0},${lerp(104,255,push)|0})`;X.fillRect(px,py,ps,ps);X.globalCompositeOperation='source-over';X.restore();
 // krusninger på væsken
 X.save();X.globalCompositeOperation='screen';X.strokeStyle='rgba(255,120,100,.16)';X.lineWidth=3;for(let i=0;i<5;i++){const yy=700+((ts*90+i*190)%880);X.beginPath();for(let x=140;x<=940;x+=20)X.lineTo(x,yy+Math.sin(x*.018+ts*3+i)*7);X.stroke()}X.restore();
 // fremkalder-tang
 X.save();X.translate(900,1540);X.rotate(-.6);X.fillStyle='#2a1c18';X.fillRect(-14,-260,22,280);X.fillRect(14,-250,22,270);X.restore();
 X.restore();
 if(push>0){X.fillStyle=`rgba(0,0,0,${.0})`}}

// ================= scener (én pr. linje) =================
function leaf(x,y,L,an,o={}){X.save();X.translate(x,y);X.rotate(an);const wd=L*.3,P=[];for(let i=0;i<=14;i++){const u=i/14;P.push([u*L,-Math.sin(u*PI)*wd*(1-u*.3)])}for(let i=14;i>=0;i--){const u=i/14;P.push([u*L,Math.sin(u*PI)*wd*(1-u*.3)])}
 chalk(P,{cl:true,fill:'rgba(14,14,14,.97)',w:o.w??5,k:o.k,sd:o.sd});chalk([[0,0],[L*.94,0]],{w:3,k:o.k,sd:(o.sd||1)+1,dbl:false});
 for(let j=1;j<=5;j++){const u=j/6,h=Math.sin(u*PI)*wd*(1-u*.3)*.85;chalk([[u*L,0],[u*L+L*.13,-h]],{w:2.5,k:o.k,sd:(o.sd||1)+j*3,dbl:false});chalk([[u*L,0],[u*L+L*.13,h]],{w:2.5,k:o.k,sd:(o.sd||1)+j*3+1,dbl:false})}X.restore()}
function panther(x,y,s,p,roar){X.save();X.translate(x,y);X.scale(s,s);
 const legs=[[-100,0],[-80,PI],[75,PI*.5],[95,PI*1.5]];
 sil(c=>{X.fillStyle=c;X.strokeStyle=c;X.lineCap='round';X.lineJoin='round';
  for(const[lx,ph]of legs){const a=Math.sin(p+ph)*.42*(roar?0:1),kx=lx+Math.sin(a)*48,ky=-70+Math.cos(a)*36,fx=kx+Math.sin(a*.4)*30,fy=0;X.lineWidth=26;X.beginPath();X.moveTo(lx,-80);X.lineTo(kx,ky);X.stroke();X.lineWidth=18;X.beginPath();X.moveTo(kx,ky);X.lineTo(fx,fy-6);X.stroke();X.beginPath();X.ellipse(fx+8,fy-6,15,8,0,0,TAU);X.fill()}
  X.beginPath();X.moveTo(-130,-95);X.bezierCurveTo(-60,-128,40,-122,95,-110);X.bezierCurveTo(128,-100,130,-60,100,-50);X.bezierCurveTo(40,-40,-40,-48,-110,-55);X.bezierCurveTo(-142,-60,-152,-86,-130,-95);X.fill();
  const tw=Math.sin(TS*3)*.25;X.lineWidth=14;X.beginPath();X.moveTo(-135,-86);X.bezierCurveTo(-190,-80,-205,-20+40*tw,-245,-40+30*tw);X.stroke();
  X.beginPath();X.moveTo(78,-112);X.quadraticCurveTo(110,-146,146,-118);X.lineTo(132,-68);X.lineTo(88,-58);X.fill();
  X.save();X.translate(118,-108);X.rotate(-.5*roar);X.beginPath();X.ellipse(25,-8,40,32,0,0,TAU);X.fill();X.beginPath();X.ellipse(58,2,25,17,.1,0,TAU);X.fill();
  X.beginPath();X.moveTo(4,-28);X.lineTo(10,-54);X.lineTo(24,-34);X.fill();X.beginPath();X.moveTo(26,-37);X.lineTo(36,-57);X.lineTo(46,-34);X.fill();
  if(roar){X.save();X.translate(36,12);X.rotate(.65*roar);X.beginPath();X.ellipse(20,6,30,9,0,0,TAU);X.fill();X.restore()}X.restore()});
 X.save();X.translate(118,-108);X.rotate(-.5*roar);X.fillStyle='rgb(255,80,60)';X.shadowColor='rgba(255,40,30,1)';X.shadowBlur=10*SC;X.beginPath();X.ellipse(44,-14,6.5,3.2,-.2,0,TAU);X.fill();X.shadowColor='transparent';
 if(roar>.3){X.fillStyle=CHP;for(let i=0;i<3;i++){X.beginPath();X.moveTo(56+i*9,13);X.lineTo(60+i*9,24);X.lineTo(64+i*9,13);X.fill()}}X.restore();X.restore()}
const VINES=(()=>{const r=R(12),a=[];for(let i=0;i<8;i++)a.push({x:40+i*140+(r()-.5)*60,len:380+r()*560,ph:r()*TAU,dl:r()*.4});return a})();
const LEAVES=[[-40,1940,540,-1.05,0],[90,1920,420,-.62,.1],[1120,1940,540,-2.1,.05],[990,1920,430,-2.5,.15],[-70,1560,400,-.3,.22],[1150,1540,400,-2.84,.27],[320,1990,340,-1.35,.33],[760,1990,340,-1.8,.38]];
const EYE1=[[170,1180,0],[880,1110,.7],[720,1300,1.4],[330,1310,2.1],[960,1440,2.8],[110,1440,1.1]];
function jungle(t,ts,u){X.fillStyle='rgba(0,0,0,.4)';X.fillRect(0,0,W,H);
 EYE1.forEach(([x,y,ph],i)=>{if(ts>DROP+.25+i*.22&&((ts*1.3+ph)%3)>.2)eyes(x,y,1.1)});
 VINES.forEach((v,i)=>{const k=eo(lin(ts,DROP+v.dl,DROP+v.dl+.6));if(k<=0)return;const sw=Math.sin(ts*1.4+v.ph)*18,P=[];for(let j=0;j<=10;j++){const q=j/10;P.push([v.x+sw*q*q+Math.sin(q*6+v.ph)*14,-20+q*v.len])}chalk(P,{w:5,k,sd:30+i});
  for(let j=2;j<=10;j+=2){const q=j/10;if(q>k)break;leaf(P[j][0],P[j][1],80,(j%4?1:-1)*.9+PI/2,{w:3,sd:i*10+j})}});
 chalk([[0,1448],[200,1436],[420,1452],[640,1440],[860,1456],[1080,1442]],{w:5,sd:21});
 const tS=WT(0,8),walk=ts<tS,px=walk?lerp(-300,470,lin(ts,DROP,tS)):470,ro=walk?0:eo(lin(ts,tS,tS+.15));
 panther(px,1446,1.5,ts*9,ro);
 if(ts>=WT(0,9)-.03){const v=(ts-WT(0,9)+.03)*2.2;for(let i=0;i<3;i++){const q=(v+i/3)%1,rr=60+q*260;chalk(ellP(px+300,1190,rr,rr,16,-1.2,.2),{w:5,a:1-q,sd:50+i,dbl:false})}}
 LEAVES.forEach(([x,y,L,an,dl],i)=>{const k=eo(lin(ts,DROP+dl,DROP+dl+.35));if(k<=0)return;leaf(x,y,L*(.6+.4*k),an+.035*Math.sin(ts*1.6+i),{k,sd:40+i*7})})}

const DOUBT=[[130,1.0,'løgn!',-1],[330,.86,'nej…',1],[750,.86,'bevis det',-1],[950,1.0,'tsk',1]];
function doubt(t,ts,u){const tO=WT(1,9),tP=tO+.56,tS=WT(1,7)-.05,tN=WT(1,3);
 // ballonen fra "jeg overdriver"
 if(ts>=tO-.05&&ts<tP){const k=ei(lin(ts,tO-.05,tP)),r=60+k*330+Math.sin(ts*30)*4*k,cx=540,cy=1260-k*120;
  chalk([[cx,cy+r],[cx+10,cy+r+40],[548,1500]],{w:3,sd:61,dbl:false});
  chalk(circP(cx,cy,r,48),{cl:true,fill:'rgba(26,26,26,.95)',w:6,sd:62});chalk(ellP(cx-r*.45,cy-r*.45,r*.18,r*.1,14,0,TAU),{w:4,a:.7,sd:63,dbl:false});
  ctext('BLA BLA BLA',cx,cy,`${40+k*80}px Anton`)}
 if(ts>=tP&&ts<tP+.45){const q=(ts-tP)/.45;for(let i=0;i<12;i++){const a=i/12*TAU,d0=200+q*240;chalk([[540+Math.cos(a)*d0,1140+Math.sin(a)*d0],[540+Math.cos(a)*(d0+90*(1-q)),1140+Math.sin(a)*(d0+90*(1-q))]],{w:7,a:1-q,sd:70+i,dbl:false})}
  ctext('POP!',540,1140,'150px Anton',{a:1-q,s:1+q*.3})}
 fig(540,1960,1.08,{cap:1});
 DOUBT.forEach(([x,s,txt,tl],i)=>{const sh=ts>tN&&ts<tN+.6?Math.sin(ts*38+i)*.05:0,sw=ts>=tS+i*.06;
  fig(x,2200,s*1.32,{rot:sh,col:'#1c1c1b',rimA:.55,aR:sw?[2.75,.15]:[.16,.06],aL:[.16,.06]});
  if(sw&&ts<tO){const k=bk(lin(ts,tS+i*.06,tS+i*.06+.15));const hx=x+1.32*s*(60+Math.sin(2.75)*118+Math.sin(2.9)*108),hy=2200-1.32*s*(338-Math.cos(2.75)*118-Math.cos(2.9)*108);X.save();X.translate(hx,hy);X.scale(k,k);chalk([[-16,0],[-18,-46],[-6,-50],[-4,-8],[4,-56],[14,-54],[12,-6],[22,-48],[30,-44],[24,4],[10,22],[-12,18]],{cl:true,fill:'#1c1c1b',w:4,sd:80+i});X.restore()}
  const tb=WT(1,2)+i*.12;if(ts>=tb&&ts<tO)bubble(x+(i<2?60:-60),1520-(i%2)*70,230,110,txt,bk(lin(ts,tb,tb+.14)),tl)})}

const RING=(()=>{const r=R(5),a=[];for(let i=0;i<16;i++)a.push({x:70+r()*940,y:760+r()*820,s:.6+r()*.8,t:r(),ph:r()*9});return a})();
function wolf(x,y,s,jaw){X.save();X.translate(x,y);X.scale(s,s);
 sil(c=>{X.fillStyle=c;X.beginPath();X.moveTo(-150,-60);X.lineTo(-176,-236);X.lineTo(-84,-132);X.quadraticCurveTo(0,-162,84,-132);X.lineTo(176,-236);X.lineTo(150,-60);X.quadraticCurveTo(178,40,92,96);X.quadraticCurveTo(44,176+jaw*50,0,186+jaw*70);X.quadraticCurveTo(-44,176+jaw*50,-92,96);X.quadraticCurveTo(-178,40,-150,-60);X.fill()},.75);
 for(const d of[-1,1])chalk([[d*150,-40],[d*112,10],[d*128,-10],[d*92,40]],{w:3,a:.6,sd:91+d,dbl:false});
 if(jaw>0){X.fillStyle='#2a0505';X.beginPath();X.ellipse(0,112+jaw*26,74,16+jaw*48,0,0,TAU);X.fill();X.fillStyle=CHP;
  for(let i=-3;i<=3;i++){const tx=i*19,ty=112+jaw*26-(14+jaw*44)*Math.sqrt(1-(i/3.8)**2);X.beginPath();X.moveTo(tx-8,ty);X.lineTo(tx,ty+18+(Math.abs(i)===2?14:0));X.lineTo(tx+8,ty);X.fill();const by=112+jaw*26+(14+jaw*44)*Math.sqrt(1-(i/3.8)**2);X.beginPath();X.moveTo(tx-8,by);X.lineTo(tx,by-16-(Math.abs(i)===2?12:0));X.lineTo(tx+8,by);X.fill()}}
 X.fillStyle='#050505';X.beginPath();X.ellipse(0,62,26,17,0,0,TAU);X.fill();X.fillStyle=CHa(.5);X.beginPath();X.ellipse(-8,56,8,4,0,0,TAU);X.fill();
 eyes(0,-38,2.6);X.restore()}
function wolves(t,ts,u){X.fillStyle='rgba(0,0,0,.66)';X.fillRect(0,0,W,H);const t0=LT(2),tS=WT(2,11);
 RING.forEach(e=>{if(ts<t0+e.t*(tS-t0-.2))return;if(((ts+e.ph)%2.3)<.13)return;eyes(e.x,e.y,e.s)});
 X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(540,1700,40,540,1700,520);g.addColorStop(0,'rgba(230,225,215,.2)');g.addColorStop(1,'rgba(230,225,215,0)');X.fillStyle=g;X.fillRect(0,1100,W,820);X.restore();
 fig(540,1990,1.18,{hood:true});
 if(ts>=tS-.14){const k=eo(lin(ts,tS-.14,tS+.1)),j=eo(lin(ts,tS-.02,tS+.16));wolf(540,lerp(1420,1130,k),lerp(.35,1.6,k),j)}}

function church(k){const f='rgba(15,15,15,.96)';
 chalk([[-150,0],[-150,-250],[0,-370],[150,-250],[150,0]],{fill:f,w:6,k,sd:81});
 chalk([[-56,0],[-56,-480],[56,-480],[56,0]],{fill:f,w:6,k,sd:82});chalk([[-70,-480],[0,-690],[70,-480]],{cl:true,fill:f,w:6,k,sd:83});
 chalk([[0,-690],[0,-780]],{w:8,k,sd:84});chalk([[-26,-752],[26,-752]],{w:8,k,sd:85});
 chalk([[-32,0],[-32,-80],...ellP(0,-80,32,34,10,PI,TAU),[32,0]],{w:5,k,sd:86});chalk(circP(0,-390,26,22),{cl:true,w:4,k,sd:87});
 chalk([[-26,-430],...ellP(0,-430,26,28,8,PI,TAU),[26,-430]],{w:4,k,sd:88});
 for(const d of[-1,1])chalk([[d*105-18,-110],[d*105-18,-180],...ellP(d*105,-180,18,20,8,PI,TAU),[d*105+18,-110]],{cl:true,w:4,k,sd:89+d})}
function school(k){const f='rgba(15,15,15,.96)';
 chalk([[-230,0],[-230,-260],[230,-260],[230,0]],{fill:f,w:6,k,sd:91});chalk([[-90,-260],[0,-332],[90,-260]],{cl:true,fill:f,w:5,k,sd:92});
 chalk(circP(0,-286,22,22),{cl:true,w:4,k,sd:93});chalk([[0,-286],[0,-302]],{w:3,k,sd:94,dbl:false});chalk([[0,-286],[11,-282]],{w:3,k,sd:95,dbl:false});
 for(const ry of[-215,-120])for(const cx of[-182,-112,112,182])chalk([[cx-24,ry],[cx+24,ry],[cx+24,ry+56],[cx-24,ry+56]],{cl:true,w:3.5,k,sd:96+cx+ry});
 chalk([[-36,0],[-36,-112],[36,-112],[36,0]],{w:5,k,sd:97});if(k>.8)ctext('SKOLE',0,-170,'40px Anton');
 chalk([[195,-260],[195,-420]],{w:5,k,sd:98});if(k>.7){X.fillStyle=REDS;X.beginPath();X.moveTo(197,-418);for(let i=0;i<=8;i++)X.lineTo(197+i*10,-418+Math.sin(TS*8-i*.8)*5*i/8);for(let i=8;i>=0;i--)X.lineTo(197+i*10,-382+Math.sin(TS*8-i*.8)*5*i/8);X.fill()}}
function sinking(t,ts,u){const GY=1500,t0=LT(3);
 const kC=eo(lin(ts,t0-.05,t0+.6)),kS=eo(lin(ts,t0+.2,t0+.85)),sC=ei(lin(ts,WT(3,9),WT(3,9)+1.1)),sS=ei(lin(ts,WT(3,11),WT(3,11)+.8));
 X.save();X.beginPath();X.rect(0,0,W,GY+4);X.clip();
 X.save();X.translate(310,GY+sC*820);X.rotate(-.12*sC);church(kC);X.restore();
 X.save();X.translate(790,GY+sS*560);X.rotate(.1*sS);school(kS);X.restore();X.restore();
 for(let j=0;j<6;j++){const y=GY+j*64,P=[];for(let x=-20;x<=1100;x+=40)P.push([x,y+Math.sin(x*.02+ts*2+j)*7]);chalk(P,{w:j?3:6,a:j?.55-j*.07:1,sd:60+j,dbl:j===0})}
 [[sC,310],[sS,790]].forEach(([s,x],n)=>{if(s>0&&s<1)for(let i=0;i<3;i++){const q=(s*2.5+i/3)%1,rr=80+q*260;chalk(ellP(x,GY+12,rr,rr*.2,36),{w:3.5,a:.75*(1-q),sd:70+i+n*5,dbl:false})}
  if(s>.05)for(let i=0;i<6;i++){const q=((ts*1.4+i/6+n*.3)%1);chalk(circP(x+Math.sin(i*2.3+n)*120,GY+260-q*240,6+i%3*4,10),{cl:true,w:3,a:1-q,sd:75+i,dbl:false})}})}

const SCRIB=(()=>{const r=R(404),P=[];let x=560,y=1220,a=r()*TAU;for(let i=0;i<260;i++){a+=(r()-.5)*1.5;x+=Math.cos(a)*22;y+=Math.sin(a)*22;if(x<230||x>850)a=PI-a;if(y<930||y>1480)a=-a;x=cl(x,220,860);y=cl(y,920,1490);P.push([x,y])}return P})();
function board(t,ts,u){const t0=LT(4),tD=WT(4,1),tS=WT(4,6),tF=WT(4,8);
 X.fillStyle='#2b241d';X.fillRect(96,800,888,820);X.fillStyle='#181b19';X.fillRect(130,834,820,752);
 chalk([[96,800],[984,800],[984,1620],[96,1620]],{cl:true,w:5,sd:120});chalk([[130,834],[950,834],[950,1586],[130,1586]],{cl:true,w:3,a:.6,sd:121});
 X.save();X.beginPath();X.rect(130,834,820,752);X.clip();
 // tavle-støv (gammel visket tekst)
 for(let i=0;i<5;i++)ctext(['a+b','x²','?','=','…'][i],220+i*150,1520-i%2*40,'italic 700 60px Play7',{a:.12});
 const kd=eo(lin(ts,tD,tD+.25));ctext('hvorfor?',300,910,'italic 700 72px Play7',{a:kd});
 const BX=[[200,990,'fordi'],[600,990,'altså'],[400,1180,'øhh']];
 BX.forEach(([x,y,s],i)=>{const k=eo(lin(ts,tD+.15+i*.2,tD+.45+i*.2));chalk([[x,y],[x+240,y],[x+240,y+100],[x,y+100]],{cl:true,w:5,k,sd:130+i});if(k>.6)ctext(s,x+120,y+52,'italic 700 54px Play7')});
 const kA=eo(lin(ts,tD+.6,tD+1.1));chalk([[445,1040],[595,1040]],{w:5,k:kA,sd:140});chalk([[720,1095],[600,1180]],{w:5,k:kA,sd:141});chalk([[400,1230],[320,1095]],{w:5,k:kA,sd:142});
 const ks=lin(ts,tS-.05,LE(4)+.15);if(ks>0){chalk(SCRIB,{w:6,k:ks,sd:150,amp:1.6});const n=Math.min(SCRIB.length-1,Math.floor(ks*(SCRIB.length-1))),p=SCRIB[n];
  if(ks<1){X.save();X.translate(p[0],p[1]);X.rotate(.5);X.fillStyle=PAPER;X.fillRect(-6,-46,12,46);sil(c=>{X.fillStyle=c;X.beginPath();X.ellipse(10,-62,38,30,.4,0,TAU);X.fill();X.fillRect(20,-70,90,60)},.7);X.restore()}}
 if(ts>=tF){const k=bk(lin(ts,tF,tF+.16));ctext('?',800,1300,'360px Anton',{s:k,col:REDS})}
 X.restore()}

function globe(cx,cy,r,rot,tilt,o={}){X.save();X.translate(cx,cy);
 const sph=(lo,la)=>{const l=lo*D2R+rot,p=la*D2R,x=Math.cos(p)*Math.sin(l),y0=Math.sin(p),z0=Math.cos(p)*Math.cos(l);return[x,-(y0*Math.cos(tilt)-z0*Math.sin(tilt)),y0*Math.sin(tilt)+z0*Math.cos(tilt)]};
 chalk(circP(0,0,r,72),{cl:true,fill:o.fill||'rgba(19,19,19,.97)',w:o.w||7,sd:301});
 X.save();X.beginPath();X.arc(0,0,r-2,0,TAU);X.clip();
 CONT.forEach((C,ci)=>{const P=[];let vis=0;for(const[lo,la]of C){const q=sph(lo,la);let x=q[0],y=q[1];if(q[2]>0)vis++;else{const m=Math.hypot(x,y)||1;x/=m;y/=m}P.push([x*r,y*r])}if(vis<2)return;chalk(P,{cl:true,fill:CHa(.2),w:Math.max(2,r/120),a:.95,sd:320+ci,st:Math.max(14,r/14),amp:1.4})});
 const line=(pts,sd)=>{let seg=[];const out=[];for(const q of pts){if(q[2]>0)seg.push([q[0]*r,q[1]*r]);else if(seg.length){out.push(seg);seg=[]}}if(seg.length)out.push(seg);out.forEach((s,j)=>{if(s.length>1)chalk(s,{w:Math.max(1.5,r/220),a:.32,sd:sd+j,dbl:false,st:30})})};
 for(let i=0;i<12;i++){const pts=[];for(let la=-90;la<=90;la+=10)pts.push(sph(i*30,la));line(pts,340+i*3)}
 for(const la of[-60,-30,0,30,60]){const pts=[];for(let lo=-180;lo<=180;lo+=10)pts.push(sph(lo,la));line(pts,380+la)}
 X.globalCompositeOperation='lighter';const g=X.createRadialGradient(-r*.4,-r*.45,0,-r*.4,-r*.45,r*1.1);g.addColorStop(0,'rgba(255,255,255,.12)');g.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=g;X.fillRect(-r,-r,2*r,2*r);
 X.restore();X.restore();return sph}

function jester(x,y,s){X.save();X.translate(x,y);X.scale(s,s);
 const horns=[[-1,[-60,-10],[-170,-60],[-200,40]],[0,[0,-20],[10,-170],[60,-150]],[1,[60,-10],[170,-60],[200,40]]];
 for(const[,a,b,c]of horns){X.beginPath();X.moveTo(a[0]-50,0);X.quadraticCurveTo(b[0],b[1]+20,c[0],c[1]);X.quadraticCurveTo(b[0]+20,b[1]+60,a[0]+50,0);X.closePath();X.fillStyle=REDS;X.fill();X.strokeStyle=CHP;X.lineWidth=4;X.stroke()}
 for(const[,,,c]of horns)chalk(circP(c[0],c[1],16,14),{cl:true,fill:PAPER,w:3,sd:170+c[0]});
 chalk([[-120,0],[120,0],[110,30],[-110,30]],{cl:true,fill:'#151515',w:4,sd:175});X.restore()}
function puppet(t,ts,u){const tN=WT(5,10),tV=WT(5,8),sw=Math.sin(ts*2.6),bar=.16*sw;
 sil(c=>{X.fillStyle=c;X.beginPath();X.moveTo(150,1250);X.bezierCurveTo(170,1050,220,930,360,900);X.quadraticCurveTo(440,880,480,866);X.lineTo(600,866);X.quadraticCurveTo(640,880,720,900);X.bezierCurveTo(860,930,910,1050,930,1250);X.closePath();X.fill();
  X.beginPath();X.arc(540,790,74,0,TAU);X.fill();X.fillRect(450,560,180,170);X.beginPath();X.ellipse(540,728,140,22,0,0,TAU);X.fill()},.75);
 X.fillStyle='rgba(238,235,227,.5)';X.fillRect(452,690,176,20);
 X.fillStyle=PAPER;X.beginPath();X.moveTo(492,866);X.lineTo(588,866);X.lineTo(540,1010);X.closePath();X.fill();X.fillStyle='#111';X.beginPath();X.moveTo(540,894);X.lineTo(506,878);X.lineTo(506,912);X.closePath();X.moveTo(540,894);X.lineTo(574,878);X.lineTo(574,912);X.closePath();X.fill();
 chalk([[470,870],[518,1020],[470,1080]],{w:4,sd:166,dbl:false});chalk([[610,870],[562,1020],[610,1080]],{w:4,sd:167,dbl:false});chalk([[650,1030],[700,1060],[760,1040]],{w:3,a:.7,sd:168,dbl:false});
 chalk(circP(568,782,17,16),{cl:true,w:3,sd:160,dbl:false});chalk([[585,786],[606,850]],{w:2,sd:161,dbl:false});chalk(ellP(540,815,34,14,10,.15,PI-.15),{w:4,sd:162,dbl:false});
 // hænder + styrekryds
 X.save();X.translate(540,1110);X.rotate(bar);
 chalk([[-250,0],[250,0],[250,24],[-250,24]],{cl:true,fill:'#2a241d',w:5,sd:163});chalk([[-12,-90],[12,-90],[12,110],[-12,110]],{cl:true,fill:'#2a241d',w:5,sd:164});
 sil(c=>{X.fillStyle=c;X.beginPath();X.ellipse(-210,-8,46,40,0,0,TAU);X.fill();X.beginPath();X.ellipse(210,-8,46,40,0,0,TAU);X.fill()},.7);X.restore();
 const ends=[[-240,12],[240,12],[0,-80],[0,100]].map(([x,y])=>[540+x*Math.cos(bar)-y*Math.sin(bar),1110+x*Math.sin(bar)+y*Math.cos(bar)]);
 const bounce=ts>=tV?Math.exp(-(ts-tV)*6)*Math.sin((ts-tV)*30)*30:0,gx=540+70*Math.sin(ts*2.6-.7),gy=1530+bounce,gr=230;
 const tops=[[-150,-170],[150,-170],[-60,-222],[60,-222]];
 ends.forEach((e,i)=>chalk([e,[gx+tops[i][0],gy+tops[i][1]]],{w:2.5,a:.85,sd:165+i,dbl:false}));
 globe(gx,gy,gr,ts*.9,.3);
 if(ts>=tN-.2){const k=lin(ts,tN-.2,tN),q=ts-tN,sq=q>0&&q<.3?.12*Math.sin(q*40)*Math.exp(-q*10):0;jester(gx,lerp(gy-900,gy-gr+12,ei(k)),1+sq)}}

const LANES=[1040,1210,1380,1550];
function rat(x,y,s,run,ph){X.save();X.translate(x,y);X.scale(s,s);const st=run?Math.sin(TS*40+ph):0;
 sil(c=>{X.fillStyle=c;X.strokeStyle=c;X.lineCap='round';X.lineWidth=7;X.beginPath();X.moveTo(-70,-22);X.bezierCurveTo(-130,-12,-150,-50+10*Math.sin(TS*8+ph),-205,-30-(run?20:0));X.stroke();
  X.beginPath();X.ellipse(-10,-40,72,38,-.05,0,TAU);X.fill();X.beginPath();X.moveTo(36,-64);X.quadraticCurveTo(96,-46,122,-28);X.quadraticCurveTo(84,-10,36,-18);X.fill();X.beginPath();X.arc(46,-70,17,0,TAU);X.fill();
  X.lineWidth=9;for(const[lx,p]of[[-50,0],[-30,PI],[25,PI*.5],[40,PI*1.5]]){const a=run?Math.sin(TS*40+ph+p)*.7:0;X.beginPath();X.moveTo(lx,-12);X.lineTo(lx+Math.sin(a)*26,4);X.stroke()}},.75);
 X.fillStyle=CHP;X.beginPath();X.arc(90,-40,4,0,TAU);X.fill();chalk([[118,-30],[150,-40]],{w:2,sd:180,dbl:false});chalk([[118,-28],[150,-22]],{w:2,sd:181,dbl:false});
 X.fillStyle=PAPER;X.beginPath();X.moveTo(34,-22);X.lineTo(44,-22);X.lineTo(46,6);X.lineTo(39,14);X.lineTo(32,6);X.fill();X.restore();
 if(run)for(let i=0;i<3;i++)chalk([[x-230*s-i*50,y-50*s+i*18],[x-330*s-i*90,y-50*s+i*18]],{w:4,a:.7,sd:190+i,dbl:false})}
function rats(t,ts,u){const tG=WT(6,10)-.03,trig=[WT(6,3),WT(6,4),WT(6,5)];
 chalk([[0,LANES[0]-110],[1080,LANES[0]-110]],{w:4,a:.8,sd:115});LANES.forEach((y,i)=>chalk([[0,y+70],[1080,y+70]],{w:4,a:.8,sd:110+i}));
 for(let y=LANES[0]-110;y<LANES[3]+70;y+=44)chalk([[262,y],[262,y+24]],{w:7,sd:120+y,dbl:false});
 ctext('START',265,LANES[0]-150,'56px Anton');LANES.forEach((y,i)=>ctext(String(i+1),60,y,'italic 700 60px Play7',{a:.5}));
 X.save();X.translate(820,820);chalk([[-140,-60],[140,-60],[140,60],[-140,60]],{cl:true,fill:'#141414',w:5,sd:125});chalk([[0,60],[0,140]],{w:6,sd:126});
 for(let i=0;i<3;i++){const on=ts>=trig[i]&&ts<tG,go=ts>=tG;X.beginPath();X.arc(-90+i*90,0,34,0,TAU);if(on){X.fillStyle=REDS;X.shadowColor='rgba(255,40,30,1)';X.shadowBlur=26*SC}else if(go){X.fillStyle='#f4f1ea';X.shadowColor='rgba(255,255,240,1)';X.shadowBlur=26*SC}else X.fillStyle='#262626';X.fill();X.shadowColor='transparent';X.strokeStyle=CHa(.6);X.lineWidth=3;X.stroke()}X.restore();
 LANES.forEach((y,i)=>{const go=ts-tG,acc=[2500,3000,2200,2800][i];let x=160+(go>0?acc*go*go+260*go:Math.sin(TS*20+i)*3);rat(x,y+48,1.05,go>0,i)})}

function lamp(x,y,s){X.save();X.translate(x,y);X.scale(s,s);
 const g=X.createLinearGradient(0,-660,0,0);g.addColorStop(0,'rgba(240,236,225,.3)');g.addColorStop(1,'rgba(240,236,225,0)');X.fillStyle=g;X.beginPath();X.moveTo(70,-650);X.lineTo(-170,0);X.lineTo(360,0);X.lineTo(120,-650);X.closePath();X.fill();
 chalk([[0,0],[0,-680],[30,-708],[96,-708]],{w:10,sd:400});chalk([[62,-708],[128,-708],[118,-662],[72,-662]],{cl:true,fill:CHa(.9),w:4,sd:401});X.restore()}
function crossed(x,y,s,k){if(k<=0)return;X.save();X.translate(x,y);X.scale(s*k,s*k);X.strokeStyle=REDS;X.lineWidth=7;X.lineCap='round';X.shadowColor='rgba(255,40,30,.9)';X.shadowBlur=12*SC;
 X.beginPath();X.arc(0,0,58,0,TAU);X.stroke();X.lineWidth=10;X.beginPath();X.moveTo(-12,26);X.lineTo(10,-36);X.moveTo(12,26);X.lineTo(-14,-30);X.stroke();X.fillStyle=REDS;X.beginPath();X.ellipse(0,32,20,14,0,0,TAU);X.fill();X.restore()}
function father(t,ts,u){const tN=WT(7,5),tF=WT(7,12);
 lamp(190,1790,1.05);
 const OTH=[[90,1.0],[880,.92],[1010,1.02]];
 OTH.forEach(([x,s],i)=>{fig(x,1800,s,{col:'#252524',rimA:.4,aL:[.3,.7],aR:[.3,.7]});crossed(x,1800-200*s,.9,ts>=tN+i*.1?bk(lin(ts,tN+i*.1,tN+i*.1+.15)):0)});
 if(ts>=tF-.04){const k=eo(lin(ts,tF-.04,tF+.2));X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(520,1480,40,520,1480,420);g.addColorStop(0,`rgba(240,236,226,${.3*k})`);g.addColorStop(1,'rgba(240,236,226,0)');X.fillStyle=g;X.fillRect(80,1040,880,880);X.restore()}
 fig(470,1810,1.16,{aR:[.62,-.55],aL:[.14,.05]});fig(652,1810,.62,{cap:-1});
 if(ts>=tF-.04)chalk(ellP(470,1810-1.16*470,70,20,30),{cl:true,w:5,sd:410,k:eo(lin(ts,tF-.04,tF+.2))})}

function dkflag(x,y,s,tt){X.save();X.translate(x,y);X.scale(s,s);const w=150,h=110,N=15;
 for(let i=0;i<N;i++){const x0=i*w/N,dy=Math.sin(tt*7-i*.55)*7*(i/N),sw=w/N+1;X.fillStyle=REDS;X.fillRect(x0,dy,sw,h);X.fillStyle='#f4f1ea';if(x0>=44&&x0<62)X.fillRect(x0,dy,sw,h);X.fillRect(x0,dy+46,sw,18)}X.restore()}
function crown(x,y,s){X.save();X.translate(x,y);X.scale(s,s);chalk([[-80,0],[-90,-90],[-45,-40],[0,-110],[45,-40],[90,-90],[80,0]],{cl:true,fill:PAPER,w:5,sd:420});
 for(const[gx,gy]of[[-90,-96],[0,-118],[90,-96]]){X.fillStyle=REDS;X.beginPath();X.arc(gx,gy,12,0,TAU);X.fill()}X.restore()}
function dane(t,ts,u){const t0=LT(8),tD=WT(8,2),tH=WT(8,9),gr=640,gx=540,gy=1270+gr;
 if(ts>=tH-.04){const k=eo(lin(ts,tH-.04,tH+.3));for(let i=0;i<14;i++){const a=-PI/2+(i-6.5)*.2;chalk([[540+Math.cos(a)*260,1000+Math.sin(a)*260],[540+Math.cos(a)*(260+300*k),1000+Math.sin(a)*(260+300*k)]],{w:5,a:.7,sd:430+i,dbl:false})}}
 globe(gx,gy,gr,ts*.4+1.2,.55);
 const hold=ts>=tD,wp=ts*7,still=ts>=tH;
 fig(540,1276,.46,{lL:still?.12:.22*Math.sin(wp),lR:still?.12:-.22*Math.sin(wp),aR:hold?[2.5,.1]:[.2,.1],aL:still?[2.3,.3]:[.35,.1]});
 if(hold){const k=bk(lin(ts,tD,tD+.2)),hx=540+186*.46,hy=1276-525*.46;chalk([[hx,hy+40],[hx,hy-210*k]],{w:5,sd:440,dbl:false});dkflag(hx+2,hy-210*k,1.05*k,ts)}
 if(ts>=tH-.08){const k=bk(lin(ts,tH-.08,tH+.12));crown(540,1276-.46*462,.5*k)}}

function gauge(t,ts,u){const c=[540,1560],r=400,t0=LT(9),tP=WT(9,8),tE=LE(9)+.15;
 X.beginPath();X.arc(c[0],c[1],r,PI,TAU);X.closePath();X.fillStyle='rgba(15,15,15,.94)';X.fill();
 chalk(ellP(c[0],c[1],r,r,60,PI,TAU),{w:7,sd:450});chalk(ellP(c[0],c[1],r-70,r-70,50,PI,TAU),{w:3,a:.6,sd:451});chalk([[c[0]-r-10,c[1]],[c[0]+r+10,c[1]]],{w:6,sd:452});
 for(let d=180;d<=360;d+=9){const a=d*D2R,maj=d%45===0,r0=r-(maj?62:34);chalk([[c[0]+Math.cos(a)*r0,c[1]+Math.sin(a)*r0],[c[0]+Math.cos(a)*(r-6),c[1]+Math.sin(a)*(r-6)]],{w:maj?5:3,sd:460+d,dbl:false,amp:1.2})}
 ctext('SMERTE',c[0],c[1]-150,'82px Anton');ctext('grænse',c[0],c[1]-80,'italic 700 48px Play7',{a:.8});
 const th=(ts<tP?300:lerp(300,352,eio(lin(ts,tP,tE))))*D2R;
 X.save();X.strokeStyle=rgba(RED,.85);X.lineWidth=30;X.beginPath();X.arc(c[0],c[1],r-22,th,TAU);X.stroke();X.restore();
 if(ts>=tP){X.save();X.strokeStyle=rgba(RED,.35);X.lineWidth=30;X.beginPath();X.arc(c[0],c[1],r-22,300*D2R,th);X.stroke();X.restore();chalk([[c[0]+Math.cos(300*D2R)*(r-80),c[1]+Math.sin(300*D2R)*(r-80)],[c[0]+Math.cos(300*D2R)*(r+20),c[1]+Math.sin(300*D2R)*(r+20)]],{w:4,a:.5,sd:470})}
 const ma=(ts<tP?lerp(196,293,eo(lin(ts,t0,tP))):th/D2R-7)*D2R,push=ts>=tP;
 X.save();X.translate(c[0],c[1]);X.rotate(ma-2*D2R);X.fillStyle=PAPER;X.beginPath();X.moveTo(0,-9);X.lineTo(r-80,0);X.lineTo(0,9);X.fill();X.fillStyle=REDS;X.beginPath();X.arc(0,0,22,0,TAU);X.fill();X.restore();
 X.save();X.translate(c[0]+Math.cos(th)*r,c[1]+Math.sin(th)*r);X.rotate(th+PI/2);X.fillStyle=REDS;X.fillRect(-4,-92,118,92);X.strokeStyle=CHP;X.lineWidth=3;X.strokeRect(-4,-92,118,92);X.fillStyle='#f4f1ea';X.font='30px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('TÆRSKEL',55,-46);X.restore();
 const lean=push?.42+.04*Math.sin(ts*30):.12,wk=ts*8;
 X.save();X.translate(c[0]+Math.cos(ma)*r,c[1]+Math.sin(ma)*r);X.rotate(ma+PI/2);fig(-24,0,.4,{lean,aL:[-1.45,.05],aR:[1.45,.05],lL:push?-.35:.25*Math.sin(wk),lR:push?.45:-.25*Math.sin(wk)});
 if(push)for(let i=0;i<3;i++){const q=((ts*2+i/3)%1);chalk(circP(-60-q*50,-200-q*20+i*16,5,8),{cl:true,w:3,a:1-q,sd:480+i,dbl:false})}X.restore();
 const tC=WT(9,9);if(ts>=tC+.2){const k=eo(lin(ts,tC+.2,tC+.35));const cx=c[0]+Math.cos(th)*(r-40),cy=c[1]+Math.sin(th)*(r-40);[[-1.2,170],[-2.2,130],[.4,150],[-.4,200],[2.6,110]].forEach(([a,l],i)=>chalk([[cx,cy],[cx+Math.cos(a)*l*.5,cy+Math.sin(a)*l*.5+12],[cx+Math.cos(a)*l,cy+Math.sin(a)*l]],{w:4,k,sd:490+i,dbl:false}))}}

function boulder(x,y,s){X.save();X.translate(x,y);X.scale(s,s);const P=[];const r=R(7);for(let i=0;i<14;i++){const a=i/14*TAU,rr=230*(.86+r()*.22);P.push([Math.cos(a)*rr*1.15,Math.sin(a)*rr*.92])}
 chalk(P,{cl:true,fill:'#1a1a1a',w:7,sd:500});chalk([[-150,-60],[-90,-20],[-110,40]],{w:3,a:.6,sd:501,dbl:false});chalk([[120,-120],[80,-60],[140,-10]],{w:3,a:.6,sd:502,dbl:false});
 ctext('ANSVAR',0,10,'110px Anton');X.restore()}
function atlas(t,ts,u){const tA=WT(10,8),tL=tA+.15,tB0=WT(10,2)-.05,tB1=WT(10,3)+.45,land=ts>=tL,sq=land?eo(lin(ts,tL,tL+.1)):0;
 const sk=lin(ts,WT(10,4),tL);if(!land&&sk>0){X.fillStyle=`rgba(0,0,0,${.2+.5*sk})`;X.beginPath();X.ellipse(540,1830,60+260*sk,14+26*sk,0,0,TAU);X.fill()}
 const shk=ts>=tB0&&ts<tB1?Math.sin(ts*70)*.03:0,y=1830+sq*26;
 if(land){X.fillStyle='rgba(0,0,0,.55)';X.beginPath();X.ellipse(540,1835,320,40,0,0,TAU);X.fill()}
 fig(540,y,1.2,land?{aL:[2.5,.42],aR:[2.5,.42],lL:.48,kL:.85,lR:.48,kR:.85}:{rot:shk,aL:[.22,-.12],aR:[.22,-.12]});
 if(ts>=tB0&&ts<tB1+.6)for(let i=0;i<6;i++){const q=((ts*1.6+i/6)%1),side=i%2?1:-1;chalk(circP(540+side*(60+q*90),1830-1.2*430-q*240,14+q*34,14),{cl:true,w:4,a:(1-q)*.9,sd:510+i,dbl:false})}
 if(ts>=tA-.22){const k=lin(ts,tA-.22,tL),by=y-1.2*545-178;boulder(540,land?by:lerp(-320,by,ei(k)),1)}
 if(land&&ts<tL+.5){const q=(ts-tL)/.5;for(let i=0;i<8;i++){const sd=i<4?-1:1,d=200+q*240+i%4*30;chalk(circP(540+sd*d,1820-q*60-(i%4)*20,16+q*30,12),{cl:true,w:4,a:1-q,sd:520+i,dbl:false})}}}

const HEX=(()=>{const a=[],hr=46,hw=Math.sqrt(3)*hr;for(let j=0;j<22;j++)for(let i=-1;i<14;i++){const x=i*hw+(j%2?hw/2:0)+120,y=820+j*hr*1.5;if(Math.hypot(x-540,y-1240)<430)a.push([x,y])}return a})();
function hexP(x,y,r){X.beginPath();for(let i=0;i<6;i++){const a=PI/6+i*PI/3;X.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r)}X.closePath()}
function penguin(x,y,s){X.save();X.translate(x,y);X.scale(s,s);sil(c=>{X.fillStyle=c;X.beginPath();X.ellipse(0,-50,26,44,0,0,TAU);X.fill();X.beginPath();X.arc(0,-98,18,0,TAU);X.fill()},.8);X.fillStyle=PAPER;X.beginPath();X.ellipse(4,-44,15,32,0,0,TAU);X.fill();X.fillStyle=REDS;X.beginPath();X.moveTo(14,-100);X.lineTo(30,-95);X.lineTo(14,-90);X.fill();X.fillStyle=CHP;X.beginPath();X.arc(6,-102,3,0,TAU);X.fill();X.restore()}
function bear(x,y,s){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=PAPER;X.strokeStyle='#111';X.lineWidth=3;X.beginPath();X.ellipse(0,-42,58,30,0,0,TAU);X.fill();X.beginPath();X.ellipse(56,-56,22,17,-.3,0,TAU);X.fill();X.beginPath();X.ellipse(76,-50,12,9,0,0,TAU);X.fill();
 for(const lx of[-38,-18,24,40])X.fillRect(lx-7,-30,14,30);X.beginPath();X.arc(50,-72,6,0,TAU);X.fill();X.fillStyle='#111';X.beginPath();X.arc(86,-52,3.5,0,TAU);X.fill();X.beginPath();X.arc(62,-60,2.5,0,TAU);X.fill();X.restore()}
function pin(x,y,k,lab,side){if(k<=0)return;const yy=y-(1-k)*380;X.save();X.strokeStyle=CHP;X.lineWidth=5;X.beginPath();X.moveTo(x,yy);X.lineTo(x,yy-70);X.stroke();X.fillStyle=REDS;X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=10*SC;X.beginPath();X.arc(x,yy-82,24,0,TAU);X.fill();X.shadowColor='transparent';X.fillStyle='rgba(255,255,255,.5)';X.beginPath();X.arc(x-8,yy-89,7,0,TAU);X.fill();X.restore();
 if(k>=1){X.save();X.fillStyle='rgba(12,12,12,.85)';X.font='58px Anton';const w=X.measureText(lab).width;X.fillRect(side>0?x+34:x-34-w-24,yy-118,w+24,72);X.restore();ctext(lab,x+side*46,yy-80,'58px Anton',{al:side>0?'left':'right'})}}
function armour(t,ts,u){const c=[540,1240],r=410,rot=-17*D2R+.06*Math.sin(ts*.6),tilt=.25,t3=WT(11,3)-.06,tE=LE(11)+.1;
 const sph=globe(c[0],c[1],r,rot,tilt);
 X.save();X.beginPath();X.arc(c[0],c[1],r-3,0,TAU);X.clip();
 for(const[x,y]of HEX){const ny=(c[1]+r-y)/(2*r),ta=lerp(t3,tE,ny);if(ts<ta)continue;const k=bk(lin(ts,ta,ta+.12));hexP(x,y,44*k);X.fillStyle='rgba(22,22,22,.96)';X.fill();X.strokeStyle=CHP;X.lineWidth=3;X.stroke();
  X.fillStyle=CHa(.55);for(let i=0;i<3;i++){const a=PI/6+i*2*PI/3;X.beginPath();X.arc(x+Math.cos(a)*30*k,y+Math.sin(a)*30*k,3.2,0,TAU);X.fill()}
  X.fillStyle='rgba(255,255,255,.07)';hexP(x-6,y-6,26*k);X.fill()}
 X.restore();
 const pS=sph(18.5,-34.3),pV=sph(16,78),sX=c[0]+pS[0]*r,sY=c[1]+pS[1]*r,vX=c[0]+pV[0]*r,vY=c[1]+pV[1]*r,tS=WT(11,5),tV=WT(11,7);
 if(ts>=tS)penguin(sX-60,sY+6,1.1);if(ts>=tV)bear(vX-150,vY+4,.95);
 pin(sX,sY,eo(lin(ts,tS-.1,tS+.08)),'SYDKAP',1);pin(vX,vY,eo(lin(ts,tV-.1,tV+.08)),'SVALBARD',1);
 if(ts>=tS&&ts>=tV-.1){}}

function vinyl(x,y,r,a){X.save();X.translate(x,y);X.rotate(a);X.fillStyle='#0c0c0c';X.beginPath();X.arc(0,0,r,0,TAU);X.fill();
 X.strokeStyle='rgba(255,255,255,.07)';X.lineWidth=2;for(let rr=r*.4;rr<r*.97;rr+=7){X.beginPath();X.arc(0,0,rr,0,TAU);X.stroke()}
 X.fillStyle='rgba(255,255,255,.09)';X.beginPath();X.moveTo(0,0);X.arc(0,0,r*.97,-.55,-.2);X.fill();X.beginPath();X.moveTo(0,0);X.arc(0,0,r*.97,2.6,2.95);X.fill();
 X.fillStyle=REDS;X.beginPath();X.arc(0,0,r*.34,0,TAU);X.fill();X.fillStyle='#f3efe8';X.textAlign='center';X.textBaseline='middle';X.font=`${r*.085}px Anton`;X.fillText('BEGYNDELSEN',0,-r*.14);X.font=`${r*.05}px Anton`;X.fillText('UKENDT KUNSTNER',0,r*.14);
 X.fillStyle='#ddd';X.beginPath();X.arc(0,0,r*.03,0,TAU);X.fill();X.strokeStyle=CHa(.5);X.lineWidth=3;X.beginPath();X.arc(0,0,r,0,TAU);X.stroke();X.restore()}
function stamp(x,y,rot,s,txt){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.globalAlpha*=.9;X.strokeStyle=REDS;X.lineWidth=9;X.strokeRect(-215,-60,430,120);X.lineWidth=3;X.strokeRect(-200,-46,400,92);X.fillStyle=REDS;X.font='92px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(txt,0,5);X.restore()}
function neonRec(t,ts,u){X.fillStyle='rgba(0,0,0,.55)';X.fillRect(0,0,W,H);
 const tN=WT(12,1),tB=WT(12,3),tU=WT(12,4),tP=WT(12,5),f=Math.floor((t-tN+.03)*30),on=ts<tN-.03?0:(([1,0,1,1,0,1][f]??1)&&(Math.floor(t*30)%53!==0)?1:0);
 chalk([[330,690],[330,738]],{w:3,sd:540,dbl:false});chalk([[750,690],[750,738]],{w:3,sd:541,dbl:false});
 if(on){X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(540,820,40,540,820,620);g.addColorStop(0,'rgba(255,50,40,.36)');g.addColorStop(1,'rgba(255,50,40,0)');X.fillStyle=g;X.fillRect(0,200,W,1240);X.restore()}
 X.save();X.font='160px Anton';X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=8;X.strokeStyle=on?'#ffe3de':'rgba(120,70,66,.75)';if(on){X.shadowColor='rgba(255,36,30,1)';X.shadowBlur=40*SC}X.strokeText('NEONLYS',540,830);if(on){X.shadowBlur=14*SC;X.strokeText('NEONLYS',540,830)}X.restore();
 const ks=eo(lin(ts,LT(12)+.05,LT(12)+.4)),sx=lerp(-420,420,ks),kv=eo(lin(ts,tB-.05,tB+.4)),vx=sx+kv*300,spin=ts*(ts>=tP?10:2.5);
 if(kv>0)vinyl(vx,1360,250,spin);
 X.save();X.translate(sx,1360);X.rotate(-.05);X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=30*SC;X.shadowOffsetY=14*SC;X.fillStyle='#f1ede6';X.fillRect(-270,-270,540,540);X.shadowColor='transparent';X.drawImage(COV,-262,-262,524,524);X.restore();
 if(ts>=tU-.02)stamp(sx-10,1240,-.22,lerp(1.7,1,eo(lin(ts,tU-.02,tU+.08))),'UOPFØRT')}

function street(t,ts,u){const VP=[540,1020],F=560,camH=1.7,cz=ts*3.6;X.fillStyle='rgba(0,0,0,.42)';X.fillRect(0,0,W,H);
 X.save();X.globalCompositeOperation='lighter';let g=X.createRadialGradient(540,800,70,540,800,380);g.addColorStop(0,'rgba(240,236,226,.22)');g.addColorStop(1,'rgba(240,236,226,0)');X.fillStyle=g;X.fillRect(150,420,780,760);X.restore();
 chalk(circP(540,800,92,40),{cl:true,fill:CHa(.88),w:5,sd:600});
 const pr=(x,y,z)=>[VP[0]+x/z*F,VP[1]+(camH-y)/z*F];const j0=Math.floor(cz/7);
 for(let jj=j0+11;jj>=j0;jj--){const z0=jj*7-cz+1.2,z1=z0+6.3;if(z1<.95)continue;const za=Math.max(z0,.95);
  for(const sx of[-1,1]){const h=8.5+((jj*7+(sx>0?3:0))%4)*2.6,A=pr(sx*8,0,za),B=pr(sx*8,h,za),C=pr(sx*8,h,z1),D=pr(sx*8,0,z1);chalk([A,B,C,D],{cl:true,fill:'rgba(13,13,13,.95)',w:3.5,sd:(jj*7+sx)&1023,st:60});
   for(let wy=2.4;wy+1.7<h;wy+=2.8)[[0,1],[1,3.7]].forEach(([wi,dz])=>{const wz=z0+dz;if(wz<1)return;const lit=hash2(jj*13+(sx>0?5:0)+wi*101,Math.round(wy*10))<.42,Q=[pr(sx*8,wy,wz),pr(sx*8,wy+1.6,wz),pr(sx*8,wy+1.6,wz+1.6),pr(sx*8,wy,wz+1.6)];poly(Q,true);if(lit){X.fillStyle='rgba(236,230,212,.5)';X.fill()}else{X.strokeStyle=CHa(.3);X.lineWidth=2;X.stroke()}})}}
 for(const sx of[-1,1]){chalk([pr(sx*4.6,0,1.05),pr(sx*4.6,0,70)],{w:5,sd:610+sx,st:60});chalk([pr(sx*6,0,1.05),pr(sx*6,0,70)],{w:3,a:.6,sd:612+sx,st:60})}
 for(let k=0;k<14;k++){const z0=k*4-(cz%4)+1.2;if(z0<1)continue;chalk([pr(0,0,z0),pr(0,0,z0+2)],{w:4,a:.8,sd:620+k,dbl:false})}
 for(let m=0;m<6;m++){const zl=m*14-(cz%14)+3;if(zl<1.5)continue;for(const sx of[-1,1]){const a=pr(sx*5.6,0,zl),b=pr(sx*5.6,5,zl),hd=pr(sx*4.8,5,zl);chalk([a,b,hd],{w:Math.max(2,9/zl*3),sd:630+m*2+(sx>0?1:0),dbl:false});
  X.save();X.globalCompositeOperation='lighter';const rr=420/zl;g=X.createRadialGradient(hd[0],hd[1],0,hd[0],hd[1],rr);g.addColorStop(0,'rgba(240,236,226,.5)');g.addColorStop(1,'rgba(240,236,226,0)');X.fillStyle=g;X.fillRect(hd[0]-rr,hd[1]-rr,rr*2,rr*2);X.restore()}}
 const wp=ts*7;fig(540,1700+Math.abs(Math.sin(wp))*-8,.95,{hood:true,lL:.1+.1*Math.sin(wp),lR:.1-.1*Math.sin(wp),aL:[.18+.1*Math.sin(wp),.1],aR:[.18-.1*Math.sin(wp),.1]});
 const WH=[[WT(13,3),220,1060,'psst…',-1],[WT(13,7),860,1000,'har du hørt?',1],[WT(13,9),250,1300,'på gaden…',-1]];
 WH.forEach(([tw,x,y,s,sd],i)=>{if(ts<tw-.05)return;const k=bk(lin(ts,tw-.05,tw+.1));for(let j=0;j<3;j++){const q=((ts-tw)*1.5+j/3)%1;chalk(ellP(x-sd*40,y,40+q*90,40+q*90,10,sd>0?PI*.75:-PI*.25,sd>0?PI*1.25:PI*.25),{w:4,a:1-q,sd:650+i*3+j,dbl:false})}ctext(s,x+sd*10,y-90,'italic 700 54px Play7',{s:k})})}

const FACES=[[230,1060],[540,1010],[850,1060],[385,1390],[695,1390]];
function face(x,y,r,m,i){chalk(circP(x,y,r,40),{cl:true,fill:'rgba(22,22,22,.97)',w:6,sd:700+i});
 const br=m<0?.35:-.12;for(const d of[-1,1]){X.fillStyle=CHP;X.beginPath();X.ellipse(x+d*40*r/130,y-18*r/130,10*r/130,13*r/130,0,0,TAU);X.fill();chalk([[x+d*62*r/130,y-(58+d*0)*r/130-(br*d*-1)*0],[x+d*18*r/130,y-(46-br*40)*r/130]],{w:5,sd:710+i*2+(d>0?1:0),dbl:false})}
 const P=[];for(let j=0;j<=12;j++){const q=j/12;P.push([x+(-55+110*q)*r/130,y+(50+m*30*(1-(2*q-1)**2)-m*8)*r/130])}chalk(P,{w:6,sd:720+i})}
function faces(t,ts,u){const t0=LT(14),tNo=WT(14,3),tG=[WT(14,10),WT(14,11),WT(14,12),WT(14,12)+.12,WT(14,12)+.24],tBack=LE(14)+.3;
 FACES.forEach(([x,y],i)=>{const k=bk(lin(ts,t0-.06+i*.07,t0+.16+i*.07));if(k<=0)return;let m=-1;if(ts>=tG[i])m=lerp(-1,1,eo(lin(ts,tG[i],tG[i]+.12)));const tb=tBack+i*.07;if(ts>=tb)m=lerp(1,-1,eo(lin(ts,tb,tb+.1)));
  const no=ts>tNo&&ts<tNo+.55?Math.sin((ts-tNo)*34+i)*16:0;face(x+no,y,130*k,m,i)});
 const cur=tG.findIndex((g,i)=>ts>=g-.12&&ts<g+.12);if(cur>=0&&ts<tBack){const[x,y]=FACES[cur];X.save();X.translate(x+70,y+90);X.rotate(.6);X.fillStyle=PAPER;X.fillRect(-6,-50,12,50);sil(c=>{X.fillStyle=c;X.beginPath();X.ellipse(10,-66,38,30,.4,0,TAU);X.fill();X.fillRect(20,-74,110,60)},.7);X.restore()}
 if(ts>=tBack+.4){const k=bk(lin(ts,tBack+.4,tBack+.55));ctext('?',540,1660,'200px Anton',{s:k,col:REDS})}}

const MAGS=[{x:300,y:1080,rot:-.22,col:[250,214,0],title:'SLADDER',head:'AFSLØRET!',fx:-600,fy:900},{x:790,y:1010,rot:.18,col:[232,24,126],title:'SKANDALE',head:'HAN ER FÆRDIG',fx:1700,fy:700},{x:410,y:1440,rot:.12,col:[24,178,230],title:'KULØR',head:'CHOK!',fx:-600,fy:1900},{x:730,y:1480,rot:-.12,col:[200,36,42],title:'AVS!',head:'SANDHEDEN?',fx:1700,fy:2000},{x:560,y:1240,rot:-.04,col:[255,140,0],title:'RYGTER',head:'ALLE TALER OM DET',fx:540,fy:2500}];
function mag(m,x,y,rot,s,ck,big){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);const w=big?560:360,h=big?740:480,grey=[205,203,197],c=m.col.map((v,i)=>lerp(grey[i],v,ck));
 X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=26*SC;X.shadowOffsetY=12*SC;X.fillStyle=rgba(c);X.fillRect(-w/2,-h/2,w,h);X.shadowColor='transparent';
 X.fillStyle=big?rgba([lerp(40,RED[0],ck),lerp(40,RED[1],ck),lerp(40,RED[2],ck)]):'rgba(16,16,16,.92)';X.fillRect(-w/2,-h/2,w,h*.17);X.fillStyle='#fff';X.font=`${h*.13}px Anton`;X.textAlign='center';X.textBaseline='middle';X.fillText(m.title,0,-h/2+h*.09);
 X.fillStyle='rgba(250,248,240,.92)';X.fillRect(-w*.42,-h*.29,w*.84,h*.46);
 X.save();X.beginPath();X.rect(-w*.42,-h*.29,w*.84,h*.46);X.clip();
 if(big){const g=X.createRadialGradient(0,-h*.06,10,0,-h*.06,w*.45);g.addColorStop(0,'#fffdf4');g.addColorStop(1,'#bdb8ad');X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);fig(0,h*.17,.42,{rim:false,aL:[1.57,0],aR:[1.57,0]});for(let i=0;i<4;i++)flashB(-w*.32+i*w*.21,-h*.22,.5,.8*((Math.floor(TS*15)+i)%3===0?1:.3))}
 else{X.fillStyle='#2a2a2a';X.beginPath();X.arc(0,-h*.02,h*.09,0,TAU);X.fill();X.beginPath();X.ellipse(0,h*.17,h*.2,h*.12,0,PI,TAU);X.fill();X.fillStyle=REDS;X.font=`${h*.2}px Anton`;X.fillText('?',w*.28,-h*.12)}
 X.restore();
 X.fillStyle=big?'#111':'rgba(16,16,16,.92)';X.fillRect(-w/2,h*.2,w,h*.16);X.fillStyle=big?'#ffd400':'#fff';X.font=`${h*(big?.105:.085)}px Anton`;X.fillText(m.head,0,h*.28,w*.94);
 X.fillStyle='rgba(16,16,16,.55)';for(let i=0;i<3;i++)X.fillRect(-w*.42,h*.39+i*h*.035,w*(.84-i*.15),h*.018);X.restore()}
function tabloids(t,ts,u){X.fillStyle='rgba(0,0,0,.35)';X.fillRect(0,0,W,H);const t0=LT(15),tK=WT(15,2),ck=eo(lin(ts,tK-.05,tK+.25));
 if(ck>0){X.save();X.globalCompositeOperation='overlay';X.globalAlpha=.35*ck;const g=X.createLinearGradient(0,700,W,1800);g.addColorStop(0,'#ffd400');g.addColorStop(.5,'#e8187e');g.addColorStop(1,'#18b2e6');X.fillStyle=g;X.fillRect(0,0,W,H);X.restore()}
 MAGS.forEach((m,i)=>{const ta=t0-.04+i*.2,k=eo(lin(ts,ta,ta+.22));if(k<=0)return;const q=ts-ta-.22,sq=q>0&&q<.3?1+.05*Math.sin(q*40)*Math.exp(-q*10):1;mag(m,lerp(m.fx,m.x,k),lerp(m.fy,m.y,k),m.rot*(2-k)+(ts>=tK?.02*Math.sin(ts*9+i):0),sq,ck,false)})}
const SOH={col:[244,240,230],title:'SE OG HØR',head:'KORSFÆSTET!'};
const FLS=(()=>{const r=R(808),a=[];for(let i=0;i<22;i++)a.push({x:80+r()*920,y:620+r()*620,s:.6+r()*.7,o:r()});return a})();
function seoghoer(t,ts,u){X.fillStyle='rgba(0,0,0,.45)';X.fillRect(0,0,W,H);const t0=LT(16),k=lin(ts,t0-.06,t0+.14),s=lerp(1.5,1,eo(k));
 mag(SOH,540,935,-.035,s*.86,1,true);
 const ft=[t0,t0+.25,WT(16,2),WT(16,3),WT(16,4),WT(16,4)+.3,LE(16)+.2,LE(16)+.45];ft.forEach((f,i)=>{const q=(ts-f)*30;if(q>=0&&q<4){const F=FLS[i];flashB(F.x,F.y,F.s*1.4,[1,.7,.4,.15][Math.floor(q)])}})}
function mic(x,y,tx,ty,s){const an=Math.atan2(ty-y,tx-x)+PI/2;X.save();X.translate(x,y);X.rotate(an);X.scale(s,s);
 sil(c=>{X.fillStyle=c;X.strokeStyle=c;X.beginPath();X.ellipse(0,0,46,58,0,0,TAU);X.fill();X.fillRect(-22,48,44,30);X.lineWidth=26;X.lineCap='round';X.beginPath();X.moveTo(0,78);X.lineTo(0,420);X.stroke()},.75);
 X.save();X.beginPath();X.ellipse(0,0,44,56,0,0,TAU);X.clip();X.strokeStyle=CHa(.4);X.lineWidth=2;for(let i=-60;i<=60;i+=12){X.beginPath();X.moveTo(i,-60);X.lineTo(i+30,60);X.moveTo(i+30,-60);X.lineTo(i,60);X.stroke()}X.restore();
 X.fillStyle=REDS;X.fillRect(-24,90,48,40);X.restore()}
function media(t,ts,u){X.fillStyle='rgba(0,0,0,.4)';X.fillRect(0,0,W,H);const t0=LT(17),cx=540,cy=826;
 const P=[];const rot=ts*(ts>=WT(17,4)?5:2);for(let i=0;i<=220;i++){const th=i/220*9*PI,rr=th/(9*PI)*700;P.push([cx+Math.cos(th+rot)*rr,cy+Math.sin(th+rot)*rr])}chalk(P,{w:6,a:.38,sd:800,st:24});
 const MI=[[-120,1150,WT(17,1)],[1200,1120,WT(17,2)],[-80,560,WT(17,0)+.4],[1160,520,WT(17,0)+.7],[540,1700,WT(17,3)]];
 MI.forEach(([x,y,ta],i)=>{const k=eo(lin(ts,ta-.08,ta+.14));if(k<=0)return;const ex=lerp(x,lerp(x,cx,.42),k),ey=lerp(y,lerp(y,cy,.42),k);mic(ex,ey,cx,cy,1)});
 const kp=eo(lin(ts,t0-.06,t0+.2)),wob=ts>=WT(17,4)?Math.sin(ts*40)*.05*Math.exp(-(ts-WT(17,4))*3):0;
 X.save();X.translate(cx,cy+(1-kp)*900);X.rotate(-.03+wob);X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=34*SC;X.shadowOffsetY=16*SC;X.fillStyle='#f1ede6';X.fillRect(-238,-238,476,476);X.shadowColor='transparent';X.drawImage(COV,-231,-231,462,462);X.restore();
 const ft=[t0+.1,t0+.35,t0+.6,t0+.8,WT(17,1),WT(17,2),WT(17,3),WT(17,4),WT(17,4)+.2,WT(17,4)+.45,TITLE,TITLE+.4,TITLE+.9,TITLE+1.3];ft.forEach((f,i)=>{const q=(ts-f)*30;if(q>=0&&q<4){const F=FLS[(i+8)%FLS.length];flashB(F.x,F.y,F.s*1.4,[1,.7,.4,.15][Math.floor(q)])}})}

const SCN=[jungle,doubt,wolves,sinking,board,puppet,rats,father,dane,gauge,atlas,armour,neonRec,street,faces,tabloids,seoghoer,media];
const SS=LY.map((L,i)=>i===0?DROP:L.t0-.06);
function sceneIdx(t){if(t<DROP||!SS.length)return -1;let i=0;while(i<SS.length-1&&t>=SS[i+1])i++;return i}

// ================= tekst =================
const TAGS=['i w w w K i w i R w','w w i w i w i w i K','i i w i w w i w i w i R i w','i w w w i w i i w K i K R','i w w w i i R i K','i K w i i R i w w i R','i w w w K i w w i i R','i w i w i R i i w w i i K','i i R w i w w w w K','i i i w w i w i K R','w i K w i w w i R','w i i R i K i K','i R i w w K','w w i w i i w w i K','i i w w w i i w i w w i R','R i K w','R i K K K','K w w i R'];
let LINES=[];
const KP=it=>it.key?it.s*.16:0;
function layout(){X=M;LINES=LY.map((L,li)=>{const tg=(TAGS[li]||'').split(' '),base=L.w.length<=6?118:92;let rows=null;
 const mkItems=bs=>L.w.map((w,wi)=>{const tag=tg[wi]||'w',it=tag==='i',key=tag==='R'||tag==='K';const s=it?bs*.92:key?bs*1.12:bs;let txt=w[0].replace(/[,]/g,'');txt=it?txt.toLowerCase():txt.toUpperCase();
  const font=it?`italic 700 ${s}px Play7`:`${s}px Anton`;X.font=font;return{txt,tag,s,font,wd:X.measureText(txt).width,t0:w[1],t1:w[2],it,key,li,wi}});
 for(const bs of[base,base*.9,base*.8,base*.72,base*.64]){const items=mkItems(bs),gap=bs*.26;rows=[[]];let w=0;for(const it of items){const ww=it.wd+2*KP(it);if(w+ww>940&&rows[rows.length-1].length){rows.push([]);w=0}rows[rows.length-1].push(it);w+=ww+gap}if(rows.length<=2||bs<base*.66){rows.forEach(r=>{r.gap=gap});break}}
 return{li,t0:L.w[0][1],t1:L.t1,rows}});
 LINES.forEach((L,i)=>{const nx=LINES[i+1];L.ex=nx?Math.min(nx.t0-(nx.t0-L.t1>.6?.3:.02),L.t1+1.3):99})}
function tape(x,y,w,h,col,sd,k){const r=R(sd*97+5);w*=k;if(w<2)return;X.save();X.translate(x,y+h/2);X.rotate((r()-.5)*.04);X.beginPath();const n=7;X.moveTo(0,-h/2);X.lineTo(w,-h/2+(r()-.5)*3);
 for(let i=1;i<=n;i++)X.lineTo(w+(i%2?1:-1)*(3+r()*5),-h/2+h*i/n);X.lineTo(0,h/2+(r()-.5)*3);for(let i=n-1;i>=1;i--)X.lineTo((i%2?-1:1)*(3+r()*5),-h/2+h*i/n);X.closePath();X.fillStyle=col;X.fill();
 X.shadowColor='transparent';X.globalAlpha*=.1;X.fillStyle='#000';X.fillRect(0,-h/2,w,h*.14);X.fillRect(0,h/2-h*.1,w,h*.1);X.restore()}
function drawWord(it,x,y,age,ex){const f=Math.floor(age*30+1e-4),sc=it.key?([1.32,1.15,1.05][f]??1):1+.08*(1-eo(cl(age/.14))),a=it.key?1:cl(age/.1);
 X.save();X.globalAlpha=a*(1-ex);X.translate(x+it.wd/2,y-it.s*.34);X.scale(sc,sc);X.translate(-x-it.wd/2,-y+it.s*.34+(it.key?0:10*(1-eo(cl(age/.14)))));
 if(ex>0)X.filter=`blur(${(ex*5*SC).toFixed(1)}px)`;X.font=it.font;X.textBaseline='alphabetic';X.textAlign='left';
 let fill=it.it?'#cdc8bd':'#f3f0e9';
 if(it.key){const pd=it.s*.16,R_=it.tag==='R';X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=12*SC;X.shadowOffsetY=6*SC;tape(x-pd,y-it.s*.86,it.wd+pd*2,it.s*.98,R_?REDS:PAPER,it.li*13+it.wi,Math.min(1,(f+1)/3));X.shadowColor='transparent';fill=R_?'#fbf7f0':'#121212'}
 else{X.shadowColor='rgba(0,0,0,.75)';X.shadowBlur=18*SC;X.shadowOffsetY=6*SC}
 if(it.key&&f<2&&ex===0){X.save();X.globalAlpha=.22;X.fillStyle=fill;for(let k=1;k<=4;k++)X.fillText(it.txt,x,y+k*14*(2-f)/2);X.restore()}
 X.fillStyle=fill;X.fillText(it.txt,x,y);X.restore()}
function drawLines(t){for(const L of LINES){if(t<L.t0-.06||t>=L.ex+.22)continue;const ex=t>=L.ex?eo(lin(t,L.ex,L.ex+.22)):0;let y=300-ex*70;
 L.rows.forEach((row,ri)=>{const rs=Math.max(...row.map(i=>i.s));y+=ri===0?rs*.78:rs*1.08;const tw=row.reduce((a,i)=>a+i.wd+2*KP(i),0)+row.gap*(row.length-1);let x=(W-tw)/2;
  for(const it of row){x+=KP(it);if(t>=it.t0-.04)drawWord(it,x,y,t-it.t0+.04,ex);x+=it.wd+KP(it)+row.gap}})}}
function introTitle(t){if(t>4.45)return;const out=lin(t,4.08,4.42);X.save();X.globalAlpha=1-out;X.translate(0,-out*60);if(out>0)X.filter=`blur(${(out*6*SC).toFixed(1)}px)`;
 const a1=cl((t-BT(0)+.05)/.2);X.font='50px Anton';X.textAlign='center';X.textBaseline='alphabetic';X.fillStyle=`rgba(243,240,233,${a1*.9})`;X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=14*SC;X.fillText('U K E N D T   K U N S T N E R',540,320);
 const word='BEGYNDELSEN',t1=BT(1),dt=(BT(5)-t1)/word.length;X.font='150px Anton';const tw=X.measureText(word).width;let x=540-tw/2;
 for(let i=0;i<word.length;i++){const ch=word[i],cw=X.measureText(ch).width,age=t-(t1+i*dt);if(age>=0){const sc=[1.45,1.16,1.04][Math.floor(age*30+1e-4)]??1;X.save();X.translate(x+cw/2,480);X.scale(sc,sc);X.textAlign='center';X.fillStyle='#f3f0e9';X.fillText(ch,0,0);X.restore()}x+=cw}
 if(t>=BT(5)){const k=eo(lin(t,BT(5),BT(5)+.15));X.shadowColor='transparent';X.fillStyle=REDS;X.fillRect(540-tw/2,505,tw*k,16)}X.restore()}
function icon(kind,x,y,age){const f=Math.floor(age*30+1e-4),sc=[1.45,1.18,1.05][f]??1;X.save();X.translate(x,y);X.scale(sc,sc);
 X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=14*SC;X.shadowOffsetY=6*SC;X.fillStyle=kind==='hjerte'?REDS:PAPER;X.beginPath();X.arc(0,0,52,0,TAU);X.fill();X.shadowColor='transparent';
 const ic=kind==='hjerte'?'#fbf7f0':'#121212';X.fillStyle=ic;X.strokeStyle=ic;X.lineWidth=7;X.lineCap='round';X.lineJoin='round';X.beginPath();
 if(kind==='hjerte'){X.moveTo(0,22);X.bezierCurveTo(-36,-2,-27,-30,-12,-27);X.bezierCurveTo(-5,-25,0,-18,0,-12);X.bezierCurveTo(0,-18,5,-25,12,-27);X.bezierCurveTo(27,-30,36,-2,0,22);X.fill()}
 else if(kind==='plus'){X.moveTo(-18,0);X.lineTo(18,0);X.moveTo(0,-18);X.lineTo(0,18);X.stroke()}
 else{X.moveTo(-26,-18);X.lineTo(26,-18);X.quadraticCurveTo(30,-18,30,-14);X.lineTo(30,8);X.quadraticCurveTo(30,12,26,12);X.lineTo(-4,12);X.lineTo(-16,24);X.lineTo(-15,12);X.lineTo(-26,12);X.quadraticCurveTo(-30,12,-30,8);X.lineTo(-30,-14);X.quadraticCurveTo(-30,-18,-26,-18);X.stroke();
  X.beginPath();[-12,0,12].forEach(d=>{X.moveTo(d+3,-3);X.arc(d,-3,3,0,TAU)});X.fill()}X.restore()}
const OUT=[['hjerte','LIKE','hvis den ramte',HV[0]],['plus','FØLG','for mere',HV[1]],['boble','SKRIV','hvad du synes',HV[2]]];
function outro(t){if(t<HV[0]-.05)return;const k=lin(t,HV[0]-.05,HV[0]+.3),g=X.createLinearGradient(0,1230,0,H);g.addColorStop(0,'rgba(8,8,8,0)');g.addColorStop(.3,`rgba(8,8,8,${.62*k})`);g.addColorStop(1,`rgba(8,8,8,${.82*k})`);X.fillStyle=g;X.fillRect(0,1230,W,H-1230);
 OUT.forEach(([kd,a,b,t0],i)=>{if(t<t0-.03)return;const y=1330+i*126,age=t-t0+.03;icon(kd,160,y,age);const sc=[1.3,1.12,1.04][Math.floor(age*30)]??1;X.save();X.translate(240,y);X.scale(sc,sc);X.textBaseline='middle';X.textAlign='left';
  X.font='96px Anton';X.fillStyle='#f3f0e9';X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=16*SC;X.shadowOffsetY=5*SC;X.fillText(a,0,6);const w=X.measureText(a).width;X.font='italic 700 52px Play7';X.fillStyle='#cdc8bd';X.fillText(b,w+24,8);X.restore()});
 if(t>=HV[3]-.03){const age=t-HV[3]+.03;X.save();X.globalAlpha=cl(age/.12);X.font='italic 700 50px Play7';X.textAlign='center';X.fillStyle='#f0a39f';X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=14*SC;X.fillText('og ønsk det næste nummer',540,1712+12*(1-eo(cl(age/.2))));X.restore()}}
function title(t){if(t<TITLE-.03)return;const age=t-TITLE+.03,f=Math.floor(age*30),sc=[1.35,1.14,1.04][f]??1;X.save();X.translate(540,1205);X.scale(sc,sc);X.textAlign='center';X.textBaseline='alphabetic';
 X.font='128px Anton';const tw=X.measureText('BEGYNDELSEN').width;X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=18*SC;X.shadowOffsetY=8*SC;tape(-tw/2-26,-112,tw+52,128,PAPER,77,Math.min(1,(f+1)/3));X.shadowColor='transparent';X.fillStyle='#121212';X.fillText('BEGYNDELSEN',0,0);
 X.font='52px Anton';X.fillStyle='#f3f0e9';X.shadowColor='rgba(0,0,0,.75)';X.shadowBlur=16*SC;X.shadowOffsetY=5*SC;X.fillText('U K E N D T   K U N S T N E R',0,-136);X.restore()}

// ================= rystelser, bob, blitz =================
const SHK=[[DROP,16],[WT(0,8),12],[WT(1,9)+.56,9],[WT(2,11),14],[WT(3,9),6],[WT(3,11),6],[WT(4,8),7],[WT(5,10),10],[WT(6,10),10],[WT(7,12),6],[WT(8,9),9],[WT(9,9),10],[WT(10,8)+.15,15],[WT(11,3),6],[WT(11,5),6],[WT(11,7),6],[WT(12,1),8],[WT(12,4),9],[WT(13,9),6],[WT(14,12),6],[WT(15,2),11],[LT(16),10],[WT(17,4),9],[TITLE,10]].filter(s=>s[0]<90);
const KEYT=SHK.map(s=>s[0]);
const FL=[[DROP,.95,.35],[WT(0,8),.3,.15],[WT(2,11),.3,.15],[WT(10,8)+.15,.3,.2],[WT(15,2),.35,.25],[TITLE,.35,.2]].filter(s=>s[0]<90);

// ================= renderAt =================
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);TN=t;const ts=Math.floor(t*15+1e-4)/15;TS=ts;
 X=WLX;WLX.setTransform(SC,0,0,SC,0,0);WLX.globalAlpha=1;WLX.globalCompositeOperation='source-over';WLX.filter='none';WLX.shadowColor='transparent';WLX.setLineDash([]);
 const si=sceneIdx(t);
 if(si<0)darkroom(t,ts);else{X.drawImage(BG,0,0,W,H);SCN[si](t,ts,t-SS[si])}
 X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#0b0b0b';M.fillRect(0,0,W*SC,H*SC);
 const b=FIN.bob(t,BEAT/2,KEYT,.6),sh=FIN.shake(t,SHK),wv=FIN.weave(t,.8);let z=1.03*b.s;
 if(si>=0){const a=t-SS[si];z*=(1+.024*Math.min(a,3.6))*([1.07,1.035,1.012][Math.floor(a*30+1e-4)]??1)}
 M.setTransform(SC,0,0,SC,0,0);M.translate(540+b.dx+sh.dx+wv.dx,960+b.dy+sh.dy+wv.dy);M.rotate(b.rot+sh.rot);M.scale(z,z);M.translate(-540,-960);M.drawImage(WLC,0,0,W,H);
 if(si>0){const a=t-SS[si];if(a<.067){M.fillStyle=`rgba(240,236,226,${a<.034?.2:.08})`;M.fillRect(-60,-60,W+120,H+120)}}
 for(const[ft,a,d]of FL){const u=lin(t,ft,ft+d);if(t>=ft&&u<1){M.fillStyle=`rgba(255,250,240,${a*(1-eo(u))})`;M.fillRect(-60,-60,W+120,H+120)}}
 M.setTransform(SC,0,0,SC,0,0);{const g=M.createLinearGradient(0,0,0,760),a=.62;g.addColorStop(0,`rgba(6,6,6,${a})`);g.addColorStop(.6,`rgba(6,6,6,${a*.45})`);g.addColorStop(1,'rgba(6,6,6,0)');M.fillStyle=g;M.fillRect(0,0,W,760)}
 M.translate(b.dx*.6+sh.dx*.4,b.dy*.6+sh.dy*.4);drawLines(t);introTitle(t);
 M.setTransform(SC,0,0,SC,0,0);outro(t);title(t);
 M.setTransform(1,0,0,1,0,0);FIN.film(M,t,W*SC,H*SC,{dark:true,flicker:.03,scratch:.4});
 FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.06,.3,SC);FIN.dust(M,t,W*SC,H*SC,true,.7);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

function makeBG(){const c=mk(W*SC,H*SC),x=c.getContext('2d');x.drawImage(FIN.paper(W*SC,H*SC,{col:'#4b4a46',dark:true,seed:5,mott:1.7,fib:500,specks:240}),0,0);x.setTransform(SC,0,0,SC,0,0);
 let g=x.createRadialGradient(540,880,60,540,920,1180);g.addColorStop(0,'rgba(160,158,152,.42)');g.addColorStop(.5,'rgba(90,89,85,.1)');g.addColorStop(1,'rgba(6,6,6,.72)');x.fillStyle=g;x.fillRect(0,0,W,H);
 const r=R(17);x.globalCompositeOperation='soft-light';for(let i=0;i<44;i++){const cx=r()*W,cy=r()*H,rr=120+r()*360,gg=x.createRadialGradient(cx,cy,0,cx,cy,rr),l=r()<.5;gg.addColorStop(0,l?'rgba(255,255,255,.24)':'rgba(0,0,0,.3)');gg.addColorStop(1,'rgba(128,128,128,0)');x.fillStyle=gg;x.fillRect(cx-rr,cy-rr,rr*2,rr*2)}
 x.globalCompositeOperation='source-over';
 // gamle, halvt udviskede kridtspor på væggen
 x.strokeStyle='rgba(238,235,227,.05)';x.lineCap='round';for(let i=0;i<26;i++){x.lineWidth=20+r()*60;x.beginPath();const sx=r()*W,sy=r()*H;x.moveTo(sx,sy);x.bezierCurveTo(sx+(r()-.5)*600,sy+(r()-.5)*300,sx+(r()-.5)*600,sy+(r()-.5)*300,sx+(r()-.5)*700,sy+(r()-.5)*200);x.stroke()}
 BG=c}

const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{}],['Play','fonts/playfair-display-latin-400-italic.woff2',{style:'italic'}],['Play7','fonts/playfair-display-latin-700-italic.woff2',{style:'italic'}]];
const fontsP=Promise.all(FONTS.map(([fam,src,desc])=>{const f=new FontFace(fam,`url(${BASE}${src})`,desc);document.fonts.add(f);return f.load().catch(()=>null)}));
const img=src=>new Promise((res,rej)=>{const im=new Image();im.onload=()=>res(im);im.onerror=()=>rej(new Error('kan ikke hente '+src));im.src=BASE+src});
const ready=Promise.all([fontsP,img(CFG.cover)]).then(([,cv])=>{COV=cv;WLC=mk(W*SC,H*SC);WLX=WLC.getContext('2d');CHC=mkChalk();CHP=WLX.createPattern(CHC,'repeat');makeBG();
 VIG=FIN.vig(W*SC,H*SC,{stops:[[0,1],[.4,1],[.66,.88],[.86,.7],[1,.56]]});layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.BegyndelsenScene=BegyndelsenScene})();
