// OVERVÅGNING – rekvisitter til "HerEllerHabez". Tegnet i gråtoner (feedet farves bagefter: CCTV-grøn eller termisk).
// I termisk: lyst = varmt (kroppe, motor, hænder), mørkt = koldt. Ingen rigtige personer; hovedpersonen er en anonym figur i hættetrøje.
const hx6=x=>x.length===4?'#'+x[1]+x[1]+x[2]+x[2]+x[3]+x[3]:x;
const mixH=(a,b,k)=>{a=hx6(a);b=hx6(b);const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16));const A=h(a),C=h(b);return'#'+A.map((v,i)=>Math.round(lerp(v,C[i],cl(k))).toString(16).padStart(2,'0')).join('')};
const rect=(x,y,w,h,c)=>{X.fillStyle=c;X.fillRect(x,y,w,h)};
const circ=(x,y,r,c)=>{X.fillStyle=c;X.beginPath();X.arc(x,y,Math.max(0,r),0,TAU);X.fill()};
const poly=(P,c)=>{X.fillStyle=c;X.beginPath();P.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.closePath();X.fill()};
const ell=(x,y,rx,ry,c,rot=0)=>{X.fillStyle=c;X.beginPath();X.ellipse(x,y,Math.max(0,rx),Math.max(0,ry),rot,0,TAU);X.fill()};
function rrect(x,y,w,h,r){X.beginPath();X.roundRect(x,y,w,h,r)}
function rr2(x,y,w,h,r,c){rrect(x,y,w,h,r);X.fillStyle=c;X.fill()}
function glow(x,y,r,col,a){if(a<=0)return;col=hx6(col);const g=X.createRadialGradient(x,y,0,x,y,r);const [R1,G1,B1]=[1,3,5].map(i=>parseInt(col.substr(i,2),16));
 g.addColorStop(0,`rgba(${R1},${G1},${B1},${a})`);g.addColorStop(1,`rgba(${R1},${G1},${B1},0)`);X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r)}
function limb(a,b,w,col,bend=0){X.strokeStyle=col;X.lineWidth=w;X.lineCap='round';X.beginPath();X.moveTo(a[0],a[1]);X.quadraticCurveTo((a[0]+b[0])/2+bend*.5,(a[1]+b[1])/2+bend,b[0],b[1]);X.stroke();X.lineCap='butt'}
function txt(s,x,y,fs,col,o={}){X.save();X.font=`${o.font==='BSD'?fs+'px BSD':fs+'px VT'}`;X.fillStyle=col;X.textAlign=o.al||'center';if(o.rot){X.translate(x,y);X.rotate(o.rot);x=0;y=0}X.fillText(s,x,y);X.restore()}
// lys-pøl fra gadelampe (blød cirkel på jorden)
function pool(x,y,rx,ry,a=.5){X.save();X.translate(x,y);X.scale(1,ry/rx);glow(0,0,rx,'#ffffff',a);X.restore()}

// ---------- jorden og vægge ----------
function ground(y0,c1='#2a2a2a',c2='#121212',lines=0){const g=X.createLinearGradient(0,y0,0,H+200);g.addColorStop(0,c1);g.addColorStop(1,c2);X.fillStyle=g;X.fillRect(-200,y0,W+400,H+400-y0);
 if(lines){X.strokeStyle='rgba(255,255,255,.07)';X.lineWidth=3;for(let i=-6;i<=6;i++){X.beginPath();X.moveTo(540+i*60,y0);X.lineTo(540+i*260,H+200);X.stroke()}for(let k=1;k<9;k++){const y=y0+(H+200-y0)*Math.pow(k/9,1.7);X.beginPath();X.moveTo(-200,y);X.lineTo(W+200,y);X.stroke()}}}
function brickWall(x,y,w,h,col='#3a3a3a',o={}){rect(x,y,w,h,col);X.strokeStyle=o.mort||'rgba(0,0,0,.35)';X.lineWidth=3;const bh=o.bh||34,bw=o.bw||96;
 X.beginPath();for(let yy=y;yy<y+h;yy+=bh){X.moveTo(x,yy);X.lineTo(x+w,yy);const off=((yy-y)/bh)%2?bw/2:0;for(let xx=x+off;xx<x+w;xx+=bw){X.moveTo(xx,yy);X.lineTo(xx,Math.min(y+h,yy+bh))}}X.stroke()}
