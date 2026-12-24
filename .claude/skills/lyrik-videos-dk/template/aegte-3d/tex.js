// ÆGTE-3D: tekstur-fabrik. Alt tegnes i canvas i høj opløsning og sættes på 3D-flader med rigtigt lys,
// så tingene ligner de ægte danske ting: sedler, indbetalingskort, rykker, lønseddel, skilte, pumpe-display.
// Ingen filer fra nettet. Sedler er vores egen tegning i de rigtige farver/motiver (aldrig en flad printbar kopi).
export const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
export const R=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const FONT='Inter, "Liberation Sans", Arial, sans-serif', MONO='"JetBrains Mono","DejaVu Sans Mono",monospace', SERIF='"Liberation Serif",serif';

// lav-frekvent støj (til papir, beton, træ)
export function noise(w,h,cell,seed,blur=.4){const gw=Math.ceil(w/cell)+3,gh=Math.ceil(h/cell)+3,s=mk(gw,gh),g=s.getContext('2d'),d=g.createImageData(gw,gh),r=R(seed);
 for(let i=0;i<gw*gh;i++){const v=r()*255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}g.putImageData(d,0,0);
 const c=mk(w,h),x=c.getContext('2d');x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.filter=`blur(${Math.max(1,cell*blur)}px)`;x.drawImage(s,0,0,gw,gh,-cell*1.5,-cell*1.5,gw*cell,gh*cell);return c}
function speck(x,w,h,n,seed,col,rmax=1.4){const r=R(seed);for(let i=0;i<n;i++){x.fillStyle=col(r());x.beginPath();x.arc(r()*w,r()*h,.4+r()*rmax,0,7);x.fill()}}
// papir-overflade: mottling + fibre (lægges med multiply/overlay over et dokument)
export function paperGrain(x,w,h,seed=1,amt=1){x.save();x.globalCompositeOperation='multiply';x.globalAlpha=.10*amt;x.drawImage(noise(w,h,w*.08,seed),0,0);x.globalAlpha=.06*amt;x.drawImage(noise(w,h,w*.012,seed+3),0,0);
 x.globalCompositeOperation='source-over';const r=R(seed*7);for(let i=0;i<w*h/900*amt;i++){x.strokeStyle=r()<.5?`rgba(255,255,255,${.25*r()})`:`rgba(90,80,70,${.08*r()})`;x.lineWidth=.6;const a=r()*6.28,l=3+r()*10,X0=r()*w,Y0=r()*h;x.beginPath();x.moveTo(X0,Y0);x.lineTo(X0+Math.cos(a)*l,Y0+Math.sin(a)*l);x.stroke()}x.restore()}
// fold/krøl-skygge (lodret eller vandret linje)
function crease(x,w,h,pos,vert=true,a=.12){x.save();const g=vert?x.createLinearGradient(pos-14,0,pos+14,0):x.createLinearGradient(0,pos-14,0,pos+14);
 g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.45,`rgba(0,0,0,${a})`);g.addColorStop(.5,`rgba(255,255,255,${a*1.6})`);g.addColorStop(.58,`rgba(0,0,0,${a*.4})`);g.addColorStop(1,'rgba(0,0,0,0)');
 x.fillStyle=g;vert?x.fillRect(pos-14,0,28,h):x.fillRect(0,pos-14,w,28);x.restore()}

// ---------------- DANSKE SEDLER (2009-serien: broer på forsiden, oldtidsfund på bagsiden) ----------------
export const NOTES={
 1000:{w:1024,h:461,base:[196,46,58],light:[246,196,190],dark:[86,10,24],bridge:'haeng',word:'TUSIND KRONER',back:'sol'},
 500:{w:1000,h:461,base:[48,92,158],light:[190,212,238],dark:[14,34,74],bridge:'bue',word:'FEMHUNDREDE KRONER',back:'spiral'},
 200:{w:980,h:461,base:[60,132,82],light:[196,230,200],dark:[14,58,30],bridge:'klap',word:'TOHUNDREDE KRONER',back:'spiral'},
 50:{w:900,h:461,base:[112,70,150],light:[222,204,238],dark:[42,18,70],bridge:'bue',word:'HALVTREDS KRONER',back:'spiral'},
};
const rgb=(c,a=1)=>`rgba(${c[0]|0},${c[1]|0},${c[2]|0},${a})`;const mixc=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k);
function guilloche(x,w,h,S,seed){const r=R(seed);x.lineWidth=.7;
 for(let i=0;i<70;i++){const y0=h*(i/70),A=6+r()*14,f=.006+r()*.01,ph=r()*6;x.strokeStyle=rgb(i%3?S.dark:S.light,.16+r()*.12);x.beginPath();
  for(let X=0;X<=w;X+=4){const y=y0+A*Math.sin(X*f+ph)+A*.4*Math.sin(X*f*2.7+ph*2);X?x.lineTo(X,y):x.moveTo(X,y)}x.stroke()}}
