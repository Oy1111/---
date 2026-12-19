// BLITZ – rekvisitter til "Hvor fuck er min drink": engangskamera til en fest. Hårdt blitzlys forfra, skarp blitzskygge bagved,
// mørk baggrund der falder af, røde øjne, orange datostempel. Alt tegnet i kode (ingen fotos, ingen rigtige personer).
const mixH=(a,b,k)=>{const h=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16));const A=h(a),C=h(b);return'#'+A.map((v,i)=>Math.round(lerp(v,C[i],cl(k))).toString(16).padStart(2,'0')).join('')};
const rect=(x,y,w,h,c)=>{X.fillStyle=c;X.fillRect(x,y,w,h)};
const circ=(x,y,r,c)=>{X.fillStyle=c;X.beginPath();X.arc(x,y,Math.max(0,r),0,TAU);X.fill()};
const poly=(P,c)=>{X.fillStyle=c;X.beginPath();P.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.closePath();X.fill()};
const pathPts=P=>{X.beginPath();P.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.closePath()};
function rrect(x,y,w,h,r){X.beginPath();X.moveTo(x+r,y);X.arcTo(x+w,y,x+w,y+h,r);X.arcTo(x+w,y+h,x,y+h,r);X.arcTo(x,y+h,x,y,r);X.arcTo(x,y,x+w,y,r);X.closePath()}
function rr2(x,y,w,h,r,c){rrect(x,y,w,h,r);X.fillStyle=c;X.fill()}
function glow(x,y,r,col,a){if(a<=0)return;const g=X.createRadialGradient(x,y,0,x,y,r);const h=col.replace('#','');const [R1,G1,B1]=[0,2,4].map(i=>parseInt(h.substr(i,2),16));
 g.addColorStop(0,`rgba(${R1},${G1},${B1},${a})`);g.addColorStop(1,`rgba(${R1},${G1},${B1},0)`);X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r)}
function limb(a,b,w,col,bend=20,edge=1){if(edge){X.strokeStyle='rgba(0,0,0,.22)';X.lineWidth=w+7;X.lineCap='round';X.beginPath();X.moveTo(a[0],a[1]);X.quadraticCurveTo((a[0]+b[0])/2+bend*.5,(a[1]+b[1])/2+bend,b[0],b[1]);X.stroke()}X.strokeStyle=col;X.lineWidth=w;X.lineCap='round';X.beginPath();X.moveTo(a[0],a[1]);X.quadraticCurveTo((a[0]+b[0])/2+bend*.5,(a[1]+b[1])/2+bend,b[0],b[1]);X.stroke();X.lineCap='butt'}
// ---------- palet ----------
const BLK='#09080b',WALL='#2b2631',FLW='#fff4e2',ORG='#ff8a2a',ORG2='#ff5a1f',PINK='#ff4f8b',LIME='#a6e25a',SKN='#c98d68',SKN2='#9c6447',SKNL='#e8b393',HAIR='#17110f',
 TEE='#e6dfd2',DRESS='#d8263f',GOLDC='#f2c14e',DENIM='#2c4d86';
// blitzskygge: hård skygge forskudt ned/højre (blitzen sidder over objektivet)
const fsh=(on,o={})=>cut(on,{col:'rgba(0,0,0,.62)',b:9,x:24,y:20,...o});
// ---------- baggrunde ----------
function flashBG(T,col=WALL,cx=540,cy=1120,r=1250){X.fillStyle=BLK;X.fillRect(-160,-160,W+320,H+320);const g=X.createRadialGradient(cx,cy,60,cx,cy,r);
 g.addColorStop(0,col);g.addColorStop(.55,mixH(col,BLK,.55));g.addColorStop(1,BLK);X.fillStyle=g;X.fillRect(-160,-160,W+320,H+320)}
// fest-lys i baggrunden (uskarpe farveklatter), periodisk over TOTAL
function partyBokeh(T,seed=3,n=14,a=1,y0=200,y1=1300){const r=R(seed);X.save();X.globalCompositeOperation='screen';for(let i=0;i<n;i++){const x=r()*W,y=y0+r()*(y1-y0),rad=40+r()*110,
  c=[[255,79,139],[255,138,42],[90,140,255],[166,226,90]][i%4],tw=.55+.45*Math.sin(TAU*(2+i%4)*T/TOTAL+i);const g=X.createRadialGradient(x,y,0,x,y,rad);
  g.addColorStop(0,`rgba(${c},${.32*a*tw})`);g.addColorStop(1,`rgba(${c},0)`);X.fillStyle=g;X.fillRect(x-rad,y-rad,2*rad,2*rad)}X.restore()}
