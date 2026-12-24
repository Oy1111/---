// scener.js – hvad der sker på ruden linje for linje: fotoet udenfor, fingertegninger, håndfladeaftørringer, ånde, rimfrost, telefon.
// Alle tider er videotid (sek). Koordinater er skærm/rude (1080×1920).

// ---------- fotos udenfor (ægte fotos, Open Images CC BY 2.0) ----------
// [navn, t0, t1, fx, fy, zoom0, zoom1] – fx/fy = fokuspunkt i billedet (0..1), zoom ganges på "cover"
const SHOTS=[
 ['tivoli',-1,3.0,.56,.45,1.05,1.12],
 ['spoegelse',3.0,5.2,.5,.2,1.25,1.36,{dy:230}],
 ['bryggen',5.2,7.15,.2,.42,1.0,1.06],
 ['ryggen',7.15,11.85,.5,.58,1.0,1.1],
 ['ito',11.85,13.85,.6,.55,1.0,1.08],
 ['krone',13.85,16.2,.5,.36,.58,.62,{dy:-30,br:.8,free:1}],
 ['baenk',16.2,19.5,.6,.55,1.0,1.1],
 ['gade',19.5,21.75,.5,.5,1.02,1.08],
 ['knude',21.75,22.6,.5,.5,1.0,1.05],
 ['gade',22.6,27.2,.55,.5,1.08,1.2],
 ['termometer',27.2,29.3,.53,.5,1.0,1.06],
 ['jakke',29.3,31.45,.5,.55,1.0,1.05],
 ['nat',31.45,33.7,.62,.6,1.0,1.08],
 ['alene',33.7,36.15,.55,.6,1.0,1.08,{br:1.7}],
 ['doer',36.15,38.1,.5,.6,1.0,1.08,{br:1.25}],
 ['noegle',38.1,40.3,.62,.58,1.0,1.08],
 ['strand',40.3,42.45,.55,.45,1.0,1.06],
 ['tivoli',42.45,44.9,.56,.45,1.0,1.08],
 ['lyskaede',44.9,46.8,.5,.5,1.0,1.08],
 ['folk',46.8,48.95,.5,.6,1.0,1.08],
 ['hytter',48.95,51.15,.55,.62,1.0,1.08],
 ['ringe',51.15,54.1,.5,.56,.4,.43,{dy:-60,free:1}],
 ['tivoli',54.1,99,.56,.45,1.05,1.12]];
// tivoli i slutningen skal stå præcis som i frame 0: samme zoom-forløb regnet fra TOTAL
const XF=.2;
function shotAt(t){const out=[];for(const s of SHOTS){const [n,t0,t1]=s;if(t<t0-XF||t>t1+XF)continue;let a=1;if(t<t0+XF&&t0>0)a=lin(t,t0-XF,t0+XF);out.push([s,a])}return out}
function drawShots(X,t){for(const [s,a] of shotAt(t)){const [n,t0,t1,fx,fy,z0,z1,o]=s,im=IMG[n];
  let u;if(n==='tivoli'&&t0<0)u=(t+ (TOTAL-54.1))/(3.0+TOTAL-54.1);else if(n==='tivoli'&&t0>54)u=(t-54.1)/(3.0+TOTAL-54.1);else u=lin(t,t0,t1);
  const z=lerp(z0,z1,cl(u))*Math.max(W/im.width,H/im.height),vw=W/z,vh=H/z;
  let cx=fx*im.width,cy=fy*im.height;if(!o?.free){cx=cl(cx,vw/2,im.width-vw/2);cy=cl(cy,vh/2,im.height-vh/2)}
  X.globalAlpha=a;if(o?.br)X.filter=`brightness(${o.br})`;X.drawImage(im,cx-vw/2,cy-vh/2,vw,vh,o?.dx||0,o?.dy||0,W,H);X.filter='none'}X.globalAlpha=1}

