// DRAMA-SCENE — ZK feat. Sivas "Drama" (55 s, 111 BPM). Én scene-fil til drama.html (render.mjs) og Remotion (remotion/src/Drama.tsx).
// Kræver fin.js (FIN) og drama-tekst.js (window.DRAMA_LY, ordtider i video-tid). Brug:
//   const sc=DramaScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Stil: 404-nat gradient (N11/N14) i coverets farver: blågrøn skumring, lyserøde/orange skyer, sorte almene blokke, varme vinduer,
// røde/blå politilys som bokeh, bladguld-tekst som coverets "ZK" og "D R A M A". Glat (1'ere), tung grain, rim-light på figurerne.
// Gården er en rigtig 3D-verden (U-formede blokke, trappetårne, vinduer, altaner, lygter, træer, legeplads), og alle scener sker i den,
// så overgangene er kamerabevægelser: kran, swoop, whip-pan, tilt, luftfoto, tracking. Våben og stoffer tegnes ALDRIG.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,sst=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)};
const bk=(x,s=1.7)=>1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2);
function hash2(x,y){let h=(Math.imul(x|0,374761393)+Math.imul(y|0,668265263))|0;h=Math.imul(h^(h>>>13),1274126177);return ((h^(h>>>16))>>>0)/4294967296}
function vn(x,y){const xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi,u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf),a=hash2(xi,yi),b=hash2(xi+1,yi),c=hash2(xi,yi+1),d=hash2(xi+1,yi+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
function fbm(x,y,o){let s=0,a=.5,f=1,n=0;for(let i=0;i<o;i++){s+=a*vn(x*f+i*17.3,y*f-i*9.1);n+=a;f*=2.03;a*=.5}return s/n}
const mixc=(a,b,k)=>[a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k],mulc=(a,k)=>[a[0]*k,a[1]*k,a[2]*k];
const rgba=(c,a=1)=>`rgba(${c[0]|0},${c[1]|0},${c[2]|0},${a})`;
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],crs=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const nrm=a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l]},L3=(a,b,k)=>[lerp(a[0],b[0],k),lerp(a[1],b[1],k),lerp(a[2],b[2],k)];

function DramaScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'',CFG=Object.assign({cover:'assets/cover.jpg',guld:'assets/cover_guld.png'},opt.cfg||{});
const W=1080,H=1920,BPM=111,BEAT=60/BPM,B0=.58926-11.05,GRID=BEAT/2,TOTAL=55;
const LY=window.DRAMA_LY||[];
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');let X=M;
const R=FIN.R,mk=FIN.mk;
const bph=t=>(((t-B0)%BEAT)+BEAT)%BEAT;
const WT=(li,wi)=>LY[li]?LY[li].w[wi][1]:0; // ordets starttid
const HV=[50.82,51.25,51.75,52.24,52.78];

// ================= paletter (0 dag, 1 skumring = coveret, 2 nat, 3 daggry) =================
const PAL=[
 {top:[66,120,172],mid:[126,168,204],hor:[202,218,228],cl:[252,250,248],cs:[170,186,204],ca:.8,fac:[96,100,108],ft:[136,140,148],roof:[88,92,100],gr:[58,62,62],lawn:[58,84,54],path:[112,110,104],woff:[70,92,112],rim:[255,250,240],fog:[184,202,216],lamp:0,wp:.03,star:0,glow:[255,240,210],ga:.15},
 {top:[9,26,42],mid:[26,66,90],hor:[70,118,140],cl:[246,164,128],cs:[58,72,104],ca:.95,fac:[13,19,27],ft:[30,46,60],roof:[20,28,38],gr:[9,13,19],lawn:[11,20,21],path:[25,33,41],woff:[22,38,52],rim:[246,160,130],fog:[44,84,104],lamp:.9,wp:.3,star:.12,glow:[255,150,110],ga:.5},
 {top:[4,7,18],mid:[10,18,40],hor:[24,38,68],cl:[60,70,108],cs:[12,16,32],ca:.65,fac:[7,10,18],ft:[16,22,38],roof:[10,14,24],gr:[5,7,13],lawn:[6,10,14],path:[14,18,26],woff:[12,18,32],rim:[150,172,235],fog:[18,30,56],lamp:1,wp:.42,star:1,glow:[120,140,220],ga:.25},
 {top:[22,38,72],mid:[118,94,124],hor:[250,180,114],cl:[255,198,144],cs:[104,86,118],ca:.9,fac:[26,28,40],ft:[72,60,68],roof:[40,38,50],gr:[18,18,24],lawn:[22,26,28],path:[40,40,48],woff:[44,48,66],rim:[255,194,126],fog:[176,134,120],lamp:.5,wp:.18,star:.15,glow:[255,190,120],ga:.7}];
function palAt(tod){const m=((tod%4)+4)%4,i=Math.floor(m),k=m-i,A=PAL[i],B=PAL[(i+1)%4],o={};for(const key in A)o[key]=Array.isArray(A[key])?mixc(A[key],B[key],k):lerp(A[key],B[key],k);return o}
function todAt(t){
 if(t<14.6)return 1+.16*lin(t,2,14.6);
 if(t<22.8)return 1.22+.22*lin(t,14.6,22.6);
 if(t<32.4)return 1.62+.3*lin(t,23,32);
 if(t<45)return 2;
 if(t<48.86)return 2+eio(lin(t,45.3,48.5));
 if(t<HV[0]-.06)return 1;
 if(t<53.28){let d=0;for(let i=0;i<5;i++)if(t>=HV[i]-.06)d=i;const t0=HV[d]-.06,t1=(d<4?HV[d+1]:53.34)-.06;return 1+4*d+4*eio(lin(t,t0,t1))}
 return 1}
let PL=PAL[1],TOD=1,DAY=0;

// ================= kamera =================
// [tid, position, sigtepunkt, fov°, ease] – to nøgler med < .07 s imellem = klip. ease for segmentet der SLUTTER i nøglen: 'l' lineær, 'o' ud, default ind-ud
const KF=[
 [0,[-2,1.7,-86],[-12,17,0],50],
 [1.55,[-2,1.75,-84.5],[-12,17,0],50],
 [3.3,[-2,13,-63],[-6,9,0],52],
 [5.0,[0,25,-41],[0,5,8],56],
 [6.45,[-3,1.3,-14.2],[-3,9.4,30],60],
 [9.4,[-3,1.28,-13.2],[-3,9.8,30],58,'o'],
 [13.75,[-3,1.26,-12.6],[-3,10.2,30],57,'l'],
 [14.62,[-3,1.6,-13],[-3,90,8],72,'i'],
 [14.66,[0,21.5,31.5],[0,90,0],72],
 [15.5,[0,21.6,31.4],[0,6.5,-20],54,'o'],
 [18.45,[0,21.4,31],[0,7,-20],52,'l'],
 [22.45,[0,21.1,30.4],[0,7.8,-20],48,'l'],
 [23.75,[-18.3,1.3,-2.5],[-28,3.3,-1.5],60],
 [25.8,[-18.6,1.35,-2.1],[-28,3.5,-1.1],59,'l'],
 [27.5,[-17.4,3,-1],[-28,6.6,2.8],54],
 [27.6,[-17.45,3.05,-.9],[-26.5,6.8,4.8],54,'i'],
 [27.64,[0,1.55,1.2],[-7,2.6,-40],62],
 [27.85,[0,1.5,.5],[0,2.4,-40],60,'o'],
 [29.95,[0,1.45,-1.5],[0,2.3,-40],58,'l'],
 [30.1,[0,1.45,-1.6],[7,2.3,-40],58,'i'],
 [30.14,[21.5,10.7,-1.5],[28,9.6,1],52],
 [30.38,[22.2,10.6,-1.1],[28,9.9,.5],50,'o'],
 [32.0,[22.9,10.55,-.6],[28,9.95,.5],48,'l'],
 [32.3,[23.0,10.55,-.5],[28,9.95,.5],48,'l'],
 [32.36,[-20,1.3,1.6],[-20,1.7,8],52],
 [35.65,[6,1.3,1.6],[6,1.9,8],52,'l'],
 [36.6,[5,56,-13],[2,0,3],62],
 [39.95,[1,63,-11],[1,0,3],58,'l'],
 [41.05,[21,24.6,-4],[33,21.2,1],52],
 [43.55,[21,24.6,18],[33,21,23],52,'l'],
 [44.5,[21,23.4,26.5],[33,19.2,31],52,'o'],
 [45.05,[24.5,20.7,33.5],[8,15,-12],56],
 [48.82,[24.5,20.9,33.4],[6,18.5,-12],55,'l'],
 [48.86,[-2,1.7,-84],[-12,17,0],50],
 [50.75,[-2,1.7,-80.5],[-12,17,0],49,'l'],
 [53.3,[-2,1.7,-77.5],[-12,17,0],48,'l'],
 [55.1,[-2,1.7,-76],[-12,17,0],48,'l']];
function camAt(t){let i=0;while(i<KF.length-2&&t>=KF[i+1][0])i++;const A=KF[i],B=KF[i+1];if(B[0]-A[0]<.07&&t<B[0])return{p:A[1],t:A[2],fov:A[3]};
 const u=lin(t,A[0],B[0]),e=B[4]==='l'?u:B[4]==='o'?eo(u):B[4]==='i'?ei(u):eio(u);
 return{p:L3(A[1],B[1],e),t:L3(A[2],B[2],e),fov:lerp(A[3],B[3],e)}}
let CP=[0,0,0],CR=[1,0,0],CU=[0,1,0],CF=[0,0,1],FOC=1600;const NEAR=.25;
function setCam(c,t){const hx=.06*Math.sin(t*1.3)+.04*Math.sin(t*2.7+1),hy=.05*Math.sin(t*1.7+2)+.03*Math.sin(t*3.3);
 CP=[c.p[0]+hx*.5,c.p[1]+hy*.5,c.p[2]];const tg=[c.t[0]+hx*2,c.t[1]+hy*2,c.t[2]];CF=nrm(sub(tg,CP));let r=crs([0,1,0],CF);if(Math.hypot(...r)<1e-4)r=[1,0,0];CR=nrm(r);CU=crs(CF,CR);
 const rl=.004*Math.sin(t*1.1)+(c.roll||0),cr=Math.cos(rl),sr=Math.sin(rl),R0=CR,U0=CU;CR=[R0[0]*cr+U0[0]*sr,R0[1]*cr+U0[1]*sr,R0[2]*cr+U0[2]*sr];CU=[U0[0]*cr-R0[0]*sr,U0[1]*cr-R0[1]*sr,U0[2]*cr-R0[2]*sr];
 FOC=(H/2)/Math.tan(c.fov*PI/360)}
function toC(p){const x=p[0]-CP[0],y=p[1]-CP[1],z=p[2]-CP[2];return[x*CR[0]+y*CR[1]+z*CR[2],x*CU[0]+y*CU[1]+z*CU[2],x*CF[0]+y*CF[1]+z*CF[2]]}
const pj=c=>[540+FOC*c[0]/c[2],960-FOC*c[1]/c[2]];
function P(p){const c=toC(p);return c[2]>NEAR?pj(c):null}
function clipN(C){const o=[];for(let i=0;i<C.length;i++){const a=C[i],b=C[(i+1)%C.length],ia=a[2]>=NEAR,ib=b[2]>=NEAR;if(ia)o.push(a);if(ia!==ib){const k=(NEAR-a[2])/(b[2]-a[2]);o.push([a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,NEAR])}}return o}
function path3(pts){const Q=clipN(pts.map(toC));if(Q.length<3)return null;const S=Q.map(pj);X.beginPath();S.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1]));X.closePath();return S}
const dist=p=>Math.hypot(p[0]-CP[0],p[1]-CP[1],p[2]-CP[2]);
const fogc=(c,d)=>mixc(c,PL.fog,1-Math.exp(-d/240));

// ================= verden =================
const BOX=[];
function blk(x0,x1,z0,z1,fl,win=1){const Lx=x1-x0,Lz=z1-z0,n=Math.max(1,Math.round(Math.max(Lx,Lz)/15));for(let i=0;i<n;i++){const b={y0:0,y1:fl*3,fl,win,id:BOX.length,main:win===1};
 if(Lx>=Lz){b.x0=x0+Lx*i/n;b.x1=x0+Lx*(i+1)/n;b.z0=z0;b.z1=z1}else{b.x0=x0;b.x1=x1;b.z0=z0+Lz*i/n;b.z1=z0+Lz*(i+1)/n}BOX.push(b)}}