function floorPlane(y,col='#1b171d'){const g=X.createLinearGradient(0,y,0,H+160);g.addColorStop(0,col);g.addColorStop(1,BLK);X.fillStyle=g;X.fillRect(-160,y,W+320,H+160-y)}
// ---------- figurer (generiske, ikke rigtige personer) ----------
// hoved: x,y = midten af hovedet. o.red = røde øjne (blitz), o.look = pupil-forskydning, o.mouth: 'smile'|'open'|'o'|'flat', o.brow: vinkel
function face(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);X.rotate(o.tilt||0);const sk=o.skin||SKN;
 fsh(1);X.fillStyle=sk;X.beginPath();X.ellipse(0,0,78,96,0,0,TAU);X.fill();fsh(0);rr2(-34,70,68,70,20,sk);
 circ(-76,6,15,sk);circ(76,6,15,sk);
 X.fillStyle='rgba(255,255,255,.28)';X.beginPath();X.ellipse(-24,-34,30,22,-.4,0,TAU);X.fill();// blitz-glans i panden
 const lk=o.look||[0,0],bl=o.blink||0;
 for(const ex of[-30,30]){X.fillStyle='#f6efe6';X.beginPath();X.ellipse(ex,-6,16,11*(1-bl),0,0,TAU);X.fill();if(bl<.8){circ(ex+lk[0]*6,-6+lk[1]*4,7.5,o.red?'#e0161e':'#1a1210');if(o.red)glow(ex+lk[0]*6,-6,22,'#ff2a20',.8);circ(ex+lk[0]*6-2,-8,2.4,'#fff')}}
 X.strokeStyle=HAIR;X.lineWidth=7;X.lineCap='round';const br=o.brow||0;for(const sx of[-1,1]){X.beginPath();X.moveTo(sx*14,-30-br*sx*0+br*6);X.lineTo(sx*46,-34-br*8);X.stroke()}
 X.strokeStyle=SKN2;X.lineWidth=5;X.beginPath();X.moveTo(0,-2);X.lineTo(-6,26);X.lineTo(4,30);X.stroke();
 const m=o.mouth||'flat';X.fillStyle='#5a1d1d';X.strokeStyle='#5a1d1d';X.lineWidth=6;
 if(m==='smile'){X.beginPath();X.moveTo(-26,48);X.quadraticCurveTo(0,68,26,48);X.stroke()}
 else if(m==='open'){X.beginPath();X.ellipse(0,54,22,16,0,0,TAU);X.fill();rr2(-14,42,28,7,3,'#f4efe6')}
 else if(m==='o'){X.beginPath();X.ellipse(0,54,11,13,0,0,TAU);X.fill()}
 else if(m==='grit'){rr2(-26,46,52,16,6,'#f4efe6');X.strokeStyle='#5a1d1d';X.lineWidth=3;X.strokeRect(-26,46,52,16)}
 else{X.beginPath();X.moveTo(-20,52);X.lineTo(20,52);X.stroke()}
 X.lineCap='butt';X.restore()}
