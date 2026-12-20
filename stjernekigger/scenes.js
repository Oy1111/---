// SCENER — én bogstavelig scene pr. linje, tegnet som stjernebilleder i et gammelt atlas. Lokale koordinater: (0,0) = skærm (540,1180).
const CX=540,CY=1180;
const fx=(t,a,d=.5)=>t<a?0:Math.exp(-(t-a)/d);
const rin=(t,a,b)=>eo(lin(t,a,b));
// ---------- VIRGO: hendes profil (13 stjerner) + gravering ----------
const FACE={p:[[60,-300,1],[160,-250,.9],[192,-176,1],[240,-95,1.2],[210,-50,.9],[198,8,1],[152,130,.9],[210,262,1.1],[-130,250,1],[-240,230,.9],[-50,30,.9],[-105,-170,1.1],[146,-160,1.35]],
 e:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,6],[6,7],[0,11],[11,10],[10,8],[11,9]]};
const FP={front:spl([[60,-300],[130,-282],[172,-238],[192,-178],[198,-148],[220,-118],[242,-96],[228,-80],[204,-76],[213,-60],[200,-47],[211,-34],[196,-20],[204,6],[184,34],[152,50],[148,100],[158,165],[182,218],[212,262]],5),
 back:spl([[60,-300],[-20,-298],[-82,-262],[-112,-200],[-118,-130],[-98,-60],[-56,30],[-44,110],[-66,190],[-130,250]],6),
 hair:[spl([[-20,-298],[-130,-278],[-205,-200],[-226,-90],[-200,20],[-240,130],[-240,230]],6),spl([[-82,-262],[-170,-180],[-170,-60],[-150,60],[-190,170],[-200,250]],6),spl([[30,-296],[-70,-250],[-130,-160],[-128,-40],[-100,40]],6),spl([[-130,-278],[-232,-170],[-262,-40],[-238,90],[-280,200]],6)],
 eye:[spl([[126,-160],[146,-171],[168,-161]],4),spl([[130,-157],[148,-151],[166,-158]],4),spl([[120,-190],[150,-199],[180,-188]],4)],
 ear:spl([[-14,-144],[8,-156],[22,-128],[10,-98],[-8,-102]],4),lip:spl([[200,-47],[188,-44]],2)};
function faceEng(a,p,o={}){if(a<=.003)return;const c=o.col||GOLD;eng(FP.front,a,p,{col:c});eng(FP.back,a*.9,p,{col:c});if(!o.short)FP.hair.forEach((h,k)=>eng(h,a*(.7-k*.1),p,{col:c,d:k%2?0:5,w:2.4}));
 else{eng(spl([[60,-300],[-30,-300],[-96,-250],[-112,-180]],5),a*.8,p,{col:c});hatch(circ(-10,-240,92,30),.5,10,a*.3*p,c)}
 FP.eye.forEach(h=>strokeP(h,2,c,a*.85,p));strokeP(FP.ear,2,c,a*.6,p);strokeP(FP.lip,2,c,a*.6,p);
 if(p>.6)hatch([[60,-300],[-20,-298],[-82,-262],[-112,-200],[-118,-130],[-98,-60],[-60,-80],[-40,-200]],.9,11,a*.22*(p-.6)/.4,c)}
const HIM={p:FACE.p.map((q,k)=>k===9?[-150,-60,.9]:q),e:FACE.e};
// ---------- 0: "Jeg har ventet hele natten på at se hende lyse himlen op" ----------
const WATCH={p:[...Array(12)].map((_,k)=>{const a=k*TAU/12;return[262*Math.sin(a),-20-262*Math.cos(a),k%3===0?1.35:.85]}).concat([[0,-352,1.1]]),e:[...Array(12)].map((_,k)=>[k,(k+1)%12]).concat([[0,12]])};
function hand(len,ang,w,a){X.save();X.translate(0,-20);X.rotate(ang);X.globalAlpha*=a;X.fillStyle=GOLD;X.strokeStyle=GOLDD;X.lineWidth=1.5;X.beginPath();X.moveTo(0,22);X.lineTo(-w,0);X.lineTo(-w*.4,-len*.75);X.lineTo(0,-len);X.lineTo(w*.4,-len*.75);X.lineTo(w,0);X.closePath();X.fill();X.stroke();X.restore()}
const Z0={tin:null,f(i,t){const tH=wt(0,'hende'),tL=wt(0,'lyse'),tV=wt(0,'ventet'),tN=wt(0,'natten');
 const mk=lin(T,tH-.12,tH+.42),wa=1-lin(T,tH-.18,tH+.15);
 if(wa>0){const p=eo(lin(T,.3,1.5));X.save();X.globalAlpha*=wa;eng(circ(0,-20,302),.95,p,{w:3.6});eng(circ(0,-20,232),.55,p,{d:0,w:1.5});
  X.strokeStyle=GOLD;X.lineCap='round';for(let k=0;k<60;k++){if(k/60>=p)break;const a=k*TAU/60,l=k%5?9:22;X.globalAlpha=wa*(k%5?.5:.9);X.lineWidth=k%5?1.5:3;X.beginPath();X.moveTo(Math.sin(a)*(232+4),-20-Math.cos(a)*(232+4));X.lineTo(Math.sin(a)*(232+4+l),-20-Math.cos(a)*(232+4+l));X.stroke()}
  X.globalAlpha=wa;strokeP([[-24,-322],[-24,-344],[24,-344],[24,-322]],3,GOLD,.9,p);eng(circ(0,-384,36),.9,p,{w:3});
  const sp=eio(lin(T,tV,tN+.5)),m=-PI*.35+TAU*3*sp,h=PI*.62+TAU*.25*sp;hand(150,h,13,p);hand(212,m,9,p);star(0,-20,3,p,3);X.restore()}
 const fl=T<tL?0:.25+.75*fx(T,tL,.8);
 if(fl>0){X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(0,-20,0,0,-20,560);g.addColorStop(0,`rgba(140,175,255,${.32*fl})`);g.addColorStop(1,'rgba(40,60,140,0)');X.fillStyle=g;X.fillRect(-560,-600,1120,1160);
  X.strokeStyle=GOLD;X.lineWidth=2;for(let k=0;k<18;k++){const a=k*TAU/18+T*.08,r0=360,r1=r0+(k%2?110:190)*rin(T,tL-.05,tL+.3);X.globalAlpha=fl*.55;X.beginPath();X.moveTo(Math.cos(a)*r0,-20+Math.sin(a)*r0);X.lineTo(Math.cos(a)*r1,-20+Math.sin(a)*r1);X.stroke()}X.restore()}
 if(T>=tH-.12){faceEng(lin(T,tH+.15,tH+.6)*.9,eo(lin(T,tH+.1,tH+1.3)));con(FACE,{from:WATCH.p,mk,flare:fl})}else con(WATCH,{t0:.3,dt:.07});
 label('HOROLOGIUM',0,430,lin(T,1.1,1.6)*(1-lin(T,tH-.2,tH)));label('VIRGO',0,430,lin(T,tH+.5,tH+.9))}};
