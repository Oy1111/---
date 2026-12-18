// NJ-FOTOS: de "fremkaldte" billeder fra engangskameraet i "Nik & Jay" (TopGunn ft. Benjamin Hav). Alt er tegnet i kode.
// Hver funktion tegner ét motiv i billedkoordinater (portræt 800×960, kameraets eget foto er landskab) og bages med film-look i
// nikjay-scene.js. Ingen logoer, ingen bilmærker, ingen rigtige personer (undtagen det ene rigtige foto fra musikvideoen).
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const lerp=(a,b,k)=>a+(b-a)*k;
function R(seed){let s=seed>>>0||1;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
function lg(c,x0,y0,x1,y1,st){const g=c.createLinearGradient(x0,y0,x1,y1);st.forEach(([o,k])=>g.addColorStop(o,k));return g}
function rg(c,x,y,r0,r1,st){const g=c.createRadialGradient(x,y,r0,x,y,r1);st.forEach(([o,k])=>g.addColorStop(o,k));return g}
function rect(c,x,y,w,h,f){c.fillStyle=f;c.fillRect(x,y,w,h)}
function circ(c,x,y,r,f){c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle=f;c.fill()}
function ell(c,x,y,rx,ry,f,rot=0){c.beginPath();c.ellipse(x,y,rx,ry,rot,0,TAU);c.fillStyle=f;c.fill()}
function rr(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function poly(c,pts,f){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.fillStyle=f;c.fill()}
function txt(c,s,x,y,size,wt,col,al='center',fam='Inter'){c.font=`${wt} ${size}px ${fam}`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=col;c.fillText(s,x,y)}

// ---------- himmel, sol, skyer, hav, sand ----------
function sky(c,w,hy,st){rect(c,0,0,w,hy+3,lg(c,0,0,0,hy,st))}
function sun(c,x,y,r,core,glow,ga=.6,k=5){c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,x,y,r*.6,r*k,[[0,`rgba(${glow},${ga})`],[.35,`rgba(${glow},${ga*.35})`],[1,`rgba(${glow},0)`]]);c.fillRect(x-r*k,y-r*k,r*2*k,r*2*k);c.restore();circ(c,x,y,r,core)}
function cloud(c,x,y,w,h,col,seed){const r=R(seed);c.save();c.fillStyle=col;for(let i=0;i<9;i++){const u=i/8;c.beginPath();c.ellipse(x+(u-.5)*w,y-Math.sin(u*PI)*h*.35*(.6+r()*.6),w*(.12+r()*.1),h*(.3+r()*.25),0,0,TAU);c.fill()}c.restore()}
function streak(c,x,y,w,h,col,a=1){c.save();c.globalAlpha*=a;c.fillStyle=rg(c,x,y,0,w/2,[[0,col],[1,col.replace(/[\d.]+\)$/,'0)')]]);c.translate(x,y);c.scale(1,h/w);c.beginPath();c.arc(0,0,w/2,0,TAU);c.fill();c.restore()}
function sea(c,w,hy,h2,st){rect(c,0,hy,w,h2-hy,lg(c,0,hy,0,h2,st))}
function glitter(c,x,hy,h2,col,seed,spread=1,n=140){const r=R(seed);c.save();c.globalCompositeOperation='screen';c.fillStyle=col;for(let i=0;i<n;i++){const v=Math.pow(r(),1.4),y=hy+2+v*(h2-hy),sp=(14+v*(h2-hy)*.9)*spread,xx=x+(r()-.5)*2*sp*(.3+r()*.7),L=3+v*26*r();c.globalAlpha=.25+.75*(1-v)*r();c.fillRect(xx-L/2,y,L,1+v*2.2)}c.restore()}
function waves(c,w,hy,h2,col,seed){const r=R(seed);c.save();c.strokeStyle=col;c.lineCap='round';for(let i=0;i<60;i++){const v=r(),y=hy+4+v*v*(h2-hy),x=r()*w,L=8+v*60;c.lineWidth=.6+v*1.6;c.globalAlpha=.2+.4*r();c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+L/2,y-1.5-v*2,x+L,y);c.stroke()}c.restore()}
function sand(c,w,y0,h2,st,seed,spk=['rgba(255,255,255,.18)','rgba(0,0,0,.14)']){rect(c,0,y0,w,h2-y0,lg(c,0,y0,0,h2,st));const r=R(seed);for(let i=0;i<1600;i++){const v=r(),y=y0+v*(h2-y0),x=r()*w;c.fillStyle=spk[i%2];const s=.5+v*1.8*r();c.fillRect(x,y,s,s)}}
function prints(c,pts,col,s){for(const[x,y,k,a]of pts){c.save();c.translate(x,y);c.rotate(a||0);c.scale(k,k*.55);ell(c,0,0,s*.38,s,col);ell(c,0,-s*1.25,s*.42,s*.42,col);c.restore()}}
function gull(c,x,y,s,col){c.save();c.strokeStyle=col;c.lineWidth=s*.16;c.lineCap='round';c.beginPath();c.moveTo(x-s,y-s*.2);c.quadraticCurveTo(x-s*.45,y-s*.55,x,y);c.quadraticCurveTo(x+s*.45,y-s*.55,x+s,y-s*.2);c.stroke();c.restore()}
function stars(c,w,h,n,seed,a=.8){const r=R(seed);for(let i=0;i<n;i++){c.globalAlpha=a*r();circ(c,r()*w,r()*h,.5+r()*1.3,'#fff')}c.globalAlpha=1}

// ---------- figurer (silhuetter): fødder i (x,y), højde s px ----------
// pose: arme [skulderens vinkel, albuens knæk], ben [hofte, knæ]; vinkel 0 = lige ned, + = mod højre (π = lige op)
const POSE={stand:{la:[-.12,.05],ra:[.12,-.05],ll:[-.05,0],rl:[.05,0]},hug:{la:[-.16,.1],ra:[1.62,.55],ll:[-.06,0],rl:[.06,0]},
 jump:{la:[-2.6,-.2],ra:[2.6,.2],ll:[-.7,1.2],rl:[.7,-1.2]},run:{la:[-.7,-1.1],ra:[.6,1.0],ll:[-.5,.35],rl:[.42,.7]},
 runb:{la:[.55,1.0],ra:[-.65,-1.1],ll:[.45,-.3],rl:[-.4,-.75]},five:{la:[-.14,.08],ra:[2.72,.12],ll:[-.07,0],rl:[.08,0]},five2:{la:[-2.72,-.12],ra:[.14,-.08],ll:[-.08,0],rl:[.07,0]},
 sit:{la:[-.2,.4],ra:[.2,-.4],ll:[-.1,0],rl:[.1,0],thigh:.09,shin:.22},hold:{la:[-.14,.15],ra:[1.95,.45],ll:[-.06,0],rl:[.06,0]},hold2:{la:[-1.95,-.45],ra:[.14,-.15],ll:[-.06,0],rl:[.06,0]}};
