// NAPOLI-PLAKAT – én plakat pr. linje. f(lt,gt,i,t): lt = lokal tid (2'ere), gt = global tid (2'ere). Poster-koordinater 1080x1920.
// Tekst-zone 200–660 (holdes rolig), motiv 660–1700, bundtitel 1700–1920.
const pp=v=>((v%1)+1)%1;
const K=(t,a,d=.22)=>lin(t,a,a+d);           // 0..1 fra tid a
const POP=(t,a,d=.18)=>{const k=lin(t,a,a+d);return k<=0?0:backO(k)};
const BK=t=>Math.exp(-beatK(t)*9);           // slag-puls 1 -> 0
// ---------------- 0 NAPOLI: terrassen over bugten ----------------
function s0(lt,gt,i){const tL=wt(i,'lady'),tI=wt(i,'italia'),tN=wt(i,'napoli'),tC=wt(i,'city'),tE=wt(i,'europa');
 L(0,()=>{bands(-200,1200,['#a9d5ee','#bde0f1','#d3e9ef','#eae4c8','#f6dcaa','#f7cf92']);
  // sol + Europa-stjerner
  const sp=1+.05*BK(gt)+.25*POP(gt,tN)*(1-K(gt,tN+.2,.6));circ(820,820,(118+30*K(gt,tN,.3)*(1-K(gt,tN+.3,.8)))*1,'#f8d36a');circ(820,820,96*sp,C.yel);
  const ke=POP(gt,tE,.25);if(ke>0){for(let k=0;k<12;k++){const a=k/12*TAU+gt*.4,rx=820+Math.cos(a)*190*ke,ry=820+Math.sin(a)*190*ke;star5(rx,ry,22*ke,C.yel,C.blue)}}});
 L(.15,()=>vesuvius(330,1200,1,gt+(gt>=tN?2*K(gt,tN,.5):0)));
 L(.3,()=>{sea(1190,1470,gt);for(let k=0;k<3;k++){const bx=-100+pp(gt*.03+k*.37)*1300;boat(bx,1290+k*55,.55+k*.18)}});
 L(.35,()=>{napCity(820,1262,.6,.85*K(gt,tC,.35),3);});
 L(.7,()=>{rect(-200,1470,1480,260,'#e9d4ac');rect(-200,1470,1480,26,C.cream);for(let x=-40;x<1120;x+=58){ell(x,1560,16,40,C.cream);rect(x-14,1520,28,10,C.cream);htEll(x+6,1566,8,30,C.ink,.25)}rect(-200,1600,1480,30,C.cream);rect(-200,1630,1480,200,'#c97f4f');htPoly([[-200,1630],[1280,1630],[1280,1700],[-200,1700]],C.ink,.3)});
 L(.8,()=>{// flag på "Italia"
  const kf=K(gt,tI-.05,.3);ln([[560,1620],[560,1360]],C.ink,8);if(kf>0){const h=110*kf,wv=Math.sin(gt*6)*8;[[C.grn,0],[C.cream,1],[C.red,2]].forEach(([c,j])=>poly([[564+j*56,1366],[620+j*56,1366+wv*(j+1)/3],[620+j*56,1366+h+wv*(j+1)/3],[564+j*56,1366+h]],c))}
  const kw=K(gt,tL,.25)*(1-K(gt,tI+.3,.4));
  guy(700,1690,.92,{col:C.cream,pant:C.navy,shades:1,hairc:C.ink,aR:.2,eR:.1,aL:-.1,shoe:C.brn});
  lady(860,1690,.9,{col:C.red,hat:C.cream,shades:1,dir:-1,aR:-.3-2.4*kw,eR:-.3*kw,sway:Math.sin(gt*4)*.3})});
 L(1,()=>{pine(80,1720,1.3);pine(1060,1760,1.05,'#2a6a45')})}
function star5(x,y,r,c,bg){X.save();X.translate(x,y);if(bg)circ(0,0,r*1.25,bg);X.beginPath();for(let k=0;k<10;k++){const a=-PI/2+k*PI/5,rr=k%2?r*.45:r;k?X.lineTo(Math.cos(a)*rr,Math.sin(a)*rr):X.moveTo(Math.cos(a)*rr,Math.sin(a)*rr)}X.closePath();X.fillStyle=c;X.fill();X.restore()}
// ---------------- 1 IL BOMBER: angriberen med maske, set bagfra ----------------
const B1={};
function s1(lt,gt,i){const tS=wt(i,'striker'),tG=wt(i,'garner'),tO=wt(i,'osimhen');
 L(0,()=>{bands(-200,960,['#0f1630','#141d3d','#1b2650','#22305f']);
  // lysmaster
  for(const sx of [140,940]){X.save();X.globalAlpha=.16;poly([[sx-30,760],[sx+30,760],[540+(sx-540)*.1+260,1300],[540+(sx-540)*.1-260,1300]],C.cream);X.restore();rect(sx-50,700,100,60,C.lgry);for(let k=0;k<6;k++)circ(sx-38+k*15,730,6,C.cream)}
  // tribune med publikum
  rect(-200,880,1480,300,'#1a1a2a');const r=R(11);for(let k=0;k<420;k++){const px=r()*1100,py=900+r()*250;circ(px,py,5+r()*4,[C.azz,C.cream,'#2a3560','#3b4a7a'][r()*4|0])}
  const fl=K(gt,tO,.1)*(1-K(gt,tO+.4,.5));if(fl>0){const r2=R(Math.floor(gt*15));for(let k=0;k<26;k++)circ(r2()*1080,900+r2()*240,6+r2()*10,`rgba(255,250,230,${fl})`)}
  for(let k=0;k<5;k++){const fx=120+k*210,wv=Math.sin(gt*5+k)*10;ln([[fx,1000],[fx,900]],C.ink,5);poly([[fx,900],[fx+70,905+wv],[fx+70,945+wv],[fx,940]],k%2?C.azz:C.cream)}});
 L(.25,()=>{bands(1170,1720,['#2f7d4e','#358a56','#2f7d4e','#3a925c','#2f7d4e','#3f9a61']);
  // mål
  const gx=540,gy=1180,bulge=K(gt,tO,.12)*(1-K(gt,tO+.25,.5));
  X.strokeStyle='rgba(251,241,220,.55)';X.lineWidth=2;for(let k=0;k<=12;k++){X.beginPath();X.moveTo(gx-180+k*30,gy-120);X.quadraticCurveTo(gx-180+k*30+(k>6?20:0)*bulge,gy-60+40*bulge,gx-180+k*30,gy);X.stroke()}
  for(let k=0;k<=4;k++){X.beginPath();X.moveTo(gx-180,gy-120+k*30);X.quadraticCurveTo(gx+60,gy-120+k*30+50*bulge,gx+180,gy-120+k*30);X.stroke()}
  ln([[gx-185,gy+2],[gx-185,gy-125],[gx+185,gy-125],[gx+185,gy+2]],C.cream,10);
  // målmand kaster sig (forkert vej)
  const kd=K(gt,tG+.05,.35);X.save();X.translate(gx-30-120*kd,gy-10-30*Math.sin(kd*PI));X.rotate(-1.2*kd);guy(0,0,.32,{col:C.yel,pant:C.ink,aL:2.6,aR:-2.6,hair:true});X.restore()});
 L(.9,()=>{// angriberen bagfra (Napoli-blå trøje, nr. 9, maske-remme)
  const j=Math.sin(PI*K(gt,tS-.15,.55)),kick=K(gt,tG-.06,.16)*(1-K(gt,tO,.5));
  const g=guy(420,1690-150*j,1.38,{col:C.azz,pant:C.cream,skin:C.dskin,shoe:C.ink,hair:false,walk:-1.2*kick+.2*j,wa:1.4,aL:-.9-.8*j,eL:.3,aR:.9+.8*j,eR:-.3,num:'9',numc:C.cream,
   chest:()=>{T('OSIMHEN',0,-410,34,C.cream,{f:'OSB',ls:3})}});
  const [hx,hy]=g.head;ell(hx,hy,50*1.38,56*1.38,'#231a16');ell(hx,hy-58,30,18,'#c9a25a');ln([[hx-70,hy+4],[hx+70,hy+8]],'#050505',11);ln([[hx-66,hy-30],[hx+66,hy-26]],'#050505',8);ln([[hx-66,hy+4],[hx+66,hy+8]],'rgba(255,255,255,.25)',2);
  // bolden
  const kb=K(gt,tG,tO-tG);let bx,by,br,rot;if(kb<=0){bx=560;by=1650-Math.abs(Math.sin(gt*6))*30;br=46;rot=gt*2}else{const e=eo(kb);bx=lerp(560,640,e);by=lerp(1640,1110,e)-260*Math.sin(PI*e);br=lerp(46,18,e);rot=gt*14}
  B1.bx=bx;B1.by=by;ball(bx,by,br,rot);
  const kg=POP(gt,tO+.02,.2);if(kg>0)burst(760,960,120*kg,C.yel,'GOL!',C.red,12,-.1)})}
