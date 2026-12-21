// kort.js – tegnebibliotek til stilen "All-in": spillekort, jetoner, filt og rekvisitter.
// Alt tegnes i lokale koordinater på den globale ctx X. Kort er 300×420 (centreret). Rekvisitter er 2,5D "pop-up"-figurer, der står på filten.
const CREAM='#f4ecd6',CREAM2='#e6d8b6',INK='#1b1714',RED='#c8161d',RED2='#8f0f15',GOLD='#d8b05a',GOLD2='#f7dd92',GOLD3='#94702c',BLUE='#21407f',SKIN='#efcfac',SKIN2='#c99a72',FELT='#0e5a3b',FELT2='#062f20';
const CW=300,CH=420,SPS=2;
function cl(x,a=0,b=1){return x<a?a:x>b?b:x}
function lin(t,a,b){return cl((t-a)/(b-a))}
function eo(x){x=cl(x);return 1-(1-x)**3}
function ei(x){x=cl(x);return x*x*x}
function eio(x){x=cl(x);return x<.5?4*x*x*x:1-(-2*x+2)**3/2}
function eb(x,k=1.7){x=cl(x);const c=k+1;return 1+c*(x-1)**3+k*(x-1)**2}
function lerp(a,b,u){return a+(b-a)*u}
function hx(c){return[parseInt(c.slice(1,3),16),parseInt(c.slice(3,5),16),parseInt(c.slice(5,7),16)]}
function mixc(a,b,u){const p=hx(a),q=hx(b);return`rgb(${p.map((v,i)=>Math.round(lerp(v,q[i],u))).join(',')})`}
function rr(x,y,w,h,r){X.beginPath();X.roundRect(x,y,w,h,r)}
function circ(x,y,r){X.beginPath();X.arc(x,y,Math.max(.01,r),0,TAU)}
function ell(x,y,a,b,rot=0){X.beginPath();X.ellipse(x,y,Math.max(.01,a),Math.max(.01,b),rot,0,TAU)}
function poly(p){X.beginPath();p.forEach((q,i)=>i?X.lineTo(q[0],q[1]):X.moveTo(q[0],q[1]));X.closePath()}
function fs(c){X.fillStyle=c;X.fill()}
function st(c,w){X.strokeStyle=c;X.lineWidth=w;X.stroke()}
function txt(s,x,y,font,col,o={}){X.save();X.font=font;X.textAlign=o.al||'center';X.textBaseline=o.bl||'alphabetic';X.letterSpacing=(o.ls||0)+'px';if(o.sh){X.shadowColor=o.sh;X.shadowBlur=(o.sb||10)*SC;X.shadowOffsetY=(o.sy||0)*SC}if(o.stroke){X.lineJoin='round';X.strokeStyle=o.stroke;X.lineWidth=o.sw||4;X.strokeText(s,x,y)}X.fillStyle=col;X.fillText(s,x,y);X.restore()}
const SPR={};
function sprite(key,w,h,fn,k=SPS){if(SPR[key])return SPR[key];const c=FIN.mk(Math.ceil(w*k),Math.ceil(h*k)),x=c.getContext('2d'),keep=X;X=x;x.scale(k,k);x.translate(w/2,h/2);fn();X=keep;SPR[key]=c;return c}
function blit(img,w,h,a=1){if(a<=.003)return;const k=X.globalAlpha;X.globalAlpha=k*a;X.drawImage(img,-w/2,-h/2,w,h);X.globalAlpha=k}

// ---------- kulør-symboler ----------
function pipPath(s,x,y,z){X.beginPath();
 if(s==='h'){X.moveTo(x,y+z*.46);X.bezierCurveTo(x-z*.95,y-z*.06,x-z*.42,y-z*.78,x,y-z*.3);X.bezierCurveTo(x+z*.42,y-z*.78,x+z*.95,y-z*.06,x,y+z*.46)}
 else if(s==='d'){X.moveTo(x,y-z*.56);X.quadraticCurveTo(x+z*.18,y-z*.18,x+z*.42,y);X.quadraticCurveTo(x+z*.18,y+z*.18,x,y+z*.56);X.quadraticCurveTo(x-z*.18,y+z*.18,x-z*.42,y);X.quadraticCurveTo(x-z*.18,y-z*.18,x,y-z*.56)}
 else if(s==='s'){X.moveTo(x,y-z*.52);X.bezierCurveTo(x+z*.95,y+z*.02,x+z*.42,y+z*.62,x+z*.02,y+z*.22);X.lineTo(x+z*.2,y+z*.56);X.lineTo(x-z*.2,y+z*.56);X.lineTo(x-z*.02,y+z*.22);X.bezierCurveTo(x-z*.42,y+z*.62,x-z*.95,y+z*.02,x,y-z*.52)}
 else{X.arc(x,y-z*.24,z*.22,0,TAU);X.moveTo(x-z*.02,y);X.arc(x-z*.25,y+z*.07,z*.22,0,TAU);X.moveTo(x+z*.47,y+z*.07);X.arc(x+z*.25,y+z*.07,z*.22,0,TAU);X.moveTo(x,y);X.rect(x-z*.05,y-z*.1,z*.1,z*.4);X.moveTo(x,y+z*.2);X.lineTo(x+z*.2,y+z*.56);X.lineTo(x-z*.2,y+z*.56)}
 X.closePath()}
function pip(s,x,y,z,col){pipPath(s,x,y,z);X.fillStyle=col||SCOL(s);X.fill()}
function SCOL(s){return s==='h'||s==='d'?RED:INK}