// ham: kasket bagfrem, sort tee, guldkæde. x,y = halsens bund. arme: [skulder->hånd] gives som punkter relativt til (x,y) i s-skala
function guy(x,y,s,T,o={}){X.save();X.translate(x,y);X.scale(s,s);const sh=o.shrug||0;
 const hL=o.hL||[-170,330],hR=o.hR||[170,330];
 fsh(1);X.fillStyle=TEE;X.beginPath();X.moveTo(-60,24);X.quadraticCurveTo(-130,34-sh*30,-168,70-sh*26);X.quadraticCurveTo(-196,110,-178,250);X.lineTo(-150,640);X.lineTo(150,640);X.lineTo(178,250);X.quadraticCurveTo(196,110,168,70-sh*26);X.quadraticCurveTo(130,34-sh*30,60,24);X.quadraticCurveTo(0,60,-60,24);X.fill();fsh(0);
 {const g=X.createLinearGradient(-180,0,180,0);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.6,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(60,40,30,.28)');X.fillStyle=g;X.fillRect(-200,20,400,640)}
 X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=8;X.beginPath();X.moveTo(-60,26);X.quadraticCurveTo(0,64,60,26);X.stroke();X.lineWidth=4;X.beginPath();X.moveTo(-120,420);X.quadraticCurveTo(-60,450,-20,410);X.moveTo(40,500);X.quadraticCurveTo(90,520,130,480);X.stroke();
 X.fillStyle='rgba(60,40,30,.10)';X.beginPath();X.ellipse(90,260,80,240,0,0,TAU);X.fill();X.strokeStyle='rgba(0,0,0,.12)';X.lineWidth=4;X.beginPath();X.moveTo(-40,330);X.quadraticCurveTo(0,360,40,330);X.stroke();
 X.strokeStyle=GOLDC;X.lineWidth=7;X.beginPath();X.moveTo(-60,30);X.quadraticCurveTo(0,140,60,30);X.stroke();circ(0,112,13,GOLDC);
 if(!o.noArmL){limb([-150,70-sh*30],hL,62,TEE,o.bendL??30);circ(hL[0],hL[1],30,SKN)}
 if(!o.noArmR){limb([150,70-sh*30],hR,62,TEE,o.bendR??30);circ(hR[0],hR[1],30,SKN)}
 const hy=-110-sh*26;face(0,hy,1,{...o,skin:SKN});
 // kasket bagfrem
 X.fillStyle='#1d1a22';X.beginPath();X.ellipse(0,hy-58,86,52,0,PI,TAU);X.fill();rr2(-84,hy-64,168,22,8,'#1d1a22');rr2(40,hy-66,70,18,8,'#0f0d12');X.fillStyle=ORG;X.fillRect(-12,hy-104,24,8);
 X.restore()}
// hende: langt mørkt hår, rød top, guldringe
function girl(x,y,s,T,o={}){X.save();X.translate(x,y);X.scale(s,s);const sh=o.shrug||0,hy=-110-sh*30,sway=Math.sin(T*2.2)*6*(o.sway||0);
 X.fillStyle=HAIR;X.beginPath();X.moveTo(-92,hy-40);X.bezierCurveTo(-150,hy+120,-140,200,-110+sway,330);X.lineTo(110+sway,330);X.bezierCurveTo(140,200,150,hy+120,92,hy-40);X.closePath();X.fill();
 const hL=o.hL||[-150,330],hR=o.hR||[150,330];
 fsh(1);X.fillStyle=o.top||DRESS;X.beginPath();X.moveTo(-120,50-sh*34);X.bezierCurveTo(-170,120,-150,330,-140,620);X.lineTo(140,620);X.bezierCurveTo(150,330,170,120,120,50-sh*34);X.quadraticCurveTo(0,90,-120,50-sh*34);X.fill();fsh(0);
 X.fillStyle='rgba(255,255,255,.12)';X.beginPath();X.ellipse(-40,220,60,150,0,0,TAU);X.fill();
 if(!o.noArmL){limb([-118,80-sh*34],hL,50,SKN,o.bendL??30);circ(hL[0],hL[1],26,SKN)}
 if(!o.noArmR){limb([118,80-sh*34],hR,50,SKN,o.bendR??30);circ(hR[0],hR[1],26,SKN)}
 face(0,hy,.92,{...o,skin:SKN});
 X.fillStyle=HAIR;X.beginPath();X.moveTo(-84,hy-20);X.bezierCurveTo(-90,hy-120,90,hy-130,84,hy-20);X.bezierCurveTo(40,hy-80,-20,hy-90,-84,hy-20);X.fill();
 X.strokeStyle=GOLDC;X.lineWidth=5;for(const sx of[-1,1]){X.beginPath();X.arc(sx*72,hy+34,16,0,TAU);X.stroke()}
 X.restore()}
// silhuet-person (mængden i baggrunden), lyst lidt op af blitzen forfra
function crowdP(x,y,s,col='#1d1a22',o={}){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=col;X.beginPath();X.ellipse(0,-150,50,60,0,0,TAU);X.fill();
 X.beginPath();X.moveTo(-110,300);X.bezierCurveTo(-110,-20,-70,-70,0,-76);X.bezierCurveTo(70,-70,110,-20,110,300);X.fill();
 if(o.arms){X.strokeStyle=col;X.lineWidth=34;X.lineCap='round';for(const sx of[-1,1]){X.beginPath();X.moveTo(sx*80,-30);X.lineTo(sx*(130+o.arms*20),-230-o.arms*40);X.stroke()}X.lineCap='butt'}
 if(o.rim){X.strokeStyle=o.rim;X.lineWidth=4;X.beginPath();X.ellipse(0,-150,52,62,0,PI*1.1,PI*1.9);X.stroke()}X.restore()}
// ---------- drinken (den røde tråd) ----------
// highball med is, lime og pink sugerør. o.level 0..1, o.ghost = kun stiplet omrids, o.alpha
function drink(x,y,s,o={}){X.save();X.translate(x,y);X.rotate(o.rot||0);X.scale(s,s);if(o.alpha!==undefined)X.globalAlpha*=o.alpha;
 const gl=[[-70,-200],[70,-200],[60,120],[-60,120]];
 if(o.ghost){X.setLineDash([16,12]);X.strokeStyle=o.ghostCol||'rgba(255,244,226,.85)';X.lineWidth=7;pathPts(gl);X.stroke();X.setLineDash([]);X.restore();return}
 const lv=o.level??.8;fsh(1,{x:18,y:14});X.fillStyle='rgba(220,235,255,.16)';pathPts(gl);X.fill();fsh(0);
 X.save();pathPts(gl);X.clip();const top=120-320*lv;const g=X.createLinearGradient(0,top,0,120);g.addColorStop(0,'#ffb04a');g.addColorStop(1,'#ff4f6b');X.fillStyle=g;X.fillRect(-80,top,160,330);
 [[-30,top+30,-.2],[22,top+60,.3],[-10,top+110,.1]].forEach(([ix,iy,r])=>{if(iy<110){X.save();X.translate(ix,iy);X.rotate(r);rr2(-26,-26,52,52,8,'rgba(235,248,255,.55)');X.restore()}});
 X.fillStyle='rgba(255,255,255,.55)';X.fillRect(-58,-190,12,300);X.restore();
 X.save();X.translate(20,-10);X.rotate(.22);rr2(-8,-300,16,340,6,PINK);rect(-8,-300,16,40,'#ff86b0');X.restore();
 X.save();X.translate(-62,-196);X.rotate(-.5);X.fillStyle=LIME;X.beginPath();X.arc(0,0,44,0,PI);X.fill();X.fillStyle='#e9ffd0';X.beginPath();X.arc(0,0,34,0,PI);X.fill();X.restore();
 X.strokeStyle='rgba(255,255,255,.95)';X.lineWidth=6;pathPts(gl);X.stroke();X.beginPath();X.ellipse(0,-200,70,10,0,0,TAU);X.stroke();
 X.fillStyle='rgba(255,255,255,.6)';for(let i=0;i<6;i++)circ(-40+i*16,-60+(i*37)%120,4,'rgba(255,255,255,.55)');X.restore()}
function wetRing(x,y,s,a=1){X.save();X.translate(x,y);X.scale(s,s*.32);X.strokeStyle=`rgba(200,220,255,${.5*a})`;X.lineWidth=10;X.beginPath();X.arc(0,0,64,0,TAU);X.stroke();X.lineWidth=4;X.beginPath();X.arc(0,0,52,0,TAU*.8);X.stroke();X.restore()}
function qmark(x,y,s,col=ORG,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.font=`${Math.round(220*s)}px Anton`;X.textAlign='center';X.fillStyle='rgba(0,0,0,.6)';X.fillText('?',14*s,14*s+80*s);X.fillStyle=col;X.fillText('?',0,80*s);X.restore()}
// ---------- tandlægen ----------
function tooth(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const P=()=>{X.beginPath();X.moveTo(-170,-120);X.bezierCurveTo(-200,-230,-80,-260,-40,-200);X.quadraticCurveTo(0,-180,40,-200);X.bezierCurveTo(80,-260,200,-230,170,-120);
  X.bezierCurveTo(160,0,150,60,120,140);X.bezierCurveTo(100,240,70,320,40,300);X.bezierCurveTo(20,250,20,150,0,140);X.bezierCurveTo(-20,150,-20,250,-40,300);X.bezierCurveTo(-70,320,-100,240,-120,140);X.bezierCurveTo(-150,60,-160,0,-170,-120);X.closePath()};
 fsh(1,{b:12,x:28,y:24});X.fillStyle='#fbf8f1';P();X.fill();fsh(0);X.save();P();X.clip();X.fillStyle='rgba(180,170,150,.25)';X.beginPath();X.ellipse(90,60,90,260,.2,0,TAU);X.fill();X.fillStyle='rgba(255,255,255,.8)';X.beginPath();X.ellipse(-90,-140,40,26,-.5,0,TAU);X.fill();X.restore();
 const holes=[[-80,-150,30],[30,-90,24],[-20,0,20]];holes.forEach(([hx,hy,hr],i)=>{const f=(o.fill||[0,0,0])[i];circ(hx,hy,hr,'#3a2a1e');circ(hx,hy,hr*.7,'#21160f');if(f>0){circ(hx,hy,hr*1.05*f,'#e9eef5');circ(hx-hr*.3*f,hy-hr*.3*f,hr*.3*f,'#ffffff')}});
 if(o.face){X.fillStyle='#3a2a1e';circ(-60,-40,12,'#2a1e16');circ(50,-40,12,'#2a1e16');X.strokeStyle='#2a1e16';X.lineWidth=7;X.beginPath();X.arc(-5,10,30,.2,PI-.2);X.stroke()}
 X.restore()}
function drill(x,y,s,rot,T,on){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);fsh(1,{x:16,y:12});rr2(-30,0,60,330,26,'#dfe5ee');fsh(0);rr2(-30,0,60,330,26,'#e7edf5');X.fillStyle='rgba(0,0,0,.12)';X.fillRect(8,0,22,330);
 rr2(-36,-70,72,80,20,'#c9d2de');rect(-5,-120,10,60,'#9aa6b6');if(on){X.save();X.translate(0,-122);X.rotate(T*90);rect(-9,-9,18,18,'#ffffff');X.restore();glow(0,-124,50,'#ffffff',.6)}
 X.strokeStyle='#8d97a6';X.lineWidth=10;X.beginPath();X.moveTo(0,330);X.quadraticCurveTo(40,600,-60,900);X.stroke();X.restore()}