function guy(c,x,y,s,pose,o={}){const P=typeof pose==='string'?POSE[pose]:pose,col=o.col||'#0c0a12',wind=o.wind??1;c.save();c.translate(x,y);c.scale(s,s);if(o.flip)c.scale(-1,1);
 c.fillStyle=c.strokeStyle=col;c.lineCap='round';c.lineJoin='round';const hip=-.475,sh=-.805,th=P.thigh??.245,sn=P.shin??.235;
 const seg=(x0,y0,a1,L1,a2,L2,w1,w2)=>{const kx=x0+Math.sin(a1)*L1,ky=y0+Math.cos(a1)*L1,fx=kx+Math.sin(a1+a2)*L2,fy=ky+Math.cos(a1+a2)*L2;
  c.lineWidth=w1;c.beginPath();c.moveTo(x0,y0);c.lineTo(kx,ky);c.stroke();c.lineWidth=w2;c.beginPath();c.moveTo(kx,ky);c.lineTo(fx,fy);c.stroke();return[fx,fy]};
 // ben i posede bukser + sneakers
 for(const[hx,L]of[[-.052,P.ll],[.052,P.rl]]){const f=seg(hx,hip,L[0],th,L[1],sn,.098,.082);ell(c,f[0]+(hx<0?-.022:.022),f[1]+.008,.054,.025,col)}
 // stor t-shirt
 c.beginPath();c.moveTo(-.04,sh-.03);c.quadraticCurveTo(-.115,sh-.03,-.14,sh+.015);c.quadraticCurveTo(-.155,sh+.12,-.135,hip+.04);c.quadraticCurveTo(0,hip+.07,.135,hip+.04);
 c.quadraticCurveTo(.155,sh+.12,.14,sh+.015);c.quadraticCurveTo(.115,sh-.03,.04,sh-.03);c.closePath();c.fill();
 // arme (ærmer + hænder)
 for(const[sx,A]of[[-.118,P.la],[.118,P.ra]]){c.lineWidth=.085;const f=seg(sx,sh+.03,A[0],.18,A[1],.17,.072,.052);circ(c,f[0],f[1],.03,col)}
 // hals, hoved, durag med haler der blafrer
 c.fillRect(-.024,sh-.075,.048,.06);ell(c,0,sh-.122,.06,.072,col);ell(c,0,sh-.13,.066,.068,col);
 for(const k of[0,1]){c.lineWidth=.026-k*.006;const y0=sh-.105,wv=o.wave??0;c.beginPath();c.moveTo(.012*wind,y0);c.bezierCurveTo(.05*wind,y0+.02,.07*wind,y0+.055+wv,(.1+k*.035)*wind,y0+.085+k*.03);c.stroke()}
 c.restore()}
function backGuy(c,x,y,s,o={}){ // ryggen til, siddende ved bålet: x = midt, y = bund. Mørk hættetrøje, varm kant fra ilden, blank durag
 c.save();c.translate(x,y);c.scale(s,s);const tee=o.tee||'#2a2230',dr=o.durag||'#9e1b26';
 const body=()=>{c.beginPath();c.moveTo(-.3,0);c.bezierCurveTo(-.31,-.22,-.29,-.4,-.21,-.47);c.quadraticCurveTo(-.12,-.53,-.07,-.55);c.lineTo(.07,-.55);c.quadraticCurveTo(.12,-.53,.21,-.47);c.bezierCurveTo(.29,-.4,.31,-.22,.3,0);c.closePath()};
 c.save();c.translate(0,-.012);body();c.fillStyle='rgba(255,150,70,.85)';c.fill();c.restore();
 body();const g=c.createLinearGradient(-.3,0,.3,0);g.addColorStop(0,'#15111a');g.addColorStop(.5,tee);g.addColorStop(1,'#15111a');c.fillStyle=g;c.fill();
 c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=.008;for(const k of[-.1,.12]){c.beginPath();c.moveTo(k,-.45);c.quadraticCurveTo(k+.03,-.22,k-.02,0);c.stroke()}
 // nakke + hoved med durag
 c.fillStyle='#22171a';c.fillRect(-.05,-.62,.1,.09);
 c.fillStyle='rgba(255,150,70,.8)';c.beginPath();c.ellipse(0,-.7-.01,.122,.135,0,0,TAU);c.fill();
 c.fillStyle=dr;c.beginPath();c.ellipse(0,-.7,.12,.134,0,0,TAU);c.fill();
 const d=c.createLinearGradient(-.12,-.83,.12,-.6);d.addColorStop(0,'rgba(255,255,255,.4)');d.addColorStop(.4,'rgba(255,255,255,0)');d.addColorStop(1,'rgba(0,0,0,.45)');c.fillStyle=d;c.fill();
 c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=.008;c.beginPath();c.moveTo(-.08,-.79);c.quadraticCurveTo(0,-.83,.07,-.78);c.stroke();c.beginPath();c.moveTo(0,-.83);c.lineTo(0,-.6);c.stroke();
 c.fillStyle=dr;for(const k of[-1,1]){const sw=o.sway||0;c.beginPath();c.moveTo(k*.018,-.6);c.bezierCurveTo(k*.04,-.5,k*.012,-.42,k*.04+sw,-.33);c.lineTo(k*.075+sw,-.34);c.bezierCurveTo(k*.05,-.43,k*.07,-.51,k*.05,-.6);c.closePath();c.fill()}
 c.restore()}
function bonfire(c,x,y,s,seed,o={}){const r=R(seed);c.save();c.translate(x,y);c.scale(s,s);
 c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,0,-.45,0,1.6,[[0,'rgba(255,150,60,.75)'],[.3,'rgba(255,110,40,.3)'],[1,'rgba(255,80,20,0)']]);c.fillRect(-1.7,-2.1,3.4,3.4);c.restore();
 // brændestabel
 for(let i=0;i<12;i++){const a=-.55+i*.1+(r()-.5)*.08,L=.5+r()*.25;c.save();c.rotate(a);rr(c,-.025,-L,.05,L+.02,.02);c.fillStyle=i%2?'#2b1810':'#3a2216';c.fill();c.restore()}
 // flammer i lag
 c.globalCompositeOperation='lighter';
 const layers=[['rgba(200,40,10,.55)',1,.62],['rgba(255,110,20,.6)',.82,.5],['rgba(255,190,60,.7)',.6,.36],['rgba(255,245,200,.8)',.36,.2]];
 for(const[col,hk,wk]of layers){for(let j=0;j<5;j++){const ox=(r()-.5)*wk*1.1,hh=hk*(.7+r()*.5),ww=wk*(.35+r()*.3);c.fillStyle=col;c.beginPath();c.moveTo(ox-ww,-.12);c.bezierCurveTo(ox-ww*.9,-.12-hh*.45,ox-ww*.1+(r()-.5)*.2,-.12-hh*.7,ox+(r()-.5)*.25,-.12-hh);c.bezierCurveTo(ox+ww*.2,-.12-hh*.6,ox+ww,-.12-hh*.4,ox+ww,-.12);c.closePath();c.fill()}}
 // gnister
 for(let i=0;i<(o.sparks||60);i++){const v=r(),xx=(r()-.5)*(.5+v*1.6),yy=-.4-v*1.9;c.globalAlpha=.4+.6*(1-v);circ(c,xx,yy,.006+.012*r(),'#ffd59a')}
 c.restore()}
function flashFall(c,w,h,x,y,r,dark=.82){c.save();c.globalCompositeOperation='multiply';c.fillStyle=rg(c,x,y,r*.2,r,[[0,'#fff'],[.55,'#bdb6c4'],[1,`rgba(${20},${22},${38},${dark})`]]);c.fillRect(0,0,w,h);c.restore()}

