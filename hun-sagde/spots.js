// "HUN SAGDE" – stederne i dukkehuset, hændelser på ordene, kamera-rute.
// A hendes stue (B1, 1. sal) · B køkken · C opgang/hendes dør · D trappen · E stuen i opgangen + gårddør
// F hans soveværelse (B2, stuen) · G hans stue · H tagterrassen (B2-tag) · I kvisten (B3) · J loftsgang
// K dukkeværelset (B3, 2. sal) · M gangen med brætspil (B3, 1. sal) · N hånden med den røde snor · tilbage til A (ring, WD)
const T=(i,w,n)=>wt(i,w,n);
const RINGEND=()=>LT(16);// efter dette er alt nulstillet, så slutningen = starten
// ---------- fælles hjælpere ----------
function handPos(x,y,s,dir,a,el){const sx=-2,sy=-452,ux=Math.sin(a),uy=Math.cos(a),fx=Math.sin(a+el),fy=Math.cos(a+el);
 return[x+dir*s*(sx+108*ux+108*fx),y+s*(sy+108*uy+108*fy)]}
function paperHeart(cx,cy,s,o={}){X.save();X.translate(cx,cy);if(o.rot)X.rotate(o.rot);const p=o.pulse||1;X.scale(p,p);
 X.fillStyle='rgba(0,0,0,.35)';X.save();X.translate(6,8);heartPath(0,0,s);X.fill();X.restore();
 const g=X.createLinearGradient(0,-s*.5,0,s*.45);g.addColorStop(0,'#ff6a55');g.addColorStop(.55,RED);g.addColorStop(1,RED2);X.fillStyle=g;heartPath(0,0,s);X.fill();
 X.strokeStyle='rgba(255,210,190,.55)';X.lineWidth=Math.max(1.5,s*.03);heartPath(0,0,s*.86);X.stroke();
 X.fillStyle='rgba(255,255,255,.35)';X.beginPath();X.ellipse(-s*.22,-s*.22,s*.1,s*.06,-.6,0,TAU);X.fill();X.restore()}
// revet hjerte: to halvdele med takket kant
function tornHeart(cx,cy,s,k){const zig=[];for(let i=0;i<=8;i++)zig.push([(i%2?1:-1)*s*.05,-s*.3+i*s*.09]);
 for(const sd of[-1,1]){X.save();X.translate(cx+sd*k*s*.35,cy+k*k*s*.25);X.rotate(sd*k*.5);X.beginPath();X.rect(sd<0?-s:0,-s,s,2*s);
  X.save();X.beginPath();X.moveTo(0,-s*.3);zig.forEach(p=>X.lineTo(p[0],p[1]));X.lineTo(0,s*.5);X.lineTo(sd*s,s*.5);X.lineTo(sd*s,-s*.7);X.lineTo(0,-s*.7);X.closePath();X.clip();paperHeart(0,0,s);X.restore();X.restore()}}
function scissors(x,y,s,open,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);
 for(const sd of[-1,1]){X.save();X.rotate(sd*open*.35);const g=X.createLinearGradient(0,-8,0,8);g.addColorStop(0,'#eef2f5');g.addColorStop(1,'#8d98a3');X.fillStyle=g;
  X.beginPath();X.moveTo(0,-5*sd);X.lineTo(130,-1*sd);X.lineTo(0,6*sd);X.closePath();X.fill();
  X.strokeStyle=RED;X.lineWidth=9;X.beginPath();X.ellipse(-46,sd*18,26,16,sd*.3,0,TAU);X.stroke();X.restore()}
 circ(0,0,5,'#333');X.restore()}
function tearDrop(x,y,s,a=1){X.save();X.globalAlpha=a;X.translate(x,y);X.scale(s,s);const g=X.createLinearGradient(0,-20,0,14);g.addColorStop(0,'#e6f6ff');g.addColorStop(1,'#7fc0e8');X.fillStyle=g;
 X.beginPath();X.moveTo(0,-22);X.bezierCurveTo(6,-10,14,0,12,8);X.bezierCurveTo(10,18,-10,18,-12,8);X.bezierCurveTo(-14,0,-6,-10,0,-22);X.fill();circ(-4,4,3.5,'rgba(255,255,255,.85)');X.restore()}
function screw(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);rect(-4,-2,46,10,'#9aa3ad');X.strokeStyle='#5b636c';X.lineWidth=2;for(let i=0;i<6;i++){X.beginPath();X.moveTo(4+i*7,-2);X.lineTo(8+i*7,8);X.stroke()}
 poly([[42,-2],[54,3],[42,8]],'#9aa3ad');X.fillStyle='#c7ced6';X.beginPath();X.ellipse(-6,3,7,13,0,0,TAU);X.fill();rect(-9,-6,6,18,'#4d545c');X.restore()}
function cat(x,y,s,dir,ph){X.save();X.translate(x,y);X.scale(s*dir,s);const b=Math.sin(ph)*5,c='#0a0a0c';
 // ben (gang)
 for(const [lx,o] of [[-60,0],[-40,PI],[40,PI*.5],[60,PI*1.5]]){const a=Math.sin(ph+o)*.35;X.save();X.translate(lx,-40);X.rotate(a);rect(-6,0,12,42,c);X.restore()}
 X.fillStyle=c;X.beginPath();X.ellipse(0,-60+b*.3,78,30,0,0,TAU);X.fill();
 X.beginPath();X.moveTo(-70,-70);X.quadraticCurveTo(-130,-90+Math.sin(ph*.5)*10,-120,-170);X.lineWidth=12;X.strokeStyle=c;X.lineCap='round';X.stroke();X.lineCap='butt';
 X.beginPath();X.ellipse(80,-88+b*.3,30,26,0,0,TAU);X.fill();poly([[60,-104],[66,-136],[80,-110]],c);poly([[86,-110],[100,-138],[104,-104]],c);
 circ(92,-92,6,'#ffd23a');circ(74,-92,5,'#ffd23a');glow(84,-92,40,'#ffd23a',.5);X.restore()}
function dove(x,y,s,flap,dir=1){X.save();X.translate(x,y);X.scale(s*dir,s);const w=Math.sin(flap);
 X.fillStyle='#f4f4f0';X.beginPath();X.ellipse(0,0,34,16,-.15,0,TAU);X.fill();circ(30,-10,11,'#f4f4f0');poly([[38,-12],[48,-8],[38,-6]],'#e0a050');circ(32,-12,2,'#111');
 poly([[-30,-2],[-56,-12],[-56,8]],'#e8e8e2');
 X.fillStyle='#ffffff';X.beginPath();X.moveTo(-6,-6);X.quadraticCurveTo(-10,-40*w-10,-34,-56*w-6);X.quadraticCurveTo(-4,-30*w,14,-4);X.fill();X.restore()}
function torch(x,gy,t,wind,sd){rect(x-5,gy-280,10,280,'#1a1410');rect(x-14,gy-300,28,30,'#3a2a1a');const r=R(sd+STEP%4);
 for(let i=0;i<3;i++){const h=(90-i*22)*(1+.15*Math.sin(t*20+i+sd)),bend=wind*(60+i*10),c=['#ff7a20','#ffb030','#fff0b0'][i];X.fillStyle=c;
  X.beginPath();X.moveTo(x-16+i*5,gy-298);X.quadraticCurveTo(x-14+bend*.5,gy-300-h*.6,x+bend+(r()-.5)*8,gy-300-h);X.quadraticCurveTo(x+14+bend*.4,gy-300-h*.5,x+16-i*5,gy-298);X.fill()}
 glow(x+wind*40,gy-360,260,'#ff9a40',.7)}
