// kort.js – tegnebibliotek til stilen "Postkort": et gammelt, foldet verdenskort (ægte kystlinjer fra Natural Earth),
// rigtige fotos som postkort med frimærke og poststempel, rød rute med fly, knappenåle og tusch-tegninger.
// Alt tegnes på den globale ctx X. Kortets verden: 40 enheder pr. længdegrad, Mercator (se P()).
const PAPER='#efe3c6',PAPER2='#e4d3ad',SEA='#c3d2c8',SEA2='#a9bfb4',INK='#4a3523',NAVY='#1c2442',RED='#c3242c',RED2='#8e1219',CREAM='#f8f2e2',CARDW='#f7f2e7',GOLD='#d8b05a',GOLD2='#f7dd92';
function cl(x,a=0,b=1){return x<a?a:x>b?b:x}
function lin(t,a,b){return cl((t-a)/(b-a))}
function eo(x){x=cl(x);return 1-(1-x)**3}
function ei(x){x=cl(x);return x*x*x}
function eio(x){x=cl(x);return x<.5?4*x*x*x:1-(-2*x+2)**3/2}
function eb(x,k=1.7){x=cl(x);const c=k+1;return 1+c*(x-1)**3+k*(x-1)**2}
function lerp(a,b,u){return a+(b-a)*u}
function rr(x,y,w,h,r){X.beginPath();X.roundRect(x,y,w,h,r)}
function circ(x,y,r){X.beginPath();X.arc(x,y,Math.max(.01,r),0,TAU)}
function ell(x,y,a,b,rot=0){X.beginPath();X.ellipse(x,y,Math.max(.01,a),Math.max(.01,b),rot,0,TAU)}
function fs(c){X.fillStyle=c;X.fill()}
function st(c,w){X.strokeStyle=c;X.lineWidth=w;X.stroke()}
function txt(s,x,y,font,col,o={}){X.save();X.font=font;X.textAlign=o.al||'center';X.textBaseline=o.bl||'alphabetic';X.letterSpacing=(o.ls||0)+'px';if(o.sh){X.shadowColor=o.sh;X.shadowBlur=(o.sb||10)*SC;X.shadowOffsetY=(o.sy||0)*SC}if(o.stroke){X.lineJoin='round';X.strokeStyle=o.stroke;X.lineWidth=o.sw||4;X.strokeText(s,x,y)}X.fillStyle=col;X.fillText(s,x,y);X.restore()}

// ---------- projektion ----------
const GS=GEO.S,DEG=PI/180;
function P(lon,lat){return[lon*GS,-Math.log(Math.tan(PI/4+lat*DEG/2))/DEG*GS]}
function ringsPath(rs,close=true){const p=new Path2D();for(const r of rs){p.moveTo(r[0]/10,r[1]/10);for(let i=2;i<r.length;i+=2)p.lineTo(r[i]/10,r[i+1]/10);if(close)p.closePath()}return p}
const LAND=ringsPath(GEO.land),BORD=ringsPath(GEO.bord,false),DKLAND=ringsPath(GEO.dk),DKBORD=ringsPath(GEO.dkb,false),DANMARK=ringsPath(GEO.dkland);
// 10m-detaljen bruges inden for denne boks (lidt mindre end den boks, data er klippet til, så klipkanterne aldrig ses)
const DKB0=P(-1.4,62.9),DKB1=P(25.4,49.1);
const DKBOX=new Path2D();DKBOX.rect(DKB0[0],DKB0[1],DKB1[0]-DKB0[0],DKB1[1]-DKB0[1]);
const OUTSIDE=new Path2D();OUTSIDE.rect(-1e5,-1e5,2e5,2e5);OUTSIDE.rect(DKB0[0],DKB0[1],DKB1[0]-DKB0[0],DKB1[1]-DKB0[1]);
// papirtekstur som mønster (følger kortet)
const NOISE=(()=>{const s=256,cv=FIN.mk(s,s),x=cv.getContext('2d'),d=x.createImageData(s,s),r=R(41);for(let i=0;i<s*s;i++){const v=200+r()*55;d.data[i*4]=v;d.data[i*4+1]=v*.97;d.data[i*4+2]=v*.9;d.data[i*4+3]=255}x.putImageData(d,0,0);
 // fibre
 x.globalAlpha=.18;x.strokeStyle='#6b5a40';x.lineWidth=.6;for(let i=0;i<90;i++){const a=r()*s,b=r()*s,l=6+r()*18,an=r()*TAU;x.beginPath();x.moveTo(a,b);x.quadraticCurveTo(a+Math.cos(an)*l*.5+r()*4,b+Math.sin(an)*l*.5,a+Math.cos(an)*l,b+Math.sin(an)*l);x.stroke()}return cv})();
