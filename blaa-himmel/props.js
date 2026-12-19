// BLÅ HIMMEL — rekvisitter: papirklip i blåt og guld (blå time), 2,5D med dybde (ext) og klippe-skygger (cut). Alt tegnes i den globale kontekst X.
const mixH=(a,b,k)=>{const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16)),A=h(a),B=h(b);return'#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')};
const rect=(x,y,w,h,c)=>{X.fillStyle=c;X.fillRect(x,y,w,h)};
const circ=(x,y,r,c)=>{X.fillStyle=c;X.beginPath();X.arc(x,y,r,0,TAU);X.fill()};
const poly=(P,c)=>{X.fillStyle=c;X.beginPath();P.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill()};
function glow(x,y,r,col,a){const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');X.save();X.globalAlpha=a;X.globalCompositeOperation='screen';X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r);X.restore()}
function rrect(x,y,w,h,r){X.beginPath();X.moveTo(x+r,y);X.arcTo(x+w,y,x+w,y+h,r);X.arcTo(x+w,y+h,x,y+h,r);X.arcTo(x,y+h,x,y,r);X.arcTo(x,y,x+w,y,r);X.closePath()}
function heartPts(cx,cy,s,n=160){const B=[[[cx,cy+.42*s],[cx-.1*s,cy+.32*s],[cx-.56*s,cy+.02*s],[cx-.5*s,cy-.26*s]],[[cx-.5*s,cy-.26*s],[cx-.44*s,cy-.56*s],[cx-.06*s,cy-.56*s],[cx,cy-.28*s]],[[cx,cy-.28*s],[cx+.06*s,cy-.56*s],[cx+.44*s,cy-.56*s],[cx+.5*s,cy-.26*s]],[[cx+.5*s,cy-.26*s],[cx+.56*s,cy+.02*s],[cx+.1*s,cy+.32*s],[cx,cy+.42*s]]];
 const P=[];B.forEach(b=>{for(let i=0;i<40;i++){const u=i/40,v=1-u;P.push([v*v*v*b[0][0]+3*v*v*u*b[1][0]+3*v*u*u*b[2][0]+u*u*u*b[3][0],v*v*v*b[0][1]+3*v*v*u*b[1][1]+3*v*u*u*b[2][1]+u*u*u*b[3][1]])}});return FIN.resample(P,n)}
function ext(path,dx,dy,side,front,n=8){for(let i=n;i>=1;i--){const k=i/n;X.save();X.translate(dx*k,dy*k);path();X.fillStyle=side[0]==='#'?mix(side,'#000000',.38*k):side;X.fill();X.restore()}path();X.fillStyle=front;X.fill()}
// farvelagt silhuet af en tegnefunktion (skygge på væg, kantlys): tegnes i SHX, farves, lægges på X
function sil(draw,dx,dy,col,a,blur=3,sk=0){const keep=X,m=X.getTransform();SHX.setTransform(1,0,0,1,0,0);SHX.globalCompositeOperation='source-over';SHX.clearRect(0,0,W*SC,H*SC);SHX.setTransform(m);X=SHX;NOSH=1;SHX.save();SHX.translate(dx,dy);if(sk)SHX.transform(1,0,sk,1,0,0);draw();SHX.restore();NOSH=0;
 SHX.globalCompositeOperation='source-in';SHX.setTransform(1,0,0,1,0,0);SHX.fillStyle=col;SHX.fillRect(0,0,W*SC,H*SC);SHX.globalCompositeOperation='source-over';X=keep;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=a;if(blur)X.filter=`blur(${blur*SC}px)`;X.drawImage(SHC,0,0);X.restore()}
const HEADP=[[300,1900],[320,1640],[270,1560],[250,1420],[270,1250],[330,1120],[420,1030],[540,980],[670,975],[790,1010],[880,1080],[930,1170],[945,1270],[935,1340],[990,1440],[1010,1475],[960,1500],[950,1560],[975,1590],[945,1620],[960,1660],[920,1690],[880,1700],[860,1760],[820,1790],[760,1800],[740,1900]];
const pathPts=P=>{X.beginPath();P.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.closePath()};
const mkPat=(w,h,draw)=>{const cv=FIN.mk(w,h),x=cv.getContext('2d');draw(x,w,h);return M.createPattern(cv,'repeat')};
// ---------- palet ----------
const NAVY='#0b1846',NIGHT='#060d2c',COB='#1f48b8',SKY='#4c93ee',SKYL='#a9d3ff',ICE='#e4f6ff',GOLD='#f4c451',GOLD2='#b5832a',CR='#f4eee0',SKIN='#c79a7c',SKIN2='#8e664f';
const gold=(x0,y0,x1,y1)=>{const g=X.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,'#fff1b8');g.addColorStop(.35,GOLD);g.addColorStop(.7,GOLD2);g.addColorStop(1,'#ffe08a');return g};
const chrome=(y0,y1,dark)=>{const g=X.createLinearGradient(0,y0,0,y1);g.addColorStop(0,dark?'#9fb2d8':'#ffffff');g.addColorStop(.45,dark?'#4a5f92':'#c9d6ee');g.addColorStop(.55,dark?'#1a2650':'#6a7ea8');g.addColorStop(1,dark?'#7e93c4':'#e9f0ff');return g};
const pcut=(on,o={})=>cut(on,{col:'rgba(4,12,48,.5)',b:7,x:9,y:12,...o});
// ---------- himmel ----------
function skyBG(top,mid,bot){const g=X.createLinearGradient(0,-80,0,H+80);g.addColorStop(0,top);g.addColorStop(.55,mid);g.addColorStop(1,bot);X.fillStyle=g;X.fillRect(-120,-120,W+240,H+240)}
function stars(T,n=90,seed=3,a=1,y0=-60,y1=H){if(a<=0)return;const r=R(seed);for(let i=0;i<n;i++){const x=r()*(W+120)-60,y=y0+r()*(y1-y0),s=r()*2.8+.7,tw=.55+.45*Math.sin(TAU*(3+i%5)*T/TOTAL+i*1.7);
  X.fillStyle=`rgba(255,249,230,${a*tw*(.45+r()*.55)})`;X.beginPath();X.arc(x,y,s,0,TAU);X.fill();if(s>3.1){X.fillRect(x-s*3,y-.6,s*6,1.2);X.fillRect(x-.6,y-s*3,1.2,s*6)}}}
