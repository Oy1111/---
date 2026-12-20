// Scener – én tegneserierude pr. linje. f(T, t): T = tid på 2'ere, t = glat tid (kamera i ruden).
const bk=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};   // back-ease (overshoot)
const pop=(T,t0,d=.22)=>T<t0?0:bk(cl((T-t0)/d));
function sky(key,top,mid,bot,o={}){blit(key,0,0,1080,1920,()=>{X.fillStyle=vgrad(0,1920,[[0,top],[.55,mid],[1,bot]]);X.fillRect(0,0,1080,1920);
 if(o.glow)htField(0,0,1080,1920,15,o.gc||'rgba(248,205,43,.75)',(x,y)=>1.15-Math.hypot(x-o.glow[0],y-o.glow[1])/o.glow[2]);
 htField(0,0,1080,1920,13,o.dc||'rgba(47,166,217,.5)',(x,y)=>(y/1920-(o.d0??.25))*1.4);
 const r=FIN.R(o.seed||5);X.fillStyle=WH;for(let i=0;i<(o.stars??60);i++){const x=r()*1080,y=r()*1100,s=r()<.15?3.4:1.8;X.beginPath();X.arc(x,y,s,0,TAU);X.fill()}
 if(o.extra)o.extra()})}
function wpt(o,p){return[o.x+(o.flip?-1:1)*o.s*p[0],o.y+o.s*p[1]]}   // figur-led -> verdenskoord.

// ===== S0  "Startede på bunden, jagtede en drøm" – ormeperspektiv op ad blokken =====
const BASE=1730,TOPY=-160;
function blockUp(){const N=15,CO=6,r=FIN.R(3),yAt=v=>BASE-(BASE-TOPY)*Math.pow(v,.62),k=v=>(BASE-yAt(v))/(BASE-TOPY),xl=v=>lerp(90,330,k(v)),xr=v=>lerp(990,750,k(v));
 poly([[990,BASE],[1080,BASE-70],[1080,TOPY],[750,TOPY]],'#6f6c67',{lw:8,shade:()=>{X.globalAlpha=.55;dots(INK,10,3,30)}});
 poly([[90,BASE],[990,BASE],[750,TOPY],[330,TOPY]],'#c4bdaf',{lw:9,shade:()=>htField(0,TOPY,1080,BASE-TOPY,12,'rgba(23,18,14,.62)',(x,y)=>.95-(BASE-y)/(BASE-TOPY)*1.15+Math.abs(x-540)/1400)});
 for(let f=0;f<N;f++){const v0=f/N,v1=(f+1)/N;const ya=yAt(v0),yb=yAt(v1);line([[xl(v0),ya],[xr(v0),ya]],6,INK);
  for(let c=0;c<CO;c++){const lit=r()<.42,q=(a,b)=>{const v=lerp(v0,v1,b),xx=lerp(xl(v),xr(v),(c+a)/CO);return[xx,yAt(v)]};
   poly([q(.2,.22),q(.8,.22),q(.8,.78),q(.2,.78)],lit?Y:NV,{lw:4});if(lit&&r()<.4){const p=q(.5,.4),h=(ya-yb)*.25;X.fillStyle=INK;X.beginPath();X.ellipse(p[0],p[1],h*.3,h*.38,0,0,TAU);X.fill()}}}
 // jord, kantsten, vandpyt
 X.fillStyle='#24232c';X.fillRect(0,BASE,1080,300);X.save();X.globalAlpha=.5;dots(C,12,3,30,0,BASE,1080,300);X.restore();line([[0,BASE],[1080,BASE]],9,INK);
 rr(0,BASE+40,1080,26,0,'#56535d',{lw:6});ell(760,1850,170,26,'#3d4a7a',{lw:5});ell(760,1848,90,12,'rgba(248,205,43,.7)',{lw:0,mr:0});ell(300,1820,40,8,'#3d4a7a',{lw:4})}
