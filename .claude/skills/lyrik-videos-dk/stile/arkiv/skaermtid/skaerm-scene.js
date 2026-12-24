// SKÆRM-SCENE: Noah Carter "winwin" som SKÆRMTID (54,0 s = 36 takter, 160 BPM). Én scene-fil til skaermtid.html (render.mjs)
// og Remotion (remotion/src/WinwinSkaermtid.tsx). Kræver fin.js (FIN), winwin-tekst.js (WIN_LY), assets/winwin-foto.js (WIN_FOTO)
// og assets/winwin-bg.js (WIN_BG).   const sc=SkaermScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Idé (idé-grammatik som de danske lyric-edits: ordet tages bogstaveligt, gerne med DOBBELT BETYDNING og en dansk hverdagsting):
// hele sangen foregår på Noahs telefon gennem et døgn. Hver linje er en app-pointe:
//   "åbner min' øjn'" = Face ID scanner øjet (thumbnailen) · "indstilling win-win" = appen Indstillinger, flueben på Win-win
//   "tilbage i seng" = ‹ Tilbage-knappen + Sengetid · "Tak til Gud igen, okay" = sms-tråd med Gud, der svarer "okay"
//   "hvor' vi henne?" = kortet over Nørrebro søger · "bølgelængde, tjek kompasset" = signal-bølger + kompas-appen (55°41′ N)
//   "indadvendt" = Forstyr ikke · "min frekvens" = 160 BPM (sangens eget tempo) · "én af shabsne" = "Du blev fjernet fra gruppen"
//   "hallo, vent" = opkald sat på hold · "ryk dig lige, du kan ikk' pas' ind" = ikoner der vrikker + "Ingen plads på hjemmeskærmen"
//   "recidiv" = Gentag-knappen · "sandkassen" = Minder: for 15 år siden / i dag · "forrest i klassen" = 12-taller
//   "student … hatten passer" = kamera-filter med studenterhue · "órale" = Oversæt · "træt" = 10 % → 1 % batteri
//   "gaber" = videoopkald med munden fra thumbnailen · "Noahs ark → art" = autokorrektur + guldramme om telefonen
//   "dansker" = Sprog: Dansk · "handsker" = vejr-appen 2° + boksehandsker om telefonen · "pas' mig" = kalenderen
//   "ung 22-00'er" = klokken 22:00 bliver til postnummer 2200 · "fra gulv op" = outfittet bygges fra skoene og op
//   "ud af døren … de ventede" = døren låses op + notifikations-lavine · "ikk' tjent penge" = saldo 0,00 kr.
//   "sov længe" = Slumre ×9 · "instinkt kick ind" = softwareopdatering "Instinkt 2.0" + genstart · omkvædet = ALT på win-win
//   titel = "Afspiller nu" på låseskærmen, outro = notifikationer (LIKE · FØLG · SKRIV).
// Klistermærker med hvid kant springer ud af skærmen og hober sig op (glorie, kompas, studenterhue, guldramme, handsker …).
// Teksten øverst: Anton-versaler, hvide, nøgleord i rødt. LOOPER: telefonen går i dvale og vågner på låseskærmen 07:00 = frame 0.
// INGEN SFX. Brugerens eget vandmærke RAPFRADK er med.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const pop=(t,t0,d=.22)=>t<t0?0:back(lin(t,t0,t0+d));
const U={bg:'#f2f2f7',cell:'#ffffff',sep:'#d8d8de',tx:'#111114',sub:'#8a8a8f',blue:'#0a84ff',grn:'#34c759',red:'#ff3b30',org:'#ff9500',pur:'#5e5ce6',yel:'#ffcc00',pink:'#ff2d78',teal:'#30b0c7'};
const RED='#e8222a';

function SkaermScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: 144 beats = 36 takter = 1620 frames. Video-tid 0 = sang 29,823.
const W=1080,H=1920,BPM=160.003,BEAT=60/BPM,B0=.05,TOTAL=1620/30;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');
const LY=window.WIN_LY||[];const R=FIN.R,mk=FIN.mk;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:99;
const HV=[51.30,51.55,51.80,52.05],OUTX=53.29,OFF0=53.36,ON0=53.62,ON1=53.86;
const P=[0,3.05,6.05,9.05,12.05,15.05,18.05,21.05,24.05,27.05,30.05,33.05,36.05,39.05,42.05,45.05,48.05,51.05];
const SW=640,SH=1360,PX=540,PY=1226,PW=SW+40,PH=SH+40;
let SCR,SX,EYE=null,LIPS=null,LIPSF=null,BG=null,VIG,STK={},TMP,TMPX;

// ================= tegne-hjælpere (skærm-koordinater 640×1360) =================
function rr(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function RR(c,x,y,w,h,r,f){rr(c,x,y,w,h,r);c.fillStyle=f;c.fill()}
function T(c,s,x,y,size,wt=600,col=U.tx,al='left',fam='Inter'){c.font=`${wt} ${size}px ${fam}`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(s,x,y);return c.measureText(s).width}
function TW(c,s,size,wt=600,fam='Inter'){c.font=`${wt} ${size}px ${fam}`;return c.measureText(s).width}
function circ(c,x,y,r,f){c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle=f;c.fill()}
function line(c,pts,col,w,cap='round'){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.strokeStyle=col;c.lineWidth=w;c.lineCap=cap;c.lineJoin='round';c.stroke()}
function check(c,x,y,s,col,w=5){line(c,[[x-s*.45,y],[x-s*.1,y+s*.35],[x+s*.5,y-s*.35]],col,w)}
const mixc=(a,b,k)=>{const h=s=>[1,3,5].map(i=>parseInt(s.substr(i,2),16));const A=h(a),B=h(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*k)).join(',')+')'};
function statusBar(c,time,dark,batt=.82,bcol){const col=dark?'#fff':'#000';T(c,time,62,48,27,700,col);RR(c,SW/2-96,14,192,56,28,'#000');
 for(let i=0;i<4;i++)RR(c,454+i*11,42-i*6-6,7,6+i*6,2,col);
 c.save();c.strokeStyle=col;c.lineWidth=4.2;c.lineCap='round';for(let i=0;i<3;i++){c.beginPath();c.arc(516,48,6+i*8,-PI*.75,-PI*.25);c.stroke()}circ(c,516,46,3.4,col);c.restore();
 c.save();rr(c,546,30,50,24,8);c.strokeStyle=dark?'rgba(255,255,255,.55)':'rgba(0,0,0,.4)';c.lineWidth=2.4;c.stroke();RR(c,550,34,42*batt,16,5,bcol||col);RR(c,598,38,4,8,2,dark?'rgba(255,255,255,.55)':'rgba(0,0,0,.4)');c.restore()}
function homeBar(c,dark){RR(c,SW/2-72,SH-24,144,9,5,dark?'rgba(255,255,255,.85)':'#111')}
function bg(c,col=U.bg){c.fillStyle=col;c.fillRect(0,0,SW,SH)}
function backBtn(c,t,label='Tilbage',hl=0){line(c,[[44,104],[30,118],[44,132]],U.blue,5);T(c,label,56,128,29,500,U.blue);if(hl>0){c.save();c.globalAlpha=hl*.25;RR(c,14,88,190,62,20,U.blue);c.restore()}}
function bigTitle(c,s,y=208,col=U.tx){T(c,s,32,y,52,800,col)}
function toggle(c,x,y,k){RR(c,x,y,102,62,31,mixc('#e3e3e8',U.grn,cl(k)));c.save();c.shadowColor='rgba(0,0,0,.25)';c.shadowBlur=6;c.shadowOffsetY=2;circ(c,x+31+cl(k)*40,y+31,27,'#fff');c.restore()}
function icoBox(c,x,y,s,col,g){RR(c,x,y,s,s,s*.24,col);c.save();c.translate(x+s/2,y+s/2);c.scale(s/46,s/46);glyph(c,g);c.restore()}
// små glyffer (tegnes hvide i en 46-boks)
function crescent(c,x,y,R,ox,oy,r){const d=Math.hypot(ox,oy),a=(R*R-r*r+d*d)/(2*d),h=Math.sqrt(Math.max(0,R*R-a*a)),ux=ox/d,uy=oy/d,px=a*ux,py=a*uy,I1=[px-h*uy,py+h*ux],I2=[px+h*uy,py-h*ux],opp=Math.atan2(-uy,-ux);
 const nrm=(v,s0)=>((v-s0)%TAU+TAU)%TAU,arcThrough=(cx,cy,rad,A,B)=>{const a0=Math.atan2(A[1]-cy,A[0]-cx),a1=Math.atan2(B[1]-cy,B[0]-cx);c.arc(x+cx,y+cy,rad,a0,a1,!(nrm(opp,a0)<nrm(a1,a0)))};
 c.beginPath();arcThrough(0,0,R,I1,I2);arcThrough(ox,oy,r,I2,I1);c.closePath()}
function glyph(c,g,col='#fff'){c.strokeStyle=col;c.fillStyle=col;c.lineWidth=3.6;c.lineCap='round';c.lineJoin='round';
 if(g==='plane'){c.beginPath();c.moveTo(-14,6);c.lineTo(14,-2);c.lineTo(16,2);c.lineTo(-12,10);c.closePath();c.fill();c.beginPath();c.moveTo(-2,2);c.lineTo(-8,-14);c.lineTo(-3,-14);c.lineTo(6,0);c.fill();c.beginPath();c.moveTo(0,6);c.lineTo(4,16);c.lineTo(8,16);c.lineTo(6,4);c.fill()}
 else if(g==='wifi'){for(let i=0;i<3;i++){c.beginPath();c.arc(0,10,5+i*7,-PI*.78,-PI*.22);c.stroke()}circ(c,0,9,2.6,col)}
 else if(g==='bt'){line(c,[[-7,-6],[7,6],[0,13],[0,-13],[7,-6],[-7,6]],col,3)}
 else if(g==='moon'){crescent(c,0,0,13,7,-6,11);c.fill()}
 else if(g==='gear'){c.beginPath();for(let i=0;i<16;i++){const a=i/16*TAU,r=i%2?15:11;c.lineTo(Math.cos(a)*r,Math.sin(a)*r)}c.closePath();c.fill();circ(c,0,0,5,'rgba(0,0,0,.35)')}
 else if(g==='globe'){c.beginPath();c.arc(0,0,13,0,TAU);c.stroke();c.beginPath();c.ellipse(0,0,6,13,0,0,TAU);c.stroke();line(c,[[-13,0],[13,0]],col,2.6)}
 else if(g==='cell'){for(let i=0;i<4;i++)RR(c,-12+i*7,6-i*5,5,6+i*5,1.5,col)}
 else if(g==='bell'){c.beginPath();c.moveTo(-10,6);c.quadraticCurveTo(-10,-12,0,-12);c.quadraticCurveTo(10,-12,10,6);c.lineTo(13,9);c.lineTo(-13,9);c.closePath();c.fill();circ(c,0,12,3,col)}
 else if(g==='person'){circ(c,0,-6,6.5,col);c.beginPath();c.arc(0,14,12,PI,TAU);c.fill()}
 else if(g==='flag'){RR(c,-14,-9,28,18,2,'#c8102e');RR(c,-6,-9,5,18,0,'#fff');RR(c,-14,-2.5,28,5,0,'#fff')}}

// app-ikoner (hjemmeskærm) — egne, generiske ikoner
const APPS=[['msg','Beskeder','#34c759'],['cal','Kalender','#ffffff'],['photo','Fotos','#ffffff'],['cam','Kamera','#3a3a3c'],['map','Kort','#7ed56f'],['wthr','Vejr','#3b8ced'],
 ['clock','Ur','#111111'],['music','Musik','#fa2d48'],['bank','Bank','#0b3d91'],['set','Indstil.','#8e8e93'],['trans','Oversæt','#0a84ff'],['cmp','Kompas','#111111'],
 ['school','Skole','#ff9500'],['shop','Stil','#af52de'],['home','Hjem','#ffb340'],['phone','Telefon','#34c759'],['notes','Noter','#ffd60a'],['health','Puls','#ff375f'],
 ['mail','Mail','#1e90ff'],['files','Filer','#2f80ed'],['games','Spil','#5e5ce6'],['tv','TV','#111111'],['books','Bøger','#ff9f0a'],['calc','Lommer.','#333336']];
function appIcon(c,x,y,s,kind,col){const g=c.createLinearGradient(0,y,0,y+s);g.addColorStop(0,mixc(col,'#ffffff',.18));g.addColorStop(1,col);rr(c,x,y,s,s,s*.235);c.fillStyle=g;c.fill();
 c.save();c.translate(x+s/2,y+s/2);c.scale(s/100,s/100);const w='#fff',dk='#222';c.lineCap='round';c.lineJoin='round';
 if(kind==='msg'){c.fillStyle=w;c.beginPath();c.ellipse(0,-4,32,26,0,0,TAU);c.fill();c.beginPath();c.moveTo(-20,14);c.lineTo(-26,30);c.lineTo(-4,20);c.fill()}
 else if(kind==='cal'){T(c,'TOR',0,-18,16,700,'#ff3b30','center');T(c,'18',0,26,46,400,dk,'center')}
 else if(kind==='photo'){const cs=['#ff9500','#ffcc00','#34c759','#30b0c7','#0a84ff','#5e5ce6','#ff2d55','#ff3b30'];cs.forEach((cc,i)=>{c.save();c.rotate(i/8*TAU);c.globalAlpha=.85;c.fillStyle=cc;c.beginPath();c.ellipse(0,-17,9,17,0,0,TAU);c.fill();c.restore()})}
 else if(kind==='cam'){RR(c,-32,-18,64,44,10,'#d9d9de');circ(c,0,4,15,'#3a3a3c');circ(c,0,4,9,'#6e6e73');RR(c,-12,-26,24,10,4,'#d9d9de')}
 else if(kind==='map'){c.fillStyle='#f5e9c8';c.fillRect(-50,-50,100,100);line(c,[[-50,20],[50,-30]],'#fff',12);line(c,[[-10,-50],[20,50]],'#ffd60a',9);circ(c,8,-4,10,'#0a84ff');circ(c,8,-4,5,'#fff')}
 else if(kind==='wthr'){circ(c,-10,-8,16,'#ffd60a');c.fillStyle=w;c.beginPath();c.arc(4,10,14,0,TAU);c.arc(18,6,12,0,TAU);c.arc(-10,14,10,0,TAU);c.fill()}
 else if(kind==='clock'){circ(c,0,0,34,'#fff');line(c,[[0,0],[0,-24]],dk,4);line(c,[[0,0],[16,8]],dk,4);circ(c,0,0,4,'#ff9500')}
 else if(kind==='music'){c.fillStyle=w;c.beginPath();c.ellipse(-12,20,10,8,-.4,0,TAU);c.fill();c.beginPath();c.ellipse(16,14,10,8,-.4,0,TAU);c.fill();c.fillRect(-4,-24,6,44);c.fillRect(24,-30,6,44);c.beginPath();c.moveTo(-4,-24);c.lineTo(30,-30);c.lineTo(30,-20);c.lineTo(-4,-14);c.fill()}
 else if(kind==='bank'){c.fillStyle=w;c.beginPath();c.moveTo(-30,-12);c.lineTo(0,-30);c.lineTo(30,-12);c.closePath();c.fill();for(let i=0;i<4;i++)c.fillRect(-24+i*15,-8,8,28);c.fillRect(-32,22,64,7);T(c,'kr',0,-14,13,800,'#0b3d91','center')}
 else if(kind==='set'){c.fillStyle='#d1d1d6';c.beginPath();for(let i=0;i<24;i++){const a=i/24*TAU,r=i%2?34:27;c.lineTo(Math.cos(a)*r,Math.sin(a)*r)}c.fill();circ(c,0,0,15,'#8e8e93');circ(c,0,0,8,'#d1d1d6')}
 else if(kind==='trans'){T(c,'A',-12,6,40,800,w,'center');T(c,'æ',16,28,34,700,'#bfe0ff','center')}
 else if(kind==='cmp'){c.strokeStyle=w;c.lineWidth=4;c.beginPath();c.arc(0,0,32,0,TAU);c.stroke();c.fillStyle='#ff3b30';c.beginPath();c.moveTo(0,-26);c.lineTo(7,0);c.lineTo(-7,0);c.fill();c.fillStyle=w;c.beginPath();c.moveTo(0,26);c.lineTo(7,0);c.lineTo(-7,0);c.fill()}
 else if(kind==='school'){c.fillStyle=w;c.beginPath();c.moveTo(-34,-6);c.lineTo(0,-22);c.lineTo(34,-6);c.lineTo(0,10);c.fill();c.fillRect(-18,2,36,16)}
 else if(kind==='shop'){c.fillStyle=w;c.beginPath();c.moveTo(-16,-30);c.lineTo(-30,-20);c.lineTo(-24,-6);c.lineTo(-18,-10);c.lineTo(-18,30);c.lineTo(18,30);c.lineTo(18,-10);c.lineTo(24,-6);c.lineTo(30,-20);c.lineTo(16,-30);c.quadraticCurveTo(0,-18,-16,-30);c.fill()}
 else if(kind==='home'){c.fillStyle=w;c.beginPath();c.moveTo(-30,0);c.lineTo(0,-28);c.lineTo(30,0);c.lineTo(22,0);c.lineTo(22,28);c.lineTo(-22,28);c.lineTo(-22,0);c.fill();RR(c,-7,8,14,20,3,'#ffb340')}
 else if(kind==='phone'){c.fillStyle=w;c.beginPath();c.moveTo(-22,-30);c.quadraticCurveTo(-34,-10,-14,16);c.quadraticCurveTo(10,38,28,24);c.lineTo(20,10);c.lineTo(8,16);c.quadraticCurveTo(-8,6,-12,-6);c.lineTo(-4,-16);c.lineTo(-14,-32);c.fill()}
 else if(kind==='notes'){c.fillStyle='#fff';c.fillRect(-50,-26,100,76);for(let i=0;i<3;i++)c.fillRect(-36,-8+i*16,72,3)}
 else if(kind==='health'){c.fillStyle=w;c.beginPath();c.moveTo(0,24);c.bezierCurveTo(-34,0,-30,-28,-10,-26);c.quadraticCurveTo(-2,-25,0,-16);c.quadraticCurveTo(2,-25,10,-26);c.bezierCurveTo(30,-28,34,0,0,24);c.fill()}
 else if(kind==='du'){T(c,'DU',0,14,40,800,w,'center')}
 else{c.fillStyle='rgba(255,255,255,.85)';RR(c,-22,-22,44,44,10,'rgba(255,255,255,.85)')}
 c.restore()}
