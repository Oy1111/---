// RAPPER-FOTO-SCENE — én scene-fil der bruges af BÅDE rapper-foto.html (render.mjs) og Remotion (remotion/src/RapperFoto.tsx).
// Kræver fin.js og foto.js (globale FIN og FOTO). Brug:
//   const sc=RapperFotoScene(canvas,{scale:1,base:'',cfg:{udklip:'assets/x.png',ansigt:'assets/x.json'}}); await sc.ready; sc.renderAt(t)
//
//  R1 0–6,7 s  grime-zine (N31): fotoet som s/h fotokopi med hvid kant på et revet spotlight-panel.
//      Elefanthuen hører til SAMME gruppe og koordinatsystem som fotoet (billedets egne pixels):
//       - pasform: huens silhuet måles fra udklippets alfa række for række (kranium, kinder, kæbe, hals, skuldre)
//       - stof: rib-strik i søjler der følger hovedets runding (tættere ude ved kanten), fordybninger mellem ribberne
//       - dybde: stoffet skygges med fotoets eget lys (næseryg, kindben, øjenhuler skinner igennem), kuglefacon, mørk rand
//       - øjenhul: dobbeltlagt kant + stiplet syning + små folder fra hjørnerne, slagskygge ned over øjnene
//       - bevægelse: kanten er en bue rundt om hovedet (ikke en lige clip-linje), strikken glider med stoffet,
//         rækkerne strækkes nær kanten når huen trækkes ned, stoffet stuver sig i folder når den rulles op,
//         rullen bliver tykkere jo mere stof der er rullet op, øjenhullet glider med ned og sætter sig med et lille efterfjedr
//       - "over": dele af fotoet der ligger OVEN PÅ huen (hjelm, kasket, hænder) som polygon i ansigt-JSON -> huen går ind under dem
//  overgang  samme objekt glider fra zine-panelet ned bag muren, s/h -> farve, papiret glider op, muren skyder op, lyslæk
//  R2 6,7–10,7 s  musikvideo (N32): filmisk nat-gade (dybdeskarphed, bokeh, gadelampe i modlys, dis, lyskegler, støv i lyset),
//      realistisk murstensmur bygget som højdekort -> normaler -> lys (afrundede kanter, afslag, porer, fuger med AO,
//      saltudslag, sod-striber, alger forneden), kapsten med kastet skygge og varmt kantlys, letterbox,
//      langsom dolly-in med parallakse (baggrund .35, statue .9, mur 1) og håndholdt drift
//  outro  kameraet tilter ned ad muren (rack focus: muren går fra blød til skarp), LIKE/FØLG/SKRIV klistret op som
//      plakater der tager murens relief (multiply med murens skyggekort)
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,sst=(a,b,x)=>{const k=cl((x-a)/(b-a));return k*k*(3-2*k)};
function hash2(x,y){let h=(Math.imul(x|0,374761393)+Math.imul(y|0,668265263))|0;h=Math.imul(h^(h>>>13),1274126177);return ((h^(h>>>16))>>>0)/4294967296}
function vn(x,y){const xi=Math.floor(x),yi=Math.floor(y),xf=x-xi,yf=y-yi,u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf),a=hash2(xi,yi),b=hash2(xi+1,yi),c=hash2(xi,yi+1),d=hash2(xi+1,yi+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v}
function fbm(x,y,o){let s=0,a=.5,f=1,n=0;for(let i=0;i<o;i++){s+=a*vn(x*f+i*17.3,y*f-i*9.1);n+=a;f*=2.03;a*=.5}return s/n}
const mlerp=(A,B,k)=>new DOMMatrix([lerp(A.a,B.a,k),lerp(A.b,B.b,k),lerp(A.c,B.c,k),lerp(A.d,B.d,k),lerp(A.e,B.e,k),lerp(A.f,B.f,k)]);
const setM=(c,m)=>c.setTransform(m.a,m.b,m.c,m.d,m.e,m.f);

function RapperFotoScene(canvas,opt){opt=opt||{};
const SC=opt.scale||1,BASE=opt.base||'',CFG=Object.assign({udklip:'assets/buste_udklip.png',ansigt:'assets/buste.json'},opt.cfg||{});
const W=1080,H=1920,BPM=90,BEAT=60/BPM,GRID=BEAT/2,T2=10*BEAT,TO=16*BEAT,TOTAL=20*BEAT;
const TA=T2-.45,TB=T2+.45,OA=TO-.55,OB=TO+.5,TILT=1300,WALLY=1290,CP=46;
canvas.width=W*SC;canvas.height=H*SC;const M=canvas.getContext('2d');let X=M;
const R=FIN.R,stp=t=>FIN.step(t),mk=FIN.mk,INK='#111111',RED='#d3261c',LIME='#d8f22a';
const cut=(on,o)=>FIN.cut(X,on,SC,Object.assign({col:'rgba(30,26,22,.42)',b:5,x:8,y:6},o||{}));
const rp=(pts,seed=1,amp=.8,seg=16)=>FIN.rp(X,pts,amp,seed,seg);
function rrect(x,y,w,h,r){X.beginPath();X.moveTo(x+r,y);X.arcTo(x+w,y,x+w,y+h,r);X.arcTo(x+w,y+h,x,y+h,r);X.arcTo(x,y+h,x,y,r);X.arcTo(x,y,x+w,y,r);X.closePath()}

// ---------- zine-grafik (samme som stil-nye.html del B) ----------
const DOTS=(()=>{const s=9,cv=mk(Math.max(4,s*SC|0),Math.max(4,s*SC|0)),x=cv.getContext('2d');x.scale(SC,SC);x.fillStyle='rgba(0,0,0,.55)';x.beginPath();x.arc(s/2,s/2,2.3,0,TAU);x.fill();return M.createPattern(cv,'repeat')})();
const ZP=(()=>{const cv=FIN.paper(W*SC,H*SC,{col:'#e4dfd3',seed:21,mott:.8,specks:420,fib:900}),x=cv.getContext('2d');x.scale(SC,SC);const r=R(5);
 for(let i=0;i<26;i++){x.fillStyle=`rgba(60,55,50,${.02+r()*.05})`;x.fillRect(r()*W,0,2+r()*30,H)}for(let i=0;i<1600;i++){x.fillStyle=`rgba(20,20,20,${.1+r()*.35})`;x.fillRect(r()*W,r()*H,1+r()*2.5,1+r()*1.5)}
 x.fillStyle='rgba(30,28,26,.85)';x.beginPath();x.moveTo(0,0);for(let xx=0;xx<=W;xx+=18)x.lineTo(xx,40+r()*22);x.lineTo(W,0);x.fill();x.fillStyle='#d9d3c4';x.beginPath();x.moveTo(0,0);for(let xx=0;xx<=W;xx+=14)x.lineTo(xx,22+r()*16);x.lineTo(W,0);x.fill();return cv})();
function spotGrid(x0,y0,x1,y1,seed,t){X.save();X.beginPath();X.rect(x0,y0,x1-x0,y1-y0);X.clip();X.fillStyle='#121212';X.fillRect(x0,y0,x1-x0,y1-y0);const r=R(seed),cols=7,rows=Math.ceil((y1-y0)/110);
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){const cx=x0+(i+.5)*(x1-x0)/cols+(j%2)*20,cy=y0+60+j*110,fl=.55+.45*Math.sin(t*3+i*1.7+j*2.3+r()*6),rr=34+r()*14;
  const g=X.createRadialGradient(cx,cy,2,cx,cy,rr*1.7);g.addColorStop(0,`rgba(255,255,255,${.95*fl})`);g.addColorStop(.35,`rgba(220,220,220,${.6*fl})`);g.addColorStop(1,'rgba(200,200,200,0)');X.fillStyle=g;X.fillRect(cx-rr*2,cy-rr*2,rr*4,rr*4)}
 X.globalCompositeOperation='multiply';X.fillStyle=DOTS;X.globalAlpha=.9;X.setTransform(1,0,0,1,0,0);X.fillRect(0,0,W*SC,H*SC);X.restore()}
