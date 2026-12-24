// POOL-TING: oppustelige badedyr og bogstaver til "Nik & Jay" · POOLEN. Alt er tegnet i kode (ingen mærker, ingen fotos).
// puff() giver en flad, farvet form vinyl-look: mørk kant, lys halvmåne oppe til venstre, blank glans og mørk side nede til højre.
// Hver bager returnerer et sprite {cv, sh, w, h}: cv = selve tingen, sh = sløret skygge-maske til poolbunden. Centreret i (w/2, h/2).
(function(){
'use strict';
const PI=Math.PI,TAU=PI*2;
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.ceil(w));c.height=Math.max(1,Math.ceil(h));return c};
function R(seed){let s=seed>>>0||1;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
function rr(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function ell(c,x,y,rx,ry,f,rot=0){c.beginPath();c.ellipse(x,y,rx,ry,rot,0,TAU);c.fillStyle=f;c.fill()}

// ---------- vinyl-skygge på en flad form ----------
function puff(src,S,o={}){const w=src.width,h=src.height,c=mk(w,h),x=c.getContext('2d');x.drawImage(src,0,0);
 const pass=(col,dx,dy,bl,a,op='source-atop',times=2)=>{const t=mk(w,h),tx=t.getContext('2d');tx.fillStyle=col;tx.fillRect(0,0,w,h);tx.globalCompositeOperation='destination-out';tx.filter=`blur(${bl}px)`;
  for(let i=0;i<times;i++)tx.drawImage(src,dx,dy);x.save();x.globalCompositeOperation=op;x.globalAlpha=a;x.drawImage(t,0,0);x.restore()};
 pass(o.rim||'rgb(20,24,48)',0,0,S*.1,o.rimA??.55);                // mørk kant hele vejen rundt
 pass('rgb(10,14,30)',-S*.05,-S*.07,S*.09,o.darkA??.5);           // mørk side nede til højre
 pass('#ffffff',S*.05,S*.07,S*.09,o.hiA??.6);                      // lys halvmåne oppe til venstre
 pass('#ffffff',S*.022,S*.032,S*.025,o.specA??.85,'source-atop',1); // smal blank glans på kanten
 if(o.hot!==false){const t=mk(w,h),tx=t.getContext('2d');tx.filter=`blur(${S*.12}px)`;tx.drawImage(src,-S*.18,-S*.24);tx.globalCompositeOperation='source-in';tx.fillStyle='#fff';tx.fillRect(0,0,w,h);
  tx.globalCompositeOperation='destination-out';tx.filter=`blur(${S*.1}px)`;tx.drawImage(src,-S*.1,-S*.12);tx.drawImage(src,-S*.1,-S*.12);x.save();x.globalCompositeOperation='source-atop';x.globalAlpha=o.hotA??.0;x.drawImage(t,0,0);x.restore()}
 return c}
// skygge: formens alfa, sløret
function shadowOf(cv,bl){const c=mk(cv.width+bl*4,cv.height+bl*4),x=c.getContext('2d');x.filter=`blur(${bl}px)`;x.drawImage(cv,bl*2,bl*2);x.globalCompositeOperation='source-in';x.fillStyle='rgb(8,40,70)';x.fillRect(0,0,c.width,c.height);return c}
function sprite(cv,bl=14){return{cv,sh:shadowOf(cv,bl),w:cv.width,h:cv.height,bl}}
function flat(w,h,fn){const c=mk(w,h),x=c.getContext('2d');x.lineCap='round';x.lineJoin='round';fn(x);return c}
function layer(base,...over){const c=mk(base.width,base.height),x=c.getContext('2d');x.drawImage(base,0,0);for(const o of over)x.drawImage(o,0,0);return c}

// ---------- oppustelige bogstaver ----------
const RAIN=['#ff5fa2','#ffd23f','#3fd6b0','#4fb3ff','#b08cff','#ff8a3d'];
function word(str,size,col,o={}){const fam=o.fam||'Fredoka',wt=o.wt||700,sw=size*.15,pad=size*.32;const m=mk(10,10).getContext('2d');m.font=`${wt} ${size}px ${fam}`;
 const W=m.measureText(str).width+sw+pad*2,H=size*1.3+pad*2,base=mk(W,H),out=mk(W,H),ox=out.getContext('2d');let x0=pad+sw/2,i=0;
 for(const ch of [...str]){const cw=m.measureText(ch).width;if(ch!==' '){const L=mk(W,H),lx=L.getContext('2d');lx.font=m.font;lx.textBaseline='alphabetic';lx.lineJoin='round';
   const cc=col==='rb'?RAIN[(i+(o.ro||0))%RAIN.length]:col;lx.fillStyle=lx.strokeStyle=cc;lx.lineWidth=sw;const y=pad+size*1.02;lx.strokeText(ch,x0,y);lx.fillText(ch,x0,y);
   const P=puff(L,size*.42,{hiA:cc==='#ffffff'?.25:.5,darkA:cc==='#ffffff'?.3:.42});const px=P.getContext('2d');px.globalCompositeOperation='source-atop';px.font=m.font;px.lineWidth=Math.max(1.5,size*.012);px.strokeStyle='rgba(0,0,0,.16)';px.strokeText(ch,x0,y);
   ox.drawImage(P,0,0);i++}x0+=cw}
 const s=sprite(out,Math.max(6,size*.07));s.tw=W-pad*2;s.pad=pad;return s}

// ---------- badedyr (set lige oppefra) ----------
function ring(col,stripe,person){const S=380,c=flat(S,S,x=>{x.translate(S/2,S/2);x.beginPath();x.arc(0,0,160,0,TAU);x.arc(0,0,72,0,TAU,true);x.fillStyle=col;x.fill('evenodd');
  if(stripe){x.save();x.beginPath();x.arc(0,0,160,0,TAU);x.arc(0,0,72,0,TAU,true);x.clip('evenodd');x.fillStyle=stripe;for(let i=0;i<8;i++){x.save();x.rotate(i*PI/4);x.fillRect(-26,-170,52,120);x.restore()}x.restore()}});
 let P=puff(c,105);
 if(person){const q=flat(S,S,x=>{x.translate(S/2,S/2);
   // krop under vandet (blålig, sløret)
   x.save();x.globalAlpha=.38;x.filter='blur(3px)';ell(x,0,44,46,62,'#2f6f86');x.fillStyle='#2f6f86';x.fillRect(-30,90,22,90);x.fillRect(8,90,22,90);x.restore();
   // arme hen over ringen
   x.strokeStyle=person.skin;x.lineWidth=26;x.beginPath();x.moveTo(-40,10);x.quadraticCurveTo(-110,-10,-150,40);x.moveTo(40,10);x.quadraticCurveTo(110,-10,150,40);x.stroke();
   ell(x,-152,46,17,15,person.skin);ell(x,152,46,17,15,person.skin);
   // skuldre i t-shirt
   ell(x,0,8,58,30,person.tee);
   // hoved med durag og haler
   x.strokeStyle=person.durag;x.lineWidth=12;x.beginPath();x.moveTo(-6,22);x.bezierCurveTo(-14,60,6,80,-4,118);x.moveTo(8,22);x.bezierCurveTo(18,64,0,84,14,120);x.stroke();
   ell(x,0,-8,36,40,person.skin);ell(x,0,-12,37,38,person.durag);ell(x,-10,-26,12,8,'rgba(255,255,255,.35)',-.5)});
  P=layer(P,puff(q,40,{hiA:.35,darkA:.3}))}
 return sprite(P,16)}
function flamingo(){const S=420,r=flat(S,S,x=>{x.translate(S/2,S/2+40);x.beginPath();x.arc(0,0,150,0,TAU);x.arc(0,0,66,0,TAU,true);x.fillStyle='#ff7fb0';x.fill('evenodd')});
 const n=flat(S,S,x=>{x.translate(S/2,S/2+40);x.strokeStyle=x.fillStyle='#ff6aa3';x.lineWidth=46;x.beginPath();x.moveTo(-10,-120);x.bezierCurveTo(-20,-190,70,-200,60,-150);x.stroke();ell(x,62,-148,40,34,'#ff6aa3');
  ell(x,70,-130,24,12,'#fff4ec',.3)});
 const b=flat(S,S,x=>{x.translate(S/2,S/2+40);x.fillStyle='#222';x.beginPath();x.ellipse(84,-118,12,7,.6,0,TAU);x.fill();ell(x,52,-158,6,6,'#1a1a1a')});
 return sprite(layer(puff(r,100),puff(n,40),b),16)}
function car(){const W=380,H=620,b=flat(W,H,x=>{x.translate(W/2,H/2);x.fillStyle='#1d1d22';for(const[sx,sy]of[[-150,-170],[150,-170],[-150,175],[150,175]]){rr(x,sx-26,sy-50,52,100,22);x.fill()}
  x.beginPath();x.moveTo(-140,-250);x.quadraticCurveTo(0,-300,140,-250);x.lineTo(150,240);x.quadraticCurveTo(0,290,-150,240);x.closePath();x.fillStyle='#8fe0c7';x.fill()});
 const d=flat(W,H,x=>{x.translate(W/2,H/2);x.fillStyle='rgba(210,245,255,.9)';x.beginPath();x.moveTo(-118,-92);x.quadraticCurveTo(0,-118,118,-92);x.lineTo(108,-66);x.quadraticCurveTo(0,-88,-108,-66);x.closePath();x.fill();
  x.fillStyle='#e9eef0';rr(x,-130,-292,260,18,9);x.fill();rr(x,-136,262,272,18,9);x.fill();ell(x,-92,-258,20,14,'#fff6c8');ell(x,92,-258,20,14,'#fff6c8');ell(x,-100,248,16,10,'#ff5b4f');ell(x,100,248,16,10,'#ff5b4f');
  x.strokeStyle='rgba(255,255,255,.55)';x.lineWidth=6;x.beginPath();x.moveTo(0,-250);x.lineTo(0,-120);x.stroke()});
 const s=flat(W,H,x=>{x.translate(W/2,H/2);for(const[sx,sy]of[[-60,-20],[60,-20],[-60,110],[60,110]]){rr(x,sx-46,sy-48,92,100,30);x.fillStyle='#ff6b8a';x.fill()}
  x.strokeStyle='#2a2a2a';x.lineWidth=9;x.beginPath();x.arc(-60,-62,26,PI*1.1,PI*1.9);x.stroke()});
 return sprite(layer(puff(b,120),d,puff(s,40)),18)}
function duck(){const S=420,b=flat(S,S,x=>{x.translate(S/2,S/2);ell(x,0,40,128,150,'#ffd23f');x.beginPath();x.moveTo(-30,170);x.quadraticCurveTo(0,215,30,170);x.fill();ell(x,0,-92,82,80,'#ffd23f')});
 const k=flat(S,S,x=>{x.translate(S/2,S/2);ell(x,0,-170,34,26,'#ff8a1f');x.strokeStyle='rgba(200,140,0,.6)';x.lineWidth=7;x.beginPath();x.moveTo(-104,0);x.quadraticCurveTo(-120,80,-70,130);x.moveTo(104,0);x.quadraticCurveTo(120,80,70,130);x.stroke();
  ell(x,-38,-110,11,11,'#1b1b1b');ell(x,38,-110,11,11,'#1b1b1b');ell(x,-41,-114,4,4,'#fff');ell(x,35,-114,4,4,'#fff')});
 return sprite(layer(puff(b,110),puff(k,26,{hiA:.3})),16)}
function heart(col='#ff4b6e'){const S=440,b=flat(S,S,x=>{x.translate(S/2,S/2+10);x.scale(5.4,5.4);x.fillStyle=col;x.beginPath();x.moveTo(0,30);x.bezierCurveTo(-46,0,-42,-38,-12,-36);x.quadraticCurveTo(-3,-35,0,-22);x.quadraticCurveTo(3,-35,12,-36);x.bezierCurveTo(42,-38,46,0,0,30);x.fill()});
 return sprite(puff(b,120),18)}
function lips(){const S=480,b=flat(S,S*.6,x=>{x.translate(S/2,S*.3);x.fillStyle='#ff2d55';x.beginPath();x.moveTo(-200,0);x.bezierCurveTo(-140,-70,-60,-90,-22,-58);x.quadraticCurveTo(0,-74,22,-58);x.bezierCurveTo(60,-90,140,-70,200,0);
  x.bezierCurveTo(120,110,-120,110,-200,0);x.closePath();x.fill();x.strokeStyle='rgba(120,0,20,.75)';x.lineWidth=10;x.beginPath();x.moveTo(-190,2);x.quadraticCurveTo(0,52,190,2);x.stroke()});
 return sprite(puff(b,90),16)}
function shades(){const S=640,f=flat(S,S*.44,x=>{x.translate(S/2,S*.22);for(const k of[-1,1]){x.beginPath();x.ellipse(k*140,0,128,98,k*.06,0,TAU);x.ellipse(k*140,0,92,66,k*.06,0,TAU,true);x.fillStyle='#16161b';x.fill('evenodd')}
  x.strokeStyle='#16161b';x.lineWidth=34;x.beginPath();x.moveTo(-30,-30);x.quadraticCurveTo(0,-50,30,-30);x.stroke()});
 const l=flat(S,S*.44,x=>{x.translate(S/2,S*.22);for(const k of[-1,1]){x.save();x.beginPath();x.ellipse(k*140,0,94,68,k*.06,0,TAU);x.clip();const g=x.createLinearGradient(0,-68,0,68);g.addColorStop(0,'#3a2a5a');g.addColorStop(.5,'#ff7a8a');g.addColorStop(.62,'#ffb35a');g.addColorStop(1,'#2a1735');
  x.fillStyle=g;x.fillRect(-300,-80,600,160);x.fillStyle='rgba(255,255,255,.55)';x.beginPath();x.ellipse(k*140-40,-30,40,10,-.4,0,TAU);x.fill();x.restore()}});
 return sprite(layer(puff(f,60,{hiA:.6,specA:.9}),l),16)}
function ball(kind){const S=330,b=flat(S,S,x=>{x.translate(S/2,S/2);if(kind==='smile'){ell(x,0,0,140,140,'#ffd23f')}else{ell(x,0,0,140,140,'#fbf8f2');const r=R(3);
  for(const[dx,dy,rr2]of[[0,0,28],[-80,-60,20],[78,-58,22],[-86,62,22],[82,66,20],[0,-112,16],[0,112,16],[-120,0,14],[120,0,14]]){ell(x,dx,dy,rr2,rr2,['#ff4b6e','#ff4b6e','#ff4b6e'][0])}}});
 let P=puff(b,130,{hiA:.6});if(kind==='smile'){const f=flat(S,S,x=>{x.translate(S/2,S/2);ell(x,-46,-30,14,20,'#1d1b22');ell(x,46,-30,14,20,'#1d1b22');x.strokeStyle='#1d1b22';x.lineWidth=14;x.beginPath();x.arc(0,8,78,.16*PI,.84*PI);x.stroke()});P=layer(P,f)}
 return sprite(P,14)}
function mattress(col,dark){const W=860,H=150,b=flat(W,H,x=>{rr(x,10,10,W-20,H-20,52);x.fillStyle=col;x.fill()});const P=puff(b,60,{hiA:.45});
 const d=flat(W,H,x=>{x.strokeStyle=dark;x.lineWidth=4;x.globalAlpha=.5;for(let i=1;i<7;i++){const xx=150+i*96;x.beginPath();x.moveTo(xx,26);x.lineTo(xx,H-26);x.stroke()}x.globalAlpha=1;
  x.strokeStyle='rgba(255,255,255,.4)';x.lineWidth=3;x.beginPath();x.moveTo(140,24);x.lineTo(140,H-24);x.stroke()});
 return sprite(layer(P,d),14)}
function card(face){const W=190,H=264,c=flat(W,H,x=>{x.shadowColor='rgba(0,0,0,.2)';x.shadowBlur=4;rr(x,6,6,W-12,H-12,16);x.fillStyle='#fbfaf6';x.fill();x.shadowColor='transparent';
  if(face){x.fillStyle='#e02a42';x.font='800 40px Inter';x.textAlign='center';x.fillText('A',34,52);x.save();x.translate(W-34,H-40);x.rotate(PI);x.fillText('A',0,-12);x.restore();
   x.save();x.translate(W/2,H/2);x.scale(2.6,2.6);x.beginPath();x.moveTo(0,16);x.bezierCurveTo(-24,0,-22,-20,-6,-19);x.quadraticCurveTo(-1,-18,0,-11);x.quadraticCurveTo(1,-18,6,-19);x.bezierCurveTo(22,-20,24,0,0,16);x.fill();x.restore()}
  else{rr(x,18,18,W-36,H-36,10);x.fillStyle='#2a5fb0';x.fill();x.save();x.clip();x.strokeStyle='rgba(255,255,255,.28)';x.lineWidth=3;for(let i=-20;i<24;i++){x.beginPath();x.moveTo(i*14,0);x.lineTo(i*14+H,H);x.moveTo(i*14+H,0);x.lineTo(i*14,H);x.stroke()}x.restore()}});
 return sprite(c,8)}

window.POOL_TING={puff,word,ring,flamingo,car,duck,heart,lips,shades,ball,mattress,card,sprite,mk,R,RAIN}})();
