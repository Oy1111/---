// NAPOLI-PLAKAT – tegne-værktøjer i serigrafi-stil: flade farver, halvtone-skygge, papir, mur.
function poly(p,c){X.fillStyle=c;X.beginPath();p.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.closePath();X.fill()}
function rect(x,y,w,h,c){X.fillStyle=c;X.fillRect(x,y,w,h)}
function circ(x,y,r,c){X.fillStyle=c;X.beginPath();X.arc(x,y,Math.max(0,r),0,TAU);X.fill()}
function ell(x,y,rx,ry,c,rot=0){X.fillStyle=c;X.beginPath();X.ellipse(x,y,Math.max(0,rx),Math.max(0,ry),rot,0,TAU);X.fill()}
function rr(x,y,w,h,r,c){X.fillStyle=c;X.beginPath();X.roundRect(x,y,w,h,r);X.fill()}
function ln(pts,c,w,cap='round'){X.strokeStyle=c;X.lineWidth=w;X.lineCap=cap;X.lineJoin='round';X.beginPath();pts.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.stroke()}
function T(s,x,y,size,col,o={}){X.save();X.font=`${size}px ${o.f||'AF'}`;X.textAlign=o.al||'center';X.textBaseline=o.bl||'alphabetic';if(o.ls)X.letterSpacing=o.ls+'px';
 X.translate(x,y);if(o.rot)X.rotate(o.rot);if(o.sx)X.scale(o.sx,1);if(o.sh){X.fillStyle=o.sh;X.fillText(s,o.sd||5,o.sd||5)}X.fillStyle=col;X.fillText(s,0,0);X.restore()}
// halvtone-mønster (prikker i 45°-gitter) til skygger
const HTP={};
function ht(col,a=.55,sp=11,r=3){const k=col+a+sp+r;if(!HTP[k]){const s=sp*2,c=FIN.mk(s,s),x=c.getContext('2d');x.globalAlpha=a;x.fillStyle=col;[[sp/2,sp/2],[sp*1.5,sp*1.5]].forEach(([px,py])=>{x.beginPath();x.arc(px,py,r,0,TAU);x.fill()});HTP[k]=M.createPattern(c,'repeat')}return HTP[k]}
function htPoly(p,col=C.ink,a=.45,sp=11,r=3){poly(p,ht(col,a,sp,r))}
function htEll(x,y,rx,ry,col=C.ink,a=.45){ell(x,y,rx,ry,ht(col,a))}
function shadowE(x,y,rx,ry,a=.5){htEll(x,y,rx,ry,C.ink,a)}
// sol-stråler (klassisk plakat-baggrund)
function rays(cx,cy,n,c1,c2,rot=0){rect(-200,-200,1480,2400,c1);X.fillStyle=c2;for(let i=0;i<n;i++){const a=rot+i/n*TAU,b=a+TAU/n/2;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(a)*3200,cy+Math.sin(a)*3200);X.lineTo(cx+Math.cos(b)*3200,cy+Math.sin(b)*3200);X.closePath();X.fill()}}
function grad(y0,y1,cs){const g=X.createLinearGradient(0,y0,0,y1);cs.forEach((c,i)=>g.addColorStop(i/(cs.length-1),c));return g}
// trinvise bånd i stedet for glatte gradienter (serigrafi har få farver)
function bands(y0,y1,cs){const h=(y1-y0)/cs.length;cs.forEach((c,i)=>rect(-200,y0+i*h,1480,h+1,c))}
// ---------- papir-rynker fra klisteret (soft-light) ----------
function wrinkles(w,h,sd){const c=FIN.mk(w,h),x=c.getContext('2d'),r=R(sd*91+3),k=w/1080;x.fillStyle='#808080';x.fillRect(0,0,w,h);
 for(let i=0;i<9;i++){const y0=r()*h,ang=(r()-.5)*.5,len=w*(.4+r()*.8),x0=r()*w-len*.3;x.save();x.translate(x0,y0);x.rotate(ang);
  const g=x.createLinearGradient(0,-14*k,0,14*k);g.addColorStop(0,'rgba(128,128,128,0)');g.addColorStop(.45,'rgba(185,185,185,.9)');g.addColorStop(.55,'rgba(70,70,70,.9)');g.addColorStop(1,'rgba(128,128,128,0)');
  x.fillStyle=g;x.beginPath();x.ellipse(len/2,0,len/2,(6+r()*10)*k,0,0,TAU);x.fill();x.restore()}
 // slidte kanter
 x.strokeStyle='rgba(225,225,225,.8)';x.lineWidth=10*k;x.strokeRect(5*k,5*k,w-10*k,h-10*k);
 for(let i=0;i<40;i++){const e=r()*4|0,p=r();const px=e<2?p*w:(e===2?0:w),py=e<2?(e?h:0):p*h;x.fillStyle=`rgba(${200+r()*50|0},${200+r()*50|0},${200+r()*50|0},.8)`;x.beginPath();x.arc(px,py,(4+r()*14)*k,0,TAU);x.fill()}
 return c}