function panel(pts,seed,t){X.save();X.strokeStyle='#f6f3ec';X.lineWidth=7;cut(1,{b:0,x:10,y:12,col:'rgba(0,0,0,.42)'});rp(pts,seed,7,9);X.fillStyle='#151515';X.fill();cut(0);X.stroke();X.clip();const xs=pts.map(p=>p[0]),ys=pts.map(p=>p[1]);spotGrid(Math.min(...xs)-20,Math.min(...ys)-20,Math.max(...xs)+20,Math.max(...ys)+20,seed,t);X.restore()}
const LST=[{f:s=>`${s}px Anton`,bg:'#f6f3ec',fg:INK},{f:s=>`${s}px Anton`,bg:INK,fg:'#f6f3ec'},{f:s=>`italic ${s}px Play7`,bg:'#f6f3ec',fg:INK},{f:s=>`${s*.86}px Mono`,bg:INK,fg:'#f6f3ec'},{f:s=>`${s}px Anton`,bg:LIME,fg:INK},{f:s=>`italic ${s*1.05}px Play7`,bg:INK,fg:'#f6f3ec'}];
function labParts(it){const r=R(it.seed||it.w.length*13+7);if(it.k!=='m'){const st=it.k==='b'?LST[1]:it.k==='l'?LST[4]:it.k==='i'?LST[2]:LST[0];X.font=st.f(it.s);return[{ch:it.w,st,s:it.s,w:X.measureText(it.w).width,a:it.s*.76,d:it.s*(it.k==='i'?.22:.04),ro:(r()-.5)*.05,oy:0}]}
 return[...it.w].map(ch=>{let st=LST[Math.floor(r()*LST.length)];if(st.bg===LIME&&r()<.5)st=LST[0];const s=it.s*(.86+r()*.3);X.font=st.f(s);const m=X.measureText(ch);return{ch,st,s,w:m.width,a:Math.max(s*.6,m.actualBoundingBoxAscent),d:Math.max(s*.04,m.actualBoundingBoxDescent),ro:(r()-.5)*.16,oy:(r()-.5)*.12*it.s}})}
const labW=it=>labParts(it).reduce((a,p)=>a+p.w+p.s*.22,0);
function lab(it,x,y,age,grey){const f=Math.floor(age*30+1e-4),sc=[1.45,1.18,1.05][f]??1,ps=labParts(it),tw=labW(it);X.save();X.translate(x+tw/2,y-it.s*.36);X.scale(sc,sc);X.translate(-x-tw/2,-y+it.s*.36);let cx=x;
 for(const p of ps){const pad=p.s*.11;X.save();X.translate(cx+p.w/2+pad,y+p.oy);X.rotate(p.ro);let bg=p.st.bg,fg=p.st.fg;if(grey){bg=bg===INK?'#3b3b3b':'#a9a6a0';fg=fg===INK?'#55524d':'#c9c6bf'}
  X.shadowColor='rgba(0,0,0,.5)';X.shadowOffsetX=5*SC;X.shadowOffsetY=6*SC;X.fillStyle=bg;rp([[-p.w/2-pad,-p.a-pad],[p.w/2+pad,-p.a-pad],[p.w/2+pad,p.d+pad],[-p.w/2-pad,p.d+pad]],p.ch.charCodeAt(0)*3+7,1.4,12);X.fill();
  X.shadowColor='transparent';X.fillStyle=fg;X.font=p.st.f(p.s);X.textAlign='center';X.fillText(p.ch,0,0);X.restore();cx+=p.w+p.s*.22}X.restore()}
const L_=(w,t,s=96,k='w',o)=>Object.assign({w,t,s,k},o||{});
function rows(list,u){for(const b of list){if(u<b.t0||u>=b.t1)continue;const gr=u>b.t1-.25&&(Math.floor(u*30)%2===0||u>b.t1-.12);
 for(const row of b.rows){const ws=row.items.map(labW),tw=ws.reduce((a,w)=>a+w,0)+24*(ws.length-1);let x=row.x??(W-tw)/2;row.items.forEach((it,i)=>{if(u>=it.t)lab(it,x,row.y,u-it.t,gr);x+=ws[i]+24})}}}
function cWord(it,x,y,age,night){const f=Math.floor(age*30+1e-4),sc=it.key?([1.32,1.14,1.04][f]??1):([1.08,1.03][f]??1);X.save();X.font=`${it.s}px Anton`;const w=X.measureText(it.w).width;X.translate(x+w/2,y-it.s*.36);X.scale(sc,sc);X.translate(-x-w/2,-y+it.s*.36);
 if(it.key){X.lineJoin='round';X.shadowColor='rgba(0,0,0,.6)';X.shadowOffsetX=7*SC;X.shadowOffsetY=9*SC;X.shadowBlur=6*SC;X.strokeStyle='#fff';X.lineWidth=it.s*.12;X.strokeText(it.w,x,y);X.shadowColor='transparent';X.fillStyle=RED;X.fillText(it.w,x,y)}
 else if(night){X.shadowColor='rgba(0,0,0,.85)';X.shadowBlur=14*SC;X.shadowOffsetY=4*SC;X.fillStyle='#f3efe6';X.fillText(it.w,x,y)}
 else{X.shadowColor='rgba(255,255,255,.75)';X.shadowBlur=8*SC;X.fillStyle='#1b1b1b';X.fillText(it.w,x,y)}X.restore()}
function pill(txt,y,a){if(a<=0)return;X.save();X.globalAlpha=a;X.font='bold 40px sans-serif';const w=X.measureText(txt).width+64;rrect(540-w/2,y-46,w,72,36);X.fillStyle='rgba(28,28,30,.86)';X.fill();X.fillStyle='#fff';X.textAlign='center';X.fillText(txt,540,y+4);X.restore()}
// ikoner tegnet med stier (aldrig emoji): hjerte, plus i cirkel, taleboble
function icon(kind,x,y,age){const f=Math.floor(age*30+1e-4),sc=[1.45,1.18,1.05][f]??1,s=96;X.save();X.translate(x+s/2,y-s*.36);X.scale(sc,sc);X.rotate(-.04);
 X.shadowColor='rgba(0,0,0,.5)';X.shadowOffsetX=5*SC;X.shadowOffsetY=6*SC;X.fillStyle=INK;rp([[-s/2,-s/2],[s/2,-s/2],[s/2,s/2],[-s/2,s/2]],kind.length*7,1.4,12);X.fill();X.shadowColor='transparent';
 X.fillStyle='#f6f3ec';X.strokeStyle='#f6f3ec';X.lineWidth=7;X.lineCap='round';X.lineJoin='round';X.beginPath();
 if(kind==='hjerte'){X.moveTo(0,26);X.bezierCurveTo(-40,-2,-30,-34,-14,-30);X.bezierCurveTo(-6,-28,0,-20,0,-14);X.bezierCurveTo(0,-20,6,-28,14,-30);X.bezierCurveTo(30,-34,40,-2,0,26);X.fill()}
 else if(kind==='plus'){X.arc(0,0,28,0,TAU);X.stroke();X.beginPath();X.moveTo(-14,0);X.lineTo(14,0);X.moveTo(0,-14);X.lineTo(0,14);X.stroke()}
 else{X.moveTo(-30,-22);X.lineTo(30,-22);X.quadraticCurveTo(34,-22,34,-18);X.lineTo(34,10);X.quadraticCurveTo(34,14,30,14);X.lineTo(-6,14);X.lineTo(-20,28);X.lineTo(-18,14);X.lineTo(-30,14);X.quadraticCurveTo(-34,14,-34,10);X.lineTo(-34,-18);X.quadraticCurveTo(-34,-22,-30,-22);X.stroke();
  X.beginPath();[-14,0,14].forEach(d=>{X.moveTo(d+3,-4);X.arc(d,-4,3,0,TAU)});X.fill()}
 X.restore()}