// ---------- 1: "Hva' jeg ikke ville gi' for at luk' hendes verden op" ----------
const GC=[70,-20],GR=250;
const GLOBE={p:[...Array(8)].map((_,k)=>{const a=k*TAU/8;return[GC[0]+GR*Math.sin(a),GC[1]-GR*Math.cos(a),k%2?.85:1.15]}).concat([[GC[0]-90,GC[1],.8],[GC[0]+90,GC[1],.8]]),e:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,6],[6,7],[7,0],[6,8],[8,9],[9,2]]};
function globeEng(a,p){if(a<=0)return;eng(circ(GC[0],GC[1],GR),a,p,{w:3.4});
 for(const f of[.3,.62,.88]){eng(circ(GC[0],GC[1],GR*f,60,-PI/2,PI*1.5,GR),a*.5,p,{d:0,w:1.6})}strokeP([[GC[0],GC[1]-GR],[GC[0],GC[1]+GR]],1.6,GOLD,a*.5,p);
 for(const l of[-.9,-.45,0,.45,.9]){const y=GC[1]+GR*Math.sin(l),rx=GR*Math.cos(l);eng(circ(GC[0],y,rx,50,0,PI,rx*.2),a*.5,p,{d:0,w:1.6})}
 hatch(circ(GC[0]-GR*.12,GC[1],GR*.98,50,PI*.5,PI*1.5,GR*.98).concat(circ(GC[0]-GR*.02,GC[1],GR*.62,40,PI*1.5,PI*.5,GR*.98)),.85,9,a*.35*p);
 // kontinenter (graveret)
 eng(spl([[20,-170],[70,-200],[130,-150],[110,-90],[150,-60],[100,-40],[40,-80],[10,-130],[20,-170]],4),a*.7,p,{d:0,w:2});eng(spl([[-80,20],[-20,60],[10,150],[-40,170],[-90,110],[-80,20]],4),a*.6,p,{d:0,w:2});eng(spl([[170,60],[230,90],[220,160],[170,140],[170,60]],4),a*.6,p,{d:0,w:2})}
function rotA(q,c,a){const dx=q[0]-c[0],dy=q[1]-c[1],cs=Math.cos(a),sn=Math.sin(a);const o=[c[0]+dx*cs-dy*sn,c[1]+dx*sn+dy*cs];if(q.length>2)o.push(q[2]);return o}
function key(x,y,ang,turn,a){X.save();X.translate(x,y);X.rotate(ang);X.globalAlpha*=a;X.shadowColor='rgba(0,0,10,.6)';X.shadowBlur=14*SC;X.shadowOffsetY=6*SC;
 const g=X.createLinearGradient(0,-40,0,40);g.addColorStop(0,'#fff1c4');g.addColorStop(.35,'#e2b457');g.addColorStop(.6,'#8f6524');g.addColorStop(1,'#f0d088');X.fillStyle=g;X.strokeStyle='#5c3e12';X.lineWidth=2;
 X.beginPath();X.rect(-48,-7,160,14);X.rect(78,6,12,22);X.rect(96,6,12,30);X.fill();X.stroke();
 X.save();X.translate(-86,0);X.scale(1,Math.max(.12,Math.cos(turn*PI/2)));X.beginPath();X.arc(0,0,40,0,TAU);X.arc(0,0,17,0,TAU,true);X.fill('evenodd');X.stroke();X.restore();X.shadowColor='transparent';
 X.strokeStyle='rgba(255,250,220,.8)';X.lineWidth=2;X.beginPath();X.moveTo(-44,-4);X.lineTo(104,-4);X.stroke();X.restore();
 X.save();X.globalCompositeOperation='lighter';glint(x+Math.cos(ang)*-86,y+Math.sin(ang)*-86-34,70*(.6+.4*Math.sin(T*9)),a*.8,1);X.restore()}
const ARM0=[[-560,560,1],[-420,410,.9],[-285,318,1],[-222,258,.8],[-150,276,.8],[-140,302,.8],[-160,328,.8]],ARM1=[[-560,560,1],[-370,350,.9],[-215,250,1],[-152,190,.8],[-80,208,.8],[-70,234,.8],[-90,260,.8]];
const Z1={tin:'sweep',zc:[CX+GC[0],CY+GC[1]],f(i,t){const t0=SCN[1],tg=wt(1,'gi'),tl=wt(1,'luk'),tv=wt(1,'verden'),to=wt(1,'op');
 const open=eio(lin(T,tv-.05,tv+.45)),lid=-1.05*open,beam=open*.6+eo(lin(T,to-.08,to+.25));
 if(open>0){X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(GC[0],GC[1],0,GC[0],GC[1],320);g.addColorStop(0,`rgba(255,246,210,${.9*open})`);g.addColorStop(.4,`rgba(255,205,120,${.45*open})`);g.addColorStop(1,'rgba(255,180,80,0)');X.fillStyle=g;X.fillRect(GC[0]-320,GC[1]-320,640,640);
  for(let k=0;k<15;k++){const a=-PI/2+(k-7)*.12+.03*Math.sin(T*3+k),L=260+600*beam*(.6+.4*hs(k));const q=X.createLinearGradient(GC[0],GC[1],GC[0]+Math.cos(a)*L,GC[1]+Math.sin(a)*L);q.addColorStop(0,`rgba(255,236,170,${.55*beam})`);q.addColorStop(1,'rgba(255,220,140,0)');X.strokeStyle=q;X.lineWidth=k%2?6:14;X.beginPath();X.moveTo(GC[0],GC[1]);X.lineTo(GC[0]+Math.cos(a)*L,GC[1]+Math.sin(a)*L);X.stroke()}
  for(let k=0;k<22;k++){const ta=tv+k*.05,ag=T-ta;if(ag<0)continue;const x=GC[0]+(hs(k)-.5)*260,y=GC[1]-ag*(260+200*hs(k+3));star(x,y,3+2*hs(k+9),1-lin(ag,.6,1.4),3)}X.restore()}
 const a=lin(T,t0+.1,t0+.5),p=eo(lin(T,t0,t0+1.2));
 X.save();X.beginPath();X.rect(-600,GC[1],1200,800);X.clip();globeEng(a,p);X.restore();
 X.save();X.translate(GC[0]-GR,GC[1]);X.rotate(lid);X.translate(-(GC[0]-GR),-GC[1]);X.beginPath();X.rect(-600,-800,1200,800+GC[1]);X.clip();globeEng(a,p);X.restore();
 const GP=GLOBE.p.map(q=>q[1]<GC[1]-5?rotA(q,[GC[0]-GR,GC[1]],lid):q);con({p:GP,e:GLOBE.e},{t0:t0+.05,dt:.05});
 // nøglehul
 X.save();X.globalAlpha*=a*(1-open);X.fillStyle=INK;X.strokeStyle=GOLD;X.lineWidth=2.5;X.beginPath();X.arc(GC[0],GC[1]+44,19,0,TAU);X.moveTo(GC[0]-10,GC[1]+54);X.lineTo(GC[0]-17,GC[1]+104);X.lineTo(GC[0]+17,GC[1]+104);X.lineTo(GC[0]+10,GC[1]+54);X.fill();X.stroke();X.restore();
 // arm (stjernebillede) der rækker nøglen frem
 const ex=eio(lin(T,tg-.08,tg+.3)),AP=ARM0.map((q,k)=>[lerp(q[0],ARM1[k][0],ex),lerp(q[1],ARM1[k][1],ex),q[2]]);
 con({p:AP,e:[[0,1],[1,2],[2,3],[2,4],[2,5],[2,6]]},{t0:t0+.25,dt:.05,a:1-lin(T,tv,tv+.4)});
 const palm=[lerp(-168,-98,ex),lerp(292,232,ex)],u=eio(lin(T,tg+.08,tl-.04)),ky=[GC[0]-112,GC[1]+44],kx=lerp(palm[0],ky[0],u),kyy=lerp(palm[1],ky[1],u)-120*Math.sin(PI*u),tn=eio(lin(T,tl,tl+.22));
 const ka=lin(T,t0+.35,t0+.7)*(1-lin(T,tv+.1,tv+.35));
 if(ka>0){X.save();if(u>.97){X.beginPath();X.rect(-600,-800,GC[0]-6+600,1600);X.clip()}key(kx,kyy,lerp(-.25,0,u),tn,ka);X.restore()}
 label('CLAVIS MUNDI',0,440,a*(1-lin(T,to,to+.2)))}};