// ---------- muren i Napoli (vises når kameraet kører langs den) ----------
function mkWall(){const s=.5,w=Math.round(3900*SC*s),h=Math.round(3320*SC*s),c=FIN.mk(w,h),x=c.getContext('2d'),k=w/3900,r=R(404);
 const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#dba264');g.addColorStop(.5,'#cf8c50');g.addColorStop(1,'#b8733f');x.fillStyle=g;x.fillRect(0,0,w,h);
 // pletter i pudset
 for(let i=0;i<260;i++){x.fillStyle=`rgba(${r()<.5?'255,236,200':'110,60,30'},${.05+r()*.12})`;x.beginPath();x.ellipse(r()*w,r()*h,(20+r()*140)*k,(14+r()*90)*k,r()*3,0,TAU);x.fill()}
 // afskallet puds med mursten
 for(let i=0;i<14;i++){const cx=r()*w,cy=r()*h,rw=(120+r()*260)*k,rh=(80+r()*180)*k;x.save();x.beginPath();for(let a=0;a<18;a++){const an=a/18*TAU,rr=1+(r()-.5)*.5;const px=cx+Math.cos(an)*rw*rr,py=cy+Math.sin(an)*rh*rr;a?x.lineTo(px,py):x.moveTo(px,py)}x.closePath();
  x.fillStyle='#9c5633';x.fill();x.clip();x.strokeStyle='rgba(60,30,14,.6)';x.lineWidth=3*k;for(let yy=cy-rh*1.5;yy<cy+rh*1.5;yy+=36*k){x.beginPath();x.moveTo(cx-rw*1.5,yy);x.lineTo(cx+rw*1.5,yy);x.stroke();
   for(let xx=cx-rw*1.5+((yy/36/k|0)%2)*40*k;xx<cx+rw*1.5;xx+=80*k){x.beginPath();x.moveTo(xx,yy);x.lineTo(xx,yy+36*k);x.stroke()}}x.restore()}
 // rester af gamle plakater
 const cols=['#efe2c2','#2c6fb7','#d8392d','#f4b733','#1c2a4a'];for(let i=0;i<22;i++){x.save();x.translate(r()*w,r()*h);x.rotate((r()-.5)*.2);x.fillStyle=cols[r()*5|0];x.globalAlpha=.75;x.beginPath();const pw=(60+r()*200)*k,ph=(40+r()*160)*k;
  for(let a=0;a<12;a++){const px=(a<6?a/5:1-(a-6)/5)*pw+(r()-.5)*16*k,py=(a<6?0:ph)+(r()-.5)*22*k;a?x.lineTo(px,py):x.moveTo(px,py)}x.closePath();x.fill();x.restore()}
 // lodrette regnstriber
 for(let i=0;i<70;i++){x.fillStyle=`rgba(90,50,24,${.04+r()*.08})`;x.fillRect(r()*w,r()*h*.6,(2+r()*6)*k,(200+r()*900)*k)}
 return c}
