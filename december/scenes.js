// DECEMBER — scener. Én bogstavelig scene pr. linje; hver scene arver noget fra den forrige.
// Hver scene: fn(lt, t, i). lt = lokal tid på 2'ere, t = global tid på 2'ere, i = linjenummer.
// wt(i,'ord') = ordets tid, LS(i) = sceneskift, LE(i) = næste sceneskift.
const GY=1640;
const P5=(cx,cy,a,len,spr,w=12)=>{const px=-Math.sin(a)*w,py=Math.cos(a)*w,f=(d)=>[cx+Math.cos(a+d)*len,cy+Math.sin(a+d)*len];return[[cx-px,cy-py],f(-spr),f(0),f(spr),[cx+px,cy+py]]};
const lerpP=(A,B,k)=>A.map((p,j)=>[lerp(p[0],B[j][0],k),lerp(p[1],B[j][1],k)]);
const CN={
 spot:[[430,-40],[650,-40],[1060,1960],[540,1960],[20,1960]],
 band:[[-40,820],[1120,820],[1120,1640],[540,1640],[-40,1640]],
 diag:[[-40,600],[1120,945],[1120,1960],[352,1960],[-40,1130]],
 low:[[-40,860],[1120,860],[1120,1960],[540,1960],[-40,1960]],
 wide:[[-40,640],[1120,640],[1120,1960],[540,1960],[-40,1960]],
 right:[[1120,520],[1120,1960],[540,1960],[-40,1960],[-40,980]],
 full:[[-60,-60],[1140,-60],[1140,1980],[540,1980],[-60,1980]],
 rays:[[300,-40],[780,-40],[1120,1960],[540,1960],[-40,1960]],
 diagR:[[1120,560],[-40,940],[-40,1960],[728,1960],[1120,1100]],
 none:[[540,1960],[540,1960],[540,1960],[540,1960],[540,1960]],
 // lommelygten: keglen går ud fra hånden og fejer, til den finder tørklædet
 flash:t=>{const i=7,tF=wt(i,'find');let a=-.12+Math.sin((t-LS(i))*2.4)*.34;if(t>tF-.25)a=lerp(a,.5,eio(lin(t,tF-.25,tF)));return P5(378,1258,a,1500,.36,14)},
 // snekuglen: fra fuldt papir til en lys plet om kuglen i pausen
 globe:t=>lerpP(CN.full,[[330,560],[750,560],[1000,1800],[540,1900],[80,1800]],eio(lin(t,BR0+.1,BR0+.6)))};
const SNOWD=[.6,.35,.25,.3,1,1,1.1,.8,.3,.8,.35,1,1,.6,.3,.8,.9,.7,.6];
const BR0=wt(13,'dig')+.35; // pausen mellem versene (5ifty5ive -> S1)

// ---------- hjertets tilstand fra første linje (bruges igen i s1 og s16) ----------
const HX=540,HY=1180,HS=620;
function heartAt(t,o={}){const i=0,tK=wt(i,'kniv'),tH=wt(i,'hjerte'),tS=wt(i,'smerte');
 const pulse=1+.07*Math.exp(-Math.max(0,t-tH)*6)*(t>=tH?1:0),b=FIN.bounce(t,BEAT,.035);
 const crack=o.crack??lin(t,tH,tS+.15),drip=o.drip??(t>tS?t-tS:0);
 X.save();X.translate(o.x??HX,o.y??HY);X.scale(b.sx*pulse*(o.k??1),b.sy*pulse*(o.k??1));
 iceHeart(0,0,o.s??HS,t,{crack,frost:o.frost||0,stab:[70,-110],drip});
 // istappen: flyver ind på "kniv" og sidder fast
 if(o.ice!==0&&t>=tK-.12){const k=eo(lin(t,tK-.12,tK)),d=(1-k)*900,a=Math.atan2(-1,1.25),vib=t>tK?Math.sin((t-tK)*60)*8*Math.exp(-(t-tK)*6):0;
  const tx=70+Math.cos(PI+a)*-0,ty=-110,bx=tx+Math.cos(a)*560,by=ty+Math.sin(a)*560;
  X.save();X.translate(-Math.cos(a)*-d,-Math.sin(a)*-d);X.rotate(vib*.002);icicle(bx,by,tx-28,ty+22,110);X.restore()}
 X.restore()}

// ---------- 0: "Du stak en kniv i mit hjerte, jeg kan mærke smerte" ----------
function s0(lt,t,i){lampHead();
 const k=lin(t,.04,.3),y=HY-(1-eo(k))*1700;if(k<=0)return;
 heartAt(t,{y,k:1})}