// ---------- hof-kort (konge/dronning/knægt) – øverste halvdel; spejles som på rigtige kort ----------
function courtHalf(type,s){const red=s==='h'||s==='d',robe=red?RED:BLUE,robe2=red?'#8d0f14':'#152c5c',trim=GOLD;
 X.save();X.lineJoin='round';X.lineCap='round';
 // baggrund: creme med gyldne prikker
 X.fillStyle='#f1e5c6';X.fillRect(-100,-182,200,200);
 X.fillStyle='rgba(180,140,60,.22)';for(let i=0;i<9;i++)for(let j=0;j<5;j++){circ(-90+i*22+(j%2)*11,-170+j*22,2.2);X.fill()}
 if(type==='K'){ // scepter bag skulderen
  X.save();X.translate(62,-40);X.rotate(.35);rr(-5,-130,10,150,4);fs(GOLD);st(INK,2);circ(0,-136,12);fs(GOLD2);st(INK,2);pip(s,0,-136,16,red?RED:INK);X.restore()}
 // skuldre / kjortel
 X.beginPath();X.moveTo(-100,18);X.lineTo(-96,-28);X.quadraticCurveTo(-80,-60,-36,-64);X.lineTo(36,-64);X.quadraticCurveTo(80,-60,96,-28);X.lineTo(100,18);X.closePath();fs(robe);st(INK,2.5);
 X.save();X.clip();X.strokeStyle=robe2;X.lineWidth=7;for(let i=-6;i<7;i++){X.beginPath();X.moveTo(i*20,-70);X.lineTo(i*20+30,20);X.stroke()}X.restore();
 // krave
 if(type==='K'){X.beginPath();X.moveTo(-70,-40);X.quadraticCurveTo(0,-20,70,-40);X.lineTo(52,-66);X.quadraticCurveTo(0,-54,-52,-66);X.closePath();fs('#f6efe0');st(INK,2);X.fillStyle=INK;for(let i=0;i<6;i++){circ(-44+i*17,-48+Math.abs(i-2.5)*2,2.6);X.fill()}}
 else if(type==='Q'){X.beginPath();X.moveTo(-46,-64);X.quadraticCurveTo(0,-26,46,-64);X.lineWidth=7;X.strokeStyle=trim;X.stroke();X.lineWidth=2;X.strokeStyle=INK;X.stroke();for(let i=0;i<5;i++){circ(-28+i*14,-50+Math.abs(i-2)*-5+8,3.4);fs('#fbf6ea');st(INK,1)}}
 else{X.beginPath();X.moveTo(-58,-60);X.lineTo(0,-30);X.lineTo(58,-60);X.lineTo(44,-68);X.lineTo(0,-46);X.lineTo(-44,-68);X.closePath();fs(GOLD);st(INK,2)}
 // hals
 rr(-11,-84,22,26,6);fs(SKIN);st(INK,2);
 // hår bagved
 if(type==='Q'){ell(0,-110,50,52);fs(INK);X.beginPath();X.moveTo(-46,-104);X.quadraticCurveTo(-62,-60,-38,-56);X.lineTo(-30,-96);X.closePath();fs(INK);X.beginPath();X.moveTo(46,-104);X.quadraticCurveTo(62,-60,38,-56);X.lineTo(30,-96);X.closePath();fs(INK)}
 if(type==='J'){ell(0,-104,40,40);fs('#6a3d1c')}
 // ansigt
 ell(0,-110,type==='K'?31:29,type==='K'?34:37);fs(SKIN);st(INK,2.5);
 // kinder
 X.fillStyle='rgba(200,22,29,.22)';circ(-15,-100,7);X.fill();circ(15,-100,7);X.fill();
 X.strokeStyle=INK;X.lineWidth=2.2;
 if(type==='Q'){ // lukkede øjne med vipper, røde læber
  [-12,12].forEach(ex=>{X.beginPath();X.arc(ex,-114,6.5,.15*PI,.85*PI);X.stroke();for(let k=0;k<3;k++){X.beginPath();const a=(.25+k*.25)*PI;X.moveTo(ex+Math.cos(a)*6.5,-114+Math.sin(a)*6.5);X.lineTo(ex+Math.cos(a)*10,-114+Math.sin(a)*10);X.stroke()}});
  X.beginPath();X.moveTo(-17,-124);X.quadraticCurveTo(-11,-129,-5,-124);X.moveTo(5,-124);X.quadraticCurveTo(11,-129,17,-124);X.stroke();
  X.beginPath();X.moveTo(0,-110);X.lineTo(-2,-100);X.lineTo(2,-100);X.stroke();
  X.beginPath();X.moveTo(-8,-90);X.quadraticCurveTo(-4,-95,0,-91);X.quadraticCurveTo(4,-95,8,-90);X.quadraticCurveTo(0,-83,-8,-90);fs(RED);
  // pandehår
  X.beginPath();X.moveTo(-30,-112);X.quadraticCurveTo(-28,-150,0,-148);X.quadraticCurveTo(28,-150,30,-112);X.quadraticCurveTo(18,-136,0,-134);X.quadraticCurveTo(-16,-136,-30,-112);fs(INK);
  // rose
  X.save();X.translate(58,-40);X.beginPath();X.moveTo(-4,4);X.quadraticCurveTo(-18,20,-14,34);X.strokeStyle=GOLD3;X.lineWidth=3;X.stroke();ell(-12,20,8,4,-.6);fs(GOLD);circ(0,0,12);fs(RED);st(INK,1.6);X.beginPath();X.arc(0,0,6,0,1.6*PI);X.strokeStyle='#7b0b10';X.lineWidth=2;X.stroke();X.restore();
 }else{ // åbne øjne
  [-12,12].forEach(ex=>{ell(ex,-114,5.5,3.6);fs('#fbf6ea');X.stroke();circ(ex+1,-114,2.2);fs(INK)});
  X.beginPath();X.moveTo(-19,-123);X.lineTo(-6,-121);X.moveTo(6,-121);X.lineTo(19,-123);X.lineWidth=type==='K'?3.4:2.2;X.stroke();X.lineWidth=2.2;
  X.beginPath();X.moveTo(0,-112);X.quadraticCurveTo(-4,-102,1,-100);X.stroke();
  if(type==='K'){ // skæg og overskæg
   X.beginPath();X.moveTo(-30,-108);X.quadraticCurveTo(-34,-74,-12,-62);X.quadraticCurveTo(0,-54,12,-62);X.quadraticCurveTo(34,-74,30,-108);X.quadraticCurveTo(24,-90,12,-92);X.quadraticCurveTo(0,-86,-12,-92);X.quadraticCurveTo(-24,-90,-30,-108);fs(red?'#5a2a12':INK);
   X.strokeStyle='rgba(255,240,210,.35)';X.lineWidth=1.5;for(let i=0;i<5;i++){X.beginPath();X.moveTo(-16+i*8,-86);X.quadraticCurveTo(-16+i*8+3,-74,-14+i*7,-66);X.stroke()}
   X.beginPath();X.moveTo(0,-96);X.bezierCurveTo(-10,-100,-20,-98,-26,-90);X.moveTo(0,-96);X.bezierCurveTo(10,-100,20,-98,26,-90);X.strokeStyle=red?'#5a2a12':INK;X.lineWidth=5;X.stroke()}
  else{X.beginPath();X.moveTo(-6,-92);X.quadraticCurveTo(0,-88,6,-92);X.strokeStyle=RED;X.lineWidth=2.6;X.stroke()}
 }
 // hovedbeklædning
 if(type==='J'){ // hue med fjer
  X.beginPath();X.moveTo(-34,-122);X.quadraticCurveTo(-30,-160,4,-160);X.quadraticCurveTo(36,-158,38,-124);X.closePath();fs(robe);st(INK,2.2);rr(-38,-128,76,10,4);fs(GOLD);st(INK,1.6);
  X.beginPath();X.moveTo(20,-150);X.quadraticCurveTo(70,-190,84,-140);X.quadraticCurveTo(60,-160,24,-140);X.closePath();fs(red?'#f4e7c8':'#f4e7c8');st(INK,1.6)}
 else{const ch=type==='K'?50:36,cw=type==='K'?36:28,cy=type==='K'?-138:-142;
  X.beginPath();X.moveTo(-cw,cy);X.lineTo(-cw-4,cy-ch*.7);X.lineTo(-cw*.5,cy-ch*.4);X.lineTo(0,cy-ch);X.lineTo(cw*.5,cy-ch*.4);X.lineTo(cw+4,cy-ch*.7);X.lineTo(cw,cy);X.closePath();
  const g=X.createLinearGradient(-cw,cy-ch,cw,cy);g.addColorStop(0,GOLD3);g.addColorStop(.45,GOLD2);g.addColorStop(1,GOLD);X.fillStyle=g;X.fill();st(INK,2.2);
  rr(-cw-2,cy-6,cw*2+4,10,3);fs(GOLD);st(INK,1.8);circ(0,cy-1,4.5);fs(RED);[-cw*.6,cw*.6].forEach(px=>{circ(px,cy-1,3.4);fs(BLUE)});
  [[-cw-4,cy-ch*.7],[0,cy-ch],[cw+4,cy-ch*.7]].forEach(q=>{circ(q[0],q[1],4);fs('#fbf6ea');st(INK,1.4)})}
 X.restore()}
function courtArt(type,s){
 const clipTop=()=>{X.beginPath();X.moveTo(-98,-180);X.lineTo(98,-180);X.lineTo(98,-12);X.lineTo(-98,12);X.closePath()};
 X.save();clipTop();X.clip();courtHalf(type,s);X.restore();
 X.save();X.rotate(PI);clipTop();X.clip();courtHalf(type,s);X.restore();
 X.beginPath();X.moveTo(-98,12);X.lineTo(98,-12);X.strokeStyle=GOLD;X.lineWidth=3;X.stroke();X.strokeStyle=INK;X.lineWidth=1;X.stroke();
 rr(-98,-180,196,360,6);X.strokeStyle=GOLD;X.lineWidth=4;X.stroke();rr(-98,-180,196,360,6);X.strokeStyle=INK;X.lineWidth=1.4;X.stroke();
 pip(s,-74,-154,24);X.save();X.rotate(PI);pip(s,-74,-154,24);X.restore()}

// ---------- kortforside / bagside ----------
const PIPS={A:[[0,0]],2:[[0,-130],[0,130]],3:[[0,-130],[0,0],[0,130]],4:[[-58,-130],[58,-130],[-58,130],[58,130]],5:[[-58,-130],[58,-130],[0,0],[-58,130],[58,130]],
 6:[[-58,-130],[58,-130],[-58,0],[58,0],[-58,130],[58,130]],7:[[-58,-130],[58,-130],[0,-65],[-58,0],[58,0],[-58,130],[58,130]],8:[[-58,-130],[58,-130],[0,-65],[-58,0],[58,0],[0,65],[-58,130],[58,130]],
 9:[[-58,-130],[58,-130],[-58,-43],[58,-43],[0,0],[-58,43],[58,43],[-58,130],[58,130]],10:[[-58,-130],[58,-130],[0,-87],[-58,-43],[58,-43],[-58,43],[58,43],[0,87],[-58,130],[58,130]]};
function faceBase(r,s,o={}){const col=SCOL(s);
 rr(-150,-210,300,420,22);const g=X.createLinearGradient(-150,-210,150,210);g.addColorStop(0,'#fbf5e6');g.addColorStop(1,'#eadcbc');X.fillStyle=g;X.fill();X.strokeStyle='#b8a57a';X.lineWidth=2;X.stroke();
 const rn=R(r.length*31+s.charCodeAt(0));X.fillStyle='rgba(120,90,40,.06)';for(let i=0;i<160;i++){X.fillRect(-146+rn()*292,-206+rn()*412,1.6,1.6)}
 if(!o.noIdx){[0,PI].forEach(a=>{X.save();X.rotate(a);txt(r,-118,-148,`900 ${r.length>1?46:58}px PF`,col,{ls:r.length>1?-5:0});pip(s,-118,-110,32);X.restore()})}}
