// VÅBEN OG PILLER – bogstavelige rekvisitter (brugerens ønske 2026-12-18: "kniv i hjertet" = rigtig kniv, "piller" = piller,
// "murders" = folk med våben/machetes, "shooters" = banden skyder med pistoler i alle retninger). Stiliseret, intet blod på mennesker.

// ---------- hånd og sigte for fig(): skulder (-2,-452), overarm 108, underarm 104 (lokale enheder * s) ----------
function handOf(x,y,s,dir,a,el){const ex=-2+108*Math.sin(a),ey=-452+108*Math.cos(a),hx=ex+104*Math.sin(a+el),hy=ey+104*Math.cos(a+el);
 return{x:x+dir*s*hx,y:y+s*hy,ang:Math.atan2(Math.cos(a+el),Math.sin(a+el)),dir,s}}
function aimA(x,y,s,dir,tx,ty){const sx=x+dir*s*-2,sy=y-452*s;return Math.atan2((tx-sx)*dir,ty-sy)}
// punkt i våbnets lokale koordinater -> verden
function gunPt(h,px,py,sc=1){const c=Math.cos(h.ang),s=Math.sin(h.ang),k=h.s*sc;return[h.x+h.dir*k*(px*c-py*s),h.y+k*(px*s+py*c)]}
function atHand(h,sc,fn){X.save();X.translate(h.x,h.y);X.scale(h.dir,1);X.rotate(h.ang);X.scale(h.s*sc,h.s*sc);fn();X.restore()}

// ---------- pistol (silhuet i hånden). Greb i (0,0), peger mod +x, munding ved (84,-21) ----------
function pistolSil(col,hl,o={}){
 poly([[-14,-30],[80,-30],[84,-27],[84,-13],[-14,-13]],col);// slæde
 poly([[-12,-13],[62,-13],[60,-6],[-12,-6]],col);// ramme
 poly([[-12,-8],[10,-8],[4,30],[-20,28]],col);// greb
 X.strokeStyle=col;X.lineWidth=4;X.beginPath();X.moveTo(14,-7);X.quadraticCurveTo(16,10,34,8);X.lineTo(38,-7);X.stroke();// aftrækkerbøjle
 if(o.sup){const L=70*o.sup;rect(84,-29,L,16,col);if(hl){rect(84,-29,L,3,hl)}}
 if(hl){rect(-14,-31,98,3,hl);rect(-20,26,22,2,hl)}}
const PMUZ=[84,-21];

// ---------- machete. Greb i (0,0), klingen mod +x ----------
function macheteDraw(o={}){X.save();X.rotate(o.rel||0);
 X.fillStyle='#1c120b';X.beginPath();X.roundRect(-30,-9,66,18,7);X.fill();circ(-18,0,3,'#b8bcc2');circ(2,0,3,'#b8bcc2');circ(22,0,3,'#b8bcc2');
 const g=X.createLinearGradient(0,-16,0,22);g.addColorStop(0,'#59636d');g.addColorStop(.25,'#d6dde3');g.addColorStop(.75,'#9aa6b1');g.addColorStop(1,'#f2f6f8');
 X.fillStyle=g;X.beginPath();X.moveTo(36,-12);X.lineTo(250,-16);X.quadraticCurveTo(290,-14,300,4);X.quadraticCurveTo(270,22,240,24);X.lineTo(36,12);X.closePath();X.fill();
 X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=2;X.beginPath();X.moveTo(40,10);X.lineTo(240,21);X.stroke();
 X.strokeStyle='rgba(40,46,54,.7)';X.lineWidth=2;X.beginPath();X.moveTo(40,-10);X.lineTo(248,-14);X.stroke();X.restore()}

