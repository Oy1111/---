// scener.js – "All-in": bordet er en ring af 16 zoner på en cirkel. Kameraet kører én gang rundt (360°) og slutter præcis hvor det startede (sømløst loop).
const NZ=16,RW=3565,TH0=-PI/2;
function zf(k){const th=TH0+k*TAU/NZ;return{x:RW*Math.cos(th),y:RW*Math.sin(th)+RW,a:th+PI/2}}
function z2w(j,x,y){const z=zf(j),c=Math.cos(z.a),s=Math.sin(z.a);return[z.x+x*c-y*s,z.y+x*s+y*c]}
let Tm={},SHK=[],KEYS=[],FLASH=[],FLPOS=[540,700];
function wt(li,s,n=0){for(const w of LINES[li].w)if(norm(w[0])===s){if(n--<=0)return w[1]}throw new Error('mangler ord '+li+' '+s)}
function slap(t,t0,d=.2){const u=lin(t,t0-d,t0);return{lift:(1-eo(u))*170,s:1+(1-eo(u))*.22,a:cl(u*5),u}}
function pulse(t,ts,amt=.06,d=.25){let k=1;for(const x of ts){const u=(t-x)/d;if(u>=0&&u<1)k+=amt*Math.sin(PI*u)*(1-u)}return k}
function popS(t,t0,d=.28){return eb(lin(t,t0,t0+d),2)}
// tilfældige kort (til vifte, blanding og spredning)
const DECK52=(()=>{const r=['A','2','3','4','5','6','7','8','9','10','J','Q','K'],s=['s','h','c','d'],o=[];s.forEach(a=>r.forEach(b=>o.push([b,a])));const rn=R(52);for(let i=o.length-1;i>0;i--){const j=Math.floor(rn()*(i+1));[o[i],o[j]]=[o[j],o[i]]}return o})();

// ---------- zone 0: start/slut – bunken, dronningen siger hey ×4, "turen starter her"; til sidst alting → ingenting → bunken igen ----------
const DK0={x:-280,y:-230,r:-.07};
function feltPrint0(){X.save();arcText('ALTING · ELLER · INGENTING',0,-90,560,PI/2,'700 40px CZ','rgba(216,176,90,.34)',-.055,-PI/2);
 X.beginPath();X.arc(0,-90,610,PI*.18,PI*.82);X.strokeStyle='rgba(216,176,90,.3)';X.lineWidth=3;X.stroke();X.beginPath();X.arc(0,-90,622,PI*.18,PI*.82);X.lineWidth=1.5;X.stroke();X.restore()}
const POT0=[70,-20];
const ENDST=(()=>{const rn=R(808),o=[];const cs=['r','k','b','g','r','k'];for(let i=0;i<6;i++){const a=i/6*TAU+.4;o.push({c:cs[i],n:6+Math.floor(rn()*6),sx:POT0[0]+Math.cos(a)*820,sy:POT0[1]+Math.sin(a)*700,ex:POT0[0]+Math.cos(a+.3)*(90+rn()*50),ey:POT0[1]+Math.sin(a+.3)*(70+rn()*40),d:rn()*.12})}return o})();
const RAIN=[...Array(7)].map((_,i)=>{const rn=R(300+i);return{f:DECK52[i*7],x:POT0[0]+(rn()-.5)*300,y:POT0[1]+(rn()-.5)*200,r:(rn()-.5)*1.6,t:0,d:i*.05}});
function zone0(t){feltPrint0();
 // ---- start: dronningen og hey-boblerne ----
 if(t<4.6){const tq=Tm.hun-.12,u=eo(lin(t,tq,tq+.42)),fu=eo(lin(t,tq+.04,tq+.38));
  const qx=lerp(DK0.x,30,u),qy=lerp(DK0.y,30,u),bs=pulse(t,Tm.hey,.07,.22);
  if(t>tq)card({x:qx,y:qy,r:lerp(DK0.r,.04,u),s:lerp(1,1.08,u)*bs,fu,lift:Math.sin(PI*u)*60,face:['Q','h']});
  const BP=[[300,-300,[-60,90]],[330,-40,[-90,40]],[-300,240,[80,-30]],[300,300,[-70,-60]]];
  Tm.hey.forEach((th,i)=>{const s=popS(t,th-.02,.2);if(s<=0)return;const [bx,by,tl]=BP[i];X.save();X.translate(bx,by);X.rotate((i%2?.08:-.08));speech(0,0,210,104,tl,s,CREAM,1,'HEY!');X.restore()});
  // START-markør og ruten
  const mu=slap(t,Tm.turen+.02,.22);if(mu.a>0){const flip=lin(t,Tm.her-.08,Tm.her+.06);X.save();X.translate(-40,450);X.scale(1,Math.abs(Math.cos(flip*PI))||.02);marker(0,-mu.lift,mu.s*.9,flip<.5?'START':'HER',flip<.5?INK:RED,mu.a);X.restore()}
  const ru=lin(t,Tm.starter,Tm.her+.6);if(ru>0){const P1=(()=>{const w=z2w(1,-330,520),z=zf(0);const c=Math.cos(-z.a),s=Math.sin(-z.a);return[(w[0]-z.x)*c-(w[1]-z.y)*s,(w[0]-z.x)*s+(w[1]-z.y)*c]})();
   X.save();X.setLineDash([22,18]);X.lineDashOffset=-t*60;X.lineCap='round';X.beginPath();const n=40;for(let i=0;i<=n*ru;i++){const q=i/n,x=lerp(30,P1[0],q),y=lerp(450,P1[1],q)-Math.sin(PI*q)*160;i?X.lineTo(x,y):X.moveTo(x,y)}
   X.strokeStyle=RED;X.lineWidth=9;X.globalAlpha*=1-lin(t,4.0,4.5);X.stroke();X.restore()}}
 // ---- slut: alting → mønten → ingenting (riven) → kortene tilbage i bunken ----
 let deckN=30;
 if(t>51){const ta=Tm.alt16,ti=Tm.ing16,rk=lin(t,ti-.42,ti+.72),rx=rakeX(t,ti);
  // regn af kort ind i puljen ved "alting", tilbage i bunken efter "ingenting"
  RAIN.forEach((c,i)=>{const ui=eo(lin(t,ta-.18+c.d,ta+.12+c.d));if(ui<=0)return;const ub=eio(lin(t,ti+.1+i*.06,ti+.52+i*.06));
   const sx=c.x+(i%2?400:-400),sy=c.y-700;let x=lerp(sx,c.x,ui),y=lerp(sy,c.y,ui),r=lerp(c.r+2,c.r,ui);
   if(ub>0){x=lerp(x,DK0.x,ub);y=lerp(y,DK0.y,ub)-Math.sin(PI*ub)*120;r=lerp(r,DK0.r,ub)}
   if(ub>=1)return;card({x,y,r,s:.9,fu:1-eo(lin(t,ti+.1+i*.06,ti+.3+i*.06)),lift:(1-ui)*120+Math.sin(PI*ub)*80,face:c.f})});
  ENDST.slice().sort((a,b)=>a.ey-b.ey).forEach(c=>{const u=eo(lin(t,ta-.22+c.d,ta+.12+c.d));if(u<=0)return;let x=lerp(c.sx,c.ex,u),y=lerp(c.sy,c.ey,u);if(t>ti&&rx+90>x-80)x=Math.max(x,rx+170+(c.ey-POT0[1])*.2);if(x>900)return;chipStack(x,y,c.n,c.c,c.c==='k'?'500':c.c==='g'?'1000':'100',{s:1.35})});
  // mønt: kastes på "eller", lander i puljen og rives med
  const cu=lin(t,Tm.eller16,Tm.eller16+.34);if(cu>0){let cx=POT0[0]+10,cy=POT0[1]-30-Math.sin(PI*cu)*380;if(t>ti&&rx+90>cx-80)cx=Math.max(cx,rx+170);if(cx<900){X.save();X.translate(cx,cy);X.scale(1.6+.4*Math.sin(PI*cu),1.6+.4*Math.sin(PI*cu));coin(Math.cos(cu*TAU*2.5+(cu>=1?0:0)),'');X.restore()}}
  if(rk>0&&rk<1){X.save();X.translate(rx,POT0[1]);rake();X.restore()}}
 deck(DK0.x,DK0.y,DK0.r,deckN)}