function dentLamp(x,y,s,on){X.save();X.translate(x,y);X.scale(s,s);rect(-8,-500,16,500,'#7c8594');rr2(-170,-60,340,120,60,'#d9dee6');rr2(-150,-40,300,80,40,on?'#fff8d8':'#8a8f99');if(on){glow(0,40,600,'#fff6d0',.35)}X.restore()}
// ---------- spænding / fjeder / ballon ----------
function spring(x,y,s,k,col=ORG){X.save();X.translate(x,y);X.scale(s,s);const L=lerp(320,140,k),n=7;X.strokeStyle=col;X.lineWidth=14;X.lineCap='round';X.beginPath();
 for(let i=0;i<=n*16;i++){const u=i/(n*16),a=u*n*TAU;X.lineTo(Math.cos(a)*70,-u*L+Math.sin(a)*12)}X.stroke();rr2(-90,0,180,18,6,'#dddddd');rr2(-90,-L-18,180,18,6,'#dddddd');X.lineCap='butt';X.restore()}
function tensionLines(x,y,r,T,a=1){if(a<=0)return;X.save();X.strokeStyle=`rgba(255,138,42,${a})`;X.lineWidth=8;X.lineCap='round';for(let i=0;i<10;i++){const an=i/10*TAU+.2,j=(Math.floor(T*15)%2)*8;
  const x0=x+Math.cos(an)*(r+j),y0=y+Math.sin(an)*(r+j);X.beginPath();X.moveTo(x0,y0);X.lineTo(x0+Math.cos(an+.5)*26,y0+Math.sin(an+.5)*26);X.lineTo(x0+Math.cos(an)*52,y0+Math.sin(an)*52);X.stroke()}X.lineCap='butt';X.restore()}
