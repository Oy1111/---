// ARTIGEARDIT, LAMIN – HVOR FUCK ER MIN DRINK · stil "Blitz": engangskamera til en fest. Én bogstavelig scene pr. linje.
// sN(t,T,i): t = lokal tid, T = global videotid (begge på 2'ere), i = linjenummer (hooket bruger s0–s3 to gange; i>=4 = variant).
const wtn=(i,s,n=1)=>{let c=0;for(const w of LINES[i].w)if(norm(w[0]).startsWith(s)&&++c===n)return w[1];console.warn('mangler',i,s,n);return LINES[i].w[0][1]};
const ease=(T,a,d=.25)=>eo(lin(T,a,a+d)),pop=(T,a,d=.28)=>T<a?0:backO(lin(T,a,a+d)),hit=(T,a,k=7)=>T<a?0:Math.exp(-(T-a)*k);
function zoomAt(cx,cy,z){X.translate(cx,cy);X.scale(z,z);X.translate(-cx,-cy)}
function push(T,i,z0=1,z1=1.07,cx=540,cy=1100){zoomAt(cx,cy,lerp(z0,z1,lin(T,SCN[i],LE(i))))}
let FLASHES=[];const redEye=T=>FLASHES.some(f=>T>=f-.01&&T<f+.4);
// åben håndflade (set ovenfra/forfra), fingrene op
function palm(x,y,s,rot=0,curl=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rr2(-120,120,240,420,60,TEE);fsh(1);X.fillStyle=SKN;X.beginPath();X.ellipse(0,40,120,130,0,0,TAU);X.fill();fsh(0);
 [[-84,-60,-.18],[-30,-88,-.05],[26,-90,.05],[78,-66,.16]].forEach(([fx,fy,r],k)=>{X.save();X.translate(fx,fy+40);X.rotate(r);const L=lerp(130,70,curl);rr2(-22,-L,44,L+20,22,k%2?SKN:SKNL);X.restore()});
 X.save();X.translate(-110,60);X.rotate(-.9+curl*.5);rr2(-24,-100,48,120,24,SKN);X.restore();X.strokeStyle=SKN2;X.lineWidth=4;X.beginPath();X.moveTo(-70,60);X.quadraticCurveTo(0,20,70,40);X.stroke();X.restore()}
// hånd der holder om et glas (fingre foran glasset)
function holdHand(x,y,s){X.save();X.translate(x,y);X.scale(s,s);rr2(-260,-40,200,110,50,TEE);[[-50,-34],[-50,0],[-50,34]].forEach(([fx,fy],k)=>rr2(fx,fy-14,130,30,15,k%2?SKN:SKNL));rr2(-80,-60,70,120,35,SKN);X.restore()}

// ================= 0 / 4: "Pige, la' nu vær' med at vær' så anspændt" =================
function s0(t,T,i){const v=i>=4,an=wtn(i,'anspændt'),pg=wtn(i,'pige');flashBG(T,'#3d2f3e');partyBokeh(T,4,12,.9);floorPlane(1720);
 X.save();if(v)zoomAt(540,820,1.32);push(T,i,1,1.05,540,900);
 const sh=ease(T,an-.32,.3),jit=sh>0?Math.sin(T*90)*4*sh:0;X.save();X.translate(jit,0);
 const GS=1.3,GY=1080;girl(540,GY,GS,T,{shrug:sh,noArmL:1,noArmR:1,brow:.2+.7*sh,mouth:sh>.5?'grit':'flat',red:redEye(T),look:[v?-.6:.6,0]});
 X.save();X.translate(540,GY);X.scale(GS,GS);const s34=sh*34;limb([-118,80-s34],[-150,300],50,SKN,0);limb([118,80-s34],[150,310],50,SKN,0);
 limb([150,310],[-100,300],50,SKN,-14);circ(-100,300,26,SKN);limb([-150,300],[100,318],52,SKNL,14);circ(100,318,26,SKNL);X.restore();X.restore();
 const hy=GY-110*GS-sh*30;tensionLines(540,hy,140,T,sh);
 if(!v){const k=pop(T,an-.05,.3);if(k>0){X.save();X.translate(540,hy-150);X.scale(1,1);spring(0,0,.9,lerp(0,1,Math.min(1,k)),ORG);X.restore()}}
 else if(T>=an){qmark(820,hy-60,.8*pop(T,an,.3),ORG,.2);qmark(260,hy-20,.6*pop(T,an+.08,.3),ORG,-.2)}
 X.restore()}