function sBund(T,t){sky('sky0',DK,NV,'#2d4f9a',{seed:3,extra:blockUp,d0:.05});
 const tj=wt(0,'jagtede'),td=wt(0,'drøm');
 const reach=cl((T-tj+.1)/.18),jump=Math.max(0,Math.sin(PI*cl((T-tj-.05)/.42)))+Math.max(0,Math.sin(PI*cl((T-tj-.6)/.42)))*.8;
 const K={x:540,y:1810-70*jump,s:.52};kid(mixPose(PS.stand,PS.reach,eo(reach)),{...K,back:true,rim:CL});
 if(T>tj-.12){const u=eo(cl((T-tj+.12)/1.55)),bx=lerp(560,575,u),by=lerp(1500,600,u)-Math.max(0,T-tj-1.45)*900,r=lerp(26,175,eo(cl((T-tj+.12)/.9)));
  const head=wpt(K,[0,-560]);thought(bx,by,r,{tail:u<.35?head:[bx-r*.3,by+r*2.2]});
  if(T>td-.05){const g=cl((T-td+.05)/.5);[[-1.25,-.7],[1.3,-.4],[1.1,.9],[-1.2,.75]].forEach(([a,b],i)=>glint(bx+a*r,by+b*r,46*Math.sin(PI*cl(g*1.3-i*.08)),1,YL))}
  speedLines(-PI/2,10,4,{x0:bx-r,w:r*2,y0:by+r,h:500,len:140,lw:4,a:.6*(1-u)})}}

// ===== S1  "Sigtede mod månen, ghettobørn" – taget, månen, slangebøssen =====
const MOON1=[560,790,330];
function roofTop(y){X.fillStyle='#1b1823';X.fillRect(0,y,1080,1920-y);X.save();X.globalAlpha=.35;dots(C,12,2.6,30,0,y,1080,1920-y);X.restore();
 line([[0,y],[1080,y]],10,INK);for(let x=12;x<1080;x+=64)line([[x,y],[x,y-58]],7,INK);line([[0,y-58],[1080,y-58]],9,INK);
 // vandtank + antenne
 for(const[a,b]of[[100,128],[280,252],[170,184],[214,200]])poly([[a,y-58],[a+(b-a)*.3,y-260],[b+(a-b)*.0,y-260],[b,y-58]],INK,{lw:0});line([[110,y-150],[270,y-150]],7,INK);line([[118,y-110],[262,y-200]],5,INK);
 rr(70,y-470,240,220,14,INK,{lw:0});poly([[60,y-470],[320,y-470],[190,y-560]],INK,{lw:0});
 X.strokeStyle=YL;X.lineWidth=5;X.beginPath();X.moveTo(306,y-462);X.lineTo(306,y-260);X.stroke();X.beginPath();X.moveTo(196,y-556);X.lineTo(312,y-474);X.stroke();
 for(let k=1;k<4;k++)line([[74,y-470+k*55],[306,y-470+k*55]],3,'#3a3640');line([[930,y-58],[930,y-440]],10,INK);line([[880,y-380],[980,y-380]],7,INK);line([[895,y-320],[965,y-320]],7,INK)}
