// HUN SAGDE · RØD DØR — rekvisitter i graphic-novel-stil (V3-grammatik): grå/creme/sort + ét rødt,
// ekstruderet papir med dybde, raster-skygger, kastede skygger. Alt tegnes i den globale kontekst X.
const G1='#181818',G2='#262523',G3='#403e3a',G4='#8a857c',G5='#c4bfb4',G6='#e2ddd2',SKIN='#cdab88',SKIN2='#a6845f';
const mixH=(a,b,k)=>{const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16)),A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')};
const rect=(x,y,w,h,c)=>{X.fillStyle=c;X.fillRect(x,y,w,h)};
const circ=(x,y,r,c)=>{X.fillStyle=c;X.beginPath();X.arc(x,y,r,0,TAU);X.fill()};
const poly=(P,c)=>{X.fillStyle=c;X.beginPath();P.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill()};
function glow(x,y,r,col,a){const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');X.save();X.globalAlpha=a;X.globalCompositeOperation='screen';X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r);X.restore()}
function rrect(x,y,w,h,r){X.beginPath();X.moveTo(x+r,y);X.arcTo(x+w,y,x+w,y+h,r);X.arcTo(x+w,y+h,x,y+h,r);X.arcTo(x,y+h,x,y,r);X.arcTo(x,y,x+w,y,r);X.closePath()}
function heartPts(cx,cy,s,n=160){const B=[[[cx,cy+.42*s],[cx-.1*s,cy+.32*s],[cx-.56*s,cy+.02*s],[cx-.5*s,cy-.26*s]],[[cx-.5*s,cy-.26*s],[cx-.44*s,cy-.56*s],[cx-.06*s,cy-.56*s],[cx,cy-.28*s]],[[cx,cy-.28*s],[cx+.06*s,cy-.56*s],[cx+.44*s,cy-.56*s],[cx+.5*s,cy-.26*s]],[[cx+.5*s,cy-.26*s],[cx+.56*s,cy+.02*s],[cx+.1*s,cy+.32*s],[cx,cy+.42*s]]];
 const P=[];B.forEach(b=>{for(let i=0;i<40;i++){const u=i/40,v=1-u;P.push([v*v*v*b[0][0]+3*v*v*u*b[1][0]+3*v*u*u*b[2][0]+u*u*u*b[3][0],v*v*v*b[0][1]+3*v*v*u*b[1][1]+3*v*u*u*b[2][1]+u*u*u*b[3][1]])}});return FIN.resample(P,n)}
const rectPts=(cx,cy,a,b,n=160)=>FIN.resample([[cx,cy+b],[cx-a,cy+b],[cx-a,cy-b],[cx+a,cy-b],[cx+a,cy+b]],n);
const pathPts=P=>{X.beginPath();P.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.closePath()};
const mkPat=(w,h,draw)=>{const cv=FIN.mk(w,h),x=cv.getContext('2d');draw(x,w,h);return M.createPattern(cv,'repeat')};
// ---------- mønstre ----------
const PLAID=mkPat(128,128,x=>{x.fillStyle='#1a1a1a';x.fillRect(0,0,128,128);x.fillStyle='rgba(236,234,226,.9)';x.fillRect(54,0,14,128);x.fillRect(0,54,128,14);
 x.fillStyle='rgba(150,150,145,.8)';x.fillRect(18,0,5,128);x.fillRect(100,0,5,128);x.fillRect(0,18,128,5);x.fillRect(0,100,128,5);x.fillStyle='rgba(90,90,88,.6)';x.fillRect(30,30,68,68);x.fillStyle='rgba(236,234,226,.9)';x.fillRect(54,54,14,14)});
const PLAIDR=mkPat(128,128,x=>{x.fillStyle='#7d1a14';x.fillRect(0,0,128,128);x.fillStyle='rgba(20,10,8,.7)';x.fillRect(54,0,14,128);x.fillRect(0,54,128,14);
 x.fillStyle='rgba(230,120,100,.35)';x.fillRect(18,0,5,128);x.fillRect(100,0,5,128);x.fillRect(0,18,128,5);x.fillRect(0,100,128,5);x.fillStyle='rgba(0,0,0,.25)';x.fillRect(30,30,68,68)});
const brickPat=(base,line)=>mkPat(220,92,(x,w,h)=>{x.fillStyle=base;x.fillRect(0,0,w,h);x.strokeStyle=line;x.lineWidth=5;for(let r=0;r<2;r++){const y=r*46;x.beginPath();x.moveTo(0,y+2.5);x.lineTo(w,y+2.5);x.stroke();for(let bx=(r%2)*55;bx<=w;bx+=110){x.beginPath();x.moveTo(bx,y);x.lineTo(bx,y+46);x.stroke()}}
 const r=FIN.R(7);for(let i=0;i<60;i++){x.fillStyle=`rgba(0,0,0,${.03+r()*.05})`;x.fillRect(r()*w,r()*h,4+r()*20,3+r()*8)}});
const BRICK=brickPat('#bdb8ae','#9d988e'),BRICKD=brickPat('#33312e','#232220'),BRICKM=brickPat('#6e6a63','#55524c');
const TILES=mkPat(160,160,(x)=>{x.fillStyle='#2e2d2a';x.fillRect(0,0,160,160);x.fillStyle='#3c3a36';x.fillRect(0,0,80,80);x.fillRect(80,80,80,80)});
const KEYP=mkPat(120,120,(x)=>{x.fillStyle='#1d1d1d';x.fillRect(0,0,120,120);x.strokeStyle='#d8d3c8';x.lineWidth=12;x.beginPath();
 x.moveTo(6,114);x.lineTo(6,6);x.lineTo(114,6);x.lineTo(114,84);x.lineTo(36,84);x.lineTo(36,36);x.lineTo(84,36);x.lineTo(84,60);x.stroke()});
const CORK=mkPat(96,96,(x)=>{x.fillStyle='#7a6a55';x.fillRect(0,0,96,96);const r=FIN.R(11);for(let i=0;i<260;i++){x.fillStyle=r()<.5?'rgba(40,28,18,.35)':'rgba(200,180,150,.25)';x.fillRect(r()*96,r()*96,1+r()*3,1+r()*3)}});
// ---------- ekstruderet papir: sidevæg af forskudte kopier, så forsiden ----------
function ext(path,dx,dy,side,front,n=8){for(let i=n;i>=1;i--){const k=i/n;X.save();X.translate(dx*k,dy*k);path();X.fillStyle=side[0]==='#'?mix(side,'#000000',.38*k):side;X.fill();X.restore()}path();X.fillStyle=front;X.fill()}
// farvelagt silhuet af en tegnefunktion (skygge på væg, kantlys): tegnes i SHX, farves, lægges på X
function sil(draw,dx,dy,col,a,blur=3,sk=0){const keep=X,m=X.getTransform();SHX.setTransform(1,0,0,1,0,0);SHX.globalCompositeOperation='source-over';SHX.clearRect(0,0,W*SC,H*SC);SHX.setTransform(m);X=SHX;NOSH=1;SHX.save();SHX.translate(dx,dy);if(sk)SHX.transform(1,0,sk,1,0,0);draw();SHX.restore();NOSH=0;
 SHX.globalCompositeOperation='source-in';SHX.setTransform(1,0,0,1,0,0);SHX.fillStyle=col;SHX.fillRect(0,0,W*SC,H*SC);SHX.globalCompositeOperation='source-over';X=keep;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=a;if(blur)X.filter=`blur(${blur*SC}px)`;X.drawImage(SHC,0,0);X.restore()}
// rasterskygge oven på det sidst tegnede (clip til path)
function shadeHT(path,pat,a,x0,y0,x1,y1){X.save();path();X.clip();X.globalAlpha=a;X.fillStyle=pat;X.fillRect(x0,y0,x1-x0,y1-y0);X.restore()}
// ---------- hjerte-låsen (V3): rødt 3D-hjerte, plade med 4 skruer, nøglehul med øje ----------
const DCOL=[RED,'#8f8a82',CREAM,RED,'#3a3a3a',CREAM];
// o: th (drej), open, morph, eyeX, blink (0..1 låg), crack (0..1), dry (0..1), noScrews, glowEye
function heartLock(cx,cy,s,o={}){const th=o.th||0,cs=Math.max(.05,Math.cos(th)),dep=s*.075,dx=Math.sin(th)*dep*2+dep*.3,dy=dep*.35,ph=o.open||0,dry=o.dry||0;
 X.save();X.translate(cx,cy);X.scale(cs,1);X.translate(-cx,-cy);
 cut(1,{b:14,x:12,y:16,col:'rgba(0,0,0,.45)'});X.fillStyle=mixH('#5e120e','#4a3a33',dry);heartPath(cx+dx/cs,cy+dy,s);X.fill();cut(0);
 for(let i=7;i>=1;i--){const k=i/8;X.fillStyle=mixH(mixH('#6a140f','#a3231b',1-k),'#5b4a42',dry);heartPath(cx+dx*k/cs,cy+dy*k,s);X.fill()}
 if(ph>0){X.save();heartPath(cx,cy,s);X.clip();X.fillStyle='#0d0d0d';X.fill();const km=o.morph||0;
  for(let j=1;j<=7;j++){const sj=s*(1-j*.12),cyj=cy+s*.03*j;const P=km>0?FIN.morph(heartPts(cx,cyj,sj,120),FIN.rot(rectPts(cx,cyj,sj*.32,sj*.42,120),0),km):heartPts(cx,cyj,sj,120);
   X.strokeStyle=DCOL[j%DCOL.length];X.lineWidth=s*.022*(1-j*.08);pathPts(P);X.stroke()}X.restore()}
 const hx=cx-.5*s,ca=Math.cos(ph*1.9);X.save();X.translate(hx,0);X.scale(ca,1);X.translate(-hx,0);
 if(ca>0){const g=X.createRadialGradient(cx-.2*s,cy-.25*s,s*.05,cx,cy,s*.7);g.addColorStop(0,mixH('#e5473a','#9a8277',dry));g.addColorStop(1,mixH('#b92a20','#6e5850',dry));X.fillStyle=g;heartPath(cx,cy,s);X.fill();
  X.save();heartPath(cx,cy,s);X.clip();X.fillStyle=HTD;X.globalAlpha=.18;X.beginPath();X.ellipse(cx+.3*s,cy+.25*s,s*.4,s*.3,0,0,TAU);X.fill();X.globalAlpha=1;
   if(o.crack>0)crackNet(cx,cy,s,o.crack);X.restore();
  X.strokeStyle='rgba(255,170,150,.35)';X.lineWidth=s*.012;X.beginPath();X.arc(cx-.24*s,cy-.22*s,s*.16,PI*1.05,PI*1.6);X.stroke();
  X.fillStyle=mixH('#a72519','#6a564d',dry);rrect(cx-.2*s,cy-.27*s,.4*s,.52*s,.08*s);X.fill();X.strokeStyle='#7d1812';X.lineWidth=s*.012;X.stroke();
  [[-.15,-.21],[.15,-.21],[-.15,.19],[.15,.19]].forEach(([a,b],i)=>{if(o.noScrews&&o.noScrews[i]){circ(cx+a*s,cy+b*s,s*.02,'#2a0806')}else{circ(cx+a*s,cy+b*s,s*.019,'#6d1510');X.strokeStyle='#3a0a08';X.lineWidth=s*.006;X.beginPath();X.moveTo(cx+(a-.013)*s,cy+b*s);X.lineTo(cx+(a+.013)*s,cy+b*s);X.stroke()}});
  X.save();X.beginPath();X.arc(cx,cy-.07*s,.09*s,0,TAU);X.moveTo(cx-.045*s,cy-.01*s);X.lineTo(cx-.075*s,cy+.18*s);X.lineTo(cx+.075*s,cy+.18*s);X.lineTo(cx+.045*s,cy-.01*s);X.closePath();X.clip();
  X.fillStyle=o.dark?'#0a0a0a':'#caa680';X.fillRect(cx-.2*s,cy-.3*s,.4*s,.6*s);
  if(!o.dark){const ex=(o.eyeX||0)*.024*s,bl=o.blink||0;X.fillStyle='#f4f0e8';X.beginPath();X.ellipse(cx,cy-.07*s,.075*s,.048*s,0,0,TAU);X.fill();
   circ(cx+ex,cy-.07*s,.034*s,'#5a3a22');circ(cx+ex,cy-.07*s,.016*s,'#111');circ(cx+ex+.012*s,cy-.083*s,.008*s,'#fff');
   if(o.tear>0){X.fillStyle='rgba(200,230,245,.9)';X.beginPath();X.ellipse(cx+.03*s,cy-.03*s+o.tear*.12*s,.012*s,.018*s,0,0,TAU);X.fill()}
   X.fillStyle='#b8926c';X.fillRect(cx-.1*s,cy-.17*s,.2*s,.05*s+bl*.1*s);X.fillStyle='rgba(60,20,10,.35)';X.fillRect(cx-.1*s,cy-.17*s,.2*s,.03*s)}
  X.restore();X.strokeStyle='#6d1510';X.lineWidth=s*.012;X.beginPath();X.arc(cx,cy-.07*s,.09*s,PI*1.2,PI*1.8);X.stroke()}
 else{X.fillStyle='#7a1712';heartPath(cx,cy,s);X.fill();X.fillStyle='#5a100c';rrect(cx-.15*s,cy-.2*s,.3*s,.38*s,.05*s);X.fill()}
 X.restore();X.restore()}
// tørre revner (tegnes inde i hjertets clip)
function crackNet(cx,cy,s,k){const r=FIN.R(77);X.strokeStyle='rgba(40,8,6,.85)';X.lineCap='round';
 for(let i=0;i<9;i++){const a=r()*TAU,len=s*(.25+r()*.35)*Math.min(1,k*1.4-i*.06);if(len<=0)continue;let x=cx+(r()-.5)*s*.5,y=cy+(r()-.5)*s*.4;X.lineWidth=s*.012*(1-i*.05);X.beginPath();X.moveTo(x,y);
  const n=6;for(let j=0;j<n;j++){const aa=a+(r()-.5)*1.1;x+=Math.cos(aa)*len/n;y+=Math.sin(aa)*len/n;X.lineTo(x,y);if(r()<.3){X.moveTo(x,y);X.lineTo(x+Math.cos(aa+1.2)*len*.12,y+Math.sin(aa+1.2)*len*.12);X.moveTo(x,y)}}X.stroke()}
 X.fillStyle=`rgba(150,120,100,${.18*k})`;X.fillRect(cx-s,cy-s,2*s,2*s)}
// ---------- figur (profil mod højre; fødder i 0,0; ca. 590 høj ved s=1) ----------
// o: ph, armF/armB, elF/elB, lean, hat ('hood'|'cap'|'bun'|'none'), dress, col, face, legCol, armCol, capCol, sit, dir, crouch
function fig(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.dir||1),s);if(o.lean)X.rotate(o.lean);
 const col=o.col||INK,flat=o.flat,sd=o.seed||40,ph=o.ph||0,sw=Math.sin(ph);
 const face=flat?col:(o.face||'#1d1c1b'),legC=flat?col:(o.legCol||'#141414'),armC=flat?col:(o.armCol||col);
 const leg=(aH,aK,c,id)=>{X.save();X.translate(o.sit?6:-2,-250);X.rotate(aH);
  fillP([[-18,-6],[17,-6],[15,126],[-15,126]],c,sd+id,false);X.translate(0,120);X.rotate(aK);
  fillP([[-15,-4],[15,-4],[13,118],[-13,118]],c,sd+id+1,false);X.translate(0,114);X.rotate(-aH-aK);
  fillP([[-17,-4],[17,-4],[52,6],[58,22],[-19,22]],flat?col:'#0c0c0c',sd+id+2,false);if(!flat){X.fillStyle='#d9d1c1';X.fillRect(-18,16,74,6)}X.restore()};
 const cr=o.crouch||0,gH=o.sit?-1.45:sw*.42-cr*.9,gK=o.sit?1.5:Math.max(0,-sw)*.5+.05+cr*1.6;
 leg(o.legB??(o.sit?-1.35:-gH-cr*1.6),o.knB??(o.sit?1.42:Math.max(0,sw)*.5+.05+cr*1.2),legC,1);
 const arm=(a,el,c,id)=>{X.save();X.translate(-2,-452);X.rotate(-a);fillP([[-17,-4],[17,-4],[16,112],[-15,112]],c,sd+id,false);
  X.translate(0,108);X.rotate(-(el||0));fillP([[-15,-4],[15,-4],[13,96],[4,112],[-6,110],[-14,96]],c,sd+id+1,false);
  if(!flat){X.fillStyle=face;X.beginPath();X.ellipse(0,110,13,15,0,0,TAU);X.fill()}X.restore()};
 arm(o.armB??(-sw*.38),o.elB??.12,flat?col:(o.armBCol||'#141414'),10);
 if(o.dress){fillP([[-30,-470],[24,-470],[34,-440],[32,-350],[24,-300],[72,-150],[88,-96],[-86,-96],[-62,-160],[-28,-300],[-36,-350],[-40,-440]],flat?col:o.dress,sd+20);
  if(!flat){X.fillStyle='rgba(0,0,0,.25)';rp([[-28,-300],[24,-300],[72,-150],[88,-96],[20,-96]],sd+21,.6);X.fill()}}
 else{fillP([[-46,-474],[30,-474],[48,-446],[54,-336],[60,-226],[-58,-226],[-54,-336],[-56,-438]],col,sd+20);
  if(!flat){X.fillStyle='rgba(0,0,0,.35)';rp([[-58,-226],[-54,-336],[-56,-438],[-46,-474],[-20,-474],[-30,-226]],sd+22,.4);X.fill();X.fillStyle='#0f0f0f';X.fillRect(-58,-246,118,20)}}
 fillP([[-14,-500],[16,-500],[14,-466],[-12,-466]],face,sd+23,false);
 fillP([[-30,-560],[24,-560],[28,-544],[39,-532],[33,-524],[36,-513],[27,-507],[25,-497],[-6,-490],[-28,-506],[-34,-536]],face,sd+24,false);
 if(o.hat==='hood'){fillP([[-54,-470],[-60,-528],[-46,-576],[-6,-592],[24,-582],[36,-560],[20,-552],[12,-526],[16,-498],[4,-474]],col,sd+25)}
 else if(o.hat==='cap'){X.fillStyle=flat?col:'#0a0a0a';rp([[-34,-536],[-30,-560],[24,-560],[20,-536]],sd+27,.5);X.fill();
  fillP([[-36,-552],[-30,-584],[-6,-594],[18,-588],[28,-560],[26,-552]],flat?col:(o.capCol||'#e2ddd2'),sd+28);fillP([[-40,-560],[-96,-556],[-92,-547],[-36,-548]],flat?col:(o.capCol||'#e2ddd2'),sd+29,false)}
 else if(o.hat==='bun'){X.fillStyle=flat?col:'#0a0a0a';rp([[-38,-540],[-34,-566],[0,-574],[24,-560],[20,-544],[-6,-540],[-18,-500],[-36,-506]],sd+30,.5);X.fill();X.beginPath();X.arc(-38,-574,21,0,TAU);X.fill()}
 else{X.fillStyle=flat?col:'#0a0a0a';rp([[-36,-532],[-32,-562],[2,-570],[26,-560],[22,-548],[-4,-546],[-16,-520],[-30,-512]],sd+31,.5);X.fill()}
 if(o.glasses&&!flat){X.fillStyle='#050505';X.fillRect(8,-540,32,12)}
 leg(o.legF??gH,o.knF??gK,legC,40);
 if(o.drawChest)o.drawChest();
 arm(o.armF??(sw*.38),o.elF??.16,armC,50);
 X.restore()}
