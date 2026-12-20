// TATOVERING – fælles værktøj: stier, blæk-tilstande (stencil → streg → skygge → rødme → hvidt), hud, krop, maskine, håndklæde.
// ---------- farver ----------
const INKRGB='20,22,27',INK=`rgb(${INKRGB})`,RED='#b3212b',PURP='#5a3db4',WINK='#f3e8de';
const ia=a=>`rgba(${INKRGB},${a})`;
function rng(s){let a=(s|0)>>>0||1;return()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^t>>>15,t|1);t^=t+Math.imul(t^t>>>7,t|61);return((t^t>>>14)>>>0)/4294967296}}
const hs=n=>{const r=rng(n*7919+13);r();return r()};
// ---------- SVG-stier som tekst ----------
const f1=v=>Math.round(v*10)/10;
function PL(p,cl){return 'M'+p.map(q=>f1(q[0])+' '+f1(q[1])).join('L')+(cl?'Z':'')}
function CR(p,cl,ten=.5){const n=p.length,g=i=>cl?p[(i+n)%n]:p[Math.max(0,Math.min(n-1,i))],m=cl?n:n-1,k=ten/3;let s='M'+f1(p[0][0])+' '+f1(p[0][1]);
 for(let i=0;i<m;i++){const p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);s+='C'+f1(p1[0]+(p2[0]-p0[0])*k)+' '+f1(p1[1]+(p2[1]-p0[1])*k)+' '+f1(p2[0]-(p3[0]-p1[0])*k)+' '+f1(p2[1]-(p3[1]-p1[1])*k)+' '+f1(p2[0])+' '+f1(p2[1])}return s+(cl?'Z':'')}
function OV(cx,cy,rx,ry=rx){return `M${f1(cx+rx)} ${f1(cy)}A${f1(rx)} ${f1(ry)} 0 1 0 ${f1(cx-rx)} ${f1(cy)}A${f1(rx)} ${f1(ry)} 0 1 0 ${f1(cx+rx)} ${f1(cy)}Z`}
function RC(x,y,w,h){return PL([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],1)}
function ARC(cx,cy,r,a0,a1,ry=r){const x0=cx+r*Math.cos(a0),y0=cy+ry*Math.sin(a0),x1=cx+r*Math.cos(a1),y1=cy+ry*Math.sin(a1);return `M${f1(x0)} ${f1(y0)}A${f1(r)} ${f1(ry)} 0 ${Math.abs(a1-a0)>Math.PI?1:0} ${a1>a0?1:0} ${f1(x1)} ${f1(y1)}`}
function SEG(x0,y0,x1,y1){return `M${f1(x0)} ${f1(y0)}L${f1(x1)} ${f1(y1)}`}
function QS(x0,y0,cx,cy,x1,y1){return `M${f1(x0)} ${f1(y0)}Q${f1(cx)} ${f1(cy)} ${f1(x1)} ${f1(y1)}`}
const SVGNS='http://www.w3.org/2000/svg',SVGR=document.createElementNS(SVGNS,'svg');SVGR.setAttribute('width','1');SVGR.setAttribute('height','1');SVGR.style.cssText='position:absolute;left:-9px;top:-9px';document.body.appendChild(SVGR);
const PCACHE=new Map();
function PD(d){let o=PCACHE.get(d);if(!o){const el=document.createElementNS(SVGNS,'path');el.setAttribute('d',d);SVGR.appendChild(el);o={p:new Path2D(d),el,L:Math.max(.01,el.getTotalLength())};PCACHE.set(d,o)}return o}
function BB(d){const o=PD(d);if(!o.bb){const b=o.el.getBBox();o.bb=[b.x,b.y,b.width,b.height]}return o.bb}
// ---------- blæk-tilstande ----------
// m=mål længde, s=stencil (lilla), f=fyld/skygge, l=streger (med budget → nålen), r=rødme, h=hvidt blæk
let G=null,MODE='f',LB=0,LTOT=0,TIP=null,LDONE=true,FADE=1;
function L(d,w=5,col){const o=PD(d);
 if(MODE==='m'){LTOT+=o.L;return}
 if(MODE==='s'){G.lineWidth=Math.max(1.8,w*.42);G.strokeStyle=PURP;G.stroke(o.p);return}
 if(MODE!=='l'&&MODE!=='r')return;if(LB<=0)return;
 if(MODE==='r'){G.lineWidth=w*2.4+12;G.strokeStyle='#d0503f'}else{G.lineWidth=w;G.strokeStyle=col||INK}
 if(LB>=o.L){G.stroke(o.p);LB-=o.L;if(MODE==='l'&&LB<=0){const pt=o.el.getPointAtLength(o.L),m=G.getTransform();TIP=[m.a*pt.x+m.c*pt.y+m.e,m.b*pt.x+m.d*pt.y+m.f]}return}
 G.setLineDash([LB,o.L+60]);G.stroke(o.p);G.setLineDash([]);
 if(MODE==='l'){const pt=o.el.getPointAtLength(LB),m=G.getTransform();TIP=[m.a*pt.x+m.c*pt.y+m.e,m.b*pt.x+m.d*pt.y+m.f]}LB=0}