function bulb(x,y,k,broken){circ(x,y,26,broken?'#3a3a3a':(k>.3?'#fff6d8':'#6a665c'));rect(x-12,y-40,24,18,'#777');if(k>.2)glow(x,y,420,'#ffd08a',.7*k)}
// ---------- A: hendes stue ----------
function A_state(t){const ov=T(1,'ovre'),tr=T(1,'tørt'),end=RINGEND();
 return{away:t>ov-.1&&t<end?eo(lin(t,ov-.1,ov+.25)):0,dry:t>tr-.15&&t<end?lin(t,tr-.15,tr+.6):0,him:t<LT(2)-.3||t>T(16,'glemme')}}
function A_back(t){const s=A_state(t),fy=FL[1];
 // sofa, reol, billedramme (dem to)
 rect(110,fy-200,330,120,'#5b2f34');rect(100,fy-250,40,190,'#4a262a');rect(410,fy-250,40,190,'#4a262a');rect(130,fy-280,290,90,'#6b3a40');
 rect(300-90,fy-470,180,130,'#2a1a12');rect(300-80,fy-460,160,110,'#efe6d6');person(275,fy-358,.16,{hat:'hood',seed:3});person(325,fy-358,.16,{dress:RED,hat:'bun',seed:4,dir:-1});
 // standerlampe
 rect(990,fy-420,8,370,'#1a1a1a');poly([[950,fy-420],[1040,fy-420],[1020,fy-500],[970,fy-500]],'#e9d6a8');glow(995,fy-440,320,'#ffcf8a',.6);
 // plante i vindueskarmen: grøn -> tør og visner på "tørt"
 const px=600,py=fy-FB-90+14,k=s.dry;rect(px-34,py-60,68,60,'#8a4a2a');rect(px-40,py-66,80,10,'#9c5634');
 for(let i=0;i<7;i++){const a=-PI/2+(i-3)*.32,len=110+((i*37)%30),droop=k*(.9+.1*i%2);const col=mix('#3f8a4a','#8a6a3a',k);
  const ex=px+Math.cos(a+droop*Math.sign(i-3||1))*len,ey=py-62+Math.sin(a+droop*Math.sign(i-3||1))*len*(1-k*.4)+k*40;
  X.strokeStyle=col;X.lineWidth=5;X.beginPath();X.moveTo(px,py-62);X.quadraticCurveTo(px+(ex-px)*.3,py-62-len*.6*(1-k*.6),ex,ey);X.stroke();
  X.fillStyle=col;X.beginPath();X.ellipse(ex,ey,22,10,a+droop,0,TAU);X.fill()}
 // tørre blade falder
 if(k>0)for(let i=0;i<6;i++){const r=R(i*5+3),u=cl(k*1.6-r()*.6);if(u<=0)continue;ell(px+(r()-.5)*150+Math.sin(u*9+i)*20,py-80+u*300,14,7,`rgba(140,100,50,${1-u*.6})`)}}
function A_front(t){const s=A_state(t),fy=FL[1]-28;
 if(s.him){const walk=t>LT(2)-.9&&t<LT(2)?lin(t,LT(2)-.9,LT(2)-.3):0;const hx=lerp(860,1080,walk);
  footShadow(hx,fy,90);HIM(hx,fy,.82,{dir:walk>0?1:-1,ph:walk>0?t*9:0,armF:.12,armB:-.05,lean:s.away*.07*(walk?0:1),side:-1})}
 const sp=bell((t+.4)%TOTAL,0,1.7);// "Er du min mand?": samme bevægelse ved start og slut (loop)
 footShadow(360,fy,90);
 HER(360,fy,.84,{dir:s.away>.5?-1:1,armF:s.away>.5?.55:lerp(.15,1.05,sp),elF:s.away>.5?2.1:lerp(.2,.55,sp),armB:s.away>.5?.4:.1,elB:s.away>.5?2.0:.15,side:1})}
// ---------- B: køkkenet ----------
function B_back(t){const fy=FL[1],fl=fy-FB*.5;
 // komfur med kedel
 rect(1790,fl-190,220,190,'#d8d4cc');rect(1790,fl-196,220,10,'#2a2a2a');rect(1806,fl-150,188,120,'#2b2b2b');
 const su=T(2,'situationen'),kø=T(2,'kørt'),op=T(2,'op');const ka=t<su?-2.3:t<kø+.2?lerp(-2.3,2.4,eio(lin(t,kø-.35,kø+.05))):2.4;
 const boil=t>kø-.1&&t<LT(4)?lin(t,kø-.1,kø+.4):0;
 // knap
 X.save();X.translate(1830,fl-172);circ(0,0,16,'#1a1a1a');X.rotate(ka);rect(-3,-16,6,14,'#eee');X.restore();
 txt('MAX',1858,fl-176,16,boil>0?RED:'#555',{al:'left'});
 // flammer
 const fh=t<su?0:lerp(18,120,boil)*(1+.2*Math.sin(t*30));if(boil>0)glow(1890,fl-210,260,'#ff7a30',.7*boil);if(fh>0)for(let i=-3;i<=3;i++){X.fillStyle=boil>.5?'#ff8a30':'#5aa8ff';X.beginPath();X.moveTo(1890+i*12-6,fl-198);X.quadraticCurveTo(1890+i*12,fl-198-fh*(1-Math.abs(i)*.12),1890+i*12+6,fl-198);X.fill()}
 // kedel (låget hopper når den koger)
 const jig=boil>0?Math.sin(t*40)*4*boil:0;X.fillStyle='#b9c2cb';X.beginPath();X.ellipse(1890,fl-250,70,52,0,0,TAU);X.fill();rect(1820,fl-252,140,50,'#b9c2cb');
 poly([[1950,fl-260],[2010,fl-300],[2016,fl-292],[1958,fl-240]],'#a9b2bb');rect(1860,fl-318+jig,60,14,'#8a939c');circ(1890,fl-324+jig,8,'#222');
 X.strokeStyle='#222';X.lineWidth=7;X.beginPath();X.arc(1890,fl-300,56,PI*1.1,PI*1.9);X.stroke();
 if(boil>0){for(let i=0;i<18;i++){const r=R(i*7+3),u=((t*1.6+r())%1),x=2016+u*150*(.5+r()),y=fl-300-u*300*(.6+r()*.8),rr=(12+u*46)*boil;X.fillStyle=`rgba(120,135,150,${(1-u)*.35*boil})`;X.beginPath();X.arc(x+4,y+5,rr,0,TAU);X.fill();circ(x,y,rr,`rgba(255,255,255,${(1-u)*.85*boil})`)}
  if(t>op-.05)glow(1890,fl-250,300,'#ff4a30',.5*bell(t,op-.05,op+1.2))}
 // hylde med tallerkener
 rect(1180,fl-470,300,12,'#5a3a22');for(let i=0;i<4;i++){circ(1210+i*62,fl-500,26,'#f4f1ea');circ(1210+i*62,fl-500,15,'#d8d2c4')}
 // bord foran ham + hans stol (ryggen bag ham)
 rect(1440,fl-250,300,16,'#5a3a22');rect(1456,fl-236,14,236,'#3e2716');rect(1706,fl-236,14,236,'#3e2716');
 rect(1270,fl-215,130,14,'#4a2e1a');rect(1262,fl-430,14,430,'#3e2716');rect(1386,fl-203,10,203,'#3e2716');
 // tårer-pyt på bordet
 const ta=T(2,'tårene');if(t>ta&&t<LT(4))ell(1500,fl-252,lerp(4,60,lin(t,ta,ta+2.5)),lerp(2,6,lin(t,ta,ta+2.5)),'rgba(140,200,235,.7)')}
