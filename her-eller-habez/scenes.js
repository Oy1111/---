// OVERVÅGNING – scener til "HerEllerHabez". Én scene pr. linje. Hver scene tegnes to gange: PASS 0 (feedet, farves CCTV/termisk bagefter)
// og PASS 1 (rødt accent oven på: sporingsrammer, stempler, politilys). B(()=>…) = kun feed, A(()=>…) = kun accent.
const bg=c_=>rect(-300,-300,W+600,H+600,c_);
const pk=(gt,t0,d=.18)=>cl((gt-t0+d)/d);// 0..1 op til ordet
const fade=(gt,t0,t1)=>1-lin(gt,t0,t1);
const fmtN=n=>String(Math.floor(n)).replace(/\B(?=(\d{3})+(?!\d))/g,'.');

// ---------- L0 / L17-fliser: to feeds – HER (hjørnet) | HABEZ (arresten) ----------
function s0(lt,gt,i){const her=wt(i,'her'),hab=wt(i,'habez'),fin=wt(i,'finde');
 B(()=>{bg('#060606');
  // venstre feed: gadehjørne
  X.save();X.beginPath();X.rect(0,0,536,H);X.clip();
  brickWall(-20,560,600,980,'#3a3a3a');door(330,1540,170,330,0,.75);glow(415,1400,260,'#ffffff',.25);ground(1540,'#2c2c2c','#141414');
  streetLamp(60,1560,900,1);pool(300,1640,300,70,.35);
  const look=pk(gt,fin,.25);fig(250,1700,1.12,{tone:'#4a4a4a',aL:.12,eL:.05,aR:.12,eR:.05,headDy:-6*look});
  txt('KAM 01 · HER',268,1800,40,'#e8f2e8');X.restore();
  // højre feed: arresten
  X.save();X.beginPath();X.rect(544,0,536,H);X.clip();
  rect(544,0,536,H,'#4a4a4a');rect(544,1480,536,500,'#2e2e2e');rect(640,640,140,110,'#1a1a1a');cellBars(640,640,140,110,1);
  rect(600,1300,320,40,'#6a6a6a');rect(600,1340,320,140,'#3a3a3a');ell(960,1500,50,30,'#bdbdbd');rect(935,1440,50,60,'#a8a8a8');
  glow(710,700,300,'#ffffff',.18);
  const k=lin(gt,hab-.12,hab+.04);if(k>0)cellBars(544,300,536,1500,k);
  txt('KAM 02 · HABEZ',812,1800,40,'#e8f2e8');X.restore();
  rect(536,0,8,H,'#000')});
 A(()=>{const kh=pk(gt,her,.22),kf=pk(gt,fin,.2);
  if(kf<=0)track(250,1320,300,780,kh,'MÅL 01',{a:1});
  else track(250,1180,230,330,kf,'MÅL FUNDET',{lock:1,t:gt,cross:1});
  track(812,1080,470,1000,pk(gt,hab,.2),'HABEZ',{a:fade(gt,hab+1.6,hab+2.1)})})}

// ---------- L1 / L12: hånd-til-hånd ved opgangen ----------
function deal(lt,gt,i,o={}){const sv=wt(i,'servicerer'),dm=wt(i,'dem'),cc=wt(i,'coca');const reach=eio(lin(gt,sv-.3,sv+.25)),sw=gt>=dm;
 const content=()=>{B(()=>{bg('#080808');brickWall(-20,420,1120,1260,'#383838');door(130,1640,230,520,.25,.85);glow(245,1300,360,'#ffffff',.22);rr2(400,1140,60,100,6,'#6a6a6a');circ(430,1170,10,'#bdbdbd');
   ground(1640,'#2a2a2a','#111');lamp(780,0,560,.03*Math.sin(lt*2));pool(560,1760,420,80,.3)});
  const a=lerp(.15,1.25,reach),bob=Math.sin(lt*3)*4;
  B(()=>{const hc=fig(800,1760,1.2,{side:1,dir:-1,cap:1,tone:'#6a6a6a',pant:'#4a4a4a',aL:a,eL:.15,aR:.25,eR:.3}),hh=fig(330,1750,1.22,{side:1,dir:1,tone:'#454545',aL:a,eL:.2,aR:.2,eR:.3});DEALP[i]={hh,hc}});
  const P=DEALP[i]||{hh:{f:[560,1180]},hc:{f:[560,1180]}};
  B(()=>{const pb=sw?P.hc.f:P.hh.f,pc=sw?P.hh.f:P.hc.f;baggie(pb[0],pb[1]-10,.55,.2);cash(pc[0],pc[1]-8,.5,-.2,{n:2})});
  return P};
 const r=content();
 const bp=(gt>=dm?r.hc.f:r.hh.f)||[560,1180];
 if(o.ghost){B(()=>{X.save();X.globalAlpha=.32*lin(gt,wt(i,'samme')-.1,wt(i,'samme')+.1);X.translate(14,-8);content();X.restore()})}
 pip(600,740,420,300,bp[0],bp[1],3.2,lin(gt,cc-.12,cc+.06),()=>content(),'FORSTØRRET ×4');
 A(()=>{track(bp[0],bp[1]-10,90,110,pk(gt,cc,.2),'COCA',{lock:1,t:gt,cross:1,fs:36})})}
const DEALP={};
function s1(lt,gt,i){deal(lt,gt,i)}