const RL=(d,w=5)=>L(d,w,RED);
function F(d,a=1,col,dyn){if(MODE!=='f')return;G.fillStyle=col||ia(a);G.fill(dyn?new Path2D(d):PD(d).p)}
function RF(d,a=1,dyn){F(d,1,a>=1?RED:`rgba(179,33,43,${a})`,dyn)}
function FG(d,gr,dyn){if(MODE!=='f')return;G.fillStyle=gr;G.fill(dyn?new Path2D(d):PD(d).p)}
// lineær/radial gradient i blæk (stop: [pos, alpha] eller [pos, alpha, 'r'] for rødt)
function lg(x0,y0,x1,y1,st){const g=G.createLinearGradient(x0,y0,x1,y1);st.forEach(s=>g.addColorStop(s[0],s[2]?`rgba(179,33,43,${s[1]})`:ia(s[1])));return g}
function rg(x,y,r0,r1,st){const g=G.createRadialGradient(x,y,r0,x,y,r1);st.forEach(s=>g.addColorStop(s[0],s[2]?`rgba(179,33,43,${s[1]})`:ia(s[1])));return g}
// prikskygge (dotwork) inden for en sti
function DOT(d,n,r,a,sd=1,bias){if(MODE!=='f')return;const[bx,by,bw,bh]=BB(d),R=rng(sd);G.save();G.clip(PD(d).p);G.fillStyle=ia(a);G.beginPath();
 for(let i=0;i<n;i++){let x=bx+R()*bw,y=by+R()*bh;if(bias){const v=bias(x,y);if(R()>v)continue}const rr=r*(.6+.8*R());G.moveTo(x+rr,y);G.arc(x,y,rr,0,6.2832)}G.fill();G.restore()}
function SMOKE(rx,ry,a=.3,sd=1,n=9){if(MODE!=='f')return;const R=rng(sd);for(let i=0;i<n;i++){const an=R()*6.283,rr=Math.sqrt(R()),x=Math.cos(an)*rx*rr*.75,y=Math.sin(an)*ry*rr*.75,r=(rx+ry)*.5*(.35+R()*.4),g=G.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,ia(a*(.5+R()*.5)));g.addColorStop(1,ia(0));G.fillStyle=g;G.beginPath();G.arc(x,y,r,0,6.283);G.fill()}}
function HI(d,a=.8,dyn,under){if(MODE!==(under?'u':'h'))return;G.fillStyle=`rgba(243,232,222,${a})`;G.fill(dyn?new Path2D(d):PD(d).p)}
function HIL(d,w=3,a=.8,dyn){if(MODE!=='h')return;G.lineWidth=w;G.strokeStyle=`rgba(243,232,222,${a})`;G.stroke(dyn?new Path2D(d):PD(d).p)}
// levende streg (uden budget): vises først når stregerne er færdige
function S(d,w=4,col,a=1){if(MODE!=='l'||!LDONE)return;G.save();G.globalAlpha*=a;G.lineWidth=w;G.strokeStyle=col||INK;G.stroke(new Path2D(d));G.restore()}
function SF(d,col,a=1){if(MODE!=='f')return;G.save();G.globalAlpha*=a;G.fillStyle=col||INK;G.fill(new Path2D(d));G.restore()}
// bogstaver i tatoveringen
function LT(s,x,y,sz,font,o={}){if(MODE==='m'||MODE==='h')return;G.save();G.font=`${sz}px ${font}`;G.textAlign=o.al||'center';G.textBaseline='alphabetic';G.letterSpacing=(o.ls||0)+'px';
 if(MODE==='s'){G.lineWidth=2.2;G.strokeStyle=PURP;G.strokeText(s,x,y)}
 else if(MODE==='f'){if(o.ol){G.lineWidth=o.ol;G.strokeStyle=INK;G.lineJoin='round';G.strokeText(s,x,y)}G.fillStyle=o.red?RED:INK;G.fillText(s,x,y)}
 else if(MODE==='r'){G.lineWidth=14;G.strokeStyle='#d0503f';G.lineJoin='round';G.strokeText(s,x,y)}G.restore()}
