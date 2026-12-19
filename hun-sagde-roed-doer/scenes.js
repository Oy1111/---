// HUN SAGDE · RØD DØR — én scene pr. linje, hver overgang er et match-cut (hjerte -> bryst -> øje -> hoved -> ...).
// sN(t,T,i): t = lokal tid i scenen (på 2'ere), T = global videotid (på 2'ere).
const wtn=(i,s,n=1)=>{let c=0;for(const w of LINES[i].w)if(norm(w[0]).startsWith(s)&&++c===n)return w[1];console.warn('mangler',i,s,n);return LINES[i].w[0][1]};
const ease=(T,a,d=.25)=>eo(lin(T,a,a+d)),pop=(T,a,d=.28)=>T<a?0:backO(lin(T,a,a+d)),hit=(T,a,k=7)=>T<a?0:Math.exp(-(T-a)*k);
// kamera-nøgler [t,cx,cy,z,sx,sy]: verdenspunkt (cx,cy) vises i skærmpunkt (sx,sy) med zoom z (log-interpoleret)
function camK(T,K){let a=K[0],b=K[0];for(let i=0;i<K.length;i++){if(T>=K[i][0])a=K[i],b=K[Math.min(i+1,K.length-1)]}
 const k=b===a?0:eio(lin(T,a[0],b[0])),z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k));return{cx:lerp(a[1],b[1],k),cy:lerp(a[2],b[2],k),z,sx:lerp(a[4],b[4],k),sy:lerp(a[5],b[5],k)}}
function applyCam(C){X.translate(C.sx,C.sy);X.scale(C.z,C.z);X.translate(-C.cx,-C.cy)}
function topBand(a){const g=X.createLinearGradient(0,0,0,820);g.addColorStop(0,`rgba(12,12,12,${a})`);g.addColorStop(.6,`rgba(12,12,12,${a*.55})`);g.addColorStop(1,'rgba(12,12,12,0)');X.fillStyle=g;X.fillRect(-60,-60,W+120,880)}
function fullBG(c){X.fillStyle=c;X.fillRect(-60,-60,W+120,H+120)}
function spot(x,y,r,a){const g=X.createRadialGradient(x,y,20,x,y,r);g.addColorStop(0,`rgba(236,228,212,${a})`);g.addColorStop(1,'rgba(236,228,212,0)');X.fillStyle=g;X.fillRect(-60,-60,W+120,H+120)}
function redFlash(a){if(a<=0)return;const g=X.createRadialGradient(540,1100,300,540,1000,1300);g.addColorStop(0,'rgba(212,57,43,0)');g.addColorStop(1,`rgba(212,57,43,${a})`);X.fillStyle=g;X.fillRect(-60,-60,W+120,H+120)}

// ================= 0: hjerte-låsen (start = slut) =================
const HC=[540,1140],HS=600;
function heartBG(a=1){fullBG(G2);X.save();X.globalAlpha=.14*a;X.fillStyle=KEYP;X.fillRect(-60,-60,W+120,H+120);X.restore();spot(540,1140,780,.26);topBand(.75)}
const eyeX0=T=>{const m=wt(0,'mand');return Math.sin(TAU*T*22/TOTAL)*(1-ease(T,m-.15,.15)*(1-ease(T,m+.5,.3)))};
function s0draw(T){heartBG();const m=wt(0,'mand'),pm=hit(T,m,6),b=FIN.bounce(T,BEAT,.035);
 X.save();X.translate(HC[0],HC[1]+HS*.42);X.scale(b.sx*(1+.07*pm),b.sy*(1+.07*pm));X.translate(-HC[0],-HC[1]-HS*.42);
 heartLock(HC[0],HC[1],HS,{eyeX:eyeX0(T)});X.restore()}
function s0(t,T){s0draw(T)}

// ================= 1: "Da hun sagde, det var ovre … tørt" — hjertet sidder på hans bryst, hun står ved sin røde dør =================
const MANX=330,MANY=1810,MANS=1.72,CHL=[28,-405],CHS=62;
const CHEST=[MANX+CHL[0]*MANS,MANY+CHL[1]*MANS],CHW=CHS*MANS; // brystets hjerte i verden
function landing(T){fullBG('#55524c');X.save();X.globalAlpha=1;X.fillStyle=BRICKM;X.fillRect(-60,-60,W+120,1780);X.restore();
 rect(-60,1740,W+120,240,'#2a2927');X.save();X.globalAlpha=.6;X.fillStyle=TILES;X.fillRect(-60,1760,W+120,240);X.restore();rect(-60,1736,W+120,14,'#1a1a1a');
 spot(560,1100,900,.18)}
function heartOpts1(T){const ov=wt(1,'ovre'),tr=wt(1,'tørt');return{eyeX:eyeX0(T),blink:ease(T,ov,.14),crack:ease(T,tr,.4),dry:.75*ease(T,tr,.4)}}
function s1(t,T){const C=camK(T,[[SCN[1],CHEST[0],CHEST[1],HS/CHW,HC[0],HC[1]],[SCN[1]+.8,540,960,1,540,960],[wt(1,'lovligt')-.1,540,960,1,540,960],[wt(1,'tørt')-.05,CHEST[0],CHEST[1]-20,2.4,540,1180],[wt(1,'nok')+.1,CHEST[0],CHEST[1]-20,2.6,540,1180],[SCN[2],CHEST[0],CHEST[1]-.07*CHW,34,540,1150]]);
 X.save();applyCam(C);landing(T);
 redDoor(800,1740,.98,{num:'3 TV'});
 const sg=wt(1,'sagde'),ov=wt(1,'ovre'),turn=ease(T,ov-.05,.2);
 // hende (profil, rød kjole, knold), vender sig væk på "ovre"
 const hd=turn<.5?-1:1;fig(740,1772,1.5,{dress:RED,hat:'bun',col:'#141414',dir:hd,armF:turn>.5?.15:-.1+.25*hit(T,sg,3),elF:.5*(1-turn),lean:turn>.5?.02:-.02,seed:91});
 // ham forfra med hjerte-låsen på brystet
 const b=FIN.bounce(T,BEAT,.035);
 frontMan(MANX,MANY,MANS,{heart:heartOpts1(T),hs:CHS,aL:.1,aR:.08});
 // taleboble på "sagde" (forsvinder på "ovre")
 const bk=pop(T,sg)*(1-ease(T,ov,.15));if(bk>0){X.save();X.translate(640,800);X.scale(bk,bk);speech(0,0,250,160,[90,120],{dots:1+lin(T,sg,ov)*3});X.restore()}
 X.restore();topBand(.82)}

// ================= 2: "Tårene, de trillede … kørt op" — øjet -> hans ansigt i profil, manometer der går i rødt =================
const EYEW=[868,1338];
function bigHead(T){const HP=HEADP;
 cut(1,{b:12,x:14,y:10,col:'rgba(0,0,0,.55)'});FIN.rp(X,HP,1.2,701);X.fillStyle=G5;X.fill();cut(0);
 X.save();FIN.rp(X,HP,1.2,701);X.clip();X.fillStyle=HT;X.globalAlpha=.35;X.fillRect(200,950,420,1000);X.globalAlpha=1;X.fillStyle='rgba(0,0,0,.18)';X.fillRect(200,1450,800,500);
  // øre
  X.strokeStyle=INK;X.lineWidth=8;X.fillStyle='#b3ada1';X.beginPath();X.ellipse(560,1360,46,74,.1,0,TAU);X.fill();X.stroke();X.beginPath();X.arc(566,1360,26,-1,1.6);X.stroke();X.restore();
 X.strokeStyle=INK;X.lineWidth=10;X.lineJoin='round';FIN.rp(X,HP,1.2,701);X.stroke();
 // kasket
 fillP([[280,1240],[300,1100],[400,985],[560,930],[720,935],[860,990],[930,1090],[940,1185],[600,1170]],G1,705);fillP([[880,1150],[1150,1180],[1140,1214],[890,1210]],G1,706);
 X.strokeStyle='#3a3a3a';X.lineWidth=4;X.beginPath();X.moveTo(610,935);X.quadraticCurveTo(640,1050,620,1170);X.stroke();
 // øjenbryn + lukket øje med vipper
 X.strokeStyle=INK;X.lineCap='round';X.lineWidth=13;X.beginPath();X.moveTo(815,1290);X.quadraticCurveTo(865,1272,918,1288);X.stroke();
 X.lineWidth=9;X.beginPath();X.moveTo(830,1336);X.quadraticCurveTo(868,1356,905,1334);X.stroke();X.lineWidth=5;[[840,1342],[856,1349],[872,1350],[888,1346]].forEach(([x,y])=>{X.beginPath();X.moveTo(x,y);X.lineTo(x-3,y+12);X.stroke()});
 X.lineWidth=6;X.beginPath();X.moveTo(945,1655);X.quadraticCurveTo(920,1665,895,1650);X.stroke();X.lineCap='butt'}
