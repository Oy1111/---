// scener.js – tidslinjen for "Postkort": kamera-rejsen over kortet, postkort der lander på ordene, rute med fly, knappenåle og tusch.
// Postkort og tegninger placeres i skærm-koordinater på det tidspunkt, de lander (kameraet regnes om til kortets verden én gang).
let Tm={},SHK=[],KEYS=[],FLASH=[],CARDS=[],ROUTES=[],PINS=[],DOODLES=[],SPARK=[];
function wt(li,w,occ=0){const L=LINES[li];let n=0;for(const x of L.w){if(norm(x[0])===w){if(n===occ)return x[1];n++}}throw new Error('ord mangler: '+li+' '+w)}
// ---------- kamera ----------
// [tid, længde, bredde, zoom (skærm-px pr. verdens-enhed), rotation]
let CK=[];const FY=1100;
function ckBuild(){const T=Tm;CK=[
 [0,12.0,55.2,2.6,0],[2.7,12.25,55.02,2.72,.004],[3.15,13.5,54.62,2.62,-.01],[5.35,13.3,54.75,2.55,-.006],
 [7.72,12.5,55.05,2.6,0],[8.16,-43.5,-23.75,2.15,.01],[8.74,-43.35,-23.55,2.22,.012],
 [9.32,-87.7,41.25,2.2,-.012],[11.28,-87.5,41.1,2.28,-.006],
 [11.95,-82.2,22.75,2.25,-.01],[14.02,-82.0,22.6,2.32,-.004],
 [14.62,-60.3,-3.5,2.2,.012],[16.72,-60.1,-3.65,2.3,.006],
 [17.32,-117.9,33.55,2.25,-.008],[19.9,-117.8,33.45,2.38,-.004],[21.72,-117.2,33.55,2.3,0],
 [22.42,-74.3,40.35,2.25,.01],[25.45,-74.2,40.25,2.4,.004],
 [27.15,-37.5,22.0,.235,0],[33.35,-36.0,24.0,.25,.02],
 [34.36,-35.0,38.2,1.95,-.012],[36.48,-34.8,38.1,2.05,-.004],
 [37.36,12.4,55.42,2.35,.008],[38.5,12.42,55.45,2.48,.004],[43.25,10.4,55.2,3.0,-.006],
 [46.5,10.38,55.18,3.04,.004],[49.25,10.4,55.2,3.0,-.004],[53.66,10.42,55.2,3.02,0],[54.46,12.0,55.2,2.6,0],[60,12.0,55.2,2.6,0]].map(k=>{const p=P(k[1],k[2]);return[k[0],p[0],p[1],k[3],k[4]]})}
function camAt(t){let i=0;while(i<CK.length-2&&t>=CK[i+1][0])i++;const a=CK[i],b=CK[i+1];const u=eio(lin(t,a[0],b[0]));
 const x=lerp(a[1],b[1],u),y=lerp(a[2],b[2],u);let z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),u));const d=Math.hypot(b[1]-a[1],b[2]-a[2]),zm=Math.min(a[3],b[3]);
 const dip=Math.sin(PI*u)*Math.min(5,d*zm/1500);z/=1+dip*.85;
 // langsom drift (hele omgange over videoen, så loopet passer)
 const q=t/TOTAL*TAU;return{x:x+Math.sin(q*3)*9/z,y:y+Math.cos(q*2)*7/z,z,r:lerp(a[4],b[4],u)+Math.sin(q*2)*.004}}