function B_front(t){const fy=FL[1]-28;if(t<LT(2)-.6||t>LT(3)+.4)return;
 HIM(1330,fy,.82,{dir:1,sit:1,armF:1.25,elF:.5,armB:1.1,elB:.6,lean:.1,side:-1});
 // tårer fra øjet: enkelte på "tårene", en strøm på "trillede"
 const ta=T(2,'tårene'),tr=T(2,'trillede'),ex=1330+28*.82+20,ey=fy-528*.82+30;
 for(let i=0;i<14;i++){const t0=ta+(i<3?i*.28:tr-ta+(i-3)*.17);if(t<t0)continue;const u=(t-t0)/.55;if(u>1)continue;
  const yy=ey+u*u*230,xx=ex+4+Math.sin(i)*4;tearDrop(xx,yy,.9+((i*7)%3)*.15,1-u*.3)}
 if(t>ta)line([[ex+2,ey],[ex+6,ey+34]],'rgba(170,215,240,.7)',4)}
// ---------- C: opgangen ved hendes dør ----------
const DX=2330;
function C_back(t){const fy=FL[1],dy=fy-FB;
 // hendes røde dør
 rect(DX-100,dy-440,200,440,'#1c0f0c');const g=X.createLinearGradient(0,dy-430,0,dy);g.addColorStop(0,'#d0402e');g.addColorStop(1,'#8f2218');X.fillStyle=g;X.fillRect(DX-88,dy-430,176,430);
 for(const [yy,hh] of [[dy-400,150],[dy-220,180]])X.strokeRect&&(X.strokeStyle='rgba(60,10,6,.6)',X.lineWidth=4,X.strokeRect(DX-64,yy,128,hh));
 circ(DX+62,dy-210,8,'#e8c46a');circ(DX,dy-330,7,'#111');// dørhåndtag, kighul
 rect(DX-50,dy-470,100,24,'#caa64e');txt('· · ·',DX,dy-452,18,'#5a3a10');// navneskilt
 // ringeklokke
 const ri=T(3,'ringede'),dk=T(3,'dørklokke');rect(2430,fy-1000+20,26,40,'#caa64e');circ(2443,fy-1000+40,7,t>ri+.3&&t<dk+.8?'#fff2b0':'#7a5a20');
 if(t>dk-.1&&t<dk+1.1){const u=lin(t,dk-.1,dk+1.1);for(let i=0;i<3;i++){const k=cl(u*1.5-i*.25);if(k<=0||k>=1)continue;X.strokeStyle=`rgba(255,235,170,${1-k})`;X.lineWidth=5;X.beginPath();X.arc(2443,fy-960,30+k*120,-.9,.9);X.stroke();X.beginPath();X.arc(2443,fy-960,30+k*120,PI-.9,PI+.9);X.stroke()}}
 // dørmåtte
 X.fillStyle='#6a5236';X.beginPath();X.moveTo(DX-110,dy+8);X.lineTo(DX+110,dy+8);X.lineTo(DX+130,fy-6);X.lineTo(DX-130,fy-6);X.closePath();X.fill();
 txt('VELKOMMEN',DX,fy-16,22,'rgba(30,18,8,.8)',{ls:3})}
function heartC(t){// hjertets tilstand: i brystet -> i hånden -> på måtten -> itu
 const sk=T(3,'skar'),ud=T(3,'ud'),lg=T(4,'lagd'),dm=T(4,'dørmåtte'),itu=T(5,'itu'),end=RINGEND();
 return{sk,ud,lg,dm,itu,end,cut:t>sk-.1&&t<end?lin(t,sk,ud-.05):0,out:t>=ud&&t<end,mat:t>=dm-.02&&t<end,torn:t>=itu&&t<end?eo(lin(t,itu,itu+.5)):0}}
function C_front(t){const fy=FL[1]-28,h=heartC(t);
 const vis=t>LT(3)-.6&&t<LT(6)+.4;
 // hjertet på måtten (bag ham)
 if(h.mat){const pulse=h.torn?1:1+.06*Math.max(0,Math.sin((t-h.dm)*TAU/(BEAT*2)));const my=fy+14;if(h.torn>0)tornHeart(DX,my-40,95,h.torn);else paperHeart(DX,my-40,95,{pulse})}
 if(!vis)return;
 // gang: står ved døren -> bøjer sig -> går til trappen
 const leave=lin(t,T(5,'når')-.2,LT(6)+.3),hx=lerp(2600,2760,leave),dir=leave>.05?1:-1;
 const ri=T(3,'ringede'),ring=t>ri-.15&&t<T(4,'men')?eo(lin(t,ri-.15,ri+.15)):0;
 const bend=t>h.lg-.3&&t<h.dm+.5?bell(t,h.lg-.3,h.dm+.5):0;
 const holdA=h.out&&!h.mat?lerp(1.0,.25,bend):.12,holdE=h.out&&!h.mat?lerp(.7,.05,bend):.16;
 footShadow(hx,fy,90);
 HIM(hx,fy,.82,{dir,ph:leave>0&&leave<1?t*9:0,armF:holdA,elF:holdE,armB:lerp(.05,1.45,ring),elB:lerp(.1,.05,ring),lean:bend*.2,side:1});
 // hullet i brystet + saksen
 const cx=hx+dir*-4,cy=fy-380*.82;
 if(h.cut>0||h.out){X.save();X.translate(hx,fy);X.rotate(bend*.2*dir);X.translate(-hx,-fy);
  if(h.out){X.fillStyle=WALLP.opgang;heartPath(cx,cy,62);X.fill();X.save();heartPath(cx,cy,62);X.clip();X.strokeStyle='rgba(30,16,8,.7)';X.lineWidth=14;heartPath(cx+5,cy+4,62);X.stroke();X.restore();X.strokeStyle='#f6eedc';X.lineWidth=3;heartPath(cx,cy,62);X.stroke()}
  else{X.save();X.setLineDash([h.cut*230,400]);X.strokeStyle='#fff3d0';X.lineWidth=4;heartPath(cx,cy,62);X.stroke();X.restore();
   const a=-PI/2+h.cut*TAU,sx=cx+Math.cos(a)*34,sy=cy+Math.sin(a)*30;scissors(sx,sy,.55,.5+.5*Math.sin(t*28),a+PI*.5)}
  X.restore()}
 // hjertet i hånden / på vej ned
 if(h.out&&!h.mat){const hp=handPos(hx,fy,.82,dir,holdA,holdE),fly=lin(t,h.ud,h.ud+.25);let x=lerp(cx,hp[0],eo(fly)),y=lerp(cy,hp[1]-30,eo(fly));
  if(t>h.lg){const k=eio(lin(t,h.lg,h.dm-.02));x=lerp(hp[0],DX,k);y=lerp(hp[1]-30,fy+14-40,k)}
  paperHeart(x,y,lerp(62,95,lin(t,h.ud,h.dm)),{pulse:1+.08*Math.max(0,Math.sin((t-h.ud)*TAU/(BEAT*2)))})}}
