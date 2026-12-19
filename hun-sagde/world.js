// "HUN SAGDE" – DUKKEHUSET: tre københavnske opgangshuse skåret op (facaden fjernet), set forfra.
// Verdens-enheder: etage-gulvets forkant FL[e] (0, -640, -1280, -1920). Etagedækket er et sort, skraveret snit under gulvet.
// Ringen: x i [0, WD). B1 0–3300 (hendes opgang), B2 3300–7700 (hans hus, tagterrasse), B3 7700–WD (kvist + dukkeværelse).
const FL=[0,-640,-1280,-1920],SLAB=44,CEIL=596,FB=58,CB=30;// gulvbånd og loftsbånd giver dybde (2,5D)
const BLD=[{x0:0,x1:3300,roof:'tile',col:'#2a1f22'},{x0:3300,x1:7700,roof:'flat',col:'#20252e'},{x0:7700,x1:WD,roof:'tile',col:'#2b2320'}];
// ---------- mønstre ----------
function pat(w,h,fn){const cv=FIN.mk(w,h),x=cv.getContext('2d');fn(x,R(w*7+h));return M.createPattern(cv,'repeat')}
const HATCH=pat(24,24,(x)=>{x.fillStyle='#0b0b0d';x.fillRect(0,0,24,24);x.strokeStyle='rgba(120,110,100,.35)';x.lineWidth=2;x.beginPath();x.moveTo(-4,28);x.lineTo(28,-4);x.moveTo(-16,16);x.lineTo(16,-16);x.moveTo(8,40);x.lineTo(40,8);x.stroke()});
const WALLP={
 rose:pat(90,120,(x,r)=>{x.fillStyle='#b86f73';x.fillRect(0,0,90,120);x.fillStyle='rgba(255,220,210,.22)';for(const [a,b] of [[22,30],[67,90]]){x.beginPath();x.ellipse(a,b,9,13,0,0,7);x.fill();x.fillRect(a-1,b+12,2,16)}x.fillStyle='rgba(80,20,30,.18)';x.fillRect(44,0,2,120)}),
 tile:pat(60,60,(x)=>{x.fillStyle='#cfd8c8';x.fillRect(0,0,60,60);x.strokeStyle='rgba(70,90,80,.45)';x.lineWidth=3;x.strokeRect(1.5,1.5,57,57);x.fillStyle='rgba(255,255,255,.18)';x.fillRect(6,6,20,6)}),
 opgang:pat(80,80,(x,r)=>{x.fillStyle='#d9c79e';x.fillRect(0,0,80,80);for(let i=0;i<60;i++){x.fillStyle=`rgba(120,100,60,${r()*.12})`;x.fillRect(r()*80,r()*80,2,2)}}),
 grey:pat(70,70,(x,r)=>{x.fillStyle='#5f6b78';x.fillRect(0,0,70,70);x.fillStyle='rgba(255,255,255,.06)';x.fillRect(0,0,35,70)}),
 wood:pat(120,40,(x,r)=>{x.fillStyle='#7a5638';x.fillRect(0,0,120,40);x.strokeStyle='rgba(40,22,10,.5)';x.lineWidth=2;x.beginPath();x.moveTo(0,39);x.lineTo(120,39);x.moveTo(60,0);x.lineTo(60,40);x.stroke();for(let i=0;i<6;i++){x.strokeStyle=`rgba(50,30,15,${.15+r()*.15})`;x.beginPath();x.moveTo(0,8+i*5);x.bezierCurveTo(40,4+i*5+r()*6,80,12+i*5,120,6+i*5);x.stroke()}}),
 pink:pat(80,80,(x)=>{x.fillStyle='#e6a8be';x.fillRect(0,0,80,80);x.fillStyle='rgba(255,255,255,.35)';for(const [a,b] of [[20,20],[60,60]]){x.beginPath();x.arc(a,b,6,0,7);x.fill()}}),
 green:pat(100,100,(x,r)=>{x.fillStyle='#3e5a4a';x.fillRect(0,0,100,100);x.strokeStyle='rgba(220,200,150,.14)';x.lineWidth=2;for(let i=0;i<100;i+=25){x.beginPath();x.moveTo(i,0);x.lineTo(i,100);x.stroke()}}),
 blue:pat(80,80,(x)=>{x.fillStyle='#41506a';x.fillRect(0,0,80,80);x.fillStyle='rgba(255,255,255,.07)';x.fillRect(38,0,4,80)}),
 ochre:pat(80,80,(x)=>{x.fillStyle='#a3803e';x.fillRect(0,0,80,80);x.fillStyle='rgba(255,240,200,.1)';x.fillRect(0,38,80,4)}),
 teal:pat(80,80,(x)=>{x.fillStyle='#3d6c6e';x.fillRect(0,0,80,80);x.fillStyle='rgba(255,255,255,.08)';x.beginPath();x.arc(40,40,10,0,7);x.fill()})};
