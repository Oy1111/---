// MERCEDES I 2,5D ("6 mand pressede op i en bil"): lav-poly 3D-krop projiceret med perspektiv ind i 2D-verdenen.
// Lokale koordinater: x frem (front +x), y op (0 = vej), z til siden (-z = siden mod kameraet ved yaw 0).
// Tegnes med maler-algoritmen (fjernest først), flad skygge + lak-glans, stjernen i gitteret, 6 maskerede mænd med våben.
const MBP=1700;// perspektiv-afstand
function mbIp(xs,ys,x){if(x>=xs[0])return ys[0];for(let i=1;i<xs.length;i++)if(x>=xs[i]){const k=(x-xs[i])/(xs[i-1]-xs[i]);return ys[i]+(ys[i-1]-ys[i])*k}return ys[ys.length-1]}
const MBL={x:[392,378,340,250,140,0,-150,-250,-340,-378,-392],yb:[34,24,20,20,20,20,20,20,22,28,40],ys:[78,90,96,98,100,102,104,104,102,98,92],
 yt:[96,110,118,124,130,134,136,138,138,134,124],w:[128,142,148,150,150,150,150,150,148,142,130],wt:[116,130,136,138,140,140,140,140,136,130,118]};
const MBC={x:[140,80,10,-60,-130,-200,-258],yr:[130,190,234,240,238,196,138],wr:[124,116,108,106,106,112,124]};
const MB_ST=(()=>{const S=[];for(let x=392;x>=-392;x-=28)S.push(x);if(S[S.length-1]!==-392)S.push(-392);return S})();
const MB_CS=(()=>{const S=[];for(let x=140;x>=-258;x-=22)S.push(x);if(S[S.length-1]!==-258)S.push(-258);return S})();
function mbLow(x){const f=k=>mbIp(MBL.x,MBL[k],x);return[[-f('w'),f('yb')],[-f('w'),f('ys')],[-f('wt'),f('yt')],[f('wt'),f('yt')],[f('w'),f('ys')],[f('w'),f('yb')]]}
function mbCab(x){return{yb:mbIp(MBL.x,MBL.yt,x),wb:mbIp(MBL.x,MBL.wt,x),yr:mbIp(MBC.x,MBC.yr,x),wr:mbIp(MBC.x,MBC.wr,x)}}
// view-transform: yaw om y, pitch (kameraet ser lidt ned), perspektiv
function mbView(p,cam){const[x,y,z]=p,c=Math.cos(cam.yaw),s=Math.sin(cam.yaw);const x1=x*c-z*s,z1=x*s+z*c;const cp=Math.cos(cam.pitch),sp=Math.sin(cam.pitch);
 const y2=y*cp+z1*sp,z2=z1*cp-y*sp;return[x1,y2,z2]}
function mbProj(v,cam){const k=MBP/(MBP+v[2])*cam.s;return[cam.x+v[0]*k,cam.gy-v[1]*k,k]}
function mbPt(p,cam){return mbProj(mbView(p,cam),cam)}
const V3={sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
 norm:a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l]}};
const MB_LIGHT=V3.norm([-.45,.75,-.5]),MB_H=V3.norm([-.45,.75,-1.5]);
// byg fladerne én gang (lokale koordinater)
const MB_FACES=(()=>{const F=[];const st=MB_ST;
 for(let i=0;i<st.length-1;i++){const xa=st[i],xb=st[i+1],A=mbLow(xa),B=mbLow(xb),mid=(xa+xb)/2,inCab=mid<140&&mid>-258;
  for(let e=0;e<5;e++){if(e===2&&inCab)continue;const P=[[xa,A[e][1],A[e][0]],[xa,A[e+1][1],A[e+1][0]],[xb,B[e+1][1],B[e+1][0]],[xb,B[e][1],B[e][0]]];F.push({P,type:'paint',ctr:[0,90,0],edge:e})}
  // bund (mørk)
  F.push({P:[[xa,A[0][1],A[0][0]],[xb,B[0][1],B[0][0]],[xb,B[5][1],B[5][0]],[xa,A[5][1],A[5][0]]],type:'under',ctr:[0,90,0]})}
 // front- og bagende
 const fr=mbLow(392).map(([z,y])=>[392,y,z]),bk=mbLow(-392).map(([z,y])=>[-392,y,z]);F.push({P:fr,type:'paint',ctr:[0,90,0],cap:'front'});F.push({P:bk,type:'paint',ctr:[0,90,0],cap:'rear'});
 // kabine
 const cs=MB_CS;for(let i=0;i<cs.length-1;i++){const xa=cs[i],xb=cs[i+1],a=mbCab(xa),b=mbCab(xb),mid=(xa+xb)/2;
  F.push({P:[[xa,a.yb,-a.wb],[xa,a.yr,-a.wr],[xb,b.yr,-b.wr],[xb,b.yb,-b.wb]],type:'glassS',ctr:[-60,170,0]});
  F.push({P:[[xa,a.yb,a.wb],[xa,a.yr,a.wr],[xb,b.yr,b.wr],[xb,b.yb,b.wb]],type:'glassS',ctr:[-60,170,0]});
  F.push({P:[[xa,a.yr,-a.wr],[xa,a.yr,a.wr],[xb,b.yr,b.wr],[xb,b.yr,-b.wr]],type:mid>12?'glassF':mid<-132?'glassR':'paint',ctr:[-60,170,0],roof:1})}
 F.forEach(f=>{f.c=f.P.reduce((s,p)=>[s[0]+p[0]/f.P.length,s[1]+p[1]/f.P.length,s[2]+p[2]/f.P.length],[0,0,0])});return F})();