function gauge(cx,cy,r,v,cr){X.save();ext(()=>{X.beginPath();X.arc(cx,cy,r,0,TAU)},10,10,'#3a3835','#efe9dc',6);
 X.strokeStyle=INK;X.lineWidth=10;X.beginPath();X.arc(cx,cy,r,0,TAU);X.stroke();X.strokeStyle=RED;X.lineWidth=26;X.beginPath();X.arc(cx,cy,r*.74,PI*.75+PI*1.5*.72,PI*2.25);X.stroke();
 X.strokeStyle=INK;X.lineWidth=5;for(let i=0;i<=10;i++){const a=PI*.75+PI*1.5*i/10;X.beginPath();X.moveTo(cx+Math.cos(a)*r*.86,cy+Math.sin(a)*r*.86);X.lineTo(cx+Math.cos(a)*r*(i%5?.94:.98),cy+Math.sin(a)*r*(i%5?.94:.98));X.stroke()}
 X.fillStyle=INK;X.font=`${r*.2}px Anton`;X.textAlign='center';X.fillText('TRYK',cx,cy+r*.5);
 const a=PI*.75+PI*1.5*Math.min(1.08,v);X.save();X.translate(cx,cy);X.rotate(a);poly([[-r*.12,-8],[r*.82,0],[-r*.12,8]],v>.75?RED2:INK);X.restore();circ(cx,cy,r*.09,INK);
 if(cr>0){X.strokeStyle=`rgba(20,20,20,${cr})`;X.lineWidth=4;const rr=FIN.R(31);for(let i=0;i<7;i++){const a0=rr()*TAU;X.beginPath();X.moveTo(cx+r*.15,cy-r*.2);let x=cx+r*.15,y=cy-r*.2;for(let j=0;j<4;j++){x+=Math.cos(a0+(rr()-.5))*r*.22;y+=Math.sin(a0+(rr()-.5))*r*.22;X.lineTo(x,y)}X.stroke()}
  X.fillStyle=`rgba(255,255,255,${.25*cr})`;X.fillRect(cx-r,cy-r,2*r,2*r)}X.restore()}
function tears(T){const ta=wt(2,'tårene'),tr=wt(2,'trillede');if(T<ta-.1)return;
 for(let i=0;i<9;i++){const t0=ta-.1+i*.32;if(T<t0)continue;const age=T-t0,sp=T>tr?1.9:1,u=age*sp*.55;let x,y;
  if(u<1){x=lerp(905,950,u)+Math.sin(u*4)*6;y=lerp(1352,1650,u)}else{x=950-(u-1)*30;y=1650+Math.pow((u-1)*2.2,2)*260}
  if(y>2100)continue;X.save();X.translate(x,y);const s=1.2+Math.min(.5,age*.3);X.scale(s,s*1.2);X.fillStyle='#f4f8fa';X.strokeStyle=INK;X.lineWidth=3;
  X.beginPath();X.moveTo(0,-20);X.bezierCurveTo(6,-9,13,0,11,8);X.bezierCurveTo(9,17,-9,17,-11,8);X.bezierCurveTo(-13,0,-6,-9,0,-20);X.fill();X.stroke();circ(-4,4,3,'#9fc4d8');X.restore()}}
function s2(t,T){fullBG(G2);X.save();X.globalAlpha=.12;X.fillStyle=KEYP;X.fillRect(-60,-60,W+120,H+120);X.restore();spot(500,1100,900,.2);
 const C=camK(T,[[SCN[2],EYEW[0],EYEW[1],8,540,1150],[SCN[2]+.75,405,720,.8,540,960],[SCN[3],405,720,.82,540,960]]);
 X.save();applyCam(C);
 const si=wt(2,'situationen'),kr=wt(2,'kørt'),op=wt(2,'op'),gk=pop(T,si-.1,.35);
 if(gk>0){X.save();X.translate(70,830);X.scale(gk*1.3,gk*1.3);const v=.18+.05*Math.sin(T*9)+.6*ease(T,kr,.35)+.32*ease(T,op,.12)+(T>op?.03*Math.sin(T*40):0);gauge(0,0,230,v,ease(T,op,.1));
  if(T>op){for(let i=0;i<6;i++){const a=T-op-i*.05;if(a<0)continue;X.save();X.globalAlpha=Math.max(0,.8-a*.9);X.fillStyle='#efe9dc';X.beginPath();X.arc(-60+i*25+a*60,-260-a*260,30+a*90,0,TAU);X.fill();X.restore()}}X.restore()}
 bigHead(T);tears(T);X.restore();redFlash(.5*hit(T,op,5));topBand(.65)}

// ================= 3: "Skar mit hjerte ud til hend', ringede på hendes dørklokke" =================
const BX3=480,BY3=2880,BS3=3.6,H3=[BX3+28*BS3,BY3-405*BS3],H3S=62*BS3;
function chestWorld(T){fullBG('#3a3835');X.save();X.globalAlpha=.5;X.fillStyle=BRICKM;X.fillRect(-60,-60,W+120,H+120);X.restore();spot(520,1200,800,.2);
 const sk=wt(3,'skar'),ud=wt(3,'ud'),dash=lin(T,sk-.05,ud-.05),out=ease(T,ud,.3);
 frontMan(BX3,BY3,BS3,{heart:out<=0?{eyeX:Math.sin(T*3)*.5,blink:.6,crack:.5,dry:.3}:null,hs:62,hole:out,dash:out>0?0:dash,aL:.12,aR:.1});
 if(out>0){const hx=lerp(H3[0],560,out),hy=lerp(H3[1],1180,out),s=H3S*lerp(1,1.45,out);X.save();X.translate(hx,hy);X.rotate(-.12*out*(1-ease(T,ud+.4,.4)));X.translate(-hx,-hy);
  heartLock(hx,hy,s,{eyeX:0,blink:.6-.6*out,crack:.5,dry:.3*(1-out)});X.restore();
  // hans hånd under hjertet
  armIn(-60,2000,hx-s*.1,hy+s*.42,150*lerp(1,1.1,out))}
 if(dash>0&&out<1){const P=heartPts(H3[0],H3[1],H3S*1.12,120),p=P[(Math.floor(119*dash)+60)%120],q=P[(Math.floor(119*dash)+62)%120],a=Math.atan2(q[1]-p[1],q[0]-p[0]);
  X.save();X.globalAlpha=1-out;scissors(p[0],p[1],1.7,.5+.5*Math.sin(T*40),a);X.restore()}}
