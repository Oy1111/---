// rude.js – DUGGET RUDE: glasset, duggen, dråberne, rimfrosten, karmen, vindueskarmen med stearinlys og telefon.
// Alt er en ren funktion af t (renderAt kan kaldes i vilkårlig rækkefølge af flere workers).
const W=1080,H=1920,SC=+(new URLSearchParams(location.search).get('scale')||1);
const PI=Math.PI,TAU=PI*2,R=FIN.R,mk=FIN.mk;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,u)=>a+(b-a)*u;
const eo=u=>1-Math.pow(1-u,3),ei=u=>u*u*u,eio=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,bump=(t,a,b)=>Math.sin(PI*lin(t,a,b));
const RED='#e0392f';
// periodisk støj, der looper over TOTAL (hele antal omgange)
const per=(t,k,ph=0)=>Math.sin(TAU*k*t/TOTAL+ph);

// ---------- statiske teksturer (laves én gang) ----------
function smoothNoise(w,h,cell,seed){const gw=Math.ceil(w/cell)+3,gh=Math.ceil(h/cell)+3,s=mk(gw,gh),g=s.getContext('2d'),d=g.createImageData(gw,gh),r=R(seed);
 for(let i=0;i<gw*gh;i++){const v=r()*255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}g.putImageData(d,0,0);
 const c=mk(w,h),x=c.getContext('2d');x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.filter=`blur(${Math.max(1,cell*.3)}px)`;x.drawImage(s,0,0,gw,gh,-cell*1.5,-cell*1.5,gw*cell,gh*cell);return c}
// dråbe: lille linse – mørk kant nederst, lys refleks øverst til venstre (stuelyset), lidt mørkere midte (viser den mørke nat)
function drop(x,cx,cy,r,a=1,elong=1){x.save();x.translate(cx,cy);x.scale(1,elong);
 x.globalAlpha=a*.55;x.fillStyle='rgba(20,26,34,.55)';x.beginPath();x.arc(0,r*.12,r,0,TAU);x.fill();
 x.globalAlpha=a*.5;x.fillStyle='rgba(60,70,82,.6)';x.beginPath();x.arc(0,0,r*.82,0,TAU);x.fill();
 x.globalAlpha=a;const g=x.createRadialGradient(-r*.35,-r*.4,0,-r*.35,-r*.4,r*.55);g.addColorStop(0,'rgba(255,252,245,.95)');g.addColorStop(1,'rgba(255,252,245,0)');x.fillStyle=g;x.beginPath();x.arc(-r*.35,-r*.4,r*.55,0,TAU);x.fill();
 x.globalAlpha=a*.6;x.strokeStyle='rgba(255,250,240,.35)';x.lineWidth=Math.max(.5,r*.12);x.beginPath();x.arc(0,0,r*.86,PI*.15,PI*.85);x.stroke();x.restore()}