// ---------- 2: "Kigger på min telefon, men hun siger: 'Læg din telefon ned'" ----------
const BUB={p:[[-120,-70,.9],[0,-84,.8],[120,-70,.9],[140,10,.8],[100,64,.8],[30,70,.8],[-10,120,1],[-120,62,.8],[-142,0,.8]],e:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,6],[6,7],[7,8],[8,0]]};
const Z2={tin:'zoom',zi:[CX,CY],f(i,t){const t0=SCN[2],th=wt(2,'hun'),tl=wt(2,'læg'),tn=wt(2,'ned');
 const ha=.5+.5*lin(T,th-.1,th+.2);X.save();X.translate(255,-300);X.scale(.42,.42);faceEng(ha*.85,eo(lin(T,t0+.1,t0+1.2)));con(FACE,{t0:t0+.15,dt:.04,a:ha});X.restore();
 label('VIRGO',255,-130,lin(T,t0+.4,t0+.8),32);
 const ba=lin(T,th-.05,th+.15)*(1-lin(T,tn+.6,tn+1.1));if(ba>0){X.save();X.translate(-20,-330);X.globalAlpha*=ba;eng(spl(BUB.p.concat([BUB.p[0]]),5),.8,eo(lin(T,th,th+.4)),{d:0,w:2.4});con(BUB,{t0:th-.05,dt:.025});
  if(T<tl){for(let k=0;k<3;k++)pop(-50+k*50,0,th+.15+k*.12,4,3)}else{const q=eo(lin(T,tl,tn));strokeP([[0,-46],[0,42]],6,GOLD,1,q);if(T>tn-.2){strokeP([[-30,14],[0,46],[30,14]],6,GOLD,1,eo(lin(T,tn-.2,tn+.05)))}}X.restore()}},
 fg(i,t){const t0=SCN[2],tt=wt(2,'telefon'),tn=wt(2,'ned'),up=eo(lin(t,t0+.1,t0+.7)),dr=eio(lin(T,tn-.05,tn+.55)),on=lin(T,tt-.2,tt+.02);if(dr>=1||up<=0)return;
  const y=1330+(1-up)*1100+dr*1200,r=-.09+dr*.35,x=540+dr*60;
  if(on>0){X.save();X.globalCompositeOperation='screen';const g=X.createRadialGradient(x,y,0,x,y,820);g.addColorStop(0,`rgba(150,190,255,${.42*on*(1-dr)})`);g.addColorStop(1,'rgba(40,60,120,0)');X.fillStyle=g;X.fillRect(0,0,W,H);X.restore()}
  X.save();X.translate(x,y);X.rotate(r);
  // hånd (bag telefonen)
  X.fillStyle='#04060c';X.beginPath();X.ellipse(30,360,220,150,-.15,0,TAU);X.fill();X.beginPath();X.moveTo(-120,380);X.lineTo(200,420);X.lineTo(300,1100);X.lineTo(-180,1100);X.fill();
  // telefon
  const pw=400,ph=800,rr=56;X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=40*SC;X.fillStyle='#0b0d13';X.beginPath();X.roundRect(-pw/2,-ph/2,pw,ph,rr);X.fill();X.shadowColor='transparent';
  X.strokeStyle='rgba(170,185,210,.55)';X.lineWidth=4;X.stroke();
  X.save();X.beginPath();X.roundRect(-pw/2+16,-ph/2+16,pw-32,ph-32,rr-14);X.clip();
  X.fillStyle='#05070b';X.fillRect(-pw/2,-ph/2,pw,ph);
  if(on>0){X.globalAlpha=on;const g=X.createLinearGradient(0,-ph/2,0,ph/2);g.addColorStop(0,'#2b4a8c');g.addColorStop(.6,'#152b5c');g.addColorStop(1,'#0c1838');X.fillStyle=g;X.fillRect(-pw/2,-ph/2,pw,ph);
   X.fillStyle='#ffffff';X.textAlign='center';X.font='300 124px sans-serif';X.fillText('02:14',0,-200);X.font='500 28px sans-serif';X.fillStyle='rgba(255,255,255,.8)';X.fillText('lørdag 20. december',0,-150);
   const nt=['3 nye beskeder','Snap fra Mads','Påmindelse: sov'];nt.forEach((s,k)=>{const ta=tt+.25+k*.28,q=eo(cl((T-ta)/.25));if(q<=0)return;X.save();X.globalAlpha=on*q;X.translate(0,-40+k*118+(1-q)*40);X.fillStyle='rgba(255,255,255,.16)';X.beginPath();X.roundRect(-160,-44,320,96,24);X.fill();
    X.fillStyle='rgba(255,255,255,.9)';X.beginPath();X.roundRect(-140,-24,44,44,10);X.fill();X.textAlign='left';X.font='600 24px sans-serif';X.fillText(s,-82,-4);X.fillStyle='rgba(255,255,255,.55)';X.fillRect(-82,12,150+40*k,8);X.restore()});
   X.globalAlpha=on*.18;X.fillStyle='#fff';X.beginPath();X.moveTo(-pw/2,-ph/2);X.lineTo(pw/2,-ph/2);X.lineTo(-pw/2,ph*.1);X.fill()}
  X.restore();X.fillStyle='#000';X.beginPath();X.roundRect(-46,-ph/2+26,92,26,13);X.fill();
  // fingre foran (tommel venstre, fingre højre)
  X.fillStyle='#04060c';X.strokeStyle=`rgba(140,180,255,${.55*on})`;X.lineWidth=3;
  X.save();X.translate(-200,150);X.rotate(-.35);X.beginPath();X.roundRect(-40,-150,74,240,37);X.fill();X.stroke();X.restore();
  for(let k=0;k<3;k++){X.save();X.translate(206,60+k*96);X.rotate(.12);X.beginPath();X.roundRect(-26,-34,96,68,32);X.fill();X.stroke();X.restore()}
  X.restore()}};
// ---------- 3: "Og så læg dig ned på ryggen og kig på stjerner med mig" ----------
function bodyJ(y,her,touch){const J={head:[-300,y],shL:[-222,y-50],shR:[-222,y+50],hip:[20,y],knL:[195,y-30],knR:[195,y+28],ftL:[365,y-36],ftR:[365,y+24]};
 if(!her){J.elA=[-262,y-150];J.hdA=[-318,y-92];J.elB=[-112,y+96];J.hdB=[lerp(-12,-8,touch),lerp(y+76,14,touch)]}
 else{J.elA=[-112,y-96];J.hdA=[lerp(-8,-12,touch),lerp(y-82,30,touch)];J.elB=[-100,y+92];J.hdB=[10,y+86]}
 return['head','shL','shR','hip','knL','knR','ftL','ftR','elA','hdA','elB','hdB'].map((k,j)=>J[k].concat([j===0?1.3:j===9||j===11?1:.85]))}
