// ASTRO — værktøjskassen til STJERNEBILLEDE: himlen (pol under billedet, felt-stjerner, Mælkevej), sprites, stjernebilleder
// (konstellationer der popper frem og forbindes), guld-gravering (kobberstik: dobbelt streg + skravering), labels og forgrund.
const hs=n=>{const s=Math.sin(n*12.9898+78.233)*43758.5453;return s-Math.floor(s)};
const GOLD='#e9c77b',GOLD2='#fbe6ad',GOLDD='#9c7432',CREAM='#f3ead6',RED='#ff5a4c',ICE='#d9e3ff',INK='#081129';
// ---------- sprites ----------
function mkGlow(rgb,sz){const c=FIN.mk(sz,sz),x=c.getContext('2d'),h=sz/2,g=x.createRadialGradient(h,h,0,h,h,h);
 g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.07,`rgba(${rgb},.95)`);g.addColorStop(.18,`rgba(${rgb},.38)`);g.addColorStop(.45,`rgba(${rgb},.08)`);g.addColorStop(1,`rgba(${rgb},0)`);x.fillStyle=g;x.fillRect(0,0,sz,sz);return c}
function mkSpike(rgb,sz){const c=mkGlow(rgb,sz),x=c.getContext('2d'),h=sz/2;x.globalCompositeOperation='lighter';
 for(const[a,l,w]of[[0,1,2.6],[PI/2,1,2.6],[PI/4,.42,1.4],[-PI/4,.42,1.4]]){x.save();x.translate(h,h);x.rotate(a);const g=x.createLinearGradient(-h*l,0,h*l,0);g.addColorStop(0,`rgba(${rgb},0)`);g.addColorStop(.5,'rgba(255,255,255,.95)');g.addColorStop(1,`rgba(${rgb},0)`);
  x.fillStyle=g;x.beginPath();x.moveTo(-h*l,0);x.lineTo(0,-w*sz/256);x.lineTo(h*l,0);x.lineTo(0,w*sz/256);x.closePath();x.fill();x.restore()}return c}
function mkSoft(rgb,sz,a=1){const c=FIN.mk(sz,sz),x=c.getContext('2d'),h=sz/2,g=x.createRadialGradient(h,h,0,h,h,h);g.addColorStop(0,`rgba(${rgb},${a})`);g.addColorStop(.5,`rgba(${rgb},${a*.35})`);g.addColorStop(1,`rgba(${rgb},0)`);x.fillStyle=g;x.fillRect(0,0,sz,sz);return c}
let GL,SP,MWS,DUST;
const SCOL=['205,220,255','255,226,170','255,96,78','240,200,120','190,160,255'];// 0 blå-hvid,1 varm,2 rød,3 guld,4 violet
function initSprites(){GL=SCOL.map(c=>mkGlow(c,128));SP=SCOL.map(c=>mkSpike(c,256));MWS=[mkSoft('120,140,215',128),mkSoft('150,120,205',128),mkSoft('205,175,160',128)];DUST=mkSoft('3,6,18',128,.9)}
// stjerne: kerne-radius r (px), alpha a, farve c, sp = med diffraktions-spikes
function star(x,y,r,a=1,c=0,sp){if(a<=.003||r<=.05)return;const k=X.globalAlpha;X.globalAlpha=k*Math.min(1,a);const s=r*(sp?17:11);X.drawImage(sp?SP[c]:GL[c],x-s/2,y-s/2,s,s);X.globalAlpha=k}
// ---------- polylinjer ----------
function plen(P){let L=0;for(let k=1;k<P.length;k++)L+=Math.hypot(P[k][0]-P[k-1][0],P[k][1]-P[k-1][1]);return L}
function sub(P,p){if(p>=1)return P;if(p<=0)return[P[0]];const L=plen(P)*p,o=[P[0]];let acc=0;for(let k=1;k<P.length;k++){const d=Math.hypot(P[k][0]-P[k-1][0],P[k][1]-P[k-1][1]);if(acc+d>=L){const f=(L-acc)/(d||1);o.push([lerp(P[k-1][0],P[k][0],f),lerp(P[k-1][1],P[k][1],f)]);return o}acc+=d;o.push(P[k])}return o}
function trace(P,close){X.beginPath();P.forEach(([x,y],k)=>k?X.lineTo(x,y):X.moveTo(x,y));if(close)X.closePath()}
function strokeP(P,w,col,a=1,p=1,close){if(p<=0||a<=.003)return;const Q=sub(P,p);X.save();X.globalAlpha*=a;X.strokeStyle=col;X.lineWidth=w;X.lineCap='round';X.lineJoin='round';trace(Q,close&&p>=1);X.stroke();X.restore()}
function off(P,d){return P.map((p,k)=>{const a=P[Math.max(0,k-1)],b=P[Math.min(P.length-1,k+1)],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1;return[p[0]-dy/l*d,p[1]+dx/l*d]})}
// guld-gravering: kraftig streg + tynd parallel streg (kobberstik)
function eng(P,a=1,p=1,o={}){const c=o.col||GOLD;strokeP(P,o.w||3,c,a*.92,p,o.close);if(o.d!==0)strokeP(off(P,o.d??6),1.1,c,a*.5,p)}
function hatch(P,ang,gap,a,col=GOLD,w=1.1){if(a<=.003)return;X.save();trace(P,true);X.clip();let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const[x,y]of P){x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y)}
 const cx=(x0+x1)/2,cy=(y0+y1)/2,R=Math.hypot(x1-x0,y1-y0)/2+2;X.translate(cx,cy);X.rotate(ang);X.strokeStyle=col;X.globalAlpha*=a;X.lineWidth=w;X.beginPath();for(let v=-R;v<=R;v+=gap){X.moveTo(-R,v);X.lineTo(R,v)}X.stroke();X.restore()}