// ================= 1 / 5: "Bar' fortæl mig, hvor' min drink hen'" =================
function s1(t,T,i){const v=i>=5,dr=wtn(i,'drink'),fo=wtn(i,'fortæl');flashBG(T,'#2e2c3c');partyBokeh(T,7,10,.8);
 X.save();if(v){X.translate(W,0);X.scale(-1,1)}push(T,i,1,1.06,540,1150);
 guy(540,1000,1.2,T,{noArmR:1,hL:[-170,420],brow:-.3,mouth:T>=dr?'o':'flat',look:[.3,1],red:redEye(T)});
 limb([720,1084],[690,1330],74,TEE,0);palm(640,1480,1.35,-.15,0);
 const g=ease(T,dr-.06,.2);if(g>0){X.save();X.globalAlpha=g;drink(640,1300,.95,{ghost:1});X.restore();if(T>=dr)qmark(860,1180,.9*pop(T,dr,.3),ORG,.15)}
 X.restore()}
// ================= 2 / 6: "Og jeg fylder hendes huller ligesom tandlægen" =================
const HOLES=[[-80,-150],[30,-90],[-20,0]];
function s2(t,T,i){const v=i>=6,fy=wtn(i,'fylder'),hu=wtn(i,'huller'),ta=wtn(i,'tandlægen');flashBG(T,'#243540',540,1000);
 const lamp=ease(T,ta-.08,.2);if(lamp>0){X.save();X.globalCompositeOperation='screen';glow(540,900,900,'#fff4d0',.35*lamp);X.restore()}
 X.save();if(v)zoomAt(540,1150,1.18);push(T,i,1,1.05,540,1150);
 dentLamp(540+Math.sin(T*2)*20*(1-lamp),620,1,lamp>0);
 const S=1.35,tx=540,ty=1250;const order=v?[2,0,1]:[0,1,2];const fill=[0,0,0];
 order.forEach((h,k)=>{fill[h]=ease(T,fy+.15+k*.22,.18)});
 tooth(tx,ty,S,{fill,face:lamp>.5});
 if(T>=hu&&T<ta+.1){HOLES.forEach(([hx,hy],k)=>{const a=pop(T,hu+k*.06,.2);X.strokeStyle=`rgba(255,138,42,${Math.min(1,a)})`;X.lineWidth=7;X.beginPath();X.arc(tx+hx*S,ty+hy*S,40*S*Math.min(1.2,a),0,TAU);X.stroke()})}
 const dk=lin(T,fy-.1,fy+.15+.22*2+.2);if(dk>0&&dk<1){const seg=Math.min(2,Math.floor(dk*3)),h=HOLES[order[seg]];drill(tx+h[0]*S+30,ty+h[1]*S-150,1,-.5,T,1)}
 if(T>=ta){for(let k=0;k<5;k++){const a=k/5*TAU+T,d=330+40*Math.sin(T*6+k);X.save();X.translate(tx+Math.cos(a)*d,ty-60+Math.sin(a)*d*.8);X.rotate(a);X.fillStyle=`rgba(255,255,255,${hit(T,ta,2)})`;X.fillRect(-4,-28,8,56);X.fillRect(-28,-4,56,8);X.restore()}}
 X.restore()}
// ================= 3 / 7: "Men hvor fuck er min drink hen'?" (bordet, våd ring hvor drinken stod) =================
function tableTop(T){X.fillStyle='#4a3024';X.beginPath();X.moveTo(-160,980);X.lineTo(W+160,980);X.lineTo(W+160,H+160);X.lineTo(-160,H+160);X.closePath();X.fill();
 X.fillStyle='rgba(255,255,255,.06)';for(let k=0;k<9;k++)X.fillRect(-160,1000+k*110,W+320,6);X.fillStyle='rgba(0,0,0,.35)';X.fillRect(-160,980,W+320,30)}
