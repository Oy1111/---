// FORRUDE-SCENE: S1 "Bin Laden" som FORRUDEN (56,93 s = 28 takter ved 118 BPM). Én scene-fil til forruden.html (render.mjs)
// og Remotion (remotion/src/S1BinLadenForruden.tsx). Kræver fin.js (FIN) og binladen-tekst.js (BL_LY).
//   const sc=ForrudeScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Idé: hele udsnittet ses fra førersædet om natten gennem forruden. Ruden dugger til og fryser, viskerne fejer, og ting skrives
// med fingeren i duggen. Hver linje er noget i eller uden for bilen, gerne med dobbelt betydning: "frozen" = frost på ruden,
// "fik et opkald" = telefonen i holderen ringer, "strapped" = SELEN klikker, "nina" skrives i duggen, "vælter dem begge" = viskeren
// fejer to p-bøder af, "luk kæften" = læg på, "retten" = blåt vejskilt RETTEN, "last man standing" = alle lygter slukker og månen
// kommer frem, "13" i duggen, "V12" = omdrejningstæller i rødt + fartstriber, "tar' den" = vi overhaler, "en halv mil'" = GPS'en,
// "udeby's" = byskiltet med rød streg (slut på byzone), "avis" der klasker på ruden, "beviser" = kørekort-kort med stempel INTET.
// Ingen våben, ingen terror-billeder, ingen rigtige personer: navne står kun som tekst. Politiet kører forbi i modsat retning.
// LOOPER: til sidst dugger ruden til igen, og titlen "S1 / BIN LADEN" skrives med fingeren = frame 0. INGEN SFX. Vandmærke RAPFRADK.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const pop=(t,t0,d=.22)=>t<t0?0:back(lin(t,t0,t0+d));
const RED='#ff2a33',ICE='#8fdcff',GOLD='#ffcf5a',BLUE='#3d8bff',PINK='#ff6fae';

function ForrudeScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: 28 takter = 112 beats = 1708 frames. Video-tid 0 = sang 28,514 (takt-start før "Static frozen").
const W=1080,H=1920,BPM=118.001,BEAT=60/BPM,TOTAL=1708/30;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');
const LY=window.BL_LY||[];const R=FIN.R,mk=FIN.mk;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:999;
const LS=LY.map(l=>l.t0);LS.push(TOTAL);
const HV=[53.62,53.92,54.22,54.52],OUTX=56.12,HOME0=56.12;
let VIG,INT,CITYD,CITYL,FOGTEX,EDGEF;

function rr(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function RR(c,x,y,w,h,r,f){rr(c,x,y,w,h,r);c.fillStyle=f;c.fill()}
function T(c,s,x,y,size,wt=800,col='#fff',al='left',fam='Inter'){c.font=`${wt} ${size}px ${fam}`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(s,x,y);return c.measureText(s).width}
function TW(c,s,size,wt=800,fam='Inter'){c.font=`${wt} ${size}px ${fam}`;return c.measureText(s).width}
function circ(c,x,y,r,f){c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle=f;c.fill()}
function line(c,pts,col,w,cap='round'){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.strokeStyle=col;c.lineWidth=w;c.lineCap=cap;c.lineJoin='round';c.stroke()}
function star4(c,x,y,r,col,a=1){c.save();c.globalAlpha*=a;c.fillStyle=col;c.beginPath();c.moveTo(x,y-r);c.quadraticCurveTo(x,y,x+r*.3,y);c.quadraticCurveTo(x,y,x,y+r);c.quadraticCurveTo(x,y,x-r*.3,y);c.quadraticCurveTo(x,y,x,y-r);c.fill();
 c.beginPath();c.moveTo(x-r*.7,y);c.quadraticCurveTo(x,y,x,y-r*.22);c.quadraticCurveTo(x,y,x+r*.7,y);c.quadraticCurveTo(x,y,x,y+r*.22);c.quadraticCurveTo(x,y,x-r*.7,y);c.fill();c.restore()}
function star5(c,x,y,r,col){c.beginPath();for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,rr2=i%2?r*.45:r;c.lineTo(x+Math.cos(a)*rr2,y+Math.sin(a)*rr2)}c.closePath();c.fillStyle=col;c.fill()}
function heart(c,x,y,s,col){c.save();c.translate(x,y);c.scale(s/40,s/40);c.fillStyle=col;c.beginPath();c.moveTo(0,20);c.bezierCurveTo(-30,0,-28,-26,-8,-24);c.quadraticCurveTo(-2,-23,0,-14);c.quadraticCurveTo(2,-23,8,-24);c.bezierCurveTo(28,-26,30,0,0,20);c.fill();c.restore()}
function dm(c,k,i){c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=14;RR(c,-120,-70,240,70,26,'#fff');c.restore();circ(c,-84,-35,20,['#ff6fae','#bf9bff','#ffb86b'][i%3]);RR(c,-54,-50,120,12,6,'#bbb');RR(c,-54,-30,90,10,5,'#ddd');heart(c,88,-36,30,RED)}
function outroCard(c,i,a){const L=[['LIKE','hvis den ramte',RED],['FØLG','for mere',GOLD],['SKRIV','hvad du synes','#ffffff']][i];
 c.save();c.globalAlpha*=a;c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=24;RR(c,-380,-62,760,124,24,'rgba(14,15,20,.94)');c.restore();c.save();c.globalAlpha*=a;
 c.strokeStyle='rgba(214,170,90,.6)';c.lineWidth=3;rr(c,-380,-62,760,124,24);c.stroke();RR(c,-356,-44,88,88,20,['#3a0f13','#3a3010','#2a2c34'][i]);
 c.save();c.translate(-312,0);if(i===0)heart(c,0,4,44,RED);else if(i===1){c.strokeStyle=GOLD;c.lineWidth=6;c.beginPath();c.arc(0,0,24,0,TAU);c.stroke();line(c,[[-12,0],[12,0]],GOLD,6);line(c,[[0,-12],[0,12]],GOLD,6)}
 else{c.fillStyle='#fff';rr(c,-26,-20,52,34,10);c.fill();c.beginPath();c.moveTo(-10,12);c.lineTo(-18,26);c.lineTo(6,12);c.fill()}c.restore();
 const aw=T(c,L[0],-240,24,70,400,L[2],'left','Anton');T(c,L[1],-240+aw+22,18,34,700,'#e9e9ee');c.restore()}

// ================= scener: én pr. linje =================

const GL={A:[.62,'M0 1L.31 0L.62 1M.13 .64L.49 .64'],B:[.52,'M0 1L0 0L.26 0C.52 0 .52 .46 .26 .46L0 .46M.26 .46C.58 .46 .58 1 .26 1L0 1'],
C:[.56,'M.55 .16C.45 -.04 0 -.06 0 .5C0 1.06 .45 1.04 .56 .84'],D:[.56,'M0 0L0 1L.2 1C.62 1 .62 0 .2 0L0 0'],E:[.48,'M.48 0L0 0L0 1L.48 1M0 .48L.4 .48'],
F:[.46,'M.46 0L0 0L0 1M0 .48L.38 .48'],G:[.58,'M.56 .16C.45 -.04 0 -.06 0 .5C0 1.06 .58 1.06 .58 .56L.32 .56'],H:[.56,'M0 0L0 1M.56 0L.56 1M0 .48L.56 .48'],
I:[.02,'M0 0L0 1'],J:[.42,'M.42 0L.42 .7C.42 1.06 0 1.06 -.02 .74'],K:[.54,'M0 0L0 1M.52 0L0 .58M.15 .42L.54 1'],L:[.46,'M0 0L0 1L.46 1'],
M:[.7,'M0 1L0 0L.35 .62L.7 0L.7 1'],N:[.56,'M0 1L0 0L.56 1L.56 0'],O:[.62,'M.31 0C-.1 0 -.1 1 .31 1C.72 1 .72 0 .31 0'],P:[.5,'M0 1L0 0L.26 0C.56 0 .56 .52 .26 .52L0 .52'],
Q:[.64,'M.31 0C-.1 0 -.1 1 .31 1C.72 1 .72 0 .31 0M.38 .72L.64 1.04'],R:[.54,'M0 1L0 0L.26 0C.56 0 .56 .52 .26 .52L0 .52M.22 .52L.54 1'],
S:[.52,'M.5 .14C.4 -.04 .02 -.04 .02 .24C.02 .5 .52 .44 .52 .74C.52 1.04 .08 1.06 0 .84'],T:[.6,'M0 0L.6 0M.3 0L.3 1'],U:[.56,'M0 0L0 .7C0 1.06 .56 1.06 .56 .7L.56 0'],
V:[.6,'M0 0L.3 1L.6 0'],W:[.84,'M0 0L.21 1L.42 .32L.63 1L.84 0'],X:[.56,'M0 0L.56 1M.56 0L0 1'],Y:[.6,'M0 0L.3 .52L.6 0M.3 .52L.3 1'],Z:[.54,'M0 0L.54 0L0 1L.56 1'],
'Æ':[.86,'M0 1L.34 0L.86 0M.2 .6L.48 .6M.46 0L.46 1L.86 1M.46 .48L.8 .48'],'Ø':[.62,'M.31 0C-.1 0 -.1 1 .31 1C.72 1 .72 0 .31 0M.66 -.06L-.04 1.06'],
'Å':[.62,'M0 1L.31 0L.62 1M.13 .64L.49 .64M.31 -.1C.2 -.1 .2 -.3 .31 -.3C.42 -.3 .42 -.1 .31 -.1'],
0:[.54,'M.27 0C-.08 0 -.08 1 .27 1C.62 1 .62 0 .27 0'],1:[.24,'M0 .18L.22 0L.22 1'],2:[.52,'M.02 .2C.1 -.06 .52 -.06 .5 .26C.48 .5 0 .8 0 1L.52 1'],
3:[.5,'M.04 .1C.2 -.06 .52 .02 .48 .24C.44 .44 .24 .46 .18 .46C.6 .46 .56 1.06 .2 1C.1 1 .02 .94 0 .86'],4:[.56,'M.44 1L.44 0L0 .7L.56 .7'],
5:[.52,'M.5 0L.06 0L.02 .44C.2 .36 .54 .4 .52 .7C.5 1.06 .1 1.04 0 .86'],6:[.52,'M.46 .06C.2 -.04 0 .2 0 .62C0 1.06 .52 1.06 .52 .68C.52 .36 .1 .36 0 .62'],
7:[.52,'M0 0L.52 0L.18 1'],8:[.52,'M.26 .46C-.02 .44 .02 0 .26 0C.5 0 .54 .44 .26 .46C-.04 .48 -.04 1 .26 1C.56 1 .56 .48 .26 .46'],
9:[.52,'M.52 .38C.42 .62 0 .6 0 .32C0 -.08 .52 -.06 .52 .36C.52 .8 .3 1.02 .04 .96'],
"'":[.04,'M.04 0L0 .24'],'?':[.46,'M0 .2C.02 -.06 .46 -.06 .46 .22C.46 .44 .22 .42 .22 .7M.22 .92L.22 .96'],'!':[.02,'M0 0L0 .68M0 .92L0 .96'],
'-':[.32,'M0 .56L.32 .56'],'*':[.42,'M.21 .18L.21 .62M0 .28L.42 .52M0 .52L.42 .28'],'.':[.02,'M0 .94L0 .97'],',':[.04,'M.04 .9L0 1.08'],'→':[.7,'M0 .5L.66 .5M.42 .3L.68 .5L.42 .7']};
for(const k in GL){const d=GL[k][1],tk=d.match(/[MLCQ]|-?(?:\d*\.\d+|\d+)/g),S=[];let i=0,cur=null,p=[0,0];const num=()=>+tk[i++];
 while(i<tk.length){const cmd=tk[i++];if(cmd==='M'){p=[num(),num()];cur=[p];S.push(cur)}else if(cmd==='L'){p=[num(),num()];cur.push(p)}
  else if(cmd==='C'){const a=[num(),num()],b=[num(),num()],e=[num(),num()],s=p;for(let j=1;j<=14;j++){const u=j/14,v=1-u;cur.push([v*v*v*s[0]+3*v*v*u*a[0]+3*v*u*u*b[0]+u*u*u*e[0],v*v*v*s[1]+3*v*v*u*a[1]+3*v*u*u*b[1]+u*u*u*e[1]])}p=e}}
 GL[k]={w:GL[k][0],S:S.map(pts=>{let L=0;for(let j=1;j<pts.length;j++)L+=Math.hypot(pts[j][0]-pts[j-1][0],pts[j][1]-pts[j-1][1]);return{pts,L}})};GL[k].L=GL[k].S.reduce((a,s)=>a+s.L,0)}