// ---------------- 2 LUSSO: Ferragamo-bælte -> steak og hummer ----------------
function gancini(x,y,s,gl){X.save();X.translate(x,y);X.scale(s,s);const G='#d6a640',D='#8a6420',H='#f8e09a';
 const hs=(dy,flip)=>{X.save();X.translate(0,dy);X.scale(1,flip);X.lineCap='butt';X.strokeStyle=D;X.lineWidth=34;X.beginPath();X.ellipse(4,4,120,84,0,PI*1.02,TAU*.99);X.stroke();
  X.strokeStyle=G;X.lineWidth=30;X.beginPath();X.ellipse(0,0,120,84,0,PI*1.02,TAU*.99);X.stroke();X.strokeStyle=H;X.lineWidth=7;X.beginPath();X.ellipse(-4,-8,112,76,0,PI*1.15,PI*1.6);X.stroke();X.restore()};
 hs(-26,1);hs(26,-1);
 if(gl>0&&gl<1){X.save();X.globalCompositeOperation='lighter';X.globalAlpha=.55*Math.sin(PI*gl);star5(-90+180*gl,-40+60*gl,40,'#fff6d0');X.restore()}X.restore()}
function s2(lt,gt,i,t){const tF=wt(i,'ferragamo'),tN=wt(i,'nu'),tS=wt(i,'steak'),tH=wt(i,'hummer');
 const out=eio(K(gt,tN-.12,.3));
 L(0,()=>{rect(-200,-200,1480,2400,'#16151c');for(let k=-20;k<30;k++)poly([[k*90,-200],[k*90+40,-200],[k*90+40-900,1800],[k*90-900,1800]],'rgba(214,166,64,.05)')});
 if(out<1)L(.5,()=>{X.save();X.translate(-1300*out,0);
  // bæltet bølger tværs over plakaten
  const yb=1010;X.fillStyle='#0b0a0d';X.beginPath();for(let x=-120;x<=1200;x+=20){const y=yb-45+Math.sin(x*.006)*40;x===-120?X.moveTo(x,y):X.lineTo(x,y)}for(let x=1200;x>=-120;x-=20){const y=yb+45+Math.sin(x*.006)*40;X.lineTo(x,y)}X.closePath();X.fill();
  X.setLineDash([14,10]);X.strokeStyle='rgba(214,166,64,.55)';X.lineWidth=3;for(const d of [-32,32]){X.beginPath();for(let x=-120;x<=1200;x+=20){const y=yb+d+Math.sin(x*.006)*40;x===-120?X.moveTo(x,y):X.lineTo(x,y)}X.stroke()}X.setLineDash([]);
  gancini(540,1010,1.35+.12*POP(gt,tF),K(gt,tF,.5));
  T('FERRAGAMO',540,1240,64,'#d6a640',{ls:6});X.restore()});
 if(out>0)L(.6,()=>{X.save();X.translate(1200*(1-out),0);
  // trattoria-dug (rød/creme tern)
  rect(-200,1080,1480,700,C.cream);for(let a=0;a<16;a++)for(let b=0;b<8;b++)if((a+b)%2)rect(-200+a*100,1080+b*90,100,90,'rgba(216,57,45,.85)');
  // vin og lys
  ell(880,1180,46,12,'#e9e1cf');ln([[880,1180],[880,1080]],'#e9e1cf',8);X.fillStyle='rgba(120,20,40,.9)';X.beginPath();X.moveTo(830,980);X.quadraticCurveTo(830,1080,880,1080);X.quadraticCurveTo(930,1080,930,980);X.closePath();X.fill();
  rect(170,960,40,150,C.cream);const fl=Math.sin(gt*20)*4;ell(190,940+fl*.3,14,28,C.yel);ell(190,948,7,14,C.cream);
  // tallerken
  shadowE(560,1330,380,90,.4);ell(540,1300,380,110,'#f8f4ea');ell(540,1300,300,82,'#ece5d4');
  // steak
  const sz=POP(gt,tS,.2);X.save();X.translate(420,1290);X.scale(sz,sz);ell(0,0,150,64,'#6b3a22');ell(-6,-8,138,52,'#8a4a2a');for(let k=0;k<4;k++)ln([[-100+k*55,-40],[-60+k*55,30]],'#3e2010',10);ell(40,-20,30,14,'#efe0c8');X.restore();
  if(sz>0)for(let k=0;k<3;k++){const u=pp(gt*.8+k/3);X.save();X.globalAlpha=.6*(1-u);ln([[380+k*40,1200-u*160],[395+k*40+Math.sin(u*8+k)*14,1160-u*160],[380+k*40,1120-u*160]],C.cream,6);X.restore()}
  // hummer
  const hz=POP(gt,tH,.2);if(hz>0){X.save();X.translate(690,1285);X.scale(hz,hz);X.rotate(-.15);lobster(Math.sin(gt*10)*.3*K(gt,tH,.2));X.restore()}
  X.restore()})}
function lobster(cl){const Rd=C.red,D=C.dred;for(let k=0;k<5;k++)ell(-110+k*40,0,30,38-k*2,k%2?Rd:'#e0493a');ell(-150,0,26,46,Rd);poly([[-170,-40],[-200,-70],[-180,-10]],D);poly([[-170,40],[-200,70],[-180,10]],D);
 ell(80,0,50,40,Rd);circ(110,-14,6,C.ink);ln([[120,-20],[260,-110]],D,4);ln([[120,-8],[270,-60]],D,4);
 for(const sg of [-1,1]){X.save();X.translate(110,30*sg);X.rotate(.5*sg);ln([[0,0],[70,20*sg]],Rd,18);X.translate(80,22*sg);ell(40,0,50,26,Rd);X.save();X.translate(80,0);X.rotate(-cl*sg);poly([[0,-4*sg],[50,-20*sg],[56,-8*sg],[0,6*sg]],D);X.restore();X.restore()}}
// ---------------- 3 IL PICCOLO: youngin med pistol, glasflasken, kridtstreg ----------------
function s3(lt,gt,i){const tY=wt(i,'youngin'),tA=wt(i,'aldrig'),tB=wt(i,'bevæge');
 L(0,()=>{bands(-200,1300,['#141429','#191936','#1f1f45','#26204e']);// murstensvæg
  X.strokeStyle='rgba(255,255,255,.05)';X.lineWidth=3;for(let y=700;y<1450;y+=44){ln([[-20,y],[1100,y]],'rgba(0,0,0,.25)',3);for(let x=((y/44|0)%2)*50;x<1100;x+=100)ln([[x,y],[x,y+44]],'rgba(0,0,0,.25)',3)}
  // gadelygte med lyskegle
  ln([[930,1450],[930,700],[860,690]],C.ink,14);rr(820,680,80,34,8,C.ink);X.save();X.globalAlpha=.22;poly([[830,714],[890,714],[1100,1460],[560,1460]],C.yel);X.restore();circ(860,714,14,C.yel)});
 L(.3,()=>{bands(1440,1720,['#2b2733','#322d3a','#2b2733']);for(let k=0;k<12;k++)ln([[540+(k-6)*30,1440],[540+(k-6)*180,1720]],'rgba(0,0,0,.25)',3);
  // kasse med flaske
  rect(800,1320,170,130,'#6b4a2e');ln([[800,1385],[970,1385]],'#4b321e',6);const hit=gt>=tA+.04;
  if(!hit){rect(870,1190,34,130,'#3e7a4a');rect(878,1150,18,44,'#3e7a4a');rect(876,1240,38,40,C.cream)}
  else{const k=K(gt,tA+.04,.5);for(let s=0;s<12;s++){const r=R(s*7),an=-PI*(.1+r()*.8),d=k*(60+r()*200);poly([[887+Math.cos(an)*d,1300+Math.sin(an)*d+k*k*200],[887+Math.cos(an)*d+16,1300+Math.sin(an)*d+k*k*200+6],[887+Math.cos(an)*d+4,1300+Math.sin(an)*d+k*k*200+20]],'#5fb070')}rect(870,1290,34,30,'#3e7a4a')}
  // kridtstreg + afspærring på "bevæge dig igen"
  const kb=K(gt,tB,.4);if(kb>0){X.save();X.translate(770,1610);X.scale(.85,.3);X.setLineDash([2400*kb,4000]);X.strokeStyle=C.cream;X.lineWidth=11;X.beginPath();
   const pts=[[-40,-250],[40,-250],[60,-160],[200,-230],[220,-190],[70,-90],[70,90],[150,260],[100,280],[0,120],[-100,280],[-150,260],[-70,90],[-70,-90],[-220,-190],[-200,-230],[-60,-160]];pts.forEach(([x,y],k)=>k?X.lineTo(x,y):X.moveTo(x,y));X.closePath();X.stroke();
   X.beginPath();X.arc(0,-320,64,0,TAU);X.stroke();X.restore();
   const kt=K(gt,tB+.12,.25);X.save();X.translate(560,1500);X.rotate(-.1);X.scale(kt,1);rect(-700,-36,1400,72,C.yel);for(let k=-4;k<=4;k++)T('NON OLTREPASSARE',k*420,18,40,C.ink,{f:'OSB',ls:3});X.restore()}});
 L(.75,()=>{// youngin træder ind
  const kin=eo(K(gt,tY-.25,.35)),x=lerp(-200,380,kin),aim=K(gt,tY+.15,.2);
  const g=guy(x,1690,1.02,{col:C.red,pant:C.ink,hood:1,dark:1,shoe:C.cream,aR:lerp(.1,PI/2-.04,aim),eR:0,aL:.1,walk:(1-kin)*Math.sin(gt*14),wa:1});
  pistol(g.hR[0]-6,g.hR[1]+8,1.05,0,C.ink,{hl:'#55586a'});
  const kf=K(gt,tA,.12);if(kf>0&&kf<1)flash(g.hR[0]+130,g.hR[1]-14,0,70,kf)})}