// figur med kantlys (creme kant på den ene side) + valgfri kastet skygge på væggen
function rimFig(x,y,s,o,rim='#e9e1cf',side=-1){sil(()=>fig(x+side*6,y-3,s,{...o,flat:1,col:INK,drawChest:null}),0,0,rim,.9,0);fig(x,y,s,o)}
// hånden for fig: (skulder -2,-452; overarm 108; underarm ~104) -> verdenspunkt
function handOf(x,y,s,dir,a,el){const sx=-2,sy=-452,ex=sx+Math.sin(a)*108,ey=sy+Math.cos(a)*108,b=a+el,hx=ex+Math.sin(b)*104,hy=ey+Math.cos(b)*104;return[x+hx*s*dir,y+hy*s]}
// ---------- rød dør (hendes) i en grå opgang ----------
function redDoor(cx,by,s,o={}){X.save();X.translate(cx,by);X.scale(s,s);const w=430,h=900;
 // karm med dybde
 ext(()=>{X.beginPath();X.rect(-w/2-46,-h-46,w+92,h+46)},14,-10,'#3a3835','#565350',6);
 rect(-w/2,-h,w,h,'#141414');
 const op=o.open||0;X.save();if(op>0){X.translate(-w/2,0);X.scale(Math.cos(op*1.3),1);X.translate(w/2,0)}
 cut(1,{b:6,x:4,y:4,col:'rgba(0,0,0,.5)'});const g=X.createLinearGradient(-w/2,0,w/2,0);g.addColorStop(0,'#c22e22');g.addColorStop(.5,'#d4392b');g.addColorStop(1,'#a8251b');X.fillStyle=g;X.fillRect(-w/2,-h,w,h);cut(0);
 // fyldninger
 [[-160,-840,320,330],[-160,-440,320,380]].forEach(([x,y,ww,hh])=>{X.fillStyle='#a8251b';X.fillRect(x,y,ww,hh);X.fillStyle='#e04a3a';X.fillRect(x,y,ww,8);X.fillRect(x,y,8,hh);X.fillStyle='#7d1a14';X.fillRect(x,y+hh-8,ww,8);X.fillRect(x+ww-8,y,8,hh)});
 X.save();X.beginPath();X.rect(-w/2,-h,w,h);X.clip();X.fillStyle=HTD;X.globalAlpha=.16;X.fillRect(0,-h,w/2,h);X.restore();
 // dørspion, nummer, håndtag, brevsprække
 circ(0,-610,22,'#2a2a2a');circ(0,-610,13,o.spyLit?'#f3e7c4':'#080808');
 X.fillStyle='#e2ddd2';X.font='bold 64px Anton';X.textAlign='center';X.fillText(o.num||'3 TV',0,-690);
 rect(-90,-470,180,30,'#2a2a2a');rect(-80,-462,160,12,'#111');
 rect(150,-470,22,70,'#2a2a2a');rect(120,-452,70,16,'#c9c5bc');circ(160,-388,8,'#111');
 X.restore();
 // ringeklokke på karmen (højre)
 const bx=w/2+70,byy=-500;rect(bx-26,byy-40,52,80,'#d8d3c8');circ(bx,byy,17,o.bellLit?'#ffcf6a':'#8a857c');circ(bx,byy,10,o.bellLit?'#fff3c0':'#5a5853');
 if(o.bellLit)glow(bx,byy,90,'#ffd890',.7*o.bellLit);
 X.fillStyle='#1a1a1a';X.font='22px Anton';X.fillText(o.name||'HENDE',bx,byy-50);
 X.restore()}