// ---------- former (fingertegninger) ----------
const P=(...a)=>a;
function circ(cx,cy,rx,ry=rx,a0=-PI/2,sweep=TAU,n=56){const o=[];for(let i=0;i<=n;i++){const a=a0+sweep*i/n;o.push([cx+Math.cos(a)*rx,cy+Math.sin(a)*ry])}return o}
function wob(pts,amp,seed){const r=R(seed);return pts.map(([x,y])=>[x+(r()-.5)*amp,y+(r()-.5)*amp])}
function heartPts(cx,cy,s,n=64){const o=[];for(let i=0;i<=n;i++){const a=PI+TAU*i/n;o.push([cx+s*16*Math.pow(Math.sin(a),3)/16,cy-s*(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a))/16])}return o}
function line(x0,y0,x1,y1,n=8){const o=[];for(let i=0;i<=n;i++)o.push([lerp(x0,x1,i/n),lerp(y0,y1,i/n)]);return o}
function poly(...p){return p}
function uturn(x,y,s,flip=1){// U-vending: ned, rundt, op, pilehoved
 const o=[];o.push([x,y-s*1.0]);o.push([x,y+s*.35]);for(let i=0;i<=20;i++){const a=PI-PI*i/20;o.push([x+flip*s*.45+flip*Math.cos(a)*s*.45*-1*-1,y+s*.35+Math.sin(a)*s*.45])}
 const tip=[x+flip*s*.9,y-s*.7];o.push([x+flip*s*.9,y+s*.35]);o.push(tip);
 return[o,[[tip[0]-flip*s*.3,tip[1]+s*.3],tip,[tip[0]+flip*s*.3,tip[1]+s*.3]]]}
function star4(cx,cy,s){return[line(cx-s,cy,cx+s,cy,4),line(cx,cy-s,cx,cy+s,4)]}
function stick(cx,cy,s){return[circ(cx,cy-s*.78,s*.2,s*.2,-PI/2,TAU,28),poly([cx,cy-s*.58],[cx,cy+s*.15]),poly([cx-s*.38,cy-s*.18],[cx,cy-s*.35],[cx+s*.38,cy-s*.18]),poly([cx-s*.3,cy+s*.75],[cx,cy+s*.15],[cx+s*.3,cy+s*.75])]}
function flake(cx,cy,s){const o=[];for(let k=0;k<6;k++){const a=-PI/2+k*PI/3,ex=cx+Math.cos(a)*s,ey=cy+Math.sin(a)*s;o.push(line(cx,cy,ex,ey,5));
  for(const q of [.55,.8]){const bx=cx+Math.cos(a)*s*q,by=cy+Math.sin(a)*s*q,l=s*(1.05-q)*.75;o.push(poly([bx+Math.cos(a+2.4)*l,by+Math.sin(a+2.4)*l],[bx,by],[bx+Math.cos(a-2.4)*l,by+Math.sin(a-2.4)*l]))}}return o}
function crown(cx,cy,w){const h=w*.55,b=cy+h*.5,t=cy-h*.5;return[poly([cx-w/2,b],[cx-w/2,t+h*.25],[cx-w*.28,cy-h*.05],[cx-w*.17,t],[cx,cy-h*.12],[cx+w*.17,t],[cx+w*.28,cy-h*.05],[cx+w/2,t+h*.25],[cx+w/2,b],[cx-w/2,b]),
 line(cx-w/2,b-h*.2,cx+w/2,b-h*.2,6),circ(cx-w*.17,t-w*.05,w*.04),circ(cx+w*.17,t-w*.05,w*.04),circ(cx,cy-h*.12-w*.07,w*.035)]}
function knot(cx,cy,s){const o=[];for(let i=0;i<=140;i++){const u=i/140*TAU*2.02;o.push([cx+s*(Math.sin(u)+2*Math.sin(2*u))/3,cy+s*(Math.cos(u)-2*Math.cos(2*u))/3])}return[o]}
function ghost(cx,cy,w,h){const o=[],r=w/2;for(let i=0;i<=24;i++){const a=PI+PI*i/24;o.push([cx+Math.cos(a)*r,cy-h*.5+r+Math.sin(a)*r])}
 o.push([cx+r,cy+h*.45]);for(let i=0;i<=36;i++){const q=i/36;o.push([cx+r-q*w,cy+h*.45+Math.sin(q*PI*4)*h*.06+h*.02])}o.push([cx-r,cy-h*.5+r]);return o}