// skærm-punkt (på tidspunkt t) -> kortets verden
function s2w(t,sx,sy){const c=camAt(t),dx=(sx-540)/c.z,dy=(sy-FY)/c.z,ca=Math.cos(-c.r),sa=Math.sin(-c.r);return[c.x+dx*ca-dy*sa,c.y+dx*sa+dy*ca,c.z]}
// ---------- bygning af scenerne ----------
function card(o){const [x,y,z]=s2w(o.at??o.t,o.sx,o.sy);const c=Object.assign({x,y,zs:z,w:o.ws/z,rot:0,from:'top',fx:[]},o);CARDS.push(c);SHK.push([o.t,o.shk??7]);return c}
function doodle(t0,t1,sx,sy,fn,at){const [x,y,z]=s2w(at??t0,sx,sy);DOODLES.push({t0,t1,x,y,z,fn})}
function pinAt(t,x,y,s=1,col=RED){PINS.push({t,x,y,s,col});SHK.push([t,5])}
function route(t0,t1,A,B,bend=.18){ROUTES.push({t0,t1,A,B,bend})}
const W2=(k)=>CITIES[k].w;
function buildScenes(){
 const T=Tm;Object.assign(T,{sagde:wt(0,'sagde'),hey:[0,1,2,3].map(k=>wt(0,'hey',k)),her1:wt(0,'her'),jeg:wt(1,'jeg'),vent:[0,1,2].map(k=>wt(1,'vent',k)),mer:wt(1,"mer'"),
  champ:wt(2,'champagne'),to:wt(2,'to'),bil:wt(2,'billetter'),rio:wt(2,'rio'),chi:wt(3,'chicago'),pan:wt(3,'pandekager'),sir:wt(3,'sirup'),lag:wt(4,'lagner'),duf:wt(4,'duften'),cub:wt(4,'cubaner'),
  tuk:wt(5,'tukaner'),ja:wt(5,'ja'),aner:wt(5,'aner'),bli:wt(6,'blitzen'),kam:wt(6,'kamera'),bla:wt(6,'blænder'),mig:wt(6,'mig'),haand:wt(7,'hånd'),denne:wt(7,'denne'),vej:wt(7,'vej'),
  yeah:wt(8,'yeah'),pige:wt(8,'pige'),hor:wt(8,"hør'"),gaa:wt(9,'gå'),ste:wt(9,'steder'),pige2:wt(10,'pige'),hor2:wt(10,'hør'),blive:wt(11,'blive'),her2:wt(11,'her'),
  du13:wt(12,'du'),halv1:wt(12,'halvdelen'),kong1:wt(12,'kongerige'),alt1:wt(13,'alting'),ing1:wt(13,'ingenting'),du15:wt(14,'du'),halv2:wt(14,'halvdelen'),kong2:wt(14,'kongerige'),alt2:wt(15,'alting'),ing2:wt(15,'ingenting')});
 ckBuild();const WIND=T.ing2;
 // --- København: Nyhavn, HEY, "turen starter her"
 card({img:'nyhavn',t:T.sagde,sx:470,sy:1320,ws:680,rot:-.05,cap:'KØBENHAVN · NYHAVN',st:['nyhavn','DANMARK','8 KR'],pm:'KØBENHAVN'});
 T.hey.forEach((t,k)=>{const P0=[[235,800,-.2],[855,770,.16],[205,1660,.12],[880,1650,-.12]][k];SHK.push([t,4]);doodle(t,k>1?T.vent[0]-.12:T.mer+.1+k*.05,P0[0],P0[1],(u,tt)=>heyBubble(u,P0[2],k),T.sagde)});
 {const c=W2('cph');pinAt(T.her1,c[0],c[1],1.2);PINS[PINS.length-1].until=T.champ-.5;DOODLES.push({t0:T.her1,t1:T.champ-.5,x:c[0],y:c[1],z:2.65,fn:(u)=>{markerPath(circlePts(70,52,1.15,60,7),eo(u/.3),9);u>.1&&markerText('HER',95,-60,64,RED,eo((u-.1)/.2),-.12)}})}
 // --- vent: afgangstavle og vækkeur, FORSINKET
 const afg=card({img:'afgang',t:T.jeg+.06,sx:740,sy:1150,ws:600,rot:.06,cap:'KASTRUP LUFTHAVN',from:'right'});
 afg.fx.push((t,w,h)=>{rubber(w*.085,'FORSINKET',eo(lin(t,T.mer-.06,T.mer+.04))*(t>T.mer-.06),-.18+(1-eo(lin(t,T.mer-.06,T.mer+.08)))*.3);});SHK.push([T.mer,9]);
 const ur=card({img:'vaekkeur',t:T.vent[0],sx:330,sy:1520,ws:500,rot:-.09,cap:'VENT … VENT … VENT',from:'left'});
 ur.wob=T.vent;
 // --- champagne og to billetter
 const ch=card({img:'champagne',t:T.champ,sx:560,sy:1150,ws:680,rot:.045,cap:'SKÅL!',st:['champagne','FRANCE','2 €'],pm:'REIMS'});
 ch.fx.push((t,w,h)=>{for(let k=0;k<5;k++){const tt=T.champ+k*.07,u=lin(t,tt,tt+.5);if(u>0&&u<1)glint((k%2?.18:-.22)*w+k*12,-h*.2+k*18-u*40,w*.12*Math.sin(PI*u),1)}});
 card({img:'boardingkort',t:T.to,sx:320,sy:1530,ws:470,rot:-.14,cap:'CPH → RIO',from:'left'});
 card({img:'boardingkort',t:T.bil,sx:770,sy:1580,ws:470,rot:.11,cap:'CPH → RIO',from:'right'});
 route(7.72,8.16,W2('cph'),W2('rio'),-.16);
 // --- Rio
 card({img:'rio',t:T.rio,sx:530,sy:1180,ws:720,rot:-.05,cap:'RIO DE JANEIRO',st:['rio','BRASIL','5 R$'],pm:'RIO DE JANEIRO',shk:10});
 route(8.74,9.32,W2('rio'),W2('chi'),.2);
 // --- Chicago: tog, pandekager med sirup, lagner
 card({img:'chicago',t:T.chi,sx:560,sy:1060,ws:690,rot:.05,cap:'CHICAGO',st:['chicago','USA','49¢'],pm:'CHICAGO ILL.'});
 const pk=card({img:'pandekager',t:T.pan,sx:360,sy:1500,ws:540,rot:-.07,cap:'GOD MORGEN',from:'left'});
 pk.fx.push((t,w,h)=>syrup(t,T.sir,w,h));SHK.push([T.sir,5]);
 route(11.28,11.95,W2('chi'),W2('hav'),.22);
 card({img:'lagner',t:T.lag,sx:560,sy:1110,ws:660,rot:.05,cap:'HOTEL NACIONAL · VÆRELSE 412',st:['havana','CUBA','10 ¢'],pm:'LA HABANA'});
 // --- Havana: bil og cigarer med røg
 card({img:'havana',t:T.duf,sx:320,sy:1540,ws:520,rot:-.08,cap:'LA HABANA',from:'left'});
 const cg=card({img:'cigarer',t:T.cub,sx:770,sy:1590,ws:520,rot:.07,cap:'CUBANER',from:'right'});
 cg.fx.push((t,w,h)=>smoke(w*.1,-h*.42,t,lin(t,T.cub+.05,T.cub+.6)*(1-lin(t,WIND,WIND+.2)),w/700,5));
 route(14.02,14.62,W2('hav'),W2('man'),-.2);
 // --- tukaner der flyver ind
 const tk1=card({img:'tukan',t:T.tuk,sx:480,sy:1140,ws:680,rot:-.06,cap:'AMAZONAS',st:['tukan2','BRASIL','3 R$'],pm:'MANAUS',from:'fly-left'});
 const tk2=card({img:'tukan2',t:T.ja,sx:660,sy:1560,ws:560,rot:.08,cap:'FLYVENDE TUKANER',from:'fly-right'});
 doodle(T.aner,T.aner+.9,840,880,(u)=>{markerText('?!',0,0,120,RED,eo(u/.15),.12)},T.aner);
 route(16.72,17.32,W2('man'),W2('la'),.18);
 // --- Hollywood: kamera med blitz
 const km=card({img:'kamera',t:T.bli,sx:540,sy:1150,ws:640,rot:.04,cap:'HOLLYWOOD',st:['kamera','USA','49¢'],pm:'LOS ANGELES',shk:9});
 km.lens=[-.01,.2];FLASH.push([T.bli,.85,km,9],[T.kam,1.0,km,9],[T.bla,2.4,km,4.2]);
 // --- hånd og "denne vej"-pil
 card({img:'haand',t:T.haand,sx:400,sy:1530,ws:600,rot:-.06,cap:'',from:'left'});
 doodle(T.denne-.05,null,600,1430,(u)=>{const pts=[];for(let i=0;i<=44;i++){const q=i/44;pts.push([q*400,-Math.sin(q*PI*.8)*420-q*330])}markerPath(pts,eo(u/.42),16);
  if(u>.34){const e=eo((u-.34)/.12),en=pts[pts.length-1],pr=pts[pts.length-4],an=Math.atan2(en[1]-pr[1],en[0]-pr[0]);X.save();X.translate(en[0],en[1]);X.rotate(an);markerPath([[-70,-52],[0,0],[-70,52]],e,16);X.restore()}
  markerText('DENNE',60,-560,96,RED,eo((u-.05)/.2),-.3);markerText('VEJ!',150,-460,96,RED,eo((u-.3)/.2),-.3)},T.denne);
 route(21.72,22.42,W2('la'),W2('ny'),-.14);
 // --- New York: solnedgang, "hør"
 const sn=card({img:'solnedgang',t:T.pige,sx:540,sy:1170,ws:690,rot:-.04,cap:'NEW YORK',st:['solnedgang','USA','49¢'],pm:'NEW YORK N.Y.'});
 doodle(T.hor,null,880,1140,(u)=>{for(let k=0;k<3;k++){const e=eo((u-k*.08)/.2);const r=40+k*36;markerPath(Array.from({length:21},(_,i)=>{const a=-.7+i/20*1.4;return[Math.cos(a)*r,Math.sin(a)*r]}),e,9,RED)}},T.hor);
 // --- "steder": zoom ud, postkort regner ned på slagene, ruten binder dem sammen
 const ST=[['fly-cph','cph',[-170,200],'KASTRUP'],['slot2','chil',[-120,330],'MONTREUX'],['sukkertop','rio',[-200,80],'PÃO DE AÇÚCAR'],['strand','rio',[200,120],'COPACABANA'],['marinacity','chi',[170,-40],'MARINA CITY'],['havana2','hav',[190,150],'HABANA VIEJA'],['kufferter','lis',[-150,420],'LISSABON'],['passtempler','rey',[0,270],'PAS-STEMPLER']];
 let prev=W2('ny');ST.forEach(([img,city,off,cap],k)=>{const t=T.ste+.04+k*BEAT,c=W2(city),z=.24;const x=c[0]+off[0]/z,y=c[1]+off[1]/z;
  CARDS.push({img,t,x,y,zs:z,w:380/z,big:true,until:33.55,rot:[-.08,.06,-.04,.09,-.07,.05,-.1,.07][k],cap,from:'top',fx:[]});SHK.push([t,6]);KEYS.push(t);
  route(t-.34,t-.02,prev,c,k%2?.2:-.2);PINS.push({t:t-.02,x:c[0],y:c[1],s:(64/z)/30,col:RED,until:33.5});prev=c});
 // --- postkortets bagside midt i Atlanten: "Kære pige"
 const bk=card({img:'bagside',t:T.pige2,sx:540,sy:1150,ws:760,rot:-.03,cap:'',back:true,pm:'ATLANTERHAVET'});
 bk.fx.push((t,w,h)=>{const u=lin(t,T.hor2,T.hor2+.9);if(u>0){X.save();X.beginPath();X.rect(-w*.46,-h*.3,w*.92*u+1,h*.7);X.clip();X.rotate(-.04);txt('Kære pige,',-w*.4,-h*.06,`700 ${w*.085}px CV`,NAVY,{al:'left'});txt('hør hvad jeg siger …',-w*.34,h*.1,`700 ${w*.07}px CV`,NAVY,{al:'left'});X.restore()}
  if(t>T.hor2+.6){X.save();X.translate(w*.25,h*.2);markerPath(heartPts(w*.06),eo((t-T.hor2-.6)/.4),w*.012,RED);X.restore()}});
 route(36.5,37.36,P(-34.8,38.1),W2('cph'),-.15);
 // --- hjemme: "blive her" – hotelværelset sættes fast med en nål
 const ht=card({img:'hotel',t:T.blive,sx:600,sy:1210,ws:620,rot:.05,cap:'HJEMME · KØBENHAVN',st:['hotel','DANMARK','8 KR'],pm:'KØBENHAVN'});
 ht.pinT=T.her2;doodle(T.her2+.05,42.9,600,1210,(u)=>{markerPath(circlePts(370,300,1.12,70,11),eo(u/.45),11);markerText('HER',-330,-330,96,RED,eo((u-.2)/.25),-.16)},T.blive);
 SHK.push([T.her2,9]);KEYS.push(T.her2);
 // --- kongeriget: krone der rives over, Danmark i rødt
 const kr=card({img:'krone',t:T.du13+.12,sx:420,sy:1450,ws:600,rot:-.04,cap:'MIT KONGERIGE',st:['krone','DANMARK','KONGE'],pm:'AMALIENBORG'});kr.tear=T.halv1;SHK.push([T.halv1,10]);KEYS.push(T.halv1);
 DOODLES.push({t0:T.kong1-.08,t1:null,x:0,y:0,z:1,under:true,world:true,fn:(u)=>{const e=eo(u/.5);X.save();X.globalAlpha*=.5*e;X.fillStyle=GOLD;X.fill(DANMARK);X.restore();X.save();X.strokeStyle=RED;X.lineWidth=10/3;X.globalAlpha*=e;X.lineJoin='round';X.stroke(DANMARK);X.restore();
  if(u<.9){const q=u/.9;X.save();X.globalCompositeOperation='lighter';X.globalAlpha*=Math.sin(PI*q)*.5;X.fillStyle=GOLD2;X.fill(DANMARK);X.restore()}}});
 SHK.push([T.kong1,8]);
 // --- alting eller ingenting: guld der vender om til en tom bagside
 const gd=card({img:'guld',t:T.alt1,sx:610,sy:1440,ws:600,rot:.05,cap:'ALTING',st:['guld','DANMARK','∞'],pm:'ALTING'});gd.flip=T.ing1;SHK.push([T.alt1,9],[T.ing1,8]);KEYS.push(T.alt1,T.ing1);
 SPARK.push([T.alt1,gd]);
 const sl=card({img:'slot',t:T.du15+.1,sx:500,sy:920,ws:600,rot:-.05,cap:'HALVDELEN ER DIN',st:['slot','DANMARK','KONGE'],pm:'KRONBORG'});sl.tear=T.halv2;SHK.push([T.halv2,10]);KEYS.push(T.halv2);
 doodle(T.kong2,null,540,600,(u)=>{const e=eo(u/.5);X.save();X.translate(0,0);const cr=[[-150,60],[-170,-70],[-80,0],[0,-120],[80,0],[170,-70],[150,60],[-150,60]];markerPath(cr,e,13,GOLD);markerPath(cr,e,6,'#8a6418');X.restore()},T.kong2);SHK.push([T.kong2,8]);
 const fw=card({img:'fyrvaerkeri',t:T.alt2,sx:560,sy:920,ws:640,rot:.04,cap:'ALTING!',st:['fyrvaerkeri','DANMARK','∞'],pm:'NYTÅR',shk:10});SPARK.push([T.alt2,fw]);KEYS.push(T.alt2,T.ing2);
 // vind på "ingenting": alt blæser af kortet (forskudt efter placering), ruten trækkes tilbage
 CARDS.forEach((c,i)=>{c.off=WIND+.02+((i*37)%9)/9*.12});SHK.push([WIND,7]);
 SHK=SHK.filter(s=>s[0]<TOTAL-.55);KEYS=KEYS.filter(k=>k<TOTAL-.55)}