// boligblok-facade: vinduer i et gitter. lit(r,c) -> 0..1 lys i vinduet
function block(x,y,w,h,cols,rows,o={}){rect(x,y,w,h,o.col||'#3c3c3c');const mx=w*.06,my=h*.04,cw=(w-2*mx)/cols,rh=(h-2*my)/rows,ww=cw*.62,wh=rh*.55,out=[];
 for(let r=0;r<rows;r++){// altan-bånd
  rect(x,y+my+r*rh+rh*.78,w,rh*.1,o.band||'#4a4a4a');
  for(let k=0;k<cols;k++){const cx=x+mx+k*cw+(cw-ww)/2,cy=y+my+r*rh+rh*.14,l=o.lit?o.lit(r,k):0;rect(cx,cy,ww,wh,mixH(o.win||'#141414','#f0f0f0',l));if(l>.05)glow(cx+ww/2,cy+wh/2,ww*.9,'#ffffff',l*.22);
   X.strokeStyle='rgba(0,0,0,.5)';X.lineWidth=3;X.strokeRect(cx,cy,ww,wh);out.push({r,k,x:cx,y:cy,w:ww,h:wh})}}
 return out}
function streetLamp(x,y,hgt,on=1){rect(x-7,y-hgt,14,hgt,'#2a2a2a');rect(x-7,y-hgt,90,12,'#2a2a2a');rr2(x+56,y-hgt+8,56,18,6,on?'#f4f4f4':'#555');if(on){glow(x+84,y-hgt+20,220,'#ffffff',.4)}}
function door(x,y,w,h,open=0,light=0){rect(x-10,y-h-10,w+20,h+10,'#1e1e1e');rect(x,y-h,w,h,light?mixH('#101010','#e8e8e8',light):'#0c0c0c');
 if(open<1){X.save();const ww=w*(1-open*.85);rect(x,y-h,ww,h,'#4a4a4a');rect(x+ww-26,y-h*.52,10,46,'#8a8a8a');rect(x+20,y-h+30,ww-40,h*.35,'#2a2a2a');X.restore()}}

