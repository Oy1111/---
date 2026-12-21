// ICEKIID – CYPHER · MODELLERVOKS: én ler-scene pr. linje. Verdens-koordinater (bordkant y=1338, ting står på y=1462).
// Scener med a>=20.5 tegnes med kameraet flyttet 1400 px (efter "tag det videre"), så de også står omkring x=540.
const DB=DBEAT,GND=1580;
function life(t,a,b,k=1){return mul(pop(t,a,k),mash(t,b))}
function bn(t,a=1){const b=bobAt(t)*a;return[1+.03*b,1-.045*b]}
function beatPh(t){return((((t-PH)%BEAT)+BEAT)%BEAT)/BEAT}
function starP(r1,r2,n=5,a0=-PI/2){const p=new Path2D();for(let i=0;i<=2*n;i++){const r=i%2?r2:r1,a=a0+i*PI/n;i?p.lineTo(Math.cos(a)*r,Math.sin(a)*r):p.moveTo(Math.cos(a)*r,Math.sin(a)*r)}p.closePath();return p}
function heartP(s){const p=new Path2D();p.moveTo(0,s*.9);p.bezierCurveTo(-s*1.1,s*.2,-s*1.05,-s*.75,-s*.5,-s*.8);p.bezierCurveTo(-s*.2,-s*.83,0,-s*.6,0,-s*.42);p.bezierCurveTo(0,-s*.6,s*.2,-s*.83,s*.5,-s*.8);p.bezierCurveTo(s*1.05,-s*.75,s*1.1,s*.2,0,s*.9);p.closePath();return p}
function flameP(w,h,ph){const p=new Path2D();const k=Math.sin(ph)*w*.28;p.moveTo(0,0);p.bezierCurveTo(w,0,w*.9,-h*.45,k+w*.15,-h*.7);p.quadraticCurveTo(k*1.4,-h*.95,k*1.2,-h);p.quadraticCurveTo(k-w*.2,-h*.8,-w*.5,-h*.55);p.bezierCurveTo(-w,-h*.35,-w,0,0,0);p.closePath();return p}
function flame(x,X,Y,w,h,sd){const ph=STEP*1.9+sd*2.3;x.save();x.translate(X,Y);fl(x,flameP(w,h,ph),P.red);fl(x,flameP(w*.7,h*.74,ph+1.3),P.org);fl(x,flameP(w*.42,h*.46,ph+2.1),P.yel);x.restore()}
function lipsDraw(x,pk=0){const up=new Path2D('M-120 0 C-90 -30 -55 -62 -25 -50 C-12 -45 -5 -38 0 -34 C5 -38 12 -45 25 -50 C55 -62 90 -30 120 0 C60 -8 -60 -8 -120 0 Z');const lo=new Path2D('M-116 12 C-60 14 60 14 116 12 C90 56 40 76 0 76 C-40 76 -90 56 -116 12 Z');x.save();x.scale(1-pk*.25,1+pk*.1);fl(x,up,P.red);fl(x,lo,'#cf3a2c');x.restore()}
const MOUTH='#4f2016';
// ---------- ler-figur (anker = mellem fødderne, ca. 335 høj ved skala 1) ----------
function fig(o={}){const body=o.body||P.navy,skin=o.skin||P.skin,pants=o.pants||'#34405a';const SH=[[-54,-180],[54,-180]];
 const arm=(x,i,ang,len,bend)=>{const [sx,sy]=SH[i];const hx=sx+Math.cos(ang)*len,hy=sy+Math.sin(ang)*len,mx=(sx+hx)/2-Math.sin(ang)*bend*(i?1:-1),my=(sy+hy)/2+Math.cos(ang)*bend*(i?1:-1);coil(x,bez([sx,sy],[mx,my],[mx,my],[hx,hy],12),26,o.sleeve||body);if(o.stripe)coil(x,part(bez([sx,sy],[mx,my],[mx,my],[hx,hy],12),.62).slice(-2),27,o.stripeC||P.silver);blob(x,hx,hy,18,18,skin,i+9);return[hx,hy]};
 return{m:x=>{if(o.back)o.back(x);const lg=o.legs||[0,0];
   coil(x,[[-24,-8+lg[0]],[-24,-74]],34,pants);coil(x,[[24,-8+lg[1]],[24,-74]],34,pants);blob(x,-32,-8+lg[0],32,17,o.shoe||P.blk,1,.02);blob(x,32,-8+lg[1],32,17,o.shoe||P.blk,2,.02);
   const bp=new Path2D();bp.roundRect(-64,-210,128,154,[50,50,24,24]);fl(x,bp,body);if(o.skirt)o.skirt(x);
   if(o.hood)blob(x,0,-266,84,84,body,4,.02);
   if(!o.hood){blob(x,-65,-258,14,19,skin,5);blob(x,65,-258,14,19,skin,6)}
   blob(x,0,-262,o.hood?56:66,o.hood?58:64,skin,o.seed||3,.02);if(o.hair)o.hair(x);if(o.m)o.m(x)},
  t:x=>{const hs=[arm(x,0,o.aL??1.95,o.lL??80,o.bL??0),arm(x,1,o.aR??1.19,o.lR??80,o.bR??0)];
   if(o.stripe){coil(x,[[-58,-142],[58,-142]],15,o.stripeC||P.silver)}
   if(o.chain)coil(x,arcP(0,-205,40,.3,PI-.3,14,26),8,P.gold);
   const ey=-270;eye(x,-23,ey,14,o.lx||0,o.ly||0,o.bl||0);eye(x,23,ey,14,o.lx||0,o.ly||0,o.bl||0);
   if(o.shades){rr(x,-52,-286,46,28,10,P.blk);rr(x,6,-286,46,28,10,P.blk);coil(x,[[-8,-276],[8,-276]],6,P.blk)}
   if(o.glasses){x.save();x.lineWidth=6;x.strokeStyle=P.blk;x.beginPath();x.arc(-23,ey,22,0,TAU);x.moveTo(45,ey);x.arc(23,ey,22,0,TAU);x.moveTo(-1,ey);x.lineTo(1,ey);x.stroke();x.restore()}
   const mo=o.mouth||'smile';if(mo=='smile')coil(x,arcP(0,-250,20,.5,PI-.5,10),6,MOUTH);else if(mo=='o')blob(x,0,-234,11,13,MOUTH,7);else if(mo=='open'){blob(x,0,-236,22,17,MOUTH,7);blob(x,0,-228,12,7,P.pink,8)}else if(mo=='flat')coil(x,[[-14,-236],[14,-236]],6,MOUTH);else if(mo=='grin'){blob(x,0,-238,24,12,MOUTH,7);rr(x,-16,-246,32,8,3,P.wht)}
   if(o.cap){blob(x,0,-316,68,34,o.cap,12,.02);if(o.cap2!==false)blob(x,o.capSide?62:0,-298,o.capSide?44:72,12,o.cap2||o.cap,13,.02)}
   if(o.beanie){blob(x,0,-316,70,42,o.beanie,14,.02);rr(x,-70,-306,140,24,12,o.beanie2||o.beanie)}
   if(o.t)o.t(x,hs)}}}