// ---------- zone 1: "vent vent vent" + korthuset der falder på "mer'" ----------
function zone1(t){const tc=Tm.mer;
 const ks=slap(t,Tm.jeg,.24);if(ks.a>0)card({x:-300+(1-ks.u)*-260,y:470+(1-ks.u)*200,r:-.14,s:.8*ks.s,lift:ks.lift,fu:eo(lin(t,Tm.jeg-.2,Tm.jeg)),face:['K','s']});
 const wob=lin(t,Tm.vent[2]+.2,tc)*1.4+.15;X.save();X.translate(10,470);cardHouse(t,tc,t<tc?wob:0);X.restore();
 const PP=[[-250,-280,-.12],[0,-350,0],[250,-280,.12]];
 Tm.vent.forEach((tv,i)=>{const s=popS(t,tv-.03,.2);if(s<=0)return;const fall=lin(t,tc+.05,tc+.5);const [x,y,r]=PP[i];
  palmSign(x+Math.sin(t*20+i)*wob*5,y+ei(fall)*420,s*.95*(1+.04*Math.sin(t*26+i)*lin(t,Tm.vent[2],tc)),1-fall,r+fall*(i-1)*.8)})}
// ---------- zone 2: champagne + to billetter til Rio ----------
function zone2(t){const tc=Tm.champ;
 const bu=lin(t,Tm.vil-.05,Tm.vil+.3);const shake=t<tc?lin(t,Tm.smagen-.1,tc)*.05*Math.sin(t*44):0;
 X.save();X.translate(-215,270);X.rotate(-.1+shake);X.scale(1.32,1.32);popUp(bu,0,()=>bottle(t<tc),110);
 if(t>=tc){ // skum-sprøjt fra halsen
  const fu=lin(t,tc,tc+.9);if(fu<1){X.save();X.rotate(.1);const rn=R(12);for(let i=0;i<44;i++){const d=rn(),a=-1.15+rn()*.5,sp=500+rn()*500,tt=fu*(.9)-d*.25;if(tt<=0)continue;const px=Math.cos(a)*sp*tt+0,py=-446+Math.sin(a)*sp*tt+900*tt*tt;circ(px,py,(5+rn()*7)*(1-fu*.6));X.fillStyle=`rgba(255,250,232,${.85*(1-fu)})`;X.fill()}X.restore()}}
 X.restore();
 if(t>=tc){const cu=lin(t,tc,tc+.7);if(cu<1){const p0=z2w(2,-200+Math.sin(-.1)*-446,300-446);X.save();const x=-200+40+cu*700,y=-150-Math.sin(PI*cu*.8)*500+cu*cu*200;corkAt(x,y,cu*14);X.restore()}glint(-160,-160,220*Math.sin(PI*lin(t,tc,tc+.35)),1)}
 X.save();X.translate(215,300);X.scale(1.3,1.3);popUp(lin(t,Tm.vil+.08,Tm.vil+.42),0,()=>coupe(eo(lin(t,tc+.1,tc+.75)),t),90);X.restore();
 const T1=slap(t,Tm.to+.06,.22),T2=slap(t,Tm.bil+.06,.22);
 if(T1.a>0)ticket(-70+(1-T1.u)*300,470+(1-T1.u)*200,-.12,.98*T1.s,T1.a,'14A');
 if(T2.a>0)ticket(110+(1-T2.u)*300,560+(1-T2.u)*200,.06,.98*T2.s,T2.a,'14B');
 const su=lin(t,Tm.rio-.1,Tm.rio);if(su>0)stamp(230,530,lerp(1.9,1.05,eo(su)),cl(su*3),-.2)}
