// RØNTGEN – grundværktøjer. Alt tegnes i gråtoner på et objekt-lag (source-over) og lægges derefter oven på
// røntgen-laget med 'lighter', så tætte ting (knogler, metal) lyser, og overlap bliver lysere – som på en rigtig røntgenfilm.
// Koordinater: skærm-px (1080×1920) efter kamera-transform. x = objekt-lagets context.
const XC={bone:'rgb(112,130,142)',boneE:'rgb(206,222,232)',bone2:'rgb(150,168,180)',metal:'rgb(236,244,250)',metalM:'rgb(178,192,202)',
 soft:'rgb(44,60,72)',glass:'rgba(120,140,152,.16)',glassE:'rgba(200,216,226,.75)',dark:'rgba(0,0,0,1)'};
const XRo={};  // objekt-lag sættes op i index.html: XRo.c/XRo.x (temp), XRo.dst (mål), XRo.m (kamera-matrix)
// Tegn ét røntgen-objekt: clear temp, tegn med source-over, læg på målet med 'lighter'
function xo(fn,a=1,blur=0){const x=XRo.x;x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.filter='none';x.globalCompositeOperation='source-over';
 x.clearRect(0,0,XRo.c.width,XRo.c.height);x.setTransform(XRo.m);x.lineCap='round';x.lineJoin='round';fn(x);
 const d=XRo.dst;d.save();d.setTransform(1,0,0,1,0,0);d.globalCompositeOperation='lighter';d.globalAlpha=a;if(blur)d.filter=`blur(${blur*SC}px)`;d.drawImage(XRo.c,0,0);d.restore()}
// blød væv: sløret silhuet direkte på røntgen-laget
function softT(path,a=.55,blur=16,col=XC.soft){const d=XRo.dst;d.save();d.setTransform(XRo.m);d.globalCompositeOperation='lighter';d.globalAlpha=a;d.filter=`blur(${blur*SC}px)`;d.fillStyle=col;d.fill(path);d.restore()}
// ---------- stier ----------
function crP(pts,closed=true,ten=.5){const p=new Path2D(),n=pts.length;if(n<2)return p;const g=i=>closed?pts[(i+n)%n]:pts[Math.max(0,Math.min(n-1,i))];p.moveTo(pts[0][0],pts[0][1]);
 const m=closed?n:n-1;for(let i=0;i<m;i++){const p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);p.bezierCurveTo(p1[0]+(p2[0]-p0[0])*ten/3,p1[1]+(p2[1]-p0[1])*ten/3,p2[0]-(p3[0]-p1[0])*ten/3,p2[1]-(p3[1]-p1[1])*ten/3,p2[0],p2[1])}if(closed)p.closePath();return p}
function tf(pts,cx,cy,s,r=0,sx=1){const c=Math.cos(r),sn=Math.sin(r);return pts.map(([u,v])=>{u*=s*sx;v*=s;return[cx+u*c-v*sn,cy+u*sn+v*c]})}
function ellP(cx,cy,rx,ry,r=0){const p=new Path2D();p.ellipse(cx,cy,Math.abs(rx),Math.abs(ry),r,0,TAU);return p}
function rrP(x,y,w,h,r){const p=new Path2D();p.roundRect(x,y,w,h,r);return p}
// lang knogle med knudrede ender (én lukket sti, så den ikke får sømme)
function lbP(x1,y1,x2,y2,w,k1=1.55,k2=1.45){const L=Math.hypot(x2-x1,y2-y1)||1,dx=(x2-x1)/L,dy=(y2-y1)/L,nx=-dy,ny=dx,r1=w*k1/2,r2=w*k2/2,h=w/2;
 const P=(bx,by,a,b)=>[bx+dx*a+nx*b,by+dy*a+ny*b];const p=new Path2D();const A=P(x1,y1,0,r1);p.moveTo(...A);
 const an=Math.atan2(ny,nx);p.arc(x1,y1,r1,an,an+PI,false);
 let q=P(x1,y1,r1*.9,-r1*.95),e=P(x1,y1,r1*1.7,-h);p.quadraticCurveTo(...q,...e);let e2=P(x2,y2,-r2*1.7,-h);p.lineTo(...e2);q=P(x2,y2,-r2*.9,-r2*.95);let f=P(x2,y2,0,-r2);p.quadraticCurveTo(...q,...f);
 p.arc(x2,y2,r2,an+PI,an+TAU,false);q=P(x2,y2,-r2*.9,r2*.95);e2=P(x2,y2,-r2*1.7,h);p.quadraticCurveTo(...q,...e2);e=P(x1,y1,r1*1.7,h);p.lineTo(...e);q=P(x1,y1,r1*.9,r1*.95);p.quadraticCurveTo(...q,...A);p.closePath();return p}
