// HUN SAGDE · TELEFONEN — telefonen, hånden, værelset og UI-byggeklodser.
// Egen generisk telefon-UI (ingen rigtige brands, logoer eller system-emoji). Skærmen er SW x SH; tegnes i skærmkoordinater.
const SW=640,SH=1390,PX=540,PY=1345,PS=.88;
const ACC='#ff3d6e',ACC2='#ff8a5c',CY='#46e0ff',UIBG='#0b0b10',UI2='#1b1b22',UI3='#2a2a34',TX='#f5f5f7',TX2='#8e8e99',GRN='#3ad17a';
const F=(w,s)=>`${w} ${s}px Inter`;
function uiT(str,x,y,s,col,w=400,al='left'){X.font=F(w,s);X.fillStyle=col;X.textAlign=al;X.fillText(str,x,y)}
function rr(x,y,w,h,r,col){rrect(x,y,w,h,Math.min(r,w/2,h/2));X.fillStyle=col;X.fill()}
function miniHeart(x,y,s,col){X.fillStyle=col;heartPath(x,y,s);X.fill()}
// ---------- værelset: mørkt, vindue med uskarpt bylys og regn (alt periodisk over TOTAL, så loopet passer) ----------
function room(T,glowA,glowCol){const g=X.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0b0f1c');g.addColorStop(1,'#030409');X.fillStyle=g;X.fillRect(-60,-60,W+120,H+120);
 X.save();X.beginPath();X.rect(470,-60,700,1180);X.clip();const wg=X.createLinearGradient(0,0,0,1100);wg.addColorStop(0,'#101a33');wg.addColorStop(1,'#1d1a2e');X.fillStyle=wg;X.fillRect(470,-60,700,1180);
 const r=R(17);X.globalCompositeOperation='screen';for(let i=0;i<30;i++){const x=480+r()*680+Math.sin(TAU*(1+i%3)*T/TOTAL+i)*12,y=-40+r()*1100,rad=24+r()*80,c=['255,179,90','255,93,143','90,214,255','255,240,220'][i%4],a=.12+r()*.22;
  const gg=X.createRadialGradient(x,y,0,x,y,rad);gg.addColorStop(0,`rgba(${c},${a})`);gg.addColorStop(.7,`rgba(${c},${a*.6})`);gg.addColorStop(1,`rgba(${c},0)`);X.fillStyle=gg;X.fillRect(x-rad,y-rad,2*rad,2*rad)}
 X.globalCompositeOperation='source-over';X.strokeStyle='rgba(200,215,255,.16)';X.lineWidth=2;const rr2=R(23);for(let i=0;i<46;i++){const x=480+rr2()*690,y0=rr2()*1300,v=1300*(30+i%9)/TOTAL,y=((y0+T*v)%1300)-100;X.beginPath();X.moveTo(x,y);X.lineTo(x-6,y+40+rr2()*50);X.stroke()}
 X.restore();X.fillStyle='#07080e';X.fillRect(455,-60,30,1200);X.fillRect(455,1100,720,34);X.fillRect(800,-60,22,1180);X.fillRect(455,520,720,20);
 if(glowA>0)glow(PX,PY-150,980,glowCol||'#7fb6ff',glowA)}
// ---------- telefonens krop + hånd (i telefonens koordinater) ----------
function palm(b=1){const sk=mixH('#1c1512','#5a443b',.3+.7*b);X.fillStyle=sk;pathPts([[-150,1180],[-60,1120],[60,1140],[SW-40,1120],[SW+70,1040],[SW+120,1200],[SW+140,1640],[-170,1640]]);X.fill()}
function phoneBody(){ext(()=>rrect(-22,-22,SW+44,SH+44,100),14,10,'#14151b','#2d2f39',8);
 rrect(-17,-17,SW+34,SH+34,96);X.strokeStyle='#5a5e6e';X.lineWidth=3;X.stroke();rr(-9,-9,SW+18,SH+18,88,'#040406');
 rect(-30,280,8,70,'#3a3c46');rect(-30,380,8,120,'#3a3c46')}