// ---------- zone 3: Chicago-solopgang + jetoner → pandekager + sirup ----------
function zone3(t){
 const cu=eo(lin(t,Tm.vag-.3,Tm.vag+.05));if(cu>0)card({x:lerp(-700,-190,cu),y:lerp(-500,-40,cu),r:lerp(-.9,-.08,cu),s:1.15,fu:eo(lin(t,Tm.vag-.1,Tm.vag+.15)),lift:(1-cu)*120,face:['A','d'],art:()=>chicagoArt(eo(lin(t,Tm.vag,Tm.chi+.5)))});
 const pu=eo(lin(t,Tm.chi+.15,Tm.chi+.5));if(pu>0){const m=eo(lin(t,Tm.pan-.05,Tm.pan+.3));X.save();X.translate(lerp(700,210,pu),470);const s=1.4*(1+.08*Math.sin(PI*lin(t,Tm.pan-.05,Tm.pan+.25)));X.scale(s,s);pancakeStack(0,0,7,m,lin(t,Tm.sir,Tm.sir+.9),t);X.restore();
  if(m>.2&&m<1||t>Tm.pan&&t<Tm.pan+1.6)smoke(210,150,t,lin(t,Tm.pan,Tm.pan+.4)*(1-lin(t,Tm.pan+1.2,Tm.pan+1.8))*.9,0,4)}
 const bu=eo(lin(t,Tm.med-.35,Tm.sir));if(bu>0&&t<Tm.sir+2){const out=lin(t,Tm.sir+1.0,Tm.sir+1.5);X.save();X.translate(lerp(620,380,bu)+out*400,lerp(-300,30,bu)-out*300);X.rotate(lerp(-.4,-2.15,bu));X.scale(1.25,1.25);syrupBottle();X.restore();
  const s=lin(t,Tm.sir-.05,Tm.sir+.05)*(1-lin(t,Tm.sir+.85,Tm.sir+1.05));if(s>0){X.save();X.lineCap='round';X.beginPath();const sx=380-178,sy=30+40;X.moveTo(sx,sy);X.bezierCurveTo(sx+10,sy+60,212+Math.sin(t*30)*4,250,210,lerp(sy,330,s));X.strokeStyle='#8a3c10';X.lineWidth=14*s;X.stroke();X.strokeStyle='rgba(255,200,140,.5)';X.lineWidth=4*s;X.stroke();X.restore()}}}
// ---------- zone 4: os to under lagnet + cubaner-røg ----------
function zone4(t){
 const a=eo(lin(t,Tm.os-.25,Tm.os+.05)),b=eo(lin(t,Tm.to4-.2,Tm.to4+.1));
 if(a>0)card({x:lerp(-700,-125,a),y:190,r:lerp(-.6,-.07,a),s:.98,lift:(1-a)*80,fu:eo(lin(t,Tm.os-.2,Tm.os)),face:['K','h']});
 if(b>0)card({x:lerp(700,125,b),y:200,r:lerp(.6,.08,b),s:.98,lift:(1-b)*80,fu:eo(lin(t,Tm.to4-.15,Tm.to4+.05)),face:['Q','h']});
 X.save();X.translate(0,250);sheet(lin(t,Tm.lag-.25,Tm.lag+.25),t);X.restore();
 const cu=eo(lin(t,Tm.og4,Tm.duf));if(cu>0){X.save();X.translate(240+(1-cu)*400,-220);X.scale(1.0,1.0);const gl=Math.max(Math.sin(PI*lin(t,Tm.duf-.05,Tm.duf+.5)),Math.sin(PI*lin(t,Tm.cub-.05,Tm.cub+.6)))+.2;cigar(gl,Math.sin(PI*lin(t,Tm.cub-.05,Tm.cub+.5)));X.restore();
  smoke(240-150,-220+80,t,lin(t,Tm.duf-.3,Tm.duf+.3)*(1+lin(t,Tm.cub,Tm.cub+.3)),-1,7)}}
// ---------- zone 5: tukaner + kæmpe spredning af kort ("mere end du aner") ----------
function zone5(t){
 const spread=lin(t,Tm.ja-.05,Tm.ja+.55),wave=Tm.aner-.08;
 if(spread>0){const n=52,cx=0,cy=420,Rr=760,a0=-PI+.35,a1=-.35;for(let i=0;i<n;i++){const q=i/(n-1),vis=cl((spread*1.15-q)*6);if(vis<=0)continue;const a=lerp(a0,lerp(a0,a1,spread),q*0+1)*0+lerp(a0,a0+(a1-a0)*spread,q);
   const x=cx+Math.cos(a)*Rr,y=cy+Math.sin(a)*Rr,f=eo(lin(t,wave+i*.011,wave+i*.011+.2));card({x,y,r:a+PI/2,s:.62,fu:f,lift:Math.sin(PI*f)*30,face:DECK52[i],noShadow:i%3!==0})}}
 // tukaner
 [[0,1.75,-120],[.3,1.35,170]].forEach(([d,s,yy],k)=>{const u=lin(t,Tm.fly-.25+d,Tm.fly+1.45+d);if(u<=0||u>=1)return;const x=lerp(-1250,1250,u),y=yy-Math.sin(u*PI*2)*40,w=Math.sin(t*15+k*2);
  X.save();X.translate(x+160,y+300);X.scale(s*.95,s*.95);X.globalAlpha*=.22;X.filter=`blur(${10*SC}px)`;X.fillStyle='#000';toucan(w,true);X.restore();
  X.save();X.translate(x,y);X.scale(s,s);X.rotate(-.08+Math.sin(t*3+k)*.05);toucan(w,false);X.restore()});
 if(t>Tm.tuk-.05&&t<Tm.tuk+.6){const u=lin(t,Tm.tuk-.05,Tm.tuk+.6);X.save();X.translate(60+u*80,-60+u*320);X.rotate(u*3);X.globalAlpha*=1-u;X.beginPath();X.ellipse(0,0,30,9,0,0,TAU);fs('#141210');X.restore()}}