// ---------- materialer (på objekt-laget) ----------
function boneD(x,p,{e=1,w=5,fill=1}={}){x.globalAlpha=fill;x.fillStyle=XC.bone;x.fill(p);x.globalAlpha=e;x.lineWidth=w;x.strokeStyle=XC.boneE;x.stroke(p);x.globalAlpha=1}
function boneS(x,pts,w,{e=1,closed=false}={}){const p=crP(pts,closed);x.globalAlpha=e;x.lineWidth=w;x.strokeStyle=XC.boneE;x.stroke(p);x.lineWidth=w*.5;x.strokeStyle=XC.bone;x.stroke(p);x.globalAlpha=1}
function metalD(x,p,a=1,rim=3){x.globalAlpha=a*.85;x.fillStyle=XC.metalM;x.fill(p);x.globalAlpha=a;x.lineWidth=rim;x.strokeStyle=XC.metal;x.stroke(p);x.globalAlpha=1}
function metalS(x,pts,w,a=1,closed=false){const p=crP(pts,closed,.4);x.globalAlpha=a;x.lineWidth=w;x.strokeStyle=XC.metal;x.stroke(p);x.globalAlpha=1}
function glassD(x,p,a=1,rim=4){x.globalAlpha=a;x.fillStyle=XC.glass;x.fill(p);x.lineWidth=rim;x.strokeStyle=XC.glassE;x.stroke(p);x.globalAlpha=1}
function plastD(x,p,a=.5,rim=3){x.globalAlpha=a*.55;x.fillStyle='rgb(150,166,176)';x.fill(p);x.globalAlpha=a;x.lineWidth=rim;x.strokeStyle='rgb(190,206,216)';x.stroke(p);x.globalAlpha=1}
function hole(x,p,a=.8){x.save();x.globalCompositeOperation='destination-out';x.globalAlpha=a;x.fillStyle='#000';x.fill(p);x.restore()}
function spring(x,x0,y0,x1,y1,r,n,w=3,a=1){const L=Math.hypot(x1-x0,y1-y0),dx=(x1-x0)/L,dy=(y1-y0)/L;x.save();x.globalAlpha=a;x.strokeStyle=XC.metal;x.lineWidth=w;x.beginPath();
 for(let i=0;i<=n*16;i++){const u=i/(n*16),ang=u*n*TAU,s=u*L+Math.cos(ang)*r*.35,o=Math.sin(ang)*r;const X=x0+dx*s-dy*o,Y=y0+dy*s+dx*o;i?x.lineTo(X,Y):x.moveTo(X,Y)}x.stroke();x.restore()}
function gear(x,cx,cy,r,n,rot,a=1){const p=new Path2D();for(let i=0;i<n*4;i++){const an=rot+i/(n*4)*TAU,rr=(i%4<2)?r:r*.84;const X=cx+Math.cos(an)*rr,Y=cy+Math.sin(an)*rr;i?p.lineTo(X,Y):p.moveTo(X,Y)}p.closePath();
 metalD(x,p,a,2);hole(x,ellP(cx,cy,r*.22,r*.22),.9);for(let k=0;k<4;k++){const an=rot+k*PI/2+PI/4;hole(x,ellP(cx+Math.cos(an)*r*.52,cy+Math.sin(an)*r*.52,r*.17,r*.17),.7)}}
