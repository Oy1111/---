// NEON-SCENE — Noah Carter "winwin" som NEONGADEN (54,0 s = 36 takter, 160 BPM). Én scene-fil til neon.html (render.mjs)
// og Remotion (remotion/src/WinwinNeon.tsx). Kræver fin.js (FIN), winwin-tekst.js (WIN_LY) og assets/winwin-foto.js (WIN_FOTO).
//   const sc=NeonScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Idé: hele sangen er ÉN lang, våd Nørrebro-gade om natten. Kameraet glider fra facade til facade (whip-pan med bevægelses-
// slør), og hver linje TÆNDER et neonskilt, der viser ordet bogstaveligt:
//   ÅBEN-skiltet tænder på "åbner" + et neon-øje om thumbnail-plakaten, INDSTILLING: LET · SVÆR · WIN-WIN,
//   neon-seng + "Tak" med glorie + OK, to "?" + bølgelængde + kompas, radio med frekvens-buer + gruppen hvor den 4. dør ud,
//   fodgængerlyset (grøn på "hallo", rød på "vent") + brikken der ikke passer, ↻ RESIDENT + sandkassen, kæmpe B.O + podiet,
//   studenterhuen der lander, ¡Órale! + flyrute DK → MX, batteri der løber tør + neonlæber om mund-plakaten der gaber,
//   Noahs ark i guldramme + Dannebrog, boksehandsker med POW, 2200 + figuren der lyser op fra gulv til top,
//   nødudgangsskiltet + døren der åbner + festen, KR-mønten der dør på "penge", vækkeur + lyn + POWER, øjet igen + WIN-WIN
//   med pærer, og til sidst en biograf-markise med titlen og outro-skiltene.
// Lys: rørene har glas (slukket) og hvidglødende kerne med farvet kant (tændt); bloom i kvart opløsning med 3 blur-radier
// lyser muren op; den våde gade spejler skiltene med krusninger; regn med parallakse; korn + vignet.
// Teksten er selv neon: hele linjen står som slukkede glasrør og tænder ord for ord, nøgleord i egen farve, småord i skrift.
// LOOPER: til sidst glider kameraet videre til den første facade (gaden er cirkulær), hvor alt igen er slukket = frame 0.
// INGEN SFX: lyden er kun sangen. Brugerens eget vandmærke RAPFRADK er med.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const hex=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16));
const mixW=(c,a)=>'rgb('+hex(c).map(v=>Math.round(v+(255-v)*a)).join(',')+')';
const C={pink:'#ff3ea5',cyan:'#2ee6ff',yel:'#ffd23a',grn:'#39ff88',org:'#ff8a2a',red:'#ff2a3c',vio:'#b46bff',blu:'#3a7bff',wht:'#fff1e6',warm:'#ffb35a'};
const GLASS='#35323e';

function NeonScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: 144 beats = 36 takter = 1620 frames. Video-tid 0 = sang 29,823 (lige før downbeat 29,873), beat-fase B0.
const W=1080,H=1920,BPM=160.003,BEAT=60/BPM,B0=.05,TOTAL=1620/30;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');
const LY=window.WIN_LY||[];const R=FIN.R,mk=FIN.mk;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:99;
const HV=[51.30,51.55,51.80,52.05],OUTX=53.29,PAN0=53.36,PAN1=53.86,GY=1555;
const P=[0,3.05,6.05,9.05,12.05,15.05,18.05,21.05,24.05,27.05,30.05,33.05,36.05,39.05,42.05,45.05,48.05,51.05];
let X=M,G=null,GL,GLX,GT,GTX,GB,GBX,TMP,TMPX,RF,RFX,BRICK,STREET,VIG,EYE=null,LIPS=null,STEP=0,TN=0,RAIN=[];

// ================= neon-byggeklodser =================
// tænding: flimrer to gange og står så fast; slukning (off) sputter og dør
const IGN=[1,0,.85,0,0,1,.55,1];
function on(lt,t0,off){if(lt<t0)return 0;const f=Math.floor((lt-t0)*30+1e-4);let k=f<IGN.length?IGN[f]:1;
 if(off!=null&&lt>=off){const g=Math.floor((lt-off)*30+1e-4);k*=g<6?[.45,1,0,.7,0,.2][g]:0}return k}
function rr(c,x,y,w,h,r){c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
// sti-bygger: ['M',x,y] ['L',x,y] ['Q',cx,cy,x,y] ['C',..] ['A',x,y,r,a0,a1,ccw] ['O',x,y,r] ['E',x,y,rx,ry] ['R',x,y,w,h,r] ['Z']
function pth(...S){return c=>{c.beginPath();for(const s of S){const[o,...a]=s;
 if(o==='M')c.moveTo(a[0],a[1]);else if(o==='L')c.lineTo(a[0],a[1]);else if(o==='Q')c.quadraticCurveTo(a[0],a[1],a[2],a[3]);else if(o==='C')c.bezierCurveTo(a[0],a[1],a[2],a[3],a[4],a[5]);
 else if(o==='A'){c.moveTo(a[0]+Math.cos(a[3])*a[2],a[1]+Math.sin(a[3])*a[2]);c.arc(a[0],a[1],a[2],a[3],a[4],!!a[5])}
 else if(o==='O'){c.moveTo(a[0]+a[2],a[1]);c.arc(a[0],a[1],a[2],0,TAU)}else if(o==='E'){c.moveTo(a[0]+a[2],a[1]);c.ellipse(a[0],a[1],a[2],a[3],0,0,TAU)}
 else if(o==='R')rr(c,a[0],a[1],a[2],a[3],a[4]);else if(o==='Z')c.closePath()}}}
const poly=(pts,close)=>c=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));if(close)c.closePath()};
// sti med egen transformation (flyt/drej/skalér kun stien)
const xf=(fn,tx,ty,rot=0,sx=1,sy=sx)=>c=>{c.save();c.translate(tx,ty);c.rotate(rot);c.scale(sx,sy);fn(c);c.restore()};
// neonrør: glas (slukket) + farvet kant og hvidglødende kerne (tændt) + bloom i glødlaget
function tube(fn,col,k,w=10,o={}){const ga=X.globalAlpha;X.save();X.lineCap='round';X.lineJoin='round';
 if(!o.noglass){fn(X);X.strokeStyle=GLASS;X.lineWidth=w;X.stroke();X.strokeStyle='rgba(255,255,255,.10)';X.lineWidth=w*.3;X.stroke()}
 if(k>0){fn(X);X.globalAlpha=ga*k*.26;X.strokeStyle=col;X.lineWidth=w*2.6;X.stroke();X.globalAlpha=ga*k;X.lineWidth=w*1.12;X.stroke();X.strokeStyle=mixW(col,.8);X.lineWidth=w*.46;X.stroke();
  G.save();G.lineCap='round';G.lineJoin='round';G.globalAlpha=ga*k;fn(G);G.strokeStyle=col;G.lineWidth=w*2.4;G.stroke();G.restore()}
 X.restore()}
// lyskasse/lysflade: fyld + glød
function lightFill(fn,col,k,core,gk=1){if(k<=0)return;const ga=X.globalAlpha;X.save();X.globalAlpha=ga*k;fn(X);X.fillStyle=core||col;X.fill();X.restore();if(gk>0){G.save();G.globalAlpha=ga*k*gk;fn(G);G.fillStyle=col;G.fill();G.restore()}}
const FT={T:'Tilt',S:'Neond',A:'Anton'};
// neontekst (Tilt Neon = enstregs-rør, Neonderthaw = neon-skrift)
function ntext(txt,x,y,size,col,k,o={}){const font=`${size}px ${FT[o.f||'T']}`,al=o.al||'center',ga=X.globalAlpha;X.save();X.font=font;X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';
 if(!o.noglass){X.fillStyle=GLASS;X.fillText(txt,x,y);X.strokeStyle='rgba(255,255,255,.08)';X.lineWidth=1.5;X.strokeText(txt,x,y)}
 if(k>0){X.globalAlpha=ga*k*.3;X.strokeStyle=col;X.lineWidth=size*.09;X.strokeText(txt,x,y);X.globalAlpha=ga*k;X.lineWidth=size*.035;X.strokeText(txt,x,y);X.fillStyle=mixW(col,.82);X.fillText(txt,x,y);
  const gc=o.gc||col;G.save();G.font=font;G.textAlign=al;G.textBaseline='alphabetic';G.lineJoin='round';G.globalAlpha=ga*k*(o.gk??1);G.fillStyle=gc;G.strokeStyle=gc;G.lineWidth=Math.min(size*.1,13);G.strokeText(txt,x,y);G.fillText(txt,x,y);G.restore()}
 X.restore()}