let NOISEP=null;
const CITIES={cph:[12.57,55.68,'KØBENHAVN'],rio:[-43.2,-22.9,'RIO DE JANEIRO'],chi:[-87.63,41.88,'CHICAGO'],hav:[-82.37,23.13,'HAVANA'],man:[-60.02,-3.12,'MANAUS'],la:[-118.24,34.05,'LOS ANGELES'],ny:[-74.0,40.71,'NEW YORK'],chil:[6.93,46.41,'MONTREUX'],lis:[-9.14,38.72,'LISSABON'],rey:[-21.9,64.13,'REYKJAVÍK'],par:[2.35,48.86,'PARIS']};
for(const k in CITIES){const c=CITIES[k];c.w=P(c[0],c[1])}
const LABELS=[['ATLANTERHAVET',-38,31,64,.06],['STILLEHAVET',-128,16,64,-.04],['NORDAMERIKA',-102,47,46,-.02],['SYDAMERIKA',-60,-12,40,.04],['EUROPA',22,51,30,0],['AFRIKA',18,8,40,.03],['NORDSØEN',3.4,56.6,8,-.08],['ØSTERSØEN',18.6,56.2,7,.3],['DANMARK',9.3,56.25,5.6,-.06],['SVERIGE',15.2,59.4,8,.25],['NORGE',8.7,61,8,.1],['TYSKLAND',10.6,51.4,8,0],['CARIBIEN',-73,15,16,.05],['MEXICOGOLFEN',-91,25,14,0]];
// kortet: hav, bølgelinjer ved kysten, land med papir, kyst, grænser, gradnet, folder, navne
function drawMap(z){
 X.fillStyle=SEA;X.fill(OUTSIDE);X.fillStyle=SEA;X.fill(DKBOX);
 if(!NOISEP)NOISEP=X.createPattern(NOISE,'repeat');
 const lw=v=>v/z;
 // gradnet
 X.save();X.strokeStyle='rgba(74,53,35,.22)';X.lineWidth=lw(1.2);X.beginPath();for(let lo=-180;lo<=60;lo+=10){const a=P(lo,-70),b=P(lo,80);X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1])}for(let la=-60;la<=80;la+=10){const a=P(-180,la),b=P(60,la);X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1])}X.stroke();
 X.strokeStyle='rgba(195,36,44,.28)';X.lineWidth=lw(1.6);X.setLineDash([lw(10),lw(6)]);X.beginPath();{const a=P(-180,0),b=P(60,0);X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1])}X.stroke();X.setLineDash([]);X.restore();
 for(const pass of [0,1]){X.save();if(pass===0)X.clip(OUTSIDE,'evenodd');else X.clip(DKBOX);const L=pass?DKLAND:LAND,B=pass?DKBORD:BORD;
  // bølgelinjer (gammelt kort): kysten trukket op flere gange i havfarve
  X.lineJoin='round';for(const [w,a] of [[34,.10],[22,.13],[12,.18]]){X.strokeStyle=`rgba(76,108,100,${a})`;X.lineWidth=lw(w);X.stroke(L)}
  X.strokeStyle=SEA;for(const w of [28,17]){X.lineWidth=lw(w-3.5);X.stroke(L)}
  X.fillStyle=PAPER;X.fill(L);
  X.save();X.globalAlpha=.55;X.globalCompositeOperation='multiply';const m=new DOMMatrix().scale(1/z*1.6,1/z*1.6);NOISEP.setTransform(m);X.fillStyle=NOISEP;X.fill(L);X.restore();
  X.strokeStyle='rgba(120,90,50,.25)';X.lineWidth=lw(7);X.stroke(L);
  X.strokeStyle=INK;X.lineWidth=lw(1.7);X.globalAlpha=.88;X.stroke(L);X.globalAlpha=1;
  X.strokeStyle='rgba(74,53,35,.5)';X.lineWidth=lw(1.3);X.setLineDash([lw(5),lw(4)]);X.stroke(B);X.setLineDash([]);
  X.restore()}
 // havets papir (svag tekstur over alt)
 X.save();X.globalAlpha=.22;X.globalCompositeOperation='multiply';NOISEP.setTransform(new DOMMatrix().scale(1/z*2.2,1/z*2.2));X.fillStyle=NOISEP;X.fillRect(-1e5,-1e5,2e5,2e5);X.restore();
 // navne
 for(const [s,lo,la,sz,ro] of LABELS){const p=P(lo,la);X.save();X.translate(p[0],p[1]);X.rotate(ro);X.globalAlpha=.62;txt(s,0,0,`italic 700 ${sz}px PFI`,INK,{ls:sz*.32});X.restore()}
 for(const k in CITIES){const c=CITIES[k],p=c.w;X.save();X.translate(p[0],p[1]);const s=1/Math.max(.35,Math.min(z,3));X.scale(s,s);circ(0,0,6);fs(INK);circ(0,0,3);fs(PAPER);
  X.globalAlpha=.9;txt(c[2],12,-10,'26px SE',INK,{al:'left',ls:2});X.restore()}
 compass(P(-22,47),z)}