function screw(x,cx,cy,len,ang,a=1){const dx=Math.cos(ang),dy=Math.sin(ang);x.save();x.globalAlpha=a;x.strokeStyle=XC.metal;x.lineWidth=7;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+dx*len,cy+dy*len);x.stroke();
 x.lineWidth=2;x.strokeStyle='rgb(120,130,140)';for(let i=3;i<len;i+=5){x.beginPath();x.moveTo(cx+dx*i-dy*4,cy+dy*i+dx*4);x.lineTo(cx+dx*(i+2)+dy*4,cy+dy*(i+2)-dx*4);x.stroke()}
 x.fillStyle=XC.metal;x.beginPath();x.ellipse(cx,cy,9,9,0,0,TAU);x.fill();x.restore()}
// printplade med chips og baner
function pcb(x,X0,Y0,w,h,seed=1,a=1){const r=FIN.R(seed);x.save();x.globalAlpha=a*.5;x.fillStyle='rgb(120,134,144)';x.fillRect(X0,Y0,w,h);x.globalAlpha=a*.9;x.strokeStyle='rgb(200,214,222)';x.lineWidth=1.6;
 for(let i=0;i<26;i++){let px=X0+r()*w,py=Y0+r()*h;x.beginPath();x.moveTo(px,py);for(let k=0;k<3;k++){if(r()<.5)px=X0+r()*w;else py=Y0+r()*h;x.lineTo(px,py)}x.stroke()}
 for(let i=0;i<7;i++){const cw=12+r()*w*.25,ch=10+r()*h*.22,cx=X0+r()*(w-cw),cy=Y0+r()*(h-ch);x.globalAlpha=a;x.fillStyle='rgb(220,230,238)';x.fillRect(cx,cy,cw,ch);x.fillStyle='rgb(250,252,255)';for(let k=2;k<cw-2;k+=5){x.fillRect(cx+k,cy-3,2,3);x.fillRect(cx+k,cy+ch,2,3)}}
 x.restore()}