const BE=[[0,1],[0,2],[1,3],[2,3],[3,4],[3,5],[4,6],[5,7],[1,8],[8,9],[2,10],[10,11]];
const limbP=(A,B,w)=>{const dx=B[0]-A[0],dy=B[1]-A[1],l=Math.hypot(dx,dy),nx=-dy/l*w,ny=dx/l*w,a=Math.atan2(dy,dx);return[[A[0]+nx,A[1]+ny],[B[0]+nx,B[1]+ny]].concat(circ(B[0],B[1],w,10,a+PI/2,a-PI/2)).concat([[A[0]-nx,A[1]-ny]]).concat(circ(A[0],A[1],w,10,a-PI/2,a-PI*1.5))};
function bodyEng(P,y,her,a,p){const[hd,sL,sR,hp,kL,kR,fL,fR,eA,hA,eB,hB]=P;eng(circ(hd[0],hd[1],46),a,p);
 const out=spl([[-250,y-20],[-226,y-58],[-150,y-56],[-60,y-46],[20,y-46],[110,y-42],[195,y-46],[300,y-44],[372,y-48],[392,y-32],[388,y-6],[392,y+18],[372,y+36],[300,y+34],[195,y+40],[110,y+40],[20,y+46],[-60,y+48],[-150,y+58],[-226,y+60],[-250,y+22],[-250,y-20]],4);
 eng(out,a*.9,p,{d:0,w:2.6});strokeP(spl([[70,y],[200,y-4],[300,y-4],[388,y-6]],5),1.8,GOLD,a*.7,p);strokeP(spl([[-200,y-30],[-120,y-20],[-60,y-34]],4),1.4,GOLD,a*.5,p);strokeP(spl([[-200,y+30],[-120,y+22],[-60,y+36]],4),1.4,GOLD,a*.5,p);
 hatch(out,.6,11,a*.26*p);
 for(const[A,B,w]of[[sL,eA,12],[eA,hA,10],[sR,eB,12],[eB,hB,10]])eng(limbP(A,B,w),a*.7,p,{d:0,w:1.8});
 if(her)for(let k=0;k<6;k++)eng(spl([[hd[0]-30,hd[1]-34+k*14],[hd[0]-80,hd[1]-60+k*28],[hd[0]-124-k*6,hd[1]-44+k*34],[hd[0]-176,hd[1]-74+k*40]],4),a*.6,p,{d:0,w:1.8})}
const SC3=[30,15],S3END=bodyJ(-80,0,1).concat(bodyJ(110,1,1));
const EXTRA=[...Array(30)].map((_,k)=>[(hs(k*3.3+1)-.5)*960,-560+hs(k*7.7+2)*420,.6+hs(k*5.1)*.7]);
const Z3={tin:'sweep',f(i,t){const t0=SCN[3],tl=wt(3,'læg'),tr=wt(3,'ryggen'),tk=wt(3,'kig'),ts=wt(3,'stjerner'),tm=wt(3,'mig');
 const e=eio(lin(T,tl-.05,tr-.05)),bo=.06*Math.sin(PI*lin(T,tr-.05,tr+.25)),ang=(PI/2)*(1-e)-bo,touch=eio(lin(T,tm-.35,tm-.02));
 const gz=lin(T,tk-.1,tk+.25);if(gz>0){X.save();X.setLineDash([3,14]);X.lineDashOffset=-T*60;X.lineCap='round';for(const[hy,tx]of[[-80,-170],[110,-60]]){strokeP([[-300,hy],[tx,-600]],2.4,ICE,.5*gz,1)}X.restore()}
 X.save();X.translate(SC3[0],SC3[1]);X.rotate(ang);X.translate(-SC3[0],-SC3[1]);
 const A=bodyJ(-80,0,touch),B=bodyJ(110,1,touch),pa=lin(T,t0+.05,t0+.4),pp=eo(lin(T,t0,t0+1.3));
 bodyEng(A,-80,0,pa*.85,pp);bodyEng(B,110,1,pa*.85,pp);con({p:A,e:BE},{t0:t0+.1,dt:.03});con({p:B,e:BE},{t0:t0+.2,dt:.03});
 const hm=fx(T,tm,.9);if(T>=tm-.05){X.save();X.globalCompositeOperation='lighter';star(-10,22,8+10*hm,1,2,true);X.restore();strokeP(heartPts(-10,-50,90),3,RED,.9*lin(T,tm,tm+.2),eo(lin(T,tm,tm+.35)))}
 X.restore();
 EXTRA.forEach((q,k)=>{pop(q[0],q[1],ts-.05+k*.022,q[2]*4.5,k%5?0:1,1,q[2]>1.1)});
 label('GEMINI',0,450,lin(T,tr,tr+.4))}};
// ---------- 4: "Jeg ku' være dit et og alt, ja" ----------
const RAYS=[...Array(58)].map((_,k)=>{let x,y,n=0;do{x=(hs(k*9.1+3+n*17.3)-.5)*1040;y=-1150+hs(k*4.7+1+n*11.9)*1860;n++}while(Math.hypot(x,y+40)<230&&n<20);return[x,y]});
const ONE={p:S3END.map((_,k)=>[Math.cos(k)*7,-40+Math.sin(k)*7,.9]),e:BE.concat(BE.map(([a,b])=>[a+12,b+12]))};
const Z4={tin:'morph',f(i,t){const t0=trStart(4),te=wt(4,'et'),ta=wt(4,'alt'),tj=wt(4,'ja'),mk=lin(T,t0+.02,te-.05);
 const big=eo(lin(T,te-.15,te+.05))*(1+.7*fx(T,te,.35)+.4*fx(T,ta,.5)+.3*fx(T,tj,.4));
 if(mk<1)con(ONE,{from:S3END,mk,la:.55*(1-mk)});
 X.save();X.globalCompositeOperation='lighter';if(big>0){star(0,-40,16*big,1,1,true);star(0,-40,9*big,1,0,true)}X.restore();
 const ar=lin(T,te-.1,te+.4);if(ar>0)for(const s of[1,-1])eng(tf(circ(0,0,340,90,0,TAU,92),0,-40,1,.42*s),ar*.75,eo(lin(T,te-.1,te+.6)),{d:0,w:2});
 X.save();X.lineCap='round';RAYS.forEach(([x,y],j)=>{const tj_=ta-.08+j*.008,pr=eo(cl((T-tj_)/.22));if(pr<=0)return;X.strokeStyle=GOLD;X.globalAlpha=.42;X.lineWidth=1.6;X.beginPath();X.moveTo(0,-40);X.lineTo(x*pr,-40+(y+40)*pr);X.stroke();X.globalAlpha=1;if(pr>=1)pop(x,y,tj_+.22,3+2.5*hs(j),j%4?0:3,1,j%7===0)});X.restore();
 const q=lin(T,tj,tj+.7);if(q>0&&q<1)strokeP(circ(0,-40,60+640*eo(q)),3,GOLD,.7*(1-q));
 label('UNUS ET OMNIA',0,440,lin(T,ta,ta+.4))}};
// ---------- 5: "Jeg ku' flytte ind der, hvor dit hjerte, det banker" ----------
const HOUSE={p:[[-70,60,.9],[70,60,.9],[-70,-20,.8],[70,-20,.8],[0,-98,1.1],[40,-92,.7]],e:[[0,1],[0,2],[1,3],[2,3],[2,4],[3,4],[3,5]]};
const HEART14=sampleAlong(heartPts(0,10,560),15).slice(0,14).map((q,k)=>[q[0],q[1],k===0||k===7?1.3:.95]);
const HEARTE=[...Array(14)].map((_,k)=>[k,(k+1)%14]);
function houseEng(a,p,lit){eng([[-70,60],[-70,-20],[70,-20],[70,60],[-70,60]],a,p);eng([[-92,-14],[0,-104],[92,-14]],a,p);hatch([[-92,-14],[0,-104],[92,-14]],.35,8,a*.4*p);
 strokeP([[-16,60],[-16,12],[16,12],[16,60]],2,GOLD,a*.8,p);strokeP([[30,-82],[30,-50],[50,-50],[50,-82],[30,-82]],2,GOLD,a*.8,p);
 X.save();X.globalAlpha*=a;X.fillStyle=lit>0?`rgba(255,200,110,${.9*lit})`:'rgba(0,0,0,0)';X.fillRect(24,0,30,28);X.restore();strokeP([[24,0],[54,0],[54,28],[24,28],[24,0]],2,GOLD,a*.8,p);strokeP([[39,0],[39,28]],1.4,GOLD,a*.6,p);
 strokeP(spl([[40,-96],[30,-130],[52,-160],[40,-196]],5),2,ICE,a*.4,p)}