function glassFX(){const g=X.createLinearGradient(0,0,SW,SH*.7);g.addColorStop(0,'rgba(255,255,255,.08)');g.addColorStop(.42,'rgba(255,255,255,0)');g.addColorStop(.5,'rgba(255,255,255,.035)');g.addColorStop(.58,'rgba(255,255,255,0)');X.fillStyle=g;X.fillRect(0,0,SW,SH);rr(SW/2-72,22,144,42,21,'#000')}
function fingers(b=1,gc='#8f9dff'){const lit=.25+.75*b,sk=mixH('#21181500'.slice(0,7),'#8f6f62',lit),sk2=mixH('#140e0c','#553f36',lit),hi=mixH('#2e2420','#c9a698',lit);
 // fingrene krummer om højre kant (vi ser spidserne), tommelen ligger langs venstre kant
 X.fillStyle=sk2;pathPts([[SW+30,800],[SW+96,820],[SW+120,1200],[SW+40,1240]]);X.fill();
 [[836,64],[956,66],[1078,64],[1194,56]].forEach(([y,h],i)=>{const x0=SW-30+i*4,x1=SW+104;const g=X.createLinearGradient(x0,0,x1,0);g.addColorStop(0,hi);g.addColorStop(.25,sk);g.addColorStop(1,sk2);
  X.fillStyle=g;rrect(x0,y,x1-x0,h,h*.48);X.fill();X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=3;X.beginPath();X.moveTo(x0+34,y+h-2);X.quadraticCurveTo(x0+60,y+h+3,x1,y+h-6);X.stroke();
  X.fillStyle='rgba(255,255,255,.18)';X.beginPath();X.ellipse(x0+22,y+h*.32,12,6,0,0,TAU);X.fill()});
 X.save();X.beginPath();X.moveTo(-96,1560);X.bezierCurveTo(-90,1400,-30,1270,-2,1190);X.quadraticCurveTo(14,1146,40,1160);X.quadraticCurveTo(60,1176,50,1214);X.bezierCurveTo(34,1290,26,1420,30,1560);X.closePath();
 const tg=X.createLinearGradient(-70,0,52,0);tg.addColorStop(0,sk2);tg.addColorStop(.55,sk);tg.addColorStop(1,hi);X.fillStyle=tg;X.fill();
 X.save();X.translate(30,1178);X.rotate(.38);X.fillStyle=mixH('#2e2622','#b9a095',lit);X.beginPath();X.ellipse(0,0,12,19,0,0,TAU);X.fill();X.fillStyle='rgba(255,255,255,.22)';X.beginPath();X.ellipse(-3,-5,4,7,0,0,TAU);X.fill();X.restore();
 X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=3;X.beginPath();X.moveTo(-24,1300);X.quadraticCurveTo(0,1292,30,1304);X.stroke();X.restore();
 X.save();X.globalCompositeOperation='screen';X.globalAlpha=.18*b;X.fillStyle=gc;pathPts([[-96,1560],[-2,1190],[50,1214],[30,1560]]);X.fill();X.fillRect(SW-30,820,40,440);X.restore()}
// ---------- statuslinje ----------
function statusBar(o={}){const c=o.col||TX;uiT(o.time||'23:47',58,54,26,c,600);
 for(let i=0;i<4;i++)rect(SW-196+i*11,46-i*6,7,8+i*6,c);
 const b=o.batt??.62;X.strokeStyle=c;X.lineWidth=2.5;rrect(SW-130,30,50,24,7);X.stroke();rect(SW-78,37,4,10,c);rr(SW-126,34,42*b,16,4,b<.15?'#ff453a':c);uiT(Math.round(b*100)+'',SW-150,52,20,c,600,'right')}
// ---------- chat ----------
const CHATF=34,CHLH=44,BMAX=420;
function wrapT(str,max,s=CHATF,w=400){X.font=F(w,s);const words=str.split(' '),L=[];let cur='';for(const wd of words){const tr=cur?cur+' '+wd:wd;if(X.measureText(tr).width>max&&cur){L.push(cur);cur=wd}else cur=tr}if(cur)L.push(cur);return L}
function avatarHer(x,y,r,a=1){X.save();X.globalAlpha*=a;const g=X.createLinearGradient(x-r,y-r,x+r,y+r);g.addColorStop(0,'#ff8fb1');g.addColorStop(1,'#c9366b');X.fillStyle=g;X.beginPath();X.arc(x,y,r,0,TAU);X.fill();
 X.save();X.beginPath();X.arc(x,y,r,0,TAU);X.clip();X.fillStyle='#3a0f22';X.beginPath();X.ellipse(x,y+r*.95,r*.75,r*.55,0,0,TAU);X.fill();X.beginPath();X.ellipse(x,y-r*.05,r*.36,r*.42,0,0,TAU);X.fill();X.beginPath();X.arc(x-r*.05,y-r*.52,r*.2,0,TAU);X.fill();X.restore();X.restore()}