function cloud(x,y,s,col='#f2f6ff',shade='rgba(70,120,210,.22)',sh=1){X.save();X.translate(x,y);X.scale(s,s);const P=()=>{X.beginPath();[[-150,0,70],[-80,-40,92],[12,-72,112],[112,-30,86],[170,6,58]].forEach(([cx,cy,r])=>{X.moveTo(cx+r,cy);X.arc(cx,cy,r,0,TAU)});X.rect(-205,0,436,62)};
 if(sh)pcut(1,{b:10,x:6,y:14});X.fillStyle=col;P();X.fill();if(sh)pcut(0);X.save();P();X.clip();X.fillStyle=shade;X.fillRect(-220,22,460,60);X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.arc(-6,-108,60,PI*1.1,PI*1.7);X.lineWidth=8;X.strokeStyle='rgba(255,255,255,.6)';X.stroke();X.restore();X.restore()}
// skylag der driver vandret med hele perioder over TOTAL (loop)
function cloudLayer(T,seed,n,y0,y1,s0,s1,k,col,shade){const r=R(seed),span=W+900;for(let i=0;i<n;i++){const x0=r()*span,y=y0+r()*(y1-y0),s=s0+r()*(s1-s0),x=((x0+T*span*k/TOTAL)%span)-450;cloud(x,y,s,col,shade)}}
function sun(x,y,r,a=1){glow(x,y,r*5,'#fff2c4',.55*a);glow(x,y,r*2.4,'#ffffff',.7*a);circ(x,y,r,`rgba(255,250,230,${a})`)}
function moonC(x,y,r,col=CR){X.save();pcut(1,{b:16,x:0,y:0,col:'rgba(244,238,224,.45)'});circ(x,y,r,col);pcut(0);X.globalCompositeOperation='source-atop';circ(x+r*.42,y-r*.25,r*.92,'rgba(11,24,70,.0)');X.restore();
 X.save();X.fillStyle='rgba(170,180,210,.35)';[[.3,-.2,.2],[-.3,.25,.14],[.1,.45,.1]].forEach(([a,b,c])=>{X.beginPath();X.arc(x+a*r,y+b*r,c*r,0,TAU);X.fill()});X.restore()}