// ---------- figur (hættetrøje). Fødder i (x,y), højde ca. 600*s. o.side: profil (dir=1 mod højre), o.walk: gangfase (rad)
// arme: o.aL/o.eL/o.aR/o.eR (0 = hænger ned; + = ud til siden / frem). Returnerer håndpositioner i verden.
function fig(x,y,s,o={}){const tone=o.tone||'#4a4a4a',pant=o.pant||'#383838',skin=o.skin||'#9a9a9a',dir=o.dir||1,side=!!o.side,ph=o.walk;
 X.save();X.translate(x,y);X.scale(s*(side?dir:1),s);
 if(!o.noShadow)ell(0,4,120,22,'rgba(0,0,0,.4)');
 const sw=ph==null?0:Math.sin(ph),lift=ph==null?0:Math.max(0,Math.cos(ph));
 // ben
 const hipY=-270,legW=side?44:46;
 if(side){const a1=sw*.45,a2=-sw*.45;[[a2,mixH(pant,'#000000',.3)],[a1,pant]].forEach(([a,c_],n)=>{const kx=Math.sin(a)*130,ky=hipY+Math.cos(a)*130,fx=kx+Math.sin(a-.25*(n?1:-1)*Math.abs(sw))*140,fy=Math.min(0,ky+140-(n?lift:1-lift)*14);
   limb([0,hipY],[kx,ky],legW,c_);limb([kx,ky],[fx,fy],legW-6,c_);rr2(fx-24,fy-16,70,26,10,o.shoe||'#d8d8d8')})}
 else{const spread=o.spread??30;[[-1,sw],[1,-sw]].forEach(([sd,w_])=>{const fx=sd*(spread+8),fy=-Math.max(0,w_)*24;limb([sd*24,hipY],[fx,fy-10],legW,pant);rr2(fx-30,fy-22,60,26,10,o.shoe||'#d8d8d8')})}
 // torso
 const shY=-452,shX=side?30:64,hpX=side?36:52;
 const torso=()=>{X.fillStyle=tone;X.beginPath();X.moveTo(-shX,shY+10);X.quadraticCurveTo(-shX-6,shY-14,-shX+30,shY-20);X.lineTo(shX-30,shY-20);X.quadraticCurveTo(shX+6,shY-14,shX,shY+10);X.lineTo(hpX+4,hipY+16);X.lineTo(-hpX-4,hipY+16);X.closePath();X.fill();
  if(!side&&!o.back&&!o.police){X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=4;X.beginPath();X.moveTo(-34,hipY-10);X.quadraticCurveTo(0,hipY-60,34,hipY-10);X.stroke();// lomme
   X.strokeStyle='rgba(230,230,230,.6)';X.lineWidth=3;X.beginPath();X.moveTo(-12,shY-10);X.lineTo(-14,shY+60);X.moveTo(12,shY-10);X.lineTo(14,shY+60);X.stroke()}
  rect(-hpX-4,hipY+4,2*hpX+8,18,mixH(tone,'#000000',.25))};
 // arme
 const arm=(sd,a,e,front)=>{const sx=sd*(side?10:shX-14),sy=shY+12,ex=sx+sd*Math.sin(a)*112,ey=sy+Math.cos(a)*112,hx=ex+sd*Math.sin(a+e)*104,hy=ey+Math.cos(a+e)*104;
  limb([sx,sy],[ex,ey],40,front?tone:mixH(tone,'#000000',.25));limb([ex,ey],[hx,hy],34,front?tone:mixH(tone,'#000000',.25));circ(hx,hy,19,o.glove?'#1a1a1a':skin);return[hx,hy]};
 const H_={};
 if(side){H_.b=arm(1,o.aR??(ph==null?.1:-sw*.5),o.eR??.2,false);torso();H_.f=arm(1,o.aL??(ph==null?.1:sw*.5),o.eL??.25,true)}
 else{torso();H_.L=arm(-1,o.aL??.12,o.eL??.05,true);H_.R=arm(1,o.aR??.12,o.eR??.05,true)}
 // hoved
 const hy=-528+(o.headDy||0),hxo=o.headDx||0;
 if(o.police){circ(hxo,hy,48,skin);rr2(hxo-56,hy-62,112,36,10,'#1a1a1a');rect(hxo-(side?20:64),hy-30,side?96:128,12,'#111');circ(hxo,hy-46,9,'#cfcfcf');
  if(!side){rect(-shX+8,shY,2*shX-16,150,'#8a8a8a');rect(-shX+8,shY+96,2*shX-16,14,'#e6e6e6');rect(-shX+8,shY+124,2*shX-16,8,'#e6e6e6');txt('POLITI',0,shY+70,40,'#111',{font:'BSD'})}
  else{rect(-30,shY,72,150,'#8a8a8a');rect(-30,shY+96,72,14,'#e6e6e6')}}
 else if(o.cap){circ(hxo,hy,48,skin);rr2(hxo-50,hy-58,100,40,18,o.capCol||'#222');if(side)rect(hxo+20,hy-26,60,12,o.capCol||'#222');else rect(hxo-56,hy-24,112,10,o.capCol||'#222');
  if(!side&&!o.back)ell(hxo,hy+6,30,26,mixH(skin,'#000000',.15))}
 else{// hætte
  X.fillStyle=mixH(tone,'#000000',.12);X.beginPath();X.ellipse(hxo,hy-4,62,70,0,0,TAU);X.fill();
  if(!o.back){X.fillStyle='#050505';X.beginPath();side?X.ellipse(hxo+30,hy+4,26,44,0,0,TAU):X.ellipse(hxo,hy+8,38,48,0,0,TAU);X.fill();
   if(o.face){ell(hxo-(side?-24:0),hy+10,24,32,skin)}}}
 X.restore();
 const w=p=>[x+p[0]*s*(side?dir:1),y+p[1]*s];const r={head:w([hxo,hy])};for(const k in H_)r[k]=w(H_[k]);return r}
// figur set ovenfra (helikopter): hoved + skuldre
function topFig(x,y,s,ang,o={}){X.save();X.translate(x,y);X.rotate(ang);X.scale(s,s);ell(10,14,56,34,'rgba(0,0,0,.35)');
 const ph=o.walk;if(ph!=null){const sw=Math.sin(ph)*26;ell(-16,sw,15,30,o.leg||'#b8b8b8');ell(16,-sw,15,30,o.leg||'#b8b8b8')}
 ell(0,0,46,26,o.body||'#d8d8d8');if(o.armUp){limb([30,0],[54,-40],18,o.body||'#d8d8d8')}circ(0,-2,20,o.head||'#ffffff');X.restore()}