function planePts(cx,cy,s){return[poly([cx-s,cy],[cx+s,cy-s*.45],[cx-s*.25,cy+s*.2],[cx-s,cy]),poly([cx-s*.25,cy+s*.2],[cx-s*.05,cy+s*.55],[cx+s,cy-s*.45])]}
function keyPts(cx,cy,s){return[circ(cx-s*.7,cy,s*.32),poly([cx-s*.38,cy],[cx+s*.9,cy]),poly([cx+s*.55,cy],[cx+s*.55,cy+s*.25]),poly([cx+s*.75,cy],[cx+s*.75,cy+s*.3]),poly([cx+s*.9,cy],[cx+s*.9,cy+s*.2])]}
function sunPts(cx,cy,r){const o=[circ(cx,cy,r)];for(let k=0;k<10;k++){const a=k*TAU/10;o.push(line(cx+Math.cos(a)*r*1.3,cy+Math.sin(a)*r*1.3,cx+Math.cos(a)*r*1.75,cy+Math.sin(a)*r*1.75,3))}return o}
function housePts(cx,cy,w){const h=w*.75;return[poly([cx-w/2,cy-h*.1],[cx-w/2,cy+h*.6],[cx+w/2,cy+h*.6],[cx+w/2,cy-h*.1]),poly([cx-w*.62,cy],[cx,cy-h*.6],[cx+w*.62,cy]),
 poly([cx-w*.12,cy+h*.6],[cx-w*.12,cy+h*.22],[cx+w*.1,cy+h*.22],[cx+w*.1,cy+h*.6]),poly([cx+w*.22,cy+h*.05],[cx+w*.4,cy+h*.05],[cx+w*.4,cy+h*.22],[cx+w*.22,cy+h*.22],[cx+w*.22,cy+h*.05])]}
function ringPts(cx,cy,s){return[circ(cx,cy,s,s*.42),circ(cx,cy+s*.06,s*.82,s*.3),poly([cx-s*.22,cy-s*.42],[cx,cy-s*.72],[cx+s*.22,cy-s*.42],[cx,cy-s*.3],[cx-s*.22,cy-s*.42])]}
function bubble(x,y,w,h){const r=h*.35,o=[];const c=(px,py,a0)=>{for(let i=0;i<=8;i++){const a=a0+PI/2*i/8;o.push([px+Math.cos(a)*r,py+Math.sin(a)*r])}};
 c(x+r,y+r,PI);c(x+w-r,y+r,-PI/2);c(x+w-r,y+h-r,0);o.push([x+w*.38,y+h]);o.push([x+w*.2,y+h+h*.45]);o.push([x+w*.24,y+h]);c(x+r,y+h-r,PI/2);o.push(o[0]);return o}
function shrug(cx,cy,s){// ¯\_(ツ)_/¯
 return[line(cx-s*2.2,cy-s*.55,cx-s*1.85,cy-s*.55,2),line(cx-s*1.8,cy-s*.5,cx-s*1.45,cy+s*.3,3),line(cx-s*1.45,cy+s*.32,cx-s*1.05,cy+s*.32,2),
  circ(cx-s*.55,cy,s*.42,s*.75,PI*.62,PI*.76,14),circ(cx-s*.2,cy-s*.18,s*.06),circ(cx+s*.2,cy-s*.18,s*.06),circ(cx,cy+s*.02,s*.32,s*.22,PI*.2,PI*.6,10),circ(cx+s*.55,cy,s*.42,s*.75,PI*1.62,PI*.76,14),
  line(cx+s*1.05,cy+s*.32,cx+s*1.45,cy+s*.32,2),line(cx+s*1.45,cy+s*.3,cx+s*1.8,cy-s*.5,3),line(cx+s*1.85,cy-s*.55,cx+s*2.2,cy-s*.55,2)]}

// ---------- mærker på ruden ----------
// kind 'line': fingerstreger tegnet frem fra t0 over dur. 'fill': flade, der aftørres (wipe). 'palm': håndflade (4 fingerstriber).
// t1 = duggen kommer tilbage (fade over fo). red = rødt glas (accent). drips = antal dryp fra bunden.
const MARKS=[];
function L(t0,dur,strokes,o={}){MARKS.push({kind:'line',t0,dur,strokes:Array.isArray(strokes[0][0])?strokes:[strokes],w:o.w||24,t1:o.t1??99,fo:o.fo||.45,red:!!o.red,drips:o.drips||0,seed:MARKS.length*17+3})}
function F(t0,dur,pts,o={}){MARKS.push({kind:'fill',t0,dur,pts,mode:o.mode||'down',t1:o.t1??99,fo:o.fo||.45,red:!!o.red,dim:!!o.dim,drips:o.drips||0,seed:MARKS.length*17+3})}
function PALM(t0,dur,x0,y0,x1,y1,o={}){const n=o.n||4,sp=o.sp||46,w=o.w||40,dx=x1-x0,dy=y1-y0,d=Math.hypot(dx,dy),nx=-dy/d,ny=dx/d,st=[];
 for(let i=0;i<n;i++){const off=(i-(n-1)/2)*sp,j=(i%2?1:-1)*sp*.15;st.push(line(x0+nx*off,y0+ny*off+j,x1+nx*off,y1+ny*off-j,16))}
 MARKS.push({kind:'line',t0,dur,strokes:st,w,t1:o.t1??99,fo:o.fo||.5,red:false,drips:o.drips??3,seed:MARKS.length*17+3,palm:1})}