// ---------- 1: "Der ikke nogen piller bag trammer det nok det væreste" ----------
function s1(lt,t,i){const tB=wt(i,'bag'),tT=wt(i,'trammer'),tV=wt(i,'væreste');
 heartAt(t);
 for(let j=0;j<7;j++){const x=150+j*130,t0=tB-.2+j*.045,k=eo(lin(t,t0,t0+.16));if(k<=0)continue;const dy=(1-k)*-1100;
  fillP([[x-17,760+dy],[x+17,760+dy],[x+17,1660+dy],[x-17,1660+dy]],INK,300+j,true,.4);X.fillStyle='rgba(255,255,255,.18)';X.fillRect(x-9,760+dy,5,900)}
 const kc=eo(lin(t,tT-.08,tT+.08));if(kc>0)[880,1560].forEach((y,j)=>{const x0=lerp(-1100,110,kc);fillP([[x0,y-16],[x0+860,y-16],[x0+860,y+16],[x0,y+16]],INK,320+j,true,.4)});
 if(t>=tV-.12){const k=backO(lin(t,tV-.12,tV));X.save();X.translate(540,1560);X.rotate(Math.sin((t-tV)*14)*.18*Math.exp(-(t-tV)*3));padlock(0,-(1-k)*500+70,.95);X.restore()}}

// ---------- 2: "Jeg skriver tekster til murders, ikk til din kæreste" ----------
function s2(lt,t,i){const T0=LS(i),tJ=wt(i,'jeg'),tM=wt(i,'murders'),tI=wt(i,'ikk'),tK=wt(i,'kæreste');
 // tremmerne lægger sig ned og bliver til notesbogens linjer
 const m=eio(lin(t,T0,T0+.32));
 if(m<1){X.save();X.globalAlpha=1-m;for(let j=0;j<7;j++){const x=150+j*130;X.save();X.translate(lerp(x,540,m),lerp(1210,900+j*64,m));X.rotate(m*PI/2);fillP([[-17,-450],[17,-450],[17,450],[-17,450]],INK,300+j,false,.4);X.restore()}X.restore()}
 const ap=eo(lin(t,T0+.1,T0+.4));if(ap<=0)return;
 X.save();X.globalAlpha=ap;const tip=notebook(540,1240,780,900,-.04,lin(t,tJ,tM+.35)*4+lin(t,tI,tK)*1.2,t);X.restore();
 if(tip&&t<tK+.2)penHand(tip[0],tip[1],.9);
 if(t>=tI-.25){const k=eo(lin(t,tI-.25,tI)),sp=eo(lin(t,tK,tK+.4));envelope(lerp(1400,780,k),1470,.95,.12,sp)}}

// ---------- 3: "Men det her er til kvinden der lærte mig det sværeste" ----------
function s3(lt,t,i){const T0=LS(i),tK=wt(i,'kvinden'),tS=wt(i,'sværeste');lampHead();
 // væggen: et svagt tapet-mønster i lyset
 X.save();X.globalAlpha=.12;X.fillStyle=HTD;X.fillRect(0,700,W,1000);X.restore();
 const kd=eo(lin(t,tK-.2,tK)),sw=t>tK?.32*Math.exp(-(t-tK)*2.2)*Math.cos((t-tK)*8):0;
 if(kd>0)portrait(540,1020-(1-kd)*1300,.95,sw);
 // den lille dreng; stenen lander i armene på "sværeste"
 const ks=lin(t,tS-.22,tS),hit=t>tS?Math.exp(-(t-tS)*3):0,sag=t>tS?.5:0;
 const draw=()=>fig(560,GY+20,.62,{hat:'hood',dir:-1,armF:t>tS-.4?1.15:.2,elF:t>tS-.4?.9:.1,armB:t>tS-.4?1.0:-.1,elB:.9,lean:t>tS?.1+hit*.15:0,knF:sag,knB:sag,legF:sag*-.5,legB:sag*-.4,seed:330});
 castShadow(draw,GY+20,.5,.08,.6);draw();
 if(ks>0)stone(560-74*.62,lerp(700,GY+20-300*.62+(t>tS?40*.62:0),ks*ks),.75)}