// ---------- bundtitel på hver plakat ----------
function caption(i){const cp=SCENES[i].cap;if(!cp)return;const [word,fg,bg,sub]=cp;const dk=bg&&bg!==C.cream,sc2=dk?C.cream:C.ink;
 rect(-10,1700,1100,240,bg||C.cream);rect(-10,1700,1100,10,C.ink);
 T(word,540,1868,word.length>9?118:146,fg||C.red,{sh:C.ink,sd:5});
 T((sub||'CIZZO · TURBO S').toUpperCase(),540,1750,26,sc2,{f:'OSB',ls:9});
 T('N.'+String(i+1).padStart(2,'0'),70,1900,22,sc2,{f:'OSB',al:'left',ls:4});T('CIZZO · TURBO S',1010,1900,22,sc2,{f:'OSB',al:'right',ls:4})}
function sparks(x,y,k,sd,n=14){if(k<=0||k>=1)return;for(let s=0;s<n;s++){const r=R(sd+s*13),an=r()*TAU,d=k*(30+r()*150);const px=x+Math.cos(an)*d,py=y+Math.sin(an)*d+k*k*120;
 X.globalAlpha=1-k;ln([[px,py],[px-Math.cos(an)*18,py-Math.sin(an)*18]],C.yel,5)}X.globalAlpha=1;circ(x,y,60*(1-k),'rgba(255,240,190,.8)')}
// ---------- figurer (flade plakat-silhuetter) ----------
// (x,y) = fødder; højde ~560*s. o: dir, col (jakke), pant, skin, shoe, cap, hood, mask, hair, walk, aL,eL,aR,eR (rad, 0 = ned, + = fremad)
function limb(x1,y1,x2,y2,w1,w2,c){const a=Math.atan2(y2-y1,x2-x1),nx=-Math.sin(a),ny=Math.cos(a);poly([[x1+nx*w1/2,y1+ny*w1/2],[x2+nx*w2/2,y2+ny*w2/2],[x2-nx*w2/2,y2-ny*w2/2],[x1-nx*w1/2,y1-ny*w1/2]],c);circ(x1,y1,w1/2,c);circ(x2,y2,w2/2,c)}
function guy(x,y,s,o={}){const d=o.dir||1,J=o.col||C.navy,P=o.pant||C.ink,S=o.skin||C.skin,SH=o.shoe||C.cream;X.save();X.translate(x,y);X.scale(s*d,s);
 const w=o.walk||0,la=Math.sin(w)*.34*(o.wa??1),ra=-la;
 const leg=(a,ox,c,back)=>{const hx=ox,hy=-262,kb=Math.max(0,-Math.sin(a))*.5+.06,kx=hx+Math.sin(a)*128,ky=hy+Math.cos(a)*128,fx=kx+Math.sin(a-kb)*124,fy=ky+Math.cos(a-kb)*124;
  limb(hx,hy,kx,ky,66,50,c);limb(kx,ky,fx,fy-8,50,40,c);X.fillStyle=back?mixC(SH,'#000',.2):SH;X.beginPath();X.moveTo(fx-24,fy-30);X.quadraticCurveTo(fx+50,fy-34,fx+66,fy-8);X.lineTo(fx+64,fy);X.lineTo(fx-26,fy);X.closePath();X.fill();rect(fx-26,fy-8,92,8,'rgba(0,0,0,.28)')};
 leg(la,-16,mixC(P,'#000',.22),1);leg(ra,18,P,0);
 // krop: skrå skuldre, smal talje
 X.fillStyle=J;X.beginPath();X.moveTo(-70,-268);X.lineTo(-82,-430);X.quadraticCurveTo(-84,-482,-40,-492);X.lineTo(40,-492);X.quadraticCurveTo(84,-482,82,-430);X.lineTo(70,-268);X.quadraticCurveTo(0,-256,-70,-268);X.fill();
 htPoly([[34,-490],[82,-430],[70,-268],[30,-262]],C.ink,.38);rect(-72,-290,144,16,mixC(J,'#000',.25));
 if(o.num){T(o.num,0,-318,92,o.numc||C.cream,{f:'OSB'})}
 if(o.chest)o.chest();
 const arm=(a,e,ox,back)=>{const sx=ox,sy=-456,ex=sx+Math.sin(a)*112,ey=sy+Math.cos(a)*112,hx=ex+Math.sin(a+e)*100,hy=ey+Math.cos(a+e)*100;const c=back?mixC(J,'#000',.22):J;
  limb(sx,sy,ex,ey,46,38,c);limb(ex,ey,hx,hy,38,30,c);ell(hx+Math.sin(a+e)*12,hy+Math.cos(a+e)*12,18,22,S,-(a+e));return[hx+Math.sin(a+e)*12,hy+Math.cos(a+e)*12]};
 const hL=arm(o.aL??.08,o.eL??.05,-64,1);
 // hals og hoved
 rect(-15,-522,30,40,mixC(S,'#000',.15));ell(0,-562,50,56,S);htPoly([[16,-610],[50,-572],[48,-530],[16,-510]],C.ink,.32);
 if(o.hair!==false&&!o.hood){X.fillStyle=o.hairc||C.ink;X.beginPath();X.ellipse(-2,-580,54,42,0,PI*.98,TAU*1.01);X.quadraticCurveTo(52,-600,30,-606);X.fill()}
 if(o.cap){X.fillStyle=o.cap;X.beginPath();X.ellipse(0,-592,56,36,0,PI,TAU);X.fill();rect(-56,-600,112,12,o.cap);ell(48,-590,44,9,o.cap)}
 if(o.hood){X.fillStyle=J;X.beginPath();X.arc(0,-562,72,PI*.92,PI*2.08);X.lineTo(64,-500);X.lineTo(-64,-500);X.closePath();X.fill();ell(6,-556,46,52,o.face||S);if(o.dark)ell(6,-556,46,52,'rgba(10,10,16,.85)')}
 if(o.mask){X.fillStyle=o.mask;X.beginPath();X.moveTo(-50,-570);X.lineTo(54,-570);X.lineTo(50,-532);X.lineTo(-50,-532);X.closePath();X.fill();ln([[-50,-552],[-70,-546]],o.mask,6)}
 if(o.shades){rr(4,-582,46,18,6,C.ink)}
 const hR=arm(o.aR??-.08,o.eR??-.05,64,0);
 X.restore();const tf=([hx,hy])=>[x+hx*s*d,y+hy*s];return{hL:tf(hL),hR:tf(hR),head:[x,y-562*s]}}
