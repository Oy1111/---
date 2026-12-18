// FOR LIVET — figurer og rekvisitter i piktogram-noir-grammatikken (N21): sort papirklip, creme papir, ét rødt.
// Alle funktioner tegner i den globale kontekst X (sættes af compose), med fillP/rp/cut fra index.html.

// ---------- høj figur i profil (mod højre, dir=-1 spejler). Fødder i (0,0), ca. 560 høj ved s=1 ----------
// o: ph (gangfase), armF/armB (vinkel fra lodret, + = fremad), elF/elB (albue-bøj), lean, hat ('hood'|'cap'|'bun'|'none'),
//    dress (farve -> kjole), col, seed, sit (siddende), legF/legB (hofte-vinkel overstyring), knF/knB (knæ), dir
function fig(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.dir||1),s);if(o.lean)X.rotate(o.lean);
 const col=o.col||INK,solid=col===INK,sd=o.seed||40,ph=o.ph||0,sw=Math.sin(ph);
 const back=solid?'#1a1a1a':col,face=solid?'#222120':col;
 // ben med knæ: hofte (0,-250), lår 124, skinneben 120, sko
 const leg=(aH,aK,c,id)=>{X.save();X.translate(o.sit?6:-2,-250);X.rotate(aH);
  fillP([[-17,-6],[16,-6],[14,126],[-14,126]],c,sd+id,false);X.translate(0,120);X.rotate(aK);
  fillP([[-14,-4],[14,-4],[12,118],[-12,118]],c,sd+id+1,false);
  X.translate(0,114);X.rotate(-aH-aK);// sko vandret
  fillP([[-16,-4],[16,-4],[50,6],[56,20],[-18,20]],c,sd+id+2,false);
  X.fillStyle=solid?'#d9d1c1':'rgba(236,228,212,.6)';X.fillRect(-17,14,72,5);X.restore()};
 const gH=o.sit?-1.45:sw*.42,gK=o.sit?1.5:Math.max(0,-sw)*.5+.05;
 leg(o.legB??(o.sit?-1.35:-gH),o.knB??(o.sit?1.42:Math.max(0,sw)*.5+.05),back,1);
 // arm (bagerste) bag kroppen
 const arm=(a,el,c,id)=>{X.save();X.translate(-2,-452);X.rotate(-a);fillP([[-16,-4],[16,-4],[15,112],[-14,112]],c,sd+id,false);
  X.translate(0,108);X.rotate(-(el||0));fillP([[-14,-4],[14,-4],[12,96],[4,112],[-6,110],[-13,96]],c,sd+id+1,false);X.restore()};
 arm(o.armB??(-sw*.38),o.elB??.12,back,10);
 // overkrop: hættetrøje / jakke (puffede skuldre), eller kjole
 if(o.dress){fillP([[-30,-470],[24,-470],[34,-440],[32,-350],[24,-300],[70,-150],[86,-96],[-84,-96],[-62,-160],[-28,-300],[-36,-350],[-40,-440]],o.dress,sd+20);
  X.fillStyle='rgba(0,0,0,.22)';rp([[-28,-300],[24,-300],[70,-150],[86,-96],[20,-96]],sd+21,.6);X.fill()}
 else{fillP([[-44,-472],[28,-472],[46,-446],[52,-336],[58,-232],[-56,-232],[-52,-336],[-54,-438]],col,sd+20);
  if(solid){X.strokeStyle='#2a2a2a';X.lineWidth=3;X.beginPath();X.moveTo(20,-466);X.lineTo(10,-370);X.lineTo(16,-240);X.moveTo(-40,-300);X.lineTo(48,-304);X.stroke();
   X.fillStyle='#232323';rp([[-56,-252],[58,-252],[58,-232],[-56,-232]],sd+22,.4);X.fill()}}
 // hals + hoved (næse ved x≈39)
 fillP([[-14,-500],[16,-500],[14,-466],[-12,-466]],face,sd+23,false);
 fillP([[-30,-560],[24,-560],[28,-544],[39,-532],[33,-524],[36,-513],[27,-507],[25,-497],[-6,-490],[-28,-506],[-34,-536]],face,sd+24,false);
 if(o.hat==='hood'){fillP([[-52,-470],[-58,-528],[-44,-576],[-6,-592],[24,-582],[36,-560],[20,-552],[12,-526],[16,-498],[4,-474]],col,sd+25);
  X.fillStyle=solid?'#090909':'rgba(0,0,0,.25)';rp([[20,-552],[12,-526],[16,-498],[6,-500],[2,-546]],sd+26,.4);X.fill()}
 else if(o.hat==='cap'){X.fillStyle=solid?'#0a0a0a':col;rp([[-34,-536],[-30,-560],[24,-560],[20,-536]],sd+27,.5);X.fill();
  fillP([[-36,-552],[-30,-582],[-6,-592],[18,-586],[28,-560],[26,-552]],o.capCol||col,sd+28);fillP([[14,-560],[74,-556],[70,-548],[18,-548]],o.capCol||col,sd+29,false)}
 else if(o.hat==='bun'){X.fillStyle=solid?'#0a0a0a':col;rp([[-38,-540],[-34,-566],[0,-574],[24,-560],[20,-544],[-6,-540],[-18,-500],[-36,-506]],sd+30,.5);X.fill();cut(1);X.beginPath();X.arc(-38,-574,20,0,TAU);X.fill();cut(0)}
 else{X.fillStyle=solid?'#0a0a0a':col;rp([[-36,-532],[-32,-562],[2,-570],[26,-560],[22,-548],[-4,-546],[-16,-520],[-30,-512]],sd+31,.5);X.fill()}
 // forreste ben + arm foran kroppen
 leg(o.legF??gH,o.knF??gK,col,40);
 arm(o.armF??(sw*.38),o.elF??.16,col,50);
 X.restore()}

