// FIN — referencernes "finish", målt frame for frame på N24/N21/N27/N06/N08/N11.
// Alt her er det, der får en canvas-tegning til at ligne et FOTO af papir/film i stedet for vektor:
//  paper()   fotograferet papir: lavfrekvent mottling (4 oktaver), fibre, faste prikker
//  vig()     vignet-lag til 'multiply' (målt: midte 1.0, side .90, top .75, hjørner .55)
//  grain()   korn der skifter HVER frame (30 fps) — også oven på sort (sort = ~#171717, ikke #000)
//  dust()    støv/hår der blinker 1-3 frames
//  step()    stop-motion: objekter bevæger sig på 2'ere (15 fps), kamera/grain på 1'ere
//  bob()     kamera-bob: nyt lille spring på hvert beat (2-4 px), punch på nøgleord
//  cut()     papirklip-skygge: blød, lys, forskudt ned-højre (hævet papir)
//  rp()      håndklippet kant: polygon med let ujævn kant, "boil" når seed skifter pr. step
//  halftone() stipple-grå til sekundære figurer (ikke flad grå!)
//  brush()   tør-pensel streger (skygger på gulv)
//  smear()   lodret bevægelses-sløring til push-overgange (gennemsnit af forskudte kopier)
const FIN=(()=>{
const R=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
function noise(w,h,cell,seed){const gw=Math.ceil(w/cell)+3,gh=Math.ceil(h/cell)+3,s=mk(gw,gh),g=s.getContext('2d'),d=g.createImageData(gw,gh),r=R(seed);
 for(let i=0;i<gw*gh;i++){const v=r()*255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}
 g.putImageData(d,0,0);const c=mk(w,h),x=c.getContext('2d');x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';
 x.filter=`blur(${Math.max(1,cell*.35)}px)`;x.drawImage(s,0,0,gw,gh,-cell*1.5,-cell*1.5,gw*cell,gh*cell);return c}
// o: col, mott (styrke), fib (antal), specks, seed, dark (mørkt karton)
function paper(w,h,o={}){const c=mk(w,h),x=c.getContext('2d'),k=w/1080,sd=o.seed||1;x.fillStyle=o.col||'#e9e1d2';x.fillRect(0,0,w,h);
 x.globalCompositeOperation='soft-light';
 const oct=o.dark?[[w*.3,.22],[w*.1,.16],[w*.03,.12]]:[[w*.35,.55],[w*.12,.42],[w*.04,.3],[w*.013,.2]];
 oct.forEach(([cell,a],i)=>{x.globalAlpha=a*(o.mott??1);x.drawImage(noise(w,h,cell,sd*7+i),0,0)});
 x.globalAlpha=1;x.globalCompositeOperation='source-over';const r=R(sd*13);
 for(let i=0;i<(o.fib??1100);i++){const X0=r()*w,Y0=r()*h,l=(4+r()*24)*k,a=r()*6.283,b=(r()-.5)*1.2;
  x.strokeStyle=o.dark?`rgba(255,255,255,${.015+r()*.03})`:(r()<.55?`rgba(255,253,246,${.12+r()*.18})`:`rgba(95,84,68,${.05+r()*.09})`);
  x.lineWidth=(.5+r()*.9)*k;x.beginPath();x.moveTo(X0,Y0);x.quadraticCurveTo(X0+Math.cos(a+b)*l*.5,Y0+Math.sin(a+b)*l*.5,X0+Math.cos(a)*l,Y0+Math.sin(a)*l);x.stroke()}
 for(let i=0;i<(o.specks??160);i++){x.fillStyle=o.dark?`rgba(200,200,200,${.06+r()*.12})`:`rgba(45,38,30,${.12+r()*.4})`;x.beginPath();x.arc(r()*w,r()*h,(.5+r()*1.6)*k,0,7);x.fill()}
 // svage lyse striber ude ved kanten (lys der rammer papirets bule)
 if(!o.dark){x.globalCompositeOperation='screen';for(const [xx,a] of [[w*.04,.05],[w*.95,.04]]){const g=x.createLinearGradient(xx-60*k,0,xx+60*k,0);g.addColorStop(0,'rgba(255,250,240,0)');g.addColorStop(.5,`rgba(255,250,240,${a})`);g.addColorStop(1,'rgba(255,250,240,0)');x.fillStyle=g;x.fillRect(xx-60*k,0,120*k,h)}x.globalCompositeOperation='source-over'}
 return c}
// vignet: hvid midte -> mørk kant, bruges med 'multiply'. Elliptisk (falder hurtigere lodret).
function vig(w,h,o={}){const c=mk(w,h),x=c.getContext('2d'),k=w/1080;x.fillStyle='#fff';x.fillRect(0,0,w,h);
 const st=o.stops||[[0,1],[.36,1],[.59,.9],[.72,.77],[.84,.63],[.975,.55],[1,.54]];const pw=o.pow??1;
 x.setTransform(1,0,0,(o.ry??1.48),w*(o.cx??.5),h*(o.cy??.5));const g=x.createRadialGradient(0,0,0,0,0,864*k);
 st.forEach(([p,v])=>{v=Math.pow(v,pw);const r=Math.round(255*v),gg=Math.round(255*Math.pow(v,o.warm?1.06:1)),b=Math.round(255*Math.pow(v,o.warm?1.16:1));g.addColorStop(p,`rgb(${r},${gg},${b})`)});
 x.fillStyle=g;x.fillRect(-w,-h,w*3,h*3);return c}
// grain-fliser (gaussisk grå, middel 128) — vælges + forskydes pr. frame
let tiles=null;function mkTiles(){tiles=[];for(let n=0;n<8;n++){const s=384,c=mk(s,s),x=c.getContext('2d'),d=x.createImageData(s,s),r=R(n*101+9);
 for(let i=0;i<s*s;i++){const v=128+(r()+r()+r()+r()-2)*95;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}x.putImageData(d,0,0);tiles.push(c)}}
const pats=new WeakMap();
// a1 = 'source-over' styrke (løfter sort og giver korn i sort), a2 = 'overlay' styrke (korn i lyst papir)
function grain(X,t,w,h,a1=.055,a2=.22,px=1){if(!tiles)mkTiles();const f=Math.round(t*30),r=R(f*7919+1),tile=tiles[f%8];
 let p=pats.get(X);if(!p){p={};pats.set(X,p)}const key=f%8;if(!p[key])p[key]=X.createPattern(tile,'repeat');
 X.save();X.setTransform(px,0,0,px,-r()*384*px,-r()*384*px);X.fillStyle=p[key];
 if(a1>0){X.globalAlpha=a1;X.fillRect(0,0,w/px+800,h/px+800)}if(a2>0){X.globalAlpha=a2;X.globalCompositeOperation='overlay';X.fillRect(0,0,w/px+800,h/px+800)}X.restore()}
// støv: et par prikker pr. frame + af og til et hår (lever 2-3 frames)
function dust(X,t,w,h,dark=false,amt=1){const k=w/1080,f=Math.round(t*30),r=R(f*31+5);X.save();X.setTransform(1,0,0,1,0,0);
 const n=Math.floor(r()*3.2*amt);for(let i=0;i<n;i++){X.fillStyle=dark?`rgba(235,230,220,${.25+r()*.4})`:`rgba(30,26,22,${.3+r()*.4})`;X.beginPath();X.arc(r()*w,r()*h,(.8+r()*2.2)*k,0,7);X.fill()}
 const hb=Math.floor(f/3),rh=R(hb*977+3);if(rh()<.18*amt){const x0=rh()*w,y0=rh()*h,l=(30+rh()*70)*k;X.strokeStyle=dark?'rgba(230,225,215,.35)':'rgba(30,26,22,.35)';X.lineWidth=1.2*k;X.beginPath();X.moveTo(x0,y0);X.bezierCurveTo(x0+l*.4,y0-l*.3*rh(),x0+l*.6,y0+l*.5,x0+l*(rh()-.2),y0+l);X.stroke()}
 X.restore()}
const step=(t,f=15)=>Math.floor(t*f+1e-4)/f;
// kamera-bob: grid = sekunder mellem spring; acc = nøgle-tidspunkter (punch). Returnerer {dx,dy,rot,s}
function bob(t,grid,acc=[],amp=1){const i=Math.floor(t/grid+1e-4),r=R(i*977+3);let dy=(r()-.5)*7*amp,dx=(r()-.5)*4*amp,rot=(r()-.5)*.0018*amp,s=1;
 const fr=(t-i*grid)*30;if(fr<1)dy+=4*amp;
 for(const a of acc){const d=(t-a)*30;if(d>=0&&d<7){const q=[1,.72,.48,.3,.16,.07,.02][Math.floor(d)];s+=.03*q;dy-=12*q;rot+=.004*q*(i%2?1:-1)}}
 return {dx,dy,rot,s}}
// papirklip-skygge (kald med SC for korrekt forskydning)
function cut(X,on,SC=1,o={}){if(on){X.shadowColor=o.col||'rgba(52,44,36,.36)';X.shadowBlur=(o.b??5)*SC;X.shadowOffsetX=(o.x??6)*SC;X.shadowOffsetY=(o.y??5)*SC}else{X.shadowColor='transparent';X.shadowBlur=0;X.shadowOffsetX=0;X.shadowOffsetY=0}}
// ujævn klippekant
function rp(X,pts,amp=.9,seed=1,seg=16){X.beginPath();const r=R(seed);for(let i=0;i<pts.length;i++){const [ax,ay]=pts[i],[bx,by]=pts[(i+1)%pts.length];const L=Math.hypot(bx-ax,by-ay),n=Math.max(1,Math.round(L/seg));
 for(let j=0;j<n;j++){const q=j/n,px=ax+(bx-ax)*q,py=ay+(by-ay)*q,jx=j?(r()-.5)*2*amp:0,jy=j?(r()-.5)*2*amp:0;(i||j)?X.lineTo(px+jx,py+jy):X.moveTo(px,py)}}X.closePath()}
// halftone/stipple-mønster. mean = gråtone, spread = kornethed, clump = klumpstørrelse
function halftone(X,mean=135,spread=70,seed=5,clump=2,tint=[0,-4,-10]){const s=192,c=mk(s,s),x=c.getContext('2d'),r=R(seed);
 const sm=mk(s/clump,s/clump),sx=sm.getContext('2d'),d=sx.createImageData(s/clump,s/clump);
 for(let i=0;i<(s/clump)*(s/clump);i++){const v=mean+(r()+r()-1)*spread*1.4;d.data[i*4]=v+tint[0];d.data[i*4+1]=v+tint[1];d.data[i*4+2]=v+tint[2];d.data[i*4+3]=255}
 sx.putImageData(d,0,0);x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(sm,0,0,s,s);
 const d2=x.getImageData(0,0,s,s);for(let i=0;i<s*s;i++){const n=(r()-.5)*spread*.7;for(let ch=0;ch<3;ch++)d2.data[i*4+ch]+=n}x.putImageData(d2,0,0);
 return X.createPattern(c,'repeat')}
// tør pensel: mange tynde streger med huller
function brush(X,x0,y0,x1,y1,wd,col,seed,a=1){const r=R(seed),n=Math.ceil(wd/1.6),dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy),nx=-dy/L,ny=dx/L;X.save();X.strokeStyle=col;X.lineCap='round';
 for(let i=0;i<n;i++){const o=(i/n-.5)*wd+(r()-.5)*1.5,s0=r()*.18,s1=.62+r()*.38;X.globalAlpha=a*(.35+r()*.65);X.lineWidth=.6+r()*1.6;X.beginPath();
  const segs=3+Math.floor(r()*3);let pen=true;for(let j=0;j<=segs;j++){const q=s0+(s1-s0)*j/segs,px=x0+dx*q+nx*o,py=y0+dy*q+ny*o+(r()-.5)*1.2;if(j==0||!pen)X.moveTo(px,py);else X.lineTo(px,py);pen=r()>.12}X.stroke()}X.restore()}
// lodret smear: kopier af et lodret forud-sløret (klemt) lag over strækning v px -> glat bevægelses-sløring
let smT=null;function smear(X,src,x,y,w,h,v,n=8){if(Math.abs(v)<1.5){X.drawImage(src,x,y,w,h);return}
 const sq=Math.max(2,Math.min(64,Math.round(Math.abs(v)/n))),th=Math.max(2,Math.ceil(src.height/sq));
 if(!smT)smT=mk(src.width,th);if(smT.width!==src.width||smT.height!==th){smT.width=src.width;smT.height=th}
 const tx=smT.getContext('2d');tx.clearRect(0,0,smT.width,th);tx.imageSmoothingEnabled=true;tx.imageSmoothingQuality='high';tx.drawImage(src,0,0,src.width,th);
 const a0=X.globalAlpha;X.imageSmoothingEnabled=true;for(let i=0;i<n;i++){X.globalAlpha=a0/(i+1);X.drawImage(smT,x,y+v*(i/(n-1)-.5),w,h)}X.globalAlpha=a0}
// filt/karton-tekstur (N06, N27): farve + finkornet speckle + svage lyse/mørke fibre. rgb=[r,g,b], sp = kornstyrke
function tex(X,rgb,sp=10,seed=3,clump=1,fib=.5){const s=256,c=mk(s,s),x=c.getContext('2d'),d=x.createImageData(s,s),r=R(seed);
 const lo=mk(s/8,s/8),lx=lo.getContext('2d'),ld=lx.createImageData(s/8,s/8);for(let i=0;i<(s/8)*(s/8);i++){const v=128+(r()-.5)*90;ld.data[i*4]=ld.data[i*4+1]=ld.data[i*4+2]=v;ld.data[i*4+3]=255}lx.putImageData(ld,0,0);
 const big=mk(s,s),bx=big.getContext('2d');bx.imageSmoothingEnabled=true;bx.filter='blur(3px)';bx.drawImage(lo,0,0,s,s);const bd=bx.getImageData(0,0,s,s).data;
 for(let i=0;i<s*s;i++){const cx=clump>1?Math.floor((i%s)/clump)*clump+Math.floor(Math.floor(i/s)/clump)*clump*s:i;const rr=R(cx*7+seed)();const n=(rr+r()*.35-.67)*sp*2.2+(bd[i*4]-128)/128*sp*.5;
  d.data[i*4]=rgb[0]+n;d.data[i*4+1]=rgb[1]+n;d.data[i*4+2]=rgb[2]+n*1.05;d.data[i*4+3]=255}
 x.putImageData(d,0,0);x.lineWidth=.8;for(let i=0;i<60*fib;i++){const X0=r()*s,Y0=r()*s,a=r()*6.28,l=4+r()*14;x.strokeStyle=r()<.5?`rgba(255,255,255,${.08+r()*.12})`:`rgba(0,0,0,${.06+r()*.1})`;x.beginPath();x.moveTo(X0,Y0);x.lineTo(X0+Math.cos(a)*l,Y0+Math.sin(a)*l);x.stroke()}
 return X.createPattern(c,'repeat')}
return {R,mk,noise,paper,vig,grain,dust,step,bob,cut,rp,halftone,brush,smear,tex}})();