// lay = beregn placering af hvert bogstav (deterministisk, let håndrystet)
function fwLay(str,h,seed){const out=[];let cx=0,tot=0;[...str].forEach((ch,i)=>{const g=GL[ch];if(!g){cx+=.4*h;return}const r=R(seed*131+i*17),sc=1+(r()-.5)*.1,oy=(r()-.5)*.06*h,jj=[r(),r(),r(),r()];
 out.push({g,x:cx,sc,oy,jj,L0:tot});tot+=g.L*h*sc;cx+=g.w*h*sc+.2*h});return{L:out,w:cx-.2*h,tot}}
const fwW=(str,h,seed=1)=>fwLay(str,h,seed).w;
// tegn ordet: (x,y)= venstre/grundlinje. prog 0..1 af den samlede streglængde. ctx får strokeStyle/fillStyle fra kalderen
function fw(ctx,str,x,y,h,prog,seed=1,lw=.15,bottoms=null){const ly=fwLay(str,h,seed);let D=prog*ly.tot;ctx.lineWidth=lw*h;ctx.lineCap='round';ctx.lineJoin='round';
 for(const l of ly.L){const P=([gx,gy])=>[x+l.x+gx*h*l.sc+(1-gy)*h*.04+(l.jj[0]-.5)*.03*h*gy,y-h*l.sc+gy*h*l.sc+l.oy+(l.jj[1]-.5)*.03*h*gx];
  if(bottoms){let best=null;for(const s of l.g.S)for(const p of s.pts)if(p[1]>.9&&(!best||p[1]>best[1]))best=p;if(best)bottoms.push(P(best))}
  for(const s of l.g.S){if(D<=0)break;const pts=s.pts.map(P);ctx.beginPath();ctx.arc(pts[0][0],pts[0][1],lw*h*.6,0,TAU);ctx.fill();ctx.beginPath();ctx.moveTo(pts[0][0],pts[0][1]);
   let rem=Math.min(D,s.L*h*l.sc);D-=s.L*h*l.sc;for(let j=1;j<pts.length&&rem>0;j++){const d=Math.hypot(pts[j][0]-pts[j-1][0],pts[j][1]-pts[j-1][1]);if(d<=rem){ctx.lineTo(pts[j][0],pts[j][1]);rem-=d}else{const k=rem/d;ctx.lineTo(pts[j-1][0]+(pts[j][0]-pts[j-1][0])*k,pts[j-1][1]+(pts[j][1]-pts[j-1][1])*k);rem=0}}ctx.stroke()}}
 return ly.w}


// ================= geometri: forrude, tag, instrumentbræt =================
const TOPY=x=>300+90*Math.pow((x-540)/540,2);                       // forrudens overkant
const DASHY=x=>{const u=(x-250)/580;return 1336-(u>0&&u<1?74*Math.pow(Math.sin(PI*u),.7):0)}; // instrumentbrættets kant med hætte
function glassPath(c){c.beginPath();for(let x=-40;x<=1120;x+=40){const y=TOPY(x);x===-40?c.moveTo(x,y):c.lineTo(x,y)}for(let x=1120;x>=-40;x-=10)c.lineTo(x,DASHY(x));c.closePath()}
const edgeDist=(x,y)=>Math.min(x-20,1060-x,y-TOPY(x),DASHY(x)-y);

// ================= fart, rat, afstand (afstanden er normaliseret, så den looper) =================
function vAt(t){let v=24;
 for(const i of [6,10])v=lerp(v,12,eio(lin(t,LS[i]-.3,LS[i]+.5))*(1-eio(lin(t,LS[i+1]-.4,LS[i+1]+.4))));
 v=lerp(v,70,eio(lin(t,WT(13,0)-.08,WT(13,0)+.5))*(1-eio(lin(t,LS[14]+.1,LS[14]+1.0))));
 v=lerp(v,36,eio(lin(t,WT(14,7),WT(14,10)))*(1-eio(lin(t,LS[15],LS[15]+.8))));
 return v}
const DT=1/240,NT=Math.round(TOTAL/DT),SD=new Float64Array(NT+2);
for(let i=1;i<NT+2;i++)SD[i]=SD[i-1]+vAt((i-.5)*DT)*DT;
const SK=Math.round(SD[NT]/30)*30/SD[NT];
const sAt=t=>{const x=cl(t,0,TOTAL)/DT,i=Math.min(NT,Math.floor(x));return(SD[i]+(SD[i+1]-SD[i])*(x-i))*SK};
const vNow=t=>vAt(t)*SK;
function steerAt(t){let s=0;for(const i of [2,26]){const u=lin(t,WT(i,2)-.1,WT(i,7)+.3);if(u>0&&u<1)s+=Math.sin(TAU*u)*Math.sin(PI*u)*.9}
 {const u=lin(t,WT(14,8)-.1,LS[15]+.1);if(u>0&&u<1)s-=Math.sin(TAU*u)*Math.sin(PI*u)*.6}return s}
function darkAt(t){let d=0;for(const i of [6,10])d=Math.max(d,eio(lin(t,LS[i]-.05,WT(i,2)+.15))*(1-eio(lin(t,LS[i+1]-.3,LS[i+1]+.35))));return d}
const V12k=t=>eio(lin(t,WT(13,0)-.05,WT(13,0)+.3))*(1-lin(t,LS[14]-.1,LS[14]+.5));

// ================= projektion (vejen ligger i Y=0, kameraet i højde HC) =================
const HZ=770,F=900,HC=1.25;let PAN=0,CURV=0;
function P(X,Y,z){const xe=X+CURV*z*z*.0012;return[540+PAN+F*xe/z,HZ-F*(Y-HC)/z,F/z]}
const ZS=(()=>{const a=[];for(let z=420;z>1.4;z/=1.07)a.push(z);a.push(1.4);return a})();
function glow(c,x,y,r,rgb,a){if(a<=0||r<=0)return;const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,`rgba(${rgb},${a})`);g.addColorStop(.25,`rgba(${rgb},${a*.45})`);g.addColorStop(1,`rgba(${rgb},0)`);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}

// ================= trafik og skilte =================
const CARS=[];
[2.2,6.3,15.0,16.6,23.2,27.6,31.6,35.9,44.6,48.3,51.7].forEach(t0=>CARS.push({k:'on',X:-5.6,t0,t1:t0+3.4,z0:170,z1:1.4}));
CARS.push({k:'pol',X:-5.6,t0:WT(20,3)-3.19,t1:WT(20,3)+.21,z0:170,z1:1.4});            // politiet kører forbi i modsat retning
CARS.push({k:'tail',X:3.5,t0:LS[2]-.7,t1:WT(2,7)+.3,z0:30,z1:1.1});                 // "svinger forbi dig"
CARS.push({k:'tail',X:3.5,t0:LS[14]-.4,t1:WT(14,11)+.25,z0:42,z1:1.1});             // "tar' den": vi overhaler
CARS.push({k:'tail',X:3.5,t0:LS[17]-.4,t1:WT(17,5),z0:34,z1:1.1});
CARS.push({k:'tail',X:3.5,t0:WT(17,2),t1:WT(17,8),z0:40,z1:1.1});
CARS.push({k:'tail',X:0,t0:LS[17]+.1,t1:LS[18]+.3,z0:90,z1:62,brake:WT(17,9)-.03,fade:1}); // bremselys på "murda"
CARS.push({k:'haz',X:6.3,t0:LS[19]-.3,t1:LS[20],z0:80,z1:1.4});                     // "intet i gang": holder i nødsporet
function carZ(cr,t){if(t<cr.t0||t>cr.t1)return null;const u=(t-cr.t0)/(cr.t1-cr.t0);return lerp(cr.z0,cr.z1,cr.k==='on'||cr.k==='pol'?u:u*u*.35+u*.65)}
const SIGNS=[{k:'ret',tk:WT(5,9),zk:15},{k:'ret',tk:WT(9,9),zk:15},{k:'byen',tk:WT(18,8),zk:15}];
SIGNS.forEach(s=>s.zw=sAt(s.tk)+s.zk);

// ================= viskere =================
const WP=[{x:300,y:1432,L:820},{x:792,y:1442,L:740}],A0=PI+.03,A1=PI*1.8;
const W0=WT(0,4)-.12,W4=WT(4,2)-.3,W8=WT(8,2)-.3,W21=WT(21,0)-.25,W24=WT(24,4)-.12;
const WIPES=[W0,W4,W8,24.40,32.55,W21,W24];
function wipeK(t){let k=0;for(const w0 of WIPES){const u=t-w0;if(u<0||u>.95)continue;k=Math.max(k,u<.44?eio(u/.44):u<.5?1:1-eio((u-.5)/.45))}return k}
const wAng=k=>A0+(A1-A0)*k;
function passT(x,y,w0){let tp=1e9;for(const p of WP){const dx=x-p.x,dy=y-p.y,dd=Math.hypot(dx,dy);if(dd<.34*p.L||dd>p.L)continue;let th=Math.atan2(dy,dx);if(th<0)th+=TAU;if(th<A0||th>A1)continue;
 const k=(th-A0)/(A1-A0),u=k<.5?Math.cbrt(k/4):1-Math.cbrt(2*(1-k))/2;tp=Math.min(tp,w0+.44*u)}return tp}
function wipers(c,t){const k=wipeK(t);if(k<=.002)return;const a=wAng(k),ca=Math.cos(a),sa=Math.sin(a);c.save();c.lineCap='round';
 for(const p of WP){const tx=p.x+ca*p.L,ty=p.y+sa*p.L;
  c.strokeStyle='#09090b';c.lineWidth=10;c.beginPath();c.moveTo(p.x,p.y);c.lineTo(p.x+ca*p.L*.6-sa*14,p.y+sa*p.L*.6+ca*14);c.lineTo(tx-sa*10,ty+ca*10);c.stroke();
  c.lineWidth=16;c.strokeStyle='#131316';c.beginPath();c.moveTo(p.x+ca*p.L*.36,p.y+sa*p.L*.36);c.lineTo(tx,ty);c.stroke();
  c.lineWidth=3;c.strokeStyle='rgba(255,255,255,.10)';c.beginPath();c.moveTo(p.x+ca*p.L*.36-sa*6,p.y+sa*p.L*.36+ca*6);c.lineTo(tx-sa*6,ty+ca*6);c.stroke()}c.restore()}

// ================= regndråber på ruden (fejes væk af viskerne og kommer igen) =================
const DROPS=[];{const r=R(77);let n=0;while(DROPS.length<420&&n<40000){n++;const x=r()*1080,y=300+r()*1040;if(edgeDist(x,y)<6)continue;
 const d={x,y,r:1.6+Math.pow(r(),3)*7.5,del:.35+r()*3.4,clr:[]};for(const w0 of WIPES){const tp=passT(x,y,w0);if(tp<1e8)d.clr.push(tp)}DROPS.push(d)}}
function dropA(d,t){let tc=-1e9;for(const c of d.clr)if(c<=t&&c>tc)tc=c;return tc<-1e8?1:cl((t-tc-d.del)/.35)}
function drops(c,t){c.save();for(const d of DROPS){const a=dropA(d,t);if(a<=.02)continue;c.globalAlpha=a;
 c.fillStyle='rgba(190,205,230,.10)';c.beginPath();c.arc(d.x,d.y,d.r,0,TAU);c.fill();
 c.strokeStyle='rgba(0,0,0,.38)';c.lineWidth=Math.max(.8,d.r*.32);c.beginPath();c.arc(d.x,d.y+d.r*.1,d.r*.85,.15*PI,.85*PI);c.stroke();
 c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.arc(d.x-d.r*.3,d.y-d.r*.35,d.r*.28,0,TAU);c.fill()}c.restore()}