function both(f){X.save();G.save();f(X);f(G)}
function unboth(){X.restore();G.restore()}
const beatPh=(lt,div=1)=>Math.floor((lt-B0)/(BEAT/div)+1e-4);
function dots(fn,n,col,k,ph,r=7){for(let i=0;i<n;i++){const[x,y]=fn(i/(n-1));const lit=k>0&&((i+ph)%3===0);tube(pth(['O',x,y,r*.4]),lit?col:'#6b5a3a',lit?k:(k>0?.35*k:0),r)}}

// ================= facaden (mur, vinduer, butik, fortov) =================
function poster(img,x,y,w,h,rot,light,o={}){X.save();X.translate(x+w/2,y+h/2);X.rotate(rot);
 X.fillStyle='#cfc8bb';X.fillRect(-w/2-14,-h/2-14,w+28,h+28);
 if(img){if(o.gape){const g=o.gape,iw=img.width,ih=img.height;X.save();X.beginPath();X.rect(-w/2,-h/2,w,h);X.clip();X.fillStyle='#0a0608';X.fillRect(-w/2,-h/2,w,h);
   if(g>0){X.fillStyle='#5a0d16';X.beginPath();X.ellipse(0,g*.25,w*.22,g*.35,0,0,TAU);X.fill()}
   X.drawImage(img,0,0,iw,ih/2,-w/2,-h/2-g/2,w,h/2);X.drawImage(img,0,ih/2,iw,ih/2,-w/2,g/2,w,h/2);X.restore()}
  else X.drawImage(img,-w/2,-h/2,w,h)}
 const r=R(Math.round(x*3+y));X.globalAlpha=.07;for(let k=0;k<7;k++){X.strokeStyle=k%2?'#fff':'#000';X.lineWidth=2;X.beginPath();const yy=-h/2+r()*h;X.moveTo(-w/2-14,yy);X.lineTo(w/2+14,yy+(r()-.5)*50);X.stroke()}X.globalAlpha=1;
 X.fillStyle='#141013';X.beginPath();X.moveTo(w/2+15,-h/2-15);X.lineTo(w/2-34,-h/2-15);X.lineTo(w/2+15,-h/2+44);X.fill();
 X.fillStyle=`rgba(6,5,12,${(1-light)*.84})`;X.fillRect(-w/2-15,-h/2-15,w+30,h+30);X.restore()}
function winGlass(x,y,w,h,seed){X.fillStyle='#0b0b0f';X.fillRect(x-12,y-12,w+24,h+24);const g=X.createLinearGradient(0,y,0,y+h);g.addColorStop(0,'#0a0d16');g.addColorStop(1,'#141725');X.fillStyle=g;X.fillRect(x,y,w,h);
 X.save();X.beginPath();X.rect(x,y,w,h);X.clip();const r=R(seed);const cols=['#ff3ea5','#2ee6ff','#ffb35a','#ffd23a','#b46bff'];
 for(let i=0;i<7;i++){const bx=x+r()*w,by=y+r()*h,br=14+r()*34;X.globalAlpha=.07+r()*.07;X.fillStyle=cols[i%5];X.beginPath();X.arc(bx,by,br,0,TAU);X.fill()}
 X.globalAlpha=.05;X.fillStyle='#a8b8ff';X.beginPath();X.moveTo(x+w*.18,y);X.lineTo(x+w*.32,y);X.lineTo(x+w*.12,y+h);X.lineTo(x,y+h);X.fill();X.restore()}
function door(x,y,w,h,light=0){X.fillStyle='#0c0c10';X.fillRect(x-12,y-12,w+24,h+12);
 if(light>0){lightFill(pth(['R',x,y,w,h,2]),'#ffd9a0',light,'#ffe9c8',.3);G.save();G.globalAlpha=light*.16;G.fillStyle='#ffd9a0';G.beginPath();G.moveTo(x,GY);G.lineTo(x+w,GY);G.lineTo(x+w+160,H);G.lineTo(x-160,H);G.fill();G.restore();
  X.fillStyle='#17151a';X.fillRect(x,y,26,h)}
 else{X.fillStyle='#17161c';X.fillRect(x,y,w,h);winGlass(x+26,y+24,w-52,h*.48,x+y);X.fillStyle='#2b2a31';X.fillRect(x+w-46,y+h*.6,10,52)}}
function shop(type,i,o={}){X.fillStyle='#111115';X.fillRect(30,1180,1050,58);X.fillStyle='rgba(255,255,255,.05)';X.fillRect(30,1180,1050,3);
 const dl=o.doorLight||0;
 if(type==='A'){winGlass(70,1258,630,285,i*31+1);door(760,1240,240,315,dl)}
 else if(type==='B'){door(80,1240,240,315,dl);winGlass(380,1258,630,285,i*31+2)}
 else if(type==='C'){winGlass(70,1258,280,285,i*31+3);door(410,1226,260,329,dl);winGlass(730,1258,280,285,i*31+4)}
 else winGlass(70,1258,940,285,i*31+5);
 if(o.shutter){const sh=o.shutter;X.fillStyle='#24232a';X.fillRect(58,1246,654,sh);X.fillStyle='rgba(0,0,0,.45)';for(let y=1252;y<1246+sh;y+=14)X.fillRect(58,y,654,3)}
 X.fillStyle='#1d1c22';X.fillRect(30,1543,1050,12)}
function upper(i){const r=R(i*17+3);[[150,120],[640,120]].forEach(([x,y],j)=>{const lit=r()<.5;X.fillStyle='#17151b';X.fillRect(x-16,y-16,322,452);
 if(lit){const g=X.createLinearGradient(0,y,0,y+420);g.addColorStop(0,'#38261a');g.addColorStop(1,'#1c130d');X.fillStyle=g;X.fillRect(x,y,290,420);X.fillStyle='#1a120c';X.fillRect(x,y,50,420);X.fillRect(x+240,y,50,420);
  X.fillStyle='rgba(20,12,8,.55)';for(let yy=y+14;yy<y+420;yy+=22)X.fillRect(x+50,yy,190,7);G.save();G.globalAlpha=.08;G.fillStyle=C.warm;G.fillRect(x,y,290,420);G.restore()}
 else{X.fillStyle='#0b0e17';X.fillRect(x,y,290,420)}
 X.fillStyle='#17151b';X.fillRect(x+140,y,10,420);X.fillRect(x,y+200,290,10);X.fillStyle='#2a2830';X.fillRect(x-26,y+420,342,18)})}
function base(i,cfg){X.drawImage(BRICK,((i*377)%1080)*SC,0,1080*SC,1600*SC,0,-40,1080,1600);upper(i);
 X.fillStyle='#141418';X.fillRect(0,-40,30,GY+40);X.fillStyle='rgba(255,255,255,.06)';X.fillRect(6,-40,4,GY+40);for(let y=60;y<GY;y+=330){X.fillStyle='#202026';X.fillRect(-6,y,42,14)}
 shop(cfg.s,i,cfg);X.drawImage(STREET,0,0,1080*SC,400*SC,0,GY,1080,400)}

// ================= facaderne (én pr. scene) =================
const S={};
// 0: ÅBEN + øje-plakaten + INDSTILLING (også loop-starten)
S[0]=(lt,li=0)=>{const w=k=>WT(li,k);const kL=on(lt,w(2)),kE=on(lt,w(4));
 poster(EYE,95,700,890,265,-.012,.2+.72*Math.max(kE,kL*.45));
 const cy=832,q=(s,a)=>[(1-s)*(1-s)*40+2*(1-s)*s*540+s*s*1040,(1-s)*(1-s)*cy+2*(1-s)*s*(cy+a)+s*s*cy];
 tube(pth(['M',40,cy],['Q',540,cy+300,1040,cy]),C.cyan,kL,12);tube(pth(['M',40,cy],['Q',540,cy-300,1040,cy]),C.cyan,kE,12);
 const lash=c=>{c.beginPath();for(let j=1;j<10;j++){const s=j/10,[x,y]=q(s,-300);c.moveTo(x,y-10);c.lineTo(x+(s-.5)*70,y-62)}};tube(lash,C.cyan,kE,8);
 const t6=w(6),t7=w(7);
 const kLet=lt<t6+.26?on(lt,t6):0,kSv=lt>=t6+.26&&lt<t7?on(lt,t6+.26):0,kWW=on(lt,t7);
 ntext('LET',190,1140,74,C.wht,kLet);ntext('SVÆR',410,1140,74,C.wht,kSv);ntext('WIN-WIN',780,1148,96,C.yel,kWW);
 const ax=kWW>0?780:kSv>0?410:190,ak=Math.max(kLet,kSv,kWW);tube(pth(['M',ax-26,1192],['L',ax,1168],['L',ax+26,1192]),C.pink,ak,8,{noglass:ak<=0});
 X.strokeStyle='#2a2a30';X.lineWidth=4;X.beginPath();X.moveTo(190,1258);X.lineTo(170,1300);X.moveTo(560,1258);X.lineTo(580,1300);X.stroke();
 tube(pth(['R',150,1300,450,190,26]),C.blu,kL,10);ntext('ÅBEN',375,1450,130,C.red,kL)};