const Z5={tin:'sweep',f(i,t){const t0=SCN[5],tf_=wt(5,'flytte'),th=wt(5,'hjerte'),tb=wt(5,'banker');
 const u=eio(lin(T,tf_-.05,tf_+.85)),hx=lerp(-330,0,u),hy=70-38*Math.abs(Math.sin(3*PI*lin(T,tf_-.05,tf_+.85))),rot=.12*Math.sin(3*PI*lin(T,tf_-.05,tf_+.85));
 const d=T-tb,thump=d<0?0:Math.exp(-d*10)+.7*(d>.2?Math.exp(-(d-.2)*10):0),hb=1+.11*thump+(T>th?.05*beatPulse(T):0),hl=lin(T,th-.1,th+.25);
 if(hl>0){X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(0,30,0,0,30,420*hb);g.addColorStop(0,`rgba(255,80,70,${.28*hl+.25*thump})`);g.addColorStop(1,'rgba(255,60,60,0)');X.fillStyle=g;X.fillRect(-460,-420,920,900);X.restore()}
 X.save();X.translate(0,20);X.scale(hb,hb);X.translate(0,-20);
 if(hl>0){const H=heartPts(0,10,560);eng(H,hl*.95,eo(lin(T,th-.1,th+.6)),{col:RED,w:3.4});hatch(H.slice(0,33),.7,11,hl*.25,RED);con({p:HEART14,e:HEARTE},{t0:th-.12,dt:.028,col:2,lc:'#ffb3aa'})}
 X.restore();
 X.save();X.translate(hx,hy);X.rotate(rot);X.scale(.9,.9);houseEng(lin(T,t0+.1,t0+.5),eo(lin(T,t0,t0+1)),hl);con(HOUSE,{t0:t0+.05,dt:.05,col:1});X.restore();
 if(u>0&&u<1)for(let k=0;k<6;k++){const q=u-k*.05;if(q<0)continue;star(lerp(-330,0,eio(q))-60,90,2.5,(1-k/6)*.7,3)}
 label('COR',0,440,lin(T,th,th+.4))}};
// ---------- 6: "Sig mig, er det virkelig sandt, ja" ----------
const QP=sampleAlong(spl([[-150,-170],[-130,-250],[-50,-300],[50,-300],[130,-250],[150,-170],[110,-95],[40,-40],[10,20],[5,100]],8),13).map(q=>[q[0],q[1]-20,.9]).concat([[5,220,1.3]]);
const QE=[...Array(12)].map((_,k)=>[k,k+1]);
function libra(b){const Pv=[0,-250],L=260,E1=[Pv[0]-L*Math.cos(b),Pv[1]+L*Math.sin(b)],E2=[Pv[0]+L*Math.cos(b),Pv[1]-L*Math.sin(b)],pc=E=>[E[0],E[1]+210];
 const c1=pc(E1),c2=pc(E2);return[[Pv[0],Pv[1],1.2],[E1[0],E1[1],1],[E2[0],E2[1],1],[c1[0]-95,c1[1]-10,.85],[c1[0],c1[1]+45,.9],[c1[0]+95,c1[1]-10,.85],[c2[0]-95,c2[1]-10,.85],[c2[0],c2[1]+45,.9],[c2[0]+95,c2[1]-10,.85],[0,0,.8],[0,240,.9],[-130,265,.9],[130,265,.9],[0,-320,1.35]]}
const LE=[[13,0],[0,1],[0,2],[1,3],[1,5],[3,4],[4,5],[2,6],[2,8],[6,7],[7,8],[0,9],[9,10],[10,11],[10,12]];
function libraEng(P,a,p){const[Pv,E1,E2,l1,b1,r1,l2,b2,r2]=P;eng([[-8,-250],[-8,240]],a,p,{d:16});eng([[-130,265],[-70,232],[70,232],[130,265],[-130,265]],a,p,{d:0});hatch([[-130,265],[-70,232],[70,232],[130,265]],.8,8,a*.4*p);
 eng([E1,E2],a,p,{d:7});eng(circ(0,-320,22),a,p,{d:0});
 for(const[E,l,b,r]of[[E1,l1,b1,r1],[E2,l2,b2,r2]]){X.save();X.setLineDash([4,7]);strokeP([E,l],1.6,GOLD,a*.8,p);strokeP([E,r],1.6,GOLD,a*.8,p);X.restore();const bowl=spl([l,[b[0]-60,b[1]-12],b,[b[0]+60,b[1]-12],r],5);eng(bowl,a,p,{d:-6});strokeP([l,r],2,GOLD,a*.8,p);hatch(bowl,.4,8,a*.35*p)}}
const Z6={tin:'morph',zc:[CX,CY-320],f(i,t){const t0=trStart(6),tv=wt(6,'virkelig'),ts=wt(6,'sandt'),tj=wt(6,'ja');
 const d=T-ts,b=d<0?0:.38*Math.exp(-d*2.2)*Math.cos(d*9)*(1-lin(T,tj-.1,tj+.2)),mk2=lin(T,ts-.05,ts+.4);
 const wob=T>tv?.12*Math.sin(TAU*2.2*(T-tv))*Math.exp(-(T-tv)*2.5):0;
 if(mk2<1){X.save();X.rotate(wob);const qa=1-lin(T,ts-.1,ts+.1),G=spl([[-150,-170],[-130,-250],[-50,-300],[50,-300],[130,-250],[150,-170],[110,-95],[40,-40],[10,20],[5,100]].map(q=>[q[0],q[1]-20]),8);
  strokeP(G,44,GOLD,.9*qa*lin(T,t0+.2,t0+.5),eo(lin(T,t0+.1,t0+.9)));strokeP(G,34,INK,qa,1);strokeP(circ(5,220,26),3,GOLD,.9*qa*lin(T,t0+.3,t0+.6));
  if(mk2<=0)con({p:QP,e:QE},{from:HEART14,mk:lin(T,t0+.02,t0+.45)});X.restore()}
 const LP=libra(b);if(mk2>0){libraEng(LP,lin(T,ts+.1,ts+.5)*.9,eo(lin(T,ts,ts+.9)));con({p:LP,e:LE},{from:QP,mk:mk2})}
 label('LIBRA',0,440,lin(T,ts+.2,ts+.6))}};
