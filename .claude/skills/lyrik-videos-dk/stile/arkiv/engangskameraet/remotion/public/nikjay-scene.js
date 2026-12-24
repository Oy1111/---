// NIKJAY-SCENE: TopGunn ft. Benjamin Hav "Nik & Jay" som ENGANGSKAMERAET (55,57 s = 22 takter ved 95 BPM = 1667 frames).
// Én scene-fil til nikjay.html (render.mjs) og Remotion (remotion/src/NikJay.tsx). Kræver fin.js (FIN), nj-tekst.js (NJ_LY)
// og nj-fotos.js (NJ_FOTO).   const sc=NikJayScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Idé: Sankt Hans 23. juni er én dag skudt på et engangskamera. Hver linje er et fremkaldt foto med blitz, orange datostempel og
// tusch på kanten, der lander i en bunke på et stribet strandhåndklæde. Lyset på håndklædet går fra eftermiddag over solnedgang og
// bålnat til solopgang. Det ene foto (linje 2) er det rigtige billede af TopGunn og Benny fra musikvideoen (vevo-logo skåret væk).
// Kameraet selv er titlen i frame 0 (NIK & JAY på papomslaget). Ingen rigtige personer i nogen anden scene, ingen mærker, ingen SFX.
// LOOPER: til sidst blæser vinden billederne væk, kameraet kommer tilbage i midten og tælleren står på 24 igen = frame 0.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const PINK='#ff5d8f',ORNG='#ffb347',GOLD='#ffd66b',SEA='#3fd0c9',CREAM='#fff8ee',INK='#1d1b22',NAVY='#1b2342',REDM='#e5322e',WHM='#fffdf5';

function NikJayScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'';
// LOOP: 22 takter = 88 beats = 1667 frames. Video-tid 0 = sang 61,0 s (halv takt før "Pigerne vil ha' vores auto").
const W=1080,H=1920,BPM=95,BEAT=60/BPM,TOTAL=1667/30,PH=.5406;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');
const LY=window.NJ_LY||[];const R=FIN.R,mk=FIN.mk;const FF=window.NJ_FOTO.F;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:999;
const OUT0=53.4,OUTX=54.85,HOME1=55.35;
let VIG,TOWEL,IMG=null,SHP={},GTILE;

// ================= små tegnehjælpere =================
function rr(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function RR(c,x,y,w,h,r,f){rr(c,x,y,w,h,r);c.fillStyle=f;c.fill()}
function T(c,s,x,y,size,wt=800,col='#fff',al='left',fam='Inter'){c.font=`${wt} ${size}px ${fam}`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(s,x,y);return c.measureText(s).width}
function TW(c,s,size,wt=800,fam='Inter'){c.font=`${wt} ${size}px ${fam}`;return c.measureText(s).width}
function circ(c,x,y,r,f){c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle=f;c.fill()}
function line(c,pts,col,w,cap='round'){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.strokeStyle=col;c.lineWidth=w;c.lineCap=cap;c.lineJoin='round';c.stroke()}
function star4(c,x,y,r,col,a=1){c.save();c.globalAlpha*=a;c.fillStyle=col;c.beginPath();c.moveTo(x,y-r);c.quadraticCurveTo(x,y,x+r*.3,y);c.quadraticCurveTo(x,y,x,y+r);c.quadraticCurveTo(x,y,x-r*.3,y);c.quadraticCurveTo(x,y,x,y-r);c.fill();
 c.beginPath();c.moveTo(x-r*.7,y);c.quadraticCurveTo(x,y,x,y-r*.22);c.quadraticCurveTo(x,y,x+r*.7,y);c.quadraticCurveTo(x,y,x,y+r*.22);c.quadraticCurveTo(x,y,x-r*.7,y);c.fill();c.restore()}
function heart(c,x,y,s,col){c.save();c.translate(x,y);c.scale(s/40,s/40);c.fillStyle=col;c.beginPath();c.moveTo(0,20);c.bezierCurveTo(-30,0,-28,-26,-8,-24);c.quadraticCurveTo(-2,-23,0,-14);c.quadraticCurveTo(2,-23,8,-24);c.bezierCurveTo(28,-26,30,0,0,20);c.fill();c.restore()}
// streg der tegnes frem (prog 0..1 af polylinjens længde)
function strokeProg(c,pts,prog){if(prog<=0||pts.length<2)return;let L=0;const d=[];for(let i=1;i<pts.length;i++){const v=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);d.push(v);L+=v}
 let rem=L*cl(prog);c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length&&rem>0;i++){const v=d[i-1];if(v<=rem){c.lineTo(pts[i][0],pts[i][1]);rem-=v}else{const k=rem/v;c.lineTo(lerp(pts[i-1][0],pts[i][0],k),lerp(pts[i-1][1],pts[i][1],k));rem=0}}c.stroke()}

// ================= fingerskrift-font (enkeltstreg, bruges som tusch) =================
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
'-':[.32,'M0 .56L.32 .56'],'*':[.42,'M.21 .18L.21 .62M0 .28L.42 .52M0 .52L.42 .28'],'.':[.02,'M0 .94L0 .97'],',':[.04,'M.04 .9L0 1.08'],'→':[.7,'M0 .5L.66 .5M.42 .3L.68 .5L.42 .7'],
'+':[.46,'M0 .56L.46 .56M.23 .32L.23 .8'],'=':[.42,'M0 .44L.42 .44M0 .7L.42 .7'],'✓':[.62,'M0 .56L.22 .9L.62 .06'],
'&':[.58,'M.58 1L.12 .44C-.04 .22 .08 0 .26 0C.44 0 .5 .22 .36 .36L.08 .62C-.06 .78 .02 1 .26 1C.42 1 .52 .86 .58 .66']};
for(const k in GL){const d=GL[k][1],tk=d.match(/[MLCQ]|-?(?:\d*\.\d+|\d+)/g),S=[];let i=0,cur=null,p=[0,0];const num=()=>+tk[i++];
 while(i<tk.length){const cmd=tk[i++];if(cmd==='M'){p=[num(),num()];cur=[p];S.push(cur)}else if(cmd==='L'){p=[num(),num()];cur.push(p)}
  else if(cmd==='C'){const a=[num(),num()],b=[num(),num()],e=[num(),num()],s=p;for(let j=1;j<=14;j++){const u=j/14,v=1-u;cur.push([v*v*v*s[0]+3*v*v*u*a[0]+3*v*u*u*b[0]+u*u*u*e[0],v*v*v*s[1]+3*v*v*u*a[1]+3*v*u*u*b[1]+u*u*u*e[1]])}p=e}}
 GL[k]={w:GL[k][0],S:S.map(pts=>{let L=0;for(let j=1;j<pts.length;j++)L+=Math.hypot(pts[j][0]-pts[j-1][0],pts[j][1]-pts[j-1][1]);return{pts,L}})};GL[k].L=GL[k].S.reduce((a,s)=>a+s.L,0)}