// ---------- tegning af ting i verdenen ----------
function heyBubble(u,rot,k){const e=eb(u/.18,1.4);if(e<=0)return;X.save();X.rotate(rot);X.scale(e,e);
 X.save();X.globalAlpha*=.92;ell(0,0,150,92);X.fillStyle='rgba(255,252,242,.9)';X.fill();X.restore();
 markerPath(circlePts(150,92,1.02,50,k+2).concat([[60,80],[20,150],[-10,86]]),1,8,RED);markerText('HEY!',0,26,84,RED,1,0);X.restore()}
function markerText(s,x,y,size,col,a=1,rot=0){if(a<=0)return;X.save();X.translate(x,y);X.rotate(rot);X.globalAlpha*=cl(a);const sc=1+.25*(1-cl(a));X.scale(sc,sc);X.font=`${size}px PM`;X.textAlign='center';X.letterSpacing='2px';
 X.lineJoin='round';X.strokeStyle='rgba(255,250,238,.85)';X.lineWidth=size*.16;X.strokeText(s,0,0);X.fillStyle=col;X.fillText(s,0,0);X.restore()}
// sirup der løber ned over kortets kant
function syrup(t,ts,w,h){const u=lin(t,ts-.12,ts+1.4);if(u<=0)return;X.save();const y0=h*.5-w*.004,r=R(9);
 const drops=[[-.36,.9],[-.22,.5],[-.05,1.2],[.08,.7],[.2,1.5],[.34,.8]];
 X.beginPath();X.moveTo(-w*.42,y0-w*.02);drops.forEach(([fx,k],i)=>{const x=fx*w,len=w*.16*k*eo(u)*(1+.15*Math.sin(t*3+i)),bw=w*.022;X.lineTo(x-bw,y0);X.bezierCurveTo(x-bw*.5,y0+len*.6,x-bw*1.2,y0+len,x,y0+len+bw);X.bezierCurveTo(x+bw*1.2,y0+len,x+bw*.5,y0+len*.6,x+bw,y0)});
 X.lineTo(w*.42,y0-w*.02);X.closePath();const g=X.createLinearGradient(0,y0,0,y0+w*.25);g.addColorStop(0,'rgba(190,105,18,.95)');g.addColorStop(1,'rgba(120,55,8,.97)');X.fillStyle=g;X.fill();
 X.save();X.globalCompositeOperation='lighter';X.strokeStyle='rgba(255,215,140,.45)';X.lineWidth=w*.006;X.stroke();X.restore();
 // blank glans i dråberne
 drops.forEach(([fx,k],i)=>{const x=fx*w,len=w*.16*k*eo(u);if(len>w*.03){ell(x-w*.006,y0+len*.75,w*.005,w*.014);fs('rgba(255,236,190,.7)')}});X.restore()}