// ---------- realistisk kniv. Spids i (0,0), peger mod +x, klinge bagud til -300, skaft til -470 ----------
function knifeReal(o={}){const cutX=o.cut??1e9;X.save();if(cutX<1e8){X.beginPath();X.rect(-700,-200,cutX+700,400);X.clip()}
 // skaft
 X.fillStyle='#121318';X.beginPath();X.roundRect(-472,-25,166,50,14);X.fill();
 const hg=X.createLinearGradient(0,-25,0,25);hg.addColorStop(0,'rgba(255,255,255,.18)');hg.addColorStop(.3,'rgba(255,255,255,0)');hg.addColorStop(1,'rgba(0,0,0,.3)');X.fillStyle=hg;X.beginPath();X.roundRect(-472,-25,166,50,14);X.fill();
 [-440,-392,-344].forEach(x=>{circ(x,0,6.5,'#9ea4ac');circ(x-1.5,-1.5,3,'#eef1f4')});
 rect(-482,-20,12,40,'#2b2f36');
 // parérstang
 X.fillStyle='#2a2e35';X.beginPath();X.roundRect(-314,-38,16,76,5);X.fill();rect(-312,-36,4,72,'rgba(255,255,255,.35)');
 // klinge
 const g=X.createLinearGradient(0,-24,0,22);g.addColorStop(0,'#f4f7fa');g.addColorStop(.18,'#c9d1d8');g.addColorStop(.55,'#8c98a4');g.addColorStop(.72,'#b9c3cc');g.addColorStop(1,'#f6f9fb');
 X.fillStyle=g;X.beginPath();X.moveTo(-298,-24);X.lineTo(-70,-24);X.quadraticCurveTo(-24,-20,0,0);X.quadraticCurveTo(-60,24,-140,23);X.lineTo(-298,21);X.closePath();X.fill();
 X.strokeStyle='rgba(60,70,82,.55)';X.lineWidth=2.5;X.beginPath();X.moveTo(-298,6);X.lineTo(-120,7);X.quadraticCurveTo(-50,6,-4,1);X.stroke();// slibefase
 X.strokeStyle='rgba(90,100,112,.6)';X.lineWidth=4;X.beginPath();X.moveTo(-285,-12);X.lineTo(-130,-12);X.stroke();// hulkehl
 X.strokeStyle='rgba(255,255,255,.95)';X.lineWidth=2;X.beginPath();X.moveTo(-296,20);X.lineTo(-140,22);X.quadraticCurveTo(-60,23,-2,1);X.stroke();// æg
 // glimt
 const gx=o.glint??-180;const sg=X.createLinearGradient(gx-40,0,gx+40,0);sg.addColorStop(0,'rgba(255,255,255,0)');sg.addColorStop(.5,'rgba(255,255,255,.85)');sg.addColorStop(1,'rgba(255,255,255,0)');
 X.fillStyle=sg;X.beginPath();X.moveTo(gx-30,-23);X.lineTo(gx+10,-23);X.lineTo(gx+40,21);X.lineTo(gx,21);X.closePath();X.fill();
 X.restore()}