// ---------------- 4 LA STRADA: gadeskiltet + telefonerne der linker ----------------
function sign(x,y,s,words,pop){X.save();X.translate(x,y);X.scale(s,s);const txt=words.join(' ');X.font='110px AF';const w=Math.max(260,X.measureText(txt).width+120);
 const ss=1+.08*pop;X.scale(ss,ss);rr(-w/2+8,-96+10,w,190,26,'rgba(0,0,0,.35)');rr(-w/2,-96,w,190,26,'#24407a');X.strokeStyle=C.cream;X.lineWidth=10;X.beginPath();X.roundRect(-w/2+14,-82,w-28,162,18);X.stroke();
 T(txt,0,40,110,C.cream);T('ARRT',-w/2+70,-50,24,C.cream,{f:'OSB',ls:2});X.restore()}
function s4(lt,gt,i){const tw=[wt(i,'la'),wt(i,'rue'),wt(i,'la',1),wt(i,'vraie')],tLk=wt(i,'linker'),tP=wt(i,'phones'),tD=wt(i,'det');
 L(0,()=>{bands(-200,700,['#3a7cc4','#4a8bd0','#5c99d8']);
  // Paris-facade
  rect(-200,640,1480,900,'#eadcbc');for(let r=0;r<3;r++)for(let k=0;k<5;k++){const wx=60+k*210,wy=700+r*240;rect(wx,wy,110,170,'#3a4258');rect(wx+52,wy,6,170,'#eadcbc');rect(wx-14,wy+170,138,14,'#cbb991');for(let b=0;b<7;b++)ln([[wx-10+b*20,wy+130],[wx-10+b*20,wy+170]],C.ink,4);ln([[wx-14,wy+130],[wx+124,wy+130]],C.ink,5)}
  htPoly([[840,640],[1280,640],[1280,1540],[840,1540]],C.ink,.25)});
 L(.35,()=>{// markise og gade
  for(let k=0;k<12;k++)rect(-200+k*110,1380,110,90,k%2?C.red:C.cream);rect(-200,1470,1480,260,'#59606c');
  const n=tw.filter(x=>gt>=x).length;if(n>0){const lastT=tw[n-1];sign(540,930,.92,['LA','RUE','LA','VRAIE'].slice(0,n),1-K(gt,lastT,.15))}});
 if(gt>=tD-.15)L(1,()=>{const ki=eo(K(gt,tD-.15,.3));
  for(const sd of [-1,1]){const hx=540+sd*250,hy=1440+380*(1-ki);X.save();X.translate(hx,hy);X.rotate(sd*.18);
   rect(-70+sd*60,80,140,500,sd<0?C.navy:C.red);ell(0,60,86,104,C.skin);rr(-64,-160,128,250,22,C.ink);
   const on=K(gt,tP,.12);rr(-52,-144,104,214,14,on>0?mixC(C.azz,C.cream,on*(1-K(gt,tP+.3,.4))):'#2b4a6a');if(on>0){T('LINK',0,-20,34,C.ink,{f:'OSB'});ln([[-20,10],[0,30],[30,-10]],C.grn,8)}
   ell(-60*sd+0,40,30,50,C.skin);X.restore()}
  // forbindelses-bue
  const kl=K(gt,tLk,.35);if(kl>0){X.setLineDash([18,14]);X.lineDashOffset=-gt*120;X.strokeStyle=C.yel;X.lineWidth=10;X.beginPath();X.moveTo(300,1300);X.quadraticCurveTo(540,1040,300+480*kl,1300-0*kl);X.stroke();X.setLineDash([])}})}
// ---------------- 5 LA BANDA: crewet lander ét pr. ord ----------------
function s5(lt,gt,i){const tw=[wt(i,'la'),wt(i,'rue'),wt(i,'la',1),wt(i,'vraie')];
 L(0,()=>{rays(540,900,22,'#1f3d75','#28488a',gt*.05);});
 L(.3,()=>{sign(540,800,.8,['LA','RUE','LA','VRAIE'],BK(gt));rect(-200,1640,1480,200,C.red);htPoly([[-200,1640],[1280,1640],[1280,1700],[-200,1700]],C.ink,.4)});
 L(.8,()=>{const xs=[200,420,650,870],opt=[{cap:C.red},{hood:1,dark:1},{mask:C.ink,cap:C.ink},{hood:1,dark:1}];
  tw.forEach((tt,k)=>{const kk=K(gt,tt-.12,.14);if(kk<=0)return;const y=1660-700*(1-eo(kk));const sq=1+.08*BK(gt)*(kk>=1);
   X.save();X.translate(xs[k],y);X.scale(1/sq,sq);guy(0,0,.95,Object.assign({col:'#141826',pant:'#0e1019',skin:'#2a2230',shoe:C.cream,hair:true,dir:k%2?-1:1,aR:.25,aL:-.15},opt[k]));X.restore();
   if(kk>=1)shadowE(xs[k],1665,110,16,.5)})})}
// ---------------- 6 SPEDIZIONE: brormand sendes på kortet ----------------
const ITALY=[[330,700],[700,690],[690,760],[640,800],[660,880],[720,960],[790,1030],[860,1090],[935,1100],[905,1140],[980,1180],[1030,1240],[1000,1262],[940,1212],[880,1205],[860,1262],[830,1332],[800,1422],[782,1462],[742,1442],[760,1382],[740,1322],[700,1252],[640,1182],[590,1112],[520,1042],[460,962],[400,882],[340,800],[300,760]];
function s6(lt,gt,i){const tB=wt(i,'brormand'),tS=wt(i,'sendt'),tV=wt(i,'ved'),tN=wt(i,'nemt');
 L(0,()=>{rect(-200,-200,1480,2400,'#2a79b8');X.strokeStyle='rgba(255,255,255,.14)';X.lineWidth=4;for(let y=660;y<1700;y+=40){X.beginPath();for(let x=-20;x<1100;x+=30){const yy=y+Math.sin(x*.03+y)*5;x<0?X.moveTo(x,yy):X.lineTo(x,yy)}X.stroke()}
  // kompasrose
  X.save();X.translate(170,1560);X.rotate(gt*.1);for(let k=0;k<4;k++){X.rotate(PI/2);poly([[0,-110],[18,0],[-18,0]],k%2?C.cream:C.red)}X.restore();circ(170,1560,14,C.ink)});
 L(.3,()=>{poly(ITALY.map(([x,y])=>[x+8,y+10]),'rgba(0,0,0,.3)');poly(ITALY,C.cream);htPoly(ITALY.slice(12,24),C.terra,.35);
  poly([[640,1470],[780,1490],[730,1560],[620,1540]],C.cream);ell(330,1160,40,90,C.cream);
  circ(650,1180,14,C.red);T('NAPOLI',600,1192,34,C.ink,{f:'OSB',al:'right'});
  // ruten
  const pts=[[650,1180],[600,1080],[520,980],[470,870],[520,780],[620,720]];const kr=K(gt,tB,tV-tB);
  X.setLineDash([16,14]);X.strokeStyle=C.red;X.lineWidth=9;X.beginPath();pts.forEach(([x,y],k)=>k?X.lineTo(x,y):X.moveTo(x,y));X.stroke();X.setLineDash([]);
  // mål: rødt kryds + revner på "nemt"
  const kn=POP(gt,tN,.2);if(kn>0){X.save();X.translate(620,720);X.scale(kn,kn);ln([[-40,-40],[40,40]],C.red,16);ln([[40,-40],[-40,40]],C.red,16);X.restore();for(let k=0;k<5;k++){const a=k*1.3;ln([[620,720],[620+Math.cos(a)*90*kn,720+Math.sin(a)*90*kn]],C.ink,4)}}
  // frimærket med brormand følger ruten
  const e=eio(kr);const seg=e*(pts.length-1),si=Math.min(pts.length-2,Math.floor(seg)),f=seg-si;const px=lerp(pts[si][0],pts[si+1][0],f),py=lerp(pts[si][1],pts[si+1][1],f);
  const kp=POP(gt,tB-.1,.2);if(kp>0){X.save();X.translate(px+120,py+20);X.rotate(-.08);X.scale(kp,kp);
   rect(-96,-118,192,236,C.cream);for(let k=0;k<12;k++){circ(-96+k*17.5,-118,7,'#2a79b8');circ(-96+k*17.5,118,7,'#2a79b8');circ(-96,-118+k*21.5,7,'#2a79b8');circ(96,-118+k*21.5,7,'#2a79b8')}
   rect(-78,-100,156,170,C.yel);guy(0,140,.36,{col:C.navy,hood:1,face:C.dskin,pant:C.navy});T('ESPRESSO',0,98,26,C.red,{f:'OSB',ls:2});X.restore()}
  stamp('SPEDITO',760,1330,84,C.red,K(gt,tS,.2),-.18)})}
