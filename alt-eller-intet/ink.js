// TEGNESERIE – blæk, rasterprikker (Ben-Day), forskudte farveplader, actionlinjer, lydord, figurer og rekvisitter.
// Alt tegnes i design-koordinater (1080x1920) på den globale X. T = tid på 2'ere (15 fps) -> stregerne "koger" let.
const INK='#17120e',PAPER='#f3e6c6',Y='#f8cd2b',YL='#ffe98a',R='#e2302a',RD='#9e1b1d',C='#2fa6d9',CL='#a9dcf0',MG='#dd4b86',B='#2350a8',NV='#142a63',DK='#0c1536',
 O='#f28a22',G='#43a05a',WH='#fffaf0',GR='#9a9ca3',BR='#8a5a34',GOLD='#f3b91f',SKIN='#5b3b2b';
const MR=[4,3];let BOIL=1.2;
const hs=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const fstep=()=>Math.floor(T*15+1e-4);
function jit(p,k){if(!BOIL)return p;const f=fstep();return[p[0]+(hs(p[0]*.37+p[1]*.71+f*13.1+k)-.5)*2*BOIL,p[1]+(hs(p[1]*.53-p[0]*.29+f*7.7+k)-.5)*2*BOIL]}
function pp(pts,closed=true){X.beginPath();pts.forEach((p,i)=>{const q=jit(p,i);i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1])});if(closed)X.closePath()}
function sp(pts,closed=true){const n=pts.length,P=pts.map((p,i)=>jit(p,i));X.beginPath();X.moveTo(P[0][0],P[0][1]);const N=closed?n:n-1;
 for(let i=0;i<N;i++){const p1=P[i],p2=P[(i+1)%n],p0=closed?P[(i-1+n)%n]:P[Math.max(0,i-1)],p3=closed?P[(i+2)%n]:P[Math.min(n-1,i+2)];
  X.bezierCurveTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,p2[0],p2[1])}if(closed)X.closePath()}
// fyld (forskudt farveplade) + rasterskygge + blækstreg
function inkPath(mkp,fill,o={}){const lw=o.lw??6;
 if(fill){X.save();const m=o.mr??1;X.translate(MR[0]*m,MR[1]*m);mkp();X.fillStyle=fill;X.fill();X.restore()}
 if(o.shade){X.save();mkp();X.clip();o.shade();X.restore()}
 if(lw>0){mkp();X.lineWidth=lw;X.strokeStyle=o.ink||INK;X.lineJoin='round';X.lineCap='round';X.stroke()}}
const poly=(pts,fill,o)=>inkPath(()=>pp(pts),fill,o),blob=(pts,fill,o)=>inkPath(()=>sp(pts),fill,o);
const ell=(x,y,rx,ry,fill,o={})=>inkPath(()=>{X.beginPath();X.ellipse(x,y,Math.max(.1,rx),Math.max(.1,ry),o.rot||0,0,TAU)},fill,o);
const rr=(x,y,w,h,r,fill,o)=>inkPath(()=>{X.beginPath();X.roundRect(x,y,w,h,r)},fill,o);
function line(pts,lw=6,col=INK,smooth=false){(smooth?sp:pp)(pts,false);X.lineWidth=lw;X.strokeStyle=col;X.lineJoin='round';X.lineCap='round';X.stroke()}
// ---------- rasterprikker ----------
const PC={};
function dotPat(col,cell=10,r=2.6,deg=22){const k=[col,cell,r,deg].join();if(PC[k])return PC[k];const c=FIN.mk(cell,cell),x=c.getContext('2d');x.fillStyle=col;x.beginPath();x.arc(cell/2,cell/2,r,0,TAU);x.fill();
 const p=M.createPattern(c,'repeat');p.setTransform(new DOMMatrix().rotateSelf(deg));return PC[k]=p}