const FLOORP=pat(140,30,(x,r)=>{x.fillStyle='#6e4a2c';x.fillRect(0,0,140,30);x.strokeStyle='rgba(30,16,6,.55)';x.lineWidth=2;x.beginPath();x.moveTo(0,29);x.lineTo(140,29);x.moveTo(70,0);x.lineTo(70,15);x.moveTo(20,15);x.lineTo(20,30);x.stroke();x.fillStyle='rgba(255,220,170,.08)';x.fillRect(0,0,140,6)});
const TILEROOF=pat(60,40,(x,r)=>{x.fillStyle='#5b2a20';x.fillRect(0,0,60,40);x.fillStyle='#71362a';for(let i=0;i<2;i++){x.beginPath();x.arc(15+i*30,8,15,0,PI);x.fill()}x.strokeStyle='rgba(0,0,0,.35)';x.lineWidth=2;x.beginPath();x.moveTo(0,20);x.lineTo(60,20);x.stroke()});
// ---------- rum: [bygning, etage, x0, x1, tapet, lampe, vindue(er), id] ----------
const ROOMS=[
 // B1
 {e:0,x0:30,x1:1100,w:'teal',win:[560]},{e:0,x0:1100,x1:2100,w:'grey',win:[1600],dark:1},
 {e:1,x0:30,x1:1100,w:'rose',win:[600],id:'A'},{e:1,x0:1100,x1:2100,w:'tile',win:[],id:'B',lampX:1450},
 {e:2,x0:30,x1:1100,w:'ochre',win:[560]},{e:2,x0:1100,x1:2100,w:'blue',win:[1600],dark:1},
 {e:3,x0:30,x1:2100,w:'wood',win:[600,1500],attic:1,dark:1},
 // B1 opgang (alle etager, egen tegning)
 // B2
 {e:0,x0:3330,x1:4700,w:'blue',win:[4150],id:'F'},{e:0,x0:4700,x1:6000,w:'grey',win:[5500],id:'G'},{e:0,x0:6000,x1:7670,w:'ochre',win:[6800],dark:1},
 {e:1,x0:3330,x1:5500,w:'pink',win:[4000,4900]},{e:1,x0:5500,x1:7670,w:'teal',win:[6500],dark:1},
 {e:2,x0:3330,x1:5500,w:'green',win:[4400],dark:1},{e:2,x0:5500,x1:7670,w:'rose',win:[6600]},
 // B3
 {e:0,x0:7730,x1:9900,w:'ochre',win:[8800]},{e:0,x0:9900,x1:11800,w:'blue',win:[10800],dark:1},{e:0,x0:11800,x1:WD-30,w:'teal',win:[12900]},
 {e:1,x0:7730,x1:9900,w:'grey',win:[8800],dark:1},{e:1,x0:9900,x1:11800,w:'ochre',win:[10850]},{e:1,x0:11800,x1:13000,w:'green',win:[12500],id:'M'},{e:1,x0:13000,x1:WD-30,w:'green',win:[13600],id:'N'},
 {e:2,x0:7730,x1:9900,w:'teal',win:[8800]},{e:2,x0:9900,x1:11800,w:'pink',win:[11350],id:'K'},{e:2,x0:11800,x1:WD-30,w:'blue',win:[12900],dark:1},
 {e:3,x0:7730,x1:8900,w:'wood',win:[8250],attic:1,id:'I'},{e:3,x0:8900,x1:9900,w:'wood',win:[],attic:1,id:'J'},{e:3,x0:9900,x1:WD-30,w:'wood',win:[10900,12600],attic:1,dark:1}];