// ---------- bilen: retro cabriolet i profil (ingen mærker) ----------
function car(c,x,y,s,col='#9fd9c7',o={}){c.save();c.translate(x,y);c.scale(s,s);
 ell(c,0,4,330,22,'rgba(0,0,0,.28)');
 for(const wx of[-200,205]){ell(c,wx,-58,70,70,'#1b1715')}
 const g=lg(c,0,-160,0,-40,[[0,'#d9fff2'],[.25,col],[.8,col],[1,'#5c9a8b']]);c.fillStyle=g;
 c.beginPath();c.moveTo(-318,-62);c.bezierCurveTo(-326,-110,-300,-124,-258,-128);c.lineTo(-112,-138);c.lineTo(-96,-150);c.lineTo(150,-152);c.bezierCurveTo(250,-152,300,-132,312,-108);c.quadraticCurveTo(322,-84,314,-60);c.lineTo(300,-44);c.lineTo(-304,-44);c.closePath();c.fill();
 c.strokeStyle='rgba(255,255,255,.55)';c.lineWidth=3;c.beginPath();c.moveTo(-300,-118);c.quadraticCurveTo(-200,-130,-112,-134);c.stroke();
 // sæder, rat, rude
 for(const sx of[-20,80]){rr(c,sx,-214,62,70,18);c.fillStyle='#c7392f';c.fill();rr(c,sx+6,-206,50,8,4);c.fillStyle='rgba(255,255,255,.25)';c.fill()}
 c.strokeStyle='#2a2a2a';c.lineWidth=6;c.beginPath();c.ellipse(-62,-170,8,22,.5,0,TAU);c.stroke();
 poly(c,[[-96,-150],[-44,-238],[-30,-238],[-80,-150]],'rgba(200,235,255,.45)');c.strokeStyle='#e9eef0';c.lineWidth=5;c.beginPath();c.moveTo(-98,-150);c.lineTo(-44,-240);c.lineTo(-28,-240);c.stroke();
 if(o.riders){for(const[hx,col2]of[[0,'#151217'],[104,'#151217']]){ell(c,hx+28,-238,22,26,col2);c.fillStyle='#8e1b24';c.beginPath();c.ellipse(hx+28,-246,23,20,0,PI,TAU);c.fill();c.strokeStyle='#8e1b24';c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(hx+44,-238);c.quadraticCurveTo(hx+80,-226,hx+96,-244);c.stroke()}}
 // krom, dør, lygter, kofangere
 c.strokeStyle='#f3f3f0';c.lineWidth=5;c.beginPath();c.moveTo(-292,-94);c.lineTo(304,-94);c.stroke();c.strokeStyle='rgba(0,0,0,.25)';c.lineWidth=2;c.beginPath();c.moveTo(-292,-90);c.lineTo(304,-90);c.stroke();
 c.beginPath();c.moveTo(36,-146);c.lineTo(42,-50);c.stroke();rr(c,4,-112,26,6,3);c.fillStyle='#e9e9e4';c.fill();
 circ(c,-308,-102,14,'#f6f2df');circ(c,-308,-102,8,'#fffbe8');rr(c,300,-104,14,20,5);c.fillStyle='#d8352f';c.fill();
 rr(c,-336,-74,56,16,8);c.fillStyle='#e7e7e2';c.fill();rr(c,286,-72,52,16,8);c.fill();
 for(const wx of[-200,205]){circ(c,wx,-58,58,'#151313');circ(c,wx,-58,40,'#f3f1ea');circ(c,wx,-58,30,'#1b1918');const hg=rg(c,wx-8,-66,2,26,[[0,'#ffffff'],[1,'#8d9195']]);circ(c,wx,-58,24,hg)}
 c.restore()}
function carRear(c,x,y,s,col='#9fd9c7'){c.save();c.translate(x,y);c.scale(s,s);ell(c,0,6,120,14,'rgba(0,0,0,.3)');
 rect(c,-96,-30,36,34,'#151313');rect(c,60,-30,36,34,'#151313');
 rr(c,-112,-96,224,80,26);c.fillStyle=lg(c,0,-96,0,-16,[[0,'#d6fff1'],[.3,col],[1,'#5f9a8c']]);c.fill();
 rr(c,-100,-40,24,14,5);c.fillStyle='#ff4a3d';c.fill();rr(c,76,-40,24,14,5);c.fill();rr(c,-118,-24,236,12,6);c.fillStyle='#ecece6';c.fill();
 for(const hx of[-40,40]){ell(c,hx,-128,20,24,'#151217');c.fillStyle='#8e1b24';c.beginPath();c.ellipse(hx,-136,21,18,0,PI,TAU);c.fill();c.strokeStyle='#8e1b24';c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(hx,-118);c.quadraticCurveTo(hx+14,-96,hx+30,-104);c.stroke()}
 c.restore()}

// ---------- motiverne ----------
const F={};
F.car=(c,w,h)=>{sky(c,w,440,[[0,'#78b2e4'],[.6,'#b9daec'],[1,'#f2e2c6']]);cloud(c,190,170,330,120,'rgba(255,255,255,.85)',3);cloud(c,600,110,260,90,'rgba(255,255,255,.7)',5);
 sea(c,w,440,560,[[0,'#3c8db2'],[1,'#69b6c4']]);waves(c,w,440,560,'rgba(255,255,255,.7)',7);glitter(c,620,440,560,'#ffffff',9,1.6,80);
 sand(c,w,560,h,[[0,'#ead2a2'],[1,'#d6b07a']],11);prints(c,[[120,900,.9,.3],[170,850,.85,.25],[690,700,.6,-.2]],'rgba(120,90,50,.28)',18);
 car(c,410,820,1.05)};
F.sunset=(c,w,h)=>{const hy=600;sky(c,w,hy,[[0,'#2b1a4c'],[.33,'#7b2c69'],[.62,'#e04f5d'],[.86,'#ff9748'],[1,'#ffd385']]);
 cloud(c,200,300,420,60,'rgba(255,140,150,.35)',4);cloud(c,600,410,380,46,'rgba(255,170,120,.4)',8);streak(c,330,470,520,14,'rgba(255,200,150,.45)');streak(c,560,520,360,10,'rgba(255,210,160,.5)');
 sun(c,420,592,72,'#fff1c4','255,170,90',.75,6);sea(c,w,hy,770,[[0,'#6a2c55'],[1,'#2a1630']]);glitter(c,420,hy,770,'#ffcf80',13,1.1,220);
 sand(c,w,770,h,[[0,'#3a2230'],[1,'#170f15']],17,['rgba(255,170,120,.12)','rgba(0,0,0,.2)']);gull(c,250,230,22,'#1d1222');gull(c,300,260,15,'#1d1222');gull(c,640,200,12,'#1d1222')};
const DUSK=[[0,'#271a4a'],[.4,'#7a2c66'],[.7,'#e2525b'],[.9,'#ff9a4a'],[1,'#ffcd80']];
F.back2back=(c,w,h)=>{const hy=660;sky(c,w,hy,DUSK);sun(c,400,640,118,'#ffefc0','255,160,80',.7,4);cloud(c,180,380,360,50,'rgba(255,130,150,.35)',21);
 sea(c,w,hy,790,[[0,'#5e2650'],[1,'#25132c']]);glitter(c,400,hy,790,'#ffc070',23,1.2,160);sand(c,w,790,h,[[0,'#2c1824'],[1,'#120a10']],25);
 guy(c,322,930,610,'hug',{wind:-1});guy(c,478,930,610,'hug',{wind:1,flip:1})};
