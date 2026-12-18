// FOR LIVET — scener. Én bogstavelig scene pr. linje; hver scene starter med at "arve" formen fra den forrige (morph / match-cut).
// Hver scene: fn(lt, t, i). lt = lokal tid på 2'ere, t = global tid på 2'ere, i = linjenummer.
// wt(i,'ord') = ordets tid, LS(i) = sceneskift, LE(i) = næste sceneskift.
const GY=1560;
// lyskegler (5 punkter hver, så de kan morphe ind i hinanden mellem scener)
const CN={
 spot:[[430,-40],[650,-40],[1060,1960],[540,1960],[20,1960]],
 diag:[[-40,600],[1120,945],[1120,1960],[352,1960],[-40,1130]],
 low:[[-40,860],[1120,860],[1120,1960],[540,1960],[-40,1960]],
 band:[[-40,820],[1120,820],[1120,1640],[540,1640],[-40,1640]],
 wide:[[-40,640],[1120,640],[1120,1960],[540,1960],[-40,1960]],
 right:[[1120,520],[1120,1960],[540,1960],[-40,1960],[-40,980]],
 full:[[-60,-60],[1140,-60],[1140,1980],[540,1980],[-60,1980]],
 phone:[[470,1700],[610,1700],[1120,640],[540,560],[-40,640]],
 rays:[[300,-40],[780,-40],[1120,1960],[540,1960],[-40,1960]],
 diagR:[[1120,560],[-40,940],[-40,1960],[728,1960],[1120,1100]],
 none:[[540,1960],[540,1960],[540,1960],[540,1960],[540,1960]]};

// ---------------- 0: intro + "Yeah, åh life, ikk' nogen dans på roser" ----------------
function s0(lt,t,i){
 // lampe der hænger øverst
 X.strokeStyle=INK;X.lineWidth=5;X.beginPath();X.moveTo(540,-40);X.lineTo(540,40);X.stroke();
 fillP([[500,40],[580,40],[640,120],[440,120]],INK,30,false);
 const tR=wt(i,'roser'),grow=backO(lin(t,.15,.75),1.3),off=lin(t,tR,tR+.9);
 X.save();X.translate(540,1960);X.scale(1,Math.max(.02,grow));X.translate(-540,-1960);
 castShadow(()=>rose(560,1180,1.25,t,{off}),GY+120,.6,.06,.55);
 rose(560,1180,1.25,t,{off});
 // danseparret på rosen; falder af på "roser"
 const tD=wt(i,'dans'),fall=lin(t,tR+.1,tR+.6),twirl=t>tD?Math.floor((t-tD)*4)%2:0;
 if(grow>.6){const by=1180-1.25*215+fall*fall*700,ro=fall*1.4;
  X.save();X.translate(560,by);X.rotate(ro);
  fig(-40,0,.42,{hat:'cap',dir:twirl?-1:1,armF:1.4,elF:.3,armB:.4,ph:t*6,seed:60});
  fig(40,0,.4,{hat:'bun',dress:RED,dir:twirl?1:-1,armF:2.4,elF:-.4,armB:1.2,ph:t*6+1,seed:80});X.restore()}
 X.restore()}

// ---------------- 1: "Så snart, jeg har fået, hvad jeg vil ha', er det ikk' helt længer' det, jeg har brug for" ----------------
function s1(lt,t,i){const T0=LS(i),tF=wt(i,'fået'),tV=wt(i,'ha'),tI=wt(i,'ikk'),tB=wt(i,'brug');
 // de faldne kronblade flyver ind og bliver til sløjfen
 const k=eio(lin(t,T0,T0+.45));
 if(k<1){for(let j=0;j<6;j++){const r=R(j*17+3),x=lerp(300+r()*500,430,k),y=lerp(700+r()*500,1180,k);X.save();X.translate(x,y);X.rotate(t*4+j);X.fillStyle=j%2?RED:REDL;X.beginPath();X.ellipse(0,0,40*(1-k*.6),26*(1-k*.6),0,0,TAU);X.fill();X.restore()}}
 // bunken af gamle æsker bag ham (vokser)
 const nP=Math.floor(lin(t,tI,LE(i)-.2)*4.99);
 for(let j=0;j<nP;j++){const r=R(j*7+5);const x=180+r()*120,y=GY-j*105;giftBox(x,y,.5,{lid:1,empty:1,seed:j,col:j%2?'#d9d1c1':WP})}
 // æsken: falder ned på "fået", låget op på "ha'", tom, kastes på "ikk'"
 const drop=lin(t,tF-.2,tF),toss=eio(lin(t,tI+.1,tI+.55));
 if(t>=tF-.2&&toss<1){const bx=lerp(450,240,toss),by=lerp(GY-(1-drop)*900,GY-nP*105-120*Math.sin(PI*toss),toss);
  X.save();X.translate(bx,by);X.rotate(-toss*2.5);giftBox(0,0,.85,{lid:eio(lin(t,tV,tV+.3)),empty:t>tV?1:0});X.restore()}
 // "?" stiger op af den tomme æske
 if(t>tV+.15&&t<tB){const a=lin(t,tV+.15,tV+.4);X.fillStyle=CREAM;X.globalAlpha=a;X.font='150px Anton';X.textAlign='center';X.fillText('?',450,GY-260-(t-tV)*120);X.globalAlpha=1}
 // figuren (hætte) vender sig væk og går på "brug for"
 const walk=lin(t,tB,LE(i)),dir=t>tB?1:-1;
 const draw=()=>fig(720+walk*260,GY,1.05,{hat:'hood',dir,ph:walk>0?t*7:0,armF:t>tF&&t<tI?.9:undefined,elF:t>tF&&t<tI?1.1:undefined,seed:100});
 X.save();FIN.rp(X,coneNow,1.4,95);X.clip();castShadow(draw,GY);X.restore();draw()}