const STAIR={x0:2100,x1:3270};
// ---------- lys ----------
// trappelys (tænd-timer), hans lampe dør, mørket i "famler i blinde"
function LIGHTS(t){const m=T(12,'mening'),b=T(12,'blinde');if(t<m-.1||t>b+.9)return 1;if(t<b+.4)return lerp(1,.16,eo(lin(t,m-.1,m+.3)));return lerp(.16,1,eo(lin(t,b+.4,b+.9)))}
function roomLight(rm,t){if(rm.id==='F')return t>T(8,'død')&&t<LT(16)?.08:1;if(rm.dark)return .12;return 1}
// ---------- himmel med regn ----------
function sky(t,C){M.setTransform(SC,0,0,SC,0,0);const g=M.createLinearGradient(0,0,0,H);g.addColorStop(0,'#05070d');g.addColorStop(.6,'#0d1322');g.addColorStop(1,'#1a2133');M.fillStyle=g;M.fillRect(0,0,W,H);
 const r=R(5);for(let i=0;i<70;i++){const x=r()*W,y=r()*1100,a=.15+.3*r();M.fillStyle=`rgba(220,228,255,${a})`;M.fillRect(x,y,2,2)}
 X=M;const mx=820,my=420+(C.y+900)*.02;glow(mx,my,300,'#c8d6ff',.4);circ(mx,my,62,'#e6e9f0');circ(mx+16,my-10,14,'rgba(160,170,190,.35)')}
const SKP=WD/7;
const SKY_B=(()=>{const r=R(411),out=[];let x=0;while(x<SKP){const w=120+r()*220,h=300+r()*900;out.push({x,w,h,sd:Math.floor(r()*1e4),sp:r()<.14,dome:r()<.08});x+=w+r()*24}return out})();
function skyline(t,C){X=M;const z=C.z,xc=C.x*.5,yc=C.y*.6,x0=xc-650/z,x1=xc+650/z;
 for(let k=Math.floor(x0/SKP)-1;k<=Math.floor(x1/SKP)+1;k++)for(const b of SKY_B){const bx=b.x+k*SKP;if(bx>x1||bx+b.w<x0)continue;
  const top=-1500-b.h;rect(bx,top,b.w,2600+b.h,'#111827');if(b.sp)poly([[bx+b.w*.42,top],[bx+b.w*.5,top-300],[bx+b.w*.58,top]],'#111827');if(b.dome){X.fillStyle='#16303a';X.beginPath();X.arc(bx+b.w/2,top,b.w*.35,PI,0);X.fill()}
  const r=R(b.sd);for(let yy=top+40;yy<-200;yy+=64)for(let xx=bx+18;xx<bx+b.w-18;xx+=44){if(r()<.18)rect(xx,yy,16,24,`rgba(255,196,120,${.3+r()*.4})`)}}
 const g=X.createLinearGradient(0,-2600,0,-600);g.addColorStop(0,'rgba(30,40,60,0)');g.addColorStop(1,'rgba(36,48,72,.6)');X.fillStyle=g;X.fillRect(x0,-2600,x1-x0,2100)}