// kvinde i kjole (flad silhuet). o: col (kjole), hat, hair, aL..eR
function lady(x,y,s,o={}){const d=o.dir||1,K=o.col||C.red,S=o.skin||C.skin;X.save();X.translate(x,y);X.scale(s*d,s);
 const sw=o.sway||0;ln([[-16,-200],[-26+sw*20,-12]],S,26);ln([[16,-200],[22+sw*20,-12]],S,26);rr(-50+sw*20,-26,46,22,8,C.ink);rr(4+sw*20,-26,50,22,8,C.ink);
 X.save();X.translate(0,-440);X.rotate(sw*.06);poly([[-58,0],[58,0],[118,250],[-118,250]],K);htPoly([[20,0],[58,0],[118,250],[50,250]],C.ink,.35);
 rr(-60,-30,120,60,26,K);rect(-66,120,132,14,mixC(K,'#000',.3));X.restore();
 const arm=(a,e,ox)=>{const sx=ox,sy=-450,ex=sx+Math.sin(a)*100,ey=sy+Math.cos(a)*100,hx=ex+Math.sin(a+e)*95,hy=ey+Math.cos(a+e)*95;ln([[sx,sy],[ex,ey],[hx,hy]],S,24);return[hx,hy]};
 const hL=arm(o.aL??.15,o.eL??.1,-52),hR=arm(o.aR??-.15,o.eR??-.1,52);
 rect(-12,-510,24,40,S);circ(0,-548,46,S);
 X.fillStyle=o.hair||C.ink;X.beginPath();X.arc(0,-552,52,PI*.95,PI*2.05);X.lineTo(58,-480);X.quadraticCurveTo(20,-500,26,-540);X.lineTo(-30,-540);X.quadraticCurveTo(-24,-500,-58,-480);X.closePath();X.fill();
 if(o.hat){ell(0,-588,118,22,o.hat);X.fillStyle=o.hat;X.beginPath();X.ellipse(0,-596,56,46,0,PI,TAU);X.fill();rect(-56,-602,112,12,C.red)}
 if(o.shades)rr(4,-566,40,14,5,C.ink);
 X.restore();const tf=([hx,hy])=>[x+hx*s*d,y+hy*s];return{hL:tf(hL),hR:tf(hR),head:[x,y-548*s]}}