F.jump=(c,w,h)=>{const hy=640;sky(c,w,hy,[[0,'#3a1d55'],[.45,'#b23d68'],[.8,'#ff7f4f'],[1,'#ffc77a']]);sun(c,560,622,82,'#fff0c4','255,160,80',.7,5);
 sea(c,w,hy,780,[[0,'#702b52'],[1,'#2a142e']]);glitter(c,560,hy,780,'#ffc27a',27,1,160);sand(c,w,780,h,[[0,'#331b29'],[1,'#140b12']],29);
 ell(c,280,905,70,12,'rgba(0,0,0,.45)');ell(c,520,915,70,12,'rgba(0,0,0,.45)');guy(c,280,770,520,'jump',{wind:1});guy(c,520,760,520,'jump',{wind:1,flip:1})};
F.calendar=(c,w,h)=>{for(let i=0;i<9;i++){const x=i*92-10;rect(c,x,0,92,h,['#8cc6d8','#83bfd2','#93cbdc'][i%3]);rect(c,x,0,3,h,'rgba(20,40,60,.35)');const r=R(40+i);for(let j=0;j<40;j++){c.fillStyle='rgba(255,255,255,.12)';c.fillRect(x+r()*92,r()*h,1+r()*3,6+r()*30)}}
 c.save();c.fillStyle='rgba(30,20,40,.45)';c.filter='blur(10px)';rr(c,170,260,390,500,10);c.fill();c.filter='none';c.restore();
 rr(c,205,228,390,500,8);c.fillStyle='#f7f3ea';c.fill();rr(c,205,228,390,120,8);c.fillStyle='#d43c2f';c.fill();rect(c,205,300,390,48,'#d43c2f');
 for(let i=0;i<15;i++){c.fillStyle='#f7f3ea';c.beginPath();c.moveTo(212+i*26,228);c.lineTo(225+i*26,212-(i%3)*4);c.lineTo(238+i*26,228);c.fill()}
 circ(c,400,206,9,'#555');txt(c,'JUNI',400,318,74,400,'#fff','center','Anton');txt(c,'23',400,590,250,400,'#232022','center','Anton');txt(c,'TIRSDAG',400,650,34,800,'#555');txt(c,'SANKT HANS',400,700,34,800,'#d43c2f');
 c.save();c.globalCompositeOperation='soft-light';c.fillStyle=lg(c,w,0,0,h,[[0,'rgba(255,150,60,.95)'],[.6,'rgba(255,120,80,.4)'],[1,'rgba(60,20,80,.6)']]);c.fillRect(0,0,w,h);c.restore()};
F.run=(c,w,h)=>{const hy=520;sky(c,w,hy,[[0,'#1f2349'],[.5,'#5d3a6e'],[.85,'#d86d58'],[1,'#f6a35f']]);stars(c,w,240,40,31,.5);
 sea(c,w,hy,820,[[0,'#4b3660'],[.5,'#33284a'],[1,'#221c34']]);glitter(c,400,hy,820,'#f3a070',33,1.6,120);waves(c,w,hy,820,'rgba(255,190,170,.35)',35);
 sand(c,w,820,h,[[0,'#2b2133'],[1,'#120e18']],37);c.fillStyle='rgba(255,255,255,.35)';c.fillRect(0,812,w,6);
 c.save();c.beginPath();c.rect(0,0,w,790);c.clip();guy(c,330,880,520,'run',{wind:1});guy(c,505,870,520,'runb',{wind:1});c.restore();
 const r=R(39);for(let i=0;i<120;i++){const k=i<60?330:505,a=-PI*(.15+r()*.7),d=r()*90;circ(c,k+Math.cos(a)*d*1.3,792+Math.sin(a)*d*.9,1+r()*3.5,`rgba(255,235,225,${.4+r()*.5})`)}};
F.tower=(c,w,h)=>{const hy=600;sky(c,w,hy,[[0,'#151d42'],[.55,'#4f3a6d'],[.88,'#d1664f'],[1,'#f19a5c']]);stars(c,w,300,50,41,.6);
 sea(c,w,hy,760,[[0,'#3b2e55'],[1,'#1d1830']]);glitter(c,300,hy,760,'#e48a64',43,1,90);sand(c,w,760,h,[[0,'#211a2a'],[1,'#0d0a12']],45);
 const col='#0e0b14';c.strokeStyle=col;c.lineWidth=16;for(const[x0,x1]of[[300,330],[520,490]]){c.beginPath();c.moveTo(x0,900);c.lineTo(x1,520);c.stroke()}
 c.lineWidth=8;for(let y=600;y<900;y+=60){c.beginPath();c.moveTo(560,y);c.lineTo(620,y+40);c.stroke()}c.beginPath();c.moveTo(560,560);c.lineTo(660,900);c.moveTo(600,560);c.lineTo(700,900);c.stroke();
 rect(c,270,420,280,110,col);for(let i=0;i<7;i++)rect(c,280+i*40,430,18,90,'rgba(90,110,170,.35)');rect(c,255,410,310,14,col);rect(c,250,520,320,12,col);
 guy(c,350,420,300,'sit',{wind:1});guy(c,450,420,300,'sit',{wind:1})};
F.bonfire=(c,w,h)=>{const hy=470;sky(c,w,hy,[[0,'#04060e'],[1,'#141b30']]);stars(c,w,hy,70,51,.7);
 for(const[x,s]of[[90,5],[180,3],[640,4],[730,6]]){c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,x,hy-2,0,s*4,[[0,'rgba(255,150,60,.9)'],[1,'rgba(255,120,40,0)']]);c.fillRect(x-s*4,hy-s*4-2,s*8,s*8);c.restore()}
 sea(c,w,hy,600,[[0,'#0d1222'],[1,'#151018']]);glitter(c,400,hy,600,'#ff9a4a',53,.8,120);sand(c,w,600,h,[[0,'#5a3424'],[.4,'#8a5a3a'],[1,'#c89a6c']],55,['rgba(255,220,180,.2)','rgba(0,0,0,.2)']);
 bonfire(c,400,600,330,57,{sparks:90});ell(c,400,900,420,60,'rgba(40,20,10,.35)');rr(c,130,880,560,60,30);c.fillStyle='#3b2414';c.fill();
 backGuy(c,280,960,520,{durag:'#b01f2c',sway:-.02});backGuy(c,535,960,500,{durag:'#17151b',tee:'#3a3040',sway:.02})};