// ---------- L2: kælderbordet ovenfra – tæller til en million, pakker ----------
function s2(lt,gt,i){const mi=wt(i,'mill'),dr=wt(i,'drugga');
 B(()=>{bg('#0b0b0b');rr2(70,700,940,1120,20,'#5a5a5a');X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=4;for(let k=0;k<12;k++){X.beginPath();X.moveTo(70,760+k*90);X.lineTo(1010,760+k*90);X.stroke()}
  glow(540,1150,700,'#ffffff',.18);
  const run=gt<mi+.1,val=fmtN(lerp(0,1e6,eo(lin(gt,SCN[i],mi))));moneyCounter(540,1060,1.35,val,lt,run);if(run)moneyRain(lt,0,6,21,980,1300,1);
  const r=R(5);for(let k=0;k<6;k++){const x=250+(k%3)*290,y=1480+Math.floor(k/3)*150;brick(x,y,1,(r()-.5)*.1,{stamp:1})}
  for(let k=0;k<3;k++){const td=dr-.18+k*.07,u=lin(gt,td-.16,td);if(u<=0)continue;const s=lerp(1.5,1,eo(u)),x=250+k*290,y=1330;X.save();X.globalAlpha=cl(u*3);ell(x,y+70,100*s,24,'rgba(0,0,0,.35)');brick(x,y-(1-u)*120,s,(k-1)*.06,{stamp:1});X.restore()}
  const hx=lerp(1200,760,eio(lin(gt,dr-.4,dr))),hy=1740;hand(hx,hy,1.1,-PI/2-.3,{glove:1,sleeve:'#2a2a2a'})});
 A(()=>{track(540,920,500,150,pk(gt,mi,.2),"MILL'N",{lock:1,t:gt,a:fade(gt,dr-.3,dr)});track(540,1480,930,500,pk(gt,dr,.2),'DRUGGA ×9',{lock:1,t:gt})})}

// ---------- L3 / L20: P-pladsen – politiet kommer, han har intet ----------
function stopScene(lt,gt,i,o={}){const sh=wt(i,'shorta'),ko=wt(i,'kommer'),ik=wt(i,'ikk'),no=wt(i,'noget'),nah=o.nah?wt(i,'nah'):1e9;
 const S=o.s||1,oy=o.oy||0,ox=o.ox||0;const blink=gt>sh-.6?(Math.floor(gt*7)%2):-1;
 const P=(x,y)=>[ox+x*S,oy+y*S];
 B(()=>{bg('#070707');X.save();X.translate(ox,oy);X.scale(S,S);
  block(-40,420,1160,760,9,5,{lit:(r,k)=>((r*7+k*3)%5===0?.6:0),col:'#2a2a2a'});ground(1180,'#303030','#121212');
  X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=8;for(let k=0;k<6;k++){X.beginPath();X.moveTo(-40+k*230,1240);X.lineTo(-160+k*260,1900);X.stroke()}
  streetLamp(960,1200,760,1);pool(760,1620,380,90,.3);
  const cx=lerp(-520,380,eo(lin(gt,sh-.7,sh+.35)));policeCar(cx,1480,.95,{lights:blink});
  if(blink>=0){glow(cx-40,1180,700,'#ffffff',blink?.16:.08)}
  const out=lin(gt,ko-.2,ko+.3),ox_=lerp(cx+60,560,eio(lin(gt,ko,ko+.8)));
  if(out>0)fig(ox_,1680,1.0,{police:1,side:1,dir:1,tone:'#2a2a2a',pant:'#1a1a1a',walk:gt<ko+.8?gt*9:null,aL:gt>no-.2?1.3:.1,eL:.1});
  const up=eio(lin(gt,ko-.2,ko+.15))*(1-eio(lin(gt,ik-.25,ik)));const shrug=eio(lin(gt,nah-.15,nah+.1));
  fig(820,1700,1.05,{tone:'#4a4a4a',aL:lerp(.12,2.7,up)+shrug*.9,eL:lerp(.05,-.4,up)-shrug*1.6,aR:lerp(.12,2.7,up)+shrug*.9,eR:lerp(.05,-.4,up)-shrug*1.6});
  const po=eo(lin(gt,ik-.1,ik+.12));if(po>0){[-1,1].forEach(sd=>{X.save();X.translate(820+sd*58*1.05,1700-268*1.05);X.rotate(sd*.2);rr2(-20,0,40,70*po,10,'#e8e8e8');X.restore()})}
  if(gt>no-.1)flashBeam(560+40,1680-430,-.08,300,90,.45*lin(gt,no-.1,no+.1));
  X.restore()});
 A(()=>{X.save();X.translate(ox,oy);X.scale(S,S);const cx=lerp(-520,380,eo(lin(gt,sh-.7,sh+.35)));if(blink>=0)policeGlow(cx+(blink?-44:44)*.95,1480-310*.95,blink?320:160,1);
  track(820,1360,300,760,pk(gt,no,.2),'INGEN FUND',{lock:1,t:gt,lockTxt:'TOM'});X.restore()})}
function s3(lt,gt,i){stopScene(lt,gt,i,{nah:1})}