// ================= frost (lag efter afstand til kanten, så den gror indad) =================
const NFL=6,FDMAX=520,FROSTL=[];
const FRT=mk(W*SC,H*SC),FRx=FRT.getContext('2d');
function mkFrost(){for(let k=0;k<NFL;k++){const cv=mk(W*SC,1100*SC),x=cv.getContext('2d');x.setTransform(SC,0,0,SC,0,-280*SC);x.strokeStyle='rgba(228,244,255,.6)';x.lineCap='round';FROSTL.push([cv,x])}
 const r=R(311);
 const seg=(x0,y0,x1,y1,w)=>{const d=Math.max(0,Math.min(edgeDist(x0,y0),edgeDist(x1,y1)));const k=Math.min(NFL-1,Math.floor(d/FDMAX*NFL));const x=FROSTL[k][1];x.lineWidth=w;x.beginPath();x.moveTo(x0,y0);x.lineTo(x1,y1);x.stroke()};
 function fern(x,y,a,L,w,depth){let px=x,py=y;const n=Math.max(3,Math.floor(L/14));for(let i=0;i<n;i++){a+=(r()-.5)*.24;const nx=px+Math.cos(a)*L/n,ny=py+Math.sin(a)*L/n;seg(px,py,nx,ny,w);
  if(depth>0&&i>0&&r()<.6){for(const s of[-1,1])if(r()<.8)fern(nx,ny,a+s*(.9+r()*.35),L*(.2+r()*.2)*(1-i/n)+8,w*.7,depth-1)}px=nx;py=ny}}
 for(let i=0;i<170;i++){let x,y,a;const e=r();
  if(e<.36){x=30+r()*1020;y=TOPY(x)+4;a=PI/2+(r()-.5)*1.0}else if(e<.56){x=24;y=TOPY(24)+r()*(1320-TOPY(24));a=(r()-.5)*1.0}
  else if(e<.76){x=1056;y=TOPY(1056)+r()*(1320-TOPY(1056));a=PI+(r()-.5)*1.0}else{x=30+r()*1020;y=DASHY(x)-4;a=-PI/2+(r()-.5)*1.0}
  fern(x,y,a,110+r()*320,1.4+r()*1.5,2)}}
function frost(t,cam){for(const j of[0,1]){const li=j?24:0,t0=WT(li,1)-.06,w0=j?W24:W0;if(t<t0||t>w0+3.2)continue;const g=eo(lin(t,t0,t0+.7)),melt=1-lin(t,w0+.6,w0+3.2);
 FRx.setTransform(1,0,0,1,0,0);FRx.globalCompositeOperation='source-over';FRx.globalAlpha=1;FRx.clearRect(0,0,W*SC,H*SC);cam(FRx);
 for(let k=0;k<NFL;k++){const a=cl(g*NFL*1.15-k);if(a<=0)continue;FRx.globalAlpha=a;FRx.drawImage(FROSTL[k][0],0,280,W,1100)}
 FRx.globalAlpha=.45*g;FRx.drawImage(EDGEF,0,0,W,H);FRx.globalAlpha=1;
 if(t>w0){const ang=t<w0+.44?wAng(wipeK(t)):A1;FRx.globalCompositeOperation='destination-out';FRx.fillStyle='#000';
  for(const p of WP){FRx.beginPath();FRx.arc(p.x,p.y,p.L+6,A0-.03,ang);FRx.arc(p.x,p.y,p.L*.33,ang,A0-.03,true);FRx.closePath();FRx.fill()}FRx.globalCompositeOperation='source-over'}
 M.save();M.setTransform(1,0,0,1,0,0);M.globalAlpha=melt;M.drawImage(FRT,0,0);M.restore()}}

// ================= ting der klasker på ruden udefra: p-bøder og avis =================
function ticket(c,col,hdr){c.save();c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=12;c.shadowOffsetY=5;RR(c,-75,-115,150,230,4,col);c.restore();
 RR(c,-75,-115,150,34,4,hdr==='BØDE'?'#111':'#c8102e');T(c,hdr,0,-91,20,800,hdr==='BØDE'?'#f6d64a':'#fff','center');
 for(let i=0;i<6;i++)RR(c,-60,-62+i*18,i%2?80:110,7,3,'rgba(0,0,0,.22)');T(c,hdr==='BØDE'?'kr. 1.000,-':'kr. 510,-',-60,62,18,800,'#222');
 for(let i=0;i<22;i++)RR(c,-60+i*5.4,76,i%3?2:3.4,26,0,'#222')}
function news(c){c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=18;c.shadowOffsetY=8;RR(c,-240,-170,480,340,3,'#e8e3d4');c.restore();
 T(c,'DAGEN',0,-118,48,400,'#111','center','Anton');line(c,[[-220,-104],[220,-104]],'#111',3);line(c,[[-220,-98],[220,-98]],'#111',1);
 T(c,'DE SNAKKER',0,-22,84,400,'#c8102e','center','Anton');T(c,'– det ses på aviser',0,8,20,700,'#333','center');
 RR(c,-220,24,200,130,2,'#9b978c');c.save();c.beginPath();c.rect(-220,24,200,130);c.clip();for(let y=28;y<154;y+=7)for(let x=-216;x<-20;x+=7){const r0=1.2+2.2*Math.abs(Math.sin(x*.05+y*.04));circ(c,x,y,r0,'rgba(30,30,30,.55)')}c.restore();
 for(let i=0;i<9;i++)RR(c,4,30+i*14,i===8?120:212,6,3,'rgba(0,0,0,.28)')}
function paperOut(c,t){
 for(const [li,w0,col,hdr] of [[4,W4,'#f4f2ea','P-AFGIFT'],[8,W8,'#f6d64a','BØDE']]){const ta=LS[li]+(li===8?.02:-.15);if(t<ta||t>w0+1.6)continue;
  [[330,1050,.16],[690,1080,-.2]].forEach(([x0,y0,r0],j)=>{const land=eo(lin(t,ta+j*.09,ta+j*.09+.24));let x=x0,y=lerp(y0-640,y0,land),ro=r0+(1-land)*1.2,al=1;
   const tp=passT(x0,y0,w0);if(t>tp){const u=t-tp;x+=u*1100;y-=u*1300;ro+=u*6;al=1-cl(u/.45)}if(al<=0)return;
   c.save();c.globalAlpha=al;c.translate(x,y);c.rotate(ro+Math.sin(t*21+j)*.03*land);ticket(c,col,hdr);c.restore()})}
 {const ta=WT(20,8)-.12;if(t>=ta&&t<W21+1.4){const land=eo(lin(t,ta,ta+.28));let x=lerp(-260,470,land),y=lerp(380,820,land),ro=lerp(-.9,-.08,land),al=1;
  const tp=passT(470,820,W21);if(t>tp){const u=t-tp;x+=u*1500;y-=u*900;ro+=u*3;al=1-cl(u/.5)}
  if(al>0){c.save();c.globalAlpha=al;c.translate(x,y);c.rotate(ro);c.transform(1,0,Math.sin(t*17)*.03*land,1,0,0);news(c);c.restore()}}}}

// ================= udsigten: himmel, by, vej, lygter, biler =================
function mkCity(){CITYD=mk(1400*SC,280*SC);CITYL=mk(1400*SC,280*SC);const d=CITYD.getContext('2d'),l=CITYL.getContext('2d');d.scale(SC,SC);l.scale(SC,SC);const r=R(901);
 let x=0;while(x<1400){const w=26+r()*70,mid=1-Math.abs(x-700)/700,h=24+r()*r()*170*(.4+.8*mid)+(r()<.06?120:0);d.fillStyle=`rgb(${8+r()*6|0},${9+r()*6|0},${14+r()*8|0})`;d.fillRect(x,280-h,w,h);
  for(let yy=280-h+6;yy<272;yy+=9)for(let xx=x+4;xx<x+w-5;xx+=8)if(r()<.22){const warm=r()<.8;l.fillStyle=warm?`rgba(255,${190+r()*50|0},${110+r()*60|0},${.4+r()*.5})`:`rgba(170,200,255,${.3+r()*.4})`;l.fillRect(xx,yy,3.4,4.6)}
  if(h>150){l.fillStyle='rgba(255,40,40,.9)';l.fillRect(x+w/2-2,280-h-4,4,4)}
  x+=w+(r()<.3?r()*20:0)}}
function moon(c,D){if(D<=.01)return;const mx=330+PAN*.98,my=470;c.save();c.globalAlpha=D;c.globalCompositeOperation='lighter';glow(c,mx,my,240,'170,190,255',.24);c.restore();
 c.save();c.globalAlpha=D;circ(c,mx,my,34,'#e9eefa');circ(c,mx-9,my-6,7,'rgba(150,160,190,.35)');circ(c,mx+10,my+9,5,'rgba(150,160,190,.3)');c.restore()}
function rays(c,t,k){if(k<=0)return;const mx=330+PAN*.98,my=470;c.save();c.globalCompositeOperation='lighter';
 for(let j=0;j<10;j++){const a=PI*.28+j*.065+Math.sin(t*.7+j)*.01,L=1150,g=c.createLinearGradient(mx,my,mx+Math.cos(a)*L,my+Math.sin(a)*L);g.addColorStop(0,`rgba(205,220,255,${.17*k})`);g.addColorStop(1,'rgba(205,220,255,0)');
  c.fillStyle=g;c.beginPath();c.moveTo(mx,my);c.lineTo(mx+Math.cos(a-.024)*L,my+Math.sin(a-.024)*L);c.lineTo(mx+Math.cos(a+.024)*L,my+Math.sin(a+.024)*L);c.closePath();c.fill()}c.restore()}
function strip(c,X0,X1,Y0,Y1){c.beginPath();ZS.forEach((z,i)=>{const p=P(X0,Y0,z);i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1])});for(let i=ZS.length-1;i>=0;i--){const p=P(X1,Y1,ZS[i]);c.lineTo(p[0],p[1])}c.closePath()}
function road(c,t,s){
 let g=c.createLinearGradient(0,HZ,0,1360);g.addColorStop(0,'#1a1b22');g.addColorStop(.35,'#121318');g.addColorStop(1,'#0b0c0f');c.fillStyle=g;strip(c,-2.3,5.7,0,0);c.fill();
 c.save();c.globalCompositeOperation='lighter';g=c.createLinearGradient(0,HZ,0,1360);g.addColorStop(0,'rgba(120,110,140,.10)');g.addColorStop(.3,'rgba(80,80,110,.04)');g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;strip(c,-1.6,4.9,0,0);c.fill();c.restore();
 c.fillStyle='#0c0d12';strip(c,-14,-2.3,0,0);c.fill();
 g=c.createLinearGradient(0,HZ-30,0,1300);g.addColorStop(0,'#24262e');g.addColorStop(1,'#15161b');c.fillStyle=g;strip(c,-2.45,-2.45,.72,0);c.fill();
 c.fillStyle='rgba(190,195,210,.18)';strip(c,-2.5,-2.4,.73,.73);c.fill();
 c.fillStyle='rgba(215,215,205,.5)';strip(c,-1.85,-1.72,0,0);c.fill();strip(c,5.2,5.33,0,0);c.fill();
 const base=Math.floor(s/6)*6;for(let k=0;k<64;k++){const z0=base+k*6-s,z1=z0+3;if(z1<1.4||z0>380)continue;const za=Math.max(1.4,z0);
  c.fillStyle=`rgba(228,228,218,${.72*cl(1-za/300)+.06})`;const q=[P(1.69,0,za),P(1.81,0,za),P(1.81,0,z1),P(1.69,0,z1)];c.beginPath();q.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.fill()}
 c.save();c.globalCompositeOperation='lighter';const hp=P(.3,0,10);c.translate(hp[0],hp[1]);c.scale(1,.26);glow(c,0,0,640,'255,232,196',.17);c.restore()}