// ---------------- 2: "Jeg prøver bare at lave en dæmning" ----------------
function s2(lt,t,i){const T0=LS(i),tD=wt(i,'dæmning'),WX=600;
 const lvl=lerp(1700,1240,eio(lin(t,T0,tD)));
 // vandet til venstre for muren (stiger), holder ved muren
 X.save();X.beginPath();X.rect(-60,0,WX-60,H);X.clip();water(lvl,t,{rows:6});X.restore();
 // sandsække: én række pr. slag, sidste smækker på "dæmning"
 const rows=6,n=Math.floor(lin(t,T0+.05,tD)*rows*3+1e-4);
 let c=0;for(let r=0;r<rows;r++)for(let j=0;j<3;j++){if(c++>n)continue;const x=WX-120+j*120+(r%2?60:0)-60,y=GY-r*72;sack(x,y,118,76,1200+r*3+j)}
 if(t>=tD){const k=lin(t,tD,tD+.12);sack(WX,GY-rows*72-(1-k)*500,130,80,1299)}
 // sprøjt mod muren
 if(t>tD&&t<tD+.8){const a=1-lin(t,tD,tD+.8);X.fillStyle=`rgba(236,228,212,${a})`;for(let j=0;j<14;j++){const r=R(j*31+2),q=(t-tD)*1.4;X.beginPath();X.arc(WX-80-r()*60-q*200*r(),lvl-q*600*(.5+r())+q*q*900,5+r()*8,0,TAU);X.fill()}}
 // figuren bærer en sæk (højre side)
 const draw=()=>fig(860,GY,1.0,{hat:'hood',dir:-1,armF:2.6,elF:-.5,armB:2.4,elB:-.4,ph:0,lean:.04,seed:120});
 castShadow(draw,GY);draw();if(t<tD-.1)sack(860-12,GY-640,110,70,1300)}

// ---------------- 3: "Jeg prøver på at standse psykosen" ----------------
function s3(lt,t,i){const T0=LS(i),tS=wt(i,'standse'),tP=wt(i,'psykosen');
 const g=eo(lin(t,T0,T0+.6)),r=lerp(120,700,g);
 // rotationen bremser op på "standse" og står stille
 const sp=t<tS?t*5.5:tS*5.5+Math.min(t-tS,.35)*5.5*(1-Math.min(t-tS,.35)/.7);
 const shat=lin(t,tP+.1,LE(i));
 if(shat<=0){X.save();X.translate(540,1160);spiral(0,0,r,sp);X.restore()}
 else{// skår der flyver ud
  for(let j=0;j<22;j++){const rr=R(j*53+7),a=j/22*TAU+rr()*.3,d=shat*(300+rr()*600);X.save();X.translate(540+Math.cos(a)*(120+d),1160+Math.sin(a)*(120+d)+shat*shat*300);X.rotate(a+shat*4*(rr()-.5));
   X.fillStyle=j%3?CREAM:j%2?RED:'#3a3a3a';X.beginPath();X.moveTo(0,0);X.lineTo(60+rr()*80,-20);X.lineTo(40,50+rr()*40);X.fill();X.restore()}}
 // revner på "psykosen"
 if(t>=tP&&shat<=0){X.strokeStyle=RED;X.lineWidth=7;for(let j=0;j<7;j++){const rr=R(j*13+1);let x=540,y=1160;X.beginPath();X.moveTo(x,y);for(let s=0;s<5;s++){const a=j/7*TAU+(rr()-.5)*.6;x+=Math.cos(a)*r/5;y+=Math.sin(a)*r/5;X.lineTo(x,y)}X.stroke()}}
 // figur i forgrunden med hånden løftet: STOP
 const up=eo(lin(t,tS-.25,tS));
 const draw=()=>fig(540,GY+260,1.25,{hat:'hood',dir:1,armF:lerp(.2,1.9,up),elF:lerp(.2,-.2,up),armB:-.2,seed:140});
 draw()}