// ---------- zone 6: hendes kamera – blitz ----------
function zone6(t){
 const ku=slap(t,Tm.for7+.05,.22);if(ku.a>0){const w=lin(t,Tm.bla-.05,Tm.bla+.15)*(1-lin(t,Tm.mig+.25,Tm.mig+.6));card({x:-330,y:560,r:.16,s:.72*ku.s*(1+.06*w),lift:ku.lift,fu:1,face:['K','s']});
  if(w>0){X.save();X.translate(-330,560);X.rotate(.16);X.globalCompositeOperation='lighter';X.globalAlpha=w*.8;rr(-110,-152,220,304,16);fs('#fff8e8');X.restore()}}
 let fl=0;for(const [ft,fa] of FLASH){const d=t-ft;if(d>=-.02&&d<.5)fl=Math.max(fl,fa*Math.exp(-Math.max(0,d)*7))}
 X.save();X.translate(0,330);const s=1.22*pulse(t,[Tm.bli,Tm.kam,Tm.bla],.05,.2);X.scale(s,s);popUp(lin(t,Tm.for7-.1,Tm.for7+.25),0,()=>camera(fl,lin(t,Tm.kam+.02,Tm.kam+.6),lin(t,Tm.kam+.4,Tm.mig+.2),t),260);
 const m=X.getTransform().transformPoint(new DOMPoint(175,-268));FLPOS=[m.x/SC,m.y/SC];X.restore()}
// ---------- zone 7: hun tager min hånd – "denne vej" ----------
function zone7(t){const pull=eio(lin(t,Tm.siger8,Tm.vej+.15)),px=pull*240,py=-pull*30;
 // pil på filten
 const au=lin(t,Tm.denne-.1,Tm.vej);if(au>0){X.save();X.translate(0,-120);X.globalAlpha*=1-lin(t,24,25);X.lineCap='round';X.lineJoin='round';X.beginPath();const n=30;for(let i=0;i<=n*eo(au);i++){const q=i/n,x=lerp(-330,330,q),y=-Math.sin(PI*q)*70;i?X.lineTo(x,y):X.moveTo(x,y)}X.strokeStyle='rgba(216,176,90,.9)';X.lineWidth=22;X.stroke();X.strokeStyle=GOLD2;X.lineWidth=8;X.stroke();
  const hu=popS(t,Tm.vej-.05,.18);if(hu>0){X.save();X.translate(330,0);X.rotate(.2);X.scale(hu,hu);X.beginPath();X.moveTo(70,0);X.lineTo(-30,-56);X.lineTo(-14,0);X.lineTo(-30,56);X.closePath();fs(GOLD2);st(GOLD3,4);X.restore();glint(380,-10,200*Math.sin(PI*lin(t,Tm.vej-.05,Tm.vej+.35)))}
  txt('DENNE VEJ',-20,-110,'900 54px CZ',`rgba(247,221,146,${cl(au*3)})`,{ls:8,sh:'rgba(0,0,0,.5)',sb:8,sy:3});X.restore()}
 const hv=eo(lin(t,19.5,19.95));X.save();X.translate(-100+px,560+py+(1-hv)*500);X.rotate(.12+pull*.15);handHoldingFan([['A','h'],['K','h'],['Q','h'],['J','h'],['10','h']],eo(lin(t,19.7,Tm.hun8+.1)),t);X.restore();
 const hu=eio(lin(t,Tm.hun8-.05,Tm.hand-.02)),g=eo(lin(t,Tm.hand-.15,Tm.hand+.05));
 if(hu>0){X.save();X.translate(lerp(760,-20,hu)+px,lerp(-420,520,hu)+py);X.rotate(lerp(3.35,3.62,hu)+pull*.1);const s=1.2*(1+.05*Math.sin(PI*lin(t,Tm.hand-.05,Tm.hand+.2)));X.scale(s,s);herHand(g);X.restore()}}
// ---------- zone 8: "pige hør' hvad jeg siger" ----------
function zone8(t){const k=slap(t,Tm.yeah+.05,.22),q=slap(t,Tm.pige,.22),tilt=eo(lin(t,Tm.hor,Tm.siger9));
 if(k.a>0)card({x:-230,y:190,r:-.08,s:.98*k.s*pulse(t,[Tm.hor,Tm.hvad9,Tm.siger9],.05),lift:k.lift,fu:1,face:['K','s']});
 if(q.a>0)card({x:235,y:150,r:lerp(.1,-.06,tilt),s:.98*q.s,lift:q.lift,fu:eo(lin(t,Tm.pige-.2,Tm.pige)),face:['Q','h']});
 const wa=lin(t,Tm.hor-.08,Tm.hor+.1)*(1-lin(t,Tm.siger9+.6,Tm.siger9+1));if(wa>0)waves(-60,140,-.1,4,t*1.5,wa);
 const bs=popS(t,Tm.siger9-.04,.2);if(bs>0){X.save();X.translate(-200,-200);speech(0,0,200,120,[-30,110],bs,CREAM,1-lin(t,25.1,25.4));pip('h',0,10,62*bs);X.restore()}}
