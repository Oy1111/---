// DECEMBER v2 "SNENAT" – stederne langs den ene gade (verdens-x), hændelser på nøgleord, kamera-rute.
// A bar DECEMBER 0–1100 · B opgang 1100–2500 · C åben gade 2500–3500 · D gårdport 3500–4500 · E park-hegn 4500–5300
// F julemarked 5300–6600 · G basketbane 6600–8300 (H højhus 7400–9300 bag) · I kiosk+pub 9300–10700 · J apotek 10700–11500
// K fotoautomat 11500–12000 · L vej 12000–13300 · M mur 13300–14200 · N blok 14200–15200 · O kanal 15200–16600
// P busstop 16600–17400 · Q hjem mod baren 17400–18600 (= ring, WD=18600)
const T=(i,w,n)=>wt(i,w,n);
// ---------- fælles rekvisitter ----------
function scarfR(x,y,t,o={}){const n=16,L=o.len||300,ang=o.ang??PI/2,wv=o.wav??26,wid=o.wid||34;const ca=Math.cos(ang),sa=Math.sin(ang),px=-sa,py=ca;
 const P=[];for(let i=0;i<=n;i++){const s=i/n,w=Math.sin(t*(o.sp||9)-s*7)*s*wv;P.push([x+ca*L*s+px*w,y+sa*L*s+py*w])}
 X.save();for(let i=0;i<n;i++){const a=P[i],b=P[i+1],hw=wid/2;poly([[a[0]+px*hw,a[1]+py*hw],[b[0]+px*hw,b[1]+py*hw],[b[0]-px*hw,b[1]-py*hw],[a[0]-px*hw,a[1]-py*hw]],i%4===1?RED2:RED)}
 const e=P[n];X.strokeStyle=RED;X.lineWidth=4;for(let k=-3;k<=3;k++){X.beginPath();X.moveTo(e[0]+px*k*5,e[1]+py*k*5);X.lineTo(e[0]+px*k*5+ca*26,e[1]+py*k*5+sa*26);X.stroke()}
 X.restore();glow(P[n>>1][0],P[n>>1][1],120,'#ff4030',o.gl??.35)}
function knit(x,y,w,h,col){rect(x,y,w,h,col)}
// halstørklædets rejse
function scarfAt(t){const m1=T(8,'mist'),m2=T(8,'mist',2),j=T(12,'mist'),m3=T(13,'mist');
 if(t<m1-.08)return{x:5270,y:-150,ang:PI/2+.08*Math.sin(t*3),wav:6,len:200,sp:3};
 if(t<m2+.7){const k=lin(t,m1-.08,m2+.7),e=eio(k);return{x:lerp(5270,6250,e)+Math.sin(k*9)*60,y:lerp(-150,-1500,eo(k))+Math.sin(k*7)*40,ang:PI+.4*Math.sin(t*5),wav:40,len:260,sp:10}}
 if(t<LT(12)-.6)return null;
 if(t<j+.5){const k=lin(t,LT(12)-.6,j+.5);return{x:lerp(6900,7640,k),y:lerp(-1500,-1000,k)+Math.sin(k*PI)*260,ang:PI+.3*Math.sin(t*6),wav:34,len:250,sp:10}}
 if(t<36.6){const k=lin(t,j+.5,36.6),e=sm(k),a=k*TAU*1.6;return{x:lerp(7640,7905,e)+Math.cos(a)*160*(1-k),y:lerp(-1000,-2850,e),ang:PI*.8+.5*Math.sin(t*6),wav:36,len:250,sp:11}}
 return{x:7905,y:-2858,ang:PI*.15+.12*Math.sin(t*4),wav:24,len:230,sp:8,hang:1}}
// ---------- A: baren DECEMBER ----------
const HX=560,HY=-700,HS=300;
function heartState(t){const kn=T(0,'kniv'),on=T(23,'tændt');return{fly:t>=kn-.22&&t<on?eo(lin(t,kn-.22,kn)):-1,stuck:t>=kn&&t<on,cracked:t>=kn&&t<on}}
function A_back(t){const st=heartState(t);
 bld({x:0,w:1100,floors:2,gh:460,col:'#25181d',brick:1,cols:[180,550,920],ww:170,wh:220,special:(f,i)=>f===1&&i===1,lit:(f,i)=>f===2?(i===1?0:1):1},t);
 // stueetage: bar-dør + vindue
 rect(455,-350,200,350,'#0b0e14');const g=X.createLinearGradient(0,-330,0,0);g.addColorStop(0,'#ffcf86');g.addColorStop(1,'#b2582a');X.fillStyle=g;X.fillRect(472,-330,166,320);
 rect(548,-330,8,320,'#3a2010');rect(472,-180,166,10,'#3a2010');glow(555,-180,260,'#ffb060',.6);
 rect(690,-375,370,300,'#0b0e14');const g2=X.createLinearGradient(0,-360,0,-90);g2.addColorStop(0,'#ffd090');g2.addColorStop(1,'#a04a22');X.fillStyle=g2;X.fillRect(705,-360,340,270);
 for(let i=0;i<3;i++){rect(715,-330+i*62,320,6,'#5a2c16');for(let b=0;b<9;b++){const r=R(i*20+b);rect(722+b*35,-330+i*62-30-r()*14,12,30+r()*14,`rgba(${60+r()*60},${30+r()*40},20,.85)`)}}
 circ(800,-160,34,'#120a08');circ(930,-150,30,'#120a08');rect(770,-126,60,40,'#120a08');rect(902,-120,56,34,'#120a08');glow(870,-330,300,'#ffb060',.5);
 snowCap(690,1060,-75,14,4);
 // skilt-bånd "DECEMBER" (koldt neon)
 rect(290,-455,540,74,'#0a0d14');txt('DECEMBER',560,-396,62,'#e9f7ff',{glow:'rgba(150,215,255,.95)',gb:26,ls:8});glow(560,-418,300,'#9fd8ff',.35);
 // kældervindue med tremmer (linje 2)
 const tB=T(1,'trammer'),tV=T(1,'væreste'),tOn=T(23,'tændt');rect(110,-250,300,210,'#0a0d14');
 const inK=(t>=tV&&t<tOn)?.15:1;const gi=X.createLinearGradient(0,-235,0,-55);gi.addColorStop(0,mix('#0c121c','#9ec3d8',inK*.8));gi.addColorStop(1,mix('#0c121c','#3d5a70',inK*.8));X.fillStyle=gi;X.fillRect(125,-235,270,180);
 X.save();X.beginPath();X.rect(110,-250,300,210);X.clip();
 if(t>tV-.05&&t<tV+3){const k=eo(lin(t,tV-.05,tV+.12));[[190,-150],[330,-140]].forEach(([hx,hy])=>{X.save();X.translate(hx,hy+(1-k)*120);ell(0,0,34,44,INK);rect(-26,30,52,90,INK);X.restore()})}
 const bd=(t<tB-.25||t>=tOn)?1:1-eo(lin(t,tB-.25,tB));for(let x=140;x<390;x+=34)rect(x,-250-bd*220,10,220,'#05070a');rect(110,-150-bd*220,300,10,'#05070a');X.restore();
 snowCap(110,410,-250,14,8);
 // hylde med istapper over hjertet
 rect(370,-990,380,22,'#0b0e14');snowCap(370,750,-990,20,12);icicles(370,750,-968,55,15,8);
 // neonhjerte (kniven stikkes i; smerte = hjertet banker og bløder)
 const kn=T(0,'kniv'),sm_=T(0,'smerte'),hj=T(0,'hjerte'),on=T(23,'tændt');let a=1;
 if(st.cracked){a=t<sm_?.9:(t<sm_+.9?(R(STEP*7+1)()<.4?.3:1):.8)}
 const beat=t>sm_-.05&&t<LT(1)+.8?Math.pow(Math.max(0,Math.sin((t-sm_)*TAU*1.6)),6)*.06:0;
 const pul=1+.08*bell(t,hj-.05,hj+.3)+.16*bell(t,sm_-.05,sm_+.32)+beat+.05*bell(t,kn,kn+.25);
 X.save();X.translate(HX,HY);X.scale(pul,pul);
 rect(-6,-260,12,90,'#1a1f2a');
 X.strokeStyle='rgba(60,20,20,.9)';X.lineWidth=26;heartPath(0,0,HS);X.stroke();
 X.globalAlpha=a;X.fillStyle=`rgba(226,59,46,${.16+.25*bell(t,sm_-.05,sm_+.5)})`;heartPath(0,0,HS);X.fill();
 X.shadowColor='rgba(255,50,30,1)';X.shadowBlur=40*SC;X.strokeStyle='#ff4a36';X.lineWidth=14;heartPath(0,0,HS);X.stroke();X.shadowBlur=0;X.strokeStyle='#ffd0c6';X.lineWidth=4;heartPath(0,0,HS);X.stroke();
 if(st.cracked){X.globalAlpha=1;X.strokeStyle='#05070a';X.lineWidth=6;X.beginPath();X.moveTo(18,-40);X.lineTo(-10,0);X.lineTo(16,40);X.lineTo(-6,90);X.lineTo(8,130);X.moveTo(18,-40);X.lineTo(60,-80);X.lineTo(70,-120);X.stroke();
  // blodspor ned ad hjertet
  const bl=eo(lin(t,kn+.05,sm_+.6));X.strokeStyle='#9e1209';X.lineCap='round';[[0,10,1],[26,8,.7],[-14,6,.55]].forEach(([dx,w,f])=>{X.lineWidth=w;X.beginPath();X.moveTo(18+dx*.3,-30);
   for(let s2=1;s2<=10;s2++){const yy=-30+s2*26*bl*f*1.15;X.lineTo(18+dx+Math.sin(s2*1.7+dx)*5,yy)}X.stroke();circ(18+dx+Math.sin(10*1.7+dx)*5,-30+260*bl*f*1.15,w*.9,'#b3150b')});X.lineCap='butt'}
 X.restore();glow(HX,HY,420*pul,'#ff3a24',(.75+.4*bell(t,sm_-.05,sm_+.5))*a);
 // smertebølger på "smerte"
 for(let j=0;j<3;j++){const t0=sm_-.04+j*.16,k=lin(t,t0,t0+.6);if(k>0&&k<1){X.strokeStyle=`rgba(255,70,50,${.8*(1-k)})`;X.lineWidth=10*(1-k)+2;X.save();X.translate(HX+18,HY-40);X.scale(1+k*1.6,1+k*1.6);heartPath(-18,40,HS*.95);X.restore();X.stroke()}}
 // dryp fra hjertets spids ned på skiltet
 if(st.cracked){for(let i=0;i<200;i++){const t0=sm_-.1+i*.42;if(t0>t)break;const k=(t-t0)/.62;if(k>1)continue;const y=lerp(HY+330*pul,-470,k*k);ell(HX+4,y,6,10+8*k,'#b3150b')}}
 // istap (hænger altid – pynt)
 const ix=HX,iy0=-968;poly([[ix-10,iy0],[ix+10,iy0],[ix+1,iy0+120]],'rgba(215,238,250,.95)');
 // kniven: stikkes ind fra højre top, bliver siddende til "tændt"
 if(st.fly>=0){const th=2.36,c=Math.cos(th),sn=Math.sin(th),ex=HX+18,ey=HY-40,dep=110;
  const tip=(k)=>[ex+c*(dep-(1-k)*1000),ey+sn*(dep-(1-k)*1000)];
  const cutOf=k=>{const p=dep-(1-k)*1000;return p>0?-p:60};const k=st.fly;if(k<1){for(let g=3;g>=1;g--){const kg=Math.max(0,k-g*.07),[gx,gy]=tip(kg);X.save();X.globalAlpha=.18;X.translate(gx,gy);X.rotate(th);knifeReal({cut:cutOf(kg)});X.restore()}}
  const[px,py]=tip(k);X.save();X.translate(px,py);X.rotate(th);knifeReal({cut:cutOf(k),glint:lerp(-300,-60,lin(t,kn,kn+.5))});X.restore();
  if(t>kn-.02){ell(ex,ey,30,9,'#3a0604');glow(ex,ey,140,'#ff2a14',.9*(1-lin(t,kn,kn+.5))+.25)}
  if(t>kn&&t<kn+.35){const kk=lin(t,kn,kn+.35);for(let s2=0;s2<12;s2++){const r=R(s2*13),an=r()*TAU,d=kk*(70+r()*110);circ(ex+Math.cos(an)*d,ey+Math.sin(an)*d+kk*kk*80,7*(1-kk),'#d11a0c')}}}}