// tekst på en bue (radius r, centrum cx,cy; vinkel a0 midt)
function LTA(s,cx,cy,r,sz,font,o={}){if(MODE==='m'||MODE==='h')return;G.save();G.font=`${sz}px ${font}`;G.letterSpacing=(o.ls||0)+'px';const ws=[...s].map(ch=>G.measureText(ch).width),tot=ws.reduce((a,b)=>a+b,0);let a=-Math.PI/2-tot/r/2;
 [...s].forEach((ch,i)=>{const am=a+ws[i]/2/r;G.save();G.translate(cx+r*Math.cos(am),cy+r*Math.sin(am));G.rotate(am+Math.PI/2);G.textAlign='center';
  if(MODE==='s'){G.lineWidth=2.2;G.strokeStyle=PURP;G.strokeText(ch,0,0)}else if(MODE==='f'){if(o.ol){G.lineWidth=o.ol;G.strokeStyle=INK;G.strokeText(ch,0,0)}G.fillStyle=o.red?RED:INK;G.fillText(ch,0,0)}else{G.lineWidth=14;G.strokeStyle='#d0503f';G.strokeText(ch,0,0)}
  G.restore();a+=ws[i]/r});G.restore()}
// klassisk bånd (banner) med flig – returnerer intet, tegner streg + skygge
function banner(w,h,o={}){const a=w/2,b=h/2,tl=o.tail||80,dp=o.dip||18;
 const front=CR([[-a,-b],[-a*.5,-b-dp*.6],[0,-b-dp],[a*.5,-b-dp*.6],[a,-b]],0)+'L'+f1(a)+' '+f1(b)+CR([[a,b],[a*.5,b-dp*.6],[0,b-dp],[-a*.5,b-dp*.6],[-a,b]],0).replace(/^M[^C]*/,'')+'Z';
 const tailL=PL([[-a+10,-b+18],[-a-tl,-b+30],[-a-tl+34,b*0+18],[-a-tl,b+30],[-a+10,b+20]],1),tailR=PL([[a-10,-b+18],[a+tl,-b+30],[a+tl-34,18],[a+tl,b+30],[a-10,b+20]],1);
 const foldL=PL([[-a,-b],[-a+10,-b+18],[-a+10,b+20],[-a,b]],1),foldR=PL([[a,-b],[a-10,-b+18],[a-10,b+20],[a,b]],1);
 F(tailL,.55);F(tailR,.55);F(foldL,.95);F(foldR,.95);DOT(tailL,160,1.3,.6,7);
 L(tailL,4);L(tailR,4);L(front,5);HI(front,o.hi??.62,0,1);
 const sh=CR([[-a,b-8],[-a*.5,b-dp*.6-8],[0,b-dp-8],[a*.5,b-dp*.6-8],[a,b-8]],0)+'L'+f1(a)+' '+f1(b)+CR([[a,b],[a*.5,b-dp*.6],[0,b-dp],[-a*.5,b-dp*.6],[-a,b]],0).replace(/^M[^C]*/,'')+'Z';F(sh,.3)}