F.sparkler=(c,w,h)=>{sky(c,w,h,[[0,'#020309'],[.7,'#0b1020'],[1,'#17151f']]);stars(c,w,500,110,61,.8);sand(c,w,780,h,[[0,'#1a1410'],[1,'#2e2318']],63,['rgba(255,190,120,.1)','rgba(0,0,0,.2)']);
 c.save();c.globalCompositeOperation='lighter';c.lineCap='round';c.lineJoin='round';
 const P=[[[150,600],[150,300],[300,600],[300,300]],[[470,330],[380,420],[440,470],[400,540],[460,600],[530,520]],[[640,300],[640,540],[600,610],[545,570]]];
 for(const pass of[[30,'rgba(255,120,30,.25)'],[14,'rgba(255,170,60,.55)'],[5,'rgba(255,245,210,.95)']]){c.lineWidth=pass[0];c.strokeStyle=pass[1];for(const s of P){c.beginPath();s.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke()}}
 const r=R(65);for(let i=0;i<160;i++){const s=P[i%3],p=s[Math.floor(r()*s.length)];circ(c,p[0]+(r()-.5)*40,p[1]+(r()-.5)*40,.6+r()*1.6,'rgba(255,220,160,.8)')}c.restore();
 guy(c,230,930,300,'hold',{col:'#07070b'});guy(c,560,930,300,'hold2',{col:'#07070b'})};
F.highfive=(c,w,h)=>{sky(c,w,h,[[0,'#06070f'],[.6,'#120f1c'],[1,'#25140f']]);
 for(let i=0;i<14;i++){const r=R(71+i);c.save();c.globalCompositeOperation='screen';circ(c,80+r()*640,520+r()*220,20+r()*55,`rgba(255,${120+r()*80|0},50,${.08+r()*.18})`);c.restore()}
 bonfire(c,400,760,260,73,{sparks:70});sand(c,w,780,h,[[0,'#3c2418'],[1,'#22150e']],75);
 const rim=(fn)=>{c.save();c.translate(-6,-4);fn('#ff9a4a');c.restore();c.save();c.translate(6,-4);fn('#ffb070');c.restore();fn('#0b0910')};
 rim(col=>guy(c,250,960,640,'five',{col,wind:-1}));rim(col=>guy(c,560,960,640,'five2',{col,wind:1,flip:0}));
 c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,400,260,0,90,[[0,'rgba(255,230,180,.7)'],[1,'rgba(255,200,120,0)']]);c.fillRect(300,160,200,200);c.restore()};
function grooveStroke(c,draw,wd){c.save();c.lineCap='round';c.lineJoin='round';c.strokeStyle='rgba(90,60,30,.65)';c.lineWidth=wd;draw();c.translate(0,-wd*.28);c.strokeStyle='rgba(255,238,205,.55)';c.lineWidth=wd*.35;draw();c.restore()}
F.smiley=(c,w,h)=>{sand(c,w,0,h,[[0,'#b48f64'],[.5,'#d9b98a'],[1,'#c9a473']],81,['rgba(255,240,210,.35)','rgba(60,40,20,.25)']);
 prints(c,[[650,860,.9,.4],[700,790,.85,.3],[110,180,.7,-.5]],'rgba(80,55,30,.35)',22);
 const cx=400,cy=470;grooveStroke(c,()=>{c.beginPath();c.arc(cx,cy,210,0,TAU);c.stroke()},22);
 grooveStroke(c,()=>{for(let i=0;i<12;i++){const a=i/12*TAU;c.beginPath();c.moveTo(cx+Math.cos(a)*250,cy+Math.sin(a)*250);c.lineTo(cx+Math.cos(a)*320,cy+Math.sin(a)*320);c.stroke()}},18);
 grooveStroke(c,()=>{c.beginPath();c.moveTo(cx-70,cy-60);c.lineTo(cx-70,cy-10);c.moveTo(cx+70,cy-60);c.lineTo(cx+70,cy-10);c.stroke();c.beginPath();c.arc(cx,cy+20,110,.2*PI,.8*PI);c.stroke()},20);
 c.save();c.translate(620,860);c.rotate(-.5);rr(c,-180,-9,360,18,9);c.fillStyle='#5a3a22';c.fill();c.restore()};
function woman(c,x,y,s,col,dress){c.save();c.translate(x,y);c.scale(s,s);c.fillStyle=c.strokeStyle=col;c.lineCap='round';
 c.lineWidth=.05;c.beginPath();c.moveTo(-.04,-.24);c.lineTo(-.07,0);c.moveTo(.04,-.24);c.lineTo(.08,0);c.stroke();
 c.fillStyle=dress;c.beginPath();c.moveTo(-.07,-.56);c.bezierCurveTo(-.2,-.4,-.4,-.3,-.44,-.2);for(let i=0;i<=8;i++){const u=i/8;c.lineTo(lerp(-.44,.44,u),-.2+(i%2?-.035:.02)+Math.sin(u*PI)*.05)}c.bezierCurveTo(.4,-.3,.2,-.4,.07,-.56);c.closePath();c.fill();
 c.fillStyle='rgba(255,255,255,.18)';c.beginPath();c.moveTo(-.05,-.54);c.bezierCurveTo(-.16,-.4,-.3,-.32,-.36,-.22);c.lineTo(-.2,-.24);c.closePath();c.fill();
 c.fillStyle=col;c.beginPath();c.moveTo(-.075,-.8);c.lineTo(.075,-.8);c.lineTo(.07,-.55);c.lineTo(-.07,-.55);c.closePath();c.fill();
 c.lineWidth=.045;c.beginPath();c.moveTo(-.07,-.78);c.quadraticCurveTo(-.24,-.74,-.4,-.82);c.moveTo(.07,-.78);c.quadraticCurveTo(.24,-.74,.4,-.84);c.stroke();
 c.fillRect(-.022,-.86,.044,.07);ell(c,0,-.9,.058,.068,col);ell(c,.06,-.95,.04,.035,col);c.lineWidth=.035;c.beginPath();c.moveTo(.08,-.95);c.bezierCurveTo(.16,-.98,.22,-.9,.3,-.94);c.stroke();c.restore()}
F.twirl=(c,w,h)=>{sky(c,w,h,[[0,'#07060f'],[1,'#1a1020']]);
 for(const[y0,sag]of[[90,70],[200,50]]){c.strokeStyle='rgba(30,25,30,.9)';c.lineWidth=2;c.beginPath();c.moveTo(-20,y0);c.quadraticCurveTo(400,y0+sag*2,820,y0);c.stroke();
  for(let i=0;i<14;i++){const u=i/13,x=-20+u*840,y=y0+sag*2*2*u*(1-u)+6;c.save();c.globalCompositeOperation='screen';circ(c,x,y,y0<150?16:26,'rgba(255,190,110,.25)');circ(c,x,y,5,'#ffe4b0');c.restore()}}
 c.save();c.globalCompositeOperation='screen';c.lineCap='round';for(let i=0;i<10;i++){c.strokeStyle=`rgba(255,190,120,${.08+i*.01})`;c.lineWidth=3;c.beginPath();c.arc(400,640,180+i*18,PI*(1.05+i*.01),PI*1.6);c.stroke()}c.restore();
 sand(c,w,860,h,[[0,'#2b1c1a'],[1,'#3d2a22']],91);
 for(let k=4;k>=1;k--){c.save();c.globalAlpha=.12;woman(c,400-k*26,900,640,'#3a2626','#e2585a');c.restore()}
 woman(c,400,900,640,'#2e1f22','#e4585b')};
