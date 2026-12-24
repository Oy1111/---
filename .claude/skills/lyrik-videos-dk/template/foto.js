// FOTO — rigtige fotos og musikvideo-klip i referencernes stil (N31 grime-zine, N32 bag muren, N10 projektor, N02 VHS).
// Brug sammen med fin.js. Data til ansigtet kommer fra ansigt.py (face, eyes, mouth, chin, top i billedets pixels).
//  halftone(img,w,o)   s/h fotokopi: kontrast + prikraster i 45° (ægte halftone, ikke et filter ovenpå). Bevarer alfa.
//  duotone(img,w,o)    VHS-fortæller (N02): mørk/mellem/lys i tre farver, posteriseret
//  outline(src,r,col)  hvid klistermærke-kant rundt om et udklip (dilate af alfa) -> nyt canvas, r px større hver vej
//  torn(img,w,seed)    rektangulært foto med revet papirkant (til fotos uden udklip)
//  balaclava(X,f,k,o)  elefanthue der trækkes NED over ansigtet (k 0..1), øjenspalte, strik-tekstur, rulle-kant
//  shout(X,cx,cy,r,t)  sorte råbe-streger rundt om hovedet (N31 "SKUD")
//  seq(path,n)         indlæs en billedsekvens fra udklip_video.py; frame(list,t,fps) vælger på 2'ere
const FOTO=(()=>{
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c};
function halftone(img,w,o={}){w=Math.round(w);const h=Math.round(img.height*w/img.width),c=mk(w,h),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(img,0,0,w,h);
 const d=x.getImageData(0,0,w,h),a=d.data,cell=o.cell||6.5,ang=o.ang??.785,ca=Math.cos(ang),sa=Math.sin(ang),con=o.con??1.45,mid=o.mid??.48,mixA=o.mix??.3,lo=o.lo||[16,16,16],hi=o.hi||[241,238,230],P=2*Math.PI/cell;
 for(let y=0;y<h;y++)for(let xx=0;xx<w;xx++){const i=(y*w+xx)*4;let L=(.3*a[i]+.59*a[i+1]+.11*a[i+2])/255;L=Math.min(1,Math.max(0,(L-mid)*con+.5));
  const th=(Math.cos((xx*ca+y*sa)*P)+Math.cos((-xx*sa+y*ca)*P))*.25+.5,k=(L>th?1:0)*(1-mixA)+L*mixA;a[i]=lo[0]+(hi[0]-lo[0])*k;a[i+1]=lo[1]+(hi[1]-lo[1])*k;a[i+2]=lo[2]+(hi[2]-lo[2])*k}
 x.putImageData(d,0,0);return c}
function duotone(img,w,o={}){w=Math.round(w);const h=Math.round(img.height*w/img.width),c=mk(w,h),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(img,0,0,w,h);
 const d=x.getImageData(0,0,w,h),a=d.data,C=o.cols||[[14,14,12],[150,158,96],[236,226,204]],th=o.th||[.33,.62];
 for(let i=0;i<a.length;i+=4){const L=(.3*a[i]+.59*a[i+1]+.11*a[i+2])/255,k=L<th[0]?0:L<th[1]?1:2;a[i]=C[k][0];a[i+1]=C[k][1];a[i+2]=C[k][2]}x.putImageData(d,0,0);return c}
function outline(src,r=10,col='#fbfaf6'){const c=mk(src.width+r*2,src.height+r*2),x=c.getContext('2d');for(let i=0;i<24;i++){const a=i/24*2*Math.PI;x.drawImage(src,r+Math.cos(a)*r,r+Math.sin(a)*r)}
 x.globalCompositeOperation='source-in';x.fillStyle=col;x.fillRect(0,0,c.width,c.height);x.globalCompositeOperation='source-over';x.drawImage(src,r,r);return c}
function torn(img,w,seed=3){w=Math.round(w);const h=Math.round(img.height*w/img.width),c=mk(w,h),x=c.getContext('2d');let s=seed;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 x.beginPath();const pts=[];for(let i=0;i<=40;i++)pts.push([i/40*w,6+r()*10]);for(let i=0;i<=60;i++)pts.push([w-6-r()*10,i/60*h]);for(let i=40;i>=0;i--)pts.push([i/40*w,h-6-r()*10]);for(let i=60;i>=0;i--)pts.push([6+r()*10,i/60*h]);
 pts.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.clip();x.drawImage(img,0,0,w,h);return c}
let KNIT=null;function knit(){if(KNIT)return KNIT;const c=mk(24,24),x=c.getContext('2d');x.fillStyle='#161616';x.fillRect(0,0,24,24);
 for(let col=0;col<3;col++){const x0=col*8;for(let y=-4;y<28;y+=6){x.strokeStyle='#3a3a3a';x.lineWidth=2.2;x.beginPath();x.moveTo(x0+1,y);x.lineTo(x0+4,y+4);x.lineTo(x0+7,y);x.stroke();x.strokeStyle='#050505';x.lineWidth=1.1;x.beginPath();x.moveTo(x0+1,y+2.6);x.lineTo(x0+4,y+6.6);x.lineTo(x0+7,y+2.6);x.stroke()}
  x.fillStyle='rgba(0,0,0,.55)';x.fillRect(x0+7.4,0,1.2,24)}
 return KNIT=c}
// hovedformet hue: kuppel over issen, følger kinder og kæbe, halsrør der vider sig ud mod skuldrene
function hoodPath(X,cx,T,fy,fh,fw,chin){const hw=fw*.6,nw=fw*.4,nb=chin+fh*.62;X.moveTo(cx,T);
 X.bezierCurveTo(cx+hw*1.02,T,cx+hw*1.14,fy+fh*.02,cx+hw*1.06,fy+fh*.45);X.bezierCurveTo(cx+hw*1.0,fy+fh*.86,cx+hw*.78,chin-fh*.02,cx+nw,chin+fh*.14);
 X.bezierCurveTo(cx+nw*1.02,chin+fh*.34,cx+nw*1.2,chin+fh*.5,cx+nw*1.32,nb);X.quadraticCurveTo(cx,nb+fh*.08,cx-nw*1.32,nb);
 X.bezierCurveTo(cx-nw*1.2,chin+fh*.5,cx-nw*1.02,chin+fh*.34,cx-nw,chin+fh*.14);X.bezierCurveTo(cx-hw*.78,chin-fh*.02,cx-hw*1.0,fy+fh*.86,cx-hw*1.06,fy+fh*.45);
 X.bezierCurveTo(cx-hw*1.14,fy+fh*.02,cx-hw*1.02,T,cx,T);X.closePath();return nb+fh*.08}
// f = ansigt-data i de koordinater X tegner i (kald efter translate/scale til billedets placering). k = hvor langt huen er trukket ned (0..1).
// o.flash 0..1 = strik-mønstret lyser op (referencen blinker strikken frem i overgangene). o.hood=1: kuppel helt over issen (standard), 0: kun fra panden.
function balaclava(X,f,k,o={}){if(k<=0)return;const [fx,fy,fw,fh]=f.face,cx=fx+fw/2,ey=(f.eyes[0][1]+f.eyes[1][1])/2,ex0=Math.min(f.eyes[0][0],f.eyes[1][0]),ex1=Math.max(f.eyes[0][0],f.eyes[1][0]);
 const T=fy-fh*((o.hood??1)?.62:.2),chin=(f.chin||fy+fh*1.08)+fh*.06;X.save();const pth=new Path2D();const nbot=hoodPath(pth,cx,T,fy,fh,fw,chin);
 const bot=T+(nbot-T)*Math.min(1,k),sh=fh*.085,sx0=ex0-fw*.21,sx1=ex1+fw*.21,slit=bot>ey+sh*.6,sl=new Path2D();
 if(slit){const r=sh;sl.moveTo(sx0+r,ey-sh);sl.lineTo(sx1-r,ey-sh);sl.arc(sx1-r,ey,r,-Math.PI/2,Math.PI/2);sl.lineTo(sx0+r,ey+sh);sl.arc(sx0+r,ey,r,Math.PI/2,-Math.PI/2);sl.closePath()}
 X.beginPath();X.rect(fx-fw*3,T-fh*2,fw*7,bot-(T-fh*2));X.clip();
 const body=new Path2D();body.addPath(pth);if(slit)body.addPath(sl);
 X.save();X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=fw*.07;X.shadowOffsetX=fw*.02;X.shadowOffsetY=fw*.035;const pat=X.createPattern(knit(),'repeat');pat.setTransform(new DOMMatrix().scale(fw/120));X.fillStyle=pat;X.fill(body,'evenodd');X.restore();
 X.save();X.clip(body,'evenodd');
 // ribber der følger hovedets runding
 X.strokeStyle='rgba(255,255,255,.05)';X.lineWidth=fw*.012;for(let i=-7;i<=7;i++){const xx=cx+i*fw*.085;X.beginPath();X.moveTo(xx,T);X.quadraticCurveTo(xx+i*fw*.02,fy+fh*.5,xx+i*fw*.008,nbot);X.stroke()}
 const g=X.createRadialGradient(cx-fw*.22,fy-fh*.05,fw*.05,cx,fy+fh*.35,fw*1.05);g.addColorStop(0,`rgba(255,255,255,${.16+.3*(o.flash||0)})`);g.addColorStop(.45,'rgba(255,255,255,.02)');g.addColorStop(.8,'rgba(0,0,0,.25)');g.addColorStop(1,'rgba(0,0,0,.65)');X.fillStyle=g;X.fillRect(fx-fw*2,T-fh,fw*5,fh*4);
 const gn=X.createLinearGradient(0,chin-fh*.05,0,chin+fh*.25);gn.addColorStop(0,'rgba(0,0,0,.45)');gn.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=gn;X.fillRect(fx-fw*2,chin-fh*.05,fw*5,fh*.3);
 if(o.flash){X.globalAlpha=o.flash*.7;X.globalCompositeOperation='screen';X.fillStyle=pat;X.fillRect(fx-fw*2,T-fh,fw*5,fh*4)}X.restore();
 // kant rundt om øjenspalten (strikken er lagt dobbelt dér)
 if(slit){X.save();X.strokeStyle='#2b2b2b';X.lineWidth=fw*.05;X.stroke(sl);X.strokeStyle='rgba(255,255,255,.18)';X.lineWidth=fw*.012;X.translate(0,-fw*.012);X.stroke(sl);X.restore()}
 if(k<1){X.save();X.beginPath();X.ellipse(cx,bot-fh*.035,fw*.72,fh*.085,0,0,2*Math.PI);X.clip(pth);X.restore();
  X.fillStyle='#1c1c1c';X.beginPath();X.ellipse(cx,bot-fh*.035,fw*.7,fh*.08,0,0,2*Math.PI);X.fill();X.fillStyle=pat;X.globalAlpha=.8;X.fill();X.globalAlpha=1;
  X.strokeStyle='rgba(255,255,255,.25)';X.lineWidth=fw*.014;X.beginPath();X.ellipse(cx,bot-fh*.06,fw*.64,fh*.045,0,Math.PI*1.05,Math.PI*1.95);X.stroke()}
 X.restore()}
function shout(X,cx,cy,r,t,n=9,col='#111'){const st=Math.floor(t*15);X.save();X.strokeStyle=col;X.lineCap='round';for(let i=0;i<n;i++){const a=-Math.PI*.95+i/(n-1)*Math.PI*.9+((st*7+i*13)%5-2)*.02,l=r*(.28+((st+i)%3)*.05);
 X.lineWidth=r*.035;X.beginPath();X.moveTo(cx+Math.cos(a)*r,cy+Math.sin(a)*r*1.1);X.lineTo(cx+Math.cos(a)*(r+l),cy+Math.sin(a)*(r+l)*1.1);X.stroke()}X.restore()}
function seq(path,n,ext='png'){return Promise.all([...Array(n)].map((_,i)=>new Promise(res=>{const im=new Image();im.onload=()=>res(im);im.onerror=()=>res(null);im.src=`${path}/f_${String(i+1).padStart(4,'0')}.${ext}`})))}
const frame=(list,t,fps=15)=>list[Math.min(list.length-1,Math.max(0,Math.floor(t*fps)))];
return {mk,halftone,duotone,outline,torn,balaclava,shout,seq,frame}})();