function putFig(id,X,Y,S,rot,o){const f=fig(o);put(id,X,Y,S,rot,f.m,f.t,o)}
const SK=[P.skin,'#c98a5c','#8d5a3a','#e9b993','#b97a4e'];
// =========================================================
// S1–S2 (0–5,47): klumpen bliver et fjollet hoved (Er du dum eller hvad?) -> en trædukke, hvis næse vokser
scn(0,5.6,t=>{
 if(t<1.46){const u=eo(lin(t,.07,.42)),w=t>.42?.1*Math.exp(-(t-.42)*8)*Math.sin((t-.42)*30):0,sl=t>.88?.13*Math.exp(-(t-.88)*8)*Math.cos((t-.88)*30):0,ms=mash(t,1.44,.16);
  const rx=lerp(80,222,u),ry=lerp(52,212,u),col=mixc(P.tan,P.skin,u),S=[ms[0]*(1-w*.5+sl),ms[1]*(1+w-sl)];csh(540,GND,rx*1.2);
  put(1,540,GND,S,t>.88?-.07*Math.exp(-(t-.88)*5)*Math.sin((t-.88)*14):0,x=>{blob(x,0,-ry,rx,ry,col,3,.05);if(u>.5){blob(x,-rx*.99,-ry*1.02,30*u,40*u,col,6);blob(x,rx*.99,-ry*1.02,30*u,40*u,col,7)}},u>.55?x=>{
   const ep=pop(t,.3,1.3),dum=t>=.52,hit=t>=.88&&t<1.06;x.save();x.translate(0,-ry);x.scale(ep[0],ep[1]);
   eye(x,-70,-44,44,dum&&!hit?.8:0,dum?.15:0,hit?1:0);eye(x,70,-44,40,dum&&!hit?-.8:0,dum?-.1:0,hit?1:0);
   blob(x,0,18,26,20,'#d98f63',5);
   if(dum){blob(x,0,82,64,38,MOUTH,8,.03);blob(x,18,112,34,30,P.pink,9,.04);rr(x,-34,50,26,22,6,P.wht);rr(x,8,50,26,22,6,P.wht)}else coil(x,arcP(0,40,50,.4,PI-.4,16),12,MOUTH);
   if(hit)for(let k=0;k<3;k++){x.save();x.translate(-200+k*30,-210-k*10);x.rotate(k*.6);fl(x,starP(26,11),P.yel);x.restore()}x.restore()}:null);
  // hånden klasker panden på "hvad?"
  const hin=eo(lin(t,.72,.86)),hout=eio(lin(t,1.06,1.3)),hx=lerp(1320,790,hin)+lerp(0,560,hout);
  if(hin>0&&hout<1)put(2,hx,GND-410,[1,1],.15,null,x=>{coil(x,[[30,10],[600,90]],70,P.red);blob(x,0,0,62,72,'#c98a5c',15,.03);for(let i=0;i<4;i++)coil(x,[[-40,-48+i*30],[-104,-56+i*33]],26,'#c98a5c');coil(x,[[-6,46],[-46,82]],28,'#c98a5c')})}
 // trædukken
 if(t>=1.3){const S=life(t,1.44,5.47);if(S[1]<=0)return;const sway=.025*Math.sin(t*3.2);const bl=(Math.abs(t-2.29)<.07||Math.abs(t-2.58)<.07)?1:0;
  const nl=40+130*eo(lin(t,3.83,3.98))+170*eo(lin(t,4.13,4.28))+90*eo(lin(t,4.66,4.8)),nb=t>3.83?1+.18*Math.exp(-(t-3.83)*9)*Math.sin((t-3.83)*30):1;
  csh(540,GND,170);
  put(3,540,GND,mul(S,[.92,.92]),sway,x=>{
   for(const [a,b] of [[[-150,-110],[-200,-702]],[[150,-110],[200,-702]],[[-60,-490],[-40,-702]]])coil(x,[a,b],4,'#efe3c8');
   coil(x,[[-230,-702],[230,-702]],22,P.wood);coil(x,[[0,-770],[0,-640]],20,P.wood);
   rr(x,-150,-132,300,132,42,P.red);rr(x,-32,-190,64,76,16,P.wood);
   blob(x,0,-332,156,168,P.wood,11,.03);blob(x,-152,-330,24,34,P.wood,12);
   x.save();x.translate(118,-336);x.scale(nb,1);coil(x,[[0,0],[nl,-6]],40,P.wood);blob(x,nl,-6,22,21,'#bf7a41',13);x.restore();
   x.save();x.globalAlpha=.55;for(const [cx,cy,r,a0] of [[-70,-260,60,.3],[-40,-400,44,2.4],[40,-200,30,3.6]])coil(x,arcP(cx,cy,r,a0,a0+1.4,10),5,'#9c6232');x.restore()},
  x=>{eye(x,62,-372,30,.6,-.1,bl);coil(x,[[28,-418],[96,-414]],10,'#4a2a16');blob(x,44,-292,26,22,P.pink,16);coil(x,arcP(70,-292,36,.3,1.7,10),9,MOUTH);
   poly(x,[[-150,-446],[110,-470],[-150,-640]],P.red,26);blob(x,-150,-642,30,28,P.yel,17);
   blob(x,0,-96,12,12,P.yel,18);blob(x,0,-48,12,12,P.yel,19);rr(x,-150,-132,300,26,12,P.wht);
   if(t>=4.66){const lp=pop(t,4.66,1.2);x.save();x.translate(118+nl*nb,-344);x.scale(lp[0],lp[1]);coil(x,[[0,0],[8,-46]],9,'#6b4120');x.translate(34,-74);x.rotate(-.6);blob(x,0,0,38,18,P.grn,20,.04);coil(x,[[-30,0],[30,0]],4,P.grnD);x.restore()}})}});