function cardFace(r,s){return sprite('f'+r+s,CW,CH,()=>{faceBase(r,s);
 if('JQK'.includes(r))courtArt(r,s);
 else{const P=PIPS[r==='A'?'A':+r];P.forEach(q=>{X.save();X.translate(q[0],q[1]);if(q[1]>1)X.rotate(PI);pip(s,0,0,r==='A'?150:58);X.restore()});
  if(r==='A'){X.save();X.globalCompositeOperation='source-atop';X.fillStyle='rgba(255,255,255,.18)';ell(-24,-30,26,40,-.5);X.fill();X.restore()}}})}
function cardBack(){return sprite('back',CW,CH,()=>{
 rr(-150,-210,300,420,22);const g=X.createLinearGradient(-150,-210,150,210);g.addColorStop(0,'#a3131a');g.addColorStop(1,'#6e0a10');X.fillStyle=g;X.fill();X.strokeStyle='#4a070b';X.lineWidth=2;X.stroke();
 rr(-134,-194,268,388,14);X.save();X.clip();X.strokeStyle='rgba(60,4,8,.55)';X.lineWidth=2.4;for(let i=-30;i<30;i++){X.beginPath();X.moveTo(-160+i*20,-220);X.lineTo(-160+i*20+460,240);X.stroke();X.beginPath();X.moveTo(160-i*20,-220);X.lineTo(160-i*20-460,240);X.stroke()}
 X.fillStyle='rgba(247,221,146,.5)';for(let i=-8;i<9;i++)for(let j=-12;j<13;j++){if((i+j)%2)continue;circ(i*20,j*20*.0+j*14.14*0+j*20,1.6);X.fill()}X.restore();
 rr(-134,-194,268,388,14);st(GOLD,3);rr(-124,-184,248,368,10);st('rgba(216,176,90,.6)',1.4);
 circ(0,0,70);fs('#7a0c12');st(GOLD,3.5);circ(0,0,58);st('rgba(216,176,90,.7)',1.4);
 X.save();X.translate(0,-8);X.beginPath();X.moveTo(-30,12);X.lineTo(-34,-16);X.lineTo(-15,-2);X.lineTo(0,-24);X.lineTo(15,-2);X.lineTo(34,-16);X.lineTo(30,12);X.closePath();fs(GOLD);st(GOLD3,1.5);X.restore();
 txt('ALT · INTET',0,34,'700 15px CZ',GOLD2,{ls:2});
 [[-112,-176],[112,-176],[-112,176],[112,176]].forEach(q=>{X.save();X.translate(q[0],q[1]);X.rotate(PI/4);X.fillStyle=GOLD;X.fillRect(-6,-6,12,12);X.restore()})})}
const SHADOW=(()=>{let c=null;return()=>c||(c=sprite('shadow',CW+80,CH+80,()=>{X.filter='blur(16px)';rr(-150,-210,300,420,24);fs('#000')},1))})();

// kort: o={x,y,r,s,fu(0 bagside..1 forside),lift,a,face:[rang,kulør] eller img, art:fn (levende tegning på forsiden), sy (ekstra lodret skalering)}
function card(o){const a=o.a??1;if(a<=.003)return;const fu=o.fu??1,ph=PI*(1-fu),cs=Math.cos(ph),sx=Math.abs(cs),lift=(o.lift||0)+Math.sin(ph)*34,s=o.s??1;
 X.save();X.translate(o.x,o.y);X.rotate(o.r||0);
 if(!o.noShadow){X.save();X.globalAlpha*=a*cl(.5-lift*.0012,.18,.5);const ox=6+lift*.32,oy=10+lift*.55;X.translate(ox,oy);X.scale(s*sx*(1+lift*.0012)+.02,s*(o.sy??1)*(1+lift*.0012));X.drawImage(SHADOW(),-(CW+80)/2,-(CH+80)/2,CW+80,CH+80);X.restore()}
 X.scale(s*Math.max(sx,.004)*(1+lift*.0009),s*(o.sy??1)*(1+lift*.0009));
 const showFace=cs>0;X.globalAlpha*=a;
 if(showFace){const img=o.img||(o.face?cardFace(o.face[0],o.face[1]):null);if(img)X.drawImage(img,-CW/2,-CH/2,CW,CH);if(o.art){X.save();rr(-98,-180,196,360,6);X.clip();o.art();X.restore()}}
 else X.drawImage(cardBack(),-CW/2,-CH/2,CW,CH);
 if(sx<.98){X.globalAlpha=a*(1-sx)*.5;rr(-150,-210,300,420,22);fs(showFace?'#2a1a10':'#000')}
 X.restore()}
// kortbunke (bagside op) med tykkelse
function deck(x,y,r,n,o={}){X.save();X.translate(x,y);X.rotate(r);const h=Math.min(26,n*.5);
 X.save();X.globalAlpha*=.5;X.translate(10,14+h*.4);X.drawImage(SHADOW(),-(CW+80)/2,-(CH+80)/2,CW+80,CH+80);X.restore();
 for(let i=0;i<h;i+=2){rr(-150+i*.15,-210+i*.55,300,420,22);fs(i%4?'#e2d4b2':'#cdbd96')}
 X.translate(-h*.15*0,-h*.0);if(!o.noTop)X.drawImage(cardBack(),-CW/2,-CH/2-0,CW,CH);X.restore()}

// ---------- jetoner ----------
const CHIPC={r:['#b3141b','#f3ead3','#7a0b10'],k:['#1c1a19','#d8b05a','#000000'],g:['#e3d3a8','#b3141b','#a99665'],b:['#21407f','#f3ead3','#132755'],v:['#3d6b3a','#f3ead3','#244222']};
function chipTop(c,val){return sprite('chip'+c+val,124,124,()=>{const [b,e]=CHIPC[c];circ(0,0,60);fs(b);
 for(let i=0;i<8;i++){X.beginPath();X.arc(0,0,60,i*TAU/8-.13,i*TAU/8+.13);X.arc(0,0,46,i*TAU/8+.16,i*TAU/8-.16,true);X.closePath();fs(e)}
 circ(0,0,60);st('rgba(0,0,0,.35)',2);circ(0,0,41);X.setLineDash([5,5]);st(e,2.4);X.setLineDash([]);circ(0,0,33);fs(b);st('rgba(0,0,0,.25)',1.5);
 txt(val,0,9,'900 25px CZ',e);X.globalCompositeOperation='source-atop';const g=X.createLinearGradient(-60,-60,60,60);g.addColorStop(0,'rgba(255,255,255,.22)');g.addColorStop(.5,'rgba(255,255,255,0)');g.addColorStop(1,'rgba(0,0,0,.18)');X.fillStyle=g;X.fillRect(-62,-62,124,124)})}
const CHH=11;
function chipStack(x,y,n,c,val='100',o={}){if(n<=0)return;const [b,e,d]=CHIPC[c];X.save();X.translate(x,y);if(o.s)X.scale(o.s,o.s);
 if(!o.noShadow){X.save();X.globalAlpha*=.4;X.filter=`blur(${8*SC}px)`;ell(10,16,62,58);fs('#000');X.restore()}
 for(let i=0;i<n;i++){const cy=-(i+1)*CHH,jx=o.jit?o.jit(i):0;X.beginPath();X.rect(-60+jx,cy,120,CHH);X.arc(jx,cy+CHH,60,0,PI);fs(d);
  X.fillStyle=e;for(let k=0;k<5;k++){const px=-48+k*24+jx;X.fillRect(px,cy+2,8,CHH-3)}
  X.drawImage(chipTop(c,val),-62+jx,cy-62,124,124)}
 X.restore()}
// flad jeton (vippet/flyvende): sy = cos af vipning
function chipFlat(x,y,c,val,r=0,sy=1,a=1){X.save();X.translate(x,y);X.rotate(r);X.globalAlpha*=a;X.save();X.globalAlpha*=.35;ell(6,10,60,60*Math.abs(sy));fs('#000');X.restore();X.scale(1,Math.max(.03,Math.abs(sy)));X.drawImage(chipTop(c,val),-62,-62,124,124);X.restore()}

// ---------- pop-up: figuren rejser sig fra filten (scaleY 0→1 med overshoot) ----------
function popUp(u,baseY,fn,shadowW=200){if(u<=0)return;const k=eb(cl(u),1.4);X.save();
 X.save();X.globalAlpha*=.35*cl(u*2);X.filter=`blur(${10*SC}px)`;ell(20,baseY+6,shadowW*(1.05-.1*k),26);fs('#000');X.restore();
 X.translate(0,baseY);X.scale(1,Math.max(.02,k));X.translate(0,-baseY);fn();
 if(k<.98){X.globalCompositeOperation='source-atop';X.globalAlpha=(1-cl(k))*.45;X.fillStyle='#000';X.fillRect(-600,-900,1200,1800)}
 X.restore()}