// ---------- D/E: trappen ned, gårddøren, katten, duerne ----------
function stairPath(t){// hans fødder: ned ad trappeløbet (2640,-640)->(3230,0), så til venstre i stuen
 const a=LT(6)-.1,b=LT(7)+.4,c=T(7,'katte')-.3;if(t<a)return null;
 if(t<b){const k=lin(t,a,b);return{x:lerp(2640,3200,k),y:lerp(-640,0,k)-28*(1-k)-28*k,dir:1,walk:1}}
 if(t<c)return{x:lerp(3150,2700,lin(t,b,c)),y:-28,dir:-1,walk:1};
 if(t<LT(8)+.5)return{x:2700,y:-28,dir:-1,walk:0};return null}
function E_back(t){const fy=FL[0],dy=fy-FB,gx=2330;
 // gårddør med glas: gården i regn, skraldespand, cykel, duer
 rect(gx-120,dy-470,240,470,'#2a1f18');const g=X.createLinearGradient(0,dy-450,0,dy);g.addColorStop(0,'#0e1626');g.addColorStop(1,'#1d2a40');X.fillStyle=g;X.fillRect(gx-104,dy-450,208,440);
 X.save();X.beginPath();X.rect(gx-104,dy-450,208,440);X.clip();
 rect(gx-90,dy-140,120,130,'#2f3a2c');rect(gx-96,dy-152,132,16,'#3a4636');// skraldespand
 X.strokeStyle='#0a0f18';X.lineWidth=6;X.beginPath();X.arc(gx+60,dy-50,34,0,TAU);X.stroke();// cykel
 rainIn(gx-104,dy-450,208,440,t,1.6,.35);
 const du=T(7,'duer');for(let i=0;i<3;i++){const fly=t>du-.05+i*.08&&t<LT(8)+1?lin(t,du-.05+i*.08,du+1.0+i*.1):0;
  if(fly<=0)dove(gx-70+i*40,dy-160-i*4,.9,.3,i===1?-1:1)}
 X.restore();
 for(let i=0;i<3;i++){const fly=t>du-.05+i*.08&&t<LT(8)+1?lin(t,du-.05+i*.08,du+1.0+i*.1):0;if(fly<=0)continue;
  dove(gx-70+i*40+fly*(160+i*140),dy-160-fly*560-i*30+Math.sin(fly*9+i)*20,1.3+fly*.4,t*30+i,1)}rect(gx-4,dy-450,8,440,'#2a1f18');rect(gx-104,dy-260,208,8,'#2a1f18');
 // fjer der daler i opgangen
 if(t>du+.2&&t<LT(8)+1.5)for(let i=0;i<5;i++){const r=R(i+9),u=lin(t,du+.2+i*.1,du+1.6+i*.1);if(u<=0||u>=1)continue;ell(gx+120+r()*200+Math.sin(u*8+i)*30,dy-380+u*300,9,4,`rgba(255,255,255,${1-u})`)}}
function E_front(t){const p=stairPath(t);
 // skruer: falder ud af hovedet på "løse skruer" og hopper ned ad trinene
 const ls=T(6,'løse'),sk=T(6,'skruer');
 for(let i=0;i<7;i++){const t0=ls-.1+i*.11;if(t<t0||t>LT(8)+.6)continue;const P0=stairPath(t0);if(!P0)continue;
  const hx=P0.x+20,hy=P0.y-540*.82,u=t-t0,vx=150+i*25;let x=hx+vx*u,yl=x<3230?lerp(-640,0,(x-2640)/590)-6:-6;yl=x<2640?-646:yl;
  let y=hy+300*u*u*3;if(y>yl){const b=Math.abs(Math.sin((u-.25)*8))*60*Math.exp(-u*1.2);y=yl-b}if(x>3600)continue;
  screw(x,y,1.7,u*14+i);if(u<.15)glow(x,y,40,'#ffffff',.5)}
 if(p){footShadow(p.x,p.y,90);const look=t>T(7,'skulderen')-.25&&t<T(7,'katte')-.3;
  HIM(p.x,p.y,.82,{dir:look?1:p.dir,ph:p.walk&&!look?t*9:0,armF:.15,armB:-.1,lean:look?-.05:0})}
 // den sorte kat krydser foran ham
 const ka=T(7,'katte');if(t>ka-.9&&t<ka+1.2){const k=lin(t,ka-.9,ka+1.2);cat(lerp(3250,2050,k),-14,.95,-1,t*12)}}
// ---------- F: hans soveværelse (pæren dør, intet virker) ----------
function F_state(t){const d=T(8,'død'),ing=T(8,'ingenting'),du=T(8,'duer'),end=RINGEND();return{d,ing,du,dead:t>d&&t<end,flick:t>d-.35&&t<d?(STEP%3?1:.2):1}}
function F_back(t){const s=F_state(t),fy=FL[0],fl=fy-FB*.5;
 // seng
 rect(3420,fl-120,520,90,'#2b3550');rect(3420,fl-136,520,22,'#d9d2c4');rect(3400,fl-260,40,260,'#1a1a1a');rect(3440,fl-170,120,40,'#e8e2d6');
 // natbord + telefon (0 %)
 rect(4000,fl-170,120,170,'#3a2a1e');
 // væguret (står stille fra "død")
 const sec=s.dead?s.d:t;X.save();X.translate(3700,fl-430);circ(0,0,56,'#efe8da');X.strokeStyle='#222';X.lineWidth=4;X.beginPath();X.arc(0,0,56,0,TAU);X.stroke();
 X.lineWidth=5;X.beginPath();X.moveTo(0,0);X.lineTo(0,-34);X.stroke();X.lineWidth=2;X.strokeStyle=RED;X.beginPath();X.moveTo(0,0);X.lineTo(Math.sin(sec*TAU/4)*48,-Math.cos(sec*TAU/4)*48);X.stroke();X.restore();
 // kommode + tv
 rect(4300,fl-150,300,150,'#3a2a1e');rect(4330,fl-360,240,200,'#111');}