// ---- dør-verden (scene 3b + 4): opgang med hendes røde dør, ringeklokke, dørmåtte ----
const DX=520,DBY=1720,DS=1.15;
function doorWorld(T){fullBG('#4e4b46');X.save();X.fillStyle=BRICKM;X.fillRect(-60,-200,W+120,DBY+200);X.restore();
 rect(-60,DBY,W+120,900,'#262523');X.save();X.globalAlpha=.7;X.fillStyle=TILES;X.fillRect(-60,DBY,W+120,900);X.restore();rect(-60,DBY-6,W+120,16,'#151515');
 X.strokeStyle='rgba(0,0,0,.35)';X.lineWidth=3;for(let i=-8;i<=8;i++){X.beginPath();X.moveTo(DX+i*60,DBY);X.lineTo(DX+i*260,DBY+700);X.stroke()}
 spot(DX,1150,900,.16);
 const rg=wt(3,'ringede'),dk=wt(3,'dørklokke'),ik=wt(4,'ikke');
 const bell=T>rg&&T<ik?1:0;redDoor(DX,DBY,DS,{bellLit:bell,num:'3 TV'});
 // ring-buer på "dørklokke"
 const bx=DX+(215+70)*DS,by=DBY-500*DS;if(T>dk&&T<dk+.9){const a=T-dk;X.strokeStyle=`rgba(239,233,220,${1-a/.9})`;X.lineWidth=7;for(let i=0;i<3;i++){const r=40+i*34+a*120;X.beginPath();X.arc(bx,by,r,-.9,.9);X.stroke();X.beginPath();X.arc(bx,by,r,PI-.9,PI+.9);X.stroke()}}
 doorMat(DX,DBY+210,600,150)}
function heartOnMat(T){const lg=wt(4,'lagd'),dm=wt(4,'dørmåtte'),k=ease(T,lg-.2,dm-lg+.2),land=hit(T,dm,9);
 const x=lerp(250,DX,k),y=lerp(1430,DBY+130,k)-Math.sin(k*PI)*60,sy=lerp(1,.6,k)*(1-.12*land),s=lerp(150,170,k);
 X.save();X.translate(x,y+s*.42);X.scale(1+.1*land,sy);X.translate(-x,-y-s*.42);heartLock(x,y,s,{blink:1,crack:.5,dry:.2});X.restore();
 if(T<dm+.25){const ha=1-ease(T,dm+.05,.2);armIn(-80,2100+500*(1-ha),x-s*.15,y+s*.44+(1-ha)*300,120)}}
function s3(t,T){const rg=wt(3,'ringede'),p0=rg-.42,k=eio(lin(T,p0,p0+.3));
 if(k<=0){chestWorld(T);topBand(.6);return}
 const v=Math.sin(k*PI);X.save();if(v>.05)X.filter=`blur(${(v*14*SC).toFixed(1)}px)`;
 if(k<1){X.save();X.translate(-k*1300,0);X.beginPath();X.rect(-60,-60,W+120,H+120);X.clip();chestWorld(T);X.restore()}
 X.save();X.translate(1300-k*1300,0);X.beginPath();X.rect(-60,-60,W+120,H+120);X.clip();doorScene(T);X.restore();X.restore();topBand(.6)}
function doorScene(T){const C=camK(T,[[0,540,960,1,540,960],[wt(4,'så')-.1,540,960,1,540,960],[wt(4,'lagd')+.3,540,1700,1.55,540,1250]]);
 X.save();applyCam(C);doorWorld(T);
 const rg=wt(3,'ringede'),ik=wt(4,'ikke');
 // hånd med hjertet (venstre) + pegefinger på klokken (højre)
 if(T<wt(4,'lagd')-.2){armIn(-90,1900,250,1520,130);heartLock(250,1430,150,{blink:1,crack:.5,dry:.2})}else heartOnMat(T);
 const bx=DX+(215+70)*DS,by=DBY-500*DS,press=T<rg?ease(T,rg-.35,.35):1-ease(T,ik-.6,.3);if(press>0)armIn(1250,1950,lerp(1150,bx+8,press),lerp(1500,by+26,press),118,{point:1});
 X.restore();
 // trappelyset går ud på "ikke"
 const off=ease(T,ik,.08)*(T<ik+.12?.4+.6*Math.round(R(STEP)()):1);if(off>0){X.fillStyle=`rgba(8,8,8,${.5*off})`;X.fillRect(-60,-60,W+120,H+120)}}
function s4(t,T){doorScene(T);topBand(.6)}

// ================= 5: "Hør, hvordan det går, når hjertet går itu" — hjertet på måtten, knækker =================
const H5=[540,1190],H5S=540;
function matBG(){fullBG('#4a3c2e');X.save();X.strokeStyle='rgba(20,14,8,.4)';X.lineWidth=4;for(let x=-60;x<W+60;x+=12){X.beginPath();X.moveTo(x,-60);X.lineTo(x+8,H+60);X.stroke()}X.restore();
 X.save();X.globalAlpha=.85;X.fillStyle='#ddd5c4';X.font='260px Anton';X.textAlign='center';X.fillText('VELKOM',540,1960);X.restore();spot(540,1150,700,.22);topBand(.75)}
function splitHeart(T,itu,s=H5S,cx=H5[0],cy=H5[1],o={}){const k=ease(T,itu,.4),J=[];for(let i=0;i<=9;i++)J.push([cx+(i%2?1:-1)*s*.05*(i>0&&i<9?1:0)+(i===3?s*.04:0),cy-s*.62+i*s*1.08/9]);
 const halves=[[-1,[[cx-2000,cy-2000],...J,[cx-2000,cy+2000]]],[1,[[cx+2000,cy-2000],...J,[cx+2000,cy+2000]]]];
 for(const [sd,P] of halves){X.save();X.translate(sd*130*k,40*k);X.translate(cx,cy+s*.42);X.rotate(sd*.2*k);X.translate(-cx,-cy-s*.42);pathPts(P);X.clip();
  heartLock(cx,cy,s,{blink:1,crack:.5,dry:.15,noScrews:o.noScrews});if(o.inner)o.inner(sd);X.restore()}
 if(k>0&&k<1){const r=R(91);for(let i=0;i<14;i++){const a=-PI/2+(r()-.5)*2.4,v=300+r()*600,u=T-itu;X.save();X.translate(cx+Math.cos(a)*v*u,cy+Math.sin(a)*v*u+900*u*u);X.rotate(u*8+i);rect(-9,-6,18,12,i%3?RED:'#7a1712');X.restore()}}}
function s5(t,T){matBG();const itu=wt(5,'itu'),hj=wt(5,'hjertet');
 const b=FIN.bounce(T,BEAT,.05+.06*hit(T,hj,4)),beat=T<itu;
 if(beat){X.save();X.translate(H5[0],H5[1]+H5S*.42);X.scale(b.sx,b.sy);X.translate(-H5[0],-H5[1]-H5S*.42);heartLock(H5[0],H5[1],H5S,{blink:1,crack:.5,dry:.15});X.restore()}
 else splitHeart(T,itu);
 redFlash(.55*hit(T,itu,4))}

// ================= 6: "Og man er fuld af løse skruer" — skruerne skrues løs og flyver ud =================
const SCRW=[[-.15,-.21],[.15,-.21],[-.15,.19],[.15,.19]];
function s6(t,T){matBG();const itu=wt(5,'itu'),ls=wt(6,'løse'),sk=wt(6,'skruer');
 const C=camK(T,[[SCN[6],540,1190,1,540,1190],[SCN[6]+.7,540,1180,1.3,540,1180],[sk+.3,540,1180,1.3,540,1180],[SCN[7],540,1500,1.2,540,1100]]);X.save();applyCam(C);
 const s=H5S,cx=H5[0],cy=H5[1];
 splitHeart(T,itu,s,cx,cy,{noScrews:[1,1,1,1],inner:sd=>{SCRW.forEach(([a,b],i)=>{if((a<0?-1:1)!==sd)return;const x=cx+a*s,y=cy+b*s,u=ease(T,ls+i*.06,sk-ls),fly=T-sk-i*.04;
  if(fly<0){const rr=T*14*(u>0&&u<1?1:0)+i;X.save();X.translate(x+u*10,y+u*14);circ(10*u,14*u,s*.036*(1+u*.8),'rgba(0,0,0,.35)');circ(0,0,s*.034*(1+u*.8),'#c9c5bc');
    X.rotate(rr);X.strokeStyle='#3a3835';X.lineWidth=5;X.beginPath();X.moveTo(-s*.026*(1+u*.8),0);X.lineTo(s*.026*(1+u*.8),0);X.stroke();X.restore()}
  else{const vx=(a<0?-1:1)*(260+i*40),vy=-700+i*90;screw(x+vx*fly,y+vy*fly+1500*fly*fly,2.4+fly*2,fly*(9+i*2)*(a<0?-1:1)+i)}})}});
 X.restore()}