function fwLay(str,h,seed){const out=[];let cx=0,tot=0;[...str].forEach((ch,i)=>{const g=GL[ch];if(!g){cx+=.4*h;return}const r=R(seed*131+i*17),sc=1+(r()-.5)*.1,oy=(r()-.5)*.06*h,jj=[r(),r(),r(),r()];
 out.push({g,x:cx,sc,oy,jj,L0:tot});tot+=g.L*h*sc;cx+=g.w*h*sc+.2*h});return{L:out,w:cx-.2*h,tot}}
const fwW=(str,h,seed=1)=>fwLay(str,h,seed).w;
function fw(ctx,str,x,y,h,prog,seed=1,lw=.15){const ly=fwLay(str,h,seed);let D=prog*ly.tot;ctx.lineWidth=lw*h;ctx.lineCap='round';ctx.lineJoin='round';
 for(const l of ly.L){const P=([gx,gy])=>[x+l.x+gx*h*l.sc+(1-gy)*h*.04+(l.jj[0]-.5)*.03*h*gy,y-h*l.sc+gy*h*l.sc+l.oy+(l.jj[1]-.5)*.03*h*gx];
  for(const s of l.g.S){if(D<=0)break;const pts=s.pts.map(P);ctx.beginPath();ctx.arc(pts[0][0],pts[0][1],lw*h*.5,0,TAU);ctx.fill();ctx.beginPath();ctx.moveTo(pts[0][0],pts[0][1]);
   let rem=Math.min(D,s.L*h*l.sc);D-=s.L*h*l.sc;for(let j=1;j<pts.length&&rem>0;j++){const d=Math.hypot(pts[j][0]-pts[j-1][0],pts[j][1]-pts[j-1][1]);if(d<=rem){ctx.lineTo(pts[j][0],pts[j][1]);rem-=d}else{const k=rem/d;ctx.lineTo(pts[j-1][0]+(pts[j][0]-pts[j-1][0])*k,pts[j-1][1]+(pts[j][1]-pts[j-1][1])*k);rem=0}}ctx.stroke()}}
 return ly.w}

// ================= 7-segment datostempel (orange LED, som på engangskameraer) =================
const SEGS={a:[[.1,0],[.9,0]],b:[[1,.07],[1,.45]],c:[[1,.55],[1,.93]],d:[[.1,1],[.9,1]],e:[[0,.55],[0,.93]],f:[[0,.07],[0,.45]],g:[[.1,.5],[.9,.5]]};
const DIG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'};
function seg7(X,str,xr,y,h){const w=h*.5,gap=h*.2,sl=h*.13,ch=[...str];let tw=0;for(const c of ch)tw+=c===' '?w*.7:c==="'"?w*.4:w+gap;let x=xr-tw;
 X.save();X.lineCap='round';X.lineWidth=h*.12;X.strokeStyle='#ffa043';X.shadowColor='rgba(255,100,20,.95)';X.shadowBlur=h*.3;X.globalAlpha*=.92;
 for(const c of ch){if(c===' '){x+=w*.7;continue}if(c==="'"){X.beginPath();X.moveTo(x+w*.3+sl,y-h);X.lineTo(x+w*.18+sl*.8,y-h*.74);X.stroke();x+=w*.4;continue}
  const P=([u,v])=>[x+u*w+(1-v)*sl,y-h+v*h];for(const k of DIG[c]||''){const[a,b]=SEGS[k],A=P(a),B=P(b);X.beginPath();X.moveTo(A[0],A[1]);X.lineTo(B[0],B[1]);X.stroke()}x+=w+gap}
 X.restore()}

// ================= de 24 billeder =================
const PR=[{t:WT(0,0),f:'car'},{t:WT(1,0),f:'real',land:1},{t:WT(3,0),f:'sunset'},{t:WT(4,0),f:'back2back'},{t:WT(4,6),f:'jump'},{t:WT(5,0),f:'calendar'},
 {t:WT(6,0),f:'run'},{t:WT(6,6),f:'tower'},{t:WT(7,0),f:'bonfire',flash:1},{t:WT(8,0),f:'sparkler'},{t:WT(8,6),f:'highfive'},{t:WT(9,0),f:'smiley',flash:1},
 {t:WT(10,0),f:'twirl'},{t:WT(11,0),f:'gym',flash:1},{t:WT(12,0),f:'icecream',flash:1},{t:WT(13,0),f:'heart',flash:1},{t:WT(14,0),f:'cards',flash:1},{t:WT(15,0),f:'feet'},
 {t:WT(16,0),f:'shades'},{t:WT(17,0),f:'footprints'},{t:WT(18,0),f:'road'},{t:WT(19,0),f:'hourglass'},{t:WT(20,0),f:'shell'},{t:WT(21,0),f:'sunrise'}];
const BD=32,BB=150,PCX=540,PCY=1195;
function geo(p){return p.land?{mw:920,mh:620,IW:840,IH:566}:{mw:800,mh:960,IW:760,IH:912}}
let GT=null;function grainTile(){if(GT)return GT;const s=192,c=mk(s,s),x=c.getContext('2d'),d=x.createImageData(s,s),r=R(77);
 for(let i=0;i<s*s;i++){const v=128+(r()+r()+r()-1.5)*120;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}x.putImageData(d,0,0);return GT=c}