function sMaane(T,t){sky('sky1',DK,NV,'#24448e',{seed:9,glow:[MOON1[0],MOON1[1],820],d0:.45,stars:40});
 const tm=wt(1,'månen'),tg=wt(1,'ghettobørn');const sc=lerp(.5,1,bk(cl((T-SCENES[1].ts-.1)/.5)));
 moon(MOON1[0],MOON1[1],MOON1[2]*sc);cloud(250+t*14,1010,.9,'#d6deea',{dot:NV});cloud(930-t*10,640,.55,'#d6deea',{dot:NV});
 roofTop(1440);
 // tag på brystværnet
 if(T>tg-.05){const g=cl((T-tg+.05)/.55);X.save();X.beginPath();X.rect(0,1440,140+g*900,480);X.clip();X.translate(540,1690);X.rotate(-.05);X.transform(1,0,-.12,1,0,0);
  X.font='132px LG';X.textAlign='center';X.textBaseline='middle';X.lineJoin='round';X.lineWidth=26;X.strokeStyle=WH;X.strokeText('GHETTOBØRN',0,0);X.fillStyle=R;X.fillText('GHETTOBØRN',0,0);
  X.fillStyle=R;for(let i=0;i<7;i++){const x=-420+i*140+hs(i)*40,L=30+hs(i+3)*70*g;X.fillRect(x,60,9,L);X.beginPath();X.arc(x+4.5,60+L,7,0,TAU);X.fill()}X.restore()}
 // ghettobørnene dukker op
 [[150,.6,0],[300,.68,.06],[860,.64,.03],[990,.56,.09]].forEach(([x,s,d])=>{const p=pop(T,tg-.04+d,.25);if(p<=0)return;kid(PS.stand,{x,y:1382+(1-p)*140,s:s*Math.min(1,p),back:true,rim:YL,rimV:[0,-6]})});
 // hovedperson sigter med slangebøsse
 const K={x:640,y:1382,s:.8};const pull=cl((T-SCENES[1].ts-.2)/.6);const P=mixPose(PS.stand,PS.aim,eo(pull));kid(P,{...K,rim:YL,rimV:[3,-6],eyes:false});
 if(pull>.5){const h1=wpt(K,P.hL),h2=wpt(K,P.hR);X.save();X.translate(h1[0],h1[1]);X.rotate(.75);for(const[c,w]of[[YL,24],[INK,14]]){line([[0,10],[0,90]],w,c);line([[0,10],[-38,-50]],w-2,c);line([[0,10],[38,-50]],w-2,c)}X.restore();
  const f1=[h1[0]+Math.cos(.75)*-38-Math.sin(.75)*-50,h1[1]+Math.sin(.75)*-38+Math.cos(.75)*-50],f2=[h1[0]+Math.cos(.75)*38-Math.sin(.75)*-50,h1[1]+Math.sin(.75)*38+Math.cos(.75)*-50];
  line([f1,h2,f2],7,INK);line([f1,h2,f2],3,'#e8c98a');ell(h2[0],h2[1],12,12,GR,{lw:4})}
 // sigtekorn låser på månen
 if(T>tm-.15){const g=eo(cl((T-tm+.15)/.3)),r=lerp(470,360,g),[mx,my]=MOON1;X.save();X.translate(mx,my);X.rotate((1-g)*.8);X.globalAlpha=g;
  for(const[w,c]of[[18,INK],[8,R]]){X.lineWidth=w;X.strokeStyle=c;X.beginPath();X.arc(0,0,r,0,TAU);X.stroke();for(let i=0;i<4;i++){X.save();X.rotate(i*PI/2);X.beginPath();X.moveTo(r*.55,0);X.lineTo(r*1.18,0);X.stroke();X.restore()}}
  X.restore();if(T<tm+.5)glint(mx+r*.7,my-r*.7,70*Math.sin(PI*cl((T-tm)/.5)),1,WH)}}