function s3(t,T,i){const v=i>=7,fu=wtn(i,'fuck'),dr=wtn(i,'drink');flashBG(T,'#2a2530',540,900);partyBokeh(T,11,8,.7,200,900);
 X.save();if(v)zoomAt(540,1300,1.15);push(T,i,1,1.06,540,1300);tableTop(T);
 // andre glas og kapsler på bordet
 [[180,1250,.55,.15],[900,1200,.5,.0],[820,1560,.6,.35]].forEach(([x,y,s,l],k)=>drink(x,y,s,{level:l,rot:(k-1)*.05}));circ(330,1600,18,'#c9b25a');circ(370,1630,18,'#9aa3b0');
 wetRing(540,1420,1.6,1);const g=ease(T,dr-.05,.2);if(g>0){X.save();X.globalCompositeOperation='screen';glow(540,1420,260,'#ff8a2a',.7*g);X.restore();X.save();X.globalAlpha=g;drink(540,1300,1.05,{ghost:1,ghostCol:'rgba(255,138,42,.95)'});X.restore()}
 const sl=ease(T,fu-.12,.12),up=1-sl;for(const [sx,dx] of [[-1,330],[1,750]]){const y=lerp(1900,1470,sl)-up*60;X.save();X.translate(dx,y);X.scale(sx,1);rr2(-70,40,140,600,50,TEE);fsh(1);X.fillStyle=SKN;X.beginPath();X.ellipse(0,0,95,70,0,0,TAU);X.fill();fsh(0);
  [-54,-18,18,54].forEach(fx=>rr2(fx-16,-110,32,90,16,SKNL));rr2(80,-30,40,80,20,SKN);X.restore()}
 if(T>=fu){const k=hit(T,fu,6);for(let a=0;a<8;a++){const an=a/8*TAU;X.strokeStyle=`rgba(255,244,226,${k})`;X.lineWidth=8;X.beginPath();X.moveTo(540+Math.cos(an)*300,1450+Math.sin(an)*120);X.lineTo(540+Math.cos(an)*(380+120*(1-k)),1450+Math.sin(an)*(150+50*(1-k)));X.stroke()}}
 if(T>=dr){qmark(540,1000,1.3*pop(T,dr+.05,.3),ORG,0);if(v){qmark(220,1060,.7*pop(T,dr+.15,.3),'#fff4e2',-.3);qmark(860,1080,.7*pop(T,dr+.22,.3),'#fff4e2',.3)}}
 X.restore()}
// ================= 8: "Lad nu vær' med at vær' så anspændt" (ballonen pustes op til bristepunktet) =================
function s8(t,T,i){const an=wtn(i,'anspændt');flashBG(T,'#352a44');partyBokeh(T,15,12,.9);push(T,i,1,1.05,540,1100);
 const inf=ease(T,SCN[i]+.1,an-SCN[i]-.05),te=ease(T,an-.05,.15),j=te*Math.sin(T*80)*6;
 X.save();X.translate(j,0);balloon(540,1080,lerp(120,330,inf),PINK,te);X.restore();
 // pumpe
 const pp=Math.abs(Math.sin(T*9))*(1-te);rect(500,1600,80,240,'#2a2a30');rect(520,1460+pp*80,40,160,'#9aa3b0');rr2(440,1440+pp*80,200,40,12,'#2a2a30');X.strokeStyle='#666';X.lineWidth=8;X.beginPath();X.moveTo(580,1700);X.quadraticCurveTo(700,1600,560,1490);X.stroke();
 tensionLines(540,1080,lerp(120,330,inf)+20,T,te);if(T>=an)sign(540,1820,.9*pop(T,an,.25),'SLAP AF',BLK,ORG,-.05)}
