// px.js – pixel-primitiver til lav-opløsnings-lærredet (180×320, hver pixel = 6×6 i videoen).
// Alt tegnes på hele pixels uden antialiasing. Ingen arc()/stroke(): kun fillRect og egne linjer/cirkler.
const PX=(()=>{
const R=(g,x,y,w,h,c)=>{if(c)g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))};
const P=(g,x,y,c)=>R(g,x,y,1,1,c);
function line(g,x0,y0,x1,y1,c,w=1){x0=Math.round(x0);y0=Math.round(y0);x1=Math.round(x1);y1=Math.round(y1);if(c)g.fillStyle=c;
 const o=Math.floor(w/2),dx=Math.abs(x1-x0),dy=-Math.abs(y1-y0),sx=x0<x1?1:-1,sy=y0<y1?1:-1;let e=dx+dy,n=0;
 while(n++<600){g.fillRect(x0-o,y0-o,w,w);if(x0===x1&&y0===y1)break;const e2=2*e;if(e2>=dy){e+=dy;x0+=sx}if(e2<=dx){e+=dx;y0+=sy}}}
function disc(g,cx,cy,r,c){if(c)g.fillStyle=c;cx=Math.round(cx);cy=Math.round(cy);const rr=r*r+r*.8;for(let y=-Math.ceil(r);y<=Math.ceil(r);y++){const w=Math.floor(Math.sqrt(Math.max(0,rr-y*y)));if(rr-y*y<0)continue;g.fillRect(cx-w,cy+y,2*w+1,1)}}
function ell(g,cx,cy,rx,ry,c){if(c)g.fillStyle=c;cx=Math.round(cx);cy=Math.round(cy);for(let y=-Math.ceil(ry);y<=Math.ceil(ry);y++){const k=1-(y*y)/((ry+.4)*(ry+.4));if(k<0)continue;const w=Math.floor(rx*Math.sqrt(k)+.3);g.fillRect(cx-w,cy+y,2*w+1,1)}}
function ring(g,cx,cy,r,c,w=1){if(c)g.fillStyle=c;cx=Math.round(cx);cy=Math.round(cy);const r1=r*r+r*.8,r0=(r-w)*(r-w)+(r-w)*.8;for(let y=-Math.ceil(r);y<=Math.ceil(r);y++)for(let x=-Math.ceil(r);x<=Math.ceil(r);x++){const d=x*x+y*y;if(d<=r1&&d>r0)g.fillRect(cx+x,cy+y,1,1)}}
// polygon (scanline, even-odd) på hele pixels
function poly(g,pts,c){if(c)g.fillStyle=c;let y0=1e9,y1=-1e9;for(const p of pts){y0=Math.min(y0,p[1]);y1=Math.max(y1,p[1])}y0=Math.floor(y0);y1=Math.ceil(y1);
 for(let y=y0;y<y1;y++){const yc=y+.5,xs=[];for(let i=0;i<pts.length;i++){const a=pts[i],b=pts[(i+1)%pts.length];if((a[1]<=yc&&b[1]>yc)||(b[1]<=yc&&a[1]>yc))xs.push(a[0]+(yc-a[1])/(b[1]-a[1])*(b[0]-a[0]))}
  xs.sort((a,b)=>a-b);for(let i=0;i+1<xs.length;i+=2){const xa=Math.round(xs[i]),xb=Math.round(xs[i+1]);if(xb>xa)g.fillRect(xa,y,xb-xa,1)}}}
const BAY=[0,8,2,10,12,4,14,6,3,11,1,9,15,7,13,5];
// dither-fyld: andel k (0..1) af pixels farves (4x4 bayer) – til gradienter og "halvgennemsigtigt"
function dith(g,x,y,w,h,c,k){if(k<=0)return;if(c)g.fillStyle=c;x=Math.round(x);y=Math.round(y);for(let j=0;j<h;j++)for(let i=0;i<w;i++){if(BAY[((y+j)&3)*4+((x+i)&3)]<k*16)g.fillRect(x+i,y+j,1,1)}}
// sprite fra tekst-kort: hvert tegn slås op i paletten ('.' = gennemsigtig)
const CACHE=new Map();
function spr(map,pal,key){const k=key||map.join('|')+JSON.stringify(pal);if(CACHE.has(k))return CACHE.get(k);const h=map.length,w=Math.max(...map.map(r=>r.length));const c=FIN.mk(w,h),x=c.getContext('2d');
 for(let j=0;j<h;j++)for(let i=0;i<map[j].length;i++){const ch=map[j][i];if(ch==='.'||ch===' ')continue;const col=pal[ch];if(!col)continue;x.fillStyle=col;x.fillRect(i,j,1,1)}CACHE.set(k,c);return c}