// ---------- 7: "Stjernerne på himlen bar' er gas, der brænder" ----------
const SPARK=[...Array(38)].map((_,k)=>[(hs(k*2.9+4)-.5)*1000,-1020+hs(k*6.1+7)*1500]);
function sun(R,fl,a){if(R<4)return;X.save();X.globalAlpha*=a;X.globalCompositeOperation='lighter';const g=X.createRadialGradient(0,-20,R*.6,0,-20,R*2.6);g.addColorStop(0,'rgba(255,150,60,.55)');g.addColorStop(1,'rgba(255,80,30,0)');X.fillStyle=g;X.fillRect(-R*2.6,-20-R*2.6,R*5.2,R*5.2);X.restore();
 X.save();X.globalAlpha*=a;X.translate(0,-20);const S=Math.floor(T*15);
 [['255,70,40',1,.5],['255,140,50',.68,.7],['255,215,120',.4,.85]].forEach(([c,Lm,al],li)=>{X.fillStyle=`rgba(${c},${al})`;for(let k=0;k<34;k++){const a0=k*TAU/34+.04*Math.sin(T*.7+k)+li*.05,len=R*Lm*fl*(.3+.7*hs(k*3.1+S*.37+li*11)),cur=.18*(hs(k+S*.5)-.5);
  X.beginPath();X.moveTo(Math.cos(a0-.1)*R*.93,Math.sin(a0-.1)*R*.93);X.quadraticCurveTo(Math.cos(a0-.03)*(R+len*.6),Math.sin(a0-.03)*(R+len*.6),Math.cos(a0+cur)*(R+len),Math.sin(a0+cur)*(R+len));X.quadraticCurveTo(Math.cos(a0+.05)*(R+len*.5),Math.sin(a0+.05)*(R+len*.5),Math.cos(a0+.1)*R*.93,Math.sin(a0+.1)*R*.93);X.fill()}});
 const b=X.createRadialGradient(-R*.25,-R*.25,0,0,0,R);b.addColorStop(0,'#fffbe6');b.addColorStop(.45,'#ffd56c');b.addColorStop(.85,'#ff8a35');b.addColorStop(1,'#e2502a');X.fillStyle=b;X.beginPath();X.arc(0,0,R,0,TAU);X.fill();
 X.strokeStyle='rgba(140,60,18,.35)';X.lineWidth=1.6;for(let k=1;k<6;k++){X.beginPath();for(let j=0;j<=60;j++){const a=j/60*TAU,rr=R*k/6*(1+.03*Math.sin(a*7+k+S*.3));j?X.lineTo(Math.cos(a)*rr,Math.sin(a)*rr):X.moveTo(Math.cos(a)*rr,Math.sin(a)*rr)}X.stroke()}
 X.save();X.beginPath();X.arc(0,0,R,0,TAU);X.clip();X.globalAlpha*=.5;hatch(circ(R*.5,R*.5,R*.9,30),.7,7,.8,'#7a2a10');X.restore();
 for(let k=0;k<24;k++){const a=k*TAU/24+.02*Math.sin(T),r0=R*1.12+20,r1=r0+R*(k%2?.4:.62)*fl;if(k%2){const P=[];for(let j=0;j<=12;j++){const q=j/12,rr=lerp(r0,r1,q),w=.05*Math.sin(q*TAU*1.5+T*4);P.push([Math.cos(a+w)*rr,Math.sin(a+w)*rr])}strokeP(P,2.4,GOLD,.75,1)}else strokeP([[Math.cos(a)*r0,Math.sin(a)*r0],[Math.cos(a)*r1,Math.sin(a)*r1]],3,GOLD,.85,1)}
 X.restore()}
const Z7={tin:'zoom',zi:[CX,CY-20],f(i,t){const t0=SCN[7],ts=wt(7,'stjernerne'),tg=wt(7,'gas'),tb=wt(7,'brænder');
 SPARK.forEach(([x,y],k)=>{const ta=ts-.05+k*.016,ag=T-ta;if(ag<0)return;X.save();X.globalCompositeOperation='lighter';glint(x,y,90*Math.exp(-ag*3),1,k%3?0:1);X.restore();star(x,y,3+2*hs(k),.9,k%3?0:1)});
 const R=lerp(0,235,eo(lin(T,tg-.12,tg+.45)))+34*eo(lin(T,tb-.05,tb+.25)),fl=.7+.9*fx(T,tb,.7);
 X.save();X.globalCompositeOperation='lighter';star(0,-20,7+4*beatPulse(T),1-lin(T,tg,tg+.3),1,true);X.restore();sun(R,fl,1);
 if(T>tb)for(let k=0;k<40;k++){const ag=T-tb-k*.012;if(ag<0)continue;const a=hs(k*1.7)*TAU,d=R+ag*(180+260*hs(k+5)),al=1-lin(ag,.4,1.3);star(Math.cos(a)*d,-20+Math.sin(a)*d-ag*60,2.5+2*hs(k),al,k%2?1:2)}
 label('SOL',0,440,lin(T,tg+.1,tg+.5))}};
// ---------- 8: "Troed', du var min i nat" ----------
let MOONC=null;
function mkMoon(){const s=Math.round(760*SC),c=FIN.mk(s,s),x=c.getContext('2d'),h=s/2,R=300*SC;const g=x.createRadialGradient(h-R*.3,h-R*.2,R*.1,h,h,R);g.addColorStop(0,'#fff8e4');g.addColorStop(.6,'#eadbb4');g.addColorStop(1,'#bfa67a');x.fillStyle=g;x.beginPath();x.arc(h,h,R,0,TAU);x.fill();
 const r=FIN.R(31);for(let k=0;k<22;k++){const a=r()*TAU,d=Math.sqrt(r())*R*.9,cr=(8+r()*30)*SC;x.fillStyle='rgba(150,120,80,.25)';x.beginPath();x.ellipse(h+Math.cos(a)*d,h+Math.sin(a)*d,cr,cr*.85,0,0,TAU);x.fill();x.strokeStyle='rgba(120,90,50,.35)';x.lineWidth=1.5*SC;x.stroke()}
 x.save();x.beginPath();x.arc(h,h,R,0,TAU);x.clip();x.strokeStyle='rgba(120,90,50,.3)';x.lineWidth=1.3*SC;for(let v=-R*2;v<R*2;v+=9*SC){x.beginPath();x.moveTo(h-R*1.2+v,h-R);x.lineTo(h-R*1.2+v+R*.7,h+R);x.stroke()}x.restore();
 x.globalCompositeOperation='destination-out';x.filter=`blur(${2*SC}px)`;x.fillStyle='#000';x.globalAlpha=1;x.beginPath();x.arc(h+120*SC,h-34*SC,262*SC,0,TAU);x.fill();x.filter='none';
 x.globalCompositeOperation='source-atop';x.strokeStyle=GOLD;x.lineWidth=8*SC;x.beginPath();x.arc(h,h,R-3*SC,0,TAU);x.stroke();x.lineWidth=2*SC;x.beginPath();x.arc(h,h,R-16*SC,0,TAU);x.stroke();x.lineWidth=8*SC;x.beginPath();x.arc(h+120*SC,h-34*SC,264*SC,0,TAU);x.stroke();return c}
function ringHalf(cx,cy,rx,ry,front,a){X.save();X.globalAlpha*=a;const g=X.createLinearGradient(cx-rx,cy,cx+rx,cy);g.addColorStop(0,'#8d6322');g.addColorStop(.3,'#ffe7a6');g.addColorStop(.55,'#d6a24a');g.addColorStop(.8,'#fff0c0');g.addColorStop(1,'#8d6322');
 X.strokeStyle=front?g:'#7a5520';X.lineWidth=18;X.lineCap='round';X.beginPath();X.ellipse(cx,cy,rx,ry,0,front?0:PI,front?PI:TAU);X.stroke();X.strokeStyle='rgba(255,250,225,.7)';X.lineWidth=3;X.beginPath();X.ellipse(cx,cy-5,rx,ry,0,front?.15:PI+.15,front?PI-.15:TAU-.15);X.stroke();X.restore()}