// former
const circ=(cx,cy,r,n=72,a0=-PI/2,a1=a0+TAU,ry=r)=>{const P=[];for(let k=0;k<=n;k++){const a=a0+(a1-a0)*k/n;P.push([cx+Math.cos(a)*r,cy+Math.sin(a)*ry])}return P};
function spl(Q,n=8){const P=[];for(let i=0;i<Q.length-1;i++){const p0=Q[Math.max(0,i-1)],p1=Q[i],p2=Q[i+1],p3=Q[Math.min(Q.length-1,i+2)];for(let k=0;k<n;k++){const t=k/n,t2=t*t,t3=t2*t;P.push([0,1].map(d=>.5*(2*p1[d]+(-p0[d]+p2[d])*t+(2*p0[d]-5*p1[d]+4*p2[d]-p3[d])*t2+(-p0[d]+3*p1[d]-3*p2[d]+p3[d])*t3)))}}P.push(Q[Q.length-1].slice(0,2));return P}
const heartPts=(cx,cy,s,n=64)=>{const P=[];for(let k=0;k<=n;k++){const a=k/n*TAU,x=16*Math.pow(Math.sin(a),3),y=-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a));P.push([cx+x*s/32,cy+y*s/32-s*.06])}return P};
const tf=(P,dx=0,dy=0,s=1,r=0,sx=1)=>P.map(p=>{const x=p[0]*s*sx,y=p[1]*s,c=Math.cos(r),q=Math.sin(r);const o=[dx+x*c-y*q,dy+x*q+y*c];if(p.length>2)o.push(p[2]);return o});
function sampleAlong(P,n){const L=plen(P),o=[];for(let k=0;k<n;k++){const q=sub(P,k/(n-1));o.push(q[q.length-1].slice())}return o}
// ---------- stjernebillede ----------
// C={p:[[x,y,mag]],e:[[i,j]]}. o: t0 (første stjerne), dt (mellemrum), a (alpha), from (punkter der morphes fra) + mk (0..1),
// flare (0..1 ekstra lys), col (stjernefarve), la (linje-alpha), lc (linjefarve), skip (sæt af kanter der ikke tegnes)
function beatPulse(t){const d=((t-BEATS[0])%BEAT+BEAT)%BEAT;return Math.exp(-d*7)}
function con(C,o={}){const t0=o.t0??-9,dt=o.dt??.06,a=o.a??1,fl=o.flare||0,mor=o.from&&o.mk!==undefined;
 const P=C.p.map((p,j)=>{if(mor&&o.mk<1){const f=o.from[j%o.from.length],e=eio(cl(o.mk));return[lerp(f[0],p[0],e),lerp(f[1],p[1],e),p[2]??1]}return[p[0],p[1],p[2]??1]});
 const ap=j=>mor?-9:t0+j*dt;
 X.save();X.lineCap='round';X.strokeStyle=o.lc||ICE;X.lineWidth=o.lw||2.3;
 C.e.forEach(([i,j],k)=>{if(o.skip&&o.skip(i,j))return;const ta=Math.max(ap(i),ap(j))+.04,pp=mor?1:cl((T-ta)/.28);if(pp<=0)return;const A=P[i],B=P[j],d=Math.hypot(B[0]-A[0],B[1]-A[1]);if(d<26)return;
  const g=Math.min(15,d*.2),ux=(B[0]-A[0])/d,uy=(B[1]-A[1])/d,sx=A[0]+ux*g,sy=A[1]+uy*g,L=(d-2*g)*eo(pp);X.globalAlpha=a*(o.la??.66)*(mor?.4+.6*cl(o.mk):1);X.beginPath();X.moveTo(sx,sy);X.lineTo(sx+ux*L,sy+uy*L);X.stroke()});
 X.restore();const bp=beatPulse(T);
 P.forEach((p,j)=>{const ag=T-ap(j);if(ag<0)return;const pop=ag<.2?1+1.3*Math.sin(PI*ag/.2):1,tw=1+.14*Math.sin(TAU*(9+(j*7)%13)*T/TOTAL+j*1.7);
  const r=p[2]*5.6*pop*tw*(1+fl*1.1)*(1+.1*bp);star(p[0],p[1],r,a,o.col??0,p[2]>=1.25||fl>.35)});return P}