function mixC(a,b,k){const h=v=>{v=v.replace('#','');if(v.length===3)v=v.split('').map(c=>c+c).join('');return[0,2,4].map(i=>parseInt(v.substr(i,2),16))};const A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(lerp(v,B[i],k)).toString(16).padStart(2,'0')).join('')}
function heart(x,y,s,c){X.fillStyle=c;heartP(x,y,s);X.fill()}
// ---------- landskab ----------
function vesuvius(x,y,s,t){X.save();X.translate(x,y);X.scale(s,s);poly([[-420,0],[-150,-300],[-60,-330],[-30,-300],[40,-340],[120,-300],[420,0]],'#6b5a7a');poly([[0,-320],[40,-340],[120,-300],[420,0],[150,0]],'#584866');
 // røgsky (tegnet som flade bobler der vokser)
 for(let k=0;k<7;k++){const u=((t*.18+k/7)%1),px=20+u*120+Math.sin(u*6+k)*20,py=-360-u*360;circ(px,py,40+u*70,`rgba(240,230,215,${.85*(1-u)})`)}X.restore()}
function pine(x,y,s,c=C.dgrn){X.save();X.translate(x,y);X.scale(s,s);ln([[0,0],[-14,-220],[10,-330]],C.brn,22);ln([[-8,-240],[-70,-300]],C.brn,12);ln([[4,-300],[80,-350]],C.brn,12);
 ell(-60,-330,120,46,c);ell(60,-370,140,52,c);ell(10,-400,110,40,mixC(c,'#ffffff',.12));htEll(40,-350,120,26,C.ink,.3);X.restore()}
function napCity(x,y,s,lit=0,sd=3){const r=R(sd);X.save();X.translate(x,y);X.scale(s,s);const cs=['#e9b26a','#d9784a','#f0d9a6','#c8563c','#efc28a','#b8d0c4'];
 for(let row=0;row<4;row++)for(let i=0;i<14;i++){const bw=60+r()*40,bh=50+r()*60,bx=-560+i*80+(row%2)*30+r()*10,by=-row*70-bh+row*6;rect(bx,by,bw,bh+20,cs[r()*6|0]);rect(bx,by,bw,8,'rgba(0,0,0,.18)');
  for(let wy=by+16;wy<by+bh;wy+=26)for(let wx=bx+10;wx<bx+bw-10;wx+=20){const on=lit>0&&r()<lit;rect(wx,wy,9,12,on?C.yel:'rgba(40,30,40,.55)')}}
 X.restore()}