// ---------- statuen + elefanthuen: én gruppe i billedets koordinater ----------
let NOTOVER=null,IMG=null,F=null,HEAD=null,IW=0,IH=0,G=1,GRP,GX,ML,MX,MSK,KX,TMP,TX,OUTL,SH,SD,STAT2,DOTG,MASKP,OVER=null,PY=[],PL=[],PR=[],AX=0,AY=0,MX0=0,MX1=0;
const GS=1.55,S2=1.25;
const OVERK0=()=>F.over?cl((HEAD.brim-HEAD.top)/(HEAD.nb-HEAD.top)-.1,0,.6):.06;
function prof(y){const i=cl((y-PY[0])/3,0,PY.length-1),i0=Math.floor(i),i1=Math.min(PY.length-1,i0+1),f=i-i0;return[lerp(PL[i0],PL[i1],f),lerp(PR[i0],PR[i1],f)]}
function prepStatue(){IW=IMG.width;IH=IMG.height;G=GS*SC;
 const nc=()=>{const c=mk(IW*G,IH*G);return[c,c.getContext('2d')]};[GRP,GX]=nc();[ML,MX]=nc();[MSK,KX]=nc();[TMP,TX]=nc();
 const base=mk(IW*G,IH*G);base.getContext('2d').drawImage(IMG,0,0,base.width,base.height);OUTL=FOTO.outline(base,Math.round(12*SC));
 const dc=mk(7,7),dx=dc.getContext('2d');dx.fillStyle='rgba(0,0,0,.55)';dx.beginPath();dx.arc(3.5,3.5,1.7,0,TAU);dx.fill();DOTG=TX.createPattern(dc,'repeat');
 const c=mk(IW,IH),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(IMG,0,0);const d=x.getImageData(0,0,IW,IH).data,A=(xx,yy)=>d[((yy|0)*IW+(xx|0))*4+3];
 const [fx,fy,fw,fh]=F.face,ey=(F.eyes[0][1]+F.eyes[1][1])/2,chin=F.chin||fy+fh*1.08,ecx=(F.eyes[0][0]+F.eyes[1][0])/2,cx0=Math.round(ecx);
 AX=ecx;AY=ey+((F.mouth?F.mouth[1]:ey+fh*.45)-ey)*.3;
 let aTop=0;for(let y=0;y<IH;y++)if(A(cx0,y)>128){aTop=y;break}
 const top=Math.max(aTop,fy-fh*.8),raw=[];let minW=1e9,shoulder=null,ccx=cx0;
 // pasform: mål hovedets bredde række for række i udklippets alfa (det løb der indeholder hovedets midte)
 for(let y=Math.round(top);y<Math.min(IH-1,chin+fh*.9);y+=3){let sx=Math.round(ccx);if(A(sx,y)<=128)sx=cx0;if(A(sx,y)<=128){raw.push(null);continue}
  let l=sx,r=sx;while(l>0&&A(l-1,y)>128)l--;while(r<IW-1&&A(r+1,y)>128)r++;const w=r-l;
  if(y>chin-fh*.3&&y<chin+fh*.2)minW=Math.min(minW,w);if(shoulder===null&&y>chin&&minW<1e9&&w>minW*1.45){shoulder=y;break}
  raw.push({l,r});ccx=(l+r)/2}
 if(shoulder===null)shoulder=chin+fh*.3;
 const fv=raw.find(v=>v)||{l:fx,r:fx+fw};let last=null;for(let i=0;i<raw.length;i++){if(raw[i])last=raw[i];else raw[i]=last||fv}
 const nb=shoulder+fh*.12,neckW=minW<1e9?minW:fw*.75,N=Math.ceil((nb-top)/3)+1;PY=[];PL=[];PR=[];
 for(let i=0;i<N;i++){const y=top+i*3;let l,r;
  if(y<shoulder-fh*.05&&i<raw.length){l=raw[i].l;r=raw[i].r}else{const ls=raw[Math.min(i,raw.length-1)],c=(ls.l+ls.r)/2,hw=neckW/2*(1+.45*sst(shoulder-fh*.05,nb,y))+fw*.02;l=c-hw;r=c+hw}
  const c=(l+r)/2;let hw=(r-l)/2-fw*.012;hw=y<chin-fh*.1?cl(hw,fw*.42,fw*.72):cl(hw,fw*.3,fw*.72);
  const capH=fh*.42;if(y<top+capH)hw=Math.min(hw,fw*.6*Math.sqrt(Math.max(0,1-Math.pow((top+capH-y)/capH,2))));
  PY.push(y);PL.push(c-hw);PR.push(c+hw)}
 const smooth=a=>a.map((v,i)=>{let s=0,n=0;for(let j=-3;j<=3;j++){const k=a[i+j];if(k!==undefined){s+=k;n++}}return s/n});PL=smooth(PL);PR=smooth(PR);
 MX0=Math.min(...PL)-fw*.3;MX1=Math.max(...PR)+fw*.3;
 HEAD={fx,fy,fw,fh,ey,chin,top,nb:PY[PY.length-1],cx:ecx,brim:F.brim??(top+fh*.25)};HEAD.k0=OVERK0();
 MASKP=new Path2D();MASKP.moveTo((PL[0]+PR[0])/2,PY[0]);for(let i=0;i<PY.length;i++)MASKP.lineTo(PL[i],PY[i]);const L=PY.length-1;
 MASKP.quadraticCurveTo((PL[L]+PR[L])/2,PY[L]+fh*.09,PR[L],PY[L]);for(let i=L;i>=0;i--)MASKP.lineTo(PR[i],PY[i]);MASKP.closePath();
 if(F.over){OVER=new Path2D();F.over.forEach((p,i)=>i?OVER.lineTo(p[0],p[1]):OVER.moveTo(p[0],p[1]));OVER.closePath();NOTOVER=new Path2D();NOTOVER.rect(-1e4,-1e4,2e4,2e4);NOTOVER.addPath(OVER)}
 // fotoets eget lys -> stoffet strammer over næseryg, kindben og øjenhuler (lyse/mørke kort, let slørede så porer forsvinder)
 const bx0=Math.max(0,Math.floor(MX0)),bx1=Math.min(IW,Math.ceil(MX1)),by0=Math.max(0,Math.floor(top)),by1=Math.min(IH,Math.ceil(HEAD.nb+fh*.2)),Ls=[];
 for(let y=by0;y<by1;y+=2)for(let xx=bx0;xx<bx1;xx+=2){const i=(y*IW+xx)*4;if(d[i+3]>128)Ls.push(.3*d[i]+.59*d[i+1]+.11*d[i+2])}
 Ls.sort((a,b)=>a-b);const p5=Ls[Math.floor(Ls.length*.05)]||0,p95=Ls[Math.floor(Ls.length*.95)]||255;
 const shc=mk(IW,IH),sdc=mk(IW,IH),hi=shc.getContext('2d').createImageData(IW,IH),lo=sdc.getContext('2d').createImageData(IW,IH);
 for(let y=by0;y<by1;y++)for(let xx=bx0;xx<bx1;xx++){const i=(y*IW+xx)*4;if(d[i+3]<20)continue;const Ln=cl((.3*d[i]+.59*d[i+1]+.11*d[i+2]-p5)/(p95-p5+1e-3));
  hi.data[i]=hi.data[i+1]=hi.data[i+2]=255;hi.data[i+3]=255*.3*Math.pow(sst(.45,1,Ln),1.4);lo.data[i+3]=255*.5*Math.pow(sst(.6,0,Ln),1.2)}
 shc.getContext('2d').putImageData(hi,0,0);sdc.getContext('2d').putImageData(lo,0,0);
 const blurC=(src,px)=>{const o=mk(src.width,src.height),ox=o.getContext('2d');ox.filter=`blur(${px}px)`;ox.drawImage(src,0,0);return o};SH=blurC(shc,fw*.04);SD=blurC(sdc,fw*.04);
 // R2-udgaven (ingen hue): farvegradering kølige skygger / varmt modlys + kantlys fra gadelampen oppe til højre
 drawGroup(0,0,0);const s2=mk(IW*G,IH*G),s2x=s2.getContext('2d'),ER=mk(IW*G,IH*G),ex=ER.getContext('2d');ex.drawImage(GRP,0,0);ex.globalCompositeOperation='destination-in';for(let i=0;i<8;i++){const a=i/8*TAU;ex.drawImage(GRP,Math.cos(a)*2*G,Math.sin(a)*2*G)}
 s2x.filter='contrast(1.25) brightness(.94) saturate(.9)';s2x.drawImage(GRP,0,0);s2x.filter='none';
 s2x.globalCompositeOperation='multiply';let g=s2x.createLinearGradient(s2.width*.95,0,s2.width*.1,s2.height*.7);g.addColorStop(0,'rgb(255,206,160)');g.addColorStop(.45,'rgb(128,132,146)');g.addColorStop(1,'rgb(38,50,68)');s2x.fillStyle=g;s2x.fillRect(0,0,s2.width,s2.height);
 g=s2x.createLinearGradient(0,(AY+fh*.9)*G,0,(AY+fh*2.2)*G);g.addColorStop(0,'rgb(255,255,255)');g.addColorStop(1,'rgb(70,70,78)');s2x.fillStyle=g;s2x.fillRect(0,0,s2.width,s2.height);
 const rim=mk(s2.width,s2.height),rx=rim.getContext('2d');rx.drawImage(GRP,0,0);rx.globalCompositeOperation='source-in';rx.fillStyle='rgb(255,190,120)';rx.fillRect(0,0,rim.width,rim.height);rx.globalCompositeOperation='destination-out';rx.drawImage(GRP,-7*G,9*G);
 s2x.globalCompositeOperation='screen';s2x.filter=`blur(${2.2*G}px)`;s2x.drawImage(rim,0,0);s2x.drawImage(rim,0,0);s2x.filter='none';
 s2x.globalCompositeOperation='destination-in';s2x.drawImage(ER,0,0);STAT2=s2}