function rect(x0,y0,x1,y1){return[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]}
function ellipseFill(cx,cy,rx,ry){return circ(cx,cy,rx,ry,0,TAU,48)}

// S0 Tivoli – "Det må ha' krævet lidt øvelse": øve-kruseduller og en streg-tæller
L(.22,.55,[wob(circ(820,1000,70,58,-PI/2,TAU*1.1,40),6,1)],{w:18,t1:3.0,drips:1});
L(.55,.4,[wob(poly([700,1120],[740,1080],[780,1120],[820,1080],[860,1120],[900,1080]),3,2)],{w:16,t1:3.0});
[0,1,2,3].forEach(k=>L(1.95+k*.08,.08,[line(300+k*42,1000,296+k*42,1160,4)],{w:20,t1:3.0,drips:k===2?1:0}));
L(2.25,.14,[line(270,1150,450,1010,6)],{w:20,t1:3.0,red:true});
// S1 spøgelse
F(3.35,.8,ghost(540,1010,420,560),{mode:'down',t1:5.1,drips:3,dim:true});
L(3.3,.95,[ghost(540,1010,420,560)],{w:26,t1:5.1});
F(4.37,.1,ellipseFill(470,880,34,46),{t1:5.1,dim:true});F(4.4,.1,ellipseFill(610,880,34,46),{t1:5.1,dim:true});
L(4.45,.2,[circ(540,1010,34,46)],{w:18,t1:5.1});
// S2 Bryggen – søgeren om springeren, REC på "action"
F(5.35,.55,rect(170,600,910,1260),{mode:'right',t1:7.1,drips:4});
for(const [x,y,sx,sy] of [[120,550,1,1],[960,550,-1,1],[120,1310,1,-1],[960,1310,-1,-1]])L(5.9,.18,[poly([x,y+sy*100],[x,y],[x+sx*100,y])],{w:18,t1:7.1});
F(6.09,.08,ellipseFill(232,662,24,24),{t1:7.1,red:true});
// S3 ryggen – aftørret stribe, cirkel om ryggen og pil; ✓ på "okay"; ¯\_(ツ)_/¯ på "caadi"
PALM(7.3,.55,540,560,540,1560,{n:4,sp:84,w:80,t1:10.45,drips:4});
L(8.15,.6,[wob(circ(540,1010,250,360,-PI*.6,TAU*1.02,60),8,5)],{w:22,t1:10.45,red:true});
L(8.7,.3,[poly([900,560],[700,800]),poly([760,790],[700,800],[712,740])],{w:20,t1:10.45});
L(9.62,.3,[poly([130,1250],[200,1340],[350,1100])],{w:30,t1:10.5,drips:2});
L(10.7,.55,shrug(540,1250,95),{w:14,t1:11.85});
// S4 to i tågen – taleboble med skrive-prikker, ring om de to
L(11.97,.5,[bubble(110,620,340,170)],{w:18,t1:13.8});
[0,1,2].forEach(k=>F(12.55+k*.2,.06,ellipseFill(195+k*80,705,17,17),{t1:13.8,dim:true}));
F(12.8,.4,ellipseFill(720,1000,190,330),{mode:'radial',t1:13.8,drips:2});
L(12.85,.35,[wob(circ(720,1000,220,360,-PI/2,TAU*1.03,50),6,9)],{w:20,t1:13.8,red:true});
// S5 krone – aftør kronen, tegn en krone over, gnister på "særlig"
F(14.0,.5,ellipseFill(540,1020,400,250),{mode:'radial',t1:16.1,drips:3});
L(14.3,.6,[wob(circ(540,1020,430,280,-PI*.55,TAU*1.02,70),7,4)],{w:16,t1:16.1});
[[170,760,44],[900,720,56],[930,1290,36],[160,1260,30]].forEach(([x,y,s],k)=>L(15.38+k*.07,.1,star4(x,y,s),{w:12,t1:16.1}));
// S6 bænken – hjerte, der knækker og drypper væk
F(16.5,.8,heartPts(540,1000,250),{mode:'down',t1:18.7,fo:.9,drips:6});
L(16.4,.85,[heartPts(540,1000,250)],{w:22,t1:18.7,fo:.9,red:true});
L(17.68,.22,[poly([548,820],[505,920],[575,1000],[515,1100],[560,1190])],{w:14,t1:18.7,fo:.9});
// S7 gaden – U-vendinger på hvert "tilbag'"
L(19.9,.45,uturn(300,1060,180,1),{w:24,t1:21.7,drips:1});
L(21.0,.45,uturn(780,1100,180,-1),{w:24,t1:21.7,drips:1});
// S8 knude – "stramt"
F(21.85,.4,ellipseFill(540,1000,260,300),{mode:'radial',t1:22.62});
L(21.95,.45,knot(540,1000,190),{w:20,t1:22.62,red:true});
// "men nu vil du tilbag'" + "du vil tilbag', du vil tilbag'" – pilene formerer sig
L(23.0,.4,uturn(540,1050,220,1),{w:26,t1:26.0,drips:2});
L(24.2,.3,uturn(230,1350,120,-1),{w:18,t1:26.0});
L(25.3,.3,uturn(860,820,120,1),{w:18,t1:26.0});
L(25.6,.25,uturn(760,1450,90,-1),{w:16,t1:26.0});
// DROP: "Velkommen winter season" – stor håndfladeaftørring, termometeret, rimfrost
PALM(27.22,.32,140,640,960,1520,{n:4,sp:70,w:62,t1:29.25,drips:5});
L(27.81,.35,flake(800,1360,110),{w:16,t1:29.25});
L(28.35,.3,flake(260,820,70),{w:12,t1:29.25});
// "klædt i helt sort"-season – jakken aftørres (sort glas)
F(29.4,.75,poly([250,560],[420,500],[540,560],[660,500],[830,560],[990,1250],[860,1290],[820,900],[820,1640],[260,1640],[260,900],[220,1290],[90,1250]),{mode:'down',t1:31.4,drips:4});
// DM – papirfly, der glider mod telefonen
L(31.95,.6,[wob(circ(560,980,280,160,PI,PI*1.05,30),4,3)],{w:10,t1:33.7});
L(32.45,.25,planePts(650,1240,80),{w:16,t1:33.7,red:true});
// "føler dig helt alene nu" – én lille figur, en måne
F(33.9,.5,ellipseFill(800,1180,230,360),{mode:'down',t1:36.1,drips:3});
L(34.2,.45,stick(300,1250,150),{w:16,t1:36.1,drips:1});
L(34.77,.3,[circ(300,800,70,70,-PI*.35,PI*1.4,30),circ(330,790,58,58,-PI*.3,PI*1.25,26)],{w:14,t1:36.1});
// "Pas dig selv" – indkørsel forbudt
F(36.3,.45,ellipseFill(540,840,215,215),{mode:'radial',t1:38.05,drips:2});
L(36.3,.5,[circ(540,840,232)],{w:26,t1:38.05});
F(36.8,.22,rect(370,805,710,875),{mode:'right',t1:38.05,red:true});
// "luk dig selv ind" – nøglen
F(38.2,.45,ellipseFill(640,1000,330,300),{mode:'radial',t1:40.25,drips:3});
L(38.45,.5,keyPts(560,1460,150),{w:18,t1:40.25});
// "Jeg var væk hel' sommeren" – solen, så frost og en streg over
L(40.5,.65,sunPts(540,1000,115),{w:18,t1:42.4});
F(41.44,.25,ellipseFill(540,1000,108,108),{mode:'radial',t1:42.4});
L(41.95,.2,[line(360,1180,720,820,6)],{w:22,t1:42.4,red:true});
// "men nu' jeg tilbage"-season – håndfladen gennem frosten, Tivoli igen
PALM(42.6,.45,120,1000,960,1080,{n:4,sp:62,w:56,t1:44.85,drips:4});
L(43.36,.3,flake(820,1350,80),{w:14,t1:44.85});
// "Habibti, det' caadi" – hjerte + حبيبتي, frosten smelter
F(45.05,.4,heartPts(540,1000,170),{mode:'down',t1:46.75,drips:3,red:true});
L(45.03,.45,[heartPts(540,1000,170)],{w:20,t1:46.75});
// "Glem ogs' folk, for de kan ikk' bli'" – figurer, der dugger til
[0,1,2,3,4].forEach(k=>L(46.95+k*.11,.25,stick(220+k*160,1230+(k%2)*30,110),{w:12,t1:48.3,fo:.3}));
// "Ligesom os, for vi' family" – hus, familie, hjerte
L(49.1,.55,housePts(540,980,360),{w:18,t1:51.1});
[[380,1330,120],[470,1330,120],[425,1365,80]].forEach(([x,y,s],k)=>L(49.55+k*.12,.25,stick(x+260*0,y,s).map(st=>st.map(([a,b])=>[a+180,b])),{w:12,t1:51.1}));
L(50.13,.25,[heartPts(540,700,55)],{w:14,t1:51.1,red:true});
F(50.13,.15,heartPts(540,700,48),{t1:51.1,red:true});
// "Du' min wife" – ringen
F(51.3,.45,ellipseFill(540,910,390,200),{mode:'radial',t1:54.12,fo:.3,drips:2});
L(51.4,.5,[wob(circ(540,910,418,226,-PI*.55,TAU*1.02,70),7,6)],{w:14,t1:54.12,fo:.3});
[[930,740,34],[150,800,26],[900,1090,22]].forEach(([x,y,s],k)=>L(51.7+k*.08,.1,star4(x,y,s),{w:10,t1:54.12,fo:.3}));