let FOGT,BEADT,RESIDT,FOGW;
function buildTextures(){const w=W*SC,h=H*SC,k=SC;
 // FOGT: selve duggen. Farve + alfa varierer (tykkere forneden og ude ved kanterne, hvor glasset er koldest)
 FOGT=mk(w,h);let x=FOGT.getContext('2d');
 const n1=smoothNoise(w,h,180*k,11),n2=smoothNoise(w,h,46*k,12);
 x.fillStyle='rgb(170,178,190)';x.fillRect(0,0,w,h);
 x.globalCompositeOperation='soft-light';x.globalAlpha=.9;x.drawImage(n1,0,0);x.globalAlpha=.5;x.drawImage(n2,0,0);
 x.globalCompositeOperation='source-over';x.globalAlpha=1;
 // alfa-kort: tæthed
 const A=mk(w,h),ax=A.getContext('2d');ax.fillStyle='rgba(0,0,0,.70)';ax.fillRect(0,0,w,h);
 let g=ax.createLinearGradient(0,h*.55,0,h);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.22)');ax.fillStyle=g;ax.fillRect(0,0,w,h);
 for(const [x0,x1] of [[0,140*k],[w,w-140*k]]){g=ax.createLinearGradient(x0,0,x1,0);g.addColorStop(0,'rgba(0,0,0,.2)');g.addColorStop(1,'rgba(0,0,0,0)');ax.fillStyle=g;ax.fillRect(0,0,w,h)}
 ax.globalCompositeOperation='destination-out';ax.globalAlpha=.16;ax.drawImage(n1,0,0);ax.globalAlpha=1;
 x.globalCompositeOperation='destination-in';x.drawImage(A,0,0);x.globalCompositeOperation='source-over';
 // mikrodråber (kondens) – tusindvis af små perler
 let r=R(5);for(let i=0;i<52000;i++){const px=r()*w,py=r()*h,rr=(.5+r()*r()*1.9)*k*(1+.5*(py/h));drop(x,px,py,rr,.55+r()*.45)}
 // lidt større dråber, flest forneden
 r=R(6);for(let i=0;i<1400;i++){const py=h*Math.pow(r(),.55),px=r()*w,rr=(2.4+r()*r()*5.5)*k;drop(x,px,py,rr,.9,1+r()*.2)}
 // perlerække ved bundlisten (vand samler sig)
 r=R(7);for(let i=0;i<260;i++){const px=r()*w,py=(1662+r()*30)*k,rr=(3+r()*7)*k;drop(x,px,py,rr,1,1.15)}
 // BEADT: tætte, større perler til kanten af fingerstrøg (vandet skubbes ud til siden)
 BEADT=mk(w,h);x=BEADT.getContext('2d');x.fillStyle='rgba(214,220,230,.42)';x.fillRect(0,0,w,h);
 r=R(8);for(let i=0;i<34000;i++){const rr=(1.2+r()*r()*3.6)*k;drop(x,r()*w,r()*h,rr,1)}
 // RESIDT: få, spredte rester af dråber inde i det rene glas
 RESIDT=mk(w,h);x=RESIDT.getContext('2d');r=R(9);for(let i=0;i<5200;i++){const rr=(.7+r()*r()*3.2)*k;drop(x,r()*w,r()*h,rr,.8)}
 FOGW=mk(w,h);}

// ---------- rimfrost: isbregner, der vokser ind fra kanterne ----------
let FERNS=null;
function buildFrost(){const segs=[];const r=R(77);
 // én isbregne: en let krum stilk med parvise sidegrene (60°), der selv har små modhager
 function fern(x,y,a,len,b0,bspd,w,depth){let px=x,py=y,b=b0;const curl=(r()-.5)*.02,step=depth?5:7,n=Math.floor(len/step);
  for(let i=0;i<n;i++){a+=curl+(r()-.5)*.07;const nx=px+Math.cos(a)*step,ny=py+Math.sin(a)*step,q=i/n;b+=step*bspd;segs.push([px,py,nx,ny,b,w*(1-q*.6),depth]);
   if(depth<2&&i%(depth?2:3)===1){const bl=len*(depth?.32:.24)*(1-q*.85)*(.55+r()*.6);if(bl>7)for(const sd of [-1,1])fern(nx,ny,a+sd*(PI/3+(r()-.5)*.25),bl,b,bspd*1.5,w*.62,depth+1)}
   px=nx;py=ny;if(px<-10||px>W+10||py<-10||py>H+10)break}}
 const seeds=[];
 // langs kanterne (koldest) – tæt, kort, retning indad
 for(let i=0;i<46;i++){const y=r()*1700;seeds.push([4,y,(r()-.5)*1.2,120+r()*300,r()*.12]);seeds.push([W-4,r()*1700,PI+(r()-.5)*1.2,120+r()*300,r()*.12])}
 for(let i=0;i<30;i++){seeds.push([r()*W,1694,-PI/2+(r()-.5)*1.2,110+r()*280,r()*.1]);seeds.push([r()*W,4,PI/2+(r()-.5)*1.2,100+r()*240,r()*.14])}
 // hjørnerne: store vifter
 for(const [cx,cy,a0] of [[0,0,PI/4],[W,0,PI*.75],[0,1696,-PI/4],[W,1696,-PI*.75]])for(let i=0;i<7;i++)seeds.push([cx,cy,a0+(r()-.5)*1.3,260+r()*320,r()*.06]);
 // inde på ruden: kommer først, når frosten tager over ("sommeren")
 for(let i=0;i<70;i++)seeds.push([60+r()*(W-120),60+r()*1580,r()*TAU,140+r()*260,.62+r()*.4]);
 for(const [x,y,a,len,b0] of seeds)fern(x,y,a,len,b0,1/950,2.4,0);
 FERNS=segs;}
