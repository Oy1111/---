// Drawn objects in projector style. Each: (c, lt, t, n) where n = number of words already sung in the shot.
const OBJ={};
const TAU=Math.PI*2;
function rr(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}
function lin(c,x0,y0,x1,y1,stops){const g=c.createLinearGradient(x0,y0,x1,y1);stops.forEach(([o,col])=>g.addColorStop(o,col));return g;}
function rad(c,x,y,r0,r1,stops){const g=c.createRadialGradient(x,y,r0,x,y,r1);stops.forEach(([o,col])=>g.addColorStop(o,col));return g;}
function glow(c,x,y,r,col,a){c.save();c.globalCompositeOperation='lighter';c.globalAlpha=a;c.fillStyle=rad(c,x,y,0,r,[[0,col],[1,'rgba(0,0,0,0)']]);c.fillRect(x-r,y-r,2*r,2*r);c.restore();}
function bgWall(c,top='#2a2622',bot='#0c0b0a'){c.fillStyle=lin(c,0,0,0,1920,[[0,top],[1,bot]]);c.fillRect(0,0,1080,1920);}
function dust(c,t,n=40,cx=540,cy=1000,R=500){c.save();c.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const a=hash(i*3.1),b=hash(i*7.7);const x=cx+(a-.5)*2*R+Math.sin(t*.5+i)*20,y=cy+(b-.5)*2*R-((t*25+i*40)%200);c.globalAlpha=.25+.25*Math.sin(t*2+i);c.fillStyle='#fff';c.beginPath();c.arc(x,y,1.5+2*hash(i),0,TAU);c.fill();}c.restore();}
// person silhouette (head+shoulders), facing camera or back
function person(c,x,y,s,col='#050505',o={}){c.save();c.translate(x,y);c.scale(s,s);c.fillStyle=col;
  c.beginPath();c.ellipse(0,-150,54,66,0,0,TAU);c.fill(); // head
  if(o.bun){c.beginPath();c.arc(0,-222,30,0,TAU);c.fill();c.beginPath();c.ellipse(0,-160,64,78,0,Math.PI*.9,Math.PI*2.1);c.fill();}
  if(o.cap){c.beginPath();c.ellipse(0,-195,60,30,0,Math.PI,0);c.fill();c.fillRect(-60,-200,o.capDir?150:120,14);}
  c.fillRect(-26,-100,52,50); // neck
  c.beginPath();c.moveTo(-170,140);c.quadraticCurveTo(-165,-50,-40,-62);c.lineTo(40,-62);c.quadraticCurveTo(165,-50,170,140);c.closePath();c.fill();
  if(o.rim){c.globalCompositeOperation='lighter';c.strokeStyle=o.rim;c.lineWidth=5;c.globalAlpha=.8;c.beginPath();c.ellipse(0,-150,54,66,0,-Math.PI*.9,-Math.PI*.1);c.stroke();c.beginPath();c.moveTo(-40,-62);c.quadraticCurveTo(-165,-50,-170,140);c.stroke();}
  c.restore();}
// banknote
function note(c,x,y,rot,s,val='1000'){c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);
  c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=30;c.shadowOffsetY=12;
  rr(c,-260,-130,520,260,10);c.fillStyle=lin(c,-260,-130,260,130,[[0,'#e9e2cf'],[.5,'#cdbf9e'],[1,'#a89670']]);c.fill();c.shadowColor='transparent';
  c.strokeStyle='rgba(60,50,30,.6)';c.lineWidth=3;rr(c,-240,-112,480,224,8);c.stroke();
  for(let i=0;i<14;i++){c.strokeStyle='rgba(80,70,50,.18)';c.beginPath();c.arc(-120,0,30+i*7,0,TAU);c.stroke();}
  c.fillStyle='rgba(40,35,25,.75)';c.beginPath();c.ellipse(-120,-5,52,66,0,0,TAU);c.fill();c.beginPath();c.ellipse(-120,70,80,40,0,Math.PI,0);c.fill();
  c.font='90px A';c.fillStyle='rgba(40,35,25,.85)';c.textAlign='right';c.fillText(val,230,-30);
  c.font='26px A';c.fillText('DANMARKS NATIONALBANK',230,20);c.font='34px A';c.fillText(val==='1000'?'ET TUSINDE KRONER':'ET HUNDREDE KRONER',230,70);
  c.fillStyle=lin(c,-260,-130,260,130,[[0,'rgba(255,255,255,.25)'],[.4,'rgba(255,255,255,0)'],[1,'rgba(0,0,0,.25)']]);rr(c,-260,-130,520,260,10);c.fill();
  c.restore();}

OBJ.d_cash=(c,lt,t,n)=>{bgWall(c,'#3a3022','#0a0806');glow(c,540,900,700,'rgba(255,220,150,.35)',1);
  const N=8+n*3;for(let i=0;i<N;i++){const born=i*.07-.3;if(lt<born)continue;const k=lt-born;const x=540+(hash(i)-.5)*760+Math.sin(k*2+i)*40,y=500+hash(i+5)*900*Math.min(1,.35+k/1.6)+Math.sin(k*3+i)*20;note(c,x,y,(hash(i+2)-.5)*1.4+Math.sin(k*2+i)*.2,.75+.4*hash(i+9),'1000');}
  dust(c,t,50);};

