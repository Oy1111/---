// BAIANA-SCENE — Gilli "Baiana" (55 s, 112,6 BPM). Én scene-fil til baiana.html (render.mjs) og Remotion (remotion/src/Baiana.tsx).
// Kræver fin.js (FIN), baiana-tekst.js (BAIANA_LY), baiana-mund.js (BAIANA_MUND) og baiana-foto.js (BAIANA_FOTO).
//   const sc=BaianaScene(canvas,{scale:1,base:''}); await sc.ready; sc.renderAt(t)
//
// Idé: "et levende oliemaleri". Albumcoveret er et ekspressivt maleri af en karnevalsdanser med fjerkrone.
// Hele videoen males med penselstrøg i coverets farver (gul, rød, grøn, blå, orange på mørkt lærred):
//  • intro: lærredet males frem strøg for strøg, og maleriet (coveret) kommer frem gennem strøgene. Danseren synger det portugisiske.
//  • drop: Gilli (rigtige fotos fra hans officielle "Tidligt Op"-video, klippet fri og malet over) springer ind som klistermærke.
//    Hans mund bevæger sig med vokalen (kæbe-forskydning styret af vokal-stemmens styrke), og hver linje får sit eget malede motiv.
//  • omkvæd: Gilli får coverets fjerkrone af penselstrøg bag hovedet ("han bliver selv baianaen").
//  • break: strøg maler coveret tilbage, danseren synger "Boa noite…", outro LIKE/FØLG/SKRIV og titlen.
// Våben og stoffer tegnes ALDRIG. "Strapped up" = sikkerhedssele, "røveri" = fest-hænder. Ingen logoer, handles eller watermarks.
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,sst=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)};
const bk=(x,s=1.7)=>1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2);
function hash2(x,y){let h=(Math.imul(x|0,374761393)+Math.imul(y|0,668265263))|0;h=Math.imul(h^(h>>>13),1274126177);return ((h^(h>>>16))>>>0)/4294967296}
function vn(x,y){const xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi,u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf),a=hash2(xi,yi),b=hash2(xi+1,yi),c=hash2(xi,yi+1),d=hash2(xi+1,yi+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
const rgba=(c,a=1)=>`rgba(${c[0]|0},${c[1]|0},${c[2]|0},${a})`;

function BaianaScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'',CFG=Object.assign({cover:'assets/cover.jpg',a:'assets/gilli_a.webp',b:'assets/gilli_b.webp',c:'assets/gilli_c.webp'},opt.cfg||{});
const W=1080,H=1920,BPM=112.648,BEAT=60/BPM,B0=.21,GRID=BEAT/2,TOTAL=55,DROP=9.265,BRK=44.26;
const LY=window.BAIANA_LY||[],FOTO=window.BAIANA_FOTO||{},MO=window.BAIANA_MUND||{rate:100,open:[]};
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');let X=M;
const R=FIN.R,mk=FIN.mk;
const bph=t=>(((t-B0)%BEAT)+BEAT)%BEAT;
const BT=k=>B0+k*BEAT;
const WT=(li,wi)=>LY[li]&&LY[li].w[wi]?LY[li].w[wi][1]:0;
const HV=[BT(95),BT(96),BT(97),BT(98)],TITLE=BT(100);

// ================= coverets palet =================
const PC={Y:[247,208,48],y:[252,234,140],O:[243,124,34],R:[214,30,38],P:[240,148,165],G:[34,156,72],g:[130,204,92],B:[34,106,208],C:[78,184,224],K:[20,13,20],W:[244,232,208],S:[232,168,128],N:[38,32,82],D:[66,22,32]};

// ================= oliemaling: penselstrøg som sprites (bristle-tekstur, impasto-kam, tør ende) =================
const NS=6,SW=512,SH=128;const SPR={};
function makeStrokes(){const LUM=[],ALP=[];
 for(let s=0;s<NS;s++){const r=R(900+s*131),ra=new Float32Array(SH),rb=new Float32Array(SH);for(let y=0;y<SH;y++){ra[y]=r();rb[y]=r()}
  const rs=new Float32Array(SH);for(let y=0;y<SH;y++)rs[y]=(ra[y]*2+(ra[y-1]??ra[y])+(ra[y+1]??ra[y]))/4;
  const ph=r()*10,amp=2+r()*7,endS=.6+r()*.22,st=.04+r()*.05,thin=.12+r()*.2;
  const lum=new Float32Array(SW*SH),alp=new Float32Array(SW*SH);
  for(let x=0;x<SW;x++){const u=x/SW;let prof=sst(0,st,u)*(1-thin*u);if(u>endS)prof*=1-.5*(u-endS)/(1-endS);
   const hw=SH*.42*prof*(1+.07*Math.sin(u*8+ph)+.04*Math.sin(u*23+ph*2)),cy=SH/2+amp*Math.sin(u*2.6+ph);
   const dry=u>endS*.85?(u-endS*.85)/(1-endS*.85):0;
   for(let y=0;y<SH;y++){const dy=(y-cy)/Math.max(hw,.01),ad=Math.abs(dy);if(ad>1.08)continue;
    let a=cl((1-ad)*hw/1.4);
    if(dry>0&&rb[y]<dry*1.05+.25*vn(x/18,y*.7)-.14)a=0;
    if(ad>.8&&rb[y]<.3+.2*vn(x/9,y))a*=.4; // flossede kanter
    let L=.5+.45*rs[y]+.25*(vn(x/34+y*.37,y*.21)-.5);
    if(dy<-.55&&dy>-.92)L+=.22*(1-Math.abs(dy+.73)/.19);
    if(dy>.62)L-=.25*(dy-.62)/.4;
    L+=.12*sst(.03,0,u);
    lum[y*SW+x]=L;alp[y*SW+x]=a}}
  LUM.push(lum);ALP.push(alp)}
 for(const key in PC){SPR[key]=[];const c=PC[key];
  for(let s=0;s<NS;s++){const cv=mk(SW,SH),x=cv.getContext('2d'),d=x.createImageData(SW,SH),L=LUM[s],A=ALP[s];
   for(let i=0;i<SW*SH;i++){if(A[i]<=0)continue;const l=L[i],m=.55+.55*l,hi=Math.max(0,l-.85)*.9;
    d.data[i*4]=cl(c[0]*m+255*hi,0,255);d.data[i*4+1]=cl(c[1]*m+255*hi,0,255);d.data[i*4+2]=cl(c[2]*m+255*hi,0,255);d.data[i*4+3]=A[i]*255}
   x.putImageData(d,0,0);SPR[key].push(cv)}}}
function stk(x0,y0,x1,y1,wd,c,sh,k=1,a=1,ctx){ctx=ctx||X;if(k<=0||a<=0)return;const L=Math.hypot(x1-x0,y1-y0);if(L<1)return;const sp=SPR[c][((sh%NS)+NS)%NS];k=Math.min(1,k);
 ctx.save();if(a<1)ctx.globalAlpha*=a;ctx.translate(x0,y0);ctx.rotate(Math.atan2(y1-y0,x1-x0));ctx.drawImage(sp,0,0,Math.max(1,SW*k),SH,0,-wd/2,L*k,wd);ctx.restore()}
const stkA=(cx,cy,an,L,wd,c,sh,k,a,ctx)=>stk(cx-Math.cos(an)*L/2,cy-Math.sin(an)*L/2,cx+Math.cos(an)*L/2,cy+Math.sin(an)*L/2,wd,c,sh,k,a,ctx);

// ================= lærred: mørk undermaling + lærredsvævning =================
let BG=null,WEAVE=null;
function makeBG(){const c=mk(W*SC,H*SC),x=c.getContext('2d');x.setTransform(SC,0,0,SC,0,0);x.fillStyle='#140e17';x.fillRect(0,0,W,H);
 const r=R(4242),cols=['D','N','K','K','D','N','K'];for(let i=0;i<54;i++)stkA(r()*W,r()*H,(r()-.5)*1.7,420+r()*700,170+r()*260,cols[i%7],i,1,.5+r()*.4,x);
 BG=c;
 const s=96,w=mk(s,s),wx=w.getContext('2d'),d=wx.createImageData(s,s),rr=R(77);
 for(let y=0;y<s;y++)for(let xx=0;xx<s;xx++){const th=(Math.sin(xx*PI/2)*.5+.5)*(y%3===0?.6:1),tv=(Math.sin(y*PI/2)*.5+.5)*(xx%3===0?.6:1);const v=128+(th-tv)*34+(rr()-.5)*26;const i=(y*s+xx)*4;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}
 wx.putImageData(d,0,0);WEAVE=w}

// ================= fotos: klistermærke med malet papirkant + bagt skygge =================
const PAD=60,ST={},JAW={};
function mkSticker(img){const w=img.width+2*PAD,h=img.height+2*PAD;
 const sil=mk(w,h),sx=sil.getContext('2d');sx.drawImage(img,PAD,PAD);sx.globalCompositeOperation='source-in';sx.fillStyle='#f3e6cc';sx.fillRect(0,0,w,h);
 const out=mk(w,h),ox=out.getContext('2d');for(let i=0;i<30;i++){const a=i/30*TAU,r=11+3.5*Math.sin(a*5+1)+2*Math.sin(a*11);ox.drawImage(sil,Math.cos(a)*r,Math.sin(a)*r)}ox.drawImage(sil,0,0);
 const sh=mk(w,h),hx=sh.getContext('2d');hx.drawImage(out,0,0);hx.globalCompositeOperation='source-in';hx.fillStyle='rgba(6,3,8,.62)';hx.fillRect(0,0,w,h);
 const st=mk(w,h),tx=st.getContext('2d');tx.filter='blur(16px)';tx.drawImage(sh,12,22);tx.filter='none';tx.drawImage(out,0,0);
 // let papir-tekstur på kanten
 tx.globalCompositeOperation='source-atop';const rr=R(5);for(let i=0;i<500;i++){tx.fillStyle=`rgba(${rr()<.5?255:120},${rr()<.5?240:100},${rr()<.5?220:90},${.05+rr()*.08})`;tx.fillRect(rr()*w,rr()*h,2+rr()*5,2+rr()*5)}
 tx.globalCompositeOperation='source-over';tx.drawImage(img,PAD,PAD);return st}
// kæbe-sprite: billedet drejet så mundlinjen er vandret (mund i (XW,0), kæben nedad)
function mkJaw(P,src,pad){const l=Math.hypot(P.dir[0],P.dir[1]),D=[P.dir[0]/l,P.dir[1]/l],T=[D[1],-D[0]];
 const M0=[P.mouth[0]+pad,P.mouth[1]+pad];const cd=P.chin?Math.max(P.mw*1.2,(P.chin[0]-P.mouth[0])*D[0]+(P.chin[1]-P.mouth[1])*D[1]):P.mw*1.65;
 const XW=Math.ceil(P.mw*1.3),YB=Math.ceil(cd*1.8);const c=mk(2*XW,YB),x=c.getContext('2d');
 x.setTransform(T[0],D[0],T[1],D[1],XW-(M0[0]*T[0]+M0[1]*T[1]),-(M0[0]*D[0]+M0[1]*D[1]));x.drawImage(src,0,0);
 return{c,XW,YB,cd,M0,ang:Math.atan2(T[1],T[0]),P,zs:1}}
// mund-sync: mørkt mundhule-lag + kæben skubbes ned i smalle strimler (mest i midten, 0 i mundvigene)
function mouthPatch(J,o){if(!J)return;const P=J.P,d=o*P.open;if(d<.5)return;const{XW,YB,cd}=J,mw=P.mw,wf=u=>{const q=u/(mw*1.12);return q*q>=1?0:Math.pow(1-q*q,.75)};
 X.save();X.translate(J.M0[0],J.M0[1]);X.rotate(J.ang);
 const N=24;X.beginPath();for(let i=0;i<=N;i++){const u=-mw*1.12+2*mw*1.12*i/N;X.lineTo(u,-.06*wf(u)*d)}for(let i=N;i>=0;i--){const u=-mw*1.12+2*mw*1.12*i/N;X.lineTo(u,wf(u)*d+1.5)}X.closePath();
 const g=X.createLinearGradient(0,0,0,d+2);g.addColorStop(0,'#3a1411');g.addColorStop(.45,'#1d0807');g.addColorStop(1,'#4a1a17');
 X.save();X.filter=`blur(${(1.3*SC*J.zs).toFixed(2)}px)`;X.fillStyle=g;X.fill();X.restore();
 X.save();X.clip();X.filter=`blur(${(1.6*SC*J.zs).toFixed(2)}px)`;X.fillStyle=`rgba(232,220,204,${.38*cl(d/(P.open*.4))})`;X.beginPath();X.ellipse(0,-.8,mw*.5,Math.min(d*.24,P.open*.18),0,0,TAU);X.fill();
 X.fillStyle='rgba(150,56,58,.45)';X.beginPath();X.ellipse(0,d*1.05,mw*.55,d*.32,0,0,TAU);X.fill();X.restore();
 const sw=Math.max(.8,mw/30);for(let u=-XW;u<XW;u+=sw){const s=wf(u+sw/2)*d;if(s<.15)continue;const sx=u+XW;
  X.drawImage(J.c,sx,0,sw,cd,u,s,sw+.6,cd-.1*s);X.drawImage(J.c,sx,cd,sw,YB-cd,u,cd+.9*s,sw+.6,YB-cd-.9*s)}
 X.restore()}
// mund-åbning fra vokal-envelope, kun inde i de rigtige sektioners linjer ('g' = Gilli rapper, 'd' = danseren synger)
function mv(t){const a=MO.open,i=t*MO.rate,i0=Math.floor(i),k=i-i0;const v0=a[i0]||0,v1=a[i0+1]||0;return v0+(v1-v0)*k}
function mouthOpen(t,who){const v=Math.max(mv(t),mv(t-.03)*.9);let o=Math.pow(cl((v-.16)/.64),.85),g=0;
 for(const L of LY){const isG=L.sec[0]==='v'||L.sec[0]==='h';if((who==='g')!==isG)continue;g=Math.max(g,lin(t,L.t0-.12,L.t0-.02)*(1-lin(t,L.t1+.05,L.t1+.22)))}return o*g}

// ================= coveret (maleriet) =================
let COV=null,MC=null,MX=null,TMP=null,TX=null,WLC=null,WLX=null,VIG=null;
const CM=[372,285];
function coverFrame(t){let s,x=560,y=760;
 if(t<DROP){s=2.85+.3*eio(lin(t,0,8.2));const k=ei(lin(t,8.15,9.26));s*=1+1.5*k;y=lerp(760,880,k);x=lerp(560,540,k)}
 else{const k=eio(lin(t,BRK,48.9));s=lerp(4.4,2.8,k);y=lerp(860,760,k);x=lerp(540,560,k);const k2=eio(lin(t,49.2,55));s*=1+.07*k2;x+=10*Math.sin(t*.6)}
 return{s,x,y}}
function coverT(ctx,cf){ctx.translate(cf.x,cf.y);ctx.scale(cf.s,cf.s);ctx.translate(-CM[0],-CM[1])}
function drawCover(ctx,cf){ctx.save();coverT(ctx,cf);ctx.drawImage(COV,0,0,720,720);ctx.restore()}
// strøg der maler coveret frem (farvet strøg først, så maleriet "tørrer" frem gennem det)
const SRV=(()=>{const r=R(11),a=[];const cols=['Y','O','R','G','B','y','C','P','Y','R','G','O'];
 a.push({t:.05,x0:180,y0:690,x1:980,y1:840,w:360,c:'Y',sh:0},{t:.32,x0:120,y0:1000,x1:1000,y1:560,w:330,c:'R',sh:1});
 for(let j=2;j<17;j++){const cx=r()*W,cy=j<9?200+r()*1500:(j%2?r()*700:900+r()*1000),an=(r()-.5)*1.4+(j%3===0?PI/2:0),L=1100+r()*600;
  a.push({t:.05+j*GRID,x0:cx-Math.cos(an)*L/2,y0:cy-Math.sin(an)*L/2,x1:cx+Math.cos(an)*L/2,y1:cy+Math.sin(an)*L/2,w:330+r()*180,c:cols[j%cols.length],sh:j})}return a})();
const SRV2=(()=>{const r=R(23),a=[];const cols=['Y','R','G','O','B','y','P'];for(let j=0;j<9;j++){const cy=-80+j*260+(r()-.5)*80,an=(r()-.5)*.5+(j%2?PI:0);
 a.push({t:42.99+j*GRID*.5,x0:540-Math.cos(an)*800,y0:cy-Math.sin(an)*800,x1:540+Math.cos(an)*800,y1:cy+Math.sin(an)*800,w:460+r()*120,c:cols[j%cols.length],sh:j})}return a})();
function colorStrokes(list,ts,t){for(const s of list){const k=eo(lin(ts,s.t,s.t+.14));if(k>0)stk(s.x0,s.y0,s.x1,s.y1,s.w,s.c,s.sh,k)}}
function maskedCover(list,ts,cf,delay){MX.setTransform(1,0,0,1,0,0);MX.clearRect(0,0,W*SC,H*SC);MX.setTransform(SC,0,0,SC,0,0);let any=false;
 for(const s of list){const k=eo(lin(ts,s.t+delay,s.t+delay+.14));if(k>0){any=true;stk(s.x0,s.y0,s.x1,s.y1,s.w*1.1,'W',s.sh,k,1,MX)}}
 if(!any)return;MX.globalCompositeOperation='source-in';drawCover(MX,cf);dancerMouth(MX,cf);MX.globalCompositeOperation='source-over';
 X.save();X.setTransform(1,0,0,1,0,0);X.drawImage(MC,0,0);X.restore()}
function dancerMouth(ctx,cf){const o=mouthOpen(TNOW,'d');if(o<=0||!JAW.cover)return;JAW.cover.zs=cf.s;const keep=X;X=ctx;X.save();coverT(X,cf);mouthPatch(JAW.cover,o);X.restore();X=keep}
// fjer: penselstrøg der stråler ud fra et centrum (bruges i coverets hovedtøj og som Gillis krone)
const FEA=(()=>{const r=R(77),a=[];const cols=['Y','y','G','R','O','B','Y','C','g','R','y','O','P','Y'];
 for(let i=0;i<24;i++){const u=(i+.5)/24;a.push({an:-PI-.32+u*(PI+.64)+(r()-.5)*.1,len:300+r()*260,w:70+r()*60,c:cols[i%cols.length],sh:i,ph:r()*TAU,dl:r()*.14})}
 return a.sort((p,q)=>q.len-p.len)})();
function feathers(t,ts,t0,sc,a){const b=Math.exp(-bph(t)*8);for(const f of FEA){const kk=eo(lin(ts,t0+f.dl,t0+f.dl+.2));if(kk<=0)continue;
 const an=f.an+.05*Math.sin(t*2.1+f.ph)+.035*b*(f.an<-PI/2?-1:1),L=f.len*(1+.07*b);stk(Math.cos(an)*70*sc,Math.sin(an)*70*sc,Math.cos(an)*L*sc,Math.sin(an)*L*sc,f.w*sc,f.c,f.sh,kk,a)}}
function coverFeathers(t,ts,cf,t0,a){X.save();coverT(X,cf);X.translate(372,214);feathers(t,ts,t0,.55,a);X.restore()}
// malingsklatter/konfetti der flyder
function flecks(t,n,seed,dir,a=1){const r=R(seed);for(let i=0;i<n;i++){const x0=r()*W,sp=80+r()*160,ph=r(),c=['Y','R','G','B','O','y','P','C'][i%8];
 const y=((ph*2300+t*sp*dir)%2300+2300)%2300-190,x=x0+40*Math.sin(t*1.3+i);const ts=Math.floor(t*15)/15;stkA(x,y,r()*TAU+ts*(r()-.5)*2,30+r()*40,14+r()*14,c,i,1,a)}}

// ================= Gilli-posering pr. linje (linje 2..17): [start, foto, mund-x, mund-y, skala, rot, spejl] =================
const POSE=[[DROP,'a',540,1180,1.15,0],[11.15,'a',470,1200,1.12,-.03],[13.42,'a',540,1100,1.1,.02],[15.45,'b',560,1330,1.45,.05],
 [17.58,'c',690,1060,1.0,0],[19.72,'a',400,1230,1.05,-.04],[21.95,'a',560,1090,1.1,.02],[24.0,'a',540,1200,1.1,0],
 [26.52,'a',540,1180,1.12,0],[28.15,'c',640,1080,1.05,-.05],[30.22,'a',520,1200,1.12,.02],[32.46,'b',540,1320,1.5,-.05],
 [34.6,'a',540,1180,1.12,0],[36.72,'c',440,1080,1.05,.05,1],[38.78,'a',560,1200,1.12,-.02],[41.03,'b',540,1320,1.5,.05]];
const poseIdx=t=>{let i=0;while(i<POSE.length-1&&t>=POSE[i+1][0])i++;return i};
const CROWN={a:[465,150,.82],b:[330,200,1.0],c:[790,230,.62]};
// linjens baggrundsstrøg (slås på på hvert halve beat)
const LPAL={2:'YOR',3:'BCG',4:'ROYP',5:'GgY',6:'NBK',7:'CGB',8:'PRO',9:'PCN',10:'YyO',11:'GgY',12:'YOy',13:'RKP',14:'YOR',15:'GCY',16:'BNY',17:'ROK'};
const LSTK={};for(let li=2;li<=17;li++){const r=R(500+li*31),pal=LPAL[li],L=LY[li]||{t0:0,t1:0},n=9,a=[];
 for(let j=0;j<n;j++){const cx=-60+r()*1200,cy=380+r()*1560,an=(r()-.5)*1.3+(r()<.25?PI/2:0),len=520+r()*520;
  a.push({t:POSE[li-2][0]-.02+(j<3?j/15:(j-2)*GRID*(li>=10?.5:1)),x0:cx-Math.cos(an)*len/2,y0:cy-Math.sin(an)*len/2,x1:cx+Math.cos(an)*len/2,y1:cy+Math.sin(an)*len/2,w:150+r()*190,c:pal[j%pal.length],sh:j+li})}LSTK[li]=a}

// ================= motiver pr. linje =================
const ink=c=>'YyOPWCgS'.includes(c)?'#160d12':'#f6eee2';
// L2 "stille": baggrunden fryser og bliver grå (Gilli rapper videre i farver)
const FRZ0=()=>WT(2,4)-.02,FRZ1=()=>WT(2,8);
// L3 hviske-bobler der bliver streget over på "ikk'"
const BUB=[[205,700,'bla bla',-.08],[870,760,'psst…',.07],[190,1080,'har du hørt?',.05],[900,1110,'bla bla',-.06]];
function bubbles(t,ts){const L=LY[3];if(!L||t<POSE[1][0]||t>=POSE[2][0])return;const tA=WT(3,3)-.05,tX=WT(3,8);
 BUB.forEach(([x,y,s,r],i)=>{const t0=tA+i*.12;if(ts<t0)return;const age=ts-t0,pop=[1.3,1.12][Math.floor(age*15)]??1,gone=lin(ts,tX+.4+i*.06,tX+.55+i*.06);if(gone>=1)return;
  X.save();X.translate(x,y+Math.sin(t*3+i)*6);X.rotate(r);X.scale(pop*(1-gone),pop*(1-gone));X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=18*SC;X.shadowOffsetY=8*SC;
  X.fillStyle='#f3e6cc';X.strokeStyle='#1a1016';X.lineWidth=6;const tl=x<540?1:-1;X.beginPath();X.moveTo(40*tl,60);X.lineTo(95*tl,135);X.lineTo(-5*tl,74);X.closePath();X.fill();X.stroke();
  X.beginPath();X.ellipse(0,0,155,84,0,0,TAU);X.fill();X.shadowColor='transparent';X.stroke();
  X.fillStyle='#1a1016';X.font='italic 700 42px Play7';X.textAlign='center';X.textBaseline='middle';X.fillText(s,0,2);
  if(ts>=tX+i*.06){const k=eo(lin(ts,tX+i*.06,tX+i*.06+.13));stk(-120,-62,125,58,40,'R',i,k);stk(120,-62,-118,62,40,'R',i+2,lin(k,.4,1))}
  X.restore()})}
// L4 fest-hænder (ikke røveri): silhuet-hænder med farvet kant + farvede lyskegler
const HANDS=(()=>{const r=R(31),a=[];for(let i=0;i<9;i++)a.push({x:60+i*120+(r()-.5)*50,h:360+r()*260,ph:r()*TAU,c:['Y','R','G','B','O','P','C','y','R'][i],dl:r()*.25,s:.85+r()*.35,fl:r()<.5});return a})();
function drawHand(c){X.fillStyle='#0d0910';X.shadowColor=rgba(PC[c],.95);X.shadowBlur=20*SC;X.beginPath();X.moveTo(-46,40);X.lineTo(-62,950);X.lineTo(62,950);X.lineTo(48,40);X.closePath();X.fill();
 X.beginPath();X.roundRect(-58,-55,116,125,34);X.fill();[[-44,95],[-15,112],[14,106],[42,86]].forEach(([x,h])=>{X.beginPath();X.roundRect(x-13,-50-h,26,h+20,13);X.fill()});
 X.save();X.translate(-50,20);X.rotate(-.75);X.beginPath();X.roundRect(-14,-80,28,90,14);X.fill();X.restore();X.shadowColor='transparent';stk(52,-30,40,700,16,c,2,1,.85)}
function hands(t,ts){if(t<POSE[2][0]||t>=POSE[3][0])return;const t0=WT(4,0)-.05;
 for(const h of HANDS){const u=lin(ts,t0+h.dl,t0+h.dl+.32);if(u<=0)continue;const k=bk(u);X.save();X.translate(h.x,H+40-h.h*k);X.rotate(.13*Math.sin(t*6.5+h.ph)+.05*Math.exp(-bph(t)*7));X.scale(h.s*(h.fl?-1:1),h.s);drawHand(h.c);X.restore()}}
function partyCones(t){if(t<POSE[2][0]||t>=POSE[3][0])return;const bi=Math.floor((t-B0)/BEAT),cols=[PC.R,PC.Y,PC.G,PC.B,PC.P];
 X.save();X.globalCompositeOperation='lighter';for(let i=0;i<3;i++){const c=cols[(bi+i)%5],sx=180+i*360,tx=sx+Math.sin(t*2.2+i*2)*420,ty=1600;
  const g=X.createLinearGradient(sx,-40,tx,ty);g.addColorStop(0,rgba(c,.55));g.addColorStop(1,rgba(c,0));X.fillStyle=g;X.beginPath();X.moveTo(sx-20,-40);X.lineTo(sx+20,-40);X.lineTo(tx+190,ty);X.lineTo(tx-190,ty);X.closePath();X.fill()}X.restore()}
// L5 historier: papirark med kruseduller i kredsløb om hovedet
const PAGES=(()=>{const r=R(55),a=[];for(let i=0;i<8;i++)a.push({a0:i/8*TAU+r()*.3,dl:i*.07,rot:(r()-.5)*.5,fs:2+r()*2,c:['R','B','G','O'][i%4]});return a})();
function pages(t,ts,front){if(t<POSE[3][0]||t>=POSE[4][0])return;const t0=WT(5,2)-.12;
 for(const p of PAGES){if(ts<t0+p.dl)continue;const an=p.a0+t*1.3,sn=Math.sin(an);if((sn>=0)!==front)continue;const x=560+Math.cos(an)*470,y=1060+sn*230,s=(.8+.25*sn)*Math.min(1,(ts-t0-p.dl)/.13+.3);
  X.save();X.translate(x,y);X.rotate(p.rot+Math.sin(t*2+p.a0)*.15);X.scale(s*(.3+.7*Math.abs(Math.cos(t*p.fs+p.a0))),s);X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=12*SC;X.shadowOffsetY=6*SC;
  X.fillStyle='#efe3c8';X.fillRect(-72,-92,144,184);X.shadowColor='transparent';stk(-58,-70,40,-70,22,p.c,p.a0*3|0,1,.9);X.strokeStyle='rgba(40,25,30,.65)';X.lineWidth=4;
  for(let j=0;j<6;j++){const y0=-38+j*22;X.beginPath();X.moveTo(-56,y0);for(let q=0;q<=6;q++)X.lineTo(-56+q*(j===5?12:19),y0+Math.sin(q*2.1+j+p.a0)*3);X.stroke()}X.restore()}}
// L6 alene i spotlight, "backup" = skygge-flok der dukker op i to hold
const CROWD=(()=>{const r=R(66),a=[];for(let i=0;i<18;i++){const sd=i%2?1:-1;a.push({x:sd>0?770+r()*360:-50+r()*360,h:.8+r()*.55,g:i<8?0:1,dl:r()*.2})}return a})();
function spotlight(t){if(t<POSE[4][0]||t>=POSE[5][0])return;X.fillStyle='rgba(4,2,7,.68)';X.fillRect(0,0,W,H);
 X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(0,-60,0,1700);g.addColorStop(0,'rgba(255,236,200,.5)');g.addColorStop(1,'rgba(255,236,200,.06)');X.fillStyle=g;
 X.beginPath();X.moveTo(610,-60);X.lineTo(720,-60);X.lineTo(1040,1920);X.lineTo(330,1920);X.closePath();X.fill();X.restore()}
function crowd(t,ts){if(t<POSE[4][0]||t>=POSE[5][0])return;const t1=WT(6,5)-.04,t2=WT(6,8)-.04;
 for(const c of CROWD){const t0=(c.g?t2:t1)+c.dl,k=lin(ts,t0,t0+.13);if(k<=0)continue;const s=c.h*(.9+.1*k);X.save();X.translate(c.x,H+40);X.scale(s,s);X.globalAlpha=cl(k*1.6);
  X.fillStyle='#07050b';X.shadowColor='rgba(80,120,255,.55)';X.shadowBlur=16*SC;X.beginPath();X.arc(0,-560,62,0,TAU);X.fill();
  X.beginPath();X.moveTo(-150,0);X.lineTo(-140,-330);X.quadraticCurveTo(-130,-432,-40,-452);X.lineTo(40,-452);X.quadraticCurveTo(130,-432,140,-330);X.lineTo(150,0);X.closePath();X.fill();X.restore()}}
// L7 telefon: fingeren trykker, tag-notifikationer og @-klistermærker (ingen rigtige navne/handles)
const ATS=(()=>{const r=R(404),a=[];for(let i=0;i<7;i++)a.push({an:-PI*.55-r()*1.25,d:300+r()*380,c:['G','B','R','Y','P','C','O'][i],s:.8+r()*.5,dl:i*.05});return a})();
function phone(t,ts){if(t<POSE[5][0]-.05||t>=POSE[6][0])return;const k=bk(lin(ts,POSE[5][0],POSE[5][0]+.3)),tg=WT(7,9),tp=WT(7,4);
 X.save();X.translate(835,lerp(2300,1440,k));X.rotate(.12);X.shadowColor='rgba(0,0,0,.55)';X.shadowBlur=30*SC;X.shadowOffsetY=16*SC;
 X.fillStyle='#0b0a0e';X.beginPath();X.roundRect(-172,-335,344,670,48);X.fill();X.shadowColor='transparent';X.strokeStyle='rgba(240,200,120,.5)';X.lineWidth=4;X.stroke();
 const g=X.createLinearGradient(0,-310,0,310);g.addColorStop(0,'#1d3b6a');g.addColorStop(1,'#5a2a5c');X.fillStyle=g;X.beginPath();X.roundRect(-152,-312,304,624,34);X.fill();
 X.fillStyle='#0b0a0e';X.beginPath();X.roundRect(-40,-300,80,20,10);X.fill();
 for(let i=0;i<3;i++){const kk=eo(lin(ts,tg+i*.1,tg+i*.1+.16));if(kk<=0)continue;X.save();X.globalAlpha=kk;X.translate(0,-262+i*118-30*(1-kk));X.fillStyle='rgba(246,240,230,.95)';X.beginPath();X.roundRect(-138,0,276,100,18);X.fill();
  X.fillStyle=rgba(PC[['G','B','R'][i]]);X.beginPath();X.arc(-92,50,30,0,TAU);X.fill();X.fillStyle='#fff';X.font='40px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('@',-92,52);
  X.fillStyle='rgba(40,30,40,.55)';X.fillRect(-48,30,150,14);X.fillStyle='rgba(40,30,40,.3)';X.fillRect(-48,58,110,12);X.restore()}
 if(t>tp-.3&&t<tp+.75){const u=lin(ts,tp-.3,tp),fx=lerp(250,40,eo(u)),fy=lerp(420,130,eo(u))+(ts>=tp&&ts<tp+.14?8:0);
  if(ts>=tp){const v=lin(t,tp,tp+.5);X.strokeStyle=`rgba(255,255,255,${.85*(1-v)})`;X.lineWidth=5;X.beginPath();X.arc(40,120,20+v*95,0,TAU);X.stroke()}
  X.save();X.translate(fx,fy);X.rotate(-.5);X.fillStyle=rgba(PC.S);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=12*SC;X.beginPath();X.roundRect(-34,0,68,330,34);X.fill();X.shadowColor='transparent';X.fillStyle='rgba(255,236,220,.7)';X.beginPath();X.roundRect(-22,10,44,50,16);X.fill();X.restore()}
 X.restore();
 for(const a of ATS){const u=lin(ts,tg+a.dl,tg+a.dl+.3);if(u<=0)continue;const kk=eo(u),x=835+Math.cos(a.an)*a.d*kk,y=1300+Math.sin(a.an)*a.d*kk,pop=[1.3,1.1][Math.floor((ts-tg-a.dl)*15)]??1;
  X.save();X.translate(x,y);X.scale(a.s*pop,a.s*pop);X.rotate(a.an*.2);stkA(0,0,.4,130,108,a.c,3,1,1);X.fillStyle=ink(a.c);X.font='76px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('@',0,4);X.restore()}}
// L8 "strapped up" = sikkerhedssele over brystet, spændet klikker på "up" (tegnes i foto a's koordinater)
function strap(t,ts){const t0=WT(8,8),t1=WT(8,9);if(t<t0-.06)return;const k=eo(lin(ts,t0-.06,t0+.12)),A=[PAD+105,PAD+560],B=[PAD+900,PAD+1160],L=Math.hypot(B[0]-A[0],B[1]-A[1])*k;
 X.save();X.translate(A[0],A[1]);X.rotate(Math.atan2(B[1]-A[1],B[0]-A[0]));X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=18*SC;X.shadowOffsetY=10*SC;
 const g=X.createLinearGradient(0,-50,0,50);g.addColorStop(0,'#5a5a62');g.addColorStop(.15,'#2c2c32');g.addColorStop(.85,'#26262b');g.addColorStop(1,'#4a4a52');X.fillStyle=g;X.fillRect(0,-50,L,100);X.shadowColor='transparent';
 X.strokeStyle='rgba(255,255,255,.06)';X.lineWidth=2;for(let y=-40;y<=40;y+=8){X.beginPath();X.moveTo(0,y);X.lineTo(L,y);X.stroke()}
 X.setLineDash([16,10]);X.strokeStyle='rgba(210,210,215,.55)';X.lineWidth=3;X.beginPath();X.moveTo(0,-38);X.lineTo(L,-38);X.moveTo(0,38);X.lineTo(L,38);X.stroke();X.setLineDash([]);
 if(t>=t1-.03){const age=t-t1+.03,sc=[1.45,1.18,1.05][Math.floor(age*30)]??1;X.translate(Math.hypot(795,600)*.46,0);X.scale(sc,sc);
  const mg=X.createLinearGradient(0,-70,0,70);mg.addColorStop(0,'#f4f4f6');mg.addColorStop(.45,'#9a9ca4');mg.addColorStop(.55,'#c8cad0');mg.addColorStop(1,'#5c5e66');X.fillStyle=mg;X.beginPath();X.roundRect(-88,-70,176,140,18);X.fill();
  X.fillStyle='#16161a';X.beginPath();X.roundRect(-56,-27,112,54,10);X.fill();X.fillStyle=rgba(PC.R);X.beginPath();X.roundRect(-40,-16,80,32,8);X.fill();
  if(age<.3){X.strokeStyle=`rgba(255,255,255,${1-age/.3})`;X.lineWidth=7;X.beginPath();X.arc(0,0,100+age*520,0,TAU);X.stroke()}}
 X.restore()}
// L9 klubben: neon-skilt, sandaler der falder ned, og en kasket der lander på hovedet (foto a's koordinater)
function neon(t){if(t<POSE[7][0]||t>=POSE[8][0])return;const t0=WT(9,3)-.03;if(t<t0)return;const on=[1,0,1,1,0,0,1][Math.floor((t-t0)*30)]??1;if(!on)return;
 X.save();X.translate(540,700);X.rotate(-.04);X.font='190px Anton';X.textAlign='center';X.textBaseline='alphabetic';X.globalCompositeOperation='lighter';
 X.shadowColor='rgba(255,70,170,.95)';X.shadowBlur=42*SC;X.strokeStyle='rgba(255,90,180,.95)';X.lineWidth=10;X.strokeText('KLUB',0,0);X.shadowBlur=12*SC;X.strokeStyle='rgba(255,225,242,.95)';X.lineWidth=3.5;X.strokeText('KLUB',0,0);X.restore()}
function drawSandal(){X.fillStyle='#c99a68';X.strokeStyle='#3a2416';X.lineWidth=6;X.beginPath();X.ellipse(0,0,80,178,0,0,TAU);X.fill();X.stroke();
 X.fillStyle='rgba(110,70,40,.35)';X.beginPath();X.ellipse(0,12,58,150,0,0,TAU);X.fill();X.fillStyle=rgba(PC.R);X.beginPath();X.roundRect(-94,-98,188,98,28);X.fill();X.stroke();stk(-80,-52,80,-50,58,'O',2,1,.45)}
function sandals(t,ts){if(t<POSE[7][0]||t>=POSE[8][0])return;const t0=WT(9,5);
 [[0,320,-.25],[1,770,.3]].forEach(([i,x,rot])=>{const st=t0-.28+i*.08,u=lin(ts,st,st+.3);if(u<=0)return;const q=ts-st-.3,by=q>0?-46*Math.abs(Math.sin(q*13))*Math.exp(-q*6):0;
  X.save();X.translate(x,lerp(-300,1700,eo(u))+by);X.rotate(rot+(1-u)*1.5*(i?1:-1));X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=20*SC;X.shadowOffsetY=12*SC;drawSandal();X.restore()})}
function cap(t,ts){const t0=WT(9,8),u=lin(ts,t0-.3,t0),y=lerp(-800,0,ei(u)),q=t-t0,sq=q>0&&q<.35?.1*Math.sin(q*36)*Math.exp(-q*10):0;
 X.save();X.translate(PAD+470,PAD+152+y);X.scale(.9*(1+sq),.88*(1-sq));X.rotate(-.03);
 X.fillStyle='rgba(10,4,6,.35)';X.beginPath();X.ellipse(0,54,178,42,0,0,TAU);X.fill();
 X.beginPath();X.moveTo(-194,8);X.bezierCurveTo(-202,-122,-112,-184,0,-186);X.bezierCurveTo(112,-184,202,-122,194,8);X.quadraticCurveTo(0,-10,-194,8);X.closePath();
 const g=X.createRadialGradient(-50,-120,20,0,-60,240);g.addColorStop(0,'#ff5a4a');g.addColorStop(.5,rgba(PC.R));g.addColorStop(1,'#6e0c12');X.fillStyle=g;X.fill();
 X.save();X.clip();stkA(-60,-110,-.5,260,70,'O',1,1,.35);stkA(70,-40,.2,300,80,'D',2,1,.35);X.restore();
 X.strokeStyle='rgba(30,4,8,.45)';X.lineWidth=4;X.beginPath();X.moveTo(0,-186);X.quadraticCurveTo(-90,-150,-120,4);X.moveTo(0,-186);X.quadraticCurveTo(90,-150,120,4);X.moveTo(0,-186);X.lineTo(0,-2);X.stroke();
 X.fillStyle='#8e1016';X.beginPath();X.arc(0,-184,13,0,TAU);X.fill();
 X.beginPath();X.moveTo(-208,6);X.quadraticCurveTo(0,110,208,6);X.quadraticCurveTo(0,40,-208,6);X.closePath();X.fillStyle='#9a161c';X.fill();X.strokeStyle='rgba(30,4,8,.5)';X.lineWidth=4;X.stroke();
 X.restore()}
// L11/L15 på farten: fartstriber af maling + sedler (stiliserede, ikke rigtige sedler)
function streaks(t,li,a,front,dir){const r=R(70+li*3+(front?1:0)),n=front?5:16;for(let i=0;i<n;i++){const y=front?1480+r()*420:380+r()*1540,sp=2200+r()*1600,len=500+r()*600,wd=(front?30:18)+r()*50,c=['G','g','Y','W','C','O'][i%6],off=r()*3000,aa=.55+r()*.45;
 const p=(t*sp+off)%(W+1600);if(dir>0){const x=W+700-p;stk(x,y,x+len,y,wd,c,i,1,a*aa)}else{const x=-700+p;stk(x,y,x-len,y,wd,c,i,1,a*aa)}}}
let NOTE=null;
function makeNote(){const w=260,h=132,c=mk(w,h),x=c.getContext('2d');const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#7d6a98');g.addColorStop(.5,'#ab98bf');g.addColorStop(1,'#6e5a8a');
 x.fillStyle=g;x.beginPath();x.roundRect(2,2,w-4,h-4,10);x.fill();x.strokeStyle='rgba(255,255,255,.5)';x.lineWidth=3;x.beginPath();x.roundRect(12,12,w-24,h-24,6);x.stroke();
 x.strokeStyle='rgba(40,20,60,.45)';x.lineWidth=3;x.beginPath();x.moveTo(30,104);x.quadraticCurveTo(130,44,230,104);x.stroke();for(let i=0;i<7;i++){const xx=49+i*27;x.beginPath();x.moveTo(xx,104);x.lineTo(xx,104-(1-Math.pow((xx-130)/100,2))*30);x.stroke()}
 x.fillStyle='#2a1838';x.font='52px Anton';x.textAlign='right';x.textBaseline='top';x.fillText('1000',w-20,16);x.font='22px Anton';x.textAlign='left';x.fillText('KRONER',22,20);
 stkA(80,72,.4,110,46,'y',1,1,.25,x);NOTE=c}
function drawNote(x,y,rot,s,fl,a){X.save();X.globalAlpha*=a;X.translate(x,y);X.rotate(rot);X.scale(s,s*(.25+.75*Math.abs(fl)));X.drawImage(NOTE,-130,-66);X.restore()}
const NSP=(()=>{const r=R(808),a=[];for(let i=0;i<16;i++)a.push({vx:(r()-.5)*1400,vy:-700-r()*900,rot:(r()-.5)*8,fl:4+r()*6,ph:r()*TAU,s:.7+r()*.5});return a})();
function noteSpray(ts,t0,cx,cy){const u=ts-t0;if(u<0||u>1.9)return;const a=1-lin(u,1.4,1.9);for(const n of NSP)drawNote(cx+n.vx*u,cy+n.vy*u+950*u*u,n.rot*u,n.s,Math.cos(u*n.fl+n.ph),a)}
const NRN=(()=>{const r=R(919),a=[];for(let i=0;i<18;i++)a.push({x:r()*W,st:r(),sp:420+r()*300,s:.6+r()*.4,ph:r()*TAU});return a})();
function noteRain(ts,t0,t1){for(const n of NRN){const st=t0+n.st*(t1-t0-.6),u=ts-st;if(u<0)continue;const y=-120+u*n.sp;if(y>H+150)continue;drawNote(n.x+60*Math.sin(u*3+n.ph),y,Math.sin(u*2.5+n.ph)*.6,n.s,Math.cos(u*5+n.ph),1)}}
// L12/L16 tidlig op og sent i seng: malet sol der står op og går ned, månen kommer frem
function sun(x,y,r,a,t){if(a<=0)return;X.save();X.globalAlpha*=a;X.globalCompositeOperation='lighter';const g=X.createRadialGradient(x,y,0,x,y,r*2.6);g.addColorStop(0,'rgba(255,200,80,.55)');g.addColorStop(1,'rgba(255,120,40,0)');X.fillStyle=g;X.fillRect(x-r*2.6,y-r*2.6,r*5.2,r*5.2);X.restore();
 X.save();X.globalAlpha*=a;X.translate(x,y);X.rotate(t*.3);for(let i=0;i<16;i++){const an=i/16*TAU;stk(Math.cos(an)*r*.55,Math.sin(an)*r*.55,Math.cos(an)*r*1.55,Math.sin(an)*r*1.55,r*.34,i%3?'Y':'O',i,1)}
 X.fillStyle=rgba(PC.Y);X.beginPath();X.arc(0,0,r*.8,0,TAU);X.fill();stkA(0,0,.3,r*1.5,r*1.15,'y',3,1,.8);X.restore()}
function moon(x,y,r,a){if(a<=0)return;X.save();X.globalAlpha*=a;X.globalCompositeOperation='lighter';const g=X.createRadialGradient(x,y,0,x,y,r*2.4);g.addColorStop(0,'rgba(120,170,255,.4)');g.addColorStop(1,'rgba(60,90,200,0)');X.fillStyle=g;X.fillRect(x-r*2.4,y-r*2.4,r*4.8,r*4.8);X.restore();
 X.save();X.globalAlpha*=a;X.translate(x,y);X.rotate(-.35);const d=.55*r,ix=-d/2,iy=Math.sqrt(r*r-d*d/4),a1=Math.atan2(-iy,ix),a2=Math.atan2(iy,ix),b2=Math.atan2(iy,ix+d);
 X.beginPath();X.arc(0,0,r,a1,a2,false);X.arc(-d,0,r,b2,-b2,true);X.closePath();X.fillStyle=rgba(PC.W);X.fill();X.clip();stkA(r*.3,0,1.3,r*1.8,r*.5,'y',2,1,.5);X.restore()}
function night(a){if(a>0){X.fillStyle=`rgba(12,18,62,${.55*a})`;X.fillRect(0,0,W,H)}}
function sunMoon12(t,ts){if(t<POSE[10][0]||t>=POSE[11][0])return;const tU=WT(12,1),tS=WT(12,4),tN=WT(12,6);
 const up=eo(lin(ts,tU-.15,WT(12,2)+.25)),down=ei(lin(ts,tS-.1,tS+.35));night(lin(t,tS,tN+.2));
 sun(830,lerp(1500,700,up)+lerp(0,950,down),150,1,t);moon(240,lerp(1650,690,eo(lin(ts,tS,tN+.2))),120,lin(ts,tS,tS+.1))}
function sunArc16(t,ts){if(t<POSE[14][0]||t>=POSE[15][0])return;const u=eio(lin(ts,WT(16,0)-.1,LY[16].t1)),an=PI+u*PI,x=540+Math.cos(an)*440,y=1150+Math.sin(an)*560;
 night(lin(u,.45,.75));if(u<.6)sun(x,y,130,1-lin(u,.45,.6),t);if(u>.45)moon(x,y,105,lin(u,.45,.6))}
function alarm(t,ts){if(t<POSE[14][0]-.05||t>=POSE[15][0])return;const k=bk(lin(ts,POSE[14][0],POSE[14][0]+.28)),tr=WT(16,2),ring=t>tr-.05&&t<tr+.7;
 X.save();X.translate(180,lerp(2200,1650,k));X.rotate(-.1+(ring?Math.sin(t*70)*.12:0));X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=20*SC;X.shadowOffsetY=10*SC;
 X.fillStyle=rgba(PC.Y);for(const s of[-1,1]){X.beginPath();X.arc(s*72,-96,42,PI,TAU);X.fill()}
 X.strokeStyle='#1b1016';X.lineWidth=12;X.lineCap='round';X.beginPath();X.moveTo(-60,80);X.lineTo(-82,126);X.moveTo(60,80);X.lineTo(82,126);X.stroke();
 X.fillStyle=rgba(PC.R);X.beginPath();X.arc(0,0,110,0,TAU);X.fill();X.shadowColor='transparent';X.fillStyle='#f3e6cc';X.beginPath();X.arc(0,0,84,0,TAU);X.fill();
 X.lineWidth=9;X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(PI*.75)*44,Math.sin(PI*.75)*44);X.stroke();const mn=-PI/2+t*7;X.lineWidth=6;X.beginPath();X.moveTo(0,0);X.lineTo(Math.cos(mn)*66,Math.sin(mn)*66);X.stroke();
 if(ring){X.strokeStyle='rgba(255,240,200,.9)';X.lineWidth=7;for(const s of[-1,1])for(let j=0;j<2;j++){X.beginPath();X.arc(0,-20,150+j*40+(Math.floor(t*15)%2)*8,s>0?-.6:PI-.6+0,s>0?.1:PI+.1);X.stroke()}}
 X.restore()}
// L13/L17 små børns hate: vrede bobler der flyver ind og splatter på et usynligt skjold
const HT=(()=>{const r=R(300),a=[];for(let i=0;i<10;i++)a.push({side:i%2?1:-1,sy:(r()-.5)*700,s:.8+r()*.4,rot:(r()-.5)*.5});return a})();
function drawHate(x,y,side,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.fillStyle='#1a0c12';X.strokeStyle=rgba(PC.R);X.lineWidth=7;
 X.beginPath();X.moveTo(60*side,40);X.lineTo(132*side,82);X.lineTo(28*side,60);X.closePath();X.fill();X.stroke();X.beginPath();X.ellipse(0,0,108,68,0,0,TAU);X.fill();X.stroke();
 X.fillStyle=rgba(PC.R);X.font='58px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('#@!',0,4);X.restore()}
function hates(t,ts,li){const pi=li-2,P=POSE[pi];if(!P)return;const tE=POSE[pi+1]?POSE[pi+1][0]:43;if(t<P[0]||t>=tE)return;const cx=P[2]+60,cy=P[3]-300;
 HT.forEach((h,i)=>{const t0=P[0]+.12+i*GRID*.72,u=(ts-t0)/.4;if(u<0||u>2.2)return;const sx=h.side>0?W+160:-160,sy=cy+h.sy,hx=cx+h.side*450,hy=cy+h.sy*.45;
  if(u<1){const k=eo(u);drawHate(lerp(sx,hx,k),lerp(sy,hy,k),-h.side,h.s,h.rot)}else{const v=(u-1)/1.2;if(v>1)return;for(let j=0;j<6;j++){const an=j/6*TAU+i,d=30+v*150;stkA(hx+Math.cos(an)*d,hy+Math.sin(an)*d,an,50*(1-v)+12,26*(1-v)+6,'R',j,1,1-v)}}})}
// L14 "gjort det længe": kalender hvor årene flyver af (2015 -> 2026)
function calPage(yr,dx,dy,rot,a){X.save();X.globalAlpha*=a;X.translate(dx,dy);X.rotate(rot);X.fillStyle='#f1e6cf';X.fillRect(-150,-160,300,330);X.fillStyle=rgba(PC.R);X.fillRect(-150,-160,300,70);
 X.fillStyle='#1b1016';for(const x of[-80,80]){X.beginPath();X.arc(x,-160,12,0,TAU);X.fill()}X.font='120px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(String(yr),0,44);
 X.font='italic 700 36px Play7';X.fillStyle='#f6eee2';X.fillText('år',0,-124);X.restore()}
function calendar(t,ts){const P=POSE[12];if(t<P[0]-.05||t>=POSE[13][0])return;const k=bk(lin(ts,P[0],P[0]+.28)),t0=WT(14,0)-.05,t1=LY[14].t1+.1,N=12,dt=(t1-t0)/N,n=Math.min(N-1,Math.max(0,Math.floor((ts-t0)/dt)));
 X.save();X.translate(215,lerp(2250,1580,k));X.rotate(-.08);X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=24*SC;X.shadowOffsetY=12*SC;X.fillStyle='#d8ccb4';X.fillRect(-146,-150,300,330);X.shadowColor='transparent';
 calPage(2015+n,0,0,0,1);if(ts>=t0&&n>0){const u=(ts-(t0+n*dt))/.32;if(u<1)calPage(2014+n,u*280,-u*420,u*1.1,1-u*.8)}X.restore()}

// ================= Gilli: foto + krone + mund + kasket/sele =================
function gilli(t,ts,pi,li){const P=POSE[pi],k=P[1],ph=FOTO[k],st=ST[k];if(!st||!ph)return;
 const age=t-P[0],pop=[1.16,1.07,1.02][Math.floor(age*30+1e-4)]??1,bb=1+.022*Math.exp(-bph(t)*9),drift=1+.014*age,r=R(Math.floor(t*15)*31+7),jx=(r()-.5)*3,jy=(r()-.5)*3;
 let rot=P[5]+(r()-.5)*.006;if(li===13||li===17)rot+=.05*Math.sin(t*8);const s=P[4]*pop*bb*drift;
 X.save();X.translate(P[2]+jx,P[3]+jy);X.rotate(rot);X.scale(s*(P[6]?-1:1),s);X.translate(-(ph.mouth[0]+PAD),-(ph.mouth[1]+PAD));
 if(t>=26.5){const[cx,cy,sc]=CROWN[k];X.save();X.translate(cx+PAD,cy+PAD);feathers(t,ts,26.56,sc,1);X.restore()}
 X.drawImage(st,0,0);if(JAW[k])JAW[k].zs=s;mouthPatch(JAW[k],mouthOpen(t,'g'));
 if(k==='a'&&t>=WT(9,8)-.3)cap(t,ts);if(li===8)strap(t,ts);X.restore()}

// ================= verdener =================
const DK=[[8.47,-120,260,1200,760,660],[8.74,1200,980,-120,1420,680],[8.87,-120,1760,1200,1260,680],[9.0,-120,1020,1200,1080,760],[9.13,1200,160,-120,560,760]];
function introWorld(t,ts){const cf=coverFrame(t);colorStrokes(SRV,ts,t);const full=lin(t,4.3,4.9);
 if(full<1)maskedCover(SRV,ts,cf,.27);if(full>0){X.save();X.globalAlpha=full;drawCover(X,cf);dancerMouth(X,cf);X.restore()}
 coverFeathers(t,ts,cf,3.36,.9);if(t>4)flecks(t,14,7,-1,lin(t,4,5)*.9);
 DK.forEach(([t0,x0,y0,x1,y1,w],i)=>{const k=eo(lin(ts,t0,t0+.1));if(k>0)stk(x0,y0,x1,y1,w,'K',i,k)})}
function gilliWorld(t,ts){const pi=poseIdx(t),li=pi+2;const fz=t>=FRZ0()&&t<FRZ1(),tsS=fz?Math.min(ts,FRZ0()):ts;
 if(li>2)for(const s of LSTK[li-1])stk(s.x0,s.y0,s.x1,s.y1,s.w,s.c,s.sh,1,.3);
 for(const s of LSTK[li]){const k=eo(lin(tsS,s.t,s.t+.12));if(k>0)stk(s.x0,s.y0,s.x1,s.y1,s.w,s.c,s.sh,k)}
 if(li===4)partyCones(t);if(li===5)pages(t,ts,false);if(li===6){spotlight(t);crowd(t,ts)}if(li===9)neon(t);
 if(li===11)streaks(t,li,1,false,1);if(li===15)streaks(t,li,1,false,-1);if(li===12)sunMoon12(t,ts);if(li===16)sunArc16(t,ts);
 if(li>=10)flecks(t,10,li*3,-1,.75);
 if(fz){TX.setTransform(1,0,0,1,0,0);TX.globalCompositeOperation='copy';TX.filter='grayscale(1) brightness(.7) contrast(1.15)';TX.drawImage(WLC,0,0);TX.filter='none';TX.globalCompositeOperation='source-over';
  X.save();X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='copy';X.drawImage(TMP,0,0);X.restore()}
 gilli(t,ts,pi,li);
 if(li===3)bubbles(t,ts);if(li===4){hands(t,ts);flecks(t,16,44,1,.9)}if(li===5)pages(t,ts,true);if(li===7)phone(t,ts);if(li===9)sandals(t,ts);
 if(li===11){streaks(t,li,.85,true,1);noteSpray(ts,WT(11,6)-.05,560,1650)}if(li===15){streaks(t,li,.85,true,-1);noteRain(ts,POSE[13][0],POSE[14][0])}
 if(li===13||li===17)hates(t,ts,li);if(li===14)calendar(t,ts);if(li===16)alarm(t,ts);
 if(t>42.9){const cf=coverFrame(t);colorStrokes(SRV2,ts,t);maskedCover(SRV2,ts,cf,.22);const full=lin(t,43.95,BRK);if(full>0){X.save();X.globalAlpha=full;drawCover(X,cf);dancerMouth(X,cf);X.restore()}}}
function breakWorld(t,ts){const cf=coverFrame(t);drawCover(X,cf);dancerMouth(X,cf);coverFeathers(t,ts,cf,-1,.9);flecks(t,18,9,1,.9)}

// ================= tekst =================
const TAGS=['Y','i i i Y i R','w w i w S i i w w','i w i O i i w i R i i w','w Y i w i i i i R','i w B i i i i w R i','i w G i i w i w B','i w w i O w i i i G','w i w i i w i i Y Y','w w i P i O i i Y i',
 'w i Y','i i i O w i G','w Y Y i w i B','w i i w w i i w R','i i w i Y','i i i O w i G','w Y Y i w i B','w i i w w i i w R','i Y i i i R','i i i i i Y'];
const TR={1:'jeg præsenterer Marias baianas',18:'god aften, folk – nu er jeg her',19:'endnu en gang: min baianá'};
const SWC={Y:'Y',O:'O',R:'R',P:'P',G:'G',B:'B',S:'W'};
let LINES=[];
const KP=it=>it.key?it.wd*.1:0;
function layout(){X=M;LINES=LY.map((L,li)=>{const tg=(TAGS[li]||'').split(' ');const base=li===0?170:li===10?128:li>=10&&li<=17?100:92;let rows=null;
 const mkItems=bs=>L.w.map((w,wi)=>{const tag=tg[wi]||'w',it=tag==='i',key=!!SWC[tag];const s=it?bs*.92:key?bs*1.22:bs;let txt=w[0].replace(/[,]/g,'');txt=it?txt.toLowerCase():txt.toUpperCase();if(li===0)txt='AHHH';
  const font=it?`italic 700 ${s}px Play7`:`${s}px Anton`;X.font=font;return{txt,tag,s,font,wd:X.measureText(txt).width,t0:w[1],t1:w[2],it,key,li,wi}});
 for(const bs of[base,base*.9,base*.8,base*.72,base*.64]){const items=mkItems(bs),gap=bs*.26;rows=[[]];let w=0;for(const it of items){const ww=it.wd+2*KP(it);if(w+ww>930&&rows[rows.length-1].length){rows.push([]);w=0}rows[rows.length-1].push(it);w+=ww+gap}if(rows.length<=2||bs<base*.66){rows.forEach(r=>{r.gap=gap});break}}
 return{li,t0:L.w[0][1],t1:L.t1,rows,tr:TR[li]}});
 LINES.forEach((L,i)=>{const nx=LINES[i+1];L.ex=nx?Math.min(nx.t0-(nx.t0-L.t1>.6?.3:.02),L.t1+1.3):99})}
function drawWord(it,x,y,age,ex){const f=Math.floor(age*30+1e-4),sc=it.key?([1.32,1.15,1.05][f]??1):1+.08*(1-eo(cl(age/.14))),a=it.key?1:cl(age/.1);
 X.save();X.globalAlpha=a*(1-ex);X.translate(x+it.wd/2,y-it.s*.34);X.scale(sc,sc);X.translate(-x-it.wd/2,-y+it.s*.34+(it.key?0:10*(1-eo(cl(age/.14)))));
 if(ex>0)X.filter=`blur(${(ex*5*SC).toFixed(1)}px)`;X.font=it.font;X.textBaseline='alphabetic';X.textAlign='left';
 let fill=it.it?'#ffd58a':'#f6eee2';
 if(it.key){const c=SWC[it.tag],pd=it.s*.2;X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=14*SC;X.shadowOffsetY=6*SC;stk(x-pd,y-it.s*.37,x+it.wd+pd*2.2,y-it.s*.37+((it.li*7+it.wi)%3-1)*7,it.s*1.32,c,it.li+it.wi,Math.max(.34,Math.min(1,(f+1)/3)));X.shadowColor='transparent';fill=ink(c)}
 else{X.shadowColor='rgba(0,0,0,.62)';X.shadowBlur=18*SC;X.shadowOffsetY=6*SC}
 if(it.key&&f<2&&ex===0){X.save();X.globalAlpha=.22;X.fillStyle=fill;for(let k=1;k<=4;k++)X.fillText(it.txt,x,y+k*14*(2-f)/2);X.restore()}
 X.fillStyle=fill;X.fillText(it.txt,x,y);X.restore()}
function rowsBottom(L){let y=300;L.rows.forEach((row,ri)=>{const rs=Math.max(...row.map(i=>i.s));y+=ri===0?rs*.78:rs*1.02});return y}
function drawLines(t){for(const L of LINES){if(t<L.t0-.06||t>=L.ex+.22)continue;const ex=t>=L.ex?eo(lin(t,L.ex,L.ex+.22)):0;let y=300-ex*70;
 L.rows.forEach((row,ri)=>{const rs=Math.max(...row.map(i=>i.s));y+=ri===0?rs*.78:rs*1.02;const tw=row.reduce((a,i)=>a+i.wd+2*KP(i),0)+row.gap*(row.length-1);let x=(W-tw)/2;
  for(const it of row){x+=KP(it);if(t>=it.t0-.04)drawWord(it,x,y,t-it.t0+.04,ex);x+=it.wd+KP(it)+row.gap}});
 if(L.tr&&t>=L.t0+.3){const a=cl((t-L.t0-.3)/.25)*(1-ex);X.save();X.globalAlpha=a;X.font='italic 700 44px Play7';X.textAlign='center';X.fillStyle='rgba(244,232,208,.92)';X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=14*SC;X.shadowOffsetY=4*SC;
  X.fillText('('+L.tr+')',540,rowsBottom(L)+62-ex*70);X.restore()}}}
// ---- outro: LIKE / FØLG / SKRIV med tegnede ikoner på malede klatter ----
function icon(kind,x,y,age){const f=Math.floor(age*30+1e-4),sc=[1.45,1.18,1.05][f]??1,s=92;X.save();X.translate(x,y);X.scale(sc,sc);
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=16*SC;X.shadowOffsetY=6*SC;stkA(0,0,-.35,s*1.25,s*1.2,'Y',kind.length,1,1);stkA(0,0,1.2,s*1.15,s*1.05,'Y',kind.length+2,1,1);X.shadowColor='transparent';
 X.fillStyle='#160d12';X.strokeStyle='#160d12';X.lineWidth=7;X.lineCap='round';X.lineJoin='round';X.beginPath();
 if(kind==='hjerte'){X.moveTo(0,22);X.bezierCurveTo(-36,-2,-27,-30,-12,-27);X.bezierCurveTo(-5,-25,0,-18,0,-12);X.bezierCurveTo(0,-18,5,-25,12,-27);X.bezierCurveTo(27,-30,36,-2,0,22);X.fill()}
 else if(kind==='plus'){X.moveTo(-17,0);X.lineTo(17,0);X.moveTo(0,-17);X.lineTo(0,17);X.stroke()}
 else{X.moveTo(-26,-18);X.lineTo(26,-18);X.quadraticCurveTo(30,-18,30,-14);X.lineTo(30,8);X.quadraticCurveTo(30,12,26,12);X.lineTo(-4,12);X.lineTo(-16,24);X.lineTo(-15,12);X.lineTo(-26,12);X.quadraticCurveTo(-30,12,-30,8);X.lineTo(-30,-14);X.quadraticCurveTo(-30,-18,-26,-18);X.stroke();
  X.beginPath();[-12,0,12].forEach(d=>{X.moveTo(d+3,-3);X.arc(d,-3,3,0,TAU)});X.fill()}X.restore()}
const OUT=[['hjerte','LIKE','hvis den ramte',HV[0]],['plus','FØLG','for mere',HV[1]],['boble','SKRIV','hvad du synes',HV[2]]];
function outro(t){if(t<HV[0]-.05)return;const k=lin(t,HV[0]-.05,HV[0]+.3),g=X.createLinearGradient(0,1130,0,H);g.addColorStop(0,'rgba(10,6,12,0)');g.addColorStop(.35,`rgba(10,6,12,${.6*k})`);g.addColorStop(1,`rgba(10,6,12,${.8*k})`);X.fillStyle=g;X.fillRect(0,1130,W,H-1130);
 OUT.forEach(([kd,a,b,t0],i)=>{if(t<t0-.03)return;const y=1290+i*128,age=t-t0+.03;icon(kd,160,y,age);const sc=[1.3,1.12,1.04][Math.floor(age*30)]??1;X.save();X.translate(240,y);X.scale(sc,sc);X.textBaseline='middle';X.textAlign='left';
  X.font='96px Anton';X.fillStyle=rgba(PC.Y);X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=16*SC;X.shadowOffsetY=5*SC;X.fillText(a,0,6);const w=X.measureText(a).width;X.font='italic 700 52px Play7';X.fillStyle='#f6eee2';X.fillText(b,w+24,8);X.restore()});
 if(t>=HV[3]-.03){const age=t-HV[3]+.03;X.save();X.globalAlpha=cl(age/.12);X.font='italic 700 50px Play7';X.textAlign='center';X.fillStyle='#ffd58a';X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=14*SC;X.fillText('og ønsk det næste nummer',540,1690+12*(1-eo(cl(age/.2))));X.restore()}}
function title(t){if(t<TITLE-.03)return;const age=t-TITLE+.03,f=Math.floor(age*30),sc=[1.35,1.14,1.04][f]??1;X.save();X.translate(540,1160);X.scale(sc,sc);X.textAlign='center';X.textBaseline='alphabetic';
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=20*SC;X.shadowOffsetY=8*SC;stk(-340,-74,360,-62,200,'Y',4,Math.min(1,(f+1)/3));X.shadowColor='transparent';X.font='200px Anton';X.fillStyle='#160d12';X.fillText('BAIANA',0,0);
 X.font='78px Anton';X.fillStyle='#f6eee2';X.shadowColor='rgba(0,0,0,.65)';X.shadowBlur=16*SC;X.shadowOffsetY=5*SC;X.fillText('G I L L I',0,-196);X.restore()}

// ================= rystelser, bob, blitz =================
const SHK=[[DROP,16],[WT(2,4),6],[WT(2,8),8],[WT(4,8),8],[WT(6,8),7],[WT(7,9),7],[WT(8,9),11],[WT(9,8)+.03,9],[26.56,13],[WT(11,6),9],[WT(12,2),7],[WT(13,8),8],[34.64,9],[WT(15,6),9],[WT(16,2),7],[WT(17,8),9],[BRK,8],[49.28,7],[TITLE,11]];
const KEYT=SHK.map(s=>s[0]);
const FL=[[DROP,.95,.3],[WT(2,8),.45,.2],[26.56,.7,.3],[34.64,.3,.2],[BRK,.4,.3],[TITLE,.35,.2]];

// ================= renderAt =================
let TNOW=0,WEAVEP=null;
function renderAt(t){t=Math.min(Math.max(t,0),TOTAL-1e-3);TNOW=t;const ts=Math.floor(t*15+1e-4)/15;
 X=WLX;WLX.setTransform(SC,0,0,SC,0,0);WLX.globalAlpha=1;WLX.globalCompositeOperation='source-over';WLX.filter='none';WLX.shadowColor='transparent';
 X.drawImage(BG,0,0,W,H);
 if(t<DROP)introWorld(t,ts);else if(t<BRK)gilliWorld(t,ts);else breakWorld(t,ts);
 X=M;M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#0e0a10';M.fillRect(0,0,W*SC,H*SC);
 const fz=t>=FRZ0()&&t<FRZ1(),b=FIN.bob(t,GRID,KEYT,fz?0:.6),sh=FIN.shake(t,SHK),z=1.03*b.s;
 M.setTransform(SC,0,0,SC,0,0);M.translate(540+b.dx+sh.dx,960+b.dy+sh.dy);M.rotate(b.rot+sh.rot);M.scale(z,z);M.translate(-540,-960);M.drawImage(WLC,0,0,W,H);
 for(const[ft,a,d]of FL){const u=lin(t,ft,ft+d);if(t>=ft&&u<1){M.fillStyle=`rgba(255,246,226,${a*(1-eo(u))})`;M.fillRect(-60,-60,W+120,H+120)}}
 // tekst
 M.setTransform(SC,0,0,SC,0,0);{const g=M.createLinearGradient(0,0,0,780),a=t<DROP||t>=BRK-.3?.72:.5;g.addColorStop(0,`rgba(8,5,10,${a})`);g.addColorStop(.6,`rgba(8,5,10,${a*.45})`);g.addColorStop(1,'rgba(8,5,10,0)');M.fillStyle=g;M.fillRect(0,0,W,780)}
 M.translate(b.dx*.6+sh.dx*.4,b.dy*.6+sh.dy*.4);drawLines(t);title(t);
 M.setTransform(SC,0,0,SC,0,0);outro(t);
 // finish: lærreds-vævning, grain, støv, vignet
 M.setTransform(SC,0,0,SC,0,0);M.globalCompositeOperation='overlay';M.globalAlpha=.2;M.fillStyle=WEAVEP;M.fillRect(0,0,W,H);M.globalAlpha=1;M.globalCompositeOperation='source-over';
 M.setTransform(1,0,0,1,0,0);FIN.watermark(M,W*SC,H*SC,'RAPFRADK');FIN.grain(M,t,W*SC,H*SC,.05,.26,SC);FIN.dust(M,t,W*SC,H*SC,true,.5);M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);M.globalCompositeOperation='source-over'}

const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{}],['Play','fonts/playfair-display-latin-400-italic.woff2',{style:'italic'}],['Play7','fonts/playfair-display-latin-700-italic.woff2',{style:'italic'}]];
const fontsP=Promise.all(FONTS.map(([fam,src,desc])=>{const f=new FontFace(fam,`url(${BASE}${src})`,desc);document.fonts.add(f);return f.load().catch(()=>null)}));
const img=src=>new Promise((res,rej)=>{const im=new Image();im.onload=()=>res(im);im.onerror=()=>rej(new Error('kan ikke hente '+src));im.src=BASE+src});
const ready=Promise.all([fontsP,img(CFG.cover),img(CFG.a),img(CFG.b),img(CFG.c)]).then(([,cv,ia,ib,ic])=>{COV=cv;
 makeStrokes();makeBG();makeNote();
 for(const[k,im]of[['a',ia],['b',ib],['c',ic]]){ST[k]=mkSticker(im);if(FOTO[k])JAW[k]=mkJaw(FOTO[k],ST[k],PAD)}
 if(FOTO.cover)JAW.cover=mkJaw(FOTO.cover,COV,0);
 WLC=mk(W*SC,H*SC);WLX=WLC.getContext('2d');MC=mk(W*SC,H*SC);MX=MC.getContext('2d');TMP=mk(W*SC,H*SC);TX=TMP.getContext('2d');WEAVEP=M.createPattern(WEAVE,'repeat');
 VIG=FIN.vig(W*SC,H*SC,{stops:[[0,1],[.4,1],[.66,.9],[.86,.74],[1,.62]]});layout();renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.BaianaScene=BaianaScene})();