// dørmåtte "VELKOMMEN" i perspektiv (trapez)
function doorMat(cx,y,w,h,k=1){const sk=w*.12;X.save();cut(1,{b:6,x:0,y:6,col:'rgba(0,0,0,.5)'});poly([[cx-w/2+sk,y-h],[cx+w/2-sk,y-h],[cx+w/2,y],[cx-w/2,y]],'#5b4a38');cut(0);
 X.save();pathPts([[cx-w/2+sk,y-h],[cx+w/2-sk,y-h],[cx+w/2,y],[cx-w/2,y]]);X.clip();X.strokeStyle='rgba(30,20,10,.45)';X.lineWidth=3;for(let i=0;i<60;i++){const xx=cx-w/2+i*w/60;X.beginPath();X.moveTo(xx,y);X.lineTo(lerp(xx,cx,.12),y-h);X.stroke()}X.restore();
 X.save();X.translate(cx,y-h*.48);X.scale(1,.55);X.fillStyle='#e2ddd2';X.font=`${w*.11}px Anton`;X.textAlign='center';X.fillText('VELKOMMEN',0,w*.035);X.restore();X.restore()}
// ---------- saks (stål, røde greb) ----------
function scissors(x,y,s,open,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 for(const sd of[-1,1]){X.save();X.rotate(sd*open*.35);const g=X.createLinearGradient(0,-8,0,8);g.addColorStop(0,'#f2f2ef');g.addColorStop(1,'#8d8a85');X.fillStyle=g;
  X.beginPath();X.moveTo(0,-6*sd);X.lineTo(150,-1*sd);X.lineTo(0,7*sd);X.closePath();X.fill();X.strokeStyle=RED;X.lineWidth=11;X.beginPath();X.ellipse(-54,sd*20,30,18,sd*.3,0,TAU);X.stroke();X.restore()}
 circ(0,0,6,'#333');X.restore()}