// blå planet med ring (bagerste del af ringen før kuglen, forreste efter)
function planet(x,y,r,o={}){const tilt=o.tilt??-.32,hue=o.hue||['#bfe6ff','#3f7ee8','#0d2a7a'];X.save();X.translate(x,y);
 const ring=(back)=>{if(!o.ring)return;X.save();X.rotate(tilt);X.beginPath();X.ellipse(0,0,r*1.9,r*.48,0,back?PI:0,back?TAU:PI);X.lineWidth=r*.16;X.strokeStyle=back?'rgba(244,196,81,.55)':gold(-r*2,0,r*2,0);X.stroke();X.lineWidth=r*.05;X.strokeStyle='rgba(255,240,200,.5)';X.beginPath();X.ellipse(0,0,r*1.62,r*.4,0,back?PI:0,back?TAU:PI);X.stroke();X.restore()};
 ring(1);glow(0,0,r*2.2,hue[1],.35);pcut(1,{b:14,x:10,y:14});const g=X.createRadialGradient(-r*.4,-r*.45,r*.05,0,0,r);g.addColorStop(0,hue[0]);g.addColorStop(.55,hue[1]);g.addColorStop(1,hue[2]);X.fillStyle=g;X.beginPath();X.arc(0,0,r,0,TAU);X.fill();pcut(0);
 X.save();X.beginPath();X.arc(0,0,r,0,TAU);X.clip();X.strokeStyle='rgba(255,255,255,.16)';X.lineWidth=r*.09;for(let i=-2;i<=2;i++){X.beginPath();X.ellipse(0,i*r*.32,r*1.1,r*.09,-.15,0,TAU);X.stroke()}X.restore();
 X.fillStyle='rgba(255,255,255,.5)';X.beginPath();X.ellipse(-r*.38,-r*.42,r*.2,r*.11,-.7,0,TAU);X.fill();ring(0);X.restore()}
// diamant (brillantslebet, set fra siden) med facetter og gnist
function diamond(x,y,s,rot=0,o={}){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);const C=['#ffffff','#d8f4ff','#9fdcff','#62b8f2','#bfeaff','#eaffff'];
 pcut(1,{b:10,x:6,y:10,col:'rgba(4,12,48,.45)'});poly([[-100,-38],[-62,-80],[62,-80],[100,-38],[0,92]],'#bfeaff');pcut(0);
 const top=[[-100,-38],[-62,-80],[-22,-80],[22,-80],[62,-80],[100,-38]];
 [[[-100,-38],[-62,-80],[-40,-38]],[[-62,-80],[-22,-80],[-40,-38]],[[-22,-80],[22,-80],[0,-38]],[[-22,-80],[-40,-38],[0,-38]],[[22,-80],[62,-80],[40,-38]],[[22,-80],[0,-38],[40,-38]],[[62,-80],[100,-38],[40,-38]]].forEach((P,i)=>poly(P,C[(i+2)%6]));
 [[[-100,-38],[-40,-38],[0,92]],[[-40,-38],[0,-38],[0,92]],[[0,-38],[40,-38],[0,92]],[[40,-38],[100,-38],[0,92]]].forEach((P,i)=>poly(P,C[[3,1,4,2][i]]));
 X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=2.5;X.beginPath();X.moveTo(-100,-38);X.lineTo(100,-38);X.stroke();
 X.restore();if(o.spark!==0)sparkle(x+s*70,y-s*70,s*60*(o.spark??1),1,(o.T||0)*2)}
function sparkle(x,y,s,a=1,rot=0){if(s<=0||a<=0)return;X.save();X.translate(x,y);X.rotate(rot);X.globalAlpha*=a;glow(0,0,s*1.3,'#ffffff',.6);X.fillStyle='#ffffff';
 for(const [w,l] of [[s*.12,s],[s*.07,s*.55]]){X.beginPath();X.moveTo(0,-l);X.lineTo(w,0);X.lineTo(0,l);X.lineTo(-w,0);X.closePath();X.fill();X.beginPath();X.moveTo(-l,0);X.lineTo(0,w);X.lineTo(l,0);X.lineTo(0,-w);X.closePath();X.fill();X.rotate(PI/4)}X.restore()}