function compass(p,z){X.save();X.translate(p[0],p[1]);const s=240;X.globalAlpha=.75;
 circ(0,0,s*.62);st('rgba(74,53,35,.5)',3);circ(0,0,s*.56);st('rgba(74,53,35,.35)',1.5);
 for(let i=0;i<16;i++){const a=i/16*TAU,l=i%4===0?s:i%2?s*.42:s*.62,w=i%4===0?s*.13:s*.07;X.save();X.rotate(a);X.beginPath();X.moveTo(0,-l);X.lineTo(w,0);X.lineTo(0,0);X.closePath();X.fillStyle=i%4===0?INK:'rgba(74,53,35,.55)';X.fill();X.beginPath();X.moveTo(0,-l);X.lineTo(-w,0);X.lineTo(0,0);X.closePath();X.fillStyle=i===0?RED:PAPER;X.fill();X.strokeStyle=INK;X.lineWidth=1.5;X.stroke();X.restore()}
 txt('N',0,-s-18,'700 64px PFI',RED);X.restore()}
// foldet papir: lyse/mørke folder hen over hele kortet (følger kortet)
function folds(z){X.save();const step=1500;X.lineWidth=2/z;
 for(let k=-12;k<=6;k++){const x=k*step+300;X.strokeStyle='rgba(255,252,240,.35)';X.beginPath();X.moveTo(x,-4e3);X.lineTo(x,3e3);X.stroke();X.strokeStyle='rgba(60,45,25,.16)';X.beginPath();X.moveTo(x+3/z,-4e3);X.lineTo(x+3/z,3e3);X.stroke()}
 for(let k=-4;k<=3;k++){const y=k*step+200;X.strokeStyle='rgba(255,252,240,.35)';X.beginPath();X.moveTo(-6e3,y);X.lineTo(3e3,y);X.stroke();X.strokeStyle='rgba(60,45,25,.16)';X.beginPath();X.moveTo(-6e3,y+3/z);X.lineTo(3e3,y+3/z);X.stroke()}
 X.restore()}