// pillerne foran kældervinduet (forgrund: over fortovet)
function A_front(t){
 // pilleglasset vælter på "piller" – pillerne ligger i sneen uden for tremmerne
 {const tp=T(1,'piller'),tOn=T(23,'tændt'),on=t>=tp-.22&&t<tOn,k=on?eo(lin(t,tp-.22,tp+.1)):0;
  if(k>0){const ck=eo(lin(t,tp-.12,tp+.35));X.save();X.translate(lerp(240,140,ck),lerp(30,80,ck)-Math.sin(ck*PI)*90);X.rotate(ck*4);X.scale(1.45,1.45);X.fillStyle='#f7f7f5';X.beginPath();X.roundRect(-34,-14,68,28,6);X.fill();X.restore()}
  X.save();X.translate(400,70);X.scale(1.45,1.45);pillBottle(0,0,-k*1.52,k>0);X.restore();
  if(k>0){for(let i=0;i<18;i++){const r=R(i*29+3),ex=250-r()*230,ey=60+r()*60,kk=eo(lin(t,tp-.06+i*.014,tp+.34+i*.014));const x=lerp(250,ex,kk),y=lerp(40,ey,kk)-Math.sin(kk*PI)*(40+r()*60);
    if(kk>0){X.save();X.translate(x,y);X.scale(1.8,1.8);(i%3?capsule(0,0,r()*PI,RED):tablet(0,0));X.restore()}}glow(200,80,260,'#ffffff',.14)}}
}
// ---------- B: opgang ----------
function B_back(t){const tT=T(2,'tekster'),tK=T(2,'kæreste'),tQ=T(3,'kvinden'),tS=T(3,'sværeste');
 bld({x:1100,w:1400,floors:4,col:'#1c2535',cols:[1250,1600,1950,2300],ww:160,wh:220,chim:[1350,2200],
  special:(f,i,cx,cy)=>{if(f===1&&i===2){const cu=eo(lin(t,tK-.1,tK+.25));win(cx,cy,160,220,1-.6*cu,{curt:.18+.82*cu,room:(x,y,w,h,k)=>{circ(x-22,y-10,26,'rgba(30,14,8,.9)');circ(x+20,y-16,24,'rgba(30,14,8,.9)');rect(x-50,y+16,104,90,'rgba(30,14,8,.9)')}});return 1}
   if(f===3&&i===1){winMother(cx,cy,t,tQ,tS);return 1}return 0},
  ground:t=>{// opgang
   rect(1525,-360,150,360,'#0a0d14');rect(1540,-345,120,345,'#2a1a12');rect(1560,-320,80,90,mix('#2a1a12','#ffc070',.7));
   const[hx,hy]=[1600,-405];rect(hx-20,hy-30,40,44,'#0b0f17');ell(hx,hy+16,14,6,'#fff0c8');glow(hx,hy+10,260,'#ffb45a',.8);
   poly([[1480,-70],[1720,-70],[1735,0],[1465,0]],'#2b3240');snowCap(1480,1720,-70,12,21);rect(1505,-40,190,8,'rgba(0,0,0,.3)');
   [1250,1950,2300].forEach(cx=>win(cx,-230,150,190,R(cx)()<.6?1:0));}},t)}
function winMother(cx,cy,t,tQ,tS){win(cx,cy,180,240,1,{curt:.1,room:(x,y,w,h,k)=>{const a=eo(lin(t,tQ-.3,tQ+.1));
   X.save();X.globalAlpha=a;X.translate(x-8,y+h/2+10);fig(0,0,.42,{hat:'bun',col:'#1a0e0a',armF:t>tS?2.3:.2,elF:t>tS?.1:.2,dir:1,seed:910});X.restore()}});
 // kalenderlys på karmen
 const lx=cx+44,ly=cy+120;rect(lx-14,ly-110,28,110,'#f4efe6');for(let i=0;i<5;i++)rect(lx-14,ly-104+i*20,28,3,RED);txt('24',lx,ly-40,18,'#7a1d14',{f:'Mono'});
 const fl=1+.25*Math.sin(t*23)+(t>tS?.3*bell(t,tS,tS+.6):0);ell(lx,ly-128,7,16*fl,'#ffe7a8');glow(lx,ly-128,140*fl,'#ffb45a',.9)}