blk(-40,40,26,38,6);            // N
blk(-40,-28,-34,8,5);blk(-40,-28,8,26,11); // V + tårnet (coverets høje blok)
blk(28,40,-34,22,7);            // Ø (4 m spring til N)
blk(-40,-9,-46,-34,4);blk(9,40,-46,-34,4); // S med port
const STAIRH=[[-20,18,31],[4,18,31],[33,21,-12],[33,21,6],[-34,15,-14],[-34,33,16],[-28,12,-41],[24,12,-41],[19.5,18,27.5]];
for(const[x,y,z]of STAIRH)BOX.push({x0:x-1.6,x1:x+1.6,z0:z-1.5,z1:z+1.5,y0:y,y1:y+3,fl:0,win:0,id:BOX.length,main:false,stair:1});
{const r=R(808);for(let i=0;i<40;i++){const a=r()*TAU,d=100+r()*90,x=Math.cos(a)*d,z=Math.sin(a)*d+20,w=14+r()*26,dd=10+r()*14,h=12+r()*38;if(z<-70&&Math.abs(x)<60)continue;
 BOX.push({x0:x-w/2,x1:x+w/2,z0:z-dd/2,z1:z+dd/2,y0:0,y1:h,fl:Math.floor(h/3),win:2,id:BOX.length,main:false})}}
const LAMPS=[[-14,4],[-4,4],[6,4],[16,4],[-20,-14],[20,-14],[-3,-22],[-22,18],[22,18],[0,14]];
const TREES=[[-21,12,4.2],[19,14,4.6],[-9,20,3.8],[10,-15,4],[-17,-7,3.6],[22,-20,4.4],[-12,10,3.3],[3,22,3.6]];
const BENCH=[-3,-9];
// ---- fladerne for én boks ----
const FN=[[0,0,-1],[0,0,1],[-1,0,0],[1,0,0],[0,1,0]];
function boxFaces(b,list){const{x0,x1,y0,y1,z0,z1}=b,cx=(x0+x1)/2,cz=(z0+z1)/2;
 const F=[[[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],[1,0,0],x1-x0],[[x1,y0,z1],[x0,y0,z1],[x0,y1,z1],[x1,y1,z1],[-1,0,0],x1-x0],
  [[x0,y0,z1],[x0,y0,z0],[x0,y1,z0],[x0,y1,z1],[0,0,-1],z1-z0],[[x1,y0,z0],[x1,y0,z1],[x1,y1,z1],[x1,y1,z0],[0,0,1],z1-z0]];
 for(let i=0;i<4;i++){const f=F[i],n=FN[i],c=[(f[0][0]+f[1][0])/2,(y0+y1)/2,(f[0][2]+f[1][2])/2];if(dot(n,sub(CP,c))<=0)continue;
  list.push({d:dist(c),draw:()=>drawSide(b,i,f,n,c)})}
 if(CP[1]>y1){const c=[cx,y1,cz];list.push({d:dist(c)+.01,draw:()=>drawTop(b,c)})}}
const NF=[.92,1,1.13,.86];
function drawSide(b,fi,f,n,c){const d=dist(c),S=path3([f[0],f[1],f[2],f[3]]);if(!S)return;
 const base=mulc(PL.fac,NF[fi]),top=mulc(PL.ft,NF[fi]);let g;const pb=P([c[0],b.y0,c[2]]),pt=P([c[0],b.y1,c[2]]);
 if(pb&&pt){g=X.createLinearGradient(pb[0],pb[1],pt[0],pt[1]);g.addColorStop(0,rgba(fogc(mulc(base,.8),d)));g.addColorStop(.7,rgba(fogc(base,d)));g.addColorStop(1,rgba(fogc(top,d)))}else g=rgba(fogc(base,d));
 X.fillStyle=g;X.fill();
 if(b.win&&b.fl>0){const ppm=FOC/Math.max(1,toC(c)[2]);if(ppm>2.2){X.strokeStyle=rgba(fogc(mulc(PL.fac,.55),d),.7);X.lineWidth=Math.max(.5,ppm*.05);X.beginPath();for(let k=1;k<b.fl;k++){const a=P([f[0][0],k*3,f[0][2]]),e=P([f[1][0],k*3,f[1][2]]);if(a&&e){X.moveTo(a[0],a[1]);X.lineTo(e[0],e[1])}}X.stroke()}if(ppm>1.1)windows(b,fi,f,n,d,ppm)}
 if(LW.length)washFace(S,c);
 // takkant med himmel-rim
 const a=P(f[3]),bb=P(f[2]);if(a&&bb){X.strokeStyle=rgba(PL.rim,.22*(1-Math.exp(-80/d)));X.lineWidth=1.3;X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(bb[0],bb[1]);X.stroke()}}
function drawTop(b,c){const d=dist(c),S=path3([[b.x0,b.y1,b.z0],[b.x1,b.y1,b.z0],[b.x1,b.y1,b.z1],[b.x0,b.y1,b.z1]]);if(!S)return;X.fillStyle=rgba(fogc(b.stair?mulc(PL.roof,.8):PL.roof,d));X.fill();
 X.strokeStyle=rgba(PL.rim,.18);X.lineWidth=1;X.stroke();if(LW.length)washFace(S,c)}
// ---- vinduer, altaner, trappeglas ----
let WAVE=null;
function winOn(id,wx){if(WAVE&&wx<WAVE)return 1;return hash2(id,DAY*7+3)<PL.wp}
function windows(b,fi,f,n,d,ppm){const L=f[5],u=nrm(sub(f[1],f[0])),o=f[0],nc=Math.floor((L-.6)/3.1),m0=(L-nc*3.1)/2+.85,far=b.win===2,inward=b.main&&dot(n,sub([0,0,0],o))>0,fog=1-Math.exp(-d/240);
 const off=rgba(mixc(PL.woff,PL.fog,fog*.8)),eps=.04;
 for(let c=0;c<nc;c++){const u0=m0+c*3.1;
  if(inward&&c%7===3){const a=P(add3(o,u,u0+.1,.9,n,eps)),bq=P(add3(o,u,u0+1.2,.9,n,eps)),cq=P(add3(o,u,u0+1.2,b.fl*3-.6,n,eps)),dq=P(add3(o,u,u0+.1,b.fl*3-.6,n,eps));
   if(a&&bq&&cq&&dq){X.fillStyle=rgba(mixc([255,226,170],PL.fog,fog*.6),.55+.4*PL.lamp);quad(a,bq,cq,dq);X.fill()}continue}
  for(let fl=0;fl<b.fl;fl++){const id=b.id*10000+fi*1000+c*30+fl;if(far&&hash2(id,9)>.5)continue;const v0=.95+fl*3,wx=o[0]+u[0]*u0;
   const lit=winOn(id,wx);if(far&&!lit)continue;
   const a=P(add3(o,u,u0,v0,n,eps)),bq=P(add3(o,u,u0+1.35,v0,n,eps)),cq=P(add3(o,u,u0+1.35,v0+1.5,n,eps)),dq=P(add3(o,u,u0,v0+1.5,n,eps));if(!(a&&bq&&cq&&dq))continue;
   if(lit){const h=hash2(id,5),col=h<.12?[150,186,255]:h<.5?[255,206,122]:h<.8?[255,184,96]:[255,228,176];X.fillStyle=rgba(mixc(col,PL.fog,fog*.5),.82+.18*PL.lamp)}else X.fillStyle=off;
   quad(a,bq,cq,dq);X.fill();
   if(inward&&fl>0&&c%2===0&&ppm>3){const e=P(add3(o,u,u0-.45,v0-.62,n,.7)),f2=P(add3(o,u,u0+1.8,v0-.62,n,.7)),g2=P(add3(o,u,u0+1.8,v0+.45,n,.7)),h2=P(add3(o,u,u0-.45,v0+.45,n,.7));
    if(e&&f2&&g2&&h2){X.fillStyle=rgba(fogc(mulc(PL.fac,.55),d));quad(e,f2,g2,h2);X.fill();X.strokeStyle=rgba(fogc(mulc(PL.ft,1.25),d),.9);X.lineWidth=Math.max(.6,ppm*.05);X.beginPath();X.moveTo(h2[0],h2[1]);X.lineTo(g2[0],g2[1]);X.stroke()}}}}}
function add3(o,u,a,v,n,e){return[o[0]+u[0]*a+n[0]*e,o[1]+v,o[2]+u[2]*a+n[2]*e]}
function quad(a,b,c,d){X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.lineTo(c[0],c[1]);X.lineTo(d[0],d[1]);X.closePath()}
// ---- farvet lys (politi) der skyller over facaderne ----
let LW=[];
function washFace(S,c){for(const l of LW){const dd=Math.hypot(c[0]-l.p[0],c[1]-l.p[1],c[2]-l.p[2]);const a=l.a*Math.exp(-dd/l.r);if(a<.01)continue;X.save();X.globalCompositeOperation='screen';X.fillStyle=rgba(l.col,a);X.fill();X.restore()}}
// ---- jorden ----
function ground(){const S=path3([[-600,0,-600],[600,0,-600],[600,0,600],[-600,0,600]]);if(S){X.fillStyle=rgba(PL.gr);X.fill()}
 const dec=[[[-27,0,-21],[27,0,-21],[27,0,25],[-27,0,25],PL.lawn],[[-28,0,2.6],[28,0,2.6],[28,0,5.4],[-28,0,5.4],PL.path],[[-1.4,0,-34],[1.4,0,-34],[1.4,0,26],[-1.4,0,26],PL.path],[[-8,0,-80],[8,0,-80],[8,0,-21],[-8,0,-21],mulc(PL.path,.8)]];
 for(const q of dec){const S2=path3(q.slice(0,4));if(S2){X.fillStyle=rgba(fogc(q[4],dist([0,0,0])));X.fill()}}
 {const pts=[];for(let i=0;i<20;i++){const a=i/20*TAU;pts.push([12+Math.cos(a)*4.2,0,14+Math.sin(a)*4.2])}if(path3(pts)){X.fillStyle=rgba(mixc(PL.path,[60,52,44],.4));X.fill()}}
 if(PL.lamp>.05)for(const[x,z]of LAMPS)pool([x,0,z],5.5,[255,196,120],.32*PL.lamp)}
function pool(p,r,col,a){const c=P(p);if(!c)return;const e=P([p[0]+r,p[1],p[2]]),f=P([p[0],p[1],p[2]+r]),g=P([p[0],p[1],p[2]-r]);let rr=0;for(const q of[e,f,g])if(q)rr=Math.max(rr,Math.hypot(q[0]-c[0],q[1]-c[1]));if(rr<2)return;
 const pts=[];for(let i=0;i<24;i++){const an=i/24*TAU;pts.push([p[0]+Math.cos(an)*r,p[1],p[2]+Math.sin(an)*r])}if(!path3(pts))return;const gr=X.createRadialGradient(c[0],c[1],0,c[0],c[1],rr);gr.addColorStop(0,rgba(col,a));gr.addColorStop(1,rgba(col,0));X.save();X.globalCompositeOperation='lighter';X.fillStyle=gr;X.fill();X.restore()}
function glow(x,y,r,col,a){if(r<.5||a<.005)return;const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,rgba(col,a));g.addColorStop(.25,rgba(col,a*.45));g.addColorStop(1,rgba(col,0));X.save();X.globalCompositeOperation='lighter';X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r);X.restore()}
// ---- lygter, træer, bænk, gynge ----
function lampItem(x,z,list){const c=[x,2.2,z];list.push({d:dist(c),draw:()=>{const a=P([x,0,z]),b=P([x,4.2,z]);if(!a||!b)return;const zc=toC([x,4.2,z])[2],w=FOC*.12/zc;
 X.strokeStyle=rgba(fogc(mulc(PL.fac,.7),dist(c)));X.lineWidth=Math.max(.8,w);X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke();X.fillStyle=rgba(fogc(mulc(PL.fac,.6),dist(c)));X.fillRect(b[0]-w*2.2,b[1]-w*1.4,w*4.4,w*1.8);
 if(PL.lamp>.05){X.fillStyle=rgba([255,226,170],PL.lamp);X.fillRect(b[0]-w*1.8,b[1]+w*.2,w*3.6,w*.8);glow(b[0],b[1]+w,FOC*1.6/zc,[255,190,110],.55*PL.lamp)}}})}