// ---------- L4: helikopter, termisk – Sahib, efterlyst ----------
function s4(lt,gt,i){const sa=wt(i,'sahib'),ef=wt(i,'efterlyst'),wa=wt(i,'wallahi');
 // verden: gaden langs y=1295. Helikopteren følger målet (kameraet glider med), drejer langsomt
 const run=lin(gt,ef,ef+1.3),meet=eio(lin(gt,sa-.7,sa));const hx=lerp(380,520,meet)+run*900,hy=1300+Math.sin(run*9)*10,fx=lerp(760,600,meet),fy=1290;
 const camX=lerp(560,hx,.95),ang=.06*Math.sin(lt*.8)+lt*.025,Z=1.75;
 const view=()=>{X.translate(540,1250);X.rotate(ang);X.scale(Z,Z);X.translate(-camX,-1300)};
 B(()=>{X.save();view();heliView(lt);
  rr2(160,1160,220,110,36,'#a0a0a0');ell(340,1215,40,42,'#f4f4f4');glow(340,1215,90,'#ffffff',.5);// bil med varm motor
  rr2(1500,1330,220,110,36,'#5a5a5a');
  topFig(fx,fy,1.2,PI/2+.2,{walk:gt<sa-.05?lt*8:null,armUp:gt>sa-.12&&gt<sa+.35});
  topFig(hx,hy,1.2,-PI/2+(run>0?PI:0)+.2,{walk:(gt<sa-.05||(run>0&&gt<wa-.25))?lt*(run>0?16:8):null,armUp:gt>wa-.12});
  X.restore()});
 A(()=>{X.save();view();
  track(fx,fy,120,120,pk(gt,sa,.2),'SAHIB',{a:fade(gt,ef-.1,ef+.2),fs:30,lw:4});
  const k=pk(gt,ef,.22);track(hx,hy,130,130,k,'EFTERLYST',{lock:1,t:gt,cross:1,fs:34,lw:4});
  if(k>0){X.strokeStyle=RED;X.lineWidth=3;X.globalAlpha=k;X.beginPath();X.arc(hx,hy,150,0,TAU);X.stroke();X.setLineDash([10,10]);X.beginPath();X.moveTo(hx-260,hy);X.lineTo(hx-160,hy);X.moveTo(hx+160,hy);X.lineTo(hx+260,hy);X.stroke();X.setLineDash([]);X.globalAlpha=1}
  X.restore();
  X.save();X.font='38px VT';X.fillStyle=RED;X.textAlign='left';X.fillText('ALT 300 M · ZOOM 8×',70,1760);X.fillText(gt>ef?'MÅL 1 · 37,4° · FØLGER':'SØGER …',70,1720);X.restore()})}

// ---------- L5: byen – mødes ikke ----------
function s5(lt,gt,i){const md=wt(i,'mødes'),by=wt(i,'byen');
 B(()=>{bg('#0a0a0a');shopFront(-20,620,380,640,'KIOSK',.55);shopFront(360,620,360,640,'FRISØR',.25);shopFront(720,620,380,640,'PIZZA',.6);ground(1260,'#3a3a3a','#161616',1);
  const r=R(13);for(let k=0;k<9;k++){const dir=k%2?1:-1,sp=(80+r()*60)*dir,y=1420+r()*360,s=.55+(y-1420)/360*.5,x=((r()*1400+lt*sp)%1400+1400)%1400-160;crowdP(x,y,s*1.5,mixH('#1e1e1e','#3a3a3a',r()),lt*6+k)}
  streetClock(760,1240,1,lt);const leave=lin(gt,by+.15,by+.8);
  fig(760+leave*380,1680,1.0,{cap:1,tone:'#5a5a5a',side:leave>0,dir:1,walk:leave>0?lt*9:null,aL:leave>0?.1:.35,eL:leave>0?.1:-2.3,aR:.1});if(leave<=0){X.save();X.translate(760+8,1680-372);X.scale(.25,.25);phone(0,0,1,0,{scr:'#e8e8e8'});X.restore()}
  // telefonen (PiP med chat)
  const k=lin(gt,md-.4,md-.1);if(k>0){X.save();X.globalAlpha=k;phone(240,1000,1.2,0);
   const b1=lin(gt,md-.25,md),b2=lin(gt,by-.2,by);if(b1>0){rr2(165,860,170,64,16,'#8a8a8a');txt('ses i byen?',250,902,30,'#111')}
   if(b2>0){rr2(180,950,170,64,16,'#2a2a2a');txt('nah. ikk nu',265,992,30,'#f0f0f0')}X.restore()}});
 A(()=>{const lv=lin(gt,by+.15,by+.8);track(760+lv*380,1380,230,680,pk(gt,md,.2),'KONTAKT',{a:fade(gt,by+.4,by+.7)});stamp(760,1300,'AFLYST',pk(gt,by,.15),{fs:80})})}

// ---------- L6: gården – lacag, kvarteret, mushteri ----------
function s6(lt,gt,i){const la=wt(i,'lacag'),kv=wt(i,'kvarteret'),mu=wt(i,'mushteri');const Q=[[930,1560],[810,1600],[690,1640],[570,1680]];
 B(()=>{bg('#090909');block(-30,480,1140,800,8,5,{lit:(r,k)=>((r*5+k*7)%6===0?.55:0)});ground(1280,'#333','#141414');door(880,1300,150,250,0,.7);
  Q.forEach(([x,y],k)=>fig(x,y,.85,{cap:k%2===0,tone:['#5a5a5a','#3e3e3e','#666','#474747'][k],side:1,dir:1,aL:.15,aR:.1,headDy:Math.sin(lt*2+k)*3}));
  const h=fig(240,1740,1.15,{tone:'#454545',aL:.35,eL:-2.3,aR:.35,eR:-2.3});const cx=240,cy=1740-373*1.15;cash(cx,cy,.7,0,{n:5});
  moneyRain(lt,la-SCN[i]-.1,24,7,600,1900)});
 A(()=>{track(240,1300,220,170,pk(gt,la,.2),'LACAG',{a:fade(gt,kv-.2,kv)});track(540,1180,1000,1000,pk(gt,kv,.2),'KVARTERET',{a:fade(gt,mu-.25,mu-.05)});
  Q.forEach(([x,y],k)=>track(x,y-260,140,560,pk(gt,mu+k*.07,.16),'KUNDE '+(k+1),{fs:30,lw:4}))})}