const mbH=x=>[1,3,5].map(i=>parseInt(x.substr(i,2),16)),mbM=(A,B,k)=>A.map((v,i)=>v+(B[i]-v)*Math.max(0,Math.min(1,k))),mbC=A=>`rgb(${A.map(v=>Math.round(v)).join(',')})`;
const MBK=['#06080b','#26303c','#5c6e86','#7a5a38','#0a1422'].map(mbH);
function mbShadeA(n,k=0){const d=Math.max(0,V3.dot(n,MB_LIGHT)),up=Math.max(0,n[1]),sp=Math.pow(Math.max(0,V3.dot(n,MB_H)),6);
 let c=mbM(MBK[0],MBK[1],.55*d+.45*up+k);c=mbM(c,MBK[2],.38*sp*up+.12*sp);return mbM(c,MBK[3],.06*up)}
function mbShade(n,k=0){return mbC(mbShadeA(n,k))}
function mbPoly(pts,col,stroke){X.fillStyle=col;X.beginPath();pts.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.fill();if(stroke){X.strokeStyle=col;X.lineWidth=1.2;X.stroke()}}
// o: x, gy, yaw, pitch, s, roll (hjul-vinkel), dip (næse ned ved bremsning), lights (0..2), brake, men {duck, guns}, gunOut (0..1), win (rude op 0..1), glint
function mercedes(o){const cam={x:o.x,gy:o.gy,yaw:o.yaw,pitch:o.pitch??.2,s:o.s??1};
 const tilt=o.dip||0;const T3=p=>[p[0],p[1]-tilt*p[0]*.04,p[2]];// næsen dykker ved bremsning
 const VW=p=>mbView(T3(p),cam),PR=v=>mbProj(v,cam),PT=p=>PR(VW(p));
 // skygge på vejen
 {const g=[[410,0,-175],[410,0,175],[-410,0,175],[-410,0,-175]].map(p=>PT(p));X.save();X.filter=`blur(${10*SC}px)`;mbPoly(g,'rgba(3,5,9,.7)');X.restore()}
 const items=[];
 // flader
 MB_FACES.forEach(f=>{const V=f.P.map(VW),cv=VW(f.c),cc=VW(f.ctr);let n=V3.norm(V3.cross(V3.sub(V[1],V[0]),V3.sub(V[2],V[0])));if(V3.dot(n,V3.sub(cv,cc))<0)n=n.map(a=>-a);
  items.push({z:cv[2],kind:'face',f,V,n})});
 // de seks mænd (billboards)
 const MEN=[[48,0,-64],[48,1,64],[-118,2,-84],[-118,3,0],[-118,4,84],[-38,5,12]];
 MEN.forEach(([x,i,z])=>{const v=VW([x,150,z]);items.push({z:v[2]+(i===5?6:0),kind:'man',i,x,zz:z})});
 // hjul
 const WH=[[252,-146],[252,146],[-252,-146],[-252,146]].map(([x,z])=>({x,z,v:VW([x,64,z])})),cz=VW([0,90,0])[2];
 const drawWheel=w=>{const r=64,side=Math.sign(w.z),pts=[],rim=[],hub=PT([w.x,64,w.z-side*2]);for(let a=0;a<24;a++){const an=a/24*TAU;pts.push(PT([w.x+Math.cos(an)*r,64+Math.sin(an)*r,w.z]));rim.push(PT([w.x+Math.cos(an)*r*.66,64+Math.sin(an)*r*.66,w.z-side*3]))}
  mbPoly(pts,'#07080a');mbPoly(rim,'#9aa3ad');const rr=o.roll||0;X.strokeStyle='#e3e8ee';X.lineCap='round';
  for(let k=0;k<5;k++)for(const d of[-.12,.12]){const an=rr+k*TAU/5+d,p=PT([w.x+Math.cos(an)*r*.62,64+Math.sin(an)*r*.62,w.z-side*4]);X.lineWidth=4.5*hub[2];X.beginPath();X.moveTo(hub[0],hub[1]);X.lineTo(p[0],p[1]);X.stroke()}
  X.lineCap='butt';circ(hub[0],hub[1],7*hub[2],'#2a3038');circ(hub[0],hub[1],3*hub[2],'#e3e8ee');
  // hjulkasse-skygge over dækket
  X.strokeStyle='rgba(0,0,0,.6)';X.lineWidth=6*hub[2];X.beginPath();for(let a=0;a<=12;a++){const an=PI+a/12*PI,p=PT([w.x+Math.cos(an)*(r+8),64-Math.sin(an)*(r+8),w.z]);a?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1])}X.stroke()};
 const ns=VW([0,90,-150])[2]<VW([0,90,150])[2]?-1:1;
 WH.filter(w=>Math.sign(w.z)!==ns).forEach(drawWheel);
 const L3=(a,b,col,w)=>{const p=PT(a),q=PT(b);X.strokeStyle=col;X.lineWidth=w*p[2];X.beginPath();X.moveTo(p[0],p[1]);X.lineTo(q[0],q[1]);X.stroke()};
 const pillars=sd=>{const pc='#0b0f15';L3([140,130,sd*124],[10,234,sd*108],pc,11);L3([-130,238,sd*106],[-258,138,sd*124],pc,16);L3([10,234,sd*108],[-130,238,sd*106],pc,8);
  L3([-62,136,sd*140],[-62,240,sd*106],pc,10);L3([140,131,sd*141],[-258,139,sd*141],'#b9c3cd',2.4);L3([10,234,sd*109],[-130,238,sd*107],'#8e99a5',1.6)};
 X.lineCap='round';pillars(-ns);X.lineCap='butt';
 items.sort((a,b)=>b.z-a.z);
 items.forEach(it=>{if(it.kind==='man'){mbMan(it,o,PT);return}
  const{f,V,n}=it,P=V.map(PR),facing=n[2]<0;
  if(f.type==='paint'){if(!facing)return;mbPoly(P,mbShade(n),1);
   if(f.edge===1||f.edge===3){X.strokeStyle='rgba(200,215,232,.35)';X.lineWidth=1.4;X.beginPath();X.moveTo(P[1][0],P[1][1]);X.lineTo(P[2][0],P[2][1]);X.stroke()}
   if(f.cap==='front')mbFront(o,PT);if(f.cap==='rear')mbRear(o,PT)}
  else if(f.type==='under'){if(facing)mbPoly(P,'#040507',1)}
  else{// glas
   if(!facing){// bagerste rude set indefra: lyst kabinelys bag mændene, så de står som silhuetter
    const il=o.interior||0;mbPoly(P,il>0?mbC(mbM([5,7,11],[58,88,124],il)):'#05070b',1);return}
   const sh=mbShadeA(n,.1);X.save();X.globalAlpha=(f.type==='glassS'?.55:.6)*(1-.45*(o.interior||0));mbPoly(P,mbC(mbM(MBK[4],sh,.35)),1);X.restore();
   // spejling: lys skrå stribe
   X.save();X.globalAlpha=.16;X.globalCompositeOperation='lighter';mbPoly(P,'#8fb4d8');X.restore()}});
 // stående stjerne på motorhjelmen
 {const fr=VW([392,90,0])[2]<VW([-392,90,0])[2];if(fr){const st=PT([374,118,0]),sb=PT([374,128,0]);X.strokeStyle='#cfd6dd';X.lineWidth=3*st[2];X.beginPath();X.moveTo(st[0],st[1]);X.lineTo(sb[0],sb[1]);X.stroke();mbStar(PT,[374,140,0],12,(o.glint||0)*.6)}}
 // stolper, tagrælinger, krom-lister (oven på glas)
 X.lineCap='round';pillars(ns);X.lineCap='butt';
 // dørhåndtag + spejl (siden mod kameraet)
 L3([70,112,ns*151],[40,112,ns*151],'#c8d0d8',4);L3([-110,114,ns*151],[-140,114,ns*151],'#c8d0d8',4);
 L3([40,30,ns*151],[40,128,ns*151],'rgba(0,0,0,.55)',1.5);L3([-160,30,ns*151],[-160,132,ns*151],'rgba(0,0,0,.55)',1.5);
 {const a=PT([128,150,ns*150]),b=PT([112,168,ns*182]),c=PT([96,150,ns*178]);mbPoly([a,b,c],'#0c1016')}
 X.lineCap='butt';
 // pistol ud ad vinduet
 if(o.gunOut>0){const k=o.gunOut,a=PT([30,166,ns*146]),b=PT([30+130*k,170,ns*(146+60*k)]);X.strokeStyle='#0e131c';X.lineWidth=12*a[2];X.lineCap='round';X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke();X.lineCap='butt';
  const ang=Math.atan2(b[1]-a[1],b[0]-a[0]);X.save();X.translate(b[0],b[1]);if(Math.cos(ang)<0){X.scale(1,-1)}X.rotate(Math.cos(ang)<0?-ang:ang);X.scale(.58*b[2],.58*b[2]);pistolSil('#0b0e14','rgba(220,236,252,.95)');X.restore();circ(b[0],b[1],8*b[2],'#141a24')}
 // rude der kører op ("kæft op")
 if(o.win>0){const k=o.win,P=[[100,140,ns*140],[100,140+80*k,ns*124],[-40,140+86*k,ns*118],[-40,140,ns*140]].map(PT);X.save();X.globalAlpha=.7;mbPoly(P,'#16243a');X.restore()}
 WH.filter(w=>Math.sign(w.z)===ns).forEach(drawWheel);
 // lygter: forlygter + lyskegle, baglygter
 const fwd=o.yaw;const head=[PT([392,92,-112]),PT([392,92,112])];const tail=[PT([-392,100,-108]),PT([-392,100,108])];
 const L=o.lights??1;head.forEach(h=>glow(h[0],h[1],110*h[2]*(1+.5*(L-1)),'#eaf4ff',.9));tail.forEach(h=>glow(h[0],h[1],(o.brake?160:70)*h[2],'#ff3020',o.brake?.95:.5));
 if(L>0){const f0=PT([395,92,0]),f1=PT([1400,40,0]),dx=f1[0]-f0[0],dy=f1[1]-f0[1];X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(f0[0],f0[1],f1[0],f1[1]);g.addColorStop(0,`rgba(235,244,255,${.32*L})`);g.addColorStop(1,'rgba(235,244,255,0)');X.fillStyle=g;
  const nx=-dy,ny=dx,nl=Math.hypot(nx,ny)||1;X.beginPath();X.moveTo(head[0][0],head[0][1]);X.lineTo(head[1][0],head[1][1]);X.lineTo(f1[0]+nx/nl*260,f1[1]+ny/nl*260);X.lineTo(f1[0]-nx/nl*260,f1[1]-ny/nl*260);X.closePath();X.fill();X.restore()}
 return{PT,VW}}