// ---------- skrue (stor, grafisk) ----------
function screw(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);const g=X.createLinearGradient(0,-10,0,12);g.addColorStop(0,'#e8e6e0');g.addColorStop(1,'#77736c');
 X.fillStyle=g;X.fillRect(-2,-7,58,14);poly([[56,-7],[74,0],[56,7]],'#8d8a85');X.strokeStyle='#4a4743';X.lineWidth=3;for(let i=0;i<8;i++){X.beginPath();X.moveTo(2+i*7,-7);X.lineTo(7+i*7,7);X.stroke()}
 X.fillStyle='#d8d5cf';X.beginPath();X.ellipse(-8,0,9,19,0,0,TAU);X.fill();X.fillStyle='#55524d';X.fillRect(-11,-13,6,26);X.restore()}
// ---------- sort kat (silhuet, gule øjne) ----------
function cat(x,y,s,dir,ph,eyes=1){X.save();X.translate(x,y);X.scale(s*dir,s);const b=Math.sin(ph)*5,c='#070707';
 for(const [lx,o] of [[-60,0],[-40,PI],[40,PI*.5],[60,PI*1.5]]){const a=Math.sin(ph+o)*.35;X.save();X.translate(lx,-40);X.rotate(a);rect(-7,0,14,44,c);X.restore()}
 X.fillStyle=c;X.beginPath();X.ellipse(0,-62+b*.3,80,32,0,0,TAU);X.fill();
 X.beginPath();X.moveTo(-70,-72);X.quadraticCurveTo(-136,-92+Math.sin(ph*.5)*12,-122,-176);X.lineWidth=13;X.strokeStyle=c;X.lineCap='round';X.stroke();X.lineCap='butt';
 X.beginPath();X.ellipse(82,-92+b*.3,32,28,0,0,TAU);X.fill();poly([[60,-108],[66,-142],[82,-114]],c);poly([[88,-114],[102,-144],[106,-106]],c);
 if(eyes){glow(86,-95,70,'#ffd23a',.45*eyes);X.fillStyle='#ffd23a';X.beginPath();X.ellipse(96,-96,7,6*eyes,0,0,TAU);X.ellipse(76,-96,6,5*eyes,0,0,TAU);X.fill();rect(95,-101,2,10,'#111');rect(75,-100,2,9,'#111')}X.restore()}
