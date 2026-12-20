// TATOVERING – kroppen: ryg (B) og forside (F) som verdener i verdens-koordinater (rygsøjle/brystben x=0).
// Formen og lyset bages én gang i et halvt-opløst billede; porerne lægges på i fuld opløsning pr. frame.
const SKIN='#b27b57';
function bodyPts(hw,y0,y1,top,n=60){const R=[],Lf=[];for(let i=0;i<=n;i++){const y=y1+(y0-y1)*i/n;R.push([hw(y),y]);}
 for(let i=n;i>=0;i--){const y=y1+(y0-y1)*i/n;Lf.push([-hw(y),y])}return R.concat(top,Lf)}
const ip=(y,K)=>{if(y>=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(y>=K[i][0]){const[a,va]=K[i-1],[b,vb]=K[i],u=(y-a)/(b-a),e=u*u*(3-2*u);return va+(vb-va)*e}return K[K.length-1][1]};
const HW_B=y=>ip(y,[[1400,660],[300,650],[0,615],[-300,602],[-1200,660],[-2000,722],[-2500,762],[-2800,776]]);
const HW_F=y=>ip(y,[[1400,660],[700,640],[500,604],[0,612],[-500,662],[-1000,722],[-1400,770],[-1500,776]]);
const WORLDS={
 B:{hw:HW_B,top:-2800,neck:[[700,-2960],[480,-3030],[300,-3120],[205,-3260],[192,-4200]],bot:1400,band:40,box:[-1000,-4300,2000,5800]},
 F:{hw:HW_F,top:-1500,neck:[[700,-1650],[470,-1725],[300,-1800],[215,-1930],[205,-2700]],bot:1400,band:700,box:[-1100,-2800,2200,4300]}};
function silPts(Wd){const top=[...Wd.neck,...Wd.neck.slice().reverse().map(([x,y])=>[-x,y])];
 const R=[],Lf=[],n=70;for(let i=0;i<=n;i++){const y=Wd.bot+(Wd.top-Wd.bot)*i/n;R.push([Wd.hw(y),y])}
 for(let i=n;i>=0;i--){const y=Wd.bot+(Wd.top-Wd.bot)*i/n;Lf.push([-Wd.hw(y),y])}return R.concat(Wd.neck,Wd.neck.slice().reverse().map(([x,y])=>[-x,y]),Lf)}
function armPts(side,W0){const s=side;return W0==='B'?[[s*790,-2830],[s*905,-2700],[s*960,-2100],[s*950,-1300],[s*900,-600],[s*800,-600],[s*780,-1400],[s*770,-2300]]:[[s*790,-1520],[s*905,-1400],[s*965,-800],[s*955,-100],[s*905,500],[s*800,500],[s*780,-200],[s*770,-1000]]}
function tracePts(x,p){x.beginPath();p.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));x.closePath()}
function soft(x,d,w,col,bl,k){x.save();x.filter=`blur(${bl*k}px)`;x.lineWidth=w;x.strokeStyle=col;x.lineCap='round';x.stroke(typeof d==='string'?new Path2D(d):d);x.restore()}
function blob(x,cx,cy,rx,ry,col,a=1,rot=0){x.save();x.translate(cx,cy);x.rotate(rot);x.scale(1,ry/rx);const g=x.createRadialGradient(0,0,0,0,0,rx);g.addColorStop(0,col.replace('A',a));g.addColorStop(1,col.replace('A',0));x.fillStyle=g;x.beginPath();x.arc(0,0,rx,0,6.29);x.fill();x.restore()}
const DK='rgba(70,32,14,A)',LT_='rgba(255,224,196,A)';
function bakeBody(id,na){const Wd=WORLDS[id],[bx,by,bw,bh]=Wd.box,k=.5,c=FIN.mk(Math.round(bw*k),Math.round(bh*k)),x=c.getContext('2d');
 x.setTransform(k,0,0,k,-bx*k,-by*k);const sil=silPts(Wd);Wd.sil=sil;
 // arme bagved (lidt mørkere), med skygge-spalte mod kroppen
 if(!na)for(const s of[-1,1]){const ap=new Path2D(CR(armPts(s,id),1));x.fillStyle='#98633f';x.fill(ap);x.save();x.clip(ap);blob(x,s*860,id==='B'?-2200:-900,180,700,LT_,.22);blob(x,s*940,id==='B'?-1400:-200,120,700,DK,.35);x.restore()}
 // krop
 const SP=new Path2D(CR(sil,1));Wd.path=SP;x.fillStyle=SKIN;x.fill(SP);x.save();x.clip(SP);
 // hoved (ryg: baghoved med kort hår / forside: hage-skygge)
 if(id==='B'){x.fillStyle='#1b1411';x.beginPath();x.ellipse(0,-3720,330,420,0,0,6.29);x.fill();blob(x,-90,-3820,220,260,'rgba(90,70,60,A)',.4);blob(x,0,-3330,260,120,DK,.55)}
 else{blob(x,0,-2430,330,190,DK,.75);blob(x,0,-2600,420,260,'rgba(40,18,8,A)',.9)}
 // kant-skygge (kroppen runder væk)
 soft(x,SP,340,'rgba(60,26,10,.55)',70,k);soft(x,SP,90,'rgba(40,16,6,.55)',30,k);
 // lys fra venstre lampe
 const g=x.createLinearGradient(-700,0,700,0);g.addColorStop(0,'rgba(255,220,190,.16)');g.addColorStop(.45,'rgba(255,220,190,.04)');g.addColorStop(1,'rgba(40,16,6,.16)');x.fillStyle=g;x.fillRect(bx,by,bw,bh);
 if(id==='B'){
  // rygsøjle-rende + rygstrækker-muskler
  let gg=x.createLinearGradient(-230,0,230,0);gg.addColorStop(0,'rgba(0,0,0,0)');gg.addColorStop(.30,'rgba(255,225,195,.10)');gg.addColorStop(.47,'rgba(70,30,12,.24)');gg.addColorStop(.5,'rgba(70,30,12,.30)');gg.addColorStop(.53,'rgba(70,30,12,.24)');gg.addColorStop(.70,'rgba(255,225,195,.10)');gg.addColorStop(1,'rgba(0,0,0,0)');
  x.fillStyle=gg;x.fillRect(-230,-2960,460,3000);
  for(let y=-2850;y<-100;y+=125)blob(x,0,y,22,12,DK,.18);
  // lændegruber
  blob(x,-130,-150,60,40,DK,.32);blob(x,130,-150,60,40,DK,.32);blob(x,0,-60,260,90,LT_,.06);
  // skulderblade
  for(const s of[-1,1]){soft(x,CR([[s*150,-2640],[s*175,-2380],[s*230,-2120],[s*320,-1960]],0),60,'rgba(70,30,12,.30)',26,k);blob(x,s*400,-2330,230,300,LT_,.13,-.2*s);blob(x,s*470,-2000,230,140,DK,.16);
   soft(x,CR([[s*330,-2700],[s*520,-2600],[s*700,-2560]],0),46,'rgba(70,30,12,.22)',24,k);blob(x,s*560,-2780,230,120,LT_,.16)}
  // trapez + nakke
  blob(x,0,-2980,330,170,LT_,.12);blob(x,0,-3160,180,240,DK,.18);
  // latissimus
  for(const s of[-1,1]){soft(x,CR([[s*560,-2350],[s*520,-1600],[s*430,-900]],0),70,'rgba(70,30,12,.18)',40,k);blob(x,s*520,-1250,160,700,LT_,.07)}
 }else{
  // kraveben
  for(const s of[-1,1]){const cb=CR([[s*60,-1655],[s*250,-1640],[s*470,-1690],[s*640,-1660]],0);soft(x,cb,40,'rgba(255,228,200,.30)',12,k);soft(x,CR([[s*80,-1610],[s*260,-1595],[s*470,-1640],[s*640,-1610]],0),44,'rgba(70,30,12,.28)',22,k)}
  blob(x,0,-1660,70,50,DK,.45);
  // bryst
  for(const s of[-1,1]){blob(x,s*330,-1180,330,250,LT_,.10);soft(x,CR([[s*60,-900],[s*260,-860],[s*480,-930],[s*640,-1120]],0),70,'rgba(70,30,12,.40)',30,k);soft(x,CR([[s*60,-950],[s*260,-910],[s*480,-980]],0),30,'rgba(255,226,198,.12)',16,k);
   // skulder/deltoid
   blob(x,s*690,-1400,170,230,LT_,.12);soft(x,CR([[s*620,-1560],[s*640,-1300],[s*700,-1100]],0),40,'rgba(70,30,12,.24)',22,k)}
  // brystben-rende
  soft(x,SEG(0,-1600,0,-900),40,'rgba(70,30,12,.22)',22,k);
  // mavemuskler
  soft(x,SEG(0,-820,0,380),34,'rgba(70,30,12,.28)',16,k);
  for(const[y,w]of[[-560,240],[-260,250],[40,245]]){soft(x,QS(-w,y+18,0,y-12,w,y+18),26,'rgba(70,30,12,.26)',14,k)}
  for(const s of[-1,1]){for(const[y0,y1]of[[-800,-560],[-540,-260],[-240,40],[60,330]]){blob(x,s*125,(y0+y1)/2,105,(y1-y0)*.42,LT_,.10)}
   soft(x,CR([[s*260,-700],[s*275,-300],[s*285,100],[s*230,420]],0),40,'rgba(70,30,12,.20)',22,k);soft(x,CR([[s*560,-560],[s*470,-120],[s*390,420],[s*230,650]],0),60,'rgba(70,30,12,.22)',30,k);
   for(let i=0;i<3;i++)soft(x,SEG(s*560,-760+i*130,s*430,-690+i*140),22,'rgba(70,30,12,.13)',12,k)}
  blob(x,0,420,24,30,'rgba(40,16,6,A)',.85);blob(x,0,410,40,44,DK,.3);
 }
 x.restore();
 // linning (bukser / boxershorts-elastik)
 const by0=Wd.band;x.save();x.clip(SP);x.fillStyle='#1c1d22';x.fillRect(-900,by0,1800,1500);x.fillStyle='#2b2d34';x.fillRect(-900,by0,1800,120);
 x.strokeStyle='rgba(255,255,255,.06)';x.lineWidth=3;for(let i=-900;i<900;i+=14){x.beginPath();x.moveTo(i,by0+6);x.lineTo(i,by0+114);x.stroke()}
 x.fillStyle='rgba(235,235,240,.75)';x.fillRect(-900,by0+50,1800,8);let gg2=x.createLinearGradient(0,by0-20,0,by0+40);gg2.addColorStop(0,'rgba(0,0,0,0)');gg2.addColorStop(1,'rgba(0,0,0,.4)');x.fillStyle=gg2;x.fillRect(-900,by0-20,1800,40);
 x.restore();
 if(na)Wd.imgNA=c;else Wd.img=c;Wd.k=k}