function bake(p,i){const g=geo(p),{mw,mh,IW,IH}=g,m=mk(mw,mh),c=m.getContext('2d'),r=R(i*313+7);
 FF[p.f](c,mw,mh,IMG);
 // blitz: lyst i midten, mørkt mod kanten (natbilleder)
 if(p.flash){c.save();c.globalCompositeOperation='multiply';const gg=c.createRadialGradient(mw/2,mh*.5,mh*.12,mw/2,mh*.5,mh*.78);gg.addColorStop(0,'#fff');gg.addColorStop(.5,'#d8d0d8');gg.addColorStop(1,'rgb(34,30,52)');
  c.fillStyle=gg;c.fillRect(0,0,mw,mh);c.globalCompositeOperation='screen';const g2=c.createRadialGradient(mw/2,mh*.48,0,mw/2,mh*.48,mh*.45);g2.addColorStop(0,'rgba(255,250,240,.22)');g2.addColorStop(1,'rgba(255,250,240,0)');c.fillStyle=g2;c.fillRect(0,0,mw,mh);c.restore()}
 if(p.f!=='real'){c.save();c.globalCompositeOperation='soft-light';c.fillStyle='rgba(255,170,100,.32)';c.fillRect(0,0,mw,mh);c.restore()}
 c.save();c.globalCompositeOperation='lighten';c.fillStyle='rgb(30,24,36)';c.fillRect(0,0,mw,mh);c.globalCompositeOperation='source-over';c.fillStyle='rgba(255,236,220,.05)';c.fillRect(0,0,mw,mh);
 // lyslæk i kanten på hvert tredje billede
 if(i%3===1||i===8){const ly=mh*(.2+r()*.6),lx=r()<.5?0:mw;c.globalCompositeOperation='screen';const lg=c.createRadialGradient(lx,ly,0,lx,ly,mw*.62);lg.addColorStop(0,'rgba(255,110,50,.62)');lg.addColorStop(.45,'rgba(255,70,40,.22)');lg.addColorStop(1,'rgba(255,60,40,0)');c.fillStyle=lg;c.fillRect(0,0,mw,mh)}
 c.globalCompositeOperation='multiply';const vg=c.createRadialGradient(mw/2,mh/2,Math.min(mw,mh)*.35,mw/2,mh/2,Math.hypot(mw,mh)*.56);vg.addColorStop(0,'#fff');vg.addColorStop(1,'rgb(150,132,138)');c.fillStyle=vg;c.fillRect(0,0,mw,mh);
 c.globalCompositeOperation='overlay';c.globalAlpha=.2;c.fillStyle=c.createPattern(grainTile(),'repeat');c.fillRect(0,0,mw,mh);c.restore();
 // print: hvidt papir med bred kant forneden
 const OW=IW+BD*2,OH=IH+BD+BB,pc=mk(OW,OH),x=pc.getContext('2d');
 const pg=x.createLinearGradient(0,0,OW,OH);pg.addColorStop(0,'#fbf8f1');pg.addColorStop(1,'#efe9dd');x.fillStyle=pg;x.fillRect(0,0,OW,OH);
 x.save();x.globalAlpha=.05;x.fillStyle=x.createPattern(grainTile(),'repeat');x.fillRect(0,0,OW,OH);x.restore();
 x.filter='blur(.7px)';x.drawImage(m,0,0,mw,mh,BD,BD,IW,IH);x.filter='none';
 x.strokeStyle='rgba(40,30,30,.28)';x.lineWidth=2;x.strokeRect(BD,BD,IW,IH);
 x.save();x.beginPath();x.rect(BD,BD,IW,IH);x.clip();x.globalCompositeOperation='screen';const gl=x.createLinearGradient(BD,BD,BD+IW,BD+IH);gl.addColorStop(0,'rgba(255,255,255,0)');gl.addColorStop(.42,'rgba(255,255,255,.08)');gl.addColorStop(.5,'rgba(255,255,255,0)');x.fillStyle=gl;x.fillRect(BD,BD,IW,IH);x.restore();
 x.strokeStyle='rgba(0,0,0,.08)';x.lineWidth=2;x.strokeRect(1,1,OW-2,OH-2);
 const r2=R(i*911+5);return{cv:pc,OW,OH,IW,IH,ks:IW/mw,ox:(r2()-.5)*58,oy:(r2()-.5)*38,rot:(r2()-.5)*.13,sg:r2()<.5?-1:1}}
function mkShadow(OW,OH){const k=SHP[OW+'x'+OH];if(k)return k;const c=mk(OW+160,OH+160),x=c.getContext('2d');x.filter='blur(16px)';x.fillStyle='rgba(20,12,10,1)';x.fillRect(80,80,OW,OH);return SHP[OW+'x'+OH]=c}
let BK=[];

// ================= tusch og klistermærker på billederne =================
// koordinater: m = motivets koordinater (800x960 / 920x620), o = print-koordinater (hele papiret). lab = tusch på den hvide kant.
const DD=[
 [{k:'heart',t:.9,x:560,y:250,s:62,col:PINK},{k:'heart',t:1.2,x:670,y:330,s:46,col:PINK},{k:'heart',t:1.5,x:700,y:200,s:36,col:PINK},{k:'lab',t:WT(0,4)-.05,s:'VORES AUTO'}],
 [{k:'lab',t:WT(1,1),s:'MIG + BENNY'},{k:'txt',t:WT(1,7)-.05,s:'NIK & JAY',x:44,y:100,h:62,col:WHM},{k:'burst',t:WT(2,0)-.03,x:-28,y:28,r:96,s:'NYE!'}],
 [{k:'circ',t:WT(3,1),x:420,y:590,rx:124,ry:106,col:WHM},{k:'lab',t:WT(3,1)+.3,s:'SOLNEDGANG'}],
 [{k:'lab',t:WT(4,1),s:'DE NYE'},{k:'spark',t:WT(4,5),x:612,y:520,r:54}],
 [{k:'lab',t:WT(4,9)-.05,s:'N & J'},{k:'spark',t:WT(4,11),x:400,y:330,r:60},{k:'spark',t:WT(4,11)+.12,x:180,y:560,r:40}],
 [{k:'circ',t:WT(5,6)-.05,x:400,y:512,rx:168,ry:124,col:REDM},{k:'lab',t:WT(5,6),s:'1 DAG TILBAGE',d:.5}],
 [{k:'lab',t:WT(6,3)-.05,s:'NIK & JAY'},{k:'star',t:WT(6,5),x:640,y:170,r:54,col:WHM}],
 [{k:'lab',t:WT(6,9)-.05,s:'N & J'},{k:'heart',t:WT(6,11),x:400,y:330,s:52,col:PINK}],
 [{k:'lab',t:WT(7,0)+.05,s:'DURAG',d:.4},{k:'arr',t:WT(7,0)+.2,pts:[[120,330],[150,470],[238,560]],col:WHM},{k:'txt',t:WT(7,1),s:'BÅL',x:600,y:330,h:66,col:WHM},{k:'arr',t:WT(7,1)+.22,pts:[[640,350],[600,430],[520,470]],col:WHM}],
 [{k:'lab',t:WT(8,1),s:"VI' DE NYE"},{k:'spark',t:WT(8,3),x:300,y:300,r:44},{k:'spark',t:WT(8,5),x:530,y:520,r:40}],
 [{k:'lab',t:WT(8,8)-.05,s:'NIK & JAY'},{k:'spark',t:WT(8,11),x:400,y:250,r:66}],
 [{k:'lab',t:WT(9,2)-.05,s:'ALDRIG DÅRLIGE DAGE',h:50,d:.75},{k:'sun',t:WT(9,4),x:660,y:150,r:84}],
 [{k:'heart',t:WT(10,2),x:250,y:300,s:56,col:PINK},{k:'heart',t:WT(10,2)+.14,x:570,y:250,s:66,col:PINK},{k:'heart',t:WT(10,2)+.28,x:620,y:420,s:40,col:PINK},{k:'lab',t:WT(10,9)-.05,s:'DAMN',d:.35}],
 [{k:'lab',t:WT(11,4)-.05,s:'BYEN',x:150,d:.35},{k:'strike',t:WT(11,5)+.05,x0:136,x1:356,y:-26},{k:'lab',t:WT(11,8)-.05,s:'TRÆN ✓',x:448,d:.45}],
 [{k:'smile',t:WT(12,1),x:400,y:374,r:24,col:INK},{k:'lab',t:WT(12,5)-.05,s:'SOM BØRN'}],
 [{k:'htrace',t:WT(13,4)-.05,x:400,y:505,s:14.5,col:PINK},{k:'lab',t:WT(13,6),s:'GØR DET BARE',d:.55}],
 [{k:'lab',t:WT(14,3)-.05,s:'ET TRICK',d:.4},{k:'spark',t:WT(14,5),x:600,y:250,r:70}],
 [{k:'lab',t:WT(15,0)+.1,s:'FODDAMEN'},{k:'dots',t:WT(15,6)-.05,pts:[[130,180,22,PINK],[250,110,15,WHM],[630,170,21,GOLD],[710,280,14,PINK],[100,320,13,WHM]]}],
 [{k:'wind',t:WT(16,0),x:600,y:250,w:190,n:4,col:WHM},{k:'lab',t:WT(16,3),s:'ROCKSTAR',d:.45}],
 [{k:'arr',t:WT(17,0)+.15,pts:[[380,930],[500,620],[600,330]],col:NAVY},{k:'lab',t:WT(17,9)-.05,s:"LA' MIG GÅ",d:.45}],
 [{k:'circ',t:WT(18,1),x:165,y:505,rx:168,ry:66,col:REDM},{k:'lab',t:WT(18,4)-.05,s:'VIND I HÅRET',d:.6}],
 [{k:'arr',t:WT(19,2)-.05,pts:[[660,400],[600,540],[430,600]],col:NAVY},{k:'lab',t:WT(19,2),s:'LØBER',d:.4}],
 [{k:'circ',t:WT(20,2),x:400,y:700,rx:74,ry:54,col:REDM},{k:'lab',t:WT(20,3)-.05,s:"MINDRE = MER'",d:.6}],
 [{k:'scrib',t:WT(21,4)-.03,x:218,y:836,w:92,h:62},{k:'scrib',t:WT(21,4)+.07,x:322,y:824,w:92,h:62},{k:'scrib',t:WT(21,4)+.17,x:511,y:853,w:88,h:60},{k:'scrib',t:WT(21,4)+.27,x:609,y:867,w:88,h:60},
  {k:'lab',t:WT(21,9)-.18,s:'I MORGEN',d:.35}]];