// ---------- hvid due (creme papir) ----------
function dove(x,y,s,flap,dir=1){X.save();X.translate(x,y);X.scale(s*dir,s);const w=Math.sin(flap);
 X.fillStyle='#f3efe6';X.beginPath();X.ellipse(0,0,36,17,-.15,0,TAU);X.fill();circ(32,-11,12,'#f3efe6');poly([[41,-13],[52,-9],[41,-6]],'#b8a07a');circ(34,-13,2.2,'#111');
 poly([[-30,-2],[-60,-13],[-60,9]],'#dcd7cc');
 X.fillStyle='#ffffff';X.beginPath();X.moveTo(-8,-6);X.quadraticCurveTo(-12,-42*w-10,-38,-60*w-6);X.quadraticCurveTo(-4,-32*w,16,-4);X.fill();
 X.fillStyle='rgba(0,0,0,.12)';X.beginPath();X.ellipse(0,6,30,8,-.15,0,PI);X.fill();X.restore()}
// ---------- fakkel ----------
function torch(x,gy,t,wind,sd,lit=1){ext(()=>{X.beginPath();X.rect(x-6,gy-300,12,300)},5,-3,'#2a2a2a','#454340',4);ext(()=>{X.beginPath();X.moveTo(x-20,gy-330);X.lineTo(x+20,gy-330);X.lineTo(x+12,gy-296);X.lineTo(x-12,gy-296);X.closePath()},5,-3,'#2a2a2a','#5a5853',4);
 if(lit<=0)return;const r=R(sd+STEP%4);for(let i=0;i<3;i++){const h=(110-i*26)*(1+.18*Math.sin(t*19+i+sd))*lit,bend=wind*(70+i*12),c=[RED,'#ef7a4a','#f6e2b8'][i];X.fillStyle=c;
  X.beginPath();X.moveTo(x-20+i*6,gy-328);X.quadraticCurveTo(x-18+bend*.5,gy-330-h*.6,x+bend+(r()-.5)*10,gy-330-h);X.quadraticCurveTo(x+18+bend*.4,gy-330-h*.5,x+20-i*6,gy-328);X.fill()}
 glow(x+wind*40,gy-380,240,'#ff9a60',.5*lit)}