// ---------- 4: "Der ikk nogen herude som elsker dig" ----------
function s4(lt,t,i){const T0=LS(i),tE=wt(i,'elsker');
 lampPost(1010,GY,980,-1);
 X.fillStyle=ICE2;X.fillRect(0,GY,W,6);
 const x=lerp(180,520,lin(t,T0,LE(i))),ph=(t-T0)*7;
 for(let fx=120;fx<x-40;fx+=46){X.fillStyle='rgba(40,55,75,.55)';X.beginPath();X.ellipse(fx,GY+18+((fx/46)%2?8:-6),14,5,0,0,TAU);X.fill()}
 const draw=()=>fig(x,GY,.82,{hat:'hood',ph,seed:340,lean:.05});castShadow(draw,GY);draw();
 // ånden bliver til et hjerte, der går i opløsning i kulden
 if(t>=tE-.05){const a=lin(t,tE-.05,tE+.25)*(1-lin(t,tE+.5,tE+1.1)),gy=lin(t,tE,tE+1.1);X.save();X.globalAlpha=a;HTS.setTransform(new DOMMatrix().translate(0,-(t*60)%192));X.fillStyle=HTS;
  heartPath(x+120,GY-.82*520-40-gy*120,150+gy*60);X.fill();X.globalAlpha=a*.5;X.fillStyle=SNOW;heartPath(x+120,GY-.82*520-40-gy*120,150+gy*60);X.fill();X.restore()}}

// ---------- 5: "Jeg ved godt gaden den har knækket mig" ----------
function s5(lt,t,i){const tG=wt(i,'gaden'),tK=wt(i,'knækket');
 X.fillStyle=ICE2;X.fillRect(0,GY,W,6);
 const kp=backO(lin(t,tG-.15,tG));if(kp>0){X.save();X.translate(300,GY);X.scale(1,kp);X.translate(-300,-GY);streetSign(300,GY,'GADEN',eo(lin(t,tK,tK+.4)));X.restore()}
 // revnen i isen
 const kc=lin(t,tK,tK+.3);if(kc>0){const P=[[300,GY+3],[380,GY-8],[450,GY+10],[560,GY-6],[650,GY+12],[760,GY-4],[860,GY+9],[1100,GY-2]];X.strokeStyle=INK;X.lineWidth=10;X.lineJoin='round';X.beginPath();X.moveTo(...P[0]);
  const n=kc*(P.length-1);for(let k=1;k<=Math.ceil(n);k++){const f=Math.min(1,n-k+1);X.lineTo(lerp(P[k-1][0],P[k][0],f),lerp(P[k-1][1],P[k][1],f))}X.stroke()}
 const kn=eo(lin(t,tK+.08,tK+.3));
 const draw=()=>fig(700,GY,.82,{hat:'hood',dir:-1,seed:340,lean:kn*.35,legF:kn*-1.5,knF:kn*1.7,legB:kn*.2,knB:kn*1.6,armF:kn*.5,armB:kn*.3});
 X.save();X.translate(0,kn*.82*150);castShadow(draw,GY);draw();X.restore()}

// ---------- 6: "Og vi varm selv når det vinter" ----------
function s6(lt,t,i){const T0=LS(i),tV=wt(i,'varm'),tW=wt(i,'vinter');
 X.fillStyle=ICE2;X.fillRect(0,GY,W,6);
 const fl=1+.5*Math.exp(-Math.max(0,t-tV)*3)*(t>tV?1:0)-(t>tW?.3*Math.exp(-(t-tW)*4):0);
 campfire(790,GY,fl,t);
 const sitG=(x,hat,sd)=>fig(x,GY+.8*228,.8,{hat,sit:1,legF:-1.5,knF:.25,legB:-1.4,knB:.35,armF:.9,elF:.9,armB:.7,elB:.9,seed:sd});
 const draw=()=>{sitG(360,'hood',360);sitG(520,'bun',370)};
 castShadow(draw,GY,.5,.06,.5);draw();
 // det røde tæppe lægger sig over begges skuldre
 const kb=backO(lin(t,tV-.18,tV));if(kb>0){const dy=(1-kb)*-700;X.save();X.translate(0,dy);
  const BL=[[266,GY-34],[256,1600],[262,1520],[282,1466],[312,1438],[348,1426],[392,1434],[438,1456],[478,1436],[524,1424],[572,1436],[604,1470],[618,1530],[626,1610],[632,GY-36],[560,GY-26],[480,GY-38],[400,GY-24],[330,GY-36]];
  fillP(BL,RED,380,true,1.2);
  X.save();rp(BL,380,1.2);X.clip();X.fillStyle='rgba(158,39,30,.55)';for(const x of [300,372,452,532,604])X.fillRect(x,1400,16,400);for(const y of [1498,1574,1650])X.fillRect(240,y,420,14);
  X.fillStyle='rgba(243,246,248,.28)';for(const x of [328,408,488,568])X.fillRect(x,1400,5,400);
  X.strokeStyle='rgba(110,24,18,.6)';X.lineWidth=6;X.beginPath();X.moveTo(438,1458);X.quadraticCurveTo(452,1560,444,GY-36);X.moveTo(300,1480);X.quadraticCurveTo(296,1560,312,GY-40);X.moveTo(590,1490);X.quadraticCurveTo(596,1580,588,GY-34);X.stroke();X.restore();
  X.strokeStyle=RED2;X.lineWidth=4;for(let x=272;x<628;x+=14){const yb=GY-31+Math.sin(x*.09)*6;X.beginPath();X.moveTo(x,yb);X.lineTo(x+2,yb+16);X.stroke()}
  X.restore()}
 // vinter-vindstød: vandrette snestriber
 if(t>tW-.05){const g=lin(t,tW-.05,tW+.1)*(1-lin(t,tW+.6,LE(i)));X.strokeStyle=`rgba(243,246,248,${.85*g})`;X.lineWidth=5;for(let j=0;j<26;j++){const r=R(j*7+STEP%3),y=700+r()*1200,x=((t-tW)*2600+r()*1400)%1500-200;X.beginPath();X.moveTo(x,y);X.lineTo(x-160-r()*120,y+24);X.stroke()}}}