// ---------- zone 9: "du ikk' skal gå nogen steder" – fingeren holder hende ----------
function zone9(t){const q=slap(t,Tm.nar10+.02,.22),go=lin(t,Tm.ga-.05,Tm.steder),stop=t>=Tm.steder;
 const u=ei(cl(go)),j=stop?Math.exp(-(t-Tm.steder)*12)*Math.sin((t-Tm.steder)*60)*12:0;
 const cx=-80+u*290+j,cy=180-u*130,cr=.04+u*.3;
 if(q.a>0)card({x:cx,y:cy,r:cr,s:1.02*q.s,lift:q.lift,fu:1,face:['Q','h']});
 const hu=eo(lin(t,Tm.steder-.2,Tm.steder));if(hu>0){const pr=lin(t,Tm.steder,Tm.steder+.08);X.save();X.translate(cx+26,cy+240+(1-hu)*700);X.rotate(-.02);pointerHand(pr);X.restore()}
 if(stop&&t<Tm.steder+.4)glint(cx,cy-20,260*Math.sin(PI*lin(t,Tm.steder,Tm.steder+.35)),.8)}
// ---------- zone 10: blanding under det lange "for…" (riffle → vifte → spring til næste zone) ----------
const RIF={t0:28.45,t1:30.0,n:40},FAN={t0:30.25,t1:30.75,t2:31.05,t3:31.45},SPRING={t0:31.75,dt:.042,n:40,fl:.82};
const PILE10=[0,230],DECK11=[-230,330];
function zone10(t){const L=[-185,230,-.2],Rr=[185,230,.2];
 const fell=t<RIF.t0?0:Math.min(RIF.n,Math.floor((t-RIF.t0)/(RIF.t1-RIF.t0)*RIF.n));
 const nl=RIF.n/2-Math.ceil(fell/2),nr=RIF.n/2-Math.floor(fell/2);
 const sprung=t<SPRING.t0?0:Math.min(SPRING.n,Math.floor((t-SPRING.t0)/SPRING.dt)+1);
 const inFan=t>=FAN.t0&&t<FAN.t3;
 if(t<RIF.t1+.1){if(nl>0)deck(L[0],L[1],L[2],nl*1.6);if(nr>0)deck(Rr[0],Rr[1],Rr[2],nr*1.6)}
 const pileN=Math.max(0,fell-sprung);
 if(!inFan&&pileN>0)deck(PILE10[0],PILE10[1],0,pileN*1.4);
 // kort i luften under riffle
 if(t>=RIF.t0&&t<RIF.t1+.15)for(let j=Math.max(0,fell-3);j<Math.min(RIF.n,fell+1);j++){const tj=RIF.t0+j*(RIF.t1-RIF.t0)/RIF.n,u=lin(t,tj,tj+.12);if(u<=0||u>=1)continue;const S=j%2?Rr:L;
  card({x:lerp(S[0],PILE10[0],eo(u)),y:lerp(S[1],PILE10[1],eo(u))-Math.sin(PI*u)*40,r:lerp(S[2],0,u)+Math.sin(u*PI)*(j%2?.3:-.3),s:1,fu:0,lift:Math.sin(PI*u)*50,noShadow:true})}
 // vifte
 if(inFan){const o=eo(lin(t,FAN.t0,FAN.t1))*(1-eio(lin(t,FAN.t2,FAN.t3))),n=24;for(let i=0;i<n;i++){const a=(i-(n-1)/2)/((n-1)/2)*1.45*o;X.save();X.translate(PILE10[0],PILE10[1]+170);X.rotate(a);card({x:0,y:-170,r:0,s:1,fu:cl(o*1.6),face:DECK52[(i*5)%52],noShadow:i%4!==0});X.restore()}}
 if(t>=FAN.t0-.05&&t<FAN.t1+.2)glint(0,-130,300*Math.sin(PI*lin(t,FAN.t1-.1,FAN.t1+.25)),.7)}
// flyvende kort (fjeder) i verdens-koordinater – tegnes oven på alle zoner
function springWorld(t){if(t<SPRING.t0||t>SPRING.t0+SPRING.n*SPRING.dt+SPRING.fl+.05)return;const A=z2w(10,PILE10[0],PILE10[1]),B=z2w(11,DECK11[0],DECK11[1]);
 const mx=(A[0]+B[0])/2,my=(A[1]+B[1])/2,dx=B[0]-A[0],dy=B[1]-A[1],L=Math.hypot(dx,dy),nx=dy/L,ny=-dx/L,C=[mx+nx*-520,my+ny*-520];
 const za=zf(10).a,zb=zf(11).a;
 for(let i=0;i<SPRING.n;i++){const ti=SPRING.t0+i*SPRING.dt,u=lin(t,ti,ti+SPRING.fl);if(u<=0||u>=1)continue;const e=eio(u),x=(1-e)**2*A[0]+2*(1-e)*e*C[0]+e*e*B[0],y=(1-e)**2*A[1]+2*(1-e)*e*C[1]+e*e*B[1];
  card({x,y,r:lerp(za,zb,e)+u*TAU*(i%2?1:-1)*.5,s:1-.15*Math.sin(PI*u),fu:0,lift:Math.sin(PI*u)*120,noShadow:i%2===1})}}