// ================= 7: "Af at kigge sig over skulderen efter sorte katte og de hvide duer" — gade med lys bue =================
const ARCH=[540,960,250,1660];
function street(T){fullBG('#191918');X.save();X.fillStyle=BRICKD;X.fillRect(-60,-60,W+120,1700);X.restore();
 const [ax,atop,aw,gy]=ARCH;X.save();X.beginPath();X.moveTo(ax-aw,gy);X.lineTo(ax-aw,atop+aw);X.arc(ax,atop+aw,aw,PI,TAU);X.lineTo(ax+aw,gy);X.closePath();X.clip();
 const g=X.createLinearGradient(0,atop,0,gy);g.addColorStop(0,'#f2ecdf');g.addColorStop(1,'#cfc7b6');X.fillStyle=g;X.fillRect(ax-aw,atop,2*aw,gy-atop);
 X.fillStyle='rgba(0,0,0,.18)';for(let i=0;i<6;i++){X.fillRect(ax-aw+i*90,gy-110-i*8,60,110+i*8)}X.restore();
 X.strokeStyle='#0f0f0f';X.lineWidth=34;X.beginPath();X.moveTo(ax-aw-17,gy);X.lineTo(ax-aw-17,atop+aw);X.arc(ax,atop+aw,aw+17,PI,TAU);X.lineTo(ax+aw+17,gy);X.stroke();
 rect(-60,gy,W+120,400,'#141413');const r=R(5);X.fillStyle='#232321';for(let i=0;i<70;i++){X.beginPath();X.ellipse(r()*1200-60,gy+20+r()*260,30+r()*30,9+r()*6,0,0,TAU);X.fill()}
 const gl=X.createLinearGradient(0,gy,0,gy+260);gl.addColorStop(0,'rgba(236,228,212,.25)');gl.addColorStop(1,'rgba(236,228,212,0)');X.fillStyle=gl;X.beginPath();X.moveTo(ax-aw,gy);X.lineTo(ax+aw,gy);X.lineTo(ax+aw+260,gy+260);X.lineTo(ax-aw-260,gy+260);X.fill()}
function s7(t,T){street(T);const gy=ARCH[3],sk=wt(7,'skulderen'),so=wt(7,'sorte'),ka=wt(7,'katte'),hv=wt(7,'hvide'),du=wt(7,'duer');
 // skruerne lander og ruller
 for(let i=0;i<4;i++){const t0=SCN[7]+i*.05,u=T-t0;if(u<0)continue;const fall=Math.min(1,u/.3),x=300+i*150+u*40*(i%2?1:-1),y=lerp(-200,gy+30,fall*fall)-(u>.3?Math.abs(Math.sin((u-.3)*12))*60*Math.exp(-(u-.3)*5):0);screw(x,y,1.1,u*6*(1-Math.min(1,u/1.2))+i)}
 // katten i buen
 if(T>so-.5){const k=ease(T,so-.5,ka-so+.5),x=lerp(860,560,k),eyes=ease(T,ka,.15);cat(x,gy,1.15,-1,k<1?T*12:0,eyes)}
 // ham: går ind, stopper, kigger over skulderen
 const wk=ease(T,SCN[7],sk-SCN[7]-.1),lk=ease(T,sk-.08,.15),x=lerp(-120,330,wk),ph=wk<1?T*9:0;
 rimFig(x,gy+40,1.5,{col:PLAID,hat:'cap',capCol:'#e2ddd2',dir:lk>.5?-1:1,ph,lean:lk>.5?.04:0,armF:lk>.5?.2:undefined,seed:71},'#e9e1cf',-1);
 // duerne letter
 if(T>hv-.1){const r=R(44);for(let i=0;i<26;i++){const t0=hv-.1+r()*.5,u=T-t0;if(u<0)continue;const x0=120+r()*840,s=.9+u*2.4+r()*.6,y=gy-20-u*(600+r()*500)-u*u*200,x=x0+(x0-540)*u*1.2;dove(x,y,s,T*20+i,x0<540?-1:1)}}
 const wf=lin(T,du+.2,SCN[8]);if(wf>0){X.fillStyle=`rgba(243,239,230,${eio(wf)})`;X.fillRect(-60,-60,W+120,H+120)}
 topBand(.7*(1-wf))}

// ================= 8: "Ville ønske jeg var død, for nu' der ingenting, der duer" — EKG-skærm =================
const MON=[150,780,930,1470],SCR=[205,830,875,1400];
function monitor(T){const dd=wt(8,'død'),ig=wt(8,'ingenting'),du=wt(8,'duer',2),[sx0,sy0,sx1,sy1]=SCR,off=ease(T,du,.22),fade=1-ease(T,du+.5,.6);
 X.save();X.globalAlpha=fade;ext(()=>{rrect(MON[0],MON[1],MON[2]-MON[0],MON[3]-MON[1],40)},22,22,'#3a3835','#d6cfc0',8);
 X.save();rrect(MON[0],MON[1],MON[2]-MON[0],MON[3]-MON[1],40);X.clip();X.fillStyle=HTD;X.globalAlpha=.2*fade;X.fillRect(MON[0],MON[1],320,700);X.restore();
 [[260,1440],[340,1440]].forEach(([x,y])=>{circ(x,y,16,'#3a3835')});circ(820,1440,9,T<du?'#d4392b':'#3a3835');
 X.fillStyle=INK;X.font='34px Anton';X.textAlign='left';X.fillText('PULS',400,1452);X.restore();
 X.save();X.beginPath();X.rect(sx0,sy0,sx1-sx0,sy1-sy0);X.clip();rect(sx0,sy0,sx1-sx0,sy1-sy0,'#0b0c0b');
 const sq=1-off;X.translate(0,(sy0+sy1)/2);X.scale(1,Math.max(.004,sq));X.translate(0,-(sy0+sy1)/2);
 X.strokeStyle='rgba(255,255,255,.05)';X.lineWidth=2;for(let y=sy0;y<sy1;y+=40){X.beginPath();X.moveTo(sx0,y);X.lineTo(sx1,y);X.stroke()}for(let x=sx0;x<sx1;x+=40){X.beginPath();X.moveTo(x,sy0);X.lineTo(x,sy1);X.stroke()}
 const base=1150,sp=330,cur=sx0+((T*sp)%(sx1-sx0));
 if(T<ig||T>ig+.55){const yAt=x=>{let tx=T-((cur-x+(sx1-sx0))%(sx1-sx0))/sp;if(tx>dd)return base;const ph=((tx-.05)%(2*BEAT)+2*BEAT)%(2*BEAT);return base-190*Math.exp(-Math.pow((ph-.06)/.014,2))+70*Math.exp(-Math.pow((ph-.1)/.016,2))-30*Math.exp(-Math.pow((ph-.3)/.05,2))};
  X.strokeStyle=RED;X.lineWidth=7;X.shadowColor=RED;X.shadowBlur=14*SC;X.beginPath();let first=1;for(let x=sx0;x<=sx1;x+=4){if(x>cur&&x<cur+50){first=1;continue}const y=yAt(x);first?X.moveTo(x,y):X.lineTo(x,y);first=0}X.stroke();X.shadowBlur=0;
  const hb=T<dd?1+.25*Math.exp(-(((T-.05)%(2*BEAT)+2*BEAT)%(2*BEAT))*8):1;X.save();X.translate(sx1-80,sy0+70);X.scale(hb,hb);X.fillStyle=T<dd?RED:'#555';heartPath(0,0,70);X.fill();X.restore();
  X.fillStyle=T<dd?'#efe9dc':'#666';X.font='70px Anton';X.textAlign='left';X.fillText(T<dd?'144':'0',sx0+30,sy0+90)}
 if(T>ig&&T<ig+.55){const r=R(STEP*7+3);for(let i=0;i<400;i++){X.fillStyle=r()<.5?'#e8e8e8':'#222';X.fillRect(sx0+r()*(sx1-sx0),sy0+r()*(sy1-sy0),6+r()*30,3+r()*5)}}
 if(T>ig+.55){X.fillStyle='#efe9dc';X.font='86px Anton';X.textAlign='center';X.fillText('INGEN SIGNAL',(sx0+sx1)/2,1180)}
 if(off>0){X.fillStyle=`rgba(255,255,255,${off})`;X.fillRect(sx0,sy0,sx1-sx0,sy1-sy0)}
 X.restore()}