// S3 (5,47–8,05): Cocio-flasken er fuld, får vinger og flyver, chokolade sprøjter
scn(5.3,8.15,t=>{const S=pop(t,5.47);if(S[1]<=0)return;
 const fly=eio(lin(t,6.07,6.55)),lift=-190*fly+16*Math.sin(t*9)*fly,ex=980*ei(lin(t,7.7,8.05));
 const drunk=t>5.85?.13*Math.sin((t-5.85)*13)*Math.exp(-Math.max(0,t-6.1)*4):0,tilt=drunk+.07*Math.sin(t*5)*fly+.3*ei(lin(t,7.7,8.05));
 csh(540+ex*.3,GND,125*(1-.55*fly)*(1-lin(t,7.7,7.9)),1-.45*fly);
 const flap=Math.sin(t*17)*.45,wp=pop(t,6.07,1.2),lb=t>=7.43?pop(t,7.43,1.4):[1,1];
 put(4,540+ex,GND+lift,mul(S,[1.1,1.1]),tilt,x=>{
  if(wp[1]>0)for(const sd of [-1,1]){x.save();x.translate(sd*70,-300);x.scale(sd,1);x.rotate(-.25+flap);x.scale(wp[0],wp[1]);for(let k=0;k<4;k++)blob(x,58+k*34,-14-k*30,78-k*12,25,P.wht,21+k,.03);x.restore()}
  const bp=new Path2D();bp.moveTo(-96,-34);bp.quadraticCurveTo(-96,0,-64,0);bp.lineTo(64,0);bp.quadraticCurveTo(96,0,96,-34);bp.lineTo(96,-250);bp.bezierCurveTo(96,-312,42,-322,40,-372);bp.lineTo(40,-432);bp.lineTo(-40,-432);bp.lineTo(-40,-372);bp.bezierCurveTo(-42,-322,-96,-312,-96,-250);bp.closePath();fl(x,bp,P.choc);
  x.save();x.globalAlpha=.32;coil(x,[[-66,-50],[-68,-250]],16,'#ffffff');coil(x,[[-22,-360],[-22,-420]],8,'#ffffff');x.restore()},
 x=>{rr(x,-48,-476,96,48,12,P.red);x.save();x.globalAlpha=.45;for(let k=-3;k<=3;k++)coil(x,[[k*12,-468],[k*12,-436]],3,P.redD);x.restore();
  x.save();x.translate(0,-160);x.scale(lb[0],lb[1]);rr(x,-97,-70,194,140,18,P.cream);coil(x,[[-84,-52],[84,-52]],6,P.red);coil(x,[[-84,52],[84,52]],6,P.red);ctext(x,'Cocio',0,20,64,'#5a2e1a',{f:'PA',w:400,lw:2});x.restore()});
 // chokolade-dråber
 if(t>=6.43&&t<7.4)for(let k=0;k<3;k++){const u=t-6.43-k*.05;if(u<0)continue;const X=540+(k-1)*260*u,Y=GND-190-470-420*u+1100*u*u;if(Y>GND-20)continue;put(30+k,X,Y,[1,1],0,x=>blob(x,0,0,20,24,P.choc,30+k,.06))}
 if(t>=7.43)[[250,1080],[830,1040],[800,1310],[270,1340]].forEach(([X,Y],k)=>{const s=life(t,7.43+k*.05,7.95);put(35+k,X,Y,s,k*.3,null,x=>fl(x,starP(46,19),P.yel))})});
// S4–S5 (8,05–13,49): pengebundter falder og stables, vækkeur på "pronto", motto på væggen, krone og lottokugler
function bundle(x){poly(x,[[-170,-100],[-142,-128],[198,-128],[170,-100]],'#eca093',6);poly(x,[[170,-100],[198,-128],[198,-28],[170,0]],'#b05a4e',6);rr(x,-170,-100,340,100,10,'#d97b6b')}
function bundleT(x){x.save();x.strokeStyle='#b4574b';x.lineWidth=5;x.strokeRect(-156,-88,312,76);x.restore();ctext(x,'1000',-90,-32,40,P.cream,{lw:2});blob(x,98,-50,24,28,'#b4574b',3);rr(x,-24,-104,48,108,6,'#f1d48a');ctext(x,'KR',0,-40,22,'#8a5a1a',{lw:1})}
scn(8.0,13.6,t=>{
 const T0=[8.35,8.69,9.05,10.66],DX=[0,14,-10,8],RT=[0,.03,-.025,.02];
 T0.forEach((t0,i)=>{const d=drop(t,t0,1000);if(!d)return;const ms=mash(t,13.42+i*.02);const S=mul([d[1],d[2]],ms);const b=t>10.66&&t<10.9?bn(t,1):[1,1];
  if(i==0)csh(360,GND,230);put(50+i,360+DX[i],GND-i*100+d[0],mul(S,b),RT[i],bundle,bundleT)});
 // vækkeur
 {const S=life(t,9.96,10.62);if(S[1]>0){const ring=t<10.5?.1*Math.sin(t*70):0;csh(800,GND,120);put(60,800,GND,S,ring,x=>{blob(x,-58,-10,22,14,P.blk,1);blob(x,58,-10,22,14,P.blk,2);blob(x,-66,-236,40,36,P.gold,3);blob(x,66,-236,40,36,P.gold,4);coil(x,[[-66,-262],[66,-262]],10,P.grey);blob(x,0,-128,108,108,P.red,5,.02)},
  x=>{blob(x,0,-128,80,80,P.cream,6,.01);coil(x,[[0,-128],[0,-182]],9,P.blk);coil(x,[[0,-128],[38,-128]],9,P.blk);blob(x,0,-128,9,9,P.red,7);if(t<10.5)for(const sd of [-1,1])for(let k=0;k<3;k++)coil(x,arcP(sd*150,-200,30+k*22,sd>0?-.7:PI-.7+0,sd>0?.7:PI+.7,8),7,P.cream)})}}
 // motto på væggen
 {const S=life(t,11.28,13.45);if(S[1]>0)put(61,790,1150,S,-.04,x=>{coil(x,[[-90,-140],[0,-210],[90,-140]],5,'#efe3c8');blob(x,0,-212,10,10,P.grey,2);rr(x,-160,-140,320,200,22,P.brown)},x=>{rr(x,-130,-112,260,144,14,P.cream);ctext(x,'PENGE',0,-28,58,P.red,{lw:2});x.save();x.translate(0,8);x.scale(.32,.32);fl(x,heartP(60),P.red);x.restore();for(const sd of [-1,1]){x.save();x.translate(sd*86,8);fl(x,starP(14,6),P.yel);x.restore()}})}
 // krone på toppen
 {const d=drop(t,12.02,800);if(d){const S=mul([d[1],d[2]],mash(t,13.4));put(62,382,GND-4*100-14+d[0],S,.06,x=>{poly(x,[[-90,0],[-100,-110],[-48,-56],[0,-130],[48,-56],[100,-110],[90,0]],P.gold,14)},x=>{blob(x,0,-34,16,16,P.red,3);blob(x,-50,-30,12,12,P.blue,4);blob(x,50,-30,12,12,P.grn,5);for(const [X,Y] of [[-100,-114],[0,-134],[100,-114]])blob(x,X,Y,11,11,P.cream,X)})}}
 // lottokugler
 if(t>=12.3){const C=[P.red,P.yel,P.blue,P.grn,P.purp,P.org],N=['7','13','21','3','9','42'];for(let k=0;k<6;k++){const d=drop(t,12.52+k*.06,500+k*90);if(!d)continue;const X=590+k*64,Y=GND;csh(X,GND,52,.8);put(70+k,X,Y+d[0],mul([d[1],d[2]],mash(t,13.42+k*.01)),0,x=>blob(x,0,-46,46,46,C[k],70+k,.015),x=>{blob(x,0,-50,22,22,P.wht,80+k,.01);ctext(x,N[k],0,-41,N[k].length>1?22:26,P.blk,{lw:1})})}}});
// S6 (13,49–15,54): drengene laver lydeffekter
scn(13.4,15.6,t=>{const X=[205,425,655,875],TT=[13.49,13.66,13.84,13.98],BD=[P.red,P.yel,P.blue,P.grn],CP=[P.blk,P.red,P.navy,P.yel];
 X.forEach((xx,i)=>{const S=mul(life(t,TT[i],15.5-i*.02),bn(t,1));csh(xx,GND,95);const sing=t>=14.43;const op=sing&&Math.sin(t*28+i*2)>-.2;
  putFig(90+i,xx,GND,mul(S,[1.15,1.15]),0,{body:BD[i],skin:SK[i],cap:CP[i],capSide:i%2==1,mouth:op?'open':(t>=13.84?'grin':'smile'),aL:sing?2.6:1.95,aR:sing?.55:1.19,lx:(i<2?.4:-.4)})});
 const W_=[['BOOM',P.red,190,1060,-.12,14.43],['PSST',P.yel,425,1000,.08,14.75],['BRRR',P.blue,660,1060,-.06,15.07],['BADUM',P.grn,885,1000,.1,15.3]];
 W_.forEach(([s,col,xx,yy,r,t0],k)=>{const S=life(t,t0,15.48);if(S[1]<=0)return;put(100+k,xx,yy,S,r,null,x=>{ctext(x,s,0,0,s.length>4?54:64,col,{side:'rgba(0,0,0,.28)',th:5});for(const sd of [-1,1])for(let j=0;j<2;j++)coil(x,[[sd*(s.length>4?100:90),-30+j*30],[sd*(s.length>4?128:118),-40+j*34]],6,P.cream)})})});
