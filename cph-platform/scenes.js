// RØNTGEN – én levende røntgen-scene pr. linje. x(lt,t): røntgen (via xo/softT), a(g,lt,t): rød tusch og farver, c(lt,t): kamera.
// Scene 0 bruger kun lokal tid (lt), så loop-halen kan tegne dens start-tilstand (lt<0).
let SCN=[];
function kf(t,K,ease=eio){if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<=K[i][0]){const u=(t-K[i-1][0])/(K[i][0]-K[i-1][0]||1);return lerp(K[i-1][1],K[i][1],ease(u))}return K[K.length-1][1]}
function withM(fn,{tx=0,ty=0,r=0,sx=1,sy=1,ox=0,oy=0}={}){const m0=XRo.m;XRo.m=m0.translate(tx+ox,ty+oy).rotate(r*180/PI).scale(sx,sy).translate(-ox,-oy);try{fn()}finally{XRo.m=m0}}
// fald med lille hop: fra y0 til y1 på dur sekunder efter t0
function drop(t,t0,y0,y1,dur=.28){const u=(t-t0)/dur;if(u<=0)return y0;if(u<1)return lerp(y0,y1,u*u);const v=u-1;return y1-Math.max(0,Math.sin(v*PI*2.2)*Math.exp(-v*5))*(y1-y0)*.06}
const talk=(t,a,b,sp=16)=>t>a&&t<b?.5+.5*Math.sin((t-a)*sp):0;
function headSoft(cx,cy,rx,ry,a=.5){softT(ellP(cx,cy,rx,ry),a,26)}
function buildScenes(){
 const S=(i,o)=>({t0:i?LS(i)-.06:0,...o});
 const L=LINES.map((_,i)=>LS(i));
 SCN=[
 // 0 "Har set flere fisser end gynækologer har" – kraniet ser til siderne, tælleren i hånden kører op
 S(0,{x(lt){const ts=wt(0,'set'),tf=wt(0,'flere'),tg=wt(0,'gynækologer');const ex=lt<=0?0:kf(lt,[[ts,0],[ts+.12,-1],[ts+.55,-1],[ts+.7,1],[ts+1.25,1],[ts+1.45,0]]);
   headSoft(540,960,250,330,.42);softT(rrP(470,1200,140,260,40),.35,20);
   xo(x=>skullF(x,540,1000,200,{eyes:1,ex,ey:lt>0?kf(lt,[[ts,0],[ts+.12,.3],[ts+1.3,.3],[ts+1.45,0]]):0}));
   const v=lt<=tf?0:9999*eo(lin(lt,tf,tg+.25)),pr=lt>tf&&lt<tg+.3?(Math.sin(lt*44)>0?1:0):0;
   armH(1040,1930,890,1680,175,{curl:.9,spread:.06});xo(x=>tally(x,745,1440,135,v,pr))},
  a(g,lt){const tg=wt(0,'gynækologer');if(lt<tg)return;const p=lin(lt,tg,tg+.3);mkStroke(g,mkEll(745,1440,140,118,11,1.15,-.1),p,8);
   mkArrow(g,330,1335,590,1420,lin(lt,tg+.2,tg+.45),5);mkText(g,'REKORD',300,1280,62,lin(lt,tg+.3,tg+.7),-.08)}}),
 // 1 "Har set mere spildt blod end din kirurg han har" – blodpose revner, blodet drypper ned på kirurgbakken
 S(1,{tr:'scan',x(lt,t){const ts=wt(1,'spildt'),tk=wt(1,'kirurg');
   xo(x=>{metalS(x,[[300,560],[300,1080]],10);metalS(x,[[300,600],[380,600],[380,640]],7);x.save();x.translate(380,650);x.rotate(kf(t,[[ts,0],[ts+.25,.32]],el));ivBag(x,0,170,210,300,lerp(.8,.35,lin(t,ts,ts+1.2)));x.restore()});
   xo(x=>{tray(x,560,1440,820,300);scalpel(x,230,1380,300,.08);forceps(x,560,1330,290,-.12,.04);scissors(x,760,1500,260,2.9,.15);
    const yk=drop(t,tk-.25,500,1520,.25);if(t>tk-.25)scalpel(x,430,yk,320,-.28)})},
  a(g,lt,t){const ts=wt(1,'spildt'),tb=wt(1,'blod'),tk=wt(1,'kirurg');if(t<ts)return;
   for(let k=0;k<14;k++){const t0=ts+.05+k*.09,u=t-t0;if(u<0)continue;const y=1000+u*u*2600;if(y<1420)bloodDrop(g,382+Math.sin(k*2.3)*14,y,13)}
   bloodPool(g,430,1450,190,62,lin(t,tb-.05,tb+.6));for(let k=0;k<8;k++){const u=t-tb;if(u<0||u>.6)continue;bloodDrop(g,430+Math.cos(k*.8)*u*380,1440-u*260+u*u*900,7,1-u/.6)}
   if(t>tk){mkText(g,'KIRURG',800,880,64,lin(t,tk,tk+.3),.06);mkStroke(g,mkLine(660,900,945,860,3),lin(t,tk+.3,tk+.5),9)}}}),
 // 2 "Har flere skøre historier end din psykolog han har" – på briksen: skelettet snakker, psykologen noterer
 S(2,{tr:'slide',x(lt,t){xo(x=>couch(x,540,1480,860));
   withM(()=>skelP({x:690,y:1380,s:92,tor:0,hip:.35,knee:-.2,hip2:.2,knee2:-.1,sh:.3,el:-1.2,sh2:-.4,el2:-.3,jaw:talk(t,L[2],L[3],22)*.8,curl:.3}),{r:-PI/2,ox:690,oy:1380});
   xo(x=>{x.save();x.translate(850,860);x.rotate(.12);clipboard(x,0,0,240,320);x.restore();const pw=kf(t,[[L[2],0],[L[3],1]],x=>x);metalS(x,[[790+Math.sin(t*20)*30,860+pw*60],[880+Math.sin(t*20)*30,760+pw*60]],7)})},
  a(g,lt,t){const tsk=wt(2,'skøre'),th=wt(2,'historier'),tp=wt(2,'psykolog');
   if(t>tsk){mkStroke(g,mkBubble(310,1030,120,5),lin(t,tsk,tsk+.25),7);mkStroke(g,mkScribble(310,1015,150,40,8,4),lin(t,tsk+.15,tsk+.45),5);mkText(g,'SKØR!',300,830,64,lin(t,tsk,tsk+.35),-.1)}
   if(t>th){mkStroke(g,mkBubble(520,880,90,9),lin(t,th,th+.25),6);mkText(g,'?!#',520,870,52,lin(t,th+.1,th+.4),.05)}
   if(t>tp){mkStroke(g,mkScribble(850,850,150,26,4,5),lin(t,tp-.1,tp+.4),5);mkStroke(g,mkEll(850,860,150,190,7,1.15,.12),lin(t,tp+.1,tp+.4),8)}}}),
 // 3 "Så ikk' bebrejd' mig hvis Mowgli han sover over sig" – han sover, vækkeuret ringer, patientkortet
 S(3,{tr:'scanU',x(lt,t){const tb=wt(3,'bebrejd'),ts=wt(3,'sover');xo(x=>bed(x,450,1450,720));softT(ellP(170,1360,110,46),.7,14,'rgb(60,78,90)');
   withM(()=>skelP({x:470,y:1350,s:80,tor:0,hip:1.1,knee:-1.5,hip2:.9,knee2:-1.3,sh:.9,el:-1.3,sh2:.6,el2:-1.6,jaw:.15,curl:.7,neck:.15}),{r:-PI/2,ox:470,oy:1350});
   xo(x=>{box(x,880,1440,200,250,3);const sp=t>ts?(t-ts)*18:0;alarm(x,880,1185,92,t,t>tb?1:0);hands(x,880,1185,92,.6+sp/12,2.5+sp)})},
  a(g,lt,t){for(let k=0;k<3;k++){const ph=((t*.9+k/3)%1);mkText(g,'Z',180+ph*120+k*20,1250-ph*260,40+k*14,1,-.2,`rgba(238,43,54,${Math.sin(ph*PI)})`)}
   const tm=wt(3,'mowgli'),to=wt(3,'over');card(g,840,820,.06,lin(t,tm-.12,tm+.25),240);
   if(t>to){mkText(g,'OVERSOVET',470,1700,70,lin(t,to,to+.35),-.06);mkStroke(g,mkLine(250,1745,700,1722,2),lin(t,to+.3,to+.45),8)}}}),
 // 4 "Ay du vil være Top G jeg' top skadet" – kronen lander på kraniet, så revner det
 S(4,{tr:'glitch',x(lt,t){const tt=wt(4,'top'),ts=wt(4,'skadet');headSoft(560,1170,320,360,.42);
   xo(x=>skullP(x,540,1200,290,{crack:lin(t,ts-.05,ts+.45),seed:4}));const sl=lin(t,ts,ts+.5);
   xo(x=>crown(x,575+eo(sl)*90,drop(t,tt-.22,300,858,.22)+eo(sl)*40,250,.06+eo(sl)*.42))},
  a(g,lt,t){const tg=wt(4,'g'),ts=wt(4,'skadet');if(t>tg){mkText(g,'TOP G',880,700,66,lin(t,tg,tg+.3),.08);mkArrow(g,850,750,700,820,lin(t,tg+.15,tg+.4),3)}
   if(t>ts){mkStroke(g,mkEll(640,930,170,110,5,1.15,.3),lin(t,ts+.1,ts+.4),8);mkText(g,'FRAKTUR',300,760,62,lin(t,ts+.25,ts+.6),-.1)}}}),
 // 5 "Klokken den er 85:00 så der' ballade" – vægur: viserne snurrer, tandhjul flyver ud
 S(5,{tr:'scan',x(lt,t){const t8=wt(5,'8500'),tb=wt(5,'ballade');const sp=t>t8?(t-t8)*26:0,fall=lin(t,tb,tb+.5);
   xo(x=>{x.save();x.translate(540,1180);x.rotate(eo(fall)*.32+Math.sin(t*50)*.02*(t>tb?1:0));x.translate(-540,-1180);wallClock(x,540,1180+eo(fall)*60,330,1.2+sp/12,4.6+sp,t*1.5+sp*.2);x.restore();
    if(t>tb){const r=FIN.R(5);for(let k=0;k<12;k++){const u=t-tb,a=r()*TAU,v=500+r()*600;const px=540+Math.cos(a)*v*u,py=1180+Math.sin(a)*v*u+900*u*u;k%3?screw(x,px,py,30,a+u*8,1):gear(x,px,py,26+r()*20,8,u*9,.8)}}})},
  a(g,lt,t){const t8=wt(5,'8500');if(t>t8){mkText(g,'85:00',540,740,110,lin(t,t8,t8+.3),-.04);mkStroke(g,mkEll(540,745,230,95,9,1.15,-.04),lin(t,t8+.2,t8+.5),9)}}}),
 // 6 "Det du ka' find' i dit reagensglas" – reagensglas der bobler; det sidste hældes ud
 S(6,{tr:'slide',x(lt,t){xo(x=>{rack(x,540,1450,660,250);[[330,.55],[460,.7],[590,.4],[720,.62]].forEach(([tx,l],k)=>tube(x,tx,1380,400,70,l,0,k+2,t,0))});
   const tr=wt(6,'reagensglas'),pour=lin(t,L[7]-.55,L[7]-.08);armH(1080,1500,860,1060,150,{curl:.75,spread:.05});
   xo(x=>tube(x,700+pour*-40,930-pour*60,420,82,.55,-.25-pour*1.7,9,t,t>tr?1:.3))},
  a(g,lt,t){const tr=wt(6,'reagensglas');if(t>tr){mkStroke(g,mkEll(700,930,110,250,4,1.15,-.25),lin(t,tr,tr+.3),8);mkText(g,'?',520,760,120,lin(t,tr+.2,tr+.45),-.1)}}}),
 // 7 "Det ka' du find' i vores drinks brormand" – drinken fyldes, pillen falder i og bruser
 S(7,{tr:'scanU',x(lt,t){const td=wt(7,'drinks'),tb=wt(7,'brormand');const up=eo(lin(t,tb-.1,tb+.4))*140,lvl=lerp(.15,.68,eo(lin(t,L[7]-.1,td)));
   if(t<td+.2){xo(x=>{x.globalAlpha=.6*(1-lin(t,td,td+.2));x.strokeStyle='rgb(170,190,200)';x.lineWidth=16;x.beginPath();x.moveTo(560,560);x.quadraticCurveTo(552,900,548,1500-lvl*440);x.stroke()})}
   xo(x=>{highball(x,540,1320-up,300,440,lvl,t,t>td?1:0);if(t>td-.3){const py=drop(t,td-.3,600,1420,.3);if(py<1440||t<td+.6)pill(x,560,Math.min(py,1460)-up,64,.6+t*2)}});
   if(t>tb-.2)armH(1060,1880,770,1420-up,150,{curl:.75,spread:.05},lin(t,tb-.2,tb))},
  a(g,lt,t){const td=wt(7,'drinks');if(t>td){const up=eo(lin(t,wt(7,'brormand')-.1,wt(7,'brormand')+.4))*140;mkStroke(g,mkEll(560,1440-up,90,70,6),lin(t,td+.1,td+.4),8);mkText(g,'!!',760,1300-up,90,lin(t,td+.2,td+.4),.1)}}}),
 // 8 "Jeg vil gern' snak' med dig brormand vi' ikk' på talefod" – to kranier; den ene vender sig væk, en fod tramper ned
 S(8,{tr:'slide',x(lt,t){const tv=wt(8,'vi'),tf=wt(8,'talefod');headSoft(330,1180,230,260,.35);headSoft(760,1180,230,260,.35);
   xo(x=>skullP(x,330,1200,190,{jaw:talk(t,L[8],tv,20)*.7}));const fl=eio(lin(t,tv,tv+.3));withM(()=>xo(x=>skullP(x,760,1200,190,{flip:true})),{ox:760,oy:1200,sx:lerp(1,-1,fl)});
   if(t>tf-.25)xo(x=>footB(x,545,drop(t,tf-.25,300,1260,.25),260,0,1))},
  a(g,lt,t){const ts=wt(8,'snak'),tv=wt(8,'vi');if(t>ts){mkStroke(g,mkBubble(545,860,95,3),lin(t,ts,ts+.25),7);mkStroke(g,mkScribble(545,845,120,30,6,3),lin(t,ts+.1,ts+.4),5)}
   if(t>tv)mkX(g,545,850,75,lin(t,tv,tv+.3),11)}}),
 // 9 "Kommunikerer gennem mikrofoner så' der gavebod" – to mikrofoner; gaven viser en mikrofon indeni
 S(9,{tr:'scan',x(lt,t){const tg=wt(9,'gavebod');armH(-40,1350,190,1050,150,{curl:.75,spread:.05});armH(1120,1350,890,1050,150,{curl:.75,spread:.05,side:-1});
   xo(x=>{mic(x,330,1000,330,PI+.5);mic(x,750,1000,330,-.5)});if(t>tg-.25){const y=drop(t,tg-.25,500,1500,.25);xo(x=>{box(x,540,y,330,250,7);mic(x,470,y+20,200,.1)})}},
  a(g,lt,t){const tm=wt(9,'mikrofoner'),tg=wt(9,'gavebod');for(let k=0;k<3;k++){const p=((t*1.6+k/3)%1);if(t>L[9])mkStroke(g,mkEll(540,1000,40+p*90,60+p*120,k,.45,PI*.75),1,6,RED,1-p)}
   if(t>tm)mkText(g,'MIC CHECK',540,760,60,lin(t,tm,tm+.35),-.04);
   if(t>tg){const y=drop(t,tg-.25,500,1500,.25);mkStroke(g,mkLine(540,y-125,540,y+125,4,.01),lin(t,tg,tg+.2),12);mkStroke(g,mkLine(375,y,705,y,5,.01),lin(t,tg+.1,tg+.3),12);
    mkStroke(g,mkHeart(500,y-150,40,1),lin(t,tg+.2,tg+.4),9);mkStroke(g,mkHeart(580,y-150,40,2),lin(t,tg+.25,tg+.45),9)}}}),
 // 10 "Så nu vil du være noget" – lille skelet på papkasser rækker efter kronen
 S(10,{tr:'scanU',x(lt,t){const tn=wt(10,'noget');const st=eo(lin(t,tn-.1,tn+.25));xo(x=>{box(x,540,1700,300,200,1);box(x,540,1500,260,200,2);box(x,540,1305,220,190,3)});
   skelP({x:540,y:1000-st*24,s:60,hip:.05,knee:-.05,hip2:-.05,knee2:.05,sh:PI-.25-st*.2,el:.1,sh2:PI-.6,el2:.3,curl:.2,neck:-.25-st*.15});
   xo(x=>{metalS(x,[[640,560],[640,690]],3);crown(x,640,720+Math.sin(t*3)*6,140,Math.sin(t*2.4)*.12)})},
  a(g,lt,t){const tn=wt(10,'noget');if(t>tn){mkArrow(g,600,850,632,780,lin(t,tn,tn+.3),2,7);mkText(g,'NOGET?',840,880,64,lin(t,tn+.1,tn+.45),.08)}}}),
 // 11 "Du si'r hvis bare jeg havde timer nok" – timeglasset løber ud
 S(11,{tr:'glitch',x(lt,t){const top=lerp(.92,0,eio(lin(t,L[11],wt(11,'nok')+.15)));xo(x=>hourglass(x,540,1200,760,top,t))},
  a(g,lt,t){const tt=wt(11,'timer');if(t>tt){mkText(g,'0:00',820,1500,84,lin(t,tt,tt+.3),.08);mkStroke(g,mkEll(820,1500,120,70,2),lin(t,tt+.15,tt+.4),8)}}}),
 // 12 "Vil jeg ta' dig i én mod én Mowgli jeg sku' nok fuck dig op oh ho ho" – boksekamp; slaget sender tænder ud
 S(12,{tr:'slide',x(lt,t){const tf=wt(12,'fuck');const hit=lin(t,tf,tf+.12),ko=eo(lin(t,tf+.08,tf+.5));
   headSoft(270-ko*70,1170,180,220,.35);headSoft(810,1170,180,220,.35);
   withM(()=>xo(x=>skullP(x,270,1180,150,{jaw:ko*.6})),{ox:270,oy:1300,r:-ko*.45,tx:-ko*70});
   const laugh=t>wt(12,'oh')?(.5+.5*Math.sin((t-wt(12,'oh'))*30)):0;xo(x=>skullP(x,810,1180,150,{flip:true,jaw:laugh*.6}));
   const aw=[375+Math.sin(t*9)*10-ko*40,1520+ko*40],bw=t<tf?[705+Math.sin(t*8+1)*10,1520]:[lerp(705,470,eo(hit)),lerp(1520,1290,eo(hit))];
   gloveArm(110,1960,aw[0],aw[1],138,1);gloveArm(970,1960,bw[0],bw[1],138,-1);
   if(t>tf+.05)xo(x=>{for(let k=0;k<4;k++){const u=t-tf-.05;metalD(x,rrP(380-u*(300+k*120),1260-u*(500-k*90)+u*u*1600,16,26,5),1,2)}})},
  a(g,lt,t){const te=wt(12,'én'),tm=wt(12,'mowgli'),tf=wt(12,'fuck');if(t>te){mkText(g,'1 MOD 1',540,780,76,lin(t,te,te+.3),-.03)}
   card(g,880,860,.08,lin(t,tm-.1,tm+.25),190);
   if(t>tf){const f=1-lin(t,tf+.02,tf+.3);g.save();g.globalCompositeOperation='screen';g.globalAlpha=f*.85;g.fillStyle='#e8f6ff';g.fillRect(-200,-200,1500,2400);g.restore();
    mkText(g,'K.O.',230,860,96,lin(t,tf+.15,tf+.45),-.15)}}}),
 // 13 "Hvis mig hvis først og fremmest sut min pik" – den slåede får en sut i munden
 S(13,{tr:'flash',pre:.1,post:.12,x(lt,t){const ts=wt(13,'sut');headSoft(560,1150,300,330,.38);
   xo(x=>skullP(x,540,1200,270,{tilt:-.32,jaw:t>ts+.1?.1:.55}));const u=eo(lin(t,ts-.22,ts+.05));xo(x=>pacifier(x,lerp(1120,800,u),lerp(1600,1300,u),120,lerp(2,-.3,u)))},
  a(g,lt,t){for(let k=0;k<5;k++){const a=t*4+k*TAU/5;mkText(g,'★',540+Math.cos(a)*260,830+Math.sin(a)*60,44,1,0)}const ts=wt(13,'sut');if(t>ts){mkText(g,'SUT',870,1500,80,lin(t,ts,ts+.3),.1);mkStroke(g,mkEll(845,1310,130,110,3,1.15,.2),lin(t,ts+.1,ts+.4),8)}}}),
 // 14 "Sæt dig ned og bar' bli' siddende før du ser mig få mit trip" – han sætter sig; på "trip" går røntgenbilledet i regnbuefarver
 S(14,{tr:'scan',x(lt,t){const sd=eio(lin(t,wt(14,'ned')-.25,wt(14,'ned')+.15));xo(x=>chair(x,630,1350,260,1));
   const tt=wt(14,'trip'),tr=lin(t,tt,tt+.4);skelP({x:lerp(540,600,sd),y:lerp(1180,1340,sd),s:120,hip:lerp(0,1.57,sd),knee:lerp(0,-1.57,sd),hip2:lerp(.05,1.4,sd),knee2:lerp(-.05,-1.4,sd),sh:lerp(.1,.6,sd)+tr*2.4,el:lerp(-.2,-1.2,sd),sh2:lerp(-.1,.3,sd)+tr*2.8,el2:-.6,curl:.5,jaw:tr*.6,tor:lerp(0,.12,sd)-tr*.1})},
  a(g,lt,t){const tt=wt(14,'trip');if(t<tt)return;const p=lin(t,tt,tt+.35);for(let k=0;k<3;k++){const pts=[];for(let i=0;i<=60;i++){const a=i/60*TAU*2.5+t*4+k*2,r=20+i*4.5;pts.push([540+Math.cos(a)*r,1100+Math.sin(a)*r])}mkStroke(g,pts,p,6,['#ff4fd8','#4fd8ff','#ffe14f'][k],.7)}}}),
 // 15 "Du vil diss' mig diss' bare fordi du selv er pis" – "DISS"-lappen skylles ud i toilettet
 S(15,{tr:'glitch',x(lt,t){xo(x=>toilet(x,600,1260,330))},
  a(g,lt,t){const td=wt(15,'diss'),tp=wt(15,'pis');if(t>td){const fl=lin(t,tp,tp+.8),y=drop(t,td,620,1240,.35);const a=fl*9,r=(1-fl)*1;
   g.save();g.translate(640+Math.cos(a)*90*fl,y+Math.sin(a)*30*fl);g.rotate(-.2+a);g.scale(r,r);g.fillStyle='rgba(225,235,240,.5)';g.shadowColor='rgba(180,220,255,.5)';g.shadowBlur=20;g.fillRect(-130,-75,260,150);g.shadowColor='transparent';mkText(g,'DISS',0,0,92,1,0);g.restore()}
   if(t>tp){const pts=[];for(let i=0;i<=50;i++){const a=i/50*TAU*2.2-t*9,r=150-i*2.6;pts.push([640+Math.cos(a)*r,1250+Math.sin(a)*r*.32])}mkStroke(g,pts,lin(t,tp,tp+.3),6);mkText(g,'PIS',300,920,96,lin(t,tp+.05,tp+.35),-.12);mkStroke(g,mkEll(300,925,120,80,8),lin(t,tp+.25,tp+.5),8)}}}),
 // 16 "Hvis det her var 1v1 vil du kom' ned og suck'r this" – armlægning; vinderen rækker en slikkepind frem
 S(16,{tr:'slide',x(lt,t){const tk=wt(16,'kom'),tsu=wt(16,'suckr');const sl=eio(lin(t,tk-.05,tk+.25));const ang=lerp(-1.25,-2.75,sl)+Math.sin(t*14)*.03*(1-sl);
   xo(x=>plastD(x,rrP(40,1520,1000,40,10),.6,4));const le=[250,1520],hl=[le[0]+Math.cos(ang)*-420*-1,le[1]+Math.sin(ang)*420];
   const hw=[540+Math.cos(PI+ang)*0+lerp(0,-290,sl),lerp(1110,1440,sl)];const re=[840,1520];
   armH(le[0],le[1],hw[0]-20,hw[1]+20,165,{curl:1,spread:.03});armH(re[0],re[1],hw[0]+20,hw[1]-5,165,{curl:1,spread:.03,side:-1});
   if(t>tsu-.15){const u=eo(lin(t,tsu-.15,tsu+.15));xo(x=>lollipop(x,lerp(hw[0],760,u),lerp(hw[1]-80,900,u),70,-.3))}},
  a(g,lt,t){const t1=wt(16,'1v1'),tsu=wt(16,'suckr');if(t>t1)mkText(g,'1V1',540,760,120,lin(t,t1,t1+.3),-.05);
   if(t>tsu){const pts=[];for(let i=0;i<=40;i++){const a=i/40*TAU*2.4,r=i*1.6;pts.push([760+Math.cos(a)*r,893+Math.sin(a)*r])}mkStroke(g,pts,lin(t,tsu,tsu+.3),9);mkText(g,'SUCKER!',800,1120,64,lin(t,tsu+.15,tsu+.45),.06)}}}),
 // 17 "Jeg' en opdaterings rapper jeg' en Dropbox artist" – telefonen opdaterer; en Dropbox-kasse falder ned med musikken indeni
 S(17,{tr:'scanU',x(lt,t){const td=wt(17,'dropbox');xo(x=>phoneX(x,540,1130,380,740,3));
   if(t>td-.25){const y=drop(t,td-.25,400,1500,.25);xo(x=>{box(x,540,y,470,300,9,.5);mic(x,420,y+30,210,-.2);x.globalAlpha=.9;x.strokeStyle=XC.metal;x.lineWidth=3;for(let i=0;i<9;i++){x.beginPath();x.ellipse(600+i*20,y-40,8,12,0,0,TAU);x.stroke()}x.globalAlpha=1;plastD(x,rrP(590,y-30,190,130,6),.4,2)})}},
  a(g,lt,t){const to=wt(17,'opdaterings'),td=wt(17,'dropbox');if(t>to){const p=lin(t,to,td-.1);mkStroke(g,mkEll(540,1050,210,60,4,1.05,0),lin(t,to,to+.25),6);
    g.save();g.fillStyle='rgba(238,43,54,.85)';g.fillRect(360,1030,360*Math.min(.99,eo(p)),40);g.restore();mkText(g,`OPDATERER ${Math.floor(99*eo(p))}%`,540,960,48,lin(t,to,to+.2),0)}
   if(t>td-.25){const y=drop(t,td-.25,400,1500,.25);dropboxLogo(g,540,y-20,44,lin(t,td-.1,td+.05))}}}),
 // 18 "Jeg' ikk' vant til at være på charten jeg' ikk' vant til label shit" – hitlisten med ham øverst; label-pladen streges ud
 S(18,{tr:'scan',x(lt,t){const tl=wt(18,'label');xo(x=>clipboard(x,540,1120,600,740));if(t>tl-.3){const u=eo(lin(t,tl-.3,tl+.1));xo(x=>vinyl(x,lerp(-300,690,u),1500,230,t*6-(1-u)*8))}},
  a(g,lt,t){const tc=wt(18,'charten'),tl=wt(18,'label'),tsh=wt(18,'shit');mkText(g,'HITLISTEN',540,900,64,lin(t,L[18]-.05,L[18]+.3),-.02);
   for(let k=0;k<5;k++){const y=1000+k*80,p=lin(t,L[18]+.1+k*.08,L[18]+.3+k*.08);mkText(g,`${k+1}.`,330,y,44,p,0);if(k)mkStroke(g,mkScribble(520,y,240,16,k,3),p,4)}
   if(t>tc){mkText(g,'MOWGLI',520,1000,52,lin(t,tc,tc+.3),-.03);mkStroke(g,mkEll(500,1000,180,46,3),lin(t,tc+.2,tc+.45),7)}
   if(t>tl){mkText(g,'LABEL',690,1500,60,lin(t,tl,tl+.25),-.1)}if(t>tsh)mkX(g,690,1500,140,lin(t,tsh,tsh+.25),12)}}),
 // 19 "Jeg' ikk' vant til at stå på scener der blinder mig med en blitz" – scenen, spotlights, telefoner der blitzer
 S(19,{tr:'slide',x(lt,t){const tsc=wt(19,'scener'),tb=wt(19,'blinder'),tz=wt(19,'blitz');const on=lin(t,tsc,tsc+.2);
   [[220,700,.9],[540,660,PI/2],[860,700,PI-.9]].forEach(([sx,sy,a],k)=>{const b=new Path2D();b.moveTo(sx,sy);b.lineTo(sx+Math.cos(a-.25)*1100,sy+Math.sin(a-.25)*1100);b.lineTo(sx+Math.cos(a+.25)*1100,sy+Math.sin(a+.25)*1100);b.closePath();softT(b,.35*on*(1+lin(t,tb,tb+.2)),30,'rgb(90,110,124)');xo(x=>spot(x,sx,sy,90,a,on))});
   skelP({x:430,y:1290,s:105,sh:-1.2,el:-1.2,sh2:.2,el2:-.3,curl:.8,jaw:talk(t,L[19],L[20],20)*.6,neck:.1});xo(x=>micStand(x,640,1660,560,[600,940]));xo(x=>mic(x,590,935,150,PI-.3));
   const r=FIN.R(19);for(let k=0;k<7;k++){const hx=80+k*155,hy=1780+(k%2)*30;softT(ellP(hx,hy,62,80),.4,12);xo(x=>{skullF(x,hx,hy,48,{});if(k%2===0){x.save();x.translate(hx+30,hy-150);x.rotate(-.1);phoneX(x,0,0,50,96,k);x.restore()}})}},
  a(g,lt,t){const tz=wt(19,'blitz');for(let k=0;k<4;k++){const tk=tz-.4+k*.12;const f=1-lin(t,tk,tk+.18);if(t>tk&&f>0){g.save();g.globalCompositeOperation='screen';g.globalAlpha=f;const gx=110+k*310,gy=1625;const rg=g.createRadialGradient(gx,gy,0,gx,gy,260);rg.addColorStop(0,'#fff');rg.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=rg;g.fillRect(gx-260,gy-260,520,520);g.restore()}}
   if(t>tz){g.save();g.globalCompositeOperation='screen';g.globalAlpha=eo(lin(t,tz,tz+.1));g.fillStyle='#f6fbff';g.fillRect(-200,-200,1500,2400);g.restore()}}}),
 // 20 "Jeg' ikk' vant til at bare fordi jeg rapper ka' jeg ta' din bitch men" – pigen går fra kæresten over til rapperen
 S(20,{tr:'flash',pre:.05,post:.3,x(lt,t){const tb=wt(20,'bitch');const w=eio(lin(t,L[20]+.2,tb+.1)),gx=lerp(300,690,w),ph=t*9;const walk=w>0&&w<1?1:0;
   skelP({x:190,y:1300,s:95,sh:.15,el:-.3,sh2:-.1,el2:-.2,curl:.4,neck:t>wt(20,'rapper')?.25:0});
   const G=skelP({x:gx,y:1300+Math.abs(Math.sin(ph))*-8*walk,s:88,hip:Math.sin(ph)*.45*walk,knee:-Math.max(0,Math.sin(ph+1))*.5*walk,hip2:-Math.sin(ph)*.45*walk,knee2:-Math.max(0,-Math.sin(ph+1))*.5*walk,sh:-Math.sin(ph)*.3*walk,el:-.3,sh2:Math.sin(ph)*.3*walk,el2:-.3,curl:.3});
   xo(x=>{x.lineWidth=5;x.strokeStyle=XC.metal;x.beginPath();x.arc(G.head[0]-12,G.head[1]+30,16,0,TAU);x.stroke();x.globalAlpha=.9;x.lineWidth=3;x.beginPath();x.arc(G.head[0]-10,G.head[1]+40,60,.6,2.4);x.stroke();x.globalAlpha=1;metalS(x,[[G.head[0]-60,G.head[1]-40],[G.head[0]-90,G.head[1]-10]],6)});
   const R=skelP({x:900,y:1300,s:95,flip:true,sh:.45,el:2.35,sh2:.1,el2:-.2,curl:.9,jaw:talk(t,L[20],L[21],20)*.5});xo(x=>mic(x,R.hand[0]-40,R.hand[1]-38,150,-.9))},
  a(g,lt,t){const tr=wt(20,'rapper'),tb=wt(20,'bitch');if(t>tr)mkText(g,'?',190,760,110,lin(t,tr,tr+.25),.1);if(t>tb){mkStroke(g,mkHeart(800,780,70,4),lin(t,tb,tb+.35),10)}}}),
 // 21 "Men åbenbart er det så'n gamet fungerer" – controller i to hænder; tandhjul drejer indeni
 S(21,{tr:'scan',x(lt,t){const tg=wt(21,'gamet'),tf=wt(21,'fungerer');const pr=t>tg?(Math.sin(t*30)>0?1:0):0;
   armH(-60,1950,230,1430,170,{curl:.7,spread:.05});armH(1140,1950,850,1430,170,{curl:.7,spread:.05,side:-1});xo(x=>controller(x,540,1240+pr*4,330));
   if(t>tf-.05){const gi=lin(t,tf-.05,tf+.2);xo(x=>{gear(x,470,1240,90*gi,14,t*4,.7);gear(x,600,1180,60*gi,10,-t*6,.7);gear(x,610,1300,45*gi,8,t*7,.7)})}},
  a(g,lt,t){const tg=wt(21,'gamet'),tf=wt(21,'fungerer');if(t>tg)mkText(g,'GAME ON',540,820,80,lin(t,tg,tg+.3),-.04);if(t>tf){mkArrow(g,700,1440,380,1470,lin(t,tf,tf+.35),7);mkArrow(g,380,1030,700,1010,lin(t,tf+.1,tf+.45),8)}}}),
 // 22 "Så jeg må tænk' klart og memorise hva' jeg ser" – hjernen lyser op; et hukommelseskort skubbes ind
 S(22,{tr:'slide',x(lt,t){const tt=wt(22,'tænk'),tm=wt(22,'memorise');const br=1+lin(t,tt,tt+.2)*.9*(1-lin(t,tt+.5,tt+1.2));headSoft(540,1050,300,340,.4);
   xo(x=>skullP(x,540,1080,260,{brain:br}));if(t>tm-.3){const u=eo(lin(t,tm-.3,tm+.05));xo(x=>sdCard(x,lerp(60,300,u),lerp(820,930,u),90,-1.2+u*.2))}},
  a(g,lt,t){const tm=wt(22,'memorise'),ts=wt(22,'ser');if(t>tm){g.save();g.fillStyle=RED;g.globalAlpha=Math.sin(t*12)>0?1:.25;g.beginPath();g.arc(760,780,18,0,TAU);g.fill();g.restore();mkText(g,'REC',840,782,50,1,0)}
   if(t>ts-.1)for(let k=0;k<3;k++){const u=lin(t,ts-.1+k*.1,ts+.3+k*.1);if(u<=0)continue;const x0=720+u*(160+k*40),y0=1010-k*70*u;mkStroke(g,[[x0-50,y0-38],[x0+50,y0-38],[x0+50,y0+38],[x0-50,y0+38],[x0-50,y0-38]],u*2,5)}}}),
 // 23 "Men det' ogs' lidt svært når kapaciteten er bollet" – samme kranie: lageret fyldes, kortene vælter ud, kraniet revner
 S(23,{tr:'cut',x(lt,t){const tb=wt(23,'bollet');const sw=1+.07*Math.sin(lin(t,tb,tb+.3)*PI)+.03*lin(t,tb,tb+.3);headSoft(540,1050,300,340,.4);
   withM(()=>xo(x=>skullP(x,540,1080,260,{brain:1,crack:lin(t,tb,tb+.4),seed:23})),{ox:540,oy:1080,sx:sw,sy:sw});
   const r=FIN.R(23);xo(x=>{sdCard(x,300,930,90,-1.0);if(t>tb)for(let k=0;k<5;k++){const u=t-tb-k*.06;if(u>0)sdCard(x,280-u*200-k*30,950+u*u*1500-k*20,70,-1+u*6+k)}})},
  a(g,lt,t){const tk=wt(23,'kapaciteten');const p=lin(t,L[23],tk+.3);g.save();g.translate(470,880);g.rotate(-.08);mkStroke(g,[[-170,-70],[170,-70],[170,70],[-170,70],[-170,-70]],lin(t,L[23],L[23]+.3),7);
   mkStroke(g,[[176,-25],[200,-25],[200,25],[176,25]],lin(t,L[23]+.2,L[23]+.35),7);g.fillStyle='rgba(238,43,54,.8)';for(let k=0;k<Math.floor(eo(p)*5);k++)g.fillRect(-155+k*64,-55,52,110);g.restore();
   if(t>tk)mkText(g,'LAGER FULDT',530,720,62,lin(t,tk,tk+.35),-.04)}}),
 // 24 "Når øjnene ser hva' de ser men ikk' registrerer de bli'r fucked" – kraniet forfra; øjnene snurrer; signalet glitcher → første billede
 S(24,{tr:'glitch',x(lt,t){const tr=wt(24,'registrerer'),tf=wt(24,'fucked');const sp=t>tr?(t-tr)*16:0;const ex=t<tr?Math.sin(t*5)*.9:0;
   headSoft(540,960,250,330,.42);softT(rrP(470,1200,140,260,40),.35,20);xo(x=>skullF(x,540,1000,200,{eyes:1,ex,ey:t<tr?Math.cos(t*4)*.3:0,spin:sp,jaw:t>tf?.35:0}))},
  a(g,lt,t){const tf=wt(24,'fucked');if(t>tf){mkX(g,464,1004,48,lin(t,tf,tf+.15),10,3);mkX(g,616,1004,48,lin(t,tf+.08,tf+.23),10,5)}}})
 ];
 // rystelser: landinger og slag
 SHK=[[wt(1,'blod'),6],[wt(1,'kirurg'),9],[wt(4,'top'),11],[wt(4,'skadet'),8],[wt(5,'8500'),5],[wt(5,'ballade'),15],[wt(7,'drinks'),6],[wt(8,'talefod'),13],[wt(9,'gavebod'),9],
  [wt(12,'fuck')+.08,16],[wt(13,'sut'),7],[wt(14,'ned')+.1,8],[wt(15,'pis'),7],[wt(16,'kom')+.2,13],[wt(17,'dropbox'),11],[wt(19,'blitz'),9],[wt(21,'fungerer'),5],[wt(22,'memorise'),5],[wt(23,'bollet'),11],[wt(24,'fucked'),12]]}