// ---------- rekvisitter ----------
function palmSign(x,y,s,a=1,rot=0){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.globalAlpha*=a;
 X.save();X.globalAlpha*=.4;X.filter=`blur(${8*SC}px)`;circ(8,12,92);fs('#000');X.restore();
 circ(0,0,92);fs(RED);st('#fff3df',8);circ(0,0,80);st('rgba(0,0,0,.25)',2);
 X.save();X.translate(0,-24);X.scale(.9,.9);X.fillStyle='#fff3df';rr(-30,-8,60,58,18);X.fill();[[-26,-46,13],[-9,-56,13],[8,-54,13],[24,-42,12]].forEach(([fx,fy,w])=>{rr(fx-w/2,fy,w,52,7);X.fill()});
 X.save();X.translate(-30,10);X.rotate(-.6);rr(-8,-30,15,40,7);X.fill();X.restore();X.restore();
 txt('VENT',0,66,'900 28px CZ','#fff3df',{ls:3});X.restore()}
function speech(x,y,w,h,tail,s,col=CREAM,a=1,label){if(s<=0)return;X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha*=a;X.lineJoin='round';
 const up=tail[1]<0,by=up?-h/2+3:h/2-3,bx=cl(tail[0]*.35,-w/2+34,w/2-34);
 const body=()=>{rr(-w/2,-h/2,w,h,h*.45)},tri=()=>{X.beginPath();X.moveTo(bx-16,by);X.lineTo(tail[0],tail[1]);X.lineTo(bx+16,by);X.closePath()};
 X.save();X.globalAlpha*=.35;X.translate(6,9);body();X.fill();tri();X.fillStyle='#000';X.fill();body();fs('#000');X.restore();
 tri();st(INK,8);body();st(INK,8);body();fs(col);tri();fs(col);
 if(label)txt(label,0,h*.2,`900 ${h*.52}px PF`,RED,{ls:1});X.restore()}
function marker(x,y,s,label,col=RED,a=1){X.save();X.translate(x,y);X.scale(s,s);X.globalAlpha*=a;
 X.save();X.globalAlpha*=.45;X.filter=`blur(${7*SC}px)`;ell(6,12,84,80);fs('#000');X.restore();
 X.beginPath();X.rect(-80,-14,160,14);X.arc(0,0,80,0,PI);fs('#bcae8c');circ(0,-14,80);fs(CREAM);st('#9c8b64',3);circ(0,-14,66);st(col,4);
 txt(label,0,2,`900 ${label.length>4?38:48}px CZ`,col,{ls:2});X.restore()}