function B_front(t){const tT=T(2,'tekster'),L2=LT(2),L4=LT(4);
 // "tekster til murders": banden fra blokken træder frem med machetes og pistoler
 {const mu=T(2,'murders'),a=Math.min(eo(lin(t,mu-.4,mu+.02)),1-lin(t,L4-.4,L4));if(a>0){X.save();X.globalAlpha=a;
  const G=[[1880,{hat:'hood',seed:301},.1,.12,'m',.2,.9],[1995,{hat:'cap',seed:311},.22,.32,'p',0,.96],[2105,{hat:'hood',seed:321},.55,2.1,'m',-1.9,.92],[2215,{hat:'hood',seed:331},.5,2.35,'p',0,.95]];
  G.forEach(([x,o,aF,eF,w,rel,sc],i)=>{const st=lerp(50,0,eo(lin(t,mu-.4+i*.06,mu+.1+i*.06))),xx=x-st;footShadow(xx,40,100);
   person(xx,40,sc,{...o,dir:-1,armF:aF,elF:eF,armB:.1+i*.05,legF:[.22,.3,.18,.26][i],legB:[-.2,-.26,-.16,-.22][i],knF:.06,knB:.04,side:-1,rim:'#d6ebff',rk:8});
   rect(xx-sc*36,40-sc*536,sc*24,sc*6,'rgba(214,232,250,.85)');
   const h=handOf(xx,40,sc,-1,aF,eF);
   if(w==='m')atHand(h,1.05,()=>macheteDraw({rel}));else atHand(h,1.5,()=>pistolSil('#0b0e14','rgba(214,235,255,.95)'))});
  glow(1960,-250,520,'#9fc8ff',.12*a);X.restore()}}
 if(t>LT(1)+1&&t<L4+.5){// helten sidder på trappen og skriver
  person(1555,-60+.85*228,.85,{sit:1,legF:-1.45,knF:1.45,legB:-1.35,knB:1.5,armF:.95,elF:1.25,armB:.5,elB:.9,hat:'hood',seed:120,side:-1,
   extra:col=>{}});
  // notesbog + pen
  const nx=1665,ny=-70;X.save();X.translate(nx,ny);X.rotate(-.12);rect(-36,-12,72,24,'#f2f0ea');rect(-36,-12,72,4,'#c9c3b5');X.restore();glow(nx,ny,90,'#fff3d8',.5);
  // ordene stiger op fra notesbogen
  if(t>tT-.2){for(let i=0;i<4;i++){const t0=tT-.2+i*.32,k=lin(t,t0,t0+2.2);if(k<=0||k>=1)continue;X.save();X.globalAlpha=(1-k)*.9;X.strokeStyle='#e8f4ff';X.lineWidth=4;X.translate(nx+20+i*14,ny-60-k*520);X.rotate(-.1+i*.07);
   X.beginPath();for(let s=0;s<=24;s++){const xx=s*7-80,yy=Math.sin(s*1.9+i)*8*(s%5<3?1:.3);s?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.stroke();X.restore();glow(nx+i*14,ny-60-k*520,90,'#bfe6f7',.25*(1-k))}}}}
// ---------- C: åben gade (mur, lygte, bil med frosthjerte, gadeskilt) ----------
function C_back(t){rect(2500,-240,1000,240,'#26191d');X.save();X.globalAlpha=.8;X.fillStyle=BRICK;X.fillRect(2500,-240,1000,240);X.restore();snowCap(2496,3504,-240,22,31);
 // nøgent træ bag muren
 X.strokeStyle='#0a0f18';X.lineCap='round';const tree=(x,y,a,l,w,d)=>{if(d===0||l<20)return;const x2=x+Math.sin(a)*l,y2=y-Math.cos(a)*l;X.lineWidth=w;X.beginPath();X.moveTo(x,y);X.lineTo(x2,y2);X.stroke();
  const r=R(Math.floor(x*3+y));tree(x2,y2,a-.35-r()*.3,l*.72,w*.68,d-1);tree(x2,y2,a+.3+r()*.3,l*.7,w*.66,d-1)};tree(3180,-240,0,420,34,7);X.lineCap='butt'}
function C_front(t){const tE=T(4,'elsker'),tG=T(5,'gaden'),tKn=T(5,'knækket');
 lamp(2680,920,LIGHTSX(t,2680),1);
 // gadeskilt
 X.save();X.translate(3440,0);rect(-8,-820,16,820,'#0b0f17');const sk=t>tKn?backO(lin(t,tKn,tKn+.3),2.4)*.22:0;X.translate(0,-780);X.rotate(sk);
 rect(-130,-44,260,80,'#e9eef3');rect(-122,-36,244,64,'#1f4f8f');txt('GADEN',0,12,48,'#f4f8fb',{});X.restore();snowCap(3310,3570,-828,10,40);
 if(t>tG-.05&&t<tG+.6)glow(3440,-780,260,'#bfe6f7',.6*bell(t,tG-.05,tG+.6));
 // parkeret bil med frost-hjerte (bagruden)
 car(3060,420,1.15,{dir:-1,snow:1});
 const RW=[[3221,245],[3143,146],[3049,144],[3049,245]];X.save();X.beginPath();RW.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.closePath();X.clip();X.fillStyle='rgba(225,238,248,.6)';X.fillRect(3040,140,190,110);
 if(t>tE-.12){const k=lin(t,tE-.12,tE+.3);X.strokeStyle='rgba(20,30,45,.95)';X.lineWidth=7;X.setLineDash([300*k,400]);heartPath(3128,198,66);X.stroke();X.setLineDash([])}X.restore();if(t>tE-.12)glow(3128,198,120,'#ff6a50',.35*lin(t,tE-.12,tE+.3));
 // helten: står under lygten, går mod skiltet, går i knæ på "knækket"
 const t0=LT(4)-.2,t1=tKn;if(t>t0&&t<LT(6)-.2){const x=t<12.6?2730:lerp(2730,3330,lin(t,12.6,t1-.05)),walking=t>12.6&&t<t1-.05;const kk=eo(lin(t,t1-.05,t1+.18));
  // isrevne
  if(t>t1-.05){X.strokeStyle='rgba(235,245,255,.9)';X.lineWidth=4;const k=eo(lin(t,t1-.05,t1+.25));for(let s=0;s<7;s++){const r=R(s*31+5),an=-PI*r();X.beginPath();X.moveTo(3330,40);X.lineTo(3330+Math.cos(an)*k*(120+r()*160),40+Math.abs(Math.sin(an))*k*30);X.stroke()}}
  footShadow(x,40,110);
  person(x,40+kk*105,.9,{ph:walking?(x-2730)/38:0,hat:'hood',seed:130,side:-1,legF:kk>0?lerp(0,-1.35,kk):undefined,knF:kk>0?lerp(.05,1.45,kk):undefined,legB:kk>0?lerp(0,.35,kk):undefined,knB:kk>0?lerp(.05,1.6,kk):undefined,lean:kk*.18,armF:kk>0?lerp(.2,.9,kk):undefined})}}
// ---------- D: gårdport med bål ----------
function D_back(t){const tV=T(6,'varm'),tW=T(6,'vinter');
 bld({x:3500,w:1000,floors:3,col:'#222a38',cols:[3620,4000,4380],ww:150,wh:210,special:(f,i)=>f===1&&i===1},t);
 // port-åbning
 X.save();X.beginPath();X.moveTo(3810,0);X.lineTo(3810,-420);X.arc(4000,-420,190,PI,0);X.lineTo(4190,0);X.closePath();X.fillStyle='#07090d';X.fill();X.clip();
 const fl=1+.7*bell(t,tV-.08,tV+.9),lean=t>tW?-.5*bell(t,tW,tW+1.2):0;
 const g=X.createRadialGradient(4000,-120,10,4000,-120,520);g.addColorStop(0,`rgba(255,150,70,${.55*fl/1.4})`);g.addColorStop(1,'rgba(40,18,10,.3)');X.fillStyle=g;X.fillRect(3800,-620,400,640);
 rect(3800,-40,400,40,'#3a2a24');snowCap(3800,4200,-40,10,77);
 // tønde + flammer
 rect(3955,-150,90,115,'#1a1210');rect(3950,-128,100,8,'#2c1c16');rect(3950,-72,100,8,'#2c1c16');
 for(let i=0;i<5;i++){const r=R(i*7+STEP%4),h=(90+r()*80)*fl,x=3975+i*12;X.fillStyle=i%2?'#ffcc55':'#ff7a2a';X.beginPath();X.moveTo(x-14,-150);X.quadraticCurveTo(x+lean*h*.6-6,-150-h*.6,x+lean*h+(r()-.5)*10,-150-h);X.quadraticCurveTo(x+lean*h*.5+10,-150-h*.5,x+16,-150);X.fill()}
 glow(4000,-200,300*fl,'#ff9040',.9);
 for(let s=0;s<14;s++){const r=R(s*17),age=((t*.8+r())%1);circ(3990+Math.sin(age*7+s)*40+lean*age*200,-180-age*380*fl,3,`rgba(255,200,120,${1-age})`)}
 // vennerne om bålet
 person(3880,-36,.62,{hat:'cap',armF:1.2,elF:.4,armB:1,seed:140,side:1,rim:'#ff9a4a'});person(4120,-36,.62,{hat:'bun',dir:-1,armF:1.2,elF:.4,armB:1,seed:150,side:-1,rim:'#ff9a4a'});
 person(3840,-30,.66,{hat:'hood',armF:1.25,elF:.4,armB:1.1,seed:160,side:1,rim:'#ff9a4a'});
 X.restore();rect(3800,-620,24,620,'#151b26');rect(4176,-620,24,620,'#151b26');
 glowE(4000,80,360,60,'#ff9040',.5*fl)}
// ---------- E: park-hegn, mørk strækning, lommelygte ----------
function E_back(t){rect(4500,-1500,800,1500,'#090e17');
 X.strokeStyle='#060a12';X.lineCap='round';const tree=(x,y,a,l,w,d)=>{if(d===0||l<16)return;const x2=x+Math.sin(a)*l,y2=y-Math.cos(a)*l;X.lineWidth=w;X.beginPath();X.moveTo(x,y);X.lineTo(x2,y2);X.stroke();const r=R(Math.floor(x*5+y));tree(x2,y2,a-.3-r()*.35,l*.74,w*.68,d-1);tree(x2,y2,a+.28+r()*.35,l*.7,w*.66,d-1)};
 tree(4700,-40,-.05,480,40,7);tree(5120,-40,.08,420,34,7);X.lineCap='butt';
 for(let i=0;i<5;i++){const r=R(i*9);ell(4550+i*180,-20,160,40+r()*20,'#cdd9e4')}}
function E_front(t){const L=LT(7),tL=T(7,'leder'),tF=T(7,'find');
 {const tc=T(7,'tchicka'),gx=lerp(5300,5470,eio(lin(t,tc-.1,tF-.1)));
  // pigen ("tchicka") i lygtens lys – hun går væk, og kun halstørklædet er tilbage
  const ga=lin(t,tc-.3,tc-.05)*(1-lin(t,tF-.35,tF-.12));if(ga>0){X.save();X.globalAlpha=ga;footShadow(gx,-30,80);person(gx,-30,.82,{hat:'bun',dress:RED,dir:1,ph:(gx-5300)/30,seed:285,armF:.1,side:-1,rim:'#fff0dc'});X.restore()}}
 // hegn
 for(let x=4510;x<5360;x+=46){rect(x,-190,9,190,'#05080d');poly([[x-6,-190],[x+15,-190],[x+4.5,-214]],'#05080d')}rect(4500,-170,860,10,'#05080d');rect(4500,-60,860,10,'#05080d');snowCap(4500,5360,-172,8,55);
 // knækket lygte der blinker
 lamp(4600,880,(R(STEP*3+5)()<.18?.6:0)*LIGHTSX(t,4600),1);
 // hendes fodspor
 for(let i=0;i<14;i++){const x=4660+i*46,y=i%2?52:78;ell(x,y,13,6,'rgba(70,90,120,.5)')}
 // helten med lommelygte
 if(t>L-.6&&t<LT(8)+.5){const x=lerp(4720,4930,lin(t,L-.4,tF-.2)),walking=t<tF-.2;
  const tc=T(7,'tchicka'),gx=lerp(5300,5470,eio(lin(t,tc-.1,tF-.1)));let tx,ty;
  if(t<tL){tx=x+260;ty=60}else if(t<tc){const k=eo(lin(t,tL,tc));tx=lerp(x+260,gx,k);ty=lerp(60,-250,k)}else if(t<tF-.18){tx=gx;ty=-250}
  else if(t<tF){const k=eo(lin(t,tF-.18,tF));tx=lerp(gx,5150,k);ty=lerp(-250,20,k)}else{const k=eo(lin(t,tF,tF+.2));tx=lerp(5150,5272,k);ty=lerp(20,-120,k)}
  const hx=x+48,hy=-330;X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(hx,hy,tx,ty);g.addColorStop(0,'rgba(230,245,255,.55)');g.addColorStop(1,'rgba(230,245,255,.12)');X.fillStyle=g;
  const ang=Math.atan2(ty-hy,tx-hx),dd=Math.hypot(tx-hx,ty-hy),sp=.16;X.beginPath();X.moveTo(hx,hy);X.lineTo(hx+Math.cos(ang-sp)*dd,hy+Math.sin(ang-sp)*dd);X.lineTo(hx+Math.cos(ang+sp)*dd,hy+Math.sin(ang+sp)*dd);X.closePath();X.fill();X.restore();
  glowE(tx,ty,130,70,'#e6f4ff',.9);footShadow(x,40,110);
  person(x,40,.9,{ph:walking?(x-4720)/36:0,hat:'hood',seed:170,armF:1.45,elF:.05,side:1,rim:'#cfe6ff'});rect(hx-8,hy-6,18,12,'#0b0f17');glow(hx+8,hy,60,'#ffffff',.9)}}
// ---------- F: julemarked med karrusel ----------
function F_back(t){// boder
 const hut=(x,w,label)=>{poly([[x-20,-360],[x+w/2,-520],[x+w+20,-360]],'#1b1410');snowCap(x-24,x+w+24,-372,30,x);rect(x,-360,w,360,'#2a1d16');
  rect(x+20,-300,w-40,150,'#0b0e14');const g=X.createLinearGradient(0,-300,0,-150);g.addColorStop(0,'#ffd090');g.addColorStop(1,'#c0622c');X.fillStyle=g;X.fillRect(x+28,-292,w-56,136);
  rect(x+10,-150,w-20,20,'#3a2a20');snowCap(x+10,x+w-10,-150,10,x+3);txt(label,x+w/2,-318,40,'#fff2d6',{glow:'rgba(255,190,100,.9)',gb:16,ls:3});glow(x+w/2,-230,260,'#ffb060',.6*LIGHTSX(t,x))};
 hut(5360,260,'GLØGG');hut(6300,280,'ÆBLESKIVER');
 // juletræ
 const tx=6200;for(let i=0;i<4;i++){const w=260-i*55,y=-120-i*150;poly([[tx-w,y],[tx,y-230],[tx+w,y]],'#0b1a16');snowCap(tx-w*.8,tx+w*.8,y-10,10,i+60)}rect(tx-20,-120,40,120,'#1a1210');
 for(let i=0;i<16;i++){const r=R(i*11);const yy=-160-r()*560,xx=tx+(r()-.5)*(300-(-yy-160)*.4);circ(xx,yy,6,(i+STEP)%5?'#ffd27a':'#ff5a45');glow(xx,yy,40,'#ffc060',.5)}
 poly([[tx,-830],[tx+16,-790],[tx-16,-790]],'#ffe7a8');glow(tx,-805,120,'#ffe0a0',.8)}
function F_front(t){const tK=T(8,'kør'),L=LT(8);
 // lyskæde mellem stængerne
 rect(5330,-1000,14,1000,'#0b0f17');rect(6580,-1000,14,1000,'#0b0f17');
 for(let i=0;i<=40;i++){const s=i/40,x=lerp(5337,6587,s),y=-980+Math.sin(s*PI)*220;circ(x,y,7,(i+Math.floor(t*6))%3?'#ffd27a':'#ff6a50');glow(x,y,46,'#ffc070',.55)}
 // karrusel
 const cx=5950,sp=.7+2.6*eo(lin(t,tK-.1,tK+.4))*(1-lin(t,tK+1.5,tK+4)),ph=t*.7+ (t>tK-.1?2.6*(t-tK)*0:0);const rot=karPhase(t);
 rect(cx-8,-900,16,860,'#c9a86a');
 const horses=[];for(let i=0;i<6;i++){const a=rot+i*TAU/6,d=Math.cos(a);horses.push({a,d,x:cx+Math.sin(a)*270,y:-260+Math.sin(t*3+i*2)*30})}
 horses.sort((p,q)=>p.d-q.d);
 const drawHorse=h=>{const sc=.75+.25*(h.d+1)/2,dark=h.d<0;X.save();X.translate(h.x,h.y);X.scale(sc*(Math.cos(h.a)>0?1:-1)*(Math.sin(h.a)>0?1:1),sc);
  rect(-4,-560,8,700,'#d8c48a');const c=dark?'#4a3a30':'#efe6d6';ell(0,0,90,42,c);poly([[60,-20],[110,-90],[140,-80],[96,0]],c);ell(126,-86,28,18,c);
  [[-60,30],[-30,30],[40,30],[70,30]].forEach(([lx,ly],k)=>{X.save();X.translate(lx,ly);X.rotate(Math.sin(t*6+k)*.4);rect(-7,0,14,80,c);X.restore()});rect(-30,-46,60,12,RED);X.restore()};
 horses.filter(h=>h.d<0).forEach(drawHorse);
 // platform
 ell(cx,-40,360,46,'#3a2a20');ell(cx,-52,350,40,'#5a4030');
 horses.filter(h=>h.d>=0).forEach(drawHorse);
 // tag
 poly([[cx-380,-760],[cx,-1060],[cx+380,-760]],'#5a1e18');poly([[cx-380,-760],[cx,-1060],[cx-120,-760]],'#7a2a20');snowCap(cx-300,cx+300,-840,18,90);
 for(let i=0;i<12;i++){const x=cx-380+i*69;X.fillStyle=i%2?'#e9e1d0':RED;X.beginPath();X.moveTo(x,-760);X.lineTo(x+69,-760);X.lineTo(x+34,-700);X.closePath();X.fill()}
 for(let i=0;i<14;i++){const x=cx-370+i*57,on=(i+Math.floor(t*(4+sp*6)))%2;circ(x,-770,8,on?'#fff0c0':'#7a6040');if(on)glow(x,-770,50,'#ffd080',.6*LIGHTSX(t,x))}
 glow(cx,-400,520,'#ffb060',.45);
 // helten ser halstørklædet flyve
 if(t>L-.5&&t<LT(9)){const m1=T(8,'mist');const reach=eo(lin(t,m1-.05,m1+.25));footShadow(5470,40,110);person(5470,40,.9,{hat:'hood',seed:180,armF:lerp(.2,2.6,reach),elF:.1,side:1,lean:-.08*reach})}}
function karPhase(t){const tK=T(8,'kør');// integreret vinkel: base 0.7 rad/s + ekstra 2.6 rad/s fra "kør"
 const a=Math.max(0,t-(tK-.1)),b=Math.max(0,t-(tK+1.5));return t*.7+2.6*Math.min(a,1.6)-2.6*0+(b>0?-2.6*Math.min(b,2.5)*.5:0)}
// ---------- G: basketbane ----------
// ---------- G: banden skyder i alle retninger ("shooters i holdet, ved ikke hvor de sigter") ----------
const GP=[7110,7250,7390,7530,7670],GS=1.0,GY=-40;let _SH=null;
function SHOTS(){if(_SH)return _SH;const S=[],TG={board:[8011,-1020,'m'],rim:[7958,-862,'m'],flood:[8220,-1530,'l'],score:[6875,-1085,'m'],fence:[7880,-846,'m'],fence2:[8150,-846,'m'],
  sky1:[7650,-2700,'s'],sky2:[8400,-2300,'s'],sky3:[7000,-2800,'s'],gr1:[7960,-40,'g'],gr2:[8120,-40,'g'],gr3:[7840,-40,'g']};
 const add=(t,i,k,dx=0,dy=0)=>{const g=TG[k];S.push({t,i,x:g[0]+dx,y:g[1]+dy,k:g[2]})};
 const s9=T(9,'shooter'),h9=T(9,'holdet'),g9=T(9,'sigter'),s10=T(10,'sigter'),s11=T(11,'shooters'),ho11=T(11,'holdet'),g11=T(11,'sigter');
 add(s9,2,'gr1');add(s9+.08,0,'fence');add(s9+.16,4,'gr2',40);add(T(9,'hele'),1,'board');add(h9,3,'sky1');add(h9+.1,2,'gr3');
 add(g9,0,'sky3');add(g9+.05,1,'score');add(g9+.1,3,'gr1',-60);add(g9+.15,4,'rim');add(g9+.2,2,'fence2');
 add(T(10,'hvor'),1,'sky2');add(T(10,'han'),3,'fence',80);add(s10,2,'flood');add(s10+.08,4,'gr2',-50);
 [0,1,2,3,4].forEach(i=>add(s11+i*.06,i,['board','sky1','gr3','score','fence2'][i],i*10));add(ho11,0,'gr1',30);add(ho11+.08,3,'sky2');
 const ks=['sky1','sky2','sky3','gr1','gr2','gr3','fence','fence2','board','score'];for(let j=0;j<10;j++){const r=R(j*31+7);add(g11+j*.045,j%5,ks[Math.floor(r()*10)],(r()-.5)*120,(r()-.5)*60)}
 S.sort((a,b)=>a.t-b.t);return _SH=S}
function floodT(){return SHOTS().find(s=>s.k==='l').t}
function gangPose(i,t){const S=SHOTS();let prev=null,next=null;for(const s of S){if(s.i!==i)continue;if(s.t<=t)prev=s;else{next=s;break}}
 const x=GP[i],P=prev?[prev.x,prev.y]:[7900,-420],N=next?[next.x,next.y]:P;const aP=aimA(x,GY,GS,1,P[0],P[1]),aN=aimA(x,GY,GS,1,N[0],N[1]);
 let a=next?lerp(aP,aN,eo(lin(t,next.t-.2,next.t-.03))):aP;if(prev&&t-prev.t<.14)a+=.32*(1-(t-prev.t)/.14);
 const up=lin(t,LT(9)-.45,LT(9)-.1)*(1-lin(t,LT(12)-.3,LT(12)+.2));return{a:lerp(.2,a,up),el:lerp(.25,0,up),up}}
function courtLit(t){const s=T(9,'shooter');if(t<s-.1)return 0;if(t<s+.25)return R(STEP*5+3)()<.5?.3:1;return 1}
function G_back(t){const k=courtLit(t);
 // gulv på banen (bag hegnet)
 rect(6620,-60,1660,60,mix('#1a2230','#53657c',k));snowCap(6620,8280,-60,10,66);
 // lysmaster
 const kM=k;[6700,8220].forEach(x=>{let k=kM;if(x>8000){const tf=floodT();if(t>tf)k=t<tf+.35?(R(STEP*11+2)()<.5?.25:.9)*kM:0}rect(x-12,-1500,24,1500,'#0b0f17');rect(x-90,-1560,180,70,'#0b0f17');for(let i=0;i<3;i++)rect(x-78+i*56,-1540,44,36,mix('#20242c','#f4fbff',k));
  if(k>0){glow(x,-1520,520,'#dff2ff',.85*k);X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(0,-1500,0,0);g.addColorStop(0,`rgba(225,240,255,${.16*k})`);g.addColorStop(1,`rgba(225,240,255,${.05*k})`);X.fillStyle=g;X.beginPath();X.moveTo(x-80,-1500);X.lineTo(x+80,-1500);X.lineTo(x+(x<7000?700:-700),0);X.lineTo(x+(x<7000?-100:100),0);X.closePath();X.fill();X.restore()}});
 // kurv
 rect(8070,-1060,14,1060,'#0b0f17');rect(8000,-1110,22,280,'#e8eef4');rect(8006,-1050,10,90,RED);ell(7958,-860,48,9,'#d2552a');
 X.strokeStyle='rgba(230,240,250,.7)';X.lineWidth=2;for(let i=0;i<6;i++){X.beginPath();X.moveTo(7915+i*17,-858);X.lineTo(7930+i*11,-790);X.stroke()}
 // resultattavle
 rect(6760,-1140,230,120,'#0b0f17');txt('0 : 0',6875,-1060,64,mix('#3a2a1a','#ffb45a',k),{f:'Mono',glow:k?'rgba(255,170,80,.8)':undefined})}
function G_front(t){const k=courtLit(t);
 if(t>LT(9)-1.2&&t<LT(13)+1.2){
  // rivalen der løber – alle skud rammer forbi
  const r0=LT(9)-.3,r1=T(9,'sigter')+.7;if(t>r0&&t<r1){const rx=lerp(7860,8600,lin(t,r0,r1));footShadow(rx,GY+10,80);person(rx,GY,.95,{ph:(rx-7860)/40,dir:1,hat:'cap',seed:260,lean:.16,side:1,rim:'#ffb08a'})}
  const S=SHOTS(),H=[];
  GP.forEach((x,i)=>{const p=gangPose(i,t),gs=GS*[1,1.06,.96,1.04,.98][i];footShadow(x,GY+10,95);
   person(x,GY,gs,{hat:['cap','hood','hood','cap','hood'][i],seed:200+i*10,armF:p.a,elF:p.el,armB:lerp(-.1,.5,p.up),elB:lerp(.2,1.1,p.up),legF:[.2,.28,.14,.24,.18][i],legB:[-.18,-.24,-.12,-.2,-.16][i],lean:-.04*p.up,side:-1,rim:k?'#dff0ff':'#6f8aa8'});
   rect(x+gs*12,GY-gs*536,gs*24,gs*6,'rgba(214,232,250,.85)');
   const h=handOf(x,GY,gs,1,p.a,p.el);H[i]=h;atHand(h,1.3,()=>pistolSil('#0b0e14','rgba(220,238,255,.9)'))});
  // kuglehuller bliver siddende
  S.forEach(s=>{if(s.k==='m'&&t>s.t+.03)bulletHole(s.x,s.y,5)});
  // mundingsglimt, sporlys og nedslag
  S.forEach((s,j)=>{const dt=t-s.t;if(dt<0||dt>.45)return;const h=H[s.i],m=gunPt(h,PMUZ[0],PMUZ[1],1.3);
   muzzle(m[0],m[1],h.ang,46,dt/.07);tracer(m[0],m[1],s.x,s.y,dt/.12);const ki=(dt-.03)/.35;
   if(s.k==='m')sparks(s.x,s.y,ki,j*17+3);else if(s.k==='g')snowPuff(s.x,s.y,ki,j*13+5);else if(s.k==='l'){sparks(s.x,s.y,ki,j*17+3,26,'#eaf6ff');for(let q=0;q<8;q++){const r=R(j*5+q),kk=lin(dt,.03,.6);if(kk>0&&kk<1)poly([[s.x+(r()-.5)*120*kk,s.y+kk*kk*700],[s.x+(r()-.5)*120*kk+12,s.y+kk*kk*700+4],[s.x+(r()-.5)*120*kk+4,s.y+kk*kk*700+16]],`rgba(220,240,255,${1-kk})`)}}})}
 // hegn (foran)
 const fa=1-.7*lin(t,LT(9)-.6,LT(9)-.2)*(1-lin(t,LT(12)+.3,LT(12)+.8));X.save();X.strokeStyle=`rgba(150,170,195,${.28*fa})`;X.lineWidth=3;for(let x=6600;x<8320;x+=34){X.beginPath();X.moveTo(x,0);X.lineTo(x+300,-820);X.moveTo(x+300,0);X.lineTo(x,-820);X.stroke()}X.restore();
 for(let x=6620;x<=8280;x+=332)rect(x-8,-840,16,840,'#0b0f17');rect(6620,-848,1668,14,'#0b0f17');snowCap(6620,8288,-848,12,71)}
// ---------- H: højhus bag banen, tag med antenne og neonskilt ----------
function H_back(t){bld({x:8300,w:1000,floors:6,col:'#1a2231',cols:[8430,8680,8930,9180],ww:140,wh:200,chim:[8500],litp:.5},t);
 // venstre del bag banen (gavl uden vinduer, højere oppe)
 rect(7400,-2600,900,2600-860,'#171e2b');X.save();X.fillStyle=PLAST;X.fillRect(7400,-2600,900,1740);X.restore();rect(7380,-2628,940,30,'#0b101a');snowCap(7376,8324,-2628,34,7);
 for(let f=0;f<4;f++)for(let i=0;i<3;i++)win(7550+i*280,-2400+f*360,140,200,R(f*7+i)()<.5?1:0);
 // antenne
 rect(7898,-2980,10,360,'#2a3446');[[-2930,120],[-2870,90],[-2810,70]].forEach(([y,w])=>{rect(7903-w/2,y,w,7,'#2a3446');rect(7903-w/2,y-5,w,5,SNOW)});const bl=Math.floor(t*1.5)%2;circ(7903,-2988,9,bl?'#ff5040':'#5a1a14');if(bl)glow(7903,-2988,90,'#ff3a24',.8);
 // neonskilt på taget
 const s0=T(13,'mist')+1.1;const str='5IFTY5IVE × S1';rect(8200,-2930,1160,240,'#0a0d14');rect(8240,-2700,12,100,'#0b0f17');rect(9310,-2700,12,100,'#0b0f17');snowCap(8196,9364,-2930,18,333);
 X.save();X.font='170px Anton';X.textAlign='left';let x=8800-X.measureText(str).width/2;for(let i=0;i<str.length;i++){const ch=str[i],w=X.measureText(ch).width,on=t>s0+i*BEAT*.25?1:0,sec=ch==='×';
  X.fillStyle=on?(sec?'#ffffff':'#ff5a45'):'#2a1c1c';if(on){X.shadowColor=sec?'rgba(180,220,255,1)':'rgba(255,50,30,1)';X.shadowBlur=30*SC}X.fillText(ch,x,-2745);X.shadowBlur=0;x+=w}X.restore();
 if(t>s0)glow(8800,-2800,600,'#ff3a24',.45*lin(t,s0,s0+2))}
// ---------- I: kiosk + pub ----------
function I_back(t){const tSa=T(14,'sandheden'),tN=T(14,'nægter'),tH=T(15,'held'),tR=T(15,'rammer'),tSi=T(15,'sigter');
 bld({x:9300,w:1400,floors:3,col:'#202634',cols:[9450,9750,10050,10350,10600],ww:140,wh:200},t);
 // kiosk
 rect(9330,-470,640,80,'#0a0d14');txt('KIOSK',9650,-408,62,'#f4f8fb',{glow:'rgba(200,235,255,.9)',gb:18,ls:12});
 rect(9340,-385,470,310,'#0a0d14');const g=X.createLinearGradient(0,-370,0,-90);g.addColorStop(0,'#e8fbff');g.addColorStop(1,'#7fb0c4');X.fillStyle=g;X.fillRect(9355,-370,440,280);
 for(let i=0;i<3;i++){rect(9365,-320+i*80,420,8,'#4a6a7a');for(let b=0;b<14;b++){const r=R(i*40+b);rect(9370+b*30,-320+i*80-26-r()*10,22,26+r()*10,`hsl(${r()*360},35%,${40+r()*20}%)`)}}
 // skrabelod-plakat i ruden
 rect(9640,-250,140,150,'#101820');txt('HELD',9710,-200,40,'#f4f8fb',{});const hk=t>tH-.05?eo(lin(t,tH-.05,tH+.2)):0;
 X.save();X.translate(9710,-150);X.scale(.9+.3*hk*(1-lin(t,tH+.2,tH+.6)*.3),.9+.3*hk*(1-lin(t,tH+.2,tH+.6)*.3));for(let i=0;i<4;i++){X.save();X.rotate(i*PI/2);circ(0,-16,15,hk?'#9fffc8':'#4a6a5a');X.restore()}rect(-3,0,6,34,hk?'#9fffc8':'#4a6a5a');X.restore();
 if(hk)glow(9710,-150,140,'#7affb0',.7*hk);glow(9575,-230,330,'#cfefff',.45*LIGHTSX(t,9575));
 rect(9820,-380,130,380,'#0a0d14');rect(9832,-366,106,366,'#7fb0c4');
 // pub
 rect(10000,-470,680,80,'#0a0d14');txt('PUB',10340,-408,58,'#ffe2b0',{glow:'rgba(255,180,90,.9)',gb:18,ls:14});
 rect(10010,-385,500,310,'#0a0d14');const g2=X.createLinearGradient(0,-370,0,-90);g2.addColorStop(0,'#ffcf86');g2.addColorStop(1,'#8a3e1c');X.fillStyle=g2;X.fillRect(10025,-370,470,280);
 // skydeskive tapet på pubvinduet ("rammer ... når jeg sigter")
 const bx=10380,by=-240;X.save();X.translate(bx,by);X.rotate(.03);rect(-78,-98,156,196,'#efebe0');rect(-78,-98,156,196,'rgba(0,0,0,0)');
 [[66,'#151515'],[54,'#efebe0'],[42,'#151515'],[30,'#efebe0'],[18,'#151515'],[8,RED]].forEach(([r,c])=>circ(0,0,r,c));
 X.strokeStyle='rgba(239,235,224,.8)';X.lineWidth=1.5;[60,48,36,24].forEach(r=>{X.beginPath();X.arc(0,0,r,0,TAU);X.stroke()});
 [[-70,-90],[60,-90],[-70,80],[60,80]].forEach(([x,y])=>{X.save();X.translate(x+5,y+5);X.rotate(.6);rect(-12,-5,24,10,'rgba(230,220,190,.75)');X.restore()});X.restore();
 if(t>tR&&t<LT(16)+3){bulletHole(bx+34,by-30,6);if(t<tR+.35)sparks(bx+34,by-30,(t-tR)/.35,41,10,'#fff0d0')}
 if(t>tSi&&t<LT(16)+3){bulletHole(bx+2,by+1,7);if(t<tSi+.5){sparks(bx,by,(t-tSi)/.4,57,14,'#fff0d0');glow(bx,by,140,RED,.9*(1-lin(t,tSi,tSi+.5)))}}
 circ(10120,-160,30,'#140a06');rect(10090,-130,60,50,'#140a06');glow(10260,-300,320,'#ffb060',.5*LIGHTSX(t,10260));
 rect(10540,-380,130,380,'#0a0d14');rect(10552,-366,106,366,'#3a2010');
 // avis-plakat (A-skilt) på fortovet
 X.save();X.translate(9560,40);poly([[-130,0],[-110,-330],[110,-330],[130,0]],'#0b0f17');rect(-104,-318,208,290,'#f2efe8');rect(-104,-318,208,56,'#d8d2c4');txt('AVISEN',0,-278,34,'#2a2a2a',{ls:6});
 const ka=t>tSa-.05?eo(lin(t,tSa-.05,tSa+.15)):0;txt('SANDHEDEN',0,-200,42+ka*4,mix('#2a2a2a','#000000',ka),{});for(let i=0;i<5;i++)rect(-84,-160+i*24,168-(i%2)*40,8,'#bdb6a8');
 if(t>tN-.12){const k=lin(t,tN-.12,tN),s=lerp(2.4,1,eo(k));X.save();X.translate(0,-120);X.rotate(-.22);X.scale(s,s);X.globalAlpha=eo(k)*.92;X.strokeStyle=RED;X.lineWidth=7;X.strokeRect(-96,-34,192,68);txt('NÆGTET',0,22,58,RED,{});X.restore()}
 X.restore();if(t>tN&&t<tN+.4)glow(9560,-160,220,'#ff3a24',.6*(1-lin(t,tN,tN+.4)))}
function I_front(t){if(t>LT(14)-1&&t<LT(16)){const tH=T(15,'held'),tR=T(15,'rammer'),tSi=T(15,'sigter'),w0=LT(15)-.9,w1=tH+.05;
 const x=lerp(9330,9930,eio(lin(t,w0,w1))),walk=t>w0&&t<w1;const up=eo(lin(t,w1-.1,tR-.2))*(1-lin(t,LT(16)-.3,LT(16)+.2));
 let a=lerp(.3,aimA(x,40,.9,1,10380,-240),up);[tR,tSi].forEach(s=>{if(t>s&&t<s+.15)a+=.3*(1-(t-s)/.15)});
 footShadow(x,40,110);person(x,40,.9,{hat:'hood',seed:220,ph:walk?(x-9330)/36:0,armF:a,elF:lerp(.15,0,up),armB:lerp(.1,.6,up),elB:lerp(.1,1.2,up),side:1,rim:'#cfefff'});
 const h=handOf(x,40,.9,1,a,lerp(.15,0,up));if(t>w0+.3)atHand(h,1.35,()=>pistolSil('#0b0e14','rgba(207,239,255,.9)'));
 const m=gunPt(h,PMUZ[0],PMUZ[1],1.35);[tR,tSi].forEach((s,j)=>{const d=t-s;if(d>=0&&d<.3){muzzle(m[0],m[1],h.ang,44,d/.07);tracer(m[0],m[1],10380+(j?2:34),-240+(j?1:-30),d/.1)}})}}
// ---------- J: apotek med julehjerte og LED-tavle ----------
function J_back(t){const tH=T(16,'hjerte'),tK=T(16,'koldere'),tD=T(16,'december');
 bld({x:10700,w:800,floors:4,col:'#1b2433',cols:[10850,11150,11380],ww:140,wh:200},t);
 rect(10740,-470,720,80,'#0a0d14');txt('APOTEK',11100,-408,58,'#f4f8fb',{glow:'rgba(180,240,220,.8)',gb:16,ls:12});
 rect(10760,-385,560,320,'#0a0d14');const g=X.createLinearGradient(0,-370,0,-80);g.addColorStop(0,'#f4fbff');g.addColorStop(1,'#9fc4d6');X.fillStyle=g;X.fillRect(10775,-370,530,290);
 for(let i=0;i<3;i++)rect(10785,-330+i*90,510,8,'#6a8a9a');
 // julehjerte (flettet rød/hvid)
 const fz=eo(lin(t,tK-.05,tK+.6)),pu=1+.1*bell(t,tH-.05,tH+.35);X.save();X.translate(11040,-215);X.scale(pu,pu);X.rotate(PI/4);
 const s=74,c1=mix(RED,'#cfe8f6',fz),c2=mix('#f4efe6','#ffffff',fz);X.beginPath();X.rect(-s,-s,2*s,2*s);X.moveTo(-s,s);X.arc(-s,0,s,PI/2,PI*1.5);X.moveTo(-s,-s);X.arc(0,-s,s,PI,0);X.save();X.clip();
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)rect(-s*2+i*s,-s*2+j*s,s,s,(i+j)%2?c1:c2);
 for(let i=0;i<8;i++){rect(-s*2+i*s/2,-s*2,3,4*s,'rgba(0,0,0,.12)');rect(-s*2,-s*2+i*s/2,4*s,3,'rgba(0,0,0,.12)')}X.restore();X.restore();
 rect(11038,-385,4,100,'#c9c3b5');glow(11040,-215,200,fz>.5?'#bfe6f7':'#ff4a36',.55);
 // frost på ruden
 if(fz>0){X.save();X.beginPath();X.rect(10775,-370,530,290);X.clip();X.strokeStyle=`rgba(240,250,255,${.8*fz})`;X.lineWidth=2.5;for(let n=0;n<40;n++){const r=R(n*7+2),x0=r()<.5?10775:11305,y0=-370+r()*290,a=(x0<11000?0:PI)+(r()-.5)*1.6,l=fz*(60+r()*140);
   X.beginPath();X.moveTo(x0,y0);const x1=x0+Math.cos(a)*l,y1=y0+Math.sin(a)*l;X.lineTo(x1,y1);for(let b=1;b<4;b++){const bx=lerp(x0,x1,b/4),by=lerp(y0,y1,b/4);X.moveTo(bx,by);X.lineTo(bx+Math.cos(a+.7)*l*.25,by+Math.sin(a+.7)*l*.25);X.moveTo(bx,by);X.lineTo(bx+Math.cos(a-.7)*l*.25,by+Math.sin(a-.7)*l*.25)}X.stroke()}
  X.fillStyle=`rgba(220,240,252,${.22*fz})`;X.fillRect(10775,-370,530,290);X.restore()}
 rect(11330,-380,130,380,'#0a0d14');rect(11342,-366,106,366,'#9fc4d6');
 // apotekskors (koldt hvidt) + LED-tavle
 rect(10700,-700,60,14,'#0b0f17');X.save();X.translate(10700,-640);rect(-40,-14,80,28,'#e9fbff');rect(-14,-40,28,80,'#e9fbff');X.restore();glow(10700,-640,160,'#bff6e6',.7);
 ledBoard(11220,-640,t)}