F.gym=(c,w,h)=>{const hy=520;sky(c,w,hy,[[0,'#060912'],[1,'#18213a']]);stars(c,w,400,60,93,.6);
 const r=R(95);for(let x=60;x<740;){const bw=12+r()*34,bh=10+r()*52;rect(c,x,hy-bh,bw,bh,'#0b0f1c');for(let j=0;j<bh/7;j++)for(let i=0;i<bw/6;i++)if(r()<.4){c.fillStyle=r()<.7?'#ffd28a':'#bfe0ff';c.fillRect(x+2+i*6,hy-bh+3+j*7,2,2.5)}x+=bw+r()*10}
 c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,400,hy,0,360,[[0,'rgba(255,170,90,.25)'],[1,'rgba(255,140,60,0)']]);c.fillRect(40,hy-200,720,400);c.restore();
 sea(c,w,hy,600,[[0,'#101629'],[1,'#0b0d16']]);glitter(c,400,hy,600,'#ffcf8a',96,.9,80);sand(c,w,600,h,[[0,'#4a3a2c'],[1,'#c9a676']],97);
 const steel=lg(c,0,0,30,0,[[0,'#6d7178'],[.4,'#e7eaef'],[1,'#50545b']]);for(const x of[200,600]){c.save();c.translate(x-14,0);rect(c,0,330,28,560,steel);c.restore()}rect(c,180,330,440,22,lg(c,0,330,0,352,[[0,'#f0f2f5'],[1,'#5a5e66']]));
 ell(c,400,900,320,40,'rgba(0,0,0,.25)');
 circ(c,300,860,78,rg(c,270,830,5,90,[[0,'#6b6f76'],[.6,'#2a2c31'],[1,'#121316']]));c.strokeStyle='#2a2c31';c.lineWidth=20;c.beginPath();c.arc(300,780,46,PI*1.05,PI*1.95);c.stroke();rr(c,268,852,64,24,6);c.fillStyle='#d8dadf';c.fill();txt(c,'16',300,872,22,800,'#222');
 rect(c,470,872,170,14,'#b8bcc3');for(const x of[470,612]){rr(c,x-12,830,30,100,8);c.fillStyle='#202226';c.fill()}};
F.icecream=(c,w,h)=>{sky(c,w,h,[[0,'#0c1b24'],[1,'#162a2c']]);const r=R(101);for(let i=0;i<22;i++){c.save();c.globalCompositeOperation='screen';circ(c,r()*w,r()*h*.8,25+r()*70,`rgba(${r()<.5?'255,190,110':'120,210,230'},${.06+r()*.16})`);c.restore()}
 const sk='#c88f6c';c.fillStyle=sk;c.beginPath();c.moveTo(330,960);c.bezierCurveTo(320,860,330,780,360,720);c.lineTo(450,720);c.bezierCurveTo(470,780,480,860,470,960);c.closePath();c.fill();
 for(const[x,y]of[[352,690],[372,668],[420,664],[446,684]]){ell(c,x,y,22,40,sk,.2)}
 poly(c,[[300,560],[500,560],[400,800]],'#d9a25d');c.save();c.beginPath();c.moveTo(300,560);c.lineTo(500,560);c.lineTo(400,800);c.closePath();c.clip();c.strokeStyle='rgba(120,70,30,.6)';c.lineWidth=3;for(let i=-10;i<14;i++){c.beginPath();c.moveTo(280+i*26,540);c.lineTo(400+i*26,820);c.moveTo(520-i*26,540);c.lineTo(400-i*26,820);c.stroke()}c.restore();
 for(const[y,rx,ry]of[[545,118,46],[480,96,44],[420,72,40],[370,44,34]]){ell(c,400,y,rx,ry,lg(c,0,y-ry,0,y+ry,[[0,'#fffdf6'],[1,'#e6dccb']]))}c.fillStyle='#fffdf6';c.beginPath();c.moveTo(380,345);c.quadraticCurveTo(410,300,430,318);c.quadraticCurveTo(415,330,420,350);c.fill();
 const cols=['#ff5d8f','#ffd23f','#3fd0c9','#7a5cff','#ff8a3d'];for(let i=0;i<70;i++){const a=r()*TAU,rad=Math.sqrt(r());const tiers=[[545,118,46],[480,96,44],[420,72,40]][i%3];c.save();c.translate(400+Math.cos(a)*tiers[1]*rad*.9,tiers[0]+Math.sin(a)*tiers[2]*rad*.8-10);c.rotate(r()*PI);rr(c,-6,-2,12,4,2);c.fillStyle=cols[i%5];c.fill();c.restore()}};
F.heart=(c,w,h)=>{sand(c,w,0,h,[[0,'#5d4632'],[.25,'#b8956a'],[1,'#dcbf92']],111,['rgba(255,240,210,.3)','rgba(60,40,20,.25)']);
 c.fillStyle='rgba(30,25,25,.55)';c.fillRect(0,0,w,120);c.fillStyle='rgba(255,255,255,.85)';c.beginPath();c.moveTo(0,118);for(let x=0;x<=w;x+=20)c.lineTo(x,120+Math.sin(x*.03)*12+Math.sin(x*.011)*10);c.lineTo(w,150);for(let x=w;x>=0;x-=20)c.lineTo(x,134+Math.sin(x*.03+1)*10);c.closePath();c.fill();
 grooveStroke(c,()=>{c.beginPath();c.moveTo(400,700);c.bezierCurveTo(130,520,180,250,400,370);c.bezierCurveTo(620,250,670,520,400,700);c.stroke()},24);
 c.save();c.translate(180,820);c.rotate(.4);rr(c,-150,-8,300,16,8);c.fillStyle='#4e331e';c.fill();c.restore();prints(c,[[560,850,.9,-.2],[610,780,.85,-.3]],'rgba(80,55,30,.3)',22)};
function cardFace(c){rr(c,-110,-155,220,310,16);c.fillStyle='#fbfaf6';c.fill();c.strokeStyle='rgba(0,0,0,.15)';c.lineWidth=2;c.stroke();txt(c,'A',-82,-110,44,800,'#d1243a','center');txt(c,'A',82,140,44,800,'#d1243a','center');
 c.save();c.translate(0,0);c.scale(2.2,2.2);c.fillStyle='#d1243a';c.beginPath();c.moveTo(0,20);c.bezierCurveTo(-30,0,-28,-26,-8,-24);c.quadraticCurveTo(-2,-23,0,-14);c.quadraticCurveTo(2,-23,8,-24);c.bezierCurveTo(28,-26,30,0,0,20);c.fill();c.restore()}
function cardBack(c){rr(c,-110,-155,220,310,16);c.fillStyle='#fbfaf6';c.fill();rr(c,-96,-141,192,282,10);c.fillStyle='#2a4fa0';c.fill();c.save();c.beginPath();rr(c,-96,-141,192,282,10);c.clip();c.strokeStyle='rgba(255,255,255,.3)';c.lineWidth=3;for(let i=-20;i<20;i++){c.beginPath();c.moveTo(-100+i*14,-150);c.lineTo(100+i*14,150);c.moveTo(100-i*14,-150);c.lineTo(-100-i*14,150);c.stroke()}c.restore()}
F.cards=(c,w,h)=>{for(let i=0;i<14;i++)rect(c,-60+i*70,0,35,h,'#f06a8a');rect(c,0,0,w,h,'rgba(255,255,255,.0)');for(let i=0;i<14;i++)rect(c,-25+i*70,0,35,h,'#fbe7e9');
 c.save();c.globalCompositeOperation='multiply';c.fillStyle='rgba(120,80,60,.15)';for(let i=0;i<h;i+=4)c.fillRect(0,i,w,1);c.restore();
 for(let i=0;i<5;i++){const a=(i-2)*.2;c.save();c.translate(400,690);c.rotate(a);c.translate(0,-190);c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=18;c.shadowOffsetY=8;i===4?cardFace(c):cardBack(c);c.restore()}
 c.save();c.translate(560,330);c.rotate(.25);c.shadowColor='rgba(0,0,0,.4)';c.shadowBlur=20;c.shadowOffsetY=10;cardFace(c);c.restore()};