const ENORMT=WT(20,8);

function ink(c,col,lw){c.strokeStyle=c.fillStyle=col;c.lineWidth=lw;c.lineCap='round';c.lineJoin='round';if(col===WHM){c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=4;c.shadowOffsetY=1.5}else{c.shadowColor='transparent'}}
function heartPts(x,y,s){const P=[];for(let i=0;i<=64;i++){const a=PI+i/64*TAU*1.04;P.push([x+16*Math.pow(Math.sin(a),3)*s,y-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))*s])}return P}
function drawDoodles(c,j,t,b){const L=DD[j]||[],mp=(x,y)=>[BD+x*b.ks,BD+y*b.ks];
 for(const d of L){if(t<d.t)continue;const a=t-d.t;c.save();
  if(d.k==='lab'){const h=d.h||64,dur=d.d||Math.min(.7,.075*d.s.length+.12),w=fwW(d.s,h,j+3),x=d.x??(b.OW-w)/2,y=BD+b.IH+BB*.5+h*.42;ink(c,INK,1);c.globalAlpha=.94;fw(c,d.s,x,y,h,lin(a,0,dur),j+3,.13)}
  else if(d.k==='txt'){const[x,y]=mp(d.x,d.y),h=d.h*b.ks;ink(c,d.col,1);fw(c,d.s,x,y,h,lin(a,0,Math.min(.6,.07*d.s.length+.1)),j+11,.14)}
  else if(d.k==='circ'){const[x,y]=mp(d.x,d.y),P=[];for(let i=0;i<=70;i++){const u=i/70,an=-2.3+u*TAU*1.12,w=1+.05*Math.sin(an*3+j);P.push([x+Math.cos(an)*d.rx*b.ks*w*(1+u*.04),y+Math.sin(an)*d.ry*b.ks*w])}ink(c,d.col,9);strokeProg(c,P,eo(lin(a,0,.38)))}
  else if(d.k==='heart'){const[x,y]=mp(d.x,d.y),s=d.s*b.ks/32;ink(c,d.col,7);strokeProg(c,heartPts(x,y,s),eo(lin(a,0,.3)))}
  else if(d.k==='htrace'){const[x,y]=mp(d.x,d.y);ink(c,d.col,10);strokeProg(c,heartPts(x,y,d.s*b.ks),eo(lin(a,0,.55)))}
  else if(d.k==='arr'){const P=[],q=d.pts.map(p=>mp(p[0],p[1]));for(let i=0;i<=30;i++){const u=i/30,v=1-u;P.push([v*v*q[0][0]+2*u*v*q[1][0]+u*u*q[2][0],v*v*q[0][1]+2*u*v*q[1][1]+u*u*q[2][1]])}
   ink(c,d.col,8);const k=lin(a,0,.28);strokeProg(c,P,k);if(k>=1){const e=P[30],f=P[26],an=Math.atan2(e[1]-f[1],e[0]-f[0]),hk=eo(lin(a,.28,.4))*30;line(c,[[e[0]-Math.cos(an-.5)*hk,e[1]-Math.sin(an-.5)*hk],e,[e[0]-Math.cos(an+.5)*hk,e[1]-Math.sin(an+.5)*hk]],d.col,8)}}
  else if(d.k==='star'){const[x,y]=mp(d.x,d.y),P=[];for(let i=0;i<=10;i++){const an=-PI/2+i*PI/5,r2=(i%2?.45:1)*d.r*b.ks;P.push([x+Math.cos(an)*r2,y+Math.sin(an)*r2])}ink(c,d.col,7);strokeProg(c,P,eo(lin(a,0,.32)))}
  else if(d.k==='spark'){const[x,y]=mp(d.x,d.y),k=back(lin(a,0,.25)),tw=.85+.15*Math.sin(t*9+j);c.shadowColor='rgba(255,220,150,.9)';c.shadowBlur=14;star4(c,x,y,d.r*b.ks*k*tw,'#fffbe8')}
  else if(d.k==='smile'){const[x,y]=mp(d.x,d.y),r=d.r*b.ks;ink(c,d.col,5);const k=lin(a,0,.3);if(k>0){line(c,[[x-r*.55,y-r*.5],[x-r*.55,y-r*.2]],d.col,5);if(k>.3)line(c,[[x+r*.55,y-r*.5],[x+r*.55,y-r*.2]],d.col,5);if(k>.5){c.beginPath();c.arc(x,y,r,.15*PI,.15*PI+.7*PI*lin(k,.5,1));c.stroke()}}}
  else if(d.k==='strike'){const y=BD+b.IH+BB*.5+d.y+64*.42;ink(c,REDM,9);strokeProg(c,[[d.x0,y+6],[d.x1,y-4]],eo(lin(a,0,.18)))}
  else if(d.k==='scrib'){const[x,y]=mp(d.x,d.y),P=[];for(let i=0;i<=9;i++)P.push([x-d.w*.5*b.ks+i/9*d.w*b.ks,y+(i%2?-1:1)*d.h*.42*b.ks]);ink(c,INK,11);strokeProg(c,P,lin(a,0,.16))}
  else if(d.k==='wind'){ink(c,d.col,6);for(let n=0;n<d.n;n++){const[x,y]=mp(d.x,d.y+n*48),P=[];for(let i=0;i<=24;i++){const u=i/24;P.push([x+u*d.w*b.ks*(1-n*.1),y+Math.sin(u*TAU*1.2+n)*9])}strokeProg(c,P,eo(lin(a,n*.08,n*.08+.3)))}}
  else if(d.k==='sun'||d.k==='burst'||d.k==='dots'){c.shadowColor='rgba(0,0,0,.3)';c.shadowBlur=8;c.shadowOffsetY=4;
   if(d.k==='dots'){d.pts.forEach(([x0,y0,r0,col],n)=>{const k=back(lin(a,n*.06,n*.06+.22));if(k<=0)return;const[x,y]=mp(x0,y0);circ(c,x,y,(r0+5)*b.ks*k,'#fff');circ(c,x,y,r0*b.ks*k,col)})}
   else{const k=back(lin(a,0,.26));if(k>0){const[x,y]=d.k==='burst'?[b.OW+d.x,d.y]:mp(d.x,d.y),r=d.r*(d.k==='burst'?1:b.ks)*k;c.translate(x,y);c.rotate(-.18+(1-k)*.4);
    if(d.k==='burst'){c.beginPath();for(let i=0;i<32;i++){const an=i/32*TAU,r2=i%2?r*.78:r;c.lineTo(Math.cos(an)*r2,Math.sin(an)*r2)}c.closePath();c.fillStyle='#fff';c.fill();c.shadowColor='transparent';c.scale(.9,.9);c.fillStyle=GOLD;c.fill();
     c.font=`${r*.62}px Anton`;c.textAlign='center';c.textBaseline='middle';c.fillStyle=INK;c.fillText(d.s,0,r*.04)}
    else{c.fillStyle='#fff';c.beginPath();for(let i=0;i<24;i++){const an=i/24*TAU,r2=i%2?r*.78:r*1.02;c.lineTo(Math.cos(an)*r2,Math.sin(an)*r2)}c.closePath();c.fill();c.shadowColor='transparent';
     c.fillStyle='#ffc93c';c.beginPath();for(let i=0;i<24;i++){const an=i/24*TAU,r2=i%2?r*.68:r*.92;c.lineTo(Math.cos(an)*r2,Math.sin(an)*r2)}c.closePath();c.fill();circ(c,0,0,r*.6,'#ffdf5a');
     circ(c,-r*.2,-r*.12,r*.07,INK);circ(c,r*.2,-r*.12,r*.07,INK);c.strokeStyle=INK;c.lineWidth=r*.07;c.lineCap='round';c.beginPath();c.arc(0,r*.02,r*.3,.18*PI,.82*PI);c.stroke()}}}}
  c.restore()}}