function sea(y0,y1,t,c1=C.sea,c2=C.azz){rect(-200,y0,1480,y1-y0,c1);X.strokeStyle=c2;X.lineWidth=5;for(let k=0;k<9;k++){const yy=y0+20+k*(y1-y0)/9,ph=t*2+k*1.3;X.beginPath();for(let xx=-40;xx<=1120;xx+=40){const py=yy+Math.sin(xx*.02+ph)*5;xx<-30?X.moveTo(xx,py):X.lineTo(xx,py)}X.stroke()}}
function boat(x,y,s,c=C.cream){X.save();X.translate(x,y);X.scale(s,s);poly([[-60,0],[60,0],[44,22],[-44,22]],C.red);poly([[0,-90],[0,-4],[50,-4]],c);ln([[0,-96],[0,0]],C.ink,4);X.restore()}
// ---------- biler (side, plakat-stil) ----------
function wheel(x,y,r,rot,rim='#d8d9db'){circ(x,y,r,C.ink);circ(x,y,r*.66,rim);X.save();X.translate(x,y);X.rotate(rot);X.fillStyle=mixC(rim,'#000',.35);for(let k=0;k<5;k++){X.rotate(TAU/5);X.beginPath();X.moveTo(-r*.1,0);X.lineTo(-r*.06,r*.6);X.lineTo(r*.06,r*.6);X.lineTo(r*.1,0);X.fill()}X.restore();circ(x,y,r*.16,'#555a60')}
function speedLines(x,y,w,h,t,c='rgba(251,241,220,.8)',n=9,sd=5){const r=R(sd);for(let k=0;k<n;k++){const yy=y+r()*h,ll=w*(.3+r()*.7),off=((t*3+r())%1)*w;rect(x-off,yy,ll,4+r()*6,c)}}
// sportsvogn i stil med en Audi RS-stationcar (side). o.col, o.rot (hjul), o.lights, o.rings
function audi(x,y,s,o={}){const B=o.col||'#7f878e',D=mixC(B,'#000',.35);X.save();X.translate(x,y);X.scale(s*(o.dir||1),s);
 shadowE(0,6,480,26,.55);
 poly([[-470,-60],[-462,-150],[-420,-175],[-260,-190],[-150,-300],[200,-305],[300,-250],[440,-200],[480,-160],[484,-70],[460,-40],[-450,-40]],B);
 poly([[-130,-282],[190,-288],[270,-246],[-40,-236],[-200,-226]],C.ink);rect(30,-290,14,60,B);
 htPoly([[-470,-110],[484,-110],[484,-70],[460,-40],[-450,-40]],C.ink,.4);
 ln([[-440,-150],[470,-150]],mixC(B,'#fff',.35),5);
 wheel(-290,-58,88,o.rot||0);wheel(300,-58,88,o.rot||0);
 X.fillStyle=D;X.beginPath();X.arc(-290,-58,104,PI,TAU);X.lineTo(-186,-58);X.fill();X.beginPath();X.arc(300,-58,104,PI,TAU);X.fill();wheel(-290,-58,88,o.rot||0);wheel(300,-58,88,o.rot||0);
 // lygter
 rr(452,-170,30,26,8,o.lights?'#fff6c8':'#d8d4c4');rr(-474,-160,22,30,6,o.tail?'#ff3a2a':C.dred);
 if(o.tail){X.save();X.globalCompositeOperation='lighter';circ(-480,-146,80,'rgba(255,60,40,.25)');X.restore()}
 if(o.rings!==false)rings4(392,-112,.42,'#e8e8ea');
 if(o.badge)T(o.badge,-380,-80,30,'#e8e8ea',{f:'OSB'});
 X.restore()}
function rings4(x,y,s,c='#d9dadc'){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle=c;X.lineWidth=14;for(let k=0;k<4;k++){X.beginPath();X.arc(-105+k*70,0,46,0,TAU);X.stroke()}X.restore()}
// 911 Turbo S-silhuet (side): rund front, faldende tag, stor bagvinge
function p911(x,y,s,o={}){const B=o.col||C.yel,D=mixC(B,'#000',.32),Lt=mixC(B,'#fff',.35);X.save();X.translate(x,y);X.scale(s*(o.dir||1),s);shadowE(0,6,500,24,.55);
 // klassisk 911-profil: lav front med lygte-pukler, taget højest over B-stolpen, lang faldende bagende
 X.fillStyle=B;X.beginPath();X.moveTo(478,-40);X.quadraticCurveTo(500,-60,492,-86);X.quadraticCurveTo(470,-112,420,-124);X.quadraticCurveTo(300,-136,190,-150);
 X.quadraticCurveTo(110,-236,0,-246);X.quadraticCurveTo(-110,-248,-200,-212);X.quadraticCurveTo(-340,-150,-460,-118);X.quadraticCurveTo(-506,-100,-500,-60);X.lineTo(-490,-40);X.closePath();X.fill();
 // forskærm-pukkel og bagskærm (bred)
 X.beginPath();X.ellipse(330,-118,150,30,0,PI,TAU);X.fill();X.beginPath();X.ellipse(-300,-104,190,40,0,PI,TAU);X.fill();
 // rude med den spidse bagrude
 X.fillStyle=C.ink;X.beginPath();X.moveTo(172,-156);X.quadraticCurveTo(100,-226,0,-232);X.quadraticCurveTo(-100,-232,-180,-200);X.lineTo(-270,-160);X.closePath();X.fill();ln([[14,-232],[4,-158]],B,13);
 ln([[-460,-112],[470,-110]],Lt,4);htPoly([[-505,-84],[495,-84],[492,-60],[478,-40],[-490,-40],[-502,-60]],C.ink,.4);
 // Turbo S-bagvinge
 poly([[-360,-150],[-500,-142],[-506,-122],[-370,-130]],D);rect(-445,-146,12,20,D);
 // luftindtag foran baghjulet
 rr(-160,-120,70,26,10,D);
 X.fillStyle=D;X.beginPath();X.arc(-300,-56,102,PI,TAU);X.fill();X.beginPath();X.arc(310,-56,98,PI,TAU);X.fill();
 wheel(-300,-56,90,o.rot||0,'#3a3c40');wheel(310,-56,86,o.rot||0,'#3a3c40');
 ell(452,-110,30,22,'#fff3c4');ell(452,-110,18,13,'#ffffff');rr(-506,-112,20,30,6,o.tail?'#ff3a2a':C.dred);
 if(o.badge!==false)T('TURBO S',-420,-78,30,C.ink,{f:'OSB',ls:2});
 if(o.num)o.num();
 X.restore()}