function dots(col,cell,r,deg,x=-200,y=-200,w=1500,h=2400){X.fillStyle=dotPat(col,cell,r,deg);X.fillRect(x,y,w,h)}
// prikfelt hvor prikstørrelsen følger rf(x,y) 0..1 (til himle, glød og skygger – caches)
function htField(x0,y0,w,h,cell,col,rf,ang=.42){X.save();X.beginPath();X.rect(x0,y0,w,h);X.clip();X.fillStyle=col;X.beginPath();const ca=Math.cos(ang),sa=Math.sin(ang),cx=x0+w/2,cy=y0+h/2,Rr=Math.hypot(w,h)/2+cell;
 for(let v=-Rr;v<Rr;v+=cell)for(let u=-Rr;u<Rr;u+=cell){const x=cx+u*ca-v*sa,y=cy+u*sa+v*ca;if(x<x0-cell||x>x0+w+cell||y<y0-cell||y>y0+h+cell)continue;const r=cl(rf(x,y))*cell*.6;if(r>.4){X.moveTo(x+r,y);X.arc(x,y,r,0,TAU)}}X.fill();X.restore()}
function vgrad(y0,y1,stops){const g=X.createLinearGradient(0,y0,0,y1);stops.forEach(([p,c])=>g.addColorStop(p,c));return g}
// cache af statiske baggrunde (tegnes én gang i SC-opløsning)
const BGC={};
function cached(key,w,h,draw){if(!BGC[key]){const c=FIN.mk(Math.ceil(w*SC),Math.ceil(h*SC)),x=c.getContext('2d');x.setTransform(SC,0,0,SC,0,0);const k=X,kt=T,kb=BOIL;X=x;T=0;BOIL=0;draw();X=k;T=kt;BOIL=kb;BGC[key]=c}return BGC[key]}
function blit(key,x,y,w,h,draw){X.drawImage(cached(key,w,h,draw),x,y,w,h)}
// ---------- actionlinjer, burst, lydord ----------
function focusLines(cx,cy,rin,n,seed,o={}){const r=FIN.R(seed+(o.boil?fstep()*31:0));X.save();X.fillStyle=o.col||INK;X.globalAlpha*=o.a??1;X.beginPath();
 for(let i=0;i<n;i++){const a=r()*TAU,w=(o.w||.014)*(.35+r()),ri=rin*(.8+r()*.6),ro=2600;X.moveTo(cx+Math.cos(a-w)*ro,cy+Math.sin(a-w)*ro);X.lineTo(cx+Math.cos(a)*ri,cy+Math.sin(a)*ri);X.lineTo(cx+Math.cos(a+w)*ro,cy+Math.sin(a+w)*ro)}X.fill();X.restore()}
function speedLines(ang,n,seed,o={}){const r=FIN.R(seed+fstep()*17),ca=Math.cos(ang),sa=Math.sin(ang);X.save();X.strokeStyle=o.col||INK;X.globalAlpha*=o.a??.8;X.lineCap='round';
 for(let i=0;i<n;i++){const px=(o.x0??0)+r()*(o.w??1080),py=(o.y0??0)+r()*(o.h??1920),L=(o.len||260)*(.4+r());X.lineWidth=(o.lw||4)*(.5+r());X.beginPath();X.moveTo(px,py);X.lineTo(px-ca*L,py-sa*L);X.stroke()}X.restore()}
function burstPts(cx,cy,r1,r2,n,seed){const r=FIN.R(seed),P=[];for(let i=0;i<n*2;i++){const a=i/(n*2)*TAU+(r()-.5)*.1,rad=(i%2?r1:r2)*(.82+r()*.32);P.push([cx+Math.cos(a)*rad,cy+Math.sin(a)*rad])}return P}
function sfx(txt,x,y,size,rot,age,o={}){const life=o.life??1;if(age<0||age>life)return;const e=eo(cl(age/.13)),fade=1-lin(age,life-.2,life);if(fade<=0)return;
 const sc=(1.7-.7*e)*(1+.05*Math.sin(age*44)*Math.exp(-age*7));X.save();X.globalAlpha*=fade;X.translate(x,y);X.rotate(rot);X.scale(sc,sc);
 if(o.burst){const P=burstPts(0,0,size*(o.bw||1.6),size*(o.bw||1.6)*.62,o.bn||11,o.seed||7);poly(P.map(p=>[p[0]+12,p[1]+14]),INK,{lw:0,mr:0});poly(P,o.burst,{lw:8,mr:0})}
 X.font=`${size}px LG`;X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.letterSpacing=`${size*.02}px`;
 X.fillStyle=INK;X.fillText(txt,size*.07,size*.09);X.lineWidth=size*.22;X.strokeStyle=INK;X.strokeText(txt,0,0);X.lineWidth=size*.1;X.strokeStyle=o.edge||WH;X.strokeText(txt,0,0);
 const g=X.createLinearGradient(0,-size*.45,0,size*.45);g.addColorStop(0,o.c1||YL);g.addColorStop(1,o.c2||O);X.fillStyle=g;X.fillText(txt,0,0);X.restore()}