// ---------- taleboble (creme, sort kant) ----------
function speech(cx,cy,w,h,tail,o={}){X.save();cut(1,{b:8,x:8,y:10,col:'rgba(0,0,0,.5)'});X.fillStyle=o.col||'#f3efe6';X.beginPath();X.ellipse(cx,cy,w/2,h/2,0,0,TAU);X.fill();
 poly([[cx+tail[0]*w*.18-20,cy+h*.32],[cx+tail[0],cy+tail[1]],[cx+tail[0]*w*.18+30,cy+h*.28]],o.col||'#f3efe6');cut(0);
 X.strokeStyle=INK;X.lineWidth=6;X.beginPath();X.ellipse(cx,cy,w/2,h/2,0,0,TAU);X.stroke();
 if(o.dots){const n=Math.floor(o.dots);for(let i=0;i<3;i++)circ(cx+(i-1)*w*.16,cy,w*.045,i<n?INK:'rgba(0,0,0,.15)')}X.restore()}
// ---------- mand forfra (graphic novel): ternet jakke, kasket, solbriller. Fødder i (0,0), ca. 665 høj ved s=1 ----------
// o: aL/aR (arm ud fra kroppen, rad), eL/eR (albue), heart (opts til heartLock på brystet), hs, hole (0..1 hul), lean
function frontMan(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);if(o.lean)X.rotate(o.lean);
 fillP([[-62,-300],[-6,-300],[-14,-12],[-58,-12]],'#161616',601,false);fillP([[6,-300],[62,-300],[58,-12],[14,-12]],'#161616',602,false);
 fillP([[-72,-18],[-8,-18],[-4,6],[-80,6]],'#0b0b0b',603,false);fillP([[8,-18],[72,-18],[80,6],[4,6]],'#0b0b0b',604,false);rect(-80,0,76,6,'#d9d1c1');rect(4,0,76,6,'#d9d1c1');
 cut(1,{b:6,x:6,y:6,col:'rgba(0,0,0,.45)'});pathPts([[-114,-502],[114,-502],[106,-380],[98,-268],[-98,-268],[-106,-380]]);X.fillStyle=PLAID;X.fill();cut(0);
 X.fillStyle='#1f1f1f';pathPts([[-36,-502],[36,-502],[30,-268],[-30,-268]]);X.fill();
 X.strokeStyle='#0c0c0c';X.lineWidth=7;X.beginPath();X.moveTo(-36,-502);X.lineTo(-60,-430);X.lineTo(-34,-330);X.moveTo(36,-502);X.lineTo(60,-430);X.lineTo(34,-330);X.stroke();
 X.save();pathPts([[-114,-502],[114,-502],[106,-380],[98,-268],[-98,-268],[-106,-380]]);X.clip();X.fillStyle='rgba(0,0,0,.35)';X.fillRect(40,-520,90,260);X.fillStyle=HTD;X.globalAlpha=.25;X.fillRect(-120,-520,70,260);X.restore();
 if(o.hole>0){X.save();X.globalAlpha=Math.min(1,o.hole*3);X.fillStyle='#070707';heartPath(28,-405,(o.hs||62)*1.04);X.fill();X.strokeStyle='rgba(236,228,212,.55)';X.lineWidth=3;X.stroke();
  X.save();heartPath(28,-405,(o.hs||62)*1.04);X.clip();X.strokeStyle='rgba(0,0,0,.9)';X.lineWidth=16;heartPath(28,-398,(o.hs||62)*1.04);X.stroke();X.restore();X.restore()}
 if(o.heart)heartLock(28,-405,o.hs||62,o.heart);
 if(o.dash>0){const P=heartPts(28,-405,(o.hs||62)*1.12,120),n=Math.floor(P.length*Math.min(1,o.dash));X.strokeStyle='#efe9dc';X.lineWidth=4;X.setLineDash([12,9]);X.beginPath();for(let i=0;i<=n&&i<P.length;i++){const p=P[(i+60)%P.length];i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])}X.stroke();X.setLineDash([])}
 const arm=(sd,a,el,id)=>{X.save();X.translate(sd*102,-488);X.rotate(-sd*a);fillP([[-27,0],[27,0],[23,132],[-23,132]],PLAID,id,false);X.fillStyle='rgba(0,0,0,.3)';X.fillRect(sd>0?4:-23,0,19,132);
  X.translate(0,128);X.rotate(-sd*el);fillP([[-23,0],[23,0],[19,118],[-19,118]],PLAID,id+1,false);X.fillStyle=SKIN;X.beginPath();X.ellipse(0,136,21,25,0,0,TAU);X.fill();X.fillStyle=SKIN2;X.fillRect(-21,128,42,6);X.restore()};
 arm(-1,o.aL??.08,o.eL??.05,611);arm(1,o.aR??.08,o.eR??.05,613);
 fillP([[-22,-546],[22,-546],[20,-496],[-20,-496]],SKIN2,620,false);
 X.fillStyle=SKIN;X.beginPath();X.ellipse(0,-588,50,62,0,0,TAU);X.fill();X.save();X.beginPath();X.ellipse(0,-588,50,62,0,0,TAU);X.clip();X.fillStyle=SKIN2;X.fillRect(14,-660,50,140);X.fillStyle=HTD;X.globalAlpha=.3;X.fillRect(-50,-560,100,40);X.restore();
 X.fillStyle=SKIN2;X.beginPath();X.ellipse(-50,-584,9,17,0,0,TAU);X.ellipse(50,-584,9,17,0,0,TAU);X.fill();
 rect(-46,-604,92,24,'#060606');X.fillStyle='rgba(255,255,255,.3)';X.fillRect(-36,-600,20,4);X.fillRect(10,-600,20,4);
 X.strokeStyle='#5a3a2a';X.lineWidth=4;X.beginPath();X.moveTo(-14,-548);X.lineTo(14,-550);X.stroke();
 fillP([[-54,-608],[-52,-642],[-28,-664],[28,-664],[52,-642],[54,-608]],'#e2ddd2',630);X.fillStyle='rgba(0,0,0,.18)';X.fillRect(20,-660,34,52);rect(-62,-614,124,14,'#bdb7aa');
 X.restore()}