function treeItem(x,z,r,list){const c=[x,r+2.6,z];list.push({d:dist(c),draw:()=>{const a=P([x,0,z]),b=P([x,r+2.6,z]);if(!a||!b)return;const zc=toC(c)[2],rr=FOC*r/zc,d=dist(c);
 X.strokeStyle=rgba(fogc(mulc(PL.fac,.6),d));X.lineWidth=Math.max(1,FOC*.28/zc);X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]+rr*.3);X.stroke();
 const col=fogc(mixc(PL.fac,PL.lawn,.5),d);X.fillStyle=rgba(col);X.beginPath();const n=26,sd=x*13+z;for(let i=0;i<=n;i++){const an=i/n*TAU,rv=rr*(1+.09*Math.sin(an*5+sd)+.05*Math.sin(an*11+sd*2));const px=b[0]+Math.cos(an)*rv,py=b[1]+Math.sin(an)*rv*.92;i?X.lineTo(px,py):X.moveTo(px,py)}X.closePath();X.fill();
 X.save();X.clip();X.strokeStyle=rgba(PL.rim,.28);X.lineWidth=rr*.12;X.beginPath();X.arc(b[0]+rr*.08,b[1]+rr*.12,rr*1.02,PI*1.08,PI*1.92);X.stroke();X.restore()}})}
function oboxItem(cx,cy,cz,hx,hy,hz,yaw,col,list,extra){const cs=Math.cos(yaw),sn=Math.sin(yaw),pt=(a,b,c)=>[cx+a*cs+c*sn,cy+b,cz-a*sn+c*cs];
 const V=[pt(-hx,-hy,-hz),pt(hx,-hy,-hz),pt(hx,hy,-hz),pt(-hx,hy,-hz),pt(-hx,-hy,hz),pt(hx,-hy,hz),pt(hx,hy,hz),pt(-hx,hy,hz)];
 const FC=[[0,1,2,3,[0,0,-1],'b'],[5,4,7,6,[0,0,1],'f'],[4,0,3,7,[-1,0,0],'l'],[1,5,6,2,[1,0,0],'r'],[3,2,6,7,[0,1,0],'t']];
 const fs=[];for(const f of FC){const n=[f[4][0]*cs+f[4][2]*sn,f[4][1],-f[4][0]*sn+f[4][2]*cs],c=[(V[f[0]][0]+V[f[2]][0])/2,(V[f[0]][1]+V[f[2]][1])/2,(V[f[0]][2]+V[f[2]][2])/2];if(dot(n,sub(CP,c))<=0)continue;fs.push({f,c,d:dist(c),n})}
 return{d:dist([cx,cy,cz]),V,fs,draw(){fs.sort((a,b)=>b.d-a.d);for(const q of fs){const S=path3(q.f.slice(0,4).map(i=>V[i]));if(!S)continue;const sh=q.f[5]==='t'?1.15:q.n[0]<0?1.05:.85;X.fillStyle=rgba(fogc(mulc(col,sh),q.d));X.fill();if(extra)extra(q.f[5],S,q)}}}}
// ---- politibil (hvid, blå/gul battenburg, POLITI, blink) ----
let POLT=null;
function makePolice(){const c=mk(460,100),x=c.getContext('2d');x.fillStyle='#e9ecef';x.fillRect(0,0,460,100);const sq=23;for(let i=0;i<20;i++)for(let j=0;j<2;j++){x.fillStyle=(i+j)%2?'#1f3f99':'#d6ee1c';x.fillRect(i*sq,52+j*sq,sq,sq)}
 x.fillStyle='#1f3f99';x.font='bold 34px Anton, sans-serif';x.textAlign='center';x.fillText('POLITI',230,42);x.fillStyle='rgba(0,0,0,.25)';x.fillRect(0,96,460,4);return c}
function texQuad(img,S){const[a,b,,d]=S;const w=img.width,h=img.height;X.save();X.clip();
 // a=nederst-venstre, b=nederst-højre, d=øverst-venstre
 X.setTransform(SC*(b[0]-a[0])/w,SC*(b[1]-a[1])/w,SC*(a[0]-d[0])/h,SC*(a[1]-d[1])/h,SC*d[0],SC*d[1]);X.drawImage(img,0,0);X.restore()}
function policeCar(px,pz,yaw,t,list,bright=1){const items=[];const body=oboxItem(px,.85,pz,.9,.5,2.3,yaw,[214,218,224],null,(k,S)=>{if((k==='l'||k==='r')&&S.length===4)texQuad(POLT,S)});
 const cab=oboxItem(px-Math.sin(yaw)*.25,1.62,pz-Math.cos(yaw)*.25,.82,.28,1.2,yaw,[40,48,60]);
 const bar=oboxItem(px-Math.sin(yaw)*.1,1.95,pz-Math.cos(yaw)*.1,.6,.06,.16,yaw,[30,40,80]);
 const d=dist([px,1,pz]);list.push({d,draw(){body.draw();cab.draw();bar.draw();
  const ph=(t*4.2)%2,on1=ph<.18||(ph>.32&&ph<.48),on2=(ph>1&&ph<1.18)||(ph>1.32&&ph<1.48),cs=Math.cos(yaw),sn=Math.sin(yaw);
  const L1=P([px-.35*cs-.1*sn,2.02,pz+.35*sn-.1*cs]),L2=P([px+.35*cs-.1*sn,2.02,pz-.35*sn-.1*cs]),zc=Math.max(1,toC([px,2,pz])[2]);
  if(L1&&on1)glow(L1[0],L1[1],FOC*2.6/zc,[70,130,255],.95*bright);if(L2&&on2)glow(L2[0],L2[1],FOC*2.6/zc,[70,130,255],.95*bright);
  if(L1){X.fillStyle=on1?'#cfe0ff':'#1a2a66';X.fillRect(L1[0]-FOC*.12/zc,L1[1]-FOC*.05/zc,FOC*.24/zc,FOC*.1/zc)}if(L2){X.fillStyle=on2?'#cfe0ff':'#1a2a66';X.fillRect(L2[0]-FOC*.12/zc,L2[1]-FOC*.05/zc,FOC*.24/zc,FOC*.1/zc)}
  // forlygter + baglygter
  const fz=2.32,H1=P([px-.62*cs+fz*sn,.8,pz+.62*sn+fz*cs]),H2=P([px+.62*cs+fz*sn,.8,pz-.62*sn+fz*cs]),T1=P([px-.62*cs-fz*sn,.85,pz+.62*sn-fz*cs]),T2=P([px+.62*cs-fz*sn,.85,pz-.62*sn-fz*cs]);
  const fv=dot([sn,0,cs],sub(CP,[px,1,pz]))>0;
  if(fv){for(const h of[H1,H2])if(h){glow(h[0],h[1],FOC*1.5/zc,[255,244,220],.9);glow(h[0],h[1],FOC*.4/zc,[255,255,255],1)}}else for(const h of[T1,T2])if(h)glow(h[0],h[1],FOC*.7/zc,[255,40,40],.8)}});
 LW.push({p:[px,2,pz],col:[60,110,255],a:.5*bright*(((t*4.2)%1)<.5?1:.35),r:16})}
// ---- figurer ----
const dirv=a=>[Math.sin(a),Math.cos(a)];
function sg(a,b,w){X.lineWidth=w;X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke()}
function ik(S,T,a,b,s){const dx=T[0]-S[0],dy=T[1]-S[1];const d=Math.min(Math.hypot(dx,dy),a+b-1),ang=Math.atan2(dy,dx),ca=cl((a*a+d*d-b*b)/(2*a*d),-1,1),A=ang+s*Math.acos(ca);return[S[0]+a*Math.cos(A),S[1]+a*Math.sin(A)]}
// sidebillede, vender mod +x, fødder på y=0, ~1000 høj. P:{kid,legs:[[a,b]x2],arms:[[a,b]|{t:[x,y]}],lean,air,nod,hood,hp(høretelefoner)}
function sideFig(P0){const K=P0.kid,Lt=K?205:240,Ls=K?200:235,Tl=K?285:335,Ua=K?150:175,Fa=K?140:165,hr=K?82:64;const legs=P0.legs||[[0,.05],[0,.05]];
 let hh=0;for(const[a,b]of legs)hh=Math.max(hh,Lt*Math.cos(a)+Ls*Math.cos(a-b));const hip=[0,-hh-(P0.air||0)-20],ln=P0.lean||0,neck=[hip[0]+Tl*Math.sin(ln),hip[1]-Tl*Math.cos(ln)];
 const hc=[neck[0]+(hr+22)*Math.sin(ln+(P0.nod||0)),neck[1]-(hr+22)*Math.cos(ln+(P0.nod||0))],sh=[neck[0]-6,neck[1]+26];X.lineCap='round';X.lineJoin='round';
 const arm=(A)=>{let E,Hd;if(A.mouth){Hd=[hc[0]+hr*.95,hc[1]+hr*.42];E=ik(sh,Hd,Ua,Fa,A.s||1)}else if(A.t){Hd=A.t;E=ik(sh,Hd,Ua,Fa,A.s||1)}else{E=[sh[0]+Ua*Math.sin(A[0]),sh[1]+Ua*Math.cos(A[0])];Hd=[E[0]+Fa*Math.sin(A[0]+A[1]),E[1]+Fa*Math.cos(A[0]+A[1])]}sg(sh,E,K?46:52);sg(E,Hd,K?40:44);X.beginPath();X.arc(Hd[0],Hd[1],K?24:27,0,TAU);X.fill();return Hd};
 const arms=P0.arms||[[.1,.3],[-.1,.3]];arm(arms[1]);
 for(const[a,b]of legs){const kn=[hip[0]+Lt*Math.sin(a),hip[1]+Lt*Math.cos(a)],an=[kn[0]+Ls*Math.sin(a-b),kn[1]+Ls*Math.cos(a-b)];sg(hip,kn,K?66:76);sg(kn,an,K?54:62);
  X.save();X.translate(an[0],an[1]);X.rotate(cl(-(a-b)*.6,-.9,.9));X.beginPath();X.ellipse(30,6,K?54:64,K?24:28,0,0,TAU);X.fill();X.restore()}
 sg(hip,neck,K?150:160);X.beginPath();X.arc(hip[0]+8,hip[1]-20,K?80:88,0,TAU);X.fill();
 X.beginPath();X.arc(hc[0],hc[1],hr*1.12,0,TAU);X.fill();if(P0.hood!==false){X.beginPath();X.ellipse(hc[0]-hr*.42,hc[1]+hr*.3,hr*.95,hr*.85,-.3,0,TAU);X.fill();X.beginPath();X.moveTo(hc[0]-hr*1.2,hc[1]+hr*.4);X.quadraticCurveTo(hc[0]-hr*1.1,neck[1]+40,neck[0]-60,neck[1]+70);X.lineTo(neck[0]+30,neck[1]+30);X.closePath();X.fill()}
 if(P0.hp){X.lineWidth=18;X.beginPath();X.arc(hc[0],hc[1],hr*1.32,PI*1.05,PI*1.95);X.stroke();X.beginPath();X.ellipse(hc[0]+hr*.1,hc[1]+hr*.15,hr*.42,hr*.55,0,0,TAU);X.fill()}
 const hd=arm(arms[0]);return{hc,hr,hand:hd,hip,neck}}
function runPose(ph,amp=1){const s=Math.sin(ph),c2=Math.cos(ph);const leg=p=>{const a=.78*Math.sin(p)*amp,b=.25+1.35*Math.pow(Math.max(0,Math.sin(p+1.9)),1.2)*amp;return[a,b]};
 return{legs:[leg(ph),leg(ph+PI)],arms:[[-.95*s*amp,1.5],[.95*s*amp,1.5]],lean:.3*amp,air:28*Math.abs(c2)*amp}}
function walkPose(ph){const leg=p=>[.34*Math.sin(p),.1+.55*Math.pow(Math.max(0,Math.sin(p+1.6)),1.3)];return{legs:[leg(ph),leg(ph+PI)],arms:[[-.35*Math.sin(ph),.35],[.35*Math.sin(ph),.35]],lean:.05,air:6*Math.abs(Math.cos(ph))}}
// hætte-figur bagfra (404), fødder i (0,0), ~1000 høj
function hoodBack(){X.beginPath();X.moveTo(-70,-990);X.bezierCurveTo(-120,-985,-135,-900,-128,-830);X.bezierCurveTo(-130,-800,-150,-790,-190,-770);X.bezierCurveTo(-230,-750,-238,-700,-240,-640);
 X.lineTo(-250,-420);X.lineTo(-236,-330);X.lineTo(-206,-336);X.lineTo(-196,-420);X.lineTo(-180,-380);X.lineTo(-150,-360);X.lineTo(-140,-60);X.lineTo(-150,-8);X.lineTo(-36,-8);X.lineTo(-24,-330);X.lineTo(-8,-340);X.lineTo(8,-340);X.lineTo(24,-330);X.lineTo(36,-8);X.lineTo(150,-8);X.lineTo(140,-60);X.lineTo(150,-360);
 X.lineTo(180,-380);X.lineTo(196,-420);X.lineTo(206,-336);X.lineTo(236,-330);X.lineTo(250,-420);X.lineTo(240,-640);X.bezierCurveTo(238,-700,230,-750,190,-770);X.bezierCurveTo(150,-790,130,-800,128,-830);X.bezierCurveTo(135,-900,120,-985,70,-990);X.bezierCurveTo(30,-1010,-30,-1010,-70,-990);X.closePath()}