const lampOn=(zr,D)=>1-cl((D*320-zr)/40);
function lamp(c,zr,side,D){const Xp=side?7.6:-2.45,Xh=side?5.8:-1.05,on=lampOn(zr,D),p0=P(Xp,0,zr),p1=P(Xp,7.3,zr),ph=P(Xh,7.05,zr),sc=p0[2];
 c.strokeStyle='#15171d';c.lineCap='round';c.lineWidth=Math.max(1,.2*sc);c.beginPath();c.moveTo(p0[0],p0[1]);c.lineTo(p1[0],p1[1]);c.quadraticCurveTo(lerp(p1[0],ph[0],.3),p1[1]-.15*sc,ph[0],ph[1]);c.stroke();
 c.fillStyle=on>.5?'#fff1d2':'#25262c';c.beginPath();c.ellipse(ph[0],ph[1]+.06*sc,Math.max(1.5,.42*sc),Math.max(.8,.1*sc),0,0,TAU);c.fill();
 if(on>0){c.save();c.globalCompositeOperation='lighter';glow(c,ph[0],ph[1]+.1*sc,Math.max(8,1.5*sc),'255,206,140',.55*on);
  const pg=P(Xh,0,zr);c.save();c.translate(pg[0],pg[1]);c.scale(1,.22);glow(c,0,0,Math.max(10,3.2*sc),'255,190,120',.16*on);c.restore();
  const g=c.createLinearGradient(0,pg[1]-.1*sc,0,pg[1]+2.4*sc);g.addColorStop(0,`rgba(255,196,130,${.22*on})`);g.addColorStop(1,'rgba(255,196,130,0)');c.fillStyle=g;c.fillRect(pg[0]-.22*sc,pg[1]-.1*sc,.44*sc,2.5*sc);c.restore()}}
function car(c,cr,z,t){const sc=F/z;let al=1;if(cr.fade)al=Math.min(lin(t,cr.t0,cr.t0+.3),1-lin(t,cr.t1-.3,cr.t1));c.save();c.globalAlpha=al;
 if(cr.k==='on'||cr.k==='pol'){c.globalCompositeOperation='lighter';
  for(const dx of[-.78,.78]){const p=P(cr.X+dx,.72,z);glow(c,p[0],p[1],Math.max(5,.55*sc),'255,248,230',1);glow(c,p[0],p[1],Math.max(14,2.4*sc),'200,215,255',.35*cl(18/z))}
  if(cr.k==='pol'){const on=Math.floor(t*7.5)%4,p=P(cr.X,1.55,z);if(on===0||on===2){glow(c,p[0]-.3*sc,p[1],Math.max(8,1.6*sc),'40,110,255',.95);glow(c,p[0]+.3*sc,p[1],Math.max(8,1.6*sc),'40,110,255',.6)}}
  if(z<26){const p=P(cr.X,.72,z),a=.25*cl((26-z)/20);c.strokeStyle=`rgba(210,225,255,${a})`;c.lineWidth=2;c.beginPath();c.moveTo(p[0]-6*sc,p[1]);c.lineTo(p[0]+6*sc,p[1]);c.stroke()}
  for(const dx of[-.78,.78]){const p=P(cr.X+dx,0,z),g=c.createLinearGradient(0,p[1],0,p[1]+2*sc);g.addColorStop(0,'rgba(255,245,225,.28)');g.addColorStop(1,'rgba(255,245,225,0)');c.fillStyle=g;c.fillRect(p[0]-.15*sc,p[1],.3*sc,2*sc)}
  c.restore();return}
 const a=P(cr.X-.93,1.38,z),b=P(cr.X+.93,.28,z),rf=P(cr.X-.7,1.44,z),rf2=P(cr.X+.7,1.44,z);
 c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse((a[0]+b[0])/2,b[1]+.22*sc,1.05*sc,.12*sc,0,0,TAU);c.fill();
 c.fillStyle='#0a0b0f';rr(c,a[0],a[1]+.25*sc,b[0]-a[0],b[1]-a[1]-.25*sc,.14*sc);c.fill();
 c.beginPath();c.moveTo(a[0]+.08*sc,a[1]+.3*sc);c.lineTo(rf[0],rf[1]);c.lineTo(rf2[0],rf2[1]);c.lineTo(b[0]-.08*sc,a[1]+.3*sc);c.closePath();c.fill();
 c.fillStyle='#161a26';c.beginPath();c.moveTo(a[0]+.2*sc,a[1]+.28*sc);c.lineTo(rf[0]+.06*sc,rf[1]+.06*sc);c.lineTo(rf2[0]-.06*sc,rf2[1]+.06*sc);c.lineTo(b[0]-.2*sc,a[1]+.28*sc);c.closePath();c.fill();
 RR(c,(a[0]+b[0])/2-.26*sc,P(0,.55,z)[1]-.06*sc,.52*sc,.12*sc,.02*sc,'#cfcfc6');
 const brk=cr.brake&&t>=cr.brake?1-.5*lin(t,cr.brake+.4,cr.brake+1):0,hz=cr.k==='haz'?(Math.floor(t*2.6)%2):0;
 c.globalCompositeOperation='lighter';
 for(const dx of[-.72,.72]){const p=P(cr.X+dx,.88,z),col=hz?'255,150,40':'255,40,50';RR(c,p[0]-.17*sc,p[1]-.06*sc,.34*sc,.12*sc,.03*sc,hz?'#ffb347':'#ff2438');
  glow(c,p[0],p[1],Math.max(5,(.8+1.2*brk+hz*.8)*sc),col,.55+.4*brk+.3*hz);
  const pg=P(cr.X+dx,0,z),g=c.createLinearGradient(0,pg[1],0,pg[1]+1.6*sc);g.addColorStop(0,`rgba(${col},${.3+.3*brk})`);g.addColorStop(1,`rgba(${col},0)`);c.fillStyle=g;c.fillRect(pg[0]-.12*sc,pg[1],.24*sc,1.6*sc)}
 c.restore()}
function signDraw(c,sg,zr){const sc=F/zr;
 if(sg.k==='ret'){c.strokeStyle='#22252c';c.lineWidth=Math.max(1,.22*sc);for(const X of[-2.35,5.6]){const a=P(X,0,zr),b=P(X,6.5,zr);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}
  const l=P(-2.35,6.5,zr),r=P(5.6,6.5,zr);c.lineWidth=Math.max(1,.25*sc);c.beginPath();c.moveTo(l[0],l[1]);c.lineTo(r[0],r[1]);c.stroke();
  const p0=P(-2.6,6.55,zr),p1=P(1.8,4.85,zr),w=p1[0]-p0[0],h=p1[1]-p0[1];RR(c,p0[0],p0[1],w,h,.12*sc,'#1d4fa8');c.strokeStyle='#e9eef6';c.lineWidth=Math.max(1,.07*sc);rr(c,p0[0]+.1*sc,p0[1]+.1*sc,w-.2*sc,h-.2*sc,.08*sc);c.stroke();
  const ax=p0[0]+.62*sc,ay=p0[1]+h/2;c.fillStyle='#fff';c.beginPath();c.moveTo(ax,ay-.5*sc);c.lineTo(ax+.32*sc,ay-.1*sc);c.lineTo(ax+.11*sc,ay-.1*sc);c.lineTo(ax+.11*sc,ay+.5*sc);c.lineTo(ax-.11*sc,ay+.5*sc);c.lineTo(ax-.11*sc,ay-.1*sc);c.lineTo(ax-.32*sc,ay-.1*sc);c.closePath();c.fill();
  T(c,'RETTEN',p0[0]+w/2+.3*sc,p0[1]+h*.7,.74*sc,800,'#fff','center');
  c.save();c.globalCompositeOperation='lighter';glow(c,p0[0]+w/2,p0[1]+h/2,w*.6,'200,220,255',.10);c.restore();return}
 const a=P(4.5,0,zr),b=P(4.5,1.45,zr);c.strokeStyle='#4a4d55';c.lineWidth=Math.max(1,.1*sc);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();
 const p0=P(3.0,3.05,zr),p1=P(6.0,1.4,zr),w=p1[0]-p0[0],h=p1[1]-p0[1];
 RR(c,p0[0],p0[1],w,h,.06*sc,'#e9e8e2');c.strokeStyle='#111';c.lineWidth=Math.max(1,.06*sc);rr(c,p0[0]+.07*sc,p0[1]+.07*sc,w-.14*sc,h-.14*sc,.04*sc);c.stroke();
 c.fillStyle='#111';for(let i=0;i<5;i++){const hx=p0[0]+.32*sc+i*.42*sc,hy=p0[1]+.42*sc;c.beginPath();c.moveTo(hx,hy);c.lineTo(hx,hy-.14*sc);c.lineTo(hx+.15*sc,hy-.28*sc);c.lineTo(hx+.3*sc,hy-.14*sc);c.lineTo(hx+.3*sc,hy);c.closePath();c.fill()}
 T(c,'BYEN',p0[0]+w/2,p0[1]+h*.86,.5*sc,800,'#111','center');
 c.strokeStyle='#d0202a';c.lineWidth=.13*sc;c.lineCap='butt';c.beginPath();c.moveTo(p0[0]+.15*sc,p1[1]-.15*sc);c.lineTo(p1[0]-.15*sc,p0[1]+.15*sc);c.stroke();
 c.save();c.globalCompositeOperation='lighter';glow(c,p0[0]+w/2,p0[1]+h/2,w*.7,'255,240,210',.12);c.restore()}
function sprites(c,t,s,D){const L=[],b0=Math.floor(s/30)*30;
 for(let k=-1;k<16;k++)for(const side of[0,1]){const zr=b0+k*30+(side?20:5)-s;if(zr<1.3||zr>420)continue;L.push({z:zr,f:()=>lamp(c,zr,side,D)})}
 for(const cr of CARS){const z=carZ(cr,t);if(z!=null&&z>1.05)L.push({z,f:()=>car(c,cr,z,t)})}
 for(const sg of SIGNS){const zr=sg.zw-s;if(zr>2.2&&zr<140)L.push({z:zr,f:()=>signDraw(c,sg,zr)})}
 L.sort((a,b)=>b.z-a.z);for(const o of L)o.f()}
function rainOut(c,t){const r=R(Math.floor(t*30)*7+3);c.strokeStyle='rgba(190,205,230,.10)';c.lineWidth=1.2;c.beginPath();for(let i=0;i<70;i++){const x=r()*1100,y=280+r()*1060,L=20+r()*50;c.moveTo(x,y);c.lineTo(x-L*.18,y+L)}c.stroke()}
function streaks(c,t,k){if(k<=0)return;const r=R(Math.floor(t*30)*13+1),vx=540+PAN,vy=HZ;c.save();c.globalCompositeOperation='lighter';
 for(let i=0;i<46;i++){const a=r()*TAU,d0=160+r()*500,L=(120+r()*360)*k,x0=vx+Math.cos(a)*d0,y0=vy+Math.sin(a)*d0*.8;c.strokeStyle=`rgba(255,240,220,${.10+r()*.16})`;c.lineWidth=1+r()*2.5;c.beginPath();c.moveTo(x0,y0);c.lineTo(x0+Math.cos(a)*L,y0+Math.sin(a)*L*.8);c.stroke()}c.restore()}
function outside(c,t){const s=sAt(t),D=darkAt(t);
 let g=c.createLinearGradient(0,240,0,HZ+8);g.addColorStop(0,'#03050b');g.addColorStop(.55,'#0b0e1d');g.addColorStop(.88,'#241a2a');g.addColorStop(1,'#3b2828');c.fillStyle=g;c.fillRect(-60,200,W+120,HZ-192);
 c.save();c.globalCompositeOperation='lighter';c.translate(540+PAN*.95,HZ);c.scale(1.6,1);glow(c,0,0,420,'255,140,80',.16*(1-.85*D));c.restore();
 moon(c,D);
 c.drawImage(CITYD,-160+PAN*.95,HZ-266,1400,280);c.save();c.globalAlpha=1-.92*D;c.globalCompositeOperation='lighter';c.drawImage(CITYL,-160+PAN*.95,HZ-266,1400,280);c.restore();
 g=c.createLinearGradient(0,HZ,0,1400);g.addColorStop(0,'#0e0f14');g.addColorStop(1,'#040405');c.fillStyle=g;c.fillRect(-60,HZ,W+120,760);
 road(c,t,s);sprites(c,t,s,D);
 for(const i of[6,10])rays(c,t,eo(lin(t,WT(i,6)-.05,WT(i,6)+.4))*D);
 rainOut(c,t);streaks(c,t,V12k(t))}