function ledBoard(x,y,t){const tK=T(16,'koldere'),tD=T(16,'december'),tN=T(18,'november');rect(x-170,y-80,340,160,'#0b0f17');rect(x-160,y-70,320,140,'#120c08');
 let s;const temp=Math.round(t<tK?-8:lerp(-8,-24,eo(lin(t,tK,tK+.45))));
 if(t>tN-.05&&t<tN+2.5)s='NOV';else if(t>tD-.05&&t<tD+1.6)s=(Math.floor((t-tD)*4)%2?'DEC':'DECEMBER').slice(0,8);else s=(t>tK-.1&&t<tK+1)?`${temp}°`:(Math.floor(t/1.2)%2?`${temp}°`:'24 DEC');
 const fs=s.length>5?48:76;txt(s,x,y+fs*.36,fs,'#ffb45a',{f:'Mono',glow:'rgba(255,160,60,.9)',gb:14});glow(x,y,240,'#ff9a40',.3)}
// ---------- K: fotoautomat ----------
function K_back(t){bld({x:11500,w:500,floors:4,col:'#1d2534',cols:[11620,11880],ww:140,wh:200},t)}
function K_front(t){const tF=T(17,'forvæksler'),tR=T(17,'remember'),L=LT(17);
 // automat
 rect(11560,-780,250,780,'#b8c2cc');rect(11560,-780,250,90,'#0b0f17');txt('FOTO',11685,-718,58,'#ffffff',{glow:'rgba(200,230,255,.9)',gb:16,ls:8});
 rect(11600,-670,130,600,'#7a1a14');for(let i=0;i<8;i++)rect(11600+i*16,-670,6,600,'rgba(0,0,0,.18)');rect(11770,-420,26,8,'#0b0f17');snowCap(11556,11814,-780,18,120);
 glow(11685,-560,260,'#f4fbff',.35);
 // stribe
 const sk=eo(lin(t,tR+.1,tR+.7));if(t>tR){X.save();X.translate(11783,-412);photoStrip(0,0,sk,t);X.restore()}
 if(t>tR-.03&&t<tR+.3)glow(11665,-400,900,'#ffffff',1.6*(1-lin(t,tR-.03,tR+.3)));
 // to ens figurer bytter plads
 if(t>L-.6&&t<LT(19)){const k=eio(lin(t,tF-.15,tF+.5)),wk=eio(lin(t,tR+.25,LT(18)+.6));const xa=lerp(11400,11930,k)+wk*420,xb=lerp(11930,11400,k)-wk*420;const ya=-Math.sin(k*PI)*0,dz=Math.sin(k*PI);
  footShadow(xa,40,100);footShadow(xb,40,100);person(xb,40,.9,{hat:'hood',seed:230,dir:-1,ph:dz>0||wk>0?k*12+wk*12:0,side:-1,rim:'#cfe6ff'});person(xa,40,.9,{hat:'hood',seed:230,ph:dz>0||wk>0?k*12+wk*12:0,side:1});
  if(t>tF+.5&&t<tF+1.4){const a=bell(t,tF+.5,tF+1.4);txt('?',11400,-640,90,`rgba(255,255,255,${a})`,{});txt('?',11930,-640,90,`rgba(255,255,255,${a})`,{})}}}