// glimt (lille 4-takket stjerne)
function glint(x,y,s,a=1,col=WH){if(s<=.5||a<=0)return;X.save();X.globalAlpha*=a;X.translate(x,y);X.fillStyle=col;X.strokeStyle=INK;X.lineWidth=3;X.beginPath();
 for(let i=0;i<8;i++){const r=i%2?s*.22:s,an=i*PI/4-PI/2;X.lineTo(Math.cos(an)*r,Math.sin(an)*r)}X.closePath();X.stroke();X.fill();X.restore()}
// tankeboble / drømmeboble med krone + sedler
function thought(x,y,r,o={}){const P=[];for(let i=0;i<11;i++){const a=i/11*TAU,b=r*(1+.13*Math.sin(i*2.3+1)),k=(i%2?.92:1.04);P.push([x+Math.cos(a)*b*1.18*k,y+Math.sin(a)*b*.9*k])}
 blob(P,o.fill||WH,{lw:7,shade:()=>{X.globalAlpha=.25;dots(C,12,3.4,30,x-r*1.3,y+r*.1,r*2.6,r*1.2)}});
 if(o.tail){const[tx,ty]=o.tail;[[.42,.17],[.68,.11],[.88,.07]].forEach(([k,s])=>ell(lerp(x,tx,k),lerp(y+r*.8,ty,k),r*s*1.2,r*s,o.fill||WH,{lw:5}))}
 if(o.crown!==false){const s=r/150;X.save();X.translate(x,y+10*s);X.scale(s,s);crown(0,0,1);X.restore()}}
function crown(x,y,s){X.save();X.translate(x,y);X.scale(s,s);poly([[-110,50],[-120,-60],[-60,-10],[0,-90],[60,-10],[120,-60],[110,50]],GOLD,{lw:7,shade:()=>{X.globalAlpha=.35;dots(O,11,3.6,20,-130,0,260,60)}});
 rr(-112,40,224,34,8,GOLD,{lw:6});[[-120,-60],[0,-90],[120,-60]].forEach(([a,b])=>ell(a,b,14,14,R,{lw:4}));ell(0,57,13,10,C,{lw:4});ell(-62,57,9,8,R,{lw:3});ell(62,57,9,8,R,{lw:3});
 line([[-70,-4],[-52,22]],5,WH);X.restore()}
// ---------- figur: silhuet i hættetrøje (fødder i 0,0, højde ~520) ----------
const PS={stand:{hip:[0,-250],sh:[0,-412],hd:[0,-476],kL:[-30,-128],fL:[-36,-14],kR:[30,-128],fR:[36,-14],eL:[-104,-300],hL:[-98,-196],eR:[104,-300],hR:[98,-196]},
 reach:{hip:[0,-250],sh:[0,-412],hd:[6,-480],kL:[-30,-128],fL:[-36,-14],kR:[30,-128],fR:[36,-14],eL:[-104,-300],hL:[-98,-196],eR:[96,-520],hR:[112,-628]},
 wide:{hip:[0,-250],sh:[0,-412],hd:[0,-476],kL:[-26,-128],fL:[-30,-10],kR:[30,-126],fR:[44,-22],eL:[-196,-420],hL:[-292,-450],eR:[196,-420],hR:[292,-450]},
 aim:{hip:[0,-250],sh:[10,-412],hd:[30,-474],kL:[-54,-125],fL:[-90,-12],kR:[46,-130],fR:[64,-12],eL:[124,-472],hL:[232,-540],eR:[86,-430],hR:[46,-470]},
 sit:{hip:[0,0],sh:[0,-170],hd:[0,-234],noLegs:1,eL:[-104,-86],hL:[-116,-4],eR:[104,-86],hR:[116,-4]},
 shield:{hip:[0,-250],sh:[0,-412],hd:[0,-476],kL:[-30,-128],fL:[-36,-14],kR:[30,-128],fR:[36,-14],eL:[-104,-300],hL:[-98,-196],eR:[110,-380],hR:[36,-470]},
 hug:{hip:[0,-250],sh:[0,-405],hd:[0,-468],kL:[-22,-128],fL:[-26,-14],kR:[22,-128],fR:[26,-14],eL:[-86,-330],hL:[44,-350],eR:[86,-330],hR:[-44,-350]},
 machete:{hip:[0,-250],sh:[0,-412],hd:[10,-476],kL:[-40,-128],fL:[-60,-14],kR:[40,-128],fR:[60,-14],eL:[-104,-300],hL:[-90,-200],eR:[130,-480],hR:[110,-590]},
 gun:{hip:[0,-250],sh:[0,-412],hd:[8,-476],kL:[-40,-128],fL:[-56,-14],kR:[36,-128],fR:[52,-14],eL:[-104,-300],hL:[-98,-196],eR:[150,-400],hR:[262,-410]},
 armsUp:{hip:[0,-250],sh:[0,-412],hd:[0,-478],kL:[-30,-128],fL:[-36,-14],kR:[30,-128],fR:[36,-14],eL:[-120,-500],hL:[-150,-610],eR:[120,-500],hR:[150,-610]}};