// ---------------- 7 LA SLOT: Coin Master uden gevinst ----------------
function reelSym(k,x,y,s){X.save();X.translate(x,y);X.scale(s,s);const m=((k%5)+5)%5;
 if(m===0)T('7',0,40,120,C.red,{sh:C.ink,sd:4});else if(m===1){ln([[0,-50],[-24,10]],C.grn,8);ln([[0,-50],[26,14]],C.grn,8);circ(-26,22,26,C.red);circ(28,26,26,C.red)}
 else if(m===2){X.fillStyle=C.yel;X.beginPath();X.moveTo(-40,30);X.quadraticCurveTo(-40,-50,0,-50);X.quadraticCurveTo(40,-50,40,30);X.closePath();X.fill();circ(0,36,12,C.yel)}
 else if(m===3){rr(-56,-30,112,60,8,C.navy);T('BAR',0,16,40,C.cream,{f:'OSB'})}else{circ(0,0,46,C.gold);circ(0,0,34,'#e8bd55');T('$',0,18,48,'#8a6420',{f:'OSB'})}X.restore()}
function s7(lt,gt,i){const tC=wt(i,'coinmaster'),tM=wt(i,'mario'),st=[wt(i,'hos'),wt(i,'der'),wt(i,'noget')],tH=wt(i,'hent');
 L(0,()=>{rays(540,1000,28,'#3d2450','#4b2e5e',gt*.06)});
 L(.5,()=>{shadowE(560,1640,380,40,.5);rr(230,700,620,940,50,C.red);rr(250,720,580,900,40,'#e0493a');htPoly([[640,720],[830,720],[830,1620],[640,1620]],C.ink,.3);
  // top-skilt med pærer
  rr(270,700,540,150,60,C.cream);T('COIN MASTER',540,800,62,C.red,{f:'OSB',ls:3});for(let k=0;k<14;k++){const on=(k+Math.floor(gt/BEAT))%2;circ(300+k*37,724,9,on?C.yel:'#8a6a3a');circ(300+k*37,826,9,on?'#8a6a3a':C.yel)}
  // hjul
  rr(300,900,480,300,20,C.ink);for(let r=0;r<3;r++){const rx=320+r*156,spinning=gt>=tC&&gt<st[r];rect(rx,920,140,260,C.cream);
   X.save();X.beginPath();X.rect(rx,920,140,260);X.clip();if(spinning){const off=(gt*2600)%130;for(let k=-1;k<4;k++)reelSym(k+r,rx+70,940+k*130+off,.9);X.globalAlpha=.5;rect(rx,920,140,260,'rgba(251,241,220,.6)');X.globalAlpha=1}
   else{const fin=gt>=st[r]?[3,0,4][r]:r+1;const b=gt>=st[r]?16*Math.exp(-(gt-st[r])*12)*Math.cos((gt-st[r])*40):0;reelSym(fin,rx+70,1050+b,1);reelSym(fin+1,rx+70,920+b-20,.9);reelSym(fin+4,rx+70,1180+b+20,.9)}X.restore();
   htPoly([[rx,920],[rx+140,920],[rx+140,960],[rx,960]],C.ink,.5);htPoly([[rx,1140],[rx+140,1140],[rx+140,1180],[rx,1180]],C.ink,.5)}
  ln([[300,1050],[780,1050]],'rgba(216,57,45,.7)',5);
  // display
  rr(330,1240,420,90,12,'#101418');const lost=gt>=st[2];T(lost?'VINCITA: 0':'GIRA...',540,1305,52,lost?C.red:C.yel,{f:'OSB',ls:3});
  // bakke (tom) + mønt der triller væk
  rr(360,1440,360,100,24,C.ink);rr(380,1460,320,60,18,'#2a2a33');
  const kc=K(gt,tH-.3,.8);if(kc>0&&kc<1){const cx=lerp(540,1150,kc),cy=1500-Math.abs(Math.sin(kc*9))*40*(1-kc);X.save();X.translate(cx,cy);X.rotate(kc*14);ell(0,0,30,30,C.gold);ell(0,0,20,20,'#e8bd55');X.restore()}
  // håndtag
  const pl=Math.sin(PI*K(gt,tM-.05,.4));rr(850,900,40,240,16,'#9aa0a8');X.save();X.translate(870,1020);X.rotate(-.1+1.9*pl);ln([[0,0],[0,-230]],'#c8ccd0',18);circ(0,-240,40,C.red);circ(-10,-250,12,'#f07060');X.restore()})}
// ---------------- 8 NIENTE: tomme lommer ----------------
function s8(lt,gt,i){const tN=wt(i,'nej'),tG=wt(i,'noget'),tH=wt(i,'hent');
 L(0,()=>rays(540,1100,24,'#f4b733','#f7c95e',-gt*.05));
 L(.8,()=>{const sh=Math.sin(K(gt,tN,.5)*PI*4)*14*(1-K(gt,tN+.3,.3));
  shadowE(540,1690,200,22,.45);
  const g=guy(540+sh,1690,1.3,{col:C.navy,pant:'#30384c',shoe:C.cream,aL:.55,eL:-.3,aR:-.55,eR:.3,hairc:C.ink});
  // lommernes for (hvide, vendt ud)
  for(const [hx,hy,sd] of [[g.hL[0],g.hL[1],-1],[g.hR[0],g.hR[1],1]]){X.save();X.translate(hx,hy+20);X.rotate(sd*.2);poly([[-34,0],[34,0],[26,80],[-26,80]],C.cream);htPoly([[0,0],[34,0],[26,80],[0,80]],C.ink,.25);X.restore()}
  // møl flyver ud
  const km=K(gt,tG-.1,1.2);if(km>0&&km<1){const mx=g.hR[0]+40+km*200+Math.sin(km*20)*30,my=g.hR[1]-km*700;const fl=Math.sin(gt*40)>0?1:.3;X.save();X.translate(mx,my);ell(0,0,10,22,'#8a8070');ell(-16,-6,18,26*fl,'#b0a690',-.4);ell(16,-6,18,26*fl,'#b0a690',.4);X.restore()}
  stamp('NIENTE',540,1240,150,C.red,K(gt,tH,.2),-.14)})}