function photoStrip(x,y,k,t){const L=440*k;X.save();X.beginPath();X.rect(-6,0,112,L+10);X.clip();rect(-2,0,104,450,'#f2efe8');
 for(let i=0;i<4;i++){const fy=12+i*108;rect(6,fy,88,96,'#2a1e18');X.save();X.beginPath();X.rect(6,fy,88,96);X.clip();
  const g=X.createLinearGradient(0,fy,0,fy+96);g.addColorStop(0,'#c98a4a');g.addColorStop(1,'#5a2e1a');X.fillStyle=g;X.fillRect(6,fy,88,96);
  if(i<3){circ(36,fy+50,15,'#1a0e08');circ(62,fy+48+(i===1?-6:0),14,'#1a0e08');rect(20,fy+66,32,40,'#1a0e08');rect(48,fy+64,30,40,'#1a0e08');if(i===2){X.fillStyle=RED;heartPath(50,fy+24,22);X.fill()}}
  else{circ(50,fy+50,15,'#1a0e08');rect(34,fy+66,32,40,'#1a0e08')}
  for(let l=0;l<4;l++){const r=R(i*9+l);X.save();X.translate(10+r()*80,fy+r()*90);X.rotate(r()*3);ell(0,0,7,4,'#e0702a');X.restore()}X.restore()}
 const tN=T(18,'november');if(t>tN-.05){const a=eo(lin(t,tN-.05,tN+.15));X.save();X.globalAlpha=a;X.translate(50,12+3*108+80);X.rotate(-.12);txt('NOV',0,0,26,RED,{f:'Mono'});X.restore()}
 X.restore()}