// ---------- L7: termisk – bagagerummet, forsynes ----------
function s7(lt,gt,i){const fo=wt(i,'forsynes');const k=lin(gt,fo-.35,fo+.15);
 B(()=>{bg('#0e0e0e');ground(1650,'#1a1a1a','#0c0c0c');
  fig(150,1760,1.05,{side:1,dir:1,tone:'#d8d8d8',pant:'#b0b0b0',skin:'#ffffff',shoe:'#9a9a9a',aL:lerp(.1,1.1,k),eL:.3,noShadow:1});
  carRear(540,1700,1.15,k,{col:'#3a3a3a',col2:'#2c2c2c',tail:'#d8d8d8',exhaust:.5,inside:()=>{duffel(-60,-170,.85,{col:'#5a5a5a'});brick(160,-160,.55,.1,{col:'#6a6a6a'})}});
  fig(930,1760,1.05,{side:1,dir:-1,tone:'#e0e0e0',pant:'#b8b8b8',skin:'#ffffff',shoe:'#9a9a9a',aL:lerp(.2,1.0,lin(gt,fo,fo+.4)),eL:.2,noShadow:1})});
 A(()=>{track(470,1500,360,170,pk(gt,fo+.1,.22),'LEVERING',{lock:1,t:gt})})}

// ---------- L8: forsøgsstuen – blander coca og noget andet ----------
function s8(lt,gt,i){const bl=wt(i,'blander'),co=wt(i,'coca'),an=wt(i,'andet'),fs=wt(i,'forsøgsstuen');const sw=.06*Math.sin(lt*2.6)+.14*Math.sin((gt-fs)*5)*lin(gt,fs-.1,fs+.2)*Math.exp(-Math.max(0,gt-fs)*1.2);
 B(()=>{bg('#060606');rect(-20,560,1120,900,'#262626');
  X.save();X.translate(540,960);X.rotate(-.04);rr2(-230,-50,460,90,8,'#bdbdbd');txt('FORSØGSSTUEN',0,24,62,'#1a1a1a',{font:'BSD'});X.restore();
  const mx=Math.sin(lt*7)*30*lin(gt,bl-.2,bl);
  fig(320,1760,1.15,{tone:'#353535',glove:1,aL:.5,eL:-.3,aR:.5,eR:-.3});fig(760,1760,1.15,{tone:'#3a3a3a',glove:1,aL:.5,eL:-.3,aR:.5,eR:-.3});
  rect(60,1380,960,44,'#6a6a6a');rect(60,1424,960,400,'#1e1e1e');
  bowl(330+mx*.3,1370,.9,{});bowl(760,1370,.9,{pow:'#9a9a9a',fill:1-lin(gt,an,an+.8)*.4});scaleDev(545,1372,.8,gt>an?'1000 g':'0.0 g');
  hand(330+Math.cos(lt*7)*40*lin(gt,bl-.2,bl),1310+Math.sin(lt*7)*14,.55,-PI/2+.5,{glove:1,sleeve:'#353535'});hand(760+Math.sin(lt*6)*20,1300,.55,-PI/2-.4,{glove:1,sleeve:'#3a3a3a'});
  const p=lin(gt,an-.15,an+.6);if(p>0&&p<1){const r=R(3);for(let k=0;k<18;k++){const u=(p*2+k/18)%1;circ(lerp(700,400,u),1300-Math.sin(u*PI)*150,5+r()*5,'#a8a8a8')}}
  lamp(540,0,620,sw)});
 A(()=>{track(330,1340,330,160,pk(gt,co,.2),'COCA',{a:fade(gt,an-.3,an-.1)});track(760,1340,330,160,pk(gt,an,.2),'NOGET ANDET',{a:fade(gt,fs-.25,fs-.05)});
  track(540,1200,960,620,pk(gt,fs,.2),'FORSØGSSTUEN',{lock:1,t:gt})})}

// ---------- L9 + L10: blokken – hjertet af vinduer; nedrivningskuglen ----------
const HEART=(r,k)=>{const x=(k-3.5)/3.6,y=-(r-4.6)/4.2;const v=Math.pow(x*x+y*y-1,3)-x*x*y*y*y;return v<=0};
function blk(gt,i,lit){const r=R(31);const W_=[];for(let rr=0;rr<11;rr++)for(let k=0;k<8;k++)W_.push(r());
 return block(90,560,900,1140,8,11,{col:'#353535',band:'#424242',lit:(rr,k)=>{const h=HEART(rr,k);return h?lit(rr,k):(W_[rr*8+k]<.12?.45:0)}})}
function heartLit(gt,i){const fo=wt(9,'forelskede'),gh=wt(9,'ghetto');return(rr,k)=>{const d=Math.hypot(k-3.5,rr-5)/6;return eo(lin(gt,fo-.25+d*.5,fo+d*.5+.1))}}
function s9(lt,gt,i){const gh=wt(9,'ghetto');let wins;
 B(()=>{bg('#050505');glow(540,500,800,'#ffffff',.08);wins=blk(gt,i,heartLit(gt,i));ground(1700,'#222','#0e0e0e');for(let k=0;k<6;k++){circ(80+k*190,1700,70,'#151515');rect(74+k*190,1700,12,80,'#151515')}});
 A(()=>{heartRed(gt,i);track(540,1130,920,1180,pk(gt,gh,.22),'GHETTO',{lock:1,t:gt})})}
let HW=null;
function heartRed(gt,i){const L=heartLit(gt,i),gh=wt(9,'ghetto'),pul=gt>gh?1+.25*Math.exp(-(((gt-BOFF)/BEAT)%1)*5):1;
 const mx=90+900*.06,my=560+1140*.04,cw=(900-2*900*.06)/8,rh=(1140-2*1140*.04)/11,ww=cw*.62,wh=rh*.55;
 for(let rr=0;rr<11;rr++)for(let k=0;k<8;k++)if(HEART(rr,k)){const l=L(rr,k);if(l<=0)continue;const cx=mx+k*cw+(cw-ww)/2,cy=my+rr*rh+rh*.14;X.save();X.globalAlpha=.62*l*Math.min(1,pul);X.fillStyle=RED;X.fillRect(cx,cy,ww,wh);X.restore();glow(cx+ww/2,cy+wh/2,ww*1.3*pul,'#ff2a2a',.25*l)}}