// ---------- kastet skygge for en tegnefunktion (lagt ned bagud på gulvet) ----------
// (castShadow ligger i index.html)

// ---------- rose: blomst i lag, stilk med torne ----------
function rose(cx,cy,s,t,o={}){X.save();X.translate(cx,cy);X.scale(s,s);const off=o.off||0;
 // stilk + torne + blade (sort)
 X.strokeStyle=INK;X.lineWidth=22;X.lineCap='round';X.beginPath();X.moveTo(0,40);X.bezierCurveTo(-30,240,40,420,-6,700);X.stroke();
 [[-14,170,-1],[18,300,1],[-10,440,-1],[10,560,1]].forEach(([x,y,d],i)=>fillP([[x,y-14],[x+d*44,y-2],[x,y+12]],INK,500+i,false,.3));
 [[ -6,250,-1],[12,470,1]].forEach(([x,y,d],i)=>{X.save();X.translate(x,y);X.scale(d,1);X.rotate(-.5);fillP([[0,0],[60,-40],[150,-30],[110,20],[40,24]],INK,510+i,true,.6);X.strokeStyle='#2c2c2c';X.lineWidth=3;X.beginPath();X.moveTo(6,2);X.lineTo(130,-24);X.stroke();X.restore()});
 // bægerblade
 fillP([[-80,20],[-20,0],[0,60],[20,0],[80,20],[30,40],[0,90],[-30,40]],INK,520,false,.5);
 // kronblade: ydre -> indre. off = hvor mange der er faldet af (0..1)
 const P=[[-150,-40,-1.0,0],[150,-40,1.0,1],[-110,-150,-.5,2],[110,-150,.5,3],[0,-30,0,4],[-60,-210,-.2,5],[60,-210,.2,6],[0,-150,0,7]];
 P.forEach(([px,py,ro,i])=>{const fall=cl(off*9-i*.9);if(fall>=1)return;X.save();X.translate(px*.9,py*.9+fall*fall*900);X.rotate(ro*.4+fall*3*(i%2?1:-1));X.globalAlpha=1-fall*.3;
  const w=i<4?150:120,h=i<4?170:150;X.fillStyle=i%2?RED:REDL;cut(1);X.beginPath();X.moveTo(-w*.5,h*.3);X.bezierCurveTo(-w*.62,-h*.2,-w*.3,-h*.62,0,-h*.5);X.bezierCurveTo(w*.3,-h*.62,w*.62,-h*.2,w*.5,h*.3);X.bezierCurveTo(w*.2,h*.5,-w*.2,h*.5,-w*.5,h*.3);X.fill();cut(0);
  X.fillStyle=RED2;X.beginPath();X.moveTo(-w*.4,h*.28);X.bezierCurveTo(-w*.1,h*.05,w*.1,h*.05,w*.4,h*.28);X.bezierCurveTo(w*.2,h*.45,-w*.2,h*.45,-w*.4,h*.28);X.fill();
  X.globalAlpha*=.5;X.fillStyle=HTD;X.beginPath();X.ellipse(-w*.2,0,w*.12,h*.3,.3,0,TAU);X.fill();X.restore()});
 // hjerte-spiral i midten
 if(off<.9){X.strokeStyle=RED2;X.lineWidth=7;X.beginPath();for(let a=0;a<11;a+=.2){const r=4+a*5;X.lineTo(Math.cos(a)*r,-120+Math.sin(a)*r*.7)}X.stroke()}
 X.restore()}