// ================= dug på indersiden + fingerskrift =================
const FD=mk(Math.round(W/2*SC),Math.round(H/2*SC)),FDx=FD.getContext('2d');
const FGL=mk(W*SC,H*SC),FGx=FGL.getContext('2d');
const SMALL=mk(216,384),SMX=SMALL.getContext('2d');
const FC=[{on:-9,off:WT(0,0)-.05},{on:WT(3,1)-.05,off:LS[4]-.1},{on:LS[7]-.15,off:LS[8]-.05},{on:LS[11]-.15,off:LS[12]+.3},{on:LS[15]+.1,off:LS[16]+.1},{on:WT(23,3),off:LS[24]+.05},{on:HOME0,off:1e9}];
const CHOME=6;
function fogCycle(t){for(let ci=0;ci<FC.length;ci++){const f=FC[ci];if(t>=f.on&&t<f.off+.8)return{ci,f,k:f.on<0?1:eo(lin(t,f.on,f.on+.45)),fr:t<f.off?-1:eio(lin(t,f.off,f.off+.75))}}return null}
const FT=[ // [tekst, start, varighed, højde, x-midte, grundlinje, seed, dug-cyklus, ekstra]
 ['S1',-9,.1,230,540,760,3,0],['BIN LADEN',-9,.1,116,540,920,5,0],
 ['NINA',WT(3,6)-.02,.4,150,440,640,7,1],
 ['13',WT(7,9)-.07,.26,240,470,720,9,2,'ring'],['13',WT(11,9)-.07,.26,240,470,720,11,3,'ring'],
 ['1',WT(15,0)+.42,.2,300,500,800,13,4],
 ['SELINA',WT(23,9)-.03,.45,96,450,890,17,5,'heart'],
 ['S1',HOME0+.04,.22,230,540,760,3,CHOME],['BIN LADEN',HOME0+.27,.45,116,540,920,5,CHOME]];
const HEART=(()=>{const a=[];for(let i=0;i<=120;i++){const u=i/120*TAU;a.push([16*Math.pow(Math.sin(u),3)*15,-(13*Math.cos(u)-5*Math.cos(2*u)-2*Math.cos(3*u)-Math.cos(4*u))*15])}return a})();
function polyProg(G,pts,cx,cy,pr){let L=0;for(let i=1;i<pts.length;i++)L+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);let D=L*pr;G.beginPath();G.moveTo(cx+pts[0][0],cy+pts[0][1]);
 for(let i=1;i<pts.length&&D>0;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);const k=Math.min(1,D/d);G.lineTo(cx+lerp(pts[i-1][0],pts[i][0],k),cy+lerp(pts[i-1][1],pts[i][1],k));D-=d}G.stroke()}
const DRIPS=[];{const sc0=mk(8,8).getContext('2d');FT.forEach((f,fi)=>{const[s,t0,dur,h,cx,y,seed,ci]=f;if(t0<0||ci===CHOME)return;const b=[],w=fwW(s,h,seed);fw(sc0,s,cx-w/2,y,h,0,seed,.15,b);const r=R(fi*53+7);
 for(let k=0;k<Math.min(2,b.length);k++){const p=b[Math.floor(r()*b.length)];DRIPS.push({ci,x:p[0],y:p[1]+h*.03,t0:t0+dur+.2+r()*.5,L:90+r()*200,w:h*.07+4})}})}
function finger(G,t,fc){G.lineCap='round';G.lineJoin='round';
 for(const f of FT){const[s,t0,dur,h,cx,y,seed,ci,ex]=f;if(ci!==fc.ci)continue;
  if(ex==='heart'){const th=WT(23,7);if(t>=th){G.lineWidth=26;polyProg(G,HEART,450,800,lin(t,th,th+.4))}}
  if(t<t0)continue;const pr=t0<0?1:lin(t,t0,t0+dur),w=fwW(s,h,seed);fw(G,s,cx-w/2,y,h,pr,seed,h<130?.2:.15);
  if(ex==='ring'){const p2=lin(t,t0+dur,t0+dur+.22);if(p2>0){G.lineWidth=30;G.beginPath();G.ellipse(cx,y-h*.5,w*.5+h*.42,h*.8,-.12,-PI*.55,-PI*.55+TAU*1.04*p2);G.stroke()}}}
 for(const d of DRIPS){if(d.ci!==fc.ci||t<d.t0)continue;const k=eo(lin(t,d.t0,d.t0+1.7)),L=d.L*k,ex=d.x+Math.sin(d.y)*3;G.lineWidth=d.w*.6;G.beginPath();G.moveTo(d.x,d.y);G.lineTo(ex,d.y+L);G.stroke();G.beginPath();G.arc(ex,d.y+L,d.w*.6,0,TAU);G.fill()}}
function buildFog(t,cam){const x=FDx;x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;x.clearRect(0,0,FD.width,FD.height);cam(x,.5);
 const fc=fogCycle(t);
 if(fc){x.globalAlpha=.84*fc.k*fc.k;x.fillStyle='#fff';x.fillRect(-60,-60,W+120,H+120);x.globalAlpha=Math.min(1,fc.k*1.4);x.drawImage(EDGEF,0,0,W,H);x.globalAlpha=1;
  if(fc.fr>=0){const fy=lerp(1420,180,fc.fr);x.globalCompositeOperation='destination-out';x.fillStyle='#000';x.beginPath();x.moveTo(-60,H+60);for(let xx=-60;xx<=1140;xx+=30)x.lineTo(xx,fy+Math.sin(xx*.012+t*3)*26+Math.sin(xx*.031)*14);x.lineTo(1140,H+60);x.closePath();x.fill();
   const g=x.createLinearGradient(0,fy-110,0,fy);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.85)');x.fillStyle=g;x.fillRect(-60,fy-110,W+120,110);x.globalCompositeOperation='source-over'}}
 x.globalAlpha=.07;x.fillStyle='#fff';x.fillRect(-60,-60,W+120,H+120);x.globalAlpha=.55;x.drawImage(EDGEF,0,0,W,H);x.globalAlpha=1;
 return fc}
function fogLayer(t,fc,cam){SMX.setTransform(1,0,0,1,0,0);SMX.globalCompositeOperation='copy';SMX.filter='blur(2.2px)';SMX.drawImage(canvas,0,0,216,384);SMX.filter='none';
 SMX.globalCompositeOperation='screen';SMX.fillStyle='rgb(66,74,92)';SMX.fillRect(0,0,216,384);SMX.globalCompositeOperation='source-over';
 const G=FGx;G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.globalCompositeOperation='copy';G.imageSmoothingQuality='high';G.drawImage(SMALL,0,0,W*SC,H*SC);
 G.globalCompositeOperation='source-over';G.globalAlpha=.55;G.drawImage(FOGTEX,0,0);G.globalAlpha=1;
 G.globalCompositeOperation='destination-in';G.drawImage(FD,0,0,W*SC,H*SC);
 if(fc){G.globalCompositeOperation='destination-out';cam(G);G.fillStyle=G.strokeStyle='#000';finger(G,t,fc);G.setTransform(1,0,0,1,0,0)}
 G.globalCompositeOperation='source-over';
 M.save();cam(M);glassPath(M);M.clip();M.setTransform(1,0,0,1,0,0);M.drawImage(FGL,0,0);M.restore()}
function mkEdge(){const w=270,h=480,cv=mk(w,h),x=cv.getContext('2d'),id=x.createImageData(w,h);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const X=(i+.5)*4,Y=(j+.5)*4,d=edgeDist(X,Y),a=d<0?1:Math.pow(cl(1-d/210),1.7),o=(j*w+i)*4;id.data[o]=id.data[o+1]=id.data[o+2]=255;id.data[o+3]=a*255}x.putImageData(id,0,0);return cv}
function mkFogTex(){const cv=mk(W*SC,H*SC),x=cv.getContext('2d');x.scale(SC,SC);const r=R(88);for(let i=0;i<5200;i++){const px=r()*W,py=280+r()*1080,s=.6+Math.pow(r(),3)*4;
 x.fillStyle=`rgba(40,48,62,${.10+r()*.14})`;x.beginPath();x.arc(px,py+s*.35,s,0,TAU);x.fill();x.fillStyle=`rgba(255,255,255,${.14+r()*.22})`;x.beginPath();x.arc(px-s*.3,py-s*.3,s*.45,0,TAU);x.fill()}return cv}

// ================= kabinen =================
const GS={x:395,y:1446,r:86},GT={x:685,y:1446,r:86};
function gaugeFace(c,g,max,step,lab,red){const grd=c.createRadialGradient(g.x,g.y,4,g.x,g.y,g.r);grd.addColorStop(0,'#0f1a26');grd.addColorStop(1,'#04060a');c.fillStyle=grd;c.beginPath();c.arc(g.x,g.y,g.r,0,TAU);c.fill();
 c.strokeStyle='rgba(190,205,230,.35)';c.lineWidth=3;c.beginPath();c.arc(g.x,g.y,g.r,0,TAU);c.stroke();
 const n=max/step*2;for(let i=0;i<=n;i++){const a=PI*.75+i/n*PI*1.5,big=i%2===0,r1=g.r*.86,r2=g.r*(big?.72:.79);c.strokeStyle=red&&i/n>red?'#ff3b30':'rgba(225,235,250,.85)';c.lineWidth=big?2.4:1.2;
  c.beginPath();c.moveTo(g.x+Math.cos(a)*r1,g.y+Math.sin(a)*r1);c.lineTo(g.x+Math.cos(a)*r2,g.y+Math.sin(a)*r2);c.stroke();
  if(big&&(i/2)%lab===0)T(c,String(i/2*step),g.x+Math.cos(a)*g.r*.55,g.y+Math.sin(a)*g.r*.55+5,13,600,'rgba(225,235,250,.8)','center')}}
function mkInt(){const cv=mk(W*SC,H*SC),c=cv.getContext('2d');c.setTransform(SC,0,0,SC,0,0);
 // tagbeklædning
 c.save();c.beginPath();c.moveTo(-80,-80);c.lineTo(1160,-80);for(let x=1160;x>=-80;x-=20)c.lineTo(x,TOPY(x)+1);c.closePath();
 let g=c.createLinearGradient(0,0,0,400);g.addColorStop(0,'#0b0c0f');g.addColorStop(.7,'#14151a');g.addColorStop(1,'#1b1c22');c.fillStyle=g;c.fill();c.clip();
 c.globalCompositeOperation='overlay';c.globalAlpha=.4;c.drawImage(FIN.noise(W,420,3,41),0,0,W,420);c.globalAlpha=1;c.globalCompositeOperation='source-over';
 RR(c,452,-20,176,74,24,'#1a1b20');RR(c,470,10,60,26,8,'#25262c');RR(c,550,10,60,26,8,'#25262c');
 c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=18;c.shadowOffsetY=6;RR(c,44,206,430,96,26,'#1c1d23');c.restore();
 c.strokeStyle='rgba(255,255,255,.05)';c.lineWidth=2;rr(c,58,218,402,72,18);c.stroke();c.restore();
 // keramisk kant langs forrudens overkant
 c.save();glassPath(c);c.clip();c.fillStyle='#050506';c.beginPath();for(let x=-40;x<=1120;x+=20)x===-40?c.moveTo(x,TOPY(x)-5):c.lineTo(x,TOPY(x)-5);for(let x=1120;x>=-40;x-=20)c.lineTo(x,TOPY(x)+20);c.closePath();c.fill();
 for(let row=0;row<4;row++)for(let x=0;x<1080;x+=12)circ(c,x+(row%2)*6,TOPY(x)+27+row*10,(4-row)*1.3,'#050506');c.restore();
 // A-stolper
 const pil=(pts,a,b)=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();const g2=c.createLinearGradient(a,0,b,0);g2.addColorStop(0,'#07080a');g2.addColorStop(1,'#1a1b20');c.fillStyle=g2;c.fill();
  c.strokeStyle='rgba(170,180,200,.10)';c.lineWidth=2;c.beginPath();c.moveTo(pts[1][0],pts[1][1]);c.lineTo(pts[2][0],pts[2][1]);c.stroke()};
 pil([[-60,TOPY(-60)-40],[112,TOPY(112)-6],[30,1345],[-60,1345]],-40,110);
 pil([[1140,TOPY(1140)-40],[978,TOPY(978)-6],[1052,1345],[1140,1345]],1100,980);
 // instrumentbræt
 c.beginPath();c.moveTo(-60,1336);for(let x=-60;x<=1140;x+=10)c.lineTo(x,DASHY(x));c.lineTo(1140,H+60);c.lineTo(-60,H+60);c.closePath();
 g=c.createLinearGradient(0,1260,0,H);g.addColorStop(0,'#1a1b20');g.addColorStop(.12,'#111216');g.addColorStop(1,'#050506');c.fillStyle=g;c.fill();
 c.save();c.clip();c.globalCompositeOperation='overlay';c.globalAlpha=.35;c.drawImage(FIN.noise(W,700,3,43),0,1250,W,700);c.restore();
 c.beginPath();for(let x=-60;x<=1140;x+=10)x===-60?c.moveTo(x,DASHY(x)+1):c.lineTo(x,DASHY(x)+1);c.strokeStyle='rgba(170,180,200,.13)';c.lineWidth=2;c.stroke();
 // instrumenthus og ure
 c.save();c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=20;RR(c,262,1340,556,214,64,'#030304');c.restore();
 gaugeFace(c,GS,260,20,2,0);gaugeFace(c,GT,8,1,1,.81);T(c,'km/t',GS.x,GS.y+56,12,600,'rgba(200,210,230,.6)','center');T(c,'x1000',GT.x,GT.y+56,12,600,'rgba(200,210,230,.6)','center');
 RR(c,486,1378,108,130,14,'#05070a');c.strokeStyle='rgba(190,205,230,.18)';c.lineWidth=2;rr(c,486,1378,108,130,14);c.stroke();
 return cv}