function s10(lt,gt,i){const rv=wt(i,'rives'),ud=wt(i,'ud');
 const ang=gt<rv?lerp(.75,-.27,eio(lin(gt,rv-.55,rv))):lerp(-.27,.5,eo(lin(gt,rv,rv+.7)));
 B(()=>{bg('#050505');glow(540,500,800,'#ffffff',.08);blk(gt,i,()=>1);ground(1700,'#222','#0e0e0e');
  crane(1060,1700,1500,300);const [bx,by]=wreckBall(1150,300,1000,ang);
  dust(930,1250,gt,rv,22,4);
  // hegn med skilt
  X.strokeStyle='#5a5a5a';X.lineWidth=6;for(let k=0;k<12;k++){X.beginPath();X.moveTo(k*96,1700);X.lineTo(k*96,1860);X.stroke()}rect(0,1700,W,8,'#5a5a5a');
  const fall=eio(lin(gt,ud-.1,ud+.3));X.save();X.translate(540,1860);X.rotate(fall*1.45);rr2(-200,-200,400,130,8,'#d0d0d0');txt('NEDRIVNING',0,-118,64,'#1a1a1a',{font:'BSD'});X.restore()});
 A(()=>{heartRed(gt,i);track(930,1250,260,260,pk(gt,rv,.15),'IKKE NEDREVET',{a:fade(gt,ud+.05,ud+.15)});stamp(540,1500,'KA\' IKK\'',pk(gt,ud,.15),{fs:90})})}