// S7 (15,54–18,01): en-to og en højre på sandsækken, så et slot ("kastler")
scn(15.3,19.4,t=>{
 const HT=[15.54,15.79,16.43],AM=[.1,.1,.42];let sw=0,gx=250;
 HT.forEach((h,i)=>{if(t>=h)sw+=AM[i]*Math.exp(-(t-h)*2.6)*Math.sin((t-h)*7.5);const f=eo(lin(t,h-.07,h)),b=eio(lin(t,h+.06,h+.3));if(t>=h-.07&&t<h+.3)gx=lerp(250,525,f*(1-b))});
 const sb=life(t,15.36,17.24),gS=life(t,15.42,17.2);
 if(sb[1]>0)put(110,690,950,sb,sw,x=>{for(let k=0;k<5;k++)blob(x,0,14+k*24,9,14,P.grey,k);rr(x,-40,124,80,24,8,'#3d3330');rr(x,-92,140,184,330,70,'#9b2e24')},x=>{rr(x,-92,250,184,40,8,P.cream);ctext(x,'PUNCH',0,282,30,'#9b2e24',{lw:1})});
 if(gS[1]>0)put(111,gx,1250,gS,-.05,null,x=>{coil(x,[[-120,10],[-700,60]],64,P.navy);rr(x,-146,-50,60,100,20,P.wht);blob(x,0,0,92,76,P.red,5,.02);blob(x,-14,-60,44,26,P.red,6);coil(x,arcP(-10,4,50,-1.1,.9,10),6,P.redD)});
 if(t>=16.43){const S=life(t,16.43,17.1,1.3);put(112,575,1150,S,-.15,null,x=>{fl(x,starP(150,90,10),P.yel);ctext(x,'POW!',0,26,82,P.red,{side:P.redD,th:6})})}
 // slottet
 {const S=pop(t,17.39);if(S[1]>0){csh(540,GND,280);const fw=Math.sin(t*10)*14;put(113,540,GND,mul(S,[1.1,1.1]),0,x=>{const sand='#dcb47c';rr(x,-170,-230,340,230,10,sand);for(let k=0;k<5;k++)rr(x,-170+k*72,-272,52,52,8,sand);for(const tx of [-230,120]){rr(x,tx,-350,110,350,10,sand);for(let k=0;k<3;k++)rr(x,tx+k*40,-388,30,46,7,sand)}coil(x,[[176,-388],[176,-500]],10,P.brown)},
  x=>{x.save();x.translate(0,0);const g=new Path2D();g.roundRect(-52,-140,104,140,[52,52,0,0]);fl(x,g,'#4d3322');x.restore();for(const tx of [-175,175]){rr(x,tx-10,-300,20,56,10,'#4d3322')}poly(x,[[182,-496],[290,-470+fw*.3],[182,-436]],P.red,12);x.save();x.globalAlpha=.5;for(let r=0;r<3;r++)for(let k=0;k<4;k++)coil(x,[[-150+k*80+(r%2)*40,-200+r*48],[-100+k*80+(r%2)*40,-200+r*48]],5,'#b88c56');x.restore()})}}});
// S8 (18,01–20,57): "tag det videre" – kameraet glider to gange til højre langs en pil; studenterhue på "semester"
scn(18.0,20.65,t=>{const u=lin(t,18.12,19.3);const pts=bez([700,1700],[1100,1650],[1500,1750],[1830,1690],40);
 if(u>0){const ms=mash(t,20.5);put(120,0,0,[1,ms[1]>0?1:0],0,x=>{coil(x,part(pts,u),54,P.yel);if(u>=.98){const S=pop(t,19.3);x.save();x.translate(1830,1690);x.rotate(-.18);x.scale(S[0],S[1]);poly(x,[[0,-56],[86,0],[0,56]],P.yel,18);x.restore()}},null,{boil:.5})}
 [[900,18.3,P.red],[1250,18.5,P.blue],[1600,18.95,P.grn]].forEach(([X,t0,col],k)=>{const S=life(t,t0,20.5);put(121+k,X,1090,S,0,x=>{for(let j=0;j<2;j++)poly(x,[[-50+j*70,-70],[10+j*70,0],[-50+j*70,70],[-20+j*70,70],[40+j*70,0],[-20+j*70,-70]],col,10)})});
 const S=life(t,19.05,20.52);if(S[1]<=0)return;csh(1940,GND,110);const cp=drop(t,19.79,700),hi=t>=19.79;
 putFig(125,1940,GND,mul(S,[1.2,1.2]),0,{body:P.blue,skin:SK[1],mouth:hi?'grin':'smile',aR:hi?-1.2:1.19,bR:hi?-14:0,back:x=>{rr(x,-80,-200,160,140,40,P.brown)},hair:x=>blob(x,0,-312,62,26,P.blk,9),
  t:(x,hs)=>{if(cp){x.save();x.translate(0,-326+cp[0]);x.scale(cp[1],cp[2]);rr(x,-56,-10,112,40,10,P.blk);poly(x,[[-104,-14],[0,-48],[104,-14],[0,20]],P.blk,8);blob(x,0,-16,10,8,P.yel,3);coil(x,[[0,-16],[86,-6],[92,50]],6,P.yel);blob(x,92,56,12,16,P.yel,4);x.restore()}
   if(hi){const sp=pop(t,19.95);x.save();x.translate(hs[1][0],hs[1][1]-10);x.rotate(-.3);x.scale(sp[0],sp[1]);rr(x,-20,-80,40,150,18,P.cream);coil(x,[[-22,-4],[22,-4]],12,P.red);x.restore()}}})});