// ---------- regn: verdens-regn i et rektangel (vinduer, tagterrasse) ----------
function rainIn(x,y,w,h,t,dens=1,a=.5,wind=0){X.save();X.beginPath();X.rect(x,y,w,h);X.clip();X.strokeStyle=`rgba(190,210,235,${a})`;X.lineWidth=2;
 const n=Math.floor(w*h/9000*dens)+2;for(let i=0;i<n;i++){const r=R(i*13+Math.floor(x)),L=40+r()*50,sp=(1600+r()*700),yy=((r()*h+t*sp)%(h+L))+y-L,xx=x+((r()*w+wind*(yy-y)*.3)%w+w)%w;
  X.beginPath();X.moveTo(xx,yy);X.lineTo(xx-L*(.12+wind*.5),yy+L);X.stroke()}X.restore()}
// ---------- vindue i bagvæggen: nat, regn, sprosser ----------
function winBack(cx,fy,t,lit){const w=230,h=300,x=cx-w/2,y=fy-FB-90-h;rect(x-14,y-14,w+28,h+28,'#e9e2d2');
 const g=X.createLinearGradient(0,y,0,y+h);g.addColorStop(0,'#0b1220');g.addColorStop(1,'#1c2840');X.fillStyle=g;X.fillRect(x,y,w,h);
 const r=R(Math.floor(cx));for(let i=0;i<7;i++){const bx=x+r()*w,bh=60+r()*150;rect(bx,y+h-bh,30+r()*40,bh,'#0a0f1a');if(r()<.6)rect(bx+8,y+h-bh+14,8,10,'rgba(255,200,120,.6)')}
 rainIn(x,y,w,h,t,1.4,.35);
 rect(cx-4,y,8,h,'#e9e2d2');rect(x,y+h*.42,w,8,'#e9e2d2');rect(x-24,y+h+14,w+48,14,'#efe8d8');// sål
 X.fillStyle='rgba(255,255,255,.07)';X.beginPath();X.moveTo(x,y);X.lineTo(x+70,y);X.lineTo(x,y+90);X.fill()}
// ---------- lampe ----------
function pendant(x,ceilY,k,len=110){line([[x,ceilY],[x,ceilY+len]],'#111',3);const y=ceilY+len;
 X.fillStyle='#1b1b1b';X.beginPath();X.moveTo(x-40,y+34);X.lineTo(x-14,y);X.lineTo(x+14,y);X.lineTo(x+40,y+34);X.closePath();X.fill();
 circ(x,y+36,10,k>.3?'#fff3cf':'#555');if(k>0)glow(x,y+40,520,'#ffc27a',.55*k)}
// ---------- snit: etagedæk, vægge, tag ----------
function slab(x0,x1,y){X.fillStyle=HATCH;X.fillRect(x0,y,x1-x0,SLAB);rect(x0,y,x1-x0,4,'#d7cdb8')}
function wallCut(x,y0,y1,w=36,door){X.fillStyle=HATCH;if(!door){X.fillRect(x-w/2,y0,w,y1-y0);return}
 X.fillRect(x-w/2,y0,w,y1-y0-door);}
// rum-tegning (bagvæg, loft- og gulvbånd, fodliste, vindue, lampe)
function drawRoom(rm,t){const fy=FL[rm.e],cy=fy-CEIL,x0=rm.x0,x1=rm.x1,lk=roomLight(rm,t)*LIGHTS(t);
 X.fillStyle=WALLP[rm.w];X.fillRect(x0,cy,x1-x0,fy-cy);
 // loftsbånd + gulvbånd (perspektiv)
 const lg=X.createLinearGradient(0,cy,0,cy+CB);lg.addColorStop(0,'#e8e0d0');lg.addColorStop(1,'#b8ae9c');X.fillStyle=lg;X.beginPath();X.moveTo(x0,cy);X.lineTo(x1,cy);X.lineTo(x1-18,cy+CB);X.lineTo(x0+18,cy+CB);X.closePath();X.fill();
 if(rm.attic){X.fillStyle='rgba(60,36,20,.9)';X.beginPath();X.moveTo(x0,cy);X.lineTo(x1,cy);X.lineTo(x1,cy+200);X.lineTo(x0,cy+200);X.closePath();X.fill();
  for(let x=x0+60;x<x1;x+=170){rect(x,cy,24,200,'#3a2414');}X.fillStyle='rgba(0,0,0,.25)';X.fillRect(x0,cy+190,x1-x0,12)}
 X.fillStyle=FLOORP;X.beginPath();X.moveTo(x0+18,fy-FB);X.lineTo(x1-18,fy-FB);X.lineTo(x1,fy);X.lineTo(x0,fy);X.closePath();X.fill();
 rect(x0+18,fy-FB-20,x1-x0-36,20,'#e8e0d0');// fodliste
 (rm.win||[]).forEach(cx=>winBack(cx,fy,t,lk));
 if(!rm.noLamp)pendant(rm.lampX??(x0+x1)/2,cy+CB,lk);
 return{fy,cy,lk}}