// ---------- L: vej med bilen (6 mand), knyttet hånd, sne-lavine ----------
// Mercedes'ens rute: kører ind mod kameraet (3/4 forfra) på "6 mand … bil", holder på "jagt", drejer og kører videre til "stop"
function mercPose(t){const L=LT(19),b=T(19,'bil'),L20=LT(20),st=T(20,'stop');if(t<L-.45)return null;let x,yaw;
 if(t<b){const k=eo(lin(t,L-.45,b));x=lerp(11600,12460,k);yaw=lerp(-1.05,-.78,k)}else if(t<L20){x=12460;yaw=-.78+.06*sm(lin(t,b,L20))}
 else if(t<st){const k=lin(t,L20,st);x=lerp(12460,13060,eio(k));yaw=lerp(-.72,-.12,sm(k))}else{x=13060;yaw=-.12}
 return{x,yaw,roll:-(x-11600)/64}}
function carX(t){const p=mercPose(t);return p?p.x:null}
function L_back(t){bld({x:12000,w:1300,floors:4,col:'#1e2636',brick:1,cols:[12150,12450,12750,13050],ww:150,wh:210,chim:[12300,12900]},t);
 // stueetage: port + to vinduer
 [12200,12900].forEach(cx=>win(cx,-230,160,200,R(cx)()<.7?1:0));rect(12500,-380,160,380,'#0a0d14');rect(12515,-365,130,365,'#1c1410')}
function L_front(t){const b=T(19,'bil'),j=T(19,'jagt'),st=T(20,'stop'),kf=T(20,'kæft'),lg=T(22,'læg'),gb=T(21,'gøb'),kn=T(21,'knep'),dm=T(22,'dæmper'),dp=T(22,'dæmpe',2);
 lamp(12320,900,LIGHTSX(t,12320),1);lamp(13180,900,LIGHTSX(t,13180),-1);
 const cx=carX(t);if(cx!==null){const bump=t>b&&t<b+.5?Math.sin((t-b)*30)*10*(1-lin(t,b,b+.5)):0,dip=t>st&&t<st+.4?Math.sin((t-st)*20)*12*(1-lin(t,st,st+.4)):0;
  // Mercedes i 2,5D med 6 maskerede mænd; pistol ud ad vinduet "på jagt"; stjernen glimter på "bil"
  const mp=mercPose(t),gk=t>j-.25&&t<st?eo(lin(t,j-.25,j+.05))*(1-lin(t,st-.45,st-.15)):0;
  mercedes({x:mp.x,gy:432+bump*.5,yaw:mp.yaw,pitch:.2,roll:mp.roll,dip:dip/12,lights:t>j-.05?1+.6*bell(t,j-.05,j+.4):.7,brake:t>st-.05&&t<st+1.5,
   men:{duck:t>lg-.12?eo(lin(t,lg-.12,lg+.25)):0,t},gunOut:gk,interior:eo(lin(t,b-.15,b+.2)),win:t>kf-.1?eo(lin(t,kf-.1,kf+.2)):0,glint:.9*bell(t,b-.05,b+.5)});
  if(t>st-.05&&t<st+.7){const k=lin(t,st-.05,st+.7);for(let s=0;s<16;s++){const r=R(s*5),a=-PI*(.55+r()*.4);circ(cx-300+Math.cos(a)*k*220*r(),440+Math.sin(a)*k*160+k*k*120,6+r()*8,`rgba(240,246,252,${1-k})`)}}
  if(t>b&&t<kf){for(let i=0;i<3;i++){const ph=(t*1.3+i/3)%1;txt('BLA',cx-60+i*70,150-ph*120,26,`rgba(255,255,255,${.7*(1-ph)})`,{})}}}
 // helten med pistolen; skjult mens nærbilledet af pistolen vises
 const W1=[gb-.25,kn+.35],W2=[dm-.3,dp+.35],inW=w=>t>w[0]&&t<w[1];
 if(t>LT(21)-.7&&t<W2[0]&&!inW(W1)){const up=t>kn?1:0,a=up?aimA(13420,40,.9,-1,13120,240):.18,el=up?0:.1;
  footShadow(13420,40,110);person(13420,40,.9,{hat:'hood',seed:240,dir:-1,armF:a,elF:el,armB:up?.5:.1,elB:up?1.1:.1,side:-1});
  rect(13420-.9*36,40-.9*536,.9*24,.9*6,'rgba(214,232,250,.8)');
  const h=handOf(13420,40,.9,-1,a,el);atHand(h,1.4,()=>pistolSil('#0b0e14','rgba(220,235,255,.85)'))}
 const a1=Math.min(lin(t,W1[0]-.05,W1[0]+.12),1-lin(t,W1[1]-.15,W1[1])),a2=Math.min(lin(t,W2[0]-.05,W2[0]+.12),1-lin(t,W2[1]-.15,W2[1]));
 if(a1>0||a2>0){X.save();X.globalAlpha=Math.max(a1,a2);pistolClose(13560,-290,t);X.restore()}}
// nærbillede af pistolen: rejses på "gøb", ladegreb på "bøs", skud på "knep"; lyddæmper skrues på ved "dæmper", dæmpet skud på "dæmpe"
function pistolClose(x,y,t){const gb=T(21,'gøb'),bs=T(21,'bøs'),kn=T(21,'knep'),dm=T(22,'dæmper'),pa=T(22,'på'),dp=T(22,'dæmpe',2);
 const rise=t<dm-.5?1-eo(lin(t,gb-.32,gb+.05)):0;
 const sl=Math.max(bell(t,bs-.12,bs+.16),t>kn&&t<kn+.12?bell(t,kn,kn+.12):0,t>dp&&t<dp+.12?.7*bell(t,dp,dp+.12):0);
 const rec=(t>kn&&t<kn+.4?Math.sin(lin(t,kn,kn+.4)*PI)*(1-.5*lin(t,kn,kn+.4)):0)+(t>dp&&t<dp+.3?.35*Math.sin(lin(t,dp,dp+.3)*PI):0);
 const sup=t<dm-.5?0:eo(lin(t,dm-.15,dm+.12)),spin=lin(t,dm,pa+.15)*3,th=-.06-rec*.32,S=.95,yy=y+rise*560;
 glowE(x-170,yy-60,520,260,'#8fb8e8',.32);glowE(x-120,yy-40,300,140,'#ffffff',.08);
 X.save();X.translate(x,yy);X.scale(-1,1);X.rotate(th);X.scale(S,S);pistolReal({sl,sup,spin});X.restore();
 const W=(px,py)=>{const qx=px*S,qy=py*S,c=Math.cos(th),s=Math.sin(th);return[x-(qx*c-qy*s),yy+(qx*s+qy*c)]},ang=Math.atan2(Math.sin(th),-Math.cos(th));
 if(t>bs-.05&&t<bs+.3){const[gx,gy]=W(-20,-52);glow(gx,gy,80,'#dfeaff',.8*bell(t,bs-.05,bs+.3))}
 // skud på "knep": stort mundingsglimt, hylster, røg
 const d=t-kn;if(d>=0&&d<1.2){const[mx,my]=W(RMUZ[0],RMUZ[1]);muzzle(mx,my,ang,120,d/.09);
  const[px,py]=W(60,-46),cx=px+260*d,cy=py-520*d+1400*d*d;if(d<.7){X.save();X.translate(cx,cy);X.rotate(d*22);rect(-9,-4,18,8,'#d9a441');rect(-9,-4,18,2,'#fff0b8');X.restore()}
  for(let q=0;q<5;q++){const k=lin(d,.05+q*.04,.9+q*.05);if(k>0&&k<1)circ(mx+60*k*(q%2?1:.5),my-140*k-q*10,10+26*k,`rgba(190,200,210,${.16*(1-k)})`)}}
 const d2=t-dp;if(d2>=0&&d2<.9&&sup>.99){const[mx,my]=W(RMUZS[0],RMUZS[1]);muzzle(mx,my,ang,60,d2/.12,{quiet:1});
  const k=lin(d2,0,.9);X.strokeStyle=`rgba(200,210,220,${.5*(1-k)})`;X.lineWidth=6*(1-k)+1;X.beginPath();X.ellipse(mx-80*k,my-30*k,20+50*k,12+30*k,0,0,TAU);X.stroke()}}
// ---------- M: mur, telefonen, snigende skygger ----------
function M_back(t){const tS=T(24,'sneaky'),tSa=T(24,'sætte');
 bld({x:13300,w:900,floors:3,col:'#251c20',brick:1,cols:[13450,13750,14050],ww:150,wh:210},t);
 // væglampe der kaster skygger
 const lx=14150,ly=-560;rect(lx-14,ly-40,28,50,'#0b0f17');ell(lx,ly+12,16,7,'#fff0c8');glow(lx,ly,300,'#ffb45a',.9*LIGHTSX(t,lx));
 // skygger på muren (linje 25)
 if(t>LT(24)-.3&&t<LT(25)+.2){const k=eo(lin(t,tS-.4,tS+.5)),kr=eo(lin(t,tSa-.2,tSa+.15));
  flatDraw(col=>{const sh=(x,s,lean,arm)=>{X.save();X.translate(x,0);X.transform(1,0,-.5,1,0,0);X.scale(s*1.25,s*1.5);fig(0,0,1,{col,hat:'hood',lean,armF:arm,elF:.1,seed:250});X.restore()};
   [0,1,2].forEach(i=>sh(lerp(13200,13460+i*110,k)+kr*60,.6,.15,lerp(.4,1.7,kr)));sh(13800,.62,0,.2)},'#050308',.55*LIGHTS(t))}}
function M_front(t){const tP=LT(23),tS1=T(23,'s1'),tT=T(23,'tændt'),tSa=T(24,'sætte');
 if(t>tP-.7&&t<LT(25)-.2){const turn=t>tSa+.1;footShadow(13800,40,110);person(13800,40,.9,{hat:'hood',seed:260,dir:turn?-1:1,armF:t<tT+.8?1.6:.3,elF:t<tT+.8?1.9:.2,side:1,rim:t<tT?'#cfe6ff':AMB});
  if(t<tT+.8){phoneScreen(13852,-430,t,.5)}}}
function phoneScreen(x,y,t,s){const tP=LT(23),tS1=T(23,'s1'),tT=T(23,'tændt');X.save();X.translate(x,y);X.scale(s,s);
 rect(-70,-130,140,260,'#05070a');rect(-62,-118,124,236,'#0e1a2a');glow(0,0,260,'#bfe0ff',.8);
 const words=LINES[23].w.slice(0,5).map(w=>w[1]);words.forEach((wt_,i)=>{if(t<wt_-.02)return;const k=backO(lin(t,wt_-.02,wt_+.12));X.save();X.translate(0,-90+i*38);X.scale(k,k);X.fillStyle='#e9f2fb';X.beginPath();X.roundRect(-52,-14,104,28,8);X.fill();rect(-42,-6,50,4,'#7a8aa0');rect(-42,2,70,4,'#9aa8ba');X.restore()});
 if(t>tS1-.02){const k=backO(lin(t,tS1-.02,tS1+.14));X.save();X.translate(0,98);X.scale(k,k);X.fillStyle=RED;X.beginPath();X.roundRect(-56,-22,112,44,10);X.fill();txt('S1',0,14,34,'#fff',{});X.restore()}
 X.restore()}