// ===== S2  "Verden var kold, blokken var varm" – kold by, varm blok i diagonal-rude =====
const DA=[24,1520],DB=[1056,840];
function sKoldVarm(T,t){blit('cold',0,0,1080,1920,()=>{X.fillStyle=vgrad(0,1920,[[0,'#d9f0f8'],[.5,'#7cc5e6'],[1,'#3d8fc4']]);X.fillRect(0,0,1080,1920);htField(0,0,1080,1920,13,'rgba(35,80,168,.45)',(x,y)=>y/1920*1.1-.15);
  [[0,1000,180,560],[170,1100,150,460],[330,880,210,680],[540,1040,170,520],[710,940,200,620],[900,1080,180,480]].forEach(([x,y,w,h],i)=>{poly([[x,y+h+400],[x,y],[x+w,y],[x+w,y+h+400]],B,{lw:7});
   const r=FIN.R(i+40);for(let yy=y+30;yy<y+h+300;yy+=56)for(let xx=x+22;xx<x+w-30;xx+=46)if(r()<.5)rr(xx,yy,22,30,2,CL,{lw:3})});
  blob([[0,1700],[300,1660],[620,1690],[1080,1640],[1080,1920],[0,1920]],WH,{lw:8,shade:()=>{X.globalAlpha=.35;dots(C,11,3,30)}})});
 const tk=wt(2,'kold'),tb=wt(2,'blokken'),tv=wt(2,'varm');
 // sne
 X.fillStyle=WH;X.strokeStyle=INK;X.lineWidth=2;for(let i=0;i<70;i++){const x=(hs(i)*1180+Math.sin(T*1.4+i)*30)%1080,y=(hs(i+9)*2000+T*230)%2000-40,s=4+hs(i+3)*7;X.beginPath();X.arc(x,y,s,0,TAU);X.fill();X.stroke()}
 const sh=T>tk?(hs(fstep())-.5)*10:0;kid(PS.hug,{x:330+sh,y:1720,s:.8,rim:WH});
 if(Math.sin(T*3.2)>.2){const a=cl(Math.sin(T*3.2));ell(420,1300,30*a+20,20*a+12,'rgba(255,255,255,.85)',{lw:3})}
 sfx('BRRR!',730,1040,128,-.14,T-tk,{life:1.3,c1:WH,c2:CL,edge:B});
 // frost i hjørnerne
 if(T>tk){const g=eo(cl((T-tk)/.5));[[24,24,1],[24,1100,1]].forEach(([x,y],j)=>{const P=[[x,y]];for(let i=0;i<=10;i++){const a=i/10*PI/2,rad=(i%2?120:260)*g*(1+.3*hs(i+j));P.push([x+Math.cos(a)*rad,y+Math.sin(a)*rad*(j?1.2:1)])}poly(P,'rgba(255,255,255,.8)',{lw:4,ink:'#5fa9cf'})})}
 // varm rude glider ind (diagonal)
 const sl=eo(cl((T-tb+.3)/.28));if(sl<=0)return;const ox=(1-sl)*760,oy=(1-sl)*760;
 X.save();X.translate(ox,oy);const reg=[DB,[1080,1920],[0,1920],DA];pp(reg);X.save();X.clip();
 X.fillStyle=vgrad(800,1920,[[0,'#f6b13b'],[1,'#d8482c']]);X.fillRect(0,700,1080,1300);htField(0,700,1080,1240,13,'rgba(226,48,42,.55)',(x,y)=>(y-800)/1300);
 const glow=T>tv?.5+.5*eo(cl((T-tv)/.3)):0;
 blockFront(170,2010,880,1180,8,5,21,{wall:'#c8553a',lit:.8,litCol:glow>0?YL:Y,people:true,dark:'#6b2a24'});
 // heltevindue (zoom-mål til næste scene)
 rr(660,1405,140,150,6,YL,{lw:6});X.fillStyle=INK;[[700,1470],[760,1478]].forEach(([x,y])=>{X.beginPath();X.ellipse(x,y,16,19,0,0,TAU);X.fill();X.fillRect(x-18,y+16,36,40)});
 if(glow>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha=glow*.45;X.fillStyle=YL;X.fillRect(0,700,1080,1300);X.restore();
  X.strokeStyle='rgba(255,240,200,.9)';X.lineWidth=6;for(let i=0;i<6;i++){const x=260+i*140;X.beginPath();for(let k=0;k<=12;k++){const yy=1260-k*26-((T*120)%26);X.lineTo(x+Math.sin(k*.9+T*5+i)*12,yy)}X.stroke()}}
 X.restore();const dx=DB[0]-DA[0],dy=DB[1]-DA[1],L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L,nx=-uy*16,ny=ux*16,a0=[DA[0]-ux*60,DA[1]-uy*60],a1=[DB[0]+ux*60,DB[1]+uy*60];
 line([a0,a1],32,PAPER);line([[a0[0]+nx,a0[1]+ny],[a1[0]+nx,a1[1]+ny]],8,INK);line([[a0[0]-nx,a0[1]-ny],[a1[0]-nx,a1[1]-ny]],8,INK);X.restore()}
