// SKAK-SCENE: S1 "Bin Laden" som SKAKBRÆTTET (56,93 s = 28 takter ved 118 BPM). Én scene-fil til binladen.html (render.mjs)
// og Remotion (remotion/src/S1BinLaden.tsx). Kræver fin.js (FIN) og binladen-tekst.js (BL_LY).
//   const sc=SkakScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Idé: hele udsnittet er ét skakparti om natten på et sort, blankt marmorbræt under én spot. S1 er den SORTE KONGE, alle andre er
// hvide brikker. Hver linje bliver et træk, gerne med dobbelt betydning: "veninder" = to dronninger, "vælter dem begge" = to
// springere vælter, "luk kæften" = lynlås på taleboblen, "retten" = dommerhammer, "last man standing" = kongen alene blandt væltede
// brikker, "siden jeg var 13" = træk nr. 13 på noteringsarket, "du får den i nakken" = SKAK, "jeg tar' den" = kongen slår (K×),
// "burner" = billig klaptelefon, "udeby's" = kongen står uden for brættet, "Mysh"/"Selina" = kun navne på kort.
// Ingen våben, ingen terror-billeder, ingen rigtige personer: "Bin Laden" og "nina" står kun som tekst. Skældsord er censureret.
// Teksten øverst: Anton-versaler, nøgleord i rødt eller isblåt. LOOPER: til sidst smelter frosten, rekvisitterne forsvinder, og
// kameraet lander på åbningsbilledet (kongen i spot + skakuret med titlen) = frame 0. INGEN SFX. Vandmærket RAPFRADK er med.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const pop=(t,t0,d=.22)=>t<t0?0:back(lin(t,t0,t0+d));
const RED='#ff2a33',ICE='#8fdcff',GOLD='#ffcf5a',BLUE='#3d8bff',PINK='#ff6fae';

function SkakScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: 28 takter = 112 beats = 1708 frames. Video-tid 0 = sang 28,514 (takt-start før "Static frozen").
const W=1080,H=1920,BPM=118.001,BEAT=60/BPM,BAR=BEAT*4,TOTAL=1708/30;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');
const LY=window.BL_LY||[];const R=FIN.R,mk=FIN.mk;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:999;
const LS=LY.map(l=>l.t0);LS.push(TOTAL);
const HV=[53.62,53.92,54.22,54.52],OUTX=56.12,HOME0=56.12,HOME1=56.78;
let VIG,MARB=[];

// ================= tegne-hjælpere =================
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

// ================= kamera og projektion (brættet ligger i y=0, felter på 1×1, midt i 0,0) =================
// pose: [yaw, højde-vinkel, afstand, mål-x, mål-y, mål-z, brændvidde]
const PO={
 open:[.18,.50,6.1,.3,.55,.9,1250], phone:[-.35,.40,4.5,.6,.45,.6,1250], low:[.75,.22,4.2,.4,.5,.3,1200], rules:[-.15,.55,4.5,.4,.5,.9,1250],
 topple:[0,.36,6.0,.5,.5,.4,1250], zip:[.45,.34,4.3,-.4,.6,.6,1250], last:[-.2,.95,8.0,.4,0,.4,1250], sheet:[.25,.62,4.2,.7,.2,1.3,1250],
 topple2:[3.14-.25,.38,6.0,.5,.5,.4,1250], zip2:[-.5,.36,4.5,.6,.6,.6,1250], last2:[.1,1.32,8.7,.5,0,.5,1250], sheet2:[-.3,.7,4.0,.5,.2,1.4,1250],
 navn:[.3,.45,5.2,1.6,.5,-.6,1250], drive:[0,.2,5.0,.5,.55,.5,1200], take:[-.55,.42,4.3,.9,.45,-.2,1250], one:[0,.85,7.0,.5,.2,.4,1250],
 talk:[.4,.4,4.6,.8,.5,.7,1250], under:[-.3,.55,4.3,.6,.3,.4,1250], kendt:[.35,.48,6.2,2.4,.6,.6,1250], intet:[3.14+.35,.48,5.3,.0,.4,-.8,1250],
 polis:[-.6,.36,4.8,-.4,.5,.4,1250], bevis:[.3,.75,4.0,-.6,.1,1.0,1250], dm:[.2,.42,4.8,.5,.6,.5,1250], selina:[-.35,.44,4.5,.6,.6,.5,1250]};
const LP=['open','phone','low','rules','topple','zip','last','sheet','topple2','zip2','last2','sheet2','navn','drive','take','one','talk','under','kendt','intet','polis','bevis','dm','selina','open','phone','low','rules'];
const KEYS=LP.map((p,i)=>[i===0?0:LS[i],PO[p]]);
function poseAt(t){if(t>=HOME0){const a=PO[LP[27]],b=PO.open;return mixPose(drifted(a,27,t),b,eio(lin(t,HOME0,HOME1)))}
 let i=0;while(i<27&&t>=LS[i+1]-.24)i++;const cur=drifted(PO[LP[i]],i,t);
 if(i>0&&t<LS[i]+.22){const prev=drifted(PO[LP[i-1]],i-1,t);return mixPose(prev,cur,eio(lin(t,LS[i]-.24,LS[i]+.22)))}return cur}
function drifted(p,i,t){const a=i===0?0:LS[i],b=LS[i+1],u=cl((t-a)/(b-a));const q=p.slice();q[2]*=1-.05*u;q[0]+=.05*(u-.5)*(i%2?1:-1);if(i===0&&t<LS[1]){q[2]=p[2]*(1-.05*u);q[0]=p[0]+.05*u}return q}
function mixPose(a,b,k){return a.map((v,j)=>v+(b[j]-v)*k)}
let CP,CR,CU,CF,CFOC,CX=540,CY=1290,ELEV=.5,BILLMIN=0,BILLX=-1e9;
function setCam(p,dx=0,dy=0){const[yaw,el,d,tx,ty,tz,f]=p;ELEV=el;CP=[tx+d*Math.sin(yaw)*Math.cos(el),ty+d*Math.sin(el),tz+d*Math.cos(yaw)*Math.cos(el)];
 const fw=norm([tx-CP[0],ty-CP[1],tz-CP[2]]);CR=norm(cross(fw,[0,1,0]));CU=cross(CR,fw);CF=fw;CFOC=f;CX=540+dx;CY=1290+dy}
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],norm=a=>{const l=Math.hypot(...a);return a.map(v=>v/l)};
function P3(x,y,z){const d=[x-CP[0],y-CP[1],z-CP[2]];const zc=d[0]*CF[0]+d[1]*CF[1]+d[2]*CF[2],xc=d[0]*CR[0]+d[1]*CR[1]+d[2]*CR[2],yc=d[0]*CU[0]+d[1]*CU[1]+d[2]*CU[2];
 const k=CFOC/Math.max(.2,zc);return[CX+xc*k,CY-yc*k,k,zc]}
const SQ=(f,r)=>[f-3.5,r-3.5];