// ---------- hænder (nærbillede). (x,y) = håndfladens midte, rot, s; o.sleeve: ærmefarve, o.fist, o.glove
function hand(x,y,s,rot,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);const sk=o.glove?'#1c1c1c':(o.skin||'#a8a8a8'),sd=mixH(sk,'#000000',.25);
 rr2(-260,-62,190,124,30,o.sleeve||'#3a3a3a');rect(-90,-66,22,132,mixH(o.sleeve||'#3a3a3a','#000000',.3));
 rr2(-78,-52,112,104,36,sk);
 if(o.fist){[-36,-12,12,36].forEach((yy,i)=>rr2(20,yy-14,48,28,13,i%2?sk:sd))}
 else{[-38,-13,12,36].forEach((yy,i)=>{rr2(24,yy-12,(i===0||i===3)?66:84,24,12,sk);X.strokeStyle='rgba(0,0,0,.3)';X.lineWidth=3;X.beginPath();X.moveTo(26,yy+12);X.lineTo(70,yy+12);X.stroke()})}
 X.save();X.translate(-10,-50);X.rotate(o.fist?-.2:-.7);rr2(0,-14,70,28,13,sd);X.restore();
 X.restore()}

// ---------- varer ----------
function baggie(x,y,s,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr2(-40,-52,80,104,8,'rgba(230,230,230,.35)');rr2(-34,-14,68,60,10,o.pow||'#f2f2f2');rect(-40,-52,80,12,'#9a9a9a');
 X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=3;X.strokeRect(-40,-52,80,104);X.restore()}
function brick(x,y,s,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr2(-90,-56,180,112,14,o.col||'#bdbdbd');
 X.strokeStyle='rgba(0,0,0,.28)';X.lineWidth=5;X.beginPath();X.moveTo(-90,-20);X.lineTo(90,-8);X.moveTo(-90,24);X.lineTo(90,30);X.moveTo(-30,-56);X.lineTo(-24,56);X.moveTo(40,-56);X.lineTo(34,56);X.stroke();
 rect(-90,-56,180,10,'rgba(255,255,255,.35)');if(o.stamp){circ(0,0,22,'#3a3a3a');txt('★',0,12,34,'#d0d0d0')}X.restore()}
// pengebundt (stiliseret, ikke en rigtig seddel)
function cash(x,y,s,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);const n=o.n??4;for(let i=n-1;i>=0;i--){rr2(-80+i*3,-40-i*7,160,80,6,i?'#8a8a8a':'#b4b4b4')}
 X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=3;X.strokeRect(-70,-32,140,64);circ(-40,0,16,'#7a7a7a');txt('1000',30,12,34,'#3a3a3a');if(o.band!==0)rect(-12,-44-n*7,24,90+n*7,'#e8e8e8');X.restore()}
function bill(x,y,s,rot,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s*(o.flip??1));rr2(-80,-40,160,80,6,'#b0b0b0');X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=3;X.strokeRect(-70,-32,140,64);circ(-40,0,16,'#7a7a7a');X.restore()}
function moneyRain(T,t0,n,seed,y0=600,y1=1800,a=1){const r=R(seed);for(let i=0;i<n;i++){const d=r()*.6,u=T-t0-d;if(u<0)continue;const x=80+r()*920,sp=420+r()*300,y=y0-200+u*sp;if(y>y1)continue;
 bill(x+Math.sin(u*4+i)*60,y,.6+r()*.3,Math.sin(u*3+i)*1.2,{flip:Math.cos(u*7+i)})}}