OBJ.d_envelope=(c,lt,t,n)=>{bgWall(c,'#2e2a26','#080706');glow(c,540,1000,650,'rgba(255,210,140,.4)',1);
  c.save();c.translate(540,1050);c.rotate(-.05);
  // notes sticking out
  for(let i=0;i<4;i++){note(c,-80+i*50,-150-Math.min(1,lt*2)*40-i*18,-.25+i*.15,.75);}
  c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=40;c.shadowOffsetY=20;
  rr(c,-360,-200,720,430,14);c.fillStyle=lin(c,0,-200,0,230,[[0,'#efe6d2'],[1,'#c9b894']]);c.fill();c.shadowColor='transparent';
  c.fillStyle='rgba(0,0,0,.08)';c.beginPath();c.moveTo(-360,230);c.lineTo(0,20);c.lineTo(360,230);c.fill();
  const close=Math.min(1,Math.max(0,(n-2)/2)); // flap closes
  c.save();c.scale(1,1-2*close);c.fillStyle=lin(c,0,-200,0,60,[[0,'#e2d6bb'],[1,'#bfae88']]);c.beginPath();c.moveTo(-360,-200);c.lineTo(0,60);c.lineTo(360,-200);c.closePath();c.fill();c.restore();
  c.font='italic 120px P';c.fillStyle='#4a3420';c.textAlign='center';c.fillText('mama',0,170);
  if(close>.9){c.fillStyle='#8a1a1a';c.beginPath();c.arc(0,-200+260*0,0,0,0);c.fill();c.save();c.translate(0,-200+ (1-2*close)*260);c.fillStyle='#9a1c1c';c.beginPath();c.moveTo(0,30);c.bezierCurveTo(-60,-20,-30,-70,0,-35);c.bezierCurveTo(30,-70,60,-20,0,30);c.fill();c.restore();}
  c.restore();dust(c,t,40);};

function windowScene(c,lt,t,n,who){bgWall(c,'#1c1a18','#050505');
  // wall bricks texture
  c.strokeStyle='rgba(255,255,255,.04)';c.lineWidth=2;for(let y=0;y<1920;y+=60){c.beginPath();c.moveTo(0,y);c.lineTo(1080,y);c.stroke();for(let x=(y/60%2)*60;x<1080;x+=120){c.beginPath();c.moveTo(x,y);c.lineTo(x,y+60);c.stroke();}}
  const wx=270,wy=640,ww=540,wh=760;
  glow(c,540,1020,700,'rgba(255,190,90,.55)',1);
  c.fillStyle=lin(c,0,wy,0,wy+wh,[[0,'#ffcf6a'],[1,'#f09a2a']]);c.fillRect(wx,wy,ww,wh);
  if(who==='mom'){ person(c,560+Math.sin(t*.8)*6,1300,1.55,'#140a02',{bun:1}); c.save();c.fillStyle='#140a02';c.translate(700,1080);c.rotate(-.5);rr(c,-25,-120,50,170,20);c.fill();c.restore(); }
  else { // city lights behind, father and son from back
    c.fillStyle='#1d1206';for(let i=0;i<9;i++){const h=150+hash(i)*300;c.fillRect(wx+i*60,wy+wh-h,58,h);}
    for(let i=0;i<40;i++){const on=i<Math.min(40,n*10+lt*4);if(!on)continue;c.fillStyle='#ffe9a8';c.fillRect(wx+8+(i%9)*60+((i*7)%3)*14,wy+wh-60-((i*13)%8)*34,10,14);}
    person(c,470,1420,1.25,'#0b0601',{}); person(c,650,1440,1.45,'#0b0601',{});
    c.strokeStyle='#0b0601';c.lineWidth=46;c.lineCap='round';c.beginPath();c.moveTo(520,1330);c.quadraticCurveTo(560,1300,600,1312);c.stroke(); }
  // frame & cross
  c.fillStyle='#120c06';c.fillRect(wx+ww/2-9,wy,18,wh);c.fillRect(wx,wy+wh*.42,ww,18);
  c.strokeStyle='#1a120a';c.lineWidth=36;c.strokeRect(wx,wy,ww,wh);
  c.fillStyle='#0d0905';c.fillRect(wx-60,wy+wh+18,ww+120,40);
  // light spill on floor
  c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.25;c.fillStyle=lin(c,0,wy+wh,0,1920,[[0,'rgba(255,190,90,.8)'],[1,'rgba(0,0,0,0)']]);c.beginPath();c.moveTo(wx,wy+wh+58);c.lineTo(wx+ww,wy+wh+58);c.lineTo(wx+ww+260,1920);c.lineTo(wx-260,1920);c.fill();c.restore();
  dust(c,t,30,540,1000,300);}