function needle(c,g,a,col){c.save();c.translate(g.x,g.y);c.rotate(a);c.shadowColor=col;c.shadowBlur=10;c.strokeStyle=col;c.lineWidth=4;c.lineCap='round';c.beginPath();c.moveTo(-g.r*.14,0);c.lineTo(g.r*.8,0);c.stroke();c.restore();
 circ(c,g.x,g.y,11,'#0d0e11');c.strokeStyle='rgba(200,210,230,.4)';c.lineWidth=2;c.beginPath();c.arc(g.x,g.y,11,0,TAU);c.stroke()}
function flake(c,x,y,r,col){c.save();c.translate(x,y);c.strokeStyle=col;c.lineWidth=3;c.lineCap='round';for(let i=0;i<6;i++){c.rotate(PI/3);c.beginPath();c.moveTo(0,0);c.lineTo(0,-r);c.moveTo(0,-r*.55);c.lineTo(-r*.25,-r*.8);c.moveTo(0,-r*.55);c.lineTo(r*.25,-r*.8);c.stroke()}c.restore()}
function beltIcon(c,x,y,col){c.save();c.translate(x,y);c.fillStyle=col;circ(c,0,-26,9,col);c.beginPath();c.moveTo(-14,-12);c.lineTo(14,-12);c.lineTo(10,22);c.lineTo(-10,22);c.closePath();c.fill();c.strokeStyle='#05070a';c.lineWidth=5;c.beginPath();c.moveTo(-12,-14);c.lineTo(12,18);c.stroke();c.restore()}
function ambient(c,t){const v12=V12k(t),blue=t>=WT(20,3)-.5&&t<WT(20,3)+.9&&Math.floor(t*7.5)%4%2===0,col=v12>.3?'255,50,60':blue?'60,120,255':'120,200,255',a=.32+.4*v12;
 c.save();c.globalCompositeOperation='lighter';c.lineCap='round';c.strokeStyle=`rgba(${col},${a})`;c.lineWidth=2.5;c.shadowColor=`rgba(${col},${a})`;c.shadowBlur=14;
 c.beginPath();for(let x=40;x<=250;x+=10){const y=DASHY(x)+30;x===40?c.moveTo(x,y):c.lineTo(x,y)}c.stroke();c.beginPath();for(let x=830;x<=1040;x+=10){const y=DASHY(x)+30;x===830?c.moveTo(x,y):c.lineTo(x,y)}c.stroke();c.restore()}
function cluster(c,t){const v=vNow(t),kmh=v*3.6,vk=V12k(t);needle(c,GS,PI*.75+cl(kmh/260)*PI*1.5,'#ff5a36');
 const rpm=Math.min(7.7,1.4+v/16+vk*1.7+Math.sin(t*40)*.06*vk);needle(c,GT,PI*.75+rpm/8*PI*1.5,vk>.5?'#ff2a33':'#ff5a36');
 const X0=486,Y0=1378,Wd=108,Hd=130,mx=X0+Wd/2,i=sceneIdx(t);c.save();rr(c,X0,Y0,Wd,Hd,14);c.clip();
 if(i===0||i===24){flake(c,mx,Y0+46,22,ICE);T(c,'-3°',mx,Y0+108,30,800,ICE,'center')}
 else if((i===3||i===27)&&t<WT(i,3)){if(Math.floor(t*4)%2===0)beltIcon(c,mx,Y0+60,'#ff3b30');T(c,'SELE',mx,Y0+118,16,800,'#ff3b30','center')}
 else if((i===7||i===11)&&t>=WT(i,9)-.08){T(c,'TRIP',mx,Y0+30,13,700,'rgba(200,210,230,.7)','center');T(c,'13',mx,Y0+100,64,400,'#fff','center','Anton')}
 else if(i===13){c.save();c.shadowColor=RED;c.shadowBlur=16;T(c,'V12',mx,Y0+84,46,400,RED,'center','Anton');c.restore();T(c,'SPORT',mx,Y0+114,13,800,'#ff8a80','center')}
 else{T(c,'D',mx,Y0+40,20,800,'rgba(200,210,230,.7)','center');T(c,String(Math.round(kmh)),mx,Y0+92,40,800,'#fff','center');T(c,'km/t',mx,Y0+114,12,600,'rgba(200,210,230,.6)','center')}
 c.restore()}
function mirror(c,t){c.save();c.strokeStyle='#0e0f12';c.lineWidth=16;c.beginPath();c.moveTo(800,TOPY(800)-8);c.lineTo(800,412);c.stroke();
 c.save();c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=20;c.shadowOffsetY=6;RR(c,644,402,312,104,44,'#0b0c0f');c.restore();
 c.save();rr(c,654,411,292,86,38);c.clip();
 const g=c.createLinearGradient(0,411,0,497);g.addColorStop(0,'#0f1424');g.addColorStop(.48,'#2a1e2c');g.addColorStop(.52,'#121318');g.addColorStop(1,'#08090b');c.fillStyle=g;c.fillRect(654,411,292,86);
 c.strokeStyle='rgba(200,200,190,.22)';c.lineWidth=1.5;c.beginPath();c.moveTo(800,453);c.lineTo(700,500);c.moveTo(800,453);c.lineTo(905,500);c.stroke();
 c.fillStyle='#050506';rr(c,690,466,80,40,14);c.fill();rr(c,832,466,80,40,14);c.fill();
 c.globalCompositeOperation='lighter';
 let k=lin(t,LS[14]-.25,WT(14,8))*(1-lin(t,WT(14,8),WT(14,8)+.4));const k2=lin(t,WT(14,11)+.1,WT(14,11)+.35)*(1-lin(t,LS[15]+.2,LS[15]+1.4));
 for(const[kk,base] of [[k,0],[k2*(1-lin(t,WT(14,11)+.35,LS[15]+1.4)),1]]){if(kk<=0)continue;for(const s of[-1,1])glow(c,800+s*(6+36*kk),456+7*kk,6+16*kk,'255,250,235',.9)}
 {const pc=CARS.find(x=>x.k==='pol'),u=t-pc.t1+.6;if(u>0&&u<2.4){const on=Math.floor(t*7.5)%4,a=(1-u/2.4)*.9;if(on===0||on===2){glow(c,780,452,60,'40,110,255',a);glow(c,820,452,40,'255,40,60',a*.5)}}}
 c.restore();const sg=c.createLinearGradient(654,411,946,497);sg.addColorStop(0,'rgba(255,255,255,.07)');sg.addColorStop(.5,'rgba(255,255,255,0)');c.fillStyle=sg;rr(c,654,411,292,86,38);c.fill();c.restore()}
function licence(c,t){c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=12;RR(c,-150,-92,300,184,14,'#ece6ef');c.restore();RR(c,-150,-92,300,40,14,'#c8366b');RR(c,-150,-66,300,14,0,'#c8366b');
 T(c,'FØRERBEVIS',-136,-62,20,800,'#fff');RR(c,-136,-38,84,104,8,'#bdb8c6');circ(c,-94,-6,22,'#77737f');c.fillStyle='#77737f';c.beginPath();c.ellipse(-94,58,36,28,0,PI,TAU);c.fill();
 for(let i=0;i<4;i++)RR(c,-36,-28+i*24,i?120:160,10,5,i?'#d3cddb':'#a9a2b5');
 const k=pop(t,WT(21,2)-.03,.18);if(k>0){c.save();c.translate(40,8);c.rotate(-.22);c.scale(k,k);c.strokeStyle=RED;c.lineWidth=7;rr(c,-110,-40,220,80,10);c.stroke();T(c,'INTET',0,22,58,400,RED,'center','Anton');c.restore()}}
function visorR(c,t){const a=WT(21,1)-.15,b=LS[22]-.2,k=t<a?0:t<b?eo(lin(t,a,a+.3)):1-eio(lin(t,b,b+.3));const x0=600,x1=1030,y0=222,h=lerp(86,340,k);
 c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=20;c.shadowOffsetY=8;RR(c,x0,y0,x1-x0,h,26,k>.45?'#24252b':'#1c1d23');c.restore();
 c.strokeStyle='rgba(255,255,255,.05)';c.lineWidth=2;rr(c,x0+14,y0+12,x1-x0-28,h-24,18);c.stroke();
 if(k>.45){c.save();c.globalAlpha=lin(k,.45,.8);c.translate(815,y0+h-130);c.rotate(-.03);c.scale(.95,.95);licence(c,t);c.restore()}}
const PH={x:872,y:1180,w:230,h:460,rot:-.035};
function phoneState(t){const i=sceneIdx(t);
 if(i===1||i===25)return t<WT(i,8)-.04?'call':'ven';
 if((i===4||i===8)&&t>=LS[i+1]-.65)return 'talk';
 if(i===5||i===9)return t<WT(i,0)+.05?'talk':t<WT(i,4)?'end':'nav';
 if(i===12)return 'chat';if(i===15)return 'alone';if(i===16)return 'mil';if(i===18)return 'stars';
 if(i===19)return t>=WT(19,9)-.15?'mysh':'nav';
 if(i===22)return 'dms';if(i===23)return t<WT(23,0)+.1?'dms':t<WT(23,9)-.05?'clear':'selina';
 return 'nav'}