// politibil (dansk, stiliseret) – 3/4 forfra-ish side. (x,y) = midt under bilen, s; o.lights: blink-fase (0/1), o.door: åben 0..1
function policeCar(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.dir||1),s);
 ell(0,8,420,40,'rgba(0,0,0,.45)');
 X.fillStyle='#d8d8d8';X.beginPath();X.moveTo(-400,-40);X.quadraticCurveTo(-410,-150,-330,-170);X.lineTo(-170,-190);X.quadraticCurveTo(-100,-300,20,-300);X.lineTo(170,-296);X.quadraticCurveTo(250,-290,300,-190);X.lineTo(380,-170);X.quadraticCurveTo(420,-150,410,-40);X.closePath();X.fill();
 // ruder
 poly([[-140,-196],[-80,-282],[10,-286],[10,-196]],'#1a1a1a');poly([[30,-196],[30,-286],[150,-282],[260,-196]],'#1a1a1a');
 // ternet bånd (battenburg) + POLITI
 for(let i=0;i<16;i++){rect(-390+i*50,-150,50,40,i%2?'#2c2c2c':'#f0f0f0');rect(-390+i*50,-110,50,40,i%2?'#f0f0f0':'#2c2c2c')}
 txt('POLITI',0,-208,62,'#202020',{font:'BSD'});
 // hjul
 [[-250,-40],[250,-40]].forEach(([wx,wy])=>{circ(wx,wy,72,'#0c0c0c');circ(wx,wy,40,'#7a7a7a');circ(wx,wy,14,'#2a2a2a')});
 rect(-410,-70,40,26,'#f4f4f4');rect(372,-70,40,26,'#9a9a9a');
 // lysbjælke
 rr2(-90,-322,180,26,8,'#3a3a3a');const L=o.lights??-1;if(L>=0){rr2(-86,-320,84,22,6,L?'#ffffff':'#555');rr2(2,-320,84,22,6,L?'#555':'#ffffff');glow(L?-44:44,-310,260,'#ffffff',.55)}
 if(o.door){X.save();X.translate(10,-196);X.scale(1-o.door*.7,1);rect(0,0,150,190,'#c8c8c8');X.restore()}
 X.restore()}
// rødt/blåt politilys som accent (kun rødt i denne stil): blinker
function policeGlow(x,y,r,on){if(!on)return;glow(x,y,r,'#ff2a2a',.55)}
function cellBars(x,y,w,h,k,o={}){const yy=y-(1-eo(cl(k)))*h;X.save();X.beginPath();X.rect(x,y,w,h);X.clip();rect(x,yy-30,w,30,'#9a9a9a');for(let i=0;i<=8;i++){const bx=x+i*w/8;rect(bx-9,yy-30,18,h+30,'#a8a8a8');rect(bx-9,yy-30,5,h+30,'#d8d8d8')}rect(x,yy+h*.55,w,22,'#9a9a9a');X.restore()}
function bench(x,y,w){rect(x,y,w,30,'#4a4a4a');rect(x+20,y+30,20,70,'#2a2a2a');rect(x+w-40,y+30,20,70,'#2a2a2a')}
function phone(x,y,s,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr2(-80,-160,160,320,24,'#111');rr2(-70,-148,140,296,16,o.scr||'#d0d0d0');X.restore()}
function scaleDev(x,y,s,val,o={}){X.save();X.translate(x,y);X.scale(s,s);rr2(-120,-30,240,60,10,'#2a2a2a');rr2(-130,-46,260,26,8,'#8a8a8a');rr2(-60,0,120,26,4,'#0c0c0c');txt(val,0,23,30,'#f4f4f4');X.restore()}
function bowl(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);ell(0,-10,150,40,'#c8c8c8');X.fillStyle='#9a9a9a';X.beginPath();X.ellipse(0,-10,150,40,0,0,PI);X.lineTo(-150,-10);X.fill();
 X.beginPath();X.moveTo(-150,-10);X.quadraticCurveTo(-140,90,0,96);X.quadraticCurveTo(140,90,150,-10);X.fillStyle='#8a8a8a';X.fill();const f=o.fill??1;if(f>0){X.fillStyle=o.pow||'#f4f4f4';X.beginPath();X.ellipse(0,-14,128*f,30*f,0,0,TAU);X.fill();X.beginPath();X.ellipse(0,-22,90*f,34*f,0,PI,TAU);X.fill()}X.restore()}