// arm der kommer ind fra en skærmkant (ternet ærme + hånd), fra (x0,y0) til hånden (x1,y1); point = pegefinger
function armIn(x0,y0,x1,y1,w,o={}){const a=Math.atan2(y1-y0,x1-x0),L=Math.hypot(x1-x0,y1-y0);X.save();X.translate(x0,y0);X.rotate(a);
 cut(1,{b:8,x:8,y:10,col:'rgba(0,0,0,.45)'});pathPts([[0,-w/2],[L-w*.55,-w*.42],[L-w*.55,w*.42],[0,w/2]]);X.fillStyle=PLAID;X.fill();cut(0);X.fillStyle='rgba(0,0,0,.3)';X.fillRect(0,w*.1,L-w*.55,w*.32);
 X.fillStyle=SKIN;X.beginPath();X.ellipse(L-w*.25,0,w*.42,w*.36,0,0,TAU);X.fill();X.fillStyle=SKIN2;X.beginPath();X.ellipse(L-w*.25,w*.12,w*.38,w*.18,0,0,PI);X.fill();
 if(o.point){X.fillStyle=SKIN;rrect(L-w*.1,-w*.12,w*.55,w*.2,w*.1);X.fill()}X.restore()}
const HEADP=[[300,1900],[320,1640],[270,1560],[250,1420],[270,1250],[330,1120],[420,1030],[540,980],[670,975],[790,1010],[880,1080],[930,1170],[945,1270],[935,1340],[990,1440],[1010,1475],[960,1500],[950,1560],[975,1590],[945,1620],[960,1660],[920,1690],[880,1700],[860,1760],[820,1790],[760,1800],[740,1900]];