function F_lit(t){const s=F_state(t),fy=FL[0],fl=fy-FB*.5;
 // pæren i loftet: flimrer og springer på "død"
 const lx=3950,ly=fy-CEIL+CB+150;line([[lx,fy-CEIL+CB],[lx,ly-40]],'#111',3);bulb(lx,ly,s.dead?0:s.flick,s.dead);
 if(t>s.d-.03&&t<s.d+.18){const a=1-lin(t,s.d,s.d+.18);glow(lx,ly,700,'#fff6e0',a);X.strokeStyle=`rgba(255,250,230,${a})`;X.lineWidth=5;for(let i=0;i<10;i++){const an=i/10*TAU;X.beginPath();X.moveTo(lx+Math.cos(an)*40,ly+Math.sin(an)*40);X.lineTo(lx+Math.cos(an)*170,ly+Math.sin(an)*170);X.stroke()}}
 if(s.dead){X.strokeStyle='#bbb';X.lineWidth=3;X.beginPath();X.moveTo(lx-20,ly+8);X.lineTo(lx-6,ly-4);X.lineTo(lx+4,ly+12);X.lineTo(lx+20,ly);X.stroke()}
 if(s.dead&&t<s.d+.8)for(let i=0;i<6;i++){const r=R(i*3),u=lin(t,s.d,s.d+.8);poly([[lx+(r()-.5)*40+(r()-.5)*80*u,ly+u*u*500],[lx+(r()-.5)*40+(r()-.5)*80*u+8,ly+u*u*500+4],[lx+(r()-.5)*40+(r()-.5)*80*u,ly+u*u*500+10]],'rgba(230,230,230,.9)')}
 // tv: sne -> "INGEN SIGNAL" -> sort
 const tvx=4340,tvy=fl-350,on=t<s.ing+.25||t>RINGEND();
 if(t>s.d-.2&&t<RINGEND()){if(t<s.ing){for(let i=0;i<220;i++){const r=R(i+STEP*131);rect(tvx+r()*220,tvy+r()*180,4,4,`rgba(230,235,240,${r()})`)}glow(tvx+110,tvy+90,260,'#b8c8ff',.35)}
  else if(t<s.ing+.6){rect(tvx,tvy,220,180,'#1d2fa8');txt('INGEN',tvx+110,tvy+82,34,'#fff');txt('SIGNAL',tvx+110,tvy+124,34,'#fff');glow(tvx+110,tvy+90,260,'#4060ff',.4)}}
 // telefon på natbordet: 1 % -> 0 % -> slukket
 const px=4060,py=fl-200;rect(px-30,py-56,60,100,'#111');if(t<s.du+.3||t>RINGEND()){const low=t>s.ing;rect(px-25,py-50,50,88,low?'#2a0e0e':'#2e3d56');rect(px-14,py-10,28,14,'#ddd');rect(px-12,py-8,low?(t>s.du?0:3):20,10,low?RED:'#5c5');
  if(low)txt(t>s.du?'0%':'1%',px,py+26,18,RED);glow(px,py,90,low?'#ff4030':'#8ab0ff',.4)}}
function F_front(t){const fy=FL[0]-28;if(t<LT(8)-.8||t>LT(9)+.3)return;footShadow(3960,fy,90);
 HIM(3930,fy,.82,{dir:1,sit:1,armF:.6,elF:1.6,armB:.5,elB:1.7,lean:.28,side:-1,rim:F_state(t).dead?'#9ab8ff':'#ffd9a0'})}
// ---------- G: hans stue, tankerne forsvinder ----------
function G_back(t){const fy=FL[0],fl=fy-FB*.5;rect(5050,fl-240,300,200,'#5a2e24');rect(5040,fl-330,60,300,'#4a241c');rect(5320,fl-200,50,170,'#4a241c');rect(5080,fl-80,10,80,'#222');rect(5320,fl-80,10,80,'#222')}
function G_front(t){const fy=FL[0]-28;if(t<LT(9)-.6||t>LT(10)+.5)return;footShadow(5200,fy,100);
 HIM(5170,fy,.82,{dir:1,sit:1,armF:.9,elF:1.9,armB:.7,elB:1.5,lean:.05});
 const hx=5170+10,hy=fy-560*.82,ta=T(9,'tanker'),fo=T(9,'forsvinde'),st=LT(9)+.2;if(t<st)return;
 const app=eo(lin(t,st,st+.6)),dis=lin(t,fo,fo+1.6);
 // små bobler op mod den store
 [[46,-30,10],[96,-58,15],[150,-78,21]].forEach(([dx,dy,r],i)=>{const k=cl(app*3-i);if(k>0)circ(hx+dx,hy+dy,r*k*(1-dis),`rgba(240,232,215,${.9*(1-dis)})`)});
 // den store tankesky af prikker, der opløses
 const cx=hx+340,cy=hy-70,pul=1+.05*bell(t,ta-.05,ta+.4);
 for(let i=0;i<90;i++){const r=R(i*11+7),a=r()*TAU,rr=Math.sqrt(r())*1,px=cx+Math.cos(a)*rr*175*pul,py=cy+Math.sin(a)*rr*92*pul;
  const dd=cl(dis*1.6-r()*.6),ox=(r()-.3)*260*dd,oy=-(160+r()*300)*dd;circ(px+ox,py+oy,(26+r()*16)*app*(1-dd*.8),`rgba(240,232,215,${.92*(1-dd)})`)}
 if(dis<1){X.save();X.globalAlpha=app*(1-cl(dis*1.4));HER(cx-70,cy+70,.22,{dir:1});paperHeart(cx+70,cy-5,62);
  rect(cx+120,cy-70,44,74,'#c23a2a');X.restore()}}
// ---------- H: tagterrassen med fakler i vinden ----------
function windH(t){return .35+.9*bell(t,T(10,'blafrer')-.3,T(10,'vinden')+1.0)}
function H_back(t){const gy=FL[3],w=windH(t);
 // regn over terrassen (bagved)
 rainIn(3330,gy-1300,4340,1300,t,.9,.32,w*.6);
 // bagrækværk + planter + skorsten
 line([[3330,gy-170],[7670,gy-170]],'#141414',6);for(let x=3360;x<7670;x+=60)line([[x,gy-170],[x,gy-10]],'#141414',3);
 rect(4100,gy-420,140,420,'#3b2a24');rect(4090,gy-430,160,16,'#241815');
 for(const x of[3700,5600,6600])rect(x-40,gy-90,80,90,'#6a3a24'),circ(x,gy-130,60,'#1f3a26');
 [6250,6820,7380].forEach((x,i)=>torch(x,gy-6,t,w*(1+.2*i),i*7))}
function H_front(t){const gy=FL[3]-20,ka=T(10,'kanten');if(t<LT(10)-.7||t>LT(11)+.2)return;
 const hx=lerp(6750,6980,eo(lin(t,LT(10),ka))),w=windH(t);footShadow(hx,gy,90);
 HIM(hx,gy,.82,{dir:1,armF:.35+.1*Math.sin(t*3),armB:-.2,lean:.04*Math.sin(t*1.7)});
 // forreste kant med lavt rækværk (han står ved kanten)
 rect(3330,FL[3]-6,4340,8,'#d7cdb8');line([[6400,FL[3]-120],[7650,FL[3]-120]],'rgba(20,20,20,.9)',5);for(let x=6420;x<7650;x+=90)line([[x,FL[3]-120],[x,FL[3]]],'rgba(20,20,20,.9)',3);
 rainIn(6000,gy-1100,1670,1100,t,.5,.45,w*.6)}