// ---------- realistisk pistol i nærbillede (handske, ærme). Greb i (0,0), peger mod +x ----------
// o: sl (slæden tilbage 0..1), sup (lyddæmper 0..1), spin (gevind-rotation)
function pistolReal(o={}){const sl=(o.sl||0)*42;
 // ærme ned mod hjørnet
 poly([[-70,30],[-6,70],[-250,520],[-420,380]],'#0e131c');X.strokeStyle='rgba(170,200,230,.25)';X.lineWidth=4;X.beginPath();X.moveTo(-6,70);X.lineTo(-250,520);X.stroke();
 rect(-74,20,70,46,'#0b0e14');
 // lyddæmper
 if(o.sup>0){const gap=(1-o.sup)*150,x0=164+gap;const g=X.createLinearGradient(0,-52,0,-12);g.addColorStop(0,'#5a626c');g.addColorStop(.2,'#2c3138');g.addColorStop(.8,'#121418');g.addColorStop(1,'#24282e');
  X.fillStyle=g;X.beginPath();X.roundRect(x0,-53,168,42,10);X.fill();rect(x0+4,-50,160,4,'rgba(255,255,255,.35)');
  X.strokeStyle='rgba(0,0,0,.6)';X.lineWidth=2;for(let i=0;i<5;i++){const xx=x0+14+((i*9+(o.spin||0)*60)%46);X.beginPath();X.moveTo(xx,-52);X.lineTo(xx,-12);X.stroke()}
  circ(x0+168,-32,7,'#050607')}
 // løb (ses når slæden er tilbage)
 rect(110,-42,58,18,'#2b3037');rect(110,-42,58,3,'rgba(255,255,255,.3)');circ(168,-33,5,'#050607');
 // ramme
 poly([[-38,-16],[150,-16],[150,-2],[66,0],[46,12],[-12,12],[-38,0]],'#15181d');rect(70,-12,76,3,'rgba(255,255,255,.12)');
 // aftrækkerbøjle + aftrækker
 X.strokeStyle='#15181d';X.lineWidth=8;X.beginPath();X.moveTo(14,0);X.quadraticCurveTo(14,30,40,30);X.quadraticCurveTo(66,30,66,0);X.stroke();
 X.fillStyle='#0b0c0f';X.beginPath();X.moveTo(34,0);X.quadraticCurveTo(28,14,34,22);X.lineTo(38,22);X.quadraticCurveTo(36,10,42,0);X.closePath();X.fill();
 // greb med ru overflade
 poly([[-36,-4],[18,-4],[10,40],[-2,122],[-52,118],[-48,40]],'#111317');X.fillStyle='rgba(255,255,255,.06)';for(let i=0;i<60;i++){const r=R(i*7+3);X.fillRect(-44+r()*48,8+r()*100,2,2)}
 rect(-56,114,56,12,'#23272d');
 // slæde
 X.save();X.translate(-sl,0);const g=X.createLinearGradient(0,-52,0,-14);g.addColorStop(0,'#4a525c');g.addColorStop(.15,'#2b3138');g.addColorStop(1,'#171a1f');
 X.fillStyle=g;X.beginPath();X.moveTo(-42,-52);X.lineTo(156,-52);X.quadraticCurveTo(166,-50,166,-40);X.lineTo(166,-16);X.lineTo(-42,-16);X.closePath();X.fill();
 rect(-42,-53,206,3,'rgba(200,215,230,.55)');for(let i=0;i<8;i++)rect(-34+i*4.5,-48,2,30,'#0c0e11');rect(40,-50,44,12,'#08090b');
 rect(148,-58,9,7,'#1d2026');rect(-38,-60,16,9,'#1d2026');X.restore();
 // handske: knytnæve om grebet, pegefinger på bøjlen, tommel langs siden
 X.fillStyle='#0c0e13';X.beginPath();X.roundRect(-62,-10,84,92,26);X.fill();
 for(let i=0;i<3;i++){X.fillStyle=i%2?'#151922':'#11151d';X.beginPath();X.roundRect(2,26+i*22,40,22,11);X.fill()}
 X.fillStyle='#141821';X.beginPath();X.roundRect(10,6,40,16,8);X.fill();
 X.fillStyle='#181d27';X.beginPath();X.roundRect(-50,-20,78,20,10);X.fill();
 X.strokeStyle='rgba(170,200,230,.22)';X.lineWidth=3;X.beginPath();X.moveTo(-58,0);X.quadraticCurveTo(-60,60,-40,82);X.stroke()}
const RMUZ=[168,-33],RMUZS=[336,-32];

// ---------- mundingsglimt (k = 0..1 levetid), peger mod +x i lokale koordinater ----------
function muzzle(x,y,ang,sz,k,o={}){if(k<0||k>1)return;const a=1-k;X.save();X.translate(x,y);X.rotate(ang);X.globalCompositeOperation='lighter';
 if(o.quiet){ell(sz*.25,0,sz*.3*a,sz*.12*a,`rgba(255,200,120,${.8*a})`);X.restore();glow(x,y,sz*.6,'#ffd9a0',.5*a);return}
 const pts=[];for(let i=0;i<12;i++){const an=i/12*TAU,r=(i%2?.32:1)*sz*(i===0?1.6:i===6?.5:.9);pts.push([Math.cos(an)*r+sz*.35,Math.sin(an)*r*.7])}
 X.globalAlpha=a;poly(pts,'#ff9a3a');X.save();X.scale(.6,.6);X.translate(sz*.3,0);poly(pts,'#ffe6a0');X.restore();ell(sz*.25,0,sz*.25,sz*.16,'#ffffff');X.restore();
 glow(x,y,sz*3.2,'#ffc070',.9*a)}