function runPose(ph){const s=Math.sin(ph);return{hip:[0,-240],sh:[40,-400],hd:[62,-458],kL:[36+66*s,-140],fL:[6+120*s,-30-56*Math.max(0,-s)],kR:[36-66*s,-140],fR:[6-120*s,-30-56*Math.max(0,s)],
 eL:[20-74*s,-316],hL:[52-116*s,-262-50*Math.max(0,s)],eR:[20+74*s,-316],hR:[52+116*s,-262-50*Math.max(0,-s)]}}
function mixPose(a,b,k){const o={};for(const n in a)o[n]=Array.isArray(a[n])?[lerp(a[n][0],b[n][0],k),lerp(a[n][1],b[n][1],k)]:a[n];return o}
function kidBody(p,col){X.fillStyle=X.strokeStyle=col;X.lineCap='round';X.lineJoin='round';const hp=p.hip,sh=p.sh,hd=p.hd;
 if(!p.noLegs){X.lineWidth=50;for(const s of[-1,1]){const k=s<0?p.kL:p.kR,f=s<0?p.fL:p.fR;X.beginPath();X.moveTo(hp[0]+s*24,hp[1]);X.lineTo(k[0],k[1]);X.lineTo(f[0],f[1]);X.stroke()}
  for(const f of[p.fL,p.fR]){X.beginPath();X.ellipse(f[0]+10,f[1]+4,40,21,0,0,TAU);X.fill()}}
 sp([[hp[0]-66,hp[1]+18],[hp[0]+66,hp[1]+18],[sh[0]+86,sh[1]+30],[sh[0]+60,sh[1]-16],[sh[0]-60,sh[1]-16],[sh[0]-86,sh[1]+30]]);X.fill();
 X.lineWidth=42;for(const s of[-1,1]){const e=s<0?p.eL:p.eR,h=s<0?p.hL:p.hR;X.beginPath();X.moveTo(sh[0]+s*72,sh[1]+16);X.lineTo(e[0],e[1]);X.lineTo(h[0],h[1]);X.stroke();X.beginPath();X.arc(h[0],h[1],23,0,TAU);X.fill()}
 X.beginPath();X.moveTo(hd[0]-46,hd[1]+26);X.lineTo(hd[0]+46,hd[1]+26);X.lineTo(sh[0]+44,sh[1]+12);X.lineTo(sh[0]-44,sh[1]+12);X.fill();
 X.beginPath();X.ellipse(hd[0],hd[1],56,64,0,0,TAU);X.fill();X.beginPath();X.moveTo(hd[0]-40,hd[1]-46);X.quadraticCurveTo(hd[0],hd[1]-92,hd[0]+40,hd[1]-46);X.fill()}