// front: gitter med stjernen, LED-forlygter, nummerplade
function mbFront(o,PT){const z0=394;
 // stort gitter (sort med tynde krom-lameller) + kromramme
 const grille=[[z0,30,-74],[z0,92,-68],[z0,92,68],[z0,30,74]].map(([x,y,z])=>PT([x,y,z]));mbPoly(grille,'#05070a');
 X.lineWidth=1.3*grille[0][2];X.strokeStyle='rgba(150,162,176,.55)';for(let i=-6;i<=6;i++){if(Math.abs(i)<2)continue;const a=PT([z0,33,i*11]),b=PT([z0,89,i*10.4]);X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke()}
 X.strokeStyle='#d7dee5';X.lineWidth=3.5*grille[0][2];X.beginPath();grille.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.stroke();
 mbStar(PT,[z0+1,61,0],30,o.glint||0,'x');
 // LED-forlygter
 for(const sd of[-1,1]){const P=[[z0-2,84,sd*86],[z0-3,100,sd*92],[z0-16,108,sd*134],[z0-12,92,sd*140]].map(([x,y,z])=>PT([x,y,z]));mbPoly(P,'#cfdbe6');
  const a=PT([z0-2,88,sd*90]),b=PT([z0-14,96,sd*136]);X.strokeStyle='#ffffff';X.lineWidth=3*a[2];X.beginPath();X.moveTo(a[0],a[1]);X.lineTo(b[0],b[1]);X.stroke()}
 // nummerplade (hvid med rød kant)
 const pl=[[z0,12,-44],[z0,26,-44],[z0,26,44],[z0,12,44]].map(([x,y,z])=>PT([x,y,z]));mbPoly(pl,'#eef0f2');X.strokeStyle='#c22a1c';X.lineWidth=1.5*pl[0][2];X.beginPath();pl.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.stroke()}