function balloon(x,y,r,col,tense){X.save();X.translate(x,y);fsh(1,{b:14,x:30,y:26});X.fillStyle=col;X.beginPath();X.ellipse(0,0,r,r*1.15,0,0,TAU);X.fill();fsh(0);
 X.fillStyle='rgba(255,255,255,.55)';X.beginPath();X.ellipse(-r*.38,-r*.45,r*.22,r*.13,-.6,0,TAU);X.fill();poly([[-14,r*1.12],[14,r*1.12],[0,r*1.25]],mixH(col,'#000000',.3));
 X.strokeStyle='#ddd';X.lineWidth=3;X.beginPath();X.moveTo(0,r*1.25);X.quadraticCurveTo(30,r*1.6,-10,r*2.1);X.stroke();
 if(tense>0){X.strokeStyle=`rgba(255,255,255,${.5*tense})`;X.lineWidth=3;for(let i=0;i<6;i++){const a=-1.2+i*.45;X.beginPath();X.arc(0,0,r*.92,a,a+.18);X.stroke()}}X.restore()}
// ---------- pære (halvtændt) ----------
function bulb(x,y,s,half,T){X.save();X.translate(x,y);X.scale(s,s);rect(-4,-400,8,320,'#222');rr2(-34,-90,68,70,10,'#777');
 const P=()=>{X.beginPath();X.moveTo(-34,-24);X.bezierCurveTo(-110,40,-110,190,0,200);X.bezierCurveTo(110,190,110,40,34,-24);X.closePath()};
 X.fillStyle='rgba(200,200,190,.35)';P();X.fill();X.save();P();X.clip();X.fillStyle='#fff2b0';X.fillRect(-120,-30,120,240);X.restore();
 if(half>0){glow(-30,90,520,'#ffd88a',.55*half);X.save();X.beginPath();X.rect(-700,-200,700,1400);X.clip();glow(-40,90,900,'#ffcf7a',.25*half);X.restore()}
 X.strokeStyle='rgba(255,255,255,.7)';X.lineWidth=4;P();X.stroke();X.restore()}
// ---------- ventetid ----------
function ticketBox(x,y,s,num,roll){X.save();X.translate(x,y);X.scale(s,s);fsh(1);rr2(-160,-120,320,240,24,'#d8262f');fsh(0);rr2(-120,-80,240,110,10,'#111');X.fillStyle='#ff3b2f';X.font='96px Anton';X.textAlign='center';
 X.save();X.beginPath();X.rect(-120,-80,240,110);X.clip();X.fillText(String(num).padStart(2,'0'),0,10-roll*110);X.fillText(String(num+1).padStart(2,'0'),0,120-roll*110);X.restore();glow(0,-25,170,'#ff3b2f',.4);
 X.fillStyle='#fff';X.font='34px Anton';X.fillText('NR.',0,80);X.restore()}
function wallClock(x,y,r,hrs,T){X.save();fsh(1);circ(x,y,r+16,'#e8e2d6');fsh(0);circ(x,y,r,'#fbf8f1');X.fillStyle='#222';for(let i=0;i<12;i++){const a=i/12*TAU;X.save();X.translate(x+Math.cos(a)*(r-26),y+Math.sin(a)*(r-26));X.rotate(a);X.fillRect(-12,-4,24,8);X.restore()}
 const ma=(hrs%1)*TAU-PI/2,ha=(hrs%12)/12*TAU-PI/2;X.lineCap='round';X.strokeStyle='#111';X.lineWidth=14;X.beginPath();X.moveTo(x,y);X.lineTo(x+Math.cos(ha)*r*.5,y+Math.sin(ha)*r*.5);X.stroke();
 X.lineWidth=8;X.beginPath();X.moveTo(x,y);X.lineTo(x+Math.cos(ma)*r*.78,y+Math.sin(ma)*r*.78);X.stroke();X.lineCap='butt';circ(x,y,12,ORG);X.restore()}
// ---------- sofa / dør / skilte ----------
function sofa(x,y,s,col='#5a2e7a'){X.save();X.translate(x,y);X.scale(s,s);fsh(1);rr2(-480,-260,960,260,60,col);fsh(0);rr2(-540,-140,140,260,50,mixH(col,'#000000',.15));rr2(400,-140,140,260,50,mixH(col,'#000000',.15));
 rr2(-420,-40,840,150,30,mixH(col,'#ffffff',.12));rect(-460,110,30,60,'#222');rect(430,110,30,60,'#222');X.restore()}