// ================= håndklædet (set oppefra) =================
function mkTowel(){const w=W+120,h=H+120,c=mk(Math.round(w*SC),Math.round(h*SC)),x=c.getContext('2d');x.scale(SC,SC);
 x.fillStyle='#e0c497';x.fillRect(0,0,w,h);const r=R(5);for(let i=0;i<9000;i++){x.fillStyle=i%3?'rgba(120,90,50,.22)':'rgba(255,250,235,.4)';const s=.8+r()*2.2;x.fillRect(1000+r()*200,r()*h,s,s)}
 const ex0=1072,ex1=1052;x.save();x.beginPath();x.moveTo(-20,-20);x.lineTo(ex0,-20);x.lineTo(ex1,h+20);x.lineTo(-20,h+20);x.closePath();
 x.shadowColor='rgba(60,40,20,.35)';x.shadowBlur=14;x.shadowOffsetX=5;x.fillStyle='#f4e7cf';x.fill();x.shadowColor='transparent';x.clip();
 x.save();x.translate(w/2,h/2);x.rotate(-.42);const BANDS=[[150,'#f4e7cf'],[14,'#fffaf0'],[98,'#ef7b63'],[14,'#fffaf0'],[132,'#2aa39a'],[12,'#f4e7cf'],[74,'#e9b13c'],[12,'#fffaf0']];
 let pos=-1800;while(pos<1800){for(const[bw,col]of BANDS){x.fillStyle=col;x.fillRect(pos,-1600,bw+1,3200);pos+=bw}}x.restore();
 // frotté-struktur: små løkker + korn
 const ts=96,tc=mk(ts,ts),tx=tc.getContext('2d'),td=tx.createImageData(ts,ts),r3=R(9);for(let yy=0;yy<ts;yy++)for(let xx=0;xx<ts;xx++){const i=(yy*ts+xx)*4,v=128+Math.sin(xx*1.9)*Math.sin(yy*1.9)*26+(r3()-.5)*70;td.data[i]=td.data[i+1]=td.data[i+2]=v;td.data[i+3]=255}tx.putImageData(td,0,0);
 x.save();x.globalCompositeOperation='overlay';x.globalAlpha=.5;x.fillStyle=x.createPattern(tc,'repeat');x.fillRect(0,0,w,h);x.restore();
 // folder i stoffet
 const nz=FIN.noise(w,h,180,21);x.save();x.globalCompositeOperation='multiply';x.globalAlpha=.32;x.drawImage(nz,0,0);x.globalCompositeOperation='screen';x.globalAlpha=.12;x.drawImage(FIN.noise(w,h,90,23),0,0);x.restore();
 for(const[a0,a1,k]of[[200,520,.16],[900,1300,.12],[1500,1800,.14]]){x.save();x.globalCompositeOperation='multiply';const g=x.createLinearGradient(0,a0,w*.3,a1);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.5,`rgba(120,100,90,${k})`);g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h);x.restore()}
 x.restore();
 // søm og frynser i kanten
 x.save();x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=3;x.setLineDash([10,7]);x.beginPath();x.moveTo(ex0-16,-20);x.lineTo(ex1-16,h+20);x.stroke();x.setLineDash([]);
 x.strokeStyle='rgba(244,231,207,.95)';x.lineWidth=3;x.lineCap='round';for(let yy=-10;yy<h+10;yy+=9){const ex=lerp(ex0,ex1,yy/h),L=16+r()*10;x.beginPath();x.moveTo(ex-2,yy);x.quadraticCurveTo(ex+L*.5,yy+(r()-.5)*8,ex+L,yy+(r()-.5)*10);x.stroke()}x.restore();
 return c}

// ================= lys gennem døgnet =================
const AMB=[[0,[255,244,226]],[7,[255,236,210]],[8.5,[255,196,150]],[13.5,[240,150,140]],[16.5,[120,110,170]],[17.6,[70,78,130]],[36.5,[70,78,130]],[39,[150,130,180]],[41,[235,170,180]],[45,[255,225,200]],[52,[255,240,220]],[55,[255,244,226]],[99,[255,244,226]]];
function amb(t){let i=0;while(i<AMB.length-2&&t>=AMB[i+1][0])i++;const[a,A]=AMB[i],[b,B]=AMB[i+1],k=eio(lin(t,a,b));return A.map((v,n)=>lerp(v,B[n],k))}
const fireK=t=>cl(lin(t,17.25,18.0))*(1-cl(lin(t,36.9,37.8)));