function hemY(x,bot,dip,wob,t){const[l,r]=prof(Math.min(bot,HEAD.nb)),c=(l+r)/2,hw=Math.max(1,(r-l)/2),q=cl((x-c)/hw,-1,1);return bot+dip*Math.sqrt(1-q*q)+wob*Math.sin((x-c)/HEAD.fw*10+t*5)}
function slitPath(y,f){const fw=HEAD.fw,fh=HEAD.fh,e0=Math.min(F.eyes[0][0],F.eyes[1][0]),e1=Math.max(F.eyes[0][0],F.eyes[1][0]),x0=e0-fw*.2,x1=e1+fw*.2,c=(x0+x1)/2,h=fh*.1*f,dr=fh*.016*f,p=new Path2D();
 p.moveTo(x0,y+dr);p.bezierCurveTo(x0,y-h*.9,c-fw*.25,y-h*1.15,c,y-h*1.02);p.bezierCurveTo(c+fw*.25,y-h*1.15,x1,y-h*.9,x1,y+dr);
 p.bezierCurveTo(x1,y+h*.78,c+fw*.25,y+h*.92,c,y+h*.84);p.bezierCurveTo(c-fw*.25,y+h*.92,x0,y+h*.78,x0,y+dr);p.closePath();return{p,x0,x1,c,h}}
function rollPath(bot,dip,rr,wob,t){const[l,r]=prof(Math.min(bot,HEAD.nb)),a=l-rr*.2,b=r+rr*.2,p=new Path2D(),n=28,mid=new Path2D();
 for(let i=0;i<=n;i++){const xx=lerp(a,b,i/n),y=hemY(xx,bot,dip,wob,t);i?p.lineTo(xx,y-rr*.5):p.moveTo(xx,y-rr*.5);i?mid.lineTo(xx,y):mid.moveTo(xx,y)}
 p.arc(b,hemY(b,bot,dip,wob,t),rr*.5,-PI/2,PI/2);for(let i=n;i>=0;i--){const xx=lerp(a,b,i/n);p.lineTo(xx,hemY(xx,bot,dip,wob,t)+rr*.5)}
 p.arc(a,hemY(a,bot,dip,wob,t),rr*.5,PI/2,PI*1.5);p.closePath();return{p,mid,a,b}}
function fold(x,y0,dp,a,seed,t){if(a<=.01)return;const[l,r]=prof(cl(y0,HEAD.top,HEAD.nb)),c=(l+r)/2,hw=(r-l)/2*.94,fh=HEAD.fh,fw=HEAD.fw,qa=-.85+.35*hash2(seed,3),qb=.85-.35*hash2(seed,7);
 const pt=(q,dy)=>[c+q*hw,y0+dp*Math.sqrt(Math.max(0,1-q*q))+dy+fh*.01*Math.sin(q*7+seed*2.1+t*3)];x.lineCap='round';
 for(const[col,lw,dy]of[[`rgba(0,0,0,${.7*a})`,.024,fw*.006],[`rgba(255,255,255,${.15*a})`,.011,-fw*.012]]){x.strokeStyle=col;x.lineWidth=fw*lw;x.beginPath();for(let i=0;i<=22;i++){const q=lerp(qa,qb,i/22),[px,py]=pt(q,dy);i?x.lineTo(px,py):x.moveTo(px,py)}x.stroke()}}
// rib-strik: søjler fordelt efter sin() over hovedets bredde (tættere ude ved kanten = runding), rækker forankret i kanten så strikken glider med stoffet
function knit(x,bot,dip,stretch,bunch){const{fw,fh,top,nb}=HEAD,colW=fw*.032,row0=fw*.027;let maxHW=0;for(let i=0;i<PL.length;i++)maxHW=Math.max(maxHW,(PR[i]-PL[i])/2);
 const NC=Math.max(8,Math.round(maxHW*2/colW)),LA=new Path2D(),LB=new Path2D(),LC=new Path2D();let y0=bot+row0*.5,j=0;
 while(y0>top-row0&&j<400){const near=Math.exp(-(bot-y0)/(fh*.4)),rh=row0*(1+.6*stretch*near-.38*bunch*near),[l,r]=prof(cl(y0,top,nb)),c=(l+r)/2,hw=(r-l)/2,rd=dip*cl((y0-top)/(bot-top+1e-3));
  if(hw>1)for(let i=0;i<NC;i++){const u=-1+(i+.5)*2/NC,su=Math.sin(u*PI/2),cu=Math.cos(u*PI/2),xx=c+hw*su,yy=y0+rd*cu-rh*.5,wv=Math.max(.3,hw*cu*(PI/NC)*.46),hh=rh*.46;
   const P=hash2(i,j)>.86?LC:LA;P.moveTo(xx-wv,yy-hh);P.lineTo(xx,yy+hh*.7);LB.moveTo(xx,yy+hh*.7);LB.lineTo(xx+wv,yy-hh)}
  y0-=rh;j++}
 // fordybninger mellem ribberne
 const GV=new Path2D(),RB=new Path2D();for(let i=0;i<=NC;i++)for(const[P,o]of[[GV,0],[RB,.5]]){if(o&&i===NC)continue;const u=-1+(i+o)*2/NC,su=Math.sin(u*PI/2);let first=true;for(let y=top;y<=nb;y+=6){const[l,r]=prof(y),xx=(l+r)/2+(r-l)/2*su;first?P.moveTo(xx,y):P.lineTo(xx,y);first=false}}
 x.lineCap='round';x.strokeStyle='rgba(95,95,95,.22)';x.lineWidth=colW*.5;x.stroke(RB);x.strokeStyle='rgba(0,0,0,.6)';x.lineWidth=colW*.2;x.stroke(GV);
 x.lineWidth=row0*.34;x.strokeStyle='rgba(150,150,150,.24)';x.stroke(LA);x.strokeStyle='rgba(205,205,205,.26)';x.stroke(LC);x.strokeStyle='rgba(90,90,90,.24)';x.stroke(LB)}