// ---------- limousinen (hvid stretch, set fra siden, kører mod højre) ----------
function limo(x,y,s,T,o={}){X.save();X.translate(x,y);X.scale(s,s);const night=o.night??1,spin=(o.spin??0);
 X.fillStyle='rgba(2,6,24,.55)';X.beginPath();X.ellipse(0,8,560,26,0,0,TAU);X.fill();
 if(night&&o.lights!==0){X.save();X.globalCompositeOperation='screen';const bg=X.createLinearGradient(520,-90,1200,-40);bg.addColorStop(0,'rgba(255,244,200,.55)');bg.addColorStop(1,'rgba(255,244,200,0)');X.fillStyle=bg;X.beginPath();X.moveTo(520,-110);X.lineTo(1300,-240);X.lineTo(1300,60);X.lineTo(520,-60);X.closePath();X.fill();X.restore()}
 const body=()=>{X.beginPath();X.moveTo(-540,-60);X.quadraticCurveTo(-548,-150,-500,-158);X.lineTo(-380,-166);X.lineTo(-330,-236);X.lineTo(330,-236);X.quadraticCurveTo(372,-234,400,-176);X.lineTo(500,-160);X.quadraticCurveTo(548,-150,550,-92);X.lineTo(550,-40);X.quadraticCurveTo(548,-22,520,-20);X.lineTo(-520,-20);X.quadraticCurveTo(-544,-24,-540,-60);X.closePath()};
 pcut(1,{b:8,x:0,y:10});X.fillStyle=chrome(-236,-20,0);body();X.fill();pcut(0);
 const bg2=X.createLinearGradient(0,-236,0,-20);bg2.addColorStop(0,'#ffffff');bg2.addColorStop(.5,'#e8eef9');bg2.addColorStop(.62,'#b7c6e6');bg2.addColorStop(1,night?'#5a6d9e':'#9fb3dc');X.fillStyle=bg2;body();X.fill();
 // ruder
 const win=(x0,x1)=>{const g=X.createLinearGradient(0,-226,0,-170);g.addColorStop(0,'#2a3a72');g.addColorStop(.5,'#0a1238');g.addColorStop(1,'#1c2a5e');X.fillStyle=g;X.beginPath();X.moveTo(x0,-226);X.lineTo(x1,-226);X.lineTo(x1,-170);X.lineTo(x0,-170);X.closePath();X.fill();X.fillStyle='rgba(180,210,255,.25)';X.beginPath();X.moveTo(x0+20,-226);X.lineTo(x0+50,-226);X.lineTo(x0+20,-170);X.lineTo(x0-10,-170);X.closePath();X.fill()};
 X.fillStyle='#0a1238';X.beginPath();X.moveTo(-370,-170);X.lineTo(-324,-226);X.lineTo(-250,-226);X.lineTo(-250,-170);X.fill();
 for(let i=0;i<5;i++)win(-236+i*112,-140+i*112);X.fillStyle='#0a1238';X.beginPath();X.moveTo(326,-226);X.quadraticCurveTo(360,-222,384,-176);X.lineTo(326,-176);X.closePath();X.fill();
 if(o.door>0){const d=o.door;X.save();glow(70,-120,260,'#ffcf7a',.7*d);X.fillStyle=`rgba(255,214,140,${.9*d})`;X.fillRect(10,-226,120,190);X.restore()}
 // guldlinje + krom
 X.fillStyle=gold(-540,0,540,0);X.fillRect(-530,-104,1070,7);X.fillStyle=chrome(-60,-36,0);X.fillRect(-546,-56,30,22);X.fillRect(520,-62,32,26);
 rect(-536,-150,14,26,'#d23a3a');if(night)glow(-536,-138,70,'#ff4a4a',.6);rr2(526,-148,24,22,6,'#fff6d0');if(night)glow(540,-138,90,'#fff2c0',.8);
 X.strokeStyle='rgba(20,30,70,.25)';X.lineWidth=3;[[-250,-226,-250,-30],[10,-226,10,-30],[130,-226,130,-30],[326,-226,326,-30]].forEach(([a,b,c,d])=>{X.beginPath();X.moveTo(a,b);X.lineTo(c,d);X.stroke()});
 rect(80,-120,28,7,'#9aa8c8');rect(-210,-120,28,7,'#9aa8c8');
 if(o.plate){rr2(-20,-62,110,34,5,'#ffffff');X.strokeStyle='#c22';X.lineWidth=3;rrect(-20,-62,110,34,5);X.stroke();X.font='800 24px Anton';X.fillStyle='#111';X.textAlign='center';X.fillText(o.plate,35,-36)}
 for(const wx of[-380,380]){circ(wx,-22,60,'#0b0f22');X.save();X.translate(wx,-22);X.rotate(spin);const g=X.createRadialGradient(-8,-8,4,0,0,40);g.addColorStop(0,'#ffffff');g.addColorStop(1,'#8796b8');circ(0,0,40,g);X.strokeStyle='#5a6888';X.lineWidth=5;for(let k=0;k<6;k++){X.rotate(PI/3);X.beginPath();X.moveTo(8,0);X.lineTo(36,0);X.stroke()}circ(0,0,10,gold(-10,-10,10,10));X.restore()}
 if(o.door>0){X.save();X.translate(130,-30);X.transform(1-.6*o.door,0,-.5*o.door*0,1,0,0);X.translate(-130,30);X.fillStyle='rgba(255,255,255,.95)';X.fillRect(10,-232,120,212);X.fillStyle='#0a1238';X.fillRect(18,-226,104,54);X.restore()}
 X.restore()}