// gulv-tryk: tekst i en bue (guld på filt)
function arcText(s,cx,cy,r,a0,font,col,spread,ro=PI/2){X.save();X.font=font;X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';const n=s.length;for(let i=0;i<n;i++){const a=a0+(i-(n-1)/2)*spread;X.save();X.translate(cx+Math.cos(a)*r,cy+Math.sin(a)*r);X.rotate(a+ro);X.fillText(s[i],0,0);X.restore()}X.restore()}

// korthus: kort, der står og læner sig (forfra), falder flade ved kollaps
const HOUSE=(()=>{const out=[],L=17*PI/180,h=200;const lv=[[-150,0,150],[-75,75],[0]];let base=0;lv.forEach((xs,k)=>{xs.forEach(x=>{out.push({x:x-30,y:base,a:-L,k});out.push({x:x+30,y:base,a:L,k})});if(k<2)xs.slice(0,-1).forEach((x,i)=>out.push({x:x+75,y:base-h*Math.cos(L),a:PI/2,k,roof:true}));base-=h*Math.cos(L)+8});
 const rn=R(77);out.forEach((c,i)=>{c.dx=(c.x+(rn()-.5)*120)*1.6;c.dy=260+rn()*220-c.k*40;c.fr=(rn()-.5)*2.6;c.dt=rn()*.12+c.k*.05});return out})();
function cardHouse(t,tc,wob){X.save();const h=200;
 HOUSE.forEach(c=>{const u=eo(lin(t,tc+c.dt,tc+c.dt+.55)),g=ei(lin(t,tc+c.dt,tc+c.dt+.4));
  const sw=wob*Math.sin(t*19+c.x*.02)*(1+c.k*.6)*(c.k+1)*.01;
  X.save();
  if(c.roof&&u<=0){X.translate(c.x+sw*200,c.y+sw*20);X.rotate(sw);rr(-100,-5,200,8,3);fs('#7c0d12');st('#4a070b',1.5);X.restore();return}
  const fx=lerp(c.x,c.dx,u)+sw*(-c.y)*.9,fy=lerp(c.y,c.dy,g);X.translate(fx,fy);
  const ang=lerp(c.roof?0:c.a,c.fr,u)+sw;X.rotate(ang);
  const sy=lerp(1,.62,u);// "lægger sig ned"
  X.save();X.globalAlpha*=.35;X.translate(8+u*10,8);X.scale(.5,.5*sy);X.drawImage(SHADOW(),-(CW+80)/2,-CH-40+u*210,CW+80,CH+80);X.restore();
  X.scale(.5,.5*sy);X.translate(0,u>0?0:-CH/2);if(c.roof&&u>0)X.rotate(0);X.drawImage(cardBack(),-CW/2,-CH/2+(u>0?0:0),CW,CH);X.restore()});
 X.restore()}

// champagneflaske (stående, set fra siden), proppen og skummet styres udefra
function bottle(cork){X.save();X.lineJoin='round';
 X.beginPath();X.moveTo(-58,0);X.lineTo(-58,-250);X.bezierCurveTo(-58,-310,-24,-330,-22,-370);X.lineTo(-22,-440);X.lineTo(22,-440);X.lineTo(22,-370);X.bezierCurveTo(24,-330,58,-310,58,-250);X.lineTo(58,0);X.quadraticCurveTo(0,10,-58,0);
 const g=X.createLinearGradient(-58,0,58,0);g.addColorStop(0,'#0b1a12');g.addColorStop(.3,'#24452f');g.addColorStop(.42,'#5c8a6a');g.addColorStop(.55,'#1f3a28');g.addColorStop(1,'#07120c');X.fillStyle=g;X.fill();st(INK,3);
 // folie
 X.beginPath();X.moveTo(-26,-330);X.bezierCurveTo(-24,-360,-23,-380,-23,-442);X.lineTo(23,-442);X.lineTo(23,-380);X.bezierCurveTo(23,-360,24,-340,26,-330);X.closePath();const f=X.createLinearGradient(-26,0,26,0);f.addColorStop(0,GOLD3);f.addColorStop(.4,GOLD2);f.addColorStop(1,GOLD3);X.fillStyle=f;X.fill();st(INK,2);
 // etiket
 ell(0,-150,52,64);fs(CREAM);st(GOLD,3);txt('CHAMPAGNE',0,-142,'900 13px CZ',INK,{ls:1});txt('BRUT',0,-118,'700 15px PF',RED);X.save();X.translate(0,-184);X.beginPath();X.moveTo(-16,8);X.lineTo(-18,-8);X.lineTo(-8,0);X.lineTo(0,-12);X.lineTo(8,0);X.lineTo(18,-8);X.lineTo(16,8);X.closePath();fs(GOLD);X.restore();
 rr(-24,-300,48,22,6);fs(RED);st(INK,1.5);
 if(cork){X.save();X.translate(0,-446);rr(-15,-30,30,32,5);fs('#d9b98a');st(INK,2);rr(-20,-42,40,16,8);fs('#c9a46e');st(INK,2);X.restore()}
 X.restore()}
function corkAt(x,y,r){X.save();X.translate(x,y);X.rotate(r);rr(-15,-16,30,32,5);fs('#d9b98a');st(INK,2);rr(-20,-28,40,16,8);fs('#c9a46e');st(INK,2);X.restore()}
function coupe(fill,t){X.save();X.lineJoin='round';
 // fod og stilk
 ell(0,0,70,14);fs('rgba(235,245,240,.35)');st('rgba(255,255,255,.8)',2.5);rr(-5,-150,10,150,4);fs('rgba(235,245,240,.4)');st('rgba(255,255,255,.75)',2);
 // skål
 X.beginPath();X.moveTo(-120,-232);X.quadraticCurveTo(-110,-150,0,-150);X.quadraticCurveTo(110,-150,120,-232);X.closePath();X.fillStyle='rgba(225,240,235,.18)';X.fill();
 if(fill>0){X.save();X.clip();const ly=lerp(-150,-226,fill);const g=X.createLinearGradient(0,ly,0,-150);g.addColorStop(0,'#fbe7a2');g.addColorStop(1,'#d6a843');X.fillStyle=g;X.fillRect(-130,ly,260,90);
  X.fillStyle='rgba(255,255,240,.85)';const rn=R(5);for(let i=0;i<26;i++){const bx=-90+rn()*180,sp=40+rn()*60,by=-152-((t*sp+rn()*80)%Math.max(1,(-152-ly)));circ(bx,by,1.5+rn()*2.5);X.fill()}
  ell(0,ly,120*(.8+.2*fill),8);fs('rgba(255,250,225,.9)');X.restore()}
 X.beginPath();X.moveTo(-120,-232);X.quadraticCurveTo(-110,-150,0,-150);X.quadraticCurveTo(110,-150,120,-232);st('rgba(255,255,255,.9)',3);ell(0,-232,120,12);st('rgba(255,255,255,.85)',2.5);
 X.beginPath();X.moveTo(-96,-222);X.quadraticCurveTo(-88,-176,-40,-164);st('rgba(255,255,255,.55)',4);X.restore()}
// boardingpas (liggende kort)
function ticket(x,y,r,s,a=1,seat='14A'){X.save();X.translate(x,y);X.rotate(r);X.scale(s,s);X.globalAlpha*=a;
 X.save();X.globalAlpha*=.4;X.filter=`blur(${9*SC}px)`;rr(-190,-84,390,184,14);fs('#000');X.restore();
 rr(-200,-92,400,184,14);fs('#fbf5e6');st('#b8a57a',2);rr(-200,-92,400,42,{upperLeft:14,upperRight:14,lowerLeft:0,lowerRight:0});fs(RED);
 txt('BOARDING PASS',-186,-62,'700 20px CZ','#fff3df',{al:'left',ls:2});txt('✈',178,-62,'22px sans-serif','#fff3df',{al:'right'});
 txt('CPH',-120,20,'900 58px PF',INK);txt('RIO',70,20,'900 58px PF',RED);
 X.save();X.translate(-26,0);X.beginPath();X.moveTo(-20,-6);X.lineTo(14,-6);X.lineTo(4,-18);X.lineTo(12,-18);X.lineTo(28,-2);X.lineTo(12,14);X.lineTo(4,14);X.lineTo(14,2);X.lineTo(-20,2);X.closePath();fs(GOLD3);X.restore();
 txt('SÆDE '+seat+'   GATE 7   1. KLASSE',-186,62,'700 15px CZ','#6b5a3a',{al:'left',ls:1});
 X.beginPath();X.moveTo(130,-48);X.lineTo(130,90);X.setLineDash([6,6]);st('#b8a57a',2);X.setLineDash([]);
 const rn=R(seat.charCodeAt(1));X.fillStyle=INK;let bx=146;while(bx<190){const w=1+rn()*4;X.fillRect(bx,-36,w,110);bx+=w+1+rn()*3}
 X.restore()}
function stamp(x,y,s,a,rot,label='RIO',sub='DE JANEIRO'){if(a<=0)return;X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.globalAlpha*=a*.92;
 circ(0,0,92);st(RED,7);circ(0,0,74);st(RED,2.5);arcText(sub,0,0,82,-PI/2,'700 15px CZ',RED,.2);
 X.beginPath();X.moveTo(-58,30);X.quadraticCurveTo(-40,-30,-22,-6);X.quadraticCurveTo(-6,-58,22,-40);X.quadraticCurveTo(44,-22,58,30);X.closePath();fs(RED);
 txt(label,0,62,'900 26px CZ',RED,{ls:3});X.globalCompositeOperation='destination-out';const rn=R(9);for(let i=0;i<60;i++){circ(-90+rn()*180,-90+rn()*180,1+rn()*3.5);X.fill()}X.restore()}
// Chicago-kort: skyline med solopgang (levende)
function chicagoArt(sun){const g=X.createLinearGradient(0,-180,0,180);g.addColorStop(0,mixc('#2a2440','#f6d9a0',sun));g.addColorStop(.6,mixc('#3a2a3a','#f3b36b',sun));g.addColorStop(1,mixc('#1d1620','#e07a4a',sun));X.fillStyle=g;X.fillRect(-100,-182,200,364);
 const sy=lerp(120,-30,sun);circ(0,sy,46);fs(mixc('#a01218','#e8361f',sun));X.save();X.globalAlpha=.35*sun;circ(0,sy,74);fs('#ffd38a');X.restore();
 X.fillStyle='rgba(255,230,170,.5)';for(let i=0;i<4;i++){X.fillRect(-100,sy+70+i*14,200,2)}
 X.fillStyle=INK;const B=[[-100,40,30],[-72,-10,22],[-52,60,26],[-30,-70,28],[-6,20,20],[12,-40,24],[34,30,22],[54,-90,30],[82,10,20]];
 B.forEach(([bx,by,w])=>X.fillRect(bx,by,w,200));X.fillRect(-26,-98,6,30);X.fillRect(62,-130,4,42);X.fillRect(72,-120,4,32);
 X.fillStyle=`rgba(255,210,120,${.55*(1-sun)+.15})`;const rn=R(3);B.forEach(([bx,by,w])=>{for(let yy=by+8;yy<150;yy+=12)for(let xx=bx+4;xx<bx+w-4;xx+=7)if(rn()<.4)X.fillRect(xx,yy,3,5)});
 X.fillStyle='rgba(12,10,14,.9)';X.fillRect(-100,140,200,42);txt('CHICAGO',0,170,'900 22px CZ',GOLD2,{ls:4})}
// pandekage/jeton-stak: u=0 jetoner, 1 pandekager
function pancakeStack(x,y,n,u,syr,t){X.save();X.translate(x,y);
 X.save();X.globalAlpha*=.4;X.filter=`blur(${8*SC}px)`;ell(10,16,70,62);fs('#000');X.restore();
 const th=lerp(CHH,22,u),rn=R(41);
 for(let i=0;i<n;i++){const cy=-(i+1)*th,jx=Math.sin(i*2.1)*4*u,rr_=lerp(60,68,u)+Math.sin(i*1.7)*3*u;
  X.beginPath();X.rect(-rr_+jx,cy,rr_*2,th);X.arc(jx,cy+th,rr_,0,PI);fs(mixc('#7a0b10','#9b5a22',u));
  if(u<1){X.save();X.globalAlpha*=1-u;X.fillStyle='#f3ead3';for(let k=0;k<5;k++)X.fillRect(-48+k*24+jx,cy+2,8,th-3);X.restore()}
  if(u>0){X.save();X.globalAlpha*=u;X.fillStyle='rgba(70,30,8,.5)';for(let k=0;k<6;k++)X.fillRect(-rr_+8+k*rr_/3+jx,cy+th*.4,6,2);X.restore()}
  if(u<1){X.save();X.globalAlpha*=1-u;X.translate(jx,cy);X.drawImage(chipTop('r','100'),-62,-62,124,124);X.restore()}
  if(u>0){X.save();X.globalAlpha*=u;X.translate(jx,cy);X.beginPath();for(let k=0;k<=24;k++){const a=k/24*TAU,r2=rr_+Math.sin(a*5+i)*2.5;k?X.lineTo(Math.cos(a)*r2,Math.sin(a)*r2):X.moveTo(Math.cos(a)*r2,Math.sin(a)*r2)}X.closePath();
   const g=X.createRadialGradient(-10,-10,8,0,0,rr_);g.addColorStop(0,'#f0c27a');g.addColorStop(.7,'#d99a4a');g.addColorStop(1,'#a86424');X.fillStyle=g;X.fill();
   X.fillStyle='rgba(120,60,15,.35)';const r3=R(i+5);for(let k=0;k<9;k++){circ((r3()-.5)*80,(r3()-.5)*80,2+r3()*4);X.fill()}X.restore()}}
 const top=-n*th;
 if(u>.6){const b=eo((u-.6)/.4);X.save();X.translate(8,top-4);X.rotate(.2);rr(-20*b,-14*b,40*b,26*b,6);fs('#f7e7a0');st('rgba(170,140,60,.8)',1.5);X.restore()}
 if(syr>0){const g=X.createLinearGradient(-60,top-40,60,top+40);g.addColorStop(0,'#c2671e');g.addColorStop(.5,'#7a3510');g.addColorStop(1,'#4a1e06');X.fillStyle=g;
  X.beginPath();const sr=lerp(10,58,eo(syr));for(let k=0;k<=30;k++){const a=k/30*TAU,r2=sr*(1+.12*Math.sin(a*6+1));k?X.lineTo(Math.cos(a)*r2,top+Math.sin(a)*r2):X.moveTo(Math.cos(a)*r2,top+Math.sin(a)*r2)}X.closePath();X.fill();
  [[-50,.9],[-22,1.2],[14,.7],[44,1.05],[-36,.5]].forEach(([dx,l],k)=>{const L=cl(syr*1.6-k*.12)*l*n*th*.9;if(L<=2)return;rr(dx-6,top+8,12,L,6);X.fill();circ(dx,top+8+L,8);X.fill()});
  X.fillStyle='rgba(255,220,170,.55)';ell(-16,top-14,18*eo(syr),6*eo(syr),-.3);X.fill()}
 X.restore()}
function syrupBottle(){X.save();X.lineJoin='round';X.beginPath();X.moveTo(-50,0);X.lineTo(-50,-160);X.quadraticCurveTo(-50,-200,-18,-210);X.lineTo(-18,-250);X.lineTo(18,-250);X.lineTo(18,-210);X.quadraticCurveTo(50,-200,50,-160);X.lineTo(50,0);X.closePath();
 const g=X.createLinearGradient(-50,0,50,0);g.addColorStop(0,'#4a1e06');g.addColorStop(.35,'#b8611c');g.addColorStop(.5,'#e19a4a');g.addColorStop(1,'#5a2608');X.fillStyle=g;X.fill();st(INK,3);
 rr(-44,-130,88,70,8);fs(CREAM);st(RED,3);txt('SIRUP',0,-88,'900 24px CZ',RED,{ls:2});rr(-22,-270,44,24,5);fs(RED);st(INK,2);X.restore()}
// silkelagen over to kort
function sheet(u,t){if(u<=0)return;const k=eo(u);X.save();X.globalAlpha*=cl(u*3);X.translate(0,lerp(-120,0,k));X.scale(lerp(1.25,1,k),lerp(1.25,1,k));
 const wv=(1-k)*24+4*Math.sin(t*2.2);X.beginPath();X.moveTo(-320,-60);for(let i=0;i<=8;i++){const x=-320+i*80;X.quadraticCurveTo(x-40,-60-wv*Math.sin(i*1.3+t),x,-60+(i%2?6:-4))}
 X.lineTo(340,260);for(let i=8;i>=0;i--){const x=-320+i*80;X.quadraticCurveTo(x+40,280+wv*.6*Math.sin(i*1.7+t*1.4),x,270+(i%2?10:-6))}X.closePath();
 X.save();X.globalAlpha*=.4;X.translate(10,16);X.filter=`blur(${10*SC}px)`;fs('#000');X.restore();
 const g=X.createLinearGradient(-320,-60,340,280);g.addColorStop(0,'#ffffff');g.addColorStop(.5,'#ece6da');g.addColorStop(1,'#d6cfc0');X.fillStyle=g;X.fill();st('rgba(120,110,95,.5)',2);
 X.save();X.clip();X.strokeStyle='rgba(140,125,105,.35)';X.lineWidth=10;[[-210,-40,-120,250],[-30,-50,20,260],[150,-50,110,250],[260,-40,300,240]].forEach(([a,b,c,d],i)=>{X.beginPath();X.moveTo(a+wv*.4,b);X.quadraticCurveTo((a+c)/2+30*Math.sin(t+i),(b+d)/2,c,d);X.stroke()});
 X.strokeStyle='rgba(255,255,255,.8)';X.lineWidth=5;[[-180,-40,-90,250],[0,-50,50,260],[190,-50,150,250]].forEach(([a,b,c,d],i)=>{X.beginPath();X.moveTo(a,b);X.quadraticCurveTo((a+c)/2+30*Math.sin(t+i),(b+d)/2,c,d);X.stroke()});X.restore();
 X.restore()}
// askebæger + cigar; røg tegnes for sig (smoke)
function cigar(glow,band){X.save();
 X.save();X.globalAlpha*=.4;X.filter=`blur(${8*SC}px)`;circ(8,12,112);fs('#000');X.restore();
 circ(0,0,110);const g=X.createRadialGradient(-30,-30,10,0,0,110);g.addColorStop(0,'rgba(220,235,240,.5)');g.addColorStop(1,'rgba(120,140,150,.55)');X.fillStyle=g;X.fill();st('rgba(255,255,255,.75)',3);circ(0,0,74);fs('rgba(40,50,55,.55)');st('rgba(255,255,255,.4)',2);
 [0,TAU/3,2*TAU/3].forEach(a=>{X.save();X.rotate(a);rr(96,-10,22,20,6);fs('rgba(200,215,220,.6)');X.restore()});
 X.save();X.rotate(-.5);X.translate(20,0);
 rr(-150,-17,250,34,16);const cg=X.createLinearGradient(0,-17,0,17);cg.addColorStop(0,'#9a6238');cg.addColorStop(.4,'#6b3f22');cg.addColorStop(1,'#3e2210');X.fillStyle=cg;X.fill();st(INK,2);
 X.strokeStyle='rgba(30,15,5,.45)';X.lineWidth=1.5;for(let i=0;i<8;i++){X.beginPath();X.moveTo(-140+i*30,-16);X.quadraticCurveTo(-125+i*30,0,-140+i*30,16);X.stroke()}
 rr(40,-19,34,38,3);fs(RED);st(GOLD,2.5);X.save();X.translate(57,0);X.rotate(PI/2);txt('CUBA',0,5,'900 12px CZ',GOLD2,{ls:1});X.restore();
 if(band>0){X.save();X.globalAlpha*=band;X.globalCompositeOperation='lighter';circ(57,0,40*band);fs('rgba(255,220,140,.35)');X.restore()}
 rr(-160,-16,16,32,6);fs('#8d8a84');X.fillStyle='rgba(60,60,60,.6)';X.fillRect(-160,-6,16,3);
 X.save();X.globalCompositeOperation='lighter';const eg=X.createRadialGradient(-168,0,2,-168,0,28+30*glow);eg.addColorStop(0,`rgba(255,${150+60*glow},60,${.6+.4*glow})`);eg.addColorStop(1,'rgba(255,60,20,0)');X.fillStyle=eg;circ(-168,0,30+30*glow);X.fill();X.restore();
 X.restore();X.restore()}
function smoke(x,y,t,amt,dir=1,seed=1){if(amt<=0)return;X.save();const rn=R(seed);for(let i=0;i<26;i++){const ph=(t*.35+i/26)%1,a0=rn()*TAU,sp=rn();
  const px=x+Math.sin(ph*6+a0+t*.8)*40*ph+dir*ph*260*sp,py=y-ph*520-rn()*20,r=18+ph*90;const al=amt*.16*Math.sin(PI*ph);if(al<=.005)continue;
  const g=X.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,`rgba(235,232,222,${al})`);g.addColorStop(1,'rgba(235,232,222,0)');X.fillStyle=g;X.fillRect(px-r,py-r,r*2,r*2)}X.restore()}