F.feet=(c,w,h)=>{const hy=330;sky(c,w,hy,[[0,'#6f77ac'],[.7,'#b49ac0'],[1,'#e6b3bf']]);sea(c,w,hy,430,[[0,'#8c8cbc'],[1,'#a7a3c6']]);glitter(c,560,hy,430,'#ffe0ea',121,1,60);
 sand(c,w,430,h,[[0,'#b7a7b4'],[1,'#d9c3bd']],123);c.fillStyle='rgba(255,255,255,.4)';c.beginPath();c.moveTo(0,440);for(let x=0;x<=w;x+=20)c.lineTo(x,446+Math.sin(x*.02)*6);c.lineTo(w,452);c.lineTo(0,452);c.fill();
 const sk=lg(c,0,500,0,960,[[0,'#e0b39a'],[1,'#b9836a']]);
 for(const[fx,flip]of[[290,-1],[510,1]]){c.save();c.translate(fx,0);c.scale(flip,1);
  c.fillStyle='rgba(60,40,50,.25)';c.beginPath();c.ellipse(20,700,85,170,.05,0,TAU);c.fill();
  c.fillStyle=sk;c.beginPath();c.moveTo(-70,960);c.bezierCurveTo(-80,820,-90,700,-60,600);c.bezierCurveTo(-40,540,40,530,70,580);c.bezierCurveTo(90,650,80,800,75,960);c.closePath();c.fill();
  const toes=[[-48,560,20],[-18,545,18],[12,543,17],[38,550,15],[60,563,13]];for(const[x,y,r2]of toes){ell(c,x,y,r2,r2*1.25,sk);ell(c,x,y-r2*.35,r2*.62,r2*.55,'#e0453f')}
  c.fillStyle='rgba(255,255,255,.18)';c.beginPath();c.ellipse(-20,700,18,90,.05,0,TAU);c.fill();c.restore()}};
F.shades=(c,w,h)=>{sky(c,w,h,[[0,'#2b3a6b'],[.45,'#8b5f93'],[.75,'#e78a8f'],[1,'#ffc58c']]);sun(c,120,700,60,'#fff1d6','255,190,140',.6,5);
 const face='#1a1320';c.fillStyle=face;c.beginPath();c.moveTo(560,230);c.bezierCurveTo(430,235,370,300,365,380);c.lineTo(352,420);c.bezierCurveTo(345,450,300,480,292,505);c.quadraticCurveTo(300,520,335,525);c.lineTo(328,548);c.quadraticCurveTo(340,556,333,566);c.lineTo(326,582);c.bezierCurveTo(330,615,345,640,400,650);c.bezierCurveTo(450,660,470,690,470,760);c.lineTo(460,960);c.lineTo(800,960);c.lineTo(800,300);c.bezierCurveTo(740,240,640,225,560,230);c.closePath();c.fill();
 c.strokeStyle='rgba(255,170,170,.75)';c.lineWidth=5;c.beginPath();c.moveTo(540,232);c.bezierCurveTo(430,240,372,300,366,380);c.lineTo(352,420);c.bezierCurveTo(345,450,300,480,292,505);c.quadraticCurveTo(300,520,335,525);c.lineTo(328,548);c.quadraticCurveTo(340,556,333,566);c.lineTo(326,582);c.bezierCurveTo(330,615,345,640,400,650);c.stroke();
 const r=R(131);c.lineCap='round';for(let i=0;i<46;i++){const y0=230+r()*260,x0=520+r()*120,L=200+r()*260;c.strokeStyle=i%4?face:'rgba(255,160,170,.5)';c.lineWidth=4+r()*9;c.beginPath();c.moveTo(x0,y0);c.bezierCurveTo(x0+L*.35,y0-30+r()*20,x0+L*.65,y0+30*r(),x0+L,y0-40+r()*80);c.stroke()}
 c.save();c.translate(392,410);c.rotate(-.12);c.beginPath();c.ellipse(0,0,74,52,0,0,TAU);c.fillStyle=lg(c,0,-52,0,52,[[0,'#3a2a5a'],[.45,'#e27a8f'],[.55,'#ffc28a'],[1,'#2a1a35']]);c.fill();c.strokeStyle='#d8b56a';c.lineWidth=5;c.stroke();
 c.fillStyle='rgba(255,255,255,.55)';c.beginPath();c.ellipse(-24,-18,26,8,-.4,0,TAU);c.fill();c.restore();c.strokeStyle='#d8b56a';c.lineWidth=5;c.beginPath();c.moveTo(462,400);c.lineTo(560,410);c.stroke()};
F.footprints=(c,w,h)=>{const hy=250;sky(c,w,hy,[[0,'#7c8cc4'],[.7,'#f2a8b0'],[1,'#ffd1a6']]);sun(c,640,250,40,'#fff4dc','255,200,160',.5,5);
 c.fillStyle=lg(c,0,hy,0,h,[[0,'#d7a7b2'],[1,'#b9a093']]);c.beginPath();c.moveTo(0,hy);c.lineTo(w,hy);c.lineTo(w,h);c.lineTo(0,h);c.fill();
 c.fillStyle=lg(c,0,hy,0,h,[[0,'#9db3d6'],[1,'#c9a4b4']]);c.beginPath();c.moveTo(0,hy);c.lineTo(520,hy);c.bezierCurveTo(400,420,200,600,0,780);c.closePath();c.fill();glitter(c,640,hy,500,'#fff3e0',133,.8,90);
 c.fillStyle='rgba(255,255,255,.7)';c.beginPath();c.moveTo(520,hy);c.bezierCurveTo(400,420,200,600,0,780);c.lineTo(0,800);c.bezierCurveTo(210,620,410,440,540,hy);c.closePath();c.fill();
const r=R(135);for(let i=0;i<1500;i++){const y=hy+r()*(h-hy),x=r()*w;c.fillStyle=i%2?'rgba(255,255,255,.15)':'rgba(60,40,50,.12)';c.fillRect(x,y,1.5,1.5)}
 const pts=[];for(let i=0;i<14;i++){const u=i/13,y=lerp(930,300,Math.pow(u,.7)),x=lerp(470,600,u)+(i%2?22:-22)*(1-u*.8);pts.push([x,y,lerp(1.6,.25,Math.pow(u,.6)),(i%2?.15:-.15)-.2])}prints(c,pts,'rgba(70,45,60,.42)',20)};