function rr2(x,y,w,h,r,c){rrect(x,y,w,h,r);X.fillStyle=c;X.fill()}
// ---------- profiler ----------
function manHead(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);X.rotate(o.tilt||0);X.translate(-630,-1440);const P=HEADP.slice(0,-1);
 pcut(1,{b:10,x:8,y:12});X.fillStyle=o.col||NAVY;pathPts(P);X.fill();pcut(0);
 X.strokeStyle=o.rim||GOLD;X.lineWidth=9;X.lineJoin='round';X.beginPath();HEADP.slice(9,26).forEach(([px,py],i)=>i?X.lineTo(px,py):X.moveTo(px,py));X.stroke();
 if(o.fade){X.fillStyle='#16224f';X.beginPath();X.moveTo(560,990);X.bezierCurveTo(700,960,860,1000,920,1120);X.lineTo(870,1150);X.bezierCurveTo(800,1060,680,1040,560,1060);X.closePath();X.fill()}
 if(o.eye!==0){X.fillStyle='#e9e2d6';X.beginPath();X.ellipse(892,1318,18,9,-.1,0,TAU);X.fill();circ(898,1318,6,'#0a0f2a')}
 X.restore()}
// hendes hoved i profil (kigger mod venstre), langt hår der blæser
function herHead(x,y,s,T,o={}){X.save();X.translate(x,y);X.scale(s*(o.flip?-1:1),s);const wv=(o.wind||0),hw=Math.sin(T*3)*8*(1+wv);
 X.fillStyle=o.hair||'#1a2a6e';pcut(1,{b:10,x:8,y:12});X.beginPath();X.moveTo(-110,-205);X.bezierCurveTo(-20,-270,140,-250,170,-120);X.bezierCurveTo(210,20+hw,230+wv*120,200,260+wv*260,420+hw*2);
 X.bezierCurveTo(160+wv*160,400,100,330,60,250);X.lineTo(40,0);X.bezierCurveTo(-20,-150,-90,-170,-110,-205);X.closePath();X.fill();pcut(0);
 const F=[[-118,-200],[-128,-150],[-140,-92],[-130,-72],[-150,-34],[-184,8],[-152,30],[-164,52],[-152,62],[-162,80],[-144,100],[-140,128],[-104,164],[-92,236],[-100,380],[64,380],[70,190],[120,60],[110,-120],[40,-210]];
 X.fillStyle=o.col||NAVY;pathPts(F);X.fill();X.strokeStyle=o.rim||ICE;X.lineWidth=6;X.lineJoin='round';X.beginPath();F.slice(0,14).forEach(([px,py],i)=>i?X.lineTo(px,py):X.moveTo(px,py));X.stroke();
 X.fillStyle=o.hair||'#1a2a6e';X.beginPath();X.moveTo(-122,-196);X.bezierCurveTo(-60,-250,60,-230,110,-110);X.bezierCurveTo(70,-150,-20,-180,-122,-196);X.fill();
 X.strokeStyle='rgba(160,200,255,.35)';X.lineWidth=4;for(let i=0;i<5;i++){X.beginPath();X.moveTo(20+i*30,-200+i*20);X.bezierCurveTo(150+i*10,-60,190+wv*80,150,220+wv*200+i*8,360);X.stroke()}
 X.fillStyle='#0a0f2a';X.beginPath();X.ellipse(-112,-72,13,5,.2,0,TAU);X.fill();X.strokeStyle='#0a0f2a';X.lineWidth=4;X.beginPath();X.moveTo(-126,-76);X.lineTo(-140,-84);X.stroke();
 if(o.earring)diamond(-40,40,.16,0,{spark:o.earring,T});X.restore()}