function s8(t,T){fullBG(G1);X.save();X.globalAlpha=.1;X.fillStyle=KEYP;X.fillRect(-60,-60,W+120,H+120);X.restore();spot(540,1120,800,.16*(1-ease(T,wt(8,'duer',2),.3)));
 monitor(T);const dd=wt(8,'død');
 if(T>dd&&T<dd+.1){X.fillStyle='rgba(255,255,255,.55)';X.fillRect(-60,-60,W+120,H+120)}redFlash(.45*hit(T,dd,4));
 const wf=1-lin(T,SCN[8],SCN[8]+.3);if(wf>0){X.fillStyle=`rgba(243,239,230,${eio(wf)})`;X.fillRect(-60,-60,W+120,H+120)}
 topBand(.7)}

// ================= 9: "For jeg mærker langsomt mine tanker forsvinde" — linjen bliver til hans hoved; tankerne opløses =================
const NH=160,HEADR=FIN.resample(HEADP,NH),HEADS=HEADR.map(([x,y])=>[(x-630)*.85+540,(y-1440)*.85+1250]);
const LINEP=(()=>{const P=[];for(let i=0;i<NH;i++){const u=i/NH,x=u<.5?lerp(SCR[0],SCR[2],u*2):lerp(SCR[2],SCR[0],(u-.5)*2);P.push([x,1115])}return P})();
function thoughts(T,a){const items=[[wt(9,'jeg'),470,1030],[wt(9,'mærker'),650,1110],[wt(9,'langsomt'),420,1230],[wt(9,'mine'),600,1270]],tk=wt(9,'tanker'),fs=wt(9,'forsvinde');
 items.forEach(([t0,x,y],i)=>{const k=pop(T,t0,.3),d=ease(T,fs+i*.06,.45);if(k<=0)return;const al=a*(1-d),bob=Math.sin(T*3+i)*8,gl=1+.12*hit(T,tk,6);
  if(al>0){X.save();X.globalAlpha=al;X.translate(x,y+bob);X.scale(k*gl*1.45,k*gl*1.45);
   if(i===0)heartLock(0,0,110,{eyeX:Math.sin(T*3),blink:0});
   else if(i===1){fig(0,90,.2,{dress:RED,hat:'bun',col:'#efe9dc',dir:-1,flat:0,face:'#efe9dc',legCol:'#efe9dc',armBCol:'#efe9dc'})}
   else if(i===2)redDoor(0,70,.15,{num:''});
   else{X.fillStyle='#efe9dc';X.fillRect(-60,-46,120,92);X.fillStyle=RED;X.fillRect(-60,-46,120,26);X.fillStyle=INK;X.font='36px Anton';X.textAlign='center';X.fillText('FRE',0,32)}
   X.restore()}
  if(d>0){const r=R(300+i);for(let j=0;j<26;j++){const u=d*(.6+r()*.8),px=x-u*(220+r()*300),py=y+(r()-.5)*120-u*(60+r()*120);X.globalAlpha=a*Math.max(0,1-u);circ(px,py,4+r()*7,j%4?'#efe9dc':RED)}X.globalAlpha=1}})}
function s9(t,T){fullBG(G1);X.save();X.globalAlpha=.1;X.fillStyle=KEYP;X.fillRect(-60,-60,W+120,H+120);X.restore();spot(540,1200,820,.14);
 const k=eio(lin(T,SCN[9],SCN[9]+.7)),P=FIN.morph(LINEP,HEADS,k),fill=ease(T,SCN[9]+.6,.3),blk=ease(T,SCN[10]-.45,.4);
 X.save();pathPts(P);X.fillStyle=`rgba(${Math.round(lerp(40,8,blk))},${Math.round(lerp(39,8,blk))},${Math.round(lerp(37,8,blk))},${fill})`;X.fill();X.restore();
 X.save();pathPts(HEADS);X.clip();thoughts(T,fill*(1-blk));X.restore();
 X.strokeStyle=`rgba(239,233,220,${1-.6*blk})`;X.lineWidth=8;X.lineJoin='round';pathPts(P);X.stroke();topBand(.7)}

// ================= 10: "Lever på kanten, ligesom faklerne, der blafrer i vinden" — tagkanten, fakler i blæst =================
const RX=760,RY=1500,MX=640,MS=1.4;
function rooftop(T){const g=X.createLinearGradient(0,0,0,H);g.addColorStop(0,'#101010');g.addColorStop(1,'#2a2927');X.fillStyle=g;X.fillRect(-60,-60,W+120,H+120);
 circ(860,980,190,'#e9e1cf');X.save();X.beginPath();X.arc(860,980,190,0,TAU);X.clip();X.fillStyle=HTL;X.globalAlpha=.35;X.fillRect(670,790,380,380);X.restore();glow(860,980,420,'#e9e1cf',.25);
 const r=R(9);for(let i=0;i<14;i++){const x=-60+i*95+r()*30,h=220+r()*360,w=80+r()*60;rect(x,1920-h,w,h,i%2?'#2f2e2b':'#383633');for(let j=0;j<6;j++){if(r()<.45)rect(x+12+(j%2)*36,1920-h+30+Math.floor(j/2)*70,20,32,'#d8cfb8')}}
 ext(()=>{X.beginPath();X.rect(-80,RY,RX+80,600)},14,10,'#141414','#262523',6);rect(-80,RY,RX+80,14,'#4a4844')}
function s10(t,T){const kn=wt(10,'kanten'),fa=wt(10,'faklerne'),bl=wt(10,'blafrer'),vi=wt(10,'vinden');
 const C=camK(T,[[SCN[10],MX+4,RY-528*MS,6.5,540,1250],[SCN[10]+.65,540,960,1,540,960]]);X.save();applyCam(C);rooftop(T);
 const wind=.18+.12*Math.sin(T*2.3)+.3*ease(T,bl,.3)+.9*ease(T,vi,.25)*(1-ease(T,SCN[11]-.2,.3));
 [[110,0],[330,.12],[560,.24]].forEach(([x,d],i)=>torch(x,RY,T,wind,i*13,ease(T,fa+d,.15)));
 const wob=Math.sin((T-kn)*14)*.05*hit(T,kn,2.5);
 fig(MX,RY,MS,{col:PLAID,hat:'cap',capCol:'#2a2927',face:'#0e0e0e',lean:wob-.04*ease(T,vi,.3),armF:.25*hit(T,kn,2)+.5*ease(T,vi,.2),armB:-.3*hit(T,kn,2)-.4*ease(T,vi,.2),seed:72});
 if(T>kn){for(let i=0;i<6;i++){const u=T-kn-i*.06;if(u<0)continue;rect(RX-10+i*6+u*30,RY+u*u*1400,10+i%3*4,10,'#4a4844')}}
 if(T>vi-.1){X.strokeStyle='rgba(239,233,220,.35)';X.lineWidth=3;const r=R(STEP);for(let i=0;i<12;i++){const y=700+r()*1100,x=(r()*1600+T*2400)%1600-300;X.beginPath();X.moveTo(x,y);X.lineTo(x+160+r()*160,y-6);X.stroke()}}
 X.restore();topBand(.7)}