// ---------------- 9 AMORE E MOTORI: hun vil dø for mig -> Audi ----------------
function s9(lt,gt,i){const tD=wt(i,'dø'),tJ=wt(i,'jeg'),tT=wt(i,'triller'),tA=wt(i,'audi');
 const sc=eio(K(gt,tJ-.22,.36));X.translate(0,-1920*sc);
 L(0,()=>{bands(-200,1500,['#3f2652','#4b2e5e','#6a3260','#8e3a5c','#b8434f','#d65a45','#e57a3e','#f0a03e']);bands(1500,3300,['#f0a03e','#e88a3c','#d0663e','#9c4a48','#5c3450','#3a2646'])});
 L(.25,()=>{circ(540,1500,190,C.yel);circ(540,1500,150,'#f8d36a');rect(-200,1500,1480,240,'#2c3c78');for(let k=0;k<8;k++)rect(540-150+k*14,1520+k*24,300-k*28,8,'#f8d36a')});
 L(.8,()=>{const kd=K(gt,tD,.3),hb=1+.07*BK(gt);
  const g=lady(540,1700,1.15,{col:C.cream,hair:C.ink,aL:1.2,eL:.9,aR:-1.2,eR:-.9});
  X.save();X.translate(540,1250);X.scale(hb,hb);X.shadowColor='rgba(0,0,0,.4)';X.shadowOffsetY=10;heart(0,0,250,C.red);X.shadowColor='transparent';htEll(60,20,90,80,C.ink,.25);X.restore();
  if(kd>0){X.save();X.translate(540,1290);X.scale(kd,1);poly([[-300,-40],[300,-40],[330,0],[300,40],[-300,40],[-330,0]],C.cream);poly([[-330,0],[-380,-30],[-360,0],[-380,30]],'#d8c8a6');poly([[330,0],[380,-30],[360,0],[380,30]],'#d8c8a6');T('FINO ALLA MORTE',0,16,50,C.navy,{f:'OSB',ls:3});X.restore()}});
 // del 2 (længere nede): kystvejen og Audi'en
 L(.6,()=>{X.translate(0,1920);bands(-200,1250,['#3a2646','#5c3450','#8a4450','#b85a48','#d8703e','#e88a3c']);circ(820,1180,120,'#f8d36a');rect(-200,1250,1480,500,'#3a3a44');for(let k=0;k<8;k++)rect(-100+((k*200-gt*900)%1600+1600)%1600-200,1480,120,14,C.cream);rect(-200,1240,1480,16,C.lgry);
  const kr=eo(K(gt,tT-.3,tA-tT+.3)),cx=lerp(-700,540,kr),rot=-cx/90;
  if(gt>=tT-.5)audi(cx,1450,.95,{col:'#7f878e',rot,lights:1,rings:true});
  const ka=POP(gt,tA,.22);if(ka>0){X.save();X.translate(540,1010);X.scale(ka,ka);rings4(0,0,1.55,C.cream);X.restore()}})}
// ---------------- 10 SPORT: i bilen – Sportmode S ----------------
function s10(lt,gt,i,t){const tLv=wt(i,'love'),tSp=wt(i,'sportmode'),tS=wt(i,'s'),tH=wt(i,'hurtig'),tB=wt(i,'bil');
 const sp=60+120*K(gt,tS,.6)+120*eo(K(gt,tH-.1,.5));const v=sp/60;
 L(0,()=>{bands(-200,1000,['#0b1026','#0f1530','#141c3d','#1b2550','#2a2c58']);
  // vejen i perspektiv
  poly([[540,900],[540,900],[1300,1700],[-220,1700]],'#23232c');const ph=pp(gt*v*.9);
  for(let k=0;k<7;k++){const u=pp(k/7+ph),z=u*u,y=900+800*z,w=6+60*z;rect(540-w/2,y,w,40*z+4,C.yel)}
  for(let k=0;k<6;k++){const u=pp(k/6+ph*1.3),z=u*u;for(const sd of [-1,1]){const x=540+sd*(30+900*z),y=900+500*z-260*z;ln([[x,y+400*z],[x,y]],C.lgry,4+10*z);circ(x-sd*40*z,y,6+30*z,'#ffe9a8')}}
  if(sp>150)speedLines(0,720,1080,500,gt,'rgba(251,241,220,.35)',12,9)});
 L(.6,()=>{// instrumentbræt
  X.fillStyle='#1a1a22';X.beginPath();X.moveTo(-200,1180);X.quadraticCurveTo(540,1080,1280,1180);X.lineTo(1280,1760);X.lineTo(-200,1760);X.closePath();X.fill();htPoly([[-200,1300],[1280,1300],[1280,1760],[-200,1760]],C.ink,.4);
  const cx=430,cy=1440,r=230,on=K(gt,tSp,.25);circ(cx,cy,r+18,on>0?mixC('#3a3a44',C.red,on):'#3a3a44');circ(cx,cy,r,C.cream);circ(cx,cy,r-26,'#f6ecd2');
  for(let k=0;k<=16;k++){const a=PI*.75+k/16*PI*1.5,r1=r-30,r2=r-(k%2?50:70);ln([[cx+Math.cos(a)*r1,cy+Math.sin(a)*r1],[cx+Math.cos(a)*r2,cy+Math.sin(a)*r2]],k>12?C.red:C.ink,k%2?4:8);
   if(k%2===0)T(String(k*20),cx+Math.cos(a)*(r-100),cy+Math.sin(a)*(r-100)+12,30,C.ink,{f:'OSB'})}
  const na=PI*.75+cl(sp/320)*PI*1.5+Math.sin(gt*30)*.01*v;ln([[cx,cy],[cx+Math.cos(na)*(r-40),cy+Math.sin(na)*(r-40)]],C.red,10);circ(cx,cy,22,C.ink);T(Math.round(sp)+' KM/H',cx,cy+130,38,C.ink,{f:'OSB'});
  // gearvælger P R N D S
  rr(760,1250,180,400,30,'#26262f');['P','R','N','D','S'].forEach((L_,k)=>{const lit=L_==='S'?K(gt,tS,.12):L_==='D'?1-K(gt,tS,.12):0;T(L_,850,1320+k*72,62,lit>0?mixC('#6a6a78',L_==='S'?C.red:C.cream,lit):'#6a6a78',{f:'OSB'})});
  const ks=POP(gt,tS,.2);if(ks>0)burst(850,1040,120*ks,C.red,'S',C.cream,12,.1);
  // speil med hjerte-duft på "love"
  rr(620,650,300,70,20,'#2a2a33');rr(632,660,276,50,14,'#4a5a8a');const kl=K(gt,tLv-.1,.25);if(kl>0){const sw=Math.sin(gt*5)*.3;X.save();X.translate(760,720);X.rotate(sw);ln([[0,0],[0,90*kl]],C.cream,3);heart(0,140*kl,110*kl,C.red);X.restore()}})}
// ---------------- 11 ROMANZO: natten ved vandet, bilen ryster ----------------
function s11(lt,gt,i){const tR=wt(i,'romance'),tRy=wt(i,'ryster'),tSp=wt(i,'sportmode'),tS=wt(i,'s');
 L(0,()=>{bands(-200,1200,['#0d1030','#121640','#18204e','#1f2a5e']);circ(800,800,90,C.cream);circ(830,780,80,'#d8ccb0');for(let k=0;k<40;k++){const r=R(k*3);circ(r()*1080,660+r()*480,2+r()*3,`rgba(251,241,220,${.5+.5*Math.sin(gt*3+k)})`)}});
 L(.15,()=>{X.save();X.globalAlpha=.9;vesuvius(260,1220,.8,gt);X.restore();rect(-200,1220,1480,180,'#162a5a');for(let k=0;k<6;k++)rect(760-30+Math.sin(gt*2+k)*20,1240+k*24,60+k*6,6,C.cream)});
 L(.55,()=>{rect(-200,1400,1480,320,'#2b2b36');for(let x=-40;x<1120;x+=60)rect(x,1380,10,40,C.lgry);rect(-200,1376,1480,10,C.lgry);
  const shake=gt>=tRy-.05&&gt<tS+.6?BK(gt):0;const lit=K(gt,tSp,.2);
  audi(500,1610-26*shake,.82,{col:'#3a3f48',rot:0,tail:lit>0,lights:1,rings:true});
  const kn=POP(gt,tS,.2);if(kn>0){X.save();X.translate(500,1080);X.scale(kn,kn);circ(0,0,92,C.red);circ(0,0,78,'#1a1a22');T('S',0,40,120,C.red);X.restore();X.save();X.globalCompositeOperation='lighter';circ(500,1080,190*kn,'rgba(255,60,40,.18)');X.restore()}
  // hun danser ved bilen
  const sw=gt>=tRy-.1?Math.sin(gt*TAU/BEAT/2):0;lady(950,1710,.78,{col:C.red,hair:C.ink,dir:-1,sway:sw,aL:2.6+sw*.3,eL:.2,aR:-2.6+sw*.3,eR:-.2})});
 L(1,()=>{// roser i forgrunden der springer ud på "romance"
  const kr=POP(gt,tR,.3);for(let k=0;k<5;k++){const rx=60+k*80,ry=1660-(k%2)*50,s=(.6+.4*((k*7)%3)/2)*kr;if(s<=0)continue;ln([[rx,ry+80],[rx,ry]],C.grn,8);ell(rx-24,ry+40,24,10,C.grn,-.5);circ(rx,ry,46*s,C.dred);circ(rx,ry,32*s,C.red);X.strokeStyle=C.dred;X.lineWidth=4;X.beginPath();X.arc(rx,ry,18*s,0,5);X.stroke()}
  for(let k=0;k<6;k++){const u=pp(gt*.35+k/6);if(gt<tR)continue;heart(180+k*130+Math.sin(u*6+k)*30,1500-u*800,40*(1-u)+10,`rgba(216,57,45,${1-u})`)}})}