// o: x,y,s,flip,rim,back,eyes,chain,turn(-1..1 scaleX),rot,wings(0..1),wingL/wingR,cap,col,mach,gun
function kid(p,o={}){X.save();X.translate(o.x||0,o.y||0);if(o.rot)X.rotate(o.rot);const sx=(o.s||1)*(o.flip?-1:1)*(o.turn??1);X.scale(sx,o.s||1);
 if(o.wings>0){const w=o.wings;if(o.wingL!==false)wing(p.sh[0]-40,p.sh[1]+20,-1,w,o.flap||0);if(o.wingR!==false)wing(p.sh[0]+40,p.sh[1]+20,1,w,o.flap||0)}
 if(o.mach)atHandDraw(p.hR,-.9,()=>machete(1));
 if(o.rim){X.save();const rv=o.rimV||[-6,-3];X.translate(rv[0],rv[1]);kidBody(p,o.rim);X.restore()}
 kidBody(p,o.col||INK);
 if(!p.noLegs)for(const f of[p.fL,p.fR]){X.save();X.beginPath();X.ellipse(f[0]+10,f[1]+4,40,21,0,0,TAU);X.clip();X.fillStyle=WH;X.fillRect(f[0]-40,f[1]+9,100,30);X.restore();line([[f[0]-28,f[1]+12],[f[0]+46,f[1]+12]],3,INK)}
 const hd=p.hd;
 if(o.back)line([[hd[0],hd[1]-70],[hd[0],hd[1]+34]],4,o.seam||'#4a423a');
 else if(o.eyes!==false){X.fillStyle=o.eyeCol||WH;for(const s of[-1,1]){X.beginPath();X.ellipse(hd[0]+s*17+6,hd[1]+6,9,4.2,s*.25,0,TAU);X.fill()}}
 if(o.chain){X.save();X.lineCap='round';X.strokeStyle=INK;X.lineWidth=12;X.beginPath();X.moveTo(p.sh[0]-44,p.sh[1]+16);X.quadraticCurveTo(p.sh[0],p.sh[1]+108,p.sh[0]+44,p.sh[1]+16);X.stroke();
  X.strokeStyle=GOLD;X.lineWidth=6;X.stroke();ell(p.sh[0],p.sh[1]+70,13,15,GOLD,{lw:4});X.restore()}
 if(o.gun)atHandDraw(p.hR,o.gunA??0,()=>{X.scale(.42,.42);gun({fire:o.fire??-1})});
 X.restore()}
function atHandDraw(h,a,fn){X.save();X.translate(h[0],h[1]);X.rotate(a);fn();X.restore()}
// vinge (højre vinge mod +x når dir=1). w = udfoldning 0..1, flap = vingeslag-fase
function wing(x,y,dir,w,flap){if(w<=0)return;X.save();X.translate(x,y);X.scale(dir,1);X.rotate(-.1-.3*w+.14*Math.sin(flap));const k0=(.32+.68*w)*.8;X.scale(k0,k0);
 const arm=[[0,0],[120,-120],[260,-190],[400,-215]],at=s=>{const f=s*3,i=Math.min(2,Math.floor(f)),q=f-i;return[lerp(arm[i][0],arm[i+1][0],q),lerp(arm[i][1],arm[i+1][1],q)]};const n=9;
 for(let i=n-1;i>=0;i--){const k=i/(n-1),b=at(1-k*.85),a=lerp(-.38,1.5,k),L=lerp(360,190,k),dx=Math.cos(a),dy=Math.sin(a),nx=-dy,ny=dx,wd=lerp(58,48,k);
  blob([[b[0]+nx*wd*.5,b[1]+ny*wd*.5],[b[0]+dx*L*.6+nx*wd*.58,b[1]+dy*L*.6+ny*wd*.58],[b[0]+dx*L,b[1]+dy*L],[b[0]+dx*L*.6-nx*wd*.5,b[1]+dy*L*.6-ny*wd*.5],[b[0]-nx*wd*.5,b[1]-ny*wd*.5]],WH,{lw:5,shade:()=>{X.globalAlpha=.28;dots(C,10,3,20,-60,-60,600,500)}});
  line([[b[0]+dx*20,b[1]+dy*20],[b[0]+dx*L*.85,b[1]+dy*L*.85]],3,'#7d7a74')}
 blob([[-10,-10],[110,-150],[270,-228],[420,-236],[446,-196],[330,-140],[200,-70],[80,10],[10,40]],WH,{lw:6,shade:()=>{X.globalAlpha=.3;dots(C,10,3,20,0,-120,460,200)}});
 for(let i=0;i<5;i++){const p=at(.15+i*.17);line([[p[0]-10,p[1]+22],[p[0]+24,p[1]+46]],3,'#7d7a74')}X.restore()}