// ---------- kranie set forfra ----------
// o: {jaw 0..1, ex,ey (øjne -1..1), eyes 0..1 (synlige øjeæbler), crack 0..1, spin (øjne drejer), soft}
const SKF=[[-.95,0],[-.99,-.45],[-.82,-.9],[-.42,-1.16],[0,-1.22],[.42,-1.16],[.82,-.9],[.99,-.45],[.95,0],[.93,.24],[.8,.44],[.58,.6],[.46,.78],[.22,.84],[-.22,.84],[-.46,.78],[-.58,.6],[-.8,.44],[-.93,.24]];
const MANF=[[-.8,.42],[-.74,.74],[-.58,1.04],[-.3,1.24],[0,1.29],[.3,1.24],[.58,1.04],[.74,.74],[.8,.42],[.66,.46],[.6,.74],[.46,.96],[.22,1.06],[0,1.08],[-.22,1.06],[-.46,.96],[-.6,.74],[-.66,.46]];
function skullF(x,cx,cy,s,o={}){const jaw=o.jaw||0,tl=o.tilt||0;const T=(pts,dy=0)=>tf(pts.map(([u,v])=>[u,v+dy]),cx,cy,s,tl);
 const cr=crP(T(SKF));boneD(x,cr,{w:s*.045});
 // indre tavle (dobbelt kontur) + sømme
 x.globalAlpha=.55;x.lineWidth=s*.02;x.strokeStyle=XC.boneE;x.stroke(crP(T(SKF.map(([u,v])=>v<.1?[u*.9,v*.9-.02]:[u,v]))));x.globalAlpha=1;
 x.globalAlpha=.5;x.lineWidth=s*.012;x.stroke(crP(T([[-.02,-1.2],[.03,-1.05],[-.03,-.92],[.02,-.78],[-.01,-.62]]),false));x.globalAlpha=1;
 // pande-bihuler (mørkere) og kindben (lysere)
 hole(x,crP(T([[-.3,-.42],[-.12,-.56],[0,-.46],[.12,-.56],[.3,-.42],[.16,-.34],[0,-.36],[-.16,-.34]])),.35);
 for(const sx of[-1,1]){x.globalAlpha=.5;x.fillStyle=XC.bone2;x.fill(crP(T([[.62*sx,.16],[.9*sx,.12],[.88*sx,.32],[.66*sx,.36]])));x.globalAlpha=1}
 // øjenhuler
 for(const sx of[-1,1]){const op=crP(T([[.12*sx,-.12],[.38*sx,-.24],[.64*sx,-.14],[.68*sx,.1],[.56*sx,.28],[.34*sx,.3],[.16*sx,.2],[.1*sx,.02]]));hole(x,op,.72);
  x.globalAlpha=.95;x.lineWidth=s*.035;x.strokeStyle=XC.boneE;x.stroke(op);x.globalAlpha=1}
 // næsehule
 const np=crP(T([[0,.22],[.1,.34],[.14,.5],[.06,.58],[0,.54],[-.06,.58],[-.14,.5],[-.1,.34]]));hole(x,np,.8);x.lineWidth=s*.02;x.globalAlpha=.8;x.strokeStyle=XC.boneE;x.stroke(np);x.globalAlpha=1;
 x.globalAlpha=.6;x.lineWidth=s*.016;x.stroke(crP(T([[0,.3],[0,.56]]),false));x.globalAlpha=1;
 // overtænder
 for(let i=0;i<10;i++){const u=-.4+i*.089,w=.075,yy=.8+Math.abs(u)*.12;const tp=crP(T([[u-w/2,yy-.06],[u+w/2,yy-.06],[u+w/2.4,yy+.12],[u,yy+.15],[u-w/2.4,yy+.12]]));metalD(x,tp,.92,s*.008)}
 // underkæbe (åbner nedad)
 const jd=jaw*.24;const mp=crP(T(MANF,jd));boneD(x,mp,{w:s*.04});hole(x,crP(T(MANF.slice(9),jd)),.5);
 for(let i=0;i<10;i++){const u=-.38+i*.084,w=.07,yy=.9+jd+Math.abs(u)*.1;metalD(x,crP(T([[u-w/2,yy+.06],[u+w/2,yy+.06],[u+w/2.4,yy-.1],[u,yy-.13],[u-w/2.4,yy-.1]])),.9,s*.008)}
 // øjeæbler (stiliseret): blød kugle + iris-ring + pupil
 if(o.eyes){for(const sx of[-1,1]){const ex=o.ex||0,ey=o.ey||0;const [px,py]=T([[.38*sx+ex*.1,.03+ey*.07]])[0];const rr=s*.19;
  x.globalAlpha=.55*o.eyes;x.fillStyle='rgb(120,140,152)';x.beginPath();x.arc(px,py,rr,0,TAU);x.fill();
  const sp=o.spin||0;const ix=px+Math.cos(sp*(sx>0?1:-1.3))*rr*.25*(sp?1:0)+ex*rr*.3,iy=py+Math.sin(sp*(sx>0?1:-1.3))*rr*.25*(sp?1:0)+ey*rr*.25;
  x.globalAlpha=o.eyes;x.lineWidth=s*.03;x.strokeStyle=XC.metal;x.beginPath();x.arc(ix,iy,rr*.5,0,TAU);x.stroke();
  x.save();x.globalCompositeOperation='destination-out';x.globalAlpha=.9*o.eyes;x.beginPath();x.arc(ix,iy,rr*.26,0,TAU);x.fill();x.restore();x.globalAlpha=1}}
 if(o.crack>0)crk(x,T,s,o.crack,o.seed||7,[[.25,-1.15,1.9,1.0,0],[.18,-.95,.3,.6,.4],[.38,-.62,2.5,.45,.7],[-.05,-1.0,2.6,.5,.6]])}