// ================= brættet =================
function board(c,t,spot){const sel=Math.sin(ELEV);
 // kant + tykkelse
 const E=4.42,TH=.34;const faces=[[[-E,E],[E,E]],[[E,E],[E,-E]],[[E,-E],[-E,-E]],[[-E,-E],[-E,E]]];
 for(const [a,b] of faces){const mx=(a[0]+b[0])/2,mz=(a[1]+b[1])/2;const nx=Math.sign(mx)*(Math.abs(mx)>1?1:0),nz=Math.sign(mz)*(Math.abs(mz)>1?1:0);
  if((CP[0]-mx)*nx+(CP[2]-mz)*nz<=0)continue;const p=[P3(a[0],0,a[1]),P3(b[0],0,b[1]),P3(b[0],-TH,b[1]),P3(a[0],-TH,a[1])];
  c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();const g=c.createLinearGradient(0,p[0][1],0,p[2][1]);g.addColorStop(0,'#2a1d14');g.addColorStop(1,'#0b0806');c.fillStyle=g;c.fill()}
 const fr=[P3(-E,0,-E),P3(E,0,-E),P3(E,0,E),P3(-E,0,E)];c.beginPath();fr.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.fillStyle='#1d140e';c.fill();
 const fi=[P3(-4.12,0,-4.12),P3(4.12,0,-4.12),P3(4.12,0,4.12),P3(-4.12,0,4.12)];c.beginPath();fi.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.strokeStyle='rgba(214,170,90,.55)';c.lineWidth=2.2;c.stroke();
 // felter med marmor (affin tekstur pr. felt)
 for(let f=0;f<8;f++)for(let r=0;r<8;r++){const x0=f-4,z0=r-4,dark=(f+r)%2===0;const a=P3(x0,0,z0),b=P3(x0+1,0,z0),d=P3(x0,0,z0+1),e=P3(x0+1,0,z0+1);
  c.save();c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.lineTo(e[0],e[1]);c.lineTo(d[0],d[1]);c.closePath();c.clip();
  const tx=MARB[dark?0:1];c.setTransform((b[0]-a[0])*SC/256,(b[1]-a[1])*SC/256,(d[0]-a[0])*SC/256,(d[1]-a[1])*SC/256,a[0]*SC,a[1]*SC);c.drawImage(tx,((f*3+r*5)%4)*64,((f*7+r)%4)*64,256,256,0,0,256,256);c.restore()}
 c.setTransform(SC,0,0,SC,0,0);
 // spotlys på brættet
 if(spot){const s=P3(spot[0],0,spot[1]);const rad=(spot[2]||2.1)*s[2];c.save();c.globalCompositeOperation='screen';c.translate(s[0],s[1]);c.scale(1,Math.max(.25,sel));
  const g=c.createRadialGradient(0,0,rad*.05,0,0,rad);g.addColorStop(0,`rgba(255,236,205,${.55*(spot[3]??1)})`);g.addColorStop(.5,`rgba(220,200,170,${.22*(spot[3]??1)})`);g.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,rad,0,TAU);c.fill();c.restore()}
 // blank glans hen over brættet
 c.save();c.beginPath();fi.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));c.closePath();c.clip();c.globalCompositeOperation='screen';const gx=c.createLinearGradient(fi[3][0],fi[3][1],fi[1][0],fi[1][1]);
 gx.addColorStop(0,'rgba(120,140,170,0)');gx.addColorStop(.45,'rgba(120,140,170,.07)');gx.addColorStop(.52,'rgba(170,190,220,.12)');gx.addColorStop(.6,'rgba(120,140,170,0)');c.fillStyle=gx;c.fillRect(0,0,W,H);c.restore()}
function mkMarble(seed,base,vein,hi){const c=mk(512,512),x=c.getContext('2d'),r=R(seed);x.fillStyle=base;x.fillRect(0,0,512,512);
 for(let i=0;i<9;i++){x.strokeStyle=vein;x.globalAlpha=.25+r()*.35;x.lineWidth=.6+r()*2.2;x.beginPath();let px=r()*512,py=r()*512;x.moveTo(px,py);for(let j=0;j<40;j++){px+=(r()-.3)*28;py+=(r()-.5)*22;x.lineTo(px,py)}x.stroke()}
 x.globalAlpha=1;const d=x.getImageData(0,0,512,512);for(let i=0;i<d.data.length;i+=4){const n=(r()-.5)*10;d.data[i]+=n;d.data[i+1]+=n;d.data[i+2]+=n}x.putImageData(d,0,0);
 const g=x.createLinearGradient(0,0,512,512);g.addColorStop(0,hi);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,512,512);return c}

// ================= brikker (drejede profiler, skygget som blankt stof) =================
const PROF={
 K:{h:1.78,p:[[0,.39],[.05,.39],[.08,.34],[.12,.34],[.15,.28],[.22,.22],[.56,.15],[.6,.23],[.64,.23],[.67,.16],[.72,.2],[.83,.25],[.86,.17],[.9,.07]]},
 Q:{h:1.62,p:[[0,.37],[.05,.37],[.08,.32],[.12,.32],[.15,.26],[.22,.2],[.58,.14],[.62,.22],[.66,.22],[.69,.15],[.76,.19],[.88,.26],[.91,.2],[.93,.1]]},
 B:{h:1.36,p:[[0,.34],[.06,.34],[.09,.29],[.13,.29],[.17,.22],[.5,.13],[.55,.2],[.59,.2],[.62,.13],[.7,.16],[.82,.17],[.92,.11],[.96,.05]]},
 N:{h:1.24,p:[[0,.35],[.07,.35],[.1,.3],[.14,.3],[.18,.25],[.3,.23]]},
 P:{h:.96,p:[[0,.32],[.08,.32],[.11,.27],[.15,.27],[.19,.2],[.48,.12],[.54,.21],[.58,.21],[.61,.12],[.64,.1]]}};
function pieceGrad(c,col,R0,yTop,frost){const g=c.createLinearGradient(-R0,0,R0,0);
 if(col==='b'){g.addColorStop(0,'#262a35');g.addColorStop(.22,'#0b0c10');g.addColorStop(.55,'#111319');g.addColorStop(.78,'#6b7488');g.addColorStop(.88,'#22262f');g.addColorStop(1,'#08090c')}
 else{g.addColorStop(0,'#8d8574');g.addColorStop(.3,'#d9d2c2');g.addColorStop(.62,'#fbf7ee');g.addColorStop(.82,'#ddd5c4');g.addColorStop(1,'#7c7464')}
 return g}