function moneyCounter(x,y,s,val,T,run){X.save();X.translate(x,y);X.scale(s,s);rr2(-200,-170,400,240,24,'#3a3a3a');rr2(-180,-150,360,90,12,'#0a0a0a');txt(val,0,-82,76,'#f4f4f4');
 rr2(-150,-40,300,70,10,'#1c1c1c');if(run){for(let i=0;i<4;i++){const k=((T*9+i/4)%1);bill(-20+k*40,-40-k*40,.8,-.2+k*.4,{flip:Math.cos(k*6)})}}else{cash(0,-50,.9,0,{n:3,band:0})}
 rect(-200,60,400,20,'#2a2a2a');X.restore()}
function wreckBall(cx,cy,len,ang){const bx=cx+Math.sin(ang)*len,by=cy+Math.cos(ang)*len;X.strokeStyle='#9a9a9a';X.lineWidth=14;X.setLineDash([22,10]);X.beginPath();X.moveTo(cx,cy);X.lineTo(bx,by);X.stroke();X.setLineDash([]);
 const g=X.createRadialGradient(bx-45,by-45,10,bx,by,130);g.addColorStop(0,'#e8e8e8');g.addColorStop(.5,'#8a8a8a');g.addColorStop(1,'#3a3a3a');X.fillStyle=g;X.beginPath();X.arc(bx,by,130,0,TAU);X.fill();rect(bx-16,by-160,32,40,'#7a7a7a');return[bx,by]}
function crane(x,y,h,armL){rect(x-30,y-h,60,h,'#6a6a6a');X.strokeStyle='#9a9a9a';X.lineWidth=6;for(let k=y-h;k<y;k+=60){X.beginPath();X.moveTo(x-30,k);X.lineTo(x+30,k+60);X.stroke()}rect(x-armL,y-h-30,armL+120,30,'#6a6a6a')}
function cuffs(x,y,s,k){X.save();X.translate(x,y);X.scale(s,s);const o=(1-eo(cl(k)))*60;[-1,1].forEach(sd=>{X.strokeStyle='#d8d8d8';X.lineWidth=16;X.beginPath();X.arc(sd*90,0,56,sd<0?.6+o/90:-PI+.6,sd<0?TAU-.6:PI-.6-o/90);X.stroke()});
 X.strokeStyle='#bdbdbd';X.lineWidth=8;X.beginPath();X.moveTo(-34,0);X.lineTo(34,0);X.stroke();circ(-30,0,10,'#d8d8d8');circ(30,0,10,'#d8d8d8');X.restore()}
function calendar(x,y,s,top,bot,k){X.save();X.translate(x,y);X.scale(s,s);rr2(-140,-150,280,300,16,'#e0e0e0');rect(-140,-150,280,70,'#3a3a3a');txt('UGE',0,-100,50,'#f0f0f0',{font:'BSD'});
 const fl=eio(cl(k));txt(fl<.5?top:bot,0,70,150,'#1a1a1a',{font:'BSD'});if(k>0&&k<1){X.save();X.scale(1,Math.abs(1-2*fl));rect(-140,-80,280,230,'#d0d0d0');X.restore()}X.restore()}
function bike(x,y,s,T,o={}){X.save();X.translate(x,y);X.scale(s*(o.dir||1),s);X.strokeStyle='#bdbdbd';X.lineWidth=10;[-150,150].forEach(wx=>{X.beginPath();X.arc(wx,-80,80,0,TAU);X.stroke();X.save();X.translate(wx,-80);X.rotate(T*8);X.beginPath();X.moveTo(-80,0);X.lineTo(80,0);X.moveTo(0,-80);X.lineTo(0,80);X.lineWidth=3;X.stroke();X.restore()});
 X.lineWidth=12;X.beginPath();X.moveTo(-150,-80);X.lineTo(-30,-80);X.lineTo(60,-210);X.lineTo(150,-80);X.moveTo(-30,-80);X.lineTo(-60,-200);X.lineTo(60,-210);X.moveTo(60,-210);X.lineTo(80,-260);X.lineTo(130,-260);X.stroke();rect(-90,-212,70,14,'#9a9a9a');X.restore()}