// pop-stjerne (enkelt) med glimt
function pop(x,y,ta,r=5,c=0,a=1,sp){const ag=T-ta;if(ag<0)return;const k=ag<.2?1+1.3*Math.sin(PI*ag/.2):1;star(x,y,r*k,a,c,sp)}
// gnist (4-takket) — til ord der dukker op og blink
function glint(x,y,s,a,c=0){if(a<=.01||s<=.5)return;const k=X.globalAlpha;X.globalAlpha=k*a;X.drawImage(SP[c],x-s/2,y-s/2,s,s);X.globalAlpha=k}
// atlas-label: kursiv, spærret, med guld-streger og små stjerner
function label(s,x,y,a,sz=40){if(a<=.003)return;X.save();X.globalAlpha*=a;X.font=`${sz}px FE`;X.letterSpacing=`${Math.round(sz*.2)}px`;X.textAlign='center';const w=X.measureText(s).width;
 X.fillStyle='rgba(243,234,214,.82)';X.shadowColor='rgba(0,0,8,.8)';X.shadowBlur=10*SC;X.fillText(s,x+sz*.1,y);X.shadowColor='transparent';
 X.strokeStyle=GOLD;X.lineWidth=1.6;X.globalAlpha*=.8;const yy=y-sz*.3;X.beginPath();X.moveTo(x-w/2-90,yy);X.lineTo(x-w/2-22,yy);X.moveTo(x+w/2+22,yy);X.lineTo(x+w/2+90,yy);X.stroke();star(x-w/2-100,yy,2.4,1,3);star(x+w/2+100,yy,2.4,1,3);X.restore()}
// ---------- himlen ----------
const POLE=[540,2750],DR=.3;
const mwR=a=>1700+620*Math.sin(2*a+.6)+170*Math.sin(5*a+1.3);
let FS=[],MW=[],SWEEPS=[];
function stairs(t){if(!SWEEPS.length)return 0;let s=0;for(const[a,b]of SWEEPS)s+=eio(lin(t,a,b));return s/SWEEPS.length}
const phi=t=>TAU*(1-DR)*stairs(t);
const theta=t=>TAU*DR*t/TOTAL+phi(t);
function genSky(){const r=FIN.R(77);const add=(rr,a,ty)=>FS.push([rr,a,ty,.3+r()*.7,.8+r()*1.5,(5+r()*30)|0,r()*TAU,r()<.2?1:r()<.08?4:0]);
 for(let k=0;k<12500;k++){const m=r();add(Math.sqrt(lerp(700*700,2950*2950,r())),r()*TAU,m<.9?0:m<.984?1:2)}
 for(let k=0;k<10000;k++){const a=r()*TAU;add(mwR(a)+(r()+r()+r()-1.5)*300,a,r()<.975?0:1)}
 for(let k=0;k<760;k++){const a=r()*TAU;MW.push([mwR(a)+(r()+r()-1)*230,a,170+r()*380,.05+r()*.09,r()<.55?0:r()<.7?1:2,0])}
 for(let k=0;k<190;k++){const a=r()*TAU;MW.push([mwR(a)+(r()-.5)*90,a,140+r()*220,.1+r()*.14,0,1])}}