// tegn en silhuet med rim-light: fn tegner i lokale koordinater med X.fill/stroke i X.fillStyle/strokeStyle
function sil(fn,x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);const rim=o.rim||PL.rim,dark=o.col||'#05070d';
 X.save();X.translate(o.rx??-7,o.ry??-6);X.fillStyle=rgba(rim,o.ra??.9);X.strokeStyle=X.fillStyle;X.shadowColor=rgba(rim,.7);X.shadowBlur=14*s*SC;fn();X.restore();
 if(o.r2!==false){X.save();X.translate(-(o.rx??-7),o.ry??-6);X.fillStyle=rgba(rim,(o.ra??.9)*.55);X.strokeStyle=X.fillStyle;fn();X.restore()}
 X.save();X.fillStyle=dark;X.strokeStyle=dark;fn();X.restore();if(o.fillFn){X.save();const f=o.fillFn();X.fillStyle=f;X.strokeStyle=f;fn();X.restore()}X.restore()}
const KZ=t=>lerp(-3.4,.3,lin(t,23.4,27.9));
function figItem(p,h,fn,list,o={}){const c=[p[0],p[1]+h/2,p[2]];list.push({d:dist(c)+(o.dz||0),draw:()=>{const f=P(p),hd=P([p[0],p[1]+h,p[2]]);if(!f||!hd)return;const s=Math.hypot(hd[0]-f[0],hd[1]-f[1])/1000;
 if(o.shadow!==false){X.fillStyle='rgba(0,0,0,.45)';X.beginPath();X.ellipse(f[0],f[1],s*260,s*40,0,0,TAU);X.fill()}sil(fn,f[0],f[1],s,o)}})}

// ================= himmel =================
let CLB=null,CLL=null,CLT=null,CLTX=null,CLKEY='';const CLW=1024,CLH=320;
function makeClouds(){CLB=mk(CLW,CLH);CLL=mk(CLW,CLH);const xb=CLB.getContext('2d'),xl=CLL.getContext('2d'),ib=xb.createImageData(CLW,CLH),il=xl.createImageData(CLW,CLH);
 const A=(x,y)=>{const xm=((x%CLW)+CLW)%CLW,v=lerp(fbm(xm*.0105,y*.032,5),fbm((xm-CLW)*.0105,y*.032,5),xm/CLW)*1.08,band=sst(0,.3,y/CLH)*(1-sst(.62,1,y/CLH));return sst(.47,.66,v*(.55+.6*band))};
 for(let y=0;y<CLH;y++)for(let x=0;x<CLW;x++){const xx=x,yy=y;const a=(A(xx,yy)+A(xx+CLW,yy)*0)/1,i=(y*CLW+x)*4;
  const below=A(xx,yy+7),above=A(xx,yy-9);ib.data[i]=ib.data[i+1]=ib.data[i+2]=255;ib.data[i+3]=255*a;il.data[i]=il.data[i+1]=il.data[i+2]=255;il.data[i+3]=255*a*cl((a-below)*2.2+.25+(1-y/CLH)*.15)*cl(1-(above-a)*.5)}
 xb.putImageData(ib,0,0);xl.putImageData(il,0,0);
 // sømløs: bland venstre kant ind i højre
 CLT=mk(CLW,CLH);CLTX=CLT.getContext('2d')}
function tintClouds(){const key=PL.cl.map(v=>v|0).join()+PL.cs.map(v=>v|0).join();if(key===CLKEY)return;CLKEY=key;const x=CLTX;x.globalCompositeOperation='copy';x.drawImage(CLB,0,0);x.globalCompositeOperation='source-in';x.fillStyle=rgba(PL.cs);x.fillRect(0,0,CLW,CLH);
 const t2=TMP2X;t2.globalCompositeOperation='copy';t2.drawImage(CLL,0,0);t2.globalCompositeOperation='source-in';t2.fillStyle=rgba(PL.cl);t2.fillRect(0,0,CLW,CLH);x.globalCompositeOperation='source-atop';x.drawImage(TMP2,0,0);x.globalCompositeOperation='source-over'}
let TMP2,TMP2X,STARS=[];
function horizonY(){const f=[CF[0],0,CF[2]],l=Math.hypot(f[0],f[2]);if(l<.08)return null;const p=[CP[0]+f[0]/l*1e5,CP[1],CP[2]+f[2]/l*1e5];const c=toC(p);if(c[2]<=0)return null;return pj(c)}
function sky(t){const hz=horizonY(),hy=hz?hz[1]:-4000;const g=X.createLinearGradient(0,hy-1900,0,hy);g.addColorStop(0,rgba(mulc(PL.top,.8)));g.addColorStop(.35,rgba(PL.top));g.addColorStop(.72,rgba(PL.mid));g.addColorStop(1,rgba(PL.hor));X.fillStyle=g;X.fillRect(-80,-80,W+160,H+160);
 if(!hz)return;const yaw=Math.atan2(CF[0],CF[2]);
 // varm glød mod vest (-x)
 const gx=540+FOC*Math.tan(cl(-PI/2-yaw,-1.3,1.3))*.9;const gg=X.createRadialGradient(gx,hy,0,gx,hy,1100);gg.addColorStop(0,rgba(PL.glow,PL.ga*.7));gg.addColorStop(1,rgba(PL.glow,0));X.fillStyle=gg;X.fillRect(-80,hy-1200,W+160,1300);
 if(PL.star>.02){for(const s of STARS){const x=((s[0]-yaw*700)%2400+2400)%2400-660,y=hy-80-s[1]*1500;if(y<-10||x<-10||x>W+10)continue;const tw=.55+.45*Math.sin(t*3+s[2]*40);X.fillStyle=`rgba(255,255,255,${PL.star*s[2]*tw})`;X.fillRect(x,y,s[3],s[3])}
  const mx=((900-yaw*700)%2400+2400)%2400-660,my=hy-1050;if(mx>-200&&mx<W+200){glow(mx,my,260,[200,210,255],.35*PL.star);X.fillStyle=`rgba(236,236,244,${PL.star})`;X.beginPath();X.arc(mx,my,46,0,TAU);X.fill();X.fillStyle=`rgba(160,160,185,${.35*PL.star})`;[[-14,-12,11],[16,8,8],[-4,18,6]].forEach(([a,b,r])=>{X.beginPath();X.arc(mx+a,my+b,r,0,TAU);X.fill()})}}
 tintClouds();const cw=2600,ch=cw*CLH/CLW*.62,ox=(((-yaw*FOC*.8+t*9)%cw)+cw)%cw;X.globalAlpha=PL.ca;for(const dx of[-cw,0])X.drawImage(CLT,ox+dx-cw*.0,hy-ch-40,cw,ch);if(ox<W)X.drawImage(CLT,ox+cw,hy-ch-40,cw,ch);X.globalAlpha=1}

// ================= bladguld + tekst =================
let GOLD=null,GOLDP=null;
function makeGold(){const s=512,c=mk(s,256),x=c.getContext('2d'),r=R(77);const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,'#f3d98a');g.addColorStop(.3,'#d4a647');g.addColorStop(.55,'#f6df98');g.addColorStop(.8,'#b9862f');g.addColorStop(1,'#e2bb5c');x.fillStyle=g;x.fillRect(0,0,s,256);
 for(let i=0;i<520;i++){const px=r()*s,py=r()*256,w=6+r()*34,h=5+r()*26,l=r();x.fillStyle=l<.45?`rgba(120,80,20,${.12+r()*.18})`:`rgba(255,240,190,${.1+r()*.25})`;x.beginPath();x.moveTo(px,py);x.lineTo(px+w,py+r()*6);x.lineTo(px+w-r()*8,py+h);x.lineTo(px-r()*6,py+h-r()*5);x.closePath();x.fill()}
 x.strokeStyle='rgba(95,60,12,.5)';x.lineWidth=.8;for(let i=0;i<150;i++){let px=r()*s,py=r()*256;x.beginPath();x.moveTo(px,py);for(let k=0;k<4;k++){px+=(r()-.5)*30;py+=(r()-.5)*20;x.lineTo(px,py)}x.stroke()}
 for(let i=0;i<60;i++){x.fillStyle=`rgba(255,250,225,${.4+r()*.5})`;x.fillRect(r()*s,r()*256,1+r()*3,1+r()*2)}GOLD=c}
const TAGS=['w g i i','e e e e','Z i','w i w w w w w g','w i w w w g w i','w g w g w w w i','w w w i w o o','w i w w w w w g','w k w w i','b w w w i w x','w w w w w i w g',
 'w w k k k k w i w b','w w k k k k w r r i i','w w k k k k w i w b','w w k k k k w w w w i g','w s i i','w g w g w g w g w g','w s i i'];
const COL={w:'#f2eee6',i:'#f6aa90',k:'#ffffff',b:'#62b8ff',r:'#ff4d58',o:'#ffb85a',x:'#ffffff',e:'rgba(242,238,230,.55)'};
let LINES=[];
function layout(){X=M;LINES=LY.map((L,li)=>{const tg=(TAGS[li]||'').split(' ');const echo=tg[0]==='e';let base=echo?54:li===16?96:92,rows=null;
 const mkItems=bs=>L.w.map((w,wi)=>{const tag=tg[wi]||'w',it=tag==='i',key='gkbrox s Z'.includes(tag)&&tag!=='w';let s=it?bs*.92:key?bs*1.34:bs;if(tag==='s')s=bs*1.5;if(echo)s=bs;
  let txt=w[0].replace(/[,]/g,'');txt=it||echo?txt.toLowerCase():txt.toUpperCase();if(tag==='s')txt=txt.split('').join(' ');const font=it||echo?`italic 700 ${s}px Play7`:`${s}px Anton`;
  let wd;if(tag==='Z')wd=s*1.7*280/185;else{X.font=font;wd=X.measureText(txt).width+(tag==='s'?s*.18*txt.length:0)}return{txt,tag,s,font,wd,t0:w[1],t1:w[2],it,key:key&&tag!=='i'}});
 for(const bs of[base,base*.9,base*.8,base*.72,base*.64]){const items=mkItems(bs),gap=bs*.26;rows=[[]];let w=0;for(const it of items){const ww=it.wd+2*KP(it);if(w+ww>930&&rows[rows.length-1].length){rows.push([]);w=0}rows[rows.length-1].push(it);w+=ww+gap}if(rows.length<=2||bs<base*.66){rows.forEach(r=>{r.gap=gap});break}}
 return{li,t0:L.w[0][1],t1:L.t1,rows,echo}});
 LINES.forEach((L,i)=>{const nx=LINES.slice(i+1).find(n=>!n.echo);let ex=nx?Math.min(nx.t0-.02,L.t1+1.3):L.t1+2;if(LINES[i+1]&&LINES[i+1].echo)ex=LINES[i+1].t1+.3;if(L.echo)ex=Math.min(ex,L.t1+.3);if(i===LINES.length-1)ex=99;L.ex=ex})}
let ZKIMG=null,COV2=null;
function drawWord(it,x,y,age,ex,t){const f=Math.floor(age*30+1e-4);let sc=it.key?([1.32,1.15,1.05][f]??1):1+.08*(1-eo(cl(age/.14)));const a=it.key?1:cl(age/.1);
 X.save();X.globalAlpha=a*(1-ex);X.translate(x+it.wd/2,y-it.s*.34);X.scale(sc,sc);X.translate(-x-it.wd/2,-y+it.s*.34+(it.key?0:10*(1-eo(cl(age/.14)))));
 if(ex>0){X.filter=`blur(${(ex*5*SC).toFixed(1)}px)`}
 if(it.tag==='Z'){if(ZKIMG){const h=it.s*1.7;X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=18*SC;X.shadowOffsetY=6*SC;X.drawImage(ZKIMG,x,y-h*.92,h*ZKIMG.width/ZKIMG.height,h)}X.restore();return}
 X.font=it.font;X.textBaseline='alphabetic';let fill=COL[it.tag]||COL.w;
 if(it.tag==='g'||it.tag==='s'){if(!GOLDP)GOLDP=X.createPattern(GOLD,'repeat');fill=GOLDP}
 if(it.tag==='r')fill=Math.floor(t*6)%2?'#ff4d58':'#4aa8ff';if(it.tag==='b'&&LW.length)fill=Math.floor(t*8.4)%2?'#9fd2ff':'#62b8ff';
 if(ex>0)fill=`rgba(170,170,176,1)`;
 const glowc=it.tag==='o'?'rgba(255,150,60,.9)':it.tag==='b'?'rgba(70,140,255,.8)':it.tag==='r'?'rgba(255,60,80,.6)':'rgba(0,0,0,.55)';
 X.shadowColor=glowc;X.shadowBlur=(it.tag==='o'||it.tag==='b'||it.tag==='r'?30:20)*SC;X.shadowOffsetY=(it.tag==='o'||it.tag==='b'?0:6)*SC;
 if(it.key&&f<2&&ex===0){X.save();X.globalAlpha=.22;X.fillStyle=typeof fill==='string'?fill:'#e8c060';for(let k=1;k<=4;k++)txt(it,x,y+k*14*(2-f)/2);X.restore()}
 X.fillStyle=fill;txt(it,x,y);
 X.restore()}