function feather(x,y,a,s){X.save();X.translate(x,y);X.rotate(a);X.scale(s,s);blob([[0,-46],[14,-20],[12,26],[0,46],[-12,26],[-14,-20]],WH,{lw:4});line([[0,-40],[0,50]],3,INK);X.restore()}
// ---------- våben (stiliseret tegneserie) ----------
function gun(o={}){const sl=o.fire>=0&&o.fire<.12?Math.sin(o.fire/.12*PI)*34:0;
 poly([[-58,-26],[182,-26],[182,-6],[96,-2],[74,14],[-24,14]],'#3c424c',{lw:7});
 X.lineWidth=10;X.strokeStyle=INK;X.beginPath();X.moveTo(18,-4);X.quadraticCurveTo(20,46,52,46);X.quadraticCurveTo(84,46,88,-2);X.stroke();line([[46,-4],[40,30]],9,INK);
 poly([[-56,-18],[30,-18],[16,156],[-70,148]],'#2b2f37',{lw:7,shade:()=>{X.globalAlpha=.5;dots(GR,8,2.2,20,-80,0,120,170)}});
 X.save();X.translate(-sl,0);rr(-64,-96,300,72,12,'#6d7684',{lw:7,shade:()=>{X.globalAlpha=.45;dots(INK,9,2.6,30,-70,-60,320,40)}});
 for(let i=0;i<6;i++)line([[-44+i*13,-88],[-44+i*13,-38]],4,INK);line([[-50,-86],[222,-86]],5,'#d6dee9');rr(70,-80,70,26,4,'#1a1d22',{lw:4});rr(214,-106,14,12,2,INK,{lw:0});X.restore();
 rr(226,-78,26,40,4,'#2a2e35',{lw:5});
 // handske: fingre rundt om grebet + tommel
 for(let i=0;i<3;i++)rr(-4,34+i*38,74,36,18,'#1b1e24',{lw:5});rr(-30,-8,120,34,17,'#22262d',{lw:5});blob([[-90,0],[-20,-14],[-6,60],[-30,150],[-96,120]],'#15171c',{lw:5});line([[-80,20],[-84,110]],4,'#5c6470')}
function muzzleBurst(x,y,ang,k,s=1){if(k<0||k>.24)return;const a=1-k/.24;X.save();X.translate(x,y);X.rotate(ang);X.scale(s*(.7+.6*a),s*(.7+.6*a));
 poly(burstPts(110,0,140,60,9,11),Y,{lw:7,mr:0});poly(burstPts(90,0,80,36,7,5),WH,{lw:0,mr:0});X.restore()}
function casing(x,y,a,s){X.save();X.translate(x,y);X.rotate(a);X.scale(s,s);rr(-40,-18,80,36,6,'#e0a63a',{lw:5,shade:()=>{X.fillStyle='rgba(255,255,255,.5)';X.fillRect(-36,-14,72,8)}});
 line([[-28,-18],[-28,18]],4,INK);X.font='26px BG';X.fillStyle=INK;X.textAlign='center';X.textBaseline='middle';X.fillText('9MM',8,2);X.restore()}
function machete(s=1){X.save();X.scale(s,s);poly([[-14,0],[14,0],[16,-60],[-16,-60]],'#3b2a1c',{lw:6});poly([[-18,-60],[26,-60],[40,-330],[0,-400],[-24,-320]],'#cfd6de',{lw:6,shade:()=>{X.fillStyle='rgba(255,255,255,.7)';X.fillRect(-4,-380,10,310)}});X.restore()}
// ---------- rekvisitter ----------
function bill(x,y,a,s,o={}){X.save();X.translate(x,y);X.rotate(a);X.scale(s,s);rr(-150,-70,300,140,10,'#c9e3b3',{lw:6,shade:()=>{X.globalAlpha=.4;dots(G,9,2.6,15,-150,-70,300,140)}});
 rr(-134,-54,268,108,6,null,{lw:3,ink:'#2e6b3a'});ell(-74,0,40,40,'#a7d08e',{lw:4});X.font='60px BG';X.fillStyle='#1f4f2a';X.textAlign='center';X.textBaseline='middle';X.fillText(o.v||'1000',56,4);X.restore()}