function avatarHim(x,y,r,a=1){X.save();X.globalAlpha*=a;const g=X.createLinearGradient(x-r,y-r,x+r,y+r);g.addColorStop(0,'#4b6cff');g.addColorStop(1,'#1d2a6b');X.fillStyle=g;X.beginPath();X.arc(x,y,r,0,TAU);X.fill();
 X.save();X.beginPath();X.arc(x,y,r,0,TAU);X.clip();X.fillStyle='#0b1030';X.beginPath();X.ellipse(x,y+r*.95,r*.8,r*.55,0,0,TAU);X.fill();X.beginPath();X.ellipse(x,y,r*.36,r*.42,0,0,TAU);X.fill();X.fillRect(x-r*.42,y-r*.42,r*.84,r*.16);X.fillRect(x-r*.5,y-r*.3,r*1.0,r*.07);X.restore();X.restore()}
function chatHeader(o={}){rect(0,0,SW,180,'rgba(18,18,24,.96)');statusBar(o);
 X.strokeStyle=CY;X.lineWidth=5;X.lineCap='round';X.beginPath();X.moveTo(44,104);X.lineTo(28,120);X.lineTo(44,136);X.stroke();X.lineCap='butt';
 avatarHer(SW/2,110,34,o.av??1);uiT(o.name||'Hun',SW/2-(o.heart===0?0:12),170,24,TX,600,'center');if(o.heart!==0)miniHeart(SW/2+28,160,22,ACC);
 rect(0,180,SW,1.5,'#2c2c36')}
function inputBar(o={}){rect(0,SH-120,SW,120,'rgba(18,18,24,.96)');rr(96,SH-104,SW-180,60,30,'#1f1f27');uiT(o.text||'Besked',124,SH-63,26,o.text?TX:'#5d5d68');
 circ(52,SH-74,26,'#24242c');X.strokeStyle=TX2;X.lineWidth=4;X.beginPath();X.moveTo(40,SH-74);X.lineTo(64,SH-74);X.moveTo(52,SH-86);X.lineTo(52,SH-62);X.stroke();
 circ(SW-48,SH-74,26,o.send?ACC:'#24242c');X.strokeStyle='#fff';X.beginPath();X.moveTo(SW-48,SH-62);X.lineTo(SW-48,SH-88);X.moveTo(SW-58,SH-78);X.lineTo(SW-48,SH-88);X.lineTo(SW-38,SH-78);X.stroke()}
// ét chat-element: {side:0 hende/1 ham, text, kind:'text'|'typing'|'sticker'|'photo', big, status}
function msgSize(m){if(m.kind==='typing')return[120,72];if(m.kind==='sticker')return[230,210];if(m.kind==='photo')return[330,400];
 const s=m.big?54:CHATF,L=wrapT(m.text,BMAX,s,m.big?800:400);X.font=F(m.big?800:400,s);const w=Math.max(...L.map(l=>X.measureText(l).width));m._L=L;return[w+52,L.length*(m.big?62:CHLH)+30]}
function drawMsg(m,x,y,w,h,T,k){X.save();const ax=m.side?x+w:x,ay=y+h;X.translate(ax,ay);X.scale(.6+.4*k,.6+.4*k);X.translate(-ax,-ay);X.globalAlpha*=Math.min(1,k*2);
 if(m.kind==='typing'){rr(x,y,w,h,36,UI3);for(let i=0;i<3;i++){const b=Math.sin(TAU*79*T/TOTAL-i*.9);circ(x+34+i*26,y+h/2-Math.max(0,b)*6,9,`rgba(200,200,210,${.45+.4*Math.max(0,b)})`)}}
 else if(m.kind==='sticker'){X.save();X.translate(x+w/2,y+h/2);X.rotate(-.06);cut(1,{b:6,x:4,y:6,col:'rgba(0,0,0,.6)'});X.fillStyle='#fff';heartPath(0,10,206);X.fill();cut(0);const g=X.createLinearGradient(-90,-80,90,90);g.addColorStop(0,'#ff6f93');g.addColorStop(1,'#d8164f');X.fillStyle=g;heartPath(0,10,186);X.fill();X.restore()}
 else if(m.kind==='photo'){rr(x,y,w,h,28,'#222');X.save();rrect(x+6,y+6,w-12,h-12,24);X.clip();m.draw(x+6,y+6,w-12,h-12,T);X.restore()}
 else{const g=m.side?(()=>{const gg=X.createLinearGradient(x,y,x+w,y+h);gg.addColorStop(0,ACC2);gg.addColorStop(1,ACC);return gg})():UI3;rr(x,y,w,h,32,g);
  const s=m.big?54:CHATF;m._L.forEach((l,i)=>uiT(l,x+26,y+(m.big?58:44)+i*(m.big?62:CHLH)-(m.big?6:4),s,'#fff',m.big?800:400))}
 if(m.hl){X.strokeStyle=CY;X.lineWidth=4;rrect(x-6,y-6,w+12,h+12,36);X.stroke()}
 X.restore()}