function txt(it,x,y){if(it.tag==='s'){let cx=x;for(const ch of it.txt.replace(/ /g,'')){X.fillText(ch,cx,y);cx+=X.measureText(ch).width+it.s*.42}}else X.fillText(it.txt,x,y)}
function drawLines(t,dy){for(const L of LINES){if(t<L.t0-.06||t>=L.ex+.22)continue;const ex=t>=L.ex?eo(lin(t,L.ex,L.ex+.22)):0;
 const baseY=L.echo?(LINES[L.li-1]?rowsBottom(LINES[L.li-1])+70:520):300;let y=baseY+dy-ex*70;
 L.rows.forEach((row,ri)=>{const rs=Math.max(...row.map(i=>i.s));if(ri===0)y+=rs*.78;else y+=rs*1.02;const tw=row.reduce((a,i)=>a+i.wd+2*KP(i),0)+row.gap*(row.length-1);let x=(W-tw)/2;
  for(const it of row){x+=KP(it);if(t>=it.t0-.04){const xs=it.tag==='x'&&SPLIT;if(xs)splitWord(it,x,y,t-it.t0+.04,ex,t);else drawWord(it,x,y,t-it.t0+.04,ex,t)}x+=it.wd+KP(it)+row.gap}})}}
const KP=it=>it.key&&it.tag!=='Z'?it.wd*.075:0;
function rowsBottom(L){let y=300;L.rows.forEach((row,ri)=>{const rs=Math.max(...row.map(i=>i.s));y+=ri===0?rs*.78:rs*1.02});return y}
// delt ord (N21): hvidt hvor billedet er mørkt, mørkt hvor billedet er lyst
let SPLIT=false,LMASK=null,SPC=null,SPX=null;
function splitWord(it,x,y,age,ex,t){if(!SPC){SPC=mk(W*SC,H*SC);SPX=SPC.getContext('2d')}const keep=X;X=SPX;SPX.setTransform(1,0,0,1,0,0);SPX.clearRect(0,0,W*SC,H*SC);SPX.setTransform(SC,0,0,SC,0,0);
 drawWord(Object.assign({},it,{tag:'k'}),x,y,age,ex,t);SPX.setTransform(1,0,0,1,0,0);SPX.globalCompositeOperation='destination-in';SPX.drawImage(LMASK,0,0,W*SC,H*SC);SPX.globalCompositeOperation='source-over';X=keep;
 X.save();X.setTransform(1,0,0,1,0,0);X.drawImage(SPC,0,0);X.restore();
 X=SPX;SPX.setTransform(1,0,0,1,0,0);SPX.clearRect(0,0,W*SC,H*SC);SPX.setTransform(SC,0,0,SC,0,0);const it2=Object.assign({},it,{tag:'k'});drawWord(it2,x,y,age,ex,t);SPX.setTransform(1,0,0,1,0,0);SPX.globalCompositeOperation='source-in';SPX.fillStyle='#0b0d14';SPX.fillRect(0,0,W*SC,H*SC);SPX.globalCompositeOperation='destination-out';SPX.drawImage(LMASK,0,0,W*SC,H*SC);SPX.globalCompositeOperation='source-over';X=keep;
 X.save();X.setTransform(1,0,0,1,0,0);X.drawImage(SPC,0,0);X.restore()}
// ---- outro: LIKE / FØLG / SKRIV med tegnede ikoner ----
function icon(kind,x,y,age){const f=Math.floor(age*30+1e-4),sc=[1.45,1.18,1.05][f]??1,s=92;X.save();X.translate(x,y);X.scale(sc,sc);
 X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=18*SC;X.shadowOffsetY=6*SC;if(!GOLDP)GOLDP=X.createPattern(GOLD,'repeat');X.fillStyle=GOLDP;X.beginPath();X.arc(0,0,s/2,0,TAU);X.fill();X.shadowColor='transparent';
 X.fillStyle='#0c1420';X.strokeStyle='#0c1420';X.lineWidth=7;X.lineCap='round';X.lineJoin='round';X.beginPath();
 if(kind==='hjerte'){X.moveTo(0,22);X.bezierCurveTo(-36,-2,-27,-30,-12,-27);X.bezierCurveTo(-5,-25,0,-18,0,-12);X.bezierCurveTo(0,-18,5,-25,12,-27);X.bezierCurveTo(27,-30,36,-2,0,22);X.fill()}
 else if(kind==='plus'){X.moveTo(-17,0);X.lineTo(17,0);X.moveTo(0,-17);X.lineTo(0,17);X.stroke()}
 else{X.moveTo(-26,-18);X.lineTo(26,-18);X.quadraticCurveTo(30,-18,30,-14);X.lineTo(30,8);X.quadraticCurveTo(30,12,26,12);X.lineTo(-4,12);X.lineTo(-16,24);X.lineTo(-15,12);X.lineTo(-26,12);X.quadraticCurveTo(-30,12,-30,8);X.lineTo(-30,-14);X.quadraticCurveTo(-30,-18,-26,-18);X.stroke();
  X.beginPath();[-12,0,12].forEach(d=>{X.moveTo(d+3,-3);X.arc(d,-3,3,0,TAU)});X.fill()}X.restore()}
const OUT=[['hjerte','LIKE','hvis den ramte',HV[0]],['plus','FØLG','for mere',HV[1]],['boble','SKRIV','hvad du synes',HV[2]]];
function outro(t){if(t<HV[0]-.05)return;const g=X.createLinearGradient(0,1130,0,H);g.addColorStop(0,'rgba(3,6,12,0)');g.addColorStop(.35,`rgba(3,6,12,${.55*lin(t,HV[0]-.05,HV[0]+.3)})`);g.addColorStop(1,`rgba(3,6,12,${.75*lin(t,HV[0]-.05,HV[0]+.3)})`);X.fillStyle=g;X.fillRect(0,1130,W,H-1130);
 OUT.forEach(([k,a,b,t0],i)=>{if(t<t0-.03)return;const y=1290+i*128,age=t-t0+.03;icon(k,160,y,age);const f=Math.floor(age*30),sc=[1.3,1.12,1.04][f]??1;X.save();X.translate(240,y);X.scale(sc,sc);X.textBaseline='middle';
  X.font='96px Anton';X.fillStyle=GOLDP;X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=16*SC;X.shadowOffsetY=5*SC;X.fillText(a,0,6);const w=X.measureText(a).width;X.font='italic 700 52px Play7';X.fillStyle='#f2eee6';X.fillText(b,w+24,8);X.restore()});
 if(t>=HV[3]-.03){const age=t-HV[3]+.03,a=cl(age/.12);X.save();X.globalAlpha=a;X.font='italic 700 50px Play7';X.textAlign='center';X.fillStyle='#f6aa90';X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=14*SC;X.fillText('og ønsk det næste nummer',540,1690+12*(1-eo(cl(age/.2))));X.restore()}}

// ================= scene-elementer =================
// --- drømmebilen (Lamborghini-agtig kile, gul) – ingen logo, tegnet i vores stil ---
// designkoordinater: jorden y=0, længde 1000, næse mod højre. Lokalt: (x-500, y+140)
const CARD=(()=>{const P0=[[8,-62],[2,-118],[0,-168],[22,-196],[90,-212],[250,-238],[390,-262],[455,-272],[520,-268],[600,-240],[690,-212],[790,-206],[880,-186],[950,-150],[1004,-100],[998,-74],[960,-58],[898,-52]];
 for(let i=1;i<=13;i++){const a=i/14*PI;P0.push([790+108*Math.cos(a),-86-108*Math.sin(a)])}P0.push([682,-44],[322,-44]);for(let i=1;i<=13;i++){const a=i/14*PI;P0.push([210+112*Math.cos(a),-90-112*Math.sin(a)])}P0.push([98,-48],[40,-50]);return P0})();
const CAROUT=FIN.resample(CARD.map(p=>[p[0]-500,p[1]+140]),180);
const CLOUDOUT=(()=>{const p=[];for(let i=0;i<180;i++){const a=PI+i/180*TAU,r=1+.16*Math.sin(a*5+1)+.08*Math.sin(a*9);p.push([Math.cos(a)*430*r,Math.sin(a)*150*r*(Math.sin(a)<0?1.25:.6)])}return p})();
function carShape(pts){X.beginPath();pts.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1]));X.closePath()}
function dreamCar(t){const t0=6.0,tl=WT(3,7),k=eio(lin(t,t0+.35,tl+.05)),alive=t>t0&&t<10.75;if(!alive)return;
 const fade=1-lin(t,10.35,10.75),x=lerp(250,700,eio(lin(t,6.2,10.4))),y=650+Math.sin(t*2.2)*8-lin(t,8,10.4)*30,s=.44+.04*lin(t,6.2,10.4);
 X.save();X.globalAlpha=fade*cl((t-t0)/.35);X.translate(x,y);X.scale(s,s);const pts=FIN.morph(CLOUDOUT,CAROUT.slice(),k);
 // sky -> bil
 X.shadowColor=`rgba(255,150,120,${.5*(1-k)+.35})`;X.shadowBlur=40*SC;if(k>.6){X.save();X.shadowColor='transparent';X.fillStyle=`rgba(255,190,150,${.18*k})`;X.beginPath();X.ellipse(0,150,520,26,0,0,TAU);X.fill();X.restore()}
 const g=X.createLinearGradient(0,-170,0,110);g.addColorStop(0,rgba(mixc(PL.cl,[255,222,80],k)));g.addColorStop(.55,rgba(mixc(PL.cs,[242,176,16],k)));g.addColorStop(1,rgba(mixc(PL.cs,[150,96,8],k)));X.fillStyle=g;carShape(pts);X.fill();X.shadowColor='transparent';
 if(k>.85){const a=lin(k,.85,1);X.globalAlpha*=a;
  X.save();X.translate(-500,140);
  // ruder (sideglas) og refleks
  X.fillStyle='#0c121c';X.beginPath();X.moveTo(440,-252);X.lineTo(520,-258);X.lineTo(636,-222);X.lineTo(560,-206);X.lineTo(436,-208);X.closePath();X.fill();
  const rg=X.createLinearGradient(440,-258,640,-205);rg.addColorStop(0,'rgba(255,180,150,.4)');rg.addColorStop(.6,'rgba(255,180,150,0)');X.fillStyle=rg;X.fill();
  // stort sideindtag + dørlinjer
  X.fillStyle='#17100a';X.beginPath();X.moveTo(330,-196);X.lineTo(424,-214);X.lineTo(408,-124);X.lineTo(316,-114);X.closePath();X.fill();
  X.strokeStyle='rgba(110,70,0,.6)';X.lineWidth=3;X.beginPath();X.moveTo(690,-204);X.lineTo(664,-56);X.moveTo(432,-206);X.lineTo(420,-58);X.moveTo(98,-150);X.lineTo(330,-150);X.stroke();
  // skulder-glans og himmel-rim langs taglinjen
  X.strokeStyle='rgba(255,248,205,.85)';X.lineWidth=4;X.beginPath();X.moveTo(120,-178);X.quadraticCurveTo(520,-214,960,-140);X.stroke();
  X.strokeStyle=rgba(PL.rim,.85);X.lineWidth=5;X.beginPath();X.moveTo(22,-196);X.lineTo(250,-238);X.lineTo(455,-272);X.lineTo(600,-240);X.lineTo(790,-206);X.lineTo(950,-150);X.stroke();
  // baglygte + Y-forlygte
  X.fillStyle='#ff3b2e';X.fillRect(0,-162,30,10);
  X.fillStyle='#fffbe8';X.beginPath();X.moveTo(918,-164);X.lineTo(980,-128);X.lineTo(992,-112);X.lineTo(930,-146);X.closePath();X.fill();
  const on=lin(t,tl,tl+.12);if(on>0){glow(990,-118,240,[255,240,200],.9*on);glow(990,-118,60,[255,255,255],1*on);X.save();X.globalCompositeOperation='lighter';const sg2=X.createLinearGradient(990,-118,1700,-80);sg2.addColorStop(0,`rgba(255,240,200,${.45*on})`);sg2.addColorStop(1,'rgba(255,240,200,0)');X.fillStyle=sg2;X.beginPath();X.moveTo(990,-128);X.lineTo(1700,-260);X.lineTo(1700,60);X.closePath();X.fill();X.restore()}
  // hjul
  const rot=t*14;for(const[wx,wy,wr]of[[790,-86,86],[210,-90,90]]){X.fillStyle='#08080b';X.beginPath();X.arc(wx,wy,wr,0,TAU);X.fill();X.fillStyle='#3c4048';X.beginPath();X.arc(wx,wy,wr*.66,0,TAU);X.fill();X.strokeStyle='#c9ced6';X.lineWidth=8;X.lineCap='round';
   for(let i=0;i<5;i++){const a=rot+i*TAU/5;X.beginPath();X.moveTo(wx,wy);X.lineTo(wx+Math.cos(a)*wr*.6,wy+Math.sin(a)*wr*.6);X.moveTo(wx+Math.cos(a)*wr*.3,wy+Math.sin(a)*wr*.3);X.lineTo(wx+Math.cos(a+.4)*wr*.6,wy+Math.sin(a+.4)*wr*.6);X.stroke()}
   X.fillStyle='#d8a412';X.beginPath();X.arc(wx,wy,9,0,TAU);X.fill();X.fillStyle='#b8231a';X.fillRect(wx+wr*.3,wy-wr*.5,10,20)}
  X.restore();
  // fartstriber
  X.strokeStyle=`rgba(255,220,170,${.35*a})`;X.lineWidth=5;for(let i=0;i<5;i++){const yy=-110+i*45,l=180+((i*97+t*600)%160);X.beginPath();X.moveTo(-520-l,yy);X.lineTo(-520,yy);X.stroke()}}
 X.restore();if(t>tl-.02&&t<tl+.1)SHKA(tl,10)}