// ---------- postkort ----------
// Kortet tegnes centreret i (0,0) med bredde w (verdens-enheder). Højden følger fotoets format + hvid kant.
function cardFace(c,o={}){const im=IMG[c.img],w=c.w,b=w*.045,pw=w-2*b,ph=pw*im.height/im.width,cap=c.cap?w*.09:b,h=b+ph+cap;
 X.save();X.translate(-w/2,-h/2);
 rr(0,0,w,h,w*.01);X.fillStyle=CARDW;X.fill();
 X.save();X.globalAlpha=.35;X.globalCompositeOperation='multiply';NOISEP.setTransform(new DOMMatrix().scale(w/700,w/700));X.fillStyle=NOISEP;X.fill();X.restore();
 X.drawImage(im,b,b,pw,ph);
 // let glans + falmet kant
 const g=X.createLinearGradient(0,0,w,h);g.addColorStop(0,'rgba(255,255,255,.14)');g.addColorStop(.45,'rgba(255,255,255,0)');g.addColorStop(.62,'rgba(255,250,235,.08)');g.addColorStop(1,'rgba(0,0,0,.06)');X.fillStyle=g;X.fillRect(b,b,pw,ph);
 X.strokeStyle='rgba(0,0,0,.18)';X.lineWidth=w*.002;X.strokeRect(b,b,pw,ph);
 if(c.cap){X.save();X.font=`${w*.05}px SE`;X.letterSpacing=(w*.006)+'px';X.textAlign='left';X.fillStyle='#3b3026';X.globalAlpha=.88;X.fillText(c.cap,b*1.1,b+ph+cap*.68);X.restore()}
 X.restore();return{w,h,b,ph,pw}}
function cardBack(c,w,h){const im=IMG.bagside;X.save();X.translate(-w/2,-h/2);rr(0,0,w,h,w*.01);X.save();X.clip();
 // bagsiden: fotoet af et ubeskrevet postkort, beskåret til kortets format
 const ar=h/w,iar=im.height/im.width;let sw=im.width,sh=im.height,sx=0,sy=0;if(iar>ar){sh=im.width*ar;sy=(im.height-sh)/2}else{sw=im.height/ar;sx=(im.width-sw)/2}
 X.drawImage(im,sx,sy,sw,sh,0,0,w,h);X.restore();X.restore()}
// frimærke med takket kant og et lille foto
function stamp(imgKey,land,val,s,rot=0){X.save();X.rotate(rot);const w=s,h=s*1.22,r=s*.045,n=9,m=11;
 X.save();X.shadowColor='rgba(40,30,20,.35)';X.shadowBlur=s*.05*SC;X.shadowOffsetY=s*.02*SC;
 X.beginPath();X.rect(-w/2,-h/2,w,h);X.fillStyle='#fbf8ef';X.fill();X.restore();
 // takker
 X.save();X.globalCompositeOperation='destination-out';for(let i=0;i<=n;i++){const x=-w/2+i*w/n;circ(x,-h/2,r);X.fill();circ(x,h/2,r);X.fill()}for(let i=0;i<=m;i++){const y=-h/2+i*h/m;circ(-w/2,y,r);X.fill();circ(w/2,y,r);X.fill()}X.restore();
 const im=IMG[imgKey],iw=w*.78,ih=h*.62;let sw=im.width,sh=im.height,sx=0,sy=0;const ar=ih/iw;if(sh/sw>ar){sh=sw*ar;sy=(im.height-sh)/2}else{sw=sh/ar;sx=(im.width-sw)/2}
 X.drawImage(im,sx,sy,sw,sh,-iw/2,-h/2+w*.11,iw,ih);X.strokeStyle='rgba(0,0,0,.25)';X.lineWidth=s*.008;X.strokeRect(-iw/2,-h/2+w*.11,iw,ih);
 txt(land,0,h/2-w*.1,`700 ${s*.13}px PF`,RED2,{ls:s*.012});txt(val,iw/2-w*.02,-h/2+w*.11+ih-w*.04,`900 ${s*.16}px PF`,'#fff',{al:'right',sh:'rgba(0,0,0,.6)',sb:3});
 X.restore()}