// ---------- 7: "Vent dig leder efter tchicka, kan ikke find dig" ----------
function s7(lt,t,i){const tF=wt(i,'find');
 X.fillStyle=ICE2;X.save();rp(coneNow,95,1.4);X.clip();X.fillRect(0,GY,W,6);
 for(let fx=380;fx<840;fx+=44){X.fillStyle='rgba(40,55,75,.6)';X.beginPath();X.ellipse(fx,GY+16+((fx/44)%2?8:-6),14,5,0,0,TAU);X.fill()}
 scarf(860,GY-4,1.15,-.12,t,1);X.restore();
 const draw=()=>fig(250,GY,.85,{hat:'hood',armF:1.55,elF:0,armB:.2,seed:370,col:'#34445a'});draw();
 X.save();X.translate(330,1258);X.rotate(.05);fillP([[-22,-16],[40,-18],[40,18],[-22,16]],'#46586f',390,false,.3);X.fillStyle='rgba(255,244,214,.95)';X.fillRect(36,-14,8,28);X.restore();
 if(t>=tF){const k=lin(t,tF,tF+.25);X.save();X.globalAlpha=(1-k)*.9;X.strokeStyle=RED;X.lineWidth=8;X.beginPath();X.arc(860,GY-10,140+k*160,0,TAU);X.stroke();X.restore()}}

// ---------- 8: "Tankerne kør jeg vil ikke mist dig, mist dig" ----------
function s8(lt,t,i){const T0=LS(i),tK=wt(i,'kør'),L=LINES[i].w,tM1=L[5][1],tM2=L[7][1];
 const sx=(1-eo(lin(t,T0,T0+.3)))*900;X.save();X.translate(sx,0);
 X.fillStyle=INK;cut(1,{b:10,x:10,y:8});FIN.rp(X,HEADP,1.6,700+STEP%3);X.fill();cut(0);
 X.fillStyle=CREAM;X.beginPath();X.ellipse(830,1320,16,9,0,0,TAU);X.fill();
 // tankebanen: en rundkørsel inde i hovedet, bilen kører rundt
 const cx=590,cy=1380;X.strokeStyle='#5d6b7a';X.lineWidth=46;X.beginPath();X.ellipse(cx,cy,230,130,0,0,TAU);X.stroke();X.strokeStyle=CREAM;X.lineWidth=4;X.setLineDash([22,18]);X.beginPath();X.ellipse(cx,cy,230,130,0,0,TAU);X.stroke();X.setLineDash([]);
 const a=(Math.max(0,t-tK))*4.2-1.2;carTop(cx+Math.cos(a)*230,cy+Math.sin(a)*130,a+PI/2,.36,true);
 // minde: det røde tørklæde, der blæser væk som sne på "mist"
 const d=lin(t,tM1,tM1+.5);if(d<1){X.save();X.globalAlpha=1-d;scarf(620,1130,.5,-.1,t,0);X.restore()}
 if(d>0){X.fillStyle=RED;for(let j=0;j<40;j++){const r=R(j*11+3),age=cl((t-tM1)*1.4-r()*.3);if(age<=0||age>=1)continue;X.globalAlpha=1-age;X.beginPath();X.arc(560+r()*160+age*500,1120+(r()-.5)*60-age*300,5,0,TAU);X.fill()}X.globalAlpha=1}
 if(t>tM2){X.fillStyle=SNOW;for(let j=0;j<60;j++){const r=R(j*13+7),age=cl((t-tM2)*1.6-r()*.4);if(age<=0||age>=1)continue;X.globalAlpha=1-age;X.beginPath();X.arc(300+r()*120-age*200,1050+r()*600-age*200,4+r()*5,0,TAU);X.fill()}X.globalAlpha=1}
 X.restore()}