function homeScreen(c,t,o={}){const g=c.createLinearGradient(0,0,SW,SH);g.addColorStop(0,'#2b2148');g.addColorStop(.55,'#6b2f5f');g.addColorStop(1,'#e2725b');c.fillStyle=g;c.fillRect(0,0,SW,SH);
 const s=112,gx=(SW-4*s)/5;for(let i=0;i<24;i++){const col=i%4,row=Math.floor(i/4),x=gx+col*(s+gx),y=120+row*(s+62);if(o.skip&&o.skip===i)continue;
  c.save();if(o.jiggle){const a=Math.sin(t*28+i*1.7)*.045;c.translate(x+s/2,y+s/2);c.rotate(a);c.translate(-x-s/2,-y-s/2)}
  appIcon(c,x,y,s,APPS[i][0],APPS[i][2]);if(o.jiggle){circ(c,x+8,y+8,15,'rgba(120,120,128,.9)');line(c,[[x+1,y+8],[x+15,y+8]],'#fff',3)}
  T(c,APPS[i][1],x+s/2,y+s+30,20,500,'#fff','center');c.restore()}
 RR(c,24,SH-176,SW-48,140,40,'rgba(255,255,255,.22)');['phone','msg','music','cam'].forEach((k,i)=>{const a=APPS.find(q=>q[0]===k);appIcon(c,gx+i*(s+gx),SH-162,s,k,a[2])});homeBar(c,true)}
function tap(c,x,y,t,t0){const u=lin(t,t0-.06,t0+.3);if(u<=0||u>=1)return;c.save();c.globalAlpha=(1-u)*.55;circ(c,x,y,26+u*38,'rgba(120,120,128,.6)');c.restore()}
function push(c,t,t0,fa,fb,dur=.26){if(t<t0){fa(c);return}if(t>=t0+dur){fb(c);return}const e=eio(lin(t,t0,t0+dur));c.save();c.translate(-SW*.3*e,0);fa(c);c.restore();c.save();c.fillStyle=`rgba(0,0,0,${.2*e})`;c.fillRect(0,0,SW,SH);c.translate(SW*(1-e),0);c.shadowColor='rgba(0,0,0,.3)';c.shadowBlur=30;fb(c);c.restore()}
function notif(c,y,kind,col,title,body,k,time='nu',dark){if(k<=0)return;c.save();c.globalAlpha=cl(k);c.translate(0,(1-cl(k))*-60);
 c.shadowColor='rgba(0,0,0,.25)';c.shadowBlur=18;RR(c,18,y,SW-36,118,30,dark?'rgba(40,40,48,.92)':'rgba(250,250,252,.94)');c.shadowBlur=0;
 appIcon(c,36,y+22,72,kind,col);T(c,title,126,y+52,25,700,dark?'#fff':U.tx);T(c,time,SW-40,y+52,20,500,dark?'#aaa':U.sub,'right');T(c,body,126,y+88,24,500,dark?'#ddd':'#333');c.restore()}
function bubble(c,txt,right,y,k,col,tcol='#fff',size=30){if(k<=0)return 0;const w=TW(c,txt,size,500)+44,h=size+34,x=right?SW-24-w:24;c.save();c.globalAlpha=cl(k*1.5);const s=.6+.4*back(cl(k));c.translate(right?x+w:x,y+h);c.scale(s,s);c.translate(-(right?x+w:x),-(y+h));
 RR(c,x,y,w,h,h/2,col);c.beginPath();if(right){c.moveTo(x+w-14,y+h-18);c.quadraticCurveTo(x+w+2,y+h,x+w+10,y+h);c.quadraticCurveTo(x+w-6,y+h-2,x+w-24,y+h-6)}else{c.moveTo(x+14,y+h-18);c.quadraticCurveTo(x-2,y+h,x-10,y+h);c.quadraticCurveTo(x+6,y+h-2,x+24,y+h-6)}c.fillStyle=col;c.fill();
 T(c,txt,x+22,y+h/2+size*.36,size,500,tcol);c.restore();return h}
function keyboard(c,y,hi,sug,hs){RR(c,0,y,SW,SH-y,0,'#d1d3d9');const rows=['qwertyuiopå','asdfghjklæø','zxcvbnm'];const kw=(SW-12)/11;
 if(sug){sug.forEach((s,i)=>{const x=i*SW/3;if(i===hs){RR(c,x+8,y+8,SW/3-16,58,12,'#fff')}T(c,s,x+SW/6,y+48,28,i===1?600:500,U.tx,'center');if(i)RR(c,x,y+18,2,40,1,'#aab')})}
 const y0=y+(sug?76:14);rows.forEach((r,ri)=>{const off=(11-r.length)*kw/2+(ri===2?0:0);[...r].forEach((ch,i)=>{const x=6+off+i*kw,yy=y0+ri*96;const h=ch===hi;
  c.save();c.shadowColor='rgba(0,0,0,.3)';c.shadowOffsetY=2;RR(c,x+3,yy,kw-6,80,10,h?'#a9adb6':'#fff');c.restore();T(c,ch,x+kw/2,yy+54,34,400,U.tx,'center')})});
 RR(c,6,y0+288,kw*1.6,80,10,'#a9adb6');T(c,'123',6+kw*.8,y0+340,24,500,U.tx,'center');RR(c,6+kw*1.7,y0+288,kw*6.7,80,10,'#fff');T(c,'mellemrum',6+kw*5.05,y0+340,24,500,U.tx,'center');RR(c,SW-6-kw*2.4,y0+288,kw*2.4,80,10,'#a9adb6');T(c,'retur',SW-6-kw*1.2,y0+340,24,500,U.tx,'center')}
function lockScreen(c,t,clock,o={}){const g=c.createLinearGradient(0,0,0,SH);g.addColorStop(0,'#0b0d16');g.addColorStop(.6,'#151226');g.addColorStop(1,'#241a2c');c.fillStyle=g;c.fillRect(0,0,SW,SH);
 if(EYE){c.save();c.globalAlpha=.42;const h=SW*EYE.height/EYE.width*1.25;c.drawImage(EYE,-SW*.12,SH*.42,SW*1.25,h);const gg=c.createLinearGradient(0,SH*.42,0,SH*.42+h);gg.addColorStop(0,'rgba(11,13,22,1)');gg.addColorStop(.3,'rgba(11,13,22,0)');gg.addColorStop(.7,'rgba(21,18,38,0)');gg.addColorStop(1,'rgba(21,18,38,1)');c.globalAlpha=1;c.fillStyle=gg;c.fillRect(0,SH*.42,SW,h);c.restore()}
 statusBar(c,'',true,o.batt??.82);
 c.save();c.strokeStyle='#fff';c.lineWidth=4;rr(c,SW/2-13,100,26,20,5);c.fillStyle='#fff';c.fill();c.beginPath();c.arc(SW/2,100,9,PI,TAU);c.stroke();c.restore();
 T(c,o.date||'torsdag 18. december',SW/2,190,28,600,'rgba(255,255,255,.9)','center');T(c,clock,SW/2,345,170,600,'#fff','center');
 circ(c,96,SH-112,46,'rgba(255,255,255,.16)');circ(c,SW-96,SH-112,46,'rgba(255,255,255,.16)');
 c.save();c.translate(96,SH-112);c.fillStyle='#fff';c.beginPath();c.moveTo(-9,-18);c.lineTo(9,-18);c.lineTo(6,-4);c.lineTo(6,18);c.lineTo(-6,18);c.lineTo(-6,-4);c.closePath();c.fill();c.restore();
 c.save();c.translate(SW-96,SH-112);RR(c,-20,-12,40,28,6,'#fff');circ(c,0,2,8,'#444');RR(c,-8,-17,16,6,2,'#fff');c.restore();homeBar(c,true)}

// ================= telefon-skærmene, én pr. scene =================
const S=[];
const w0=k=>WT(0,k);
// --- 0 + 16: Face ID scanner øjet -> Indstillinger -> Indstilling: Win-win
function faceId(c,t,tA,tB,tU,clock){lockScreen(c,t,clock);const k=lin(t,tA-.05,tA+.18);if(k<=0)return;
 c.save();c.globalAlpha=k;c.fillStyle='rgba(0,0,0,.55)';c.fillRect(0,0,SW,SH);const cw=540,chh=300,x=(SW-cw)/2,y=420;c.save();rr(c,x,y,cw,chh,40);c.clip();
 if(EYE){const ih=EYE.height,iw=EYE.width,sw=iw*.62,sh=sw*chh/cw;c.drawImage(EYE,iw*.3,Math.max(0,ih*.62-sh/2),sw,Math.min(ih,sh),x,y,cw,chh)}
 const sy=y+chh*(.5+.48*Math.sin((t-tA)*7));if(t<tB){const g=c.createLinearGradient(0,sy-30,0,sy+30);g.addColorStop(0,'rgba(48,176,199,0)');g.addColorStop(.5,'rgba(120,230,255,.75)');g.addColorStop(1,'rgba(48,176,199,0)');c.fillStyle=g;c.fillRect(x,sy-30,cw,60)}
 c.restore();const ok=t>=tB,col=ok?U.grn:'#fff';[[x,y,1,1],[x+cw,y,-1,1],[x,y+chh,1,-1],[x+cw,y+chh,-1,-1]].forEach(([a,b,sx,sy2])=>line(c,[[a+sx*8,b+sy2*70],[a+sx*8,b+sy2*8],[a+sx*70,b+sy2*8]],col,9));
 T(c,ok?'Genkendt':'Face ID',SW/2,y+chh+80,34,700,ok?U.grn:'#fff','center');if(ok){const e=pop(t,tB);c.save();c.translate(SW/2,y+chh+150);c.scale(e,e);circ(c,0,0,40,U.grn);check(c,0,0,44,'#fff',8);c.restore()}
 c.restore()}
function settingsRoot(c,t,clock,hl){bg(c);statusBar(c,clock);bigTitle(c,'Indstillinger',170);RR(c,24,196,SW-48,62,18,'#e3e3e8');T(c,'Søg',70,238,28,400,U.sub);
 RR(c,24,282,SW-48,120,22,U.cell);circ(c,86,342,40,'#4a4a52');T(c,'NC',86,354,30,700,'#fff','center');T(c,'Noah',146,334,32,700);T(c,'Konto, iCloud og mere',146,372,23,400,U.sub);
 const rows=[['plane',U.org,'Flytilstand','tog'],['wifi',U.blue,'Wi-Fi','Hjem'],['bt',U.blue,'Bluetooth','Til'],['cell',U.grn,'Mobildata','']];
 RR(c,24,426,SW-48,rows.length*80,22,U.cell);rows.forEach((r,i)=>{const y=426+i*80;icoBox(c,44,y+16,48,r[1],r[0]);T(c,r[2],112,y+51,29,500);if(r[3]==='tog')toggle(c,SW-148,y+9,0);else{T(c,r[3],SW-80,y+51,27,400,U.sub,'right');line(c,[[SW-62,y+30],[SW-52,y+40],[SW-62,y+50]],'#c4c4c8',4)}if(i)RR(c,112,y,SW-136,2,1,U.sep)});
 const y2=770,r2=[['moon',U.pur,'Fokus'],['bell',U.red,'Notifikationer'],['gear','#8e8e93','Indstilling']];RR(c,24,y2,SW-48,r2.length*80,22,U.cell);
 r2.forEach((r,i)=>{const y=y2+i*80;if(i===2&&hl>0){c.save();c.globalAlpha=hl;RR(c,24,y,SW-48,80,i===2?22:0,'#d8d8de');c.restore()}icoBox(c,44,y+16,48,r[1],r[0]);T(c,r[2],112,y+51,29,i===2?700:500);if(i===2)T(c,'Lose-lose',SW-80,y+51,27,400,U.sub,'right');line(c,[[SW-62,y+30],[SW-52,y+40],[SW-62,y+50]],'#c4c4c8',4);if(i)RR(c,112,y,SW-136,2,1,U.sep)});
 RR(c,24,1030,SW-48,160,22,U.cell);icoBox(c,44,1046,48,'#0a84ff','globe');T(c,'Generelt',112,1081,29,500);RR(c,112,1110,SW-136,2,1,U.sep);icoBox(c,44,1126,48,'#ff2d55','person');T(c,'Skærmtid',112,1161,29,500);homeBar(c)}
function settingsWin(c,t,clock,tW,multi){bg(c);statusBar(c,clock);backBtn(c,t,'Indstillinger');bigTitle(c,'Indstilling');
 T(c,'TILSTAND',48,282,22,600,U.sub);const opts=['Lose-lose','Win-lose','Lose-win','Win-win'];RR(c,24,298,SW-48,opts.length*84,22,U.cell);const on=t>=tW;
 opts.forEach((o,i)=>{const y=298+i*84;if(i===3&&t>=tW-.06&&t<tW+.35){c.save();c.globalAlpha=1-lin(t,tW+.1,tW+.35);RR(c,24,y,SW-48,84,22,'#d8d8de');c.restore()}
  T(c,o,48,y+55,32,i===3&&on?800:500,i===3&&on?U.tx:'#333');if((i===0&&!on)||(i===3&&on))check(c,SW-72,y+42,30,U.blue,6);if(i)RR(c,48,y,SW-72,2,1,U.sep)});
 const ky=298+opts.length*84+40;RR(c,24,ky,SW-48,90,22,U.cell);T(c,'Win-win hele dagen',48,ky+58,30,600);toggle(c,SW-148,ky+14,lin(t,tW,tW+.12));
 T(c,'Gælder fra du åbner dine øjne.',48,ky+132,23,400,U.sub);tap(c,SW/2,298+3*84+42,t,tW);
 if(multi){const list=['Wi-Fi','Bluetooth','Fokus','Lyd','Skærm','Batteri','Privatliv'];list.forEach((n,i)=>{const y=ky+170+i*84,k=pop(t,tW+.05+i*.04,.18);RR(c,24,y,SW-48,80,i===0?22:0,U.cell);T(c,n+': Win-win',48,y+52,27,600);toggle(c,SW-148,y+9,lin(t,tW+.05+i*.04,tW+.17+i*.04));if(i)RR(c,48,y,SW-72,2,1,U.sep)})}
 homeBar(c)}