F.road=(c,w,h)=>{const hy=380;sky(c,w,hy,[[0,'#8ec2ea'],[1,'#e6eef0']]);cloud(c,520,150,300,90,'rgba(255,255,255,.8)',141);
 sea(c,w,hy,520,[[0,'#3d8fc0'],[1,'#5aa7c9']]);c.fillStyle='rgba(0,0,0,0)';glitter(c,600,hy,520,'#ffffff',143,1.4,90);
 c.fillStyle='#5f8f4a';c.beginPath();c.moveTo(0,330);for(let x=0;x<=330;x+=30)c.lineTo(x,330-Math.abs(Math.sin(x*.05))*50-40);c.lineTo(330,600);c.lineTo(0,700);c.fill();
 rect(c,90,270,120,90,'#f4efe6');poly(c,[[80,272],[150,215],[220,272]],'#b8463a');rect(c,120,300,26,30,'#6aa0c8');rect(c,166,300,26,30,'#6aa0c8');
 c.fillStyle='#d8c9a4';c.beginPath();c.moveTo(0,700);c.lineTo(330,560);c.lineTo(800,560);c.lineTo(800,960);c.lineTo(0,960);c.fill();
 c.fillStyle='#4b4d52';c.beginPath();c.moveTo(80,960);c.bezierCurveTo(300,760,420,600,470,480);c.lineTo(500,480);c.bezierCurveTo(520,600,620,780,800,960);c.closePath();c.fill();
 c.strokeStyle='#f4f1e6';c.setLineDash([26,22]);c.lineWidth=5;c.beginPath();c.moveTo(440,960);c.bezierCurveTo(470,760,480,600,486,480);c.stroke();c.setLineDash([]);
 carRear(c,486,610,.62);
 c.fillStyle='#7a7d84';c.fillRect(138,520,12,440);rr(c,40,470,250,70,6);c.fillStyle='#fbfbf8';c.fill();c.strokeStyle='#1a1a1a';c.lineWidth=5;rr(c,48,478,234,54,4);c.stroke();txt(c,'STRANDVEJEN',165,516,30,800,'#111')};
F.hourglass=(c,w,h)=>{sky(c,w,240,[[0,'#cfe4ef'],[1,'#eef0ea']]);sea(c,w,200,250,[[0,'#8cc0d8'],[1,'#a9cfdc']]);sand(c,w,250,h,[[0,'#ead8b6'],[1,'#d6bb8c']],151);
 c.save();c.fillStyle='rgba(90,70,40,.25)';c.filter='blur(8px)';c.beginPath();c.moveTo(430,840);c.lineTo(780,760);c.lineTo(790,800);c.lineTo(450,880);c.fill();c.filter='none';c.restore();
 const wood=lg(c,0,0,0,40,[[0,'#a86d3a'],[1,'#6b3f1c']]);rr(c,250,240,300,40,10);c.fillStyle=wood;c.fill();rr(c,250,820,300,40,10);c.fill();for(const x of[270,520])rect(c,x,280,12,540,'#7b4a24');
 const glass=(y0,y1,up)=>{c.beginPath();c.moveTo(300,y0);c.bezierCurveTo(300,up?y1-40:y0+40,390,up?y1-10:y0+20,392,y1);c.lineTo(408,y1);c.bezierCurveTo(410,up?y1-10:y0+20,500,up?y1-40:y0+40,500,y0);c.closePath()};
 c.fillStyle='rgba(230,245,255,.35)';glass(280,550,1);c.fill();glass(820,550,0);c.fill();
 c.save();glass(280,550,1);c.clip();c.fillStyle='#e0b170';c.beginPath();c.moveTo(300,420);c.quadraticCurveTo(400,445,500,420);c.lineTo(500,560);c.lineTo(300,560);c.fill();c.restore();
 c.save();glass(820,550,0);c.clip();c.fillStyle='#e0b170';c.beginPath();c.moveTo(300,820);c.lineTo(300,740);c.quadraticCurveTo(400,640,500,740);c.lineTo(500,820);c.fill();c.restore();
 rect(c,398,550,4,120,'#d9a865');c.strokeStyle='rgba(255,255,255,.6)';c.lineWidth=5;c.beginPath();c.moveTo(316,300);c.quadraticCurveTo(320,420,380,520);c.moveTo(316,800);c.quadraticCurveTo(320,680,380,580);c.stroke()};
F.shell=(c,w,h)=>{const hy=300;sky(c,w,hy,[[0,'#dfe8ec'],[1,'#f4efe6']]);sea(c,w,hy,360,[[0,'#b9d3da'],[1,'#cfdfe0']]);sand(c,w,360,h,[[0,'#efe2cd'],[1,'#e4cfae']],161,['rgba(255,255,255,.3)','rgba(120,90,60,.1)']);
 c.fillStyle='rgba(255,255,255,.6)';c.fillRect(0,358,w,4);
 c.save();c.translate(400,700);ell(c,4,10,26,8,'rgba(110,80,50,.3)');c.fillStyle=lg(c,0,-26,0,8,[[0,'#fbe3d6'],[1,'#e7a98f']]);c.beginPath();c.moveTo(0,8);for(let i=0;i<=10;i++){const a=PI*(1.1+i*.08);c.lineTo(Math.cos(a)*30,Math.sin(a)*30+6)}c.closePath();c.fill();
 c.strokeStyle='rgba(170,100,80,.6)';c.lineWidth=1.2;for(let i=1;i<10;i++){const a=PI*(1.1+i*.08);c.beginPath();c.moveTo(0,8);c.lineTo(Math.cos(a)*29,Math.sin(a)*29+6);c.stroke()}rr(c,-8,6,16,8,3);c.fillStyle='#e9b29a';c.fill();c.restore()};
function shades(c,x,y,s,rot){c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);ell(c,4,22,120,18,'rgba(80,60,40,.3)');
 for(const k of[-1,1]){c.beginPath();c.ellipse(k*52,0,46,34,k*.1,0,TAU);c.fillStyle=lg(c,0,-34,0,34,[[0,'#2a2238'],[.5,'#e9a08a'],[.6,'#5a4060'],[1,'#151018']]);c.fill();c.strokeStyle='#1a1a1a';c.lineWidth=6;c.stroke();c.fillStyle='rgba(255,255,255,.5)';c.beginPath();c.ellipse(k*52-14,-12,14,5,-.4,0,TAU);c.fill()}
 c.strokeStyle='#1a1a1a';c.lineWidth=6;c.beginPath();c.moveTo(-8,-6);c.quadraticCurveTo(0,-14,8,-6);c.stroke();c.lineWidth=5;c.beginPath();c.moveTo(-96,-8);c.lineTo(-150,10);c.moveTo(96,-8);c.lineTo(150,12);c.stroke();c.restore()}
F.sunrise=(c,w,h)=>{const hy=560;sky(c,w,hy,[[0,'#94bfe6'],[.55,'#f3c8c0'],[1,'#ffd99e']]);cloud(c,220,300,360,40,'rgba(255,220,210,.6)',171);
 sun(c,520,548,62,'#fff8e2','255,214,160',.8,5);sea(c,w,hy,700,[[0,'#e6b9a6'],[1,'#a9b8cf']]);glitter(c,520,hy,700,'#fff1d0',173,1,160);
 sand(c,w,700,h,[[0,'#ecd5b8'],[1,'#d9bb92']],175);c.fillStyle='rgba(255,255,255,.6)';c.fillRect(0,696,w,5);
 shades(c,270,830,1,-.12);shades(c,560,860,.95,.15)};
F.real=(c,w,h,img)=>{if(!img){rect(c,0,0,w,h,'#c9b99a');return}const k=Math.max(w/img.width,h/img.height),iw=img.width*k,ih=img.height*k;c.drawImage(img,(w-iw)/2,(h-ih)/2,iw,ih)};

window.NJ_FOTO={F,R}})();