// poststempel: dobbelt ring med bynavn, dato i midten og bølgede streger
function postmark(city,s,a=1,rot=0){if(a<=0)return;X.save();X.rotate(rot);X.globalAlpha*=a*.78;X.globalCompositeOperation='multiply';const col='#26243a';
 circ(0,0,s*.5);st(col,s*.028);circ(0,0,s*.36);st(col,s*.018);
 X.font=`${s*.1}px SE`;X.fillStyle=col;X.textAlign='center';X.textBaseline='middle';const chars=[...city];const span=Math.min(PI*1.25,chars.length*.2);
 chars.forEach((ch,i)=>{const an=-PI/2-span/2+(i+.5)/chars.length*span;X.save();X.rotate(an+PI/2);X.fillText(ch,0,-s*.43);X.restore()});
 X.font=`${s*.11}px SE`;X.fillText('21.12.26',0,-s*.03);X.font=`${s*.075}px SE`;X.fillText('KL. 14',0,s*.13);
 X.lineWidth=s*.026;X.strokeStyle=col;for(let k=0;k<5;k++){const y=-s*.32+k*s*.16;X.beginPath();for(let x=s*.56;x<s*1.9;x+=s*.02){const yy=y+Math.sin(x/s*9+k)*s*.045;x<=s*.56+1e-6?X.moveTo(x,yy):X.lineTo(x,yy)}X.stroke()}
 X.restore()}
// gummistempel (rektangulært, rødt)
function rubber(s,label,a,rot){if(a<=0)return;X.save();X.rotate(rot);X.globalAlpha*=a*.85;X.globalCompositeOperation='multiply';X.font=`900 ${s}px PF`;X.letterSpacing=(s*.08)+'px';const w=X.measureText(label).width+s*.8;
 rr(-w/2,-s*.78,w,s*1.4,s*.12);st(RED,s*.09);rr(-w/2+s*.16,-s*.62,w-s*.32,s*1.08,s*.08);st(RED,s*.035);X.fillStyle=RED;X.textAlign='center';X.fillText(label,0,s*.36);
 // slidt stempel: huller i blækket
 X.globalCompositeOperation='destination-out';const r=R(label.length*7);for(let i=0;i<70;i++){circ((r()-.5)*w,(r()-.5)*s*1.3,s*(.01+r()*.04));X.fill()}X.restore()}
// knappenål (set skråt oppefra)
function pin(s,col=RED){X.save();X.save();X.globalAlpha*=.35;X.filter=`blur(${s*.06*SC}px)`;ell(s*.32,s*.28,s*.32,s*.14,.4);fs('#000');X.restore();
 X.strokeStyle='#8d9095';X.lineWidth=s*.07;X.beginPath();X.moveTo(0,0);X.lineTo(s*.16,-s*.5);X.stroke();
 const g=X.createRadialGradient(s*.08,-s*.82,s*.02,s*.16,-s*.68,s*.36);g.addColorStop(0,'#ff8a85');g.addColorStop(.5,col);g.addColorStop(1,RED2);X.fillStyle=g;circ(s*.16,-s*.7,s*.3);X.fill();
 circ(s*.08,-s*.8,s*.07);fs('rgba(255,255,255,.75)');X.restore()}
// fly set oppefra (pegende mod +x)
function plane(s){X.save();X.save();X.globalAlpha*=.28;X.translate(s*.18,s*.3);X.filter=`blur(${s*.05*SC}px)`;planePath(s);fs('#000');X.restore();planePath(s);const g=X.createLinearGradient(0,-s*.6,0,s*.6);g.addColorStop(0,'#ffffff');g.addColorStop(1,'#c9ced6');X.fillStyle=g;X.fill();st('#2b2f3a',s*.03);
 X.fillStyle=RED;X.fillRect(-s*.52,-s*.05,s*.16,s*.1);X.restore()}