// ================= 9: "Lige kommet og jeg føler mig halvtændt" (døren åbner; pæren og ansigtet halvt tændt) =================
function s9(t,T,i){const ko=wtn(i,'kommet'),ha=wtn(i,'halvtændt');flashBG(T,'#2a2228',540,1000);floorPlane(1700,'#1c1518');
 const op=ease(T,SCN[i]+.05,.5);X.save();push(T,i,1,1.06,540,1100);door(540,1700,1.05,op,'#ffcf7a');
 const g=ease(T,ko-.15,.4);if(g>0){X.save();X.globalAlpha=g;guy(540,1020+(1-g)*80,1.0,T,{hL:[-200,380],hR:[200,380],mouth:'smile',red:redEye(T)});X.restore()}
 const half=ease(T,ha-.05,.2);bulb(860,860,.85,half,T);
 if(half>0){X.save();X.globalCompositeOperation='multiply';const gg=X.createLinearGradient(500,0,620,0);gg.addColorStop(0,'rgba(255,255,255,1)');gg.addColorStop(1,`rgba(20,16,30,${1})`);X.globalAlpha=.85*half;X.fillStyle=gg;X.fillRect(-160,-160,W+320,H+320);X.restore()}
 X.restore()}
// ================= 10: "Ey, og jeg hader, når jeg skal vent'" (køen ved baren, nummer-automat, uret) =================
function s10(t,T,i){const ha=wtn(i,'hader'),ve=wtn(i,'vent');flashBG(T,'#2c2a35',540,1000);partyBokeh(T,21,8,.6,300,900);floorPlane(1650);
 push(T,i,1,1.05,540,1200);wallClock(250,1150,100,10+ease(T,ve-.1,.5)*1.75+(T-SCN[i])*.05,T);
 rect(-160,1260,W+320,60,'#3a2a22');for(let k=0;k<5;k++)crowdP(120+k*120,1500+k*12,.9-k*.04,'#16131b');
 guy(800,1060,1.05,T,{hL:[60,260],hR:[-60,280],brow:.2+.6*ease(T,ha-.1,.2),mouth:'flat',look:[-.8,0],red:redEye(T)});limb([-150*1.05+800,1060+70*1.05],[60*1.05+800,1060+260*1.05],64,TEE,0);
 const n=86+(T>=ha?1:0);ticketBox(250,880,.8,n,ease(T,ha-.05,.15)*(T<ha+.3?1:0));if(T>=ve)sign(540,1780,.9*pop(T,ve,.25),'VENT ...',BLK,ORG,.04)}
// ================= 11: "Ey, så lad os sid', hvor 'der plads hen'?" (fuld sofa) =================
function s11(t,T,i){const si=wtn(i,'sid'),pl=wtn(i,'plads');flashBG(T,'#2e2638',540,1100);partyBokeh(T,25,10,.7);floorPlane(1560);push(T,i,1,1.05,540,1200);
 sofa(540,1500,1,'#6a2f7e');for(let k=0;k<6;k++){const sq=Math.sin(T*3+k)*4;crowdP(170+k*148+sq,1300,.82,['#1d1a22','#231d2a','#1a1620'][k%3],{rim:'#7a5a8a'})}
 const pt=ease(T,si-.15,.2);guy(880,960,.95,T,{noArmR:1,hL:[-170,380],mouth:'open',red:redEye(T)});X.save();X.translate(880,960);X.scale(.95,.95);limb([150,70],[lerp(170,40,pt),lerp(330,230,pt)],62,TEE,10);circ(lerp(170,40,pt),lerp(330,230,pt),30,SKN);X.restore();
 if(T>=pl){sign(540,1150,.95*pop(T,pl,.25),'RESERVERET',BLK,'#fff4e2',-.04);qmark(260,920,.8*pop(T,pl+.1,.3),ORG,-.2)}}