// S9 (20,57–23,63): ham og damfro er varme (hår i brand), "test mig" – pil i plet
scn(20.4,23.75,t=>{
 [[300,20.57,P.red,SK[2],P.blk],[560,20.94,P.purp,SK[3],'#6b3a1e']].forEach(([X,t0,bd,sk,hr_],i)=>{const S=mul(life(t,t0,23.6),bn(t,1));csh(X,GND,100);const hot=t>=21.59;
  putFig(130+i,X,GND,mul(S,[1.1,1.1]),0,{body:bd,skin:sk,mouth:hot?'o':'smile',hair:x=>blob(x,0,-308,64,30,hr_,9),aL:hot?2.5:1.95,aR:hot?.65:1.19,lx:i?-.3:.3,t:(x)=>{if(hot){const fp=pop(t,21.59+i*.05);x.save();x.translate(0,-318);x.scale(fp[0],fp[1]);flame(x,-26,0,40,120,i*3);flame(x,30,0,44,150,i*3+1);x.restore();for(const sd of [-1,1])blob(x,sd*58,-234,7,10,'#9fd4f0',sd+i)}}})});
 if(t>=21.59){const S=life(t,21.62,23.6);[[150,0],[430,1],[690,2]].forEach(([X,k])=>{put(133+k,X,GND,S,0,x=>flame(x,0,0,46,140,k+5))})}
 {const S=life(t,22.51,23.6),wb=t>=22.89?.06*Math.exp(-(t-22.89)*5)*Math.sin((t-22.89)*24):0;if(S[1]>0){csh(860,GND,90);put(136,860,GND,S,wb,x=>{coil(x,[[-50,0],[-20,-200]],16,P.wood);coil(x,[[50,0],[20,-200]],16,P.wood);const R=[[120,P.red],[94,P.wht],[68,P.red],[42,P.wht],[18,P.red]];R.forEach(([r,col],k)=>blob(x,0,-300,r,r,col,k+40,.01))})}}
 if(t>=22.75){const f=eo(lin(t,22.75,22.89)),X=lerp(-80,840,f),Y=lerp(1150,GND-300,f);put(137,X,Y,[1,1],.06,null,x=>{coil(x,[[0,0],[-40,0]],8,P.grey);rr(x,-130,-13,92,26,12,P.red);poly(x,[[-128,0],[-176,-36],[-160,0],[-176,36]],P.yel,8)})}});
// S10 (23,63–25,80): DUM-hat, en ballerina og en dreng med briller og kolbe
scn(23.5,25.9,t=>{
 {const d=drop(t,24.16,900);if(d){csh(540,GND,90);put(140,540,GND+d[0],mul([d[1],d[2]],mash(t,25.72)),0,x=>{poly(x,[[-92,0],[92,0],[0,-330]],P.cream,22);blob(x,0,-340,26,24,P.red,3)},x=>ctext(x,'DUM',0,-80,58,P.red,{lw:2}))}}
 {const S=life(t,24.61,25.74),sp=.1*Math.sin(t*9);csh(260,GND,90);putFig(141,260,GND,mul(S,[1.1,1.1]),sp,{body:P.pink,skin:SK[3],aL:-1.95,aR:-1.19,lL:86,lR:86,mouth:'grin',lx:.3,hair:x=>{blob(x,0,-312,62,30,P.yel,9);blob(x,0,-350,30,26,P.yel,10)},skirt:x=>{for(let k=-3;k<=3;k++)blob(x,k*30,-96,40,22,'#f5b4c4',k+50,.04)},legs:[0,-30]})}
 {const S=life(t,25.14,25.76);csh(810,GND,95);const bub=t*6;putFig(142,810,GND,mul(S,[1.1,1.1]),0,{body:P.wht,skin:SK[0],glasses:true,mouth:'flat',lx:-.4,aR:1.9,lR:70,bR:-22,hair:x=>blob(x,0,-312,64,28,'#5a3a22',9),
   t:(x,hs)=>{const [hx,hy]=hs[1];x.save();x.translate(hx-10,hy-30);poly(x,[[-16,-60],[16,-60],[16,-30],[52,40],[-52,40],[-16,-30]],'#cfe6ef',10);poly(x,[[-34,6],[34,6],[52,40],[-52,40]],P.grn,8);for(let k=0;k<3;k++){const v=(bub+k*.33)%1;blob(x,(k-1)*12,-60-v*110,8+v*8,8+v*8,'#8fe07a',k+60)}x.restore()}})}});
// S11 (25,80–28,30): et stort rødt "?", så læber og et hjerte med pil
scn(25.7,28.4,t=>{
 {const S=life(t,26.22,27.18),tl=t>=26.7?.25*Math.exp(-(t-26.7)*6)*Math.sin((t-26.7)*20):0;if(S[1]>0)put(150,540,GND-40,S,tl,x=>{coil(x,[...arcP(0,-420,110,PI*1.05,PI*2.25,22),[60,-300],[0,-240],[0,-190]],62,P.red);blob(x,0,-80,40,38,P.red,3)})}
 {const S=life(t,27.25,28.22),pk=t>=27.25?.5+.5*Math.sin((t-27.25)*14):0;if(S[1]>0)put(151,400,1250,S,-.08,x=>lipsDraw(x,pk*.6),x=>{coil(x,[[-96,8],[96,8]],8,'#8e2016')})}
 {const S=life(t,27.72,28.24),hb=1+.08*bobAt(t);if(S[1]>0)put(152,780,1140,mul(S,[hb*.9,hb*.9]),.15,x=>{fl(x,heartP(120),'#e0475a')},x=>{coil(x,[[-150,100],[170,-96]],12,P.wood);poly(x,[[156,-126],[210,-128],[174,-80]],P.grey,8);for(const k of [0,1])poly(x,[[-150+k*22,100-k*14],[-190+k*22,70-k*14],[-202+k*22,110-k*14],[-166+k*22,126-k*14]],P.yel,6)})}});
// S12 (28,30–30,87): notesblok med kruseduller, så et publikum der synger med ("de kender mine tekster")
scn(28.2,30.95,t=>{
 {const S=life(t,28.3,30.82);if(S[1]>0){csh(540,GND,220);put(160,540,GND,mul(S,[1.08,1.08]),-.03,x=>{rr(x,-210,-440,420,440,22,P.cream)},x=>{x.save();x.globalAlpha=.8;for(let k=0;k<7;k++)coil(x,[[-180,-360+k*48],[180,-360+k*48]],4,'#8ab6e0');coil(x,[[-140,-420],[-140,-20]],4,'#e07a7a');x.restore();for(let k=0;k<8;k++)coil(x,arcP(-175+k*50,-440,16,PI,TAU+.6,8),9,P.grey);
  const SL=[[28.42,-368],[28.77,-320],[29.05,-272],[29.27,-224],[29.57,-176],[29.75,-128]];SL.forEach(([t0,y],k)=>{const u=lin(t,t0,t0+.25);if(u<=0)return;const p=[];for(let i=0;i<=24;i++){const xx=-120+i*12.5;p.push([xx,y-6+Math.sin(i*1.9+k)*9+(i%5==0?-6:0)])}coil(x,part(p,u*(k==5?.6:1)),6,'#3a3a5a')})})}}
 if(t>=30.27){for(let k=0;k<7;k++){const X=110+k*143,S=life(t,30.27+k*.03,30.84),sg=Math.sin(t*20+k)>0;put(165+k,X,1730,S,(k-3)*.03,null,x=>{blob(x,0,-60,62,66,SK[k%5],k+70,.02);if(k%3==0)blob(x,0,-112,60,28,[P.blk,P.red,P.navy][k%3==0?k%3:0],k);if(k%3==1)blob(x,0,-112,64,30,'#4b2e1c',k+5);eye(x,-20,-72,12,0,-.6);eye(x,20,-72,12,0,-.6);blob(x,0,-34,14,sg?16:10,MOUTH,k+80)})}
  for(let k=0;k<5;k++){const u=((t-30.27)*.9+k*.2)%1;if(t<30.3+k*.07)continue;const X=180+k*180+Math.sin(u*6+k)*30,Y=1500-u*420;put(175+k,X,Y,[1,1],.2*Math.sin(u*5),null,x=>{blob(x,0,0,20,15,P.yel,k);coil(x,[[16,-4],[16,-74]],7,P.yel);if(k%2)coil(x,[[16,-74],[44,-60]],7,P.yel)})}}});