// ---------- gaveæske med rød sløjfe ----------
function giftBox(cx,by,s,o={}){X.save();X.translate(cx,by);X.scale(s,s);const lid=o.lid||0,emp=o.empty||0;
 fillP([[-120,0],[120,0],[120,-200],[-120,-200]],o.col||WP,600+(o.seed||0));X.fillStyle=HT;rp([[40,0],[120,0],[120,-200],[40,-200]],601,.4);X.fill();
 X.fillStyle=RED;X.fillRect(-18,-200,36,200);X.fillStyle=RED2;X.fillRect(8,-200,10,200);
 if(emp>0){X.fillStyle=INK;rp([[-104,-200],[104,-200],[92,-186],[-92,-186]],602,.3);X.fill()}
 X.save();X.translate(-130,-200);X.rotate(-lid*1.9);X.translate(lid*-20,0);
 fillP([[-6,0],[266,0],[266,-46],[-6,-46]],o.col||WP,603+(o.seed||0));X.fillStyle=RED;X.fillRect(112,-46,36,46);
 // sløjfe
 X.fillStyle=RED;cut(1);X.beginPath();X.moveTo(130,-48);X.bezierCurveTo(60,-140,20,-60,124,-46);X.moveTo(130,-48);X.bezierCurveTo(200,-140,240,-60,136,-46);X.fill();cut(0);
 X.fillStyle=RED2;X.beginPath();X.arc(130,-50,14,0,TAU);X.fill();X.restore();X.restore()}

// ---------- sandsæk / mursten til dæmningen ----------
function sack(x,y,w,h,sd){fillP([[x-w/2,y],[x-w/2-4,y-h*.55],[x-w/2+8,y-h],[x+w/2-8,y-h],[x+w/2+4,y-h*.55],[x+w/2,y]],'#cfc6b4',sd);
 X.fillStyle=HT;rp([[x-w/2,y],[x+w/2,y],[x+w/2+4,y-h*.35],[x-w/2-4,y-h*.35]],sd+1,.6);X.fill();
 X.strokeStyle='rgba(30,26,22,.55)';X.lineWidth=3;X.beginPath();X.moveTo(x-w/2+14,y-h*.5);X.lineTo(x+w/2-14,y-h*.5);X.stroke()}

// ---------- vand: mørk flade med creme bølgestreger ----------
function water(y0,t,o={}){const w=o.w||W+120,x0=o.x0??-60;X.fillStyle=o.col||'#121212';X.beginPath();X.moveTo(x0,H+60);X.lineTo(x0,y0);
 for(let x=x0;x<=x0+w;x+=24)X.lineTo(x,y0+Math.sin(x*.012+t*3.4)*(o.amp??14)+Math.sin(x*.031-t*2.1)*5);X.lineTo(x0+w,H+60);X.closePath();X.fill();
 X.strokeStyle=o.line||'rgba(236,228,212,.55)';X.lineCap='round';for(let r=0;r<(o.rows??7);r++){const yy=y0+40+r*r*16+r*30;X.lineWidth=3.2-r*.25;
  for(let x=x0+((r*97+t*60*(r%2?1:-1))%140);x<x0+w;x+=140+r*20){const l=40+r*8;X.beginPath();X.moveTo(x,yy+Math.sin(x*.02+t*3)*4);X.quadraticCurveTo(x+l/2,yy-8,x+l,yy+Math.sin(x*.02+t*3)*4);X.stroke()}}}