// ---------- zone 11: dronningen springer op af bunken + "BLIV HER"-pladen ----------
function zone11(t){const landed=t<SPRING.t0?0:Math.min(SPRING.n,Math.max(0,Math.floor((t-SPRING.t0-SPRING.fl)/SPRING.dt)+1));
 if(landed>0)deck(DECK11[0],DECK11[1],.05,landed*1.4);
 const qu=lin(t,Tm.pige11-.2,Tm.pige11+.22);if(qu>0){const e=eo(qu),tr=lin(t,Tm.nar12,Tm.blive+.4),tw=tr*Math.sin(t*34)*.04*(1-lin(t,Tm.her12,Tm.her12+.05));
  const x=lerp(DECK11[0],60,e),y=lerp(DECK11[1],20,e)-Math.sin(PI*qu)*260,s=lerp(1,1.12,e)*pulse(t,[Tm.hor11,Tm.hvad11,Tm.siger11],.05);
  card({x:x+tr*Math.sin(t*20)*8,y,r:lerp(.05,-.05,e)+tw,s,fu:eo(lin(t,Tm.pige11-.1,Tm.pige11+.2)),lift:Math.sin(PI*qu)*120,face:['Q','h']})}
 const wa=lin(t,Tm.hor11-.1,Tm.hor11+.05)*(1-lin(t,Tm.siger11+.5,Tm.siger11+.9));if(wa>0)waves(-560,20,0,4,t*1.5,wa);
 const pu=lin(t,Tm.blive-.05,Tm.her12);if(pu>0){const e=ei(pu),y=lerp(-900,150,e);X.save();X.translate(70,y);X.rotate(lerp(-.6,-.07,e));const s=lerp(1.5,1,e);X.scale(s,s);plaque('BLIV HER');X.restore();
  if(t>Tm.her12)glint(220,90,300*Math.sin(PI*lin(t,Tm.her12,Tm.her12+.4)),1)}}
// ---------- zone 12: roulette under det andet "for…" ----------
const RU={t0:38.4,tdrop:42.05,tland:42.95};
function rouletteState(t){const d=Math.max(0,t-RU.t0),w=.6+2.4/.22*(1-Math.exp(-.22*d));let b=-1.2-9.5/.5*(1-Math.exp(-.5*d)),r=405;
 if(t>RU.tdrop){const u=lin(t,RU.tdrop,RU.tland);r=lerp(405,318,eo(u))+Math.abs(Math.sin(u*PI*5))*30*(1-u)}
 if(t>RU.tland-.15){const bl=RU.tland-.15,wl=.6+2.4/.22*(1-Math.exp(-.22*(bl-RU.t0))),bb=-1.2-9.5/.5*(1-Math.exp(-.5*(bl-RU.t0)));const rel=bb-wl,step=TAU/37,snap=Math.round((rel+PI/2)/step)*step-PI/2;const u=eo(lin(t,RU.tland-.15,RU.tland+.1));b=w+lerp(rel,snap,u)}
 return{w,ball:{a:b,r}}}
function zone12(t){const s=rouletteState(t);X.save();X.translate(0,140);roulette(s.w,t>RU.t0+.2?s.ball:null,t);X.restore();
 if(t>RU.tland&&t<RU.tland+.5){const bx=Math.cos(s.ball.a)*s.ball.r,by=Math.sin(s.ball.a)*s.ball.r+140;glint(bx,by,240*Math.sin(PI*lin(t,RU.tland,RU.tland+.45)),1)}}
// ---------- zone 13: "halvdelen af mit kongerige" – kongen flækker ----------
const TEAR=(()=>{const p=[];for(let i=0;i<=14;i++){const x=-152+i*304/14;p.push([x,lerp(18.6,-18.6,i/14)+(i%2?9:-9)*(i>0&&i<14?1:0)])}return p})();
function zone13(t){const k=slap(t,Tm.du13+.3,.22);if(k.a<=0)return;const sp=eo(lin(t,Tm.halv13-.02,Tm.halv13+.35)),s=1.42*k.s;
 const half=(top)=>{X.save();X.beginPath();if(top){X.moveTo(-160,-220);X.lineTo(160,-220);TEAR.slice().reverse().forEach(q=>X.lineTo(q[0],q[1]))}else{X.moveTo(-160,220);X.lineTo(160,220);TEAR.slice().reverse().forEach(q=>X.lineTo(q[0],q[1]))}X.closePath();X.clip();
   card({x:0,y:0,r:0,s:1,fu:1,face:['K','h'],lift:k.lift/s,noShadow:sp>0});X.restore()};
 if(sp<=0){X.save();X.translate(0,100);X.scale(s,s);card({x:0,y:0,r:-.03,s:1,fu:eo(lin(t,Tm.du13+.1,Tm.du13+.3)),face:['K','h'],lift:k.lift/s});X.restore();return}
 [[true,-110,-120,-.14],[false,110,120,.12]].forEach(([top,dx,dy,dr])=>{X.save();X.translate(dx*sp,100+dy*sp);X.rotate(-.03+dr*sp);X.scale(s,s);
  X.save();X.globalAlpha*=.4;X.translate(8,14);X.beginPath();if(top){X.moveTo(-150,-210);X.lineTo(150,-210)}else{X.moveTo(-150,210);X.lineTo(150,210)}TEAR.slice().reverse().forEach(q=>X.lineTo(q[0],q[1]));X.closePath();X.filter=`blur(${10*SC}px)`;fs('#000');X.restore();
  half(top);X.beginPath();TEAR.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1]));st('#fbf5e6',3);X.restore()});
 if(sp<1)glint(0,100,360*Math.sin(PI*sp),1);
 const cu=lin(t,Tm.kong13-.25,Tm.kong13);if(cu>0){X.save();X.translate(110+60,100+120+40-(1-ei(cu))*600);X.rotate(.12);X.scale(.36,.36);crown(t);X.restore();if(t>Tm.kong13)glint(170,140,240*Math.sin(PI*lin(t,Tm.kong13,Tm.kong13+.4)),1)}}