// huen tegnes i ML (stof) med form i MSK; k=0 rullet helt op (under hjelmen/som hue på issen), k=1 trukket helt ned over hals
function buildMask(k,vel,t){const{fw,fh,top,nb,ey}=HEAD,kx=Math.min(k,1),os=Math.max(0,k-1),rr=fh*(.028+.09*(1-kx)),bot=top+rr*.5+(nb-top-rr*.5)*kx;
 const dip=fh*.05*(.35+.65*cl((bot-top)/(fh*.9))),mv=cl(Math.abs(vel)*.6),wob=fh*.005*(.25+mv),stretch=vel>0?mv:0,bunch=vel<0?mv:0;
 const vis=new Path2D();vis.moveTo(MX0,top-fh);vis.lineTo(MX1,top-fh);for(let xx=MX1;xx>=MX0-1;xx-=3)vis.lineTo(xx,hemY(xx,bot,dip,wob,t));vis.closePath();
 const sY=ey-(nb-bot)+os*fh*.6,sf=sst(top+fh*.1,top+fh*.55,sY),S=(sY>top+fh*.12&&sY<bot-fh*.06)?slitPath(sY,sf):null,RL=rr>fh*.01?rollPath(bot,dip,rr,wob,t):null;
 // form
 KX.setTransform(1,0,0,1,0,0);KX.globalCompositeOperation='source-over';KX.clearRect(0,0,MSK.width,MSK.height);KX.setTransform(G,0,0,G,0,0);
 KX.save();KX.clip(vis);KX.fillStyle='#000';KX.fill(MASKP);KX.restore();if(RL)KX.fill(RL.p);
 KX.globalCompositeOperation='destination-out';if(S)KX.fill(S.p);if(OVER)KX.fill(OVER);KX.globalCompositeOperation='source-over';
 // stof
 const x=MX;x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;x.filter='none';x.clearRect(0,0,ML.width,ML.height);x.setTransform(G,0,0,G,0,0);
 x.fillStyle='#161616';x.fillRect(MX0,top-fh,MX1-MX0,nb-top+fh*2);knit(x,bot,dip,stretch,bunch);
 x.drawImage(SD,0,0);x.globalCompositeOperation='screen';x.drawImage(SH,0,0);x.globalCompositeOperation='source-over';
 let g=x.createRadialGradient(HEAD.cx-fw*.28,HEAD.fy-fh*.05,fw*.05,HEAD.cx,HEAD.fy+fh*.35,fw*1.05);g.addColorStop(0,'rgba(255,255,255,.13)');g.addColorStop(.5,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(0,0,0,.35)');x.fillStyle=g;x.fillRect(MX0,top-fh,MX1-MX0,nb-top+fh*2);
 x.save();x.filter=`blur(${fw*.05*G}px)`;x.strokeStyle='rgba(0,0,0,.75)';x.lineWidth=fw*.16;x.stroke(MASKP);x.restore();
 g=x.createRadialGradient(HEAD.cx,HEAD.chin+fh*.07,fw*.04,HEAD.cx,HEAD.chin+fh*.07,fw*.5);g.addColorStop(0,'rgba(0,0,0,.6)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.beginPath();x.ellipse(HEAD.cx,HEAD.chin+fh*.07,fw*.5,fh*.17,0,0,TAU);x.fill();
 // folder: stoffet stuver sig under hjelmkanten/ved issen, stuver sig over rullen når den rulles op, stræklinjer når den trækkes ned
 for(let i=0;i<2;i++)fold(x,HEAD.brim+fh*(.04+i*.055),fh*.03,.3+.7*Math.max(bunch,stretch*.6),11+i,t);
 for(let i=0;i<4;i++)fold(x,bot-fh*(.07+i*.075),dip*.9,bunch*(1-i*.2),i*5+1,t);
 if(stretch>.02){const[l,r]=prof(Math.min(bot,nb));for(const s of[-1,1])for(let i=0;i<3;i++){const xa=HEAD.cx+s*(r-l)*(.22+i*.1),ya=hemY(xa,bot,dip,wob,t)-fh*.03,xb=HEAD.cx+s*fw*(.1+i*.06),yb=ya-fh*(.28+i*.07);
  x.strokeStyle=`rgba(0,0,0,${.55*stretch})`;x.lineWidth=fw*.018;x.beginPath();x.moveTo(xa,ya);x.quadraticCurveTo((xa+xb)/2+s*fw*.05,(ya+yb)/2,xb,yb);x.stroke();
  x.strokeStyle=`rgba(255,255,255,${.13*stretch})`;x.lineWidth=fw*.01;x.beginPath();x.moveTo(xa-s*fw*.012,ya-fw*.006);x.quadraticCurveTo((xa+xb)/2+s*fw*.04,(ya+yb)/2-fw*.01,xb-s*fw*.012,yb-fw*.006);x.stroke()}}
 // øjenhul: dobbeltlagt kant, syning, folder fra hjørnerne
 if(S){x.save();x.lineJoin='round';x.strokeStyle='#222';x.lineWidth=fw*.08;x.stroke(S.p);x.strokeStyle='rgba(255,255,255,.17)';x.lineWidth=fw*.014;x.translate(-fw*.004,-fw*.013);x.stroke(S.p);x.restore();
  x.save();x.translate(S.c,sY);x.scale(1.14,1+fw*.05/Math.max(1,S.h));x.translate(-S.c,-sY);x.setLineDash([fw*.022,fw*.016]);x.lineWidth=fw*.009;x.strokeStyle='rgba(160,160,160,.55)';x.stroke(S.p);x.restore();
  for(const s of[-1,1]){const ex=s<0?S.x0:S.x1;for(let i=0;i<3;i++){const an=(i-1)*.5,len=fw*(.07+.025*i);x.strokeStyle='rgba(0,0,0,.6)';x.lineWidth=fw*.014;x.beginPath();x.moveTo(ex+s*fw*.035,sY);x.quadraticCurveTo(ex+s*(fw*.035+len*.5),sY+Math.sin(an)*len*.3,ex+s*(fw*.035+len*Math.cos(an)),sY+Math.sin(an)*len);x.stroke()}}}
 // rulle-kanten: tube med ribber på tværs, lys foroven, mørk forneden
 if(RL){x.save();x.clip(RL.p);x.fillStyle='#1b1b1b';x.fill(RL.p);for(let xx=RL.a;xx<RL.b;xx+=fw*.03){const y=hemY(xx,bot,dip,wob,t);x.strokeStyle='rgba(125,125,125,.38)';x.lineWidth=fw*.012;x.beginPath();x.moveTo(xx,y-rr*.5);x.quadraticCurveTo(xx+fw*.008,y,xx,y+rr*.5);x.stroke()}
  x.lineCap='round';x.save();x.translate(0,rr*.26);x.strokeStyle='rgba(0,0,0,.6)';x.lineWidth=rr*.42;x.stroke(RL.mid);x.restore();x.save();x.translate(0,-rr*.24);x.strokeStyle='rgba(255,255,255,.16)';x.lineWidth=rr*.26;x.stroke(RL.mid);x.restore();x.restore()}
 x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='destination-in';x.drawImage(MSK,0,0);x.globalCompositeOperation='source-over';
 if(OVER){x.save();x.setTransform(G,0,0,G,0,0);x.globalCompositeOperation='source-atop';x.filter=`blur(${fw*.03*G}px)`;x.translate(fw*.01,fh*.035);x.fillStyle='rgba(0,0,0,.72)';x.fill(OVER);x.restore()}
 return S?{S,sY}:null}
function drawGroup(k,vel,t){const g=GX;g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.filter='none';g.clearRect(0,0,GRP.width,GRP.height);g.drawImage(IMG,0,0,GRP.width,GRP.height);
 if(k<=.002)return;const m=buildMask(k,vel,t),fw=HEAD.fw;
 g.save();g.globalCompositeOperation='source-atop';g.filter=`brightness(0) blur(${fw*.03*G}px)`;g.globalAlpha=.6;g.drawImage(ML,fw*.015*G,fw*.05*G);g.restore();
 if(m){g.save();g.setTransform(G,0,0,G,0,0);if(NOTOVER)g.clip(NOTOVER,'evenodd');g.clip(m.S.p);const h=m.S.h,gr=g.createLinearGradient(0,m.sY-h*1.1,0,m.sY+h*.7);gr.addColorStop(0,'rgba(0,0,0,.8)');gr.addColorStop(.55,'rgba(0,0,0,.28)');gr.addColorStop(1,'rgba(0,0,0,.06)');g.fillStyle=gr;g.fillRect(0,m.sY-h*2,IW,h*4);
  g.filter=`blur(${fw*.008*G}px)`;g.strokeStyle='rgba(0,0,0,.55)';g.lineWidth=fw*.035;g.stroke(m.S.p);g.restore()}
 g.drawImage(ML,0,0)}
const kAt=t=>{const k0=HEAD?HEAD.k0:0,d=eio(lin(t,1.15,2.15)),os=.035*Math.sin(PI*lin(t,2.05,2.6)),u=eio(lin(t,3.95,4.9));return k0+(1-k0)*Math.max(0,d-u)+os}
const p1Local=()=>new DOMMatrix().translate(540,860).scale(GS).translate(-AX,-AY);
function p2Local(t){const ph=(((t-T2)%BEAT)+BEAT)%BEAT,nd=Math.exp(-ph*6);return new DOMMatrix().translate(540,960+9*nd).rotate(-.6*nd).scale(S2).translate(-AX,-AY)}
const pt1=(x,y)=>[540+(x-AX)*GS,860+(y-AY)*GS];

// ---------- R2: filmisk baggrund, tåge, procedural mur ----------
const LAMP=[1040,420];let BG2,FOG,WALL,WALLS,WSH;
function makeBG(){const BW=1300,BH=2000,c=mk(BW*SC,BH*SC),x=c.getContext('2d');x.scale(SC,SC);const r=R(31);
 let g=x.createLinearGradient(0,0,0,1400);g.addColorStop(0,'#071017');g.addColorStop(.45,'#0f1d27');g.addColorStop(.75,'#1f2a31');g.addColorStop(1,'#3b3029');x.fillStyle=g;x.fillRect(0,0,BW,BH);
 const city=mk(BW*SC,BH*SC),cx=city.getContext('2d');cx.scale(SC,SC);let xx=-20;
 while(xx<BW){const w=60+r()*140,h=250+r()*560,y0=1330-h;cx.fillStyle=`rgb(${10+r()*10|0},${15+r()*10|0},${20+r()*12|0})`;cx.fillRect(xx,y0,w,h+700);
  for(let wy=y0+20;wy<1320;wy+=26)for(let wx=xx+10;wx<xx+w-12;wx+=22)if(r()<.3){const warm=r()<.8;cx.fillStyle=warm?`rgba(255,${170+r()*50|0},${90+r()*50|0},${.35+r()*.6})`:`rgba(150,200,255,${.3+r()*.5})`;cx.fillRect(wx,wy,11,14)}xx+=w+r()*8}
 x.filter=`blur(${7*SC}px)`;x.drawImage(city,0,0,BW,BH);x.filter='none';x.globalCompositeOperation='screen';
 g=x.createRadialGradient(LAMP[0],LAMP[1],5,LAMP[0],LAMP[1],900);g.addColorStop(0,'rgba(255,214,160,.95)');g.addColorStop(.08,'rgba(255,170,90,.55)');g.addColorStop(.4,'rgba(200,110,60,.16)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,BW,BH);
 const bm=mk(BW*SC,BH*SC),bx=bm.getContext('2d');bx.scale(SC,SC);for(let i=0;i<7;i++){const a0=PI*.55+i*.15+r()*.08,a1=a0+.04+r()*.07;g=bx.createRadialGradient(LAMP[0],LAMP[1],0,LAMP[0],LAMP[1],1400);g.addColorStop(0,'rgba(255,190,120,.2)');g.addColorStop(.6,'rgba(255,190,120,.05)');g.addColorStop(1,'rgba(255,190,120,0)');bx.fillStyle=g;bx.beginPath();bx.moveTo(LAMP[0],LAMP[1]);bx.arc(LAMP[0],LAMP[1],1400,a0,a1);bx.closePath();bx.fill()}
 x.filter=`blur(${14*SC}px)`;x.drawImage(bm,0,0,BW,BH);x.filter='none';
 for(let i=0;i<46;i++){const bx=r()*BW,by=300+r()*1000,rad=14+r()*50,warm=r()<.7,a=.08+r()*.22,col=warm?[255,170+r()*60|0,90+r()*60|0]:[120,190,255];
  g=x.createRadialGradient(bx,by,0,bx,by,rad);g.addColorStop(0,`rgba(${col},${a*.55})`);g.addColorStop(.85,`rgba(${col},${a})`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.beginPath();x.arc(bx,by,rad,0,TAU);x.fill()}
 g=x.createLinearGradient(0,900,0,1350);g.addColorStop(0,'rgba(120,100,90,0)');g.addColorStop(1,'rgba(150,120,100,.35)');x.fillStyle=g;x.fillRect(0,900,BW,450);x.globalCompositeOperation='source-over';return c}
function makeFog(){const w=180,h=320,c=mk(w,h),x=c.getContext('2d'),id=x.createImageData(w,h);for(let y=0;y<h;y++)for(let xx=0;xx<w;xx++){const v=fbm(xx*.025,y*.04,4),i=(y*w+xx)*4;id.data[i]=205;id.data[i+1]=188;id.data[i+2]=172;id.data[i+3]=255*sst(.45,.8,v)}x.putImageData(id,0,0);return c}
// murstensmur: højdekort (afrundede kanter, afslag, porer, forsænkede fuger) -> normaler -> lys fra oven til venstre; farve pr. sten + patina
function makeWall(){const S=SC,Wd=Math.round(1200*S),Hd=Math.round(2096*S),bw=150,bh=46,mj=9,PW=bw+mj,PH=bh+mj;
 const c=mk(Wd,Hd),x=c.getContext('2d'),img=x.createImageData(Wd,Hd),D=img.data,sc=mk(Wd,Hd),sx=sc.getContext('2d'),simg=sx.createImageData(Wd,Hd),SD_=simg.data,Hm=new Float32Array(Wd*Hd),isM=new Uint8Array(Wd*Hd);
 const PAL=[[158,72,52],[172,86,60],[140,62,46],[118,54,42],[182,104,70],[150,84,64],[92,46,36]];
 for(let py=0;py<Hd;py++){const wy=py/S;for(let px=0;px<Wd;px++){const wx=px/S,i=py*Wd+px;let h,r,g,b;
  if(wy<CP){const sl=Math.floor((wx+13)/300),lx=wx+13-sl*300,hs=hash2(sl,77),n=fbm(wx*.05,wy*.05,3),jt=Math.min(lx,300-lx)<2.5;
   h=jt?1:6+(n-.5)*1.3;let v=(wy<10?182:146)*(.86+.26*n)*(.95+.1*hs);if(jt)v*=.5;if(wy>CP-5)v*=.7;r=v;g=v*.97;b=v*.92;const st=fbm(wx*.02,wy*.12,2);if(st>.6){const q=(st-.6)*1.3;r*=1-q;g*=1-q;b*=1-q}
   if(wy<3){r=lerp(r,255,.5);g=lerp(g,196,.5);b=lerp(b,130,.5)}}
  else{const y=wy-CP,row=Math.floor(y/PH),ly=y-row*PH,cx_=wx+(row&1)*PW*.5+hash2(row,5)*24,col=Math.floor(cx_/PW),lx=cx_-col*PW,hb=hash2(col*7+3,row*13+1),hb2=hash2(col*11+5,row*3+9);
   const dx=Math.max(-lx,lx-bw),dy=Math.max(-ly,ly-bh);let d=(dx>0||dy>0)?Math.hypot(Math.max(dx,0),Math.max(dy,0)):Math.max(dx,dy);
   d+=(vn(wx*.09,y*.09)-.5)*4.5+(vn(wx*.33,y*.33)-.5)*1.4;const ch=vn(wx*.05+hb*40,y*.05);if(ch>.72)d+=(ch-.72)*14;
   if(d<0){const bev=sst(0,3.2,-d),sn=fbm(wx*.045,y*.06,3);h=4.2*bev+(sn-.5)*1.1+(vn(wx*.6,y*.6)-.5)*.35;const pit=vn(wx*.21+hb*91,y*.23);if(pit>.8)h-=(pit-.8)*9;
    const P=PAL[hb<.08?6:hb<.22?3:hb<.38?2:hb<.55?0:hb<.72?1:hb<.86?5:4],m=.8+.38*fbm(wx*.028+hb*9,y*.05,3),fl=1-.2*sst(.25,1,lx/bw)*(hb2>.62?1:0),sp=vn(wx*.55,y*.55);
    let f=m*fl*(.86+.26*hb2)*(hash2(col*5+1,row*17+4)<.1?.7:1);if(sp>.8)f*=.72;else if(sp<.12)f*=1.12;r=P[0]*f;g=P[1]*f;b=P[2]*f}
   else{isM[i]=1;h=.3+(vn(wx*.4,y*.4)-.5)*.6;const f=.8+.35*vn(wx*.28,y*.28)*(.8+.4*vn(wx*.9,y*.9)),ao=.42+.58*sst(0,6,d);r=142*f*ao;g=137*f*ao;b=128*f*ao}
   const e=fbm(wx*.006,y*.009,3),ea=sst(.56,.76,e)*.42*(.5+.5*vn(wx*.15,y*.15))+(isM[i]?.12*sst(.45,.6,e):0);r=lerp(r,214,ea);g=lerp(g,208,ea);b=lerp(b,198,ea);
   const sk=fbm(wx*.03,y*.0022,3),dk=sst(.55,.78,sk)*.42*(1-.5*cl(y/1400));r*=1-dk;g*=1-dk;b*=1-dk*.9;
   const al=sst(.55,1,y/2050)*fbm(wx*.01,y*.01,2)*.5;r=lerp(r,70,al*.5);g=lerp(g,82,al*.5);b=lerp(b,60,al*.5);const gr=.9+.2*fbm(wx*.004,y*.004,2);r*=gr;g*=gr;b*=gr}
  Hm[i]=h;D[i*4]=r;D[i*4+1]=g;D[i*4+2]=b;D[i*4+3]=255}}
 const ln=Math.hypot(-.45,-.55,.7),lx_=-.45/ln,ly_=-.55/ln,lz_=.7/ln;
 for(let py=0;py<Hd;py++){const wy=py/S;for(let px=0;px<Wd;px++){const i=py*Wd+px,hL=Hm[px>0?i-1:i],hR=Hm[px<Wd-1?i+1:i],hU=Hm[py>0?i-Wd:i],hD=Hm[py<Hd-1?i+Wd:i];
  let nx=(hL-hR)*.5*S,ny=(hU-hD)*.5*S;const nl=Math.hypot(nx,ny,1),dif=Math.max(0,(nx*lx_+ny*ly_+lz_)/nl);let rel=(.36+.9*dif)/.99,sh=rel;
  const wx=px/S,ga=Math.exp(-(Math.pow((wx-470)/620,2)+Math.pow((wy-180)/520,2))),gb=Math.exp(-(Math.pow((wx-560)/700,2)+Math.pow((wy-1060)/760,2))),lt=.3+.7*Math.max(ga,gb*.92);
  if(wy>=CP)sh*=(.45+.55*sst(0,34,wy-CP))*lt;else sh*=(wy<10?1.05:.8)*(.55+.45*ga);
  D[i*4]*=sh*(.94+.06*lt);D[i*4+1]*=sh;D[i*4+2]*=sh*(1.1-.12*lt);const sv=255*cl(rel*(isM[i]?.8:1)*(wy>=CP?.55+.45*sst(0,30,wy-CP):1),0,1);SD_[i*4]=SD_[i*4+1]=SD_[i*4+2]=sv;SD_[i*4+3]=255}}
 x.putImageData(img,0,0);sx.putImageData(simg,0,0);const so=mk(Wd,Hd),sox=so.getContext('2d');sox.filter=`blur(${1.8*SC}px)`;sox.drawImage(c,0,0);return[c,so,sc]}

// ---------- tidslinje ----------
const PANEL=[[90,600],[990,580],[1000,1560],[80,1580]];
const B1=[{t0:.15,t1:3.9,rows:[{y:250,items:[L_('HUEN',.2,110,'b'),L_('NED',.5,130,'l',{key:1})]},{y:1640,items:[L_('SER',2.0,96,'w'),L_('DIG',2.3,120,'m',{seed:4,key:1})]}]},
 {t0:4.0,t1:6.3,rows:[{y:250,items:[L_('VIS',4.1,110,'w'),L_('ANSIGTET',4.4,120,'l',{key:1})]}]}];
const B2=[{y:300,items:[{w:'FRA',t:.25,s:96},{w:'MUSIKVIDEOEN',t:.5,s:96}]},{y:520,items:[{w:'LIVE',t:.95,s:230,key:1}]}];
const B3=[{t0:.2,t1:99,rows:[{y:380,items:[L_('RAPPER',.25,120,'m',{seed:8}),L_('FOTO',.5,120,'l')]},{y:520,items:[L_('lyrik dk · stil-kit VI',.75,46,'i')]},
 {y:860,x:270,items:[L_('LIKE',.95,124,'l'),L_('hvis den ramte',1.1,48,'i')]},{y:1040,x:270,items:[L_('FØLG',1.2,124,'b'),L_('for mere',1.35,48,'i')]},{y:1220,x:270,items:[L_('SKRIV',1.45,124,'w'),L_('hvad du synes',1.6,48,'i')]},
 {y:1470,items:[L_('og ønsk det næste nummer',1.9,58,'i')]}]}];
const ICONS=[['hjerte',.95,860],['plus',1.2,1040],['boble',1.45,1220]];
const SHK=[[2.12,7],[2.55,3],[4.9,6],[5.0,5]],KEYT=[.5,2.3,4.4];
function r1Mat(t,amp){const b=FIN.bob(t,GRID,KEYT,1.2*amp),sh=FIN.shake(t,SHK),s=1.02*b.s;return new DOMMatrix().scale(SC).translate(W/2+b.dx+sh.dx*amp,H/2+b.dy+sh.dy*amp).rotate((b.rot+sh.rot*amp)*180/PI).scale(s).translate(-W/2,-H/2)}
function camMat(t,d){const u=lin(t,T2-.45,TO),z=1+.075*eio(u),dx=-26+52*eio(u),tl=TILT*eio(lin(t,OA,OB)),hx=(3*Math.sin(t*1.3)+2*Math.sin(t*2.9+1))*d,hy=(2.5*Math.sin(t*1.7+2)+1.5*Math.sin(t*3.7))*d,rot=.0022*Math.sin(t*1.1)*d,zl=1+(z-1)*d;
 return new DOMMatrix().scale(SC).translate(W/2+hx,H/2+hy).rotate(rot*180/PI).scale(zl).translate(-W/2-dx*d,-H/2-tl*d)}
let L1,L1X,LB,LBX,L0,L0X,VIG;
function drawBG2(t,a){setM(M,camMat(t,.35));M.globalAlpha=a;M.drawImage(BG2,-110,-40,1300,2000);
 M.globalCompositeOperation='screen';M.globalAlpha=a*.13;M.drawImage(FOG,-140+t*9,-80,1500,2700);M.globalAlpha=a*.09;M.drawImage(FOG,-60-t*6,200,1300,2300);
 const fl=.9+.1*Math.sin(t*23)*Math.sin(t*7.3),g=M.createRadialGradient(LAMP[0]-110,LAMP[1]-40,0,LAMP[0]-110,LAMP[1]-40,420);g.addColorStop(0,`rgba(255,200,140,${.22*fl*a})`);g.addColorStop(1,'rgba(255,200,140,0)');M.globalAlpha=1;M.fillStyle=g;M.fillRect(300,-200,1000,1000);
 const r=R(55);for(let i=0;i<80;i++){const bx=r()*1100,by=r()*1300,sp=.4+r(),px=bx+Math.sin(t*.4*sp+i)*22+t*5*sp,py=by-t*9*sp+Math.sin(t*.7+i*1.3)*10,dl=Math.hypot(px-(LAMP[0]-110),py-(LAMP[1]-40)),br=cl(1-dl/900)*(.25+.75*Math.abs(Math.sin(t*1.3*sp+i)));
  if(br<.04)continue;M.fillStyle=`rgba(255,215,170,${.55*br*a})`;M.beginPath();M.arc(px,py,1+r()*1.8,0,TAU);M.fill()}
 M.globalCompositeOperation='source-over';M.globalAlpha=1}
function drawWall(t,rise,q){const m=camMat(t,1).translate(0,rise);setM(M,m);M.drawImage(WALLS,-60,WALLY-CP,1200,2096);if(q>0){M.globalAlpha=q;M.drawImage(WALL,-60,WALLY-CP,1200,2096);M.globalAlpha=1}
 const g=M.createLinearGradient(0,WALLY-CP,0,WALLY+90);g.addColorStop(0,'rgba(255,170,100,.0)');g.addColorStop(.02,'rgba(255,170,100,.25)');g.addColorStop(.1,'rgba(0,0,0,0)');M.globalCompositeOperation='screen';M.fillStyle=g;M.fillRect(-60,WALLY-CP,1200,140);M.globalCompositeOperation='source-over'}
function drawOutro(t){const u=stp(t-TO);if(u<B3[0].t0)return;LBX.setTransform(1,0,0,1,0,0);LBX.globalCompositeOperation='source-over';LBX.clearRect(0,0,LB.width,LB.height);setM(LBX,camMat(t,1).translate(0,TILT));const keep=X;X=LBX;rows(B3,u);for(const[k,t0,y]of ICONS)if(u>=t0)icon(k,140,y,u-t0);X=keep;
 L0X.setTransform(1,0,0,1,0,0);L0X.globalCompositeOperation='copy';L0X.drawImage(LB,0,0);L0X.globalCompositeOperation='source-over';
 setM(LBX,camMat(t,1));LBX.globalCompositeOperation='multiply';LBX.drawImage(WSH,-60,WALLY-CP,1200,2096);LBX.setTransform(1,0,0,1,0,0);LBX.fillStyle='rgb(232,222,206)';LBX.fillRect(0,0,LB.width,LB.height);
 LBX.globalCompositeOperation='destination-in';LBX.drawImage(L0,0,0);LBX.globalCompositeOperation='source-over';M.setTransform(1,0,0,1,0,0);M.drawImage(LB,0,0)}
function renderAt(t){M.setTransform(1,0,0,1,0,0);M.globalAlpha=1;M.globalCompositeOperation='source-over';M.filter='none';M.shadowColor='transparent';M.fillStyle='#05080b';M.fillRect(0,0,W*SC,H*SC);X=M;
 const p=eio(lin(t,TA,TB)),q=eio(lin(t,OA,OB)),k=t<T2?kAt(t):0,vel=(kAt(t+.02)-kAt(t-.02))/.04,m1=r1Mat(t,1-p);
 if(t>TA)drawBG2(t,p);
 if(t<TB){L1X.setTransform(SC,0,0,SC,0,0);L1X.clearRect(0,0,W,H);const keep=X;X=L1X;X.drawImage(ZP,0,0,W,H);panel(PANEL,11,t);X=keep;setM(M,m1.translate(0,-p*520));M.globalAlpha=1-p;M.drawImage(L1,0,0,W,H);M.globalAlpha=1}
 // statuen: ét objekt der glider fra panelet ned bag muren (matrix-interpolation mellem de to kameraer)
 if(t<OB+.1){const P=mlerp(m1.multiply(p1Local()),camMat(t,.9).multiply(p2Local(t)),p);
  if(p<1){drawGroup(k,vel,t);setM(M,P);M.globalAlpha=1-p;M.save();M.shadowColor='rgba(0,0,0,.45)';M.shadowOffsetX=10*SC;M.shadowOffsetY=12*SC;M.drawImage(OUTL,-12/GS,-12/GS,OUTL.width/G,OUTL.height/G);M.restore();
   TX.setTransform(1,0,0,1,0,0);TX.globalCompositeOperation='source-over';TX.clearRect(0,0,TMP.width,TMP.height);TX.drawImage(GRP,0,0);TX.globalCompositeOperation='source-atop';TX.globalAlpha=.3;TX.fillStyle=DOTG;TX.fillRect(0,0,TMP.width,TMP.height);TX.globalAlpha=1;
   M.filter='grayscale(1) contrast(1.32) brightness(1.04)';M.drawImage(TMP,0,0,IW,IH);M.filter='none';M.globalAlpha=1}
  if(p>0){setM(M,P);M.globalAlpha=p;M.drawImage(STAT2,0,0,IW,IH);M.globalAlpha=1}}
 if(t<T2){setM(M,m1);const u=stp(t);rows(B1,u);if(u>4.9&&u<6.2){const[sx,sy]=pt1(AX,AY);FOTO.shout(M,sx,sy,HEAD.fw*GS*.95,u)}
  if(u>5.3&&u<6.2){const it=L_("JEG'",5.3,84,'b'),[mx,my]=pt1(F.mouth[0],F.mouth[1]);lab(it,mx-labW(it)/2,my+28,u-5.3)}pill('Kan du rappe med?',1760,lin(u,.05,.2)-lin(u,1.2,1.35))}
 if(t>TA){const rise=(1-eo(lin(t,TA+.1,TB+.15)))*760;drawWall(t,rise,q)}
 if(t>=T2&&t<OB){const u=stp(t-T2);setM(M,camMat(t,1));M.globalAlpha=1-q;for(const row of B2){const ws=row.items.map(it=>(M.font=`${it.s}px Anton`,M.measureText(it.w).width)),tw=ws.reduce((a,w)=>a+w,0)+28*(ws.length-1);let x=(W-tw)/2;row.items.forEach((it,i)=>{if(u>=it.t)cWord(it,x,row.y,u-it.t,1);x+=ws[i]+28})}M.globalAlpha=1}
 if(t>=OA)drawOutro(t);
 M.setTransform(SC,0,0,SC,0,0);
 const bar=78*eio(lin(t,T2-.2,T2+.5))*(1-eio(lin(t,OA,OA+.45)));if(bar>.5){M.fillStyle='#000';M.fillRect(0,0,W,bar);M.fillRect(0,H-bar,W,bar)}
 if(t>TA-.1&&t<TB+.2){const a=Math.sin(PI*lin(t,TA-.1,TB+.2)),lx=lerp(-300,1400,lin(t,TA-.1,TB+.2)),g=M.createRadialGradient(lx,700,0,lx,700,900);g.addColorStop(0,`rgba(255,170,90,${.55*a})`);g.addColorStop(.5,`rgba(255,90,40,${.2*a})`);g.addColorStop(1,'rgba(0,0,0,0)');M.globalCompositeOperation='screen';M.fillStyle=g;M.fillRect(0,0,W,H);M.globalCompositeOperation='source-over'}
 M.setTransform(1,0,0,1,0,0);const night=t>=TA;FIN.grain(M,t,W*SC,H*SC,night?.06:.07,night?.26:.3,SC);FIN.dust(M,t,W*SC,H*SC,false,night?.5:1.2);
 M.globalCompositeOperation='multiply';M.drawImage(VIG,0,0);if(night&&t<OB){M.globalAlpha=.6;M.drawImage(VIG,0,0);M.globalAlpha=1}M.globalCompositeOperation='source-over'}

const FONTS=[['Anton','fonts/anton-latin-400-normal.woff2',{}],['Play','fonts/playfair-display-latin-400-italic.woff2',{style:'italic'}],['Play7','fonts/playfair-display-latin-700-italic.woff2',{style:'italic'}],['Mono','fonts/space-mono-latin-700-normal.woff2',{}]];
const fontsP=Promise.all(FONTS.map(([fam,src,desc])=>{const f=new FontFace(fam,`url(${BASE}${src})`,desc);document.fonts.add(f);return f.load().catch(()=>null)}));
const imgP=new Promise((res,rej)=>{const im=new Image();im.onload=()=>res(im);im.onerror=()=>rej(new Error('kan ikke hente '+CFG.udklip));im.src=BASE+CFG.udklip});
const ready=Promise.all([fontsP,imgP,fetch(BASE+CFG.ansigt).then(r=>r.json())]).then(([,im,js])=>{IMG=im;F=js;prepStatue();BG2=makeBG();FOG=makeFog();[WALL,WALLS,WSH]=makeWall();
 [L1,LB,L0]=[mk(W*SC,H*SC),mk(W*SC,H*SC),mk(W*SC,H*SC)];L1X=L1.getContext('2d');LBX=LB.getContext('2d');L0X=L0.getContext('2d');VIG=FIN.vig(W*SC,H*SC,{stops:[[0,1],[.45,1],[.7,.93],[.9,.8],[1,.72]]});renderAt(0)});
return{W,H,TOTAL,BPM,ready,renderAt}}
window.RapperFotoScene=RapperFotoScene})();
