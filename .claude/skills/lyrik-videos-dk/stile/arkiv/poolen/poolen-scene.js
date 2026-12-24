// POOLEN-SCENE: TopGunn ft. Benjamin Hav "Nik & Jay" som POOLEN (55,57 s = 22 takter ved 95 BPM = 1667 frames).
// Én scene-fil til poolen.html (render.mjs) og Remotion (remotion/src/NikJayPoolen.tsx). Kræver fin.js (FIN), nj-tekst.js (NJ_LY)
// og pool-ting.js (POOL_TING).   const sc=PoolenScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Idé: vi ser lige ned i en pool ved Strandvejen en hel sommerdøgn. Nøgleordene er OPPUSTELIGE BADEBOGSTAVER, der plasker ned i
// vandet, og hver linje er badedyr: flamingoer ("pigerne"), en bil-badering ("auto"), to badeboldringe med durag ("mig og Benny"),
// solnedgangen spejlet i vandet, poollys om natten, bål på kanten, svømmetur ("træn'"), læbe-madras ("kæmpe smil"), hjerte,
// spillekort med hjerter-es ("trick"), fødder i vandet ("foddamen"), solbriller, bilen med kølvand ("Strandvejen"), hvirvel i
// afløbet ("løber gennem mig"), en lille and og en KÆMPE and ("mindre … enormt") og solopgangen. Kaustik-lys danser på bunden.
// Ingen mærker, ingen rigtige personer, ingen SFX. LOOPER: titlen NIK & JAY flyder ind igen, lys og vand som i frame 0.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const PINK='#ff5fa2',ORNG='#ff8a3d',YEL='#ffd23f',MINT='#3fd6b0',NAVY='#0b3550';

function PoolenScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
const W=1080,H=1920,BPM=95,BEAT=60/BPM,TOTAL=1667/30,PH=.5406;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');
const LY=window.NJ_LY||[];const R=FIN.R,mk=FIN.mk,P=window.POOL_TING;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:999;
const OUT0=53.4,OUTX=54.85,HOME1=55.4;
let VIG,FLOOR,DECK,OBJ,CAU=[],SP={};

