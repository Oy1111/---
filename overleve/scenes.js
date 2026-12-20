// ASFALT-KRIDT – én bogstavelig kridt-tegning pr. linje. T = stop-motion-tid (2'ere). q('ord') = ordets tid i videoen.
// tin: hvordan scenen kommer ind: pan (kameraet kører op ad gaden), erase (svamp tørrer af), wash (regnvand skyller), zoom (match), match (samme billede)
const SCENES=[
// 0  Vi kæmper for at overleve – to figurer skubber en kampesten op ad bakken; en spire bryder igennem asfalten
{tin:'loop',kc:K.y,f(i){const q=s=>wt(i,s);const A=[80,1640],B=[800,1150],P2=[1010,1150];
 seq([{p:[A,B,P2],c:K.w,w:15}],D(0,.42));fl([A,B,P2,[1010,1700],[80,1700],A],K.gr,D(.12,.45),{a:.22,sp:17});
 const yS=x=>x<B[0]?A[1]+(x-A[0])*(B[1]-A[1])/(B[0]-A[0]):B[1],r=122,cx=lerp(330,900,eio(lin(T,q('kæmper'),q('overleve')+.75)));
 const sl=Math.atan2(B[1]-A[1],B[0]-A[0]),onS=cx<B[0]-40;
 const by=onS?yS(cx)-r/Math.cos(sl)*.95:B[1]-r,rot=(cx-330)/r;const bf=D(.18,.38);
 fl(circP(cx,by,r),K.b,bf,{a:.6});ln(circP(cx,by,r,rot),K.w,14,bf);ln(arcP(cx,by,r*.58,rot,rot+1.5),K.w,8,D(.3,.3));ln(arcP(cx,by,r*.36,rot+3,rot+4.3),K.w,8,D(.36,.3));
 const up=T>=q('overleve')+.85,st=Math.floor(T*15/3)%2;
 [[0,K.o],[1,K.p]].forEach(([m,col])=>{const fx=cx-r-74-m*92,fy=yS(fx)-m*4;fig(fx,fy,.8+m*.02,up?'armsUp':st^m?'push':'push2',col,D(.32+m*.12,.45),{face:1})});
 if(up){const k=D(q('overleve')+.85,.25);for(let a=0;a<8;a++){const an=-PI+a*PI/7;ln([[cx+Math.cos(an)*(r+24),by+Math.sin(an)*(r+24)],[cx+Math.cos(an)*(r+70),by+Math.sin(an)*(r+70)]],K.y,10,k,{notip:1})}}},
 o(i){sprout(150,1760,eio(lin(T,wt(i,'overleve'),wt(i,'overleve')+.7)))}},
// 1  Så vi ka' få det bedre – søjlediagram der vokser, en lille figur klatrer, pil skyder op
{tin:'pan',kc:K.g,f(i){const q=s=>wt(i,s),S=SCN[i];ln([[170,780],[170,1570],[970,1570]],K.w,14,D(S,.45));
 const bars=[[250,170,K.g,q('så')],[420,320,K.b,q('vi')],[590,470,K.p,q('ka')],[760,630,K.y,q('få')]];
 bars.forEach(([x,h,c,t0])=>{const hh=h*eo(lin(T,t0,t0+.28)),P=rectP(x,1570-hh,124,hh);if(hh>2){fl(P,c,1,{a:.55});ln(P,c,12,1,{notip:1})}});
 const hop=[[312,1400-12,q('vi')+.1],[482,1250-12,q('få')+.1],[652,1100-12,q('det')+.12],[822,940-12,q('bedre')+.2]];
 let fp=null;for(let k=0;k<hop.length;k++){const[hx,hy,ht]=hop[k];if(T>=ht){fp=[hx,hy];const nx=hop[k+1];if(nx&&T>nx[2]-.2){const u=lin(T,nx[2]-.2,nx[2]);fp=[lerp(hx,nx[0],u),lerp(hy,nx[1],u)-Math.sin(PI*u)*90]}}}
 if(fp)fig(fp[0],fp[1],.42,T>=q('bedre')+.45?'armsUp':'stand',K.w,1,{w:24});
 arrow([[200,1470],[380,1330],[470,1390],[690,1130],[930,800]],K.o,20,D(q('bedre'),.42),56)}},
// 2  Hver dag er en ny dag – hinkerude med ugedage; en rigtig sten hopper felt for felt
{tin:'erase',kc:K.y,f(i){const q=s=>wt(i,s),S=SCN[i];const sq=(cx,cy)=>rectP(cx-80,cy-80,160,160);
 const cells=[[540,1620,'MAN'],[540,1460,'TIR'],[460,1300,'ONS'],[620,1300,'TOR'],[540,1140,'FRE'],[460,980,'LØR'],[620,980,'SØN']];
 seq(cells.map(([x,y])=>({p:sq(x,y),c:K.w,w:12})).concat([{p:arcP(540,900,160,PI,TAU,30),c:K.w,w:12}]),D(S,.55));
 cells.forEach(([x,y,l],k)=>ctxt(l,x,y+18,50,[K.p,K.b,K.g,K.o,K.v,K.p,K.b][k],D(S+.15+k*.05,.15)));
 const ny=D(q('ny'),.3);if(ny>0){fl([...arcP(540,900,160,PI,TAU,30),[700,900],[380,900]],K.y,ny,{a:.6})}
 ctxt('NY DAG',540,870,58,ny>0?K.w:K.y,D(S+.5,.2));
 if(T>=q('dag',1)){const k=D(q('dag',1),.3);for(let a=0;a<7;a++){const an=PI+.2+a*(PI-.4)/6;ln([[540+Math.cos(an)*180,900+Math.sin(an)*180],[540+Math.cos(an)*240,900+Math.sin(an)*240]],K.y,11,k,{notip:1})}}},
 o(i){const q=s=>wt(i,s);const hops=[[540,1950,SCN[i]-.2],[540,1620,q('hver')],[540,1460,q('dag')],[460,1300,q('er')],[540,1140,q('en')],[620,980,q('ny')],[540,860,q('dag',1)]];
 let p=hops[0],h=0;for(let k=1;k<hops.length;k++){const[a,b]=[hops[k-1],hops[k]];if(T>=a[2]&&T<b[2]){const u=lin(T,a[2],b[2]);p=[lerp(a[0],b[0],u),lerp(a[1],b[1],u)];h=Math.sin(PI*u)*.9}else if(T>=b[2])p=b}
 pebble(p[0],p[1],30,h)}},
// 3  Så vi kæmper for at overleve – boksehandsker slår, EKG-linje med hjerte på "overleve"
{tin:'pan',kc:K.r,f(i){const q=s=>wt(i,s),S=SCN[i];const pk=t0=>{const d=T-t0;return d>=0&&d<.35?Math.sin(PI*d/.35):0};
 const p=pk(q('kæmper'))+pk(q('for'))*.6+pk(q('overleve'))*.8;glove(270+p*110,1010,1.55,false,K.r,D(S,.4));glove(810-p*110,1010,1.55,true,K.r,D(S+.12,.4));
 if(p>.3){for(let a=0;a<6;a++){const an=a/6*TAU;ln([[540+Math.cos(an)*60,1000+Math.sin(an)*60],[540+Math.cos(an)*110,1000+Math.sin(an)*110]],K.y,9,1,{notip:1})}}
 const ek=[[60,1420],[300,1420],[330,1395],[360,1420],[470,1420],[500,1460],[540,1250],[580,1500],[610,1420],[720,1420],[750,1398],[780,1420],[1020,1420]];
 const t0=q('for')-.1,t1=q('overleve')+.02,u=T<t1?lin(T,t0,t1)*.5:.5+lin(T,t1,t1+.7)*.5;ln(ek,K.g,12,u);
 const hk=lin(T,q('overleve'),q('overleve')+.2);if(hk>0){const b=1+.12*Math.exp(-((T-q('overleve'))%BEAT)*6);fl(heartP(540,1200,150*b*eo(hk)),K.r,1,{a:.8});ln(heartP(540,1200,150*b*eo(hk)),K.p,12,1,{notip:1})}}},
// 4  Solen den står også op i morgen – solen står op bag byens tage, stråler på slagene
{tin:'pan',kc:K.y,zc:[540,1080],f(i){const q=s=>wt(i,s),S=SCN[i];const cy=lerp(1450+240,1080,eio(lin(T,q('solen'),q('op')+.1)));
 X.save();X.beginPath();X.rect(0,0,W,1450);X.clip();fl(circP(540,cy,220),K.y,D(S+.05,.3),{a:.75});ln(circP(540,cy,220),K.o,14,D(S+.05,.3),{notip:1});X.restore();
 const ray=k=>{const an=PI+.25+k*(PI-.5)/9;return[[540+Math.cos(an)*250,cy+Math.sin(an)*250],[540+Math.cos(an)*330,cy+Math.sin(an)*330]]};
 for(let k=0;k<10;k++){const t0=q('op')+k*.07;if(T>=t0)ln(ray(k),K.y,13,D(t0,.12),{notip:1})}
 const sky=[[60,1450],[60,1330],[170,1330],[170,1250],[260,1250],[260,1360],[330,1360],[330,1210],[400,1170],[470,1210],[470,1380],[640,1380],[640,1280],[720,1280],[720,1180],[820,1180],[820,1320],[900,1320],[900,1240],[1020,1240],[1020,1450]];
 X.save();X.globalCompositeOperation='destination-out';path(sky,true);X.fill();X.restore();
 ln(sky,K.db,12,D(S,.5));fl(sky,K.db,D(S+.2,.4),{a:.3,sp:15,ang:.9});ln([[30,1450],[1050,1450]],K.w,14,D(S,.3));
 const wins=[[100,1370],[130,1370],[205,1290],[220,1330],[360,1250],[420,1260],[365,1320],[680,1310],[760,1220],[780,1270],[855,1350],[950,1280]];
 wins.forEach(([x,y],k)=>{const f=D(q('i')+k*.03,.1);if(f>0)fl(rectP(x,y,22,26),K.y,f,{a:.8})});
 const bd=D(q('morgen'),.3);ln(qP([700,820],[730,790],[760,820]),K.w,9,bd,{notip:1});ln(qP([760,820],[790,790],[820,820]),K.w,9,bd,{notip:1});ln(qP([380,870],[400,850],[420,870]),K.w,8,bd,{notip:1});ln(qP([420,870],[440,850],[460,870]),K.w,8,bd,{notip:1})}},
// 5  Og når den gør får du det bedre – solen får et ansigt; sur mund bliver til smil på "bedre", blomster springer ud
{tin:'zoom',kc:K.o,zi:[540,1080],f(i){const q=s=>wt(i,s),S=SCN[i];fl(circP(540,1080,290),K.y,1,{a:.75});ln(circP(540,1080,290),K.o,15,1,{notip:1});
 for(let k=0;k<16;k++){const an=k/16*TAU+.1,l=k%2?60:95;ln([[540+Math.cos(an)*320,1080+Math.sin(an)*320],[540+Math.cos(an)*(320+l),1080+Math.sin(an)*(320+l)]],K.y,13,D(S+.1+k*.02,.1),{notip:1})}
 const m=eio(lin(T,q('bedre'),q('bedre')+.22)),cy=lerp(1135,1300,m);ln(qP([430,1200],[540,cy],[650,1200]),K.dk,16,1,{notip:1});
 if(m<1){ln([[400,975],[470,1000]],K.dk,12,1,{notip:1});ln([[680,975],[610,1000]],K.dk,12,1,{notip:1});fl(circP(450,1040,20),K.dk,1,{a:.9});fl(circP(630,1040,20),K.dk,1,{a:.9});
  const td=lin(T,q('når'),q('bedre'));if(td>0){const ty=1070+td*130;fl(crP([[450,ty],[436,ty+30],[450,ty+44],[464,ty+30]],4,true),K.b,1,{a:.9})}}
 else{ln(arcP(450,1050,30,PI*1.1,PI*1.9,10),K.dk,13,1,{notip:1});ln(arcP(630,1050,30,PI*1.1,PI*1.9,10),K.dk,13,1,{notip:1});fl(circP(390,1150,42),K.p,D(q('bedre')+.15,.2),{a:.7});fl(circP(690,1150,42),K.p,D(q('bedre')+.15,.2),{a:.7})}
 const fls=[[140,1660,K.p],[300,1600,K.b],[780,1600,K.w],[940,1660,K.o],[540,1700,K.v]];fls.forEach(([x,y,c],k)=>{const t0=q('bedre')+.25+k*.12,f=D(t0,.25);if(f<=0)return;
  ln([[x,y+120],[x,y+20]],K.gd,10,f,{notip:1});if(f>.5){const g=lin(f,.5,1);for(let a=0;a<6;a++){const an=a/6*TAU;fl(circP(x+Math.cos(an)*30*g,y+Math.sin(an)*30*g,22*g),c,1,{a:.75})}fl(circP(x,y,16*g),K.y,1,{a:.9})}})}},
// 6  Hver dag er en ny dag – solen går over himlen, bliver til måne og stjerner, ny sol på "ny dag"
{tin:'erase',kc:K.y,f(i){const q=s=>wt(i,s),S=SCN[i];const arc=arcP(540,1500,400,PI,TAU,40,640);for(let k=0;k<20;k+=2)ln(part(arc.slice(k*2,k*2+3),1),K.w,8,D(S+k*.015,.1),{notip:1,a:.6});
 ln([[40,1500],[1040,1500]],K.w,14,D(S,.3));const hs_=houseP(840,1420,1);seq([{p:hs_.roof,c:K.o,w:12},{p:hs_.body,c:K.o,w:12},{p:hs_.door,c:K.o,w:8}],D(S+.15,.4));
 const night=T>=q('dag')+.25&&T<q('ny');if(night)fl(hs_.win,K.y,1,{a:.9});else ln(hs_.win,K.o,8,D(S+.4,.1),{notip:1});
 const pos=th=>[540+400*Math.cos(th),1500+640*Math.sin(th)];
 if(T<q('dag')+.25){const th=lerp(PI+.18,TAU-.18,lin(T,S,q('dag')+.25)),[x,y]=pos(th);fl(circP(x,y,64),K.y,1,{a:.8});ln(circP(x,y,64),K.o,11,1,{notip:1});for(let a=0;a<8;a++){const an=a/8*TAU+T;ln([[x+Math.cos(an)*80,y+Math.sin(an)*80],[x+Math.cos(an)*108,y+Math.sin(an)*108]],K.y,9,1,{notip:1})}}
 else if(T<q('ny')){const th=lerp(PI+.18,PI+1.4,lin(T,q('dag')+.25,q('ny'))),[x,y]=pos(th);const mp=[...arcP(x,y,62,PI*.4,PI*1.6,20),...arcP(x+28,y,52,PI*1.45,PI*.55,20)];
  fl(mp,K.b,1,{a:.8});ln(mp,K.w,10,1,{notip:1});[[260,900],[420,780],[700,760],[860,880],[560,640+300],[330,1100],[780,1060]].forEach(([sx,sy],k)=>{if(T>=q('dag')+.3+k*.04)fl(starP(sx,sy,22),K.w,1,{a:.9})})}
 else{const g=eo(lin(T,q('ny'),q('ny')+.25)),[x,y]=[540,860];fl(circP(x,y,110*g),K.y,1,{a:.8});ln(circP(x,y,110*g),K.o,13,1,{notip:1});const k=D(q('dag',1),.3);for(let a=0;a<12;a++){const an=a/12*TAU;ln([[x+Math.cos(an)*135,y+Math.sin(an)*135],[x+Math.cos(an)*190,y+Math.sin(an)*190]],K.y,12,k,{notip:1})}}},
 fx(i){const q=s=>wt(i,s);const a=.5*cl(Math.min(lin(T,q('dag')+.1,q('dag')+.3),1-lin(T,q('ny'),q('ny')+.2)));if(a<=0)return;X.fillStyle=`rgba(8,12,40,${a})`;X.fillRect(0,0,W,H);
  X.save();X.globalCompositeOperation='screen';const g=X.createRadialGradient(852,1432,4,852,1432,70);g.addColorStop(0,`rgba(255,210,110,${a*1.2})`);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(760,1340,190,190);X.restore()}},
// 7  Så vi kæmper for at overleve, ja – hele crewet; garden oppe, knytnæverne i vejret på "ja"
{tin:'pan',kc:K.o,f(i){const q=s=>wt(i,s),S=SCN[i];const xs=[150,345,540,735,930],cs=[K.o,K.p,K.w,K.b,K.g];
 xs.forEach((x,k)=>{const pose=T>=q('ja')?'fistUp':T>=q('kæmper')?'box':'stand';fig(x,1600,.95,pose,cs[k],D(S+k*.12,.45),{face:k<2?1:-1,gloves:pose==='box'?K.r:0,sd:k*9})});
 if(T>=q('ja')){const k=D(q('ja'),.25);for(let a=0;a<9;a++){const an=-PI+.15+a*(PI-.3)/8;ln([[540+Math.cos(an)*420,1180+Math.sin(an)*320],[540+Math.cos(an)*500,1180+Math.sin(an)*390]],K.y,12,k,{notip:1})}}
 if(T>=q('overleve')){ln([[120,1660],[960,1660]],K.y,10,D(q('overleve'),.4))}}},
// 8  Nogen tror at træer er der hvor pengene gror – pengetræ med sedler som blade; rigtige 5-kroner falder
{tin:'wash',kc:K.g,f(i){const q=s=>wt(i,s),S=SCN[i];const tr=[[480,1660],[506,1400],[512,1200],[568,1200],[574,1400],[600,1660]];seq([{p:tr,c:K.br,w:14,fill:K.br,fo:{a:.6}}],D(q('nogen')-.2,.6));
 const br=[[[540,1230],[330,960]],[[540,1250],[420,860]],[[540,1210],[545,800]],[[540,1250],[660,860]],[[540,1230],[760,960]],[[520,1320],[290,1100]],[[560,1320],[800,1100]]];
 br.forEach((b,k)=>ln(b,K.br,12-k*.4,D(q('træer')+k*.05,.25)));
 const notes=[[330,950,-.3],[420,850,.2],[545,790,-.1],[660,850,.25],[760,950,-.2],[290,1090,.1],[800,1090,-.25],[380,1020,.3],[700,1020,-.1],[480,900,-.2],[610,920,.15],[540,1010,.05],[350,1170,-.15],[730,1160,.2]];
 notes.forEach(([x,y,r],k)=>{const t0=q('pengene')+k*.05,f=D(t0,.12);if(f<=0)return;const s=.6+.4*f,P=rotP(rectP(x-40*s,y-24*s,80*s,48*s),x,y,r);fl(P,K.g,1,{a:.75});ln(P,lite(K.g,.3),6,1,{notip:1});ctxt('1000',x,y+9,22*s,K.dk,1,{rot:r,a:.7})});
 fig(170,1640,.62,T>=q('tror')?'point':'stand',K.w,D(q('nogen'),.35),{face:1})},
 o(i){const q=s=>wt(i,s);[[420,1640,q('gror')],[650,1620,q('gror')+.12],[560,1720,q('gror')+.22]].forEach(([x,y,t0])=>{const u=lin(T,t0-.3,t0);if(u<=0)return;const b=T>t0?Math.abs(Math.sin((T-t0)*14))*Math.exp(-(T-t0)*6)*.25:0;coin5(x,y,38,(1-u)*1.2+b)})}},
// 9  Samme penge gør du vender og befjender din bror – to brødre, pengesæk imellem, revne i jorden
{tin:'pan',kc:K.b,f(i){const q=s=>wt(i,s),S=SCN[i];const turned=T>=q('vender');
 fig(300,1600,.95,turned?'cross':'reach',K.b,D(S,.45),{face:turned?-1:1,flip:false});fig(780,1600,.95,turned?'cross':'reach',K.o,D(S+.15,.45),{face:turned?1:-1,flip:true});
 const bag=D(q('penge'),.3);if(bag>0){const by=T>=q('befjender')+.3?1360+eio(lin(T,q('befjender')+.3,q('bror')))*240:1360;const B=crP([[480,by-20],[600,by-20],[630,by+60],[600,by+120],[480,by+120],[450,by+60]],5,true);
  fl(B,K.y,bag,{a:.7});ln(B,K.o,12,bag,{notip:1});ln([[515,by-20],[540,by-60],[565,by-20]],K.o,10,bag,{notip:1});ctxt('KR',540,by+72,52,K.dk,bag)}
 const cr=[[540,700],[500,800],[580,900],[505,1010],[575,1120],[510,1240],[585,1370],[515,1500],[575,1620],[540,1720]];ln(cr,K.r,13,D(q('befjender'),.5));
 const bh=D(q('bror'),.25);if(bh>0){const L=heartP(540,800,150).filter(([x])=>x<=540),R=heartP(540,800,150).filter(([x])=>x>=540);fl(trP(L,-30*bh,0),K.r,1,{a:.75});fl(trP(R,30*bh,0),K.r,1,{a:.75})}}},
// 10 Det starter med forretning, men ender med mord – håndtryk og mappe; på "mord" kridt-omridset af en krop
{tin:'erase',kc:K.r,f(i){const q=s=>wt(i,s),S=SCN[i];const mord=T>=q('mord')-.03;
 if(!mord){const pa=T>=q('men')?eio(lin(T,q('men'),q('men')+.2))*90:0;
  seq([{p:rectP(-20,1110,440-pa,80),c:K.b,w:12,fill:K.b,fo:{a:.5}},{p:crP([[420-pa,1100],[490-pa,1094],[520-pa,1140],[490-pa,1196],[420-pa,1196]],4),c:K.p,w:12,fill:K.p,fo:{a:.5}}],D(S,.5));
  seq([{p:rectP(660+pa,1110,440,80),c:K.o,w:12,fill:K.o,fo:{a:.5}},{p:crP([[660+pa,1100],[590+pa,1094],[560+pa,1140],[590+pa,1196],[660+pa,1196]],4),c:K.p,w:12,fill:K.p,fo:{a:.5}}],D(S+.15,.5));
  if(pa===0&&T>S+.6)for(let k=0;k<3;k++)ln([[520,1120+k*24],[560,1124+k*24]],K.dk,6,1,{notip:1});
  const bc=D(q('forretning'),.35);if(bc>0){const P=rectP(400,1330,280,190);fl(P,K.br,bc,{a:.7});ln(P,lite(K.br,.3),13,bc);ln([[490,1330],[490,1295],[590,1295],[590,1330]],lite(K.br,.3),12,bc,{notip:1});ln([[400,1410],[680,1410]],K.y,8,bc,{notip:1})}}
 else{ln(bodyOutline(540,1200,1.45),K.w,15,D(q('mord')-.03,.32));const tp=D(q('mord')+.2,.3);ln([[40,830],[1040,990]],K.y,30,tp,{notip:1});
  if(tp>.6){X.save();X.translate(540,912);X.rotate(.158);for(let k=-2;k<=2;k++)ctxt('POLITI',k*210,12,30,K.dk,1);X.restore()}}},
 o(i){const q=s=>wt(i,s);if(T<q('mord'))return;const u=lin(T,q('mord')+.1,q('mord')+.35);if(u<=0)return;marker(820,1500,1,(1-eio(u))*1.4)}},
// 11 Til du' død og borte med blæsten, og ender i jorden – omridset blæser væk som støv, blade flyver; graven og gravstenen
{tin:'match',kc:K.b,f(i){const q=s=>wt(i,s);const bo=bodyOutline(540,1200,1.45),bw=lin(T,q('blæsten')-.15,q('blæsten')+.6);
 if(bw<1){const keep=bo.filter((_,k)=>hs(k*3.1)>bw);ln(bo,K.w,15,1,{a:1-bw*.9,notip:1});if(bw>0)keep.forEach(([x,y],k)=>{if(k%2)return;const d=bw*(260+hs(k)*420),a=1-bw;X.globalAlpha=a*.9;X.fillStyle=K.w;X.fillRect(x+d,y-d*.25*hs(k+1),9,9);X.globalAlpha=1})}
 {const ta=1-lin(T,q('blæsten'),q('blæsten')+.4);if(ta>0){ln([[40,830],[1040,990]],K.y,30,1,{notip:1,a:ta});X.save();X.globalAlpha=ta;X.translate(540,912);X.rotate(.158);for(let k=-2;k<=2;k++)ctxt('POLITI',k*210,12,30,K.dk,1);X.restore()}}
 const wd=D(q('borte'),.45);[[880],[1000],[1120]].forEach(([y],k)=>ln(bzP([-40,y],[260,y-140],[520,y+120],[1100,y-60]),K.b,9,cl(wd*1.4-k*.2),{notip:1}));
 const g=D(q('ender'),.4);if(g>0){const top=[[300,1250],[780,1250],[860,1520],[220,1520],[300,1250]];fl(top,K.dk,g,{a:.95,sp:8});fl([[300,1250],[780,1250],[750,1400],[330,1400]],dark(K.br,.45),g,{a:.9,sp:8});
  fl([[330,1400],[750,1400],[860,1520],[220,1520]],K.br,g,{a:.55,sp:9});ln(top,K.br,13,g);ln([[300,1250],[330,1400]],K.br,10,g,{notip:1});ln([[780,1250],[750,1400]],K.br,10,g,{notip:1});ln([[330,1400],[750,1400]],dark(K.br,.3),9,g,{notip:1});
  const mo=crP([[860,1520],[920,1430],[1000,1440],[1040,1540]],5);fl([...mo,[860,1520]],K.br,g,{a:.65});ln(mo,lite(K.br,.2),10,g,{notip:1})}
 const st=D(q('jorden'),.35);if(st>0){const P=[[400,1230],[400,980],...arcP(540,980,140,PI,TAU,20),[680,1230],[400,1230]];fl(P,K.gr,st,{a:.6});ln(P,K.w,13,st);ctxt('R.I.P.',540,1080,56,K.dk,lin(st,.5,1))}
 [[250,1560,K.r],[830,1560,K.r],[540,1600,K.p]].forEach(([x,y,c],k)=>{const f=D(q('jorden')+.2+k*.08,.2);if(f>0){fl(circP(x,y,24*f),c,1,{a:.8});ln([[x,y+24],[x,y+70]],K.gd,8,f,{notip:1})}})},
 o(i){const q=s=>wt(i,s);const m=T<q('ender')?1:1-lin(T,q('ender'),q('ender')+.15);if(m>0)marker(820,1500,1,0);
  [[0,'#d9822b'],[1,'#b5532a'],[2,'#d9b23a']].forEach(([k,c])=>{const u=lin(T,q('borte')+k*.12,q('borte')+k*.12+1.2);if(u<=0||u>=1)return;const x=-80+u*1240,y=900+k*230+Math.sin(u*9+k)*70;leaf(x,y,u*8+k,1,.6+.4*Math.sin(u*PI),c)})}},
// 12 Du vil lede med lys og lygte for verden er stor – mørke; lommelygten finder et verdenskort
{tin:'pan',kc:K.y,f(i){const q=s=>wt(i,s),S=SCN[i];CONT.forEach((c,k)=>{const P=crP(c,5,true);const f=D(S+.1+k*.18,.35);fl(P,[K.g,K.g,K.b,K.o,K.v,K.p][k],f,{a:.55});ln(P,K.w,10,f,{notip:1})});
 for(let k=0;k<3;k++)ln(arcP(540,1100,460,PI*1.04,PI*1.96,30,(k+1)*90),K.w,5,D(S+.2,.4),{a:.35,notip:1});ln(circP(540,1100,470,-PI/2,60,300),K.w,7,D(S,.6),{a:.5});
 const st=D(q('stor'),.3);if(st>0)ln(circP(540,1100,520*lerp(.9,1,st),-PI/2,60,350*lerp(.9,1,st)),K.y,12,st)},
 o(i){flashlight(880,1760,-2.1)},
 fx(i){const q=s=>wt(i,s);const dk=Math.min(lin(T,q('lede')-.3,q('lede')),1-lin(T,q('verden'),q('verden')+.5));if(dk<=0)return;const on=T>=q('lys');
  const path=[[640,520],[540,450],[400,980],[700,1000],[300,1150],[760,1220],[540,1100]],u=lin(T,q('lys'),q('verden')+.4),seg=u*(path.length-1),k=Math.min(path.length-2,Math.floor(seg)),f=eio(seg-k);
  const sx=lerp(path[k][0],path[k+1][0],f),sy=lerp(path[k][1],path[k+1][1],f),rad=260+lin(T,q('verden'),q('verden')+.5)*500;
  const d=DKX;d.setTransform(1,0,0,1,0,0);d.globalCompositeOperation='source-over';d.clearRect(0,0,W*SC,H*SC);d.fillStyle=`rgba(3,5,12,${.86*dk})`;d.fillRect(0,0,W*SC,H*SC);
  if(on){d.globalCompositeOperation='destination-out';const g=d.createRadialGradient(sx*SC,sy*SC,10*SC,sx*SC,sy*SC,rad*SC);g.addColorStop(0,'rgba(0,0,0,1)');g.addColorStop(.6,'rgba(0,0,0,.85)');g.addColorStop(1,'rgba(0,0,0,0)');d.fillStyle=g;d.fillRect(0,0,W*SC,H*SC);
   d.globalAlpha=.45;d.fillStyle='#000';d.beginPath();d.moveTo(800*SC,1720*SC);d.lineTo((sx-rad*.6)*SC,sy*SC);d.lineTo((sx+rad*.6)*SC,sy*SC);d.lineTo(840*SC,1700*SC);d.closePath();d.filter=`blur(${30*SC}px)`;d.fill();d.filter='none';d.globalAlpha=1}
  d.globalCompositeOperation='destination-out';{const g=d.createLinearGradient(0,0,0,820*SC);g.addColorStop(0,'rgba(0,0,0,.62)');g.addColorStop(.8,'rgba(0,0,0,.55)');g.addColorStop(1,'rgba(0,0,0,0)');d.fillStyle=g;d.fillRect(0,0,W*SC,820*SC)}d.globalCompositeOperation='source-over';
  X.save();X.setTransform(1,0,0,1,0,0);X.drawImage(DKC,0,0);if(on){X.globalCompositeOperation='screen';const g=X.createRadialGradient(sx*SC,sy*SC,0,sx*SC,sy*SC,rad*SC);g.addColorStop(0,`rgba(255,220,140,${.22*dk})`);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(0,0,W*SC,H*SC)}X.restore()}},
// 13 Men finde ud af penge ikk' er hvor hjertet det bor – penge streges ud; hjertet med et hus indeni
{tin:'erase',kc:K.p,f(i){const q=s=>wt(i,s),S=SCN[i];const pf=D(q('penge'),.4);
 [[-.25,K.g],[0,K.g],[.25,lite(K.g,.2)]].forEach(([r,c],k)=>{const P=rotP(rectP(170,1100,240,130),290,1165,r);fl(P,c,cl(pf*2-k*.3),{a:.7});ln(P,lite(K.g,.35),9,cl(pf*2-k*.3),{notip:1})});if(pf>.6)ctxt('KR',290,1190,64,K.dk,lin(pf,.6,1),{rot:.25});
 [[250,1340],[330,1360],[290,1300]].forEach(([x,y],k)=>{const f=D(q('penge')+.2+k*.05,.15);if(f>0){fl(circP(x,y,32*f),K.y,1,{a:.75});ln(circP(x,y,32*f),K.o,7,1,{notip:1})}});
 const x1=D(q('ikk'),.16),x2=D(q('ikk')+.14,.16);ln([[140,1000],[440,1420]],K.r,22,x1);ln([[440,1000],[140,1420]],K.r,22,x2);
 arrow(bzP([440,900],[540,820],[600,840],[650,930]),K.w,11,D(q('er'),.3),36);
 const hf=D(q('hjertet'),.4);if(hf>0){fl(heartP(760,1180,380),K.r,hf,{a:.55});ln(heartP(760,1180,380),K.p,15,hf)}
 const hp=houseP(760,1180,1.3),bf=D(q('bor'),.35);if(bf>0){seq([{p:hp.roof,c:K.w,w:12},{p:hp.body,c:K.w,w:12,fill:K.w,fo:{a:.3}},{p:hp.door,c:K.br,w:9}],bf);if(bf>=1){fl(hp.win,K.y,1,{a:.95});ln(bzP([800,1070],[790,1040],[830,1030],[815,1000]),K.gr,7,D(q('bor')+.35,.3),{notip:1})}}}},
// 14 De vil ikke se dig smile – N*ger, mærk dig mine ord – smiley; svampen tørrer smilet væk; taleboble "!!"
{tin:'pan',kc:K.y,f(i){const q=s=>wt(i,s),S=SCN[i];fl(circP(500,1180,240),K.y,D(S,.4),{a:.7});ln(circP(500,1180,240),K.o,14,D(S,.4));
 const ang=T>=q('mærk');fl(circP(420,1110,24),K.dk,D(S+.3,.1),{a:.9});fl(circP(580,1110,24),K.dk,D(S+.32,.1),{a:.9});
 if(ang){ln([[380,1050],[450,1075]],K.dk,12,D(q('mærk'),.12),{notip:1});ln([[620,1050],[550,1075]],K.dk,12,D(q('mærk'),.12),{notip:1})}
 const sm=D(q('smile'),.25),wipe=lin(T,q('smile')+.3,q('smile')+.65);if(sm>0&&wipe<1){X.save();X.beginPath();X.rect(0,0,lerp(1100,300,wipe),H);X.clip();ln(qP([380,1250],[500,1380],[620,1250]),K.dk,16,sm);X.restore()}
 if(wipe>0){X.save();X.globalAlpha=.25*(1-lin(T,q('smile')+.65,q('mærk')+.4));X.fillStyle=K.dk;X.fillRect(lerp(1100,300,wipe),1240,1100-lerp(1100,300,wipe),90);X.restore()}
 if(ang)ln([[420,1300],[580,1300]],K.dk,14,D(q('mærk')+.1,.2),{notip:1});
 const bu=D(q('mærk'),.35);if(bu>0){const P=[[700,760],[1010,760],[1010,960],[820,960],[760,1020],[770,960],[700,960],[700,760]];fl(P,K.w,bu,{a:.4});ln(P,K.w,12,bu)}
 const ex=D(q('ord'),.25);if(ex>0){ctxt('!!',855,920,130,K.r,ex)}},
 o(i){const q=s=>wt(i,s);const u=lin(T,q('smile')+.22,q('smile')+.75);if(u<=0||u>=1)return;sponge(lerp(1180,150,u),1290+Math.sin(u*TAU*2)*30,.12)}},
// 15 De vil se os hæng' fra halsen, ligesom perler på snor – snor mellem to knappenåle, rigtige perler falder på
{tin:'erase',kc:K.w,f(i){const q=s=>wt(i,s),S=SCN[i];ln(strP(T),K.w,8,D(q('hæng')-.3,.45),{j:.6})},
 o(i){const q=s=>wt(i,s),S=SCN[i];if(T>=S)pushpin(200,780,K.r);if(T>=S+.1)pushpin(880,780,K.r);const P=strP(T),N=13;
  for(let k=0;k<N;k++){const t0=q('ligesom')+k*.06,u=lin(T,t0-.25,t0);if(u<=0)continue;const pt=P[Math.round((k+1)/(N+1)*(P.length-1))],b=T>t0?Math.abs(Math.sin((T-t0)*16))*Math.exp(-(T-t0)*8)*.2:0;pearl(pt[0],pt[1],30,(1-eio(u))*1.5+b)}}},
// 16 Jeg siger det' okay – i regnen: én sidder, den anden holder paraply over og en hånd på skulderen; flueben
{tin:'wash',kc:K.g,f(i){const q=s=>wt(i,s),S=SCN[i];fig(420,1690,1.25,'sit',K.b,D(q('jeg'),.45),{face:1});fig(660,1690,1.25,'comfort',K.o,D(q('jeg')+.25,.45),{face:-1});
 const um=D(q('det'),.35);if(um>0){const C=[560,1120],hd=[728,1312],a=-Math.atan2(hd[0]-C[0],hd[1]-C[1]);const can=rotP(arcP(C[0],C[1],250,PI,TAU,30),C[0],C[1],a),hem=rotP([[C[0]+250,C[1]],[C[0]+166,C[1]+16],[C[0]+83,C[1]],[C[0],C[1]+16],[C[0]-83,C[1]],[C[0]-166,C[1]+16],[C[0]-250,C[1]]],C[0],C[1],a);
  fl([...can,...hem],K.p,um,{a:.6});ln([...can,...hem],K.p,12,um);ln([rotP([[C[0],C[1]-250]],C[0],C[1],a)[0],hd,[hd[0]+20,hd[1]+18]],K.w,9,um,{notip:1})}
 const ok=D(q('okay'),.4);if(ok>0){ln(circP(540,760,115),K.g,14,ok);ln([[478,765],[526,812],[616,700]],K.g,22,lin(ok,.35,1))}
 const hh=D(q('okay')+.45,.25);if(hh>0){fl(heartP(520,1420,64*hh),K.r,1,{a:.85})}}},
// 17 Læg dine våben – pistol og kniv lagt på jorden; hvidt flag på "våben", rødt kryds over
{tin:'pan',kc:K.w,f(i){const q=s=>wt(i,s),S=SCN[i];const lay=eio(lin(T,q('læg'),q('læg')+.45));
 pistolC(340,1460,1.15*lerp(1.3,1,lay),K.w,D(S,.45),lerp(-.5,-.15,lay));knifeC(720,1500,1.05*lerp(1.3,1,lay),K.w,D(S+.15,.45),lerp(.6,.2,lay));
 {const tp0=TIP;TIP=null;X.save();X.translate(470,760);X.scale(1.45,1.45);flagC(0,0,K.w,D(q('våben'),.45),T);X.restore();TIP=TIP?{x:470+TIP.x*1.45,y:760+TIP.y*1.45,c:TIP.c}:tp0}
 const x1=D(q('våben')+.5,.18),x2=D(q('våben')+.65,.18);ln([[160,1300],[960,1700]],K.r,22,x1);ln([[960,1300],[160,1700]],K.r,22,x2)}},
// 18 Prøv at forstå det – spørgsmålstegn bliver til en pære, der tænder
{tin:'erase',kc:K.y,zc:[540,1000],f(i){const q=s=>wt(i,s),S=SCN[i];const mo=lin(T,q('forstå'),q('forstå')+.2);
 if(mo<1){X.save();X.globalAlpha=1-mo;ln(qmarkP(540,960,130),K.b,24,D(S,.45));const dt=D(S+.45,.1);if(dt>0)fl(circP(540,1250,24),K.b,1,{a:.9});X.restore()}
 const bf=D(q('forstå'),.35),lit=T>=q('forstå')+.32;if(bf>0){if(lit)fl(bulbP(540,1000,150),K.y,1,{a:.75});ln(bulbP(540,1000,150),lit?K.y:K.w,15,bf);
  ln([[478,1168],[602,1168]],K.gr,12,bf,{notip:1});ln([[484,1200],[596,1200]],K.gr,12,bf,{notip:1});ln([[500,1232],[580,1232]],K.gr,12,bf,{notip:1});
  ln([[510,1100],[510,1020],[530,1000],[550,1020],[570,1000],[570,1100]],lit?K.o:K.gr,8,bf,{notip:1})}
 if(lit){const pu=1+.15*Math.exp(-((T-q('det'))>0?(T-q('det'))*7:9));for(let a=0;a<10;a++){const an=a/10*TAU-PI/2;if(Math.sin(an)>.55)continue;ln([[540+Math.cos(an)*190*pu,1000+Math.sin(an)*190*pu],[540+Math.cos(an)*255*pu,1000+Math.sin(an)*255*pu]],K.y,13,D(q('forstå')+.32,.2),{notip:1})}}}},
// 19 Vi kommer alle fra det samme sted – pile og små figurer fra alle sider mod samme kortnål
{tin:'zoom',kc:K.r,zi:[540,1000],f(i){const q=s=>wt(i,s),S=SCN[i];const pp=pinP(540,960,130);fl(pp,K.r,1,{a:.7});ln(pp,K.p,15,1,{notip:1});fl(circP(540,960,50),K.w,1,{a:.85});
 const ar=[[[70,760],[380,900]],[[70,1200],[400,1080]],[[1010,760],[700,900]],[[1010,1200],[680,1080]]];ar.forEach((a,k)=>arrow(qP(a[0],[(a[0][0]+a[1][0])/2,(a[0][1]+a[1][1])/2+(k%2?40:-60)],a[1]),[K.b,K.g,K.o,K.v][k],12,D(q('alle')+k*.08,.3),34));
 [[100,870,K.b],[110,1330,K.g],[980,870,K.o],[970,1330,K.v]].forEach(([x,y,c],k)=>fig(x,y,.36,'stand',c,D(q('kommer')+k*.06,.3),{w:26}));
 const rg=lin(T,q('sted'),q('sted')+.5);if(rg>0&&rg<1){ln(circP(540,960,150+rg*160),K.w,10,1,{a:1-rg,notip:1})}}},
];
// perlesnoren: parabel mellem knappenålene, svinger let
function strP(t){const sw=Math.sin(t*2.4)*26,P=[];for(let k=0;k<=30;k++){const u=k/30,x=lerp(200,880,u),y=780+520*(1-Math.pow(2*u-1,2));P.push([x+sw*Math.sin(PI*u),y])}return P}
// rystelser: landinger og slag
function SHAKES(){const q=(i,s,n)=>wt(i,s,n);return[[q(0,'overleve')+.85,6],[q(1,'bedre'),6],[q(2,'ny'),5],[q(3,'kæmper'),8],[q(3,'overleve'),9],[q(4,'op'),5],[q(5,'bedre'),7],[q(6,'ny'),5],[q(7,'ja'),10],
 [q(8,'gror'),6],[q(9,'befjender'),8],[q(10,'mord'),14],[q(10,'mord')+.35,6],[q(11,'jorden'),8],[q(12,'lys'),5],[q(12,'stor'),6],[q(13,'ikk'),8],[q(13,'hjertet'),6],[q(14,'ord'),9],[q(15,'snor'),5],
 [q(16,'okay'),6],[q(17,'våben'),8],[q(17,'våben')+.5,6],[q(18,'forstå')+.32,8],[q(19,'sted'),9]]}