// ================= 12: "Hvor' min drink hen'? Jeg har lige haft den" (drinken forsvinder ud af hånden) =================
function s12(t,T,i){const dr=wtn(i,'drink'),hf=wtn(i,'haft');flashBG(T,'#30283a',540,1100);partyBokeh(T,31,10,.8);push(T,i,1,1.06,540,1150);
 const gone=ease(T,dr-.05,.12);if(gone<1)drink(560,1120,1.6,{level:.75,alpha:1-gone});
 if(gone>0&&gone<1||T>=dr&&T<dr+.4){const k=lin(T,dr-.05,dr+.4);for(let a=0;a<10;a++){const an=a/10*TAU;circ(560+Math.cos(an)*k*260,1100+Math.sin(an)*k*300,26*(1-k),`rgba(255,244,226,${.8*(1-k)})`)}}
 holdHand(560,1250,1.7);
 const gh=ease(T,hf-.1,.2);if(gh>0){X.save();X.globalAlpha=gh;drink(560,1120,1.6,{ghost:1});X.restore();arrowCurve(860,850,640,1000,gh,ORG);X.save();X.font='italic 64px Play';X.fillStyle=`rgba(255,138,42,${gh})`;X.textAlign='center';X.fillText('lige her!',860,820);X.restore()}}
// ================= 13: "Kom en mas' ind, og så kender I resten" (døren sprænges op, mængden vælter ind) =================
function s13(t,T,i){const ma=wtn(i,'mas'),re=wtn(i,'resten');flashBG(T,'#2a2230',540,1000);floorPlane(1700);push(T,i,1,1.08,540,1150);
 const op=ease(T,ma-.15,.15);door(540,1700,1.05,op,'#ff9a5a');const r=R(9);
 for(let k=0;k<14;k++){const t0=ma+k*.09,p=lin(T,t0,t0+.9);if(p<=0)continue;const x=540+(r()-.5)*360+(r()-.5)*900*p,y=1650+p*220,s=.55+p*.6;crowdP(x,y,s,mixH('#4a3440','#1c1418',p),{arms:p>.5?(k%2):0,rim:'#ffb07a'})}
 if(T>=re){[0,1,2].forEach(k=>{const p=pop(T,re+k*.1,.25);circ(380+k*160,1200,46*p,ORG)})}}
// ================= 14: "De vil fest' sam' med os, fordi vi bragt' den" (konfetti, flasken løftes) =================
function s14(t,T,i){const fe=wtn(i,'fest'),br=wtn(i,'bragt');flashBG(T,'#3a2a3a',540,1100);partyBokeh(T,41,16,1);floorPlane(1750);push(T,i,1,1.05,540,1200);
 for(let k=0;k<7;k++){const ar=ease(T,fe-.1+k*.04,.25);crowdP(80+k*155,1640+(k%2)*40,.95,'#17131c',{arms:ar*(1+Math.sin(T*8+k)*.2),rim:'#ff4f8b'})}
 const up=ease(T,br-.15,.25);guy(540,1150,.9,T,{noArmR:1,hL:[-170,380],mouth:'open',red:redEye(T)});const hx=540+lerp(150,120,up)*.9,hy=1150+lerp(330,-60,up)*.9;limb([540+150*.9,1150+70*.9],[hx,hy],56,TEE,-20);
 bottle(hx,hy-120,1.0,2,lerp(.4,-.3,up));circ(hx,hy,28,SKN);
 if(T>=br){const d=T-br;for(let k=0;k<26;k++){const a=-PI/2-.5+(k/26)*1+Math.sin(k)*.1,sp=600+(k*53)%400;circ(hx+Math.cos(a)*sp*d,hy-380+Math.sin(a)*sp*d+500*d*d,8,`rgba(255,250,220,${1-lin(T,br,br+1.2)})`)}}
 confetti(T,fe,50,7,1)}
// ================= 15: "Henter booze en masse, så har Bri saften" (indkøbsvogn med flasker; saften) =================
function s15(t,T,i){const bo=wtn(i,'booze'),ma=wtn(i,'masse'),sa=wtn(i,'saften');flashBG(T,'#2b2e3a',540,1100);floorPlane(1600,'#202430');push(T,i,1,1.05,540,1200);
 const cx=lerp(-300,470,ease(T,SCN[i],bo-SCN[i]+.1));cart(cx,1500,1.1,T,lin(T,bo,ma+.4));
 const k=ease(T,sa-.2,.25);if(k>0){X.save();X.translate(lerp(1300,840,k),1180);rr2(80,-40,400,90,40,'#3b5ea8');circ(70,0,44,SKN);carton(20,-40,.9,'SAFT',.1);sign(20,-300,.55,'BRI',ORG,BLK,.1);X.restore()}}