// tegn sprite: (x,y) = øverste venstre hjørne; f=-1 spejler; rot = antal kvarte omgange
function draw(g,c,x,y,f=1,rot=0){x=Math.round(x);y=Math.round(y);if(f===1&&!rot){g.drawImage(c,x,y);return}g.save();g.translate(x+c.width/2,y+c.height/2);if(rot)g.rotate(rot*Math.PI/2);if(f===-1)g.scale(-1,1);g.drawImage(c,-c.width/2,-c.height/2);g.restore()}
// omrids: tegn fn i et midlertidigt lærred, læg en mørk 1-px kant rundt om alt (som pixel-art-figurer)
const T1=FIN.mk(160,160),t1=T1.getContext('2d'),T2=FIN.mk(160,160),t2=T2.getContext('2d');
function outlined(g,x,y,fn,col='#120d1c',f=1,rot=0,ox=80,oy=120,pv=0){t1.setTransform(1,0,0,1,0,0);t1.clearRect(0,0,160,160);t1.translate(ox,oy);fn(t1);t1.setTransform(1,0,0,1,0,0);
 t2.globalCompositeOperation='source-over';t2.clearRect(0,0,160,160);t2.drawImage(T1,0,0);t2.globalCompositeOperation='source-in';t2.fillStyle=col;t2.fillRect(0,0,160,160);t2.globalCompositeOperation='source-over';
 g.save();g.translate(Math.round(x),Math.round(y-pv));if(rot)g.rotate(rot*Math.PI/2);if(f===-1)g.scale(-1,1);
 for(const[dx,dy]of[[1,0],[-1,0],[0,1],[0,-1]])g.drawImage(T2,-ox+dx,-oy+dy+pv);g.drawImage(T1,-ox,-oy+pv);g.restore()}
// tekst i pixel-skrift (Press Start 2P er skarp i 8/16/24/32 px)
function txt(g,s,x,y,c,sz=8,al='left',sh='#120d1c'){g.font=sz+'px PS';g.textBaseline='top';g.textAlign=al;x=Math.round(x);y=Math.round(y);const d=Math.max(1,sz/8);if(sh){g.fillStyle=sh;g.fillText(s,x+d,y+d)}g.fillStyle=c;g.fillText(s,x,y);g.textAlign='left'}
function tw(g,s,sz=8){g.font=sz+'px PS';return g.measureText(s).width}
// vindue i spil-stil: mørk bund, lys kant, afskårne hjørner
function win(g,x,y,w,h,o={}){x=Math.round(x);y=Math.round(y);w=Math.round(w);h=Math.round(h);const bg=o.bg||'#0e0b26',e1=o.e1||'#f2efe6',e2=o.e2||'#6b5bd6';
 g.globalAlpha=o.a??1;R(g,x+1,y+1,w-2,h-2,bg);g.globalAlpha=1;R(g,x+2,y,w-4,1,e1);R(g,x+2,y+h-1,w-4,1,e1);R(g,x,y+2,1,h-4,e1);R(g,x+w-1,y+2,1,h-4,e1);P(g,x+1,y+1,e1);P(g,x+w-2,y+1,e1);P(g,x+1,y+h-2,e1);P(g,x+w-2,y+h-2,e1);
 R(g,x+3,y+2,w-6,1,e2);R(g,x+3,y+h-3,w-6,1,e2);R(g,x+2,y+3,1,h-6,e2);R(g,x+w-3,y+3,1,h-6,e2);if(o.title){R(g,x+6,y-4,tw(g,o.title)+6,9,o.tc||e2);txt(g,o.title,x+9,y-3,'#f2efe6',8,'left',null)}}
// partikler: deterministiske, så hvert billede kan renderes for sig
const rnd=s=>{let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
function burst(g,cx,cy,t,n,o={}){if(t<0)return;const sp=o.sp||40,gr=o.gr??90,cols=o.cols||['#ffd23f'],life=o.life||.8;if(t>life)return;for(let i=0;i<n;i++){const a=(o.a0??0)+(o.arc??Math.PI*2)*(i/n+rnd(i+o.seed)*.6/n),v=sp*(.5+rnd(i*3.1+(o.seed||0))*.8);
 const x=cx+Math.cos(a)*v*t,y=cy+Math.sin(a)*v*t+gr*t*t;const s=o.sz||1+(rnd(i*7.7)>.7?1:0);if(o.floor!=null&&y>o.floor){R(g,x,o.floor,s+1,1,cols[i%cols.length]);continue}R(g,x,y,s,s,cols[i%cols.length])}}
function star(g,cx,cy,r,c){cx=Math.round(cx);cy=Math.round(cy);R(g,cx-r,cy,2*r+1,1,c);R(g,cx,cy-r,1,2*r+1,c);if(r>2){R(g,cx-1,cy-1,3,3,c)}}
return{R,P,line,disc,ell,ring,poly,dith,spr,draw,outlined,txt,tw,win,rnd,burst,star,BAY}})();