OBJ.d_mom=(c,lt,t,n)=>windowScene(c,lt,t,n,'mom');
OBJ.d_dad=(c,lt,t,n)=>windowScene(c,lt,t,n,'dad');

function phone(c,x,y,s,rot,lines,lt,seed){c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);
  c.shadowColor='rgba(0,0,0,.7)';c.shadowBlur=40;rr(c,-120,-240,240,480,34);c.fillStyle='#0a0a0c';c.fill();c.shadowColor='transparent';
  c.strokeStyle='#555';c.lineWidth=4;c.stroke();rr(c,-108,-226,216,452,26);c.fillStyle=lin(c,0,-226,0,226,[[0,'#1e2533'],[1,'#0e121a']]);c.fill();
  for(let i=0;i<lines;i++){const left=hash(seed+i)>.5;const w=80+hash(seed*3+i)*90;c.fillStyle=left?'#d8dde8':'#3f7fe0';rr(c,left?-96:96-w,-190+i*62,w,44,20);c.fill();
    c.fillStyle=left?'#7a8090':'#cfe0ff';for(let j=0;j<3;j++){c.beginPath();c.arc((left?-96:96-w)+22+j*16,-168+i*62,5,0,TAU);c.fill();}}
  glow(c,0,0,260,'rgba(120,160,255,.3)',1);c.restore();}
OBJ.d_phones=(c,lt,t,n)=>{bgWall(c,'#15171c','#050506');
  for(let i=0;i<6;i++){const col=i%3,row=(i/3)|0;phone(c,230+col*310+Math.sin(t+i)*6,820+row*560,.95,(hash(i)-.5)*.2,Math.min(6,1+Math.floor((lt*6+i*2))),lt,i*11);}};

function bubble(c,x,y,w,h,txt,a,col='#f4f1ea'){c.save();c.globalAlpha=a;c.fillStyle=col;c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=30;
  c.beginPath();c.ellipse(x,y,w,h,0,0,TAU);c.fill();c.beginPath();c.moveTo(x-w*.4,y+h*.6);c.lineTo(x-w*.65,y+h*1.35);c.lineTo(x-w*.05,y+h*.85);c.fill();c.shadowColor='transparent';
  c.fillStyle='#111';c.font=(h*.8|0)+'px A';c.textAlign='center';c.textBaseline='middle';c.fillText(txt,x,y+4);c.restore();}
OBJ.d_bubble=(c,lt,t,n)=>{bgWall(c,'#1b1b1e','#060607');
  const k=Math.max(1,n);for(let i=0;i<k;i++){const ph=hash(i*5.3);const x=300+ph*480,y=760+hash(i*2.1)*520;const age=lt-i*.15;if(age<0)continue;const pop=Math.min(1,age/.12);
    bubble(c,x,y,200*pop*(1-.1*i/k),120*pop,'BLA',1-.08*(k-1-i));}
  // talking mouths silhouettes
  person(c,180,1650,1.1,'#000',{});person(c,900,1680,1.2,'#000',{cap:1});};

OBJ.d_board=(c,lt,t,n)=>{bgWall(c,'#22201c','#080706');
  c.save();c.translate(540,1000);c.fillStyle='#4a3420';rr(c,-470,-420,940,840,10);c.fill();c.fillStyle=lin(c,0,-400,0,400,[[0,'#1f2b22'],[1,'#131b15']]);c.fillRect(-445,-395,890,790);
  c.globalAlpha=.08;c.fillStyle='#fff';for(let i=0;i<30;i++){c.fillRect(-440+hash(i)*800,-380+hash(i+3)*760,120,6);}c.globalAlpha=1;
  const s='M + O + L + O', s2='= ∞ $';const prog=Math.min(1,lt/.6);
  c.font='italic 150px P';c.fillStyle='#f4f0d8';c.textAlign='center';c.shadowColor='rgba(255,255,220,.6)';c.shadowBlur=18;
  c.fillText(s.slice(0,Math.ceil(s.length*prog)),0,-60);if(prog>=1){c.font='italic 190px P';const p2=Math.min(1,(lt-.6)/.5);c.fillText(s2.slice(0,Math.ceil(s2.length*p2)),0,170);}
  // chalk sparks
  if(prog<1){const x=-330+660*prog;c.globalCompositeOperation='lighter';for(let i=0;i<14;i++){c.fillStyle='#fff';c.globalAlpha=Math.random();c.fillRect(x+Math.random()*60-30,-100+Math.random()*80,4,4);}}
  c.restore();};