// brud: mørke revner der vokser fra et punkt (lokale kranie-koordinater via T)
function crk(x,T,s,crack,seed,lines){const r=FIN.R(seed);x.save();x.globalCompositeOperation='destination-out';x.strokeStyle='#000';x.lineWidth=s*.024;
 for(const [u0,v0,a0,len,d] of lines){let u=u0,v=v0,a=a0;x.beginPath();x.moveTo(...T([[u,v]])[0]);const n=10,m=n*cl(crack*1.6-d*.5);for(let i=0;i<m;i++){a+=(r()-.5)*.9;u+=Math.cos(a)*len/n;v+=Math.sin(a)*len/n;x.lineTo(...T([[u,v]])[0])}x.stroke()}x.restore()}
// ---------- kranie i profil (vender mod +x; sx=-1 spejler) ----------
const SKP=[[-1,-.1],[-.96,-.55],[-.66,-.96],[-.15,-1.13],[.36,-1.0],[.72,-.66],[.86,-.3],[.8,-.17],[.97,.06],[.84,.17],[.9,.38],[.86,.5],[.6,.52],[.3,.42],[0,.36],[-.24,.38],[-.36,.48],[-.5,.36],[-.84,.22]];
const MANP=[[-.32,.26],[-.2,.3],[-.14,.62],[-.08,.86],[.2,.94],[.58,.98],[.84,.94],[.9,.72],[.86,.58],[.6,.62],[.3,.66],[.04,.66],[-.04,.5],[-.12,.32]];
function skullP(x,cx,cy,s,o={}){const sx=o.flip?-1:1,tl=o.tilt||0,jaw=o.jaw||0;const T=pts=>tf(pts,cx,cy,s,tl,sx);
 const cr=crP(T(SKP));boneD(x,cr,{w:s*.045});
 x.globalAlpha=.5;x.lineWidth=s*.02;x.strokeStyle=XC.boneE;x.stroke(crP(T([[-.9,-.1],[-.86,-.5],[-.6,-.86],[-.15,-1.0],[.3,-.9],[.62,-.6],[.72,-.3]]),false));x.globalAlpha=1;
 // sømme
 x.globalAlpha=.45;x.lineWidth=s*.012;x.stroke(crP(T([[.1,-1.08],[.02,-.8],[.08,-.55],[0,-.3]]),false));x.stroke(crP(T([[-.62,-.9],[-.5,-.6],[-.62,-.3],[-.5,-.05]]),false));x.globalAlpha=1;
 // øjenhule, kindbue, øregang
 const op=ellP(...T([[.56,-.1]])[0],s*.22,s*.2,tl);hole(x,op,.7);x.globalAlpha=.9;x.lineWidth=s*.032;x.strokeStyle=XC.boneE;x.stroke(op);x.globalAlpha=1;
 x.globalAlpha=.6;x.fillStyle=XC.bone2;x.fill(crP(T([[.5,.1],[.3,.06],[-.2,.1],[-.22,.2],[.3,.2],[.52,.24]])));x.globalAlpha=1;
 hole(x,ellP(...T([[-.36,.18]])[0],s*.06,s*.07),.8);hole(x,crP(T([[.62,-.62],[.74,-.48],[.6,-.4],[.5,-.52]])),.35);
 // næse-hule
 hole(x,crP(T([[.78,.06],[.9,.12],[.84,.3],[.74,.26]])),.6);
 // overtænder
 for(let i=0;i<7;i++){const u=.38+i*.075;metalD(x,crP(T([[u-.032,.48],[u+.032,.48],[u+.03,.64],[u,.67],[u-.03,.64]])),.9,s*.008)}
 // underkæbe roterer om kæbeleddet
 const [jx,jy]=T([[-.24,.3]])[0],ja=jaw*.42*sx;x.save();x.translate(jx,jy);x.rotate(ja);x.translate(-jx,-jy);
 const mp=crP(T(MANP));boneD(x,mp,{w:s*.04});for(let i=0;i<7;i++){const u=.36+i*.075;metalD(x,crP(T([[u-.03,.68],[u+.03,.68],[u+.028,.54],[u,.51],[u-.028,.54]])),.9,s*.008)}
 x.restore();
 if(o.brain){const b=o.brain;x.globalAlpha=.35*b;x.fillStyle='rgb(110,128,140)';x.fill(crP(T([[-.86,-.1],[-.82,-.5],[-.56,-.86],[-.12,-1.0],[.32,-.88],[.6,-.58],[.66,-.3],[.38,-.08],[-.1,.04],[-.6,.06]])));
  x.globalAlpha=.55*b;x.lineWidth=s*.014;x.strokeStyle=XC.boneE;const r=FIN.R(3);for(let i=0;i<14;i++){const u=-.7+r()*1.2,v=-.85+r()*.8;x.stroke(crP(T([[u,v],[u+.08,v-.05],[u+.12,v+.04],[u+.2,v-.02]]),false))}x.globalAlpha=1}
 if(o.crack>0)crk(x,T,s,o.crack,o.seed||9,[[.1,-1.1,1.6,.9,0],[0,-.95,2.9,.7,.3],[.2,-.8,.6,.5,.6]]);
 // halshvirvler
 if(o.neck!==0){for(let i=0;i<4;i++){const [vx,vy]=T([[-.28+i*.01,.5+i*.2]])[0];boneD(x,rrP(vx-s*.11,vy,s*.22,s*.13,s*.04),{w:s*.025})}}}