// --- pengesedler (stiliseret, aldrig en printbar kopi) ---
let NOTE=null;
function makeNote(){const w=360,h=180,c=mk(w,h),x=c.getContext('2d');const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#c86a4e');g.addColorStop(.5,'#e7a07c');g.addColorStop(1,'#b65a44');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.strokeStyle='rgba(255,230,210,.35)';x.lineWidth=1;for(let i=0;i<14;i++){x.beginPath();for(let k=0;k<=60;k++){const xx=k/60*w,yy=h*.5+Math.sin(k*.4+i*.7)*(20+i*3);k?x.lineTo(xx,yy):x.moveTo(xx,yy)}x.stroke()}
 x.strokeStyle='rgba(90,30,20,.55)';x.lineWidth=2.5;x.beginPath();x.arc(250,h+20,120,PI*1.1,PI*1.9);x.stroke();x.beginPath();x.arc(250,h+20,95,PI*1.1,PI*1.9);x.stroke();for(let i=0;i<9;i++){const a=PI*1.12+i*.09;x.beginPath();x.moveTo(250+Math.cos(a)*95,h+20+Math.sin(a)*95);x.lineTo(250+Math.cos(a)*120,h+20+Math.sin(a)*120);x.stroke()}
 x.fillStyle='rgba(70,20,14,.85)';x.font='bold 54px Anton, sans-serif';x.fillText('1000',22,66);x.font='16px Anton, sans-serif';x.fillText('KRONER',26,88);x.strokeStyle='rgba(70,20,14,.6)';x.lineWidth=4;x.strokeRect(6,6,w-12,h-12);NOTE=c}
const NOTES=(()=>{const r=R(1000),a=[];for(let i=0;i<46;i++)a.push({x0:520+(r()-.5)*260,t0:10.38+r()*1.3,vx:(r()-.5)*240,sw:r()*TAU,sp:2+r()*3,z:.55+r()*.9,fl:r()*TAU,fs:4+r()*7,land:1450+r()*330,burn:12.25+r()*1.1+(i%5)*.03});return a})();
let EMB=[];
function notes(t){if(t<10.36||t>14.4)return;for(const n of NOTES){const u=t-n.t0;if(u<0)continue;const fallY=lerp(620,n.land,1-Math.exp(-u*1.25)),x=n.x0+n.vx*Math.min(u,2.2)*.5+Math.sin(u*n.sp+n.sw)*70*(fallY<n.land-20?1:0),y=fallY;
 const bu=lin(t,n.burn,n.burn+.75);if(bu>=1)continue;const fl=Math.cos(u*n.fs+n.fl)*(y<n.land-10?1:.15)+(y>=n.land-10?.3:0),ro=Math.sin(u*1.7+n.sw)*.8*(y<n.land-10?1:.2)+n.sw*.2,w=150*n.z;
 X.save();X.translate(x,y);X.rotate(ro);X.scale(1,Math.max(.12,Math.abs(fl)));X.globalAlpha=1-lin(bu,.55,1);X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=10*SC;X.shadowOffsetY=8*SC;X.drawImage(NOTE,-w/2,-w/4,w,w/2);X.shadowColor='transparent';
 if(fl<0){X.fillStyle='rgba(90,30,20,.35)';X.fillRect(-w/2,-w/4,w,w/2)}
 if(bu>0){const cx=-w/2+w*bu*1.3;X.fillStyle='rgba(20,8,4,.92)';X.fillRect(-w/2,-w/4,Math.max(0,cx+w/2-6),w/2);const g=X.createLinearGradient(cx-26,0,cx+10,0);g.addColorStop(0,'rgba(255,120,30,0)');g.addColorStop(.6,'rgba(255,170,60,.95)');g.addColorStop(1,'rgba(255,240,180,0)');X.fillStyle=g;X.fillRect(cx-26,-w/4,36,w/2)}
 X.restore();if(bu>0&&bu<1)glow(x,y,70*n.z,[255,130,40],.35*(1-bu))}
 // gløder og røg (ingen kilde, ingen stoffer)
 const r=R(91);for(let i=0;i<70;i++){const ts=12.3+r()*1.6,u=t-ts;if(u<0||u>2.2)continue;const x=380+r()*320+Math.sin(u*3+i)*30,y=1600-r()*200-u*(220+r()*260);glow(x,y,10+r()*10,[255,150,60],.8*(1-u/2.2));X.fillStyle=`rgba(255,220,150,${.9*(1-u/2.2)})`;X.fillRect(x-1.5,y-1.5,3,3)}
 smoke(t,12.4,14.7,540,1620)}
function smoke(t,ta,tb,x0,y0){if(t<ta)return;const r=R(55);for(let i=0;i<26;i++){const ts=ta+r()*(tb-ta-.6),u=t-ts;if(u<0||u>2.6)continue;const x=x0+(r()-.5)*360+Math.sin(u*1.3+i)*40*u,y=y0-u*(260+r()*200),rr=60+u*120+r()*40,a=.22*Math.sin(PI*cl(u/2.6));
 const g=X.createRadialGradient(x,y,0,x,y,rr);g.addColorStop(0,rgba(mixc([150,150,160],PL.cl,.3),a));g.addColorStop(1,rgba([120,120,130],0));X.fillStyle=g;X.fillRect(x-rr,y-rr,2*rr,2*rr)}}
// --- lydringe (fløjt) ---
function rings(x,y,t,t0,t1,big,dir=1){if(t<t0)return;for(let i=0;i<14;i++){const ts=t0+i*.16,u=t-ts;if(u<0||u>.9||ts>t1)continue;const r=30+u*380,a=(1-u/.9)*.85;X.strokeStyle=`rgba(246,214,128,${a})`;X.lineWidth=7*(1-u/.9)+1.5;X.beginPath();X.arc(x,y,r,dir>0?-.75:PI-.75,dir>0?.75:PI+.75);X.stroke()}
 if(t>=big){const u=t-big;if(u<.8){const r=40+u*900,a=1-u/.8;X.strokeStyle=`rgba(255,226,140,${a})`;X.lineWidth=16*a+2;X.beginPath();X.arc(x,y,r,0,TAU);X.stroke();glow(x,y,300,[255,220,140],.5*a)}}}
// --- lyskegle (helikopter/søgelys) ---
function cone(sx,sy,tx,ty,w,a,col=[205,222,255]){X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(sx,sy,tx,ty);g.addColorStop(0,rgba(col,a*.9));g.addColorStop(1,rgba(col,a*.25));X.fillStyle=g;const ang=Math.atan2(ty-sy,tx-sx),nx=-Math.sin(ang),ny=Math.cos(ang);
 X.beginPath();X.moveTo(sx+nx*8,sy+ny*8);X.lineTo(tx+nx*w,ty+ny*w);X.lineTo(tx-nx*w,ty-ny*w);X.lineTo(sx-nx*8,sy-ny*8);X.closePath();X.fill();const pg=X.createRadialGradient(tx,ty,0,tx,ty,w*1.3);pg.addColorStop(0,rgba(col,a));pg.addColorStop(1,rgba(col,0));X.fillStyle=pg;X.beginPath();X.ellipse(tx,ty,w*1.3,w*.55,0,0,TAU);X.fill();X.restore()}
// --- coveret ---
let COV=null,GLD=null,COVBG=null,GLT=null,GLTX=null;
function makeCoverBG(){const c=mk(W*SC/4,H*SC/4),x=c.getContext('2d');x.filter=`blur(${Math.max(2,22*SC/4)}px) brightness(.42) saturate(1.25)`;x.drawImage(COV,0,0,720,420,-(H*1.5-W)/2*SC/4,0,H*1.5*SC/4,H*SC/4);COVBG=c;GLT=mk(720,720);GLTX=GLT.getContext('2d')}
function coverLayer(t,a,push){if(a<=0)return;X.save();X.globalAlpha=a;X.drawImage(COVBG,0,0,W,H);const z=push,cx=540,cy=820;X.translate(cx,cy);X.scale(z,z);X.translate(-cx,-cy);
 X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=40*SC;X.drawImage(COV,0,420,1080,1080);X.shadowColor='transparent';const ka=lin(t,1.22,1.42);if(ka>0&&COV2){const ga=X.globalAlpha;X.globalAlpha=ga*ka;X.drawImage(COV2,0,420,1080,1080);X.globalAlpha=ga}
 // glimt der løber hen over bladguldet
 const gx=lerp(-300,1100,lin(t,.15,1.35));GLTX.globalCompositeOperation='copy';GLTX.drawImage(GLD,0,0);GLTX.globalCompositeOperation='source-in';const g=GLTX.createLinearGradient(gx-120,0,gx+120,240);g.addColorStop(0,'rgba(255,250,220,0)');g.addColorStop(.5,'rgba(255,250,225,.95)');g.addColorStop(1,'rgba(255,250,220,0)');GLTX.fillStyle=g;GLTX.fillRect(0,0,720,720);
 X.globalCompositeOperation='lighter';X.drawImage(GLT,0,420,1080,1080);X.restore()}
function makeCov2(){const c=mk(720,720),x=c.getContext('2d');x.drawImage(COV,0,0);const m=mk(720,720),mx=m.getContext('2d');mx.filter='blur(5px)';for(let i=0;i<5;i++)mx.drawImage(GLD,0,0);
 const h=mk(720,720),hx=h.getContext('2d');hx.drawImage(COV,0,0);hx.globalCompositeOperation='destination-out';hx.drawImage(m,0,0);hx.drawImage(m,0,0);
 const b=mk(720,720),bx=b.getContext('2d');bx.filter='blur(18px)';for(let i=0;i<6;i++)bx.drawImage(h,0,0);bx.filter='none';bx.globalCompositeOperation='destination-in';bx.drawImage(m,0,0);x.drawImage(b,0,0);COV2=c}
function goldFly(t,push){const k=lin(t,1.25,2.15);if(k<=0||k>=1)return;const z=1+eio(k)*3.4;X.save();X.globalAlpha=1-eio(k);X.translate(540,820);X.scale(push,push);X.translate(-540,-820);X.translate(540,780);X.scale(z,z);X.translate(-540,-780);X.drawImage(GLD,0,420,1080,1080);X.restore()}
function coverTitle(t){const k=lin(t,53.55,54.15);if(k<=0)return;const a=eo(k);X.save();X.globalAlpha=a;X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=22*SC;X.shadowOffsetY=8*SC;
 const z=lerp(1.25,1,eo(k));X.translate(540,700);X.scale(z,z);X.translate(-540,-700);
 X.drawImage(GLD,220,185,280,185,540-280*.8,560,280*1.6,185*1.6);X.drawImage(GLD,280,375,160,95,540-160*1.1,850,160*2.2,95*2.2);X.restore()}