function chorusScreen(c,t,base,clock){const tA=base[2],tB=base[4],tI=base[6],tW=base[7];
 if(t<tB+.25){faceId(c,t,tA,tB,0,clock);return}
 const unl=lin(t,tB+.25,tB+.45);if(t<tI){c.save();settingsRoot(c,t,clock,lin(t,tI-.12,tI));if(unl<1){c.restore();c.save();c.translate(0,-SH*eio(unl));faceId(c,t,tA,tB,0,clock)}c.restore();return}
 push(c,t,tI,cc=>settingsRoot(cc,t,clock,1),cc=>settingsWin(cc,t,clock,tW,base===B16),.24)}
const B0w=[0,1,2,3,4,5,6,7].map(w0),B16=[0,1,2,3,4,5,6,7].map(k=>WT(29,k));
S[0]=(c,t)=>chorusScreen(c,t,B0w,'07:00');
// --- 1: ‹ Tilbage -> Sengetid -> sms til Gud
function sleepScr(c,t,tS){const dk=lin(t,tS,tS+.35);bg(c,mixc('#f2f2f7','#0d0c1d',dk));statusBar(c,'07:01',dk>.5);backBtn(c,t,'Ur');bigTitle(c,'Søvn',208,dk>.5?'#fff':U.tx);
 RR(c,24,250,SW-48,330,28,dk>.5?'#1c1b33':U.cell);T(c,'SENGETID',64,310,22,700,dk>.5?'#9b9bd6':U.sub);T(c,'07:05',64,400,84,700,dk>.5?'#fff':U.tx);T(c,'– op igen 07:06',64,450,26,500,dk>.5?'#aaa':U.sub);
 c.save();c.translate(SW-150,400);c.scale(1.3,1.3);c.fillStyle=dk>0?mixc('#8e8e93','#bf9bff',dk):'#8e8e93';RR(c,-60,-10,120,40,8,c.fillStyle);RR(c,-60,-40,24,70,6,c.fillStyle);RR(c,-34,-28,40,22,10,dk>0?'#fff':'#c7c7cc');RR(c,-64,28,10,20,3,c.fillStyle);RR(c,52,28,10,20,3,c.fillStyle);c.restore();
 const bk=t>=tS;RR(c,24,620,SW-48,120,60,bk?'#5e5ce6':U.blue);T(c,bk?'Godnat … igen':'Gå i seng',SW/2,695,36,700,'#fff','center');tap(c,SW/2,680,t,tS);
 if(dk>0){c.save();c.globalAlpha=dk;glyphAt(c,'moon',SW/2,900,4,'#bf9bff');T(c,'Søvn-fokus er slået til',SW/2,1040,28,600,'#bdbde6','center');c.restore()}homeBar(c,dk>.5)}
function glyphAt(c,g,x,y,s,col='#fff'){c.save();c.translate(x,y);c.scale(s,s);glyph(c,g,col);c.restore()}
function cloudAv(c,x,y,r){const g=c.createLinearGradient(0,y-r,0,y+r);g.addColorStop(0,'#9fd4ff');g.addColorStop(1,'#3e8ede');c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle=g;c.fill();
 c.fillStyle='#fff';c.beginPath();c.arc(x-r*.28,y+r*.12,r*.3,0,TAU);c.arc(x+r*.12,y-r*.05,r*.38,0,TAU);c.arc(x+r*.42,y+r*.18,r*.24,0,TAU);c.rect(x-r*.5,y+r*.1,r*1.05,r*.3);c.fill();
 c.save();c.strokeStyle='#ffd60a';c.lineWidth=r*.1;c.beginPath();c.ellipse(x,y-r*.66,r*.42,r*.12,0,0,TAU);c.stroke();c.restore()}
function chatHead(c,name,av,sub,dark){bg(c,dark?'#000':'#fff');statusBar(c,'07:02',dark);RR(c,0,70,SW,160,0,dark?'#1c1c1e':'#f6f6f8');line(c,[[42,128],[28,142],[42,156]],U.blue,5);av(c,SW/2,132,46);T(c,name,SW/2,212,24,600,dark?'#fff':U.tx,'center');if(sub==='v'){const bx=SW/2+TW(c,name,24,600)/2+18;circ(c,bx,204,12,U.blue);check(c,bx,204,12,'#fff',3)}else if(sub)T(c,sub,SW/2+TW(c,name,24,600)/2+8,212,18,600,U.blue,'left');RR(c,0,230,SW,2,0,U.sep)}
function gudChat(c,t){const v=k=>WT(2,k);chatHead(c,'Gud',cloudAv,'v');
 T(c,'I går 07:02',SW/2,290,20,500,U.sub,'center');bubble(c,'Tak',true,310,1,'#bcd8ff','#fff');T(c,'Tirsdag 07:01',SW/2,430,20,500,U.sub,'center');bubble(c,'Tak',true,450,1,'#bcd8ff','#fff');
 T(c,'I dag '+(t>=v(2)?'07:02':''),SW/2,570,20,500,U.sub,'center');let y=590;const h1=bubble(c,'Tak',true,y,lin(t,v(2)-.02,v(2)+.14),U.blue);if(t>=v(2))y+=h1+12;
 const h2=bubble(c,'til Gud',true,y,lin(t,v(4)-.02,v(4)+.14),U.blue);if(t>=v(4))y+=h2+12;const h3=bubble(c,'igen',true,y,lin(t,v(5)-.02,v(5)+.14),U.blue);if(t>=v(5))y+=h3+12;
 if(t>=v(5)+.1&&t<v(6)){const d=Math.floor(t*6)%3;RR(c,24,y+10,110,60,30,'#e9e9eb');for(let i=0;i<3;i++)circ(c,52+i*26,y+40,8,i===d?'#8e8e93':'#c7c7cc')}
 if(t>=v(6)){bubble(c,'okay',false,y+10,lin(t,v(6)-.02,v(6)+.14),'#e9e9eb',U.tx);T(c,'Læst',SW-28,y,20,500,U.sub,'right')}
 RR(c,0,SH-150,SW,150,0,'#f6f6f8');RR(c,96,SH-128,SW-130,62,31,'#fff');c.save();rr(c,96,SH-128,SW-130,62,31);c.strokeStyle='#d1d1d6';c.lineWidth=2;c.stroke();c.restore();T(c,'iMessage',122,SH-86,24,400,'#c7c7cc');circ(c,52,SH-97,26,'#e5e5ea');T(c,'+',52,SH-86,34,400,'#8e8e93','center');homeBar(c)}
S[1]=(c,t)=>{const w=k=>WT(1,k),tb=w(3);if(t<tb){settingsWin(c,t,'07:01',w0(7),false);backBtn(c,t,'Indstillinger',lin(t,tb-.2,tb));tap(c,90,118,t,tb);return}
 if(t<4.47){push(c,t,tb,cc=>settingsWin(cc,t,'07:01',w0(7),false),cc=>sleepScr(cc,t,w(5)),.22);return}
 push(c,t,4.47,cc=>sleepScr(cc,t,w(5)),cc=>gudChat(cc,t),.22)};
// --- 2: kortet over Nørrebro søger -> bølger -> kompas
function mapScr(c,t){const w=k=>WT(3,k),z=1+.5*eo(lin(t,w(2),w(2)+.3))*(t<w(5)?1:1)-(t>=w(5)?.75*eo(lin(t,w(5),w(5)+.35)):0),rot=t>=w(5)?.6*eo(lin(t,w(5),w(5)+.5)):0;
 c.save();c.fillStyle='#ece6da';c.fillRect(0,0,SW,SH);c.translate(SW/2,SH*.5);c.rotate(rot);c.scale(1/z,1/z);c.translate(-SW/2,-SH*.5);
 c.fillStyle='#bfe0c0';c.fillRect(-400,-200,260,520);c.fillRect(700,900,400,500);c.fillStyle='#9cc9f0';c.save();c.translate(SW/2,SH*.5);c.rotate(-.55);RR(c,-900,-300,1800,170,40,'#9cc9f0');c.restore();
 const st=[[-600,520,1400,60,-.55,'#fff'],[-200,-400,46,2400,.2,'#ffe28a'],[-400,1000,1600,34,.05,'#fff'],[200,-300,30,2200,-.25,'#fff'],[-500,200,1700,30,.15,'#fff']];
 st.forEach(([x,y,ww,hh,r,col])=>{c.save();c.translate(SW/2,SH/2);c.rotate(r);RR(c,x-SW/2,y-SH/2,ww,hh,8,col);c.restore()});
 c.save();c.translate(SW/2,SH/2);c.rotate(.2);T(c,'Nørrebrogade',-40,-150,26,600,'#8a7a50','left');c.restore();c.save();c.translate(SW/2,SH/2);c.rotate(-.55);T(c,'Søerne',-200,-210,28,600,'#3d7fb8','left');T(c,'Dronning Louises Bro',80,-240,22,500,'#666','left');c.restore();
 T(c,'Jagtvej',80,820,24,600,'#777','left');T(c,'NØRREBRO',120,1180,34,800,'rgba(90,80,60,.45)','left');c.restore();
 const pr=(t*1.4)%1;circ(c,SW/2,SH*.5,30+pr*80,`rgba(10,132,255,${.3*(1-pr)})`);circ(c,SW/2,SH*.5,24,'#fff');circ(c,SW/2,SH*.5,17,U.blue);
 if(t>=w(5)){c.save();c.globalAlpha=lin(t,w(5),w(5)+.15);for(const[x,y]of[[160,560],[470,820],[220,980]]){T(c,'?',x,y,80,800,'rgba(255,59,48,.8)','center')}c.restore()}
 const full='Hvor er vi henne?',n=Math.round(full.length*lin(t,w(0)-.05,w(2)+.15));statusBar(c,'08:12');c.save();c.shadowColor='rgba(0,0,0,.18)';c.shadowBlur=20;RR(c,22,88,SW-44,90,26,'rgba(255,255,255,.96)');c.restore();
 c.save();c.strokeStyle='#8e8e93';c.lineWidth=4;c.beginPath();c.arc(64,128,13,0,TAU);c.stroke();line(c,[[74,138],[84,148]],'#8e8e93',4);c.restore();T(c,full.slice(0,n)+(Math.floor(t*4)%2&&n<full.length?'|':''),96,145,32,500,U.tx);
 if(t>=w(5)+.12){const k=pop(t,w(5)+.12);c.save();c.translate(SW/2,SH-260);c.scale(k,k);c.shadowColor='rgba(0,0,0,.2)';c.shadowBlur=24;RR(c,-SW/2+24,-90,SW-48,180,30,'#fff');c.shadowBlur=0;T(c,'Placering ukendt',0,-14,34,800,U.tx,'center');T(c,'Ingen GPS-forbindelse',0,36,26,500,U.sub,'center');c.restore()}
 const wk=lin(t,WT(4,0),WT(4,0)+.2);if(wk>0){c.save();for(let i=0;i<5;i++){const ph=((t-WT(4,0))*1.6+i/5)%1;c.globalAlpha=wk*(1-ph);c.strokeStyle=U.blue;c.lineWidth=7;c.beginPath();c.arc(SW/2,SH*.5,40+ph*420,0,TAU);c.stroke()}c.restore();
  c.save();c.globalAlpha=wk;const pts=[];for(let x=40;x<=SW-40;x+=6)pts.push([x,SH*.8+Math.sin((x-40)/52+t*9)*34]);line(c,pts,U.blue,8);T(c,'BØLGELÆNGDE',SW/2,SH*.8-70,30,800,U.blue,'center');c.restore()}homeBar(c)}
function compassScr(c,t){const tc=WT(4,1),tl=WT(4,2);bg(c,'#000');statusBar(c,'08:13',true);const cx=SW/2,cy=640,R0=250;
 const spin=t<tl?(t-tc)*14+Math.sin((t-tc)*31)*.4:0,ang=t<tl?spin:-.0*1;c.save();c.translate(cx,cy);c.rotate(-ang);
 for(let i=0;i<120;i++){const a=i/120*TAU,l=i%10===0?36:i%5===0?24:14;c.strokeStyle=i%10===0?'#fff':'#777';c.lineWidth=i%10===0?4:2.5;c.beginPath();c.moveTo(Math.sin(a)*R0,-Math.cos(a)*R0);c.lineTo(Math.sin(a)*(R0-l),-Math.cos(a)*(R0-l));c.stroke()}
 [['N',0,U.red],['Ø',1,'#fff'],['S',2,'#fff'],['V',3,'#fff']].forEach(([s,i,col])=>{const a=i*PI/2;c.save();c.translate(Math.sin(a)*(R0-80),-Math.cos(a)*(R0-80));c.rotate(a);T(c,s,0,16,48,700,col,'center');c.restore()});c.restore();
 line(c,[[cx,cy-R0-30],[cx,cy-R0+30]],t>=tl?U.red:'#fff',8);line(c,[[cx-60,cy],[cx+60,cy]],'#555',3);line(c,[[cx,cy-60],[cx,cy+60]],'#555',3);
 const deg=t>=tl?0:Math.round((((ang*180/PI)%360)+360)%360);T(c,deg+'° '+(deg<23||deg>337?'N':deg<68?'NØ':deg<113?'Ø':deg<158?'SØ':deg<203?'S':deg<248?'SV':deg<293?'V':'NV'),cx,cy+R0+120,72,300,'#fff','center');
 T(c,'55°41′ N  12°33′ Ø',cx,cy+R0+180,28,500,'#aaa','center');T(c,'København N',cx,cy+R0+222,28,500,'#aaa','center');if(t>=tl){const k=pop(t,tl);c.save();c.translate(cx,cy+R0+300);c.scale(k,k);RR(c,-150,-34,300,68,34,U.grn);T(c,'Retning fundet',0,10,26,700,'#fff','center');c.restore()}homeBar(c,true)}
S[2]=(c,t)=>{const tc=WT(4,1)-.18;if(t<tc)mapScr(c,t);else push(c,t,tc,cc=>mapScr(cc,t),cc=>compassScr(cc,t),.2)};
// --- 3: Kontrolcenter (Forstyr ikke + 160 BPM) -> gruppen "Shabsne"
function ccScr(c,t){const tI=WT(5,0),tF=WT(5,2);homeScreen(c,t);c.save();c.fillStyle='rgba(20,20,28,.72)';c.fillRect(0,0,SW,SH);c.restore();statusBar(c,'09:30',true);
 const tile=(x,y,w,h)=>RR(c,x,y,w,h,36,'rgba(255,255,255,.16)');tile(32,110,280,280);[[0,0,'plane',U.org,0],[1,0,'cell',U.grn,1],[0,1,'wifi',U.blue,1],[1,1,'bt',U.blue,1]].forEach(([i,j,g,col,on])=>{circ(c,102+i*140,180+j*140,50,on?col:'rgba(255,255,255,.25)');glyphAt(c,g,102+i*140,180+j*140,1.6)});
 tile(328,110,280,280);if(EYE){c.save();rr(c,350,132,110,110,20);c.clip();c.drawImage(EYE,EYE.width*.45,0,EYE.height*1.1,EYE.height,350,132,110,110);c.restore()}T(c,'winwin',350,290,28,700,'#fff');T(c,'Noah Carter',350,326,22,500,'#bbb');
 const fk=t>=tF;const bars=14;for(let i=0;i<bars;i++){const h=fk?14+Math.abs(Math.sin(t*16.75+i*1.3))*44*(1-((t-B0)/BEAT%1)*.5):10;RR(c,352+i*17,372-h,10,h,4,fk?U.pink:'rgba(255,255,255,.4)')}
 if(fk){const k=pop(t,tF);c.save();c.translate(468,212);c.scale(k,k);RR(c,-6,-30,140,60,20,U.pink);T(c,'160 BPM',64,10,24,800,'#fff','center');c.restore();T(c,'MIN FREKVENS',350,256+0,18,800,U.pink)}
 const fo=t>=tI;tile(32,410,576,130);circ(c,100,475,40,fo?U.pur:'rgba(255,255,255,.25)');glyphAt(c,'moon',100,475,1.5);T(c,fo?'Forstyr ikke':'Fokus',160,468,32,700,'#fff');T(c,fo?'Til · indadvendt':'Fra',160,508,24,500,fo?'#cfc6ff':'#bbb');tap(c,100,475,t,tI);
 tile(32,560,280,280);tile(328,560,280,280);c.save();c.globalAlpha=.9;RR(c,60,600,40,200,16,'rgba(255,255,255,.3)');RR(c,60,700,40,100,16,'#fff');RR(c,356,600,40,200,16,'rgba(255,255,255,.3)');RR(c,356,660,40,140,16,'#fff');c.restore();
 [[120,880],[260,880],[400,880],[540,880]].forEach(([x,y],i)=>{circ(c,x,y+40,52,'rgba(255,255,255,.16)')});homeBar(c,true)}