// S13 (30,87–33,55): drengene ved min side i refleksveste – de lyser, når lyset fejer forbi
scn(30.8,33.62,t=>{const X=[150,340,540,740,930],TT=[30.87,31.0,31.25,31.12,31.05],SCL=[.96,1.03,1.14,1.03,.96];
 const beam=lin(t,32.0,33.1),bx=lerp(-400,1500,eio(beam)),fl2=t>=32.72?Math.exp(-(t-32.72)*3):0;
 X.forEach((xx,i)=>{const S=mul(life(t,TT[i],33.5),bn(t,.7));csh(xx,GND,90);const k=Math.max(beam>0&&beam<1?Math.exp(-(((xx-bx)/180)**2)):0,fl2);const sc=k>.02?mixc('#c9cdd2','#fffbe6',k):P.silver;
  putFig(180+i,xx,GND,mul(S,[SCL[i],SCL[i]]),0,{body:'#28344f',hood:true,skin:SK[(i+1)%5],stripe:true,stripeC:sc,mouth:i==2?'grin':'flat',lx:(2-i)*.25});
  if(k>.05&&S[1]>.3){const s=SCL[i];glow(xx,GND-142*s,140*s,.55*k,'255,250,225',40*s);glow(xx-60*s,GND-120*s,60*s,.4*k);glow(xx+60*s,GND-120*s,60*s,.4*k)}});
 if(beam>0&&beam<1){glow(bx,1250,520,.22,'255,236,190',300);glow(bx,1250,180,.25,'255,250,230')}});
// S14 (33,55–36,70): en gave rasler og springer op med "+1" ("vi giver dem lidt ekstra")
scn(33.45,36.75,t=>{const S=life(t,33.55,36.62);if(S[1]<=0)return;const sh=[34.29,34.46,34.75,35.09].reduce((a,h)=>a+(t>=h?.08*Math.exp(-(t-h)*10)*Math.sin((t-h)*40):0),0);const op=t>=35.51;
 csh(540,GND,190);const lid=op?eo(lin(t,35.51,35.75)):0;
 put(190,540,GND,S,sh,x=>{rr(x,-150,-236,300,236,16,P.red)},x=>{rr(x,-24,-236,48,236,8,P.yel);if(!op){x.save();x.translate(0,-236);rr(x,-166,-60,332,64,14,'#c23426');rr(x,-26,-60,52,64,8,P.yel);blob(x,-44,-84,44,28,P.yel,3);blob(x,44,-84,44,28,P.yel,4);blob(x,0,-74,18,18,'#e2a92a',5);x.restore()}});
 if(op){const lx=540+lid*420,ly=GND-236-lid*620;if(lid<1)put(191,lx,ly,[1,1],lid*1.6,null,x=>{rr(x,-166,-60,332,64,14,'#c23426');rr(x,-26,-60,52,64,8,P.yel);blob(x,-44,-84,44,28,P.yel,3);blob(x,44,-84,44,28,P.yel,4)});
  const sp=pop(t,35.51,1.1),ht=230*sp[1];put(192,540,GND-236,mul(S,[1,1]),0,x=>{const p=[];for(let i=0;i<=40;i++){p.push([Math.sin(i*PI/4)*38,-i/40*ht])}coil(x,p,9,P.grey)},null);
  put(193,540,GND-236-ht,mul(S,sp),Math.sin(t*12)*.06,null,x=>ctext(x,'+1',0,0,190,P.yel,{side:'#b9871c',th:12}));
  for(let k=0;k<14;k++){const u=t-35.51;const a=-PI/2+(hr(k)-.5)*2.4,v=700+hr(k+9)*600;const X=540+Math.cos(a)*v*u,Y=GND-260+Math.sin(a)*v*u+900*u*u;if(Y>GND)continue;put(200+k,X,Y,mash(t,36.62),u*8+k,null,x=>rr(x,-14,-8,28,16,5,[P.red,P.yel,P.blue,P.grn,P.pink][k%5]))}}});
// S15 (36,70–39,26): kannibal-monster med kniv og gaffel; et lille menneske "?!"
scn(36.6,39.35,t=>{const d=drop(t,36.70,1000);if(d){const S=mul([d[1],d[2]],mash(t,39.2));const no=t>=37.33&&t<37.95?.07*Math.sin((t-37.33)*26):0;const ch=.5+.5*Math.sin(t*16);csh(470,GND,250);
 put(210,470,GND+d[0],mul(S,bn(t,1)),no,x=>{blob(x,-110,-20,60,30,P.grnD,1);blob(x,110,-20,60,30,P.grnD,2);blob(x,0,-260,230,250,P.grn,3,.04);for(const [ex,ey] of [[-80,-470],[80,-470]])blob(x,ex,ey,40,44,P.grn,ex)},
  x=>{eye(x,-80,-476,36,.3,.2);eye(x,80,-476,36,.3,.2);coil(x,[[-130,-540],[-40,-516]],14,P.grnD);coil(x,[[130,-540],[40,-516]],14,P.grnD);
   const mh=30+70*ch;blob(x,0,-280,150,mh,'#4a1612',5,.03);for(let k=-3;k<=3;k++){poly(x,[[k*38-16,-280-mh+4],[k*38+16,-280-mh+4],[k*38,-280-mh+40]],P.wht,6);poly(x,[[k*38-16,-280+mh-4],[k*38+16,-280+mh-4],[k*38,-280+mh-38]],P.wht,6)}
   coil(x,[[-200,-250],[-290,-330]],40,P.grn);coil(x,[[200,-250],[290,-330]],40,P.grn);
   coil(x,[[-300,-300],[-300,-560]],16,P.silver);for(let k=-1;k<=1;k++)coil(x,[[-300+k*18,-560],[-300+k*18,-640]],9,P.silver);coil(x,[[-322,-560],[-278,-560]],12,P.silver);
   coil(x,[[300,-300],[300,-420]],20,P.brown);poly(x,[[286,-420],[316,-420],[318,-660],[290,-620]],P.silver,8)})}
 {const S=life(t,38.04,39.25),run=eio(lin(t,38.62,39.2)),X=860+run*420,stp=Math.sin(t*30)*10*(run>0?1:0);if(S[1]>0){csh(X,GND,40);putFig(215,X,GND,mul(S,[.5,.5]),run>0?.1:0,{body:P.yel,skin:SK[3],mouth:'o',lx:-.6,legs:[stp,-stp],aL:-2.2,aR:-.9});put(216,X,GND-245,life(t,38.1,39.2),0,null,x=>ctext(x,'?!',0,0,80,P.red,{side:P.redD,th:6}))}}});