// ================= engangskameraet =================
function shots(t){let n=0;for(const p of PR)if(t>=p.t)n++;return n}
function camPose(t){const A={x:540,y:1150,s:1.6,r:0},C={x:178,y:1826,s:.54,r:-.12},O={x:-320,y:1826,s:.54,r:-.12};
 if(t<PR[0].t)return A;if(t<53.0){const k=eo(lin(t,PR[0].t,PR[0].t+.5));return{x:lerp(A.x,C.x,k),y:lerp(A.y,C.y,k),s:lerp(A.s,C.s,k),r:lerp(A.r,C.r,k)}}
 if(t<OUTX){const k=eio(lin(t,53.0,53.4));return{x:lerp(C.x,O.x,k),y:C.y,s:C.s,r:C.r}}
 const k=eo(lin(t,OUTX,HOME1));return{x:lerp(O.x,A.x,k),y:lerp(O.y,A.y,k),s:lerp(O.s,A.s,k),r:lerp(O.r,A.r,k)}}
function camera(X,t){const P=camPose(t);if(P.x<-260)return;const n=shots(t);let last=-9;for(const p of PR)if(t>=p.t)last=p.t;const fd=t-last;
 const rec=fd>=0&&fd<.3?Math.exp(-fd*14)*10:0,bo=FIN.bounce(t-PH,BEAT,.018*(t>.6&&t<OUTX?1:0));
 X.save();X.translate(P.x,P.y+rec);X.rotate(P.r);X.scale(P.s*bo.sx,P.s*bo.sy);
 // skygge
 X.save();X.filter='blur(14px)';X.fillStyle='rgba(30,16,10,.45)';rr(X,-206,-126,440,276,30);X.fill();X.restore();
 // top-flade (lidt perspektiv), knap, tæller, hjul
 RR(X,-218,-156,436,40,16,'#2b2b31');RR(X,-212,-152,424,10,5,'rgba(255,255,255,.1)');
 RR(X,-178,-172,60,26,10,'#3a3a42');RR(X,-172,-170,48,10,5,'rgba(255,255,255,.18)');
 const cnt=t>=OUTX?Math.round(lerp(0,24,eio(lin(t,OUTX+.08,HOME1)))):24-n;
 RR(X,40,-150,64,30,6,'#0d0d10');T(X,String(cnt).padStart(2,'0'),72,-127,23,800,'#f2efe6','center');
 const wh=(n*.8+(fd>=0&&fd<.35?eo(fd/.35)*.8:.8)-.8)+(t>=OUTX?lin(t,OUTX,HOME1)*6:0);
 X.save();X.beginPath();rr(X,130,-182,76,46,10);X.clip();RR(X,130,-182,76,46,10,'#222227');X.strokeStyle='rgba(255,255,255,.22)';X.lineWidth=4;for(let i=-2;i<10;i++){const xx=130+((i*11+wh*22)%88+88)%88-6;X.beginPath();X.moveTo(xx,-182);X.lineTo(xx,-136);X.stroke()}X.restore();
 // krop
 RR(X,-220,-130,440,262,26,'#1c1c21');
 // papomslag
 X.save();rr(X,-212,-120,424,242,18);X.clip();X.fillStyle='#ffd23f';X.fillRect(-212,-120,424,242);X.fillStyle='#1fb0a4';X.fillRect(-212,40,424,82);
 X.fillStyle='#ff6b4a';X.fillRect(-212,30,424,14);X.fillStyle='#fffaf0';X.fillRect(-212,44,424,5);
 X.fillStyle='rgba(255,255,255,.22)';for(let i=0;i<6;i++){X.save();X.translate(-150+i*70,-40);X.rotate(.5);X.fillRect(-6,-140,12,280);X.restore()}
 T(X,'NIK & JAY',-198,14,64,400,INK,'left','Anton');
 T(X,'TOPGUNN × BENJAMIN HAV',-198,80,21,800,'#fffaf0','left');T(X,'ÉN DAG · 24 BILLEDER · ISO 400',-198,106,14,600,'rgba(255,250,240,.85)','left');
 X.restore();
 // blitz-vindue
 const fl=fd>=0&&fd<.3?Math.exp(-fd*12):0;RR(X,-198,-112,128,46,8,'#c9ccd2');X.save();X.beginPath();rr(X,-192,-106,116,34,6);X.clip();
 X.fillStyle=fl>0?`rgba(255,255,250,${.6+.4*fl})`:'#e9edf0';X.fillRect(-192,-106,116,34);X.strokeStyle='rgba(120,130,140,.5)';X.lineWidth=2;for(let i=0;i<12;i++){X.beginPath();X.moveTo(-192+i*10,-106);X.lineTo(-192+i*10,-72);X.stroke()}X.restore();
 circ(X,-56,-80,6,n<24&&fd<1.2?'#7dff8a':'#3a4a3c');
 // søger + linse
 RR(X,-40,-114,42,30,6,'#0f1013');RR(X,-36,-110,34,22,4,'#26303a');
 const LX=142,LYc=-22;circ(X,LX,LYc,76,'#111114');circ(X,LX,LYc,63,'#26262c');const lg=X.createRadialGradient(LX-16,LYc-16,4,LX,LYc,48);lg.addColorStop(0,'#5a6c88');lg.addColorStop(.5,'#1a2234');lg.addColorStop(1,'#07080c');circ(X,LX,LYc,48,lg);
 circ(X,LX-13,LYc-14,9,'rgba(255,255,255,.55)');circ(X,LX+14,LYc+14,4,'rgba(255,255,255,.3)');X.strokeStyle='rgba(255,255,255,.1)';X.lineWidth=3;X.beginPath();X.arc(LX,LYc,56,-.9,.6);X.stroke();
 // blitz-glød
 if(fl>0){X.globalCompositeOperation='lighter';const bg=X.createRadialGradient(-134,-89,0,-134,-89,300);bg.addColorStop(0,`rgba(255,252,240,${.9*fl})`);bg.addColorStop(1,'rgba(255,252,240,0)');X.fillStyle=bg;X.fillRect(-460,-400,660,620)}
 X.restore()}