OBJ.d_notif=(c,lt,t,n)=>{bgWall(c,'#1a1d22','#050506');
  // hand holding phone
  c.save();c.translate(540,1060);c.rotate(-.06);
  c.fillStyle='#0c0b0a';rr(c,-260,-480,520,960,60);c.fill();c.strokeStyle='#444';c.lineWidth=6;c.stroke();
  rr(c,-236,-456,472,912,44);c.fillStyle=lin(c,0,-456,0,456,[[0,'#11233a'],[1,'#05070b']]);c.fill();
  c.font='120px A';c.fillStyle='#e8eef8';c.textAlign='center';c.fillText('21:47',0,-250);
  const sl=Math.min(1,lt/.3);c.translate(0,-120-40*(1-sl));c.globalAlpha=sl;rr(c,-210,-70,420,190,30);c.fillStyle='rgba(235,240,250,.95)';c.fill();
  c.fillStyle='#1a7f3a';rr(c,-185,-45,70,70,16);c.fill();c.fillStyle='#fff';c.font='50px A';c.fillText('kr',-150,8);
  c.textAlign='left';c.fillStyle='#111';c.font='38px A';c.fillText('INDBETALING MODTAGET',-95,-12);
  const v=Math.floor(Math.min(1,lt/1.2)*250000);c.font='64px A';c.fillStyle=lt>1.2?'#1a9f4a':'#111';c.fillText('+'+v.toLocaleString('da-DK')+' kr',-95,70);
  c.restore();
  // fingers
  c.fillStyle='#0a0806';for(let i=0;i<4;i++){rr(c,230+(i%2)*8,820+i*120,140,90,45);c.fill();}rr(c,140,1380,300,420,120);c.fill();
  glow(c,540,1000,700,'rgba(100,200,140,.25)',lt>1.2?1.5:.6);};

OBJ.d_stack=(c,lt,t,n)=>{bgWall(c,'#3c3220','#0a0806');glow(c,540,1150,650,'rgba(255,200,110,.45)',1);
  const N=Math.min(14,4+Math.floor(lt*7)+n*2);for(let s=0;s<3;s++){const bx=280+s*260;for(let i=0;i<N-(s===1?0:3);i++){const y=1500-i*40;c.save();c.translate(bx,y);c.fillStyle=lin(c,-170,0,170,0,[[0,'#9e8c66'],[.5,'#e6dcc2'],[1,'#8d7b56']]);c.fillRect(-160,-38,320,38);c.fillStyle='rgba(0,0,0,.25)';c.fillRect(-160,-6,320,6);c.fillStyle='#b23a2a';c.fillRect(-28,-38,56,38);c.restore();}}
  // falling note
  note(c,540+Math.sin(lt*2)*120,500+lt*300,Math.sin(lt*3)*.6,.7);dust(c,t,40);};

OBJ.d_shadows=(c,lt,t,n)=>{bgWall(c,'#4a443c','#14120f');glow(c,540,1150,600,'rgba(255,210,140,.7)',1);
  // grey copies lagging
  const pose=Math.sin(t*3)*.15;
  for(let i=0;i<4;i++){const x=[160,340,740,920][i];const lag=Math.sin((t-.35)*3)*.15;c.save();c.translate(x,1560);c.rotate(lag);person(c,0,0,.85,'rgba(70,70,80,'+(Math.max(.15,.7-n*.15))+')',{cap:1});c.restore();}
  c.save();c.translate(540,1600);c.rotate(pose);person(c,0,0,1.25,'#000',{cap:1,rim:'#ffd070'});c.restore();
  // wall shadow
  c.save();c.globalAlpha=.35;c.translate(620,1350);c.scale(1.6,1.6);c.rotate(pose);person(c,0,0,1,'#000',{cap:1});c.restore();};

function sunsetSea(c,lt,t,sunY=900){c.fillStyle=lin(c,0,0,0,1300,[[0,'#2c1f3a'],[.5,'#c4683a'],[1,'#f2b05a']]);c.fillRect(0,0,1080,1300);
  glow(c,540,sunY,500,'rgba(255,220,140,.8)',1);c.fillStyle='#ffe2a0';c.beginPath();c.arc(540,sunY,130,0,TAU);c.fill();
  c.fillStyle=lin(c,0,1100,0,1920,[[0,'#3a2a2a'],[1,'#0a0a10']]);c.fillRect(0,1100,1080,820);
  c.save();c.globalCompositeOperation='lighter';for(let i=0;i<26;i++){const y=1120+i*i*1.3;c.globalAlpha=.5-i*.017;c.fillStyle='#ffcf80';const w=260-i*6+Math.sin(t*2+i)*30;c.fillRect(540-w/2+Math.sin(t+i)*20,y,w,4);}c.restore();}
function palm(c,x,y,s,lean){c.save();c.translate(x,y);c.scale(s,s);c.strokeStyle='#050505';c.lineWidth=26;c.lineCap='round';c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(lean*60,-300,lean*120,-620);c.stroke();
  c.translate(lean*120,-620);c.fillStyle='#050505';for(let i=0;i<8;i++){const a=i/8*TAU+Math.sin(Date.now?0:0);c.save();c.rotate(a);c.beginPath();c.moveTo(0,0);c.quadraticCurveTo(140,-60,280,40);c.quadraticCurveTo(140,-10,0,10);c.fill();c.restore();}c.restore();}