const Z8={tin:'shoot',f(i,t){const t0=SCN[8],td=wt(8,'du'),tm=wt(8,'min'),tn=wt(8,'nat');
 const ga=.6+.5*fx(T,tn,.6);X.save();X.globalCompositeOperation='lighter';const g=X.createRadialGradient(-80,0,200,-80,0,560);g.addColorStop(0,`rgba(255,240,200,${.28*ga})`);g.addColorStop(1,'rgba(255,230,180,0)');X.fillStyle=g;X.fillRect(-660,-580,1160,1160);X.restore();
 X.drawImage(MOONC,-80-380,-380,760,760);
 const ry=lerp(-820,0,eo(lin(T,tm-.06,tm+.42)))+(T>tm+.42?14*Math.sin((T-tm-.42)*14)*Math.exp(-(T-tm-.42)*5):0),ra=lin(T,tm-.1,tm);
 if(ra>0)ringHalf(110,ry,168,44,false,ra);
 X.save();X.translate(110,-10);X.scale(.4,.4);faceEng(lin(T,td,td+.3)*.85,eo(lin(T,td-.05,td+.8)));con(FACE,{t0:td-.08,dt:.025,flare:.4*fx(T,tm,.5)});X.restore();
 if(ra>0){ringHalf(110,ry,168,44,true,ra);X.save();X.translate(110,ry+44);X.globalAlpha*=ra;X.fillStyle='#eaf4ff';X.strokeStyle='#7fa4d8';X.lineWidth=2;X.beginPath();X.moveTo(-18,-6);X.lineTo(0,-26);X.lineTo(18,-6);X.lineTo(0,18);X.closePath();X.fill();X.stroke();X.restore();
  X.save();X.globalCompositeOperation='lighter';glint(110,ry+36,120+60*fx(T,tm+.42,.5),ra,0);star(110,ry+36,6,ra,0,true);X.restore()}
 label('LUNA',0,440,lin(T,tn-.1,tn+.3))}};
// ---------- 9: "Men nu må jeg dele dig med alle andre" ----------
const FRAG=[[0,1,2,12],[3,4,5],[6,7],[8,9],[10,11]],FDIR=[[.5,-.62],[1,-.05],[.65,.85],[-.55,.95],[-1,-.35]],FIDX=[];FRAG.forEach((g,k)=>g.forEach(j=>FIDX[j]=k));
const PEOPLE=[[-450,360,0],[-305,410,1],[-160,350,0],[-10,420,1],[140,360,0],[290,400,1],[440,350,0]];
const Z9={tin:'sweep',f(i,t){const t0=SCN[9],td=wt(9,'dele'),ta=wt(9,'alle'),tn=wt(9,'andre'),e=eio(lin(T,td-.05,td+.55));
 const S=.92,OX=0,OY=-150,fc=FRAG.map(g=>{let x=0,y=0;g.forEach(j=>{x+=FACE.p[j][0];y+=FACE.p[j][1]});return[x/g.length,y/g.length]});
 const P=FACE.p.map((q,j)=>{const k=FIDX[j],c=fc[k],r=.18*e*(k%2?1:-1),d=FDIR[k],m=170*e,q2=rotA(q,c,r);return[OX+(q2[0]+d[0]*m)*S,OY+(q2[1]+d[1]*m)*S,q[2]]});
 const ang=fc.map(c=>Math.atan2(c[1]+20,c[0])),ord=ang.map((a,k)=>k).sort((p,q)=>ang[p]-ang[q]);
 X.save();X.translate(OX,OY);X.scale(S,S);ord.forEach((k,n)=>{const pv=ang[ord[(n+4)%5]]-(n===0?TAU:0),nx=ang[ord[(n+1)%5]]+(n===4?TAU:0),lo=(pv+ang[k])/2,hi=(ang[k]+nx)/2,c=fc[k],d=FDIR[k],m=170*e,r=.18*e*(k%2?1:-1);
  X.save();X.translate(d[0]*m,d[1]*m);X.translate(c[0],c[1]);X.rotate(r);X.translate(-c[0],-c[1]);const wg=[[0,-20]].concat(circ(0,-20,800,16,lo,hi));trace(wg,true);X.clip();faceEng(lin(T,t0,t0+.3)*.85,1);X.restore()});X.restore();
 const cr=fx(T,td,.35);if(cr>.02){X.save();X.globalCompositeOperation='lighter';for(let k=0;k<5;k++){const a=k*TAU/5+.4,Q=[[OX,OY]];for(let j=1;j<=6;j++)Q.push([OX+Math.cos(a+(hs(k*7+j)-.5)*.5)*j*60,OY+Math.sin(a+(hs(k*5+j)-.5)*.5)*j*60]);strokeP(Q,3,'#ffffff',cr)}X.restore()}
 con({p:P,e:FACE.e},{skip:(a,b)=>FIDX[a]!==FIDX[b]&&e>.15,flare:.3*fx(T,td,.4)});
 const cen=FRAG.map((g,k)=>{let x=0,y=0;g.forEach(j=>{x+=P[j][0];y+=P[j][1]});return[x/g.length,y/g.length]});
 PEOPLE.forEach(([px,py,tel],k)=>{const q=eo(lin(T,ta-.1+k*.045,ta+.3+k*.045));if(q<=0)return;const y=py+(1-q)*560,tg=cen[k%5],an=Math.atan2(tg[1]-y,tg[0]-px);
  const sl=lin(T,tn-.05+k*.03,tn+.15+k*.03);if(sl>0){X.save();X.setLineDash([6,10]);X.lineDashOffset=-T*80;strokeP([[px+Math.cos(an)*150,y-40+Math.sin(an)*150],tg],1.8,GOLD,.5*sl,1);X.restore()}
  X.save();X.fillStyle='#03050c';X.strokeStyle='rgba(120,150,230,.4)';X.lineWidth=2.5;
  X.beginPath();X.moveTo(px-95,800);X.quadraticCurveTo(px-90,y+80,px-30,y+58);X.lineTo(px+30,y+58);X.quadraticCurveTo(px+90,y+80,px+95,800);X.fill();X.stroke();X.beginPath();X.arc(px,y,46,0,TAU);X.fill();X.stroke();
  if(!tel){X.translate(px+10,y-30);X.rotate(an);X.beginPath();X.roundRect(-30,-16,190,32,6);X.fill();X.stroke();X.beginPath();X.roundRect(150,-22,26,44,5);X.fill();X.stroke()}
  else{X.translate(px+Math.cos(an)*95,y-40+Math.sin(an)*95);X.rotate(an+PI/2);X.beginPath();X.roundRect(-22,-36,44,72,8);X.fill();X.stroke();const fl=fx(T,tn+k*.04,.25);if(fl>.02){X.globalCompositeOperation='lighter';glint(0,-40,220*fl,fl,0)}}
  X.restore()});
 label('TELESCOPIUM',0,-500,lin(T,ta,ta+.4),34)}};