// g = vækst 0..1.4 (hvor langt fronten er nået), a = alfa (smeltning)
function drawFrost(X,g,a,t){if(g<=0||a<=0)return;X.save();X.lineCap='round';
 // frostdis langs kanten (iskrystaller spreder lyset)
 const hz=Math.min(1,g)*a;X.globalAlpha=.34*hz;let gr=X.createLinearGradient(0,0,260,0);gr.addColorStop(0,'rgba(236,244,252,1)');gr.addColorStop(1,'rgba(236,244,252,0)');X.fillStyle=gr;X.fillRect(0,0,260*g,H);
 gr=X.createLinearGradient(W,0,W-260,0);gr.addColorStop(0,'rgba(236,244,252,1)');gr.addColorStop(1,'rgba(236,244,252,0)');X.fillStyle=gr;X.fillRect(W-260*g,0,260*g,H);
 gr=X.createLinearGradient(0,1700,0,1700-300);gr.addColorStop(0,'rgba(236,244,252,1)');gr.addColorStop(1,'rgba(236,244,252,0)');X.fillStyle=gr;X.fillRect(0,1700-300*g,W,300*g);
 gr=X.createLinearGradient(0,0,0,220);gr.addColorStop(0,'rgba(236,244,252,1)');gr.addColorStop(1,'rgba(236,244,252,0)');X.fillStyle=gr;X.fillRect(0,0,W,220*g);
 // to pas: blød glød + skarpe krystaller
 for(const pass of [0,1]){X.strokeStyle=pass?'rgba(246,251,255,1)':'rgba(200,225,245,1)';X.beginPath();let cnt=0;
  for(const s of FERNS){if(s[4]>g)continue;const fresh=cl((g-s[4])*14);X.globalAlpha=1;
   if(pass===0){X.lineWidth=s[5]*3.2}else X.lineWidth=s[5]*.75;
   const ex=lerp(s[0],s[2],fresh),ey=lerp(s[1],s[3],fresh);X.moveTo(s[0],s[1]);X.lineTo(ex,ey);cnt++}
  X.globalAlpha=(pass?.85:.16)*a;X.stroke()}
 X.restore()}

// ---------- karm, vindueskarm, stearinlys, telefon ----------
function candleFlicker(t){return .82+.08*per(t,97)+.06*per(t,151,1.3)+.04*per(t,233,2.1)}
function drawFrame(X,t){
 // sidekarme (malet træ, mørke i natten, lidt varmt lys fra lyset)
 for(const sd of [0,1]){X.save();if(sd){X.translate(W,0);X.scale(-1,1)}
  let g=X.createLinearGradient(0,0,46,0);g.addColorStop(0,'#15161a');g.addColorStop(.7,'#26272c');g.addColorStop(1,'#0e0f12');X.fillStyle=g;X.fillRect(0,0,46,H);
  // skygge på glasset fra karmen
  g=X.createLinearGradient(46,0,86,0);g.addColorStop(0,'rgba(0,0,0,.35)');g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(46,0,40,1700);
  X.fillStyle='rgba(255,210,150,.06)';X.fillRect(30,1150,16,560);X.restore()}
 // bundliste + vindueskarm (sålbænk) i perspektiv
 const fl=candleFlicker(t);
 X.save();let g=X.createLinearGradient(0,1696,0,1722);g.addColorStop(0,'#2a2a2e');g.addColorStop(1,'#141417');X.fillStyle=g;X.fillRect(0,1696,W,26);
 X.beginPath();X.moveTo(0,1722);X.lineTo(W,1722);X.lineTo(W,1920);X.lineTo(0,1920);X.closePath();
 g=X.createLinearGradient(0,1722,0,1920);g.addColorStop(0,'#3a3532');g.addColorStop(.5,'#2b2725');g.addColorStop(1,'#151312');X.fillStyle=g;X.fill();
 // lyset fra stearinlyset på karmen
 X.globalCompositeOperation='lighter';g=X.createRadialGradient(250,1790,10,250,1790,520);g.addColorStop(0,`rgba(255,170,80,${.42*fl})`);g.addColorStop(.4,`rgba(200,110,40,${.16*fl})`);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,1700,W,220);
 X.globalCompositeOperation='source-over';
 // kant/forkant
 X.fillStyle='rgba(255,230,200,.10)';X.fillRect(0,1722,W,3);X.fillStyle='rgba(0,0,0,.5)';X.fillRect(0,1880,W,40);X.restore();
 drawCandle(X,t,250,1806,fl)}