function piecePath(c,kind,s,face){const P=PROF[kind],h=P.h*s;c.beginPath();const pts=P.p;
 for(let i=0;i<pts.length;i++)c.lineTo(pts[i][1]*s,-pts[i][0]*h);
 if(kind==='P'){c.arc(0,-.8*h,.21*s,PI/2-.5,PI/2+.5-TAU,true)}
 if(kind==='K'){c.lineTo(.05*s,-.9*h);c.lineTo(.05*s,-.94*h);c.lineTo(.13*s,-.94*h);c.lineTo(.13*s,-.98*h);c.lineTo(.05*s,-.98*h);c.lineTo(.05*s,-1.04*h);c.lineTo(-.05*s,-1.04*h);c.lineTo(-.05*s,-.98*h);c.lineTo(-.13*s,-.98*h);c.lineTo(-.13*s,-.94*h);c.lineTo(-.05*s,-.94*h);c.lineTo(-.05*s,-.9*h)}
 if(kind==='Q'){for(let i=0;i<=6;i++){const x=(.24-.48*i/6)*s;c.lineTo(x,-(i%2?.95:1)*h)}}
 if(kind==='B'){c.arc(0,-.99*h,.06*s,0,-PI,true)}
 if(kind==='N'){const f=1;c.lineTo(.23*s*f,-.3*h);c.bezierCurveTo(.34*s*f,-.5*h,.3*s*f,-.72*h,.12*s*f,-.92*h);c.lineTo(.08*s*f,-1.02*h);c.lineTo(-.02*s*f,-.94*h);
  c.bezierCurveTo(-.16*s*f,-.9*h,-.3*s*f,-.82*h,-.4*s*f,-.66*h);c.lineTo(-.36*s*f,-.58*h);c.bezierCurveTo(-.24*s*f,-.6*h,-.14*s*f,-.62*h,-.1*s*f,-.58*h);c.bezierCurveTo(-.22*s*f,-.48*h,-.26*s*f,-.38*h,-.23*s*f,-.3*h)}
 for(let i=pts.length-1;i>=0;i--)c.lineTo(-pts[i][1]*s,-pts[i][0]*h);c.closePath()}
// p: {k,col,x,z,tilt,dir,a,sc,frost,lift,face,ghost}
function drawPiece(c,p,t){const g=P3(p.x,p.lift||0,p.z);const s=g[2]*(p.sc||1),R0=PROF[p.k].p[0][1]*s,sel=Math.max(.18,Math.sin(ELEV)),h=PROF[p.k].h*s;
 const bb=p.col==='b'&&p.beat?FIN.bounce(t,BEAT,.025):{sx:1,sy:1};
 c.save();c.globalAlpha*=p.a??1;
 // kontaktskygge
 if(!(p.lift>0.05)){c.save();c.translate(g[0],g[1]);c.scale(1,sel);const sh=c.createRadialGradient(0,0,R0*.3,0,0,R0*1.7);sh.addColorStop(0,'rgba(0,0,0,.75)');sh.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=sh;c.beginPath();c.arc(0,0,R0*1.7,0,TAU);c.fill();c.restore()}
 else{const g0=P3(p.x,0,p.z);c.save();c.translate(g0[0],g0[1]);c.scale(1,sel);c.globalAlpha*=cl(1-p.lift/2);circ(c,0,0,R0*1.2,'rgba(0,0,0,.45)');c.restore()}
 c.translate(g[0],g[1]);const tl=p.tilt||0;if(tl){const px=(p.dir||1)*R0*.9;c.translate(px,0);c.rotate(tl*(p.dir||1));c.translate(-px,0)}
 c.scale(bb.sx,bb.sy);if(p.face===-1)c.scale(-1,1);
 // spejling i det blanke bræt
 if(!tl&&!(p.lift>0.05)){c.save();c.scale(1,-.42);c.globalAlpha*=.16;piecePath(c,p.k,s,p.face);c.fillStyle=p.col==='b'?'#7d8698':'#f4efe4';c.fill();c.restore()}
 // fod-ellipse
 c.save();c.scale(1,sel);circ(c,0,0,R0,p.col==='b'?'#050608':'#6e6757');c.restore();
 piecePath(c,p.k,s,p.face);c.fillStyle=pieceGrad(c,p.col,R0*1.1);c.fill();if(p.col==='b'){c.save();c.strokeStyle='rgba(150,172,220,.45)';c.lineWidth=Math.max(1.6,s*.012);c.stroke();c.restore()}
 const vg=c.createLinearGradient(0,-h,0,0);vg.addColorStop(0,p.col==='b'?'rgba(170,185,210,.22)':'rgba(255,255,255,.25)');vg.addColorStop(.5,'rgba(255,255,255,0)');vg.addColorStop(1,'rgba(0,0,0,.25)');c.fillStyle=vg;c.fill();
 // ringe/kanter med lys
 c.save();c.strokeStyle=p.col==='b'?'rgba(150,165,195,.35)':'rgba(255,255,255,.55)';c.lineWidth=Math.max(1,s*.012);const pts=PROF[p.k].p;
 for(let i=1;i<pts.length-1;i++){if(pts[i][1]>=pts[i-1][1]&&pts[i][1]>=pts[i+1][1]){c.beginPath();c.ellipse(0,-pts[i][0]*h,pts[i][1]*s,pts[i][1]*s*sel*.5,0,0,PI);c.stroke()}}c.restore();
 // frost (isblå glans + gnister)
 if(p.frost>0){c.save();piecePath(c,p.k,s,p.face);c.clip();const fg=c.createLinearGradient(0,-h*1.05,0,0);fg.addColorStop(0,`rgba(200,240,255,${.75*p.frost})`);fg.addColorStop(.6,`rgba(120,200,255,${.35*p.frost})`);fg.addColorStop(1,`rgba(90,170,255,${.15*p.frost})`);c.fillStyle=fg;c.fillRect(-R0*2,-h*1.1,R0*4,h*1.1);
  const r=R(7);for(let i=0;i<46;i++){const yy=-r()*h*1.02,xx=(r()-.5)*R0*1.4;circ(c,xx,yy,s*(.006+r()*.01),`rgba(255,255,255,${p.frost*(.4+.6*r())})`)}c.restore();
  const r2=R(Math.floor(t*10));for(let i=0;i<5;i++){const yy=-(.2+r2()*.85)*h,xx=(r2()-.5)*R0*1.2;star4(c,xx,yy,s*(.05+r2()*.06),'#fff',p.frost)}}
 c.restore()}

// ================= rekvisitter =================
// flad rekvisit på brættet: lokalt rektangel (w×d enheder), tegnes i px-koordinater 0..w*100
function flat(c,x,z,w,d,rot,fn,lift=0){const ca=Math.cos(rot),sa=Math.sin(rot);const at=(u,v)=>P3(x+(u-w/2)*ca-(v-d/2)*sa,lift,z+(u-w/2)*sa+(v-d/2)*ca);
 const a=at(0,0),b=at(w,0),e=at(0,d);c.save();c.setTransform((b[0]-a[0])*SC/(w*100),(b[1]-a[1])*SC/(w*100),(e[0]-a[0])*SC/(d*100),(e[1]-a[1])*SC/(d*100),a[0]*SC,a[1]*SC);fn(c);c.restore();c.setTransform(SC,0,0,SC,0,0)}