// tukan (flyvende, set fra siden). wing: -1..1
function toucan(wing,shadow){X.save();X.lineJoin='round';
 const body=()=>{ // krop
  X.beginPath();X.moveTo(-110,10);X.quadraticCurveTo(-60,-46,20,-40);X.quadraticCurveTo(70,-36,72,0);X.quadraticCurveTo(60,34,0,36);X.quadraticCurveTo(-60,36,-110,10);X.closePath()};
 if(shadow){body();X.fill();X.beginPath();X.moveTo(62,-20);X.bezierCurveTo(120,-40,190,-20,200,8);X.bezierCurveTo(160,14,110,16,64,10);X.closePath();X.fill();X.save();X.translate(-10,-20);X.scale(1,wing);X.beginPath();X.moveTo(-40,0);X.quadraticCurveTo(-30,-110,40,-120);X.quadraticCurveTo(30,-50,30,0);X.closePath();X.fill();X.restore();X.restore();return}
 // bagvinge
 X.save();X.translate(0,-18);X.scale(1,-wing*.8);X.beginPath();X.moveTo(-36,0);X.quadraticCurveTo(-20,-100,50,-118);X.quadraticCurveTo(36,-50,34,0);X.closePath();fs('#0d0c0b');X.restore();
 // hale
 X.beginPath();X.moveTo(-100,4);X.lineTo(-170,-10);X.lineTo(-168,22);X.closePath();fs('#0d0c0b');
 body();fs('#141210');st('#000',2);
 X.beginPath();X.moveTo(10,-38);X.quadraticCurveTo(60,-40,66,-6);X.quadraticCurveTo(54,26,20,30);X.quadraticCurveTo(28,0,10,-38);fs('#fff2c4');
 rr(-40,26,26,10,4);fs(RED);
 // næb
 X.beginPath();X.moveTo(62,-24);X.bezierCurveTo(120,-48,190,-26,204,8);X.bezierCurveTo(160,16,110,14,64,8);X.closePath();const g=X.createLinearGradient(60,0,204,0);g.addColorStop(0,'#f3c21a');g.addColorStop(.6,'#f08a1c');g.addColorStop(1,'#e2501a');X.fillStyle=g;X.fill();st(INK,2);
 X.beginPath();X.moveTo(176,-14);X.bezierCurveTo(190,-10,200,0,204,8);X.bezierCurveTo(196,10,186,10,176,10);X.closePath();fs(INK);
 X.beginPath();X.moveTo(64,-6);X.quadraticCurveTo(130,-8,190,2);st('rgba(0,0,0,.5)',2);
 ell(46,-16,12,11);fs('#5fb4e4');circ(48,-16,4.5);fs(INK);circ(50,-18,1.5);fs('#fff');
 // forvinge
 X.save();X.translate(-10,-20);X.scale(1,wing);X.beginPath();X.moveTo(-44,0);X.quadraticCurveTo(-30,-112,44,-124);X.quadraticCurveTo(34,-60,32,0);X.closePath();fs('#1d1a17');st('#000',2);
 X.strokeStyle='rgba(255,255,255,.12)';X.lineWidth=2;for(let i=0;i<4;i++){X.beginPath();X.moveTo(-30+i*16,-4);X.lineTo(-10+i*14,-90+i*8);X.stroke()}X.restore();
 X.restore()}