// ---------------- 12 TURBO S: New Balance -> fartkamera BRAM -> 911 Turbo S ----------------
function nbShoe(x,y,s,flip){X.save();X.translate(x,y);X.scale(s*(flip?-1:1),s);shadowE(0,8,250,20,.5);
 X.fillStyle=C.cream;X.beginPath();X.moveTo(-240,0);X.lineTo(250,0);X.quadraticCurveTo(270,-30,240,-50);X.lineTo(-230,-60);X.quadraticCurveTo(-260,-30,-240,0);X.fill();
 for(let k=0;k<8;k++)ln([[-210+k*55,-30],[-190+k*55,-14]],C.lgry,4);
 X.fillStyle='#a6a8ab';X.beginPath();X.moveTo(-230,-60);X.lineTo(240,-50);X.quadraticCurveTo(250,-120,150,-150);X.lineTo(40,-230);X.lineTo(-120,-250);X.quadraticCurveTo(-240,-250,-240,-150);X.closePath();X.fill();
 poly([[150,-150],[240,-50],[140,-55],[90,-120]],'#7c7f84');poly([[-240,-150],[-160,-240],[-120,-250],[-140,-60],[-230,-60]],'#7c7f84');poly([[40,-230],[-60,-246],[-40,-120]],'#c9cacc');
 for(let k=0;k<5;k++)ln([[30-k*28,-220+k*6],[60-k*28,-200+k*6]],C.cream,7);
 // N
 X.save();X.translate(-10,-130);X.rotate(-.05);const n=[[-70,50],[-46,-60],[-16,-60],[24,10],[42,-60],[68,-60],[44,50],[18,50],[-20,-16],[-38,50]];poly(n.map(([a,b])=>[a+5,b+5]),C.cream);poly(n,C.navy);X.restore();
 htPoly([[-240,-150],[-200,-60],[-230,-60]],C.ink,.3);X.restore()}
function s12(lt,gt,i){const tNy=wt(i,'ny'),tBa=wt(i,'balance'),tJ=wt(i,'jeg'),tF=wt(i,'fanger'),tBr=wt(i,'bram'),tT=wt(i,'turbo'),tS=wt(i,'s');
 const sc=eio(K(gt,tJ-.2,.3));X.translate(0,-1920*sc);
 L(0,()=>{rays(540,1150,24,'#3a8fd0','#4fa3e3',gt*.04);X.translate(0,1920);bands(-200,1600,['#f4b733','#f2a43a','#ea8a3a','#d8703a','#b85a3c'])});
 L(.6,()=>{const k1=K(gt,tNy-.12,.12),k2=K(gt,tBa-.12,.12);
  if(k2>0)nbShoe(600,1460-700*(1-k2),1.25,false);if(k1>0)nbShoe(470,1560-800*(1-k1),1.45,false);
  });
 L(.5,()=>{X.translate(0,1920);rect(-200,1300,1480,500,'#3a3a44');rect(-200,1290,1480,14,C.lgry);for(let k=0;k<9;k++)rect(((k*180-gt*1400)%1620+1620)%1620-200,1500,110,14,C.cream);
  // fartkamera
  ln([[170,1300],[170,1000]],'#5a5e66',16);rr(100,900,150,110,10,'#c9c6bd');rr(110,910,130,90,8,'#8d9096');circ(175,955,30,C.ink);circ(175,955,16,'#2a4a7a');
  const kf=K(gt,tBr,.25);if(kf>0&&kf<1){X.save();X.globalCompositeOperation='lighter';circ(175,955,500*kf,`rgba(255,255,255,${.7*(1-kf)})`);X.restore()}
  const kb=POP(gt,tBr,.2);if(kb>0)burst(330,790,150*kb*(1-K(gt,tT+.4,.4)*.0),C.yel,'BRAM!',C.red,14,-.15);
  // 911'eren
  const ki=eo(K(gt,tF-.25,tBr-tF+.25)),cx=lerp(1700,560,ki),kt=POP(gt,tT,.2),s=.95+.12*kt*(1-K(gt,tT+.3,.5)*.5);
  const rev=gt>=tS?Math.sin(gt*50)*3:0;
  if(gt>=tF-.3){if(gt>=tT)speedLines(-100,1050,1300,400,gt,'rgba(251,241,220,.6)',14,5);
   p911(cx+rev,1450,s,{col:'#c3c7cd',rot:-gt*30*(ki<1||gt>=tT?1:0),tail:gt>=tT});
   if(gt>=tS){const fk=pp(gt*8);X.save();X.globalCompositeOperation='lighter';poly([[cx-450*s,1390],[cx-560*s-80*fk,1380],[cx-450*s,1370]],'rgba(255,170,60,.9)');X.restore()}}
  const ks=POP(gt,tS,.22);if(ks>0){X.save();X.translate(820,870);X.rotate(.12);X.scale(ks,ks);circ(0,0,150,C.red);circ(0,0,128,C.cream);T('S',0,68,200,C.red,{sh:C.ink,sd:6});X.restore()}})}
// ---------------- 13 IL FREDDO: Cole Palmer fryser ----------------
function s13(lt,gt,i){const tP=wt(i,'popping'),tCo=wt(i,'cole'),tPa=wt(i,'palmer'),tL=wt(i,'link');
 L(0,()=>{bands(-200,1720,['#b9dcee','#c6e3f1','#d3eaf4','#c6e3f1','#b9dcee']);for(let k=0;k<50;k++){const r=R(k*5),fy=pp(r()+gt*.08)*1300+640,fx=r()*1080+Math.sin(gt+k)*20;star5(fx,fy,6+r()*8,'#ffffff')}});
 L(.8,()=>{const jit=gt>=tCo?(Math.floor(gt*15)%2?5:-5):0;
  shadowE(540,1700,220,22,.4);
  guy(540+jit,1700,1.35,{col:'#1f4fa0',pant:C.cream,shoe:C.ink,hairc:'#5a3a24',aL:.32,eL:1.95,aR:-.32,eR:-1.95,num:'20',numc:C.cream});
  // frost-ånde
  if(gt>=tCo)for(let k=0;k<3;k++){const u=pp(gt*1.2+k/3);circ(620+u*90,920-u*40,10+u*30,`rgba(255,255,255,${.7*(1-u)})`)}
  // is-krystaller vokser ind fra kanterne på "Palmer"
  const kp=K(gt,tPa,.4);if(kp>0){X.fillStyle='rgba(255,255,255,.85)';for(let k=0;k<22;k++){const r=R(k*9),side=k%2,y=660+r()*1000,l=(60+r()*160)*kp;X.beginPath();const x0=side?1080:0,d=side?-1:1;X.moveTo(x0,y-16);X.lineTo(x0+d*l,y+(r()-.5)*30);X.lineTo(x0,y+16);X.closePath();X.fill()}}
  const kpop=POP(gt,tP,.2);if(kpop>0)burst(230,820,130*kpop,C.yel,'POP!',C.red,12,-.2);
  // dap på "link up"
  const kl=eo(K(gt,tL-.15,.2));if(kl>0){for(const sd of [-1,1]){X.save();X.translate(540+sd*(70+400*(1-kl)),1500);X.scale(sd,1);rect(-500,-40,440,80,sd<0?C.navy:C.red);rr(-80,-60,110,120,40,C.skin);for(let f=0;f<4;f++)ell(20,-40+f*27,14,12,mixC(C.skin,'#000',.15));X.restore()}
   if(kl>=1){const kk=K(gt,tL+.05,.3);if(kk<1)for(let k=0;k<8;k++){const a=k/8*TAU;ln([[540+Math.cos(a)*90,1500+Math.sin(a)*90],[540+Math.cos(a)*(90+80*kk),1500+Math.sin(a)*(90+80*kk)]],C.yel,8)}}}})}