// ---------- I: kvisten – skyggen bliver mindre, hun mangler på billedet ----------
function I_back(t){const fy=FL[3],mi=T(11,'mindre'),kv=T(11,'kvinde');
 // nøgen pære til venstre
 const bx=7880,by=fy-CEIL+CB+240;line([[bx,fy-CEIL+CB],[bx,by-40]],'#111',3);bulb(bx,by,1);
 // hans skygge på væggen (stor -> lille på "mindre")
 const k=lerp(1.25,.42,eo(lin(t,mi-.15,mi+.5)));flatDraw(col=>fig(8520,fy-FB-10,k*.8,{dir:1,col,hat:'hood',seed:240,armF:.1}),'#000',.62);
 // billedramme: de to -> hun forsvinder
 const fx=8720,fyy=fy-470;rect(fx-110,fyy-80,220,160,'#3a2414');rect(fx-98,fyy-68,196,136,'#efe6d6');
 person(fx-36,fyy+56,.18,{hat:'hood',seed:5});const gone=t>kv-.1&&t<RINGEND()?eo(lin(t,kv-.1,kv+.35)):0;
 if(gone<1){X.save();X.globalAlpha=1-gone;person(fx+36,fyy+56,.18,{dress:RED,hat:'bun',seed:6,dir:-1});X.restore()}
 if(gone>0){X.save();X.globalAlpha=gone;X.setLineDash([6,5]);X.strokeStyle='#8a7a66';X.lineWidth=2;X.strokeRect(fx+10,fyy-50,54,104);X.restore()}}
function I_front(t){const fy=FL[3]-28;if(t<LT(11)-.6||t>LT(12)+.1)return;footShadow(8180,fy,90);HIM(8180,fy,.82,{dir:1,armF:.1,armB:-.05,lean:.08})}
// ---------- J: loftsgangen i mørke, lyn ----------
function J_front(t){const fy=FL[3]-28;if(t<LT(12)-.6||t>LT(13)+.2)return;const fa=T(12,'famler'),k=lin(t,LT(12),LT(13));
 const reach=eo(lin(t,fa-.3,fa+.2));footShadow(lerp(9050,9650,k),fy,90);
 HIM(lerp(9050,9650,k),fy,.82,{dir:1,ph:t*6,armF:lerp(.2,1.45,reach),elF:.1,armB:lerp(-.1,1.3,reach),elB:.1,rim:'#bcd0ff'})}
// ---------- K: dukkeværelset – kalender og dukkeæsken ----------
const DAYS=['FREDAG','LØRDAG','SØNDAG','MANDAG','TIRSDAG','ONSDAG','TORSDAG'];
function dayAt(t){const f=T(13,'fredag'),s=T(13,'søndag'),r=T(14,'resten'),v=T(14,'veninde'),end=RINGEND();
 if(t<f-.1||t>end)return{i:-1};if(t<s)return{i:t<(f+s)/2?0:1,tt:t<(f+s)/2?f:(f+s)/2};if(t<r)return{i:2,tt:s};const k=lin(t,r,v-.1);const i=3+Math.min(3,Math.floor(k*4));return{i,tt:r+(i-3)*(v-.1-r)/4}}
function K_back(t){const fy=FL[2],fl=fy-FB*.5;
 // kommode
 rect(10150,fl-260,560,260,'#f3e6ea');for(let i=0;i<2;i++){rect(10170,fl-240+i*120,520,100,'#e7d2d8');circ(10430,fl-190+i*120,8,'#b08a94')}
 // vægkalender (afrivning)
 const cxx=10980,cyy=fl-520,d=dayAt(t);rect(cxx-95,cyy-120,190,240,'#f6f1e8');rect(cxx-95,cyy-120,190,50,RED);txt('DAG',cxx,cyy-82,28,'#fff');
 const idx=Math.max(0,d.i);const grey=idx>=3;txt(d.i<0?'TORSDAG':DAYS[idx],cxx,cyy+20,idx===2||idx===0?40:36,grey?'#8a8a8a':'#1a1a1a');txt(String(17+(d.i<0?6:idx)),cxx,cyy+90,54,grey?'#9a9a9a':RED);
 if(d.i>=0&&t-d.tt<.25){const u=lin(t,d.tt,d.tt+.25);X.save();X.globalAlpha=1-u;X.translate(cxx+u*120,cyy+u*160);X.rotate(u*1.2);rect(-95,-70,190,190,'#f6f1e8');X.restore()}
 // dukkeæsken: pink med plastrude
 const bx=10430,by=fl-260;rect(bx-170,by-300,340,300,'#e8508a');rect(bx-150,by-270,300,250,'rgba(255,240,248,.25)');
 txt('♥ FRE–SØN ♥',bx,by-276,26,'#fff',{ls:2});
 const lg=T(13,'legede'),ba=T(13,'barbie'),ke=T(13,'ken'),re=T(14,'resten'),ve=T(14,'veninde'),end=RINGEND();
 const dance=t>lg-.1&&t<re?bell(t,lg-.1,re):0,apart=t>re&&t<end?eo(lin(t,re,re+1.2)):0;
 // pigen (lys hår, rød kjole) og drengen
 const gx=lerp(bx-40,bx-110,apart)+Math.sin(t*6)*12*dance,kx=lerp(bx+40,bx+105,apart)-Math.sin(t*6)*12*dance;
 doll(gx,by-24,.36,{girl:1,spin:t>ba&&t<ba+.5?lin(t,ba,ba+.5):0,dir:apart>.5?-1:1,wave:apart>.8?Math.sin(t*10):0});doll(kx,by-24,.36,{bow:bell(t,ke-.05,ke+.5),dir:-1});
 if(dance>.2)for(let i=0;i<4;i++){const u=((t*.8+i/4)%1);paperHeart(bx+Math.sin(i*2+t)*60,by-120-u*140,22*(1-u)+6)}
 // skillevæg + "VENINDE"-stempel
 if(apart>0){rect(bx-6,by-250*apart,12,230*apart,'#c99aa8');if(t>ve-.05&&t<end){const s=1+.5*(1-eo(lin(t,ve-.05,ve+.15)));X.save();X.translate(bx,by-140);X.rotate(-.18);X.scale(s,s);
   X.strokeStyle=RED;X.lineWidth=5;X.strokeRect(-92,-26,184,52);txt('VENINDE',0,14,38,RED,{ls:3});X.restore()}}
 X.fillStyle='rgba(255,255,255,.14)';X.beginPath();X.moveTo(bx-150,by-270);X.lineTo(bx-60,by-270);X.lineTo(bx-150,by-140);X.fill()}
function doll(x,y,s,o){X.save();X.translate(x,y);if(o.spin)X.scale(Math.cos(o.spin*TAU),1);X.translate(-x,-y);
 const skin='#f3cdb0';fig(x,y,s,{dir:o.dir||1,col:skin,dress:o.girl?RED:undefined,hat:o.girl?'bun':'cap',capCol:'#3a2a20',seed:o.girl?91:92,armF:o.wave?1.3+.3*o.wave:.2,armB:.1,lean:o.bow?.35*o.bow:0});
 // hår / tøj
 if(o.girl){X.fillStyle='#f2d36b';X.beginPath();X.ellipse(x-4*s*(o.dir||1),y-545*s,36*s,30*s,0,0,TAU);X.fill();X.fillRect(x-30*s*(o.dir||1)-(o.dir<0?0:0),y-545*s,12*s,110*s)}
 else{rect(x-46*s,y-470*s,96*s,240*s,'#2f5fa8');rect(x-40*s,y-232*s,84*s,10*s,'#222')}
 X.restore()}