function tracer(x0,y0,x1,y1,k){if(k<0||k>1)return;X.save();X.globalCompositeOperation='lighter';const a=1-k,x2=lerp(x0,x1,Math.min(1,k*2.2)),y2=lerp(y0,y1,Math.min(1,k*2.2)),xs=lerp(x0,x1,Math.max(0,k*2.2-.6)),ys=lerp(y0,y1,Math.max(0,k*2.2-.6));
 X.strokeStyle=`rgba(255,236,190,${a})`;X.lineWidth=6;X.beginPath();X.moveTo(xs,ys);X.lineTo(x2,y2);X.stroke();X.strokeStyle=`rgba(255,170,80,${.4*a})`;X.lineWidth=18;X.stroke();X.restore()}
function sparks(x,y,k,sd,n=14,col='#ffe2a0'){if(k<0||k>1)return;for(let s=0;s<n;s++){const r=R(sd+s*13),an=r()*TAU,d=k*(30+r()*130);const px=x+Math.cos(an)*d,py=y+Math.sin(an)*d+k*k*90;
 X.strokeStyle=col;X.globalAlpha=1-k;X.lineWidth=3;X.beginPath();X.moveTo(px,py);X.lineTo(px-Math.cos(an)*14,py-Math.sin(an)*14);X.stroke()}X.globalAlpha=1;glow(x,y,90,'#ffd080',.8*(1-k))}
function snowPuff(x,y,k,sd){if(k<0||k>1)return;for(let s=0;s<10;s++){const r=R(sd+s*7),an=-PI*(.15+r()*.7),d=k*(20+r()*90);circ(x+Math.cos(an)*d,y+Math.sin(an)*d+k*k*60,(8+r()*10)*(1-k*.5),`rgba(238,244,250,${.9*(1-k)})`)}}
function bulletHole(x,y,r=6){circ(x,y,r+3,'rgba(220,230,240,.35)');circ(x,y,r,'#040506');X.strokeStyle='rgba(10,12,16,.7)';X.lineWidth=1.5;for(let i=0;i<5;i++){const an=i*1.3+.4;X.beginPath();X.moveTo(x+Math.cos(an)*r,y+Math.sin(an)*r);X.lineTo(x+Math.cos(an)*r*2.6,y+Math.sin(an)*r*2.6);X.stroke()}}

// ---------- piller ----------
function capsule(x,y,ang,c1){X.save();X.translate(x,y);X.rotate(ang);X.fillStyle=c1;X.beginPath();X.roundRect(-17,-7,17,14,[7,0,0,7]);X.fill();X.fillStyle='#f6f4ee';X.beginPath();X.roundRect(0,-7,17,14,[0,7,7,0]);X.fill();
 rect(-14,-5,28,2,'rgba(255,255,255,.55)');X.restore()}
function tablet(x,y){ell(x,y,10,7,'#f7f5ef');ell(x,y+2,10,5,'rgba(0,0,0,.12)');rect(x-6,y-1,12,1.5,'rgba(0,0,0,.18)')}
function pillBottle(x,y,ang,nocap){X.save();X.translate(x,y);X.rotate(ang);
 X.fillStyle='rgba(232,128,34,.92)';X.beginPath();X.roundRect(-30,-96,60,96,8);X.fill();rect(-30,-96,12,96,'rgba(255,255,255,.18)');
 rect(-30,-74,60,44,'#f4f1ea');rect(-24,-66,40,4,'#9a9a9a');rect(-24,-56,30,4,'#bcbcbc');rect(-24,-46,36,4,'#bcbcbc');
 if(!nocap){X.fillStyle='#f7f7f5';X.beginPath();X.roundRect(-34,-122,68,28,6);X.fill();for(let i=0;i<8;i++)rect(-30+i*8,-120,3,24,'rgba(0,0,0,.12)')}else{rect(-26,-102,52,8,'rgba(240,120,30,1)')}X.restore()}