function sign(x,y,s,txt,bg='#111',fg=ORG,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.font='64px Anton';const w=X.measureText(txt).width+60;fsh(1);rr2(-w/2,-56,w,100,12,bg);fsh(0);X.fillStyle=fg;X.textAlign='center';X.fillText(txt,0,22);X.restore()}
function door(x,y,s,open,light='#ffcf7a'){X.save();X.translate(x,y);X.scale(s,s);rect(-230,-900,460,900,'#0c0b0e');if(open>0){glow(0,-450,700,light,.6*open);X.fillStyle=light;X.globalAlpha=.85*open;X.fillRect(-210,-880,420,880);X.globalAlpha=1}
 X.save();X.translate(-210,0);X.transform(1-open*.82,0,0,1,0,0);fsh(1);rect(0,-880,420,880,'#5b3a2a');fsh(0);rect(30,-850,360,380,'#6b4634');rect(30,-430,360,400,'#6b4634');circ(370,-430,18,GOLDC);X.restore();
 X.strokeStyle='#3a2a20';X.lineWidth=20;X.strokeRect(-230,-900,460,900);X.restore()}
// ---------- flasker, vogn, saft, mønter ----------
function bottle(x,y,s,kind=0,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);const C=[['#cfe6f2','#ffffff'],['#b8641e','#f2c14e'],['#1f5a2e','#f2c14e'],['#2a5bd7','#dfe8ff'],['#e8e8e8','#d8263f']][kind%5];
 const P=()=>{X.beginPath();X.moveTo(-22,-260);X.lineTo(22,-260);X.lineTo(22,-170);X.quadraticCurveTo(70,-140,70,-80);X.lineTo(70,140);X.quadraticCurveTo(70,160,50,160);X.lineTo(-50,160);X.quadraticCurveTo(-70,160,-70,140);X.lineTo(-70,-80);X.quadraticCurveTo(-70,-140,-22,-170);X.closePath()};
 fsh(1,{x:14,y:10});X.fillStyle=C[0];X.globalAlpha*=kind===0?.75:1;P();X.fill();X.globalAlpha=1;fsh(0);rr2(-26,-290,52,40,6,'#222');
 rr2(-56,-20,112,110,6,C[1]);X.fillStyle='rgba(0,0,0,.5)';X.fillRect(-40,20,80,8);X.fillRect(-30,40,60,6);X.fillStyle='rgba(255,255,255,.55)';X.fillRect(-56,-120,12,250);X.restore()}
function cart(x,y,s,T,fill=1){X.save();X.translate(x,y);X.scale(s,s);for(let i=0;i<7;i++){const k=lin(fill,i/7,(i+1)/7);if(k>0)bottle(-240+i*75,-120-(i%2)*60-(1-k)*400,.62,i,(i-3)*.08)}
 X.strokeStyle='#cfd5dd';X.lineWidth=8;X.beginPath();X.moveTo(-330,-160);X.lineTo(300,-160);X.lineTo(250,60);X.lineTo(-290,60);X.closePath();X.stroke();for(let i=0;i<8;i++){X.beginPath();X.moveTo(-320+i*80,-160);X.lineTo(-282+i*70,60);X.stroke()}
 X.beginPath();X.moveTo(300,-160);X.lineTo(380,-260);X.lineTo(440,-260);X.stroke();X.beginPath();X.moveTo(-290,60);X.lineTo(-300,130);X.lineTo(260,130);X.stroke();for(const wx of[-260,220]){circ(wx,150,26,'#222');circ(wx,150,10,'#888')}X.restore()}
function carton(x,y,s,txt='SAFT',rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);fsh(1);poly([[-80,-140],[80,-140],[80,160],[-80,160]],'#ffb12a');fsh(0);poly([[-80,-140],[0,-210],[80,-140]],'#ffd27a');rect(-6,-230,12,40,'#fff');
 circ(0,10,54,'#ff7a1a');circ(-16,-6,16,'#ffd27a');X.fillStyle='#fff';X.font='58px Anton';X.textAlign='center';X.fillText(txt,0,130);X.restore()}