// 1: tilbage i seng (neon-seng) + "Tak" med glorie + OK
S[1]=lt=>{const w=k=>WT(1,k),v=k=>WT(2,k);
 const n=12;for(let i=0;i<n;i++){const s=i/(n-1),x=lerp(1000,640,s),y=760-Math.sin(s*PI)*70+s*40;tube(pth(['O',x,y,4]),C.cyan,on(lt,lerp(w(3),w(5),s)),8)}
 const kB=on(lt,w(5));
 tube(pth(['M',180,760],['L',180,1020],['M',180,935],['L',640,935],['M',640,880],['L',640,1020],['M',180,1020],['L',640,1020],['R',205,880,110,45,20],['M',325,935],['Q',420,860,500,905],['Q',570,945,640,905]),C.pink,kB,11);
 ntext('Z',700,800,60,C.cyan,kB>0?on(lt,w(5)+.3):0,{noglass:true});ntext('z',745,760,44,C.cyan,kB>0?on(lt,w(5)+.5):0,{noglass:true});
 const kT=on(lt,v(2)),kG=on(lt,v(4));ntext('Tak',840,1110,190,C.yel,kT,{f:'S'});
 tube(pth(['E',840,860,95,24]),C.yel,kG,9);for(let j=0;j<7;j++){const a=PI+.25+j*(PI-.5)/6;tube(pth(['M',840+Math.cos(a)*125,860+Math.sin(a)*45],['L',840+Math.cos(a)*175,860+Math.sin(a)*70]),C.yel,kG>0?on(lt,v(4)+.05*j):0,7)}
 const kO=on(lt,v(6));ntext('OK',640,1470,150,C.grn,kO);tube(pth(['M',820,1400],['L',860,1440],['L',940,1350]),C.grn,kO,11)};
// 2: hvor er vi henne? + bølgelængde + kompas
S[2]=lt=>{const w=(l,k)=>WT(l,k);
 ntext('?',170,920,230,C.pink,on(lt,w(3,2)));ntext('?',910,920,230,C.cyan,on(lt,w(3,5)));
 const cx=540,cy=860,kc=on(lt,w(4,1));tube(pth(['O',cx,cy,150]),C.wht,kc,10);tube(pth(['O',cx,cy,118]),C.wht,kc*.6,5);
 for(let j=0;j<8;j++){const a=j*PI/4;tube(pth(['M',cx+Math.cos(a)*128,cy+Math.sin(a)*128],['L',cx+Math.cos(a)*(j%2?140:146),cy+Math.sin(a)*(j%2?140:146)]),C.wht,kc,5)}
 [['N',0,-1],['S',0,1],['V',-1,0],['Ø',1,0]].forEach(([s,dx,dy])=>ntext(s,cx+dx*188,cy+dy*188+16,42,s==='N'?C.red:C.wht,kc));
 const needle=a=>pth(['M',cx+Math.cos(a)*112,cy+Math.sin(a)*112],['L',cx+Math.cos(a+PI/2)*16,cy+Math.sin(a+PI/2)*16],['L',cx-Math.cos(a)*80,cy-Math.sin(a)*80],['L',cx-Math.cos(a+PI/2)*16,cy-Math.sin(a+PI/2)*16],['Z']);
 const lock=w(4,2),aL=-.95;if(lt>=w(4,1)&&lt<lock){const A=[-2.4,-.1,1.7,2.9],j=beatPh(lt,4)%4;tube(needle(A[j]),C.red,kc,7,{noglass:true})}
 tube(needle(aL),C.red,lt>=lock?on(lt,lock):0,7);
 const k0=w(4,0),N=18;for(let j=0;j<N;j++){const x0=30+j*58,f=x=>[x,1105+Math.sin((x-30)/180*TAU)*40];const pts=[];for(let s=0;s<=6;s++)pts.push(f(x0+58*s/6));
  const k=on(lt,k0+j*.022),tw=.55+.45*Math.sin(lt*9-j*.8);tube(poly(pts),C.cyan,k*tw,9)}};
// 3: radio (indadvendt, frekvens) + gruppen hvor den 4. dør ud
S[3]=lt=>{const w=(l,k)=>WT(l,k);const kR=on(lt,w(5,0)),kF=on(lt,w(5,2));
 tube(pth(['R',330,770,420,230,40],['O',440,885,70],['O',440,885,26],['R',540,820,170,60,10],['O',590,935,18],['O',670,935,18],['M',700,770],['L',800,680]),C.org,kR,10);
 ntext('FM 104.2',625,864,30,C.grn,kF);
 const ph=beatPh(lt,2)%4;for(let j=1;j<=3;j++){const k=kF>0&&ph>=j?kF:0;tube(pth(['A',760,885,40+j*44,-.6,.6]),C.org,k,8);tube(pth(['A',320,885,40+j*44,PI-.6,PI+.6]),C.org,k,8)}
 const cols=[C.pink,C.grn,C.cyan,C.wht],tA=[w(6,1),w(6,2),w(6,3),w(6,4)];
 for(let i=0;i<4;i++){const x=150+i*140;const k=i<3?on(lt,tA[i]):on(lt,tA[3],w(6,6));tube(pth(['O',x,1345,36],['A',x,1475,78,PI+.15,TAU-.15]),cols[i],k,9)}
 const kX=on(lt,w(6,6));tube(pth(['M',510,1290],['L',630,1500],['M',630,1290],['L',510,1500]),C.red,kX,12,{noglass:kX<=0})};
// 4: fodgængerlyset (hallo = grøn, vent = rød) + brikken der ikke passer
function standMan(c){c.beginPath();c.arc(0,-46,12,0,TAU);rr(c,-14,-30,28,50,6);rr(c,-13,18,11,44,4);rr(c,2,18,11,44,4);rr(c,-23,-28,8,42,4);rr(c,15,-28,8,42,4)}
function walkMan(c){c.beginPath();c.arc(6,-48,12,0,TAU);c.moveTo(-8,-33);c.lineTo(14,-33);c.lineTo(16,12);c.lineTo(-6,12);c.closePath();c.moveTo(-6,8);c.lineTo(-28,58);c.lineTo(-16,62);c.lineTo(4,24);c.lineTo(18,62);c.lineTo(30,56);c.lineTo(14,8);c.closePath();
 c.moveTo(-6,-28);c.lineTo(-26,4);c.lineTo(-18,8);c.lineTo(2,-18);c.closePath();c.moveTo(12,-28);c.lineTo(30,0);c.lineTo(24,6);c.lineTo(8,-16);c.closePath()}
S[4]=lt=>{const w=(l,k)=>WT(l,k);const h1=w(7,0),v1=w(7,1),h2=w(7,2),v2=w(7,3);
 const green=(lt>=h1&&lt<v1)||(lt>=h2&&lt<v2),red=!green;
 X.fillStyle='#0e0e12';X.fillRect(738,1230,26,GY-1230);X.fillStyle='rgba(255,255,255,.05)';X.fillRect(742,1230,4,GY-1230);
 X.fillStyle='#0c0c0f';X.beginPath();rr(X,600,690,300,560,24);X.fill();X.beginPath();rr(X,600,690,300,560,24);X.strokeStyle='#2a2930';X.lineWidth=5;X.stroke();
 [[835,'#1c0a0d'],[1105,'#0a170f']].forEach(([y,c2])=>{X.fillStyle=c2;X.beginPath();X.arc(750,y,118,0,TAU);X.fill();X.fillStyle='#08080a';X.beginPath();X.moveTo(620,y-128);X.lineTo(880,y-128);X.lineTo(860,y-100);X.lineTo(640,y-100);X.fill()});
 const kR=red?(lt<h1?1:on(lt,lt>=v2?v2:v1)):0,kG=green?on(lt,lt>=h2?h2:h1):0;
 X.fillStyle='rgba(70,60,70,.45)';X.save();X.translate(750,845);X.scale(2.1,2.1);standMan(X);X.fill();X.restore();X.save();X.translate(750,1112);X.scale(1.9,1.9);walkMan(X);X.fill();X.restore();
 lightFill(xf(standMan,750,845,0,2.1),C.red,kR,'#ffc2c2');lightFill(xf(walkMan,750,1112,0,1.9),C.grn,kG,'#d2ffe0');
 const kH=on(lt,w(8,0)-.1);tube(pth(['O',230,880,100]),C.wht,kH,10);tube(pth(['O',230,880,84]),C.wht,kH*.35,5);
 const xs=[-60,30,100,160,230],tt=[w(8,0),w(8,1),w(8,2),w(8,5),w(8,6)];let j=-1;tt.forEach((t0,i)=>{if(lt>=t0)j=i});
 const bad=lt>=w(8,7);if(j>=0){const cx=bad?150:xs[j];tube(pth(['R',cx-80,800,160,160,6]),C.pink,on(lt,w(8,0)),11,{noglass:true})}
 for(let i=0;i<3;i++){const x=110+i*55;tube(pth(['M',x,1040],['L',x+26,1070],['L',x,1100]),C.yel,lt>=w(8,0)&&lt<w(8,6)?((beatPh(lt,4)+3-i)%3===0?1:.3):0,8,{noglass:true})}
 const kX=on(lt,w(8,7));tube(pth(['M',150,800],['L',310,960],['M',310,800],['L',150,960]),C.red,kX,13,{noglass:kX<=0})};