// ---------- zone 14: "alting eller ingenting" – all-in, mønten, riven ----------
const ST14=[[-360,-150,'r',9],[360,-190,'k',11],[-390,330,'b',8],[380,360,'g',10],[-40,600,'r',7],[110,-400,'k',6]].map(([x,y,c,n],i)=>{const a=i*1.05;return{x,y,c,n,ex:Math.cos(a)*100,ey:Math.sin(a)*80}});
function rakeX(t,ti){return t<ti?lerp(-760,-260,eo(lin(t,ti-.42,ti-.02))):lerp(-260,1350,eio(lin(t,ti,ti+.72)))}
function zone14(t){const ta=Tm.alt14,ti=Tm.ing14,rk=lin(t,ti-.42,ti+.72),rx=rakeX(t,ti);
 X.save();X.translate(0,140);circ(0,0,170);st('rgba(216,176,90,.55)',4);circ(0,0,184);st('rgba(216,176,90,.35)',2);txt('ALT',0,18,'900 54px CZ','rgba(216,176,90,.35)',{ls:8});X.restore();
 ST14.slice().sort((a,b)=>a.ey-b.ey).forEach((c,i)=>{const u=eo(lin(t,ta-.2+i*.03,ta+.12+i*.03));let x=lerp(c.x,c.ex,u),y=lerp(c.y,c.ey+140,u);if(t>ti&&rx+90>x-80)x=Math.max(x,rx+170);if(x>900)return;chipStack(x,y,c.n,c.c,c.c==='k'?'500':c.c==='g'?'1000':'100',{s:1.4})});
 const cu=lin(t,Tm.eller14,Tm.eller14+.62);if(cu>0){const y=140-Math.sin(PI*Math.min(cu,1))*420,land=cu>=1;X.save();X.translate(0,land?140:y);X.scale(1.6,1.6);const sp=land?Math.cos(Math.min(1,(t-Tm.eller14-.62)*3)*0+PI):Math.cos(cu*TAU*3+PI*0);coin(land?-1:sp,'');X.restore();if(land&&t<Tm.eller14+1.1)glint(0,140,260*Math.sin(PI*lin(t,Tm.eller14+.62,Tm.eller14+1.05)),1)}
 if(rk>0&&rk<1){X.save();X.translate(rx,140);rake();X.restore()}}
// ---------- zone 15: kronen skæres over af et kastet kort ----------
const CUTA=.38;
function zone15(t){const pu=lin(t,Tm.du15-.1,Tm.du15+.2),cut=Tm.halv15,sp=eo(lin(t,cut,cut+.4));
 X.save();X.translate(0,-30);const bs=pulse(t,[Tm.kong15],.05,.3);X.scale(.84*bs,.84*bs);
 if(t<cut)popUp(pu,0,()=>crown(t),280);
 else{const c=Math.cos(CUTA),s=Math.sin(CUTA);[[1,-1],[-1,1]].forEach(([sx,sy],k)=>{X.save();X.translate(-s*90*sp*sx*-1,c*90*sp*sx*-1+sy*0);X.rotate(sp*.12*sx);
   X.beginPath();const L=900;if(k===0){X.moveTo(-L*c,-140-L*s);X.lineTo(L*c,-140+L*s);X.lineTo(L*c+L*s,-140+L*s-L*c);X.lineTo(-L*c+L*s,-140-L*s-L*c)}else{X.moveTo(-L*c,-140-L*s);X.lineTo(L*c,-140+L*s);X.lineTo(L*c-L*s,-140+L*s+L*c);X.lineTo(-L*c-L*s,-140-L*s+L*c)}X.closePath();X.clip();crown(t);X.restore()});
  if(sp<1){X.save();X.globalCompositeOperation='lighter';X.globalAlpha=1-sp;X.beginPath();X.moveTo(-600*c,-140-600*s);X.lineTo(600*c,-140+600*s);X.strokeStyle='#fff6d6';X.lineWidth=10;X.stroke();X.restore()}}
 X.restore();
 // kastet kort
 const ku=lin(t,cut-.16,cut+.16);if(ku>0&&ku<1){const c=Math.cos(CUTA),s=Math.sin(CUTA),d=lerp(-1100,1100,ku);card({x:d*c,y:-30-140*.84+d*s,r:ku*TAU*2,s:.55,fu:1,face:['J','s'],lift:40});
  X.save();X.globalAlpha*=.35;X.lineCap='round';X.beginPath();X.moveTo((d-500)*c,-30-118+(d-500)*s);X.lineTo(d*c,-30-118+d*s);st(GOLD2,18);X.restore()}
 if(t>cut&&t<cut+.5)glint(0,-150,380*Math.sin(PI*lin(t,cut,cut+.45)),1)}
const DRESS=[...Array(NZ)].map((_,j)=>{const rn=R(900+j),o=[];if([0,5,12,14].includes(j))return o;const sides=[[-1,-1],[1,1],[-1,1],[1,-1]];for(let k=0;k<3;k++){const [sx,sy]=sides[(j+k)%4];o.push({x:sx*(430+rn()*90),y:sy>0?640+rn()*120:-430-rn()*80,c:'rkbg'[Math.floor(rn()*4)],n:2+Math.floor(rn()*6),stray:rn()<.4,r:rn()*TAU})}return o});
function dress(j){for(const d of DRESS[j]){if(d.stray)chipFlat(d.x+70,d.y+50,d.c,'100',d.r,1,.95);chipStack(d.x,d.y,d.n,d.c,d.c==='k'?'500':d.c==='g'?'1000':'100',{s:1.1})}}
const ZONES=[zone0,zone1,zone2,zone3,zone4,zone5,zone6,zone7,zone8,zone9,zone10,zone11,zone12,zone13,zone14,zone15];
const ZWIN=[[-1,4.6],[1.8,9.6],[4.6,12.2],[7.8,14.6],[10.6,17.4],[13.2,17.8],[15.8,20.2],[19.4,23.4],[21.4,26.4],[24.6,29.6],[27.2,34.6],[31.6,39.9],[38.2,43.8],[42.8,47.6],[45.8,50.2],[48.5,52.8]];
// ---------- kamera: [tid, zone (k), zoom, ox, oy] ----------
const CK=[[0,0,1,0,0],[2.42,0,1.035,0,0],[2.98,1,1,0,0],[5.56,1,1.04,0,0],[5.98,2,1,0,0],[8.42,2,1.04,0,0],[8.86,3,1,0,0],[11.05,3,1.04,0,0],[11.5,4,1,0,0],[13.85,4,1.04,0,0],[14.35,5,1,0,0],
 [15.3,5,1.02,0,0],[15.95,5,.56,0,140],[16.48,5,.55,0,140],[17.05,6,1,0,0],[19.5,6,1.06,0,0],[19.86,7,1,0,0],[21.62,7,1.04,40,0],[22.32,8,1,0,0],[24.95,8,1.04,0,0],[25.5,9,1,0,0],[27.75,9,1.04,0,0],
 [28.35,10,1,0,0],[32.4,10,1.06,0,0],[34.15,11,1,0,0],[38.62,11,1.04,0,0],[39.3,12,1,0,0],[42.9,12,1.22,0,0],[43.5,13,1,0,0],[46.2,13,1.04,0,0],[46.66,14,1,0,0],[48.85,14,1.04,0,0],[49.35,15,1,0,0],[51.7,15,1.04,0,0],[52.2,16,1,0,0],[99,16,1,0,0]];