function bokeh(t,a){if(a<=0)return;const fl=.85+.15*Math.sin(t*9);glow(780,1040,260,[255,40,50],.5*a*fl);glow(780,1040,90,[255,90,90],.35*a*fl);const bl=Math.floor(t*4.2)%2?1:.55;for(const x of[600,825]){glow(x,1305,120,[40,130,255],.7*a*bl);glow(x,1305,40,[150,210,255],.9*a*bl)}}

// ================= scener: hvad står i verden =================
function sceneItems(t,list){LW=[];WAVE=null;
 for(const[x,z]of LAMPS)lampItem(x,z,list);for(const[x,z,r]of TREES)treeItem(x,z,r,list);
 list.push(oboxItem(BENCH[0],.45,BENCH[1],1,.05,.25,0,mulc(PL.fac,1.3)));list.push(oboxItem(BENCH[0],.78,BENCH[1]-.3,1,.22,.04,0,mulc(PL.fac,1.15)));
 // gynge
 list.push({d:dist([12,1.5,14]),draw(){const a=P([10,0,14]),b=P([10,2.6,14]),c=P([14,2.6,14]),d=P([14,0,14]);if(!(a&&b&&c&&d))return;X.strokeStyle=rgba(fogc(mulc(PL.fac,.7),dist([12,1,14])));X.lineWidth=Math.max(1,FOC*.08/Math.max(1,toC([12,1,14])[2]));X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.lineTo(c[0],c[1]);X.lineTo(d[0],d[1]);X.stroke()}});
 // S2-S3: drengen på bænken
 if(t>5.2&&t<14.7)figItem([BENCH[0],1.0,BENCH[1]-.26],1.25,()=>{X.translate(0,330);X.save();X.beginPath();X.rect(-400,-1200,800,1200);X.clip();hoodBack();X.fill();X.restore()},list,{shadow:false,dz:.2});
 // S4-S5: to venner på tagkanten (N-blokken, y=18) – knuck på "bror", lanterne-glød på "varm indeni"
 if(t>14.6&&t<23.2){const lan=sst(20.55,21.7,t),fb=eio(lin(t,WT(5,3)-.3,WT(5,3)+.02))*(1-eio(lin(t,18.3,19.0))),bump=t>WT(5,3)?Math.exp(-(t-WT(5,3))*9)*Math.sin((t-WT(5,3))*30):0;
  for(const[sx,i]of[[-.56,0],[.56,1]]){const sd=i?-1:1;figItem([sx,18,26.15],1.32,()=>{X.translate(0,330);X.save();X.beginPath();X.rect(-420,-1300,840,1300);X.clip();hoodBack();X.fill();X.restore();
    if(fb>0){X.lineCap='round';X.lineJoin='round';const S=[sd*200,-430],T=[lerp(sd*170,sd*432,fb),lerp(-150,-780+18*bump,fb)],E=ik(S,T,190,180,sd>0?1:-1);sg(S,E,62);sg(E,T,54);X.beginPath();X.arc(T[0],T[1],40,0,TAU);X.fill()}},list,{shadow:false,
    fillFn:lan>0?()=>{const g=X.createRadialGradient(0,-600,10,0,-600,430);g.addColorStop(0,`rgba(255,228,165,${lan})`);g.addColorStop(.3,`rgba(255,152,70,${.88*lan})`);g.addColorStop(.72,`rgba(130,46,14,${.72*lan})`);g.addColorStop(1,`rgba(18,10,8,${.5*lan})`);return g}:null})}
  if(t>WT(5,7)-.05&&t<WT(5,7)+.5){const u=(t-WT(5,7)+.05)/.55,p=P([0,18+1.32*.37,26.15]);if(p)list.push({d:0,draw(){glow(p[0],p[1],160*(1-u)+40,[255,230,170],.9*(1-u))}})}
  if(t>20.4){WAVE=lerp(-42,42,lin(t,20.6,22.2))}}
 // S6-S7: børn langs muren, gulvspot, mor i vinduet
 if(t>23&&t<27.95){for(const[i,dz]of[[0,0],[1,-1.15]]){const z=KZ(t)+dz,ph=t*6.2+i*1.7;figItem([-24.5,0,z],1.2+i*.08,()=>{sideFig(Object.assign(walkPose(ph),{kid:1,hp:i===0&&t>26.4}))},list,{rx:-5,ry:-5,rim:[255,214,150],
   fillFn:()=>{const g=X.createLinearGradient(0,0,0,-1000);g.addColorStop(0,'#9a5a2c');g.addColorStop(.45,'#4a2a18');g.addColorStop(1,'#1c120c');return g}})}
  list.push(oboxItem(-22.6,.2,-1.8,.26,.2,.26,0,[30,30,34]))}
 // S8+: politibiler i gården
 if(t>27.8&&t<32.4){const k1=eo(lin(t,27.86,29.35)),k2=eo(lin(t,28.1,29.6));policeCar(-2.2,lerp(-80,-12,k1),-.32*k1,t,list);policeCar(3,lerp(-92,-19,k2),.38*k2,t+.13,list)}
 if(t>30&&t<32.4){ // altan på Ø-blokken + to børn der fløjter
  const bk=[];figItem([27.6,9,-.2],1.42,()=>{sideFig({kid:1,arms:[{mouth:1,s:1},[-.1,.3]],nod:-.08})},bk,{shadow:false,rx:-5,ry:-6,rim:[255,200,140]});
  figItem([27.6,9,1.05],1.36,()=>{sideFig({kid:1,arms:[[1.55,.12],[-.1,.3]],lean:.06})},bk,{shadow:false,rx:-5,ry:-6,rim:[255,200,140]});
  list.push({d:dist([27.97,10,.4])-.4,draw(){const a=P([27.97,9,-1.3]),b=P([27.97,9,2.1]),c=P([27.97,11.5,2.1]),d=P([27.97,11.5,-1.3]);
   if(a&&b&&c&&d){quad(a,b,c,d);const g=X.createLinearGradient(0,d[1],0,a[1]);g.addColorStop(0,'#ffd28a');g.addColorStop(1,'#ff9a48');X.fillStyle=g;X.fill();X.strokeStyle='rgba(40,24,14,.9)';X.lineWidth=5;X.stroke();
    const m=[(a[0]+c[0])/2,(a[1]+c[1])/2],mid=P([27.97,10.25,.4]);if(mid){X.beginPath();X.moveTo(mid[0],d[1]);X.lineTo(mid[0],a[1]);X.stroke()}glow(m[0],m[1],Math.abs(a[1]-d[1])*1.5,[255,170,90],.55)}
   const sl=[P([27.2,8.85,-1.9]),P([27.2,8.85,2.7]),P([28,8.85,2.7]),P([28,8.85,-1.9])];if(sl.every(Boolean)){quad(...sl);X.fillStyle='#141a24';X.fill()}
   bk.sort((u,v)=>v.d-u.d);for(const it of bk)it.draw();
   const r0=P([27.2,9,-1.9]),r1=P([27.2,9,2.7]),r2=P([27.2,9.95,2.7]),r3=P([27.2,9.95,-1.9]);if(r0&&r1&&r2&&r3){quad(r0,r1,r2,r3);X.fillStyle='rgba(20,30,46,.34)';X.fill();
    X.strokeStyle='#0c1018';X.lineWidth=Math.max(2,Math.abs(r3[1]-r0[1])*.06);for(let k=0;k<=24;k++){const z=lerp(-1.9,2.7,k/24),u=P([27.2,9,z]),v=P([27.2,9.95,z]);if(u&&v){X.beginPath();X.moveTo(u[0],u[1]);X.lineTo(v[0],v[1]);X.stroke()}}
    X.lineWidth*=2.4;X.beginPath();X.moveTo(r3[0],r3[1]);X.lineTo(r2[0],r2[1]);X.stroke();X.strokeStyle='rgba(255,190,120,.55)';X.lineWidth/=3;X.beginPath();X.moveTo(r3[0],r3[1]-2);X.lineTo(r2[0],r2[1]-2);X.stroke()}}});
  policeCar(-2.2,-12,-.32,t,list,.7);policeCar(3,-19,.38,t+.13,list,.7)}
 // S10: jagt (to løbere), politibil bagved
 if(t>32.2&&t<36.4){const x1=lerp(-18,8,lin(t,32.36,35.65));for(const[i,dx]of[[0,0],[1,-2.6]]){const ph=t*11.5+i*2.1;figItem([x1+dx-(i?.0:0),0,8+i*.8],1.8,()=>sideFig(runPose(ph)),list,{rx:-6,ry:-5})}
  policeCar(-31,7,PI/2,t,list,1.2);list.push({d:0,draw(){const on=((t*4.2)%1)<.5;const g=X.createRadialGradient(-120,1250,0,-120,1250,900);g.addColorStop(0,`rgba(60,120,255,${on?.55:.18})`);g.addColorStop(1,'rgba(60,120,255,0)');X.save();X.globalCompositeOperation='screen';X.fillStyle=g;X.fillRect(0,300,W,1620);X.restore()}})}
 // S11: luftfoto – biler i gården, små figurer der spreder sig
 if(t>36.3&&t<41){policeCar(-5,-12,.4,t,list);policeCar(6,-6,-.7,t+.2,list);
  list.push({d:1,draw(){const r=R(4);for(let i=0;i<8;i++){const a=r()*TAU,u=cl((t-36.6-r()*.6)/2.8),rr=2+u*(20+r()*10),wq=[Math.cos(a)*rr,0,Math.sin(a)*rr+2],p=P(wq);if(!p)continue;const zq=toC(wq)[2];if(zq<.5)continue;const s=FOC*.5/zq;X.fillStyle='rgba(0,0,0,.5)';X.beginPath();X.ellipse(p[0]+s*.3,p[1]+s*.3,s*.5,s*.4,0,0,TAU);X.fill();X.fillStyle='#05070d';X.beginPath();X.arc(p[0],p[1],s*.45,0,TAU);X.fill();X.strokeStyle=rgba(PL.rim,.6);X.lineWidth=1.5;X.beginPath();X.arc(p[0],p[1],s*.45,PI,TAU);X.stroke()}}})}
 // S12-S13: tag-løber, spring over kløften, gemmer sig bag trappehuset
 if(t>40.9&&t<45.1){let z,y=21,pose,ph=t*11;const tj=43.55;if(t<tj){z=lerp(-2,22,lin(t,41.05,tj));pose=runPose(ph)}else if(t<tj+.5){const u=lin(t,tj,tj+.5);z=lerp(22,26.6,u);y=lerp(21,18,u)+1.4*Math.sin(PI*u);pose={legs:[[1.25,.9],[-.85,.55]],arms:[[2.4,.3],[-1.1,.4]],lean:.35}}else{z=lerp(26.6,29.5,eo(lin(t,tj+.5,44.7)));y=18;pose=t<tj+.65?{legs:[[.9,1.9],[.5,1.6]],arms:[[1.2,.8],[.4,.9]],lean:.7}:runPose(ph,lin(t,44.7,44.4))}
  figItem([29.6,y,z],1.8,()=>{X.scale(-1,1);sideFig(pose)},list,{rx:6,ry:-6})}
 if(t>45&&t<48.9){figItem([21.7,18,28.6],1.8,()=>{X.scale(-1,1);sideFig({legs:[[1.45,2.55],[1.25,2.45]],arms:[[1.2,1.2],[.9,1.4]],lean:.85,nod:.3})},list,{shadow:false,rx:6,ry:-6});
  policeCar(-5,-12,.4,t,list,.8);policeCar(6,-6,-.7,t+.2,list,.8)}
 // S14-S16 + timelapse: politilys om natten
 if(t>48.8){const night=Math.max(0,PL.star-.2);if(night>.05){policeCar(-5,-12,.4,t,list,night);}}
}
// skærm-overlays i verdens-laget (følger kameraet)
function sceneOverlays(t){
 if(t>5.8&&t<10.8)dreamCar(t);
 if(t>10.3&&t<14.8){notes(t)}
 if(t>13.8&&t<15.4)smoke(t,13.9,15.0,540,1200);
 // S6: gulvspot på muren + skyggerne der vokser til de ældre
 if(t>23&&t<27.95){const L=[-22.6,.4,-1.8];const wz=Math.max(1,toC([-27.9,2.2,-1.2])[2]),wp=P([-27.9,2.2,-1.2]);if(wp){glow(wp[0],wp[1],FOC*6.5/wz,[255,190,120],.95);glow(wp[0],wp[1],FOC*3/wz,[255,214,160],.5)}
  const lp=P(L);if(lp){glow(lp[0],lp[1],90,[255,230,180],.95)}
  const mk2=sst(WT(7,7)-.35,WT(7,7)+.15,t);
  for(const[i,dz]of[[0,0],[1,-1.15]]){const z=KZ(t)+dz,h=1.2+i*.08,ph=t*6.2+i*1.7,s=(-27.9-L[0])/(-24.5-L[0]),fz=L[2]+(z-L[2])*s,fy=L[1]+(0-L[1])*s,hy=L[1]+(h-L[1])*s,f=P([-27.9,fy,fz]),hd=P([-27.9,hy*(1+.55*mk2),fz]);if(!f||!hd)continue;
   const sc=Math.abs(hd[1]-f[1])/1000;X.save();X.filter=`blur(${(3+4*mk2)*SC}px)`;X.translate(f[0],f[1]);X.scale(sc*(1+.25*mk2),sc);X.fillStyle='rgba(16,8,4,.82)';X.strokeStyle=X.fillStyle;const pz=walkPose(ph);if(mk2>.01){pz.kid=mk2<.5;pz.lean=.05;}else pz.kid=1;sideFig(pz);X.restore()}
  // mor i vinduet (2. sal) og lydbuer der preller af
  const tm=WT(8,0)-.2;if(t>tm-.8){const a=P([-27.92,6.9,3.3]),b=P([-27.92,6.9,4.8]),c=P([-27.92,8.5,4.8]),d=P([-27.92,8.5,3.3]);if(a&&b&&c&&d){X.save();quad(a,b,c,d);X.fillStyle='#ffc678';X.fill();X.clip();
    const cx=(a[0]+b[0]+c[0]+d[0])/4,cy=(a[1]+b[1]+c[1]+d[1])/4,s=Math.abs(c[1]-b[1])/150;glow(cx,cy-20*s,120*s,[255,240,200],.7);X.translate(cx,cy+75*s);X.scale(s,s);X.fillStyle='#1a0f08';
    X.beginPath();X.ellipse(0,-20,62,48,0,PI,TAU);X.lineTo(62,40);X.lineTo(-62,40);X.closePath();X.fill();X.beginPath();X.arc(0,-82,22,0,TAU);X.fill();X.beginPath();X.arc(10,-104,13,0,TAU);X.fill();
    const ar=sst(tm,tm+.25,t);X.lineWidth=16;X.lineCap='round';X.strokeStyle='#1a0f08';X.beginPath();X.moveTo(-40,-40);X.lineTo(-48+20*ar,-70-12*ar);X.lineTo(-22+6*ar,-84);X.stroke();X.restore();
    X.strokeStyle='rgba(120,80,40,.9)';X.lineWidth=3;quad(a,b,c,d);X.stroke();
    // lydbuer mod drengen
    const kz=KZ(t),kp=P([-24.5,1.15,kz]);if(kp&&t>tm){for(let i=0;i<7;i++){const ts=tm+i*.2,u=(t-ts)/.7;if(u<0||u>1.25)continue;const px=lerp(cx,kp[0],cl(u)),py=lerp(cy,kp[1],cl(u))-Math.sin(PI*cl(u))*60,sp=u>1?(u-1)*4:0;
     X.save();X.translate(px,py);X.rotate(Math.atan2(kp[1]-cy,kp[0]-cx)+sp*2);X.strokeStyle=`rgba(255,214,150,${.85*(1-cl(u-1)*4)})`;X.lineWidth=5;for(let j=0;j<3;j++){X.beginPath();X.arc(-j*14,0,16+j*12,-.8,.8);X.stroke()}X.restore()}}}}}
 // S9: fløjteringe fra barnets mund
 if(t>30.6&&t<32.6){const m=P([27.6,10.14,-.32]);if(m){rings(m[0],m[1],t,WT(10,5)-.2,WT(10,7)+.2,WT(10,7),1)}if(t>=WT(10,7)&&t<WT(10,7)+.12)SHKA(WT(10,7),9)}
 // S10: lyskegle på "loven"
 if(t>35.05&&t<36.3){const k=lin(t,35.12,35.3),x1=lerp(-18,8,lin(t,32.36,35.65)),p=P([x1,0,8]);if(p)cone(660,-60,p[0],p[1]+10,150,.38*k*(1-lin(t,36,36.3)))}
 // S11: søgelys-cirkel på jorden
 if(t>36.4&&t<40.4){const cx=Math.sin((t-36.4)*.9)*14,cz=Math.cos((t-36.4)*.7)*8-2;pool([cx,0,cz],6.5,[210,226,255],.55*lin(t,36.5,36.9)*(1-lin(t,40,40.4)))}
 // S12-S13: helikopterens kegle
 if(t>41&&t<48.9){let p;if(t<45){const z=t<43.55?lerp(-2,22,lin(t,41.05,43.55)):lerp(22,29,lin(t,43.55,44.7));p=P([29.6,19.6,z+.6])}else{const u=(t-45)/3.4;p=P([lerp(-6,18,u),.2,lerp(-16,22,u)])}
  if(p)cone(t<45?160:880,-80,p[0],p[1],t<45?140:220,.3*(1-lin(t,47.6,48.4)))}
 // S13: solopgang -> guld-blitz ind i omkvædet
 if(t>46.2&&t<48.95){const hz=horizonY();if(hz){const u=eio(lin(t,46.4,48.6)),sx=420,sy=hz[1]+60-u*170;glow(sx,sy,520,[255,170,90],.55*u);X.fillStyle=`rgba(255,226,150,${u})`;X.beginPath();X.arc(sx,sy,70,0,TAU);X.fill();glow(sx,sy,160,[255,240,200],.8*u)}}
 // timelapse: sol/måne-bue pr. døgn
 if(t>HV[0]-.1&&t<53.35){const tm=((TOD-1)%4+4)%4,hz=horizonY();if(hz){const sa=tm>2.5||tm<.5?Math.sin(PI*(((tm+1.5)%4)/2)):0;if(tm>2.4||tm<.6){const u=((tm-2.4+4)%4)/2.2,sx=lerp(120,960,u),sy=hz[1]-Math.sin(PI*cl(u))*700;glow(sx,sy,300,[255,230,170],.6);X.fillStyle='rgba(255,240,200,1)';X.beginPath();X.arc(sx,sy,50,0,TAU);X.fill()}}}
 bokeh(t,(t>48.86?1:0)*(t<HV[0]-.06||t>53.3?1:.5)+(t<2.3?1-lin(t,1.5,2.3):0)*(t>1.2?1:0))}