// stående billboard: tegnes i enheder (1 enhed = s px) med (0,0) i fodpunktet
function bill(c,x,y,z,fn,sc=1,rot=0,a=1){const g=P3(x,y,z);c.save();c.globalAlpha*=a;c.translate(Math.min(Math.max(g[0],BILLX),1080-BILLX),Math.max(g[1],BILLMIN));c.rotate(rot);c.scale(g[2]*sc/100,g[2]*sc/100);fn(c);c.restore()}
function chessClock(c,t,lit=1,A='S1',Bt='BIN LADEN'){ // 0,0 = midt på bunden; bredde 300, højde 150 (i 1/100 enhed)
 c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=30;c.shadowOffsetY=10;RR(c,-160,-150,320,150,18,'#1c140e');c.restore();
 const g=c.createLinearGradient(0,-150,0,0);g.addColorStop(0,'#3a2a1d');g.addColorStop(1,'#140d08');RR(c,-160,-150,320,150,18,g);
 RR(c,-118,-176,62,26,6,'#b9b2a6');RR(c,56,-176,62,26,6,'#b9b2a6');RR(c,-130,-160,86,14,5,'#2c2c30');RR(c,44,-160,86,14,5,'#2c2c30');
 for(const[x0,txt,col]of[[-146,A,'#7dffb0'],[6,Bt,'#ff7a7a']]){RR(c,x0,-128,140,74,8,'#050806');c.save();c.shadowColor=col;c.shadowBlur=10*lit;c.font='400 46px Anton';c.textAlign='center';c.fillStyle=col;c.globalAlpha*=.35+.65*lit;
  let fs=46;while(TW(c,txt,fs,400,'Anton')>124)fs-=2;c.font=`400 ${fs}px Anton`;c.fillText(txt,x0+70,-74);c.restore()}
 T(c,'SORT',-76,-28,16,800,'#bfa98a','center');T(c,'HVID',76,-28,16,800,'#bfa98a','center')}
function phone(c,t,ring){ // lokal 0..60 × 0..120 (fladt på brættet)
 c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=18;RR(c,0,0,60,120,10,'#0c0c0e');c.restore();RR(c,3,3,54,114,8,ring?'#123a28':'#050505');
 if(ring){T(c,'UKENDT',30,34,9,800,'#fff','center');T(c,'ringer …',30,46,6,600,'#cfe','center');circ(c,16,96,8,'#ff3b30');circ(c,44,96,8,'#34c759');
  const k=(t*3)%1;c.save();c.strokeStyle=`rgba(52,199,89,${1-k})`;c.lineWidth=2;c.beginPath();c.arc(44,96,8+k*14,0,TAU);c.stroke();c.restore()}}
function bubble(c,txt,w=190,col='#fff',tc='#111',zip=0){c.save();c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=16;rr(c,-w/2,-120,w,84,30);c.fillStyle=col;c.fill();c.restore();
 c.fillStyle=col;c.beginPath();c.moveTo(-14,-38);c.lineTo(4,-8);c.lineTo(16,-38);c.fill();
 if(zip<1){c.save();c.globalAlpha*=1-zip;T(c,txt,0,-66,34,800,tc,'center');c.restore()}
 if(zip>0){const x1=-w/2+24+(w-48)*zip;line(c,[[-w/2+24,-78],[x1,-78]],'#7a7a80',10,'butt');c.save();c.setLineDash([3,4]);line(c,[[-w/2+24,-78],[x1,-78]],'#c9c9cf',10,'butt');c.restore();
  RR(c,x1-6,-92,20,28,4,'#b9b9c0');RR(c,x1+10,-84,22,12,5,'#9a9aa2');line(c,[[-w/2+24,-78],[x1,-78]],'rgba(0,0,0,.25)',2,'butt')}}
function gavel(c,a){ // hammer, roteret om grebet
 c.save();c.rotate(-a);RR(c,-6,-180,12,170,5,'#6b3e1f');c.save();c.translate(0,-188);RR(c,-58,-26,116,52,14,'#7b4722');RR(c,-64,-24,12,48,5,'#d4af37');RR(c,52,-24,12,48,5,'#d4af37');c.restore();c.restore()}
function soundBlock(c){c.save();c.scale(1,.42);circ(c,0,0,70,'#4a2a14');circ(c,0,-10,64,'#6b3e1f');c.restore()}
function scoreSheet(c,t,hl){ // lokal 0..160 × 0..220 (fladt)
 c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=14;RR(c,0,0,160,220,6,'#f3efe4');c.restore();T(c,'NOTERING',80,22,12,800,'#222','center');line(c,[[10,30],[150,30]],'#999',1);
 const mv=[['11.','Sd5','e5'],['12.','Lb3','Tg8'],['13.','Ke2','']];mv.forEach(([n,a,b],i)=>{const y=60+i*44;T(c,n,14,y,16,800,i===2&&hl>0?RED:'#333');T(c,a,52,y,16,600,'#333');T(c,b,106,y,16,600,'#333');line(c,[[10,y+12],[150,y+12]],'#ccc',1)});
 if(hl>0){c.save();c.globalAlpha*=hl;c.strokeStyle=RED;c.lineWidth=4;c.beginPath();c.ellipse(26,148-8,24,18,-.1,0,TAU*hl);c.stroke();c.restore()}
 T(c,'S1',80,206,14,800,'#777','center')}
function ruleCard(c,t,t0){c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=20;RR(c,-150,-230,300,230,14,'#f3efe4');c.restore();RR(c,-150,-230,300,46,14,'#111');RR(c,-150,-200,300,16,0,'#111');
 T(c,'FORHOLDSREGLER',0,-198,24,800,'#fff','center');['Ingen snak','Ingen tillid','Altid et træk foran'].forEach((s,i)=>{const y=-140+i*50;RR(c,-128,y-22,28,28,6,'#ddd');if(t>=t0+i*.22){line(c,[[-122,y-8],[-114,y],[-102,y-18]],'#1a9e4a',6)}T(c,s,-88,y,22,700,'#222')})}
function strap(c,k){ // læderrem rundt om foden, spænde klikker
 const w=lerp(0,1,k);c.save();c.globalAlpha*=cl(k*3);c.strokeStyle='#5a3418';c.lineWidth=16;c.beginPath();c.ellipse(0,0,44,14,0,PI*(1-w),PI+PI*w);c.stroke();c.strokeStyle='rgba(255,220,170,.25)';c.lineWidth=3;c.beginPath();c.ellipse(0,-4,44,14,0,PI*(1-w),PI+PI*w);c.stroke();
 if(k>=1){RR(c,-12,-2,24,20,4,'#d4af37');RR(c,-7,3,14,10,3,'#5a3418')}c.restore()}
function sign(c,txt,col,bg='#111',fs=40,rot=0){c.save();c.rotate(rot);const w=TW(c,txt,fs,400,'Anton')+40;c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=14;RR(c,-w/2,-fs*1.4,w,fs*1.3,10,bg);c.restore();T(c,txt,0,-fs*.42,fs,400,col,'center','Anton');c.restore()}
function burner(c){c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=14;RR(c,0,0,56,96,10,'#2c2f36');c.restore();RR(c,6,8,44,30,4,'#8fd18f');T(c,'12:00',28,28,11,800,'#123','center');for(let i=0;i<12;i++)RR(c,8+(i%3)*14,46+Math.floor(i/3)*11,11,8,2,'#4a4e58');RR(c,0,46,56,3,0,'#16181d')}
function tape(c,len,k){c.save();RR(c,-20,-30,40,40,8,'#ffcc00');circ(c,0,-10,12,'#222');const L=len*k;RR(c,16,-14,L,14,2,'#ffd84a');for(let i=0;i<L;i+=10)line(c,[[16+i,-14],[16+i,i%50?-8:-4]],'#553',1.5);c.restore()}
function newspaper(c){c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=14;RR(c,0,0,240,170,3,'#ece7da');c.restore();T(c,'DAGEN',120,22,18,800,'#111','center');line(c,[[8,30],[232,30]],'#111',2);
 T(c,'DE SNAKKER',120,66,34,400,'#111','center','Anton');RR(c,12,80,96,76,2,'#bbb');c.save();c.translate(60,150);c.scale(.5,.5);c.fillStyle='#555';c.beginPath();c.arc(0,-90,22,0,TAU);c.fill();RR(c,-26,-70,52,70,10,'#555');c.restore();
 for(let i=0;i<6;i++)RR(c,118,84+i*12,110-(i%3)*14,5,2,'#999')}