function camAt(t){let i=0;while(i<CK.length-2&&t>=CK[i+1][0])i++;const a=CK[i],b=CK[i+1],u=eio(lin(t,a[0],b[0]));let z=lerp(a[2],b[2],u);if(b[1]!==a[1]&&a[2]>.9&&b[2]>.9)z*=1-.13*Math.sin(PI*u);return{k:lerp(a[1],b[1],u),z,ox:lerp(a[3],b[3],u),oy:lerp(a[4],b[4],u)}}
function buildScenes(){
 Tm={hun:wt(0,'hun'),hey:[0,1,2,3].map(n=>wt(0,'hey',n)),turen:wt(0,'turen'),starter:wt(0,'starter'),her:wt(0,'her'),
  jeg:wt(1,'jeg'),vent:[0,1,2].map(n=>wt(1,'vent',n)),mer:wt(1,"mer'"),
  for3:wt(2,'for'),vil:wt(2,'vil'),smagen:wt(2,'smagen'),champ:wt(2,'champagne'),to:wt(2,'to'),bil:wt(2,'billetter'),rio:wt(2,'rio'),
  vag:wt(3,'vågne'),chi:wt(3,'chicago'),pan:wt(3,'pandekager'),med:wt(3,'med'),sir:wt(3,'sirup'),
  os:wt(4,'os'),to4:wt(4,'to'),og4:wt(4,'og'),lag:wt(4,'lagner'),duf:wt(4,'duften'),cub:wt(4,'cubaner'),
  fly:wt(5,'flyvende'),tuk:wt(5,'tukaner'),ja:wt(5,'ja'),aner:wt(5,'aner'),
  for7:wt(6,'for'),bli:wt(6,'blitzen'),kam:wt(6,'kamera'),bla:wt(6,'blænder'),mig:wt(6,'mig'),
  hun8:wt(7,'hun'),hand:wt(7,'hånd'),siger8:wt(7,'siger'),denne:wt(7,'denne'),vej:wt(7,'vej'),
  yeah:wt(8,'yeah'),pige:wt(8,'pige'),hor:wt(8,"hør'"),hvad9:wt(8,'hvad'),siger9:wt(8,'siger'),
  nar10:wt(9,'når'),ga:wt(9,'gå'),steder:wt(9,'steder'),for10:wt(9,'for'),
  pige11:wt(10,'pige'),hor11:wt(10,'hør'),hvad11:wt(10,'hvad'),siger11:wt(10,'siger'),
  nar12:wt(11,'når'),blive:wt(11,'blive'),her12:wt(11,'her'),for12:wt(11,'for'),
  du13:wt(12,'du'),halv13:wt(12,'halvdelen'),kong13:wt(12,'kongerige'),
  du14:wt(13,'du'),alt14:wt(13,'alting'),eller14:wt(13,'eller'),ing14:wt(13,'ingenting'),
  du15:wt(14,'du'),halv15:wt(14,'halvdelen'),kong15:wt(14,'kongerige'),
  du16:wt(15,'du'),alt16:wt(15,'alting'),eller16:wt(15,'eller'),ing16:wt(15,'ingenting')};
 Tm.eller=Tm.eller14;
 SHK=[[Tm.hun+.3,4],...Tm.hey.map(x=>[x,3]),[Tm.her,8],[Tm.jeg,4],...Tm.vent.map(x=>[x,4]),[Tm.mer,13],[Tm.champ,9],[Tm.to+.06,3],[Tm.bil+.06,3],[Tm.rio,7],[Tm.vag+.05,4],[Tm.pan,6],[Tm.sir,4],
  [Tm.os+.05,3],[Tm.to4+.1,3],[Tm.lag+.2,4],[Tm.cub,4],[Tm.tuk,4],[Tm.aner,6],[Tm.for7+.05,4],[Tm.bli,7],[Tm.kam,4],[Tm.bla,8],[Tm.hand,6],[Tm.vej,6],[Tm.yeah+.05,4],[Tm.pige,5],[Tm.siger9,3],
  [Tm.nar10+.02,4],[Tm.steder,11],[RIF.t1,4],[FAN.t1,5],[Tm.pige11+.22,6],[Tm.her12,13],[RU.tland,7],[Tm.du13+.3,9],[Tm.halv13,11],[Tm.kong13,7],[Tm.alt14+.1,13],[Tm.ing14,7],[Tm.eller14+.62,5],
  [Tm.du15+.15,6],[Tm.halv15,12],[Tm.kong15,5],[Tm.alt16+.1,13],[Tm.ing16,8]];
 KEYS=[];LINES.forEach(L=>L.w.forEach(w=>{if(w[2]&1)KEYS.push(w[1])}));
 FLASH=[[Tm.bli,1],[Tm.kam,.5],[Tm.bla,.9],[Tm.mig+.12,1.15]];
 // ingen rystelser i loop-sømmen
 SHK=SHK.filter(e=>e[0]<TOTAL-.55)}