// ================= 11: "Føler mig mindre mandig, når jeg mangler min kvinde" — skyggen på væggen, hun forsvinder fra billedet =================
const FR=[790,1060,300,390];
function photo(x,y,w,h,T,cutK){X.save();X.translate(x,y);ext(()=>{X.beginPath();X.rect(-w/2-30,-h/2-30,w+60,h+60)},10,12,'#2a2927','#1d1c1b',5);rect(-w/2-10,-h/2-10,w+20,h+20,'#efe9dc');rect(-w/2+14,-h/2+14,w-28,h-28,'#8a857c');
 X.save();X.beginPath();X.rect(-w/2+14,-h/2+14,w-28,h-28);X.clip();spot(0,0,300,.3);fig(-60,h/2-14,.36,{col:PLAID,hat:'cap',capCol:'#e2ddd2',seed:5,armF:.5,elF:.3});
 if(cutK<1){X.save();X.globalAlpha=1;fig(60,h/2-14,.34,{dress:RED,hat:'bun',col:'#141414',dir:-1,armF:.5,elF:.3,seed:6});X.restore()}
 if(cutK>0){sil(()=>{fig(60,h/2-14,.34,{dress:RED,hat:'bun',col:'#141414',dir:-1,armF:.5,elF:.3,seed:6})},0,0,'#f6f2e9',Math.min(1,cutK*2),0)}
 X.restore();X.restore()}
function s11(t,T){fullBG('#d9d3c6');X.save();X.globalAlpha=.2;X.fillStyle=HT;X.fillRect(-60,-60,W+120,H+120);X.restore();
 const C=camK(T,[[SCN[11],540,960,1,540,960],[SCN[12]-.42,540,960,1,540,960],[SCN[12],FR[0],FR[1],3.1,540,1150]]);X.save();applyCam(C);
 rect(-60,1720,W+120,400,'#8a857c');rect(-60,1712,W+120,12,'#4a4844');
 // pære
 X.strokeStyle='#111';X.lineWidth=4;X.beginPath();X.moveTo(120,-60);X.lineTo(120,760);X.stroke();rect(104,760,32,30,'#333');circ(120,815,32,'#fff8e2');glow(120,815,520,'#fff3d0',.5);
 const mi=wt(11,'mindre'),kv=wt(11,'kvinde'),sh=1-.45*pop(T,mi,.45),s=1.45*sh;
 const o={col:PLAID,hat:'cap',capCol:'#e2ddd2',seed:73,armF:-.05,armB:.05};
 // skygge på væggen (stor, bag ham)
 sil(()=>{X.translate(560,1720);X.transform(1,0,-.22,1,0,0);X.scale(1.5,1.5);X.translate(-360,-1720);fig(360,1720,1,o)},0,-10,'rgba(40,36,30,1)',.36,6);
 fig(360,1720,s,o);
 const cutK=ease(T,kv,.2);photo(FR[0],FR[1],FR[2],FR[3],T,cutK);
 // hendes silhuet falder ud af billedet
 if(T>kv){const u=T-kv;X.save();X.translate(FR[0]+60+u*120,FR[1]+FR[3]/2-14+u*u*1800);X.rotate(u*2.2);fig(0,0,.34,{dress:RED,hat:'bun',col:'#141414',dir:-1,armF:.5,elF:.3,seed:6});X.restore()}
 X.restore();redFlash(.35*hit(T,kv,5))}

// ================= 12: "Ledende efter mening, mens jeg famler i blinde" — korridor af døre, hænder i mørket =================
function corridor(T,dark){fullBG('#121212');const VX=540,VY=1180,sp=.9,mv=(T-SCN[12])*1.2+.4,base=Math.floor(mv/sp),fr=mv/sp-base;
 if(!dark){const g=X.createRadialGradient(VX,VY,0,VX,VY,520);g.addColorStop(0,'rgba(246,240,226,.6)');g.addColorStop(1,'rgba(246,240,226,0)');X.fillStyle=g;X.fillRect(-60,-60,W+120,H+120)}
 X.strokeStyle=dark?'#1c1c1c':'#262626';X.lineWidth=3;for(let i=-6;i<=6;i++){X.beginPath();X.moveTo(VX,VY+20);X.lineTo(VX+i*260,H+40);X.stroke()}
 for(let i=15;i>=0;i--){const z=.5+(i-fr)*sp;if(z<.3)continue;const idx=i+base,a=300/z,b=560/z,th=46/z,col=DCOL[idx%DCOL.length];
  if(dark){X.strokeStyle='rgba(239,233,220,.25)';X.lineWidth=2;X.strokeRect(VX-a,VY-b,2*a,2*b);continue}
  X.fillStyle=col;cut(1,{b:8,x:6,y:6,col:'rgba(0,0,0,.6)'});X.beginPath();X.rect(VX-a,VY-b,2*a,2*b);X.rect(VX-a+th,VY-b+th,2*(a-th),2*(b-th));X.fill('evenodd');cut(0);X.fillStyle='rgba(0,0,0,.25)';X.fillRect(VX-a+th,VY-b+th,2*(a-th),th*.4)}}
function s12(t,T){const me=wt(12,'mening'),fa=wt(12,'famler'),bi=wt(12,'blinde'),dark=T>bi;
 const zin=1+2.2*eio(lin(T,SCN[12],SCN[12]+.0001))*0;corridor(T,dark);
 // rødt neon-spørgsmålstegn i enden
 const q=pop(T,me,.3);if(q>0&&!dark){X.save();X.translate(540,1120);X.scale(q,q);X.shadowColor=RED;X.shadowBlur=40*SC;X.fillStyle=T*7%2<1.7?'#f6efe0':'#ffd2c8';X.font='300px Anton';X.textAlign='center';X.fillText('?',0,90);X.shadowBlur=0;X.strokeStyle=RED;X.lineWidth=6;X.strokeText('?',0,90);X.restore()}
 // hænder der famler (POV)
 const hk=ease(T,fa-.25,.3);if(hk>0){const sw=Math.sin(T*4)*40;armIn(-120,2100,lerp(-100,330,hk)+sw,lerp(2100,1500,hk)-sw*.5,170);armIn(1200,2100,lerp(1180,760,hk)-sw,lerp(2100,1460,hk)+sw*.4,170)}
 if(T>bi&&T<bi+.08){X.fillStyle='#ffffff';X.fillRect(-60,-60,W+120,H+120)}
 // døren i enden åbner: lyset vokser
 const op=lin(T,SCN[13]-.4,SCN[13]);if(op>0){const r=lerp(40,1500,eio(op));X.fillStyle='#e6e0d3';X.beginPath();X.rect(540-r*.56,1180-r,r*1.12,r*2);X.fill()}
 topBand(.75)}