// ---------- hånd (set fra håndryggen) ----------
// fra håndleddet (wx,wy) i retning ang. curl 0=åben, 1=knytnæve. spread spredning. side 1/-1 (tommel-side)
function handB(x,wx,wy,ang,s,o={}){const curl=o.curl||0,spread=o.spread??.12,side=o.side||1;const c=Math.cos(ang),sn=Math.sin(ang);
 const P=(u,v)=>[wx+(u*c-v*side*sn)*s,wy+(u*sn+v*side*c)*s];
 // håndrodsknogler
 for(const [u,v,r] of[[.1,-.18,.09],[.12,0,.1],[.1,.17,.09],[.27,-.24,.08],[.28,-.08,.085],[.28,.08,.085],[.26,.24,.08]])boneD(x,ellP(...P(u,v),r*s,r*s*.85),{w:s*.02});
 const fing=[[-.3,1,.86],[-.1,1.06,.98],[.1,1.03,.94],[.28,.94,.78]];// v-offset, længde, kurvning
 fing.forEach(([v0,L,k],i)=>{const a0=(i-1.5)*spread;let u=.36,v=v0*.95,ang2=a0;const segs=[.62*L,.4*L*(1-.55*curl),.26*L*(1-.6*curl),.2*L*(1-.65*curl)];
  segs.forEach((len,j)=>{const ua=Math.cos(ang2),va=Math.sin(ang2);const u2=u+ua*len,v2=v+va*len;const p=lbP(...P(u,v),...P(u2,v2),s*(j?.075:.085),1.5,1.35);boneD(x,p,{w:s*.018});u=u2+ua*.03;v=v2+va*.03;ang2+=j?0:a0*.4})});
 // tommel
 {let u=.2,v=-.36,a=-.75+curl*.5;[.45,.36,.26].forEach((len,j)=>{const u2=u+Math.cos(a)*len,v2=v+Math.sin(a)*len;boneD(x,lbP(...P(u,v),...P(u2,v2),s*.09,1.5,1.3),{w:s*.018});u=u2;v=v2;a+=.25+curl*.35})}}