function policeLight(c,t){const on=Math.floor(t*6)%2;RR(c,-40,-30,80,30,8,'#222');c.save();c.beginPath();c.ellipse(0,-30,34,40,0,PI,TAU);c.fillStyle=on?'#4aa3ff':'#1a3a8a';c.fill();if(on){c.shadowColor='#4aa3ff';c.shadowBlur=60;c.fill()}c.restore();T(c,'POLITI',0,-8,14,800,'#fff','center')}
function evidence(c,stamp){c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=14;RR(c,0,0,170,220,6,'rgba(235,240,245,.92)');c.restore();RR(c,0,0,170,34,6,RED);T(c,'BEVIS',85,24,20,800,'#fff','center');
 for(let i=0;i<4;i++)RR(c,14,48+i*18,142-(i%2)*30,6,2,'#aab');RR(c,14,130,142,70,6,'rgba(200,210,220,.5)');T(c,'tom',85,172,20,700,'#889','center');
 if(stamp>0){c.save();c.translate(85,140);c.rotate(-.25);c.scale(1+.4*(1-stamp),1+.4*(1-stamp));c.globalAlpha*=stamp;c.strokeStyle=RED;c.lineWidth=7;rr(c,-80,-34,160,62,8);c.stroke();T(c,'INTET',0,16,46,400,RED,'center','Anton');c.restore()}}
function card(c,txt,col,sub){c.save();c.shadowColor='rgba(0,0,0,.55)';c.shadowBlur=18;const w=Math.max(180,TW(c,txt,48,400,'Anton')+60);RR(c,-w/2,-120,w,120,14,'#f3efe4');c.restore();if(sub)T(c,sub,0,-88,16,800,'#777','center');T(c,txt,0,-26,48,400,col,'center','Anton')}
function dm(c,k,i){c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=14;RR(c,-120,-70,240,70,26,'#fff');c.restore();circ(c,-84,-35,20,['#ff6fae','#bf9bff','#ffb86b'][i%3]);RR(c,-54,-50,120,12,6,'#bbb');RR(c,-54,-30,90,10,5,'#ddd');heart(c,88,-36,30,RED)}
function qmark(c,col='#fff'){c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=20;T(c,'?',0,0,220,400,col,'center','Anton');c.restore()}
function v12(c,t,k){c.save();for(let i=0;i<12;i++){const side=i<6?-1:1,j=i%6,x=side*(18+j*16),y=-10-j*14;const on=k>0&&((t*20+i)%3<2);circ(c,x,y,7,on?'#ffb347':'#3a2a1a');if(on){c.save();c.globalAlpha*=.5;circ(c,x,y,16,'rgba(255,170,60,.4)');c.restore()}}c.restore()}
function outroCard(c,i,a){const L=[['LIKE','hvis den ramte',RED],['FØLG','for mere',GOLD],['SKRIV','hvad du synes','#ffffff']][i];
 c.save();c.globalAlpha*=a;c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=24;RR(c,-380,-62,760,124,24,'rgba(14,15,20,.94)');c.restore();c.save();c.globalAlpha*=a;
 c.strokeStyle='rgba(214,170,90,.6)';c.lineWidth=3;rr(c,-380,-62,760,124,24);c.stroke();RR(c,-356,-44,88,88,20,['#3a0f13','#3a3010','#2a2c34'][i]);
 c.save();c.translate(-312,0);if(i===0)heart(c,0,4,44,RED);else if(i===1){c.strokeStyle=GOLD;c.lineWidth=6;c.beginPath();c.arc(0,0,24,0,TAU);c.stroke();line(c,[[-12,0],[12,0]],GOLD,6);line(c,[[0,-12],[0,12]],GOLD,6)}
 else{c.fillStyle='#fff';rr(c,-26,-20,52,34,10);c.fill();c.beginPath();c.moveTo(-10,12);c.lineTo(-18,26);c.lineTo(6,12);c.fill()}c.restore();
 const aw=T(c,L[0],-240,24,70,400,L[2],'left','Anton');T(c,L[1],-240+aw+22,18,34,700,'#e9e9ee');c.restore()}