// ---------- N: blokken hvor vinduerne tænder i en kæde ----------
function N_back(t){const L=LT(25);const ws=LINES[25].w.map(w=>w[1]);const din=T(25,'bitch',3)||0;
 const cells=[];[14330,14570,14810,15050].forEach((cx,i)=>{for(let f=1;f<=6;f++)cells.push([cx,f])});
 const order=[[0,5],[2,4],[1,2],[3,3],[0,1],[2,6],[3,1],[1,5],[3,5]];
 bld({x:14200,w:1000,floors:6,col:'#1a2130',cols:[14330,14570,14810,15050],ww:150,wh:210,lit:(f,i)=>0,
  special:(f,i,cx,cy)=>{const oi=order.findIndex(([a,b])=>a===i&&b===f);if(oi<0)return 0;const tw=ws[Math.min(oi,ws.length-1)];const k=t>=tw-.03&&t<L+4.5?eo(lin(t,tw-.03,tw+.1)):0;
   const red=oi===6;win(cx,cy,150,210,k,{col1:red?'#ff8a7a':'#dff0ff',col2:red?'#a8231a':'#5a8ab0',noglow:1,curt:0,room:(x,y,w,h,kk)=>{circ(x,y-10,24,'rgba(8,12,20,.9)');rect(x-34,y+16,68,90,'rgba(8,12,20,.9)');rect(x+6,y-6,16,26,'#ffffff')}});
   if(k>0)glow(cx,cy,220,red?'#ff4a36':'#9fd0ff',.6*k);return 1}},t);
 // kæde-linjer mellem de tændte vinduer
 X.save();X.globalCompositeOperation='lighter';X.setLineDash([16,14]);X.lineWidth=5;for(let i=1;i<order.length;i++){const tw=ws[Math.min(i,ws.length-1)];if(t<tw||t>L+4.5)continue;const k=eo(lin(t,tw,tw+.2));
  const p=order[i-1],q=order[i];const ax=[14330,14570,14810,15050][p[0]],ay=-440-(p[1]-1)*360-180,bx=[14330,14570,14810,15050][q[0]],by=-440-(q[1]-1)*360-180;X.strokeStyle=`rgba(180,220,255,${.7*k})`;X.beginPath();X.moveTo(ax,ay);X.lineTo(lerp(ax,bx,k),lerp(ay,by,k));X.stroke()}X.restore()}
// ---------- O: kanalen der fryser ----------
function O_back(t){// kaj-rækværk (åbent ud mod byen på den anden side)
 for(let x=15200;x<16600;x+=120){rect(x-8,-170,16,170,'#0b0f17')}rect(15200,-176,1400,14,'#0b0f17');rect(15200,-96,1400,8,'#0b0f17');snowCap(15200,16600,-176,10,140);
 lamp(15520,900,LIGHTSX(t,15520),1);lamp(16350,900,LIGHTSX(t,16350),-1);
 // termometer
 const tK=T(26,'koldere');X.save();X.translate(16060,-150);rect(-10,-560,20,560,'#0b0f17');rect(-46,-560,92,300,'#e9eef3');rect(-12,-540,24,240,'#c8d0d8');
 const lev=lerp(.55,.12,eo(lin(t,tK-.05,tK+.6)));rect(-8,-300-240*lev,16,240*lev,RED);circ(0,-290,22,RED);for(let i=0;i<8;i++)rect(14,-530+i*30,16,3,'#4a5a6a');X.restore()}
function canalWater(t,a,b){const tT=T(25,'test'),tF=T(26,'frozen'),tN=T(26,'november');const fr=t<tF-.25||t>LT(27)+6?(t>LT(27)+6?1:0):1;
 // vand
 const g=X.createLinearGradient(0,172,0,700);g.addColorStop(0,'#0a1422');g.addColorStop(1,'#050a12');X.fillStyle=g;X.fillRect(a,172,b-a,560);
 for(let i=0;i<30;i++){const r=R(i*5),x=a+r()*(b-a),y=200+r()*320;rect(x,y+Math.sin(t*2+i)*4,60+r()*80,3,'rgba(255,190,110,.25)')}
 // frost-front
 const fx=t<tF-.25?a:lerp(a,b,eio(lin(t,tF-.25,tF+.6)));
 if(fx>a){X.save();X.beginPath();X.rect(a,172,fx-a,560);X.clip();const g2=X.createLinearGradient(0,172,0,700);g2.addColorStop(0,'#cfe4f2');g2.addColorStop(1,'#8fb3cc');X.fillStyle=g2;X.fillRect(a,172,b-a,560);
  X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=3;for(let i=0;i<26;i++){const r=R(i*13+1);X.beginPath();let x=a+r()*(b-a),y=180+r()*360;X.moveTo(x,y);for(let s=0;s<5;s++){x+=(r()-.3)*140;y+=(r()-.5)*60;X.lineTo(x,y)}X.stroke()}X.restore();
  if(fx<b){glowE(fx,380,120,260,'#e6f6ff',.9);rect(fx-3,172,6,560,'rgba(255,255,255,.8)')}}
 // både
 [[a+480,1],[a+1180,-1]].forEach(([x,d])=>{X.save();X.translate(x,300+(fx>x?0:Math.sin(t*1.6+x)*6));poly([[-170,0],[170,0],[130,70],[-140,70]],'#1a2232');poly([[-140,0],[120,0],[90,-60],[-120,-60]],'#2a3a50');snowCap(-140,120,-60,18,x);X.restore()});
 // rødt blad frosset i isen
 const lx=a+800,ly=420;X.save();X.translate(lx,ly);X.rotate(.5);X.fillStyle=RED;X.beginPath();X.moveTo(0,-34);X.quadraticCurveTo(30,-10,0,34);X.quadraticCurveTo(-30,-10,0,-34);X.fill();rect(-1.5,0,3,46,'#7a1a14');X.restore();
 if(fx>lx){X.fillStyle='rgba(210,235,250,.45)';X.beginPath();X.ellipse(lx,ly,70,46,.4,0,TAU);X.fill();glow(lx,ly,120,'#bfe6f7',.4+.4*bell(t,tN-.05,tN+.6))}
 // revnen ved kanten på "test"
 if(t>tT-.05){const k=eo(lin(t,tT-.05,tT+.25));X.strokeStyle='rgba(235,248,255,.95)';X.lineWidth=4;for(let s=0;s<9;s++){const r=R(s*19+3),an=r()*TAU;X.beginPath();X.moveTo(a+140,230);X.lineTo(a+140+Math.cos(an)*k*(100+r()*150),230+Math.sin(an)*k*(40+r()*50));X.stroke()}}}
function O_front(t){const tT=T(25,'test');if(t>tT-.9&&t<LT(27)-.2){const x=lerp(15250,15330,lin(t,tT-.9,tT-.1)),down=t>tT-.1;footShadow(x,down?230:40,100);
  person(x,(down?230:40)+(down?Math.sin(lin(t,tT-.1,tT+.3)*PI)*-30:0),.9,{hat:'hood',seed:270,ph:down?0:(x-15250)/30,legF:down?-.5:undefined,knF:down?.2:undefined,armF:down?.8:undefined,armB:down?-.6:undefined,side:-1})}}
// ---------- P: busstop ----------
function P_back(t){bld({x:16600,w:800,floors:4,col:'#1d2433',cols:[16750,17050,17300],ww:140,wh:200},t);
 [16750,17150].forEach(cx=>win(cx,-230,160,200,1))}
function busX(t){const tS=T(27,'senere');if(t<tS-.7)return null;if(t<tS)return lerp(15600,16980,eo(lin(t,tS-.7,tS)));if(t<tS+.6)return 16980;return lerp(16980,18400,ei(lin(t,tS+.6,tS+1.8)))}
function P_front(t){const tSk=T(27,'skat'),tS=T(27,'senere'),tTel=T(28,'telefonen'),tSkr=T(28,'skriver');
 // læskur
 rect(16880,-560,420,20,'#0b0f17');snowCap(16870,17310,-560,22,150);rect(16884,-540,10,540,'#0b0f17');rect(17286,-540,10,540,'#0b0f17');
 X.fillStyle='rgba(160,190,220,.12)';X.fillRect(16894,-540,392,480);rect(17190,-480,90,380,'#0b0f17');rect(17196,-474,78,368,'#e9f4ff');glow(17235,-290,200,'#dff0ff',.7*LIGHTSX(t,17235));
 X.save();X.translate(17235,-300);for(let i=0;i<6;i++){X.rotate(PI/3);rect(-3,0,6,50,'#6aa0c4')}X.restore();
 rect(17360,-760,12,760,'#0b0f17');circ(17366,-780,46,'#f4f8fb');txt('BUS',17366,-764,34,'#1f4f8f',{});
 // hende (rød frakke) – går med bussen
 const bx=busX(t);
 if(t>LT(27)-.8&&(bx===null||t<tS)){footShadow(17000,40,100);const turn=t>tSk-.1;person(17000,40,.9,{hat:'bun',dress:RED,dir:turn?-1:1,seed:280,armF:.2,side:-1,rim:'#ffd0a0'});
  if(t>tSk&&t<tSk+1.4){const k=lin(t,tSk,tSk+1.4);X.save();X.globalAlpha=(1-k)*.8;X.fillStyle='#eef6ff';heartPath(16950-k*40,-520-k*160,40+k*30);X.fill();X.restore()}}
 // helten kommer gående og bliver stående
 if(t>LT(27)-1&&t<LT(29)+.4){const x=lerp(16560,16760,lin(t,LT(27)-1,LT(27)-.1));footShadow(x,40,110);person(x,40,.9,{hat:'hood',seed:290,ph:t<LT(27)-.1?(x-16560)/34:0,armF:t>LT(28)-.2?1.6:.2,elF:t>LT(28)-.2?1.9:.2,side:1,rim:t>LT(28)-.2?'#cfe6ff':AMB});
  if(t>LT(28)-.2&&t<LT(29)+.2)callScreen(16812,-430,t,.5)}
 // bussen
 if(bx!==null){X.save();X.translate(bx,400);rect(-620,-430,1240,400,'#1b2a3e');rect(-620,-430,1240,40,'#c8d4e0');snowCap(-610,610,-432,22,170);
  for(let i=0;i<7;i++){rect(-580+i*170,-360,140,150,'#ffcf86');if(i===3&&t>tS)circ(-510+i*170,-300,30,'#1a0e08')}
  rect(500,-360,100,320,'#0b0f17');[-430,420].forEach(wx=>{circ(wx,-30,70,'#07090d');circ(wx,-30,32,'#2a3242')});txt('24',560,-380,40,'#ffb45a',{f:'Mono',glow:'rgba(255,160,60,.9)'});X.restore();
  glow(bx+610,330,180,'#fff0c8',.9);glowE(bx,-80,700,120,'#ffcf86',.4)}}
function callScreen(x,y,t,s){const tTel=T(28,'telefonen'),tSkr=T(28,'skriver');X.save();X.translate(x,y);X.scale(s,s);rect(-70,-130,140,260,'#05070a');rect(-62,-118,124,236,'#0e1a2a');glow(0,0,260,'#bfe0ff',.8);
 if(t<tSkr-.15){X.fillStyle=RED;heartPath(0,-50,50);X.fill();txt('SKAT',0,10,30,'#ffffff',{});const nr=t>tTel;txt(nr?'INGEN SVAR':'RINGER…',0,46,nr?17:18,nr?'#ff7a6a':'#cfe3f0',{});
  if(!nr){const p=(t*1.5)%1;X.strokeStyle=`rgba(255,255,255,${1-p})`;X.lineWidth=3;X.beginPath();X.arc(0,-50,40+p*40,0,TAU);X.stroke()}circ(0,88,22,nr?'#5a1a14':'#d9302a')}
 else{const k=backO(lin(t,tSkr-.15,tSkr+.05));X.save();X.translate(20,-20);X.scale(k,k);X.fillStyle='#4a8ad8';X.beginPath();X.roundRect(-40,-20,80,40,12);X.fill();X.fillStyle='#fff';heartPath(0,0,24);X.fill();X.restore();
  if(t>tSkr+.2)txt('SENDT',30,22,14,'#9fb0c4',{})}
 X.restore()}