// ---------- L11: bodycam – anholdt ----------
function s11(lt,gt,i){const an=wt(i,'anholdt'),pr=wt(i,'præcis');const k=lin(gt,an-.2,an+.02);
 B(()=>{bg('#0a0a0a');rect(-100,1300,W+200,700,'#bdbdbd');for(let n=0;n<6;n++)rect(-100+n*240,1300,120,26,n%2?'#2c2c2c':'#e8e8e8');
  // ryggen bøjet over motorhjelmen
  const hd=eio(lin(gt,pr-.3,pr));
  X.save();X.translate(540,1300);X.rotate(-.06);X.fillStyle='#4a4a4a';X.beginPath();X.moveTo(-330,60);X.quadraticCurveTo(-360,-420,-230,-520);X.quadraticCurveTo(0,-600,250,-520);X.quadraticCurveTo(370,-420,330,60);X.closePath();X.fill();
  X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=6;X.beginPath();X.moveTo(0,-560);X.lineTo(10,40);X.moveTo(-200,-300);X.quadraticCurveTo(0,-250,200,-300);X.stroke();X.restore();
  X.save();X.translate(330+hd*40,760);X.rotate(-.5+hd*.25);X.fillStyle='#3e3e3e';X.beginPath();X.ellipse(0,0,140,165,0,0,TAU);X.fill();X.fillStyle='#050505';X.beginPath();X.ellipse(-60+hd*70,30,40+hd*30,90,0,0,TAU);X.fill();X.strokeStyle='#5a5a5a';X.lineWidth=10;X.beginPath();X.ellipse(-60+hd*70,30,50+hd*30,100,0,-1.4,1.4);X.stroke();X.restore();
  // håndled på ryggen + betjentens hænder
  hand(470,1140,1.0,.1,{fist:1,sleeve:'#454545'});hand(610,1150,1.0,PI-.1,{fist:1,sleeve:'#454545'});
  hand(lerp(260,380,eo(k)),lerp(1620,1300,eo(k)),1.35,-1.1,{glove:1,sleeve:'#151515'});hand(lerp(820,700,eo(k)),lerp(1640,1320,eo(k)),1.35,-2.0,{glove:1,sleeve:'#151515'});
  cuffs(540,1140,1.05,k);flashBeam(1100,1900,-2.5,900,240,.25);
  // fiskeøje-mørke kanter
  const g=X.createRadialGradient(540,1150,500,540,1150,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.85)');X.fillStyle=g;X.fillRect(-100,-100,W+200,H+200)});
 A(()=>{track(540,1140,360,200,pk(gt,an,.18),'ANHOLDT',{lock:1,t:gt,cross:1});stamp(760,620+200,'IGEN',pk(gt,pr,.15),{fs:70,rot:.08})})}

// ---------- L12: afspilning +7 dage – det samme næste uge ----------
function s12(lt,gt,i){const sa=wt(i,'samme'),ug=wt(i,'uge');
 // samme hånd-til-hånd som L1, men 7 dage senere (genbrug opgangen) – tiderne for byttet lægges på "samme"/"uge"
 const fake={servicerer:sa-.35,dem:sa+.35,coca:ug};
 const keep=wt;window.wt=(j,s)=>j===i?(fake[s]??keep(j,s)):keep(j,s);try{deal(lt,gt,i,{ghost:0})}finally{window.wt=keep}
 B(()=>{X.save();X.globalAlpha=.35*lin(gt,sa-.1,sa+.15);X.translate(16,-10);X.restore();calendar(860,930,.75,'51','52',lin(gt,ug-.2,ug+.1))});
 A(()=>{track(540,1290,640,560,pk(gt,sa,.2),'SAMME',{a:fade(gt,ug-.25,ug-.05)});stamp(860,1180,'+7 DAGE',pk(gt,ug,.15),{fs:62})})}

// ---------- L13: stien mellem blokkene – gadedreng ----------
function s13(lt,gt,i){const gd=wt(i,'gadedreng'),de=wt(i,'del');const bx=lerp(-260,400,eo(lin(gt,gd-.9,gd+.15)));
 B(()=>{bg('#080808');poly([[-20,480],[300,700],[300,1500],[-20,1700]],'#2e2e2e');poly([[1100,480],[780,700],[780,1500],[1100,1700]],'#333');
  for(let r=0;r<6;r++)for(let k=0;k<2;k++){rect(40+k*120,640+r*150+k*30,70,80,(r+k)%3?'#141414':'#a8a8a8');rect(820+k*120,680+r*150-k*30,70,80,(r*2+k)%4?'#141414':'#b8b8b8')}
  ground(1500,'#2c2c2c','#121212');poly([[420,1500],[660,1500],[900,1920],[180,1920]],'#3a3a3a');streetLamp(700,1500,720,1);pool(560,1640,360,80,.3);
  [[680,1650,'#3e3e3e'],[800,1660,'#4a4a4a'],[920,1640,'#363636']].forEach(([x,y,c_],k)=>fig(x,y,.88,{tone:c_,aL:.1,aR:.15,headDx:k===0?-8:0}));
  bike(bx,1700,.8,gt,{});fig(bx+20,1640,.7,{cap:1,tone:'#6a6a6a',side:1,dir:1,aL:1.25,eL:-.2,spread:20,noShadow:1})});
 A(()=>{const kd=pk(gt,de,.2);if(kd<=0)track(bx+10,1420,240,460,pk(gt,gd,.2),'GADEDRENG',{a:1});else track(650,1380,820,620,kd,'DEL AF DET',{lock:1,t:gt})})}

// ---------- L14: penge og ladte våben (ovenfra) ----------
function s14(lt,gt,i){const pe=wt(i,'penge'),la=wt(i,'ladte');
 B(()=>{bg('#0b0b0b');rr2(70,700,940,1120,20,'#4e4e4e');glow(540,1200,700,'#ffffff',.15);
  for(let k=0;k<6;k++){const td=pe-.2+k*.06,u=lin(gt,td-.14,td);if(u<=0)continue;const s=lerp(1.4,1,eo(u)),x=230+(k%3)*300,y=900+Math.floor(k/3)*190;ell(x,y+50,90*s,20,'rgba(0,0,0,.35)');cash(x,y-(1-u)*100,s*.95,(k-2.5)*.04,{n:5})}
  X.save();X.translate(560,1450);X.rotate(-.12);X.scale(3.2,3.2);pistolSil('#262626','#b0b0b0');X.restore();
  const m=eio(lin(gt,la-.35,la));mag(560+(-.05)*3.2+lerp(-40,-10,m),1450+lerp(260,60,m),2.6,-.18);
  hand(lerp(700,540,m),lerp(1880,1660,m),1.1,-PI/2-.15,{glove:1,sleeve:'#262626'});
  const sl=lin(gt,la,la+.25);if(sl>0&&sl<1){X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=5;for(let k=0;k<3;k++){X.beginPath();X.moveTo(760+k*20,1300-k*30);X.lineTo(820+k*30,1280-k*40);X.stroke()}}});
 A(()=>{track(540,990,900,420,pk(gt,pe,.2),'PENGE',{a:fade(gt,la-.4,la-.2)});track(620,1440,520,300,pk(gt,la,.18),'LADT',{lock:1,t:gt,cross:1})})}

// ---------- L15: kældergangen – hvad der ligger bag det ----------
function s15(lt,gt,i){const sg=wt(i,'sagde'),bg_=wt(i,'bag');
 B(()=>{bg('#070707');rect(-20,560,1120,960,'#3a3a3a');for(let k=0;k<3;k++)rect(-20,600+k*34,1120,18,'#555');rr2(300,700,480,26,10,'#f0f0f0');glow(540,720,600,'#ffffff',.22);
  ground(1520,'#2a2a2a','#101010');
  wallPanel(330,920,420,460,lin(gt,bg_-.3,bg_+.1),()=>{brick(440,1060,.8,.05,{});brick(620,1080,.8,-.08,{});cash(460,1250,.8,.1,{n:4});cash(640,1260,.8,-.1,{n:4})});
  const pt=eio(lin(gt,sg-.25,sg));fig(170,1760,1.1,{side:1,dir:1,tone:'#444',aL:lerp(.2,1.9,pt),eL:-.1});fig(930,1760,1.1,{side:1,dir:-1,tone:'#3a3a3a',cap:1,aL:.15})});
 A(()=>{track(540,1150,460,500,pk(gt,bg_,.2),'BAG DET',{lock:1,t:gt})})}

// ---------- L16: værelset – en 9'er på sig, en anden i skabet ----------
function s16(lt,gt,i){const ni=wt(i,'9'),sk=wt(i,'skabet');const lift=eio(lin(gt,ni-.3,ni));
 B(()=>{bg('#0a0a0a');rect(-20,520,1120,1100,'#3a3a3a');rect(-20,1300,420,300,'#5a5a5a');rect(-20,1260,420,60,'#bdbdbd');ground(1600,'#2a2a2a','#121212');
  closet(600,720,440,880,lin(gt,sk-.3,sk+.05));X.save();X.translate(820,1240);X.rotate(.05);X.scale(1.5,1.5);pistolSil('#1c1c1c','#9a9a9a');X.restore();
  // åbne døre igen over pistolen før "skabet"
  const op=lin(gt,sk-.3,sk+.05);if(op<.6){const dw=(440/2-10)*(1-eio(op)*.86);rect(610,730,dw,860,'#6a6a6a');rect(1030-dw,730,dw,860,'#6a6a6a')}
  fig(300,1760,1.15,{tone:'#4a4a4a',aL:lerp(.12,.55,lift),eL:lerp(.05,-1.8,lift),aR:.15});
  if(lift>.2){X.save();X.translate(300+40,1760-300*1.15);X.rotate(-.4);X.scale(1.25,1.25);X.globalAlpha=cl(lift*1.5);pistolSil('#141414','#a8a8a8');X.restore()}});
 A(()=>{track(345,1405,190,170,pk(gt,ni,.2),'9MM',{lock:1,t:gt,a:fade(gt,sk-.2,sk)});track(830,1225,300,190,pk(gt,sk,.2),'9MM #2',{lock:1,t:gt,cross:1})})}

// ---------- L17: skærmvæggen – 9 feeds, rammen leder og finder ham ----------
const WALL=[1,3,6,5,16,9,0,13,2];
function s17(lt,gt,i){const d=wt(i,'det'),her=wt(i,'her'),hab=wt(i,'habez'),du=wt(i,'du'),fi=wt(i,'finde'),mi=wt(i,'mig');
 const z=eio(lin(gt,SCN[i],SCN[i]+.55)),s=lerp(3,1,z);
 X.save();X.translate(540,960);X.scale(s,s);X.translate(-540,-960);
 WALL.forEach((j,n)=>{const tx=(n%3)*360,ty=Math.floor(n/3)*640;let tj;
  if(j===16)tj=SCN[17]+(gt-SCN[17]);else{const D=LE(j)-SCN[j];tj=SCN[j]+D*.62+((gt-SCN[17])*.35)%(D*.3)}
  if(PASS===0){X.save();X.beginPath();X.rect(tx,ty,360,640);X.clip();X.translate(tx,ty);X.scale(1/3,1/3);SCENES[j].f(stp(tj-SCN[j]),stp(tj),j);X.restore()}
  B(()=>{X.save();X.globalAlpha=z;X.font='30px VT';X.fillStyle='#e8f2e8';X.fillText('KAM '+String(n+1).padStart(2,'0'),tx+14,ty+620);X.restore()})});
 B(()=>{X.fillStyle='#000';for(let k=1;k<3;k++){X.fillRect(k*360-4,0,8,H);X.fillRect(0,k*640-4,W,8)}});
 // rammen hopper fra feed til feed og låser på ham
 A(()=>{const hops=[[d,0],[her,6,'HER'],[hab,6.5,'HABEZ'],[du,3],[du+.25,7],[fi,6,'MÅL FUNDET']];let cur=null;for(const h of hops)if(gt>=h[0]-.12)cur=h;
  if(cur){const n=Math.floor(cur[1]),half=cur[1]%1?1:0,tx=(n%3)*360,ty=Math.floor(n/3)*640;const k=pk(gt,cur[0],.12);
   if(cur[2]==='MÅL FUNDET')track(tx+250/3,ty+1180/3,90,130,k,'MÅL FUNDET',{lock:1,t:gt,cross:1,fs:30,lw:5});
   else if(half)track(tx+270,ty+330,170,600,k,cur[2],{fs:30,lw:5});else track(tx+180,ty+320,340,620,k,cur[2]||'SØGER',{fs:30,lw:5})}});
 X.restore()}

// ---------- L18: termisk – bilen holder ind, coca ----------
function s18(lt,gt,i){const sv=wt(i,'servicerer'),dm=wt(i,'dem'),cc=wt(i,'coca');const reach=eio(lin(gt,sv-.3,sv+.25)),sw=gt>=dm;const cx=lerp(1500,700,eo(lin(gt,SCN[i],sv-.2)));
 let hb=[560,1250];
 B(()=>{bg('#0d0d0d');rect(-20,560,1120,900,'#161616');for(let k=0;k<5;k++)rect(60+k*220,700,120,160,'#202020');ground(1460,'#262626','#0c0c0c');
  car(cx,1640,1.25,{dir:-1,col:'#4a4a4a',win:'#2a2a2a'});glow(cx-330,1560,200,'#ffffff',.45);ell(cx-300,1560,90,50,'#a8a8a8');// varm motor
  const arm=lerp(0,1,reach);limb([cx-90,1390],[cx-90-arm*240,1330-arm*40],34,'#f0f0f0');circ(cx-90-arm*240,1330-arm*40,22,'#ffffff');
  const h=fig(250,1760,1.2,{side:1,dir:1,tone:'#d4d4d4',pant:'#b0b0b0',skin:'#ffffff',shoe:'#8a8a8a',aL:lerp(.15,1.3,reach),eL:.1});
  const ph=[cx-90-arm*240,1330-arm*40];hb=sw?ph:h.f;const pc=sw?h.f:ph;baggie(hb[0],hb[1]-6,.55,.2,{pow:'#4a4a4a'});cash(pc[0],pc[1],.45,-.2,{n:2});S18B=hb});
 A(()=>{const b=S18B||hb;track(b[0],b[1]-6,90,110,pk(gt,cc,.2),'COCA',{lock:1,t:gt,cross:1,fs:36})})}
let S18B=null;

// ---------- L19: tælleren ruller til en million; pakken på vægten ----------
function s19(lt,gt,i){const mi=wt(i,'mill'),dr=wt(i,'drugga');
 B(()=>{bg('#0a0a0a');rect(-20,560,1120,1300,'#2a2a2a');glow(540,1050,700,'#ffffff',.18);
  const run=gt<mi+.1,val=fmtN(lerp(0,1e6,eo(lin(gt,SCN[i],mi))));moneyCounter(540,1150,2.1,val,lt,run);
  rect(-20,1520,1120,400,'#4a4a4a');scaleDev(540,1690,2.2,gt>dr?'1000 g':'0 g');
  const u=lin(gt,dr-.25,dr);if(u>0){const y=lerp(1180,1560,eio(u));brick(540,y,1.25,.04*(1-u),{stamp:1})}});
 A(()=>{track(540,830,700,190,pk(gt,mi,.2),"MILL'N",{lock:1,t:gt,a:fade(gt,dr-.3,dr-.1)});track(540,1600,520,300,pk(gt,dr,.15),'DRUGGA',{lock:1,t:gt,cross:1})})}

// ---------- L20: politiet igen – han har intet (oven over outroen) ----------
function s20(lt,gt,i){stopScene(lt,gt,i,{s:.62,ox:205,oy:180})}

const SCENES=[
 {f:s0,cam:'KAM 01+02 · HER / HABEZ',mode:'cctv',tin:'feed',zc:[250,1250],clk:[23,41,7]},
 {f:s1,cam:'KAM 03 · OPGANG B',mode:'cctv',tin:'zoom',zc:[560,1180],zi:[560,1200],clk:[23,44,52]},
 {f:s2,cam:'KAM 04 · KÆLDEREN',mode:'cctv',tin:'zoom',zc:[540,1500],zi:[540,1300],clk:[0,12,30]},
 {f:s3,cam:'KAM 05 · P-PLADSEN',mode:'cctv',tin:'feed',zc:[820,1350],clk:[0,31,4]},
 {f:s4,cam:'HELI 1 · TERMISK',mode:'therm',tin:'therm',zc:[540,1250],clk:[0,33,40]},
 {f:s5,cam:'KAM 11 · BYEN',mode:'cctv',tin:'feed',zc:[760,1380],clk:[13,2,18],date:'20-12-2026'},
 {f:s6,cam:'KAM 06 · GÅRDEN',mode:'cctv',tin:'pan',zc:[240,1300],clk:[21,15,9],date:'20-12-2026'},
 {f:s7,cam:'TERMO 2 · BAGAGERUM',mode:'therm',tin:'therm',zc:[470,1500],clk:[2,4,51],date:'21-12-2026'},
 {f:s8,cam:'KAM 04 · FORSØGSSTUEN',mode:'cctv',tin:'zoom',zc:[540,1300],zi:[470,1400],clk:[2,40,0],date:'21-12-2026'},
 {f:s9,cam:'KAM 07 · BLOK 4',mode:'cctv',tin:'feed',zc:[540,1100],clk:[23,58,31],date:'21-12-2026'},
 {f:s10,cam:'KAM 07 · BLOK 4',mode:'cctv',tin:'none',zc:[930,1250],clk:[23,58,33],date:'21-12-2026'},
 {f:s11,cam:'BETJENT 112',mode:'body',tin:'feed',zc:[540,1140],clk:[1,20,44],date:'22-12-2026'},
 {f:s12,cam:'KAM 03 · OPGANG B',mode:'cctv',tin:'rew',zc:[560,1180],clk:[23,44,52],date:'29-12-2026',tag:'▶ AFSPIL'},
 {f:s13,cam:'KAM 08 · STIEN',mode:'cctv',tin:'pan',zc:[760,1380],clk:[16,30,12],date:'29-12-2026'},
 {f:s14,cam:'KAM 04 · KÆLDEREN',mode:'cctv',tin:'zoom',zc:[620,1440],zi:[540,1100],clk:[0,5,59],date:'30-12-2026'},
 {f:s15,cam:'KAM 10 · KÆLDERGANG',mode:'cctv',tin:'pan',zc:[540,1150],clk:[0,9,20],date:'30-12-2026',tag:'LYD: INGEN'},
 {f:s16,cam:'KAM 12 · VÆRELSET',mode:'cctv',tin:'feed',zc:[540,960],clk:[3,3,3],date:'31-12-2026'},
 {f:s17,cam:'OVERVÅGNING · 9 FEEDS',mode:'cctv',tin:'none',zc:[83,1690],clk:[3,3,5],date:'31-12-2026'},
 {f:s18,cam:'TERMO 2 · OPGANG B',mode:'therm',tin:'zoom',zc:[540,1300],zi:[400,1300],clk:[3,14,40],date:'31-12-2026'},
 {f:s19,cam:'KAM 04 · KÆLDEREN',mode:'cctv',tin:'zoom',zc:[540,1600],zi:[540,1200],clk:[3,30,2],date:'31-12-2026'},
 {f:s20,cam:'KAM 05 · P-PLADSEN',mode:'cctv',tin:'feed',zc:[540,960],clk:[3,41,7],date:'31-12-2026'},
];
function SHAKES(){const S=[];
 for(const i of[0,17])S.push([wt(i,'habez'),i?8:12]);S.push([wt(17,'finde'),6]);
 for(const i of[1])S.push([wt(i,'dem'),4],[wt(i,'coca'),6]);S.push([wt(18,'coca'),6]);
 for(const i of[2,19])S.push([wt(i,'mill'),8],[wt(i,'drugga'),i===19?13:10]);
 for(const i of[3,20])S.push([wt(i,'shorta'),8],[wt(i,'ikk'),5]);
 S.push([wt(4,'efterlyst'),6],[wt(5,'byen'),8],[wt(6,'lacag'),5],[wt(7,'forsynes'),6],[wt(8,'coca'),5],[wt(9,'ghetto'),6],[wt(10,'rives'),16],[wt(10,'ud'),6],
  [wt(11,'anholdt'),10],[wt(12,'uge'),6],[wt(13,'gadedreng'),5],[wt(14,'penge'),6],[wt(14,'ladte'),9],[wt(15,'bag'),8],[wt(16,'9'),6],[wt(16,'skabet'),8]);
 return S.filter(([t])=>t<TOTAL-.55)}