// ================= scener: én pr. linje =================
const K0=[.5,.5];
function kingAt(i,t){return{k:'K',col:'b',x:K0[0],z:K0[1],beat:1}}
function dropIn(t,t0,y=2.2){if(t<t0)return null;const u=lin(t,t0,t0+.26);return y*(1-eo(u))*(u<1?1:0)}
function topple(t,t0,d=.3){if(t<t0)return 0;const u=lin(t,t0,t0+d);const a=1.42*ei(u);return u<1?a:1.42-.06*Math.abs(Math.sin((t-t0-d)*18))*Math.exp(-(t-t0-d)*7)}
const SHK=[];
function sc(i,t){const L=LY[i]||{t0:0,w:[]},a=i===0?0:LS[i],u=t-a;const ps=[],pr=[];let spot=[K0[0],K0[1],2.1,1];const K=kingAt(i,t);
 const w=k=>WT(i,k);
 switch(i){
 case 0:case 24:{ // Static frozen, den er finere
  K.frost=i===0?eo(lin(t,w(1),w(1)+.5)):eo(lin(t,w(1),w(1)+.5));if(i===24&&t<w(1))K.frost=0;ps.push(K);
  pr.push({z:2.6,d:(c)=>bill(c,1.3,0,2.5,cc=>chessClock(cc,t,1),.74,-.05)});
  if(t>=w(4))for(let j=0;j<10;j++){const r=R(j*13+i),k=lin(t,w(4)+j*.03,w(4)+j*.03+.5);pr.push({z:0,d:c=>{if(k<=0||k>=1)return;const g=P3(K0[0]+(r()-.5)*1.4,.4+r()*1.4,K0[1]+(r()-.5)*.6);star4(c,g[0],g[1],(10+r()*16)*Math.sin(PI*k),'#dff6ff')}})}
  break}
 case 1:case 25:{ps.push(K);const ring=t>=w(2)-.1;pr.push({z:1.6,d:c=>flat(c,-.15,1.7,.62,1.2,.5,cc=>{cc.save();if(ring){cc.translate(31,60);cc.rotate(Math.sin(t*70)*.05);cc.translate(-31,-60)}phone(cc,t,ring);cc.restore()})});
  const tq=w(8);if(t>=tq-.25){const k=eo(lin(t,tq-.25,tq+.15));ps.push({k:'Q',col:'w',x:lerp(-2.6,-.6,k),z:.5});ps.push({k:'Q',col:'w',x:lerp(3.6,1.6,k),z:.5})}
  if(t>=tq)pr.push({top:1,d:c=>bill(c,.5,2.2,.5,cc=>{heart(cc,-60,-10,34*pop(t,tq),PINK);heart(cc,60,-30,26*pop(t,tq+.08),PINK)},1)});break}
 case 2:case 26:{const tf=w(6),k=eio(lin(t,w(3)-.1,tf+.2));const ang=lerp(-.9,1.1,k);const kx=.5+Math.sin(ang)*1.6,kz=.5-Math.cos(ang)*1.6+1.6;
  for(let g=3;g>=1;g--){const kk=eio(lin(t-g*.05,w(3)-.1,tf+.2)),an=lerp(-.9,1.1,kk);if(k>0&&k<1)ps.push({k:'K',col:'b',x:.5+Math.sin(an)*1.6,z:.5-Math.cos(an)*1.6+1.6,a:.18*(4-g)/3})}
  ps.push({k:'K',col:'b',x:kx,z:kz,beat:1});ps.push({k:'P',col:'w',x:.5,z:.6});spot=[kx,kz,2,1];
  if(t>=w(7))pr.push({top:1,d:c=>bill(c,.5,1.5,.6,cc=>sign(cc,'FORBI',RED,'#111',44,-.08),1,0,pop(t,w(7)))});break}
 case 3:case 27:{ps.push(K);const ts=w(3);pr.push({z:1.2,d:c=>bill(c,-.45,0,1.9,cc=>ruleCard(cc,t,w(1)+.1),.5,.05,cl(pop(t,a+.05)))});
  if(t>=ts-.1){const k=lin(t,ts-.1,ts+.25);pr.push({z:.4,d:c=>{const g=P3(K0[0],.07,K0[1]);c.save();c.translate(g[0],g[1]);const s=g[2]/100;c.scale(s*1.25,s*1.25);strap(c,k);c.restore()}})}
  if(t>=w(6))pr.push({top:1,d:c=>bill(c,1.6,0,1.4,cc=>card(cc,'NINA','#111','NAVN'),.85,.08,pop(t,w(6)))});break}
 case 4:case 8:{const tv=w(0),tb=w(2);const side=i===8?'B':'N';ps.push({...K,z:lerp(.5,0,eo(lin(t,tv,tv+.3)))});
  for(const s of[-1,1]){const kx=.5+s*1.25;ps.push({k:side,col:'w',x:kx,z:-.1,tilt:topple(t,tb+(s>0?.05:0)),dir:s,face:-s})}
  break}
 case 5:case 9:{ps.push(K);const tl=w(0),tr=w(9);const sd=i===5?1:-1,px=i===5?-1.4:2.3;const run=lin(t,w(5),w(5)+.6),PX=px-run*1.5*sd,PZ=.2+run*2.6;ps.push({k:'P',col:'w',x:PX,z:PZ});
  pr.push({z:PZ,d:c=>bill(c,PX,1.05,PZ,cc=>bubble(cc,'bla bla',200,'#fff','#111',eo(lin(t,tl,w(1)+.2))),1,0,cl(pop(t,a+.05))*(1-run))});
  if(t>=tr-.3){const g=t<tr?lerp(1.1,0,ei(lin(t,tr-.3,tr))):(.08*Math.exp(-(t-tr)*8)*Math.sin((t-tr)*30));pr.push({z:i===5?2.0:.9,d:c=>bill(c,i===5?.4:1.55,0,i===5?2.0:1.0,cc=>{soundBlock(cc);cc.translate(80,-30);gavel(cc,g)},i===5?.62:.75)})}
  if(t>=tr)pr.push({top:1,d:c=>bill(c,-.6,1.6,.6,cc=>sign(cc,'RETTEN','#fff',RED,40,.06),.8,0,pop(t,tr))});break}
 case 6:case 10:{ps.push(K);const r=R(i*31);const fall=[[-2.5,-1.5,'P'],[2.5,-2,'N'],[-1.5,2,'B'],[3,1.5,'P'],[-3,.5,'Q'],[1.5,-3,'P'],[-.8,-2.8,'N'],[2.2,3,'P']];
  fall.forEach(([x,z,k],j)=>ps.push({k,col:'w',x,z,tilt:1.42,dir:j%2?1:-1,face:1}));spot=[K0[0],K0[1],2.4,1.2];
  const tm=w(6);if(t>=tm)pr.push({z:5,rays:lin(t,tm,tm+.4)});break}
 case 7:case 11:{ps.push(K);const t13=w(9);pr.push({z:1.8,d:c=>flat(c,1.6,1.8,1.6,2.2,-.25,cc=>scoreSheet(cc,t,lin(t,t13,t13+.35)),.01)});
  if(t>=t13)pr.push({top:1,d:c=>bill(c,-.6,1.2,1.0,cc=>{cc.save();cc.shadowColor='rgba(0,0,0,.6)';cc.shadowBlur=20;T(cc,'13',0,0,80,400,RED,'center','Anton');cc.restore()},1,-.08,pop(t,t13))});break}
 case 12:{const tn=w(8);ps.push({...K,x:lerp(.5,1.5,eo(lin(t,tn-.2,tn+.1))),z:lerp(.5,-.5,eo(lin(t,tn-.2,tn+.1)))});ps.push({k:'K',col:'w',x:2.5,z:-1.5});
  [[-1.5,.8],[-.2,2],[2.4,1.2]].forEach(([x,z],j)=>{ps.push({k:'P',col:'w',x,z});if(t>=w(0)+j*.15)pr.push({z:z-.1,d:c=>bill(c,x,1.0,z,cc=>bubble(cc,j%2?'S1!':'S1?',130),.9,0,pop(t,w(0)+j*.15)*(1-lin(t,tn,tn+.2)))})});
  if(t>=tn)pr.push({top:1,d:c=>bill(c,2.5,1.8,-1.5,cc=>{const k=lin(t,tn,tn+.5);cc.strokeStyle=RED;cc.lineWidth=10;cc.globalAlpha*=1-k*.5;cc.beginPath();cc.arc(0,60,90+k*40,0,TAU);cc.stroke();sign(cc,'SKAK','#fff',RED,56,0)},1,0,pop(t,tn))});
  spot=[1.5,-.5,2.2,1];break}
 case 13:{const tf=w(4),k=eio(lin(t,w(0)+.1,tf+.2));const kx=lerp(-1.3,2.1,k),kz=.6;for(let g=4;g>=1;g--){const kk=eio(lin(t-g*.04,w(0)+.1,tf+.2));if(k>0&&k<1)ps.push({k:'K',col:'b',x:lerp(-1.3,2.1,kk),z:.6,a:.14*(5-g)/4})}
  ps.push({k:'K',col:'b',x:kx,z:kz,beat:1});pr.push({top:1,d:c=>bill(c,kx,.25,kz+.4,cc=>v12(cc,t,1),1.1)});if(k>0&&k<1){const sp=Math.sin(PI*k);pr.push({z:kz+.01,d:c=>{const g=P3(kx,.6,kz);c.save();c.globalAlpha*=.55*sp;for(let j=0;j<9;j++){const r=R(j*7+3),yy=g[1]+(r()-.5)*g[2]*1.3,L=(120+r()*220)*sp,x0=g[0]-g[2]*.35-r()*40;line(c,[[x0,yy],[x0-L,yy]],j%3?'rgba(255,255,255,.7)':GOLD,2+r()*3)}c.restore()}})}spot=[kx,kz,2,1];
  if(t>=w(1))pr.push({top:1,d:c=>bill(c,-.9,1.4,-1,cc=>sign(cc,'V12','#111',GOLD,60,-.06),1,0,pop(t,w(0)))});break}
 case 14:{const tt=w(10);const cap=lin(t,tt-.15,tt+.15);ps.push({...K,x:lerp(.5,1.5,eio(cap)),z:lerp(.5,-.5,eio(cap))});
  if(cap<1)ps.push({k:'P',col:'w',x:1.5+cap*1.2,z:-.5-cap*.3,lift:cap*1.4,tilt:cap*1.2,dir:1,a:1-cap*.6});
  if(t<tt)pr.push({top:1,d:c=>bill(c,1.5,1.5,-.5,cc=>qmark(cc,'#fff'),.7,0,pop(t,w(0)))});
  if(t>=tt)pr.push({top:1,d:c=>bill(c,1.5,1.9,-.5,cc=>sign(cc,'K×e5','#fff',RED,52,-.05),.85,0,pop(t,tt))});spot=[1.5,-.5,2.1,1];break}
 case 15:{ps.push(K);spot=[K0[0],K0[1],1.7,1.3];pr.push({z:4,d:c=>flat(c,.5,.5,3.6,3.6,0,cc=>{cc.save();cc.globalCompositeOperation='screen';cc.globalAlpha*=.55*eo(lin(t,a,a+.5));T(cc,'1',180,330,400,400,'rgba(255,235,200,.9)','center','Anton');cc.restore()},.01)});
  if(t>=w(1))pr.push({top:1,d:c=>bill(c,-1.4,1.0,.5,cc=>sign(cc,'LONELY',ICE,'#0b1a26',42,-.06),1,0,pop(t,w(1)))});break}
 case 16:{ps.push(K);pr.push({z:0,d:c=>bill(c,-.2,1.2,.9,cc=>{bubble(cc,'bla bla',200);cc.save();cc.translate(70,-120);cc.rotate(.3);RR(cc,-34,-18,90,36,6,GOLD);T(cc,'0 KR.',12,8,20,800,'#111','center');cc.restore()},1,0,pop(t,w(0)))});
  if(t>=w(5))pr.push({z:1,d:c=>{const g=P3(K0[0]+.3,.05,K0[1]+.55);c.save();c.translate(g[0],g[1]);c.scale(g[2]/100,g[2]/100);tape(c,170,eo(lin(t,w(5),w(5)+.4)));T(c,'½ MIL',100,-28,22,800,GOLD,'center');c.restore()}});
  if(t>=w(8)-.05){const k=dropIn(t,w(8)-.05,1.6);pr.push({z:1.4,d:c=>flat(c,2.5,1.4,.56,.96,.4,cc=>burner(cc),k||0)})}break}
 case 17:{ps.push({...K,sc:1+.25*eo(lin(t,w(3),w(3)+.3))});[[1.4,.9],[-.4,1.3],[1.0,1.8]].forEach(([x,z],j)=>ps.push({k:'P',col:'w',x,z,sc:1-.35*eo(lin(t,w(3)+j*.06,w(3)+j*.06+.3))}));
  if(t>=w(9))pr.push({top:1,d:c=>bill(c,1.9,1.4,.4,cc=>qmark(cc,RED),.8,Math.sin((t-w(9))*6)*.1,pop(t,w(9)))});break}
 case 18:{const tu=w(8);const k=eio(lin(t,tu-.35,tu+.1));ps.push({...K,x:lerp(.5,4.0,k),z:lerp(.5,.6,k)});spot=[lerp(.5,4.0,k),lerp(.5,.6,k),2,1];
  if(t>=w(1))for(let j=0;j<5;j++)pr.push({top:1,d:c=>bill(c,lerp(.5,4.0,k),2.25,lerp(.5,.6,k),cc=>star5(cc,(j-2)*46,-Math.abs(j-2)*-6,22*pop(t,w(1)+j*.06),GOLD),1)});
  if(t>=tu)pr.push({top:1,d:c=>bill(c,3.0,0,2.2,cc=>sign(cc,'UDEBY','#fff','#111',44,.06),1,0,pop(t,tu))});break}
 case 19:{ps.push(K);pr.push({top:1,d:c=>bill(c,.3,0,-1.4,cc=>chessClock(cc,t,1,'S1',t>=w(2)?'0:00':'5:00'),.85)});
    if(t>=w(9))pr.push({top:1,d:c=>bill(c,1.7,0,-.1,cc=>card(cc,'MYSH','#111','NAVN'),.8,-.08,pop(t,w(9)))});break}
 case 20:{ps.push(K);[[-1.4,-.6],[-2.1,-.1]].forEach(([x,z])=>ps.push({k:'P',col:'w',x,z}));
  pr.push({top:1,d:c=>bill(c,-1.75,1.05,-.35,cc=>bubble(cc,'psst …',150),.8,0,pop(t,w(1)))});pr.push({top:1,d:c=>bill(c,-1.0,0,-1.6,cc=>policeLight(cc,t),1.1,0,pop(t,w(3)))});
  if(t>=w(8)-.05){const k=dropIn(t,w(8)-.05,1.4);pr.push({z:1.5,d:c=>flat(c,.9,1.6,2.4,1.7,-.2,cc=>newspaper(cc),k||0)})}break}
 case 21:{ps.push(K);pr.push({z:1.3,d:c=>flat(c,-.6,1.3,1.7,2.2,.15,cc=>evidence(cc,lin(t,w(2),w(2)+.15)),.01)});break}
 case 22:{ps.push(K);[[-1.4,-.4],[2.3,.2],[.4,-1.8]].forEach(([x,z],j)=>{const an=t*.6+j*2.1;ps.push({k:'Q',col:'w',x:.5+Math.cos(an)*1.9,z:.5+Math.sin(an)*1.6})});
  [w(5),w(5)+.18,w(5)+.36].forEach((td,j)=>{if(t>=td)pr.push({top:1,d:c=>bill(c,[-.5,1.6,.5][j],[1.5,1.8,2.2][j],[.6,.4,-.8][j],cc=>dm(cc,1,j),.6,0,pop(t,td))})});break}
 case 23:{ps.push(K);[[-1.6,.2],[2.4,.4]].forEach(([x,z],j)=>ps.push({k:'Q',col:'w',x,z,tilt:topple(t,w(4)+j*.08),dir:j?1:-1}));
  [[-1.2,1.4,.2],[2.1,1.4,.4]].forEach(([x,y,z],j)=>pr.push({top:1,d:c=>bill(c,x,y,z,cc=>{heart(cc,0,0,40,'#d9d3c6');if(t>=w(4)){cc.strokeStyle=RED;cc.lineWidth=9;line(cc,[[-40,-40],[40,40]],RED,9);line(cc,[[40,-40],[-40,40]],RED,9)}},1,0,pop(t,w(0)))}));
  if(t>=w(9))pr.push({top:1,d:c=>bill(c,.5,1.5,1.4,cc=>{heart(cc,0,-40,70*(1+.06*Math.sin(t*12)),PINK);T(cc,'SELINA',0,-34,26,400,'#fff','center','Anton')},1,0,pop(t,w(9)))});break}
 }
 return{ps,pr,spot}}