function plane(c,x,y,s,rot){c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.fillStyle='#111';c.beginPath();c.ellipse(0,0,120,16,0,0,TAU);c.fill();c.beginPath();c.moveTo(-10,0);c.lineTo(-50,-90);c.lineTo(-20,-90);c.lineTo(40,0);c.lineTo(-20,90);c.lineTo(-50,90);c.fill();c.beginPath();c.moveTo(-100,0);c.lineTo(-125,-40);c.lineTo(-110,-40);c.lineTo(-80,0);c.fill();c.restore();}
OBJ.d_bali=(c,lt,t,n)=>{sunsetSea(c,lt,t);
  // split gate (candi bentar)
  c.fillStyle='#0b0806';for(const sd of [-1,1]){c.beginPath();const bx=540+sd*120;c.moveTo(bx,1250);for(let k=0;k<7;k++){const y=1250-k*90;const w=170-k*20;c.lineTo(bx+sd*w,y);c.lineTo(bx+sd*w,y-60);c.lineTo(bx+sd*(w-14),y-60);}c.lineTo(bx,1250-7*90-40);c.closePath();c.fill();}
  c.fillRect(0,1240,1080,700);palm(c,110,1300,1.1,-.6);palm(c,980,1320,.95,.7);
  const p=Math.min(1,lt/1.4);c.setLineDash([18,16]);c.strokeStyle='rgba(255,255,255,.8)';c.lineWidth=5;c.beginPath();c.moveTo(80,700);c.quadraticCurveTo(540,450,80+900*p,700-250*Math.sin(p*Math.PI)*.8);c.stroke();c.setLineDash([]);
  plane(c,80+900*p,700-250*Math.sin(p*Math.PI)*.8,.9,-.3+p*.6);};
OBJ.d_panama=(c,lt,t,n)=>{c.fillStyle=lin(c,0,0,0,1300,[[0,'#0a1630'],[1,'#3a6ab0']]);c.fillRect(0,0,1080,1920);glow(c,540,1150,700,'rgba(140,190,255,.5)',1);
  // skyline with tall towers
  const tw=[[60,520],[150,700],[230,610],[300,860],[390,760],[470,980],[560,700],[640,900],[720,620],[800,820],[890,560],[970,690]];
  tw.forEach(([x,h],i)=>{c.fillStyle='#050912';c.fillRect(x-10,1300-h,78,h);for(let y=1300-h+20;y<1290;y+=34)for(let k=0;k<3;k++){if(hash(i*99+y+k)>.5){c.fillStyle='rgba(255,236,170,.85)';c.fillRect(x+k*22-2,y,12,16);}}});
  c.fillStyle='#050912';c.beginPath();c.moveTo(470,1300-980);c.lineTo(500,1300-1140);c.lineTo(530,1300-980);c.fill(); // spire
  c.fillStyle=lin(c,0,1300,0,1920,[[0,'#0f2240'],[1,'#02040a']]);c.fillRect(0,1300,1080,620);
  c.save();c.globalCompositeOperation='lighter';tw.forEach(([x,h],i)=>{c.globalAlpha=.25;c.fillStyle='#ffe0a0';c.fillRect(x+10+Math.sin(t*2+i)*6,1310,26,h*.35);});c.restore();
  plane(c,-100+lt*500,500-lt*60,.8,-.1);};

OBJ.d_minibar=(c,lt,t,n)=>{bgWall(c,'#241c14','#060504');const op=Math.min(1,lt/.25);
  c.save();c.translate(540,1080);c.fillStyle='#120d08';rr(c,-330,-430,660,860,20);c.fill();
  c.fillStyle=lin(c,0,-400,0,400,[[0,'#fff1c8'],[1,'#e0b060']]);c.globalAlpha=op;c.fillRect(-300,-400,600,800);c.globalAlpha=1;
  // shelves + bottles
  for(let r=0;r<3;r++){const y=-260+r*260;c.fillStyle='rgba(120,90,50,.8)';c.fillRect(-300,y+110,600,12);
    for(let k=0;k<6;k++){const x=-250+k*95;const h=110+hash(r*9+k)*70;c.fillStyle=['#3a1a0a','#1a2a12','#5a3010','#20120a'][(r+k)%4];rr(c,x,y+110-h,56,h,14);c.fill();c.fillRect(x+18,y+110-h-40,20,44);
      c.fillStyle='rgba(255,255,255,.55)';c.fillRect(x+8,y+110-h+12,6,h-30);c.fillStyle='#e8d8b0';c.fillRect(x+4,y+110-h*.55,48,h*.25);}}
  // door swinging
  c.save();c.translate(300,0);c.scale(Math.max(.05,Math.cos(op*1.4)),1);c.fillStyle=lin(c,0,-430,0,430,[[0,'#3a2e22'],[1,'#120d08']]);rr(c,-600,-430,600,860,16);c.fill();c.restore();
  c.restore();glow(c,540,1080,700,'rgba(255,210,130,.5)',op);dust(c,t,40);};