// ---------- spillekort (bagsiden) ----------
function cardBack(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);pcut(1,{b:6,x:4,y:6});rr2(-70,-100,140,200,12,'#f8f4ea');pcut(0);rr2(-60,-90,120,180,8,NAVY);
 X.save();rrect(-60,-90,120,180,8);X.clip();X.strokeStyle=GOLD;X.lineWidth=2.5;for(let i=-8;i<8;i++){X.beginPath();X.moveTo(-60+i*20,-90);X.lineTo(60+i*20,90);X.moveTo(60-i*20,-90);X.lineTo(-60-i*20,90);X.stroke()}X.restore();
 X.strokeStyle=GOLD;X.lineWidth=3;rrect(-52,-82,104,164,6);X.stroke();circ(0,0,22,NAVY);X.fillStyle=GOLD;X.font='28px Anton';X.textAlign='center';X.fillText('♠',0,10);X.restore()}
// ---------- glas (coupe) med passionsfrugt ----------
function coupe(x,y,s,fill=1,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);const liq=o.liq||'#ffb347';
 pcut(1,{b:6,x:6,y:8});X.fillStyle='rgba(220,240,255,.22)';X.beginPath();X.moveTo(-120,-60);X.quadraticCurveTo(-110,40,0,46);X.quadraticCurveTo(110,40,120,-60);X.closePath();X.fill();pcut(0);
 if(fill>0){X.save();X.beginPath();X.moveTo(-120,-60);X.quadraticCurveTo(-110,40,0,46);X.quadraticCurveTo(110,40,120,-60);X.closePath();X.clip();const lv=46-106*fill;const g=X.createLinearGradient(0,lv,0,46);g.addColorStop(0,liq);g.addColorStop(1,mixH(liq,'#000000',.25));X.fillStyle=g;X.fillRect(-130,lv,260,120);
  const r=R(o.seed||3);for(let i=0;i<14;i++){const bx=-90+r()*180,by=46-((r()*106+(o.T||0)*60*(1+r()))%106);if(by>lv)circ(bx,by,2+r()*4,'rgba(255,255,255,.55)')}X.restore()}
 X.strokeStyle='rgba(235,248,255,.9)';X.lineWidth=5;X.beginPath();X.moveTo(-120,-60);X.quadraticCurveTo(-110,40,0,46);X.quadraticCurveTo(110,40,120,-60);X.stroke();X.beginPath();X.ellipse(0,-60,120,14,0,0,TAU);X.stroke();
 rect(-6,44,12,150,'rgba(225,242,255,.85)');X.beginPath();X.ellipse(0,198,66,13,0,0,TAU);X.fillStyle='rgba(225,242,255,.85)';X.fill();
 X.fillStyle='rgba(255,255,255,.5)';X.beginPath();X.ellipse(-78,-20,8,30,.3,0,TAU);X.fill();
 if(o.passion){X.save();X.translate(96,-66);X.rotate(.5);circ(0,0,34,'#5b1f4a');circ(0,0,27,'#ffd23f');const r=R(9);for(let i=0;i<12;i++)circ((r()-.5)*36,(r()-.5)*36,3.2,'#1a0d06');X.restore()}
 X.restore()}
function shades(x,y,s,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);for(const sx of[-1,1]){X.save();X.scale(sx,1);const g=X.createLinearGradient(0,-40,0,50);g.addColorStop(0,'#2b3d7a');g.addColorStop(.5,'#0a1030');g.addColorStop(1,'#3b5cb0');X.fillStyle=g;X.beginPath();X.moveTo(18,-30);X.quadraticCurveTo(70,-40,118,-30);X.quadraticCurveTo(124,30,80,48);X.quadraticCurveTo(28,52,20,0);X.closePath();X.fill();
  X.strokeStyle=GOLD;X.lineWidth=6;X.stroke();X.fillStyle='rgba(255,255,255,.35)';X.beginPath();X.ellipse(56,-10,22,8,-.4,0,TAU);X.fill();X.restore()}X.strokeStyle=GOLD;X.lineWidth=6;X.beginPath();X.moveTo(-20,-24);X.quadraticCurveTo(0,-34,20,-24);X.stroke();X.restore()}