// underarm (spole + albueben) fra albue til håndled
function forearm(x,ex,ey,wx,wy,s){const L=Math.hypot(wx-ex,wy-ey),nx=-(wy-ey)/L,ny=(wx-ex)/L;
 boneD(x,lbP(ex+nx*s*.07,ey+ny*s*.07,wx+nx*s*.1,wy+ny*s*.1,s*.11,1.7,1.9),{w:s*.02});boneD(x,lbP(ex-nx*s*.08,ey-ny*s*.08,wx-nx*s*.09,wy-ny*s*.09,s*.1,2.1,1.3),{w:s*.02})}
// arm med blødt væv: albue → håndled + hånd
function armH(ex,ey,wx,wy,s,o={},a=1){const ang=Math.atan2(wy-ey,wx-ex);const L=Math.hypot(wx-ex,wy-ey);
 if(o.soft!==0){const p=new Path2D();const nx=-(wy-ey)/L,ny=(wx-ex)/L,hw=s*.28;p.moveTo(ex+nx*hw,ey+ny*hw);p.lineTo(wx+nx*hw*.8,wy+ny*hw*.8);p.lineTo(wx-nx*hw*.8,wy-ny*hw*.8);p.lineTo(ex-nx*hw,ey-ny*hw);p.closePath();
  const hp=ellP(wx+Math.cos(ang)*s*.62,wy+Math.sin(ang)*s*.62,s*(.62-.18*(o.curl||0)),s*.48,ang);softT(p,.55*a,14);softT(hp,.5*a,16)}
 xo(x=>{forearm(x,ex,ey,wx,wy,s);handB(x,wx,wy,ang,s,o)},a)}