// ================= rystelser + bob =================
const SHK=[[1.93,9],[WT(2,0),7],[WT(3,7),10],[WT(4,5),6],[WT(5,7),5],[29.0,9],[WT(9,6),8],[WT(11,9),8],[WT(12,7),7],[43.8,10],[48.86,12],[49.3,10],[53.6,12]];
const SHKD=[];function SHKA(t,a){}
const KEYT=[1.93,WT(3,7),WT(5,1),WT(5,3),29.0,WT(10,7),WT(11,9),43.8,48.86,49.3,...HV,53.6];

// ================= renderAt =================
let WLC,WLX,VIG,LIST=[];
function renderAt(t){t=Math.min(t,TOTAL-1e-3);TOD=todAt(t);PL=palAt(TOD);DAY=Math.floor((TOD-.5)/4);
 const c=camAt(t);setCam(c,t);
 // ---- verden i eget lag ----
 X=WLX;WLX.setTransform(SC,0,0,SC,0,0);WLX.globalAlpha=1;WLX.globalCompositeOperation='source-over';WLX.filter='none';WLX.shadowColor='transparent';
 if(t>1.2){sky(t);ground();LIST=[];sceneItems(t,LIST);for(const b of BOX){const cc=[(b.x0+b.x1)/2,(b.y0+b.y1)/2,(b.z0+b.z1)/2];if(dist(cc)>420)continue;boxFaces(b,LIST)}
  LIST.sort((a,b)=>b.d-a.d);for(const it of LIST)it.draw();
  // farvet lys fra politiet som skærm-lys
  for(const l of LW){const p=P(l.p);if(!p)continue;const zc=Math.max(1,toC(l.p)[2]);glow(p[0],p[1],FOC*l.r*.9/zc,l.col,l.a*.55)}
  sceneOverlays(t)}
 // ---- sammensæt med kamera-bob og drop-shake ----
 X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#05080d';M.fillRect(0,0,W*SC,H*SC);
 const b=FIN.bob(t,GRID,KEYT,.55),sh=FIN.shake(t,SHK),z=1.03*b.s;M.setTransform(SC,0,0,SC,0,0);M.translate(540+b.dx+sh.dx,960+b.dy+sh.dy);M.rotate(b.rot+sh.rot);M.scale(z,z);M.translate(-540,-960);
 if(t<2.25){const push=1+.09*eio(lin(t,0,1.64))+.6*ei(lin(t,1.3,2.2));coverLayer(t,1-eio(lin(t,1.35,2.05)),push);if(t>1.2){M.globalAlpha=eio(lin(t,1.35,2.05));M.drawImage(WLC,0,0,W,H);M.globalAlpha=1}goldFly(t,push)}
 else M.drawImage(WLC,0,0,W,H);
 // whip-pan-slør
 for(const[wt,dir]of[[27.62,1],[30.12,1],[32.36,-1]]){const u=lin(t,wt-.22,wt+.18);if(u>0&&u<1){const a=Math.sin(PI*u);M.save();M.globalAlpha=.16*a;for(let i=1;i<=5;i++)M.drawImage(WLC,dir*i*34*a,0,W,H);M.restore()}}
 // blitz ind i omkvædet (sol -> guld)
 {const u=lin(t,48.62,49.25);if(u>0&&u<1){M.fillStyle=`rgba(255,236,190,${Math.pow(Math.sin(PI*Math.min(1,u*1.6)),1.5)*.95})`;M.fillRect(-50,-50,W+100,H+100)}}
 // strobe på "riffler"
 if(t>WT(9,6)-.05&&t<WT(9,6)+.55){if(Math.floor(t*16)%2===0){M.fillStyle='rgba(80,130,255,.18)';M.fillRect(-50,-50,W+100,H+100)}}
 // ---- tekst ----
 M.setTransform(SC,0,0,SC,0,0);M.translate(b.dx*.6+sh.dx*.4,b.dy*.6+sh.dy*.4);
 SPLIT=t>WT(9,6)-.1&&t<WT(9,6)+1.2;if(SPLIT)LMASK=FIN.lumMask(WLC,70,120);
 drawLines(t,0);coverTitle(t);
 M.setTransform(SC,0,0,SC,0,0);outro(t);
 // ---- finish: grain, støv, vignet ----
 M.setTransform(1,0,0,1,0,0);FIN.grain(M,t,W*SC,H*SC,.06,.3,SC);FIN.dust(M,t,W*SC,H*SC,true,.6);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{}],['Play','fonts/playfair-display-latin-400-italic.woff2',{style:'italic'}],['Play7','fonts/playfair-display-latin-700-italic.woff2',{style:'italic'}]];
const fontsP=Promise.all(FONTS.map(([fam,src,desc])=>{const f=new FontFace(fam,`url(${BASE}${src})`,desc);document.fonts.add(f);return f.load().catch(()=>null)}));
const img=src=>new Promise((res,rej)=>{const im=new Image();im.onload=()=>res(im);im.onerror=()=>rej(new Error('kan ikke hente '+src));im.src=BASE+src});
const ready=Promise.all([fontsP,img(CFG.cover),img(CFG.guld)]).then(([,cv,gd])=>{COV=cv;GLD=gd;
 ZKIMG=mk(280,185);ZKIMG.getContext('2d').drawImage(GLD,220,185,280,185,0,0,280,185);
 WLC=mk(W*SC,H*SC);WLX=WLC.getContext('2d');TMP2=mk(CLW,CLH);TMP2X=TMP2.getContext('2d');makeClouds();makeGold();makeNote();POLT=makePolice();makeCoverBG();makeCov2();
 {const r=R(31);for(let i=0;i<260;i++)STARS.push([r()*2400,Math.pow(r(),.8),.3+r()*.7,r()<.15?2.4:1.4])}
 VIG=FIN.vig(W*SC,H*SC,{stops:[[0,1],[.4,1],[.66,.9],[.86,.74],[1,.62]]});layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.DramaScene=DramaScene})();