function rr(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function circ(c,x,y,r,f){c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle=f;c.fill()}
function ell(c,x,y,rx,ry,f,rot=0){c.beginPath();c.ellipse(x,y,rx,ry,rot,0,TAU);c.fillStyle=f;c.fill()}
function star4(c,x,y,r,col){c.fillStyle=col;c.beginPath();c.moveTo(x,y-r);c.quadraticCurveTo(x,y,x+r*.25,y);c.quadraticCurveTo(x,y,x,y+r);c.quadraticCurveTo(x,y,x-r*.25,y);c.quadraticCurveTo(x,y,x,y-r);c.fill();
 c.beginPath();c.moveTo(x-r*.7,y);c.quadraticCurveTo(x,y,x,y-r*.18);c.quadraticCurveTo(x,y,x+r*.7,y);c.quadraticCurveTo(x,y,x,y+r*.18);c.quadraticCurveTo(x,y,x-r*.7,y);c.fill()}
function heartP(c,x,y,s){c.save();c.translate(x,y);c.scale(s/40,s/40);c.beginPath();c.moveTo(0,20);c.bezierCurveTo(-30,0,-28,-26,-8,-24);c.quadraticCurveTo(-2,-23,0,-14);c.quadraticCurveTo(2,-23,8,-24);c.bezierCurveTo(28,-26,30,0,0,20);c.restore()}

// ================= poolbund, kaustik, kant =================
function mkFloor(){const w=W+60,h=H,c=mk(w*SC,h*SC),x=c.getContext('2d');x.scale(SC,SC);x.fillStyle='#bfeef5';x.fillRect(0,0,w,h);const r=R(11),ts=30;
 for(let yy=0;yy<h;yy+=ts)for(let xx=0;xx<w;xx+=ts){const v=r();x.fillStyle=v<.3?'#7fd0e0':v<.65?'#8ad7e5':v<.93?'#79cbdc':'#a3e2ec';x.fillRect(xx+1.6,yy+1.6,ts-3.2,ts-3.2)}
 const lane=(x0,y0,w0,h0)=>{for(let yy=y0;yy<y0+h0;yy+=ts)for(let xx=x0;xx<x0+w0;xx+=ts){x.fillStyle=r()<.5?'#1f5f9e':'#22669f';x.fillRect(xx+1.6,yy+1.6,ts-3.2,ts-3.2)}};
 lane(540,300,60,1320);lane(450,300,240,30);lane(450,1590,240,30);
 // afløb
 circ(x,570,1000,48,'#a9c4cb');circ(x,570,1000,40,'#8eaab2');x.strokeStyle='#4b6670';x.lineWidth=4;for(let i=-3;i<=3;i++){x.beginPath();x.moveTo(570+i*10,975);x.lineTo(570+i*10,1025);x.stroke()}
 // vandlinje-fliser på muren ved kanten
 for(let xx=0;xx<w;xx+=ts){x.fillStyle=(xx/ts)%2?'#1f5f9e':'#f4fbff';x.fillRect(xx+1,1736,ts-2,32)}
 x.globalCompositeOperation='multiply';const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#6f9fbb');g.addColorStop(.42,'#c4e2ec');g.addColorStop(.9,'#f2fbff');g.addColorStop(1,'#ffffff');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalAlpha=.35;x.drawImage(FIN.noise(w,h,140,7),0,0);return c}
function mkCaustics(){const cw=270,ch=480,K=24,cell=21,r=R(5),gx=Math.ceil(cw/cell)+2,gy=Math.ceil(ch/cell)+2,pts=[];
 for(let j=0;j<gy;j++)for(let i=0;i<gx;i++)pts.push({bx:(i-1+r())*cell,by:(j-1+r())*cell,ph:r()*TAU,rad:4+r()*7,sp:r()<.5?1:-1});
 for(let f=0;f<K;f++){const c=mk(cw,ch),x=c.getContext('2d'),d=x.createImageData(cw,ch),th=f/K*TAU;const Q=pts.map(p=>[p.bx+Math.cos(th*p.sp+p.ph)*p.rad,p.by+Math.sin(th*p.sp+p.ph)*p.rad]);
  for(let y=0;y<ch;y++){const cj=Math.floor(y/cell)+1;for(let xx=0;xx<cw;xx++){const ci=Math.floor(xx/cell)+1;let f1=1e9,f2=1e9;
   for(let dj=-1;dj<=1;dj++)for(let di=-1;di<=1;di++){const jj=cj+dj,ii=ci+di;if(jj<0||ii<0||jj>=gy||ii>=gx)continue;const q=Q[jj*gx+ii],dx=xx-q[0],dy=y-q[1],dd=dx*dx+dy*dy;if(dd<f1){f2=f1;f1=dd}else if(dd<f2)f2=dd}
   const e=Math.sqrt(f2)-Math.sqrt(f1),v=Math.pow(Math.max(0,1-e/4.6),2.2),k=(y*cw+xx)*4;d.data[k]=255;d.data[k+1]=255;d.data[k+2]=238;d.data[k+3]=v*255}}
  x.putImageData(d,0,0);CAU.push(c)}}
function mkDeck(){const c=mk(W*SC,260*SC),x=c.getContext('2d');x.scale(SC,SC);x.translate(0,-1700);
 const g=x.createLinearGradient(0,1690,0,1772);g.addColorStop(0,'rgba(8,50,70,0)');g.addColorStop(1,'rgba(8,50,70,.32)');x.fillStyle=g;x.fillRect(0,1690,W,82);
 x.fillStyle='#a77a52';x.fillRect(0,1812,W,160);const r=R(31);for(let y=1814;y<1960;y+=26){for(let x0=-r()*200;x0<W;){const L=160+r()*260;x.fillStyle=['#b98a5c','#b07f52','#c29465','#a97b4f'][Math.floor(r()*4)];x.fillRect(x0,y,L-3,23);x0+=L}}
 x.save();x.shadowColor='rgba(40,25,10,.45)';x.shadowBlur=10;x.shadowOffsetY=6;rr(x,-20,1768,W+40,48,14);x.fillStyle='#efe6d6';x.fill();x.restore();
 x.fillStyle='rgba(255,255,255,.55)';x.fillRect(0,1772,W,4);x.strokeStyle='rgba(120,100,80,.35)';x.lineWidth=2;for(let xx=60;xx<W;xx+=150){x.beginPath();x.moveTo(xx,1770);x.lineTo(xx,1814);x.stroke()}
 // håndklæde
 x.save();x.shadowColor='rgba(40,25,10,.4)';x.shadowBlur=12;x.shadowOffsetY=5;x.translate(400,1890);x.rotate(-.025);rr(x,-330,-62,660,150,10);x.fillStyle='#fbf3e6';x.fill();x.restore();
 x.save();x.translate(400,1890);x.rotate(-.025);x.beginPath();rr(x,-330,-62,660,150,10);x.clip();for(let i=0;i<14;i++){x.fillStyle=i%2?'#ff7a6b':'#2aa39a';x.fillRect(-330+i*52,-62,20,150)}
 x.fillStyle='rgba(255,250,240,.88)';x.fillRect(-330,-46,660,72);x.restore();
 // stige
 for(const lx of[150,262]){x.save();x.lineCap='round';x.strokeStyle='rgba(20,30,40,.25)';x.lineWidth=18;x.beginPath();x.moveTo(lx+8,1866);x.lineTo(lx+8,1800);x.quadraticCurveTo(lx+8,1760,lx-2,1736);x.lineTo(lx-2,1690);x.stroke();
  const gg=x.createLinearGradient(lx-8,0,lx+8,0);gg.addColorStop(0,'#8a949c');gg.addColorStop(.45,'#ffffff');gg.addColorStop(1,'#7a848c');x.strokeStyle=gg;x.lineWidth=14;x.beginPath();x.moveTo(lx,1860);x.lineTo(lx,1796);x.quadraticCurveTo(lx,1756,lx-10,1732);x.lineTo(lx-10,1690);x.stroke();
  circ(x,lx,1862,12,'#cfd6db');x.restore()}
 x.strokeStyle='rgba(230,245,250,.55)';x.lineWidth=8;for(const y of[1706,1734]){x.beginPath();x.moveTo(140,y);x.lineTo(252,y);x.stroke()}
 // klipklappere og bålfad
 for(const[fx,ro]of[[800,-.2],[858,.15]]){x.save();x.translate(fx,1880);x.rotate(ro);x.shadowColor='rgba(40,25,10,.4)';x.shadowBlur=6;x.shadowOffsetY=3;ell(x,0,0,24,52,'#ff5fa2');x.shadowColor='transparent';x.strokeStyle='#fff';x.lineWidth=5;x.beginPath();x.moveTo(-18,8);x.lineTo(0,-24);x.lineTo(18,8);x.stroke();x.restore()}
 x.save();x.shadowColor='rgba(30,15,5,.55)';x.shadowBlur=14;x.shadowOffsetY=6;circ(x,985,1868,60,'#2b2a2c');x.restore();circ(x,985,1868,48,'#141315');circ(x,985,1868,40,'#3a3533');x.strokeStyle='#6b4a30';x.lineWidth=11;x.lineCap='round';for(const a of[.3,1.4,2.5]){x.beginPath();x.moveTo(985+Math.cos(a)*34,1868+Math.sin(a)*34);x.lineTo(985-Math.cos(a)*34,1868-Math.sin(a)*34);x.stroke()}x.strokeStyle='#4a4648';x.lineWidth=4;x.beginPath();x.arc(985,1868,56,0,TAU);x.stroke();
 return c}

// ================= sprites =================
function bake(){SP.flam=P.flamingo();SP.car=P.car();SP.duck=P.duck();SP.heart=P.heart();SP.lips=P.lips();SP.shades=P.shades();SP.smile=P.ball('smile');SP.dots=P.ball('dots');
 SP.ringN=P.ring('#ffd23f','#ff5fa2',{skin:'#c58f67',tee:'#f3efe7',durag:'#c21f30'});SP.ringJ=P.ring('#3fd6b0','#ffffff',{skin:'#b98058',tee:'#1d1d24',durag:'#18171c'});
 SP.cardB=P.card(0);SP.cardF=P.card(1);SP.mat=[P.mattress('#ff5fa2','#a5225c'),P.mattress('#26c6b0','#127a6c'),P.mattress('#ff9a3c','#b45a12')];
 const T=[['N',PINK],['I',YEL],['K',MINT],['&','#ffffff'],['J',ORNG],['A','#b08cff'],['Y','#4fb3ff']];SP.title=T.map(([ch,col])=>P.word(ch,ch==='&'?170:250,col))}

// ================= flydende ting: nøgle-baner [t, x, y, rot] =================
// drop: tingen falder ned i vandet ved første nøgle (stor -> normal + plask). k = skala. Alle baner interpoleres blødt (eio).
const OB=[
 {s:'flam',k:.85,kf:[[.51,1350,1520,.6],[1.35,790,1480,.2],[3.23,770,1470,.05],[4.3,1420,1760,-.3]]},
 {s:'flam',k:.75,kf:[[.75,-320,860,-.5],[1.6,265,930,-.15],[3.3,280,930,0],[4.4,-360,760,.4]]},
 {s:'car',k:.85,drop:1,kf:[[WT(0,4),540,1250,.04],[3.6,540,1268,.1],[4.7,560,2320,.3]]},
 {s:'ringN',k:.95,kf:[[WT(1,1),-280,1310,0],[WT(1,9),392,1250,.5],[7.8,392,1250,1.5],[9.0,215,1480,2.1],[10.98,215,1480,2.7],[11.3,150,1560,2.9],[12.4,150,1560,3.1],[13.6,-320,1720,3.5]]},
 {s:'ringJ',k:.95,kf:[[WT(1,3),1360,1220,0],[WT(1,9),688,1250,-.5],[7.8,688,1250,-1.5],[9.0,865,1480,-2.1],[10.98,865,1480,-2.7],[11.3,930,1560,-2.9],[12.4,930,1560,-3.1],[13.6,1400,1720,-3.5]]},
 {s:'ringN',k:.9,kf:[[14.14,320,-320,0],[15.0,380,1170,.7],[16.03,380,1170,1.3],[16.6,385,1175,2.5],[17.4,380,1170,2.9],[18.3,-320,980,3.4]]},
 {s:'ringJ',k:.9,kf:[[14.4,760,-320,0],[15.3,700,1340,-.7],[16.03,700,1340,-1.3],[16.6,695,1335,-2.5],[17.4,700,1340,-2.9],[18.3,1400,1520,-3.4]]},
 {s:'smile',k:.95,drop:1,kf:[[WT(9,4),540,1255,0],[25.3,560,1265,3.2],[26.3,1420,1300,6]]},
 {s:'flam',k:.95,kf:[[25.48,-330,1320,-.4],[25.95,540,1240,.15],[WT(10,7),540,1240,.2],[WT(10,9),540,1240,.2+TAU],[28.3,545,1245,.3+TAU],[29.1,-360,1100,TAU-.3]]},
 {s:'lips',k:.92,drop:1,kf:[[WT(12,1),540,1225,-.04],[32.9,545,1230,.04],[33.8,1420,1000,.4]]},
 {s:'heart',k:.85,drop:1,kf:[[WT(13,4),540,1215,0],[35.8,545,1225,.08],[36.7,-420,1100,-.4]]},
 {s:'dots',k:.8,drop:1,kf:[[WT(15,2),720,1150,0],[40.4,730,1160,1.2],[41.3,1420,900,2]]},
 {s:'shades',k:.85,drop:1,kf:[[WT(16,3),540,1235,-.03],[WT(17,11)-.1,545,1240,.03],[45.95,540,-420,.2]]},
 {s:'duck',k:.32,drop:1,kf:[[WT(20,2),540,1185,.1],[WT(20,8),548,1188,.4],[WT(20,8)+.45,170,1520,-.4],[53.4,-200,1640,-.8]]},
 {s:'duck',k:2.15,drop:1,kf:[[WT(20,8),565,1150,-.05],[52.7,575,1150,.02],[53.55,1340,-560,.3]]},
 {s:'heart',k:.82,kf:[[WT(21,2),-360,1080,-.4],[53.4,540,1060,0],[OUTX,540,1062,.02],[HOME1,-460,880,-.5]]},
 {s:'shades',k:.74,drop:1,kf:[[WT(21,4),540,1040,-.04],[OUTX,540,1042,-.02],[HOME1,-430,820,-.5]]}];
// titlen: NIK / & / JAY flyder i midten i frame 0 og igen til sidst
let TPOS=[];function titlePos(){const rows=[[0,1,2],[3],[4,5,6]],ys=[1080,1228,1376];TPOS=[];
 rows.forEach((row,ri)=>{const ws=row.map(i=>SP.title[i].tw*.9),tot=ws.reduce((a,b)=>a+b,0)+(row.length-1)*8;let x=540-tot/2;row.forEach((i,k)=>{TPOS[i]={x:x+ws[k]/2,y:ys[ri],r:(k-1)*.06*(ri===1?0:1)};x+=ws[k]+8})})}
function titlePose(i,t){const p=TPOS[i];const side=p.x<540?-1:p.x>540?1:(i===3?1:-1),ox=p.x+side*900,oy=p.y+(i%2?160:-140),or=side*.9;
 let k;if(t<=PR0)k=0;else if(t<1.8)k=ei(lin(t,PR0,1.8));else if(t<54.95)return null;else k=1-eo(lin(t,54.95,HOME1));
 return{x:lerp(p.x,ox,k),y:lerp(p.y,oy,k),r:lerp(p.r,or,k),k:1,a:1,lift:0}}
const PR0=.51;

function pose(o,t){const kf=o.kf,t0=kf[0][0],tE=kf[kf.length-1][0];if(t>tE)return null;let lift=0,a=1,sc=o.k||1;
 if(t<t0){if(!o.drop||t<t0-.3)return null;const e=lin(t,t0-.3,t0);lift=1-e;sc*=1+.4*(1-eo(e));a=cl(e*5);const f=kf[0];return{x:f[1],y:f[2]-lift*40,r:f[3]-lift*.2,k:sc,a,lift}}
 let i=0;while(i<kf.length-2&&t>=kf[i+1][0])i++;const A=kf[i],B=kf[i+1],e=eio(lin(t,A[0],B[0]));return{x:lerp(A[1],B[1],e),y:lerp(A[2],B[2],e),r:lerp(A[3],B[3],e),k:sc,a,lift}}
const fq=w=>Math.round(w*TOTAL/TAU)*TAU/TOTAL,BW1=fq(1.7),BW2=fq(1.9),BW3=fq(1.3);
function bobbed(p,t,seed){return{x:p.x+Math.sin(t*BW1+seed)*3,y:p.y+Math.sin(t*BW2+seed*2)*5,r:p.r+Math.sin(t*BW3+seed)*.025,k:p.k,a:p.a,lift:p.lift}}

// ================= plask =================
const SPL=[];OB.forEach(o=>{if(o.drop){const f=o.kf[0],s=SP_SIZE(o);SPL.push({t:f[0],x:f[1],y:f[2],s,drops:1})}});
function SP_SIZE(o){return({car:1,smile:.8,lips:.95,heart:.9,dots:.7,shades:.95,duck:.45,flam:.9}[o.s]||.8)*(o.s==='duck'?o.k*2.2:o.k*1.1)}
SPL.push({t:WT(1,9),x:540,y:1250,s:.55,drops:0},{t:WT(4,6),x:540,y:1150,s:1.9,drops:1},{t:WT(10,9),x:540,y:1240,s:.8,drops:1},{t:WT(13,6),x:840,y:1530,s:1.35,drops:1},
 {t:WT(15,6),x:720,y:1150,s:.4,drops:0},{t:36.1,x:470,y:1240,s:.35,drops:0},{t:36.35,x:540,y:1220,s:.35,drops:0},{t:36.58,x:610,y:1240,s:.35,drops:0});
function ripples(X,t){for(const s of SPL){const a=t-s.t;if(a<0||a>2.4)continue;for(let k=0;k<3;k++){const b=a-k*.2;if(b<0)continue;const r=s.s*(46+300*Math.pow(b,.62)),al=.5*(1-b/2.2)*cl(b*8)*(1-lin(t,54.95,55.4));if(al<=0)continue;
  X.save();X.translate(s.x,s.y);X.scale(1,.97);X.lineWidth=5*s.s*(1-b/3);X.strokeStyle=`rgba(255,255,255,${al})`;X.beginPath();X.arc(0,0,r,0,TAU);X.stroke();X.lineWidth=4*s.s;X.strokeStyle=`rgba(0,60,90,${al*.35})`;X.beginPath();X.arc(0,0,r+7*s.s,0,TAU);X.stroke();X.restore()}}}
function splashFx(X,t){for(const s of SPL){const a=t-s.t;if(a<0||a>.6)continue;
 if(a<.3){const k=a/.3;X.save();X.globalAlpha=.85*(1-k);const g=X.createRadialGradient(s.x,s.y,0,s.x,s.y,s.s*120*(.6+k));g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(.6,'rgba(235,252,255,.6)');g.addColorStop(1,'rgba(235,252,255,0)');X.fillStyle=g;X.beginPath();X.arc(s.x,s.y,s.s*120*(.6+k),0,TAU);X.fill();X.restore()}
 if(s.drops){const r=R(Math.round(s.t*100));for(let i=0;i<20;i++){const an=r()*TAU,sp=.5+r()*.8,d=s.s*(70+330*sp*(a/.6)),up=Math.sin(PI*a/.6),rad=s.s*(5+6*r())*(1+up*.8);
  X.globalAlpha=.9*(1-a/.6);circ(X,s.x+Math.cos(an)*d,s.y+Math.sin(an)*d*.9-up*30*s.s,rad,'#ffffff')}X.globalAlpha=1}}}

// ================= levende ting =================
function sunRefl(X,t,cx,cy,k,warm,sc=1){if(k<=0)return;X.save();X.globalCompositeOperation='screen';const g=X.createRadialGradient(cx,cy,0,cx,cy,400*sc);
 g.addColorStop(0,warm?`rgba(255,175,90,${.6*k})`:`rgba(255,200,180,${.55*k})`);g.addColorStop(.45,warm?`rgba(255,130,70,${.22*k})`:`rgba(255,170,150,${.2*k})`);g.addColorStop(1,'rgba(255,140,80,0)');X.fillStyle=g;X.fillRect(cx-400*sc,cy-400*sc,800*sc,800*sc);
 const r=R(Math.floor(t*15)*31+(warm?1:2));for(let i=0;i<190;i++){const rad=Math.sqrt(r()),an=r()*TAU,dx=Math.cos(an)*rad*200*sc,dy=Math.sin(an)*rad*290*sc,L=(10+r()*46)*(1-rad*.55)*sc;
  X.globalAlpha=k*(.35+.65*(1-rad))*(.4+.6*r());X.fillStyle=warm?(r()<.5?'#ffd49a':'#fff1d0'):(r()<.5?'#ffe2d6':'#fff6ec');rr(X,cx+dx-L/2,cy+dy-2,L,3+r()*3.5,2);X.fill()}
 X.globalAlpha=k;const c2=X.createRadialGradient(cx,cy,0,cx,cy,90*sc);c2.addColorStop(0,'rgba(255,250,235,.9)');c2.addColorStop(1,'rgba(255,240,210,0)');X.fillStyle=c2;X.fillRect(cx-90*sc,cy-90*sc,180*sc,180*sc);X.restore()}
function parasol(X,t){const k=lin(t,12.2,14.4);if(k<=0||k>=1)return;const x=lerp(-360,1440,eio(k)),y=1240+Math.sin(k*PI)*-60;X.save();X.translate(x,y);X.rotate(k*1.2);X.globalAlpha=.26*Math.sin(k*PI)**.3;
 X.fillStyle='rgb(10,48,72)';X.beginPath();for(let i=0;i<=16;i++){const an=i/16*TAU,rad=i%2?300:340;X.lineTo(Math.cos(an)*rad,Math.sin(an)*rad)}X.closePath();X.fill();X.globalCompositeOperation='destination-out';X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=6;
 for(let i=0;i<8;i++){X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(i*PI/4)*330,Math.sin(i*PI/4)*330);X.stroke()}X.restore()}
function durag(X,t,sh){const k1=eo(lin(t,17.5,18.2)),k2=ei(lin(t,19.3,20.4));if(k1<=0||k2>=1)return;const x=lerp(-240,430,k1)+lerp(0,-700,k2)+Math.sin(t*1.5)*8,y=lerp(1150,1250,k1)+lerp(0,260,k2);
 X.save();X.translate(x+(sh?30:0),y+(sh?48:0));X.rotate(.3+Math.sin(t*.9)*.12+k2*.6);if(sh){X.globalAlpha=.3;X.filter='blur(12px)'}
 const col=sh?'rgb(8,40,70)':'#c21f30';X.fillStyle=col;X.beginPath();X.ellipse(0,0,92,80,0,0,TAU);X.fill();
 for(const s of[-1,1]){X.beginPath();X.moveTo(s*26,62);for(let i=0;i<=12;i++){const u=i/12;X.lineTo(s*(26+u*30)+Math.sin(t*3.2+u*5+s)*18*u,62+u*300)}for(let i=12;i>=0;i--){const u=i/12;X.lineTo(s*(26+u*30)+Math.sin(t*3.2+u*5+s)*18*u+s*(30-u*8),62+u*300)}X.closePath();X.fill()}
 if(!sh){const g=X.createLinearGradient(-90,-80,90,80);g.addColorStop(0,'rgba(255,255,255,.5)');g.addColorStop(.35,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(0,0,0,.35)');X.fillStyle=g;X.beginPath();X.ellipse(0,0,92,80,0,0,TAU);X.fill();
  X.strokeStyle='rgba(255,255,255,.4)';X.lineWidth=4;X.beginPath();X.moveTo(0,-78);X.lineTo(0,76);X.stroke();X.strokeStyle='rgba(120,0,15,.6)';X.lineWidth=10;X.beginPath();X.ellipse(0,0,92,80,0,.3*PI,.7*PI);X.stroke()}
 X.restore()}
const LAN=[...Array(6)].map((_,i)=>({a:i/6*TAU+.3,d:i*.11}));
function lanternPos(i,t){const L=LAN[i],k1=eo(lin(t,WT(8,0)+L.d,WT(8,0)+L.d+.9)),k2=ei(lin(t,22.9+L.d*.5,23.9+L.d*.5));if(k1<=0||k2>=1)return null;const rad=lerp(700,230,k1)+Math.sin(t*1.1+i)*10,an=L.a+t*.12;
 return{x:540+Math.cos(an)*rad-k2*900,y:1220+Math.sin(an)*rad*.9-k2*500}}
function lanterns(X,t,pass){for(let i=0;i<6;i++){const p=lanternPos(i,t);if(!p)continue;const pulse=1+.35*Math.exp(-Math.max(0,t-WT(8,6))*5)*(t>WT(8,6)?1:0)+.35*Math.exp(-Math.max(0,t-WT(8,11))*5)*(t>WT(8,11)?1:0);
 if(pass==='sh'){X.globalAlpha=.3;ell(X,p.x+20,p.y+34,40,40,'rgb(8,40,70)');X.globalAlpha=1}
 else if(pass==='obj'){circ(X,p.x,p.y,38,'#f6efe2');circ(X,p.x,p.y,30,'#fffaf0');circ(X,p.x,p.y,13,'#ffb347');circ(X,p.x,p.y-2,7,'#fff6d0')}
 else{const g=X.createRadialGradient(p.x,p.y,0,p.x,p.y,180*pulse);g.addColorStop(0,'rgba(255,190,90,.75)');g.addColorStop(1,'rgba(255,140,40,0)');X.fillStyle=g;X.fillRect(p.x-200*pulse,p.y-200*pulse,400*pulse,400*pulse)}}}
const fireK=t=>cl(lin(t,WT(7,1)-.05,WT(7,1)+.3))*(1-cl(lin(t,37.0,37.8)));
function fire(X,t){const k=fireK(t);if(k<=0)return;const tt=Math.floor(t*15)/15,r=R(Math.floor(t*15));X.save();X.translate(985,1868);X.globalCompositeOperation='lighter';
 for(const[col,s]of[['rgba(255,80,20,.7)',1],['rgba(255,150,40,.75)',.75],['rgba(255,230,140,.85)',.45]])for(let j=0;j<5;j++){const ox=(r()-.5)*44*s,rad=(26+r()*18)*s*k*(1+.15*Math.sin(tt*20+j));X.fillStyle=col;X.beginPath();X.ellipse(ox,(r()-.6)*30*s,rad,rad*1.25,0,0,TAU);X.fill()}X.restore()}
function ropes(X,t){const k1=eo(lin(t,28.25,28.9)),k2=ei(lin(t,30.6,31.3));if(k1<=0||k2>=1)return;const oy=lerp(-1950,0,k1)+lerp(0,1950,k2);
 for(const rx of[318,762]){X.save();X.translate(0,oy);X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=4;X.beginPath();X.moveTo(rx,-40);X.lineTo(rx,1780);X.stroke();
  for(let y=-20,i=0;y<1780;y+=34,i++){const yy=y+Math.sin(t*2+y*.01)*2;X.globalAlpha=.35;ell(X,rx+12,yy+18,16,14,'rgb(8,40,70)');X.globalAlpha=1;const col=i%8<1?'#ff4b4b':i%2?'#ffffff':'#2a7fd4';
   ell(X,rx,yy,16,15,col);ell(X,rx-5,yy-5,5,4,'rgba(255,255,255,.6)')}X.restore()}}
function swimmer(X,t){const k=lin(t,WT(11,8)-.3,32.3);if(k<=0||k>=1)return;const y=lerp(1960,-260,k),x=540+Math.sin(t*2.6)*8,p=(t*1.45)%1;
 // kølvand
 X.save();X.strokeStyle='rgba(255,255,255,.45)';X.lineWidth=5;X.beginPath();X.moveTo(x-30,y+120);X.lineTo(x-150,y+520);X.moveTo(x+30,y+120);X.lineTo(x+150,y+520);X.stroke();
 for(let i=0;i<10;i++){const r=R(Math.floor(t*15)*7+i);circ(X,x+(r()-.5)*60,y+170+r()*90,4+r()*7,'rgba(255,255,255,.8)')}
 X.globalAlpha=.4;X.translate(18,30);ell(X,x,y+40,50,110,'rgb(8,40,70)');X.restore();
 X.save();X.translate(x,y);X.globalAlpha=.55;ell(X,0,90,34,80,'#2f7f96');X.fillRect(-26,150,20,80);X.fillRect(6,150,20,80);X.globalAlpha=1;
 ell(X,0,22,58,30,'#c18a62');const arm=(s,ph)=>{const fw=Math.cos(ph*TAU);X.strokeStyle='#c18a62';X.lineWidth=20;X.lineCap='round';X.beginPath();X.moveTo(s*46,18);X.lineTo(s*(56+10*fw),18-150*fw);X.stroke();ell(X,s*(56+10*fw),18-150*fw,12,14,'#c18a62')};
 arm(-1,p);arm(1,(p+.5)%1);ell(X,0,-12,30,34,'#ff8a3d');ell(X,-8,-24,10,7,'rgba(255,255,255,.5)',-.5);X.restore()}
function ducks(X,t,pass){if(t<WT(12,5)-.2||t>36.6)return;for(let i=0;i<5;i++){const x=-170-i*135+(t-WT(12,5)+.2)*330,y=1560+Math.sin(t*3+i)*6;if(x<-200||x>1300)continue;const s=SP.duck,k=.3;
 X.save();X.translate(x,y);X.rotate(PI/2+Math.sin(t*4+i)*.08);if(pass==='sh'){X.globalAlpha=.35;X.drawImage(s.sh,-s.sh.width*k/2+10,-s.sh.height*k/2+18,s.sh.width*k,s.sh.height*k)}else X.drawImage(s.cv,-s.w*k/2,-s.h*k/2,s.w*k,s.h*k);X.restore()}}
function cards(X,t,pass){const T0=[36.1,36.35,36.58],F=[[470,1240,-.32],[540,1215,0],[612,1240,.32]];const ex=ei(lin(t,37.9,38.8));if(t<T0[0]-.3||ex>=1)return;
 F.forEach(([x,y,r],i)=>{const d=t-T0[i];if(d<-.3)return;const e=eo(lin(d,-.3,0)),s=1.15*(1+.35*(1-e)),flip=i===1?lin(t,WT(14,5)-.05,WT(14,5)+.2):0,sx=Math.abs(Math.cos(flip*PI))||.02,face=flip>.5;
  const sp=face?SP.cardF:SP.cardB;X.save();X.translate(x+ex*900,y-ex*200+Math.sin(t*1.8+i)*4);X.rotate(r+ex*.8);X.scale(s*sx,s);X.globalAlpha=cl(e*5);
  if(pass==='sh'){X.globalAlpha*=.35;X.drawImage(sp.sh,-sp.sh.width/2+14,-sp.sh.height/2+24)}else X.drawImage(sp.cv,-sp.w/2,-sp.h/2);X.restore()})}
function feet(X,t){const k1=eo(lin(t,WT(15,0)-.1,WT(15,0)+.5)),k2=ei(lin(t,40.4,41.0));if(k1<=0||k2>=1)return;const reach=lerp(0,300,k1)*(1-k2);
 for(const[fx,s]of[[430,-1],[600,1]]){const kick=Math.sin(t*5+s)*10,top=1772-reach;X.save();X.globalAlpha=.95;
  const g=X.createLinearGradient(0,top,0,1772);g.addColorStop(0,'#c49a80');g.addColorStop(1,'#d9aa88');X.fillStyle=g;X.beginPath();X.moveTo(fx-40,1780);X.quadraticCurveTo(fx-44+kick*.3,top+150,fx-30+kick,top+20);
  X.quadraticCurveTo(fx+kick,top-28,fx+30+kick,top+20);X.quadraticCurveTo(fx+44+kick*.3,top+150,fx+40,1780);X.closePath();X.fill();
  for(let i=0;i<5;i++){const tx=fx+kick-24+i*12*(s<0?1:1),ty=top-8+Math.abs(i-1.5)*3;ell(X,tx,ty,7,9,'#c99d82');ell(X,tx,ty-3,4,4,'rgba(255,95,140,.85)')}X.restore()}}
function wind(X,t){for(const[t0,t1]of[[WT(16,0)-.1,42.2],[WT(18,4)-.1,47.9]]){const k=lin(t,t0,t1);if(k<=0||k>=1)continue;const env=Math.sin(k*PI);const r=R(Math.round(t0*10));
 X.save();X.strokeStyle=`rgba(255,255,255,${.45*env})`;X.lineCap='round';for(let i=0;i<34;i++){const y=640+r()*1080,L=80+r()*160,sp=700+r()*500,x=((r()*1500+(t-t0)*sp)%1500)-250;X.lineWidth=2+r()*3;
  X.beginPath();X.moveTo(x,y);X.quadraticCurveTo(x+L/2,y-8,x+L,y);X.stroke()}X.restore()}}
function footprints(X,t){for(let i=0;i<8;i++){const ti=WT(17,9)-.6+i*.16;if(t<ti)continue;const a=cl(1-(t-ti)/5);if(a<=0)continue;const x=330+i*90,y=1872+(i%2?18:-14);X.save();X.globalAlpha=.4*a;X.translate(x,y);X.rotate(PI/2);
 ell(X,0,0,15,26,'rgb(70,45,25)');ell(X,0,-34,13,12,'rgb(70,45,25)');X.restore()}}
function car2(X,t,pass){const k=lin(t,WT(18,0)-.2,48.0);if(k<=0||k>=1)return;const y=lerp(2140,-520,k),x=540,s=SP.car,kk=.8;
 if(pass==='sh'){X.save();X.globalAlpha=.35;X.drawImage(s.sh,x-s.sh.width*kk/2+24,y-s.sh.height*kk/2+40,s.sh.width*kk,s.sh.height*kk);X.restore();return}
 if(pass==='wake'){X.save();X.strokeStyle='rgba(255,255,255,.5)';X.lineWidth=6;for(let j=0;j<3;j++){const o=j*70;X.globalAlpha=.6-j*.15;X.beginPath();X.moveTo(x-110-o*.4,y+230+o);X.lineTo(x-260-o*.9,y+700+o);X.moveTo(x+110+o*.4,y+230+o);X.lineTo(x+260+o*.9,y+700+o);X.stroke()}
  for(let i=0;i<14;i++){const r=R(Math.floor(t*15)*5+i);circ(X,x+(r()-.5)*220,y+250+r()*80,4+r()*8,'rgba(255,255,255,.75)')}X.restore();return}
 X.drawImage(s.cv,x-s.w*kk/2,y-s.h*kk/2+Math.sin(t*3)*3,s.w*kk,s.h*kk)}
function vortex(X,t){const k=lin(t,47.5,50.2);if(k<=0||k>=1)return;const env=Math.min(1,k*5,(1-k)*5),cx=540,cy=1000;X.save();X.translate(cx,cy);
 const g=X.createRadialGradient(0,0,0,0,0,260);g.addColorStop(0,`rgba(0,40,70,${.45*env})`);g.addColorStop(1,'rgba(0,40,70,0)');X.fillStyle=g;X.beginPath();X.arc(0,0,260,0,TAU);X.fill();
 X.strokeStyle=`rgba(255,255,255,${.5*env})`;X.lineCap='round';for(let j=0;j<7;j++){X.lineWidth=4;X.beginPath();for(let i=0;i<=40;i++){const u=i/40,rad=20+u*280,an=j*TAU/7+u*4.2-t*3.2;i?X.lineTo(Math.cos(an)*rad,Math.sin(an)*rad*.92):X.moveTo(Math.cos(an)*rad,Math.sin(an)*rad*.92)}X.stroke()}
 for(let i=0;i<9;i++){const p=lin(t,WT(19,2)-.3+i*.09,WT(19,7)+i*.06);if(p<=0||p>=1)continue;const rad=320*(1-p),an=i*TAU/9+p*7;X.save();X.translate(Math.cos(an)*rad,Math.sin(an)*rad);X.rotate(an*2);X.globalAlpha=1-p*.6;
  ell(X,0,0,16*(1-p*.5),9*(1-p*.5),i%2?'#ff7aa8':'#ffd0e0');X.restore()}X.restore()}

// ================= lys gennem døgnet =================
const AMB=[[0,[255,250,240]],[7,[255,240,220]],[8.5,[255,190,150]],[13.5,[230,140,140]],[16.5,[120,115,175]],[17.6,[78,92,150]],[36.5,[78,92,150]],[39,[150,130,185]],[41,[240,175,185]],[45,[255,232,212]],[52,[255,246,232]],[55,[255,250,240]],[99,[255,250,240]]];
function amb(t){let i=0;while(i<AMB.length-2&&t>=AMB[i+1][0])i++;const[a,A]=AMB[i],[b,B]=AMB[i+1],k=eio(lin(t,a,b));return A.map((v,n)=>lerp(v,B[n],k))}
function lightsK(t){const on=WT(6,5);if(t<on)return 0;const fl=t<on+.35?((Math.floor((t-on)*20)%2)?.3:1):1;return fl*(1-cl(lin(t,39.6,41.2)))}
const sunK=t=>{const A=amb(t);return cl((A[0]+A[1]+A[2])/3/240-.3)};

// ================= tekst: oppustelige nøgleord + rund tekst =================
const KS=[{0:'p',4:'w'},{3:'g',7:'w',8:'w',9:'w'},{0:'o',1:'w',2:'w',3:'w'},{1:'o'},{3:'w',4:'w',5:'w'},{6:'g',7:'s'},{9:'s',10:'s',11:'s'},{0:'p',1:'o',4:'s'},{9:'o',10:'o',11:'o'},
 {2:'g',3:'s',4:'s'},{2:'p',7:'w',8:'w'},{0:'p',4:'s',8:'o'},{0:'g',1:'p'},{4:'p',6:'s'},{2:'g',5:'p'},{0:'s',2:'p',3:'p',6:'o'},{0:'s',3:'w'},{6:'g',11:'o'},{1:'s',4:'g'},{2:'o',7:'s'},{2:'s',4:'g',8:'p'},{2:'p',4:'w',10:'o'}];
const COL={o:ORNG,p:PINK,g:YEL,s:MINT,w:'rb'};
let BLOCKS=[];const TY0=96,TY1=640,MAXW=980;
function layout(){BLOCKS=LY.map((L,li)=>{const ks=KS[li]||{};const items=L.w.map(([txt,t],wi)=>{const st=ks[wi];return{txt:st?txt.toUpperCase():txt,t,st,size:st?156:64,col:st?COL[st]:'#fff',ro:li+wi}});
  const wOf=o=>{M.font=o.st?`700 ${o.size}px Fredoka`:`600 ${o.size}px Fredoka`;return M.measureText(o.txt).width+(o.st?o.size*.15:0)},gp=(a,b)=>Math.max(a.st?a.size*.08:a.size*.3,b.st?b.size*.08:b.size*.3);
  const rows=[];let cur=[],cw=0;
  for(const o of items){o.w=wOf(o);if(o.w>MAXW){o.size=Math.floor(o.size*MAXW/o.w);o.w=wOf(o)}const gap=cur.length?gp(cur[cur.length-1],o):0;
   const big=!!o.st,rowBig=cur.some(x=>x.st);if(cur.length&&(cw+gap+o.w>MAXW||(big&&!rowBig&&cur.length>2)||(rowBig&&!big&&cur[cur.length-1].st&&cw>MAXW*.55))){rows.push(cur);cur=[];cw=0}
   cw+=(cur.length?gp(cur[cur.length-1],o):0)+o.w;cur.push(o)}if(cur.length)rows.push(cur);
  const rw=r=>r.reduce((a,o,i)=>a+o.w+(i?gp(r[i-1],o):0),0),rh=r=>Math.max(...r.map(o=>o.st?o.size*.98:o.size*1.15));
  const R2=rows.map(r=>({items:r,wd:rw(r),h:rh(r)}));let tot=R2.reduce((a,r,i)=>a+r.h+(i?10:0),0);
  if(tot>TY1-TY0){const k=(TY1-TY0)/tot;R2.forEach(r=>{r.items.forEach(o=>{o.size=Math.floor(o.size*k);o.w=wOf(o)});r.wd=rw(r.items);r.h=rh(r.items)});tot=R2.reduce((a,r,i)=>a+r.h+(i?10:0),0)}
  let y=(TY0+TY1)/2-tot/2;R2.forEach(r=>{y+=r.h;let x=540-r.wd/2;r.items.forEach((o,i)=>{if(i)x+=gp(r.items[i-1],o);o.x=x;o.y=y-(o.st?0:r.h*.06);x+=o.w});y+=10});
  for(const r of R2)for(const o of r.items)if(o.st){o.sp=P.word(o.txt,o.size,o.col,{ro:o.ro})}
  return{t0:L.w[0][1]-.06,rows:R2}});
 BLOCKS.forEach((b,i)=>{const nx=BLOCKS[i+1];b.t1=nx?nx.t0-.02:55.12})}
function itemState(b,o,t){if(t<b.t0||t>=b.t1+.12||t<o.t-.05)return null;const age=t-(o.t-.05),ga=t>=b.t1?1-lin(t,b.t1,b.t1+.12):1,drop=o.st?1-eo(cl(age/.22)):0;return{age,ga,drop}}
function textShadows(X,t){for(const b of BLOCKS)for(const r of b.rows)for(const o of r.items){if(!o.st)continue;const s=itemState(b,o,t);if(!s)continue;const sp=o.sp,k=1+.35*s.drop,cx=o.x+o.w/2,cy=o.y-o.size*.36,bob=Math.sin(t*2.1+o.ro)*4;
  X.save();X.globalAlpha=.34*s.ga*cl(s.age/.1)*(1-s.drop*.5);X.translate(cx+16+s.drop*40,cy+28+s.drop*60+bob);X.scale(k,k);X.drawImage(sp.sh,-sp.sh.width/2+(sp.w/2-(o.x+o.w/2-(o.x-sp.pad)))*0,-sp.sh.height/2);X.restore()}}
function drawText(X,t){for(const b of BLOCKS)for(const r of b.rows)for(const o of r.items){const s=itemState(b,o,t);if(!s)continue;
 if(o.st){const sp=o.sp,k=1+.35*s.drop,cx=o.x+o.w/2,cy=o.y-o.size*.36,bob=Math.sin(t*2.1+o.ro)*4,rot=Math.sin(t*1.4+o.ro)*.02+s.drop*.08;
  X.save();X.globalAlpha=s.ga*cl(s.age/.06);X.translate(cx,cy+bob-s.drop*30);X.rotate(rot);X.scale(k,k);X.drawImage(sp.cv,-sp.w/2,-(sp.pad+o.size*1.02)+o.size*.36);X.restore()}
 else{const pk=s.age<.12?1+.16*(1-s.age/.12):1,cx=o.x+o.w/2,cy=o.y-o.size*.35;X.save();X.globalAlpha=s.ga*cl(s.age/.05+.25);X.translate(cx,cy);X.scale(pk,pk);X.translate(-cx,-cy);
  X.font=`600 ${o.size}px Fredoka`;X.textAlign='left';X.textBaseline='alphabetic';X.lineJoin='round';X.shadowColor='rgba(0,30,50,.55)';X.shadowBlur=12;X.shadowOffsetY=4;X.strokeStyle=NAVY;X.lineWidth=9;X.strokeText(o.txt,o.x,o.y);X.shadowColor='transparent';
  X.fillStyle='#fffdf6';X.fillText(o.txt,o.x,o.y);X.restore()}}}
function keyRings(){for(const b of BLOCKS)for(const r of b.rows)for(const o of r.items)if(o.st)SPL.push({t:o.t+.12,x:o.x+o.w/2,y:o.y-o.size*.3,s:Math.min(.9,o.w/520),drops:0,soft:1})}

// ================= outro: tre luftmadrasser + tekst på håndklædet =================
const MAT=[['LIKE','hvis den ramte'],['FØLG','for mere'],['SKRIV','hvad du synes']],MY=[1330,1484,1638];
function matPose(i,t){const t0=OUT0+i*.25;if(t<t0-.05)return null;const kfs=[[t0-.05,-600,MY[i],-.14],[t0+.42,540,MY[i],(i-1)*.03],[OUTX+i*.05,544,MY[i]+4,(i-1)*.02],[HOME1-.08+i*.03,1680,MY[i]+40,.2]];
 if(t>kfs[3][0])return null;let j=0;while(j<2&&t>=kfs[j+1][0])j++;const A=kfs[j],B=kfs[j+1],e=j===2?ei(lin(t,A[0],B[0])):eo(lin(t,A[0],B[0]));return{x:lerp(A[1],B[1],e),y:lerp(A[2],B[2],e)+Math.sin(t*2+i)*4,r:lerp(A[3],B[3],e)}}
function mattresses(X,t,pass){for(let i=0;i<3;i++){const p=matPose(i,t);if(!p)continue;const s=SP.mat[i],k=.96;X.save();X.translate(p.x,p.y);X.rotate(p.r);
 if(pass==='sh'){X.globalAlpha=.35;X.drawImage(s.sh,-s.sh.width*k/2+18,-s.sh.height*k/2+30,s.sh.width*k,s.sh.height*k);X.restore();continue}
 X.drawImage(s.cv,-s.w*k/2,-s.h*k/2,s.w*k,s.h*k);X.translate(-300,0);X.fillStyle='#fff';X.strokeStyle='#fff';
 if(i===0){heartP(X,0,6,52);X.fill()}else if(i===1){X.lineWidth=8;X.beginPath();X.arc(0,0,27,0,TAU);X.stroke();X.lineWidth=8;X.lineCap='round';X.beginPath();X.moveTo(-13,0);X.lineTo(13,0);X.moveTo(0,-13);X.lineTo(0,13);X.stroke()}
 else{rr(X,-28,-22,56,38,12);X.fill();X.beginPath();X.moveTo(-10,14);X.lineTo(-18,30);X.lineTo(6,14);X.fill()}
 X.shadowColor='rgba(0,0,0,.3)';X.shadowBlur=6;X.shadowOffsetY=3;X.font='700 74px Fredoka';X.textAlign='left';X.textBaseline='middle';X.fillText(MAT[i][0],56,4);const w=X.measureText(MAT[i][0]).width;
 X.font='500 40px Fredoka';X.fillText(MAT[i][1],56+w+22,8);X.restore()}}
function towelText(X,t){const k=lin(t,OUT0+.75,OUT0+.95)*(1-lin(t,OUTX+.1,OUTX+.35));X.save();X.translate(400,1890);X.rotate(-.025);X.textAlign='center';X.textBaseline='middle';
 X.globalAlpha=1-k;X.font='600 34px Fredoka';X.fillStyle='#173a52';X.fillText('TOPGUNN × BENJAMIN HAV',0,-10);if(k>0){X.globalAlpha=k;X.font='600 36px Fredoka';X.fillStyle='#d23d78';X.fillText('og ønsk det næste nummer',0,-10)}X.restore()}

// ================= kamera-rystelser =================
const SH=[];OB.forEach(o=>{if(o.drop)SH.push([o.kf[0][0]+.02,o.s==='duck'&&o.k>1?16:8])});SPL.forEach(s=>{if(s.s>1)SH.push([s.t,12])});SH.push([WT(1,9),6],[WT(10,9),7],[WT(14,5),5]);
let KEYT=[];

// ================= tegn ting (skygge / objekt) =================
function drawSprites(X,t,pass){
 for(let i=0;i<7;i++){const p=titlePose(i,t);if(!p)continue;const s=SP.title[i],q=bobbed(p,t,i*1.7);X.save();X.translate(q.x,q.y);X.rotate(q.r);
  if(pass==='sh'){X.globalAlpha=.34;X.drawImage(s.sh,-s.sh.width/2+18,-s.sh.height/2+30)}else X.drawImage(s.cv,-s.w/2,-s.h/2);X.restore()}
 OB.forEach((o,n)=>{const p0=pose(o,t);if(!p0)return;const p=bobbed(p0,t,n*1.3),s=SP[o.s];X.save();
  if(pass==='sh'){X.translate(p.x+22*(1+p.lift*4),p.y+36*(1+p.lift*4));X.rotate(p.r);X.scale(p.k*(1+p.lift*.3),p.k*(1+p.lift*.3));X.globalAlpha=.34*p.a*(1-p.lift*.6);X.drawImage(s.sh,-s.sh.width/2,-s.sh.height/2)}
  else{X.translate(p.x,p.y);X.rotate(p.r);X.scale(p.k,p.k);X.globalAlpha=p.a;X.drawImage(s.cv,-s.w/2,-s.h/2)}X.restore()})}

// ================= render =================
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);
 const amp=cl(t/.5)*(1-cl((t-OUTX)/.4)),b=FIN.bob(t-PH,BEAT*2,KEYT,.75*amp),sh0=FIN.shake(t,SH),gate=1-cl((t-OUTX)/.3);
 const dx=b.dx+sh0.dx*gate,dy=b.dy+sh0.dy*gate,rot=b.rot+sh0.rot*gate,zs=1+.012*Math.sin(t/TOTAL*TAU*3)*amp;
 const cam=ctx=>{ctx.setTransform(SC,0,0,SC,0,0);ctx.translate(540+dx,960+dy);ctx.rotate(rot);ctx.scale(zs,zs);ctx.translate(-540,-960)};
 M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#000';M.fillRect(0,0,W*SC,H*SC);
 cam(M);const ph=t/TOTAL*TAU*20;
 for(let y=-48;y<1760;y+=16){const dxs=3.2*Math.sin(y*.017+ph)+1.8*Math.sin(y*.043-ph*1.3),sy=Math.max(0,y);M.drawImage(FLOOR,0,sy*SC,(W+60)*SC,17*SC,-30+dxs,y,W+60,17)}
 // kaustik
 const sk=sunK(t),lk=lightsK(t),ci=Math.floor(((t/TOTAL*28)%1)*24),cA=.62*sk+.22*lk;
 if(cA>0){M.save();M.globalCompositeOperation='screen';M.globalAlpha=cA;M.imageSmoothingEnabled=true;M.drawImage(CAU[ci],-10,-20,W+20,H+40);M.globalAlpha=cA*.45;M.drawImage(CAU[(ci+12)%24],-200,-300,W*1.4,H*1.4);M.restore()}
 // skygger på bunden
 parasol(M,t);feet(M,t);drawSprites(M,t,'sh');durag(M,t,1);lanterns(M,t,'sh');ducks(M,t,'sh');cards(M,t,'sh');car2(M,t,'sh');mattresses(M,t,'sh');
 M.save();M.setTransform(SC,0,0,SC,(b.dx*.35+sh0.dx*.3*gate)*SC,(b.dy*.35+sh0.dy*.3*gate)*SC);textShadows(M,t);M.restore();cam(M);
 // overflade: ringe, vind, kølvand, hvirvel og spejlinger
 ripples(M,t);wind(M,t);car2(M,t,'wake');vortex(M,t);
 sunRefl(M,t,540,1060,lin(t,7.7,8.4)*(1-lin(t,12.0,13.0)),1);sunRefl(M,t,540,lerp(900,780,lin(t,52.6,55)),lin(t,52.5,53.3)*(1-lin(t,54.6,55.25)),0,.8);
 // døgnets lys på vandet
 const A=amb(t);M.setTransform(1,0,0,1,0,0);M.globalCompositeOperation='multiply';M.fillStyle=`rgb(${A.map(Math.round).join(',')})`;M.fillRect(0,0,W*SC,H*SC);
 cam(M);M.globalCompositeOperation='screen';
 if(lk>0){for(const[lx,ly]of[[-40,760],[1120,1180],[-40,1560],[1120,420]]){const g=M.createRadialGradient(lx,ly,0,lx,ly,780);g.addColorStop(0,`rgba(110,245,255,${.8*lk})`);g.addColorStop(.5,`rgba(40,180,230,${.32*lk})`);g.addColorStop(1,'rgba(20,120,200,0)');M.fillStyle=g;M.fillRect(lx-780,ly-780,1560,1560)}
  M.fillStyle=`rgba(25,125,165,${.3*lk})`;M.fillRect(-60,-60,W+120,1830)}
 const fk=fireK(t);if(fk>0){const tt=Math.floor(t*15)/15,fl=.8+.13*Math.sin(tt*17.3)+.07*Math.sin(tt*41.1+1.3),g=M.createRadialGradient(985,1868,20,985,1868,620);g.addColorStop(0,`rgba(255,150,60,${.8*fk*fl})`);g.addColorStop(1,'rgba(255,90,30,0)');M.fillStyle=g;M.fillRect(300,1200,1000,900);
  M.globalAlpha=.5*fk;for(let i=0;i<10;i++){const y=1740-i*34,w2=26-i*1.8+6*Math.sin(t*6+i);M.fillStyle=`rgba(255,170,80,${.5-i*.04})`;rr(M,985-w2+Math.sin(t*3+i*1.4)*8,y,w2*2,10,5);M.fill()}M.globalAlpha=1}
 M.globalCompositeOperation='source-over';
 // ting på vandet i eget lag (får en mildere udgave af døgnets lys)
 const L=OBJ.getContext('2d');L.setTransform(1,0,0,1,0,0);L.globalCompositeOperation='source-over';L.globalAlpha=1;L.clearRect(0,0,W*SC,H*SC);cam(L);
 ropes(L,t);drawSprites(L,t,'obj');durag(L,t,0);lanterns(L,t,'obj');ducks(L,t,'obj');cards(L,t,'obj');swimmer(L,t);car2(L,t,'obj');mattresses(L,t,'obj');splashFx(L,t);
 L.drawImage(DECK,0,1700,W,260);fire(L,t);footprints(L,t);towelText(L,t);
 const lum=(A[0]+A[1]+A[2])/765;L.setTransform(1,0,0,1,0,0);L.globalCompositeOperation='source-atop';L.fillStyle=`rgba(${Math.round(A[0]*.5)},${Math.round(A[1]*.5)},${Math.round(A[2]*.62)},${(.12+.5*(1-lum)).toFixed(3)})`;L.fillRect(0,0,W*SC,H*SC);
 M.setTransform(1,0,0,1,0,0);M.drawImage(OBJ,0,0);cam(M);
 // glans, glimt og lanterne-lys
 M.save();M.globalCompositeOperation='screen';const gl=M.createLinearGradient(0,0,W,H);const sp=.35+.08*Math.sin(t/TOTAL*TAU*4);gl.addColorStop(0,'rgba(255,255,255,0)');gl.addColorStop(sp,'rgba(255,255,255,.07)');gl.addColorStop(sp+.12,'rgba(255,255,255,0)');M.fillStyle=gl;M.fillRect(0,0,W,1770);
 if(sk>.2){const r=R(Math.floor(t*10)*13+1);for(let i=0;i<26;i++){const x=r()*W,y=650+r()*1100,s2=5+r()*12;M.globalAlpha=sk*.8*r();star4(M,x,y,s2,'#ffffff')}}M.globalAlpha=1;lanterns(M,t,'glow');M.restore();
 // top-skygge bag teksten (dyb ende)
 M.setTransform(SC,0,0,SC,0,0);const sg=M.createLinearGradient(0,0,0,720);sg.addColorStop(0,'rgba(4,30,50,.42)');sg.addColorStop(1,'rgba(4,30,50,0)');M.fillStyle=sg;M.fillRect(0,0,W,720);
 M.setTransform(SC,0,0,SC,(b.dx*.35+sh0.dx*.3*gate)*SC,(b.dy*.35+sh0.dy*.3*gate)*SC);drawText(M,t);
 M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.04,.14,SC);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

// ================= forberedelse =================
const FONTS=[['Fredoka','fonts/fredoka-latin-500-normal.woff2','500'],['Fredoka','fonts/fredoka-latin-600-normal.woff2','600'],['Fredoka','fonts/fredoka-latin-700-normal.woff2','700'],['Inter','fonts/inter-latin-800-normal.woff2','800']];
const fontsP=Promise.all(FONTS.map(([fam,src,wt])=>{const f=new FontFace(fam,`url(${BASE}${src})`,{weight:wt});document.fonts.add(f);return f.load().catch(()=>null)}));
const ready=fontsP.then(()=>{VIG=FIN.vig(W*SC,H*SC);FLOOR=mkFloor();OBJ=mk(W*SC,H*SC);mkCaustics();DECK=mkDeck();bake();titlePos();layout();keyRings();KEYT=SH.map(s=>s[0]-PH);renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.PoolenScene=PoolenScene})();