// ================= 16: "Hvorfor snak mønt, når I skylder os?" (mønter på bordet, gælds-seddel) =================
function s16(t,T,i){const mo=wtn(i,'mønt'),sk=wtn(i,'skylder');flashBG(T,'#2c2526',540,1000);push(T,i,1,1.05,540,1300);tableTop(T);
 const r=R(4);for(let k=0;k<11;k++){const t0=mo-.25+k*.05,x=200+r()*680,y=1250+r()*400,fall=ease(T,t0,.25);if(fall<=0)continue;const spin=T<t0+.5?(T-t0)*20:0;coin(x,lerp(600,y,fall),48,spin)}
 const k=ease(T,sk-.2,.2);if(k>0){X.save();X.translate(lerp(-400,540,k),1120);iou(0,0,1.15,ease(T,sk+.05,.15));X.restore()}}
// ================= 17: "Vi hælder, vi fylder op i Bayern ligesom Müller" =================
function s17(t,T,i){const hl=wtn(i,'hælder'),fy=wtn(i,'fylder'),ba=wtn(i,'bayern'),mu=wtn(i,'mller');flashBG(T,'#2a2a34',540,1100);
 const rb=ease(T,ba-.06,.12);if(rb>0){X.save();X.translate(0,(1-rb)*-900);rauten(T,1);X.restore()}
 push(T,i,1,1.05,540,1200);const lv=ease(T,hl,mu+.3-hl)*.85;
 const jk=pop(T,mu-.05,.3);if(jk>0)jersey(820,1150,.95*Math.min(1.1,jk),'MÜLLER',25,.08);
 stein(470,1450,1.2,lv,lv>.2);const tilt=ease(T,hl-.15,.15)*(1-ease(T,mu+.1,.25));
 X.save();X.translate(560,820);X.rotate(lerp(.2,2.1,tilt));bottle(0,0,1,1,0);X.restore();
 if(tilt>.6){X.strokeStyle='#f0a02a';X.lineWidth=18;X.beginPath();X.moveTo(470+Math.sin(T*30)*3,1000);X.lineTo(470,1450-370*lv*1.2+30);X.stroke()}}
// ================= 18: "Fra de øverste hylder, og det ved hun ogs' godt, ey" (kameraet tilter op ad bar-hylderne) =================
function s18(t,T,i){const ov=wtn(i,'øverste'),hy=wtn(i,'hylder'),go=wtn(i,'godt');flashBG(T,'#241c20',540,900);
 const tilt=eio(lin(T,ov-.3,hy+.1));X.save();X.translate(0,tilt*1900);shelves(540,1850,1,T,.55*ease(T,hy-.05,.2));ladder(860,1950,1);X.restore();
 const gk=ease(T,go-.3,.25);if(gk>0){X.save();X.translate(lerp(-300,0,gk),0);girl(280,1140,1.05,T,{noArmR:1,hL:[-150,330],mouth:'smile',blink:T>=go&&T<go+.35?1:0,red:redEye(T)});
  X.translate(280,1140);X.scale(1.05,1.05);limb([118,80],[200,-40],50,SKN,-10);circ(200,-40,30,SKN);rr2(184,-110,32,70,16,SKN);X.restore()}
 if(T>=go){X.save();X.translate(420,880);X.rotate(T*2);X.fillStyle=`rgba(255,255,255,${hit(T,go,2.5)})`;X.fillRect(-6,-50,12,100);X.fillRect(-50,-6,100,12);X.restore()}}