function brick(x,y,a,s,o={}){X.save();X.translate(x,y);X.rotate(a);X.scale(s,s);rr(-150,-95,300,190,26,'#d9b77a',{lw:7,shade:()=>{X.globalAlpha=.35;dots(BR,10,3,25,-150,10,300,90)}});
 for(const k of[-.5,0,.5])line([[-150,k*150-30],[150,k*150+30]],5,'#a77f45');line([[-60,-95],[-40,95]],5,'#a77f45');line([[70,-95],[50,95]],5,'#a77f45');
 if(o.cut>0){line([[-120,-6],[lerp(-120,130,o.cut),6]],6,INK)}
 X.save();X.rotate(-.12);rr(-80,-36,160,72,8,null,{lw:5,ink:R});X.font='58px LG';X.fillStyle=R;X.textAlign='center';X.textBaseline='middle';X.fillText('1 KG',0,4);X.restore();X.restore()}
function knife(x,y,a,s){X.save();X.translate(x,y);X.rotate(a);X.scale(s,s);poly([[0,-18],[260,-18],[330,6],[0,22]],'#d9dee5',{lw:6,shade:()=>{X.fillStyle='rgba(255,255,255,.8)';X.fillRect(10,-12,250,8)}});rr(-150,-24,150,48,14,INK,{lw:5});
 [-110,-60].forEach(a=>ell(a,0,7,7,GR,{lw:2}));X.restore()}
function heart(x,y,s,fill=R,o={}){X.save();X.translate(x,y);X.scale(s,s);inkPath(()=>{X.beginPath();X.moveTo(0,70);X.bezierCurveTo(-140,-20,-90,-120,0,-60);X.bezierCurveTo(90,-120,140,-20,0,70);X.closePath()},fill,{lw:o.lw??8,
 shade:()=>{X.globalAlpha=.4;dots(RD,10,3.4,25,0,-120,140,200)}});if(o.hl!==false)line([[-62,-54],[-80,-20]],9,'rgba(255,255,255,.85)');X.restore()}
function moon(x,y,r,o={}){ell(x,y,r,r,o.col||Y,{lw:o.lw??9,shade:()=>{X.globalAlpha=.42;dots(O,14,4.6,20,x-r,y-r*.1,r*2,r*1.2);X.globalAlpha=.32;dots(O,14,3,20,x-r,y-r,r*.9,r*2)}});
 const cr=[[-.35,-.25,.16],[.28,-.4,.1],[.3,.15,.2],[-.2,.42,.12],[-.48,.12,.08],[.05,-.05,.07]];cr.forEach(([a,b,s])=>ell(x+a*r,y+b*r,s*r,s*r*.92,'rgba(214,150,30,.55)',{lw:3,mr:0,ink:'rgba(23,18,14,.55)'}))}
function cloud(x,y,s,fill=WH,o={}){X.save();X.translate(x,y);X.scale(s,s);const B=[[-150,10,66],[-80,-40,84],[14,-66,96],[108,-36,80],[172,8,58]];
 const shp=(g,ox=0,oy=0)=>{X.beginPath();B.forEach(([a,b,r])=>{X.moveTo(a+ox+r+g,b+oy);X.arc(a+ox,b+oy,r+g,0,TAU)});X.rect(-210+ox-g,10+oy,410+2*g,52+g)};
 shp(o.lw??6);X.fillStyle=o.ink||INK;X.fill();X.save();shp(0,MR[0]*.5,MR[1]*.5);X.fillStyle=fill;X.fill();X.restore();
 X.save();shp(0);X.clip();if(o.shade!==null){X.globalAlpha=.3;dots(o.dot||C,11,3.4,30,-240,0,480,90)}X.restore();X.restore()}
// boligblok set forfra (x,y = nederste venstre hjørne)
function blockFront(x,y,w,h,fl,co,seed,o={}){const fh=h/fl,cw=w/co,r=FIN.R(seed);poly([[x,y],[x+w,y],[x+w,y-h],[x,y-h]],o.wall||'#b6b1a6',{lw:7,shade:()=>{X.globalAlpha=.3;dots(INK,10,2.6,30,x,y-h,w*.4,h)}});
 for(let f=0;f<fl;f++){line([[x,y-f*fh],[x+w,y-f*fh]],4,INK);for(let c=0;c<co;c++){const lit=r()<(o.lit??.45),wx=x+c*cw+cw*.18,wy=y-(f+1)*fh+fh*.2;
  rr(wx,wy,cw*.64,fh*.55,3,lit?(o.litCol||Y):(o.dark||NV),{lw:4});if(lit&&o.people&&r()<.5){X.fillStyle=INK;X.beginPath();X.ellipse(wx+cw*.32,wy+fh*.3,cw*.09,fh*.12,0,0,TAU);X.fill();X.fillRect(wx+cw*.2,wy+fh*.38,cw*.24,fh*.2)}}}}