// ---------- snebolde: kast fra en kaster til et mål med bue ----------
function throwShot(t,tr,from,to,h=260,dur=.34){const k=lin(t,tr,tr+dur);if(k<=0||k>=1)return false;snowball(lerp(from[0],to[0],k),lerp(from[1],to[1],k)-Math.sin(k*PI)*h,22);return true}
const MISS=[[760,880,1],[1010,1350,2],[700,1440,3],[960,820,4],[1030,1060,5],[690,1180,6]];
function wall(x0){fillP([[x0,760],[1140,760],[1140,GY+4],[x0,GY+4]],'#cfd6da',350,true,.6);X.strokeStyle='#aab4bc';X.lineWidth=4;
 for(let y=800;y<GY;y+=70){X.beginPath();X.moveTo(x0,y);X.lineTo(1140,y);X.stroke();for(let x=x0+((y/70)%2?40:0);x<1140;x+=120){X.beginPath();X.moveTo(x,y);X.lineTo(x,y+70);X.stroke()}}}

// ---------- 9: "Shooter hele holdet ved ikke hvor han sigter" ----------
function s9(lt,t,i){const L=LINES[i].w,tS=L[0][1],tH=L[2][1],tV=L[3][1],tG=L[7][1];
 wall(660);target(880,1150,150,false);
 const TH=[[0,tS],[1,tH],[2,tV],[0,tG]];const xs=[110,250,390];
 xs.forEach((x,j)=>{let p=0;TH.forEach(([w,tt])=>{if(w===j&&t>tt-.3&&t<tt+.2)p=lin(t,tt-.3,tt+.12)});thrower(x,GY,.62,p,{hat:j===1?'hood':'cap',seed:600+j*10})});
 TH.forEach(([w,tt],n)=>{const m=MISS[n],tr=tt-.05;throwShot(t,tr,[xs[w]+50,GY-.62*560],[m[0],m[1]],300);if(t>=tr+.34)splat(m[0],m[1],46,m[2])})}

// ---------- 10: "Ved ikke hvor han sigter" (tæt på skiven, sidste bold rammer linsen) ----------
function s10(lt,t,i){const T0=LS(i),tS=wt(i,'sigter');
 wall(-60);target(540,1250,330,false);
 MISS.forEach(([x,y,s],n)=>{const tt=T0+.05+n*.12;if(t>tt)splat(540+(x-880)*2.1,1250+(y-1150)*2.1,80,s)});
 if(t>=tS-.25){const k=lin(t,tS-.25,tS);if(k<1)snowball(540,1100,lerp(20,700,k*k*k));else lensSplat(t-tS,0)}}