function coin(x,y,r,rot){X.save();X.translate(x,y);X.scale(Math.max(.08,Math.abs(Math.cos(rot))),1);fsh(1,{x:8,y:6,b:4});circ(0,0,r,'#d9a632');fsh(0);circ(0,0,r*.8,'#f2c14e');X.fillStyle='#b8861f';X.font=`${Math.round(r)}px Anton`;X.textAlign='center';X.fillText('kr',0,r*.35);X.restore()}
function iou(x,y,s,stamp,rot=-.06){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);fsh(1);rect(-220,-150,440,300,'#f6f1e4');fsh(0);X.strokeStyle='#9aa6c8';X.lineWidth=2;for(let i=0;i<6;i++){X.beginPath();X.moveTo(-190,-90+i*40);X.lineTo(190,-90+i*40);X.stroke()}
 X.fillStyle='#222';X.font='44px Anton';X.textAlign='left';X.fillText('I SKYLDER OS:',-190,-100);X.font='italic 52px Play';X.fillText('1 runde ...',-180,-10);X.fillText('+ 1 runde',-180,60);
 if(stamp>0){X.save();X.rotate(-.2);const k=1+.8*(1-stamp);X.scale(k,k);X.globalAlpha=Math.min(1,stamp*1.4);X.strokeStyle='#d8262f';X.lineWidth=10;rrect(-170,-60,340,120,10);X.stroke();X.fillStyle='#d8262f';X.font='92px Anton';X.textAlign='center';X.fillText('GÆLD',0,34);X.restore()}X.restore()}
// ---------- Bayern: ølkrus, ternet flag (bayersk rombe-mønster) og trøje ----------
function rauten(T,a=1,x0=60,y0=780,w=960,h=900){X.save();X.globalAlpha*=a;X.beginPath();for(let k=0;k<=24;k++){const u=k/24;X.lineTo(x0+w*u,y0+Math.sin(u*5+T*4)*18)}for(let k=24;k>=0;k--){const u=k/24;X.lineTo(x0+w*u,y0+h+Math.sin(u*5+T*4)*18)}X.closePath();
 fsh(1);X.fillStyle='#f4f6fa';X.fill();fsh(0);X.clip();const sz=96;for(let i=-1;i<14;i++)for(let j=-1;j<24;j++){const x=x0+i*sz+(j%2)*sz/2,y=y0+j*sz/2+Math.sin(i*.6+T*4)*10;if(j%2)poly([[x,y-sz/2],[x+sz/2,y],[x,y+sz/2],[x-sz/2,y]],'#2a7fd4')}X.restore()}
function stein(x,y,s,lv,foam){X.save();X.translate(x,y);X.scale(s,s);fsh(1);rr2(-150,-260,300,400,30,'rgba(225,235,245,.35)');fsh(0);X.save();rrect(-150,-260,300,400,30);X.clip();const top=130-370*lv;
 const g=X.createLinearGradient(0,top,0,140);g.addColorStop(0,'#ffcf4a');g.addColorStop(1,'#e08a12');X.fillStyle=g;X.fillRect(-160,top,320,420);if(foam>0){X.fillStyle='#fffaf0';for(let i=0;i<7;i++)circ(-130+i*44,top-8,26+(i%2)*8,'#fffaf0')}X.restore();
 X.strokeStyle='rgba(255,255,255,.9)';X.lineWidth=8;rrect(-150,-260,300,400,30);X.stroke();X.lineWidth=26;X.strokeStyle='rgba(225,235,245,.6)';X.beginPath();X.arc(170,-60,90,-PI/2,PI/2);X.stroke();
 for(let i=0;i<4;i++){rect(-120+i*70,-240,14,360,'rgba(255,255,255,.18)')}X.restore()}
function jersey(x,y,s,name,num,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);fsh(1,{b:14,x:30,y:24});X.fillStyle='#d6132a';X.beginPath();X.moveTo(-120,-300);X.quadraticCurveTo(0,-260,120,-300);X.lineTo(300,-200);X.lineTo(240,-60);X.lineTo(180,-90);
 X.lineTo(180,300);X.lineTo(-180,300);X.lineTo(-180,-90);X.lineTo(-240,-60);X.lineTo(-300,-200);X.closePath();X.fill();fsh(0);X.fillStyle='rgba(255,255,255,.12)';X.fillRect(-180,-90,90,390);
 X.fillStyle='#ffffff';X.textAlign='center';X.font='70px Anton';X.fillText(name,0,-150);X.font='230px Anton';X.fillText(String(num),0,120);X.restore()}
// ---------- hylder og stige ----------
function shelves(x,y,s,T,glowTop){X.save();X.translate(x,y);X.scale(s,s);rect(-500,-2400,1000,2600,'#201a1c');for(let r=0;r<5;r++){const yy=-r*480;rect(-500,yy,1000,26,'#6b4a2e');
  for(let i=0;i<7;i++){const kind=(i+r*3)%5;bottle(-420+i*140,yy-170,.75,kind,0)}if(r===4&&glowTop>0){glow(0,yy-180,700,'#ffd77a',.6*glowTop)}}X.restore()}
function ladder(x,y,s){X.save();X.translate(x,y);X.scale(s,s);X.strokeStyle='#b0773e';X.lineWidth=22;X.beginPath();X.moveTo(-90,0);X.lineTo(-60,-1500);X.moveTo(90,0);X.lineTo(60,-1500);X.stroke();X.lineWidth=14;for(let i=1;i<12;i++){const yy=-i*125,k=i/12;X.beginPath();X.moveTo(-90+30*k,yy);X.lineTo(90-30*k,yy);X.stroke()}X.restore()}
// ---------- højttalertårn ----------
function speaker(x,y,s,T,pump){X.save();X.translate(x,y);X.scale(s,s);fsh(1);rr2(-200,-620,400,620,20,'#16141a');fsh(0);const b=1+.06*pump;for(const [cy,r] of [[-470,90],[-200,150]]){circ(0,cy,r+18,'#2a2730');X.save();X.translate(0,cy);X.scale(b,b);circ(0,0,r,'#0c0b0e');circ(0,0,r*.4,'#3a3640');X.restore()}
 rr2(-160,-610,320,30,8,'#2a2730');X.restore()}