function groupAv(c,x,y,r){[['#ff9f0a','B',-1.1],['#30d158','O',0],['#64d2ff','M',1.1]].forEach(([col,l,o])=>{circ(c,x+o*r*.7,y,r*.62,'#fff');circ(c,x+o*r*.7,y,r*.56,col);T(c,l,x+o*r*.7,y+r*.2,r*.55,800,'#fff','center')})}
function shabsScr(c,t){const w=k=>WT(6,k),tx=w(6);chatHead(c,'Shabsne',groupAv,'4 personer ›');
 let y=270;const msgs=[['B','hvem kommer i aften?',10.0],['O','os 3 + dig?',10.3]];msgs.forEach(([who,txt,t0])=>{T(c,who==='B'?'Bilal':'Omar',40,y+4,18,600,U.sub);const h=bubble(c,txt,false,y+12,lin(t,t0-.3,t0),'#e9e9eb',U.tx,28);y+=h+44});
 const hb=bubble(c,'er jeg ikk\' én af jer?',true,y,lin(t,w(4)-.05,w(4)+.12),U.blue,'#fff',28);if(t>=w(4))y+=hb+18;
 if(t>=w(2)&&t<tx){const d=Math.floor(t*6)%3;RR(c,24,y+10,110,60,30,'#e9e9eb');for(let i=0;i<3;i++)circ(c,52+i*26,y+40,8,i===d?'#8e8e93':'#c7c7cc')}
 if(t>=tx){const k=pop(t,tx);c.save();c.translate(SW/2,y+60);c.scale(k,k);RR(c,-292,-36,584,72,36,'#ffe5e5');T(c,'Du blev fjernet fra gruppen',0,10,27,700,U.red,'center');c.restore();
  RR(c,0,SH-170,SW,170,0,'#f6f6f8');T(c,'Du er ikke længere med i "Shabsne".',SW/2,SH-100,24,500,U.sub,'center')}
 else{RR(c,0,SH-150,SW,150,0,'#f6f6f8');RR(c,96,SH-128,SW-130,62,31,'#fff');T(c,'iMessage',122,SH-86,24,400,'#c7c7cc')}homeBar(c)}
S[3]=(c,t)=>{const t1=WT(6,0)-.2;if(t<t1)ccScr(c,t);else push(c,t,t1,cc=>ccScr(cc,t),cc=>shabsScr(cc,t),.22)};
// --- 4: opkald sat på hold -> vrikkende ikoner, DU kan ikke passe ind
function callScr(c,t){const w=k=>WT(7,k);const hold=(t>=w(1)&&t<w(2))||t>=w(3);const g=c.createLinearGradient(0,0,0,SH);g.addColorStop(0,'#3a4a5c');g.addColorStop(1,'#141a22');c.fillStyle=g;c.fillRect(0,0,SW,SH);statusBar(c,'10:04',true);
 circ(c,SW/2,270,80,'#6b7a8c');glyph2person(c,SW/2,270,80);T(c,'Ukendt',SW/2,420,50,600,'#fff','center');
 const st=t<w(0)?'ringer …':hold?'Venter …':'Hallo?';T(c,st,SW/2,470,32,500,hold?U.org:'#cfd8e3','center');if(t>=w(0)){const s=Math.floor((t-w(0)+1)*1);T(c,'00:0'+Math.min(9,s),SW/2,515,26,500,'#9fb0c2','center')}
 const btn=[['lyd fra','mic'],['tastatur','pad'],['højttaler','spk'],['tilføj','add'],['vent','hold'],['kontakter','con']];
 btn.forEach(([lab,kind],i)=>{const x=110+(i%3)*210,y=700+Math.floor(i/3)*210;const on=kind==='hold'&&hold;circ(c,x,y,72,on?'#fff':'rgba(255,255,255,.18)');
  if(kind==='hold'){RR(c,x-18,y-24,12,48,4,on?'#111':'#fff');RR(c,x+6,y-24,12,48,4,on?'#111':'#fff')}else{c.save();c.globalAlpha=.85;circ(c,x,y,14,'#fff');c.restore()}T(c,lab,x,y+110,24,500,'#fff','center');if(kind==='hold'){tap(c,x,y,t,w(1));tap(c,x,y,t,w(3))}});
 circ(c,SW/2,1150,76,U.red);c.save();c.translate(SW/2,1150);c.rotate(2.36);RR(c,-36,-12,72,24,12,'#fff');c.restore();homeBar(c,true)}
function glyph2person(c,x,y,r){circ(c,x,y-r*.2,r*.32,'#dfe6ee');c.save();c.beginPath();c.arc(x,y,r,0,TAU);c.clip();c.beginPath();c.arc(x,y+r*.75,r*.6,0,TAU);c.fillStyle='#dfe6ee';c.fill();c.restore()}
const DUPOS=[[40,1080],[200,960],[330,700],[440,540],[300,500]];
function jiggleScr(c,t){const w=k=>WT(8,k);homeScreen(c,t,{jiggle:true});RR(c,SW-170,84,140,52,26,'rgba(255,255,255,.3)');T(c,'Færdig',SW-100,120,24,700,'#fff','center');
 const tt=[w(0),w(1),w(2),w(5),w(6)];let j=0;tt.forEach((t0,i)=>{if(t>=t0)j=i});const a=DUPOS[Math.max(0,j-1)],b=DUPOS[j],e=eo(lin(t,tt[j],tt[j]+.12));let x=lerp(a[0],b[0],e),y=lerp(a[1],b[1],e);
 const bad=t>=w(7);if(bad){const u=lin(t,w(7),w(7)+.35);x=lerp(DUPOS[4][0],SW/2-60,eo(u));y=lerp(DUPOS[4][1],1060,eo(u))+Math.sin(u*PI)*-40}
 if(t<w(7)+.5){c.save();c.translate(x+56,y+56);c.rotate(Math.sin(t*30)*.06);c.scale(1.15,1.15);c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=28;c.shadowOffsetY=14;appIcon(c,-56,-56,112,'du',U.pink);c.restore();T(c,'DU',x+56,y+150,22,800,'#fff','center');
  circ(c,x+80,y+90,26,'rgba(200,200,210,.55)')}
 if(bad){const k=pop(t,w(7));c.save();c.translate(SW/2,SH*.62);c.scale(k,k);c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=30;RR(c,-270,-120,540,240,36,'rgba(245,245,247,.97)');c.shadowBlur=0;
  T(c,'Ingen plads',0,-40,36,800,U.tx,'center');T(c,'«DU» kan ikke passe ind',0,6,26,500,'#333','center');T(c,'på hjemmeskærmen.',0,40,26,500,'#333','center');RR(c,-270,72,540,2,0,U.sep);T(c,'OK',0,108,30,600,U.blue,'center');c.restore()}}
S[4]=(c,t)=>{const t1=WT(8,0)-.2;if(t<t1)callScr(c,t);else push(c,t,t1,cc=>callScr(cc,t),cc=>jiggleScr(cc,t),.22)};
// --- 5: Gentag-knappen (recidiv) -> Minder: sandkassen før og nu
function musicScr(c,t){const tr=WT(9,0),ts=WT(9,1);const g=c.createLinearGradient(0,0,0,SH);g.addColorStop(0,'#3b3b44');g.addColorStop(1,'#101014');c.fillStyle=g;c.fillRect(0,0,SW,SH);statusBar(c,'11:20',true);RR(c,SW/2-40,96,80,10,5,'rgba(255,255,255,.35)');
 c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=40;rr(c,60,150,SW-120,SW-120,26);c.clip();if(EYE)c.drawImage(EYE,EYE.width*.38,0,EYE.height*1.02,EYE.height,60,150,SW-120,SW-120);c.restore();
 T(c,'winwin',60,SW+130,44,800,'#fff');T(c,'Noah Carter',60,SW+176,32,500,'#c8c8d0');const p=((t-15.05)/54+.31)%1;RR(c,60,SW+230,SW-120,10,5,'rgba(255,255,255,.25)');RR(c,60,SW+230,(SW-120)*p,10,5,'#fff');
 T(c,'1:23',60,SW+278,22,500,'#aaa');T(c,'-1:49',SW-60,SW+278,22,500,'#aaa','right');
 const cy=SW+390;c.fillStyle='#fff';[[-170,-1],[0,0],[170,1]].forEach(([dx,d])=>{c.save();c.translate(SW/2+dx,cy);if(d===0){RR(c,-26,-36,18,72,5,'#fff');RR(c,8,-36,18,72,5,'#fff')}else{c.scale(d,1);for(const o of[-24,8]){c.beginPath();c.moveTo(o-16,-24);c.lineTo(o+16,0);c.lineTo(o-16,24);c.fill()}}c.restore()});
 const rk=t>=tr,ry=cy+150;circ(c,SW-110,ry,46,rk?'#fff':'rgba(255,255,255,0)');c.save();c.strokeStyle=rk?'#111':'#fff';c.lineWidth=5;c.beginPath();c.moveTo(SW-134,ry+8);c.lineTo(SW-134,ry-10);c.lineTo(SW-90,ry-10);c.moveTo(SW-86,ry-8);c.lineTo(SW-86,ry+10);c.lineTo(SW-130,ry+10);c.stroke();c.restore();
 if(rk){T(c,'1',SW-110,ry+8,20,800,'#111','center');const k=pop(t,tr);c.save();c.translate(SW-110,ry-90);c.scale(k,k);RR(c,-110,-30,220,60,30,U.pink);T(c,'GENTAG: TIL',0,9,24,800,'#fff','center');c.restore()}
 if(t>=ts){const n=Math.floor(lerp(1,2200,eo(lin(t,ts,ts+.6))));const k=pop(t,ts);c.save();c.translate(SW/2,ry+104);c.scale(k,k);T(c,'Afspillet '+n.toLocaleString('da-DK')+' gange',0,0,32,800,'#ffd60a','center');c.restore()}
 c.save();c.globalAlpha=.6;c.strokeStyle='#fff';c.lineWidth=5;c.beginPath();c.moveTo(96,ry-14);c.lineTo(140,ry+14);c.moveTo(96,ry+14);c.lineTo(140,ry-14);c.stroke();c.restore();homeBar(c,true)}
function sandPhoto(c,x,y,w,h,grown,sep){c.save();rr(c,x,y,w,h,18);c.clip();const g=c.createLinearGradient(0,y,0,y+h);g.addColorStop(0,sep?'#d8c49a':'#8ec5f0');g.addColorStop(.55,sep?'#e8d6ae':'#cfe8f7');g.addColorStop(.56,sep?'#c9a96e':'#e6c98a');g.addColorStop(1,sep?'#b38f55':'#d9b26e');c.fillStyle=g;c.fillRect(x,y,w,h);
 c.fillStyle=sep?'#8b6a3c':'#8a5a2b';c.fillRect(x+w*.08,y+h*.62,w*.84,h*.06);c.fillRect(x+w*.08,y+h*.62,w*.05,h*.3);c.fillRect(x+w*.87,y+h*.62,w*.05,h*.3);
 const sc=grown?1.5:1;[[.34,'#2b2b33'],[.64,'#3a2a2a']].forEach(([fx,col])=>{const cx=x+w*fx,base=y+h*.88,hh=h*.22*sc;c.fillStyle=sep?'#5a4630':col;circ(c,cx,base-hh-h*.06*sc,h*.06*sc,c.fillStyle);RR(c,cx-h*.07*sc,base-hh,h*.14*sc,hh,h*.04,c.fillStyle);
  if(!grown){c.fillStyle='#ff3b30';c.beginPath();c.moveTo(cx+h*.1,base);c.lineTo(cx+h*.18,base);c.lineTo(cx+h*.2,base-h*.09);c.lineTo(cx+h*.08,base-h*.09);c.fill()}});
 if(sep){c.fillStyle='rgba(120,80,30,.18)';c.fillRect(x,y,w,h)}c.restore();c.save();rr(c,x,y,w,h,18);c.strokeStyle='rgba(0,0,0,.12)';c.lineWidth=2;c.stroke();c.restore()}
function memScr(c,t){const w=k=>WT(10,k);bg(c,'#fff');statusBar(c,'11:21');T(c,'Minder',32,180,52,800);T(c,'For dig',32,226,26,600,U.sub);
 const two=t>=w(2);const e=eio(lin(t,w(2),w(2)+.3));const W1=lerp(SW-64,(SW-80)/2,e);
 sandPhoto(c,32,270,W1,640,false,true);T(c,'FOR 15 ÅR SIDEN',48,310,22,800,'#fff');
 if(two){c.save();c.globalAlpha=e;sandPhoto(c,32+W1+16,270,(SW-80)/2,640,true,false);T(c,'I DAG',48+W1+16,310,22,800,'#fff');c.restore()}
 T(c,t>=w(2)?'Stadig de samme':'Sandkassen',32,990,44,800,U.tx);T(c,'Nørrebro · '+(t>=w(4)?'2009 – 2024':'2009'),32,1036,26,500,U.sub);homeBar(c)}
S[5]=(c,t)=>{const t1=WT(10,0)-.22;if(t<t1)musicScr(c,t);else push(c,t,t1,cc=>musicScr(cc,t),cc=>memScr(cc,t),.22)};
// --- 6: B.O-notifikationer -> karakterer: 12-taller
function boScr(c,t){const b=[WT(11,0),WT(11,2)];homeScreen(c,t);c.save();c.fillStyle='rgba(0,0,0,.25)';c.fillRect(0,0,SW,SH);c.restore();statusBar(c,'12:45',true);
 b.forEach((t0,i)=>{const k=lin(t,t0-.04,t0+.12);notif(c,100+(i===0?130*eo(lin(t,b[1],b[1]+.15)):0),'msg','#34c759','B.O','ah'+(i?' ah':''),k,'nu',false)});
 if(t>=b[0]){const k=pop(t,b[0]);c.save();c.translate(SW/2,560);c.scale(k,k);T(c,'B.O',0,60,200,400,'#fff','center','Anton');c.restore()}homeBar(c,true)}
function gradeScr(c,t){const w=k=>WT(12,k);bg(c);statusBar(c,'12:46');bigTitle(c,'Karakterer',170);T(c,'3.B · Skoleportal',32,214,24,500,U.sub);
 const top=t>=w(4);RR(c,24,250,SW-48,190,26,top?'#fff4d6':U.cell);T(c,'PLACERING I KLASSEN',52,300,22,800,top?'#b07800':U.sub);T(c,top?'#1':'—',52,404,96,800,top?'#e0a100':'#c7c7cc');T(c,top?'forrest i klassen':'',180,392,30,700,'#b07800');
 const subj=[['Dansk',w(2)],['Matematik',w(4)],['Engelsk',w(6)],['Idræt',w(6)+.12]];RR(c,24,470,SW-48,subj.length*100,26,U.cell);
 subj.forEach(([s,t0],i)=>{const y=470+i*100;T(c,s,52,y+62,32,600);if(i)RR(c,52,y,SW-104,2,1,U.sep);if(t>=t0){const k=pop(t,t0);c.save();c.translate(SW-100,y+50);c.scale(k,k);RR(c,-48,-34,96,68,18,U.grn);T(c,'12',0,13,38,800,'#fff','center');c.restore()}else T(c,'–',SW-100,y+62,32,600,'#c7c7cc','center')});
 T(c,'Snit: '+(t>=w(6)?'12,0':'…'),52,920,30,700,t>=w(6)?U.grn:U.sub);homeBar(c)}
S[6]=(c,t)=>{const t1=WT(12,0)-.2;if(t<t1)boScr(c,t);else push(c,t,t1,cc=>boScr(cc,t),cc=>gradeScr(cc,t),.22)};
// --- 7: kamera-filter: studenterhuen lander og passer
function capPath(c,s){c.save();c.scale(s,s);c.beginPath();c.ellipse(0,-12,128,30,0,0,TAU);c.fillStyle='#fbfbf8';c.fill();c.beginPath();c.moveTo(-122,-10);c.quadraticCurveTo(-118,40,-104,46);c.lineTo(104,46);c.quadraticCurveTo(118,40,122,-10);c.closePath();c.fillStyle='#f4f4f0';c.fill();
 RR(c,-106,20,212,30,6,'#b5121b');RR(c,-106,44,212,10,3,'#111');c.beginPath();c.moveTo(-100,52);c.quadraticCurveTo(0,96,100,52);c.lineTo(80,52);c.quadraticCurveTo(0,74,-80,52);c.closePath();c.fillStyle='#111';c.fill();
 circ(c,0,30,14,'#d4af37');circ(c,0,30,7,'#b5121b');c.restore()}