function drawCandle(X,t,x,y,fl){X.save();
 // glasholder
 X.translate(x,y);const sw=1+.03*per(t,61);
 X.fillStyle='rgba(0,0,0,.45)';X.beginPath();X.ellipse(8,52,92,16,0,0,TAU);X.fill();
 let g=X.createLinearGradient(-70,0,70,0);g.addColorStop(0,'rgba(120,70,40,.55)');g.addColorStop(.25,'rgba(255,190,120,.5)');g.addColorStop(.6,'rgba(190,110,50,.4)');g.addColorStop(1,'rgba(80,40,20,.6)');
 X.fillStyle=g;X.beginPath();X.moveTo(-70,-40);X.lineTo(-64,48);X.quadraticCurveTo(0,62,64,48);X.lineTo(70,-40);X.closePath();X.fill();
 // stearin indeni
 g=X.createLinearGradient(0,-30,0,40);g.addColorStop(0,'rgba(255,236,200,.95)');g.addColorStop(1,'rgba(200,150,100,.9)');X.fillStyle=g;X.beginPath();X.ellipse(0,-8,58,12,0,0,TAU);X.fill();X.fillRect(-58,-8,116,46);
 X.fillStyle='rgba(255,220,160,.9)';X.beginPath();X.ellipse(0,-8,58,12,0,0,TAU);X.fill();
 // væge
 X.strokeStyle='#2a1a10';X.lineWidth=3;X.beginPath();X.moveTo(0,-8);X.lineTo(1,-22);X.stroke();
 // flamme
 X.translate(1,-22);X.rotate(.06*per(t,113)+.03*per(t,173,.7));X.scale(sw,fl*1.08);
 X.globalCompositeOperation='lighter';g=X.createRadialGradient(0,-26,0,0,-26,150);g.addColorStop(0,'rgba(255,190,100,.55)');g.addColorStop(.3,'rgba(255,140,60,.18)');g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.beginPath();X.arc(0,-26,150,0,TAU);X.fill();
 g=X.createRadialGradient(0,-24,2,0,-20,30);g.addColorStop(0,'rgba(255,255,240,1)');g.addColorStop(.45,'rgba(255,220,130,.95)');g.addColorStop(1,'rgba(255,120,30,0)');X.fillStyle=g;
 X.beginPath();X.moveTo(0,-62);X.bezierCurveTo(14,-40,15,-12,0,0);X.bezierCurveTo(-15,-12,-14,-40,0,-62);X.fill();
 X.fillStyle='rgba(80,140,255,.35)';X.beginPath();X.ellipse(0,-4,5,7,0,0,TAU);X.fill();
 X.restore()}
