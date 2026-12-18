// DECEMBER v2 "SNENAT" – verdenens byggeklodser (én-tagning). Tegner i den globale kontekst X, verdens-enheder:
// fortov-kant y=0, facader opad (negativ y), fortov 0..150, kantsten, vej 170..560, sne-vold forrest.
// ---------- mønstre ----------
const BRICK=(()=>{const cv=FIN.mk(160,80),x=cv.getContext('2d');x.fillStyle='rgba(0,0,0,0)';x.clearRect(0,0,160,80);
 const r=R(77);for(let row=0;row<2;row++)for(let i=-1;i<3;i++){const ox=row?40:0;x.fillStyle=`rgba(${70+r()*30},${38+r()*16},${40+r()*14},${.35+r()*.3})`;x.fillRect(ox+i*80+3,row*40+3,74,34)}
 x.strokeStyle='rgba(0,0,0,.35)';x.lineWidth=3;for(let row=0;row<=2;row++){x.beginPath();x.moveTo(0,row*40);x.lineTo(160,row*40);x.stroke()}return M.createPattern(cv,'repeat')})();
const PLAST=(()=>{const cv=FIN.mk(256,256),x=cv.getContext('2d');const r=R(91);for(let i=0;i<900;i++){x.fillStyle=`rgba(${r()<.5?255:0},${r()<.5?255:0},255,${r()*.05})`;x.beginPath();x.arc(r()*256,r()*256,1+r()*5,0,TAU);x.fill()}
 for(let i=0;i<14;i++){const xx=r()*256;const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,'rgba(0,0,0,.08)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(xx,0,3+r()*6,256)}return M.createPattern(cv,'repeat')})();
// ---------- lys-tilstand (lysdæmper i S1-verset) ----------
function LIGHTS(t){const d1=wt(22,'dæmper'),d2=wt(22,'dæmpe',2),on=wt(23,'tændt');
 if(t<d1-.1||t>=on+.6)return 1;if(t<on)return t<d2?lerp(1,.38,eo(lin(t,d1-.1,d1+.25))):lerp(.38,.06,eo(lin(t,d2-.05,d2+.3)));return lerp(.06,1,eo(lin(t,on,on+.45)))}
// kæde: lys tænder fra venstre mod højre på "tændt"
function LIGHTSX(t,x){const on=wt(23,'tændt');if(t<on||t>on+1.2)return LIGHTS(t);const k=lin(t,on+((x-13000)/1800)*.5,on+((x-13000)/1800)*.5+.12);return lerp(.06,1,k)}
// ---------- himmel ----------
function sky(t,C){M.setTransform(SC,0,0,SC,0,0);const g=M.createLinearGradient(0,0,0,H);g.addColorStop(0,'#03060d');g.addColorStop(.55,'#0b1424');g.addColorStop(1,'#1a2840');M.fillStyle=g;M.fillRect(0,0,W,H);
 const r=R(5);for(let i=0;i<120;i++){const x=r()*W,y=r()*1300,a=.25+.5*r()*(.6+.4*Math.sin(t*2+i));M.fillStyle=`rgba(220,232,255,${a*.6})`;M.fillRect(x,y,2,2)}
 // måne (fast på himlen, langt væk)
 const mx=830,my=560+(C.y+400)*.03;X=M;glow(mx,my,330,'#bcd4ff',.55);circ(mx,my,74,'#e9eef5');circ(mx+18,my-12,18,'rgba(160,175,200,.35)');circ(mx-24,my+20,12,'rgba(160,175,200,.3)')}
// ---------- fjern by: periode P=WD/8 ----------
const SKP=WD/8;
const SKY_B=(()=>{const r=R(311),out=[];let x=0;while(x<SKP){const w=140+r()*260,h=500+r()*1100;out.push({x,w,h,sd:Math.floor(r()*1e4),sp:r()<.12});x+=w+r()*30}return out})();
function skyline(t,C){X=M;const z=C.z,xc=C.x*.5,yc=C.y*.6,x0=xc-650/z,x1=xc+650/z; for(let k=Math.floor(x0/SKP)-1;k<=Math.floor(x1/SKP)+1;k++)for(const b of SKY_B){const bx=b.x+k*SKP;if(bx>x1||bx+b.w<x0)continue;
  const top=-200-b.h;rect(bx,top,b.w,1900+b.h,'#0d1726');if(b.sp){poly([[bx+b.w*.4,top],[bx+b.w*.5,top-260],[bx+b.w*.6,top]],'#0d1726')}
  rect(bx,top-8,b.w,10,'rgba(200,220,240,.25)');
  const r=R(b.sd);for(let yy=top+40;yy<1200;yy+=70)for(let xx=bx+20;xx<bx+b.w-20;xx+=48){if(r()<.16)rect(xx,yy,18,26,`rgba(255,190,110,${.35+r()*.4})`)}}
 // dis over byen
 const g=X.createLinearGradient(0,-1400,0,400);g.addColorStop(0,'rgba(30,45,70,0)');g.addColorStop(1,'rgba(40,58,88,.55)');X.fillStyle=g;X.fillRect(x0,-1400,x1-x0,1900)}
// ---------- sne-kant på hylder/tage ----------
function snowCap(x0,x1,y,th=22,sd=1){const r=R(sd);X.fillStyle=SNOW;X.beginPath();X.moveTo(x0-6,y+4);const n=Math.max(2,Math.floor((x1-x0)/40));
 for(let i=0;i<=n;i++){const x=lerp(x0-6,x1+6,i/n);X.lineTo(x,y-th*(.6+.4*r()))}X.lineTo(x1+6,y+4);X.closePath();X.fill();rect(x0-4,y,x1-x0+8,4,'rgba(130,155,180,.7)')}
function icicles(x0,x1,y,len=60,sd=3,skip=-1){const r=R(sd);X.fillStyle='rgba(205,232,248,.85)';for(let x=x0+10,i=0;x<x1;x+=18+r()*26,i++){if(i===skip)continue;const l=len*(.3+r()*.9);X.beginPath();X.moveTo(x-5,y);X.lineTo(x+5,y);X.lineTo(x+.5,y+l);X.closePath();X.fill()}}
// ---------- vindue ----------
// k = hvor tændt (0..1); o.room(cx,cy,w,h) tegner indhold; o.curt = gardin-lukning 0..1
function win(cx,cy,w,h,k,o={}){const x=cx-w/2,y=cy-h/2;rect(x-12,y-12,w+24,h+24,'#0a0e16');
 if(k>.02){const g=X.createLinearGradient(0,y,0,y+h);g.addColorStop(0,mix('#141b28',o.col1||'#ffcf86',k));g.addColorStop(1,mix('#0d121c',o.col2||'#d27a34',k));X.fillStyle=g;X.fillRect(x,y,w,h);
  X.save();X.beginPath();X.rect(x,y,w,h);X.clip();if(o.room)o.room(cx,cy,w,h,k);else{const r=R(Math.floor(cx*7+cy));if(r()<.5)ell(cx+(r()-.5)*w*.5,y+h*.3,w*.18,h*.08,`rgba(255,240,200,${.5*k})`);
   if(r()<.35)rect(x+w*(.15+r()*.4),y+h*.55,w*.3,h*.45,`rgba(40,22,14,${.55*k})`)}
  const cu=o.curt??(R(Math.floor(cx+cy*3))()<.5?.18:0);if(cu>0){rect(x,y,w*cu*.5+w*.08,h,`rgba(120,40,30,${.75*k})`);rect(x+w-(w*cu*.5+w*.08),y,w*cu*.5+w*.08,h,`rgba(120,40,30,${.75*k})`)}
  X.restore()}
 else{rect(x,y,w,h,'#0c1320');poly([[x+w*.15,y],[x+w*.45,y],[x+w*.05,y+h*.6],[x,y+h*.6],[x,y+h*.3]],'rgba(80,110,150,.18)')}
 rect(cx-4,y,8,h,'#0a0e16');rect(x,y+h*.38,w,7,'#0a0e16');
 rect(x-18,y+h+10,w+36,14,'#1a2230');snowCap(x-18,x+w+18,y+h+10,16,Math.floor(cx+cy));
 if(k>.05&&!o.noglow)glow(cx,cy,Math.max(w,h)*1.05,'#ffb060',.42*k)}
// ---------- bygning ----------
// o: x,w,floors,gh,col,brick,cols[],ww,wh,lit(f,i)->0..1,roof:'flat'|'pitch',chim[]
function bld(o,t){const gh=o.gh??440,fh=o.fh??360,top=-(gh+o.floors*fh),x=o.x,w=o.w;
 rect(x,top,w,-top,o.col);X.save();X.fillStyle=o.brick?BRICK:PLAST;X.globalAlpha=o.brick?.85:1;X.fillRect(x,top,w,-top);X.restore();
 // kant-skygge
 const g=X.createLinearGradient(x,0,x+w,0);g.addColorStop(0,'rgba(0,0,0,.35)');g.addColorStop(.08,'rgba(0,0,0,0)');g.addColorStop(.92,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.3)');X.fillStyle=g;X.fillRect(x,top,w,-top);
 // etagebånd med sne
 for(let f=0;f<=o.floors;f++){const y=-gh-f*fh;rect(x,y-6,w,14,'rgba(0,0,0,.25)');if(f<o.floors)snowCap(x,x+w,y-6,10,f*13+x)}
 const L=LIGHTS(t);
 for(let f=1;f<=o.floors;f++){const cy=-gh-(f-1)*fh-fh/2;(o.cols||[]).forEach((cx,i)=>{let k=o.lit?o.lit(f,i):(R(Math.floor(x*.37+f*31+i*7))()<(o.litp??.42)?1:0);
  if(o.special&&o.special(f,i,cx,cy))return;win(cx,cy,o.ww||150,o.wh||210,k*LIGHTSX(t,cx))})}
 // tag
 rect(x-20,top-28,w+40,30,'#0b101a');snowCap(x-24,x+w+24,top-28,34,x*3);
 (o.chim||[]).forEach(cx=>{rect(cx-34,top-190,68,165,'#151c29');rect(cx-42,top-200,84,18,'#0b101a');snowCap(cx-44,cx+44,top-200,22,cx)});
 if(o.ground)o.ground(t)}
// ---------- gadelygte ----------
function lamp(x,h=900,k=1,dir=1){X.save();rect(x-9,-h,18,h,'#0b0f17');rect(x-16,-60,32,60,'#0b0f17');
 X.strokeStyle='#0b0f17';X.lineWidth=12;X.beginPath();X.moveTo(x,-h+20);X.quadraticCurveTo(x,-h-40,x+dir*90,-h-34);X.stroke();
 const hx=x+dir*110,hy=-h-30;poly([[hx-40,hy-10],[hx+40,hy-10],[hx+28,hy+24],[hx-28,hy+24]],'#0b0f17');snowCap(hx-42,hx+42,hy-10,14,x);
 ell(hx,hy+26,26,8,mix('#2a2416','#fff0c8',k));
 if(k>.02){glow(hx,hy+20,320,'#ffb45a',.9*k);glow(hx,hy+20,90,'#fff3d0',.8*k);
  X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(0,hy,0,0);g.addColorStop(0,`rgba(255,190,110,${.16*k})`);g.addColorStop(1,`rgba(255,190,110,${.04*k})`);X.fillStyle=g;
  X.beginPath();X.moveTo(hx-26,hy+24);X.lineTo(hx+26,hy+24);X.lineTo(hx+260,90);X.lineTo(hx-260,90);X.closePath();X.fill();X.restore();
  glowE(hx,70,340,70,'#ffc070',.7*k)}
 X.restore();return[hx,hy]}
// ---------- jord: fortov, kantsten, vej (eller kanal), sne-vold ----------
function isCanal(x){const m=((x%WD)+WD)%WD;return m>15200&&m<16600}
function ground(t,C){const z=C.z,x0=C.x-720/z,x1=C.x+720/z;
 // fortov
 let g=X.createLinearGradient(0,0,0,170);g.addColorStop(0,'#aebdcc');g.addColorStop(.3,'#c8d5e2');g.addColorStop(1,'#8d9fb3');X.fillStyle=g;X.fillRect(x0,0,x1-x0,160);
 const r=R(3);for(let x=Math.floor(x0/90)*90;x<x1;x+=90){const rr=R(Math.floor(x));ell(x+rr()*60,40+rr()*90,30+rr()*40,5,'rgba(110,130,155,.25)')}
 rect(x0,150,x1-x0,22,'#56677c');snowCap(x0,x1,152,12,9);
 // vej
 g=X.createLinearGradient(0,172,0,560);g.addColorStop(0,'#0c121b');g.addColorStop(1,'#111a26');X.fillStyle=g;X.fillRect(x0,172,x1-x0,400);
 X.fillStyle='rgba(150,170,195,.16)';for(let x=Math.floor(x0/200)*200;x<x1;x+=200){const rr=R(Math.floor(x/200));X.fillRect(x,300+rr()*8,200,10);X.fillRect(x,440+rr()*8,200,12)}
 // kanal-stykker
 for(let k=Math.floor(x0/WD)-1;k<=Math.floor(x1/WD)+1;k++){const a=15200+k*WD,b=16600+k*WD;if(b<x0||a>x1)continue;canalWater(t,a,b)}
 // sne-vold forrest
 X.fillStyle='#d7e2ec';X.beginPath();X.moveTo(x0,2000);for(let x=Math.floor(x0/60)*60;x<=x1+60;x+=60){const rr=R(Math.floor(x/60)*7);X.lineTo(x,560+rr()*26+(isCanal(x)?200:0))}X.lineTo(x1+60,2000);X.closePath();X.fill();
 g=X.createLinearGradient(0,560,0,900);g.addColorStop(0,'rgba(90,115,145,0)');g.addColorStop(1,'rgba(40,55,80,.55)');X.fillStyle=g;X.fillRect(x0,560,x1-x0,1500)}
// ---------- figur med kantlys (rim) ----------
function rimDraw(fn,side=1,rim=AMB,k=9){const T=X.getTransform();PX.setTransform(1,0,0,1,0,0);PX.globalCompositeOperation='source-over';PX.clearRect(0,0,PL.width,PL.height);
 PX.setTransform(T);const keep=X;X=PX;fn(rim);PX.globalCompositeOperation='source-atop';PX.translate(-side*k,k*.45);fn(INK);PX.globalCompositeOperation='source-over';X=keep;
 X.save();X.setTransform(1,0,0,1,0,0);X.drawImage(PL,0,0);X.restore()}
function person(x,y,s,o={}){rimDraw(col=>{fig(x,y,s,{...o,col:o.dress&&col===INK?INK:col,dress:o.dress?(col===INK?o.dress:col):undefined});if(o.extra)o.extra(col)},o.side??1,o.rim||AMB,o.rk??9)}
// kontaktskygge på sne
// skygge-silhuet (ensartet, uden overlap-pletter) via lag
function flatDraw(fn,col,a){const T=X.getTransform();PX.setTransform(1,0,0,1,0,0);PX.clearRect(0,0,PL.width,PL.height);PX.setTransform(T);const keep=X;X=PX;fn(col);X=keep;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=a;X.drawImage(PL,0,0);X.restore()}
function footShadow(x,y,w=120){ell(x,y+4,w,14,'rgba(20,30,45,.45)')}
// ---------- bil (side) ----------
// o: dir(1=kører mod højre), heads, brake, beam, lit, snow, win (rude-højde 0..1 for bagerste rude)
function car(x,y,s,o={}){const d=o.dir||1;X.save();X.translate(x,y);X.scale(s*d,s);
 ell(0,8,330,26,'rgba(10,15,25,.6)');
 const body='#141b27';poly([[-320,-30],[-318,-120],[-250,-140],[-150,-150],[-80,-250],[110,-255],[190,-150],[300,-130],[330,-80],[330,-30]],body);
 // ruder
 const wc=o.lit?'#3a3326':'#1c2a3c';poly([[-140,-152],[-72,-238],[10,-240],[10,-152]],wc);poly([[22,-152],[22,-240],[104,-240],[170,-152]],wc);
 if(o.heads){const hs=[[-110,-170],[-60,-200],[-20,-185],[40,-195],[80,-175],[130,-168]];X.save();X.beginPath();X.rect(-150,-245,330,95);X.clip();
  const dk=(o.duck||0)*95;hs.slice(0,o.heads).forEach(([hx,hy],i)=>{const b=Math.sin((o.t||0)*9+i*1.7)*5*(1-(o.duck||0))+dk;circ(hx,hy+b,30,'#07090d');if(o.mask)rect(hx+3,hy+b-11,24,6,'rgba(215,228,242,.7)');else circ(hx+12,hy+b-8,6,'rgba(255,200,120,.25)')});X.restore()}
 if(o.win!==undefined){const k=o.win;rect(22,-152-88*k,82+60*0,88*k,'rgba(120,150,180,.35)')}
 // tag-sne
 if(o.snow!==0){X.fillStyle=SNOW;X.beginPath();X.moveTo(-84,-248);X.quadraticCurveTo(15,-290,112,-252);X.closePath();X.fill();snowCap(-310,-160,-138,14,5)}
 // hjul
 [-200,200].forEach(wx=>{circ(wx,-30,62,'#07090d');circ(wx,-30,30,'#2a3242')});
 // lygter
 ell(318,-95,14,10,'#fff3d0');ell(-318,-92,10,14,o.brake?'#ff5040':'#7a1a14');X.restore();
 const fx=x+d*318*s,fy=y-95*s;glow(fx,fy,140*s,'#fff0c8',.8);if(o.beam){X.save();X.globalCompositeOperation='lighter';const g=X.createLinearGradient(fx,0,fx+d*900*s,0);g.addColorStop(0,`rgba(255,240,200,${.35*o.beam})`);g.addColorStop(1,'rgba(255,240,200,0)');X.fillStyle=g;
  X.beginPath();X.moveTo(fx,fy-10*s);X.lineTo(fx+d*900*s,fy-160*s);X.lineTo(fx+d*900*s,fy+130*s);X.closePath();X.fill();X.restore()}
 const bx=x-d*318*s;glow(bx,fy,(o.brake?260:90)*s,'#ff3a2a',o.brake?.95:.45)}
// ---------- skærm-effekter: sne i to lag, flash, frost, blade ----------
const SNP=[1260*15/WD,1260*10/WD];// parallakse (hele omgange over WD -> loop)
function snowLayer(t,C,n,p,szA,szB,blur,sd,dens=1){const P=TOTAL,ox=C.x*p,oy=C.y*.6;
 for(let j=0;j<n*dens;j++){const r=R(j*37+sd),laps=3+Math.floor(r()*5),x0=r()*1260,y0=r()*2100,sz=szA+r()*(szB-szA),k=10+(j%9);
  let x=((x0-ox+Math.sin(TAU*k*t/P+j)*30)%1260+1260)%1260-90,y=(((y0+laps*2100*t/P-oy)%2100)+2100)%2100-90;
  if(blur){X.fillStyle=`rgba(235,242,250,${.35})`;X.beginPath();X.arc(x,y,sz,0,TAU);X.fill()}else{X.fillStyle=`rgba(240,246,252,${.55+r()*.4})`;X.beginPath();X.arc(x,y,sz,0,TAU);X.fill()}}}
function screenFX(t,C){X=M;const dens=SNOWDENS(t);
 snowLayer(t,C,110,SNP[1],1.6,3.6,0,11,dens);snowLayer(t,C,46,SNP[0],4,8,0,23,dens);snowLayer(t,C,9,SNP[0]*1.0,16,30,1,41,dens);
 const dk=1-LIGHTS(t);if(dk>0){M.fillStyle=`rgba(2,4,9,${.55*dk})`;M.fillRect(0,0,W,H)}
 FXEXTRA(t,C)}