function camScr(c,t){const w=(l,k)=>WT(l,k);bg(c,'#000');statusBar(c,'13:10',true);T(c,'FOTO',SW/2,SH-260,24,800,U.yel,'center');T(c,'VIDEO',SW/2-140,SH-260,24,600,'#aaa','center');T(c,'PORTRÆT',SW/2+160,SH-260,24,600,'#aaa','center');
 c.save();rr(c,0,100,SW,SH-420,0);c.clip();const g=c.createRadialGradient(SW/2,500,60,SW/2,600,700);g.addColorStop(0,'#4a4a56');g.addColorStop(1,'#15151a');c.fillStyle=g;c.fillRect(0,100,SW,SH-420);
 const hg=c.createLinearGradient(SW/2-160,0,SW/2+160,0);hg.addColorStop(0,'#2a2a32');hg.addColorStop(.7,'#121216');hg.addColorStop(1,'#08080a');c.fillStyle=hg;
 c.beginPath();c.moveTo(SW/2-300,1000);c.quadraticCurveTo(SW/2-290,800,SW/2-120,780);c.lineTo(SW/2-62,740);c.lineTo(SW/2-62,690);c.lineTo(SW/2+62,690);c.lineTo(SW/2+62,740);c.lineTo(SW/2+120,780);c.quadraticCurveTo(SW/2+290,800,SW/2+300,1000);c.closePath();c.fill();
 c.beginPath();c.ellipse(SW/2,560,128,165,0,0,TAU);c.fill();c.beginPath();c.ellipse(SW/2-126,575,18,34,0,0,TAU);c.ellipse(SW/2+126,575,18,34,0,0,TAU);c.fill();
 c.strokeStyle='rgba(255,255,255,.22)';c.lineWidth=4;c.beginPath();c.ellipse(SW/2,560,128,165,0,-1.1,.5);c.stroke();c.beginPath();c.moveTo(SW/2+120,782);c.quadraticCurveTo(SW/2+280,802,SW/2+296,960);c.stroke();
 if(t>=w(13,2)&&t<w(14,5)){const kk=eo(lin(t,w(13,2),w(13,2)+.25));c.save();c.globalAlpha=.85*kk;const pts=[];for(let j=0;j<6;j++)for(let i=0;i<5;i++){const u=(i-2)/2.4,v=(j-2.6)/3;pts.push([SW/2+u*118*Math.sqrt(1-v*v*.7),560+v*150])}
  c.strokeStyle='rgba(100,210,255,.55)';c.lineWidth=1.6;for(let j=0;j<6;j++)for(let i=0;i<5;i++){const p=pts[j*5+i];if(i<4)line(c,[p,pts[j*5+i+1]],'rgba(100,210,255,.5)',1.6);if(j<5)line(c,[p,pts[j*5+i+5]],'rgba(100,210,255,.5)',1.6);if(i<4&&j<5)line(c,[p,pts[j*5+i+6]],'rgba(100,210,255,.3)',1.2)}
  pts.forEach(p=>circ(c,p[0],p[1],4,'#64d2ff'));c.restore();
  c.save();c.globalAlpha=kk;c.strokeStyle=U.yel;c.lineWidth=5;const bx=SW/2-170,by=370,bw=340,bh=380,L=46;[[bx,by,1,1],[bx+bw,by,-1,1],[bx,by+bh,1,-1],[bx+bw,by+bh,-1,-1]].forEach(([x,y,sx,sy])=>{c.beginPath();c.moveTo(x,y+sy*L);c.lineTo(x,y);c.lineTo(x+sx*L,y);c.stroke()});c.restore();
  T(c,'SPÆNDT',SW/2,330,32,800,'#64d2ff','center')}
 const ts=w(13,5),th=w(14,4),tp=w(14,5);if(t>=ts){const d=lin(t,ts,ts+.3),yy=lerp(150,400,back(d)),sq=t>=th&&t<th+.12?.94:1;c.save();c.translate(SW/2,yy+(t>=tp?6:0));c.rotate(t<tp?(1-d)*.4-.04:0);c.scale(sq,1/sq);capPath(c,1.05);c.restore()}
 if(t>=tp){const k=pop(t,tp);c.save();c.translate(SW/2,880);c.scale(k,k);RR(c,-150,-40,300,80,40,U.grn);check(c,-90,0,34,'#fff',7);T(c,'Passer',20,13,36,800,'#fff','center');c.restore();
  c.save();c.globalAlpha=1-lin(t,tp,tp+.2);c.fillStyle='#fff';c.fillRect(0,100,SW,SH-420);c.restore()}c.restore();
 const fl=['Ingen','Sløret','Student','Sort/hvid'];fl.forEach((n,i)=>{const x=SW/2+(i-2)*130+(t>=ts?0:130),sel=t>=ts?i===2:i===1;circ(c,x,SH-170,sel?52:40,sel?'#fff':'rgba(255,255,255,.25)');if(i===2){c.save();c.translate(x,SH-174);capPath(c,.2);c.restore()}T(c,n,x,SH-100,20,600,sel?U.yel:'#aaa','center')});homeBar(c,true)}
S[7]=camScr;
// --- 8: Oversæt: órale -> "kom så!" + registreret: spansk (Mexico)
function mxFlag(c,x,y,w,h){c.save();rr(c,x,y,w,h,6);c.clip();c.fillStyle='#006847';c.fillRect(x,y,w/3,h);c.fillStyle='#fff';c.fillRect(x+w/3,y,w/3,h);c.fillStyle='#ce1126';c.fillRect(x+2*w/3,y,w/3,h);circ(c,x+w/2,y+h/2,h*.16,'#8a5a2b');c.restore()}
function dkFlag(c,x,y,w,h){c.save();rr(c,x,y,w,h,6);c.clip();c.fillStyle='#c8102e';c.fillRect(x,y,w,h);c.fillStyle='#fff';c.fillRect(x+w*.33,y,w*.12,h);c.fillRect(x,y+h*.43,w,h*.14);c.restore()}
function transScr(c,t){const w=(l,k)=>WT(l,k);bg(c,'#fff');statusBar(c,'14:00');T(c,'Oversæt',SW/2,130,30,700,U.tx,'center');
 const det=t>=w(16,4);RR(c,24,170,SW/2-36,70,35,'#eef3ff');T(c,det?'Spansk':'Registrer',24+(SW/2-36)/2,216,26,700,U.blue,'center');RR(c,SW/2+12,170,SW/2-36,70,35,'#eef3ff');T(c,'Dansk',SW/2+12+(SW/2-36)/2,216,26,700,U.blue,'center');
 const o2=t>=w(15,1);const inp=t>=w(15,0)?(o2?'órale, órale':'órale'):'';T(c,inp,48,360,64,700,U.tx);if(t>=w(15,0)&&!o2&&Math.floor(t*4)%2)RR(c,48+TW(c,inp,64,700)+6,306,4,66,2,U.blue);
 RR(c,24,440,SW-48,2,0,U.sep);if(t>=w(15,0)+.15){const k=pop(t,w(15,0)+.15);c.save();c.translate(48,560);c.scale(k,k);T(c,o2?'kom så! okay!':'kom så!',0,0,64,800,U.blue);c.restore();T(c,'også: «okay», «wow», «fedt»',48,620,26,500,U.sub)}
 if(det){const k=pop(t,w(16,4));c.save();c.translate(SW/2,800);c.scale(k,k);RR(c,-270,-70,540,140,30,'#f2f2f7');mxFlag(c,-240,-40,96,64);T(c,'Registreret sprog:',-124,-10,24,600,U.sub);T(c,'spansk (Mexico)',-124,30,32,800,U.tx);c.restore()}
 if(t>=w(16,2)){c.save();c.globalAlpha=lin(t,w(16,2),w(16,2)+.15);T(c,'"Man sku\' tro …"',48,1000,30,500,'#555');c.restore()}
 const kb=t<w(16,4);if(kb)keyboard(c,SH-470,(t*7|0)%2?'o':'r',['órale','orale','oral'],o2?0:-1);homeBar(c,!kb?false:false)}
S[8]=transScr;
// --- 9: batteri 10 % -> 1 % (træt) -> videoopkald med munden (gaber)
function battScr(c,t){const a=WT(17,2),b=WT(17,5);homeScreen(c,t);const lvl=t<b?.1:.01;statusBar(c,'15:30',true,lvl,lvl<.05?U.red:U.yel);c.save();c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,0,SW,SH);c.restore();
 if(t>=a){const k=pop(t,a);const one=t>=b;c.save();c.translate(SW/2,SH*.42);c.scale(k,k);c.shadowColor='rgba(0,0,0,.4)';c.shadowBlur=30;RR(c,-260,-170,520,340,36,'rgba(245,245,247,.97)');c.shadowBlur=0;
  RR(c,-60,-130,110,50,10,'#fff');c.save();rr(c,-60,-130,110,50,10);c.strokeStyle='#111';c.lineWidth=4;c.stroke();c.restore();RR(c,-54,-124,one?6:18,38,6,one?U.red:U.yel);RR(c,52,-114,8,18,3,'#111');
  T(c,'Lavt batteri',0,-20,36,800,U.tx,'center');T(c,one?'1 % tilbage. Bror, jeg\' træt.':'10 % tilbage',0,24,26,500,one?U.red:'#333','center');RR(c,-260,70,520,2,0,U.sep);T(c,'Strømsparetilstand',0,128,28,600,U.blue,'center');c.restore()}}
function callVid(c,t){const g=WT(18,5),u=WT(18,2);bg(c,'#000');const z=1+.2*eo(lin(t,g,g+.3));
 if(BG){const s=SH*1.12/BG.height,w=BG.width*s;c.save();c.globalAlpha=.8;c.drawImage(BG,SW/2-w*.5,-SH*.06,w,BG.height*s);c.restore()}
 if(LIPS){const wd=SW*1.5,h=wd*LIPS.height/LIPS.width;c.save();c.translate(SW/2,SH*.56);c.scale(z,z);c.drawImage(LIPSF||LIPS,-wd*.5,-h/2,wd,h);
  const o=eo(lin(t,g,g+.32)),my=(338/573-.5)*h,mx=-wd*.04;if(o>0){const gr=c.createRadialGradient(mx,my,6,mx,my,200*o+8);gr.addColorStop(0,'rgba(8,2,4,.97)');gr.addColorStop(.6,'rgba(26,8,12,.88)');gr.addColorStop(1,'rgba(26,8,12,0)');c.fillStyle=gr;c.beginPath();c.ellipse(mx,my,230*o+4,118*o+2,0,0,TAU);c.fill()}c.restore()}
 const sh=c.createLinearGradient(0,0,0,320);sh.addColorStop(0,'rgba(0,0,0,.7)');sh.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=sh;c.fillRect(0,0,SW,320);statusBar(c,'15:31',true,.01,U.red);T(c,'Noah',SW/2,150,40,800,'#fff','center');T(c,'Videoopkald · 00:14',SW/2,190,24,500,'#ddd','center');
 RR(c,SW-196,240,160,236,24,'#2a2a30');c.save();rr(c,SW-196,240,160,236,24);c.clip();circ(c,SW-116,336,42,'#55555e');c.beginPath();c.arc(SW-116,456,68,PI,TAU);c.fillStyle='#55555e';c.fill();c.restore();
 if(t>=u){const k=pop(t,u);c.save();c.translate(SW/2,SH-390);c.scale(k,k);RR(c,-236,-44,472,88,44,'rgba(0,0,0,.62)');T(c,t>=g?'undskyld … *gaber*':'undskyld …',0,13,34,700,'#fff','center');c.restore()}
 [[SW/2-180,'#3a3a3c'],[SW/2,'#3a3a3c'],[SW/2+180,U.red]].forEach(([x,col])=>circ(c,x,SH-200,56,col));homeBar(c,true)}
S[9]=(c,t)=>{const t1=WT(18,0)-.22;if(t<t1)battScr(c,t);else push(c,t,t1,cc=>battScr(cc,t),cc=>callVid(cc,t),.22)};
// --- 10: autokorrektur Noahs ark -> art, Sprog: Dansk
function noteScr(c,t){const w=(l,k)=>WT(l,k),tA=w(19,3);bg(c,'#fffdf5');statusBar(c,'16:20');T(c,'‹ Noter',28,126,28,500,'#c99a00');T(c,'Færdig',SW-30,126,28,700,'#c99a00','right');
 T(c,'Idéer til albummet',32,230,40,800);T(c,'17. dec. 16:20',32,270,22,500,U.sub);
 let s='';if(t>=w(19,0))s='Noahs ';let last='';if(t>=w(19,1)){last=t>=tA?'art':'ark'}const fx=32,fy=380;const s1w=T(c,s,fx,fy,44,500,U.tx);
 if(last){const k=t>=tA?lin(t,tA,tA+.12):0;if(t>=tA){c.save();c.globalAlpha=.25*(1-lin(t,tA+.3,tA+.8));RR(c,fx+s1w-4,fy-44,TW(c,last,44,700)+10,58,8,U.blue);c.restore()}T(c,last,fx+s1w,fy,44,t>=tA?800:500,t>=tA?'#b8860b':U.tx);
  if(t<tA){c.save();c.strokeStyle=U.red;c.lineWidth=3;c.setLineDash([6,5]);c.beginPath();c.moveTo(fx+s1w,fy+10);c.lineTo(fx+s1w+TW(c,last,44,500),fy+10);c.stroke();c.restore()}}
 if(t>=w(19,2))T(c,'f***ing',fx,fy+70,44,500,U.tx);if(t>=tA)T(c,'— kunst.',fx+TW(c,'f***ing ',44,500),fy+70,44,500,'#999');
 keyboard(c,SH-560,t>=w(19,1)&&t<tA?'r':null,['ark','art','arken'],t>=tA-.12&&t<tA+.25?1:-1);tap(c,SW/2,SH-528,t,tA);homeBar(c)}
function langScr(c,t){const td=WT(20,6);bg(c);statusBar(c,'16:21');backBtn(c,t,'Generelt');bigTitle(c,'Sprog og område');T(c,'FORETRUKNE SPROG',48,282,22,600,U.sub);
 const L=[['Dansk','Telefonens sprog'],['English','Engelsk'],['Español','Spansk']];RR(c,24,298,SW-48,L.length*96,22,U.cell);
 L.forEach(([a,b],i)=>{const y=298+i*96;T(c,a,48,y+46,32,i===0?700:500);T(c,b,48,y+80,22,400,U.sub);if(i)RR(c,48,y,SW-72,2,1,U.sep);if(i===0&&t>=td){const k=pop(t,td);c.save();c.translate(SW-80,y+48);c.scale(k,k);check(c,0,0,34,U.blue,7);c.restore()}});
 RR(c,24,620,SW-48,96,22,U.cell);T(c,'Område',48,680,30,500);T(c,'Danmark',SW-120,680,28,600,U.sub,'right');dkFlag(c,SW-104,652,60,40);
 if(t>=td){const k=pop(t,td);c.save();c.translate(SW/2,900);c.scale(k,k);RR(c,-250,-60,500,120,30,'#e8f7ec');check(c,-150,0,40,U.grn,8);T(c,'Dansk 100 %',30,16,40,800,U.grn,'center');c.restore()}homeBar(c)}
S[10]=(c,t)=>{const t1=WT(20,0)-.22;if(t<t1)noteScr(c,t);else push(c,t,t1,cc=>noteScr(cc,t),cc=>langScr(cc,t),.22)};
// --- 11: vejret: 2° husk handsker -> kalenderen: det der passer mig
function glove(c,s,col='#d6141c'){c.save();c.scale(s,s);c.fillStyle=col;c.beginPath();c.moveTo(-40,60);c.bezierCurveTo(-70,40,-72,-30,-40,-58);c.bezierCurveTo(-10,-80,46,-74,58,-36);c.bezierCurveTo(70,0,58,40,40,60);c.closePath();c.fill();
 c.beginPath();c.ellipse(-52,-4,22,34,-.4,0,TAU);c.fill();RR(c,-42,56,84,42,10,'#f2f2f2');RR(c,-42,64,84,8,2,'#d6141c');c.fillStyle='rgba(255,255,255,.25)';c.beginPath();c.ellipse(10,-40,26,12,-.3,0,TAU);c.fill();c.restore()}