// ---------- M: brætspillet – START ----------
function M_back(t){const fy=FL[1],fl=fy-FB*.5;rect(12180,fl-170,560,16,'#5a3a22');rect(12200,fl-156,14,156,'#3e2716');rect(12706,fl-156,14,156,'#3e2716');
 // brættet i 2,5D (vippet op mod os)
 const bx=12460,by=fl-176,W2=230,D=120;const P=(u,v)=>[bx+(u-.5)*W2*2+(v-.5)*80,by-v*D*1.3];
 X.fillStyle='#efe2c4';X.beginPath();[[0,0],[1,0],[1,1],[0,1]].forEach(([u,v],i)=>{const p=P(u,v);i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])});X.closePath();X.fill();
 for(let i=0;i<10;i++){const u=.06+i*.088;[[u,.1],[u,.9]].forEach(([uu,vv],j)=>{const p=P(uu,vv);ell(p[0],p[1],20,10,(i+j)%3===0?'#d34a3a':(i+j)%3===1?'#e2b440':'#4a7ac0')})}
 const S=P(.08,.1);ell(S[0],S[1],34,16,RED);txt('START',S[0],S[1]+40,26,'#2a1a10');
 // terning
 const bg=T(15,'begynde');if(t>bg-.2&&t<RINGEND()){const k=lin(t,bg-.2,bg+.6),dx=P(.6,.5);const y=dx[1]-Math.abs(Math.sin(k*9))*80*(1-k);X.save();X.translate(dx[0]-k*60,y);X.rotate(k*8*(1-k));rect(-22,-22,44,44,'#fff');circ(0,0,5,'#111');circ(-11,-11,5,'#111');circ(11,11,5,'#111');X.restore()}
 // hendes røde brik dukker op på START på "hende", hans sorte hopper derhen på "startede"
 const st=T(15,'startede'),he=T(15,'hende');
 if(t>he-.1&&t<RINGEND()){const k=backO(lin(t,he-.1,he+.15));pawn(S[0]+16,S[1]-4,k*1,RED,1)}
 if(t>st-.3&&t<RINGEND()){const k=eo(lin(t,st-.3,st+.1));const from=P(.9,.5);pawn(lerp(from[0],S[0]-22,k),lerp(from[1],S[1],k)-Math.sin(k*PI)*120,1,'#151515',0)}}
function pawn(x,y,s,col,heart){X.save();X.translate(x,y);X.scale(s,s);ell(0,0,22,8,'rgba(0,0,0,.35)');poly([[-20,0],[20,0],[10,-50],[-10,-50]],col);circ(0,-62,16,col);if(heart)paperHeart(0,-100,30);X.restore()}
// ---------- N: det hun sagde bliver hængt op på væggen ("aldrig glemme") ----------
function N_front(t){const fy=FL[1]-28,sa=T(16,'sagde'),al=T(16,'aldrig'),gl=T(16,'glemme');if(t<LT(16)-.6||t>LT(17)+.5)return;
 footShadow(13300,fy,90);HIM(13300,fy,.82,{dir:1,armF:.1,armB:-.05,side:-1});footShadow(13700,fy,90);HER(13700,fy,.82,{dir:-1,armF:.55,elF:.4});
 const fx=13500,fyy=FL[1]-470,app=t>sa-.1?backO(lin(t,sa-.1,sa+.15)):0;if(app<=0)return;
 const k=eio(lin(t,al-.15,gl-.05));// boblen flyver op og bliver til en ramme
 const bx=lerp(13600,fx,k),by=lerp(fy-640,fyy,k),sw=lerp(220,190,k),sh=lerp(130,130,k);
 X.save();X.translate(bx,by);X.scale(app,app);
 if(k>0){const g=X.createLinearGradient(0,-sh/2-22,0,sh/2+22);g.addColorStop(0,'#f2d27a');g.addColorStop(1,'#9a6a22');X.globalAlpha=k;X.fillStyle=g;X.fillRect(-sw/2-22,-sh/2-22,sw+44,sh+44);X.globalAlpha=1;rect(-sw/2-4,-sh/2-4,sw+8,sh+8,'#3a2410')}
 X.fillStyle='#f3ecdf';if(k<1){X.beginPath();X.ellipse(0,0,sw/2,sh/2,0,0,TAU);X.fill();X.globalAlpha=1-k;poly([[30,50],[70,100],[56,44]],'#f3ecdf');X.globalAlpha=1}
 X.save();X.globalAlpha=k;rect(-sw/2,-sh/2,sw,sh,'#f3ecdf');X.restore();
 [-1,0,1].forEach(i=>circ(i*40,0,13,`rgba(20,20,20,${k>.5?.9:.35+.65*Math.max(0,Math.sin(t*9-i))})`));
 if(k>=1){const u=lin(t,gl-.05,gl+.3);if(u<1){X.strokeStyle=`rgba(255,230,160,${1-u})`;X.lineWidth=6;X.strokeRect(-sw/2-22-u*40,-sh/2-22-u*40,sw+44+u*80,sh+44+u*80)}}
 X.restore();if(k>=1){line([[fx,fyy-sh/2-22],[fx-50,fyy-sh/2-70],[fx+50,fyy-sh/2-22]],'#2a1a10',2);circ(fx-50,fyy-sh/2-72,5,'#888')}}
// ---------- stederne (verdens-x) ----------
const SPOTS=[
 {a:0,b:1100,room:'A',back:A_back,front:A_front},{a:1100,b:2100,room:'B',back:B_back,front:B_front},
 {a:2100,b:3300,back:t=>{C_back(t);E_back(t)},front:t=>{C_front(t);E_front(t)}},
 {a:3330,b:4700,room:'F',back:F_back,front:F_front,lit:F_lit},{a:4700,b:6000,room:'G',back:G_back,front:G_front},
 {a:3330,b:7700,back:H_back,front:H_front,top:1},
 {a:7700,b:8900,room:'I',back:I_back,front:I_front},{a:8900,b:9900,room:'J',front:J_front},
 {a:9900,b:11800,room:'K',back:K_back},{a:11800,b:13000,room:'M',back:M_back},{a:13000,b:WD,room:'N',front:N_front}];
// snit-vægge: bygningsgrænser (tykke) og skillevægge (tynde), pr. etage
const WALLS=(()=>{const BX=[0,3300,7700,WD],m=new Map();const add=(e,x)=>{const b=BX.find(v=>Math.abs(v-x)<45);const xx=b??x;m.set(e+':'+xx,[e,xx===WD?WD:xx,b!==undefined?64:36])};
 for(const rm of ROOMS){add(rm.e,rm.x0);add(rm.e,rm.x1)}for(let e=0;e<4;e++){add(e,STAIR.x0);add(e,3300)}return[...m.values()]})();