function hand(c,x,y,col,down){c.save();c.translate(x,y);c.rotate(down?PI*.75:-PI*.25);c.strokeStyle=col;c.lineWidth=6;c.lineCap='round';c.beginPath();c.arc(0,0,10,PI*.2,PI*.8);c.stroke();c.restore()}
function arrowUp(c,x,y,col){c.fillStyle=col;c.beginPath();c.moveTo(x,y-16);c.lineTo(x+13,y);c.lineTo(x+5,y);c.lineTo(x+5,y+14);c.lineTo(x-5,y+14);c.lineTo(x-5,y);c.lineTo(x-13,y);c.closePath();c.fill()}
function navMap(c,t,st){const x0=-115,y0=-230,w=230,h=460,s=sAt(t);c.fillStyle='#0b1018';c.fillRect(x0,y0,w,h);
 c.save();c.strokeStyle='rgba(70,85,110,.55)';c.lineWidth=5;const off=(s*70/30)%70;for(let y=y0-70+off;y<y0+h;y+=70){c.beginPath();c.moveTo(x0,y);c.lineTo(x0+w,y+18);c.stroke()}
 c.lineWidth=3;for(let x=x0+30;x<x0+w;x+=62){c.beginPath();c.moveTo(x,y0);c.lineTo(x+14,y0+h);c.stroke()}c.restore();
 if(st!=='alone'){c.strokeStyle=BLUE;c.lineWidth=10;c.lineCap='round';c.beginPath();c.moveTo(0,y0+400);c.lineTo(0,y0+250);c.quadraticCurveTo(0,y0+200,40,y0+170);c.lineTo(90,y0+120);c.stroke()}
 circ(c,0,y0+390,17,BLUE);c.fillStyle='#fff';c.beginPath();c.moveTo(0,y0+378);c.lineTo(9,y0+398);c.lineTo(0,y0+393);c.lineTo(-9,y0+398);c.closePath();c.fill();
 if(st==='nav'){RR(c,x0+10,y0+40,w-20,70,16,'#1f7a4d');arrowUp(c,x0+44,y0+76,'#fff');T(c,'2,4 km',x0+76,y0+72,22,800,'#fff');T(c,'Ringvejen',x0+76,y0+94,14,600,'#d7f5e4');
  RR(c,x0+10,y0+h-58,w-20,46,14,'rgba(20,24,32,.92)');T(c,`${Math.round(vNow(t)*3.6)} km/t`,x0+24,y0+h-28,16,800,'#fff');T(c,'00:12',x0+w-24,y0+h-28,16,800,'#7fd1a0','right')}
 if(st==='mil'){const k=pop(t,WT(16,4)-.05);c.save();c.translate(0,y0+100);c.scale(k||.001,k||.001);RR(c,-105,-60,210,120,18,'#1f7a4d');T(c,'½ MIL',0,8,46,800,'#fff','center');T(c,'Burner Allé',0,40,17,700,'#d7f5e4','center');c.restore()}
 if(st==='alone'){const k=(t*1.2)%1;c.strokeStyle=`rgba(61,139,255,${1-k})`;c.lineWidth=3;c.beginPath();c.arc(0,y0+390,17+k*40,0,TAU);c.stroke();RR(c,x0+10,y0+40,w-20,64,16,'rgba(20,24,32,.92)');T(c,'Ingen i nærheden',0,y0+80,16,800,'#fff','center')}}
function scr(c,t,st){const x0=-115,y0=-230,w=230,h=460,i=sceneIdx(t);
 c.fillStyle={call:'#0d1a12',talk:'#0d1a12',ven:'#1a0f18',end:'#1a0b0c',selina:'#1a0f18'}[st]||'#070a10';c.fillRect(x0,y0,w,h);
 if(st==='nav'||st==='mil'||st==='alone')navMap(c,t,st);
 else if(st==='call'||st==='talk'||st==='end'){circ(c,0,y0+120,44,'#2b3a33');T(c,'?',0,y0+138,48,800,'#cfe','center');T(c,'UKENDT',0,y0+200,26,800,'#fff','center');
  if(st==='call'){T(c,'ringer …',0,y0+226,15,600,'#9fb','center');const k=(t*1.6)%1;c.strokeStyle=`rgba(52,199,89,${1-k})`;c.lineWidth=3;c.beginPath();c.arc(55,y0+380,26+k*22,0,TAU);c.stroke();
   circ(c,-55,y0+380,26,'#ff3b30');circ(c,55,y0+380,26,'#34c759');hand(c,55,y0+376,'#fff');hand(c,-55,y0+384,'#fff',1)}
  else{T(c,st==='talk'?'00:41':'Opkald afsluttet',0,y0+226,15,600,st==='talk'?'#9fb':'#ff8a80','center');
   if(st==='talk'){for(let j=0;j<15;j++){const hh=8+Math.abs(Math.sin(t*14+j*1.7))*34;RR(c,-88+j*12,y0+300-hh/2,7,hh,3,'#6fdc9a')}T(c,'bla bla bla',0,y0+350,16,700,'#cfe','center')}
   const pr=st==='end'?1-lin(t,WT(i,0),WT(i,0)+.25):0;circ(c,0,y0+400,30+8*pr,'#ff3b30');hand(c,0,y0+404,'#fff',1)}}
 else if(st==='ven'){T(c,'Veninder',0,y0+60,22,800,'#fff','center');circ(c,-36,y0+130,34,PINK);circ(c,36,y0+130,34,'#bf9bff');T(c,'A',-36,y0+142,30,800,'#fff','center');T(c,'B',36,y0+142,30,800,'#fff','center');
  [['hva så',0],['kom forbi',.14]].forEach(([s,d],j)=>{const k=pop(t,WT(i,8)+d);if(k<=0)return;c.save();c.translate(-10+j*20,y0+230+j*64);c.scale(k,k);RR(c,-88,-24,176,48,20,j?'#3a2a44':'#2f2f3a');T(c,s,-74,8,17,700,'#fff');heart(c,66,-2,16,PINK);c.restore()})}
 else if(st==='chat'){T(c,'Byen (24)',0,y0+56,18,800,'#fff','center');[['S1?',0],['hørt om S1?',3],['S1!!',8]].forEach(([s,wi],j)=>{const k=pop(t,WT(12,wi));if(k<=0)return;
  c.save();c.translate(j%2?16:-16,y0+120+j*78);c.scale(k,k);const ww=TW(c,s,20,800)+36;RR(c,-ww/2,-24,ww,48,20,j%2?BLUE:'#2f3240');T(c,s,0,8,20,800,'#fff','center');c.restore()})}
 else if(st==='stars'){circ(c,0,y0+130,52,'#1d1f27');T(c,'S1',0,y0+148,44,400,'#fff','center','Anton');for(let j=0;j<5;j++){const k=pop(t,WT(18,1)+j*.07);if(k>0){c.save();c.translate(-80+j*40,y0+230);c.scale(k,k);star5(c,0,0,17,GOLD);c.restore()}}
  T(c,'5,0 · mest kendt',0,y0+280,15,700,'#ddd','center');T(c,'i byen',0,y0+300,15,700,'#ddd','center')}
 else if(st==='mysh'){const k=pop(t,WT(19,9)-.15);c.save();c.translate(0,y0+200);c.scale(k||.001,k||.001);circ(c,0,-70,50,'#5b6b8c');T(c,'M',0,-52,46,800,'#fff','center');T(c,'MYSH',0,20,40,400,'#fff','center','Anton');T(c,'mobil',0,46,14,600,'#aab','center');
  circ(c,-50,120,26,'#34c759');hand(c,-50,116,'#fff');circ(c,50,120,26,BLUE);RR(c,38,110,24,18,6,'#fff');c.restore()}
 else if(st==='dms'){T(c,'Beskeder',x0+18,y0+62,24,800,'#fff');const n=cl(Math.floor((t-WT(22,2))/.14)+1,0,7);for(let j=0;j<n;j++){const y=y0+96+j*50;circ(c,x0+36,y+18,16,[PINK,'#bf9bff','#ffb86b'][j%3]);RR(c,x0+62,y+6,110,9,4,'#ccc');RR(c,x0+62,y+22,80,8,4,'#777');circ(c,x0+w-22,y+16,6,'#ff3b30')}
  if(n>0){RR(c,x0+w-58,y0+40,44,30,15,'#ff3b30');T(c,String(n*7),x0+w-36,y0+62,17,800,'#fff','center')}}
 else if(st==='clear'){T(c,'Beskeder',x0+18,y0+62,24,800,'#fff');T(c,'Ingen nye',0,y0+240,20,700,'#9aa','center')}
 else if(st==='selina'){const k=pop(t,WT(23,9)-.05);c.save();c.translate(0,y0+200);c.scale(k||.001,k||.001);circ(c,0,-70,50,PINK);heart(c,0,-74,40,'#fff');T(c,'SELINA',0,20,40,400,'#fff','center','Anton');T(c,'favorit',0,46,14,600,'#fbc','center');c.restore()}
 T(c,'00:47',x0+22,y0+24,13,700,'rgba(255,255,255,.85)');RR(c,x0+w-46,y0+14,24,11,3,'rgba(255,255,255,.8)')}