// 5: ↻ recidiv + RESIDENT + sandkassen
S[5]=lt=>{const w=(l,k)=>WT(l,k);const k0=on(lt,w(9,0)),rot=beatPh(lt,2)%8;
 for(let j=0;j<8;j++){const a0=-.9+j*(TAU-1.1)/8,a1=a0+(TAU-1.1)/8-.06;tube(pth(['A',300,860,110,a0,a1]),C.org,k0*(j===rot?1:.55),11)}
 tube(pth(['M',300+Math.cos(-.9)*110-30,860+Math.sin(-.9)*110-18],['L',300+Math.cos(-.9)*110,860+Math.sin(-.9)*110],['L',300+Math.cos(-.9)*110+8,860+Math.sin(-.9)*110-38]),C.org,k0,11);
 const kRs=on(lt,w(9,1));tube(pth(['M',620,800],['L',700,740],['L',780,800],['M',635,790],['L',635,850],['L',765,850],['L',765,790]),C.wht,kRs,8);ntext('RESIDENT',700,940,72,C.wht,kRs);
 lightFill(pth(['R',705,1290,30,90,4]),'#cfe0ff',kRs*.8,'#eef4ff');
 tube(pth(['M',230,1060],['L',250,1170],['L',350,1170],['L',370,1060],['Z'],['A',300,1060,70,PI,TAU]),C.org,on(lt,w(10,0)),9);
 tube(pth(['M',800,1000],['L',860,1140],['M',845,1135],['L',875,1170],['L',905,1120],['Z']),C.cyan,on(lt,w(10,2)),9);
 const kC=on(lt,w(10,4));tube(pth(['M',450,1180],['L',450,1080],['L',480,1080],['L',480,1100],['L',505,1100],['L',505,1080],['L',540,1040],['L',575,1080],['L',575,1100],['L',600,1100],['L',600,1080],['L',630,1080],['L',630,1180],['Z'],['M',540,1040],['L',540,990],['L',580,1003],['L',540,1016]),C.yel,kC,9)};
// 6: B.O, ah + podiet (forrest i klassen)
S[6]=lt=>{const w=(l,k)=>WT(l,k);const k1=on(lt,w(11,0)),k2=on(lt,w(11,2));
 if(lt<w(11,2))ntext('B.O',540,1080,330,C.red,k1);else ntext('B.O',540,1080,330,C.blu,k2);
 ntext('AH',180,780,80,C.pink,on(lt,w(11,1)));ntext('AH',900,780,80,C.cyan,on(lt,w(11,3)));
 const B=[[440,1440,2],[610,1395,1],[780,1470,3]],tH=[w(12,1),w(12,2),w(12,2)+.1];
 B.forEach(([x,y,n],i)=>{const k=on(lt,w(12,0));tube(pth(['R',x,y,160,1540-y,6]),C.wht,k,8);ntext(String(n),x+80,y+(n===1?100:70),n===1?80:60,n===1?C.yel:C.wht,n===1?on(lt,w(12,4)):k);
  const hk=on(lt,tH[i]);tube(pth(['O',x+80,y-68,22],['A',x+80,y-2,46,PI+.2,TAU-.2]),[C.cyan,C.pink,C.grn][i],hk,8)});
 const kS=on(lt,w(12,4));tube(pth(['M',690,1250],['L',700,1278],['L',730,1280],['L',706,1298],['L',716,1326],['L',690,1310],['L',664,1326],['L',674,1298],['L',650,1280],['L',680,1278],['Z']),C.yel,kS,7);
 const kK=on(lt,w(12,6));for(let j=0;j<10;j++){const a=j/10*TAU;tube(pth(['M',690+Math.cos(a)*70,1290+Math.sin(a)*70],['L',690+Math.cos(a)*105,1290+Math.sin(a)*105]),C.yel,kK*(j%2?.6:1),6,{noglass:true})}};
// 7: studenterhuen der lander + PASSER
function capPath(c){c.beginPath();c.moveTo(330,900);c.quadraticCurveTo(340,755,540,748);c.quadraticCurveTo(740,755,750,900)}
S[7]=lt=>{const w=(l,k)=>WT(l,k);const kS=on(lt,w(13,5)),ht=w(14,4),ps=w(14,5);
 ntext('!!',930,800,110,C.yel,lt>=w(13,2)&&lt<w(13,2)+.6?(beatPh(lt,4)%2?1:.4):0,{noglass:true});
 const yo=lt<ht?-30:lt<ps?-12:44,ksc=lt>=ps?.86:1;
 both(c=>{c.translate(540,880+yo);c.scale(ksc,ksc);c.translate(-540,-880)});
 tube(capPath,C.wht,kS,11);tube(pth(['R',330,900,420,55,10]),C.red,kS,10);tube(pth(['M',345,962],['Q',540,1030,735,962]),C.blu,kS,10);tube(pth(['O',540,928,17]),C.yel,kS,7);unboth();
 const kH=on(lt,ht);tube(pth(['M',420,1000],['Q',410,1170,540,1190],['Q',670,1170,660,1000],['M',490,1060],['L',490,1075],['M',590,1060],['L',590,1075],['M',500,1120],['Q',540,1150,580,1120]),C.org,kH,9);
 const kP=on(lt,ps);ntext('PASSER',600,1460,120,C.grn,kP);tube(pth(['M',150,1410],['L',200,1460],['L',290,1350]),C.grn,kP,12)};
// 8: ¡Órale! + flyruten DK -> MX
S[8]=lt=>{const w=(l,k)=>WT(l,k);const k1=on(lt,w(15,0)),k2=on(lt,w(15,1));
 ntext('¡Órale!',540,950,230,lt>=w(15,1)?C.org:C.pink,lt>=w(15,1)?k2:k1,{f:'S'});
 if(lt>=w(15,1))for(let j=0;j<4;j++){const[x,y]=[[180,760],[900,770],[220,990],[870,1000]][j];const s=(beatPh(lt,2)+j)%2?22:34;tube(pth(['M',x-s,y],['L',x+s,y],['M',x,y-s],['L',x,y+s]),C.yel,k2,6,{noglass:true})}
 const a=[900,1105],b=[180,1105],q=s=>[(1-s)*(1-s)*a[0]+2*(1-s)*s*540+s*s*b[0],(1-s)*(1-s)*a[1]+2*(1-s)*s*1000+s*s*b[1]];
 ntext('DK',a[0],a[1]+60,60,C.wht,on(lt,w(16,0)-.1));ntext('MX',b[0],b[1]+60,60,C.wht,on(lt,w(16,4)));
 const pr=lin(lt,w(16,0),w(16,4));for(let j=0;j<14;j++){const s=(j+.5)/14,[x,y]=q(s);tube(pth(['O',x,y,3]),C.cyan,pr>=s?1:0,9)}
 if(pr>0&&pr<1){const s=Math.floor(pr*7)/7,[x,y]=q(s),[x2,y2]=q(Math.min(1,s+.02)),ang=Math.atan2(y2-y,x2-x);tube(xf(pth(['M',-40,0],['L',40,0],['M',5,0],['L',-15,-36],['M',5,0],['L',-15,36],['M',-34,0],['L',-44,-16],['M',-34,0],['L',-44,16]),x,y-40,ang),C.wht,1,7,{noglass:true})}
 const kM=on(lt,w(16,4));tube(pth(['M',180,1080],['C',120,1010,140,960,180,960],['C',220,960,240,1010,180,1080],['O',180,995,14]),C.red,kM,9)};