// S16 (39,26–41,70): folk danser og hopper, sampleren med 4x4 pads lyser på slagene
scn(39.15,41.8,t=>{[[230,39.45,P.org,2],[460,39.60,P.blue,0]].forEach(([X,t0,bd,sk],i)=>{const S=life(t,t0,41.66);if(S[1]<=0)return;const ph=beatPh(t+i*.2),hop=t>=40.11?150:t>=39.6?60:0,yy=-hop*Math.sin(PI*ph);csh(X,GND,90*(1+yy/500));
  const sq=ph<.12||ph>.92?[1.08,.9]:[.97,1.04];putFig(220+i,X,GND+yy,mul(mul(S,sq),[1.05,1.05]),.08*Math.sin(PI*2*ph+i),{body:bd,skin:SK[sk],mouth:'grin',aL:-1.6-.8*Math.sin(PI*2*ph),aR:-1.5+.8*Math.sin(PI*2*ph),hair:x=>blob(x,0,-312,62,28,i?P.blk:'#7a3b1c',9),legs:[ph<.5?-20:0,ph<.5?0:-20]})});
 {const d=drop(t,40.61,900);if(d){const S=mul([d[1],d[2]],mash(t,41.66));csh(810,GND,200);const bi=Math.floor((t-PH)/DB);
  put(225,810,GND+d[0],S,0,x=>{rr(x,-190,-90,380,90,14,'#4d535a');poly(x,[[-190,-90],[-150,-300],[230,-300],[190,-90]],'#6c737b',10)},x=>{rr(x,-120,-292,120,46,8,'#2c4b3c');ctext(x,'SAMPLER',-60,-261,22,'#8fe0a0',{lw:1});for(let k=0;k<3;k++)blob(x,70+k*44,-272,13,13,P.blk,k);
   const C=[P.red,P.yel,P.grn,P.blue];for(let r=0;r<4;r++)for(let k=0;k<4;k++){const v=r/4,X=lerp(-170,-145,v)+k*lerp(86,82,v)+10,Y=-108-r*42;const on=t>=40.61&&((bi*5+r*4+k)%7==0);rr(x,X,Y-30,lerp(66,60,v),30,8,on?'#fff6d8':C[(r+k)%4]);if(on)glow(810+X+30,GND+Y-15,70,.55,'255,240,190',40)}})}}});
// S17 (41,70–44,44): træning på slagene, streger på væggen, pokal på "mester"
scn(41.6,44.55,t=>{const S=life(t,41.70,44.38);if(S[1]>0){const up=Math.abs(Math.sin(PI*beatPh(t)));csh(330,GND,110);
  putFig(230,330,GND,mul(S,[1.08,1.08]),0,{body:P.red,skin:SK[1],mouth:up>.6?'open':'flat',aL:-PI/2-.5-up*.3,aR:-PI/2+.5+up*.3,lL:lerp(60,90,up),lR:lerp(60,90,up),bL:30*(1-up),bR:30*(1-up),beanie:P.navy,
   t:(x,hs)=>{const y=(hs[0][1]+hs[1][1])/2;coil(x,[[hs[0][0]-60,y],[hs[1][0]+60,y]],12,P.grey);for(const sd of [-1,1]){const ex=sd<0?hs[0][0]-60:hs[1][0]+60;rr(x,ex-18,y-56,36,112,12,P.blk)}if(up>.7)blob(x,70,-300,8,12,'#9fd4f0',3)}})}
 [42.22,42.49,42.64,42.82,42.99].forEach((t0,k)=>{const s=life(t,t0,44.36);if(s[1]<=0)return;put(235+k,k<4?640+k*46:690,1180,s,k<4?0:-.95,x=>coil(x,[[0,-80],[0,80]],20,P.cream))});
 {const d=drop(t,43.19,900);if(d){csh(830,GND,120);put(240,830,GND+d[0],mul([d[1],d[2]],mash(t,44.4)),0,x=>{rr(x,-90,-46,180,46,10,P.brown);rr(x,-24,-130,48,90,10,P.gold);const cup=new Path2D('M-110 -330 L110 -330 C110 -200 60 -140 0 -136 C-60 -140 -110 -200 -110 -330 Z');fl(x,cup,P.gold);coil(x,arcP(-110,-270,48,PI*.5,PI*1.5,12),18,P.gold);coil(x,arcP(110,-270,48,-PI*.5,PI*.5,12),18,P.gold)},x=>ctext(x,'1',0,-200,110,P.cream,{side:'#b9871c',th:6}))}
  if(t>=43.19)[[680,1100],[980,1160],[740,1400],[960,1390]].forEach(([X,Y],k)=>{const s=life(t,43.25+k*.08,44.36,1.3);put(245+k,X,Y,s,t*2+k,null,x=>fl(x,starP(30,9,4),P.cream))})}});
// S18 (44,44–46,08): to drenge snakker i koder – morse-perler mellem dem, binære tal over
scn(44.35,46.3,t=>{[[230,P.grn,SK[0],.7],[850,P.org,SK[2],-.7]].forEach(([X,bd,sk,lk],i)=>{const S=mul(life(t,44.44+i*.1,46.2),bn(t,.8));csh(X,GND,95);const tk=Math.sin(t*26+i*3)>0;putFig(250+i,X,GND,mul(S,[1.05,1.05]),i?-.04:.04,{body:bd,skin:sk,lx:lk,mouth:tk?'o':'flat',cap:i?P.red:P.blk,capSide:!!i})});
 if(t>=45.08&&t<46.2){const sq='.-..-.--.-...-.';const mz=mash(t,46.2);for(let k=0;k<sq.length;k++){const u=(t-45.08)*1.2-k*.07;if(u<0||u>1)continue;const X=lerp(330,760,u),Y=1260+Math.sin(u*PI)*-60;put(255+k,X,Y,mz,0,null,x=>sq[k]=='.'?blob(x,0,0,15,15,P.yel,k):rr(x,-28,-12,56,24,12,P.yel))}}
 if(t>=45.70){const s='0110 1001';[...s].forEach((ch,k)=>{if(ch==' ')return;const S=life(t,45.70+k*.035,46.24,1.2);put(275+k,280+k*65,1080,S,(hr(k)-.5)*.2,null,x=>ctext(x,ch,0,0,96,P.cream,{side:'#b9a27e',th:6}))})}});