OBJ.d_rolex=(c,lt,t,n)=>{bgWall(c,'#1d1a16','#050404');glow(c,540,1000,600,'rgba(255,215,140,.35)',1);
  c.save();c.translate(540,1000);c.rotate(Math.sin(t*.6)*.05);
  // bracelet
  for(const sd of [-1,1])for(let i=0;i<6;i++){const y=sd*(330+i*110);c.fillStyle=lin(c,-170,0,170,0,[[0,'#6a4a14'],[.3,'#f4d27a'],[.5,'#fff2c0'],[.7,'#d4a84a'],[1,'#5a3e10']]);rr(c,-170+i*4,y-50,340-i*8,96,14);c.fill();c.fillStyle='rgba(0,0,0,.3)';c.fillRect(-60,y-50,8,96);c.fillRect(52,y-50,8,96);}
  // case + bezel
  c.fillStyle=lin(c,-330,-330,330,330,[[0,'#fff0b8'],[.4,'#d6a84a'],[1,'#5a3a0c']]);c.beginPath();c.arc(0,0,330,0,TAU);c.fill();
  c.fillStyle='#0a0a0a';c.beginPath();c.arc(0,0,280,0,TAU);c.fill();c.fillStyle='#e8c86a';for(let i=0;i<60;i++){c.save();c.rotate(i/60*TAU);c.fillRect(-3,-275,6,i%5?14:30);c.restore();}
  c.fillStyle=rad(c,-60,-80,10,240,[[0,'#2a4a7a'],[1,'#0a1428']]);c.beginPath();c.arc(0,0,235,0,TAU);c.fill();
  for(let i=0;i<12;i++){c.save();c.rotate(i/12*TAU);c.fillStyle='#f6e6b0';i%3? (c.beginPath(),c.arc(0,-195,14,0,TAU),c.fill()) : c.fillRect(-12,-215,24,50);c.restore();}
  c.fillStyle='#f6e6b0';c.font='34px A';c.textAlign='center';c.fillText('♛',0,-110);c.font='24px A';c.fillText('OYSTER PERPETUAL',0,-75);
  const sec=t*6;c.save();c.rotate(t*.3+1);c.fillStyle='#f6e6b0';rr(c,-9,-150,18,170,8);c.fill();c.restore();c.save();c.rotate(t*.05+3.6);rr(c,-12,-110,24,130,10);c.fillStyle='#f6e6b0';c.fill();c.restore();c.save();c.rotate(sec);c.fillStyle='#e04030';c.fillRect(-2,-200,4,230);c.restore();
  c.fillStyle='#f6e6b0';c.beginPath();c.arc(0,0,14,0,TAU);c.fill();
  // glass sweep
  const sw=((lt*1.4)%2)-1;c.save();c.beginPath();c.arc(0,0,235,0,TAU);c.clip();c.globalCompositeOperation='lighter';c.fillStyle=lin(c,sw*400-120,-300,sw*400+120,300,[[0,'rgba(255,255,255,0)'],[.5,'rgba(255,255,255,.35)'],[1,'rgba(255,255,255,0)']]);c.fillRect(-300,-300,600,600);c.restore();
  c.restore();};

OBJ.d_tower=(c,lt,t,n)=>{c.fillStyle=lin(c,0,0,0,1920,[[0,'#140c04'],[1,'#3a2410']]);c.fillRect(0,0,1080,1920);
  // looking up: converging towers
  const vp=[540,-300];for(const sd of [-1,1]){for(let k=0;k<3;k++){const bx=540+sd*(220+k*260);c.fillStyle=k===0?'#0a0603':'#120a04';c.beginPath();c.moveTo(bx-sd*0,1920);c.lineTo(bx+sd*240,1920);c.lineTo(vp[0]+sd*(60+k*90),vp[1]);c.lineTo(vp[0]+sd*(10+k*80),vp[1]);c.fill();
    for(let r=0;r<22;r++){const f=r/22;const y=1920-f*f*1700-f*200;const x0=bx+(vp[0]+sd*(30+k*85)-bx)*(1-Math.pow(1-f,1))*0.9;if(hash(r*7+k*13+(sd>0?50:0))>.45){c.fillStyle='rgba(255,210,120,'+(.9-f*.5)+')';c.fillRect(x0+sd*20,y,34*(1-f*.8),30*(1-f*.8));}}}}
  glow(c,540,-100,900,'rgba(255,220,150,.7)',1);dust(c,t,40,540,700,500);};