// ---------- hud-tekstur (porer) ----------
function mkSkinTex(S){const c=FIN.mk(S,S),x=c.getContext('2d'),R=rng(77);
 const wrap=(f)=>{for(const dx of[-S,0,S])for(const dy of[-S,0,S]){x.save();x.translate(dx,dy);f();x.restore()}};
 for(let i=0;i<26;i++){const px=R()*S,py=R()*S,r=60+R()*170,dk=R()<.5;wrap(()=>{const g=x.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,dk?'rgba(90,45,25,.10)':'rgba(255,215,180,.08)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(px-r,py-r,r*2,r*2)})}
 for(let i=0;i<520;i++){const px=R()*S,py=R()*S,l=5+R()*16,an=R()*6.28,cv=(R()-.5)*6;wrap(()=>{x.strokeStyle=`rgba(80,40,22,${.05+R()*.07})`;x.lineWidth=.8;x.beginPath();x.moveTo(px,py);x.quadraticCurveTo(px+Math.cos(an)*l/2+cv,py+Math.sin(an)*l/2-cv,px+Math.cos(an)*l,py+Math.sin(an)*l);x.stroke()})}
 for(let i=0;i<3400;i++){const px=R()*S,py=R()*S,r=.45+R()*1.05;wrap(()=>{x.fillStyle=`rgba(255,226,200,${.10+R()*.08})`;x.beginPath();x.arc(px+.6,py+.7,r*1.1,0,6.28);x.fill();x.fillStyle=`rgba(70,34,18,${.22+R()*.22})`;x.beginPath();x.arc(px,py,r,0,6.28);x.fill()})}
 for(let i=0;i<5;i++){const px=R()*S,py=R()*S,r=1.6+R()*2.2;wrap(()=>{x.fillStyle='rgba(60,28,14,.55)';x.beginPath();x.arc(px,py,r,0,6.28);x.fill()})}
 return c}
// ---------- maskine i sort nitril-handske ----------
function machine(X,x,y,k,t,o={}){const R=rng(Math.round(t*30)*13+5),j=o.still?0:1,jx=(R()-.5)*1.8*j,jy=(R()-.5)*1.8*j;
 X.save();X.translate(x+jx,y+jy);X.scale(k,k);X.rotate(.8);
 const cap=(u0,v0,u1,v1,w,w1=w)=>{const dx=u1-u0,dy=v1-v0,l=Math.hypot(dx,dy),ux=dx/l,uy=dy/l,nx=-uy,ny=ux,a=Math.atan2(ny,nx);X.moveTo(u0+nx*w/2,v0+ny*w/2);X.lineTo(u1+nx*w1/2,v1+ny*w1/2);X.arc(u1,v1,w1/2,a,a+Math.PI,true);X.lineTo(u0-nx*w/2,v0-ny*w/2);X.arc(u0,v0,w/2,a+Math.PI,a,true);X.closePath()};
 const WR=[[340,92],[340+.9*900,92+.44*900]];
 const shapes=()=>{X.beginPath();cap(4,0,392,0,42);X.moveTo(0,0);X.ellipse(306,78,128,92,.3,0,6.29);cap(WR[0][0],WR[0][1],WR[1][0],WR[1][1],168,200);cap(284,10,112,-16,34);cap(248,94,128,26,36);cap(318,150,240,160,46)};
 if(o.shadow){X.fillStyle='rgba(30,12,4,1)';shapes();X.fill();X.restore();return}
 // ledning
 X.lineCap='round';X.strokeStyle='#0d0d0f';X.lineWidth=12;X.beginPath();X.moveTo(388,0);X.bezierCurveTo(500,-20,600,40,700,-40);X.stroke();X.strokeStyle='rgba(255,255,255,.16)';X.lineWidth=3;X.beginPath();X.moveTo(392,-4);X.bezierCurveTo(500,-24,598,34,696,-46);X.stroke();
 // langfinger under grebet
 X.fillStyle='#141518';X.beginPath();cap(232,52,150,24,32);X.fill();
 // krop
 let g=X.createLinearGradient(0,-22,0,22);g.addColorStop(0,'#2a2c31');g.addColorStop(.28,'#8b8f97');g.addColorStop(.45,'#3a3d43');g.addColorStop(1,'#111214');
 X.fillStyle=g;X.beginPath();X.roundRect(200,-22,192,44,10);X.fill();X.fillStyle='#0c0c0e';X.fillRect(372,-22,6,44);X.fillStyle='rgba(120,220,255,.75)';X.fillRect(352,-21,5,42);
 g=X.createLinearGradient(0,-19,0,19);g.addColorStop(0,'#1b1c1f');g.addColorStop(.3,'#4c4f55');g.addColorStop(.55,'#1d1e21');g.addColorStop(1,'#09090a');X.fillStyle=g;X.beginPath();X.roundRect(68,-19,140,38,6);X.fill();
 X.strokeStyle='rgba(255,255,255,.13)';X.lineWidth=1.4;for(let u=74;u<204;u+=7){X.beginPath();X.moveTo(u,-17);X.lineTo(u+6,17);X.stroke()}
 X.fillStyle='rgba(228,230,236,.82)';X.beginPath();X.moveTo(12,-4.5);X.lineTo(58,-14);X.lineTo(72,-16);X.lineTo(72,16);X.lineTo(58,14);X.lineTo(12,4.5);X.closePath();X.fill();X.strokeStyle='rgba(60,60,70,.6)';X.lineWidth=1.5;X.stroke();
 X.fillStyle='#b3212b';X.fillRect(58,-15,7,30);X.strokeStyle='#2a2a2e';X.lineWidth=2.2;X.beginPath();X.moveTo(-1,0);X.lineTo(64,0);X.stroke();X.fillStyle='rgba(255,255,255,.55)';X.fillRect(22,-6,34,2.4);
 // ærme (mørk stof) og handske-manchet
 g=X.createLinearGradient(330,96-120,330+120,96+120);g.addColorStop(0,'#2a2b30');g.addColorStop(1,'#0e0e10');X.fillStyle=g;X.beginPath();cap(WR[0][0]+.9*210,WR[0][1]+.44*210,WR[1][0],WR[1][1],186,204);X.fill();
 X.strokeStyle='rgba(255,255,255,.06)';X.lineWidth=2;for(let i=0;i<6;i++){const u=.3+i*.1;X.beginPath();X.moveTo(WR[0][0]+(WR[1][0]-WR[0][0])*u-36,WR[0][1]+(WR[1][1]-WR[0][1])*u+80);X.lineTo(WR[0][0]+(WR[1][0]-WR[0][0])*u+36,WR[0][1]+(WR[1][1]-WR[0][1])*u-80);X.stroke()}
 // handske: håndryg, håndled
 g=X.createRadialGradient(270,40,10,310,90,200);g.addColorStop(0,'#33353c');g.addColorStop(.5,'#16171b');g.addColorStop(1,'#08080a');X.fillStyle=g;X.beginPath();X.ellipse(306,78,128,92,.3,0,6.29);cap(WR[0][0],WR[0][1],WR[0][0]+.9*225,WR[0][1]+.44*225,168,180);X.fill();
 X.fillStyle='#0d0e10';X.beginPath();cap(318,150,240,160,46);X.fill();
 X.strokeStyle='rgba(255,255,255,.07)';X.lineWidth=9;X.beginPath();X.moveTo(WR[0][0]+.9*218-40,WR[0][1]+.44*218+86);X.lineTo(WR[0][0]+.9*218+42,WR[0][1]+.44*218-86);X.stroke();
 // tommel + pegefinger
 g=X.createLinearGradient(0,20,0,110);g.addColorStop(0,'#2c2e34');g.addColorStop(1,'#0d0d10');X.fillStyle=g;X.beginPath();cap(248,94,128,26,36,32);X.fill();
 g=X.createLinearGradient(0,-36,0,18);g.addColorStop(0,'#3a3c43');g.addColorStop(.5,'#17181c');g.addColorStop(1,'#0b0b0d');X.fillStyle=g;X.beginPath();cap(284,10,112,-16,34,30);X.fill();
 // glans på nitril
 X.lineCap='round';X.strokeStyle='rgba(255,255,255,.42)';X.lineWidth=3.5;X.beginPath();X.moveTo(262,-6);X.quadraticCurveTo(190,-22,124,-27);X.stroke();X.lineWidth=2.6;X.beginPath();X.moveTo(232,78);X.quadraticCurveTo(186,52,140,36);X.stroke();
 X.strokeStyle='rgba(255,255,255,.2)';X.lineWidth=7;X.beginPath();X.ellipse(306,78,108,72,.3,-2.7,-1.3);X.stroke();X.fillStyle='rgba(255,255,255,.28)';X.beginPath();X.ellipse(122,-22,8,3.5,.1,0,6.28);X.fill();
 X.strokeStyle='rgba(0,0,0,.55)';X.lineWidth=2;X.beginPath();X.moveTo(214,-10);X.quadraticCurveTo(218,0,212,8);X.stroke();X.beginPath();X.moveTo(180,52);X.quadraticCurveTo(188,40,184,30);X.stroke();
 X.restore()}
// ---------- køkkenrulle i handske (til loop-afslutningen) ----------
function towel(X,x,y,t){X.save();X.translate(x,y);X.rotate(-.05);const R=rng(91);
 X.fillStyle='rgba(20,8,2,.4)';X.filter=`blur(${22*SC}px)`;X.fillRect(-230,-560,500,1120);X.filter='none';
 const sh=new Path2D(CR([[-250,-540],[-60,-556],[150,-548],[262,-520],[254,-200],[270,120],[256,520],[60,548],[-140,540],[-262,520],[-250,200],[-266,-160]],1));
 X.fillStyle='#f5f2ec';X.fill(sh);X.save();X.clip(sh);
 for(let i=0;i<9;i++){const yy=-520+i*130+R()*40,g=X.createLinearGradient(0,yy-50,0,yy+50);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(.5,`rgba(70,60,50,${.06+R()*.08})`);g.addColorStop(.55,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(-300,yy-50,600,100)}
 X.fillStyle='rgba(0,0,0,.06)';for(let i=-260;i<270;i+=18)for(let j=-560;j<560;j+=18){X.beginPath();X.arc(i+(j%36?9:0),j,2.2,0,6.28);X.fill()}
 for(let i=0;i<9;i++){const px=-170+R()*340,py=-420+R()*840,r=24+R()*60;const g=X.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,'rgba(28,30,36,.5)');g.addColorStop(1,'rgba(28,30,36,0)');X.fillStyle=g;X.beginPath();X.ellipse(px,py,r*1.8,r*.5,-.4+R()*.3,0,6.28);X.fill()}
 const eg=X.createLinearGradient(-260,0,260,0);eg.addColorStop(0,'rgba(0,0,0,.12)');eg.addColorStop(.15,'rgba(0,0,0,0)');eg.addColorStop(.85,'rgba(0,0,0,0)');eg.addColorStop(1,'rgba(0,0,0,.18)');X.fillStyle=eg;X.fillRect(-300,-600,600,1200);X.restore();
 // handske: håndryg øverst, fingrene krummer ind over kanten
 let hg=X.createRadialGradient(-40,-660,20,0,-620,260);hg.addColorStop(0,'#3a3c43');hg.addColorStop(.5,'#18191d');hg.addColorStop(1,'#08080a');X.fillStyle=hg;X.beginPath();X.ellipse(10,-650,210,120,-.08,0,6.29);X.fill();
 for(let i=0;i<4;i++){const fx=-138+i*88,fy=-520+Math.abs(i-1.5)*10,g=X.createLinearGradient(fx-34,0,fx+34,0);g.addColorStop(0,'#34363d');g.addColorStop(.45,'#18191d');g.addColorStop(1,'#0a0a0c');X.fillStyle=g;X.beginPath();X.roundRect(fx-34,fy-110,68,150,30);X.fill();
  X.strokeStyle='rgba(255,255,255,.34)';X.lineWidth=4;X.beginPath();X.moveTo(fx-14,fy-90);X.lineTo(fx-14,fy+10);X.stroke();X.strokeStyle='rgba(0,0,0,.6)';X.lineWidth=2;X.beginPath();X.moveTo(fx-24,fy-40);X.quadraticCurveTo(fx,fy-30,fx+24,fy-40);X.stroke()}
 X.strokeStyle='rgba(255,255,255,.18)';X.lineWidth=8;X.beginPath();X.ellipse(10,-650,180,96,-.08,-2.8,-1.6);X.stroke();
 X.restore()}
// ---------- studie-baggrund ----------
function studio(X,t,par=[0,0]){const g=X.createLinearGradient(0,0,0,H);g.addColorStop(0,'#2b211b');g.addColorStop(.6,'#191310');g.addColorStop(1,'#0f0b09');X.fillStyle=g;X.fillRect(0,0,W,H);
 const R=rng(5);for(let i=0;i<14;i++){const x=R()*W+par[0]*(.2+R()*.3),y=R()*H+par[1]*(.2+R()*.3),r=40+R()*110,c=R()<.6?'255,190,120':'255,120,90';const gg=X.createRadialGradient(x,y,0,x,y,r);gg.addColorStop(0,`rgba(${c},${.10+R()*.12})`);gg.addColorStop(.7,`rgba(${c},${.05})`);gg.addColorStop(1,`rgba(${c},0)`);X.fillStyle=gg;X.beginPath();X.arc(x,y,r,0,6.29);X.fill()}}