// ================= bunken =================
function topIdx(t){let k=-1;for(let j=0;j<PR.length;j++)if(t>=PR[j].t)k=j;return k}
function pile(X,t){const k=topIdx(t);if(k<0)return;const om=eio(lin(t,53.1,53.55)),ps=lerp(1,.7,om),py=lerp(0,-232,om);
 X.save();X.translate(PCX,PCY+py);X.scale(ps,ps);
 for(let j=Math.max(0,k-3);j<=k;j++){const b=BK[j],d=t-PR[j].t,e=eo(lin(d,0,.32)),s=lerp(1.13,1,e),ro=b.rot+lerp(b.sg*.11,0,e);
  const wd=OUTX+(j-(k-3))*.06,wk=ei(lin(t,wd,wd+.42));const wx=wk*1500,wy=-wk*260,wr=wk*.7;
  X.save();X.translate(b.ox+wx,b.oy+wy+lerp(-36,0,e));X.rotate(ro+wr);X.scale(s,s);
  X.globalAlpha=cl(d/.04);const sh=mkShadow(b.OW,b.OH);X.globalAlpha*=.42;X.drawImage(sh,-b.OW/2-80+14,-b.OH/2-80+20);X.globalAlpha=cl(d/.04);
  X.drawImage(b.cv,-b.OW/2,-b.OH/2);X.translate(-b.OW/2,-b.OH/2);
  // fremkaldt: overeksponeret lige efter blitzen
  const ov=.7*(1-eo(lin(d,0,.5)));if(ov>0){X.fillStyle=`rgba(255,253,246,${ov})`;X.fillRect(BD,BD,b.IW,b.IH)}
  seg7(X,j===23&&t>=WT(21,10)?"'26 6 24":"'26 6 23",BD+b.IW-26,BD+b.IH-24,30);
  drawDoodles(X,j,t,b);X.restore()}
 X.restore()}

// ================= tekst øverst: Anton-nøgleord + Playfair kursiv =================
const KS=[{0:'p',4:'w'},{3:'g',7:'w',8:'w',9:'w'},{0:'o',1:'w',2:'w',3:'w'},{1:'o'},{3:'w',4:'w',5:'w'},{6:'g',7:'w'},{9:'s',10:'s',11:'s'},{0:'w',1:'o',4:'s'},{9:'o',10:'o',11:'o'},
 {2:'g',3:'w',4:'w'},{2:'p',7:'w',8:'w'},{0:'p',4:'w',8:'s'},{0:'w',1:'g'},{4:'p',6:'w'},{2:'g',5:'w'},{0:'w',2:'p',3:'p',6:'o'},{0:'s',3:'w'},{6:'w',11:'o'},{1:'s',4:'w'},{2:'o',7:'w'},{2:'w',4:'g',8:'p'},{2:'p',4:'w',10:'o'}];
const COL={o:ORNG,p:PINK,g:GOLD,s:SEA,w:'#ffffff'};
let BLOCKS=[];const TY0=78,TY1=548,MAXW=960;
const fnt=o=>o.st?`${o.size}px Anton`:`italic 700 ${o.size}px PF`;
function layout(){BLOCKS=LY.map((L,li)=>{const ks=KS[li]||{};const items=L.w.map(([txt,t],wi)=>{const st=ks[wi];return{txt:st?txt.toUpperCase():txt,t,st,size:st?150:76,col:st?COL[st]:CREAM}});
  const wOf=o=>{M.font=fnt(o);return M.measureText(o.txt).width},gp=(a,b)=>Math.max(a.st?a.size*.2:a.size*.26,b.st?b.size*.2:b.size*.26);
  const rows=[];let cur=[],cw=0;
  for(const o of items){o.w=wOf(o);if(o.w>MAXW){o.size=Math.floor(o.size*MAXW/o.w);o.w=wOf(o)}const gap=cur.length?gp(cur[cur.length-1],o):0;
   const big=!!o.st,rowBig=cur.some(x=>x.st);if(cur.length&&(cw+gap+o.w>MAXW||(big&&!rowBig&&cur.length>2)||(rowBig&&!big&&cur[cur.length-1].st&&cw>MAXW*.55))){rows.push(cur);cur=[];cw=0}
   cw+=(cur.length?gp(cur[cur.length-1],o):0)+o.w;cur.push(o)}if(cur.length)rows.push(cur);
  const rw=r=>r.reduce((a,o,i)=>a+o.w+(i?gp(r[i-1],o):0),0),rh=r=>Math.max(...r.map(o=>o.st?o.size*.9:o.size*1.02));
  const R2=rows.map(r=>({items:r,wd:rw(r),h:rh(r)}));let tot=R2.reduce((a,r,i)=>a+r.h+(i?14:0),0);
  if(tot>TY1-TY0){const k=(TY1-TY0)/tot;R2.forEach(r=>{r.items.forEach(o=>{o.size=Math.floor(o.size*k);o.w=wOf(o)});r.wd=rw(r.items);r.h=rh(r.items)});tot=R2.reduce((a,r,i)=>a+r.h+(i?14:0),0)}
  let y=(TY0+TY1)/2-tot/2;R2.forEach(r=>{y+=r.h;let x=540-r.wd/2;r.items.forEach((o,i)=>{if(i)x+=gp(r.items[i-1],o);o.x=x;o.y=y;x+=o.w});y+=14});
  return{t0:L.w[0][1]-.06,rows:R2}});
 BLOCKS.forEach((b,i)=>{const nx=BLOCKS[i+1];b.t1=nx?nx.t0-.02:55.15})}
function drawText(t){for(const b of BLOCKS){if(t<b.t0||t>=b.t1+.08)continue;const ga=t>=b.t1?1-lin(t,b.t1,b.t1+.08):1;
 for(const r of b.rows)for(const o of r.items){if(t<o.t-.03)continue;const age=t-(o.t-.03),pk=o.st?.26:.14,s=age<.13?1+pk*(1-age/.13):1,cx=o.x+o.w/2,cy=o.y-o.size*.36;
  M.save();M.globalAlpha=ga*cl(age/.05+.25);M.translate(cx,cy);M.scale(s,s);if(o.st)M.rotate((1-cl(age/.13))*-.04);M.translate(-cx,-cy);M.font=fnt(o);M.textAlign='left';M.textBaseline='alphabetic';M.lineJoin='round';
  M.shadowColor='rgba(20,8,24,.6)';M.shadowBlur=o.st?20:12;M.shadowOffsetY=o.st?6:3;M.strokeStyle='rgba(28,14,30,.85)';M.lineWidth=o.st?Math.max(5,o.size*.075):5;M.strokeText(o.txt,o.x,o.y);M.shadowColor='transparent';
  M.fillStyle=o.col;M.fillText(o.txt,o.x,o.y);M.restore()}}}