function lensSplat(age,slide){const y=slide*2200;X.save();X.translate(0,y);const P=[];for(let j=0;j<26;j++){const r=R(j*17+3)(),a=j/26*TAU,rr=(j%2?560:820)+r*260;P.push([540+Math.cos(a)*rr,1150+Math.sin(a)*rr*1.3])}
 // skygge (papirklip) + selve sneen
 X.save();X.translate(18,24);X.fillStyle='rgba(28,38,54,.38)';FIN.rp(X,P,6,77);X.fill();X.restore();
 X.fillStyle=SNOW;FIN.rp(X,P,6,77);X.fill();
 // sprøjt rundt om kanten
 for(let j=0;j<18;j++){const r=R(j*31+7),a=r()*TAU,d=900+r()*380,x=540+Math.cos(a)*d,yy=1150+Math.sin(a)*d*1.25,rr=18+r()*40;
  X.fillStyle='rgba(28,38,54,.3)';X.beginPath();X.arc(x+6,yy+8,rr,0,TAU);X.fill();X.fillStyle=SNOW;X.beginPath();X.arc(x,yy,rr,0,TAU);X.fill()}
 // indre skygge: blød gradient mod kanten + svage klumper og iskrystaller
 X.save();FIN.rp(X,P,6,77);X.clip();const g=X.createRadialGradient(560,1180,60,540,1150,1250);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.55,'rgba(184,212,224,.18)');g.addColorStop(1,'rgba(127,163,182,.55)');X.fillStyle=g;X.fillRect(-200,-200,W+400,H+400);
 for(let j=0;j<22;j++){const r=R(j*13+5),a=r()*TAU,d=r()*760,x=540+Math.cos(a)*d,yy=1150+Math.sin(a)*d*1.25,rr=60+r()*120;
  X.fillStyle='rgba(127,163,182,.16)';X.beginPath();X.arc(x+rr*.1,yy+rr*.12,rr,0,TAU);X.fill();X.fillStyle='rgba(246,249,251,.75)';X.beginPath();X.arc(x-rr*.05,yy-rr*.06,rr*.93,0,TAU);X.fill()}
 for(let j=0;j<90;j++){const r=R(j*3+11);X.fillStyle=`rgba(77,111,130,${.15+r()*.25})`;X.beginPath();X.arc(r()*W,200+r()*1900,2+r()*4,0,TAU);X.fill()}X.restore();
 for(let j=0;j<6;j++){const r=R(j*5+1),x=200+r()*700,l=age*600*r();X.fillStyle=SNOW;X.fillRect(x,1700,30,l);X.beginPath();X.arc(x+15,1700+l,15,0,TAU);X.fill()}X.restore()}

// ---------- 11: "Ja min shooters i holdet, ved ikk hvor de sigter" ----------
function s11(lt,t,i){const T0=LS(i),tS=wt(i,'sigter');
 X.fillStyle=ICE2;X.fillRect(0,GY,W,6);
 const xs=[90,250,420,640,830];xs.forEach((x,j)=>{const p=((t-T0)*1.6+j*.37)%1;thrower(x,GY,.55,p,{hat:j%2?'hood':'cap',dir:j<3?1:-1,seed:620+j*10})});
 for(let n=0;n<10;n++){const r=R(n*19+4),per=.9,tt=T0+(n*.23)%per+Math.floor((t-T0-(n*.23)%per)/per)*per;const fx=xs[n%5],dir=n%5<3?1:-1;throwShot(t,tt,[fx+dir*40,GY-320],[fx+dir*(300+r()*400),700+r()*500],220+r()*200,.4)}
 if(t>tS-.1){const k=t-tS;for(let n=0;n<26;n++){const r=R(n*23+9),y=-60+(k*1700+r()*600)%2100-r()*500;if(y>-40&&y<GY)snowball(r()*W,y,14+r()*16)}}
 if(t<T0+.4)lensSplat(.8+(t-T0),eio(lin(t,T0,T0+.38)))}

// ---------- 12: "Jeg vil ikk mist dig" ----------
function s12(lt,t,i){const T0=LS(i),tM=wt(i,'mist');
 const u=lin(t,T0,LE(i)+.2),sx=lerp(1300,-400,u),sy=1180-Math.sin(u*PI)*160+Math.sin(t*7)*20;scarf(sx,sy,1.25,-.2+Math.sin(t*5)*.1,t,0);
 // hånden der rækker ud (åben -> knyttet, griber forbi)
 const cl_=eo(lin(t,tM-.06,tM+.06)),reach=eo(lin(t,T0,tM));X.save();X.translate(lerp(1100,700,reach),lerp(1900,1420,reach));X.rotate(-.75);
 fillP([[-60,0],[60,0],[70,620],[-70,620]],INK,700,true,.6);X.fillStyle=INK;X.beginPath();X.ellipse(0,-20,78,96,0,0,TAU);X.fill();
 for(let f=0;f<4;f++){const fx=-54+f*36,len=lerp(130,40,cl_);X.save();X.translate(fx,-90);X.rotate((f-1.5)*.08);rp([[-15,0],[15,0],[14,-len],[0,-len-12],[-14,-len]],710+f,.5);X.fill();X.restore()}
 X.save();X.translate(70,-30);X.rotate(lerp(.9,.2,cl_));rp([[-14,0],[14,0],[12,-100],[-12,-100]],720,.5);X.fill();X.restore();X.restore()}