// ---------- spiral (psykosen) ----------
function spiral(cx,cy,r,rot,o={}){X.save();X.translate(cx,cy);X.rotate(rot);const arms=o.arms||2;
 for(let a=0;a<arms;a++){X.fillStyle=a%2?INK:CREAM;X.beginPath();for(let q=0;q<=1.001;q+=.01){const an=q*TAU*3.2+a*PI,rr=q*r;X.lineTo(Math.cos(an)*rr,Math.sin(an)*rr)}
  for(let q=1;q>=0;q-=.01){const an=q*TAU*3.2+a*PI+PI*.55,rr=q*r*.94;X.lineTo(Math.cos(an)*rr,Math.sin(an)*rr)}X.closePath();X.fill()}
 X.fillStyle=RED;X.beginPath();X.arc(0,0,r*.07,0,TAU);X.fill();X.restore()}

// ---------- stol (profil) ----------
function chair(x,y,s,dir=1,sd=0){X.save();X.translate(x,y);X.scale(s*dir,s);
 fillP([[-70,-230],[70,-230],[70,-206],[-70,-206]],INK,700+sd);fillP([[-70,-206],[-58,-206],[-58,0],[-70,0]],INK,701+sd,false);fillP([[58,-206],[70,-206],[70,0],[58,0]],INK,702+sd,false);
 fillP([[-74,-480],[-56,-480],[-56,-206],[-74,-206]],INK,703+sd);X.restore()}