// ---------------- 4: "Når det føles, som alting suser" ----------------
const STREAK=[[880,420,14,0,0],[960,260,10,1,190],[1040,520,16,0,420],[1140,300,10,0,90],[1240,440,14,1,300],[1330,340,12,0,520],[1420,480,16,0,660],[1520,300,10,1,200],[1600,380,14,0,380]];
function s4(lt,t,i){const T0=LS(i),tS=wt(i,'suser'),sp=lerp(900,3400,lin(t,T0,tS+.3));
 STREAK.forEach(([y,l,th,red,ph],j)=>{const x=W+100-((t-T0)*sp+ph*3)%(W+900);X.fillStyle=red?RED:INK;rp([[x,y],[x+l*(1+lin(t,tS,tS+.3)),y],[x+l,y+th],[x,y+th]],1400+j,.4);X.fill()});
 // folk og ure suser forbi (smurt)
 for(let j=0;j<3;j++){const x=W+300-((t-T0)*sp*.8+j*520)%(W+900);X.save();X.globalAlpha=.85;X.translate(x,0);X.scale(1.6,1);fig(0,1600,.8,{hat:j%2?'cap':'none',ph:t*12+j,dir:-1,seed:160+j*10});X.restore()}
 const cx=W+200-((t-T0)*sp*.5+300)%(W+700);clockFace(cx,1000,90,t*30,t*360);
 // han står helt stille i midten, hætten blafrer
 const draw=()=>fig(560,GY,1.05,{hat:'hood',dir:1,armF:.05,armB:-.05,lean:-.03+Math.sin(t*30)*.006,seed:180});
 castShadow(draw,GY,.4,.08,.6);draw()}

// ---------------- 5: "Så' det tid til at tale til nogen, så" ----------------
function s5(lt,t,i){const T0=LS(i),tT=wt(i,'tale'),tN=wt(i,'nogen');
 // fartstreger samles til lampen
 const k=lin(t,T0,T0+.35);if(k<1){X.strokeStyle=INK;X.lineWidth=10;for(let j=0;j<8;j++){const y=900+j*80,x0=lerp(-40,500,eo(k)),x1=lerp(1120,580,eo(k));X.beginPath();X.moveTo(x0,y-(y-60)*eo(k));X.lineTo(x1,y-(y-60)*eo(k));X.stroke()}}
 X.strokeStyle=INK;X.lineWidth=5;X.beginPath();X.moveTo(540,-40);X.lineTo(540,40);X.stroke();fillP([[500,40],[580,40],[640,120],[440,120]],INK,30,false);
 chair(330,GY,1,1,0);chair(760,GY,1,-1,10);
 const sit=(x,dir,hat,sd,dy)=>fig(x,GY-96+dy,1.0,{hat,dir,sit:1,armF:.9,elF:.9,armB:.7,elB:.9,seed:sd});
 const draw=()=>{sit(360,1,'hood',200,0);if(t>=tN-.3){const d=(1-backO(lin(t,tN-.3,tN)))*-700;sit(730,-1,'cap',220,d)}};
 castShadow(draw,GY,.5,.08,.6);draw();
 if(t>=tT){const s=backO(lin(t,tT,tT+.2));X.save();X.translate(540,1010);X.scale(s,s);bubble(0,0,300,190,{dots:1,t,dir:t>tN?-1:1});X.restore()}}

// ---------------- 6: "Når din dag er grå som et askebæger" ----------------
function s6(lt,t,i){const T0=LS(i),tG=wt(i,'grå'),tA=wt(i,'askebæger');
 // grå dag: halftone-grå + småregn over lyset
 const g=lin(t,tG,tG+.3);if(g>0){X.save();FIN.rp(X,coneNow,1.4,95);X.clip();X.globalAlpha=.55*g;X.fillStyle=HT;X.fillRect(0,0,W,H);X.globalAlpha=.5*g;X.strokeStyle='#3a3a3a';X.lineWidth=3;
  for(let j=0;j<40;j++){const r=R(j*19+STEP%4),x=r()*W,y=r()*H;X.beginPath();X.moveTo(x,y);X.lineTo(x-14,y+60);X.stroke()}X.restore()}
 // taleboblen fra før bliver til en lille grå sky over en figur med hængende hoved
 const kb=eio(lin(t,T0,T0+.45)),cx=lerp(540,880,kb),cy=lerp(1010,930,kb);
 const draw=()=>fig(880,GY,.9,{hat:'hood',dir:-1,lean:.08,seed:610});castShadow(draw,GY,.5,.08,.6);draw();
 X.save();X.globalAlpha=kb;X.strokeStyle='#4a4844';X.lineWidth=4;for(let j=0;j<9;j++){const r=R(j*7+3),x=cx-110+r()*220,y=cy+40+((t*700+r()*400)%330);X.beginPath();X.moveTo(x,y);X.lineTo(x-8,y+42);X.stroke()}X.restore();
 const C=[[-95,18,62],[-35,-22,78],[40,-12,70],[100,20,56],[0,30,64]];
 X.save();cut(1,{b:6,x:6,y:8});X.fillStyle=mix(WP,'#5b5852',kb);C.forEach(([x,y,r])=>{X.beginPath();X.arc(cx+x*lerp(.8,1,kb),cy+y*lerp(.7,1,kb)+Math.sin(t*2+x)*4,r*lerp(.75,1,kb),0,TAU);X.fill()});cut(0);
 X.globalAlpha=.6*kb;X.fillStyle=HTDK;C.forEach(([x,y,r])=>{X.beginPath();X.arc(cx+x,cy+y+12,r*.8,0,TAU);X.fill()});X.restore();
 // askebægeret lander på "askebæger"
 if(t>=tA-.22){const k=lin(t,tA-.22,tA),y=1560-(1-k*k)*1100;X.save();X.translate(540,y);X.scale(2.4,2.4);X.translate(-540,-1560);ashtray(540,1560);X.restore();
  if(t>tA){const tip=[540-60*2.4-4,1560-26*2.4];const len=lerp(80,620,lin(t,tA,LE(i)));smokeFill(FIN.plume(tip[0]+10,tip[1]-6,len,90,t,5,18),t,.95);smokeBits(tip[0],tip[1],len,t,.8)}}}