// ================= 13 + 14: kalender FREDAG–SØNDAG, papirdukker "Barbie og Ken", "bare en veninde" =================
const DAYS=['FREDAG','LØRDAG','SØNDAG','MANDAG','TIRSDAG','ONSDAG','TORSDAG'];
function calendar(T){const fr=wt(13,'fredag'),so=wt(13,'søndag'),re=wt(14,'resten'),da=wt(14,'dage');
 const flips=[(fr+so)/2,so,re,lerp(re,da,.33),lerp(re,da,.66),da];let n=0;flips.forEach(f=>{if(T>=f)n++});const fl=flips[n]!==undefined?lin(T,flips[n]-.12,flips[n]):0;
 const cx=540,cy=980,w=430,h=380,pk=pop(T,SCN[13]+.05,.3);X.save();X.translate(cx,cy);X.scale(pk,pk);
 const page=(d,i)=>{rect(-w/2,-h/2,w,h,'#f4efe4');rect(-w/2,-h/2,w,90,i>=3?'#8a857c':RED);X.fillStyle='#f4efe4';X.font='44px Anton';X.textAlign='center';X.fillText('UGE 51',0,-h/2+64);
  X.fillStyle=i>=3?'#8a857c':INK;X.font='190px Anton';X.fillText(String(12+i),0,70);X.font='62px Anton';X.fillText(d,0,150)};
 ext(()=>{X.beginPath();X.rect(-w/2,-h/2,w,h)},12,14,'#8a857c','#f4efe4',6);page(DAYS[Math.min(n+1,6)],Math.min(n+1,6));
 if(fl<1){X.save();X.translate(0,-h/2);X.scale(1,Math.max(.01,1-fl*1.1));X.translate(0,h/2);page(DAYS[n],n);if(fl>0){X.fillStyle=`rgba(0,0,0,${.3*fl})`;X.fillRect(-w/2,-h/2,w,h)}X.restore()}
 for(let i=0;i<6;i++){circ(-w/2+50+i*(w-100)/5,-h/2,13,'#3a3835');rect(-w/2+46+i*(w-100)/5,-h/2-26,8,30,'#777')}X.restore()}
function doll(x,gy,s,o){X.save();X.translate(x,gy);if(o.rot)X.rotate(o.rot);X.scale(s*(o.sx??1),s);
 const P=o.she?[[0,-400],[34,-372],[34,-330],[14,-312],[60,-300],[120,-258],[110,-238],[54,-262],[90,-90],[30,-90],[28,0],[8,0],[0,-80],[-8,0],[-28,0],[-30,-90],[-90,-90],[-54,-262],[-110,-238],[-120,-258],[-60,-300],[-14,-312],[-34,-330],[-34,-372]]
  :[[0,-410],[34,-382],[34,-336],[14,-320],[62,-306],[124,-262],[114,-242],[58,-268],[54,-150],[48,0],[12,0],[0,-130],[-12,0],[-48,0],[-54,-150],[-58,-268],[-114,-242],[-124,-262],[-62,-306],[-14,-320],[-34,-336],[-34,-382]];
 cut(1,{b:6,x:8,y:8,col:'rgba(0,0,0,.35)'});pathPts(P);X.fillStyle='#f4efe4';X.fill();cut(0);
 X.save();pathPts(P);X.clip();if(o.she){X.fillStyle=RED;X.beginPath();X.moveTo(-60,-300);X.lineTo(60,-300);X.lineTo(92,-90);X.lineTo(-92,-90);X.fill();X.fillStyle='#1a1a1a';X.beginPath();X.arc(0,-372,40,PI,TAU);X.fill();circ(-30,-400,18,'#1a1a1a')}
  else{X.fillStyle=PLAID;X.fillRect(-130,-310,260,160);X.fillStyle='#262523';X.fillRect(-60,-150,120,150);X.fillStyle='#e2ddd2';X.fillRect(-36,-410,72,26)}X.restore();
 X.strokeStyle='#8a857c';X.lineWidth=2;X.setLineDash([8,6]);pathPts(P);X.stroke();X.setLineDash([]);
 circ(-12,-360,4,INK);circ(12,-360,4,INK);X.strokeStyle=INK;X.lineWidth=3;X.beginPath();X.arc(0,-346,10,.2,PI-.2);X.stroke();X.restore()}
function stamp(x,y,k){if(k<=0)return;const s=lerp(1.7,1,Math.min(1,k));X.save();X.translate(x,y);X.rotate(-.14);X.scale(s,s);X.globalAlpha=Math.min(1,k*3);
 X.strokeStyle=RED;X.lineWidth=12;rrect(-250,-92,500,184,18);X.stroke();X.lineWidth=4;rrect(-232,-74,464,148,12);X.stroke();X.fillStyle=RED;X.textAlign='center';X.font='50px Anton';X.fillText('BARE EN',0,-14);X.font='86px Anton';X.fillText('VENINDE',0,64);
 const r=R(3);for(let i=0;i<20;i++)circ((r()-.5)*560,(r()-.5)*220,2+r()*5,RED);X.restore()}
function s13(t,T){fullBG('#e6e0d3');X.save();X.globalAlpha=.16;X.fillStyle=HT;X.fillRect(-60,-60,W+120,H+120);X.restore();spot(540,1000,800,.3);
 rect(-60,1740,W+120,300,'#bdb7aa');rect(-60,1734,W+120,10,'#8a857c');calendar(T);
 const le=wt(13,'legede'),ba=wt(13,'barbie'),ke=wt(13,'ken'),re=wt(14,'resten'),ve=wt(14,'veninde');
 const dance=ease(T,le,.2)*(1-ease(T,re,.2)),bt=Math.sin((T/BEAT)*PI),apart=ease(T,re,.5),turn=ease(T,re+.6,.3);
 const spin=lin(T,ba,ba+.5),bow=Math.sin(lin(T,ke,ke+.6)*PI);
 const hx=lerp(410,330,apart),kx=lerp(670,760,apart);
 doll(hx,1740+(T>le?-Math.abs(bt)*24*dance:0),.95,{she:1,sx:(turn>.5?-1:1)*(spin>0&&spin<1?Math.cos(spin*TAU):1),rot:.06*bt*dance-.12*turn});
 doll(kx,1740+(T>le?-Math.abs(Math.cos((T/BEAT)*PI))*24*dance:0),1,{rot:.06*-bt*dance+.38*bow});
 // hænderne: samlet, revet over på "resten"
 if(apart<1){X.strokeStyle='#f4efe4';X.lineWidth=16;X.beginPath();X.moveTo(hx+110,1740-245);X.lineTo(lerp(540,hx+150,apart),1740-250);X.moveTo(kx-110,1740-250);X.lineTo(lerp(540,kx-150,apart),1740-250);X.stroke()}
 if(T>ba&&T<ba+.7){const r=R(8);for(let i=0;i<7;i++){const a=r()*TAU,d=(T-ba)*300*(.6+r());X.save();X.translate(hx+Math.cos(a)*d,1500+Math.sin(a)*d);X.rotate(T*4);X.fillStyle=i%2?RED:'#fff';X.beginPath();for(let j=0;j<8;j++){const rr=j%2?6:22;X.lineTo(Math.cos(j*PI/4)*rr,Math.sin(j*PI/4)*rr)}X.fill();X.restore()}}
 stamp(hx+40,1420,lin(T,ve-.05,ve+.07));
 topBand(.55)}
const s14=s13;

// ================= 15: "Jeg skulle begynde et sted … startede med hende" — opslagstavle med rød snor =================
function polaroid(x,y,w,h,rot,draw){X.save();X.translate(x,y);X.rotate(rot);cut(1,{b:8,x:8,y:10,col:'rgba(0,0,0,.5)'});rect(-w/2,-h/2,w,h,'#f4efe4');cut(0);
 X.save();X.beginPath();X.rect(-w/2+16,-h/2+16,w-32,h-80);X.clip();draw(-w/2+16,-h/2+16,w-32,h-80);X.restore();X.restore()}
function pin(x,y,k=1){if(k<=0)return;circ(x+5,y+7,14,'rgba(0,0,0,.35)');circ(x,y,14,RED);circ(x-4,y-4,5,'#f08a7a')}
const HERP=[780,1440,250,468,.05];
function herWorld(T,o={}){fullBG('#bfb9ad');X.save();X.globalAlpha=.25;X.fillStyle=HT;X.fillRect(-60,-60,W+120,H+120);X.restore();spot(700,1000,900,.35);
 rect(-60,1780,W+120,300,'#8a857c');rect(-60,1774,W+120,10,'#4a4844');
 fig(860,1780,1.45,{dress:RED,hat:'bun',col:'#141414',dir:-1,armF:o.arm||-.05,elF:o.el||.1,seed:93})}