// ================= outro: papirlapper på håndklædet =================
function outro(X,t){if(t<OUT0||t>OUTX+.3)return;const gone=eio(lin(t,OUTX,OUTX+.25));
 const L=[['LIKE','hvis den ramte',PINK],['FØLG','for mere',SEA],['SKRIV','hvad du synes',ORNG]];
 L.forEach(([w,s,col],i)=>{const t0=OUT0+i*.25,k=back(lin(t,t0,t0+.26));if(k<=0)return;const y=1430+i*130+gone*500,ro=[-.025,.018,-.012][i]+(1-cl(k))*.12;
  X.save();X.globalAlpha=cl((t-t0)/.06)*(1-gone);X.translate(540,y);X.rotate(ro);X.scale(k,k);
  X.save();X.shadowColor='rgba(30,16,10,.45)';X.shadowBlur=18;X.shadowOffsetY=8;RR(X,-372,-56,744,112,10,'#fbf8f1');X.restore();
  X.fillStyle='rgba(255,236,170,.75)';X.save();X.translate(-330,-56);X.rotate(-.3);X.fillRect(-40,-14,80,28);X.restore();X.save();X.translate(330,56);X.rotate(-.3);X.fillRect(-40,-14,80,28);X.restore();
  RR(X,-344,-40,80,80,14,col);X.save();X.translate(-304,0);
  if(i===0)heart(X,0,4,46,'#fff');else if(i===1){X.strokeStyle='#fff';X.lineWidth=6;X.beginPath();X.arc(0,0,23,0,TAU);X.stroke();line(X,[[-11,0],[11,0]],'#fff',6);line(X,[[0,-11],[0,11]],'#fff',6)}
  else{X.fillStyle='#fff';rr(X,-25,-19,50,32,10);X.fill();X.beginPath();X.moveTo(-10,11);X.lineTo(-17,24);X.lineTo(5,11);X.fill()}X.restore();
  const aw=T(X,w,-236,26,74,400,col==='#ffffff'?INK:col,'left','Anton');X.font=`italic 700 40px PF`;X.fillStyle=INK;X.fillText(s,-236+aw+22,20);X.restore()});
 const t3=OUT0+.75,k=back(lin(t,t3,t3+.26));if(k>0){X.save();X.globalAlpha=cl((t-t3)/.06)*(1-gone);X.translate(540,1812+gone*400);X.rotate(.012);X.scale(k,k);
  X.save();X.shadowColor='rgba(30,16,10,.45)';X.shadowBlur=14;X.shadowOffsetY=6;RR(X,-300,-40,600,80,40,INK);X.restore();X.font=`italic 700 40px PF`;X.textAlign='center';X.textBaseline='middle';X.fillStyle=CREAM;X.fillText('og ønsk det næste nummer',0,2);X.restore()}}

// ================= kamera-rystelser og beat =================
const SH=[];PR.forEach(p=>SH.push([p.t+.05,9]));LY.forEach((L,li)=>{const ks=KS[li]||{};for(const wi in ks){const tt=WT(li,+wi);if(!PR.some(p=>Math.abs(p.t-tt)<.15))SH.push([tt,5])}});
SH.push([ENORMT,12]);const KEYT=SH.map(s=>s[0]-PH);

// ================= render =================
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);
 const amp=cl(t/.5)*(1-cl((t-OUTX)/.4)),b=FIN.bob(t-PH,BEAT*2,KEYT,.8*amp),sh0=FIN.shake(t,SH),gate=1-cl((t-OUTX)/.3);
 const dx=b.dx+sh0.dx*gate,dy=b.dy+sh0.dy*gate,rot=b.rot+sh0.rot*gate;
 const k=topIdx(t),nt=k>=0?(PR[k+1]?PR[k+1].t:OUTX):PR[0].t,push=k>=0?.024*eo(lin(t,PR[k].t,nt))*(1-eio(lin(t,OUTX,HOME1))):0;
 let zs=1+push,zx=540,zy=PCY;
 if(k===22){const zk=eo(lin(t,ENORMT-.02,ENORMT+.26)),bb=BK[22],a=bb.rot,lx=0,ly=BD+700*bb.ks-bb.OH/2;zx=PCX+bb.ox+lx*Math.cos(a)-ly*Math.sin(a);zy=PCY+bb.oy+lx*Math.sin(a)+ly*Math.cos(a);zs*=1+.5*zk}
 const cam=ctx=>{ctx.setTransform(SC,0,0,SC,0,0);ctx.translate(540+dx,960+dy);ctx.rotate(rot);ctx.translate(-540,-960);ctx.translate(zx,zy);ctx.scale(zs,zs);ctx.translate(-zx,-zy)};
 M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#000';M.fillRect(0,0,W*SC,H*SC);
 cam(M);M.drawImage(TOWEL,-60,-60,W+120,H+120);
 const A=amb(t);M.setTransform(1,0,0,1,0,0);M.globalCompositeOperation='multiply';M.fillStyle=`rgb(${A.map(Math.round).join(',')})`;M.fillRect(0,0,W*SC,H*SC);M.globalCompositeOperation='source-over';
 cam(M);pile(M,t);camera(M,t);
 M.setTransform(1,0,0,1,0,0);M.globalCompositeOperation='multiply';M.fillStyle=`rgb(${A.map(v=>Math.round(lerp(255,v,.35))).join(',')})`;M.fillRect(0,0,W*SC,H*SC);
 const fk=fireK(t);if(fk>0){const tt=Math.floor(t*15)/15,fl=.78+.14*Math.sin(tt*17.3)+.08*Math.sin(tt*41.1+1.3);M.globalCompositeOperation='screen';M.setTransform(SC,0,0,SC,0,0);
  const g=M.createRadialGradient(1040,1960,60,1040,1960,1500);g.addColorStop(0,`rgba(255,130,50,${.55*fk*fl})`);g.addColorStop(.5,`rgba(255,90,40,${.2*fk*fl})`);g.addColorStop(1,'rgba(255,80,30,0)');M.fillStyle=g;M.fillRect(0,0,W,H)}
 M.globalCompositeOperation='source-over';M.setTransform(SC,0,0,SC,0,0);
 const sg=M.createLinearGradient(0,0,0,660);sg.addColorStop(0,'rgba(22,12,30,.62)');sg.addColorStop(.6,'rgba(22,12,30,.3)');sg.addColorStop(1,'rgba(22,12,30,0)');M.fillStyle=sg;M.fillRect(0,0,W,660);
 // blitz over hele billedet
 if(k>=0){const d=t-PR[k].t;if(d<.3){const night=t>16&&t<40;M.fillStyle=`rgba(255,251,242,${(night?.62:.42)*Math.exp(-d*15)})`;M.fillRect(0,0,W,H)}}
 outro(M,t);
 M.setTransform(SC,0,0,SC,(b.dx*.35+sh0.dx*.3*gate)*SC,(b.dy*.35+sh0.dy*.3*gate)*SC);drawText(t);
 M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.045,.16,SC);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

// ================= forberedelse =================
const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{weight:'400'}],['Inter','fonts/inter-latin-600-normal.woff2',{weight:'600'}],['Inter','fonts/inter-latin-800-normal.woff2',{weight:'800'}],
 ['PF','fonts/playfair-display-latin-700-italic.woff2',{weight:'700',style:'italic'}],['PF','fonts/playfair-display-latin-400-italic.woff2',{weight:'400',style:'italic'}]];
const fontsP=Promise.all(FONTS.map(([fam,src,d])=>{const f=new FontFace(fam,`url(${BASE}${src})`,d);document.fonts.add(f);return f.load().catch(()=>null)}));
const imgP=new Promise(res=>{const im=new Image();im.onload=()=>{IMG=im;res()};im.onerror=()=>res();im.src=BASE+'assets/nikjay-foto.jpg'});
const ready=Promise.all([fontsP,imgP]).then(()=>{VIG=FIN.vig(W*SC,H*SC);TOWEL=mkTowel();BK=PR.map((p,i)=>bake(p,i));layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.NikJayScene=NikJayScene})();