// 9: batteri der løber tør + måne + neonlæber om mund-plakaten der gaber
S[9]=lt=>{const w=(l,k)=>WT(l,k);const t1=w(17,2),t2=w(17,5),gb=w(18,5);
 tube(pth(['R',160,690,240,105,14],['R',402,723,20,40,4]),C.wht,1,8);const lvl=lt<t1?4:lt<t2?2:1,cc=lvl>3?C.grn:lvl>1?C.yel:C.red;
 for(let j=0;j<4;j++){const k=j<lvl?(lvl===1?(beatPh(lt,2)%2?1:.25):1):0;lightFill(pth(['R',178+j*55,707,44,71,5]),cc,k)}
 tube(pth(['A',800,740,70,-2.1,2.1],['A',846,740,58,1.75,-1.75,true]),C.yel,1,9);
 const kz=lt>=t1?1:0;['Z','z','z'].forEach((s,j)=>ntext(s,880+j*42,722-j*40,[58,46,36][j],C.cyan,kz*((beatPh(lt,2)+j)%3===0?1:.35),{noglass:true}));
 const g=eo(lin(lt,gb,gb+.3)),kl=on(lt,w(18,0));poster(LIPS,230,895,620,329,.01,.3+.65*kl);
 const u=-40*g,d=95*g;tube(pth(['M',160,1060],['Q',290,850+u,470,872+u],['Q',540,900+u,610,872+u],['Q',790,850+u,920,1060],['Q',790,1285+d,540,1285+d],['Q',290,1285+d,160,1060]),C.red,kl,12);
 if(g>0)tube(pth(['M',200,1060],['Q',540,1000+u*.4,880,1060],['M',200,1060],['Q',540,1120+d*.4,880,1060]),C.pink,on(lt,gb),7,{noglass:true});
 ntext('Z',955,1170,64,C.cyan,lt>=gb?on(lt,gb+.2):0,{noglass:true})};
// 10: Noahs ark i guldramme + folk + Dannebrog
S[10]=lt=>{const w=(l,k)=>WT(l,k);const kA=on(lt,w(19,0)),kG=on(lt,w(19,1)),kF=on(lt,w(19,3));
 tube(pth(['M',290,1000],['L',790,1000],['L',730,1085],['L',350,1085],['Z'],['R',410,905,260,95,8]),C.org,kA,10);tube(pth(['M',390,905],['L',540,848],['L',690,905]),C.red,kA,10);
 tube(pth(['M',470,905],['L',455,790],['L',480,780],['M',520,905],['L',512,810],['L',536,800]),C.yel,kG,8);tube(pth(['O',600,950,18],['O',650,950,18]),C.cyan,kA,6);
 for(let j=0;j<2;j++){const y=1120+j*34,pts=[];for(let x=250;x<=830;x+=10)pts.push([x,y+Math.sin(x/40+lt*6+j*2)*8]);tube(poly(pts),C.blu,kA*.85,7)}
 tube(pth(['R',195,745,690,435,12],['R',222,772,636,381,6]),C.yel,kF,9);for(const[x,y]of[[195,745],[885,745],[195,1180],[885,1180]])tube(pth(['O',x,y,16]),C.yel,kF,7);
 const kD=on(lt,w(20,6)),wv=beatPh(lt,2)%2;
 for(let i=0;i<4;i++){const x=710+i*90;tube(pth(['O',x,1400,20],['A',x,1475,42,PI+.2,TAU-.2]),C.wht,on(lt,w(20,0)+i*.05)*(kD>0?.45:1),6);ntext('?',x,1352,46,C.pink,lt>=w(20,2)&&lt<w(20,6)&&i%2===0?on(lt,w(20,2)):0,{noglass:true})}
 const wq=wv?-16:16,fl=c=>{c.beginPath();c.moveTo(120,1262);c.quadraticCurveTo(345,1262+wq,570,1262);c.lineTo(570,1512);c.quadraticCurveTo(345,1512+wq,120,1512);c.closePath()};
 X.strokeStyle='#2a2930';X.lineWidth=8;X.beginPath();X.moveTo(110,1240);X.lineTo(110,1540);X.stroke();
 lightFill(fl,C.red,kD*.6,'rgba(255,50,64,.55)',.6);tube(fl,C.red,kD,10);tube(pth(['M',260,1262+wq*.35],['L',260,1512+wq*.35],['M',120,1387],['Q',345,1387+wq,570,1387]),C.wht,kD,16)};
// 11: boksehandsker + jab-jab-jab + POW
function glove(c){c.beginPath();rr(c,-50,-112,100,56,10);c.moveTo(-60,-56);c.bezierCurveTo(-112,-20,-102,92,-30,116);c.bezierCurveTo(10,130,62,116,76,70);c.bezierCurveTo(96,20,86,-30,60,-56);c.closePath();c.moveTo(62,-8);c.bezierCurveTo(106,-4,110,46,78,60)}
S[11]=lt=>{const w=(l,k)=>WT(l,k);const hits=[w(22,1),w(22,4),w(22,5)];const kG=on(lt,w(21,4)),kB=on(lt,w(21,0));
 ntext('BOKS',540,800,96,C.blu,kB);
 tube(pth(['M',540,840],['L',440,890],['M',540,840],['L',640,890]),C.wht,kG*.8,5);tube(pth(['O',540,838,9]),C.wht,kG,5);
 const hit=hits.find(h=>lt>=h&&lt<h+.16);
 tube(xf(glove,440,1000,.08,-1,1),C.red,kG,11);
 if(hit)tube(xf(glove,800,960,-1.35,1),C.red,1,11,{noglass:true});else tube(xf(glove,640,1000,-.08,1),C.red,kG,11);
 const last=hits.filter(h=>lt>=h).pop();
 if(last!=null&&lt<last+.5){const k=on(lt,last),st=[];for(let j=0;j<16;j++){const a=j/16*TAU,r=j%2?52:96;st.push([905+Math.cos(a)*r,800+Math.sin(a)*r])}tube(poly(st,true),C.yel,k,8,{noglass:true});ntext('POW',905,822,52,C.org,k,{noglass:true})}
 const kx=on(lt,hits[2]);ntext('x3',990,1130,90,C.pink,kx,{noglass:kx<=0})};
// 12: 2200 + figuren der lyser op fra gulv til top
function figure(c){c.beginPath();rr(c,300,1508,70,30,12);rr(c,400,1508,70,30,12);c.moveTo(340,1508);c.lineTo(350,1400);c.moveTo(430,1508);c.lineTo(420,1400);
 c.moveTo(330,1400);c.lineTo(440,1400);c.lineTo(455,1300);c.quadraticCurveTo(385,1280,315,1300);c.closePath();c.moveTo(318,1305);c.lineTo(290,1395);c.moveTo(452,1305);c.lineTo(480,1395);c.moveTo(385,1282);c.arc(385,1250,32,PI/2,PI/2+TAU)}
S[12]=lt=>{const w=(l,k)=>WT(l,k);const k22=on(lt,w(23,1));ntext('2200',540,1010,280,C.cyan,k22);ntext('KØBENHAVN N',540,1100,52,C.wht,on(lt,w(23,1)+.15));
 ntext('UNG',540,760,70,C.pink,on(lt,w(23,0)));
 const T=[[w(24,0),1508],[w(24,2),1400],[w(24,3),1300],[w(24,4),1170]];let yTop=1560;T.forEach(([t0,y])=>{if(lt>=t0)yTop=y});
 tube(figure,C.pink,0,9);if(yTop<1560){both(c=>{c.beginPath();c.rect(150,yTop,500,400);c.clip()});tube(figure,C.pink,1,9,{noglass:true});unboth()}
 const kC=on(lt,w(24,4));tube(pth(['M',345,1230],['Q',385,1190,425,1230],['L',460,1232]),C.yel,kC,9);
 if(kC>0)for(let j=0;j<6;j++){const a=j/6*TAU+.3;tube(pth(['M',385+Math.cos(a)*120,1330+Math.sin(a)*150],['L',385+Math.cos(a)*135,1330+Math.sin(a)*168]),C.yel,(beatPh(lt,4)+j)%2?1:.3,6,{noglass:true})}};
// 13: nødudgang + døren åbner + festen + YEAH
function runner(c,f){c.beginPath();c.arc(-6,-34,8,0,TAU);c.moveTo(-10,-24);c.lineTo(6,-24);c.lineTo(4,4);c.lineTo(-10,4);c.closePath();
 if(f){c.moveTo(-8,2);c.lineTo(-26,26);c.lineTo(-18,30);c.lineTo(0,10);c.lineTo(10,30);c.lineTo(18,24);c.lineTo(4,2);c.closePath()}else{c.moveTo(-8,2);c.lineTo(-12,32);c.lineTo(-3,32);c.lineTo(0,12);c.lineTo(6,32);c.lineTo(14,30);c.lineTo(4,2);c.closePath()}}