// instant-kamera forfra
function camera(flash,eject,dev,t){X.save();X.lineJoin='round';
 X.save();X.globalAlpha*=.4;X.filter=`blur(${12*SC}px)`;rr(-250,-300,520,330,40);fs('#000');X.restore();
 // foto ud af sprækken
 if(eject>0){const py=lerp(-60,170,eo(eject));X.save();X.beginPath();X.rect(-260,-60,520,600);X.clip();X.translate(0,py);X.rotate(.05*eject);
  rr(-120,-30,240,280,6);fs('#fbf8f0');st('#cfc6b4',2);rr(-100,-10,200,200,2);const d=cl(dev);X.fillStyle=mixc('#1a1a1e','#e9d3b0',d*.8);X.fill();
  if(d>0){X.save();X.globalAlpha*=d;X.beginPath();X.rect(-100,-10,200,200);X.clip();const g=X.createRadialGradient(0,70,10,0,90,150);g.addColorStop(0,'#f6c38a');g.addColorStop(1,'#7b3a2a');X.fillStyle=g;X.fillRect(-100,-10,200,200);
   [[-40,120,1],[40,120,0]].forEach(([cx,cy,q])=>{X.fillStyle='#1b1410';ell(cx,cy-60,24,28);X.fill();X.beginPath();X.moveTo(cx-50,cy+80);X.quadraticCurveTo(cx-48,cy-20,cx,cy-24);X.quadraticCurveTo(cx+48,cy-20,cx+50,cy+80);X.fill();
    X.fillStyle=GOLD;X.beginPath();X.moveTo(cx-18,cy-82);X.lineTo(cx-20,cy-100);X.lineTo(cx-8,cy-90);X.lineTo(cx,cy-104);X.lineTo(cx+8,cy-90);X.lineTo(cx+20,cy-100);X.lineTo(cx+18,cy-82);X.closePath();X.fill()});
   pip('h',0,30,50,RED);X.restore()}
  X.restore()}
 rr(-260,-320,520,300,40);const g=X.createLinearGradient(0,-320,0,-20);g.addColorStop(0,'#f3ecdc');g.addColorStop(1,'#d8cdb6');X.fillStyle=g;X.fill();st(INK,3);
 rr(-260,-120,520,100,{upperLeft:0,upperRight:0,lowerLeft:40,lowerRight:40});fs('#1c1917');X.fillStyle=RED;X.fillRect(-260,-130,520,12);
 rr(-200,-56,400,14,7);fs('#000');
 // linse
 circ(-20,-190,112);fs('#1c1917');st(INK,3);circ(-20,-190,92);fs('#2b2826');st('#55504a',4);circ(-20,-190,66);const lg=X.createRadialGradient(-40,-210,4,-20,-190,66);lg.addColorStop(0,'#5a6a8a');lg.addColorStop(.5,'#1a2236');lg.addColorStop(1,'#05070c');X.fillStyle=lg;X.fill();
 ell(-44,-214,20,12,-.6);fs('rgba(255,255,255,.55)');circ(4,-168,6);fs('rgba(255,255,255,.35)');
 // blitz-vindue
 rr(120,-300,110,64,8);fs('#e9eef2');st(INK,3);X.save();X.beginPath();X.roundRect(120,-300,110,64,8);X.clip();X.strokeStyle='rgba(120,140,160,.6)';X.lineWidth=2;for(let i=0;i<14;i++){X.beginPath();X.moveTo(120+i*9,-300);X.lineTo(110+i*9,-236);X.stroke()}X.restore();
 if(flash>0){X.save();X.globalCompositeOperation='lighter';X.globalAlpha=cl(flash);rr(120,-300,110,64,8);fs('#ffffff');const fg=X.createRadialGradient(175,-268,10,175,-268,260);fg.addColorStop(0,'rgba(255,255,255,.9)');fg.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=fg;circ(175,-268,260);X.fill();X.restore()}
 rr(150,-200,70,44,8);fs('#1c1917');st('#55504a',3);circ(200,-340,18);fs(RED);st(INK,3);X.fillStyle='#1c1917';X.fillRect(186,-330,28,10);
 txt('INSTANT',140,-140,'700 16px CZ','#6b5a3a',{ls:3,al:'left'});
 X.restore()}
// hænder (stiliserede). Hans: sort ærme, hvid manchet, guld-manchetknap. Hendes: rødt ærme, guldarmring, røde negle
function sleeveHis(len){X.save();rr(-60,0,120,len,20);fs('#141312');st('#000',2);rr(-64,-6,128,40,10);fs('#f6f1e6');st(INK,2);circ(36,14,8);fs(GOLD);st(INK,1.5);X.restore()}
function handHoldingFan(cards,spread,t){// pivot ved (0,0); kortene vifter op
 cards.forEach((c,i)=>{const a=(i-(cards.length-1)/2)*.2*spread;X.save();X.rotate(a);card({x:0,y:-190,r:0,s:.82,face:c,lift:2,noShadow:i>0});X.restore()});
 X.save();X.translate(0,40);X.rotate(.1);sleeveHis(420);X.restore();
 X.save();X.translate(-6,10);ell(0,0,62,52,.2);fs(SKIN);st(INK,2.5);X.restore();
 X.save();X.translate(-30,-28);X.rotate(-.5);rr(-18,-62,36,76,18);fs(SKIN);st(INK,2.5);ell(0,-50,11,13);fs('#f6dcc0');st('rgba(0,0,0,.25)',1.5);X.restore()}
function herHand(grab){X.save();X.lineJoin='round';
 rr(-46,30,92,620,26);fs('#a5121a');st('#4a070b',2);X.fillStyle='rgba(0,0,0,.18)';X.fillRect(16,30,26,620);rr(-54,30,108,44,14);fs('#7c0b11');st('#4a070b',2);X.fillStyle=GOLD;for(let i=0;i<4;i++){circ(-30+i*20,52,4);X.fill()}
 rr(-48,8,96,32,10);const g=X.createLinearGradient(-48,0,48,0);g.addColorStop(0,GOLD3);g.addColorStop(.5,GOLD2);g.addColorStop(1,GOLD3);X.fillStyle=g;X.fill();st(INK,2);
 // håndflade
 X.beginPath();X.moveTo(-40,14);X.quadraticCurveTo(-52,-40,-36,-70);X.lineTo(36,-70);X.quadraticCurveTo(50,-36,40,14);X.closePath();fs(SKIN);st(INK,2.5);
 const cf=lerp(0,1,grab);[[-30,-64,.08],[-10,-72,0],[10,-72,-.04],[28,-64,-.1]].forEach(([fx,fy,a],i)=>{const L=lerp(92-Math.abs(i-1.5)*10,46,cf);X.save();X.translate(fx,fy);X.rotate(a);rr(-10,-L,20,L+8,10);fs(SKIN);st(INK,2.2);rr(-8,-L,16,22,{upperLeft:8,upperRight:8,lowerLeft:3,lowerRight:3});fs(RED);st('#5a0509',1.2);X.restore()});
 X.save();X.translate(-40,-6);X.rotate(lerp(-.9,-.3,cf));rr(-10,-62,20,66,10);fs(SKIN);st(INK,2.2);rr(-8,-62,16,20,8);fs(RED);X.restore();
 X.restore()}
function pointerHand(press){X.save();X.lineJoin='round';sleeveHis(520);
 X.translate(0,-10);X.beginPath();X.moveTo(-50,20);X.quadraticCurveTo(-60,-40,-34,-66);X.lineTo(40,-66);X.quadraticCurveTo(58,-30,50,20);X.closePath();fs(SKIN);st(INK,2.5);
 [[-26,-62],[0,-66],[24,-62]].forEach(([fx,fy],i)=>{if(i===0)return;rr(fx-12,fy-26,24,34,12);fs(SKIN);st(INK,2)});
 const L=lerp(150,132,press);rr(-38,-66-L,26,L+20,13);fs(SKIN);st(INK,2.5);rr(-35,-66-L,20,22,9);fs('#f6dcc0');st('rgba(0,0,0,.25)',1.5);
 X.restore()}