// ---------- 13: "Tankerne kør jeg vil ikke mist dig" + pausen: det hele er inde i en snekugle ----------
function roundabout(t,i,sc){const tK=wt(i,'kør'),tM=wt(i,'mist');X.save();X.scale(sc,sc);
 X.strokeStyle='#9aa8b4';X.lineWidth=70;X.beginPath();X.arc(0,0,330,0,TAU);X.stroke();X.strokeStyle=CREAM;X.lineWidth=5;X.setLineDash([26,20]);X.beginPath();X.arc(0,0,330,0,TAU);X.stroke();X.setLineDash([]);
 X.fillStyle='#c5ced4';X.beginPath();X.arc(0,0,240,0,TAU);X.fill();pine(0,60,260,1,880,INK);
 const a=Math.max(0,t-LS(i))*2.6;let x=Math.cos(a)*330,y=Math.sin(a)*330,ro=a+PI/2;
 if(t>tM){const e=(t-tM);const a0=(tM-LS(i))*2.6;x=Math.cos(a0)*330+Math.cos(a0+PI/2)*e*1400;y=Math.sin(a0)*330+Math.sin(a0+PI/2)*e*1400;ro=a0+PI/2}
 carTop(x,y,ro,.6,true);X.restore()}
function s13(lt,t,i){const T0=LS(i);
 const z=eio(lin(t,BR0,BR0+.6));
 if(z<1){X.save();X.translate(540,1250);roundabout(t,i,1);X.restore()}
 if(z>0){// pausen: zoom ud til snekuglen; hænder ryster den på taktslagene
  let sh=0;for(const b of BEATS){if(b>BR0+.8&&b<LE(i)-.3&&t>=b){const e=t-b;sh=Math.sin(e*30)*44*Math.exp(-e*5)}}
  const r=lerp(1500,300,z);X.save();X.translate(540+sh,lerp(1250,1160,z));
  snowGlobe(0,0,r,t+sh*.01,R_=>{X.save();X.translate(0,r*.1);roundabout(t,i,R_/1500*1.3);X.restore()});X.restore()}}

// ---------- 14: "Benægter det her er ikke sandheden jeg nægter" ----------
function s14(lt,t,i){const tB=wt(i,'benægter'),tS=wt(i,'sandheden'),tN=wt(i,'nægter');
 const k=eo(lin(t,tB-.25,tB)),bump=t>tS?1+.06*Math.exp(-(t-tS)*7):1;docSheet(lerp(-500,540,k),1235,.95*bump,lerp(-.5,-.04,k),'SANDHEDEN');
 if(t>=tN-.1){const ks=lin(t,tN-.1,tN);stamp(560,1250,lerp(1.8,1,eo(ks)),-.18,'NÆGTET')}}

// ---------- 15: "Hvordan er det held hvis jeg rammer selv når jeg sigter" ----------
function clover(x,y,s){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=INK;for(let j=0;j<4;j++){X.save();X.rotate(j*PI/2+.4);heartPath(0,-46,90);X.fill();X.restore()}X.strokeStyle=INK;X.lineWidth=10;X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(20,80,-10,140);X.stroke();X.restore()}
function s15(lt,t,i){const tH=wt(i,'held'),tR=wt(i,'rammer'),tS=wt(i,'sigter');
 wall(600);const hit=t>=tS;target(820,1150,170,hit);
 if(hit){const e=t-tS;X.strokeStyle=`rgba(212,57,43,${Math.max(0,1-e*1.5)})`;X.lineWidth=8;for(let r=1;r<4;r++){X.beginPath();X.arc(820,1150,30+e*260*r,0,TAU);X.stroke()}splat(820,1150,40,9)}
 const kc=backO(lin(t,tH-.12,tH));if(kc>0&&t<tR+.2)clover(380,1000,kc*.9*(1-lin(t,tR,tR+.2)));
 thrower(250,GY,.66,lin(t,tR-.3,tR+.12),{hat:'cap',seed:600});
 throwShot(t,tR+.05,[300,GY-.66*560],[820,1150],180,tS-tR-.05)}

// ---------- 16: "Hun siger jeg sværger mit hjerte det koldere end december" ----------
function s16(lt,t,i){const T0=LS(i),tH=wt(i,'hjerte'),tK=wt(i,'koldere'),tD=wt(i,'december');lampHead();
 const k=eo(lin(t,T0,T0+.3)),y=HY-(1-k)*1500,pulse=t>tH?1+.08*Math.exp(-(t-tH)*6):1;
 heartAt(t,{y,crack:1,drip:t>tK?0:.4+(t-T0),ice:0,frost:eio(lin(t,tK,tD+.15)),k:pulse});
 if(t>tD){const e=t-tD;X.save();X.globalAlpha=Math.max(0,.5-e);X.fillStyle=SNOW;X.fillRect(0,0,W,H);X.restore()}}