function planePath(s){X.beginPath();X.moveTo(s*.62,0);X.quadraticCurveTo(s*.58,-s*.07,s*.42,-s*.07);X.lineTo(s*.08,-s*.07);X.lineTo(-s*.14,-s*.58);X.lineTo(-s*.26,-s*.58);X.lineTo(-s*.12,-s*.07);X.lineTo(-s*.46,-s*.07);X.lineTo(-s*.58,-s*.26);X.lineTo(-s*.66,-s*.26);X.lineTo(-s*.6,0);
 X.lineTo(-s*.66,s*.26);X.lineTo(-s*.58,s*.26);X.lineTo(-s*.46,s*.07);X.lineTo(-s*.12,s*.07);X.lineTo(-s*.26,s*.58);X.lineTo(-s*.14,s*.58);X.lineTo(s*.08,s*.07);X.lineTo(s*.42,s*.07);X.quadraticCurveTo(s*.58,s*.07,s*.62,0);X.closePath()}
// tusch-streg: tegner en sti (liste af punkter) frem til andel u, med lidt rystet hånd
function markerPath(pts,u,w,col=RED,a=1){if(u<=0||a<=0||pts.length<2)return;X.save();X.globalAlpha*=a;X.strokeStyle=col;X.lineWidth=w;X.lineCap='round';X.lineJoin='round';
 let tot=0;const L=[0];for(let i=1;i<pts.length;i++){tot+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);L.push(tot)}const end=tot*cl(u);
 X.beginPath();X.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++){if(L[i]<=end)X.lineTo(pts[i][0],pts[i][1]);else{const q=(end-L[i-1])/(L[i]-L[i-1]);X.lineTo(lerp(pts[i-1][0],pts[i][0],q),lerp(pts[i-1][1],pts[i][1],q));break}}X.stroke();
 X.globalAlpha*=.25;X.lineWidth=w*.45;X.strokeStyle='#fff';X.stroke();X.restore()}
function circlePts(rx,ry,turns=1.12,n=60,seed=3){const r=R(seed),o=[];for(let i=0;i<=n;i++){const a=-PI*.6+i/n*TAU*turns,j=1+(r()-.5)*.06;o.push([Math.cos(a)*rx*j,Math.sin(a)*ry*j])}return o}
function heartPts(s,n=60){const o=[];for(let i=0;i<=n;i++){const a=i/n*TAU;o.push([s*16*Math.sin(a)**3/17,-s*(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/17])}return o}
// gnister/glimt
function glint(x,y,s,a=1){if(s<=0||a<=0)return;X.save();X.globalCompositeOperation='lighter';X.globalAlpha*=a;X.translate(x,y);
 const g=X.createRadialGradient(0,0,0,0,0,s*.5);g.addColorStop(0,'rgba(255,250,225,.95)');g.addColorStop(1,'rgba(255,230,160,0)');X.fillStyle=g;circ(0,0,s*.5);X.fill();
 X.fillStyle='rgba(255,248,220,.95)';[0,PI/2].forEach(r=>{X.save();X.rotate(r);X.beginPath();X.moveTo(-s,0);X.quadraticCurveTo(0,-s*.05,s,0);X.quadraticCurveTo(0,s*.05,-s,0);X.fill();X.restore()});X.restore()}
function smoke(x,y,t,amt,s=1,seed=1){if(amt<=0)return;X.save();const rn=R(seed);for(let i=0;i<22;i++){const ph=(t*.32+i/22)%1,a0=rn()*TAU,sp=rn();
  const px=x+Math.sin(ph*6+a0+t*.8)*40*ph*s+ph*120*sp*s,py=y-ph*460*s-rn()*20*s,r=(16+ph*80)*s;const al=amt*.2*Math.sin(PI*ph);if(al<=.005)continue;
  const g=X.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,`rgba(245,242,235,${al})`);g.addColorStop(1,'rgba(245,242,235,0)');X.fillStyle=g;X.fillRect(px-r,py-r,r*2,r*2)}X.restore()}