// ---------- genstande ----------
function ball(x,y,r,rot){X.save();X.translate(x,y);X.rotate(rot);circ(0,0,r,C.cream);
 const pent=(cx,cy,rr)=>{X.beginPath();for(let k=0;k<5;k++){const a=-PI/2+k*TAU/5;k?X.lineTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr):X.moveTo(cx+Math.cos(a)*rr,cy+Math.sin(a)*rr)}X.closePath();X.fillStyle=C.ink;X.fill()};
 pent(0,0,r*.34);for(let k=0;k<5;k++){const a=-PI/2+k*TAU/5+PI/5;pent(Math.cos(a)*r*.82,Math.sin(a)*r*.82,r*.26)}
 X.beginPath();X.arc(0,0,r,0,TAU);X.strokeStyle=C.ink;X.lineWidth=r*.06;X.stroke();X.restore();htEll(x+r*.25,y+r*.25,r*.7,r*.7,C.ink,.25)}
function pistol(x,y,s,ang,col=C.ink,o={}){X.save();X.translate(x,y);X.rotate(ang);X.scale(s,s*(o.flip?-1:1));
 poly([[-20,-34],[120,-34],[124,-30],[124,-12],[-20,-12]],col);poly([[-18,-12],[90,-12],[86,-4],[-18,-4]],col);poly([[-16,-6],[18,-6],[8,46],[-30,42]],col);
 X.strokeStyle=col;X.lineWidth=6;X.beginPath();X.moveTo(22,-4);X.quadraticCurveTo(24,18,48,14);X.lineTo(52,-4);X.stroke();
 if(o.hl)ln([[0,-28],[110,-28]],o.hl,4);X.restore()}
function flash(x,y,ang,sz,k){if(k<0||k>1)return;const a=1-k;X.save();X.translate(x,y);X.rotate(ang);X.globalAlpha=a;const pts=[];for(let i=0;i<14;i++){const an=i/14*TAU,r=(i%2?.38:1)*sz*(i===0?1.7:1);pts.push([Math.cos(an)*r+sz*.4,Math.sin(an)*r*.75])}
 poly(pts,C.yel);X.scale(.55,.55);poly(pts,C.cream);X.restore()}
function burst(x,y,r,c,txt,tc=C.ink,n=14,rot=0){X.save();X.translate(x,y);X.rotate(rot);const p=[];for(let k=0;k<n*2;k++){const a=k/(n*2)*TAU,rr=k%2?r*.68:r;p.push([Math.cos(a)*rr,Math.sin(a)*rr])}
 X.save();X.translate(8,8);poly(p,C.ink);X.restore();poly(p,c);if(txt)T(txt,0,r*.2,r*.52,tc,{sh:c===C.cream?null:C.cream,sd:3});X.restore()}
function stamp(txt,x,y,sz,col,k,rot=-.15){if(k<=0)return;const s=1+(1-backO(Math.min(1,k)))*.6;X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.globalAlpha=.88;
 X.font=`${sz}px OSB`;const w=X.measureText(txt).width;X.strokeStyle=col;X.lineWidth=sz*.09;X.strokeRect(-w/2-sz*.3,-sz*.95,w+sz*.6,sz*1.25);X.fillStyle=col;X.textAlign='center';X.fillText(txt,0,0);X.restore()}