// ---------- København: tage, spir og rundt tårn i papirlag ----------
function kbh(T,by,lit=1,seed=5){const r=R(seed);const lay=(dy,col,win,sc)=>{let x=-80;while(x<W+80){const w=(70+r()*90)*sc,h=(160+r()*260)*sc,kind=r();X.fillStyle=col;
  if(kind<.12){X.fillRect(x,by-h-dy,w*1.2,h);X.beginPath();X.ellipse(x+w*.6,by-h-dy,w*.6,w*.25,0,PI,TAU);X.fill();rect(x+w*.55,by-h-dy-w*.25-60*sc,8*sc,60*sc,col);x+=w*1.2}
  else if(kind<.22){X.fillRect(x,by-h-dy,w,h);poly([[x,by-h-dy],[x+w/2,by-h-dy-200*sc],[x+w,by-h-dy]],'#2f7f74');x+=w}
  else{X.fillRect(x,by-h-dy,w,h);const st=4;for(let k=0;k<st;k++)X.fillRect(x+k*w/(2*st),by-h-dy-k*18*sc,w-k*w/st,18*sc);x+=w}
  if(win&&lit>0)for(let wy=by-h-dy+30*sc;wy<by-dy-20;wy+=46*sc)for(let wx=x-w+14*sc;wx<x-18*sc;wx+=34*sc)if(r()<.42)rect(wx,wy,14*sc,22*sc,`rgba(255,${200+r()*40|0},${120+r()*60|0},${lit*(.5+r()*.5)})`);x+=4}};
 pcut(1,{b:6,x:0,y:-8});lay(240,'#17266a',0,.8);pcut(0);pcut(1);lay(120,'#0f1c55',1,1);pcut(0);pcut(1);lay(0,'#0a1442',1,1.15);pcut(0)}
// ---------- skilte, lyn, livredder-tårn ----------
function roadSign(x,y,s,txt,arrow=1){X.save();X.translate(x,y);X.scale(s,s);rect(-8,0,16,420,'#8892a8');pcut(1);rr2(-230,-120,460,150,14,'#1d52c4');pcut(0);X.strokeStyle='#ffffff';X.lineWidth=7;rrect(-218,-108,436,126,9);X.stroke();
 X.fillStyle='#fff';X.font='64px Anton';X.textAlign='left';X.fillText(txt,-190,-18);if(arrow){X.save();X.translate(170,-44);X.beginPath();X.moveTo(-34,-14);X.lineTo(6,-14);X.lineTo(6,-34);X.lineTo(40,0);X.lineTo(6,34);X.lineTo(6,14);X.lineTo(-34,14);X.closePath();X.fill();X.restore()}X.restore()}
function bolt(x,y,s,a=1){if(a<=0)return;X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha*=a;glow(0,0,520,'#fff6c8',.8);const P=[[-40,-420],[90,-420],[20,-120],[130,-120],[-80,380],[-10,40],[-110,40]];poly(P,'#fff7d6');X.strokeStyle=GOLD;X.lineWidth=10;pathPts(P);X.stroke();X.restore()}
function tower(x,by,s){X.save();X.translate(x,by);X.scale(s,s);X.strokeStyle='#e9eef8';X.lineWidth=12;[[-70,0,-55,-240],[70,0,55,-240],[-20,0,-20,-240],[20,0,20,-240]].forEach(([a,b,c,d])=>{X.beginPath();X.moveTo(a,b);X.lineTo(c,d);X.stroke()});
 pcut(1);X.save();X.beginPath();X.rect(-90,-420,180,190);X.clip();for(let i=0;i<9;i++)rect(-90+i*20,-420,20,190,i%2?'#ffffff':'#2a66d8');X.restore();pcut(0);poly([[-110,-420],[0,-470],[110,-420]],'#e9eef8');rect(-40,-380,80,70,'#0c1a4a');X.restore()}