let SKYBG;
function mkSkyBg(){const w=W*SC,h=H*SC,c=FIN.mk(w,h),x=c.getContext('2d'),g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#02051a');g.addColorStop(.42,'#071232');g.addColorStop(.78,'#0e1f4e');g.addColorStop(1,'#1b2a5a');x.fillStyle=g;x.fillRect(0,0,w,h);
 const q=x.createRadialGradient(w*.5,h*1.1,0,w*.5,h*1.1,h*.6);q.addColorStop(0,'rgba(140,96,150,.5)');q.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=q;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='soft-light';x.globalAlpha=.3;x.drawImage(FIN.noise(w,h,Math.round(200*SC),4),0,0);return c}
// skyLight: himlen lyser op (0..1), dim: telefonlys skjuler stjernerne (0..1)
function drawSky(ctx,t,light,dim){ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';ctx.drawImage(SKYBG,0,0);ctx.setTransform(SC,0,0,SC,0,0);
 const th=theta(t),om=(theta(t+.01)-theta(t-.01))/.02,tr=om/34,vis=1-dim*.75;
 ctx.globalCompositeOperation='lighter';
 for(const b of MW){if(b[5])continue;const a=b[1]-th,x=POLE[0]+b[0]*Math.sin(a),y=POLE[1]-b[0]*Math.cos(a),s=b[2];if(x<-s||x>W+s||y<-s||y>H+s)continue;ctx.globalAlpha=b[3]*(.5+.5*light)*vis;ctx.drawImage(MWS[b[4]],x-s/2,y-s/2,s,s)}
 ctx.globalCompositeOperation='source-over';
 for(const b of MW){if(!b[5])continue;const a=b[1]-th,x=POLE[0]+b[0]*Math.sin(a),y=POLE[1]-b[0]*Math.cos(a),s=b[2];if(x<-s||x>W+s||y<-s||y>H+s)continue;ctx.globalAlpha=b[3];ctx.drawImage(DUST,x-s/2,y-s/2,s,s)}
 ctx.globalCompositeOperation='lighter';
 const trail=Math.abs(tr)>.0004,B=[[],[],[],[]],G=[];
 for(let k=0;k<FS.length;k++){const s=FS[k],a=s[1]-th,x=POLE[0]+s[0]*Math.sin(a),y=POLE[1]-s[0]*Math.cos(a);if(x<-40||x>W+40||y<-40||y>H+40)continue;
  const tw=.62+.38*Math.sin(TAU*s[5]*t/TOTAL+s[6]),al=s[3]*tw*vis*(1+.6*light);
  if(s[2]===0){B[Math.min(3,Math.floor(al*4))].push(x,y,s[4],a,s[0])}else G.push(x,y,s,al,a)}
 ctx.fillStyle='#dfe8ff';ctx.strokeStyle='#dfe8ff';ctx.lineCap='round';
 B.forEach((L,q)=>{if(!L.length)return;ctx.globalAlpha=(q+.6)/4*(trail?.5:1);ctx.beginPath();
  if(trail){ctx.lineWidth=1.5;for(let i=0;i<L.length;i+=5){const a2=L[i+3]+tr,r=L[i+4];ctx.moveTo(L[i],L[i+1]);ctx.lineTo(POLE[0]+r*Math.sin(a2),POLE[1]-r*Math.cos(a2))}ctx.stroke()}
  else{for(let i=0;i<L.length;i+=5){const z=L[i+2];ctx.rect(L[i]-z/2,L[i+1]-z/2,z,z)}ctx.fill()}});
 for(let i=0;i<G.length;i+=5){const x=G[i],y=G[i+1],s=G[i+2],al=Math.min(1,G[i+3]),big=s[2]===2,sz=big?28+s[3]*34:12+s[3]*12;
  if(trail){const a2=G[i+4]+tr;ctx.globalAlpha=al*.4;ctx.lineWidth=big?3:2;ctx.strokeStyle=big?'#f4f7ff':'#cfdcff';ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(POLE[0]+s[0]*Math.sin(a2),POLE[1]-s[0]*Math.cos(a2));ctx.stroke()}
  ctx.globalAlpha=al;ctx.drawImage(big?SP[s[7]]:GL[s[7]],x-sz/2,y-sz/2,sz,sz)}
 ctx.globalCompositeOperation='source-over';ctx.globalAlpha=1;
 if(light>.01){ctx.globalCompositeOperation='screen';const g=ctx.createRadialGradient(540,1100,0,540,1100,1300);g.addColorStop(0,`rgba(90,135,230,${.38*light})`);g.addColorStop(1,'rgba(20,30,80,0)');ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='source-over'}}