// ---------- 17: "Så fortæl mig hvem er det du forvæksler, remember" ----------
function s17(lt,t,i){const tH=wt(i,'hvem'),tF=wt(i,'forvæksler'),tR=wt(i,'remember');
 X.fillStyle=ICE2;X.fillRect(0,GY,W,6);
 // to ens figurer bytter plads (som et snydespil)
 let sw=0;for(let n=0;n<3;n++){const a=tF-.1+n*.2;sw+=eio(lin(t,a,a+.16))}const f=(sw%2),xa=lerp(380,700,eio(f)),xb=lerp(700,380,eio(f));
 const dA=()=>fig(xa,GY,.8,{hat:'hood',seed:390,lean:Math.sin(sw*PI)*.1}),dB=()=>fig(xb,GY,.8,{hat:'hood',dir:-1,seed:390,lean:-Math.sin(sw*PI)*.1});
 castShadow(()=>{dA();dB()},GY);dA();dB();
 if(t>=tH&&t<tR){const k=backO(lin(t,tH,tH+.15));X.fillStyle=RED;X.font=`${Math.round(150*k)}px Anton`;X.textAlign='center';X.fillText('?',xa,GY-.8*640);X.fillText('?',xb,GY-.8*640)}
 if(t>=tR-.05){const e=t-tR;if(e<.12){X.fillStyle='rgba(255,255,255,.85)';X.fillRect(0,0,W,H)}
  const k=eo(lin(t,tR,tR+.25));polaroid(540,lerp(2300,1200,k),.95,-.08+(1-k)*.4,()=>{fig(-70,200,.5,{hat:'hood',seed:390,col:'#0a0d12'});fig(70,200,.5,{hat:'bun',dir:-1,seed:395,col:'#0a0d12'});X.fillStyle=RED;heartPath(0,-120,60);X.fill()})}}

// ---------- 18: "Husker tilbage den gang i november" + outro (DECEMBER) + loop tilbage til start ----------
function s18(lt,t,i){const T0=LS(i),tN=wt(i,'november');lampHead();
 const ki=eo(lin(t,T0,T0+.3)),o=eio(lin(t,OUTRO,OUTRO+.45)),lf=lin(t,TOTAL-.7,TOTAL-.12);
 const cy=lerp(1250,960,o)+(1-ki)*-1400+lf*lf*1700,s=lerp(1,.7,o);
 // siderne bladres et år tilbage og lander på NOVEMBER; i outroen rives november af -> DECEMBER
 const SEQ=['DECEMBER','NOVEMBER','OKTOBER','SEPTEMBER','AUGUST','JULI','JUNI','MAJ','APRIL','MARTS','FEBRUAR','JANUAR','DECEMBER','NOVEMBER'];
 const fl=lin(t,T0+.2,tN-.05)*(SEQ.length-1),ix=Math.min(SEQ.length-1,Math.floor(fl)),fk=fl%1;
 const cur=t>=OUTRO+.1?'DECEMBER':SEQ[Math.min(SEQ.length-1,ix+(fk>0&&ix<SEQ.length-1?1:0))];
 calendar(540,cy,s,t,cur,ix<SEQ.length-1&&fk>0?{k:fk,from:SEQ[ix],red:false}:null,cur==='DECEMBER'&&t>=OUTRO);
 if(t>=OUTRO+.1&&t<OUTRO+.7){const e=(t-OUTRO-.1)/.6;X.save();X.translate(540+e*500,cy+e*e*900);X.rotate(e*1.4);X.scale(s,s);calPage(520,600,'NOVEMBER',false);X.restore()}}

// ---------- drop-shake: [tid, styrke] ----------
function SHAKES(){const w=(i,s,d=0)=>wt(i,s)+d;return [
 [.3,6],[w(0,'kniv'),13],[w(0,'smerte'),5],
 [w(1,'trammer',.05),9],[w(1,'væreste'),13],
 [w(2,'kæreste'),8],[w(3,'kvinden'),6],[w(3,'sværeste'),13],
 [w(5,'knækket'),14],[w(6,'varm'),5],[w(6,'vinter'),9],
 [w(7,'find'),6],[w(8,'mist'),5],
 [w(9,'shooter',.3),4],[w(9,'sigter',.3),7],[w(10,'sigter'),15],[w(11,'sigter'),12],[w(12,'mist'),7],[w(13,'mist'),6],
 [w(14,'nægter'),14],[w(15,'held'),4],[w(15,'sigter'),15],[w(16,'hun',.3),6],[w(16,'december'),14],[w(17,'remember'),9],[w(18,'november'),8],[OUTRO+.3,5]]}