// rystelser ved landinger
const SH=[[WT(0,1),5],[WT(1,8),5],[WT(4,2),12],[WT(5,9),13],[WT(8,2),12],[WT(9,9),13],[WT(7,9),7],[WT(11,9),7],[WT(12,8),9],[WT(13,4),8],[WT(14,10),10],[WT(16,8),6],[WT(17,9),8],[WT(18,8),7],[WT(20,8),6],[WT(21,2),9],[WT(23,4),8],[WT(24,1),5],[WT(25,8),5]].filter(s=>s[0]<56);
const KEYT=SH.map(s=>s[0]);

// ================= tekst øverst =================
// pr. linje: {ordindeks: stil}  r = rødt nøgleord, i = isblåt, w = stort hvidt, b = blåt, p = pink
const KS=[{1:'i',4:'w'},{2:'w',8:'r'},{3:'w',6:'r'},{1:'w',3:'r'},{0:'r',2:'r'},{1:'w',9:'r'},{0:'w',1:'w',2:'w',6:'i'},{4:'w',5:'w',9:'r'}];
const KSP=[...KS,...KS.slice(4),{3:'w',8:'r'},{0:'r',1:'w',4:'w'},{0:'w',10:'r'},{0:'w',1:'i'},{0:'w',2:'w',8:'r'},{3:'w',4:'w',5:'w',9:'r'},{1:'w',2:'w',8:'r'},{2:'w',7:'w',9:'r'},{3:'b',8:'w'},{0:'w',7:'r'},{2:'w',5:'r'},{0:'r',4:'r',9:'p'},...KS.slice(0,4)];
const COL={r:RED,i:ICE,w:'#fff',b:BLUE,p:PINK};
let BLOCKS=[];const TY0=110,TY1=560,MAXW=960;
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
 const amp=cl(t/.5)*(1-cl((t-HOME0)/.4)),b=FIN.bob(t,BEAT*2,KEYT,.9*amp),sh=FIN.shake(t,SH);
 setCam(poseAt(t),(b.dx+sh.dx)*1,(b.dy+sh.dy)*1);
 M.setTransform(SC,0,0,SC,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';
 // baggrund: mørkt rum, kold dis
 const bg=M.createLinearGradient(0,0,0,H);bg.addColorStop(0,'#04050a');bg.addColorStop(.45,'#0b0f19');bg.addColorStop(1,'#05060a');M.fillStyle=bg;M.fillRect(0,0,W,H);
 const i=sceneIdx(t),home=t>=HOME0?eio(lin(t,HOME0,HOME1)):0;
 let S=sc(i,t);if(home>0){const O=sc(0,0);S={ps:O.ps.map(p=>({...p})),pr:O.pr,spot:O.spot,fade:home,old:S}}
 const spot=S.spot;
 // lyskegle fra oven
 {const s=P3(spot[0],0,spot[1]);M.save();M.globalCompositeOperation='screen';const g=M.createLinearGradient(s[0],0,s[0],s[1]);g.addColorStop(0,'rgba(255,240,215,0)');g.addColorStop(1,'rgba(255,236,205,.14)');M.fillStyle=g;M.beginPath();M.moveTo(s[0]-40,-20);M.lineTo(s[0]+40,-20);M.lineTo(s[0]+spot[2]*s[2]*.9,s[1]);M.lineTo(s[0]-spot[2]*s[2]*.9,s[1]);M.closePath();M.fill();
  const r=R(5);for(let j=0;j<70;j++){const ph=(r()+t/TOTAL*(1+Math.floor(r()*3)))%1,yy=ph*s[1],sp=(yy/s[1]),xx=s[0]+(r()-.5)*2*(40+spot[2]*s[2]*.9*sp)*.8;circ(M,xx,yy+Math.sin(TAU*(t/TOTAL*3+r()))*8,1+r()*2.2,`rgba(255,240,220,${.1+.25*r()})`)}M.restore()}
 board(M,t,spot);
 const drawSet=(S2,alP,alR)=>{M.save();const all=[];if(alP>0)for(const p of S2.ps)all.push({z:P3(p.x,0,p.z)[3],f:()=>{M.globalAlpha=alP;drawPiece(M,p,t)}});if(alR>0)for(const q of S2.pr){if(q.rays!=null)continue;const zz=q.top?-1e9:P3(.5,0,q.z??0)[3];all.push({z:zz,f:()=>{M.globalAlpha=alR;if(q.top){BILLMIN=760;BILLX=170}q.d(M);BILLMIN=0;BILLX=-1e9}})}
  if(alR>0)for(const q of S2.pr)if(q.rays!=null){const g=P3(K0[0],1.1,K0[1]);M.save();M.globalCompositeOperation='screen';M.translate(g[0],g[1]);for(let j=0;j<14;j++){M.rotate(TAU/14);const gg=M.createLinearGradient(0,0,0,-520);gg.addColorStop(0,`rgba(255,235,190,${.35*q.rays})`);gg.addColorStop(1,'rgba(255,235,190,0)');M.fillStyle=gg;M.beginPath();M.moveTo(-14,0);M.lineTo(14,0);M.lineTo(60,-520*q.rays);M.lineTo(-60,-520*q.rays);M.fill()}M.restore()}
  all.sort((a,b)=>b.z-a.z);all.forEach(o=>o.f());M.restore()};
 if(S.fade!=null){drawSet(S.old,0,1-S.fade);drawSet(S,1,S.fade)}else drawSet(S,1,1);
 // outro (kort med tegnede ikoner) foran brættet
 for(let j=0;j<3;j++){const k=lin(t,HV[j]-.03,HV[j]+.14);if(k<=0)continue;const out=lin(t,OUTX,OUTX+.12);M.save();M.translate(540+(1-eo(k))*-120+out*160,1290+j*150);M.rotate([-.02,.015,-.012][j]);const s=back(k)*(1-out*.1);M.scale(s,s);outroCard(M,j,cl(k*2)*(1-out));M.restore()}
 {const k=lin(t,HV[3]-.03,HV[3]+.14);if(k>0){const out=lin(t,OUTX,OUTX+.12);M.save();M.globalAlpha=cl(k*2)*(1-out);M.translate(540,1748);M.scale(back(k),back(k));RR(M,-300,-44,600,88,44,'#c8102e');T(M,'og ønsk det næste nummer',0,13,36,800,'#fff','center');M.restore()}}
 // tekst
 M.setTransform(SC,0,0,SC,(b.dx*.35+sh.dx*.3)*SC,(b.dy*.35+sh.dy*.3)*SC);drawText(t);
 M.setTransform(1,0,0,1,0,0);FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.045,.16,SC);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

// ================= forberedelse =================
const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2','400'],['Inter','fonts/inter-latin-600-normal.woff2','600'],['Inter','fonts/inter-latin-800-normal.woff2','800']];
const fontsP=Promise.all(FONTS.map(([fam,src,wt])=>{const f=new FontFace(fam,`url(${BASE}${src})`,{weight:wt});document.fonts.add(f);return f.load().catch(()=>null)}));
const ready=fontsP.then(()=>{VIG=FIN.vig(W*SC,H*SC);MARB=[mkMarble(3,'#0c0d12','#3a3f4d','rgba(90,100,130,.10)'),mkMarble(9,'#3a3d47','#8a8f9e','rgba(200,210,235,.10)')];layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.SkakScene=SkakScene})();