// tegn en liste beskeder nedefra og op. msgs: [{t, ...}] — kun dem med t<=T vises; nyeste glider ind
function chatList(T,msgs,o={}){const bottom=SH-140+(o.scroll||0);let y=bottom;const vis=msgs.filter(m=>m.t<=T&&!(m.until<=T));
 for(let i=vis.length-1;i>=0;i--){const m=vis[i],[w,h]=msgSize(m),k=m.t<0?1:eo(lin(T,m.t,m.t+.22)),gap=(i<vis.length-1&&vis[i+1].side!==m.side)?26:12;
  const st=m.status&&i===vis.findLastIndex(q=>q.side===1)?m.status(T):null;if(st){y-=34*k;uiT(st.txt,SW-34,y+26,20,st.col||TX2,600,'right')}
  y-=h*Math.min(1,k*1.4);const x=m.side?SW-24-w:24;drawMsg(m,x,y,w,h,T,backO(k,1.4));y-=gap*k;if(y<120)break}}
// ---------- kamera-søger (bagkamera/selfie) ----------
function cameraUI(T,o={}){const top=X.createLinearGradient(0,0,0,170);top.addColorStop(0,'rgba(0,0,0,.65)');top.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=top;X.fillRect(0,0,SW,170);
 X.strokeStyle='#fff';X.lineWidth=3;X.beginPath();X.moveTo(60,80);X.lineTo(48,104);X.lineTo(60,104);X.lineTo(50,126);X.stroke();
 if(o.rec){circ(SW/2-58,96,8,'#ff453a');uiT('00:'+String(14+Math.floor(T-(o.rec||0))).padStart(2,'0'),SW/2+14,106,28,'#fff',600,'center')}
 rect(0,SH-260,SW,260,'rgba(0,0,0,.72)');['VIDEO','FOTO','PORTRÆT'].forEach((m,i)=>uiT(m,SW/2+(i-1)*150-(o.rec?-150:0),SH-214,22,m===(o.rec?'VIDEO':'FOTO')?'#ffcf3a':'#ddd',600,'center'));
 circ(SW/2,SH-110,56,'#fff');circ(SW/2,SH-110,47,'#000');circ(SW/2,SH-110,42,o.rec?'#ff453a':'#fff');
 rr(60,SH-140,62,62,12,'#333');if(o.thumb)o.thumb(60,SH-140,62,62);circ(SW-90,SH-110,34,'#2a2a2a');
 X.strokeStyle='rgba(255,255,255,.18)';X.lineWidth=1.5;[SW/3,2*SW/3].forEach(x=>{X.beginPath();X.moveTo(x,170);X.lineTo(x,SH-260);X.stroke()});[SH*.33,SH*.6].forEach(y=>{X.beginPath();X.moveTo(0,y);X.lineTo(SW,y);X.stroke()})}
// notifikations-banner der falder ned
function banner(T,t0,t1,title,body,icon){const k=eo(lin(T,t0,t0+.3))*(1-eo(lin(T,t1,t1+.3)));if(k<=0)return;X.save();X.translate(0,-200*(1-k));
 X.shadowColor='rgba(0,0,0,.5)';X.shadowBlur=20*SC;rr(22,74,SW-44,130,34,'rgba(40,40,48,.96)');X.shadowBlur=0;rr(48,104,70,70,18,icon||GRN);
 uiT(title,138,130,24,TX,700);uiT(body,138,170,24,'#d8d8de',400);uiT('nu',SW-56,130,20,TX2,400,'right');X.restore()}