function rosette(x,cx,cy,R0,S,n=36,lw=.8){for(let k=0;k<4;k++){const r1=R0*(1-k*.18),r2=r1*.37,d=r1*.42;x.strokeStyle=rgb(k%2?S.light:S.dark,.55);x.lineWidth=lw;x.beginPath();
 for(let i=0;i<=1440;i++){const a=i/1440*Math.PI*2*7;const X=cx+(r1-r2)*Math.cos(a)+d*Math.cos((r1-r2)/r2*a+k);const Y=cy+(r1-r2)*Math.sin(a)-d*Math.sin((r1-r2)/r2*a+k);i?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke()}}
function bridge(x,X0,Y0,W,H,type,S){x.save();x.strokeStyle=rgb(S.dark,.85);x.fillStyle=rgb(S.dark,.8);x.lineWidth=1.1;const deck=Y0+H*.62;
 // vand
 for(let i=0;i<16;i++){const y=deck+H*.12+i*H*.017;x.globalAlpha=.6-i*.03;x.beginPath();for(let X=X0;X<=X0+W;X+=6){const yy=y+Math.sin(X*.09+i)*1.2;X==X0?x.moveTo(X,yy):x.lineTo(X,yy)}x.stroke()}x.globalAlpha=1;
 // dæk
 x.fillRect(X0,deck,W,H*.035);for(let X=X0;X<X0+W;X+=5){x.beginPath();x.moveTo(X,deck+H*.035);x.lineTo(X+2,deck+H*.05);x.stroke()}
 if(type==='haeng'){const p1=X0+W*.3,p2=X0+W*.72,top=Y0+H*.02;
  for(const p of [p1,p2]){x.fillRect(p-6,top,5,deck-top+H*.12);x.fillRect(p+3,top,5,deck-top+H*.12);for(let k=0;k<3;k++)x.fillRect(p-6,top+k*(deck-top)*.36,14,4)}
  const cab=(a,b,sag)=>{x.beginPath();for(let i=0;i<=60;i++){const u=i/60,X=a[0]+(b[0]-a[0])*u,Y=a[1]+(b[1]-a[1])*u+sag*4*u*(1-u);i?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke()};
  x.lineWidth=1.6;cab([p1,top],[p2,top],(deck-top)*.86);cab([X0,deck-2],[p1,top],-(deck-top)*.1);cab([p2,top],[X0+W,deck-2],-(deck-top)*.1);
  x.lineWidth=.7;for(let X=p1+8;X<p2;X+=7){const u=(X-p1)/(p2-p1),Y=top+(deck-top)*.86*4*u*(1-u);x.beginPath();x.moveTo(X,Y);x.lineTo(X,deck);x.stroke()}
  for(let X=X0+6;X<p1;X+=7){const u=(X-X0)/(p1-X0),Y=deck-2+(top-deck+2)*u-(-(deck-top)*.1)*4*u*(1-u);x.beginPath();x.moveTo(X,Y);x.lineTo(X,deck);x.stroke()}}
 else if(type==='bue'){x.lineWidth=1.3;const n=4;for(let k=0;k<n;k++){const a=X0+W*k/n,b=a+W/n;x.beginPath();x.moveTo(a,deck+H*.2);x.quadraticCurveTo((a+b)/2,deck-H*.32,b,deck+H*.2);x.stroke();
   for(let X=a+6;X<b-4;X+=6){const u=(X-a)/(b-a),Y=deck+H*.2-(H*.52)*4*u*(1-u)*.5*2/2;x.beginPath();x.moveTo(X,Math.min(deck,Y));x.lineTo(X,deck);x.stroke()}}}
 else{x.lineWidth=1.2;const c=X0+W*.5;for(const s of [-1,1]){const p=c+s*W*.14;x.fillRect(p-10,Y0+H*.18,20,deck-Y0-H*.18+H*.1);x.beginPath();x.moveTo(p-12,Y0+H*.18);x.lineTo(p,Y0+H*.08);x.lineTo(p+12,Y0+H*.18);x.fill();
   for(let k=0;k<5;k++)x.strokeRect(p-7,Y0+H*.22+k*H*.07,14,H*.05)}
  x.save();x.translate(c-W*.02,deck);x.rotate(-.42);x.fillRect(-W*.1,-3,W*.1,6);x.restore();x.save();x.translate(c+W*.02,deck);x.rotate(.42);x.fillRect(0,-3,W*.1,6);x.restore()}
 x.restore()}
function serial(x,X,Y,sz,col,seed){const r=R(seed);let s='';for(let i=0;i<9;i++)s+=Math.floor(r()*10);x.font=`600 ${sz}px ${MONO}`;x.fillStyle=col;x.fillText('A'+s+' C',X,Y)}
function microBorder(x,w,h,col,txt){x.save();x.font=`500 7px ${FONT}`;x.fillStyle=col;const s=(txt+' ').repeat(80);x.fillText(s,10,16);x.fillText(s,10,h-9);x.restore()}
export function banknote(v,side='front',seed=1){const S=NOTES[v],w=S.w,h=S.h,c=mk(w,h),x=c.getContext('2d'),r=R(seed+v);
 x.fillStyle='#f4ece4';x.fillRect(0,0,w,h);
 const g=x.createLinearGradient(0,0,w,0);g.addColorStop(0,rgb(S.light,.9));g.addColorStop(.22,rgb(S.light,.95));g.addColorStop(.34,rgb(mixc(S.light,S.base,.7),.95));g.addColorStop(.7,rgb(S.base,.95));g.addColorStop(1,rgb(mixc(S.base,S.dark,.25),.95));
 x.fillStyle=g;x.fillRect(0,0,w,h);
 const vg=x.createLinearGradient(0,0,0,h);vg.addColorStop(0,'rgba(255,255,255,.12)');vg.addColorStop(.5,'rgba(255,255,255,0)');vg.addColorStop(1,'rgba(0,0,0,.12)');x.fillStyle=vg;x.fillRect(0,0,w,h);
 guilloche(x,w,h,S,seed*3+v);
 if(side==='front'){
  // vandmærke-felt + foliestribe (hologram) til venstre
  const wm=x.createRadialGradient(w*.13,h*.52,10,w*.13,h*.52,h*.36);wm.addColorStop(0,'rgba(255,252,246,.95)');wm.addColorStop(1,'rgba(255,252,246,0)');x.fillStyle=wm;x.fillRect(0,0,w*.3,h);
  x.save();x.globalAlpha=.18;rosette(x,w*.13,h*.52,h*.22,S,36,.6);x.restore();
  rosette(x,w*.4,h*.5,h*.3,S,36,.75);
  // fin diagonal skravering (dybdetryk-følelse)
  x.save();x.strokeStyle=rgb(S.dark,.07);x.lineWidth=.6;for(let k=-h;k<w;k+=5){x.beginPath();x.moveTo(k,h);x.lineTo(k+h,0);x.stroke()}x.restore();
  bridge(x,w*.44,h*.4,w*.52,h*.5,S.bridge,S);
  x.fillStyle=rgb(S.dark,.92);x.font=`900 ${h*.27}px ${FONT}`;x.textAlign='right';x.fillText(String(v),w*.965,h*.27);
  x.font=`700 ${h*.05}px ${FONT}`;x.fillText('DANMARKS NATIONALBANK',w*.965,h*.345);x.font=`600 ${h*.042}px ${FONT}`;x.fillText(S.word,w*.965,h*.93);
  x.textAlign='left';x.fillStyle=rgb(S.light,.9);x.font=`900 ${h*.16}px ${FONT}`;x.fillText(String(v),w*.33,h*.93);
  serial(x,w*.04,h*.11,h*.05,rgb(S.dark,.9),seed);x.save();x.translate(w*.985,h*.75);x.rotate(-Math.PI/2);serial(x,0,0,h*.04,'rgba(30,20,20,.85)',seed+1);x.restore();
  // underskrifter
  x.strokeStyle=rgb(S.dark,.7);x.lineWidth=1.4;for(const sx of [w*.55,w*.7]){x.beginPath();x.moveTo(sx,h*.84);for(let i=0;i<14;i++)x.lineTo(sx+i*6,h*.84+Math.sin(i*1.7+r()*2)*7);x.stroke()}
  // foliestribe: sølv med regnbue-skær og prægede tal
  const fx=w*.255,fw=w*.055,fg=x.createLinearGradient(0,0,0,h);[['#d9dde3',0],['#f6e7ff',.18],['#cfe9ff',.36],['#fff7d6',.55],['#d7f2e4',.74],['#e9d6ff',.9],['#d9dde3',1]].forEach(([cc,p])=>fg.addColorStop(p,cc));
  x.fillStyle=fg;x.fillRect(fx,0,fw,h);x.strokeStyle='rgba(120,120,140,.45)';x.lineWidth=1;for(let y=0;y<h;y+=46){x.font=`900 22px ${FONT}`;x.fillStyle='rgba(140,140,160,.55)';x.fillText(String(v),fx+4,y+30);x.beginPath();x.arc(fx+fw/2,y+40,8,0,7);x.stroke()}
 }else{
  // bagside: oldtidsfund (Solvognen på 1000) i graveret stil
  rosette(x,w*.78,h*.5,h*.28,S,36,.7);
  x.save();x.strokeStyle=rgb(S.dark,.85);x.fillStyle=rgb(S.dark,.18);x.lineWidth=1.4;const cx=w*.42,cy=h*.5;
  if(S.back==='sol'){x.beginPath();x.arc(cx,cy,h*.25,0,7);x.fill();x.stroke();for(let k=1;k<6;k++){x.beginPath();x.arc(cx,cy,h*.25*(1-k*.16),0,7);x.stroke()}
   for(let a=0;a<6.28;a+=.25){x.beginPath();x.arc(cx+Math.cos(a)*h*.2,cy+Math.sin(a)*h*.2,h*.025,0,7);x.stroke()}
   // hest
   x.beginPath();x.moveTo(cx-h*.62,cy+h*.12);x.bezierCurveTo(cx-h*.6,cy-h*.12,cx-h*.4,cy-h*.12,cx-h*.33,cy-h*.02);x.lineTo(cx-h*.33,cy+h*.12);x.moveTo(cx-h*.62,cy-h*.04);x.lineTo(cx-h*.72,cy-h*.18);x.lineTo(cx-h*.66,cy-h*.2);x.stroke();
   for(const lx of [-.6,-.52,-.42,-.35]){x.beginPath();x.moveTo(cx+h*lx,cy+h*.1);x.lineTo(cx+h*lx,cy+h*.3);x.stroke()}}
  else{for(let k=0;k<5;k++){x.beginPath();for(let i=0;i<=300;i++){const a=i/300*Math.PI*6,rr=4+a*h*.012*(1+k*.15);const X=cx+Math.cos(a+k*1.25)*rr,Y=cy+Math.sin(a+k*1.25)*rr;i?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke()}}
  x.restore();
  x.fillStyle=rgb(S.dark,.9);x.font=`900 ${h*.24}px ${FONT}`;x.fillText(String(v),w*.04,h*.28);x.font=`700 ${h*.05}px ${FONT}`;x.fillText('DANMARKS NATIONALBANK',w*.04,h*.9);
 }
 microBorder(x,w,h,rgb(S.dark,.45),'DANMARKSNATIONALBANK');
 // slid: fold i midten, snavs, mørkere kant
 crease(x,w,h,w*(.48+r()*.06),true,.07);paperGrain(x,w,h,seed,.6);
 x.strokeStyle='rgba(60,40,30,.25)';x.lineWidth=5;x.strokeRect(0,0,w,h);return c}
// metalness/roughness-kort (G = ruhed, B = metal): papir mat, folie blank metal
export function noteMR(v){const S=NOTES[v],c=mk(256,Math.round(256*S.h/S.w)),x=c.getContext('2d');x.fillStyle='rgb(0,205,0)';x.fillRect(0,0,c.width,c.height);x.fillStyle='rgb(0,70,255)';x.fillRect(c.width*.255,0,c.width*.055,c.height);return c}

// ---------------- INDBETALINGSKORT (FI-kort 71) ----------------
export function indbetalingskort(o={}){const w=1400,h=700,c=mk(w,h),x=c.getContext('2d');x.fillStyle='#f5f2e8';x.fillRect(0,0,w,h);
 const firma=o.firma||'Vand & Varme A/S',belob=o.belob||'2.418',ore=o.ore||'50',kunde=o.kunde||'86213451',ocr=o.ocr||'000004418930527';
 const L='#2a2a2a';x.strokeStyle=L;x.fillStyle=L;x.lineWidth=1.6;
 // kvittering (venstre)
 x.font=`700 22px ${FONT}`;x.fillText('KVITTERING',24,44);x.font=`400 15px ${FONT}`;x.fillText('Betalingsdato',24,120);x.fillText('Beløb',24,200);x.fillText('Betalt til',24,280);
 x.font=`500 20px ${FONT}`;x.fillText(firma,24,310);x.fillText(kunde,24,338);
 for(const y of [140,220]){x.beginPath();x.moveTo(24,y+18);x.lineTo(330,y+18);x.stroke()}
 x.setLineDash([6,6]);x.beginPath();x.moveTo(360,0);x.lineTo(360,h);x.stroke();x.setLineDash([]);
 // hoved
 x.fillStyle='#111';x.fillRect(w-460,22,436,46);x.fillStyle='#fff';x.font=`800 26px ${FONT}`;x.fillText('INDBETALINGSKORT',w-440,55);
 x.fillStyle=L;x.font=`400 15px ${FONT}`;x.fillText('Kan betales i pengeinstitut og på posthuse',w-460,92);
 x.font=`400 14px ${FONT}`;x.fillText('Betales til',390,44);x.strokeRect(388,54,520,170);x.font=`700 26px ${FONT}`;x.fillText(firma,404,96);x.font=`400 20px ${FONT}`;x.fillText('Kundenr. '+kunde,404,130);x.fillText('Postboks 117, 2300 København S',404,160);
 x.font=`400 14px ${FONT}`;x.fillText('Indbetaler',390,256);x.strokeRect(388,266,520,150);
 x.strokeStyle='rgba(42,42,42,.3)';for(let i=0;i<4;i++){x.beginPath();x.moveTo(404,300+i*30);x.lineTo(880,300+i*30);x.stroke()}x.strokeStyle=L;
 // beløbsfelter
 x.font=`400 14px ${FONT}`;x.fillText('Kroner',940,250);x.fillText('Øre',1240,250);x.strokeRect(938,258,290,64);x.strokeRect(1238,258,120,64);
 x.font=`600 40px ${MONO}`;x.textAlign='right';x.fillText(belob,1215,304);x.fillText(ore,1345,304);x.textAlign='left';
 x.font=`400 14px ${FONT}`;x.fillText('Betalingsdato',940,370);x.beginPath();x.moveTo(940,400);x.lineTo(1358,400);x.stroke();x.fillText('Underskrift ved overførsel fra konto',940,450);x.beginPath();x.moveTo(940,486);x.lineTo(1358,486);x.stroke();
 // OCR-linje
 x.fillStyle='#fff';x.fillRect(370,560,w-370,140);x.fillStyle='#111';x.font=`500 34px ${MONO}`;x.fillText(`+71<   ${ocr}   +${kunde}<`,400,632);
 x.font=`400 13px ${FONT}`;x.fillStyle='#555';x.fillText('Til maskinel aflæsning – undgå at skrive i dette felt',400,592);
 paperGrain(x,w,h,o.seed||3,.8);crease(x,w,h,h*.48,false,.05);return c}

// ---------------- RYKKER (A4-brev, foldet i tre) ----------------
export function rykker(o={}){const w=1240,h=1754,c=mk(w,h),x=c.getContext('2d');x.fillStyle='#fbfaf6';x.fillRect(0,0,w,h);
 const n=o.n||1,belob=o.belob||'2.418,50',gebyr='100,00',ialt=o.ialt||'2.518,50',firma=o.firma||'VAND & VARME A/S';
 // logo
 x.fillStyle='#1d5fa8';x.beginPath();x.moveTo(120,90);x.bezierCurveTo(150,140,170,165,170,190);x.arc(120,190,50,0,Math.PI);x.bezierCurveTo(70,165,90,140,120,90);x.fill();
 x.font=`800 44px ${FONT}`;x.fillText(firma,200,175);x.font=`400 22px ${FONT}`;x.fillStyle='#555';x.fillText('Postboks 117 · 2300 København S · CVR 31 22 45 18',200,210);
 x.fillStyle='#222';x.font=`400 26px ${FONT}`;['Fam. Hansen','Blokken 14, st. tv.','2650 Hvidovre'].forEach((l,i)=>x.fillText(l,120,330+i*36));
 x.textAlign='right';x.fillText('København, '+(o.dato||'2. december 2026'),w-120,330);x.textAlign='left';
 // RYKKER
 x.fillStyle='#d1121f';x.font=`900 120px ${FONT}`;x.fillText('RYKKER',120,580);
 x.fillStyle='#111';x.font=`700 34px ${FONT}`;x.fillText(n===3?'3. rykker – varsel om inkasso':n+'. rykker for manglende betaling',120,640);
 x.font=`400 25px ${FONT}`;x.fillStyle='#333';
 ['Vi har endnu ikke modtaget betaling for nedenstående faktura. Vi beder','dig betale det fulde beløb hurtigst muligt og senest den angivne dato.','Har du allerede betalt, kan du se bort fra denne rykker.'].forEach((l,i)=>x.fillText(l,120,710+i*38));
 // tabel
 const ty=860;x.fillStyle='#eee9e0';x.fillRect(120,ty,w-240,56);x.fillStyle='#111';x.font=`700 24px ${FONT}`;x.fillText('Faktura nr.',140,ty+37);x.fillText('Forfaldsdato',420,ty+37);x.textAlign='right';x.fillText('Beløb',w-140,ty+37);x.textAlign='left';
 x.font=`400 26px ${FONT}`;const rows=[['204118','15.11.2026',belob+' kr.'],['Rykkergebyr','',gebyr+' kr.']];if(n>1)rows.push(['Rykkergebyr (2.)','','100,00 kr.']);if(n>2)rows.push(['Rykkergebyr (3.)','','100,00 kr.']);
 rows.forEach((r_,i)=>{const y=ty+100+i*48;x.fillText(r_[0],140,y);x.fillText(r_[1],420,y);x.textAlign='right';x.fillText(r_[2],w-140,y);x.textAlign='left'});
 const ey=ty+100+rows.length*48;x.fillRect(120,ey-14,w-240,3);x.font=`800 34px ${FONT}`;x.fillText('I alt at betale',140,ey+40);x.textAlign='right';x.fillStyle='#d1121f';x.fillText(ialt+' kr.',w-140,ey+40);x.textAlign='left';
 x.fillStyle='#111';x.font=`700 28px ${FONT}`;x.fillText('Betal senest '+(o.senest||'16.12.2026'),120,ey+120);
 x.font=`400 22px ${FONT}`;x.fillStyle='#444';['Betal med indbetalingskortet nederst eller via netbank: +71< 000004418930527 +86213451<','Ved manglende betaling sendes sagen til inkasso, hvilket medfører yderligere omkostninger.'].forEach((l,i)=>x.fillText(l,120,ey+180+i*34));
 x.fillStyle='#888';x.font=`400 19px ${FONT}`;x.fillText(firma+' · Kundeservice 70 20 30 40 · Hverdage 8–16',120,h-80);
 paperGrain(x,w,h,(o.seed||5)+n,.7);crease(x,w,h,h/3,false,.09);crease(x,w,h,h*2/3,false,.09);return c}

// ---------------- LØNSEDDEL ----------------
export function loenseddel(o={}){const w=1240,h=1100,c=mk(w,h),x=c.getContext('2d');x.fillStyle='#fdfdfb';x.fillRect(0,0,w,h);
 x.fillStyle='#111';x.font=`900 58px ${FONT}`;x.fillText('LØNSEDDEL',90,130);x.font=`400 24px ${FONT}`;x.fillStyle='#444';x.fillText('Rengøring Øst ApS · CVR 38 71 20 55',90,175);
 x.textAlign='right';x.fillText('Periode: 01.11.2026 – 30.11.2026',w-90,130);x.fillText('Udbetalt: 30.11.2026',w-90,170);x.textAlign='left';
 const rows=[['Timeløn','152,00 t × 142,50','21.660,00'],['Aftentillæg','38,00 t × 31,20','1.185,60'],['AM-bidrag 8 %','','-1.827,65'],['ATP','','-99,00'],['A-skat 37 %','','-6.025,68']];
 x.fillStyle='#eef1f4';x.fillRect(90,240,w-180,56);x.fillStyle='#111';x.font=`700 24px ${FONT}`;x.fillText('Tekst',110,277);x.fillText('Grundlag',520,277);x.textAlign='right';x.fillText('Beløb',w-110,277);x.textAlign='left';
 x.font=`400 26px ${FONT}`;rows.forEach((r_,i)=>{const y=350+i*54;x.fillText(r_[0],110,y);x.fillText(r_[1],520,y);x.textAlign='right';x.fillText(r_[2],w-110,y);x.textAlign='left'});
 x.fillRect(90,640,w-180,3);x.font=`800 36px ${FONT}`;x.fillText('Til udbetaling',110,705);x.textAlign='right';x.fillText('14.893,27 kr.',w-110,705);x.textAlign='left';
 x.font=`400 20px ${FONT}`;x.fillStyle='#777';x.fillText('Feriepenge optjent: 2,08 dage · Saldo: 18,72 dage',110,790);
 paperGrain(x,w,h,9,.7);return c}

// ---------------- STEMPEL "BETALT" (transparent) ----------------
export function stempel(txt='BETALT',seed=2){const w=700,h=300,c=mk(w,h),x=c.getContext('2d'),r=R(seed);x.strokeStyle='rgba(196,18,30,.92)';x.fillStyle='rgba(196,18,30,.92)';
 x.lineWidth=14;x.strokeRect(20,20,w-40,h-40);x.lineWidth=5;x.strokeRect(42,42,w-84,h-84);x.font=`900 150px ${FONT}`;x.textAlign='center';x.fillText(txt,w/2,h/2+54);
 x.font=`700 26px ${FONT}`;x.fillText('· 18.12.2026 ·',w/2,h-56);
 // gummi-stempel: huller i blækket
 x.globalCompositeOperation='destination-out';for(let i=0;i<700;i++){x.fillStyle=`rgba(0,0,0,${.2+r()*.5})`;x.beginPath();x.arc(r()*w,r()*h,.6+r()*2.2,0,7);x.fill()}
 x.globalAlpha=.22;x.drawImage(noise(w,h,9,seed,.3),0,0);return c}

// ---------------- SKILTE ----------------
// Netto: gul boks, sort skotsk terrier + "netto" i sort, fede små bogstaver
export function scottie(x,X,Y,s,col='#111'){x.save();x.translate(X,Y);x.scale(s,s);x.fillStyle=col;x.beginPath();
 const P=[[14,30],[9,6],[13,5],[18,28],[38,29],[58,27],[62,19],[63,4],[68,14],[71,3],[75,15],[80,17],[96,22],[99,26],[97,30],[96,37],[93,42],[88,45],[84,42],[82,48],[83,63],[86,68],[75,68],[75,58],
  [70,60],[66,57],[62,60],[58,57],[54,60],[50,57],[46,60],[42,57],[37,59],[36,66],[38,68],[27,68],[25,57],[16,49],[13,38]];
 P.forEach(([a,b],i)=>i?x.lineTo(a,b):x.moveTo(a,b));x.closePath();x.fill();x.restore()}
export function nettoSign(){const w=1536,h=512,c=mk(w,h),x=c.getContext('2d');const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#ffe733');g.addColorStop(.5,'#ffd800');g.addColorStop(1,'#f5c800');
 x.fillStyle=g;x.fillRect(0,0,w,h);scottie(x,90,70,4.6);x.fillStyle='#111';x.strokeStyle='#111';x.lineJoin='round';x.lineWidth=26;x.font=`900 330px ${FONT}`;x.textBaseline='alphabetic';
 x.strokeText('netto',590,385);x.fillText('netto',590,385);
 const s=x.createLinearGradient(0,0,0,h);s.addColorStop(0,'rgba(255,255,255,.25)');s.addColorStop(.3,'rgba(255,255,255,0)');x.fillStyle=s;x.fillRect(0,0,w,h);return c}
// Lidl: blå firkant, gul cirkel med rød kant, LIDL i blå (i'et med rød prik)
export function lidlSign(){const s=1024,c=mk(s,s),x=c.getContext('2d');x.fillStyle='#0050aa';x.fillRect(0,0,s,s);x.fillStyle='#fff000';x.beginPath();x.arc(s/2,s/2,s*.43,0,7);x.fill();
 x.strokeStyle='#e60a14';x.lineWidth=s*.022;x.beginPath();x.arc(s/2,s/2,s*.43-s*.011,0,7);x.stroke();
 x.fillStyle='#0050aa';x.font=`900 ${s*.3}px ${FONT}`;x.textBaseline='alphabetic';const parts=['L','ı','D','L'];let tw=0;const ws=parts.map(p=>{const m=x.measureText(p).width;tw+=m;return m});tw+=s*.012*3;
 let X=s/2-tw/2;const Y=s*.61;parts.forEach((p,i)=>{x.fillText(p,X,Y);if(i===1){x.fillStyle='#e60a14';x.beginPath();x.arc(X+ws[i]/2,Y-s*.25,s*.032,0,7);x.fill();x.fillStyle='#0050aa'}X+=ws[i]+s*.012});return c}
// prisskilt på tankstationens pylon (LED-cifre)
export function prisSkilt(){const w=512,h=900,c=mk(w,h),x=c.getContext('2d');x.fillStyle='#16191d';x.fillRect(0,0,w,h);x.fillStyle='#f2f2f2';x.fillRect(0,0,w,200);
 x.fillStyle='#1b7a3d';x.font=`900 90px ${FONT}`;x.textAlign='center';x.fillText('TANK',w/2,135);x.textAlign='left';
 const row=(y,lab,badge,col,val)=>{x.fillStyle=col;x.fillRect(24,y,226,70);x.fillStyle='#fff';x.font=`800 30px ${FONT}`;x.fillText(lab,36,y+40);x.font=`700 20px ${FONT}`;x.fillText(badge,36,y+63);
  seg7(x,val,262,y-6,40,84,'#ff3b2f','#2a1414')};
 row(260,'Blyfri 95','E10','#1d8f4a','13,49');row(420,'Diesel','B7','#222','12,89');row(580,'Blyfri 98','E5','#1d8f4a','14,29');
 x.fillStyle='#999';x.font=`500 26px ${FONT}`;x.fillText('kr./liter · Åben 24/7',40,820);return c}
// butiksvindue: lyst supermarked set gennem glas, i ét-punkts-perspektiv (gange, hylder, loftslys, tilbudsskilte)
export function butik(seed=4,warm=true){const w=1024,h=512,c=mk(w,h),x=c.getContext('2d'),r=R(seed);const vx=w*(.45+r()*.1),vy=h*.46;
 x.fillStyle=warm?'#efe6d6':'#e6ecf0';x.fillRect(0,0,w,vy);const fg=x.createLinearGradient(0,vy,0,h);fg.addColorStop(0,warm?'#b9ad9a':'#aab3ba');fg.addColorStop(1,warm?'#d9cfbf':'#cfd6db');x.fillStyle=fg;x.fillRect(0,vy,w,h-vy);
 const P=(X,Y,s)=>[vx+(X-vx)*s,vy+(Y-vy)*s];// s=1 nær, s->0 langt væk
 for(let i=0;i<9;i++){const s=1/(1+i*.55);for(const X of [w*.12,w*.5,w*.88]){const a=P(X-60,-8,s),b=P(X+60,-8,s),d=P(X+60,10,s*.92),e=P(X-60,10,s*.92);x.fillStyle='#fffdf6';x.beginPath();x.moveTo(...a);x.lineTo(...b);x.lineTo(...d);x.lineTo(...e);x.fill()}}
 for(const side of [-1,1]){const X0=side<0?-w*.05:w*1.05;for(let row=0;row<7;row++){const y0=h*.1+row*h*.12,y1=y0+h*.095;
   for(let i=0;i<140;i++){const s0=1/(1+i*.05),s1=1/(1+(i+1)*.05);const a=P(X0,y0,s0),b=P(X0,y1,s0),d=P(X0,y1,s1),e=P(X0,y0,s1);const hue=Math.floor(r()*360);
    x.fillStyle=r()<.15?'#6a6a6a':`hsl(${hue},${8+r()*20}%,${55+r()*30}%)`;x.beginPath();x.moveTo(...a);x.lineTo(...b);x.lineTo(...d);x.lineTo(...e);x.fill()}
   const a=P(X0,y1,1),b=P(X0,y1,.08);x.strokeStyle='#9aa0a6';x.lineWidth=5;x.beginPath();x.moveTo(...a);x.lineTo(...b);x.stroke()}}
 for(let i=0;i<4;i++){const s=1/(1+i*.8+.6),X=vx+(r()-.5)*140,[px,py]=P(X,h*.8,s);const bw=150*s,bh=170*s;x.fillStyle=`hsl(${r()*360},30%,55%)`;x.fillRect(px-bw/2,py-bh,bw,bh);x.fillStyle='#ffd800';x.fillRect(px-bw/2,py-bh-40*s,bw,36*s);x.fillStyle='#c8102e';x.font=`900 ${26*s}px ${FONT}`;x.textAlign='center';x.fillText('TILBUD',px,py-bh-12*s)}
 x.textAlign='left';for(let i=0;i<3;i++){const s=1/(1+i*1.1+.3),X=vx+(r()-.5)*300,[px,py]=P(X,h*.98,s);x.fillStyle='rgba(35,35,40,.9)';x.fillRect(px-14*s,py-150*s,28*s,150*s);x.beginPath();x.arc(px,py-165*s,15*s,0,7);x.fill()}
 x.filter='blur(3px)';x.drawImage(c,0,0);x.filter='none';
 x.globalCompositeOperation='screen';for(let i=0;i<3;i++){const g=x.createLinearGradient(i*380,0,i*380+260,h);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.5,'rgba(255,255,255,.12)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h)}x.globalCompositeOperation='source-over';return c}

// ---------------- 7-SEGMENT (pumpe-display og prisskilt) ----------------
const SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg','-':'g',' ':''};
function segPoly(x,X,Y,w,h,s,t){const k=t*.5,sk=.12,P=(px,py)=>[X+px+(h-py)*sk,Y+py];let q;
 if(s==='a')q=[[k,0],[w-k,0],[w-k*2,t],[k*2,t]];else if(s==='d')q=[[k*2,h-t],[w-k*2,h-t],[w-k,h],[k,h]];else if(s==='g')q=[[k,h/2],[k*2,h/2-t/2],[w-k*2,h/2-t/2],[w-k,h/2],[w-k*2,h/2+t/2],[k*2,h/2+t/2]];
 else{const left=(s==='f'||s==='e'),top=(s==='f'||s==='b');const x0=left?0:w-t,y0=top?k:h/2+k*.4,y1=top?h/2-k*.4:h-k;q=[[x0+t/2,y0],[x0+t,y0+k],[x0+t,y1-k],[x0+t/2,y1],[x0,y1-k],[x0,y0+k]]}
 x.beginPath();q.forEach(([a,b],i)=>{const p=P(a,b);i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1])});x.closePath();x.fill()}
// str: fx "  50,00"; ghost = slukkede segmenter (8-tal) som på rigtige displays
export function seg7(x,str,X,Y,dw,dh,on='#eaf6ff',ghost='#1d2226',glow=true){const t=dw*.17,gap=dw*.38;let cx=X;
 for(const ch of str){if(ch===','||ch==='.'){x.fillStyle=on;x.beginPath();x.arc(cx-gap*.45,Y+dh-t*.5,t*.55,0,7);x.fill();continue}
  x.fillStyle=ghost;for(const s of 'abcdefg')segPoly(x,cx,Y,dw,dh,s,t);
  if(glow){x.shadowColor=on;x.shadowBlur=dw*.35}x.fillStyle=on;for(const s of (SEG[ch]||''))segPoly(x,cx,Y,dw,dh,s,t);x.shadowBlur=0;cx+=dw+gap}}
export function pumpDisplay(c,kr,liter,pris,mode='normal'){const x=c.getContext('2d'),w=c.width,h=c.height;x.fillStyle='#0b0d0f';x.fillRect(0,0,w,h);
 const fmt=(v,n)=>{let s=v.toFixed(2).replace('.',',');while(s.replace(',','').length<n)s=' '+s;return s};
 const k=mode==='test'?'8888,88':fmt(kr,6),l=mode==='test'?'8888,88':fmt(liter,6),p=mode==='test'?'88,88':fmt(pris,4);
 const row=(s,y,dw,dh,lab)=>{const n=s.replace(',','').length;const X=w*.9-(n*(dw+dw*.38))-w*.13;seg7(x,s,X,y,dw,dh);x.fillStyle='#e9eef2';x.font=`700 ${dh*.26}px ${FONT}`;x.fillText(lab,w*.8,y+dh*.95)};
 row(k,h*.06,w*.075,h*.24,'KR');x.fillStyle='#2a2f34';x.fillRect(w*.06,h*.37,w*.88,3);row(l,h*.42,w*.06,h*.19,'LITER');x.fillStyle='#2a2f34';x.fillRect(w*.06,h*.68,w*.88,3);row(p,h*.73,w*.045,h*.15,'KR/LITER');}

// ---------------- MATERIALER ----------------
export function beton(seed=7){const s=1024,c=mk(s,s),x=c.getContext('2d'),r=R(seed);x.fillStyle='#77797c';x.fillRect(0,0,s,s);
 [[s*.4,.35],[s*.1,.3],[s*.03,.22],[s*.008,.25]].forEach(([cell,a],i)=>{x.globalAlpha=a;x.globalCompositeOperation='overlay';x.drawImage(noise(s,s,cell,seed+i),0,0)});x.globalAlpha=1;x.globalCompositeOperation='source-over';
 for(let i=0;i<9;i++){const g=x.createRadialGradient(0,0,0,0,0,40+r()*90);g.addColorStop(0,'rgba(20,18,16,.35)');g.addColorStop(1,'rgba(20,18,16,0)');x.save();x.translate(r()*s,r()*s);x.scale(1,.5+r());x.fillStyle=g;x.fillRect(-140,-140,280,280);x.restore()}
 x.strokeStyle='rgba(30,30,30,.45)';x.lineWidth=1.2;for(let i=0;i<6;i++){let X=r()*s,Y=r()*s;x.beginPath();x.moveTo(X,Y);for(let k=0;k<12;k++){X+=(r()-.5)*40;Y+=(r()-.3)*30;x.lineTo(X,Y)}x.stroke()}
 x.strokeStyle='rgba(25,25,25,.5)';x.lineWidth=3;x.beginPath();x.moveTo(0,s/2);x.lineTo(s,s/2);x.moveTo(s/2,0);x.lineTo(s/2,s);x.stroke();
 speck(x,s,s,4000,seed,a=>a<.5?`rgba(0,0,0,${a*.3})`:`rgba(255,255,255,${(a-.5)*.25})`,1.2);return c}
export function asfalt(seed=8){const s=1024,c=mk(s,s),x=c.getContext('2d');x.fillStyle='#3b3d40';x.fillRect(0,0,s,s);
 [[s*.3,.3],[s*.05,.25],[s*.006,.5]].forEach(([cell,a],i)=>{x.globalAlpha=a;x.globalCompositeOperation='overlay';x.drawImage(noise(s,s,cell,seed+i,.2),0,0)});x.globalAlpha=1;x.globalCompositeOperation='source-over';
 speck(x,s,s,14000,seed,a=>a<.6?`rgba(0,0,0,${a*.5})`:`rgba(220,220,220,${(a-.6)*.6})`,1.1);return c}
export function trae(seed=11){const w=1024,h=1024,c=mk(w,h),x=c.getContext('2d'),r=R(seed);const pl=4;
 for(let p=0;p<pl;p++){const X0=p*w/pl,col=[[112,74,48],[98,64,40],[120,82,54],[104,70,46]][p];x.fillStyle=rgb(col);x.fillRect(X0,0,w/pl,h);
  for(let i=0;i<140;i++){const xx=X0+r()*w/pl,a=.05+r()*.12,wv=2+r()*6,f=.004+r()*.01,ph=r()*6;x.strokeStyle=r()<.6?`rgba(50,28,14,${a})`:`rgba(190,140,95,${a*.7})`;x.lineWidth=.6+r()*1.8;x.beginPath();
   for(let y=0;y<=h;y+=8){const X=xx+Math.sin(y*f+ph)*wv+Math.sin(y*.0013+p)*14;y?x.lineTo(X,y):x.moveTo(X,y)}x.stroke()}
  if(r()<.8){const ky=r()*h,kx=X0+w/pl*(.3+r()*.4);for(let k=8;k>0;k--){x.strokeStyle=`rgba(60,34,18,${.12+k*.03})`;x.lineWidth=1.4;x.beginPath();x.ellipse(kx,ky,k*3.2,k*9,0,0,7);x.stroke()}}
  x.fillStyle='rgba(20,10,4,.6)';x.fillRect(X0,0,3,h)}
 x.globalCompositeOperation='overlay';x.globalAlpha=.3;x.drawImage(noise(w,h,w*.1,seed),0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';
 // ringe efter kaffekopper og slid
 for(let i=0;i<3;i++){x.strokeStyle='rgba(40,22,10,.18)';x.lineWidth=5;x.beginPath();x.arc(r()*w,r()*h,46,0,6);x.stroke()}return c}
export function tapet(){const s=512,c=mk(s,s),x=c.getContext('2d');x.fillStyle='#2f3834';x.fillRect(0,0,s,s);x.strokeStyle='rgba(255,255,255,.05)';x.lineWidth=2;
 for(let X=0;X<s;X+=32){x.beginPath();x.moveTo(X,0);x.lineTo(X,s);x.stroke()}for(let y=16;y<s;y+=64)for(let X=16;X<s;X+=32){x.fillStyle='rgba(255,255,255,.04)';x.beginPath();x.arc(X,y+(X/32%2)*32,5,0,7);x.fill()}
 x.globalCompositeOperation='overlay';x.globalAlpha=.25;x.drawImage(noise(s,s,60,3),0,0);return c}
export function urskive(){const s=1024,c=mk(s,s),x=c.getContext('2d');x.fillStyle='#f6f5f1';x.beginPath();x.arc(s/2,s/2,s/2,0,7);x.fill();x.fillStyle='#111';x.textAlign='center';x.textBaseline='middle';
 for(let i=0;i<60;i++){const a=i/60*Math.PI*2,big=i%5==0;x.save();x.translate(s/2,s/2);x.rotate(a);x.fillRect(-(big?6:2.5),-s*.47,big?12:5,big?46:22);x.restore()}
 x.font=`600 92px ${FONT}`;for(let i=1;i<=12;i++){const a=i/12*Math.PI*2;x.fillText(String(i),s/2+Math.sin(a)*s*.35,s/2-Math.cos(a)*s*.35)}x.font=`500 26px ${FONT}`;x.fillStyle='#666';x.fillText('QUARTZ',s/2,s*.68);return c}
// rapperens foto: brugerens billede (img) i s/h med kontrast, ellers en anonym silhuet i modlys (pladsholder)
export function portraet(img){const w=900,h=1100,c=mk(w,h),x=c.getContext('2d');
 if(img){const sc=Math.max(w/img.width,h/img.height);x.filter='grayscale(1) contrast(1.25) brightness(.92)';x.drawImage(img,(w-img.width*sc)/2,(h-img.height*sc)/2,img.width*sc,img.height*sc);x.filter='none'}
 else{const g=x.createRadialGradient(w*.66,h*.3,20,w*.6,h*.35,w*.85);g.addColorStop(0,'#d9d9d9');g.addColorStop(.35,'#7a7a7a');g.addColorStop(1,'#101010');x.fillStyle=g;x.fillRect(0,0,w,h);
  // røg-dis
  x.globalAlpha=.35;x.globalCompositeOperation='screen';x.drawImage(noise(w,h,120,5,.6),0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;
  const head=new Path2D();head.moveTo(w*.18,h);head.bezierCurveTo(w*.16,h*.82,w*.26,h*.74,w*.38,h*.7);head.bezierCurveTo(w*.36,h*.62,w*.33,h*.55,w*.34,h*.46);
  head.bezierCurveTo(w*.31,h*.45,w*.3,h*.41,w*.33,h*.4);head.bezierCurveTo(w*.34,h*.27,w*.42,h*.2,w*.52,h*.2);head.bezierCurveTo(w*.6,h*.2,w*.66,h*.24,w*.69,h*.3);
  head.lineTo(w*.83,h*.335);head.bezierCurveTo(w*.85,h*.35,w*.82,h*.365,w*.7,h*.36);head.bezierCurveTo(w*.71,h*.45,w*.69,h*.55,w*.64,h*.62);head.bezierCurveTo(w*.63,h*.66,w*.64,h*.69,w*.7,h*.71);
  head.bezierCurveTo(w*.86,h*.76,w*.92,h*.86,w*.94,h);head.closePath();
  x.save();x.shadowColor='rgba(255,255,255,.9)';x.shadowBlur=26;x.shadowOffsetX=10;x.shadowOffsetY=-6;x.fillStyle='#0c0c0c';x.fill(head);x.restore();
  x.save();x.clip(head);const rim=x.createLinearGradient(w*.75,0,w*.55,0);rim.addColorStop(0,'rgba(255,255,255,.55)');rim.addColorStop(.25,'rgba(255,255,255,0)');x.fillStyle=rim;x.fillRect(0,0,w,h);x.restore()}
 const v=x.createRadialGradient(w/2,h/2,w*.3,w/2,h/2,w*.8);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.6)');x.fillStyle=v;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='overlay';x.globalAlpha=.4;x.drawImage(noise(w,h,1.4,9,.2),0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';return c}
// mønt-relief (bumpMap): 5 kr med hul, 20 kr med portræt-silhuet
export function moentBump(type){const s=512,c=mk(s,s),x=c.getContext('2d');x.fillStyle='#808080';x.fillRect(0,0,s,s);x.translate(s/2,s/2);
 x.strokeStyle='#d8d8d8';x.lineWidth=10;x.beginPath();x.arc(0,0,s*.46,0,7);x.stroke();x.fillStyle='#c8c8c8';x.font=`800 34px ${FONT}`;x.textAlign='center';
 const txt=type===5?'DANMARK · 5 KRONER · ':'DANMARK · 20 KRONER · ';for(let i=0;i<txt.length;i++){x.save();x.rotate(i/txt.length*Math.PI*2);x.fillText(txt[i],0,-s*.36);x.restore()}
 if(type===5){for(let i=0;i<12;i++){x.save();x.rotate(i/12*Math.PI*2);x.beginPath();x.arc(0,-s*.22,14,0,7);x.fill();x.restore()}}
 else{x.fillStyle='#bdbdbd';x.beginPath();x.ellipse(-10,-20,s*.15,s*.19,.2,0,7);x.fill();x.fillRect(-60,40,150,80);x.font=`900 90px ${FONT}`;x.fillStyle='#d0d0d0';x.fillText('20',s*.2,s*.2)}
 x.filter='blur(2px)';x.drawImage(c,-s/2,-s/2);return c}