// ---------- forgrund: græs nederst og blade i siderne (vi ligger på ryggen) ----------
function mkGrass(){const w=Math.round((W+260)*SC),h=Math.round(460*SC),c=FIN.mk(w,h),x=c.getContext('2d'),r=FIN.R(21);x.setTransform(SC,0,0,SC,0,0);
 for(let k=0;k<640;k++){const bx=r()*(W+260),edge=Math.min(bx,W+260-bx)/(W/2+130),hh=40+Math.pow(r(),1.7)*(330-150*edge),lean=(r()-.5)*110,wd=3+r()*7,y0=462,v=r();
  x.fillStyle=`rgb(${2+v*5|0},${4+v*6|0},${10+v*10|0})`;x.beginPath();x.moveTo(bx-wd,y0);x.quadraticCurveTo(bx+lean*.25,y0-hh*.6,bx+lean,y0-hh);x.quadraticCurveTo(bx+lean*.25+wd*.4,y0-hh*.55,bx+wd,y0);x.fill();
  if(r()<.35){x.strokeStyle=`rgba(120,150,220,${.12+r()*.2})`;x.lineWidth=1.2;x.beginPath();x.moveTo(bx+lean*.55,y0-hh*.82);x.quadraticCurveTo(bx+lean*.9,y0-hh*.95,bx+lean,y0-hh);x.stroke()}}
 x.fillStyle='#02040a';x.fillRect(0,420,W+260,42);return c}
function mkLeaves(){const w=Math.round((W+300)*SC),h=Math.round((H+300)*SC),c=FIN.mk(w,h),x=c.getContext('2d'),r=FIN.R(9);x.setTransform(SC,0,0,SC,0,0);
 const cl_=[[-30,1430,330,0],[W+330,1640,380,1],[W+300,120,150,1]];
 for(const[cx,cy,R,side]of cl_){x.strokeStyle='#010309';x.lineCap='round';for(let b=0;b<5;b++){let px=side?W+300:0,py=cy+(r()-.5)*R;x.lineWidth=14-b*2;x.beginPath();x.moveTo(px,py);for(let s=0;s<5;s++){px+=(side?-1:1)*(40+r()*50);py+=(r()-.55)*60;x.lineTo(px,py)}x.stroke()}
  for(let k=0;k<300;k++){const a=r()*TAU,d=Math.sqrt(r())*R,lx=cx+Math.cos(a)*d,ly=cy+Math.sin(a)*d*.8,L=22+r()*30;x.save();x.translate(lx,ly);x.rotate(r()*TAU);x.fillStyle=`rgb(${1+r()*4|0},${3+r()*5|0},${8+r()*9|0})`;x.beginPath();x.moveTo(-L,0);x.quadraticCurveTo(0,-L*.42,L,0);x.quadraticCurveTo(0,L*.42,-L,0);x.fill();
   if(r()<.18){x.strokeStyle='rgba(110,140,210,.22)';x.lineWidth=1.3;x.beginPath();x.moveTo(-L*.8,-2);x.quadraticCurveTo(0,-L*.4,L*.8,-2);x.stroke()}x.restore()}}
 const b=FIN.mk(w,h),bx=b.getContext('2d');bx.filter=`blur(${(3.5*SC).toFixed(1)}px)`;bx.drawImage(c,0,0);return b}
let GRASS,LEAVES;
function drawFg(ctx,t,cm){const ph=TAU*t/TOTAL;ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1;
 ctx.drawImage(LEAVES,(-150+cm.dx*1.7+10*Math.sin(ph*3))*SC,(-150+cm.dy*1.7+6*Math.sin(ph*4+1))*SC);
 ctx.save();ctx.translate((-130+cm.dx*2.1)*SC,(H+20+cm.dy*2.1)*SC);ctx.transform(1,0,-.03*Math.sin(ph*5),1,0,0);ctx.drawImage(GRASS,0,-460*SC);ctx.restore()}