// mørke over rummet (slukket lys) lægges på bagefter
function shadeRoom(rm,k){if(k>=1)return;const fy=FL[rm.e];X.fillStyle=`rgba(4,6,14,${.66*(1-k)})`;X.fillRect(rm.x0,fy-CEIL,rm.x1-rm.x0,CEIL)}
// generiske møbler i nabo-rum (silhuetter, varierer med seed)
function furniture(rm){const r=R(rm.x0+rm.e*7),fy=FL[rm.e]-FB*.5,c='rgba(10,8,12,.85)';const n=rm.x1-rm.x0>1500?3:2;
 for(let i=0;i<n;i++){const x=lerp(rm.x0+150,rm.x1-260,(i+.3+r()*.4)/n),k=r();
  if(rm.attic){poly([[x,fy],[x+160,fy],[x+150,fy-120],[x+10,fy-130]],'rgba(60,40,25,.9)');poly([[x+30,fy-130],[x+130,fy-130],[x+120,fy-200],[x+40,fy-210]],'rgba(70,48,30,.9)');continue}
  if(k<.33){rect(x,fy-150,240,110,c);rect(x-10,fy-200,40,160,c);rect(x+210,fy-200,40,160,c)}// sofa
  else if(k<.66){rect(x,fy-330,150,330,c);for(let s=0;s<3;s++)rect(x+10,fy-310+s*100,130,8,'rgba(255,220,170,.12)')}// reol
  else{rect(x,fy-170,200,14,c);rect(x+10,fy-160,12,160,c);rect(x+178,fy-160,12,160,c);circ(x+160,fy-200,26,'rgba(30,60,40,.9)')}}}
// opgangen (B1): grøn panel-væg, trappeløb mellem etagerne, reposer
function stairwell(t){const x0=STAIR.x0,x1=STAIR.x1;
 for(let e=0;e<4;e++){const fy=FL[e],cy=fy-CEIL;X.fillStyle=WALLP.opgang;X.fillRect(x0,cy,x1-x0,CEIL);rect(x0,fy-260,x1-x0,260,'#3f5d47');rect(x0,fy-264,x1-x0,6,'#2b4231');
  X.fillStyle='#c9b48a';X.beginPath();X.moveTo(x0+18,fy-FB);X.lineTo(x1-18,fy-FB);X.lineTo(x1,fy);X.lineTo(x0,fy);X.closePath();X.fill();
  const lk=LIGHTS(t)*stairLight(t,e);pendant(x0+260,cy+CB,lk,70)}
 // trappeløb: fra reposen på etage e+1 (venstre) ned til etage e (højre)
 for(let e=0;e<3;e++){const top=FL[e+1],bot=FL[e],xa=2640,xb=3230;flight(xa,top,xb,bot)}}