// knust glas fra et nedslag (cx,cy), k = 0..1 vækst
function crackFX(cx,cy,k,a=1){if(k<=0)return;const r=R(99);X.save();X.globalAlpha=a;X.lineCap='round';
 for(let i=0;i<16;i++){let ang=i/16*TAU+r()*.3,x=cx,y=cy;const len=(300+r()*700)*k;X.strokeStyle=`rgba(255,255,255,${.5+r()*.35})`;X.lineWidth=1.5+r()*2;X.beginPath();X.moveTo(x,y);
  for(let j=0;j<7;j++){ang+=(r()-.5)*.5;x+=Math.cos(ang)*len/7;y+=Math.sin(ang)*len/7;X.lineTo(x,y);if(r()<.35){X.moveTo(x,y);const b=ang+(r()<.5?1:-1)*(.6+r()*.5);X.lineTo(x+Math.cos(b)*len*.18,y+Math.sin(b)*len*.18);X.moveTo(x,y)}}X.stroke()}
 X.strokeStyle='rgba(255,255,255,.35)';X.lineWidth=1.5;[40,95,170].forEach(rad=>{X.beginPath();for(let j=0;j<=24;j++){const a2=j/24*TAU,rr3=rad*k*(1+(r()-.5)*.25);j?X.lineTo(cx+Math.cos(a2)*rr3,cy+Math.sin(a2)*rr3):X.moveTo(cx+Math.cos(a2)*rr3,cy+Math.sin(a2)*rr3)}X.stroke()});
 X.fillStyle='rgba(255,255,255,.18)';X.beginPath();X.arc(cx,cy,26*k,0,TAU);X.fill();X.restore()}
// app-ikon (egne glyffer)
function appIcon(x,y,s,kind,col){rr(x,y,s,s,s*.24,col);X.save();X.translate(x+s/2,y+s/2);X.strokeStyle='#fff';X.fillStyle='#fff';X.lineWidth=s*.06;X.lineCap='round';const u=s/110;
 switch(kind){case'chat':X.beginPath();X.ellipse(0,-4*u,34*u,26*u,0,0,TAU);X.fill();poly([[-14*u,14*u],[-26*u,32*u],[0,18*u]],'#fff');break;
  case'phone':X.save();X.rotate(-.6);rr(-11*u,-32*u,22*u,64*u,10*u,'#fff');X.restore();break;
  case'cam':rr(-34*u,-20*u,68*u,46*u,10*u,'#fff');circ(0,3*u,15*u,col);circ(0,3*u,9*u,'#fff');rect(-14*u,-28*u,28*u,10*u,'#fff');break;
  case'photo':['#ffcc4d','#ff6b6b','#6bc6ff','#7be07b'].forEach((c,i)=>{X.save();X.rotate(i*PI/2);X.fillStyle=c;X.beginPath();X.ellipse(0,-16*u,10*u,18*u,0,0,TAU);X.fill();X.restore()});break;
  case'map':X.beginPath();X.arc(0,-8*u,20*u,PI*.85,PI*2.15);X.lineTo(0,30*u);X.closePath();X.fill();circ(0,-8*u,8*u,col);break;
  case'notes':for(let i=0;i<4;i++){X.beginPath();X.moveTo(-26*u,(-24+i*16)*u);X.lineTo(26*u,(-24+i*16)*u);X.stroke()}break;
  case'cal':uiT('19',0,24*u,44*u,'#fff',700,'center');rect(-30*u,-34*u,60*u,12*u,'#fff');break;
  case'clock':X.beginPath();X.arc(0,0,30*u,0,TAU);X.stroke();X.beginPath();X.moveTo(0,0);X.lineTo(0,-20*u);X.moveTo(0,0);X.lineTo(14*u,6*u);X.stroke();break;
  case'sun':circ(0,0,16*u,'#ffd43a');for(let i=0;i<8;i++){X.save();X.rotate(i*PI/4);X.strokeStyle='#ffd43a';X.beginPath();X.moveTo(0,22*u);X.lineTo(0,32*u);X.stroke();X.restore()}break;
  case'gear':X.beginPath();X.arc(0,0,20*u,0,TAU);X.stroke();for(let i=0;i<8;i++){X.save();X.rotate(i*PI/4);rect(-5*u,-32*u,10*u,12*u,'#fff');X.restore()}break;
  case'music':X.beginPath();X.moveTo(-8*u,18*u);X.lineTo(-8*u,-26*u);X.lineTo(22*u,-32*u);X.lineTo(22*u,12*u);X.stroke();circ(-16*u,20*u,10*u,'#fff');circ(14*u,14*u,10*u,'#fff');break;
  case'mail':rr(-32*u,-22*u,64*u,44*u,6*u,'#fff');X.strokeStyle=col;X.beginPath();X.moveTo(-30*u,-18*u);X.lineTo(0,4*u);X.lineTo(30*u,-18*u);X.stroke();break;
  case'person':circ(0,-10*u,14*u,'#fff');X.beginPath();X.ellipse(0,24*u,26*u,16*u,0,PI,TAU);X.fill();break;
  case'heart':miniHeart(0,4*u,64*u,'#fff');break;
  default:circ(0,0,20*u,'#fff')}X.lineCap='butt';X.restore()}