// ---------------- 14 LA FUGA: 5½ år og flugtplanen ----------------
function s14(lt,gt,i){const tR=wt(i,'ricky'),tA=wt(i,'afsoner'),tF=wt(i,'fem'),tH=wt(i,'halvt'),tLi=wt(i,'lincoln');
 L(0,()=>{rect(-200,-200,1480,2400,'#4d5a50');for(let y=620;y<1720;y+=50)ln([[-20,y],[1100,y]],'rgba(0,0,0,.22)',3);
  rr(390,640,300,170,10,'#1a2040');for(let k=0;k<5;k++)rect(410+k*60,640,14,170,'#2a2f3a');X.save();X.globalAlpha=.18;poly([[400,810],[690,810],[900,1500],[380,1500]],C.cream);X.restore()});
 L(.4,()=>{// streger på væggen
  const n=Math.floor(28*K(gt,tA,tH-tA+.1));X.save();X.translate(200,980);for(let k=0;k<n;k++){const g=Math.floor(k/5),j=k%5,gx=(g%4)*170,gy=Math.floor(g/4)*150;if(j<4)ln([[gx+j*28,gy],[gx+j*28+4,gy+110]],C.cream,7);else ln([[gx-10,gy+80],[gx+110,gy+20]],C.cream,7)}X.restore();
  const kf=POP(gt,tF,.2);if(kf>0){X.save();X.translate(720,1330);X.rotate(-.08);X.scale(kf,kf);T('5½',0,60,220,C.cream);X.strokeStyle=C.cream;X.lineWidth=8;X.beginPath();X.ellipse(0,-10,170,130,0,0,TAU);X.stroke();T('ÅR',0,160,60,C.cream,{f:'OSB'});X.restore()}
  // blueprint på "Lincoln"
  const kb=eo(K(gt,tLi-.15,.3));if(kb>0){X.save();X.translate(1300*(1-kb),0);X.rotate(-.04);rect(140,700,800,900,'#2456a0');X.strokeStyle='rgba(255,255,255,.18)';X.lineWidth=2;for(let x=140;x<=940;x+=40)ln([[x,700],[x,1600]],'rgba(255,255,255,.15)',2);for(let y=700;y<=1600;y+=40)ln([[140,y],[940,y]],'rgba(255,255,255,.15)',2);
   X.strokeStyle=C.cream;X.lineWidth=6;X.strokeRect(200,760,680,780);ln([[200,1000],[560,1000],[560,760]],C.cream,6);ln([[560,1240],[880,1240]],C.cream,6);ln([[360,1000],[360,1540]],C.cream,6);
   T('CELLA 40',280,900,34,C.cream,{f:'OSB'});T('USCITA',760,1420,34,C.cream,{f:'OSB'});
   const kr=K(gt,tLi,.35);X.setLineDash([20,14]);X.strokeStyle=C.red;X.lineWidth=12;X.beginPath();const pts=[[280,940],[280,1120],[460,1120],[460,1360],[760,1360],[820,1500]];let tot=0;for(let k=1;k<pts.length;k++)tot+=Math.hypot(pts[k][0]-pts[k-1][0],pts[k][1]-pts[k-1][1]);X.lineDashOffset=0;
   X.moveTo(...pts[0]);let left=tot*kr;for(let k=1;k<pts.length&&left>0;k++){const d=Math.hypot(pts[k][0]-pts[k-1][0],pts[k][1]-pts[k-1][1]),f=Math.min(1,left/d);X.lineTo(lerp(pts[k-1][0],pts[k][0],f),lerp(pts[k-1][1],pts[k][1],f));left-=d}X.stroke();X.setLineDash([]);
   if(kr>=1){burst(820,1500,70,C.red,'',C.cream,10)}X.restore()}});
 L(1,()=>{// tremmer slår ned på "Ricky"
  const kd=eo(K(gt,tR-.15,.18));X.save();X.translate(0,-1400*(1-kd));for(let k=0;k<7;k++){rect(40+k*165,600,34,1120,'#20242c');rect(46+k*165,600,8,1120,'#5a606c')}rect(-200,660,1480,30,'#20242c');rect(-200,1640,1480,30,'#20242c');X.restore()})}
// ---------------- 15 LA NOTTE: vi så dem, tog fat, youngin skyder lygten ud ----------------
function s15(lt,gt,i){const tS=wt(i,'så'),tH=wt(i,'hurtigt'),tF=wt(i,'fat'),tO=wt(i,'ordnede'),tY=wt(i,'youngin');
 const shots=[tO,tO+.24,tY-.06,tY+.12];
 L(0,()=>{bands(-200,1300,['#1a0f22','#22132c','#2a1830','#341c38']);for(let k=0;k<6;k++){const bx=-40+k*200,bh=300+((k*137)%5)*70;rect(bx,1300-bh,180,bh,'#130b18');for(let w=0;w<8;w++)if((k+w)%3)rect(bx+20+(w%3)*55,1300-bh+30+Math.floor(w/3)*80,30,44,'rgba(244,183,51,.4)')}});
 L(.35,()=>{rect(-200,1300,1480,420,'#24202a');rect(-200,1290,1480,16,'#4a4450');
  // lygte og modstandere
  const out=gt>=shots[2]+.03;ln([[830,1300],[830,860],[770,850]],C.ink,12);rr(730,836,80,30,6,C.ink);if(!out){X.save();X.globalAlpha=.25;poly([[740,866],[800,866],[960,1300],[580,1300]],C.yel);X.restore();circ(770,866,12,C.yel)}
  sparks(770,860,K(gt,shots[2]+.03,.5),3);
  const run=K(gt,shots[0],.9);for(let k=0;k<3;k++)guy(740+k*110+run*500,1310,.5,{col:'#120a16',pant:'#0a0610',skin:'#150c18',dir:1,walk:run>0?gt*16+k:0,hair:true,cap:k===1?'#120a16':null});
  // kuglehuller i et skilt
  rr(560,1000,180,120,10,C.cream);T('BAR',650,1080,60,C.purp);shots.forEach((st,k)=>{if(gt>=st+.03&&k!==2)bulletHole2(590+k*45,1030+(k%2)*40)})});
 L(.9,()=>{// kikkert-vignet på "så dem"
  const kb=K(gt,tS-.05,.12)*(1-K(gt,tH-.1,.15));
  // hånd tager fat om pistolen i bukselinningen
  const kh=eo(K(gt,tH-.1,.25))*(1-K(gt,tO-.1,.2));if(kh>0){X.save();X.translate(700,1760-330*kh);X.scale(1.45,1.45);rect(-400,0,800,400,'#151520');rect(-400,-10,800,20,'#2a2a38');pistol(40,-20,1.6,-PI/2+.15,C.ink,{hl:'#555a66'});
   const grab=K(gt,tF,.1);ell(60-10*grab,40-40*grab,70,58,C.skin);for(let f=0;f<4;f++)ell(14+f*28-10*grab,0-40*grab,15,22,mixC(C.skin,'#000',.12));X.restore()}
  // youngin skyder (mod lygten og skiltet, ikke mod folk)
  const ky=eo(K(gt,tO-.2,.25));if(ky>0){const g=guy(lerp(-200,250,ky),1700,1.05,{col:C.red,pant:C.ink,hood:1,dark:1,shoe:C.cream,aR:PI/2+.12,eR:0,aL:.1});
   const a=-.32;pistol(g.hR[0]-4,g.hR[1]+6,1.05,a,C.ink,{hl:'#55586a'});shots.forEach(st=>{const k=K(gt,st,.1);if(k>0&&k<1){flash(g.hR[0]+120*Math.cos(a),g.hR[1]+120*Math.sin(a)-10,a,60,k);ln([[g.hR[0]+140,g.hR[1]-50],[lerp(g.hR[0]+140,780,k),lerp(g.hR[1]-50,880,k)]],'rgba(255,226,140,.9)',5)}})}
  if(kb>0){X.save();X.globalAlpha=kb;X.fillStyle='#08050c';X.beginPath();X.rect(-200,-200,1480,2400);X.arc(720,1170,190,0,TAU,true);X.arc(960,1170,190,0,TAU,true);X.fill('evenodd');X.strokeStyle='#1a1420';X.lineWidth=26;X.beginPath();X.arc(720,1170,190,0,TAU);X.stroke();X.beginPath();X.arc(960,1170,190,0,TAU);X.stroke();X.restore()}})}