OBJ.d_chess=(c,lt,t,n)=>{bgWall(c,'#211c15','#050403');glow(c,540,900,600,'rgba(255,215,140,.4)',1);
  // board perspective
  c.save();for(let r=0;r<8;r++)for(let k=0;k<8;k++){const y0=1250+r*60,y1=y0+60;const w0=420+r*70,w1=w0+70;const x0=540-w0+k*w0/4,x1=540-w1+k*w1/4;c.fillStyle=(r+k)%2?'#1a140c':'#c8b48a';c.beginPath();c.moveTo(x0,y0);c.lineTo(x0+w0/4,y0);c.lineTo(x1+w1/4,y1);c.lineTo(x1,y1);c.fill();}c.restore();
  // king
  c.save();c.translate(540,1300);const s=1.2;c.scale(s,s);c.fillStyle=lin(c,-150,0,150,0,[[0,'#3a2a10'],[.35,'#f5d27a'],[.55,'#fff0c0'],[1,'#5a3a0c']]);
  c.beginPath();c.moveTo(-150,0);c.lineTo(150,0);c.lineTo(120,-60);c.lineTo(70,-80);c.quadraticCurveTo(40,-300,90,-420);c.lineTo(-90,-420);c.quadraticCurveTo(-40,-300,-70,-80);c.lineTo(-120,-60);c.closePath();c.fill();
  c.beginPath();c.ellipse(0,-440,110,30,0,0,TAU);c.fill();c.beginPath();c.moveTo(-80,-460);c.quadraticCurveTo(0,-620,80,-460);c.fill();c.fillRect(-14,-700,28,120);c.fillRect(-50,-664,100,26);c.restore();
  const ph=(lt*1.5)%2;if(ph<.6){star(560,560,140*Math.sin(ph/.6*Math.PI),1);}
  // opponent pieces falling
  for(let i=0;i<Math.min(4,n+1);i++){c.save();c.translate(230+i*200,1480);c.rotate(Math.min(1.4,(lt-i*.2)*3));c.fillStyle='#222';rr(c,-40,-160,80,160,20);c.fill();c.beginPath();c.arc(0,-180,40,0,TAU);c.fill();c.restore();}};

OBJ.d_car=(c,lt,t,n)=>{c.fillStyle=lin(c,0,0,0,1920,[[0,'#050508'],[.5,'#141018'],[1,'#050505']]);c.fillRect(0,0,1080,1920);
  // road
  c.fillStyle='#0d0d10';c.beginPath();c.moveTo(500,700);c.lineTo(580,700);c.lineTo(1080,1920);c.lineTo(0,1920);c.fill();
  for(let i=0;i<10;i++){const f=((i/10+lt*.9)%1);const y=700+f*f*1220;const w=4+f*40;c.fillStyle='rgba(255,255,255,'+(f*.8)+')';c.fillRect(540-w/2,y,w,40*f+6);}
  // streetlights
  for(let i=0;i<6;i++){const f=((i/6+lt*.5)%1);const y=700+f*f*1000;const x=540+(f*f*700+30);glow(c,x,y-200*f,80+f*200,'rgba(255,180,90,.7)',1);glow(c,1080-x,y-200*f,80+f*200,'rgba(255,180,90,.7)',1);}
  // car from behind
  c.save();c.translate(540+Math.sin(t*2)*6,1450);c.fillStyle='#030303';rr(c,-330,-230,660,300,50);c.fill();c.beginPath();c.moveTo(-250,-230);c.quadraticCurveTo(0,-400,250,-230);c.fill();
  c.fillStyle='rgba(120,120,140,.25)';c.beginPath();c.moveTo(-200,-240);c.quadraticCurveTo(0,-360,200,-240);c.fill();
  for(const sd of [-1,1]){c.fillStyle='#ff2020';rr(c,sd*200-(sd>0?0:130),-150,130,36,12);c.fill();glow(c,sd*265,-130,200,'rgba(255,40,40,.9)',1);}
  c.fillStyle='#f4f4f4';rr(c,-70,-60,140,40,4);c.fill();c.fillStyle='#000';c.font='30px A';c.textAlign='center';c.fillText('MOLO 1',0,-30);
  c.fillStyle='#000';rr(c,-310,40,120,80,20);c.fill();rr(c,190,40,120,80,20);c.fill();c.restore();
  // light trails
  c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.5;for(const sd of [-1,1]){c.strokeStyle='rgba(255,40,40,.8)';c.lineWidth=10;c.beginPath();c.moveTo(540+sd*265,1320);c.quadraticCurveTo(540+sd*120,1000,540+sd*20,720);c.stroke();}c.restore();};