function wthrScr(c,t){const w=(l,k)=>WT(l,k);const g=c.createLinearGradient(0,0,0,SH);g.addColorStop(0,'#5a6f8a');g.addColorStop(1,'#2c3a4f');c.fillStyle=g;c.fillRect(0,0,SW,SH);statusBar(c,'17:05',true);
 for(let i=0;i<60;i++){const r=R(i*13),x=r()*SW,y=(r()*SH+t*900)%SH;line(c,[[x,y],[x-6,y+26]],'rgba(255,255,255,.25)',2)}
 T(c,'København',SW/2,200,44,600,'#fff','center');T(c,'2°',SW/2+20,380,170,200,'#fff','center');T(c,'Regn',SW/2,436,32,600,'#dbe4ef','center');T(c,'H: 4°  L: -1°',SW/2,478,28,600,'#dbe4ef','center');
 RR(c,24,540,SW-48,200,30,'rgba(255,255,255,.14)');['Nu','18','19','20','21'].forEach((h,i)=>{const x=80+i*120;T(c,h,x,600,24,600,'#fff','center');c.save();c.translate(x,650);c.fillStyle='#fff';c.beginPath();c.arc(-6,4,14,0,TAU);c.arc(10,0,12,0,TAU);c.fill();c.restore();T(c,(2-(i>2?1:0))+'°',x,712,26,600,'#fff','center')});
 const k=pop(t,w(21,4));if(k>0){c.save();c.translate(SW/2,880);c.scale(k,k);RR(c,-270,-90,540,180,30,'rgba(255,255,255,.95)');c.save();c.translate(-190,0);glove(c,.62);c.restore();T(c,'Husk handsker',-120,-12,36,800,U.tx);T(c,'og hold hovedet varmt',-120,32,26,500,'#555');c.restore()}homeBar(c,true)}
function calScr(c,t){const w=k=>WT(22,k);bg(c,'#fff');statusBar(c,'17:06');T(c,'‹ December',28,126,28,500,U.red);T(c,'torsdag 18.',32,210,48,800);
 for(let h=0;h<9;h++){const y=270+h*110;T(c,String(8+h*2).padStart(2,'0')+':00',32,y+8,20,500,U.sub);RR(c,110,y,SW-140,2,0,'#eee')}
 const ev=[[270,210,'Arbejde','#8e8e93',w(1),'Afvist'],[500,150,'Det andre vil','#8e8e93',w(3),'Afvist'],[670,520,'DET DER PASSER MIG','#34c759',w(4),'Accepteret']];
 ev.forEach(([y,h,txt,col,t0,st],i)=>{const on=t>=t0;c.save();c.globalAlpha=i<2&&on?.45:1;RR(c,116,y,SW-150,h,14,mixc(col,'#ffffff',i===2&&on?.15:.75));RR(c,116,y,8,h,4,col);T(c,txt,140,y+46,i===2?34:28,800,i===2&&on?'#fff':'#333');
  if(on){T(c,st,140,y+86,22,700,i===2?'#fff':U.red);if(i<2){line(c,[[140,y+36],[140+TW(c,txt,28,800),y+36]],U.red,4)}}c.restore();if(on&&i===2){const k=pop(t,t0);c.save();c.translate(SW-90,y+60);c.scale(k,k);circ(c,0,0,34,'#fff');check(c,0,0,32,U.grn,7);c.restore()}});
 homeBar(c)}
S[11]=(c,t)=>{const t1=WT(22,0)-.22;if(t<t1)wthrScr(c,t);else push(c,t,t1,cc=>wthrScr(cc,t),cc=>calScr(cc,t),.22)};
// --- 12: 22:00 -> 2200 København N -> outfit fra gulv og op
function clockScr(c,t){const tu=WT(23,0),tz=WT(23,1);const g=c.createLinearGradient(0,0,0,SH);g.addColorStop(0,'#0b1022');g.addColorStop(1,'#1d1436');c.fillStyle=g;c.fillRect(0,0,SW,SH);statusBar(c,'22:00',true);
 const m=eio(lin(t,tz,tz+.35));T(c,'torsdag 18. december',SW/2,190,28,600,'rgba(255,255,255,.85)','center');
 const dg=['2','2','0','0'],sp=lerp(1,0,m);c.font='600 190px Inter';const cw=c.measureText('0').width,colw=c.measureText(':').width*sp;let x=SW/2-(cw*4+colw)/2;
 dg.forEach((d,i)=>{T(c,d,x+cw/2,420,190,600,m>0?mixc('#ffffff','#ffd60a',m):'#fff','center');x+=cw;if(i===1){c.save();c.globalAlpha=sp;T(c,':',x+colw/2,410,190,600,'#fff','center');c.restore();x+=colw}});
 if(t>=tz){const k=pop(t,tz+.15);c.save();c.translate(SW/2,560);c.scale(k,k);T(c,'KØBENHAVN N',0,0,46,800,'#ffd60a','center');c.restore()}
 if(t>=tz+.2){const k=pop(t,tz+.25);c.save();c.translate(SW/2,860);c.scale(k,k);c.save();c.beginPath();c.arc(0,0,190,0,TAU);c.clip();c.fillStyle='#e9e3d6';c.fillRect(-200,-200,400,400);line(c,[[-200,60],[200,-80]],'#fff',22);line(c,[[-60,-200],[20,200]],'#ffe28a',16);c.fillStyle='#9cc9f0';c.fillRect(-200,120,400,60);c.restore();
  c.fillStyle=U.red;c.beginPath();c.moveTo(0,40);c.bezierCurveTo(-60,-30,-50,-100,0,-100);c.bezierCurveTo(50,-100,60,-30,0,40);c.fill();circ(c,0,-58,18,'#fff');c.restore()}
 if(t>=tu&&t<tz){const k=pop(t,tu);c.save();c.translate(SW/2,640);c.scale(k,k);RR(c,-120,-40,240,80,40,'rgba(255,255,255,.15)');T(c,'UNG',0,14,40,800,'#fff','center');c.restore()}homeBar(c,true)}
function outfit(c,t){const w=k=>WT(24,k);bg(c,'#faf7f2');statusBar(c,'22:01');T(c,'Dagens stil',32,180,52,800);T(c,'Fra gulv og op',32,226,26,600,U.sub);
 const cx=SW/2,step=[w(2),w(3),w(3)+.12,w(4)];c.save();c.strokeStyle='#ddd';c.lineWidth=3;c.setLineDash([10,8]);c.beginPath();c.ellipse(cx,440,64,78,0,0,TAU);c.stroke();c.strokeRect(cx-150,540,300,330);c.strokeRect(cx-110,880,220,240);c.restore();
 const lay=[[3,()=>{c.fillStyle='#111';c.beginPath();c.moveTo(cx-130,410);c.quadraticCurveTo(cx-120,330,cx,330);c.quadraticCurveTo(cx+120,330,cx+130,410);c.fill();RR(c,cx-140,400,280,30,10,'#111');RR(c,cx+40,415,110,18,8,'#111')}],
  [2,()=>{RR(c,cx-160,540,320,340,40,'#2b2b2b');RR(c,cx-8,560,16,300,4,'#555');RR(c,cx-190,560,50,250,24,'#2b2b2b');RR(c,cx+140,560,50,250,24,'#2b2b2b')}],
  [1,()=>{RR(c,cx-115,880,105,250,14,'#5d6a7e');RR(c,cx+10,880,105,250,14,'#5d6a7e')}],
  [0,()=>{[-1,1].forEach(s=>{c.save();c.translate(cx+s*70,1170);c.scale(s,1);RR(c,-80,-34,150,60,28,'#fff');RR(c,-80,14,160,18,8,'#ddd');RR(c,-30,-30,60,6,3,U.red);c.restore()})}]];
 lay.forEach(([i,f])=>{const t0=step[3-i];if(t>=t0){const k=pop(t,t0,.18);c.save();c.translate(cx,700);c.scale(k,k);c.translate(-cx,-700);f();c.restore()}});
 T(c,'Total: 0 kr.',32,1290,30,700,U.sub);homeBar(c)}
S[12]=(c,t)=>{const t1=WT(24,0)-.24;if(t<t1)clockScr(c,t);else push(c,t,t1,cc=>clockScr(cc,t),cc=>outfit(cc,t),.22)};
// --- 13: døren låses op + notifikations-lavine "vi venter på dig"
const NOTI=[['B.O','vi er udenfor',40.92],['B.O','kom nu bror',41.13],['B.O','vi venter på dig',41.28],['B.O','????',41.55],['B.O','3 ubesvarede opkald',41.70],['B.O','YEAH',41.83]];
function doorScr(c,t){const w=k=>WT(25,k),tu=w(4);bg(c);statusBar(c,'22:14');bigTitle(c,'Hjem',170);T(c,'Nørrebro',32,214,26,600,U.sub);
 const un=t>=tu;RR(c,24,250,(SW-60)/2,250,30,un?'#ffe08a':U.cell);c.save();c.translate(24+60,330);c.strokeStyle=un?'#7a5200':'#333';c.lineWidth=7;c.beginPath();if(un){c.arc(0,-6,22,PI*1.05,PI*1.95)}else c.arc(0,-6,22,PI,TAU);c.stroke();RR(c,-30,-6,60,46,8,un?'#7a5200':'#333');c.restore();
 T(c,'Hoveddør',48,440,28,700,un?'#5a3d00':U.tx);T(c,un?'Låst op':'Låst',48,476,24,600,un?'#7a5200':U.sub);tap(c,24+(SW-60)/4,370,t,tu);
 RR(c,36+(SW-60)/2,250,(SW-60)/2,250,30,U.cell);T(c,'Lys',60+(SW-60)/2,440,28,700);T(c,'Slukket',60+(SW-60)/2,476,24,600,U.sub);
 const run=t>=w(0)&&t<tu;if(run){T(c,'Skynder sig …',32,600,30,700,U.org)}
 NOTI.forEach(([a,b,t0],i)=>{const k=lin(t,t0-.03,t0+.1);notif(c,560+i*112,'msg','#34c759',a,b,k,'nu')});homeBar(c)}
S[13]=doorScr;
// --- 14: Minder: dengang -> banken: saldo 0,00 kr.
function thenScr(c,t){bg(c,'#fff');statusBar(c,'23:01');T(c,'Minder',32,180,52,800);T(c,'Dengang',32,226,26,600,U.sub);
 c.save();rr(c,32,270,SW-64,700,22);c.clip();const g=c.createLinearGradient(0,270,0,970);g.addColorStop(0,'#3a3028');g.addColorStop(1,'#1c1712');c.fillStyle=g;c.fillRect(32,270,SW-64,700);
 c.fillStyle='rgba(255,220,150,.5)';c.beginPath();c.moveTo(470,300);c.lineTo(420,860);c.lineTo(600,860);c.closePath();c.fill();RR(c,466,300,10,560,3,'#111');circ(c,471,300,16,'#ffd98a');
 RR(c,100,760,360,26,6,'#5a4630');RR(c,120,786,14,80,3,'#5a4630');RR(c,420,786,14,80,3,'#5a4630');[[180,'#141210'],[300,'#141210']].forEach(([x,col])=>{circ(c,x,640,34,col);RR(c,x-38,670,76,110,24,col)});
 c.fillStyle='rgba(150,110,60,.2)';c.fillRect(32,270,SW-64,700);c.restore();T(c,'Nørrebro · 2016',32,1030,40,800);T(c,'Ingen penge, masser af tid',32,1076,26,500,U.sub);homeBar(c)}
function bankScr(c,t){const tp=WT(26,9);bg(c,'#0b3d91');statusBar(c,'23:02',true);T(c,'Konto',32,180,52,800,'#fff');T(c,'Lønkonto · 1234-56789',32,226,24,500,'#b8cdf0');
 RR(c,24,270,SW-48,300,30,'#fff');T(c,'SALDO',60,330,22,800,U.sub);const v=t<tp?lerp(1250,0,eo(lin(t,WT(26,6),tp))):0,neg=t>=tp+.18;
 T(c,(neg?'-12,50':v.toFixed(2).replace('.',',')).replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' kr.',60,440,80,800,neg?U.red:t>=tp?U.red:U.tx);T(c,neg?'Dækning mangler':'Disponibelt',60,500,26,600,neg?U.red:U.sub);
 const tx=[['Kiosk Nørrebrogade','-14,00',tp+.1,'Afvist'],['Shawarma','-45,00',WT(26,6),''],['Bus','-24,00',WT(26,7),'']];
 RR(c,24,600,SW-48,tx.length*110,30,'#fff');tx.forEach(([a,b,t0,st],i)=>{const y=600+i*110;if(t>=t0){T(c,a,60,y+52,28,600);T(c,st||'i dag',60,y+86,22,600,st?U.red:U.sub);T(c,b+' kr.',SW-60,y+64,28,700,st?U.red:U.tx,'right')}if(i)RR(c,60,y,SW-120,2,1,U.sep)});homeBar(c,true)}
S[14]=(c,t)=>{const t1=WT(26,5)-.2;if(t<t1)thenScr(c,t);else push(c,t,t1,cc=>thenScr(cc,t),cc=>bankScr(cc,t),.22)};
// --- 15: Slumre ×9 (sov længe) -> softwareopdatering "Instinkt 2.0" -> genstart
function alarmScr(c,t){const tl=WT(27,4);bg(c,'#000');statusBar(c,'23:30',true);T(c,'Alarmer',32,180,52,800,'#fff');
 const n=Math.min(9,Math.max(0,Math.floor((t-44.85)/((tl-44.85)/9))+1));for(let i=0;i<9;i++){const y=230+i*96;if(i>=n)break;const tm=`07:${String(i*9).padStart(2,'0')}`;T(c,tm,32,y+66,58,300,i===n-1?'#fff':'#666');T(c,i<8?'Slumret':'Slukket',SW-40,y+60,24,600,i<8?U.org:'#666','right');RR(c,32,y+92,SW-64,2,0,'#222')}
 if(t>=tl){const k=pop(t,tl);c.save();c.translate(SW/2,SH-260);c.scale(k,k);RR(c,-260,-80,520,160,36,'#1c1c1e');T(c,'Vågnede kl. 14:32',0,-6,38,800,'#fff','center');T(c,'Du sov 7 t 32 min for længe',0,40,24,600,U.org,'center');c.restore()}
 else{const pr=(t*BPM/60)%1;RR(c,40,SH-300,SW-80,120,60,pr<.3?'#ff9f0a':'#ff9500');T(c,'Slumre',SW/2,SH-226,40,800,'#111','center')}homeBar(c,true)}
function updScr(c,t){const ti=WT(28,1),tk=WT(28,2),tin=WT(28,3);
 if(t>=tk&&t<tin){bg(c,'#000');const f=1-lin(t,tk,tk+.12);if(f>0){c.save();c.globalAlpha=f;c.fillStyle='#fff';c.fillRect(0,0,SW,SH);c.restore()}return}
 if(t>=tin){bg(c,'#000');const k=pop(t,tin);c.save();c.translate(SW/2,SH*.42);c.scale(k,k);toggle(c,-51,-31,lin(t,tin+.1,tin+.3));c.restore();T(c,'Hej',SW/2,SH*.42+140,70,700,'#fff','center');return}
 bg(c);statusBar(c,'23:31');backBtn(c,t,'Generelt');bigTitle(c,'Softwareopdatering');RR(c,24,260,SW-48,420,30,U.cell);
 c.save();c.translate(100,350);RR(c,-44,-44,88,88,22,'#111');toggle(c,-36,-16,1);c.restore();T(c,'Instinkt 2.0',170,340,36,800);T(c,'Noah OS · 1,6 GB',170,380,24,500,U.sub);
 T(c,'Denne opdatering lader dit instinkt',48,460,26,500,'#333');T(c,'kicke ind automatisk.',48,496,26,500,'#333');
 const p=eo(lin(t,ti,tk-.05));RR(c,48,560,SW-96,16,8,'#e5e5ea');RR(c,48,560,(SW-96)*p,16,8,U.blue);T(c,t>=ti?'Installerer … '+Math.round(p*100)+' %':'Installer nu',48,630,28,700,U.blue);homeBar(c)}
S[15]=(c,t)=>{const t1=WT(28,0)-.2;if(t<t1)alarmScr(c,t);else push(c,t,t1,cc=>alarmScr(cc,t),cc=>updScr(cc,t),.2)};
// --- 16: omkvæd: Face ID -> ALT på win-win
S[16]=(c,t)=>chorusScreen(c,t,B16,'23:58');
// --- 17: låseskærm: Afspiller nu (titel) + outro som notifikationer -> dvale -> 07:00 (= frame 0)
function outroIcon(c,i,x,y){c.save();c.translate(x,y);if(i===0){c.fillStyle=U.red;c.beginPath();c.moveTo(0,20);c.bezierCurveTo(-30,0,-28,-26,-8,-24);c.quadraticCurveTo(-2,-23,0,-14);c.quadraticCurveTo(2,-23,8,-24);c.bezierCurveTo(28,-26,30,0,0,20);c.fill()}
 else if(i===1){c.strokeStyle=U.yel;c.lineWidth=5;c.beginPath();c.arc(0,0,22,0,TAU);c.stroke();line(c,[[-11,0],[11,0]],U.yel,5);line(c,[[0,-11],[0,11]],U.yel,5)}
 else{c.fillStyle='#fff';rr(c,-24,-18,48,32,10);c.fill();c.beginPath();c.moveTo(-10,12);c.lineTo(-16,24);c.lineTo(4,12);c.fill()}c.restore()}