// roulette set ovenfra. w = hjulets vinkel. ball = {a,r} eller null
const ROUL=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26];
function roulette(w,ball,t){X.save();X.lineJoin='round';const R0=470;
 X.save();X.globalAlpha*=.5;X.filter=`blur(${18*SC}px)`;circ(16,26,R0);fs('#000');X.restore();
 circ(0,0,R0);let g=X.createRadialGradient(-80,-80,40,0,0,R0);g.addColorStop(0,'#6b3a1c');g.addColorStop(1,'#2a1408');X.fillStyle=g;X.fill();st(INK,4);
 circ(0,0,R0-14);st(GOLD,5);
 circ(0,0,R0-30);g=X.createRadialGradient(0,0,R0-120,0,0,R0-30);g.addColorStop(0,'#3b1f0e');g.addColorStop(.7,'#7a4524');g.addColorStop(1,'#4a2610');X.fillStyle=g;X.fill();
 // diamanter på kuglebanen
 for(let i=0;i<8;i++){X.save();X.rotate(i*TAU/8+.2);X.translate(R0-80,0);X.rotate(PI/4);X.fillStyle=GOLD2;X.fillRect(-7,-7,14,14);X.restore()}
 X.save();X.rotate(w);const r1=R0-110,r2=R0-200,n=37;
 for(let i=0;i<n;i++){const a0=i*TAU/n-PI/2-TAU/n/2,a1=a0+TAU/n;X.beginPath();X.arc(0,0,r1,a0,a1);X.arc(0,0,r2,a1,a0,true);X.closePath();fs(ROUL[i]===0?'#0f6b3a':i%2?RED:'#141210');
  X.save();X.rotate(a0+TAU/n/2+PI/2);txt(String(ROUL[i]),0,-r1+30,'700 26px CZ','#f3ead3');X.restore();
  X.beginPath();X.arc(0,0,r2,a0,a1);X.arc(0,0,r2-46,a1,a0,true);X.closePath();fs(i%2?'#5a1012':'#2a2622');
  X.save();X.rotate(a0);X.beginPath();X.moveTo(r2-46,0);X.lineTo(r1,0);st(GOLD,3);X.restore()}
 circ(0,0,r1);st(GOLD,3);circ(0,0,r2);st(GOLD,2);
 circ(0,0,r2-46);g=X.createRadialGradient(-40,-40,10,0,0,r2-46);g.addColorStop(0,'#a8683a');g.addColorStop(1,'#4a2610');X.fillStyle=g;X.fill();st(GOLD,3);
 for(let i=0;i<4;i++){X.save();X.rotate(i*PI/2);rr(-7,-150,14,150,6);const gg=X.createLinearGradient(-7,0,7,0);gg.addColorStop(0,GOLD3);gg.addColorStop(.5,GOLD2);gg.addColorStop(1,GOLD3);X.fillStyle=gg;X.fill();circ(0,-154,16);fs(GOLD2);st(GOLD3,2);X.restore()}
 circ(0,0,36);fs(GOLD2);st(GOLD3,3);circ(-8,-8,10);fs('rgba(255,255,255,.6)');
 X.restore();
 if(ball){const bx=Math.cos(ball.a)*ball.r,by=Math.sin(ball.a)*ball.r;X.save();X.globalAlpha*=.5;circ(bx+5,by+7,14);fs('#000');X.restore();circ(bx,by,14);g=X.createRadialGradient(bx-5,by-5,2,bx,by,14);g.addColorStop(0,'#ffffff');g.addColorStop(1,'#c9c2b2');X.fillStyle=g;X.fill();st('rgba(0,0,0,.4)',1.5)}
 X.restore()}
// krone (stående, forfra) – stor
function crownPath(){X.beginPath();X.moveTo(-250,0);X.lineTo(-268,-230);X.lineTo(-160,-120);X.lineTo(-90,-280);X.lineTo(0,-150);X.lineTo(90,-280);X.lineTo(160,-120);X.lineTo(268,-230);X.lineTo(250,0);X.closePath()}
function crown(t){X.save();X.lineJoin='round';
 X.beginPath();X.moveTo(-200,-40);X.quadraticCurveTo(0,-260,200,-40);X.closePath();fs('#8f0f15');
 crownPath();const g=X.createLinearGradient(-260,-280,260,0);g.addColorStop(0,GOLD3);g.addColorStop(.35,GOLD2);g.addColorStop(.55,GOLD);g.addColorStop(1,GOLD3);X.fillStyle=g;X.fill();st(INK,4);
 X.save();crownPath();X.clip();const sh=((t*.6)%2)-.5;const s2=X.createLinearGradient(-300+sh*600,-300,-140+sh*600,0);s2.addColorStop(0,'rgba(255,255,255,0)');s2.addColorStop(.5,'rgba(255,255,240,.55)');s2.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=s2;X.fillRect(-300,-300,600,320);X.restore();
 rr(-262,-40,524,52,10);fs(GOLD);st(INK,3);
 [[-170,RED],[-60,BLUE],[60,BLUE],[170,RED]].forEach(([x,c])=>{ell(x,-14,22,16);fs(c);st(INK,2);ell(x-6,-18,6,4);fs('rgba(255,255,255,.6)')});ell(0,-14,30,20);fs('#0f6b3a');st(INK,2);
 [[-268,-230],[-90,-280],[90,-280],[268,-230]].forEach(q=>{circ(q[0],q[1],16);fs('#fbf6ea');st(INK,2);circ(q[0]-5,q[1]-5,5);fs('#fff')});
 ell(0,-120,26,34);fs(RED);st(INK,2);
 X.restore()}
// guldmønt (vendes: c = cos)
function coin(c,lbl){X.save();X.scale(1,Math.max(.04,Math.abs(c)));circ(0,0,64);const g=X.createLinearGradient(-64,-64,64,64);g.addColorStop(0,GOLD2);g.addColorStop(.5,GOLD);g.addColorStop(1,GOLD3);X.fillStyle=g;X.fill();st(INK,3);circ(0,0,52);st(GOLD3,2.5);
 if(c>=0){X.beginPath();X.moveTo(-28,14);X.lineTo(-32,-14);X.lineTo(-14,0);X.lineTo(0,-22);X.lineTo(14,0);X.lineTo(32,-14);X.lineTo(28,14);X.closePath();fs(GOLD3);txt('ALT',0,38,'900 18px CZ',GOLD3,{ls:2})}
 else{txt('0',0,22,'900 60px PF',GOLD3);txt('INTET',0,42,'900 14px CZ',GOLD3,{ls:2})}X.restore()}
// croupier-rive
function rake(){X.save();X.lineJoin='round';rr(0,-10,900,20,10);const g=X.createLinearGradient(0,-10,0,10);g.addColorStop(0,'#8a5a2e');g.addColorStop(1,'#4a2a10');X.fillStyle=g;X.fill();st(INK,2);
 rr(-26,-130,30,260,8);X.fillStyle=g;X.fill();st(INK,2);rr(-30,-130,8,260,4);fs(GOLD);X.restore()}
// plakette-jeton (rektangulær) "BLIV HER"
function plaque(lbl){X.save();X.save();X.globalAlpha*=.45;X.filter=`blur(${10*SC}px)`;rr(-150,-80,310,176,22);fs('#000');X.restore();
 rr(-160,-90,320,180,22);const g=X.createLinearGradient(-160,-90,160,90);g.addColorStop(0,'#1c1a19');g.addColorStop(1,'#000');X.fillStyle=g;X.fill();st(GOLD,6);rr(-140,-70,280,140,14);st(GOLD2,2);
 rr(-160,-90,320,180,22);X.save();X.clip();X.fillStyle='rgba(255,255,255,.08)';X.beginPath();X.moveTo(-160,-90);X.lineTo(20,-90);X.lineTo(-80,90);X.lineTo(-160,90);X.closePath();X.fill();X.restore();
 txt(lbl,0,24,'900 58px CZ',GOLD2,{ls:4});txt('★ 10 000 ★',0,-34,'700 18px CZ',GOLD,{ls:3});X.restore()}
// lydbølger (guld)
function waves(x,y,ang,n,u,a=1){X.save();X.translate(x,y);X.rotate(ang);X.lineCap='round';for(let i=0;i<n;i++){const k=((u+i/n)%1);X.globalAlpha=a*Math.sin(PI*k);X.beginPath();X.arc(0,0,40+k*170,-.5,.5);X.strokeStyle=GOLD2;X.lineWidth=8*(1-k*.6);X.stroke()}X.restore()}
// glimt (4-takket stjerne)
function glint(x,y,s,a=1){if(s<=0||a<=0)return;X.save();X.globalCompositeOperation='lighter';X.globalAlpha*=a;X.translate(x,y);
 const g=X.createRadialGradient(0,0,0,0,0,s*.5);g.addColorStop(0,'rgba(255,250,225,.95)');g.addColorStop(1,'rgba(255,230,160,0)');X.fillStyle=g;circ(0,0,s*.5);X.fill();
 X.fillStyle='rgba(255,248,220,.95)';[0,PI/2].forEach(r=>{X.save();X.rotate(r);X.beginPath();X.moveTo(-s,0);X.quadraticCurveTo(0,-s*.05,s,0);X.quadraticCurveTo(0,s*.05,-s,0);X.fill();X.restore()});X.restore()}