OBJ.d_barrier=(c,lt,t,n)=>{c.fillStyle=lin(c,0,0,0,1920,[[0,'#06070c'],[1,'#151015']]);c.fillRect(0,0,1080,1920);
  glow(c,540,900,700,'rgba(255,90,70,.35)',1);
  c.fillStyle='#0b0b0e';c.beginPath();c.moveTo(440,800);c.lineTo(640,800);c.lineTo(1080,1920);c.lineTo(0,1920);c.fill();
  // booth & sign
  c.fillStyle='#111';c.fillRect(760,760,220,420);c.fillStyle='rgba(255,220,160,.7)';c.fillRect(790,820,160,120);
  c.fillStyle='#1a3a8a';rr(c,250,560,580,150,10);c.fill();c.strokeStyle='#fff';c.lineWidth=6;rr(c,262,572,556,126,8);c.stroke();
  c.fillStyle='#fff';c.font='96px A';c.textAlign='center';c.fillText('GRÆNSE',540,670);
  for(let i=0;i<12;i++){c.save();c.translate(540+(i-5.5)*80,560);c.fillStyle='#f4d020';c.beginPath();for(let k=0;k<5;k++){const a=k/5*TAU-Math.PI/2;c.lineTo(Math.cos(a)*12,Math.sin(a)*12-30);const b=a+TAU/10;c.lineTo(Math.cos(b)*5,Math.sin(b)*5-30);}c.fill();c.restore();}
  // barrier arm rising
  const up=Math.min(1,Math.max(0,(lt-.3)/.8));c.save();c.translate(230,1180);c.fillStyle='#222';c.fillRect(-40,-40,80,320);c.rotate(-up*1.3);
  for(let k=0;k<10;k++){c.fillStyle=k%2?'#d01818':'#f4f4f4';c.fillRect(k*70,-24,70,48);}c.restore();
  glow(c,230,1150,120,'rgba(255,40,40,.9)',.6+.4*Math.sin(t*10));
  // car lights coming
  glow(c,470,1700,260,'rgba(255,250,220,.6)',1);glow(c,610,1700,260,'rgba(255,250,220,.6)',1);};

OBJ.d_case=(c,lt,t,n)=>{bgWall(c,'#3a3022','#0a0806');const op=Math.min(1,Math.max(0,(lt-.05)/.35));
  c.save();c.translate(540,1150);c.scale(1.15,1.15);
  // light from inside
  c.save();c.globalCompositeOperation='lighter';c.globalAlpha=op;c.fillStyle=lin(c,0,0,0,-1200,[[0,'rgba(255,215,120,.9)'],[1,'rgba(255,215,120,0)']]);c.beginPath();c.moveTo(-400,-20);c.lineTo(400,-20);c.lineTo(700,-1300);c.lineTo(-700,-1300);c.fill();c.restore();
  c.fillStyle=lin(c,0,0,0,300,[[0,'#2a1d10'],[1,'#0d0805']]);rr(c,-420,-20,840,300,24);c.fill();
  c.fillStyle='#ffe2a0';c.globalAlpha=op;c.fillRect(-390,-20,780,30);c.globalAlpha=1;
  for(let i=0;i<5;i++){c.fillStyle=lin(c,-80,0,80,0,[[0,'#9e8c66'],[.5,'#f0e6cc'],[1,'#8d7b56']]);c.fillRect(-380+i*155,-10-op*20,140,24);c.fillStyle='#b23a2a';c.fillRect(-325+i*155,-10-op*20,30,24);}
  c.save();c.translate(0,-20);c.scale(1,Math.cos(op*1.25));c.fillStyle=lin(c,0,-280,0,0,[[0,'#3a2a16'],[1,'#1a120a']]);rr(c,-420,-280,840,280,24);c.fill();c.restore();
  for(const sd of [-1,1]){c.fillStyle=lin(c,0,-20,0,20,[[0,'#fff0b0'],[1,'#8a6a20']]);rr(c,sd*250-30,-30,60,40,6);c.fill();}
  c.fillStyle='#0d0805';rr(c,-100,-60-Math.cos(op*1.25)*280,200,40,16);c.fill();
  c.restore();dust(c,t,50,540,900,400);};

OBJ.d_crowd=(c,lt,t,n)=>{bgWall(c,'#2a2a2c','#0a0a0b');
  for(let r=0;r<4;r++)for(let k=0;k<7;k++){const x=60+k*160+(r%2)*80+(hash(r*10+k)-.5)*40,y=1150+r*190;person(c,x,y,.55+r*.18,'rgba('+(60+r*10)+','+(60+r*10)+','+(66+r*10)+',1)',{cap:hash(k+r)>.6});}
  // one lit figure walking against
  glow(c,540,1150,320,'rgba(255,220,150,.7)',1);person(c,540,1500+Math.sin(t*4)*6,1.3,'#000',{cap:1,rim:'#ffe0a0'});};

OBJ.d_chain=(c,lt,t,n)=>{bgWall(c,'#1f1a12','#050403');glow(c,540,1000,650,'rgba(255,215,140,.4)',1);
  c.save();c.translate(540,700);c.rotate(Math.sin(t)*.08);
  for(let i=0;i<34;i++){const a=Math.PI*.12+i/33*Math.PI*.76;const x=Math.cos(a)*420,y=Math.sin(a)*700;c.save();c.translate(x,y);c.rotate(a+(i%2?0:Math.PI/2));c.lineWidth=20;
    c.strokeStyle=lin(c,-40,-25,40,25,[[0,'#6a4a10'],[.4,'#ffe7a0'],[1,'#8a6018']]);c.beginPath();c.ellipse(0,0,38,22,0,0,TAU);c.stroke();c.restore();}
  // pendant
  c.translate(0,740);c.fillStyle=lin(c,-120,-120,120,120,[[0,'#fff2c0'],[.5,'#e0a840'],[1,'#6a4a10']]);c.font='280px A';c.textAlign='center';c.fillText('M',0,120);c.restore();};