// ---------- skelet i profil (vender mod +x) ----------
// J: {x,y (hofte), s (hoved-enhed), tor (torso-hældning, 0 = oprejst, + = fremad), neck, hip,knee (forreste ben), hip2,knee2, sh,el (forreste arm), sh2,el2, jaw, flip, curl}
function skelP(J,a=1){const s=J.s,F=J.flip?-1:1,R2=(px,py,an,len)=>[px+Math.sin(an)*len*F,py+Math.cos(an)*len];
 const hx=J.x,hy=J.y,tor=J.tor||0;
 const top=[hx+Math.sin(tor)*2.55*s*F,hy-Math.cos(tor)*2.55*s];const sh=[top[0]-F*.05*s,top[1]+.2*s];
 const neckTop=[top[0]+Math.sin(tor+(J.neck||0))*.55*s*F,top[1]-Math.cos(tor+(J.neck||0))*.55*s];
 const leg=(hip,knee)=>{const k=[hx+Math.sin(hip)*1.85*s*F,hy+Math.cos(hip)*1.85*s];const an=hip+knee;const f=[k[0]+Math.sin(an)*1.75*s*F,k[1]+Math.cos(an)*1.75*s];return[k,f,an]};
 const arm=(sa,ea)=>{const e=[sh[0]+Math.sin(sa)*1.4*s*F,sh[1]+Math.cos(sa)*1.4*s];const an=sa+ea;const w=[e[0]+Math.sin(an)*1.2*s*F,e[1]+Math.cos(an)*1.2*s];return[e,w,an]};
 const L1=leg(J.hip??0,J.knee??0),L2=leg(J.hip2??J.hip??0,J.knee2??J.knee??0),A1=arm(J.sh??0,J.el??0),A2=arm(J.sh2??J.sh??0,J.el2??J.el??0);
 // blødt væv (krop)
 softT(crP([[hx-F*.75*s,hy+.2*s],[sh[0]-F*.55*s,sh[1]-.1*s],[neckTop[0]-F*.2*s,neckTop[1]],[neckTop[0]+F*.3*s,neckTop[1]],[sh[0]+F*.75*s,sh[1]+.4*s],[hx+F*.75*s,hy-.2*s],[hx+F*.6*s,hy+.5*s]]),.5*a,22);
 xo(x=>{const lw=s*.26;x.lineCap='round';x.globalAlpha=1;x.strokeStyle=XC.soft;x.lineWidth=s*.62;for(const [k,f] of[L1,L2]){x.beginPath();x.moveTo(hx,hy);x.lineTo(...k);x.lineTo(...f);x.stroke()}
  x.lineWidth=s*.48;for(const [e,w] of[A1,A2]){x.beginPath();x.moveTo(...sh);x.lineTo(...e);x.lineTo(...w);x.stroke()}},.5*a,10);
 xo(x=>{const bone=(p1,p2,w,k1,k2)=>boneD(x,lbP(...p1,...p2,w*s,k1,k2),{w:s*.035});
  // bagerste ben + arm (lidt svagere)
  x.globalAlpha=1;const leg_=(L,dim)=>{const [k,f,an]=L;bone([hx,hy],k,.17,1.6,1.7);bone(k,f,.14,1.8,1.3);const toe=[f[0]+Math.cos(an)*.55*s*F,f[1]-Math.sin(an)*.55*s+.08*s];boneD(x,crP([[f[0]-F*.12*s,f[1]-.05*s],[toe[0],toe[1]-.04*s],[toe[0],toe[1]+.06*s],[f[0]-F*.18*s,f[1]+.12*s]]),{w:s*.03})};
  leg_(L2);
  // rygsøjle
  const nV=12;for(let i=0;i<nV;i++){const u=i/(nV-1),cx=lerp(hx-F*.12*s,top[0]-F*.18*s,u)-F*Math.sin(u*PI)*.18*s,cy=lerp(hy-.1*s,top[1]+.15*s,u);x.save();x.translate(cx,cy);x.rotate(tor*F);boneD(x,rrP(-.14*s,-.09*s,.28*s,.17*s,.05*s),{w:s*.025});x.restore()}
  // bækken
  x.save();x.translate(hx,hy);x.scale(F,1);x.rotate(tor*.3);boneD(x,crP([[-.42*s,-.55*s],[.1*s,-.7*s],[.42*s,-.35*s],[.25*s,0],[.32*s,.32*s],[-.05*s,.38*s],[-.2*s,.1*s],[-.48*s,-.15*s]]),{w:s*.04});hole(x,ellP(.05*s,.12*s,.12*s,.1*s),.6);x.restore();
  // ribben
  x.save();x.translate(top[0],top[1]);x.scale(F,1);x.rotate(tor);for(let i=0;i<9;i++){const yy=.35*s+i*.16*s,w=(.55+Math.sin((i+1)/10*PI)*.35)*s;boneS(x,[[-.2*s,yy],[.1*s,yy-.08*s],[w*.8,yy+.05*s],[w*.9,yy+.25*s]],s*.055)}
  boneS(x,[[.85*s,.35*s],[.92*s,.9*s],[.85*s,1.3*s]],s*.07);boneS(x,[[-.15*s,.2*s],[.6*s,.12*s]],s*.07);x.restore();
  leg_(L1);
  const arm_=(A)=>{const [e,w,an]=A;bone(sh,e,.13,1.8,1.6);bone(e,w,.1,1.8,1.4);handB(x,...w,Math.atan2(Math.cos(an),Math.sin(an)*F),s*.62,{curl:J.curl??.5,spread:.08,side:F})};
  // hals + kranie
  for(let i=0;i<3;i++){const u=i/3;boneD(x,ellP(lerp(top[0],neckTop[0],u),lerp(top[1],neckTop[1],u),.12*s,.08*s),{w:s*.02})}
  arm_(A2);
  skullP(x,neckTop[0]+F*.12*s,neckTop[1]-.62*s,.62*s,{flip:J.flip,tilt:(tor+(J.neck||0))*F,jaw:J.jaw||0,neck:0});
  arm_(A1)},a);
 return{sh,top,neckTop,head:[neckTop[0]+F*.12*s,neckTop[1]-.62*s],hand:A1[1],hand2:A2[1],foot:L1[1],knee:L1[0],elbow:A1[0]}}