function board(T){fullBG('#5e5040');X.save();X.fillStyle=CORK;X.fillRect(-60,-60,W+120,H+120);X.restore();spot(540,1150,900,.22);
 polaroid(800,900,230,280,.07,(x,y,w,h)=>{rect(x,y,w,h,'#55524c');redDoor(x+w/2,y+h,.2,{num:''})});
 polaroid(300,1000,240,200,-.06,(x,y,w,h)=>{rect(x,y,w,h,'#f4efe4');X.fillStyle=RED;X.fillRect(x,y,w,36);X.fillStyle=INK;X.font='48px Anton';X.textAlign='center';X.fillText('FRE–SØN',x+w/2,y+100)});pin(300,905);pin(800,770);
 polaroid(...HERP,(x,y,w,h)=>{X.save();X.translate(x,y);X.scale(w/1080,w/1080);herWorld(T);X.restore()})}
function s15(t,T){const be=wt(15,'begynde'),st=wt(15,'startede'),he=wt(15,'hende');
 board(T);pin(HERP[0],HERP[1]-HERP[3]/2+18);
 const sk=pop(T,be-.12,.25);if(sk>0){X.save();X.translate(260,1360);X.rotate(-.05);X.scale(lerp(1.5,1,Math.min(1,sk)),lerp(1.5,1,Math.min(1,sk)));cut(1,{b:8,x:8,y:10,col:'rgba(0,0,0,.5)'});rect(-150,-80,300,160,'#f4efe4');cut(0);X.strokeStyle=RED;X.lineWidth=8;X.strokeRect(-136,-66,272,132);X.fillStyle=RED;X.font='92px Anton';X.textAlign='center';X.fillText('START',0,34);X.restore();pin(260,1295,sk)}
 // rød snor fra START til hende
 const sn=ease(T,st,.5);if(sn>0){const a=[260,1295],b=[HERP[0],HERP[1]-HERP[3]/2+18];X.strokeStyle=RED;X.lineWidth=6;X.beginPath();X.moveTo(...a);for(let i=1;i<=30;i++){const u=i/30*sn;X.lineTo(lerp(a[0],b[0],u),lerp(a[1],b[1],u)+Math.sin(u*PI)*90)}X.stroke()}
 // markør-cirkel om hende
 const mc=lin(T,he,he+.35);if(mc>0){X.strokeStyle=RED;X.lineWidth=10;X.lineCap='round';X.beginPath();for(let i=0;i<=60*mc;i++){const a=-1.2+i/60*TAU*1.15,r=1+.05*Math.sin(i*.4);X.lineTo(HERP[0]+Math.cos(a)*190*r,HERP[1]+Math.sin(a)*230*r)}X.stroke();X.lineCap='butt'}
 topBand(.75)}

// ================= 16 + 17: ind i hendes foto; taleboblen bliver til hjerte-låsen (= starten) =================
function s16(t,T){const sa=wt(16,'sagde'),gl=wt(16,'glemme'),z0=SCN[16];
 // zoom fra opslagstavlen ind i fotoet (fotoets billedflade = skærmen)
 const zk=eio(lin(T,z0,z0+.45));if(zk<1){const w=HERP[2]-32,sc=1080/w,z=Math.exp(lerp(0,Math.log(sc),zk)),px=HERP[0],py=HERP[1]-HERP[3]/2+16+(HERP[3]-80)/2;
  X.save();X.translate(540,960);X.scale(z,z);X.rotate(-HERP[4]*zk);X.translate(-lerp(540,px,Math.min(1,zk*1.4)),-lerp(960,py,Math.min(1,zk*1.4)));board(T);X.restore();return}
 herWorld(T,{arm:-.05+.3*hit(T,sa,3),el:.1+.4*hit(T,sa,3)});bubbleAt(T);topBand(.6)}
const BUB=[520,1010,520,330];
function bubbleAt(T,o={}){const sa=wt(16,'sagde'),gl=wt(16,'glemme'),k=pop(T,sa,.3);if(k<=0)return;
 const dots=1+lin(T,wt(16,'noget'),wt(16,'aldrig'))*3;X.save();X.translate(BUB[0],BUB[1]);X.scale(k,k);speech(0,0,BUB[2],BUB[3],[260,40],{dots,col:o.col});
 const g=ease(T,gl,.2);if(g>0){X.save();X.globalAlpha=g;X.fillStyle=RED;heartPath(0,10,140*g);X.fill();X.restore()}X.restore()}
const BUBPTS=(()=>{const P=[];for(let i=0;i<160;i++){const a=PI/2+i/160*TAU;P.push([Math.cos(a)*BUB[2]/2,Math.sin(a)*BUB[3]/2])}return P})();
function s17(t,T){const sa=wt(17,'sagde'),z0=SCN[17];
 // kameraet går ind i boblen, så den står hvor hjertet skal stå
 const zk=eio(lin(T,z0,sa)),z=lerp(1,1.3,zk),bx=lerp(BUB[0],HC[0],zk),by=lerp(BUB[1],HC[1],zk);
 const bgk=ease(T,sa-.2,.2);
 if(bgk<1){X.save();X.translate(bx,by);X.scale(z,z);X.translate(-BUB[0],-BUB[1]);herWorld(T);if(T<sa)bubbleAt(T);X.restore()}
 if(bgk>0){X.save();X.globalAlpha=bgk;heartBG();X.restore()}
 const mk=eio(lin(T,sa,sa+.18)),fin=ease(T,sa+.14,.1);
 if(fin<1&&T>=sa){X.save();X.globalAlpha=1-fin;const A=BUBPTS.map(([x,y])=>[bx+x*z,by+y*z]),B=FIN.rot(heartPts(HC[0],HC[1],HS,160),0),P=FIN.morph(A,B,mk);
  cut(1,{b:8,x:8,y:10,col:'rgba(0,0,0,.5)'});pathPts(P);X.fillStyle=mix('#f3efe6','#d4392b',mk);X.fill();cut(0);X.strokeStyle=`rgba(14,14,14,${1-mk})`;X.lineWidth=6*z;pathPts(P);X.stroke();
  if(mk<.4){X.globalAlpha=(1-fin)*(1-mk/.4);X.fillStyle=RED;heartPath(bx,by+10*z,140*z);X.fill()}X.restore()}
 if(fin>0){X.save();X.globalAlpha=fin;s0draw(T-TOTAL);X.restore()}
 if(bgk<1)topBand(.6*(1-bgk))}

function SHAKES(){const w=(i,s,a,n=1)=>[wtn(i,s,n),a];return [w(0,'mand',6),w(1,'ovre',8),w(1,'tørt',5),w(2,'kørt',8),w(2,'op',11),[wt(3,'ud'),8],w(3,'dørklokke',5),w(4,'ikke',4),w(4,'dørmåtte',7),w(5,'itu',13),w(6,'skruer',6),[SCN[7]+.3,4],w(7,'skulderen',4),w(7,'katte',5),w(7,'duer',6),w(8,'død',12),w(8,'ingenting',5),w(9,'forsvinde',6),w(10,'kanten',8),w(10,'faklerne',5),w(10,'vinden',8),w(11,'mindre',6),w(11,'kvinde',8),w(12,'mening',5),w(12,'blinde',12),w(13,'søndag',4),w(13,'barbie',5),w(13,'ken',5),w(14,'resten',5),w(14,'veninde',11),w(15,'begynde',6),w(15,'hende',8),w(16,'sagde',5),w(16,'glemme',8),w(17,'sagde',6)]}