function mag(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr2(-14,-60,28,120,4,'#2a2a2a');rect(-12,-60,24,10,'#bdbdbd');circ(0,-62,8,'#d8b060');X.restore()}
function closet(x,y,w,h,open){rect(x,y,w,h,'#4a4a4a');rect(x+10,y+10,w-20,h-20,'#121212');
 // hylder med skokasser og hættetrøjer
 rect(x+10,y+h*.32,w-20,12,'#5a5a5a');rect(x+10,y+h*.62,w-20,12,'#5a5a5a');[[.12,'#9a9a9a'],[.4,'#7a7a7a'],[.66,'#9a9a9a']].forEach(([k,c_])=>rr2(x+w*k,y+h*.62-70,110,70,4,c_));
 for(let i=0;i<4;i++){const hx=x+30+i*(w-60)/4;rect(hx,y+30,6,40,'#888');X.fillStyle=['#3a3a3a','#5a5a5a','#2a2a2a','#4a4a4a'][i];X.beginPath();X.moveTo(hx-40,y+70);X.lineTo(hx+46,y+70);X.lineTo(hx+40,y+h*.3);X.lineTo(hx-34,y+h*.3);X.closePath();X.fill()}
 // dør
 const dw=(w/2-10)*(1-eio(cl(open))*.86);rect(x+10,y+10,dw,h-20,'#6a6a6a');rect(x+w-10-dw,y+10,dw,h-20,'#6a6a6a');rect(x+10+dw-18,y+h/2-30,8,60,'#bdbdbd');rect(x+w-10-dw+10,y+h/2-30,8,60,'#bdbdbd')}
function heliView(T){// byen set fra luften (verdenskoordinater): tage kolde, gader lunere, ventilationsanlæg
 rect(-2000,-1000,5000,4000,'#161616');const r=R(9);
 for(let gx=-6;gx<12;gx++)for(let gy=-3;gy<8;gy++){const x=gx*300+(gy%2)*60,y=gy*330;if(y>1080&&y<1500)continue;rr2(x,y,240,260,8,mixH('#0c0c0c','#2c2c2c',r()));
  rect(x+30,y+30,60,50,'#222');rect(x+150,y+170,50,50,'#1e1e1e');circ(x+170,y+70,22,'#262626');rect(x+10,y+130,220,6,'#0a0a0a')}
 rect(-2000,1130,5000,330,'#3c3c3c');rect(-2000,1120,5000,14,'#4a4a4a');rect(-2000,1460,5000,14,'#4a4a4a');for(let k=-2000;k<3000;k+=120)rect(k,1290,64,10,'#5a5a5a');
 for(let k=-1800;k<3000;k+=600){rect(k,-1000,180,2130,'#333');rect(k,1470,180,2000,'#333')}}
function car(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.dir||1),s);ell(0,6,330,30,'rgba(0,0,0,.4)');X.fillStyle=o.col||'#3a3a3a';X.beginPath();X.moveTo(-320,-30);X.quadraticCurveTo(-330,-120,-250,-130);X.lineTo(-150,-140);X.quadraticCurveTo(-90,-230,10,-230);X.lineTo(120,-228);X.quadraticCurveTo(190,-220,230,-140);X.lineTo(300,-130);X.quadraticCurveTo(340,-110,330,-30);X.closePath();X.fill();
 poly([[-130,-146],[-80,-214],[0,-218],[0,-146]],o.win||'#151515');poly([[20,-146],[20,-218],[110,-214],[200,-146]],o.win||'#151515');[[-200,-30],[210,-30]].forEach(([wx,wy])=>{circ(wx,wy,58,'#0a0a0a');circ(wx,wy,28,'#6a6a6a')});X.restore()}
// bil bagfra med bagagerum der åbner (k 0..1)
function carRear(x,y,s,k,o={}){X.save();X.translate(x,y);X.scale(s,s);ell(0,10,360,36,'rgba(0,0,0,.4)');rr2(-340,-260,680,240,40,o.col||'#4a4a4a');rr2(-250,-420,500,180,40,o.col2||'#3a3a3a');rr2(-210,-400,420,120,20,'#151515');
 rr2(-330,-200,110,50,10,o.tail||'#bdbdbd');rr2(220,-200,110,50,10,o.tail||'#bdbdbd');[-260,260].forEach(wx=>rr2(wx-60,-40,120,60,12,'#0a0a0a'));
 rr2(-120,-110,240,50,6,'#e0e0e0');// nummerplade
 if(o.exhaust)glow(-230,-20,120,'#ffffff',o.exhaust);
 // bagagerum
 const e=eio(cl(k));rr2(-260,-250,520,150,10,'#0e0e0e');if(o.inside)o.inside();
 X.save();X.translate(0,-250);X.scale(1,lerp(1,-.9,e));rr2(-270,0,540,150,14,o.col||'#4a4a4a');X.restore();X.restore()}