S[13]=lt=>{const w=k=>WT(25,k);const kE=on(lt,w(0)),fr=beatPh(lt,2)%2,hot=lt>=w(4)&&lt<w(4)+.5?1.25:1;
 X.fillStyle='#0b0b0e';X.beginPath();rr(X,316,706,448,188,14);X.fill();
 lightFill(pth(['R',330,720,420,160,10]),C.grn,Math.min(1,kE*hot),'#27c862',.55);if(kE<=0){X.fillStyle='#16241b';X.beginPath();rr(X,330,720,420,160,10);X.fill()}
 const wc=kE>0?'#f2fff5':'#2d3d33';X.save();X.fillStyle=wc;X.translate(450,812);X.scale(2.7,2.7);runner(X,fr);X.fill();X.restore();
 X.fillStyle=wc;X.fillRect(560,744,82,118);X.fillStyle=kE>0?'#27c862':'#16241b';X.fillRect(570,754,62,108);
 X.fillStyle=wc;X.beginPath();X.moveTo(660,790);X.lineTo(705,790);X.lineTo(705,772);X.lineTo(735,802);X.lineTo(705,832);X.lineTo(705,814);X.lineTo(660,814);X.fill();
 const cols=[C.pink,C.cyan,C.yel,C.vio,C.org];
 for(let i=0;i<5;i++){const x=150+i*115,k=on(lt,lerp(w(7),w(9),i/4)),up=(beatPh(lt,2)+i)%2;tube(pth(['O',x,1345,21],['M',x,1368],['L',x,1448],['M',x,1448],['L',x-20,1520],['M',x,1448],['L',x+20,1520],['M',x,1385],['L',x-28,up?1330:1410],['M',x,1385],['L',x+28,up?1330:1410]),cols[i],k,7)}
 ntext('YEAH!',540,1110,190,C.yel,on(lt,w(12)))};
// 14: kalender + KR-mønten der dør på "penge" + tom tegnebog med møl
S[14]=lt=>{const w=k=>WT(26,k);const tp=w(9),kC=on(lt,w(1)),kK=on(lt,w(0)-.6,tp);
 tube(pth(['R',170,740,260,250,18],['M',170,805],['L',430,805],['M',225,720],['L',225,760],['M',375,720],['L',375,760]),C.wht,kC,8);
 const day=1+Math.floor(Math.max(0,lt-w(1))*(lt>=w(4)?7:2.6))%31;ntext(String(day).padStart(2,'0'),300,950,110,C.red,kC);
 tube(pth(['O',780,860,140],['O',780,860,112]),C.yel,kK,9);ntext('KR',780,900,100,C.yel,kK);
 const k0=on(lt,tp+.12);ntext('0 KR',540,1140,90,C.pink,k0,{noglass:k0<=0});
 tube(pth(['R',300,1280,480,250,26],['M',300,1360],['Q',540,1440,780,1360],['O',540,1418,16]),C.wht,on(lt,w(1)),9);
 if(lt>=tp){const u=lin(lt,tp,tp+1.4),x=690+Math.sin(u*9)*90,y=1400-u*520,fl=beatPh(lt,4)%2;
  tube(xf(pth(['M',0,-26],['L',0,26],['M',0,-10],['Q',fl?-70:-50,fl?-60:-20,-60,12],['Q',-30,18,0,6],['M',0,-10],['Q',fl?70:50,fl?-60:-20,60,12],['Q',30,18,0,6]),x,y),C.wht,on(lt,tp),6,{noglass:true})}};
// 15: vækkeur (sov længe) + lyn + POWER
S[15]=lt=>{const w=(l,k)=>WT(l,k);const kc=1,kz=lt>=w(27,3)&&lt<w(28,1)?1:0;
 tube(pth(['O',540,880,150],['A',450,745,48,PI+.3,TAU-.3],['A',630,745,48,PI+.3,TAU-.3],['M',450,1025],['L',420,1065],['M',630,1025],['L',660,1065]),C.wht,kc,9);
 ntext(lt<w(27,4)?'12:47':'14:32',540,915,96,C.red,kc);
 ['Z','z','z'].forEach((s,j)=>ntext(s,790+j*48,790-j*46,[64,50,38][j],C.cyan,kz*((beatPh(lt,2)+j)%3===0?1:.35),{noglass:true}));
 const kb=lt>=w(28,2)&&lt<w(28,2)+.5?on(lt,w(28,2)):0;tube(poly([[900,640],[640,900],[740,915],[470,1180],[600,1190],[330,1430],[700,1110],[580,1100],[830,880],[730,870]],true),C.yel,kb,12,{noglass:kb<=0});
 const kP=on(lt,w(28,3));tube(pth(['A',695,1400,70,-PI/2+.55,TAU-PI/2-.55],['M',695,1310],['L',695,1395]),C.grn,kP,12);ntext('ON',870,1440,90,C.grn,kP)};
// 16: øjet igen (lukket -> halvt -> åbent) + WIN-WIN med pærer + ÅBEN
S[16]=lt=>{const w=k=>WT(29,k);const t2=w(2),t4=w(4),t7=w(7),cx=540,cy=850;
 if(lt<t2){tube(pth(['M',260,cy],['Q',cx,cy+140,820,cy]),C.cyan,1,11);for(let j=1;j<7;j++){const x=260+j*80,y=cy+Math.sin(j/7*PI)*70;tube(pth(['M',x,y],['L',x+(j-3.5)*6,y+38]),C.cyan,1,7)}}
 else{const op=lt<t4?.5:1,k=lt<t4?on(lt,t2):on(lt,t4);tube(pth(['M',220,cy],['Q',cx,cy-220*op,860,cy],['Q',cx,cy+220*op,220,cy]),C.cyan,k,11);
  const ir=op<1?52:86;tube(pth(['O',cx,cy,ir]),C.pink,k,10);lightFill(pth(['O',cx,cy,ir*.35]),C.wht,k)}
 const kW=on(lt,t7),ph=beatPh(lt,4);ntext('WIN-WIN',540,1130,150,C.yel,kW);
 const bulbs=[];for(let x=160;x<=920;x+=38){bulbs.push([x,1010]);bulbs.push([x,1170])}for(let y=1048;y<=1132;y+=38){bulbs.push([140,y]);bulbs.push([940,y])}
 bulbs.forEach(([x,y],i)=>{const lit=kW>0&&(i+ph)%3!==0;lightFill(pth(['O',x,y,8]),lit?C.yel:'#4a3a1c',lit?kW:1,lit?'#fff4c8':'#3a2e18')});
 const kL=on(lt,t2);tube(pth(['R',150,1300,450,190,26]),C.blu,kL,10);ntext('ÅBEN',375,1450,130,C.red,kL)};
// 17: biograf-markise med titlen + outro-skiltene (slukker ved OUTX)
function heart(c){c.beginPath();c.moveTo(0,26);c.bezierCurveTo(-6,20,-36,2,-32,-16);c.bezierCurveTo(-28,-36,-4,-36,0,-18);c.bezierCurveTo(4,-36,28,-36,32,-16);c.bezierCurveTo(36,2,6,20,0,26);c.closePath()}
S[17]=lt=>{const kM=on(lt,51.08,OUTX),ph=beatPh(lt,4);
 X.fillStyle='#101014';X.beginPath();rr(X,60,720,960,420,20);X.fill();
 lightFill(pth(['R',110,770,860,320,10]),'#fff3dc',kM,'#efe6d6',.12);if(kM<=0){X.fillStyle='#1c1b20';X.beginPath();rr(X,110,770,860,320,10);X.fill()}
 X.save();X.fillStyle=kM>0?'#16121a':'#2a2930';X.textAlign='center';X.font='72px Anton';X.fillText('NOAH CARTER',540,872);X.font='170px Anton';X.fillText('WINWIN',540,1062);X.restore();
 const bl=[];for(let x=90;x<=990;x+=36){bl.push([x,744]);bl.push([x,1116])}for(let y=780;y<=1080;y+=36){bl.push([84,y]);bl.push([996,y])}
 bl.forEach(([x,y],i)=>{const lit=kM>0&&(i+ph)%2===0;lightFill(pth(['O',x,y,7]),lit?C.yel:'#4a3a1c',lit?kM:1,lit?'#fff6d0':'#3a2e18')});
 const rows=[[heart,C.red,'LIKE','hvis den ramte'],[pth(['O',0,0,30],['M',-16,0],['L',16,0],['M',0,-16],['L',0,16]),C.yel,'FØLG','for mere'],
  [pth(['R',-34,-26,68,46,12],['M',-14,20],['L',-22,36],['L',2,20]),C.wht,'SKRIV','hvad du synes']];
 rows.forEach(([ic,col,lab,sub],i)=>{const y=1240+i*100,k=on(lt,HV[i],OUTX);tube(xf(ic,150,y-28),col,k,8);ntext(lab,215,y,84,col,k,{al:'left'});
  X.save();X.font='84px Tilt';const lw=X.measureText(lab).width;X.restore();ntext(sub,215+lw+28,y,50,'#f2e6ff',k,{al:'left',gc:'#b98cff',gk:.6})});
 ntext('og ønsk det næste nummer',540,1530,54,C.cyan,on(lt,HV[3],OUTX))};