// ---------- 10: "Åh, nu er jeg som besat" ----------
const GAL=[...Array(300)].map((_,k)=>{const s=Math.pow(hs(k*1.3+.2),.8),arm=k%2;return[s,arm*PI+3.4*Math.log(1+4*s)+(hs(k*4.1)-.5)*.45,(hs(k*2.2)-.5)*28,hs(k*7.3)]});
const Z10={tin:'shoot',f(i,t){const t0=SCN[10],tb=wt(10,'besat'),EC=[-14,-176];
 const hs_=.85;X.save();X.translate(110,-40);X.scale(-hs_,hs_);faceEng(lin(T,t0+.1,t0+.4)*.85,eo(lin(T,t0,t0+1)),{short:1});con(HIM,{t0:t0+.05,dt:.035});X.restore();
 const bs=eo(lin(T,tb-.1,tb+.35)),gath=eo(lin(T,t0,tb)),spin=.6*(T-t0)+7*eio(lin(T,tb-.2,tb+1.6)),Rg=330*(1.7-.7*gath);
 X.save();X.globalCompositeOperation='lighter';
 if(bs>0){const g=X.createRadialGradient(EC[0],EC[1],0,EC[0],EC[1],360);g.addColorStop(0,`rgba(230,210,255,${.7*bs})`);g.addColorStop(.25,`rgba(160,130,255,${.35*bs})`);g.addColorStop(1,'rgba(90,70,200,0)');X.fillStyle=g;X.fillRect(EC[0]-360,EC[1]-360,720,720)}
 GAL.forEach(([s,a,j,b],k)=>{const r=20+s*Rg,an=a+spin*(1.4-s*.6),x=EC[0]+Math.cos(an)*r+Math.cos(an+PI/2)*j,y=EC[1]+Math.sin(an)*r*.82+Math.sin(an+PI/2)*j;star(x,y,(1.2+2*b)*(1-s*.5),(.35+.65*bs)*(1-s*.3),k%4?4:k%3?0:1)});X.restore();
 if(bs>0){for(const o of[0,PI]){const P=[];for(let j=0;j<=80;j++){const q=j/80,r=10+q*300;P.push([EC[0]+Math.cos(o+3.4*Math.log(1+4*q)+spin)*r,EC[1]+Math.sin(o+3.4*Math.log(1+4*q)+spin)*r*.82])}strokeP(P,2.4,GOLD,.7*bs,eo(lin(T,tb-.05,tb+.6)))}
  for(let k=0;k<3;k++){const q=((T-tb)*.9+k/3)%1;if(T<tb)continue;strokeP(circ(EC[0],EC[1],40+q*420,60,0,TAU,(40+q*420)*.82),2,'#c9b8ff',.5*(1-q)*bs)}
  const P=[];for(let j=0;j<=40;j++){const q=j/40;P.push([EC[0]+Math.cos(q*TAU*2.5+spin*2)*q*22,EC[1]+Math.sin(q*TAU*2.5+spin*2)*q*22])}strokeP(P,2.5,'#ffffff',bs)}
 label('GALAXIA',0,440,lin(T,tb,tb+.4))}};
// ---------- 11: "Men det er du ikke, så jeg falder atter langsomt, langsomt ned" ----------
const FS0=[250,-400],FC=[340,140],FE_=[-40,610];
const fallPt=u=>[(1-u)*(1-u)*FS0[0]+2*u*(1-u)*FC[0]+u*u*FE_[0],(1-u)*(1-u)*FS0[1]+2*u*(1-u)*FC[1]+u*u*FE_[1]];
function fallU(T){const tf=wt(11,'falder'),ta=wt(11,'atter'),tl2=wt(11,'langsomt',1),tn=wt(11,'ned');if(T<tf)return 0;if(T<ta)return .1*eo(lin(T,tf,ta));if(T<tl2)return .1+.45*eio(lin(T,ta,tl2));return .55+.45*Math.pow(lin(T,tl2,tn),1.5)}
const Z11={tin:'sweep',f(i,t){const t0=SCN[11],tk=wt(11,'ikke'),ta=wt(11,'atter'),tn=wt(11,'ned');
 const fl=eio(lin(T,tk-.05,tk+.45)),ha=1-.55*fl;X.save();X.translate(-250,-300);X.scale(.5*Math.cos(PI*fl)||.001,.5);faceEng(ha*.8,eo(lin(T,t0,t0+1)));con(FACE,{t0:t0,dt:.03,a:ha});X.restore();
 const gh=lin(T,ta-.05,ta+.3)*(1-lin(T,tn,tn+.5));if(gh>0){X.save();X.setLineDash([2,12]);X.lineCap='round';const P=[];for(let j=0;j<=40;j++){const q=fallPt(j/40);P.push([q[0]-170,q[1]-40])}strokeP(P,3,ICE,.35*gh,1);X.restore()}
 const u=fallU(T),hp=fallPt(u),imp=fx(T,tn,.8);
 X.save();X.globalCompositeOperation='lighter';
 const tfa=1-lin(T,tn,tn+.45);if(u>0&&tfa>0){for(let j=0;j<44;j++){const a=Math.max(0,u-.32*j/44),b=Math.max(0,u-.32*(j+1)/44);if(a<=0)break;const A=fallPt(a),B=fallPt(b);X.strokeStyle=`rgba(255,${235-j*2},${200-j*3},${.85*(1-j/44)*tfa})`;X.lineWidth=18*(1-j/44)+1.5;X.lineCap='round';X.beginPath();X.moveTo(A[0],A[1]);X.lineTo(B[0],B[1]);X.stroke()}
  for(let k=0;k<16;k++){const us=k/16*.95+.02;if(u<us)continue;const ag=(u-us)*6;const q=fallPt(us);star(q[0]+(hs(k)-.5)*30,q[1]+ag*30,2.5,Math.max(0,1-ag),k%2?1:3)}}
 if(T<tn+.1){star(hp[0],hp[1],15+4*beatPulse(T),1,1,true);star(hp[0],hp[1],7,1,0,true)}
 if(imp>.01){const g=X.createRadialGradient(FE_[0],FE_[1]-60,0,FE_[0],FE_[1]-60,520);g.addColorStop(0,`rgba(255,220,160,${.7*imp})`);g.addColorStop(1,'rgba(255,160,90,0)');X.fillStyle=g;X.fillRect(FE_[0]-520,FE_[1]-580,1040,1040)}X.restore();
 const rq=lin(T,tn,tn+.8);if(rq>0&&rq<1)strokeP(circ(FE_[0],FE_[1]-80,40+400*eo(rq),60,0,TAU,(40+400*eo(rq))*.3),3,GOLD2,.7*(1-rq));
 label('STELLA CADENS',0,440,lin(T,t0+.3,t0+.7)*(1-lin(T,OUTRO-.3,OUTRO)))}};
const SCENES=[Z0,Z1,Z2,Z3,Z4,Z5,Z6,Z7,Z8,Z9,Z10,Z11];
// himmel-lys / telefon-dæmpning (globale)
function skyLight(t){const a=wt(0,'himlen'),b=wt(2,'ned'),c=wt(7,'stjernerne'),d=wt(10,'besat');
 return Math.max(rin(t,a-.35,a+.1)*(1-lin(t,a+.6,6.4)),.45*rin(t,b+.2,b+.6)*(1-lin(t,b+.8,SCN[3])),.6*rin(t,c-.1,c+.2)*(1-lin(t,c+.6,c+2)),.35*rin(t,d-.1,d+.2)*(1-lin(t,d+.5,SCN[11])))}
function skyDim(t){const a=wt(2,'telefon'),b=wt(2,'ned');return .8*lin(t,a-.2,a+.1)*(1-lin(t,b,b+.6))}
function SHAKES(){return[[wt(0,'hende')+.32,4],[wt(0,'lyse'),6],[wt(1,'luk')+.2,7],[wt(1,'verden')+.4,6],[wt(1,'op'),4],[wt(2,'telefon'),5],[wt(2,'ned')+.1,8],[wt(3,'ryggen'),8],[wt(3,'mig'),4],[wt(4,'et'),9],[wt(4,'alt'),5],[wt(5,'hjerte'),6],[wt(5,'banker'),7],
 [wt(6,'sandt'),6],[wt(7,'gas'),6],[wt(7,'brænder'),11],[wt(8,'min')+.42,6],[wt(9,'dele'),8],[wt(9,'alle')+.3,5],[wt(10,'besat'),9],[wt(11,'ikke'),4],[wt(11,'falder'),4],[wt(11,'ned'),10]]}