// ================= 19: "Så når jeg sidder, vil hun sidde on top, ey" (han på en skammel, hun øverst på højttalertårnet) =================
function s19(t,T,i){const si=wtn(i,'sidder'),to=wtn(i,'top');flashBG(T,'#2c2236',540,1000);partyBokeh(T,51,12,.8);floorPlane(1700);push(T,i,1,1.05,540,1150);
 const pump=Math.max(0,Math.cos(TAU*((T)/BEAT)))**6;speaker(760,1720,1.0,T,pump);
 const sd=ease(T,si-.2,.25);X.save();X.translate(300,lerp(1200,1300,sd));rect(-90,330,180,30,'#6b4a2e');rect(-70,360,20,280,'#6b4a2e');rect(50,360,20,280,'#6b4a2e');
 limb([-60,300],[-120,600],60,DENIM,0);limb([60,300],[120,600],60,DENIM,0);guy(0,0,.75,T,{hL:[-120,330],hR:[120,330],mouth:'smile',red:redEye(T)});X.restore();
 const tk=ease(T,to-.25,.3);if(tk>0){const by=lerp(-200,1720-620,tk);X.save();X.translate(760,by);limb([-40,0],[-70,200],50,SKN,0);limb([40,0],[90,190],50,SKN,0);girl(0,-420*.62,.62,T,{hL:[-150,350],hR:[150,350],mouth:'smile',red:redEye(T)});X.restore();
  if(T>=to)sign(560,by+80,.8*pop(T,to,.25),'ON TOP',ORG,BLK,-.06)}}
// ================= 20: "Det kan vi gør', når vi er alen'" (PRIVAT-døren lukker) =================
function s20(t,T,i){const go=wtn(i,'gør'),al=wtn(i,'alen');flashBG(T,'#2a2026',540,1000);floorPlane(1700,'#1a1216');push(T,i,1,1.06,540,1150);
 const cl=ease(T,al-.25,.25);door(540,1700,1.05,1-cl,'#ff8a5a');sign(540+(-210+210*(1-.82*(1-cl)))*0,900,.8,'PRIVAT','#d8262f','#fff4e2',0);
 if(cl<1){X.save();X.globalAlpha=1-cl;crowdP(470,1560,.85,'#120e12',{rim:'#ff8a5a'});crowdP(620,1570,.8,'#120e12',{rim:'#ff8a5a'});X.restore()}
 if(cl>0){glow(540,1705,300,'#ff8a5a',.5*cl);rect(330,1696,420,10,`rgba(255,160,100,${.8*cl})`)}
 X.strokeStyle='#c9a24a';X.lineWidth=10;for(const px of[220,860]){rect(px-10,1450,20,260,'#c9a24a');circ(px,1440,18,'#e8c66a')}X.strokeStyle='#b0122a';X.lineWidth=22;X.beginPath();X.moveTo(220,1470);X.quadraticCurveTo(540,1600,860,1470);X.stroke()}
// ================= 21: "Men for nu, buk dig ned, lav en dig-daggerin'" (han bukker sig ned og leder under bordet; så dansetrinene) =================
function s21(t,T,i){const bu=wtn(i,'buk'),ne=wtn(i,'ned'),dd=wtn(i,'digdaggerin');const sw=eio(lin(T,dd-.25,dd+.05));
 X.save();X.translate(-W*sw,0);flashBG(T,'#1e1a22',540,1300);
 const duck=ease(T,bu-.2,.35);X.save();X.translate(0,-duck*260);rect(-160,500,W+320,80,'#4a3024');rect(60,580,40,1400,'#2a1c16');rect(980,580,40,1400,'#2a1c16');X.restore();floorPlane(1650,'#191419');
 guy(500,lerp(980,1240,duck),1.1,T,{hL:[-200,lerp(380,560,duck)],noArmR:1,mouth:'o',look:[.8,.6],tilt:.2*duck,red:redEye(T)});
 const bx=500+150*1.1,by=lerp(980,1240,duck)+70*1.1;limb([bx,by],[bx+120,by+200],66,TEE,-10);if(duck>.3)flashlightBeam(bx+150,by+220,-.15,760,170,duck);
 if(T>=ne){wetRing(860,1740,1.2,1);qmark(880,1520,.7*pop(T,ne+.1,.3),ORG,.2)}X.restore();
 if(sw>0){X.save();X.translate(W*(1-sw),0);flashBG(T,'#2a1e34',540,1200);discoBall(540,820+(1-ease(T,dd,.4))*-500,110,T);floorPlane(1100,'#1a1420');
  const steps=[[380,1600,-.3,1],[640,1500,.3,0],[420,1320,-.2,1],[700,1220,.4,0],[480,1080,0,1]];steps.forEach(([x,y,r,L],k)=>{const a=ease(T,dd+.05+k*.12,.15);if(a>0)footprint(x,y,.9,r,a,L);if(k&&a>0)arrowCurve(steps[k-1][0],steps[k-1][1]-60,x,y+60,a)});
  X.restore()}}