// ---------- ånde (dug, der pustes på) ----------
// [t, cx, cy, radius, styrke] – vokser hurtigt, falder langsomt. Tekstblokkenes "huff" lægges til automatisk.
const BREATH=[[2.98,540,1300,900,.55],[5.12,540,1300,900,.55],[7.1,540,1300,900,.5],[10.45,540,1300,800,.5],[11.8,540,1300,900,.5],[13.8,540,1200,900,.5],[16.1,540,1200,900,.5],
 [18.7,540,1050,700,.75],[21.68,540,1250,900,.5],[22.55,540,1100,700,.5],[26.0,540,1500,1500,.95],[29.22,540,1200,1100,.6],[31.38,540,1200,1100,.55],[33.65,540,1100,900,.5],[36.08,540,1100,900,.5],
 [38.03,540,1150,900,.5],[40.22,540,1100,900,.5],[42.38,540,1100,900,.5],[44.82,540,1100,1100,.5],[46.72,540,1100,900,.5],[48.3,540,1260,620,.85],[51.08,540,1000,900,.5],[54.2,540,1500,1700,.82]];
// ---------- rimfrost: vækst g(t) og alfa a(t) ----------
function frostAt(t){let g=0,a=1;
 g=lerp(0,.08,eo(lin(t,26.3,27.2)));
 if(t>=27.22)g=lerp(.08,.34,eo(lin(t,27.22,27.95)));
 if(t>=27.95)g=lerp(.34,.44,lin(t,27.95,40.9));
 if(t>=40.9)g=lerp(.44,1.3,eio(lin(t,40.9,42.3)));
 a=1-lin(t,45.0,46.4);if(t>46.4)g=0;return{g,a}}
// sne udenfor: let i versene, tung i omkvædet (samme i start og slut)
function snowAt(t){return .35+.65*lin(t,27.2,27.6)*(1-lin(t,44.8,45.6))}
// telefonen
function phoneAt(t){return{on:lin(t,31.45,31.7)*(1-lin(t,33.8,34.3)),msg:lin(t,31.95,32.35)*(1-lin(t,33.8,34.3))}}
// rystelser [t, styrke]
const SHK=[[27.22,14],[4.37,3],[6.09,3],[8.75,3],[11.01,3],[15.38,3],[17.68,4],[20.08,3],[21.18,3],[22.36,4],[29.41,4],[32.69,3],[34.77,3],[36.8,4],[38.2,3],[41.44,5],[45.03,4],[47.31,3],[48.51,3],[50.13,3],[51.7,4]];