// Mercedes-stjernen (ring + tre takker) i et plan vinkelret på bilens x-akse
function mbStar(PT,c,R0,gl,plane){const ring=[];for(let a=0;a<32;a++){const an=a/32*TAU;ring.push(PT([c[0],c[1]+Math.sin(an)*R0,c[2]+Math.cos(an)*R0]))}
 X.strokeStyle='#f2f5f8';X.lineWidth=Math.max(1.5,R0*.13*ring[0][2]);X.beginPath();ring.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));X.closePath();X.stroke();
 const C=PT(c);[90,210,330].forEach(dg=>{const an=dg*PI/180,tip=PT([c[0],c[1]+Math.sin(an)*R0*.93,c[2]+Math.cos(an)*R0*.93]),l=PT([c[0],c[1]+Math.sin(an+2.1)*R0*.2,c[2]+Math.cos(an+2.1)*R0*.2]),r=PT([c[0],c[1]+Math.sin(an-2.1)*R0*.2,c[2]+Math.cos(an-2.1)*R0*.2]);
  mbPoly([tip,l,C],'#fbfcfd');mbPoly([tip,C,r],'#aab4be')});
 if(gl>0){glow(C[0],C[1],R0*3*C[2],'#ffffff',gl);X.save();X.globalCompositeOperation='lighter';X.strokeStyle=`rgba(255,255,255,${gl})`;X.lineWidth=2;const q=R0*1.8*C[2];X.beginPath();X.moveTo(C[0]-q,C[1]);X.lineTo(C[0]+q,C[1]);X.moveTo(C[0],C[1]-q);X.lineTo(C[0],C[1]+q);X.stroke();X.restore()}}