// ---------------- 7: "Tanker fylder og der snart ikk' er plads til flere" ----------------
const NH=160,HEADR=FIN.resample(HEADP,NH);
function s7(lt,t,i){const T0=LS(i),tT=wt(i,'tanker'),tF=wt(i,'flere'),tP=wt(i,'plads');
 const tip=[540-60*2.4-4,1560-26*2.4];
 const pl=FIN.resample(FIN.plume(tip[0]+10,tip[1]-6,620,90,t,5,18),NH);const off=FIN.alignOff(HEADR,pl);
 const km=eio(lin(t,T0,T0+.5));const S=FIN.morph(FIN.rot(pl,off),HEADR,km).map(([x,y],j)=>[x+Math.sin(j*.37+t*8)*14*Math.sin(PI*km),y+Math.cos(j*.29+t*7)*10*Math.sin(PI*km)]);
 if(km<1){smokeFill(S,t,1-km*.3);X.save();X.globalAlpha=km;X.fillStyle=INK;FIN.rp(X,S,2,700+STEP%3);X.fill();X.restore()}
 else{X.fillStyle=INK;cut(1,{b:8,x:10,y:6});FIN.rp(X,HEADP,1.6,700+STEP%3);X.fill();cut(0);
  // øje + mund-streg i creme (profil mod højre)
  X.fillStyle=CREAM;X.beginPath();X.ellipse(830,1320,16,9,0,0,TAU);X.fill();
  // tanker: bobler der fylder hovedet, én pr. halve slag
  X.save();FIN.rp(X,HEADP,1.6,700);X.clip();
  const n=Math.floor(lin(t,tT,tF)*26);const icons=['?','!','€','♥','…','×','?','!','03:12','?'];
  for(let j=0;j<Math.min(n,26);j++){const r=R(j*71+9),bx=420+r()*400,by=1100+r()*520,br=70+r()*60,sq=1+lin(t,tP,tF)*.25;const k=backO(lin(t,tT+j*.12,tT+j*.12+.18));
   X.save();X.translate(bx,by);X.scale(k*sq,k/sq);X.fillStyle=j%5==3?RED:WP;cut(1,{b:5,x:4,y:4});X.beginPath();X.arc(0,0,br,0,TAU);X.fill();cut(0);
   X.fillStyle=j%5==3?WP:INK;X.font=`${br*.9}px Anton`;X.textAlign='center';X.textBaseline='middle';X.fillText(icons[j%icons.length],0,4);X.restore()}
  X.restore();
  // én boble presses ud af toppen på "flere"
  if(t>=tF){const k=lin(t,tF,tF+.5);X.save();X.translate(560+k*60,1000-k*420);const s=backO(cl(k*2),2);X.scale(s,s);X.fillStyle=WP;cut(1);X.beginPath();X.arc(0,0,90,0,TAU);X.fill();cut(0);X.fillStyle=RED;X.font='90px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText('!',0,4);X.restore()}}}

// ---------------- 8: "Hastesager, stress og jag, når alt er svært og alt det der" (lys scene) ----------------
function s8(lt,t,i){const T0=LS(i),T1=LE(i),tH=wt(i,'hastesager'),tS=wt(i,'stress'),tJ=wt(i,'jag'),tA=wt(i,'svært');
 // papirer i luften der hvirvler hen over billedet
 for(let j=0;j<11;j++){const r=R(j*53+7),sp=.32+r()*.25,ph=((t-T0)*sp+r())%1,x=-220+ph*1520,y=720+r()*820+Math.sin(ph*6+j)*90;
  paperSheet(x,y,(ph*7+j)*(r()<.5?-1:1),.42+r()*.25,{sd:40+j})}
 // bunke der vokser i bunden
 const n=Math.floor(lin(t,T0,T1)*14);
 for(let j=0;j<n;j++){const r=R(j*37+11),t0=T0+j*(T1-T0)/14,k=lin(t,t0,t0+.3);paperSheet(120+r()*840,lerp(-260,1720-Math.floor(j/5)*50-r()*40,eo(k)),(r()-.5)*.9+(1-k)*2,.7,{sd:j})}
 // store ark der smækker ned midt i billedet og bliver stemplet
 [[tH,'HASTER',-.12,430],[tS,'STRESS',.1,650],[tA,'SVÆRT',-.05,540]].forEach(([tt,wd,ro,x],j)=>{if(t<tt-.18)return;const k=lin(t,tt-.18,tt),sc=lerp(2.2,1.25,eo(k));
  X.save();X.globalAlpha=Math.min(1,k*3);paperSheet(x,1150+j*40,ro,sc,{sd:90+j,stamp:t>=tt?1:0,word:wd});X.restore()});
 // ur med figur der løber på kanten (jag)
 if(t>=tJ-.3){const k=backO(lin(t,tJ-.3,tJ)),cy=1250;X.save();X.translate(540,cy);X.scale(k,k);X.translate(-540,-cy);
  clockFace(540,cy,230,t*8,t*60);fig(540,cy-230,.6,{hat:'hood',dir:1,ph:t*16,lean:.18,armF:Math.sin(t*16)*.9,armB:-Math.sin(t*16)*.9,seed:240});X.restore()}}

// ---------------- 9: "Er du vågen om natten, så skriv til mig, jeg' altid op'" ----------------
function s9(lt,t,i){const T0=LS(i),tV=wt(i,'vågen'),tN=wt(i,'natten'),tS=wt(i,'skriv'),tA=wt(i,'altid'),tO=wt(i,'op');
 // vindue med måne
 X.save();X.translate(850,800);fillP([[-150,-200],[150,-200],[150,200],[-150,200]],'#232323',260,false);X.save();X.beginPath();X.rect(-140,-190,280,380);X.clip();moon(40,-60,60+lin(t,tN,tN+.3)*10);X.restore();
 X.fillStyle=INK;X.fillRect(-6,-200,12,400);X.fillRect(-150,-6,300,12);X.restore();
 // telefonens skær i mørket
 const z=eio(lin(t,T0,T0+.5));
 {const g=X.createRadialGradient(500,1240,40,500,1240,760);g.addColorStop(0,'rgba(236,228,212,.42)');g.addColorStop(.5,'rgba(236,228,212,.12)');g.addColorStop(1,'rgba(236,228,212,0)');X.fillStyle=g;X.fillRect(0,400,W,H)}const s=lerp(.6,1.05,z),cy=lerp(1500,1240,z);
 phone(500,cy,s,{clock:'03:12',msgs:[['ER DU VÅGEN?',-1,lin(t,tV,tV+.15)],['SKRIV TIL MIG',1,lin(t,tS,tS+.15)],['JEG\u2019 ALTID OP\u2019 \u2665',1,lin(t,tA,tA+.15)]],typing:t>tV+.3&&t<tS?t:0});
 // hånd: tommel på venstre kant, fingre på højre kant, håndflade bag bunden
 X.save();X.translate(500,cy);X.scale(s,s);fillP([[-150,300],[190,240],[240,560],[-120,620]],'#1c1c1c',270,false);
 fillP([[-236,120],[-196,96],[-150,230],[-120,330],[-210,350]],'#262626',271);
 [0,1,2,3].forEach(j=>fillP([[196,-40+j*92],[232,-30+j*92],[236,30+j*92],[198,40+j*92]],'#262626',272+j,true,.4));X.restore();
 if(t>=tO){const k=backO(lin(t,tO,tO+.2));X.save();X.translate(820,1120);X.scale(k,k);X.fillStyle=RED;heartPath(0,0,160);X.fill();X.restore()}}

// ---------------- 10: "Selvom jeg' på dybt vand, gi'r jeg klar besked som flaskepost" ----------------
function s10(lt,t,i){const T0=LS(i),tD=wt(i,'dybt'),tK=wt(i,'klar'),tF=wt(i,'flaskepost');
 // tilt ned under overfladen og op igen på "flaskepost"
 const down=eio(lin(t,T0,tD)),up=eio(lin(t,tK,tF));const surf=lerp(1150,420,down)+lerp(0,700,up);
 // himmel over overfladen (mørk), vand under
 const g=X.createLinearGradient(0,surf,0,H);g.addColorStop(0,'rgba(36,34,32,.0)');g.addColorStop(1,'rgba(8,8,8,.85)');
 water(surf,t,{rows:0,amp:10,col:'rgba(18,18,18,.55)'});X.fillStyle=g;X.fillRect(0,surf,W,H);
 // gudestråler (halftone) under vandet
 X.save();X.beginPath();X.rect(0,surf,W,H);X.clip();X.globalAlpha=.35;X.fillStyle=HT;for(let j=0;j<4;j++){const x=200+j*220+Math.sin(t*.8+j)*30;X.beginPath();X.moveTo(x,surf);X.lineTo(x+60,surf);X.lineTo(x+260,H);X.lineTo(x+120,H);X.fill()}X.restore();
 // måne-spejling på overfladen (fra telefonens lys)
 X.fillStyle=CREAM;X.globalAlpha=.8;for(let j=0;j<5;j++){X.fillRect(700-j*14+Math.sin(t*3+j)*10,surf-30+j*14,60+j*20,5)}X.globalAlpha=1;
 {const g=X.createLinearGradient(0,0,0,780);g.addColorStop(0,'rgba(12,12,12,.9)');g.addColorStop(.75,'rgba(12,12,12,.6)');g.addColorStop(1,'rgba(12,12,12,0)');X.fillStyle=g;X.fillRect(-60,-60,W+120,840)}
 // figuren (kasket) svæver under vandet med bobler
 const fy=surf+760+Math.sin(t*2)*18+lin(t,tD,tK)*120;
 X.save();X.translate(420,fy);X.rotate(-.15+Math.sin(t*1.6)*.05);fig(0,0,.9,{hat:'cap',dir:1,armF:1.75,elF:-.5,armB:-1.6,elB:.6,legF:.25,legB:-.2,knF:.3,knB:.5,seed:300});X.restore();
 X.strokeStyle='rgba(236,228,212,.7)';X.lineWidth=3;for(let j=0;j<8;j++){const r=R(j*11+4),age=((t*.6)+r())%1;X.beginPath();X.arc(440+r()*60+Math.sin(age*8)*10,fy-560-age*600,6+r()*10,0,TAU);X.stroke()}
 // flasken stiger op fra hånden og springer op gennem overfladen
 if(t>=tK){const k=eio(lin(t,tK,tF)),bx=lerp(520,600,k),by=lerp(fy-600,surf-60,k)-(t>tF?Math.sin(PI*lin(t,tF,tF+.4))*200:0);bottle(bx,by,.9,Math.sin(t*3)*.25+.3,{});
  if(t>tF&&t<tF+.7){const a=1-lin(t,tF,tF+.7);X.strokeStyle=`rgba(236,228,212,${a})`;X.lineWidth=5;for(let r=1;r<4;r++){X.beginPath();X.ellipse(600,surf,(t-tF)*400*r*.5+30,(t-tF)*60*r*.5+8,0,0,TAU);X.stroke()}}}}

// ---------------- 11: "Seksten år går så hurtigt, man ved ikk', hva' vej det går" ----------------
function s11(lt,t,i){const T0=LS(i),tA=wt(i,'år'),tV=wt(i,'vej');
 const tc=lin(t,T0,tA+.05),n=Math.max(1,Math.min(16,Math.floor(1+tc*15)));const flip=((t-T0)*15)%1;
 const out=eio(lin(t,tV-.45,tV-.1));
 if(out<1){X.save();X.translate(0,out*-900);flipNum(540,1240,1.1,String(n).padStart(2,'0'),n<16?flip:1);
  X.fillStyle=CREAM;X.font='italic 90px Play';X.textAlign='center';X.fillText('år',540,1520);X.restore()}
 if(t>=tV-.3){const k=backO(lin(t,tV-.3,tV));X.save();X.translate(540,GY);X.scale(1,k);X.translate(-540,-GY);signpost(540,GY,1.1,t,(t-tV)*7*(1-lin(t,LE(i)-.4,LE(i))));X.restore();
  const draw=()=>fig(300,GY,.9,{hat:'hood',dir:Math.floor(t*3)%2?1:-1,seed:320});castShadow(draw,GY);draw()}}

// ---------------- 12: "Det' så længe siden, men det føles som om, du rejst' i går" ----------------
function s12(lt,t,i){const T0=LS(i),tR=wt(i,'rejst'),tG=wt(i,'går');
 // perron
 X.fillStyle=INK;rp([[-60,GY+10],[W+60,GY+10],[W+60,GY+60],[-60,GY+60]],330,.5);X.fill();X.fillStyle=CREAM;for(let x=-20;x<W;x+=60)X.fillRect(x,GY+14,30,8);
 // toget kører ind og ud igen på "rejst'"
 const tin=eo(lin(t,T0,T0+.6)),tout=Math.pow(lin(t,tR,tR+1.1),2);const tx=lerp(-900,620,tin)+tout*2600;
 // vinkende figur (jeg) til venstre, "du" går ind i toget
 const draw=()=>{fig(190,GY,1.0,{hat:'cap',dir:1,armF:t>tR?2.6+Math.sin(t*14)*.3:.1,elF:t>tR?-.3:.1,seed:340});
  if(t<tR-.2)fig(560+lin(t,T0+.6,tR-.2)*120,GY,1.0,{hat:'hood',dir:1,ph:t*6,seed:360,armF:.1})};
 castShadow(draw,GY);draw();
 X.save();X.translate(tx,GY);train(0,0,1);X.restore();
 // kalenderblad "I GÅR" rives af
 if(t>=tG-.25){const k=lin(t,tG-.25,tG),f=lin(t,tG+.15,LE(i)+.3);X.save();X.translate(820,800+f*f*700);X.rotate(f*2.2);X.scale(backO(k),backO(k));
  fillP([[-150,-170],[150,-170],[150,170],[-150,170]],WP,380);X.fillStyle=RED;X.fillRect(-150,-170,300,70);X.fillStyle=WP;X.font='44px Anton';X.textAlign='center';X.fillText('KALENDER',0,-120);
  X.fillStyle=INK;X.font='130px Anton';X.fillText('I GÅR',0,90);X.restore()}}

// ---------------- 13: "Du kan ikke finde dig selv, bare rolig, la' mig tegne kort" ----------------
function s13(lt,t,i){const T0=LS(i),tF=wt(i,'finde'),tB=wt(i,'bare'),tT=wt(i,'tegne'),tK=wt(i,'kort');
 const mk=eio(lin(t,tB-.1,tB+.35));
 // tåge + lille fortabt figur
 if(mk<1){X.save();X.globalAlpha=1-mk;const draw=()=>fig(540,GY,.8,{hat:'hood',dir:Math.floor((t-T0)*2.5)%2?1:-1,seed:400});castShadow(draw,GY);draw();
  X.fillStyle=RED;X.font='170px Anton';X.textAlign='center';X.fillText('?',560,GY-560-Math.sin(t*4)*10);
  HTS.setTransform(new DOMMatrix().translate(t*40%192,0));X.fillStyle=HTS;for(let j=0;j<4;j++){X.globalAlpha=(1-mk)*.75;X.beginPath();X.ellipse(((t*60+j*330)%1500)-200,1200+j*110,380,70,0,0,TAU);X.fill()}X.restore()}
 // kortet folder ud og ruten tegnes på "tegne kort"
 if(mk>0){X.save();X.translate(540,1240);X.scale(Math.max(.02,mk),1);X.translate(-540,-1240);const k=eio(lin(t,tT,tK+.4));const end=mapPaper(540,1240,880,820,k);X.restore();
  if(t>=tT-.2&&t<LE(i)){const ex=540+end[0],ey=1240+end[1];penHand(ex+4,ey+4,1)}}}

// ---------------- 14: "Hjælper dig, når du' alene i vildmarken som Spejdersport, yeah" ----------------
function s14(lt,t,i){const T0=LS(i),tA=wt(i,'alene'),tV=wt(i,'vildmarken'),tS=wt(i,'spejdersport');
 // kortet lægger sig ned og skoven folder op af det
 const flat=eio(lin(t,T0,T0+.4));if(flat<1){X.save();X.translate(540,1240+flat*300);X.scale(1,Math.max(.03,1-flat*.97));X.translate(-540,-1240);mapPaper(540,1240,880,820,1);X.restore()}
 X.fillStyle=INK;rp([[-60,GY-20],[W+60,GY-20],[W+60,H+60],[-60,H+60]],420,1);X.fill();
 // stjerner
 X.fillStyle=CREAM;for(let j=0;j<26;j++){const r=R(j*29+1),tw=.5+.5*Math.sin(t*5+j);X.globalAlpha=lin(t,T0,T0+.6)*(.4+.6*tw);X.beginPath();X.arc(r()*W,680+r()*420,2+r()*3,0,TAU);X.fill()}X.globalAlpha=1;
 const PIN=[[90,520],[230,400],[360,600],[780,560],[900,430],[1010,620],[160,300],[960,300]];
 PIN.forEach(([x,h],j)=>pine(x,GY-20,h,backO(lin(t,T0+.25+j*.07,T0+.55+j*.07),1.4),430+j*6,(x<120||x>990)?INK:HTD));
 tent(720,GY-20,1,backO(lin(t,tA-.2,tA+.1),1.4),lin(t,tV,tV+.3));
 if(t>=tV)campfire(470,GY+20,1,t);
 // to figurer ved bålet
 if(t>=tA){const k=backO(lin(t,tA,tA+.2));fig(320,GY-20+(1-k)*600,.82,{sit:1,hat:'hood',dir:1,armF:1.1,elF:.9,seed:460});fig(620,GY-20+(1-k)*600,.82,{sit:1,hat:'cap',dir:-1,armF:1.1,elF:.9,seed:480})}
 if(t>=tS-.2){const k=backO(lin(t,tS-.2,tS));backpack(880,GY+40-(1-k)*700,1)}}

// ---------------- 15: "Så når livet slår som Tyson, hårdt" ----------------
function s15(lt,t,i){const T0=LS(i),tL=wt(i,'slår'),tT=wt(i,'tyson'),tH=wt(i,'hårdt');
 // boksering-reb
 // ring: hjørnestolper og tre reb (sort, rød, sort) bag figuren
 fillP([[40,1060],[78,1060],[78,GY+40],[40,GY+40]],INK,520,true,.4);fillP([[1002,1040],[1040,1040],[1040,GY+40],[1002,GY+40]],INK,521,true,.4);
 [[1130,INK],[1260,RED],[1390,INK]].forEach(([y,c],j)=>{X.strokeStyle=c;X.lineWidth=14;X.beginPath();X.moveTo(-60,y+8);X.quadraticCurveTo(540,y+30+Math.sin(t*3+j)*6,W+60,y-10);X.stroke()});
 X.fillStyle=RED;X.fillRect(-60,1600,W+120,30);
 const kb=t>tH?eo(lin(t,tH,tH+.3)):0;const draw=()=>fig(640+kb*160,GY+40,1.0,{hat:'hood',dir:-1,lean:(t>tL?-.25*Math.exp(-(t-tL)*3):0)-kb*.3*Math.exp(-(t-tH)*1.5),armF:2.2,elF:1.6,armB:2.0,elB:1.7,seed:500});draw();
 const punch=(t0,y,big)=>{const k=lin(t,t0-.12,t0),back=lin(t,t0+.15,t0+.5);if(k<=0||back>=1)return;const x=lerp(-560,big?470:380,eo(k))-back*560;
  if(k<1||back<.2){X.fillStyle=INK;for(let j=0;j<5;j++){const yy=y-110+j*55;X.fillRect(x-900+j*40,yy,560-j*30,j%2?6:10)}}glove(x,y,big?1.2:.95,-.06)};
 punch(tL,1080,0);punch(tT,1180,0);punch(tH,1120,1);
 if(t>=tH&&t<tH+.12){X.fillStyle='rgba(236,228,212,.5)';X.fillRect(0,0,W,H)}}

// ---------------- 16: "Hjertet er fuld af regn og storm, du tror, du aldrig skejsen når" + outro ----------------
function heart3d(cx,cy,s,fill,t){X.save();X.translate(cx,cy);
 for(let d=8;d>0;d--){X.fillStyle=mix(RED2,'#3a0f0b',d/8);heartPath(d*2.4,d*3,s);X.fill()}
 X.fillStyle=RED;cut(1,{b:10,x:10,y:12});heartPath(0,0,s);X.fill();cut(0);
 // regnvand inde i hjertet
 if(fill>0){X.save();heartPath(0,0,s);X.clip();const lvl=s*.42-fill*s*.85;X.fillStyle='rgba(20,20,20,.55)';X.beginPath();X.moveTo(-s,s);for(let x=-s;x<=s;x+=20)X.lineTo(x,lvl+Math.sin(x*.03+t*4)*10);X.lineTo(s,s);X.fill();
  X.strokeStyle='rgba(236,228,212,.6)';X.lineWidth=4;for(let x=-s*.4;x<s*.4;x+=90){X.beginPath();X.moveTo(x,lvl+30);X.quadraticCurveTo(x+20,lvl+22,x+40,lvl+30);X.stroke()}X.restore()}
 X.fillStyle='rgba(255,255,255,.28)';X.beginPath();X.ellipse(-s*.25,-s*.25,s*.12,s*.06,-.6,0,TAU);X.fill();X.restore()}
function s16(lt,t,i){const T0=LS(i),tR=wt(i,'regn'),tS=wt(i,'storm'),k=backO(lin(t,T0,T0+.3));
 const cyH=1250,sH=560*k;
 // sky + regn
 const rain=lin(t,tR-.2,tR)*(1-lin(t,OUTRO,OUTRO+.6));
 if(rain>0){smokeFill(FIN.plume(540,860,20,520,t,9,14).map(([x,y])=>[x,y]),t,0);X.fillStyle=HTDK;X.globalAlpha=rain;[[300,820,170],[480,780,200],[680,800,190],[830,840,140]].forEach(([x,y,r])=>{X.beginPath();X.arc(x+Math.sin(t+x)*8,y,r*.7,0,TAU);X.fill()});
  X.strokeStyle=CREAM;X.lineWidth=4;for(let j=0;j<46;j++){const r=R(j*13+5),x=r()*W,sp=900,y=((t*sp+r()*2000)%1100)+840;X.beginPath();X.moveTo(x,y);X.lineTo(x-16,y+60);X.stroke()}X.globalAlpha=1}
 // lyn på "storm"
 if(t>=tS&&t<tS+.35){const f=Math.floor((t-tS)*15);if(f%2==0){X.fillStyle='rgba(236,228,212,.35)';X.fillRect(0,0,W,H)}X.strokeStyle=CREAM;X.lineWidth=12;X.beginPath();let x=600,y=820;X.moveTo(x,y);[[-60,120],[50,60],[-80,150],[40,70]].forEach(([dx,dy])=>{x+=dx;y+=dy;X.lineTo(x,y)});X.stroke()}
 const o=eio(lin(t,OUTRO,OUTRO+.45)),beat=FIN.bounce(t,BEAT,.04);
 // loop: hjertet falder ned i jorden (rosen vokser op af den i starten), lampen glider ned igen
 const lf=lin(t,TOTAL-.7,TOTAL-.12);
 X.save();X.translate(540,lerp(cyH,930,o)+lf*lf*1550);X.rotate(lf*.5);X.scale(beat.sx,beat.sy);heart3d(0,0,sH*lerp(1,.62,o)*lerp(1,.6,lf),lin(t,tR,OUTRO-.3)*.8,t);X.restore();
 const lp=backO(lin(t,TOTAL-.6,TOTAL-.2));if(lp>0){X.save();X.translate(0,(1-lp)*-200);X.strokeStyle=INK;X.lineWidth=5;X.beginPath();X.moveTo(540,-40);X.lineTo(540,40);X.stroke();fillP([[500,40],[580,40],[640,120],[440,120]],INK,30,false);X.restore()}}

// ---------------- drop-shake: [tid, styrke] (stort 12-15, mellem 6-8, lille 3-4) ----------------
function SHAKES(){const w=(i,s,d=0)=>wt(i,s)+d;return [
 [.14,3],[w(0,'roser',.55),6],
 [w(1,'fået'),12],[w(1,'ikk',.55),5],
 [w(2,'dæmning',.12),13],
 [w(3,'standse'),8],[w(3,'psykosen'),10],
 [w(4,'suser'),6],
 [w(5,'nogen'),9],
 [w(6,'askebæger'),14],
 [w(7,'flere'),6],
 [w(8,'hastesager',.08),8],[w(8,'stress',.08),8],[w(8,'jag'),6],[w(8,'svært',.08),6],
 [w(9,'skriv'),3],[w(9,'op'),6],
 [w(10,'flaskepost'),10],
 [w(11,'år'),10],[w(11,'vej'),6],
 [w(12,'rejst'),5],[w(12,'går'),7],
 [w(13,'tegne'),3],[w(13,'kort'),6],
 [w(14,'alene',.2),6],[w(14,'spejdersport'),8],
 [w(15,'slår'),9],[w(15,'tyson'),10],[w(15,'hårdt'),15],
 [LS(16)+.3,10],[w(16,'storm'),12],
 [OUTRO+.35,5]]}