// ---------- verden: rum -> rekvisitter -> figurer -> mørke -> lys -> snit (vægge/dæk) -> tage ----------
function world(t,C){const z=C.z,x0=C.x-760/z,x1=C.x+760/z;const ks=[];for(let k=Math.floor(x0/WD)-1;k<=Math.floor(x1/WD)+1;k++)ks.push(k);
 // regn bag tagene + fundament
 for(const k of ks){X.save();X.translate(k*WD,0);const a=Math.max(0,x0-k*WD),b=Math.min(WD,x1-k*WD);if(b>a){rainIn(a,-3600,b-a,1700,t,.5,.22);X.fillStyle=HATCH;X.fillRect(a,SLAB,b-a,900);rect(a,SLAB,b-a,6,'#2a2420')}X.restore()}
 const vis=(a,b,k)=>!(a+k*WD>x1||b+k*WD<x0);
 for(const k of ks){X.save();X.translate(k*WD,0);
  for(const rm of ROOMS)if(vis(rm.x0,rm.x1,k)){drawRoom(rm,t);if(!rm.id)furniture(rm)}
  if(vis(STAIR.x0,STAIR.x1,k))stairwell(t);
  for(const s of SPOTS)if(s.back&&vis(s.a,s.b,k))s.back(t);
  for(const s of SPOTS)if(s.front&&vis(s.a,s.b,k)&&!s.top)s.front(t);
  for(const rm of ROOMS)if(vis(rm.x0,rm.x1,k))shadeRoom(rm,roomLight(rm,t));
  for(const s of SPOTS)if(s.lit&&vis(s.a,s.b,k))s.lit(t);
  // snit: etagedæk og vægge
  for(const b of BLD)if(vis(b.x0,b.x1,k)){for(let e=1;e<4;e++)slab(b.x0,b.x1,FL[e]);slab(b.x0,b.x1,0)}
  for(const[e,x,w]of WALLS)if(vis(x-40,x+40,k))wallCut(x,FL[e]-CEIL,FL[e],w);
  roofs(t,x0-k*WD,x1-k*WD);
  for(const s of SPOTS)if(s.front&&s.top&&vis(s.a,s.b,k))s.front(t);
  X.restore()}}
// ---------- skærm-ekstra: lyn, smerte-vignet ----------
function FXEXTRA(t,C){const bl=T(12,'blinde');
 if(t>bl-.05&&t<bl+.35){const a=t<bl+.07?.85:t<bl+.14?.15:t<bl+.2?.6:.6*(1-lin(t,bl+.2,bl+.35));M.fillStyle=`rgba(220,230,255,${a})`;M.fillRect(0,0,W,H)}
 const it=T(5,'itu');if(t>it-.05&&t<it+1.2){const a=bell(t,it-.05,it+1.2);const g=M.createRadialGradient(540,1000,300,540,1000,1250);g.addColorStop(0,'rgba(200,20,20,0)');g.addColorStop(1,`rgba(170,10,10,${.55*a})`);M.fillStyle=g;M.fillRect(0,0,W,H)}
 const d=T(8,'død');if(t>d-.05&&t<d+.5){M.fillStyle=`rgba(0,0,0,${.5*bell(t,d-.05,d+.5)})`;M.fillRect(0,0,W,H)}}
function SHAKES(){return [[T(0,'mand'),4],[T(1,'ovre'),8],[T(1,'tørt'),5],[T(2,'kørt'),10],[T(2,'op'),6],[T(3,'ud'),8],[T(3,'dørklokke'),5],[T(4,'dørmåtte'),7],[T(5,'itu'),13],
 [T(6,'skruer'),6],[T(7,'katte'),5],[T(7,'duer'),6],[T(8,'død'),12],[T(9,'forsvinde'),6],[T(10,'kanten'),8],[T(10,'vinden'),8],[T(11,'kvinde'),8],[T(12,'blinde'),12],
 [T(13,'søndag'),6],[T(13,'ken'),6],[T(14,'veninde'),10],[T(15,'hende'),8],[T(16,'glemme'),8],[T(17,'sagde'),6]]}
function CAMKEYS(){const Tt=T,L=LT;return [
 [0,560,-640,1.0,1450],[L(1)+.2,580,-640,1.02,1450],[Tt(1,'ovre')+.1,640,-650,1.12,1450],[Tt(1,'tørt')-.1,600,-740,1.35,1330],[Tt(1,'nok')+.2,620,-740,1.38,1330],
 [L(2)+.15,1450,-720,1.35,1350],[Tt(2,'trillede')+.2,1420,-780,1.55,1250],[Tt(2,'kørt')-.25,1820,-760,1.4,1300],[Tt(2,'op')+.2,1840,-760,1.35,1300],
 [L(3)+.2,2520,-960,1.6,1150],[Tt(3,'ud')+.15,2500,-960,1.65,1150],[Tt(3,'ringede')-.05,2470,-900,1.3,1250],[Tt(3,'dørklokke')+.35,2460,-900,1.35,1250],
 [Tt(4,'ikke')+.2,2420,-760,1.05,1400],[Tt(4,'lagd')+.1,2380,-720,1.4,1300],[Tt(4,'dørmåtte')+.1,2340,-690,1.8,1200],[Tt(5,'hjertet'),2340,-680,2.05,1150],[Tt(5,'itu')+.3,2340,-680,2.2,1150],
 [L(6)+.25,2820,-470,1.1,1250],[Tt(6,'skruer')+.35,3000,-300,1.12,1250],
 [L(7)+.3,2900,-40,1.1,1450],[Tt(7,'skulderen')+.2,2750,-40,1.2,1450],[Tt(7,'katte')+.15,2600,-60,1.25,1450],[Tt(7,'duer')+.25,2400,-260,1.35,1250],
 [L(8)+.2,3900,-40,1.1,1450],[Tt(8,'død')+.1,3950,-180,1.25,1300],[Tt(8,'ingenting')+.25,4200,-160,1.25,1350],[Tt(8,'duer')+.3,4150,-160,1.3,1350],
 [L(9)+.2,5250,-60,1.08,1450],[Tt(9,'tanker')+.05,5400,-420,1.15,1150],[Tt(9,'forsvinde')+.5,5420,-480,1.12,1100],
 [L(10)+.15,6050,-1150,.6,1250],[Tt(10,'kanten')+.15,6950,-1900,1.1,1450],[Tt(10,'faklerne')+.1,6900,-1960,1.0,1450],[Tt(10,'vinden')+.35,6960,-1960,1.1,1450],
 [L(11)+.25,8300,-1920,1.05,1450],[Tt(11,'mindre')+.2,8420,-2080,1.1,1350],[Tt(11,'kvinde')+.2,8700,-2380,1.75,1150],
 [L(12)+.25,9300,-1920,1.05,1450],[Tt(12,'blinde')+.35,9500,-1920,1.15,1450],
 [L(13)+.2,10550,-1300,1.05,1450],[Tt(13,'søndag')+.1,10800,-1700,1.3,1200],[Tt(13,'barbie')-.15,10430,-1600,1.55,1150],[Tt(13,'ken')+.3,10430,-1600,1.6,1150],[Tt(14,'veninde')+.25,10470,-1580,1.45,1150],
 [L(15)+.25,12400,-700,1.15,1400],[Tt(15,'startede')+.05,12420,-820,1.7,1150],[Tt(15,'hende')+.35,12400,-820,1.8,1150],
 [L(16)+.25,13500,-900,1.15,1000],[Tt(16,'glemme')+.25,13500,-1000,1.3,960],
 [L(17)+.3,560+WD-60,-640,1.0,1450],[TOTAL,560+WD,-640,1.0,1450]]}