function flight(xa,ya,xb,yb){const n=14,dx=(xb-xa)/n,dy=(yb-ya)/n;X.fillStyle='#2a2220';X.beginPath();X.moveTo(xa,ya);for(let i=0;i<n;i++){X.lineTo(xa+dx*i,ya+dy*(i+1));X.lineTo(xa+dx*(i+1),ya+dy*(i+1))}X.lineTo(xb,yb+40);X.lineTo(xa,ya+40);X.closePath();X.fill();
 for(let i=0;i<n;i++)rect(xa+dx*i,ya+dy*(i+1)-6,dx,6,'#9a7b54');
 // gelænder
 line([[xa,ya-260],[xb,yb-260]],'#1a1a1a',8);for(let i=0;i<=n;i+=2)line([[xa+dx*i,ya+dy*i-258],[xa+dx*i,ya+dy*(i+.5)]],'#1a1a1a',3)}
function stairLight(t,e){if(e!==1)return 1;const ik=T(4,'ikke');return t>ik-.05&&t<LT(5)+.6?.45:1}
// tage: tegltag over B1 og B3, flad terrasse på B2
function roofs(t,x0,x1){for(const b of BLD){if(b.x1<x0||b.x0>x1)continue;const top=FL[3]-CEIL;
 if(b.roof==='tile'){X.fillStyle=TILEROOF;X.beginPath();X.moveTo(b.x0-30,top+SLAB);X.lineTo(b.x0+40,top-330);X.lineTo(b.x1-40,top-330);X.lineTo(b.x1+30,top+SLAB);X.closePath();X.fill();
  rect(b.x0-30,top,b.x1-b.x0+60,SLAB,'#140c0a');const r=R(b.x0);for(let x=b.x0+300;x<b.x1-200;x+=700+r()*400){rect(x,top-470,90,170,'#3b2a24');rect(x-8,top-480,106,16,'#241815')}
  // kviste med lys
  const r2=R(b.x0+5);for(let x=b.x0+500;x<b.x1-300;x+=900){poly([[x,top-60],[x+80,top-220],[x+160,top-60]],'#3a1d16');rect(x+45,top-150,70,80,r2()<.5?'rgba(255,190,110,.7)':'#0d1420')}}
 else{slab(b.x0,b.x1,FL[3]);}}}
// ---------- skygge/figur-hjælpere ----------
function rimDraw(fn,side=1,rim=AMB,k=9){const T=X.getTransform();PX.setTransform(1,0,0,1,0,0);PX.globalCompositeOperation='source-over';PX.clearRect(0,0,PL.width,PL.height);
 PX.setTransform(T);const keep=X;X=PX;fn(rim);PX.globalCompositeOperation='source-atop';PX.translate(-side*k,k*.45);fn(INK);PX.globalCompositeOperation='source-over';X=keep;
 X.save();X.setTransform(1,0,0,1,0,0);X.drawImage(PL,0,0);X.restore()}
function person(x,y,s,o={}){rimDraw(col=>{fig(x,y,s,{...o,col:o.dress&&col===INK?INK:col,dress:o.dress?(col===INK?o.dress:col):undefined});if(o.extra)o.extra(col)},o.side??1,o.rim||AMB,o.rk??9)}
function flatDraw(fn,col,a){const T=X.getTransform();PX.setTransform(1,0,0,1,0,0);PX.clearRect(0,0,PL.width,PL.height);PX.setTransform(T);const keep=X;X=PX;fn(col);X=keep;X.save();X.setTransform(1,0,0,1,0,0);X.globalAlpha=a;X.drawImage(PL,0,0);X.restore()}
function footShadow(x,y,w=120){ell(x,y+4,w,14,'rgba(10,6,4,.4)')}
// hun: rød kjole, knold; han: hættetrøje
const HER=(x,y,s,o={})=>person(x,y,s,{dress:RED,hat:'bun',seed:77,rim:'#ffd9a0',...o});
const HIM=(x,y,s,o={})=>person(x,y,s,{hat:'hood',seed:240,rim:'#ffd9a0',...o});
// ---------- skærm-effekter ----------
function screenFX(t,C){X=M;const dk=1-LIGHTS(t);if(dk>0){M.fillStyle=`rgba(2,3,8,${.62*dk})`;M.fillRect(0,0,W,H)}FXEXTRA(t,C)}