function mbRear(o,PT){const z0=-394;for(const sd of[-1,1]){const P=[[z0,94,sd*80],[z0,112,sd*82],[z0+6,114,sd*130],[z0+6,96,sd*132]].map(([x,y,z])=>PT([x,y,z]));mbPoly(P,o.brake?'#ff4a34':'#9e1a10')}}
// en maskeret mand i bilen (billboard), lyst op af et koldt kabinelys; nogle holder pistoler
function mbMan(it,o,PT){const m=o.men||{},i=it.i,duck=(m.duck||0)*80,bob=Math.sin((m.t||0)*7+i*1.9)*3*(1-(m.duck||0));
 const head=PT([it.x,174-duck+bob,it.zz]),k=head[2],r=24*k;
 const sh=PT([it.x,128-duck+bob,it.zz]);glow(head[0],head[1],90*k,'#6f9bd0',.35);
 X.fillStyle='#07090d';X.beginPath();X.ellipse(sh[0],sh[1],50*k,30*k,0,0,TAU);X.fill();circ(head[0],head[1],r,'#07090d');
 X.strokeStyle='rgba(160,200,240,.75)';X.lineWidth=2.2*k;X.beginPath();X.arc(head[0],head[1],r,-2.3,-.4);X.stroke();
 rect(head[0]-r*.7,head[1]-r*.2,r*1.4,r*.32,'rgba(220,234,248,.85)');
 if((m.guns??1)>0&&[0,2,4,5].includes(i)){const up=i===5?-.3:-1.15+(i%2)*.25;X.save();X.translate(head[0]+(i===0?-1:1)*r*1.1,head[1]+r*.3);X.rotate(up);X.scale(.6*k,.6*k);pistolSil('#0b0e14','rgba(200,225,250,.9)');X.restore()}
 if([1,3].includes(i)){X.save();X.translate(head[0]+r*1.1,head[1]+r*.9);X.rotate(-.32);X.scale(.3*k,.3*k);macheteDraw({rel:0});X.restore()}}