// ================= 22: "Stadig på, når de timer bli'r sene" (uret drejer til morgen, solen står op i vinduet) =================
function s22(t,T,i){const st=wtn(i,'stadig'),se=wtn(i,'sene');flashBG(T,'#2a2230',540,1000);partyBokeh(T,61,10,.9,200,1100);push(T,i,1,1.04,540,1000);
 const hrs=1+3.5*eio(lin(T,st,se+.2)),sun=ease(T,se-.3,.6);wallClock(300,960,190,hrs,T);sunriseWindow(790,960,380,520,sun);
 sign(300,700,.75*pop(T,st,.25),'STADIG PÅ',BLK,LIME,-.05);for(let k=0;k<6;k++){const b=Math.abs(Math.sin(T*PI/BEAT+k));crowdP(90+k*180,1560-b*30,.8,'#141018',{arms:.6+b*.4,rim:'#ff4f8b'})}}
// ================= 23: "Men eow, hvor min fucking drink hen', mand?" (han kigger ind i kameraet, blitzen går af = loop) =================
function s23(t,T,i){const fu=wtn(i,'fucking'),dr=wtn(i,'drink');flashBG(T,'#3a2c3a',540,950);partyBokeh(T,71,12,1,150,1100);
 const z=lerp(1,1.12,eio(lin(T,SCN[i],TOTAL)));X.save();zoomAt(540,950,z);const sp=ease(T,fu-.15,.25);
 guy(540,930,1.2,T,{shrug:sp*.8,hL:[lerp(-170,-380,sp),lerp(330,40,sp)],hR:[lerp(170,380,sp),lerp(330,40,sp)],bendL:lerp(30,-60,sp),bendR:lerp(30,-60,sp),mouth:sp>.5?'open':'flat',brow:.4*sp,look:[0,0],red:redEye(T)||T>dr});
 if(T>=dr){const g=ease(T,dr-.05,.2);X.save();X.globalAlpha=g;drink(880,880,.6,{ghost:1,ghostCol:'rgba(255,138,42,.95)'});X.restore();qmark(190,880,.75*pop(T,dr+.05,.3),ORG,-.2)}
 X.restore()}
function SHAKES(){const S=[];for(const i of[0,4])S.push([wtn(i,'anspændt'),6]);for(const i of[1,5])S.push([wtn(i,'drink'),5]);for(const i of[2,6])S.push([wtn(i,'fylder'),4],[wtn(i,'tandlægen'),6]);for(const i of[3,7])S.push([wtn(i,'fuck'),12],[wtn(i,'drink'),6]);
 S.push([wtn(8,'anspændt'),7],[wtn(9,'kommet'),4],[wtn(9,'halvtændt'),5],[wtn(10,'hader'),4],[wtn(10,'vent'),5],[wtn(11,'sid'),3],[wtn(11,'plads'),5],[wtn(12,'drink'),6],[wtn(12,'haft'),4],[wtn(13,'mas'),9],[wtn(13,'resten'),5],
  [wtn(14,'fest'),5],[wtn(14,'bragt'),8],[wtn(15,'booze'),4],[wtn(15,'masse'),6],[wtn(15,'saften'),5],[wtn(16,'mønt'),5],[wtn(16,'skylder'),8],[wtn(17,'hælder'),3],[wtn(17,'bayern'),7],[wtn(17,'mller'),8],[wtn(18,'hylder'),6],[wtn(18,'godt'),4],
  [wtn(19,'sidder'),4],[wtn(19,'top'),8],[wtn(20,'gør'),3],[wtn(20,'alen'),7],[wtn(21,'ned'),6],[wtn(21,'digdaggerin'),6],[wtn(22,'stadig'),4],[wtn(22,'sene'),5],[wtn(23,'fucking'),8]);
 return S.filter(([t])=>t<TOTAL-.5)}