// ---------- Q: hjem mod baren ----------
function Q_back(t){bld({x:17400,w:600,floors:3,col:'#212a39',cols:[17550,17850],ww:150,wh:210,chim:[17700]},t);bld({x:18000,w:600,floors:4,col:'#1c2433',brick:1,cols:[18150,18450],ww:150,wh:210},t);
 [17550,17850,18150,18450].forEach(cx=>win(cx,-230,150,190,R(cx*3)()<.6?1:0))}
function Q_front(t){lamp(17700,900,LIGHTSX(t,17700),1);lamp(18300,900,LIGHTSX(t,18300),1)}
// ---------- alle steder ----------
const SPOTS=[
 {a:0,b:1100,back:A_back,front:A_front},{a:1100,b:2500,back:B_back,front:B_front},{a:2500,b:3500,back:C_back,front:C_front},{a:3500,b:4500,back:D_back},
 {a:4500,b:5360,back:E_back,front:E_front},{a:5300,b:6600,back:F_back,front:F_front},{a:6600,b:8300,back:G_back,front:G_front},{a:7400,b:9300,back:H_back},
 {a:9300,b:10700,back:I_back,front:I_front},{a:10700,b:11500,back:J_back},{a:11500,b:12000,back:K_back,front:K_front},{a:12000,b:13300,back:L_back,front:L_front},
 {a:13300,b:14200,back:M_back,front:M_front},{a:14200,b:15200,back:N_back},{a:15200,b:16600,back:O_back,front:O_front},{a:16600,b:17400,back:P_back,front:P_front},{a:17400,b:18600,back:Q_back,front:Q_front}];
// rækkefølge for bagtæppet: højhuset H tegnes før banen G
const BACK_ORDER=[0,1,2,3,4,5,7,6,8,9,10,11,12,13,14,15,16];
function world(t,C){const z=C.z,x0=C.x-760/z,x1=C.x+760/z;const ks=[];for(let k=Math.floor(x0/WD)-1;k<=Math.floor(x1/WD)+1;k++)ks.push(k);
 const each=(fn)=>{for(const k of ks)for(const i of BACK_ORDER){const s=SPOTS[i];if(s.a+k*WD>x1||s.b+k*WD<x0)continue;const f=fn(s);if(!f)continue;X.save();X.translate(k*WD,0);f(t);X.restore()}};
 each(s=>s.back);ground(t,C);each(s=>s.front);
 // halstørklædet (over alt)
 const sc=scarfAt(t);if(sc){for(const k of ks){const x=sc.x+k*WD;if(x<x0-400||x>x1+400)continue;X.save();X.translate(k*WD,0);scarfR(sc.x,sc.y,t,sc);X.restore()}}}
// ---------- skærm-ekstra: vindstød, frost, efterårsblade, mørke ----------
function SNOWDENS(t){const L=LT(29);return 1+.6*lin(t,L,L+1.5)*(1-lin(t,TOTAL-1.2,TOTAL-.2))+.5*bell(t,T(6,'vinter')-.1,T(6,'vinter')+1.2)}
function FXEXTRA(t,C){const tW=T(6,'vinter');
 FXSHOOT(t);
 if(t>tW-.1&&t<tW+1.3){const g=bell(t,tW-.1,tW+1.3);X.strokeStyle=`rgba(240,246,252,${.75*g})`;X.lineWidth=4;for(let j=0;j<34;j++){const r=R(j*7+STEP%3),y=500+r()*1400,x=W-(((t-tW)*2600+r()*1500)%1700);X.beginPath();X.moveTo(x,y);X.lineTo(x+150+r()*140,y-20);X.stroke()}}
 // frost i hjørnerne på "koldere end december" og "frozen"
 const fz=Math.max(bell(t,T(16,'koldere')-.1,T(16,'december')+1.2),bell(t,T(26,'frozen')-.1,T(26,'november')+.9));
 if(fz>0){const g=M.createRadialGradient(540,960,600,540,960,1250);g.addColorStop(0,'rgba(210,235,250,0)');g.addColorStop(1,`rgba(210,235,250,${.6*fz})`);M.fillStyle=g;M.fillRect(0,0,W,H);
  M.strokeStyle=`rgba(245,252,255,${.7*fz})`;M.lineWidth=2.5;for(let n=0;n<26;n++){const r=R(n*9+5),cx=r()<.5?0:W,cy=r()*H,a=(cx?PI:0)+(r()-.5)*1.4,l=fz*(80+r()*220);M.beginPath();M.moveTo(cx,cy);const ex=cx+Math.cos(a)*l,ey=cy+Math.sin(a)*l;M.lineTo(ex,ey);
   for(let b=1;b<4;b++){const bx=lerp(cx,ex,b/4),by=lerp(cy,ey,b/4);M.moveTo(bx,by);M.lineTo(bx+Math.cos(a+.8)*l*.22,by+Math.sin(a+.8)*l*.22);M.moveTo(bx,by);M.lineTo(bx+Math.cos(a-.8)*l*.22,by+Math.sin(a-.8)*l*.22)}M.stroke()}}
 // efterårsblade (husker tilbage ... november)
 const lv=bell(t,LT(18)-.2,T(18,'november')+.8);if(lv>0){for(let j=0;j<26;j++){const r=R(j*17+4),x=(r()*1200+Math.sin(t*2+j)*60)%1200-60,y=((r()*2000+t*380)%2100)-90;M.save();M.globalAlpha=lv*.9;M.translate(x,y);M.rotate(t*3+j);M.fillStyle=j%3?'#d0602a':'#a8231a';M.beginPath();M.ellipse(0,0,14,7,0,0,TAU);M.fill();M.restore()}}}
function FXSHOOT(t){// lysglimt fra skud + rød smerte i kanten
 let f=0;for(const s of SHOTS()){const d=t-s.t;if(d>=0&&d<.09)f=Math.max(f,1-d/.09)}
 [[T(21,'knep'),1.4],[T(15,'rammer'),1],[T(15,'sigter'),1]].forEach(([s,a])=>{const d=t-s;if(d>=0&&d<.1)f=Math.max(f,a*(1-d/.1))});
 if(f>0){M.save();M.globalCompositeOperation='lighter';M.fillStyle=`rgba(255,200,140,${.11*f})`;M.fillRect(0,0,W,H);M.restore()}
 const kn=T(0,'kniv'),sm=T(0,'smerte'),p=Math.max(.6*bell(t,kn-.02,kn+.35),bell(t,sm-.05,sm+.7));
 if(p>0){const g=M.createRadialGradient(540,960,350,540,960,1150);g.addColorStop(0,'rgba(200,0,0,0)');g.addColorStop(1,`rgba(200,10,0,${.5*p})`);M.fillStyle=g;M.fillRect(0,0,W,H)}}
function SHAKES(){return [[T(0,'kniv'),14],[T(1,'trammer'),10],[T(5,'knækket'),12],[T(0,'smerte'),9],[T(9,'shooter'),6],[T(9,'holdet'),4],[T(9,'sigter'),8],[T(10,'sigter'),8],[T(11,'shooters'),6],[T(11,'holdet'),4],[T(11,'sigter'),10],[T(14,'nægter'),10],[T(15,'rammer'),6],[T(15,'sigter'),9],[T(19,'bil'),8],[T(20,'stop'),12],[T(21,'knep'),10],[T(22,'læg'),6],[T(22,'dæmpe',2),4],[T(23,'tændt'),8],[T(25,'test'),10],[T(26,'frozen'),8]]}
// ---------- kamera-rute ----------
function CAMKEYS(){const Tt=T,L=LT;return [
 [0,560,-700,1.35,1250],[.75,560,-700,1.42,1250],[Tt(0,'smerte')+.25,555,-690,1.5,1250],
 [Tt(1,'piller')-.12,250,-90,1.5,1300],[Tt(1,'væreste')+.45,255,-95,1.62,1300],
 [L(2)+.15,1580,-170,1.2,1360],[Tt(2,'kæreste')-.3,1760,-420,.98,1350],[Tt(2,'kæreste')+.4,1770,-430,1.0,1350],
 [Tt(3,'kvinden')-.1,1610,-1320,1.45,1250],[Tt(3,'sværeste')+.55,1615,-1320,1.75,1250],
 [L(4)+.35,2860,-250,.95,1350],[Tt(4,'elsker')-.05,3050,-80,1.12,1250],[Tt(4,'elsker')+.75,3070,-80,1.2,1250],
 [Tt(5,'gaden')+.05,3270,-330,1.02,1350],[Tt(5,'knækket')+.6,3320,-260,1.15,1350],
 [L(6)-.08,4000,-300,1.15,1320],[Tt(6,'vinter')+.45,4005,-300,1.28,1320],
 [L(7)+.25,4820,-250,1.02,1350],[Tt(7,'find')-.1,5030,-250,1.0,1350],[Tt(7,'find')+.45,5140,-230,1.1,1350],
 [L(8)+.15,5820,-460,.82,1350],[Tt(8,'mist',2)+.05,5980,-700,.78,1350],
 [L(9)+.1,7640,-450,.92,1350],[Tt(9,'sigter')+.5,7650,-450,.94,1350],[Tt(11,'sigter')+.6,7660,-470,.96,1350],
 [Tt(12,'mist')-.35,7520,-640,.86,1400],[Tt(12,'mist')+.45,7560,-680,.86,1400],
 [L(13)+.3,7740,-1150,.8,1300],[Tt(13,'mist')+.8,7880,-2300,.8,1100],
 [36.9,8500,-2760,.6,1100],[39.3,8580,-2780,.64,1100],
 [L(14)-.15,9600,-260,1.1,1350],[Tt(14,'nægter')+.45,9620,-250,1.2,1350],
 [Tt(15,'rammer')-.25,10200,-270,1.1,1350],[Tt(15,'sigter')+.1,10290,-260,1.25,1350],
 [L(16)+.15,11060,-420,1.02,1350],[Tt(16,'december')+.45,11090,-430,1.12,1350],
 [L(17)+.1,11660,-300,1.0,1350],[Tt(17,'remember')+.3,11710,-320,1.08,1350],
 [L(18)+.2,11833,-200,2.6,1150],[Tt(18,'november')+.45,11833,-190,2.8,1150],
 [L(19)+.2,12150,250,1.0,1250],[Tt(19,'bil')+.1,12480,250,1.35,1200],[Tt(19,'jagt')+.05,12575,285,1.6,1150],[Tt(19,'efter')+.1,12585,285,1.68,1150],[L(20)+.35,12800,200,1.05,1300],
 [Tt(20,'stop')+.2,13060,300,1.05,1300],[Tt(20,'kæft')+.2,13110,290,1.1,1300],
 [Tt(21,'gøb')+.15,13450,-330,2.2,1250],[Tt(21,'knep')+.12,13450,-330,2.4,1250],
 [Tt(22,'læg')+.1,13240,140,.95,1300],[Tt(22,'dæmper')-.05,13450,-330,2.0,1250],[Tt(22,'dæmpe',2)+.12,13450,-330,2.15,1250],
 [Tt(23,'pludselig')+.05,13852,-430,1.75,1250],[Tt(23,'tændt')-.05,13852,-430,1.9,1250],
 [Tt(23,'tændt')+.7,13800,-650,.82,1350],[Tt(24,'sneaky')-.1,13600,-450,.95,1350],[Tt(24,'sætte')+.35,13680,-450,1.05,1350],
 [L(25)+.3,14700,-1180,.6,1250],[Tt(25,'test')-.55,14880,-1050,.6,1250],[Tt(25,'test')+.05,15350,-60,1.22,1350],
 [L(26)+.1,15720,0,.84,1300],[Tt(26,'koldere')+.1,15990,-150,.95,1350],[Tt(26,'november')+.05,16000,420,2.1,1150],[Tt(26,'november')+.6,16000,420,2.25,1150],
 [L(27)+.05,16860,-200,.92,1300],[Tt(27,'senere')+.6,16960,-200,.88,1300],
 [L(28)+.05,16812,-430,1.75,1250],[Tt(28,'skriver')+.4,16812,-430,1.9,1250],
 [L(29)+.3,17500,-700,.62,1350],[TOTAL-1.0,18700,-880,.52,1300],[TOTAL,560+WD,-700,1.35,1250]]}