function duffel(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);rr2(-140,-60,280,120,50,o.col||'#5a5a5a');X.strokeStyle='#2a2a2a';X.lineWidth=8;X.beginPath();X.moveTo(-100,-60);X.quadraticCurveTo(0,-130,100,-60);X.stroke();rect(-140,-8,280,10,'#3a3a3a');X.restore()}
function crowdP(x,y,s,col='#2a2a2a',ph=0){X.save();X.translate(x,y);X.scale(s,s);const sw=Math.sin(ph)*14;rr2(-34+sw*.3,-240,68,150,26,col);circ(0,-270,30,col);limb([-14,-100],[-18+sw,0],24,col);limb([14,-100],[18-sw,0],24,col);X.restore()}
function streetClock(x,y,s,T){X.save();X.translate(x,y);X.scale(s,s);rect(-8,0,16,360,'#2a2a2a');circ(0,-40,78,'#2a2a2a');circ(0,-40,64,'#d8d8d8');X.strokeStyle='#111';X.lineWidth=6;X.beginPath();X.moveTo(0,-40);X.lineTo(26,-60);X.moveTo(0,-40);X.lineTo(0,-90);X.stroke();X.restore()}
function shopFront(x,y,w,h,label,lit=.5){rect(x,y,w,h,'#3a3a3a');rect(x+20,y+80,w-40,h-100,mixH('#141414','#bdbdbd',lit));rect(x,y,w,70,'#2a2a2a');txt(label,x+w/2,y+52,46,'#d8d8d8',{font:'BSD'})}
function lamp(x,y,len,ang,on=1){const bx=x+Math.sin(ang)*len,by=y+Math.cos(ang)*len;X.strokeStyle='#3a3a3a';X.lineWidth=5;X.beginPath();X.moveTo(x,y);X.lineTo(bx,by);X.stroke();
 X.fillStyle='#3a3a3a';X.beginPath();X.moveTo(bx-70,by+50);X.lineTo(bx+70,by+50);X.lineTo(bx+26,by);X.lineTo(bx-26,by);X.closePath();X.fill();if(on){circ(bx,by+48,20,'#ffffff');X.save();X.globalAlpha=.18;X.fillStyle='#ffffff';X.beginPath();X.moveTo(bx-60,by+50);X.lineTo(bx+60,by+50);X.lineTo(bx+360,by+900);X.lineTo(bx-360,by+900);X.closePath();X.fill();X.restore()}return[bx,by]}
function wallPanel(x,y,w,h,k,inside){rect(x-14,y-14,w+28,h+28,'#1a1a1a');rect(x,y,w,h,'#080808');if(inside)inside();const off=eio(cl(k))*w*.92;rect(x+off,y,w,h,'#5a5a5a');
 X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=3;for(let i=1;i<4;i++){X.beginPath();X.moveTo(x+off,y+i*h/4);X.lineTo(x+off+w,y+i*h/4);X.stroke()}txt('EL-TAVLE',x+off+w/2,y+70,44,'#2a2a2a',{font:'BSD'})}
function dust(x,y,T,t0,n=18,seed=3,col='#cfcfcf'){const u=T-t0;if(u<0||u>1.2)return;const r=R(seed);X.save();for(let i=0;i<n;i++){const a=r()*TAU,sp=200+r()*400,xx=x+Math.cos(a)*sp*u,yy=y+Math.sin(a)*sp*u*.6+380*u*u;X.globalAlpha=(1-u/1.2)*.8;circ(xx,yy,10+r()*22+u*30,col)}X.restore()}
function flashBeam(x,y,ang,len,wid,a=.4){X.save();X.translate(x,y);X.rotate(ang);const g=X.createLinearGradient(0,0,len,0);g.addColorStop(0,`rgba(255,255,255,${a})`);g.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=g;X.beginPath();X.moveTo(0,-14);X.lineTo(len,-wid);X.lineTo(len,wid);X.lineTo(0,14);X.closePath();X.fill();X.restore()}