const CFG=[{s:'A'},{s:'B',shutter:120},{s:'A'},{s:'A'},{s:'A'},{s:'C'},{s:'B'},{s:'A'},{s:'A'},{s:'B',shutter:60},{s:'A'},{s:'A'},{s:'A'},{s:'A'},{s:'C'},{s:'B'},{s:'A'},{s:'W'}];
function store(i,lt){const cfg=Object.assign({},CFG[i]);if(i===13)cfg.doorLight=on(lt,WT(25,4));base(i,cfg);(i===16?S[16]:S[i])(lt)}

// ================= tekst: hele linjen som slukkede glasrør, der tænder ord for ord =================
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
const TCOL=[C.pink,C.cyan,C.yel,C.grn,C.org,C.vio];
let BLOCKS=[];const EXIT=.16,TY0=255,TY1=665;
function layout(){BLOCKS=BSPEC.map(([li,rows],bi)=>{const L=LY[li];if(!L)return null;let kc=0;
 const rws=rows.map(([,its])=>{const items=its.map(([wi,st,s])=>{const w=L.w[wi];if(!w)return null;const txt=w[0].replace(/"/g,'');
   const key=st.includes('K'),lab=st.includes('T'),red=st.includes('r'),it=st.includes('I');const f='T';
   const size=Math.round(s*(it?.48:key?.62:lab?.52:.56));const col=red?C.red:key?TCOL[(bi*2+kc++)%6]:lab?C.cyan:(it?'#ffd9ee':C.wht);
   return{t:w[1],txt:it?txt.toLowerCase():txt.toUpperCase(),f,size,col,key,lab,it,wh:!key&&!red&&!lab}}).filter(Boolean);
  const meas=()=>items.reduce((a,o,i)=>{M.font=`${o.size}px ${FT[o.f]}`;o.w=M.measureText(o.txt).width;return a+o.w+(o.lab?o.size*.5:0)+(i?Math.max(26,o.size*.26):0)},0);
  let wd=meas();if(wd>970){const k=970/wd;items.forEach(o=>o.size=Math.floor(o.size*k));wd=meas()}
  return{items,wd,h:Math.max(...items.map(o=>o.size*.8))}}).filter(r=>r.items.length);
 const gap=18,tot=rws.reduce((a,r,i)=>a+r.h+(i?gap:0),0);let y=(TY0+TY1)/2-tot/2;
 rws.forEach(r=>{y+=r.h;let x=540-r.wd/2;r.items.forEach((o,i)=>{if(i)x+=Math.max(26,o.size*.26);if(o.lab)x+=o.size*.25;o.x=x;o.y=y;x+=o.w+(o.lab?o.size*.25:0)});y+=gap});
 return{t0:Math.min(...rws.flatMap(r=>r.items.map(o=>o.t)))-.06,rows:rws}}).filter(Boolean);
 BLOCKS.forEach((b,i)=>{const nx=BLOCKS[i+1];b.t1=nx?nx.t0-.02:53.58})}
function drawText(t){for(const b of BLOCKS){const s0=Math.max(b.t0,0);if(t<s0||t>=b.t1+EXIT)continue;
 const ex=t>=b.t1?lin(t,b.t1,b.t1+EXIT):0,ga=lin(t,s0,s0+.1)*(1-ex),yo=-70*eo(ex);
 for(const r of b.rows)for(const o of r.items){let k=on(t,o.t-.02);if(t>=b.t1){const g=Math.floor((t-b.t1)*30+1e-4);k*=g<3?[.5,0,.4][g]:0}
  const age=t-(o.t-.02),sc=o.key&&age>=0&&age<.16?1+.1*(1-age/.16):1,cx=o.x+o.w/2,cy=o.y-o.size*.35;
  X.save();G.save();X.globalAlpha=ga;G.globalAlpha=1;
  both(c=>{c.translate(cx,cy+yo);c.scale(sc,sc);c.translate(-cx,-cy)});
  if(o.lab)tube(pth(['R',o.x-o.size*.22,o.y-o.size*.86,o.w+o.size*.44,o.size*1.06,o.size*.2]),o.col,k,7);
  ntext(o.txt,o.x,o.y,o.size,o.lab?C.wht:o.col,k,{al:'left',f:o.f,gc:o.wh||o.lab?'#b98cff':null,gk:o.wh||o.lab?.55:1});unboth();X.restore();G.restore()}}}

// ================= kamera, glød, refleksion, regn =================
const SHK=[[WT(0,2),5],[WT(0,7),10],[WT(1,5),8],[WT(2,4),8],[WT(4,2),8],[WT(6,6),9],[WT(7,1),9],[WT(7,3),9],[WT(8,7),9],[WT(9,1),7],[WT(10,4),8],[WT(11,0),13],[WT(11,2),13],
 [WT(12,4),7],[WT(13,5),8],[WT(14,5),9],[WT(15,0),8],[WT(16,4),10],[WT(17,2),5],[WT(17,5),5],[WT(18,5),9],[WT(19,1),9],[WT(19,3),10],[WT(20,6),9],[WT(21,4),8],
 [WT(22,1),10],[WT(22,4),10],[WT(22,5),13],[WT(23,1),13],[WT(24,4),10],[WT(25,4),9],[WT(25,12),12],[WT(26,9),11],[WT(28,2),15],[WT(28,3),10],[WT(29,2),5],[WT(29,7),10],[51.12,10]].filter(s=>s[0]<53);
const KEYT=SHK.map(s=>s[0]);
const FL=[[WT(28,2),.55,.35],[WT(11,0),.18,.15],[WT(23,1),.15,.15],[WT(0,7),.14,.15],[WT(29,7),.14,.15]];
function camAt(t){let x=0;for(let i=1;i<P.length;i++)x+=1080*eio(lin(t,P[i]-.2,P[i]+.2));return x+1080*eio(lin(t,PAN0,PAN1))}
function zoomAt(t){let i=0;while(i<P.length-1&&t>=P[i+1])i++;const a=P[i]+.2,b=(i<P.length-1?P[i+1]:PAN0)-.2;return 1+.024*Math.sin(PI*lin(t,a,b))}
function glow(src,passes){for(const[r,a]of passes){GBX.setTransform(1,0,0,1,0,0);GBX.globalCompositeOperation='copy';GBX.filter=`blur(${Math.max(.5,r*SC)}px)`;GBX.drawImage(src,0,0);GBX.filter='none';GBX.globalCompositeOperation='source-over';
 M.setTransform(1,0,0,1,0,0);M.globalCompositeOperation='lighter';M.globalAlpha=a;M.drawImage(GB,0,0,W*SC,H*SC)}M.globalCompositeOperation='source-over';M.globalAlpha=1}
function reflect(z,dy){const gy=1000+(GY-1000)*z+dy,src=740;RFX.setTransform(1,0,0,1,0,0);RFX.globalCompositeOperation='copy';RFX.save();RFX.translate(0,RF.height);RFX.scale(1,-1);
 RFX.drawImage(canvas,0,(gy-src)*SC,W*SC,src*SC,0,0,RF.width,RF.height);RFX.restore();RFX.globalCompositeOperation='source-over';
 M.setTransform(1,0,0,1,0,0);M.globalCompositeOperation='lighter';const n=36,hh=(H-gy)/n;
 for(let j=0;j<n;j++){const u=j/n,dx=Math.sin(j*.9+TN*TAU*48/TOTAL)*7*(u+.25);M.globalAlpha=.5*(1-u*.5)*(j<4?.65:1);M.drawImage(RF,0,u*RF.height,RF.width,RF.height/n,dx*SC,(gy+j*hh)*SC,W*SC,(hh+1)*SC)}
 M.globalAlpha=.18;M.drawImage(RF,0,0,RF.width,RF.height,0,(gy+14)*SC,W*SC,(H-gy)*SC);M.globalCompositeOperation='source-over';M.globalAlpha=1}
function rain(t,camX){M.setTransform(SC,0,0,SC,0,0);M.lineCap='round';for(const d of RAIN){const y=((d.y+t*d.c*2240/TOTAL)%2240)-160,x=(((d.x-camX*d.p)%1080)+1080)%1080;
  M.strokeStyle=`rgba(205,215,245,${d.a})`;M.lineWidth=d.w;M.beginPath();M.moveTo(x-d.l*.1,y-d.l);M.lineTo(x,y);M.stroke()}
 for(let j=0;j<16;j++){const per=.36,c=Math.floor((t+j*.41)/per+1e-6),u=((t+j*.41)%per)/per,r=R((c%150)*97+j*13);const x=r()*1080,y=1590+r()*320,rx=4+u*24;
  M.strokeStyle=`rgba(200,212,245,${.28*(1-u)})`;M.lineWidth=1.5;M.beginPath();M.ellipse(x,y,rx,rx*.28,0,0,TAU);M.stroke()}}

function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);TN=t;STEP=Math.floor(t*15+1e-4);
 const camX=camAt(t),v=camAt(Math.min(TOTAL,t+1/30))-camX,z=zoomAt(t);
 const amp=.6*cl(t/.4)*(1-cl((t-PAN0)/.3)),b=FIN.bob(t,BEAT*2,KEYT,amp),sh=FIN.shake(t,SHK),dx=b.dx+sh.dx,dy=b.dy+sh.dy;
 M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.fillStyle='#07070b';M.fillRect(0,0,W*SC,H*SC);
 GLX.setTransform(1,0,0,1,0,0);GLX.globalAlpha=1;GLX.globalCompositeOperation='source-over';GLX.clearRect(0,0,GL.width,GL.height);
 // verden
 X=M;G=GLX;const e=540+dx-540*z,f=1000+dy-1000*z;M.setTransform(z*SC,0,0,z*SC,e*SC,f*SC);G.setTransform(z*SC/4,0,0,z*SC/4,e*SC/4,f*SC/4);
 const i0=Math.floor((camX-30)/1080),i1=Math.floor((camX+1110)/1080);
 for(let i=Math.max(0,i0);i<=Math.min(18,i1);i++){X.save();G.save();X.translate(i*1080-camX,0);G.translate(i*1080-camX,0);store(i%18,i===18?t-TOTAL:t);X.restore();G.restore()}
 // mørkere top (tekstzonen)
 M.setTransform(SC,0,0,SC,0,0);const tg=M.createLinearGradient(0,0,0,760);tg.addColorStop(0,'rgba(3,3,8,.86)');tg.addColorStop(.7,'rgba(3,3,8,.55)');tg.addColorStop(1,'rgba(3,3,8,0)');M.fillStyle=tg;M.fillRect(0,0,W,760);
 glow(GL,[[2,1],[9,.7],[30,.55]]);
 reflect(z,dy);
 if(Math.abs(v)>14){TMPX.setTransform(1,0,0,1,0,0);TMPX.globalCompositeOperation='copy';TMPX.drawImage(canvas,0,0);M.setTransform(1,0,0,1,0,0);
  [[.33,.4],[.66,.24],[1,.12]].forEach(([k,a])=>{M.globalAlpha=a;M.drawImage(TMP,v*k*SC,0)});M.globalAlpha=1}
 rain(t,camX);
 for(const[ft,a,d]of FL){if(t>=ft&&t<ft+d){M.setTransform(1,0,0,1,0,0);M.fillStyle=`rgba(255,250,244,${a*(1-eo(lin(t,ft,ft+d)))})`;M.fillRect(0,0,W*SC,H*SC)}}
 // tekst (skærm-rum) + egen glød
 GTX.setTransform(1,0,0,1,0,0);GTX.clearRect(0,0,GT.width,GT.height);X=M;G=GTX;const tdx=b.dx*.4+sh.dx*.3,tdy=b.dy*.4+sh.dy*.3;
 M.setTransform(SC,0,0,SC,tdx*SC,tdy*SC);G.setTransform(SC/4,0,0,SC/4,tdx*SC/4,tdy*SC/4);drawText(t);
 glow(GT,[[1.5,.9],[7,.55]]);
 M.setTransform(1,0,0,1,0,0);
 FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.05,.18,SC);
 M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