function phone(c,t){const st=phoneState(t);c.save();c.translate(PH.x,PH.y);c.scale(1.16,1.16);c.rotate(PH.rot+(st==='call'?Math.sin(t*90)*.012*(Math.floor(t*2)%2):0));
 RR(c,-20,PH.h/2,40,160,10,'#0a0a0c');
 c.save();c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=26;c.shadowOffsetY=8;RR(c,-PH.w/2-9,-PH.h/2-9,PH.w+18,PH.h+18,40,'#0c0c0e');c.restore();
 RR(c,-PH.w/2-20,-46,14,92,6,'#16171b');RR(c,PH.w/2+6,-46,14,92,6,'#16171b');
 c.save();rr(c,-PH.w/2,-PH.h/2,PH.w,PH.h,32);c.clip();scr(c,t,st);const g=c.createLinearGradient(-PH.w/2,-PH.h/2,PH.w/2,PH.h/2);g.addColorStop(0,'rgba(255,255,255,.08)');g.addColorStop(.4,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(-PH.w/2,-PH.h/2,PH.w,PH.h);c.restore();
 c.restore()}
function burner(c,t){const t0=WT(16,5);if(t<t0||t>LS[18]+.3)return;const y=lerp(-140,0,eo(lin(t,t0,t0+.25))),al=1-lin(t,LS[18],LS[18]+.3);
 c.save();c.globalAlpha=al;c.translate(196,1372+y);c.rotate(-.06);c.scale(1.35,1.35);c.save();c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=14;c.shadowOffsetY=5;RR(c,-74,-20,148,40,10,'#2a2c32');c.restore();
 RR(c,-74,-20,148,8,6,'#3a3d45');RR(c,-26,-14,52,26,5,'#0b0d10');if(t>=WT(16,8)-.03){RR(c,-22,-11,44,20,3,'#7dffb0');c.globalCompositeOperation='lighter';glow(c,0,0,90,'125,255,176',.25)}c.restore()}
function wheel(c,t,st,vk){const rot=st*.55+Math.sin(t*61)*.012*vk,Rr=560,th=84;c.save();c.translate(540,2090);c.rotate(rot);
 const g=c.createRadialGradient(0,0,Rr-th/2,0,0,Rr+th/2);g.addColorStop(0,'#060607');g.addColorStop(.3,'#1d1e23');g.addColorStop(.5,'#2c2d34');g.addColorStop(.7,'#18191d');g.addColorStop(1,'#060607');
 c.strokeStyle=g;c.lineWidth=th;c.beginPath();c.arc(0,0,Rr,0,TAU);c.stroke();
 c.strokeStyle='rgba(200,215,240,.13)';c.lineWidth=5;c.beginPath();c.arc(0,0,Rr+th*.24,PI*1.2,PI*1.8);c.stroke();c.strokeStyle='rgba(0,0,0,.5)';c.lineWidth=6;c.beginPath();c.arc(0,0,Rr-th*.36,PI*1.1,PI*1.9);c.stroke();
 c.setLineDash([9,8]);c.strokeStyle='rgba(140,140,150,.3)';c.lineWidth=2;c.beginPath();c.arc(0,0,Rr+th*.08,0,TAU);c.stroke();c.setLineDash([]);
 c.lineCap='butt';c.strokeStyle='#5a1a20';c.lineWidth=th*.62;c.beginPath();c.arc(0,0,Rr,PI*1.5-.009,PI*1.5+.009);c.stroke();c.restore()}
function beltK(t){let k=0;for(const[a,b] of [[WT(3,3)-.08,LS[24]],[WT(27,3)-.08,HOME0+.15]]){if(t<a-.01||t>b+.5)continue;k=Math.max(k,eo(lin(t,a,a+.22))*(1-eio(lin(t,b,b+.4))))}return k}
function belt(c,t){const k=beltK(t);if(k<=.001)return;const d=[.62,.785],n=[-.785,.62],off=(1-k)*1500,hw=50,p0=[-80-d[0]*off,1230-d[1]*off],p1=[600-d[0]*off,2000-d[1]*off];
 c.save();c.beginPath();c.moveTo(p0[0]+n[0]*hw,p0[1]+n[1]*hw);c.lineTo(p1[0]+n[0]*hw,p1[1]+n[1]*hw);c.lineTo(p1[0]-n[0]*hw,p1[1]-n[1]*hw);c.lineTo(p0[0]-n[0]*hw,p0[1]-n[1]*hw);c.closePath();
 const mx=(p0[0]+p1[0])/2,my=(p0[1]+p1[1])/2,g=c.createLinearGradient(mx+n[0]*hw,my+n[1]*hw,mx-n[0]*hw,my-n[1]*hw);g.addColorStop(0,'#1d2028');g.addColorStop(.45,'#4b505d');g.addColorStop(.55,'#555a68');g.addColorStop(1,'#1d2028');c.fillStyle=g;c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=30;c.shadowOffsetX=10;c.fill();c.shadowColor='transparent';
 c.clip();c.strokeStyle='rgba(255,255,255,.09)';c.lineWidth=2;for(let j=-4;j<=4;j++){c.beginPath();c.moveTo(p0[0]+n[0]*j*10,p0[1]+n[1]*j*10);c.lineTo(p1[0]+n[0]*j*10,p1[1]+n[1]*j*10);c.stroke()}c.restore()}
const DMP=[[300,620],[700,690],[250,820],[640,880],[330,1010],[720,1050],[460,740],[560,960]];
function dms(c,t){const t1=WT(23,0);if(t<WT(22,2)||t>t1+1)return;DMP.forEach(([x,y],j)=>{const t0=WT(22,2)+j*.15;if(t<t0)return;const k=eo(lin(t,t0,t0+.3)),fo=lin(t,t1+j*.04,t1+j*.04+.35);if(fo>=1)return;
 const px=lerp(PH.x-40,x,k)+fo*fo*1300,py=lerp(PH.y-120,y,k)-fo*120,s=.4+.6*back(lin(t,t0,t0+.3));c.save();c.globalAlpha=1-fo;c.translate(px,py);c.rotate((j%2?.05:-.05)+fo*.6);c.scale(s,s);dm(c,1,j);c.restore()})}
function glassFx(c,t){c.save();glassPath(c);c.clip();
 const g=c.createLinearGradient(0,1150,0,1336);g.addColorStop(0,'rgba(150,160,185,0)');g.addColorStop(1,'rgba(150,160,185,.07)');c.fillStyle=g;c.fillRect(0,1150,W,200);
 const st=phoneState(t),col=(st==='call'||st==='talk')?'90,230,150':(st==='ven'||st==='selina')?'255,120,180':st==='end'?'255,80,70':'110,150,255';c.globalCompositeOperation='lighter';glow(c,870,1010,300,col,.10);
 c.restore()}
function lightSweep(c,t){const s=sAt(t),D=darkAt(t),b0=Math.floor(s/30)*30;c.save();c.globalCompositeOperation='lighter';
 for(let k=-1;k<3;k++)for(const side of[0,1]){const zr=b0+k*30+(side?20:5)-s;if(zr<-6||zr>14)continue;const I=Math.exp(-Math.pow((zr-1.5)/3.2,2))*lampOn(Math.max(zr,0),D);if(I<.02)continue;
  const y=lerp(1750,300,cl((10-zr)/14)),g=c.createLinearGradient(0,y-260,0,y+260);g.addColorStop(0,'rgba(255,190,120,0)');g.addColorStop(.5,`rgba(255,190,120,${.07*I})`);g.addColorStop(1,'rgba(255,190,120,0)');c.fillStyle=g;c.fillRect(side?320:-60,y-260,820,520)}
 // politiets blå lys når de passerer i modsat retning
 const pc=CARS.find(x=>x.k==='pol'),pz=carZ(pc,t);if(pz!=null&&pz<40){const on=Math.floor(t*7.5)%4;if(on===0||on===2){const a=.16*cl((40-pz)/30),gg=c.createRadialGradient(-40,700,20,-40,700,900);gg.addColorStop(0,`rgba(40,90,255,${a})`);gg.addColorStop(1,'rgba(40,90,255,0)');c.fillStyle=gg;c.fillRect(0,0,W,H)}}
 c.restore()}
function outro(c,t){for(let j=0;j<3;j++){const k=lin(t,HV[j]-.03,HV[j]+.14);if(k<=0)continue;const out=lin(t,OUTX,OUTX+.12);c.save();c.translate(540+(1-eo(k))*-120+out*160,1290+j*150);c.rotate([-.02,.015,-.012][j]);const s=back(k)*(1-out*.1);c.scale(s,s);outroCard(c,j,cl(k*2)*(1-out));c.restore()}
 {const k=lin(t,HV[3]-.03,HV[3]+.14);if(k>0){const out=lin(t,OUTX,OUTX+.12);c.save();c.globalAlpha=cl(k*2)*(1-out);c.translate(540,1748);c.scale(back(k),back(k));RR(c,-300,-44,600,88,44,'#c8102e');T(c,'og ønsk det næste nummer',0,13,36,800,'#fff','center');c.restore()}}}

const SH=[[WT(0,1),4],[WT(1,8),4],[WT(3,3),8],[WT(4,2),8],[WT(5,0),6],[WT(5,9),9],[WT(6,6),5],[WT(7,9),7],[WT(8,2),8],[WT(9,0),6],[WT(9,9),9],[WT(10,6),5],[WT(11,9),7],[WT(12,8),6],[WT(13,0),10],[WT(13,4),6],[WT(14,10),9],[WT(16,8),5],[WT(17,9),7],[WT(18,8),6],[WT(20,8),9],[WT(21,2),8],[WT(23,0),6],[WT(23,9),4],[WT(24,1),4],[WT(25,8),4],[WT(27,3),8]].filter(s=>s[0]<55.9);
const KEYT=SH.map(s=>s[0]);


// ================= tekst øverst =================
// pr. linje: {ordindeks: stil}  r = rødt nøgleord, i = isblåt, w = stort hvidt, b = blåt, p = pink
const KS=[{1:'i',4:'w'},{2:'w',8:'r'},{3:'w',6:'r'},{1:'w',3:'r'},{0:'r',2:'r'},{1:'w',9:'r'},{0:'w',1:'w',2:'w',6:'i'},{4:'w',5:'w',9:'r'}];
const KSP=[...KS,...KS.slice(4),{3:'w',8:'r'},{0:'r',1:'w',4:'w'},{0:'w',10:'r'},{0:'w',1:'i'},{0:'w',2:'w',8:'r'},{3:'w',4:'w',5:'w',9:'r'},{1:'w',2:'w',8:'r'},{2:'w',7:'w',9:'r'},{3:'b',8:'w'},{0:'w',7:'r'},{2:'w',5:'r'},{0:'r',4:'r',9:'p'},...KS.slice(0,4)];
const COL={r:RED,i:ICE,w:'#fff',b:BLUE,p:PINK};
let BLOCKS=[];const TY0=58,TY1=396,MAXW=960;
function layout(){BLOCKS=LY.map((L,li)=>{const ks=KSP[li]||{};const items=L.w.map(([txt,t],wi)=>{const st=ks[wi];return{txt:txt.toUpperCase(),t,st,size:st?150:78,col:st?COL[st]:'#e9e9ee'}});
  const rows=[];let cur=[],cw=0;const wOf=o=>{M.font=`${o.size}px Anton`;return M.measureText(o.txt).width};
  for(const o of items){o.w=wOf(o);if(o.w>MAXW){o.size=Math.floor(o.size*MAXW/o.w);o.w=wOf(o)}const gap=cur.length?Math.max(o.size,cur[cur.length-1].size)*.22:0;
   const big=!!o.st,rowBig=cur.some(x=>x.st);if(cur.length&&(cw+gap+o.w>MAXW||(big&&!rowBig&&cur.length>2)||(rowBig&&!big&&cur.length&&cur[cur.length-1].st&&cw>MAXW*.55))){rows.push(cur);cur=[];cw=0}
   cw+=(cur.length?gap:0)+o.w;cur.push(o)}if(cur.length)rows.push(cur);
  const R2=rows.map(r=>{const wd=r.reduce((a,o,i)=>a+o.w+(i?Math.max(o.size,r[i-1].size)*.22:0),0);return{items:r,wd,h:Math.max(...r.map(o=>o.size*.92))}});
  let tot=R2.reduce((a,r,i)=>a+r.h+(i?12:0),0);if(tot>TY1-TY0){const k=(TY1-TY0)/tot;R2.forEach(r=>{r.items.forEach(o=>{o.size=Math.floor(o.size*k);o.w=wOf(o)});r.wd=r.items.reduce((a,o,i)=>a+o.w+(i?Math.max(o.size,r.items[i-1].size)*.22:0),0);r.h=Math.max(...r.items.map(o=>o.size*.92))});tot=R2.reduce((a,r,i)=>a+r.h+(i?12:0),0)}
  let y=(TY0+TY1)/2-tot/2;R2.forEach(r=>{y+=r.h;let x=540-r.wd/2;r.items.forEach((o,i)=>{if(i)x+=Math.max(o.size,r.items[i-1].size)*.22;o.x=x;o.y=y;x+=o.w});y+=12});
  return{t0:L.w[0][1]-.06,rows:R2}});
 BLOCKS.forEach((b,i)=>{const nx=BLOCKS[i+1];b.t1=nx?nx.t0-.02:56.62})}
function drawText(t){for(const b of BLOCKS){if(t<b.t0||t>=b.t1+.07)continue;const ga=t>=b.t1?1-lin(t,b.t1,b.t1+.07):1;
 for(const r of b.rows)for(const o of r.items){if(t<o.t-.03)continue;const age=t-(o.t-.03),s=age<.12?1+.24*(1-age/.12):1,cx=o.x+o.w/2,cy=o.y-o.size*.38;
  M.save();M.globalAlpha=ga*cl(age/.05+.3);M.translate(cx,cy);M.scale(s,s);M.translate(-cx,-cy);M.font=`${o.size}px Anton`;M.textAlign='left';M.textBaseline='alphabetic';M.lineJoin='round';
  M.shadowColor='rgba(0,0,0,.7)';M.shadowBlur=18;M.shadowOffsetY=5;M.strokeStyle='rgba(0,0,0,.8)';M.lineWidth=Math.max(4,o.size*.07);M.strokeText(o.txt,o.x,o.y);M.shadowColor='transparent';
  if(o.st==='i'){M.shadowColor='rgba(120,210,255,.8)';M.shadowBlur=22}M.fillStyle=o.col;M.fillText(o.txt,o.x,o.y);M.restore()}}}



// ================= render =================
function sceneIdx(t){let i=0;while(i<27&&t>=LS[i+1])i++;return i}
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);
 const st=steerAt(t);PAN=-st*46;CURV=st*.85;
 const amp=cl(t/.5)*(1-cl((t-HOME0)/.4)),b=FIN.bob(t,BEAT*2,KEYT,.8*amp),sh=FIN.shake(t,SH),vk=V12k(t);
 const dx=b.dx+sh.dx+Math.sin(t*83)*2.2*vk,dy=b.dy+sh.dy+Math.sin(t*71)*2.6*vk,s=1.012;
 const cam=(ctx,k=1)=>ctx.setTransform(SC*k*s,0,0,SC*k*s,SC*k*(540*(1-s)+dx),SC*k*(960*(1-s)+dy));
 M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.fillStyle='#000';M.fillRect(0,0,W*SC,H*SC);
 cam(M);outside(M,t);drops(M,t);frost(t,cam);cam(M);paperOut(M,t);wipers(M,t);
 const fc=buildFog(t,cam);fogLayer(t,fc,cam);
 cam(M);glassFx(M,t);M.drawImage(INT,0,0,W,H);
 lightSweep(M,t);mirror(M,t);visorR(M,t);ambient(M,t);cluster(M,t);phone(M,t);burner(M,t);wheel(M,t,st,vk);belt(M,t);dms(M,t);
 M.setTransform(SC,0,0,SC,0,0);outro(M,t);
 M.setTransform(SC,0,0,SC,(b.dx*.35+sh.dx*.3)*SC,(b.dy*.35+sh.dy*.3)*SC);drawText(t);
 M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.045,.16,SC);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

// ================= forberedelse =================
const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2','400'],['Inter','fonts/inter-latin-600-normal.woff2','600'],['Inter','fonts/inter-latin-800-normal.woff2','800']];
const fontsP=Promise.all(FONTS.map(([fam,src,wt])=>{const f=new FontFace(fam,`url(${BASE}${src})`,{weight:wt});document.fonts.add(f);return f.load().catch(()=>null)}));
const ready=fontsP.then(()=>{VIG=FIN.vig(W*SC,H*SC);EDGEF=mkEdge();FOGTEX=mkFogTex();mkCity();mkFrost();INT=mkInt();layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.ForrudeScene=ForrudeScene})();