S[17]=(c,t)=>{if(t>=OFF0){if(t<ON0){bg(c,'#000');return}lockScreen(c,t,'07:00');if(t<ON1){c.save();c.globalAlpha=1-eo(lin(t,ON0,ON1));c.fillStyle='#000';c.fillRect(0,0,SW,SH);c.restore()}return}
 lockScreen(c,t,'23:59',{date:'torsdag 18. december'});const out=lin(t,OUTX,OUTX+.07);c.save();c.globalAlpha=1-out;c.translate(0,-60*out);
 const kN=lin(t,51.08,51.22);if(kN>0){c.save();c.globalAlpha*=kN;RR(c,20,430,SW-40,260,36,'rgba(60,60,70,.72)');if(EYE){c.save();rr(c,44,456,110,110,18);c.clip();c.drawImage(EYE,EYE.width*.45,0,EYE.height*1.1,EYE.height,44,456,110,110);c.restore()}
  T(c,'AFSPILLER NU',176,478,20,800,'#bbb');T(c,'winwin',176,530,48,800,'#fff');T(c,'Noah Carter',176,566,28,600,'#ddd');RR(c,44,606,SW-88,8,4,'rgba(255,255,255,.3)');RR(c,44,606,(SW-88)*(.92+(t-51)*.02),8,4,'#fff');
  RR(c,SW/2-14,634,10,36,3,'#fff');RR(c,SW/2+6,634,10,36,3,'#fff');c.restore()}
 c.restore();
 if(t>=OUTX+.04){c.save();c.globalAlpha=lin(t,OUTX+.04,OFF0);c.fillStyle='#000';c.fillRect(0,0,SW,SH);c.restore()}};

// ================= klistermærker (hvid kant + skygge, springer ud af telefonen) =================
function mkSticker(w,h,draw,pad=26){const c=mk((w+pad*2)*SC,(h+pad*2)*SC),x=c.getContext('2d');x.scale(SC,SC);x.translate(pad,pad);draw(x);
 const wh=mk(c.width,c.height),wx=wh.getContext('2d');wx.drawImage(c,0,0);wx.globalCompositeOperation='source-in';wx.fillStyle='#fff';wx.fillRect(0,0,wh.width,wh.height);
 const out=mk(c.width,c.height),o=out.getContext('2d');const r=9*SC;for(let i=0;i<16;i++){const a=i/16*TAU;o.drawImage(wh,Math.cos(a)*r,Math.sin(a)*r)}o.drawImage(wh,0,0);
 const sh=mk(c.width,c.height),sx=sh.getContext('2d');sx.drawImage(out,0,0);sx.globalCompositeOperation='source-in';sx.fillStyle='rgba(0,0,0,.42)';sx.fillRect(0,0,sh.width,sh.height);
 o.drawImage(c,0,0);return{img:out,sh,w:w+pad*2,h:h+pad*2}}
function buildStickers(){
 STK.toggle=mkSticker(260,160,x=>{RR(x,0,0,260,160,80,U.grn);x.save();x.shadowColor='rgba(0,0,0,.3)';x.shadowBlur=14;circ(x,180,80,68,'#fff');x.restore();T(x,'WIN',72,96,44,400,'#fff','center','Anton')});
 STK.halo=mkSticker(320,100,x=>{x.strokeStyle='#ffd60a';x.lineWidth=26;x.beginPath();x.ellipse(160,50,140,34,0,0,TAU);x.stroke();x.strokeStyle='#fff5b0';x.lineWidth=8;x.beginPath();x.ellipse(160,46,140,34,0,PI*1.1,PI*1.9);x.stroke()});
 STK.bed=mkSticker(300,200,x=>{RR(x,10,90,280,70,14,'#8e6bd8');RR(x,0,20,40,170,12,'#5b3fa8');RR(x,50,60,90,46,22,'#fff');RR(x,140,74,150,40,10,'#c9b6ff');RR(x,20,160,16,40,4,'#5b3fa8');RR(x,270,160,16,40,4,'#5b3fa8');T(x,'z',230,50,46,800,'#5b3fa8');T(x,'z',266,22,32,800,'#5b3fa8')});
 STK.compass=mkSticker(280,280,x=>{const g=x.createLinearGradient(0,0,280,280);g.addColorStop(0,'#ffe08a');g.addColorStop(1,'#b07800');x.beginPath();x.arc(140,140,138,0,TAU);x.fillStyle=g;x.fill();circ(x,140,140,112,'#fbf6e8');
  for(let i=0;i<16;i++){const a=i/16*TAU;line(x,[[140+Math.sin(a)*96,140-Math.cos(a)*96],[140+Math.sin(a)*(i%4?104:110),140-Math.cos(a)*(i%4?104:110)]],'#6b4a00',i%4?2:4)}
  T(x,'N',140,64,30,800,'#c8102e','center');x.fillStyle='#c8102e';x.beginPath();x.moveTo(140,52);x.lineTo(156,140);x.lineTo(124,140);x.fill();x.fillStyle='#333';x.beginPath();x.moveTo(140,228);x.lineTo(156,140);x.lineTo(124,140);x.fill();circ(x,140,140,10,'#b07800');RR(x,124,-10,32,22,8,'#b07800')});
 STK.moon=mkSticker(200,200,x=>{x.fillStyle='#7d6cff';crescent(x,100,100,96,50,-36,84);x.fill();T(x,'z',150,150,40,800,'#7d6cff');T(x,'Z',176,110,30,800,'#7d6cff')});
 STK.du=mkSticker(170,170,x=>{circ(x,85,85,84,U.pink);T(x,'DU',85,104,62,800,'#fff','center')});
 STK.duicon=mkSticker(170,170,x=>appIcon(x,0,0,170,'du',U.pink));
 STK.sand=mkSticker(300,240,x=>{x.fillStyle='#ff3b30';x.beginPath();x.moveTo(20,60);x.lineTo(170,60);x.lineTo(150,230);x.lineTo(40,230);x.closePath();x.fill();RR(x,10,46,170,26,10,'#d62a22');x.strokeStyle='#333';x.lineWidth=7;x.beginPath();x.arc(95,60,70,PI,TAU);x.stroke();
  x.save();x.translate(240,120);x.rotate(.35);RR(x,-10,-110,20,150,8,'#ffcc00');x.fillStyle='#0a84ff';x.beginPath();x.moveTo(-38,40);x.lineTo(38,40);x.lineTo(30,110);x.quadraticCurveTo(0,130,-30,110);x.closePath();x.fill();x.restore()});
 STK.twelve=mkSticker(300,220,x=>{RR(x,0,0,300,220,40,U.grn);T(x,'12',150,178,190,400,'#fff','center','Anton')});
 STK.cap=mkSticker(300,160,x=>{x.translate(150,70);capPath(x,1.1)});
 STK.orale=mkSticker(360,200,x=>{RR(x,0,0,360,160,40,'#ff9500');x.fillStyle='#ff9500';x.beginPath();x.moveTo(60,150);x.lineTo(40,200);x.lineTo(110,150);x.fill();T(x,'¡ÓRALE!',180,112,84,400,'#fff','center','Anton')});
 STK.flagmx=mkSticker(220,150,x=>mxFlag(x,0,0,220,150));
 STK.battery=mkSticker(260,130,x=>{RR(x,0,0,236,130,26,'#fff');x.save();rr(x,0,0,236,130,26);x.strokeStyle='#111';x.lineWidth=10;x.stroke();x.restore();RR(x,236,40,22,50,8,'#111');RR(x,16,16,26,98,10,U.red);T(x,'1%',140,84,54,800,U.red,'center')});
 STK.zzz=mkSticker(220,200,x=>{T(x,'Z',40,190,120,400,'#64d2ff','left','Anton');T(x,'Z',120,110,80,400,'#64d2ff','left','Anton');T(x,'Z',176,50,50,400,'#64d2ff','left','Anton')});
 STK.flagdk=mkSticker(300,210,x=>{x.fillStyle='#c8102e';x.beginPath();x.moveTo(0,10);x.quadraticCurveTo(150,-20,300,10);x.lineTo(300,200);x.quadraticCurveTo(150,170,0,200);x.closePath();x.fill();x.fillStyle='#fff';x.beginPath();x.moveTo(90,0);x.lineTo(130,-4);x.lineTo(130,186);x.lineTo(90,190);x.fill();x.beginPath();x.moveTo(0,88);x.quadraticCurveTo(150,58,300,88);x.lineTo(300,124);x.quadraticCurveTo(150,94,0,124);x.fill()});
 STK.gloveL=mkSticker(230,280,x=>{x.translate(115,130);x.scale(-1,1);glove(x,1.45)});STK.gloveR=mkSticker(230,280,x=>{x.translate(115,130);glove(x,1.45)});
 STK.pow=mkSticker(240,200,x=>{x.fillStyle='#ffd60a';x.beginPath();for(let i=0;i<18;i++){const a=i/18*TAU,r=i%2?62:100;x.lineTo(120+Math.cos(a)*r*1.1,100+Math.sin(a)*r*.86)}x.fill();T(x,'POW',120,124,70,400,U.red,'center','Anton')});
 STK.sign=mkSticker(440,170,x=>{RR(x,0,0,440,170,16,'#0047ab');x.save();rr(x,10,10,420,150,10);x.strokeStyle='#fff';x.lineWidth=6;x.stroke();x.restore();T(x,'2200',220,98,92,400,'#fff','center','Anton');T(x,'KØBENHAVN N',220,140,30,800,'#fff','center')});
 STK.sneaker=mkSticker(280,150,x=>{x.fillStyle='#fff';x.beginPath();x.moveTo(10,110);x.quadraticCurveTo(10,40,70,30);x.quadraticCurveTo(120,70,190,70);x.quadraticCurveTo(270,76,270,116);x.lineTo(10,116);x.fill();RR(x,4,108,272,26,12,'#ddd');x.strokeStyle=U.red;x.lineWidth=10;x.beginPath();x.moveTo(90,94);x.quadraticCurveTo(150,70,210,96);x.stroke();line(x,[[70,52],[110,64]],'#999',4);line(x,[[80,66],[120,76]],'#999',4)});
 STK.wallet=mkSticker(300,210,x=>{RR(x,0,30,300,180,26,'#5a3b22');RR(x,0,30,300,80,26,'#6d4a2c');RR(x,190,80,110,70,20,'#4a301b');circ(x,238,115,14,'#d4af37');x.fillStyle='rgba(255,255,255,.12)';x.fillRect(16,56,260,4);T(x,'0 kr.',96,176,46,800,'#ffd9a0','center')});
 STK.moth=mkSticker(140,100,x=>{x.fillStyle='#bdb3a5';x.beginPath();x.ellipse(40,50,40,30,-.3,0,TAU);x.fill();x.beginPath();x.ellipse(100,50,40,30,.3,0,TAU);x.fill();RR(x,62,20,16,64,8,'#6d6458');line(x,[[66,22],[52,2]],'#6d6458',3);line(x,[[74,22],[88,2]],'#6d6458',3)});
 STK.clock=mkSticker(260,280,x=>{circ(x,130,150,116,U.red);circ(x,130,150,94,'#fff');circ(x,62,44,36,U.red);circ(x,198,44,36,U.red);line(x,[[130,150],[130,88]],'#111',10);line(x,[[130,150],[178,170]],'#111',10);RR(x,60,250,24,34,6,'#111');RR(x,176,250,24,34,6,'#111')});
 STK.bolt=mkSticker(200,320,x=>{x.fillStyle='#ffd60a';x.beginPath();x.moveTo(120,0);x.lineTo(20,180);x.lineTo(90,180);x.lineTo(60,320);x.lineTo(190,110);x.lineTo(110,110);x.lineTo(160,0);x.closePath();x.fill()});
 STK.yawn=mkSticker(200,200,x=>{circ(x,100,100,96,'#ffcc00');x.fillStyle='#5a2a00';x.beginPath();x.ellipse(100,128,34,46,0,0,TAU);x.fill();line(x,[[54,74],[82,82]],'#5a2a00',8);line(x,[[118,82],[146,74]],'#5a2a00',8)});
 STK.out=[['LIKE','hvis den ramte','#ff5a5f'],['FØLG','for mere','#ffd60a'],['SKRIV','hvad du synes','#ffffff']].map(([a,b,col],i)=>mkSticker(760,150,x=>{RR(x,0,0,760,150,40,'rgba(34,34,42,.97)');RR(x,26,25,100,100,26,['#46161b','#433a0e','#34343c'][i]);x.save();x.translate(76,75);x.scale(1.6,1.6);outroIcon(x,i,0,0);x.restore();T(x,a,156,84,72,400,col,'left','Anton');const aw=TW(x,a,72,400,'Anton');T(x,b,156+aw+22,82,36,600,'#e8e8ee');T(x,'nu',734,44,24,500,'#9a9aa4','right')}));
 STK.wish=mkSticker(640,96,x=>{RR(x,0,0,640,96,48,'#0a84ff');T(x,'og ønsk det næste nummer',320,62,38,800,'#fff','center')});
 STK.check=mkSticker(160,160,x=>{circ(x,80,80,78,U.grn);check(x,80,80,80,'#fff',16)});
 STK.notis=NOTI.map(([a,b])=>mkSticker(400,120,x=>{RR(x,0,0,400,120,30,'rgba(250,250,252,.98)');appIcon(x,18,22,76,'msg','#34c759');T(x,a,112,54,28,700,U.tx);T(x,b,112,92,26,500,'#333')}));
 STK.frame=(()=>{const fw=PW+150,fh=PH+150,c=mk(fw*SC,fh*SC),x=c.getContext('2d');x.scale(SC,SC);const g=x.createLinearGradient(0,0,fw,fh);g.addColorStop(0,'#f7d774');g.addColorStop(.35,'#b8860b');g.addColorStop(.6,'#ffe9a8');g.addColorStop(1,'#8a6106');
  rr(x,0,0,fw,fh,40);x.fillStyle=g;x.fill();x.globalCompositeOperation='destination-out';rr(x,70,70,fw-140,fh-140,96);x.fill();x.globalCompositeOperation='source-over';
  x.strokeStyle='rgba(90,60,0,.6)';x.lineWidth=5;rr(x,22,22,fw-44,fh-44,30);x.stroke();rr(x,64,64,fw-128,fh-128,98);x.stroke();
  for(let i=0;i<40;i++){const u=i/40,px=u<.25?u*4*fw:u<.5?fw:u<.75?(1-(u-.5)*4)*fw:0,py=u<.25?0:u<.5?(u-.25)*4*fh:u<.75?fh:(1-(u-.75)*4)*fh;circ(x,Math.min(fw-36,Math.max(36,px)),Math.min(fh-36,Math.max(36,py)),8,'rgba(255,240,190,.8)')}
  return{img:c,sh:null,w:fw,h:fh}})()}