// ================= forberedelse =================
function makeBrick(){const c=mk(2160*SC,1600*SC),x=c.getContext('2d');x.scale(SC,SC);x.fillStyle='#110e11';x.fillRect(0,0,2160,1600);const r=R(11),bw=118,bh=42,m=7;
 for(let row=0;row*bh<1600;row++){const off=row%2?bw/2:0;for(let col=-1;col*bw<2160;col++){const X0=col*bw+off,Y0=row*bh,v=r(),dk=.5+r()*.3;
  x.fillStyle=`rgb(${Math.round((66+v*24)*dk)},${Math.round((40+v*14)*dk)},${Math.round((38+v*12)*dk)})`;x.fillRect(X0+m/2,Y0+m/2,bw-m,bh-m);
  for(let k=0;k<6;k++){x.fillStyle=`rgba(0,0,0,${r()*.3})`;x.fillRect(X0+r()*bw,Y0+r()*bh,2+r()*6,2+r()*3)}x.fillStyle='rgba(255,220,200,.035)';x.fillRect(X0+m/2,Y0+m/2,bw-m,3)}}
 for(let k=0;k<22;k++){const gx=r()*2160,gy=r()*1600,rad=80+r()*280,g=x.createRadialGradient(gx,gy,0,gx,gy,rad);g.addColorStop(0,'rgba(0,0,0,.38)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(gx-rad,gy-rad,2*rad,2*rad)}
 for(let k=0;k<34;k++){const sx=r()*2160,sy=r()*900,len=200+r()*600,g=x.createLinearGradient(0,sy,0,sy+len);g.addColorStop(0,'rgba(0,0,0,.28)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(sx,sy,3+r()*6,len)}
 x.lineWidth=5;x.lineCap='round';for(let k=0;k<14;k++){x.strokeStyle=['rgba(170,70,170,.09)','rgba(80,120,210,.09)','rgba(200,90,70,.08)'][k%3];x.beginPath();let px=r()*2160,py=980+r()*520;x.moveTo(px,py);for(let s=0;s<9;s++){px+=18+r()*40;py+=(r()-.5)*70;x.lineTo(px,py)}x.stroke()}
 const g=x.createLinearGradient(0,0,0,1600);g.addColorStop(0,'rgba(40,50,95,.16)');g.addColorStop(1,'rgba(0,0,0,.2)');x.fillStyle=g;x.fillRect(0,0,2160,1600);return c}
function makeStreet(){const c=mk(1080*SC,400*SC),x=c.getContext('2d');x.scale(SC,SC);const r=R(23);x.fillStyle='#1b1b20';x.fillRect(0,0,1080,88);
 for(let yy=0;yy<88;yy+=44)for(let xx=(yy/44)%2*45;xx<1080;xx+=90){x.fillStyle=`rgb(${30+r()*10|0},${30+r()*10|0},${36+r()*10|0})`;x.fillRect(xx+2,yy+2,86,40)}
 x.fillStyle='#34343b';x.fillRect(0,88,1080,18);x.fillStyle='#0f0f13';x.fillRect(0,106,1080,294);
 for(let k=0;k<900;k++){x.fillStyle=`rgba(${r()<.5?0:255},${r()<.5?0:255},255,${r()*.05})`;x.fillRect(r()*1080,106+r()*294,2,2)}
 for(let k=0;k<6;k++){const px=r()*1080,py=160+r()*220,g=x.createRadialGradient(px,py,0,px,py,160);g.addColorStop(0,'rgba(0,0,0,.35)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(px-160,py-60,320,120)}
 x.fillStyle='rgba(255,255,255,.12)';for(let xx=40;xx<1080;xx+=270)x.fillRect(xx,330,150,10);return c}
const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2'],['Tilt','fonts/tilt-neon-latin-400-normal.woff2'],['Neond','fonts/neonderthaw-latin-400-normal.woff2']];
const fontsP=Promise.all(FONTS.map(([fam,src])=>{const f=new FontFace(fam,`url(${BASE}${src})`);document.fonts.add(f);return f.load().catch(()=>null)}));
const ld=(src,cb)=>new Promise(res=>{const im=new Image();im.onload=()=>{cb(im);res()};im.onerror=()=>res();im.src=src});
const F=window.WIN_FOTO||{};
const imgP=Promise.all([ld(F.eye||(BASE+'assets/winwin_oeje.jpg'),im=>EYE=im),ld(F.lips||(BASE+'assets/winwin_mund.jpg'),im=>LIPS=im)]);
const ready=Promise.all([fontsP,imgP]).then(()=>{const q=n=>Math.max(1,Math.round(n));
 GL=mk(q(W*SC/4),q(H*SC/4));GLX=GL.getContext('2d');GT=mk(GL.width,GL.height);GTX=GT.getContext('2d');GB=mk(GL.width,GL.height);GBX=GB.getContext('2d');
 TMP=mk(W*SC,H*SC);TMPX=TMP.getContext('2d');RF=mk(q(W*SC/3),q(365*SC/3));RFX=RF.getContext('2d');RFX.imageSmoothingEnabled=true;
 BRICK=makeBrick();STREET=makeStreet();VIG=FIN.vig(W*SC,H*SC);
 const r=R(99);for(let i=0;i<170;i++)RAIN.push({x:r()*1080,y:r()*2240,c:40+Math.floor(r()*22),l:50+r()*80,a:.07+r()*.15,w:1+r()*1.6,p:r()<.6?1.5:2});
 G=GLX;layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.NeonScene=NeonScene})();