// ---------- taleboble ----------
function bubble(cx,cy,w,h,o={}){X.save();X.translate(cx,cy);const d=o.dir||1;X.fillStyle=o.col||WP;cut(1,{b:6,x:6,y:6});
 X.beginPath();X.ellipse(0,0,w/2,h/2,0,0,TAU);X.moveTo(-d*w*.12,h*.42);X.lineTo(-d*w*.34,h*.78);X.lineTo(-d*w*.02,h*.46);X.fill();cut(0);
 if(o.dots){X.fillStyle=INK;[-1,0,1].forEach(i=>{const a=.35+.65*Math.max(0,Math.sin((o.t||0)*9-i*1.2));X.globalAlpha=a;X.beginPath();X.arc(i*w*.16,0,w*.045,0,TAU);X.fill()});X.globalAlpha=1}
 if(o.txt){X.fillStyle=INK;X.font=o.font||'70px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(o.txt,0,4)}X.restore()}

// ---------- hoved i profil (tanker) — stort polygon ----------
const HEADP=[[300,1900],[320,1640],[270,1560],[250,1420],[270,1250],[330,1120],[420,1030],[540,980],[670,975],[790,1010],[880,1080],[930,1170],[945,1270],[935,1340],[990,1440],[1010,1475],[960,1500],[950,1560],[975,1590],[945,1620],[960,1660],[920,1690],[880,1700],[860,1760],[820,1790],[760,1800],[740,1900]];

// ---------- papir med HASTER-stempel ----------
function paperSheet(x,y,ro,s,o={}){X.save();X.translate(x,y);X.rotate(ro);X.scale(s,s);fillP([[-110,-150],[110,-150],[110,150],[-110,150]],WP,800+(o.sd||0),true,.6);
 X.strokeStyle='rgba(40,34,28,.35)';X.lineWidth=5;for(let i=0;i<7;i++){X.beginPath();X.moveTo(-80,-100+i*34);X.lineTo(i===6?10:80,-100+i*34);X.stroke()}
 if(o.stamp){X.save();X.rotate(-.22);X.globalAlpha=o.stamp;X.strokeStyle=RED;X.lineWidth=9;X.strokeRect(-96,-44,192,88);X.fillStyle=RED;X.font='64px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(o.word||'HASTER',0,4);X.restore()}
 X.restore()}

// ---------- ur ----------
function clockFace(cx,cy,r,hA,mA,o={}){X.save();X.translate(cx,cy);X.fillStyle=o.face||WP;cut(1,{b:8,x:8,y:8});X.beginPath();X.arc(0,0,r,0,TAU);X.fill();cut(0);
 X.strokeStyle=INK;X.lineWidth=r*.06;X.beginPath();X.arc(0,0,r*.97,0,TAU);X.stroke();
 for(let i=0;i<12;i++){const a=i/12*TAU;X.lineWidth=i%3?r*.02:r*.045;X.beginPath();X.moveTo(Math.cos(a)*r*.78,Math.sin(a)*r*.78);X.lineTo(Math.cos(a)*r*.9,Math.sin(a)*r*.9);X.stroke()}
 X.lineCap='round';X.strokeStyle=INK;X.lineWidth=r*.06;X.beginPath();X.moveTo(0,0);X.lineTo(Math.sin(hA)*r*.5,-Math.cos(hA)*r*.5);X.stroke();
 X.lineWidth=r*.035;X.beginPath();X.moveTo(0,0);X.lineTo(Math.sin(mA)*r*.78,-Math.cos(mA)*r*.78);X.stroke();
 X.fillStyle=RED;X.beginPath();X.arc(0,0,r*.06,0,TAU);X.fill();X.restore()}

// ---------- telefon (forfra) med chat ----------
function phone(cx,cy,s,o={}){X.save();X.translate(cx,cy);X.scale(s,s);
 fillP([[-200,-400],[200,-400],[200,400],[-200,400]],INK,900,true,.4);
 X.fillStyle='#1d1d1d';X.beginPath();X.roundRect(-182,-372,364,744,26);X.fill();
 // skærm-lys
 const g=X.createLinearGradient(0,-372,0,372);g.addColorStop(0,'#efe8da');g.addColorStop(1,'#d8cfbe');X.fillStyle=g;X.beginPath();X.roundRect(-176,-366,352,732,22);X.fill();
 X.fillStyle=INK;X.font='34px Anton';X.textAlign='center';X.fillText(o.clock||'03:12',0,-318);X.fillStyle='rgba(20,20,20,.18)';X.fillRect(-176,-296,352,3);
 X.fillStyle=INK;X.font='italic 30px Play';X.fillText(o.name||'♥',0,-262);
 (o.msgs||[]).forEach(([txt,side,k],i)=>{if(k<=0)return;const y=-190+i*118,w=Math.min(300,40+txt.length*21),x=side>0?166-w:-166,sc=backO(cl(k*1.4),1.6);
  X.save();X.translate(x+w/2,y+40);X.scale(sc,sc);X.translate(-(x+w/2),-(y+40));X.fillStyle=side>0?RED:INK;X.beginPath();X.roundRect(x,y,w,82,30);X.fill();
  X.fillStyle=WP;X.font='38px Anton';X.textAlign='left';X.textBaseline='middle';X.fillText(txt,x+22,y+43);X.restore()});
 if(o.typing){const y=-190+(o.msgs||[]).filter(m=>m[2]>0).length*118;X.fillStyle=INK;X.beginPath();X.roundRect(-166,y,130,74,30);X.fill();X.fillStyle=WP;[-1,0,1].forEach(i=>{X.globalAlpha=.4+.6*Math.max(0,Math.sin(o.typing*10-i*1.3));X.beginPath();X.arc(-101+i*28,y+37,9,0,TAU);X.fill()});X.globalAlpha=1}
 X.restore()}

// ---------- flaske med brev ----------
function bottle(cx,cy,s,ro,o={}){X.save();X.translate(cx,cy);X.rotate(ro);X.scale(s,s);
 X.fillStyle='rgba(206,198,182,.92)';cut(1,{b:6,x:5,y:6});X.beginPath();X.moveTo(-60,140);X.lineTo(-60,-40);X.quadraticCurveTo(-60,-90,-22,-110);X.lineTo(-22,-170);X.lineTo(22,-170);X.lineTo(22,-110);X.quadraticCurveTo(60,-90,60,-40);X.lineTo(60,140);X.quadraticCurveTo(60,160,40,160);X.lineTo(-40,160);X.quadraticCurveTo(-60,160,-60,140);X.fill();cut(0);
 X.fillStyle=HTL;X.fillRect(20,-60,34,200);X.fillStyle='rgba(255,255,255,.55)';X.fillRect(-46,-40,10,160);
 // rullet brev med rødt bånd
 X.fillStyle=WP;X.fillRect(-26,-50,52,170);X.strokeStyle='rgba(40,34,28,.4)';X.lineWidth=3;X.beginPath();X.moveTo(-26,-50);X.lineTo(-26,120);X.stroke();X.fillStyle=RED;X.fillRect(-28,20,56,16);
 // prop + rødt segl
 X.fillStyle='#6b5a45';X.fillRect(-20,-196,40,30);X.fillStyle=RED;X.beginPath();X.arc(0,-196,26,PI,TAU);X.fill();X.restore()}

// ---------- flip-tæller ----------
function flipNum(cx,cy,s,str,k){X.save();X.translate(cx,cy);X.scale(s,s);[...str].forEach((ch,i)=>{const x=(i-(str.length-1)/2)*250;
 fillP([[x-115,-170],[x+115,-170],[x+115,170],[x-115,170]],INK,950+i,true,.5);X.fillStyle=WP;X.font='300px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(ch,x,14);
 X.fillStyle='rgba(0,0,0,.6)';X.fillRect(x-115,-3,230,6);
 if(k<1&&i===str.length-1){X.save();X.beginPath();X.rect(x-115,-170,230,170);X.clip();X.fillStyle='rgba(14,14,14,'+(1-k)+')';X.fillRect(x-115,-170,230,170*(1-k));X.restore()}});X.restore()}

// ---------- vejviser ----------
function signpost(cx,gy,s,t,spin){X.save();X.translate(cx,gy);X.scale(s,s);fillP([[-14,0],[14,0],[12,-620],[-12,-620]],INK,960);
 [['HJEM',-560,1],['VÆK',-470,-1],['?',-380,1]].forEach(([txt,y,d],i)=>{X.save();X.translate(0,y);X.scale(Math.cos(spin*(1+i*.4)+i)*d||.01,1);
  fillP([[0,-34],[230,-34],[270,0],[230,34],[0,34]],i===2?RED:WP,961+i);X.fillStyle=i===2?WP:INK;X.font='52px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(txt,125,3);X.restore()});X.restore()}

// ---------- tog (profil) ----------
function train(x,gy,s){X.save();X.translate(x,gy);X.scale(s,s);
 for(let c=0;c<3;c++){const cx=-c*560;fillP([[cx-260,-40],[cx+260,-40],[cx+260,-330],[cx-260,-330]],INK,970+c);
  X.fillStyle=WP;for(let i=0;i<4;i++)X.fillRect(cx-220+i*120,-280,80,90);X.fillStyle=RED;X.fillRect(cx-260,-150,520,14);
  X.fillStyle='#070707';[-170,170].forEach(wx=>{X.beginPath();X.arc(cx+wx,-36,34,0,TAU);X.fill()})}
 fillP([[260,-40],[360,-40],[380,-200],[330,-300],[260,-330]],INK,980);X.fillStyle=WP;X.fillRect(290,-260,40,60);X.restore()}

// ---------- kort (papir med folder, rute) ----------
function mapPaper(cx,cy,w,h,k,o={}){X.save();X.translate(cx,cy);
 fillP([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],WP,990,true,.8);
 for(let i=1;i<4;i++){X.fillStyle=i%2?'rgba(0,0,0,.07)':'rgba(255,255,255,.25)';X.fillRect(-w/2+i*w/4-w/8,-h/2,w/8,h)}
 X.strokeStyle='rgba(40,34,28,.35)';X.lineWidth=2;for(let i=0;i<7;i++){X.beginPath();X.moveTo(-w/2,-h/2+i*h/7+20);X.bezierCurveTo(-w/4,-h/2+i*h/7-30,w/4,-h/2+i*h/7+60,w/2,-h/2+i*h/7+10);X.stroke()}
 // skov-symboler + sø
 X.fillStyle='rgba(20,20,20,.75)';[[-.3,-.3],[-.22,-.25],[-.34,-.18],[.2,.2],[.28,.26],[.16,.3],[.3,.12]].forEach(([a,b])=>{const x=a*w,y=b*h;X.beginPath();X.moveTo(x,y-26);X.lineTo(x+16,y+8);X.lineTo(x-16,y+8);X.fill()});
 X.fillStyle=HTD;X.beginPath();X.ellipse(.22*w,-.28*h,70,40,.3,0,TAU);X.fill();
 // rute (stiplet rød) tegnes frem med k
 const pts=o.route||[[-.38,.38],[-.2,.25],[-.05,.3],[.05,.1],[-.08,-.05],[.05,-.2],[.25,-.12]];const P=pts.map(([a,b])=>[a*w,b*h]);
 X.strokeStyle=RED;X.lineWidth=10;X.setLineDash([26,18]);X.lineCap='round';let tot=0;const L=[];for(let i=1;i<P.length;i++){const d=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);L.push(d);tot+=d}
 let rem=tot*k;X.beginPath();X.moveTo(P[0][0],P[0][1]);let end=P[0];for(let i=1;i<P.length&&rem>0;i++){const q=Math.min(1,rem/L[i-1]);end=[P[i-1][0]+(P[i][0]-P[i-1][0])*q,P[i-1][1]+(P[i][1]-P[i-1][1])*q];X.lineTo(end[0],end[1]);rem-=L[i-1]}X.stroke();X.setLineDash([]);
 // DU ER HER
 X.fillStyle=RED;X.beginPath();X.arc(P[0][0],P[0][1],18,0,TAU);X.fill();X.fillStyle=INK;X.font='40px Anton';X.textAlign='left';X.fillText('DU ER HER',P[0][0]+28,P[0][1]+14);
 if(k>=1){const [ex,ey]=P[P.length-1];X.strokeStyle=RED;X.lineWidth=12;X.beginPath();X.moveTo(ex-26,ey-26);X.lineTo(ex+26,ey+26);X.moveTo(ex+26,ey-26);X.lineTo(ex-26,ey+26);X.stroke()}
 X.restore();return end}

// ---------- hånd med pen (forfra-ish, fra højre) ----------
function penHand(px,py,s){X.save();X.translate(px,py);X.scale(s,s);X.rotate(-.5);
 fillP([[-8,0],[8,0],[14,-220],[-14,-220]],RED,995,true,.3);X.fillStyle=INK;X.beginPath();X.moveTo(-8,0);X.lineTo(0,26);X.lineTo(8,0);X.fill();
 fillP([[-40,-150],[50,-160],[70,-240],[60,-330],[-70,-330],[-80,-230]],INK,996);fillP([[-70,-330],[60,-330],[70,-640],[-80,-640]],INK,997);
 X.strokeStyle='#2a2a2a';X.lineWidth=3;X.beginPath();X.moveTo(-30,-200);X.lineTo(40,-205);X.stroke();X.restore()}

// ---------- gran (papirklip, folder op) ----------
function pine(x,gy,h,k,sd,col=INK){if(k<=0)return;X.save();X.translate(x,gy);X.scale(1,Math.max(.02,k));
 fillP([[-8,0],[8,0],[8,-h*.18],[-8,-h*.18]],col,sd,false,.3);
 for(let i=0;i<4;i++){const y0=-h*.12-i*h*.22,w=h*(.34-i*.07);fillP([[-w,y0],[w,y0],[0,y0-h*.36]],col,sd+i+1,true,.8)}X.restore()}

// ---------- telt ----------
function tent(x,gy,s,k,glow){X.save();X.translate(x,gy);X.scale(s,s*Math.max(.02,k));
 fillP([[-200,0],[0,-260],[200,0]],INK,1010);fillP([[-40,0],[0,-200],[40,0]],glow>0?'rgb('+Math.round(lerp(30,240,glow))+','+Math.round(lerp(30,190,glow))+','+Math.round(lerp(30,120,glow))+')':'#262626',1011,false);
 X.strokeStyle=INK;X.lineWidth=6;X.beginPath();X.moveTo(0,-260);X.lineTo(-20,-300);X.stroke();fillP([[-20,-300],[30,-290],[-20,-278]],RED,1012,false,.3);X.restore()}

// ---------- lejrbål ----------
function campfire(x,gy,s,t){X.save();X.translate(x,gy);X.scale(s,s);
 const g=X.createRadialGradient(0,-40,10,0,-40,520);g.addColorStop(0,'rgba(255,190,110,.55)');g.addColorStop(.4,'rgba(230,120,60,.18)');g.addColorStop(1,'rgba(230,120,60,0)');X.fillStyle=g;X.globalCompositeOperation='screen';X.fillRect(-560,-560,1120,700);X.globalCompositeOperation='source-over';
 fillP([[-90,-6],[90,-30],[94,-12],[-86,12]],INK,1020,false,.4);fillP([[-90,-30],[90,-6],[86,12],[-94,-12]],'#1c1c1c',1021,false,.4);
 const f=Math.floor(t*15);for(let i=0;i<3;i++){const r=R(f*13+i*7);const hh=150-i*36+r()*40,ww=70-i*16;X.fillStyle=[RED,'#f08a3c','#f6d08a'][i];
  X.beginPath();X.moveTo(-ww,-8);X.quadraticCurveTo(-ww*1.1,-hh*.5,(r()-.5)*30,-hh);X.quadraticCurveTo(ww*.6,-hh*.55,ww,-8);X.closePath();X.fill()}
 X.fillStyle='#f6d08a';for(let i=0;i<6;i++){const r=R(i*91+3),age=((t*.8)+r())%1;X.globalAlpha=1-age;X.beginPath();X.arc((r()-.5)*120+Math.sin(age*6+i)*20,-120-age*360,5*(1-age)+2,0,TAU);X.fill()}X.globalAlpha=1;X.restore()}

// ---------- rygsæk med navn ----------
function backpack(x,gy,s){X.save();X.translate(x,gy);X.scale(s,s);fillP([[-80,0],[80,0],[90,-200],[60,-240],[-60,-240],[-90,-200]],RED,1030);
 fillP([[-60,-110],[60,-110],[60,-20],[-60,-20]],RED2,1031,false,.4);X.fillStyle=WP;X.font='30px Anton';X.textAlign='center';X.fillText('SPEJDER',0,-160);X.fillText('SPORT',0,-128);
 X.strokeStyle=INK;X.lineWidth=10;X.beginPath();X.moveTo(-40,-240);X.quadraticCurveTo(0,-290,40,-240);X.stroke();X.restore()}

// ---------- boksehandske (profil, slår mod højre). Origo = knoernes midte ----------
function glove(cx,cy,s,ro){X.save();X.translate(cx,cy);X.rotate(ro);X.scale(s,s);
 // manchet: mørkerød med snøre, creme-kant mod næven
 fillP([[-330,-74],[-160,-92],[-160,92],[-330,74]],RED2,1042,true,.5);
 X.strokeStyle=WP;X.lineWidth=6;X.lineCap='round';for(let i=0;i<3;i++){const x=-300+i*42;X.beginPath();X.moveTo(x,-60);X.lineTo(x+30,-14);X.moveTo(x+30,-60);X.lineTo(x,-14);X.stroke()}
 // næven: stor rund front, højere end manchetten
 const fist=()=>{X.beginPath();X.moveTo(-175,-104);X.bezierCurveTo(-130,-176,60,-196,150,-146);X.bezierCurveTo(224,-104,246,4,214,82);X.bezierCurveTo(184,152,60,170,-40,156);X.bezierCurveTo(-110,148,-162,126,-175,104);X.closePath()};
 X.fillStyle=RED;cut(1,{b:10,x:8,y:10});fist();X.fill();cut(0);
 X.save();fist();X.clip();X.fillStyle=RED2;X.beginPath();X.moveTo(-180,96);X.bezierCurveTo(-60,128,80,124,240,60);X.lineTo(240,220);X.lineTo(-180,220);X.fill();X.globalAlpha=.4;X.fillStyle=HTD;X.fillRect(-180,70,440,150);X.restore();
 // tommelfingeren: lap langs oversiden, spids krummer ned foran; søm på undersiden
 const th=()=>{X.beginPath();X.moveTo(-160,-100);X.bezierCurveTo(-110,-196,70,-214,152,-158);X.bezierCurveTo(196,-128,186,-78,140,-70);X.bezierCurveTo(70,-60,-50,-56,-160,-34);X.closePath()};
 X.fillStyle=RED;cut(1,{b:6,x:4,y:7});th();X.fill();cut(0);
 X.strokeStyle=RED2;X.lineWidth=8;X.lineJoin='round';X.lineCap='round';X.beginPath();X.moveTo(152,-158);X.bezierCurveTo(196,-128,186,-78,140,-70);X.bezierCurveTo(70,-60,-50,-56,-160,-34);X.stroke();
 X.lineWidth=5;X.setLineDash([9,11]);X.beginPath();X.moveTo(-140,-50);X.bezierCurveTo(-40,-70,60,-76,128,-84);X.stroke();X.setLineDash([]);
 // creme kant mellem manchet og næve
 fillP([[-192,-100],[-160,-108],[-160,110],[-192,100]],WP,1043,false);
 X.fillStyle='rgba(255,250,240,.35)';X.beginPath();X.ellipse(20,-168,70,12,-.08,0,TAU);X.fill();X.restore()}