function drawStk(s,x,y,sc=1,rot=0,a=1,shadow=true){if(!s||sc<=0||a<=0)return;M.save();M.globalAlpha*=a;M.translate(x,y);M.rotate(rot);M.scale(sc,sc);if(shadow&&s.sh)M.drawImage(s.sh,-s.w/2+8,-s.h/2+12,s.w,s.h);M.drawImage(s.img,-s.w/2,-s.h/2,s.w,s.h);M.restore()}
// klistermærker pr. scene: [id, t0, x, y, rot, scale, lag('b' bag telefon / 'f' foran), slut-tid (valgfri), bevægelse]
const PS=[];const st=(id,t0,x,y,rot,sc,ly='f',t1=null,mv=null)=>PS.push({id,t0,x,y,rot,sc,ly,t1,mv});
st('toggle',w0(7),880,780,-.12,.9,'f',P[1]+.3);
st('bed',WT(1,5),150,820,-.1,.95,'f',P[2]-.1);st('halo',WT(2,4),540,575,.04,.95,'f',P[2]-.1);
st('compass',WT(4,2),170,1240,-.18,1,'f',P[3]+.3);
st('moon',WT(5,0),180,700,-.2,1,'b',P[4]-.1);st('du',WT(6,6),540,1200,0,1,'f',P[4]-.1,'fall');
st('duicon',WT(8,7),900,1500,.25,.95,'f',P[5]+.3);
st('sand',WT(10,4),190,1560,-.12,1,'f',P[6]+.3);
st('twelve',WT(12,6),880,900,.12,.9,'f',P[7]+.3);
st('cap',WT(14,5),540,500,-.05,1.35,'f',P[8]-.1,'land');
st('orale',WT(15,0),210,760,-.14,.95,'f',P[9]+.3);st('flagmx',WT(16,4),900,1380,.15,.9,'f',P[9]+.3);
st('battery',WT(17,5),860,760,.12,.9,'f',P[10]-.1);st('yawn',WT(18,5),180,1260,-.15,1,'f',P[10]-.1);st('zzz',WT(18,5),880,1160,.1,.9,'f',P[10]-.1);
st('frame',WT(19,3),PX,PY,0,1,'f',P[11]-.1,'frame');st('flagdk',WT(20,6),860,700,.12,1,'f',P[11]-.1);
st('gloveL',WT(21,4),150,1180,.25,1,'f',P[12]-.1,'gloveL');st('gloveR',WT(21,4),930,1180,-.25,1,'f',P[12]-.1,'gloveR');
st('pow',WT(22,1),820,700,.2,.7,'f',WT(22,1)+.4);st('pow',WT(22,4),250,760,-.2,.75,'f',WT(22,4)+.3);st('pow',WT(22,5),860,880,.1,.9,'f',P[12]-.1);
st('sign',WT(23,1),540,600,-.04,1,'f',P[13]+.3);st('sneaker',WT(24,3),190,1640,-.15,1,'f',P[13]+.3);
NOTI.forEach((n,i)=>{if(i>=2)st('noti'+i,n[2]+.08,[230,870,200,860][i-2],[640,760,1100,1260][i-2],[-.12,.1,.08,-.1][i-2],.95,'f',P[14]+.25)});
st('wallet',WT(26,9),190,1500,-.1,1,'f',P[15]+.3);st('moth',WT(26,9)+.2,260,1380,0,1,'f',P[15]+.3,'moth');
st('clock',WT(27,4),880,820,.15,.9,'f',P[16]-.1,'ring');st('bolt',WT(28,2),170,860,-.15,1.1,'f',P[16]-.1);
[1300,1472,1644].forEach((y,i)=>st('out'+i,HV[i],540,y,[-.025,.02,-.015][i],1,'f',OUTX-.04));st('wish',HV[3],540,1800,.02,1,'f',OUTX-.04);
for(let i=0;i<6;i++)st('toggle',WT(29,7)+.05+i*.04,[150,900,120,940,200,860][i],[720,700,1080,1120,1460,1500][i],[-.2,.15,.1,-.12,.2,-.1][i],.62,'f',P[17]+.25);
function stickers(t,ly){for(const p of PS){if(p.ly!==ly||t<p.t0)continue;if(p.t1!=null&&t>p.t1+.25)continue;
 let k=pop(t,p.t0,.24),a=1;if(p.t1!=null&&t>p.t1){const u=lin(t,p.t1,p.t1+.22);k*=1-eo(u)*.6;a=1-u}
 const bb=1+.03*Math.max(0,Math.cos(((t-B0)/BEAT%1)*PI*2))*0;let x=p.x,y=p.y,rot=p.rot+Math.sin(t*2.1+p.x)*.03,sc=p.sc*k*bb;
 if(p.id.startsWith('noti')){drawStk(STK.notis[+p.id.slice(4)],x,y,sc,rot,a);continue}
 if(p.id.startsWith('out')){drawStk(STK.out[+p.id.slice(3)],x,y,sc,rot,a);continue}
 if(p.mv==='fall'){const u=t-p.t0;y+=u*u*900;x+=u*260;rot+=u*3;sc=p.sc*Math.min(1,k)}
 if(p.mv==='land'){const u=lin(t,p.t0,p.t0+.28);y=lerp(120,p.y,back(u));sc=p.sc;a*=cl(u*4)}
 if(p.mv==='frame'){const u=lin(t,p.t0,p.t0+.2);sc=lerp(1.3,1,eo(u));a*=u;rot=0}
 if(p.mv==='gloveL'||p.mv==='gloveR'){const s=p.mv==='gloveL'?-1:1,u=eo(lin(t,p.t0,p.t0+.2));x=p.x+s*260*(1-u);const hits=[WT(22,1),WT(22,4),WT(22,5)];for(const h of hits){const d=t-h;if(d>=0&&d<.2&&((hits.indexOf(h)%2===0)===(s>0)))x-=s*90*Math.sin(d/.2*PI)}sc=p.sc;a*=u}
 if(p.mv==='moth'){const u=t-p.t0;x+=Math.sin(u*9)*70+u*120;y-=u*420;rot=Math.sin(u*20)*.3;sc=p.sc*(.9+.15*Math.sin(u*40))}
 if(p.mv==='ring'){rot+=Math.sin(t*60)*.06}
 drawStk(STK[p.id],x,y,sc,rot,a)}}

// ================= tekst øverst (Anton-versaler, nøgleord i rødt) =================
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
let BLOCKS=[];const TY0=70,TY1=480;
function layout(){BLOCKS=BSPEC.map(([li,rows])=>{const L=LY[li];if(!L)return null;
 const rws=rows.map(([,its])=>{const items=its.map(([wi,st,s])=>{const w=L.w[wi];if(!w)return null;const txt=w[0].replace(/"/g,'').toUpperCase();
   const key=st.includes('K'),lab=st.includes('T'),red=st.includes('r'),it=st.includes('I');
   const size=Math.round(s*(key?.62:lab?.5:it?.44:.5));return{t:w[1],txt,size,key,lab,red:red||key}}).filter(Boolean);
  const meas=()=>items.reduce((a,o,i)=>{M.font=`${o.size}px Anton`;o.w=M.measureText(o.txt).width;return a+o.w+(o.lab?o.size*.5:0)+(i?o.size*.22:0)},0);
  let wd=meas();if(wd>960){const k=960/wd;items.forEach(o=>o.size=Math.floor(o.size*k));wd=meas()}
  return{items,wd,h:Math.max(...items.map(o=>o.size*.95))}}).filter(r=>r.items.length);
 const gap=10,tot=rws.reduce((a,r,i)=>a+r.h+(i?gap:0),0);let y=(TY0+TY1)/2-tot/2;
 rws.forEach(r=>{y+=r.h;let x=540-r.wd/2;r.items.forEach((o,i)=>{if(i)x+=o.size*.22;if(o.lab)x+=o.size*.25;o.x=x;o.y=y;x+=o.w+(o.lab?o.size*.25:0)});y+=gap});
 return{t0:Math.min(...rws.flatMap(r=>r.items.map(o=>o.t)))-.06,rows:rws}}).filter(Boolean);
 BLOCKS.forEach((b,i)=>{const nx=BLOCKS[i+1];b.t1=nx?nx.t0-.02:53.58})}
function drawText(t){for(const b of BLOCKS){if(t<b.t0||t>=b.t1+.07)continue;const ga=t>=b.t1?1-lin(t,b.t1,b.t1+.07):1;
 for(const r of b.rows)for(const o of r.items){if(t<o.t-.03)continue;const age=t-(o.t-.03),s=age<.12?1+.22*(1-age/.12):1,cx=o.x+o.w/2,cy=o.y-o.size*.38;
  M.save();M.globalAlpha=ga*cl(age/.05+.3);M.translate(cx,cy);M.scale(s,s);M.translate(-cx,-cy);M.font=`${o.size}px Anton`;M.textAlign='left';M.textBaseline='alphabetic';M.lineJoin='round';
  if(o.lab){RR(M,o.x-o.size*.2,o.y-o.size*.9,o.w+o.size*.4,o.size*1.06,o.size*.16,RED)}
  M.shadowColor='rgba(0,0,0,.55)';M.shadowBlur=14;M.shadowOffsetY=4;M.strokeStyle='rgba(0,0,0,.75)';M.lineWidth=Math.max(4,o.size*.07);M.strokeText(o.txt,o.x,o.y);M.shadowColor='transparent';
  M.fillStyle=o.red&&!o.lab?RED:'#fff';M.fillText(o.txt,o.x,o.y);M.restore()}}}

// ================= kamera, telefon, render =================
const SHK=[[w0(4),5],[w0(7),9],[WT(2,4),6],[WT(4,2),7],[WT(6,6),9],[WT(7,1),6],[WT(7,3),6],[WT(8,7),9],[WT(9,0),6],[WT(10,4),7],[WT(11,0),10],[WT(11,2),10],[WT(12,6),8],[WT(14,5),9],[WT(15,0),8],[WT(16,4),7],
 [WT(17,2),5],[WT(17,5),6],[WT(18,5),8],[WT(19,3),11],[WT(20,6),7],[WT(21,4),9],[WT(22,1),9],[WT(22,4),9],[WT(22,5),12],[WT(23,1),11],[WT(24,4),7],[WT(25,4),7],[WT(25,11),10],[WT(26,9),10],[WT(27,4),7],[WT(28,2),15],[WT(28,3),8],[WT(29,4),5],[WT(29,7),10]].filter(s=>s[0]<53);
const KEYT=SHK.map(s=>s[0]);const ACC=['#30b0c7','#bf9bff','#0a84ff','#5e5ce6','#ff2d78','#fa2d48','#34c759','#ffd60a','#0a84ff','#ff3b30','#ffd60a','#d6141c','#ffd60a','#34c759','#ff3b30','#ff9500','#30b0c7','#30b0c7'];
const FL=[[WT(28,2),.6,.3],[WT(14,5),.3,.15]];
function sceneAt(t){let i=0;while(i<P.length-1&&t>=P[i+1])i++;return i}
function renderScreen(t){SX.setTransform(SC,0,0,SC,0,0);SX.globalAlpha=1;SX.globalCompositeOperation='source-over';SX.filter='none';SX.shadowColor='transparent';
 const i=sceneAt(t),sw=i>=2&&t<P[i]+.16?i:(i+1<P.length&&i+1>=2&&t>=P[i+1]-.16?i+1:-1);
 if(sw<0){(S[i])(SX,t);return}
 const e=eio(lin(t,P[sw]-.16,P[sw]+.16)),s=1-.1*Math.sin(PI*e);SX.fillStyle='#111';SX.fillRect(0,0,SW,SH);
 SX.save();SX.translate(SW/2,SH/2);SX.scale(s,s);SX.translate(-SW/2-e*SW*1.08,-SH/2);rr(SX,0,0,SW,SH,60);SX.clip();S[sw-1](SX,t);SX.restore();
 SX.save();SX.translate(SW/2,SH/2);SX.scale(s,s);SX.translate(-SW/2+(1-e)*SW*1.08,-SH/2);rr(SX,0,0,SW,SH,60);SX.clip();S[sw](SX,t);SX.restore()}
function phoneBody(z){M.save();M.shadowColor='rgba(0,0,0,.55)';M.shadowBlur=60;M.shadowOffsetY=30;rr(M,-PW/2-10,-PH/2-10,PW+20,PH+20,104);M.fillStyle='#fff';M.fill();M.restore();
 rr(M,-PW/2,-PH/2,PW,PH,96);const g=M.createLinearGradient(-PW/2,0,PW/2,0);g.addColorStop(0,'#2a2a2e');g.addColorStop(.5,'#0c0c0e');g.addColorStop(1,'#2a2a2e');M.fillStyle=g;M.fill();
 RR(M,-PW/2-7,-PH/2+260,7,90,3,'#1a1a1c');RR(M,-PW/2-7,-PH/2+380,7,150,3,'#1a1a1c');RR(M,PW/2,-PH/2+330,7,200,3,'#1a1a1c')}
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);
 const amp=cl(t/.4)*(1-cl((t-OFF0)/.3)),b=FIN.bob(t,BEAT*2,KEYT,.8*amp),sh=FIN.shake(t,SHK);
 M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.fillStyle='#0a0a0c';M.fillRect(0,0,W*SC,H*SC);
 // baggrund: Noahs ansigt fra thumbnailen, sløret, med skærmens lys
 M.setTransform(SC,0,0,SC,0,0);const bx=-110+40*Math.sin(TAU*t/TOTAL),by=-90+30*Math.sin(TAU*2*t/TOTAL);if(BG)M.drawImage(BG,bx,by,1300,2100);
 const i=sceneAt(t),acc=ACC[i];const rg=M.createRadialGradient(PX,PY,100,PX,PY,900);rg.addColorStop(0,acc);rg.addColorStop(1,'rgba(0,0,0,0)');M.save();M.globalCompositeOperation='soft-light';M.globalAlpha=.75;M.fillStyle=rg;M.fillRect(0,0,W,H);M.restore();
 const tg=M.createLinearGradient(0,0,0,560);tg.addColorStop(0,'rgba(0,0,0,.55)');tg.addColorStop(1,'rgba(0,0,0,0)');M.fillStyle=tg;M.fillRect(0,0,W,560);
 renderScreen(t);
 const rot=.022*Math.sin(TAU*t*3/TOTAL)+.012*Math.sin(TAU*t*7/TOTAL+1)+b.rot*0+sh.rot,dx=10*Math.sin(TAU*t*4/TOTAL)+b.dx+sh.dx,dy=8*Math.sin(TAU*t*5/TOTAL+.5)+b.dy+sh.dy,z=b.s;
 // verden (telefon + klistermærker) med kamera
 M.setTransform(SC,0,0,SC,0,0);M.translate(PX+dx,PY+dy);M.rotate(rot);M.scale(z,z);M.translate(-PX,-PY);
 stickers(t,'b');M.save();M.translate(PX,PY);phoneBody();M.save();rr(M,-SW/2,-SH/2,SW,SH,76);M.clip();M.drawImage(SCR,-SW/2,-SH/2,SW,SH);
 const gl=M.createLinearGradient(-SW/2,-SH/2,SW/2,SH/2);gl.addColorStop(0,'rgba(255,255,255,.10)');gl.addColorStop(.35,'rgba(255,255,255,0)');gl.addColorStop(1,'rgba(255,255,255,.04)');M.fillStyle=gl;M.fillRect(-SW/2,-SH/2,SW,SH);M.restore();M.restore();
 stickers(t,'f');
 for(const[ft,a,d]of FL){if(t>=ft&&t<ft+d){M.setTransform(1,0,0,1,0,0);M.fillStyle=`rgba(255,250,240,${a*(1-eo(lin(t,ft,ft+d)))})`;M.fillRect(0,0,W*SC,H*SC)}}
 // tekst (fast i billedet, følger kameraet en smule)
 M.setTransform(SC,0,0,SC,(b.dx*.4+sh.dx*.3)*SC,(b.dy*.4+sh.dy*.3)*SC);drawText(t);
 M.setTransform(1,0,0,1,0,0);FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.04,.14,SC);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

// ================= forberedelse =================
const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2','400'],['Inter','fonts/inter-latin-400-normal.woff2','400'],['Inter','fonts/inter-latin-600-normal.woff2','600'],['Inter','fonts/inter-latin-700-normal.woff2','700'],['Inter','fonts/inter-latin-800-normal.woff2','800']];
const fontsP=Promise.all(FONTS.map(([fam,src,wt])=>{const f=new FontFace(fam,`url(${BASE}${src})`,{weight:wt});document.fonts.add(f);return f.load().catch(()=>null)}));
const ld=(src,cb)=>new Promise(res=>{const im=new Image();im.onload=()=>{cb(im);res()};im.onerror=()=>res();im.src=src});
const F=window.WIN_FOTO||{};
const imgP=Promise.all([ld(F.eye||(BASE+'assets/winwin_oeje.jpg'),im=>EYE=im),ld(F.lips||(BASE+'assets/winwin_mund.jpg'),im=>LIPS=im),ld(window.WIN_BG||(BASE+'assets/winwin_bg.jpg'),im=>BG=im)]);
const ready=Promise.all([fontsP,imgP]).then(()=>{SCR=mk(SW*SC,SH*SC);SX=SCR.getContext('2d');VIG=FIN.vig(W*SC,H*SC);if(LIPS){LIPSF=mk(LIPS.width,LIPS.height);const x=LIPSF.getContext('2d');x.drawImage(LIPS,0,0);x.globalCompositeOperation='destination-in';const g=x.createLinearGradient(0,0,0,LIPS.height);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.16,'#000');g.addColorStop(.84,'#000');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,LIPS.width,LIPS.height)}buildStickers();layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.SkaermScene=SkaermScene})();