// telefonen står lænet op ad ruden i højre side af karmen. on = 0..1 (skærmen tændt), msg = 0..1 (DM-banneret glider ind)
function drawPhone(X,t,on,msg){const x=800,y=1480,w=176,h=352;X.save();X.translate(x,y);X.rotate(-.035);
 X.fillStyle='rgba(0,0,0,.55)';X.beginPath();X.ellipse(w/2+6,h+8,w*.62,14,0,0,TAU);X.fill();
 // krop
 rr(X,-3,-3,w+6,h+6,30);X.fillStyle='#0b0c0e';X.fill();X.strokeStyle='rgba(180,190,200,.35)';X.lineWidth=2;X.stroke();
 rr(X,6,6,w-12,h-12,24);X.fillStyle='#050607';X.fill();
 if(on>0){X.save();rr(X,6,6,w-12,h-12,24);X.clip();X.globalAlpha=on;
  let g=X.createLinearGradient(0,0,0,h);g.addColorStop(0,'#1d2b4a');g.addColorStop(1,'#3b1f3d');X.fillStyle=g;X.fillRect(0,0,w,h);
  X.fillStyle='rgba(255,255,255,.92)';X.font='600 40px Kalam';X.textAlign='center';X.fillText('23:47',w/2,82);X.font='13px Kalam';X.fillText('søndag 21. december',w/2,104);
  // DM-banner (Instagram)
  const my=lerp(-90,128,eo(msg));if(msg>0){rr(X,14,my,w-28,78,14);X.fillStyle='rgba(245,245,248,.93)';X.fill();
   X.save();X.translate(24,my+12);igLogo(X,26);X.restore();X.fillStyle='#111';X.textAlign='left';X.font='700 13px Kalam';X.fillText('INSTAGRAM',58,my+28);
   X.font='12px Kalam';X.fillStyle='#333';X.fillText('hende ❄ har sendt dig',24,my+52);X.fillText('en besked',24,my+66)}
  X.restore();
  // skærmens lys på duggen omkring
  X.globalCompositeOperation='lighter';g=X.createRadialGradient(w/2,h/2,20,w/2,h/2,420);g.addColorStop(0,`rgba(140,120,255,${.22*on})`);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(-420,-420,w+840,h+840)}
 // glans, varm kant mod lyset, flammens refleks i skærmen
 X.globalCompositeOperation='source-over';X.strokeStyle=`rgba(255,190,130,${.3*candleFlicker(t)})`;X.lineWidth=3;X.beginPath();X.moveTo(-1,34);X.lineTo(-1,h-34);X.stroke();
 if(on<1){const fl=candleFlicker(t);let gg=X.createRadialGradient(w*.26,h*.8,0,w*.26,h*.8,46);gg.addColorStop(0,`rgba(255,200,120,${.22*fl*(1-on)})`);gg.addColorStop(1,'rgba(255,200,120,0)');X.fillStyle=gg;X.fillRect(0,h*.6,w*.6,h*.4)}
 X.fillStyle='rgba(255,255,255,.05)';X.beginPath();X.moveTo(10,10);X.lineTo(w*.6,10);X.lineTo(10,h*.5);X.closePath();X.fill();
 X.restore()}
function igLogo(X,s){const g=X.createLinearGradient(0,s,s,0);g.addColorStop(0,'#feda75');g.addColorStop(.3,'#fa7e1e');g.addColorStop(.6,'#d62976');g.addColorStop(1,'#4f5bd5');rr(X,0,0,s,s,s*.28);X.fillStyle=g;X.fill();
 X.strokeStyle='#fff';X.lineWidth=s*.08;rr(X,s*.2,s*.2,s*.6,s*.6,s*.18);X.stroke();X.beginPath();X.arc(s/2,s/2,s*.14,0,TAU);X.stroke();X.fillStyle='#fff';X.beginPath();X.arc(s*.68,s*.32,s*.04,0,TAU);X.fill()}
function rr(X,x,y,w,h,r){X.beginPath();X.moveTo(x+r,y);X.arcTo(x+w,y,x+w,y+h,r);X.arcTo(x+w,y+h,x,y+h,r);X.arcTo(x,y+h,x,y,r);X.arcTo(x,y,x+w,y,r);X.closePath()}
// sne udenfor (mellem fotoet og ruden). Hvert fnug har et helt antal omgange over TOTAL, så loopet passer.
let FLAKES=null;function buildSnow(){const r=R(31);FLAKES=[];for(let i=0;i<220;i++){const z=r();FLAKES.push({x:r()*W,ph:r(),k:2+Math.floor(r()*4),sw:1+Math.floor(r()*3),j:r()*TAU,s:(2+z*z*9),a:.35+z*.5})}}
function drawSnow(X,t,amt){if(amt<=0)return;X.save();for(const f of FLAKES){const y=((f.ph+f.k*t/TOTAL)%1)*(H+200)-100,x=f.x+28*Math.sin(TAU*f.sw*t/TOTAL+f.j)+14*per(t,f.sw*7,f.j);
 X.globalAlpha=f.a*amt;const g=X.createRadialGradient(x,y,0,x,y,f.s);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=g;X.beginPath();X.arc(x,y,f.s,0,TAU);X.fill()}X.restore()}