// globus
function globe(x,y,r,rot,o={}){X.save();ell(x,y,r,r,'#2a7fd0',{lw:9});X.beginPath();X.arc(x,y,r-4,0,TAU);X.clip();
 const L=[[[-.6,-.5],[-.2,-.62],[.05,-.3],[-.15,-.05],[-.5,-.1]],[[-.3,.05],[0,.08],[.08,.5],[-.12,.7],[-.3,.35]],[[.25,-.55],[.7,-.45],[.75,-.1],[.45,0],[.3,-.25]],[[.45,.25],[.7,.3],[.62,.55],[.45,.48]]];
 for(let k=-1;k<=1;k++)L.forEach((pl,i)=>{const P=pl.map(([a,b])=>[x+(a+((rot+k*2.2)%2.2+2.2)%2.2-1.1)*r,y+b*r]);blob(P,G,{lw:5})});
 X.globalAlpha=.45;dots(INK,12,4,30,x+r*.1,y-r,r,r*2);X.globalAlpha=1;X.restore();line([[x-r*.55,y-r*.62],[x-r*.3,y-r*.8]],10,'rgba(255,255,255,.8)')}
// stjerne-bølger (sunburst)
function sunburst(cx,cy,n,rot,c1,c2,a=1){X.save();X.globalAlpha*=a;X.fillStyle=c1;X.fillRect(cx-2600,cy-2600,5200,5200);X.fillStyle=c2;X.beginPath();for(let i=0;i<n;i++){const a0=rot+i/n*TAU,a1=a0+TAU/n/2;X.moveTo(cx,cy);X.lineTo(cx+Math.cos(a0)*2600,cy+Math.sin(a0)*2600);X.lineTo(cx+Math.cos(a1)*2600,cy+Math.sin(a1)*2600)}X.fill();X.restore()}
// knytnæve med langfinger (fra neden, håndled ved 0,0, peger op)
function fingerHand(o={}){const rim=o.rim||Y;const draw=(col)=>{X.fillStyle=col;X.beginPath();X.roundRect(-70,-40,140,420,50);X.fill();X.beginPath();X.roundRect(-110,-230,220,210,60);X.fill();
  X.beginPath();X.roundRect(-34,-430,68,250,34);X.fill();X.beginPath();X.roundRect(-150,-190,90,80,40);X.fill()};
 X.save();X.translate(-7,-4);draw(rim);X.restore();draw(INK);
 X.strokeStyle='#5d5650';X.lineWidth=4;X.lineCap='round';[[-104,-150],[-40,-160],[36,-160],[92,-150]].forEach(([a,b])=>{X.beginPath();X.moveTo(a,b);X.quadraticCurveTo(a+14,b-24,a+30,b);X.stroke()});
 line([[-90,-110],[-10,-100]],4,'#5d5650');line([[-18,-330],[-18,-300]],4,'#5d5650');ell(0,-405,16,12,'#3a3530',{lw:0})}

function fist(o={}){const draw=c=>{X.fillStyle=c;X.beginPath();X.roundRect(-92,40,184,520,60);X.fill();X.beginPath();X.roundRect(-160,-120,320,230,72);X.fill();for(let i=0;i<4;i++){X.beginPath();X.roundRect(-150+i*76,-150,72,118,34);X.fill()}};
 X.save();X.translate(-7,-6);draw(o.rim||GOLD);X.restore();draw(INK);X.strokeStyle='#5d5650';X.lineWidth=5;X.lineCap='round';
 for(let i=1;i<4;i++){X.beginPath();X.moveTo(-150+i*76,-130);X.lineTo(-150+i*76,-60);X.stroke()}X.beginPath();X.moveTo(-150,10);X.quadraticCurveTo(-20,-30,90,20);X.stroke();X.beginPath();X.moveTo(-60,60);X.lineTo(100,48);X.stroke()}