function bulletHole2(x,y){circ(x,y,12,C.ink);for(let k=0;k<5;k++){const a=k*1.25+.3;ln([[x+Math.cos(a)*12,y+Math.sin(a)*12],[x+Math.cos(a)*30,y+Math.sin(a)*30]],C.ink,3)}}
// ---------------- 16 VELOCITÀ: hop direkte ind i Mbappe ----------------
function s16(lt,gt,i){const tB=wt(i,'brormand'),tH1=wt(i,'hop'),tH2=wt(i,'hop',1),tM=wt(i,'mbappe');
 L(0,()=>{rays(540,1000,26,'#3a8fd0','#4fa3e3',gt*.05);rect(-200,1260,1480,500,'#8a8f98')});
 L(.5,()=>{const go=eio(K(gt,tM-.05,.5)),bob=gt>=tH2?BK(gt)*18:0;const cx=520+900*go;
  if(go>0)speedLines(-200,980,cx+200,300,gt,'rgba(251,241,220,.7)',12,3);
  p911(cx,1260-bob,.9,{col:C.red,badge:false,rot:-gt*30*go,tail:1,num:()=>{circ(40,-120,58,C.cream);T('10',40,-96,70,C.ink,{f:'OSB'});T('MBAPPÉ',-170,-90,54,C.cream,{f:'OSB',ls:3})}});
  if(go>0){for(let k=0;k<8;k++){const r=R(k*11),u=pp(gt*2+r());circ(cx-420-u*300,1250-u*80-r()*40,20+u*50,`rgba(220,200,170,${.7*(1-u)})`)}}
  // brormand løber ind og hopper ned i bilen
  const kr=K(gt,tB-.2,tH1-tB+.2),kj=K(gt,tH1,.35);if(kj<1){const x=lerp(-160,430,eo(kr)),y=1290-260*Math.sin(PI*kj)+120*kj*kj;
   X.save();X.translate(x,y);X.rotate(.3*kj);guy(0,0,.62*(1-.3*kj),{col:C.navy,pant:C.ink,cap:C.yel,shoe:C.cream,walk:kj>0?.8:gt*16,aR:kj>0?-2.6:-.6,aL:kj>0?2.6:.6});X.restore()}
  const kp=POP(gt,tH1+.3,.15)*(1-K(gt,tH1+.5,.2));if(kp>0)burst(520,980,90*kp,C.yel,'HOP',C.red,10,.1)})}
// ---------------- 17 INVERNO: Parajumpers-jakken (med en i lommen) ----------------
function s17(lt,gt,i){const tE=wt(i,'en'),tP=wt(i,'parajumpers'),tJ=wt(i,'jakke');
 L(0,()=>{bands(-200,1720,['#dbe9f1','#d0e2ed','#c5dbe8','#b9d3e4','#aecbdf']);rays(540,1000,30,'rgba(0,0,0,0)','rgba(255,255,255,.18)',gt*.03);for(let k=0;k<60;k++){const r=R(k*7),fy=pp(r()+gt*.1)*1300+640,fx=r()*1080+Math.sin(gt*1.3+k)*14;circ(fx,fy,3+r()*5,'#ffffff')}});
 L(.7,()=>{const pf=1.12*(1+.05*POP(gt,tJ,.25)*(1-K(gt,tJ+.2,.3)));X.save();X.translate(540,980);X.scale(pf,pf);X.translate(-540,-1000);shadowE(540,1350,300,30,.35);
  // ærmer
  for(const sd of [-1,1]){X.save();X.translate(540+sd*230,760);X.rotate(sd*-.18);for(let k=0;k<6;k++)rr(-70,k*92,140,100,46,k%2?'#22324f':'#283a5c');X.restore()}
  // krop med quiltede bånd
  for(let k=0;k<7;k++){const y=740+k*84;rr(300,y,480,96,44,k%2?'#22324f':'#2b3e62');ln([[320,y+30],[760,y+30]],'rgba(255,255,255,.08)',8)}
  htPoly([[600,740],[780,740],[780,1330],[600,1330]],C.ink,.3);ln([[540,740],[540,1330]],'#c8ccd0',6);
  // pelskrave
  for(let k=0;k<18;k++){const a=PI*1.05+k/17*PI*.9;circ(540+Math.cos(a)*190,760+Math.sin(a)*60+60,40,k%2?'#b9b2a6':'#a8a092')}rr(400,640,280,120,60,'#22324f');
  // lomme med pistol-greb på "en"
  rr(620,1150,140,24,8,'#111a2c');const kg=eo(K(gt,tE-.05,.2));if(kg>0){X.save();X.beginPath();X.rect(560,900,300,262);X.clip();X.translate(690,1162+150*(1-kg));X.rotate(-.25);poly([[-40,-170],[34,-170],[46,10],[-28,10]],C.ink);ln([[-22,-158],[-12,0]],'#6a7080',7);for(let k=0;k<5;k++)ln([[-26,-140+k*26],[30,-140+k*26]],'#2c303a',4);X.restore()}
  // runde mærke på ærmet
  const kp=POP(gt,tP,.22),pr=56*(1+.4*kp*(1-K(gt,tP+.25,.3)));X.save();X.translate(300,900);circ(0,0,pr+6,C.cream);circ(0,0,pr,'#c8a24a');circ(0,0,pr*.62,'#22324f');star5(0,0,pr*.4,C.cream);
  X.font=`${Math.round(pr*.22)}px OSB`;X.fillStyle='#22324f';X.textAlign='center';const s='PARAJUMPERS · ';for(let k=0;k<s.length*2;k++){const a=-PI/2+k/(s.length*2)*TAU;X.save();X.rotate(a+PI/2);X.fillText(s[k%s.length],0,-pr*.72);X.restore()}X.restore();
  X.restore()})}
// ---------------- tabel ----------------
const SCENES=[
 {f:s0,ink:'D',cap:['NAPOLI',C.red,C.cream,'Lady · Italia · Europa'],drift:[-50,0,.05]},
 {f:s1,tin:'rip',cap:['IL BOMBER',C.azz,C.cream,'Osimhen · nove'],drift:[40,-20,.06],zc:[640,1110]},
 {f:s2,tin:'zoom',zi:[540,1010],cap:['LUSSO','#d6a640','#16151c','Ferragamo · steak · hummer'],drift:[-40,0,.05]},
 {f:s3,tin:'cut',cap:['IL PICCOLO',C.red,C.cream,'non muoverti più'],drift:[50,0,.07]},
 {f:s4,tin:'pan',cap:['LA STRADA',C.blue,C.cream,'La Rue La Vraie'],drift:[-30,-20,.05]},
 {f:s5,tin:'cut',cap:['LA BANDA',C.red,C.cream,'La Rue La Vraie'],drift:[0,-30,.08]},
 {f:s6,tin:'rip',cap:['SPEDIZIONE',C.blue,C.cream,'brormand · espresso'],drift:[30,30,.06]},
 {f:s7,tin:'pan',cap:['LA SLOT',C.purp,C.cream,'Coin Master'],drift:[-30,0,.05],zc:[540,1490]},
 {f:s8,tin:'zoom',zi:[540,1300],ink:'D',cap:['NIENTE',C.red,C.cream,'niente da prendere'],drift:[0,-30,.06]},
 {f:s9,tin:'rip',cap:['AMORE E MOTORI',C.red,C.cream,'fino alla morte · Audi'],drift:[-30,0,.04],zc:[600,1200]},
 {f:s10,tin:'zoom',zi:[540,900],cap:['SPORT',C.red,C.cream,'Sportmode S'],drift:[0,20,.06]},
 {f:s11,tin:'rip',cap:['ROMANZO',C.purp,C.cream,'Sportmode S'],drift:[-40,0,.05]},
 {f:s12,tin:'paste',cap:['TURBO S',C.red,C.cream,'Ny Balance · bram'],drift:[40,0,.05],zc:[262,1394]},
 {f:s13,tin:'zoom',zi:[540,1000],ink:'D',cap:['IL FREDDO',C.blue,C.cream,'Cole Palmer · venti'],drift:[0,-20,.06]},
 {f:s14,tin:'rip',cap:['LA FUGA',C.navy,C.cream,'cinque anni e mezzo'],drift:[30,0,.05]},
 {f:s15,tin:'pan',cap:['LA NOTTE',C.purp,C.cream,'vi så dem'],drift:[-30,0,.06]},
 {f:s16,tin:'rip',cap:['VELOCITÀ',C.red,C.cream,'hop direct ind'],drift:[30,0,.05]},
 {f:s17,tin:'paste',ink:'D',cap:['INVERNO',C.navy,C.cream,'Parajumpers'],drift:[0,-20,.05]}];
function SHAKES(){const ev=[];BLOCKS.forEach(b=>b.items.forEach(it=>{if(it.key)ev.push([it.t,it.red?7:3])}));
 const add=(i,w,a,n=0)=>ev.push([wt(i,w,n)+.04,a]);
 add(1,'osimhen',10);add(3,'aldrig',12);add(5,'la',8);add(5,'rue',8);add(5,'la',8,1);add(5,'vraie',12);add(6,'sendt',9);add(7,'mario',6);add(8,'hent',12);
 add(9,'audi',12);add(10,'s',10);add(12,'ny',10);add(12,'balance',8);add(12,'bram',12);add(12,'s',12);add(14,'ricky',12);add(14,'fem',8);add(15,'youngin',8);add(16,'mbappe',12);add(17,'en',6);
 SCENES.forEach((s,i)=>{if(i&&s.tin==='cut')ev.push([SCN[i],9])});return ev}