// S19 (46,08–49,45): pengemetoder (søjler og pil op), en der strasser af med solbriller, en 2-krone ruller ind
scn(46.0,49.55,t=>{
 {const S=life(t,46.4,49.4);if(S[1]>0){put(290,0,0,[1,1],0,x=>{coil(x,[[120,GND],[640,GND]],14,P.cream)},null,{boil:.4});[120,190,270,370].forEach((h,k)=>{const g=eo(lin(t,46.53+k*.07,46.75+k*.07))*S[1];if(g<=0)return;put(291+k,180+k*120,GND-6,[S[0],g],0,x=>rr(x,-44,-h,88,h,14,P.grn),x=>ctext(x,'KR',0,-h+40,28,'#dff5d0',{lw:1}))});
  const u=lin(t,46.62,47.05);if(u>0){const p=[[140,1470],[260,1370],[350,1410],[480,1250],[600,1120]];put(295,0,0,[1,mash(t,49.4)[1]?1:0],0,null,x=>{coil(x,part(p,u),24,P.red);if(u>=1){x.save();x.translate(600,1120);x.rotate(-.83);poly(x,[[0,-40],[64,0],[0,40]],P.red,12);x.restore()}},{boil:.5})}}}
 {const S=life(t,47.41,49.4),fx=t>=47.83?.06:0;if(S[1]>0){csh(820,GND,100);putFig(300,820,GND,mul(S,[1.1,1.1]),fx-.02,{body:'#1f2a3f',skin:SK[2],shades:true,chain:true,mouth:'grin',aL:-.6,aR:-2.5,lL:72,lR:72,bL:-30,bR:30,cap:P.blk,cap2:P.red})}}
 {const t0=48.29,u=lin(t,47.98,t0),X=lerp(1260,700,eo(u)),r=80;if(u>0){const wob=t>t0?.25*Math.exp(-(t-t0)*4)*Math.sin((t-t0)*18):0,rot=-(X-1260)/r+wob;csh(X,GND,80);put(305,X,GND,mash(t,49.4),0,x=>{x.save();x.translate(0,-r);x.rotate(rot);blob(x,0,0,r,r,P.silver,9,.01);x.restore()},x=>{x.save();x.translate(0,-r);x.rotate(rot);x.strokeStyle='#9da3a9';x.lineWidth=6;x.beginPath();x.arc(0,0,r*.8,0,TAU);x.stroke();for(let k=0;k<12;k++){const a=k*TAU/12;blob(x,Math.cos(a)*r*.6,Math.sin(a)*r*.6,5,5,'#b3b8bd',k)}ctext(x,'2',-36,14,40,'#8d939a',{lw:1});x.globalCompositeOperation='destination-out';x.beginPath();x.arc(0,0,r*.22,0,TAU);x.fill();x.restore()});
   // hullet går igennem: også hovedlaget
   const L=LM;L.save();L.translate(X,GND-r);L.globalCompositeOperation='destination-out';L.beginPath();L.arc(0,0,r*.22,0,TAU);L.fill();L.restore()}}});
// S20 (49,45–51,09): STOP-hånd smækker ned på "ikke", BROR bliver streget over
scn(49.3,51.6,t=>{const d=drop(t,49.75,1100,.22);if(d){const S=mul([d[1],d[2]],mash(t,50.92));put(310,540,1040+d[0],S,0,null,x=>{coil(x,[[0,150],[0,290]],120,P.red);rr(x,-70,120,140,40,16,P.wht);blob(x,0,40,128,140,'#e0a27a',3,.02);[[-96,-70,-.12,140],[-34,-110,-.04,170],[30,-112,.04,165],[92,-80,.12,135]].forEach(([fx,fy,a,l])=>{coil(x,[[fx,fy+40],[fx+Math.sin(a)*l,fy-l*.75]],52,'#e0a27a')});coil(x,[[-120,80],[-190,10]],54,'#e0a27a');x.save();x.globalAlpha=.4;coil(x,arcP(0,90,60,PI*1.1,PI*1.9,10),6,'#a86a46');x.restore()});
  if(t>=49.75&&t<50.3)for(let k=0;k<6;k++){const a=-PI/2+(k-2.5)*.5;put(311+k,540+Math.cos(a)*250,1040+Math.sin(a)*230,life(t,49.75,50.3,1.5),a+PI/2,null,x=>coil(x,[[0,0],[0,-50]],12,P.cream))}}
 if(t>=50.85){[...'BROR'].forEach((ch,k)=>{const S=life(t,50.85+k*.04,51.45);put(320+k,375+k*110,1330,S,(hr(k)-.5)*.15,null,x=>ctext(x,ch,0,0,150,P.cream,{side:'#b9a27e',th:10}))});const u=lin(t,50.98,51.08);if(u>0)put(325,0,0,mash(t,51.45),0,null,x=>coil(x,part([[310,1220],[770,1300]],u),22,P.red),{boil:.4})}});
// S21 (51,09–53,72): beskidt mund, en jordbunke med en fugl der tweeter, mursten der bygges – til sidst bliver alt mast, og klumpen ligger der igen (loop)
scn(51.0,54.3,t=>{
 {const S=life(t,51.23,53.8);if(S[1]>0){const pk=.5+.5*Math.sin(t*12);put(330,540,1010,S,-.04,x=>lipsDraw(x,pk*.4),x=>{coil(x,[[-96,8],[96,8]],8,'#8e2016');if(t>=51.53)for(let k=0;k<7;k++){const s=pop(t,51.53+k*.03,1.3);x.save();x.translate(-90+k*30,(k%2?-30:44)+(hr(k)-.5)*20);x.scale(s[0],s[1]);blob(x,0,0,10+hr(k+3)*8,9+hr(k+5)*6,'#5b3a22',k+40,.08);x.restore()}});
  if(t>=51.53)for(let k=0;k<3;k++){const S2=life(t,51.6+k*.05,53.8);put(331+k,440+k*100,900,S2,0,null,x=>{const p=[];for(let i=0;i<=10;i++)p.push([Math.sin(i*.7+STEP*.9+k)*12,-i*7]);coil(x,p,8,'#7d8f4a')})}}}
 {const d=drop(t,52.12,800);if(d){csh(230,1405,150);put(335,230,1405+d[0],mul([d[1],d[2]],mash(t,53.86)),0,x=>{blob(x,0,-70,160,80,'#6a4128',3,.07);blob(x,-60,-126,60,40,'#6a4128',4,.08);for(let k=0;k<6;k++)blob(x,-150+k*60,-10+hr(k)*-30,16,12,'#55331f',k+5,.1)})}}
 {const S=life(t,52.47,53.84);if(S[1]>0){const tw=Math.sin(t*22)>0;put(336,250,1250,S,0,x=>{blob(x,0,-60,56,50,P.blue,3,.03);blob(x,44,-104,34,32,P.blue,4);poly(x,[[-50,-60],[-110,-90],[-96,-40]],P.blue,10);coil(x,[[-10,-12],[-10,8]],6,P.org);coil(x,[[14,-12],[14,8]],6,P.org)},x=>{eye(x,52,-112,10,.5,0);poly(x,tw?[[74,-110],[112,-112],[74,-96]]:[[74,-108],[110,-102],[74,-96]],P.org,6);if(tw){x.save();x.translate(-20,-235);rr(x,-80,-40,160,70,30,P.cream);poly(x,[[-50,24],[-74,58],[-20,26]],P.cream,6);ctext(x,'tweet',0,10,38,P.blue,{w:600,lw:1});x.restore()}})}}
 [[52.97,0,0],[53.12,1,0],[53.27,0,1],[53.45,1,1]].forEach(([t0,c,r],k)=>{const d=drop(t,t0,700);if(!d)return;const X=690+c*160+r*80,Y=1405-r*70;if(r==0)csh(X,1405,90);put(340+k,X,Y+d[0],mul([d[1],d[2]],mash(t,53.9+k*.01)),0,x=>rr(x,-76,-66,152,66,10,'#c4553a'),x=>{x.save();x.globalAlpha=.6;coil(x,[[-60,-46],[60,-46]],4,'#e8a081');x.restore()})});
 // loop: klumpen fra frame 0 ligger der igen
 if(t>=53.84){const S=t>=54.0?[1,1]:pop(t,53.84,1.6);csh(540,GND,96);put(1,540,GND,S,0,x=>blob(x,0,-52,80,52,P.tan,3,.05))}});
// frame 0: kun klumpen (t < 0,07)