// ---------- vindue med solopgang ----------
function sunriseWindow(x,y,w,h,k){X.save();X.translate(x,y);rect(-w/2-20,-h/2-20,w+40,h+40,'#1a1518');X.save();X.beginPath();X.rect(-w/2,-h/2,w,h);X.clip();const g=X.createLinearGradient(0,-h/2,0,h/2);
 g.addColorStop(0,mixH('#0b1030','#5f8fe0',k));g.addColorStop(.6,mixH('#141a40','#ffb07a',k));g.addColorStop(1,mixH('#1a1a30','#ffd9a0',k));X.fillStyle=g;X.fillRect(-w/2,-h/2,w,h);circ(0,h/2-20-k*120,60,`rgba(255,230,170,${k})`);glow(0,h/2-20-k*120,260,'#ffd88a',.6*k);
 X.fillStyle='#0b0a10';for(let i=0;i<8;i++){const bw=w/8;X.fillRect(-w/2+i*bw,h/2-80-((i*37)%60),bw-6,200)}X.restore();rect(-6,-h/2,12,h,'#1a1518');rect(-w/2,-6,w,12,'#1a1518');X.restore()}
// ---------- discokugle og dansetrin ----------
function discoBall(x,y,r,T){X.save();rect(x-3,y-600,6,600-r,'#444');circ(x,y,r,'#9aa3b0');X.save();X.beginPath();X.arc(x,y,r,0,TAU);X.clip();const off=(T*60)%40;for(let i=-r;i<r;i+=40)for(let j=-r;j<r;j+=40){const b=.5+.5*Math.sin(i*.07+j*.11+T*6);X.fillStyle=`rgba(${200+55*b|0},${210+45*b|0},${230},1)`;X.fillRect(x+i+off-40,y+j,36,36)}X.restore();
 X.restore()}
function footprint(x,y,s,rot,a=1,L=1){X.save();X.translate(x,y);X.rotate(rot);X.scale(s*(L?1:-1),s);X.globalAlpha*=a;X.fillStyle=ORG;X.beginPath();X.ellipse(0,0,34,58,0,0,TAU);X.fill();X.beginPath();X.ellipse(4,86,26,32,0,0,TAU);X.fill();
 [[-22,-74,10],[-4,-84,11],[14,-80,10],[28,-70,9],[36,-54,8]].forEach(([fx,fy,fr])=>circ(fx,fy,fr,ORG));X.restore()}
function arrowCurve(x0,y0,x1,y1,a=1,col='#fff4e2'){if(a<=0)return;X.save();X.globalAlpha*=a;X.strokeStyle=col;X.lineWidth=7;X.setLineDash([18,12]);X.beginPath();X.moveTo(x0,y0);X.quadraticCurveTo((x0+x1)/2+80,(y0+y1)/2-80,x1,y1);X.stroke();X.setLineDash([]);
 const an=Math.atan2(y1-((y0+y1)/2-80),x1-((x0+x1)/2+80));X.translate(x1,y1);X.rotate(an);poly([[0,0],[-30,-16],[-30,16]],col);X.restore()}
// ---------- konfetti ----------
function confetti(T,t0,n=40,seed=5,a=1){if(T<t0)return;const r=R(seed),d=T-t0;for(let i=0;i<n;i++){const x=r()*W,vx=(r()-.5)*300,vy=-400-r()*500,c=[ORG,PINK,LIME,'#5aa0ff','#fff4e2'][i%5],y0=700+r()*500;
  const x1=x+vx*d,y1=y0+vy*d+900*d*d;if(y1>H+100)continue;X.save();X.translate(x1,y1);X.rotate(d*8+i);X.globalAlpha=a;rect(-10,-5,20,10,c);X.restore()}}
// ---------- lommelygte ----------
function flashlightBeam(x,y,ang,len,wid,a=1){X.save();X.translate(x,y);X.rotate(ang);const g=X.createLinearGradient(0,0,len,0);g.addColorStop(0,`rgba(255,246,220,${.7*a})`);g.addColorStop(1,'rgba(255,246,220,0)');X.fillStyle=g;X.beginPath();X.moveTo(0,-14);X.lineTo(len,-wid);X.lineTo(len,wid);X.lineTo(0,14);X.closePath();X.fill();
 rr2(-80,-18,90,36,10,'#2a2a2e');X.restore()}
function table(x,y,w,col='#3a2a22'){fsh(1);rr2(x-w/2,y,w,40,8,col);fsh(0);X.fillStyle=mixH(col,'#000000',.4);X.fillRect(x-w/2+30,y+40,30,600);X.fillRect(x+w/2-60,y+40,30,600)}
