// KESI, HANS PHILIP – BLÅ HIMMEL · stil "Blå time": papirklip i blåt og guld, én bogstavelig scene pr. linje.
// sN(t,T): t = lokal tid i scenen, T = global videotid (begge på 2'ere). Loop: s19 tipper op i den samme himmel som s0.
const wtn=(i,s,n=1)=>{let c=0;for(const w of LINES[i].w)if(norm(w[0]).startsWith(s)&&++c===n)return w[1];console.warn('mangler',i,s,n);return LINES[i].w[0][1]};
const ease=(T,a,d=.25)=>eo(lin(T,a,a+d)),pop=(T,a,d=.28)=>T<a?0:backO(lin(T,a,a+d)),hit=(T,a,k=7)=>T<a?0:Math.exp(-(T-a)*k);
function camK(T,K){let a=K[0],b=K[0];for(let i=0;i<K.length;i++){if(T>=K[i][0])a=K[i],b=K[Math.min(i+1,K.length-1)]}
 const k=b===a?0:eio(lin(T,a[0],b[0])),z=Math.exp(lerp(Math.log(a[3]),Math.log(b[3]),k));return{cx:lerp(a[1],b[1],k),cy:lerp(a[2],b[2],k),z,sx:lerp(a[4],b[4],k),sy:lerp(a[5],b[5],k)}}
function applyCam(C){X.translate(C.sx,C.sy);X.scale(C.z,C.z);X.translate(-C.cx,-C.cy)}
function fullBG(c){X.fillStyle=c;X.fillRect(-120,-120,W+240,H+240)}
function vgrad(stops,y0=-120,y1=H+120){const g=X.createLinearGradient(0,y0,0,y1);stops.forEach(([o,c])=>g.addColorStop(o,c));X.fillStyle=g;X.fillRect(-120,y0,W+240,y1-y0)}
function whiteOut(a,col='255,255,255'){if(a<=0)return;X.fillStyle=`rgba(${col},${Math.min(1,a)})`;X.fillRect(-120,-120,W+240,H+240)}
function bokeh(T,seed,n,cols,a=1){const r=R(seed);X.save();X.globalCompositeOperation='screen';for(let i=0;i<n;i++){const x=r()*W,y=r()*H,rad=30+r()*110,c=cols[i%cols.length];const g=X.createRadialGradient(x,y,0,x,y,rad);
  g.addColorStop(0,`rgba(${c},${.22*a})`);g.addColorStop(.8,`rgba(${c},${.14*a})`);g.addColorStop(1,`rgba(${c},0)`);X.fillStyle=g;X.fillRect(x-rad,y-rad,2*rad,2*rad)}X.restore()}
function arcText(str,cx,cy,r,mid,size,col,inside=1){X.save();X.font=`${size}px Anton`;X.fillStyle=col;X.textAlign='center';const ws=[...str].map(ch=>X.measureText(ch).width+size*.12),tot=ws.reduce((a,b)=>a+b,0);let a=mid-(inside?1:-1)*tot/r/2;
 [...str].forEach((ch,i)=>{const da=ws[i]/r,aa=a+(inside?1:-1)*da/2;X.save();X.translate(cx+Math.cos(aa)*r,cy+Math.sin(aa)*r);X.rotate(aa+(inside?PI/2:-PI/2));X.fillText(ch,0,size*.36);X.restore();a+=(inside?1:-1)*da});X.restore()}
// person set bagfra/forfra som papirsilhuet
function person(x,y,s,col,o={}){X.save();X.translate(x,y);X.scale(s,s);X.fillStyle=col;X.beginPath();X.moveTo(-150,260);X.bezierCurveTo(-150,60,-110,10,-60,0);X.lineTo(60,0);X.bezierCurveTo(110,10,150,60,150,260);X.closePath();X.fill();
 rect(-24,-40,48,50,col);X.beginPath();X.ellipse(0,-92,54,64,0,0,TAU);X.fill();if(o.hair){X.beginPath();X.moveTo(-58,-110);X.bezierCurveTo(-70,-180,70,-180,58,-110);X.bezierCurveTo(80,-20,70,40,60,90);X.lineTo(-60,90);X.bezierCurveTo(-70,40,-80,-20,-58,-110);X.fill()}
 if(o.rim){X.strokeStyle=o.rim;X.lineWidth=6;X.beginPath();X.ellipse(0,-92,56,66,0,PI*1.1,PI*1.9);X.stroke()}X.restore()}

// ================= 0: blå himmel — et fly skriver "100" i kondensstriber =================
const TRAIL=(()=>{const S=[];S.push([[300,1150],[352,1096],[352,1390]].flatMap((p,i,a)=>i?[...Array(16)].map((_,k)=>[lerp(a[i-1][0],p[0],(k+1)/16),lerp(a[i-1][1],p[1],(k+1)/16)]):[p]));
 for(const cx of [548,780]){const P=[];for(let k=0;k<=64;k++){const a=-PI/2-k/64*TAU;P.push([cx+Math.cos(a)*92,1243+Math.sin(a)*146])}S.push(P)}return S})();
function daySky(T){vgrad([[0,'#103a9c'],[.42,'#2c6fd8'],[.78,'#74b4f6'],[1,'#c4e4ff']]);sun(860,1080,64,1);
 cloudLayer(T,11,6,980,1500,.45,.7,1,'#e6efff','rgba(70,120,210,.2)');cloudLayer(T,12,4,1400,1900,.9,1.3,2,'#f6f9ff','rgba(60,110,210,.22)')}
function contrail(T){const t0=wtn(0,'hundred')-.2,t1=wtn(0,'på')+.35,p=lin(T,t0,t1);if(p<=0)return;const segs=TRAIL,L=segs.reduce((a,s)=>a+s.length,0);let n=Math.floor(p*L),head=null,dir=0;
 X.save();X.lineCap='round';X.lineJoin='round';const age=Math.max(0,T-t1),kl=wtn(0,'klar');
 for(const S of segs){if(n<=0)break;const m=Math.min(n,S.length);n-=m;for(const [lw,a] of [[56+age*16,.28],[26+age*8,.92]]){X.strokeStyle=`rgba(255,255,255,${a*(1-lin(T,9.5,10.5))})`;X.lineWidth=lw;X.beginPath();for(let i=0;i<m;i++)i?X.lineTo(S[i][0],S[i][1]):X.moveTo(S[i][0],S[i][1]);X.stroke()}
  head=S[m-1];const pr=S[Math.max(0,m-2)];dir=Math.atan2(head[1]-pr[1],head[0]-pr[0])}
 X.restore();if(p<1&&head){X.save();X.translate(head[0],head[1]);X.rotate(dir);X.fillStyle='#ffffff';X.beginPath();X.moveTo(30,0);X.lineTo(-22,-8);X.lineTo(-30,0);X.lineTo(-22,8);X.closePath();X.fill();poly([[4,0],[-12,-26],[-18,-26],[-8,0]],'#fff');poly([[4,0],[-12,26],[-18,26],[-8,0]],'#fff');X.restore()}
 if(T>=kl)sparkle(780,1100,110*hit(T,kl,4),1,T*2)}
function s0draw(T){daySky(T);contrail(T)}
function s0(t,T){s0draw(T)}
// ================= 1: hovedet højt, kortene tæt =================
function s1(t,T){const hd=wtn(1,'hoved'),hj=wtn(1,'højt'),ko=wtn(1,'kort'),tae=wtn(1,'tæt'),ja=wtn(1,'ja');
 const rise=eo(lin(T,SCN[1],SCN[1]+.7)),hy=lerp(2900,1420,rise),pan=1250*eio(lin(T,ko-.62,ko-.02));
 X.save();X.translate(0,-pan);X.save();X.translate(0,-rise*260);s0draw(T);X.restore();vgrad([[0,'#c4e4ff'],[1,'#e9f5ff']],H-262,H+2400);
 const tilt=-.17*ease(T,hj-.1,.3);X.save();X.translate(450,hy+300);X.rotate(tilt*.3);X.translate(-450,-hy-300);
 pcut(1);X.fillStyle='#0f1c50';X.beginPath();X.moveTo(-80,hy+2400);X.lineTo(-40,hy+560);X.bezierCurveTo(60,hy+400,260,hy+360,380,hy+330);X.lineTo(560,hy+330);X.bezierCurveTo(760,hy+360,980,hy+420,1120,hy+560);X.lineTo(1160,hy+2400);X.closePath();X.fill();pcut(0);
 poly([[400,hy+330],[540,hy+330],[470,hy+700]],'#eef2fb');poly([[380,hy+330],[470,hy+700],[330,hy+1200],[250,hy+520]],'#162560');poly([[560,hy+330],[470,hy+700],[610,hy+1200],[690,hy+520]],'#162560');
 X.strokeStyle=gold(400,0,560,0);X.lineWidth=7;X.beginPath();X.moveTo(410,hy+340);X.quadraticCurveTo(470,hy+520,530,hy+340);X.stroke();
 manHead(450,hy,.75,{tilt,rim:GOLD});X.restore();
 const cy=hy+1050+pan*0,close=ease(T,tae-.08,.22),pull=hit(T,ja,6);X.save();X.translate(560,cy);X.scale(1-.04*close+.03*pull,1-.04*close+.03*pull);
 for(let i=0;i<5;i++){const a=(i-2)*lerp(.26,.035,close);X.save();X.rotate(a);cardBack(0,-200,1.9,0);X.restore()}
 X.fillStyle=SKIN;pcut(1);rr2(-120,-60,240,170,70,SKIN);pcut(0);[0,1,2,3].forEach(k=>rr2(-110+k*58,-90,52,110,26,SKIN2));rr2(-150,-10,120,64,32,SKIN);rect(-120,90,240,300,'#0f1c50');X.restore();
 X.restore()}
// ================= 2: ny limousine, røg i natten, og du — døren åbner =================
function nightBG(T,st=1,moonA=1){vgrad([[0,'#040a26'],[.6,'#0e1c5c'],[1,'#22398c']]);stars(T,110,7,st,-60,1300);if(moonA>0){X.save();X.globalAlpha=moonA;glow(820,700,320,'#bcd0ff',.35);moonC(820,700,70);X.restore()}}
function road(T,y,v=0){rect(-120,y,W+240,H-y+120,'#080f30');rect(-120,y,W+240,8,'#2a3c80');for(let i=-1;i<8;i++){const x=((i*260-v)%2080+2080)%2080-300;rect(x,y+150,140,12,'rgba(244,196,81,.7)')}}
const LIMOY=1560;
function s2(t,T){const ny=wtn(2,'ny'),li=wtn(2,'limousine'),pu=wtn(2,'puster'),ro=wtn(2,'røg'),na=wtn(2,'natten'),og=wtn(2,'og'),du=wtn(2,'du');
 const C=camK(T,[[SCN[2],540,960,1,540,960],[og-.05,540,960,1,540,960],[du+.25,612,1420,1.9,540,1150],[SCN[3],612,1430,7,540,1150]]);
 X.save();applyCam(C);nightBG(T,.55+.45*ease(T,na-.05,.3),.6+.4*ease(T,na-.05,.3));if(T>=na)glow(820,700,420,'#ffffff',.35*hit(T,na,3));
 X.save();X.globalAlpha=.55;kbh(T,1420,.7,9);X.restore();const arr=eo(lin(T,ny-.08,li+.12)),lx=lerp(-1100,540,arr);road(T,1420,lx*1.4);
 const b=FIN.bounce(T,BEAT,.012);X.save();X.translate(lx,LIMOY);X.scale(b.sx,b.sy*(1-.025*hit(T,li+.1,8)));limo(0,0,.86,T,{night:1,spin:lx/40,plate:'BLÅ 100',door:ease(T,og,.35)});X.restore();
 if(T>=pu-.05){const k=ease(T,pu-.05,.9);for(let i=0;i<3;i++){const P=FIN.plume(lx-160+i*30,LIMOY-170,520*k*(1-i*.18),120*(1-i*.2),T+i,i+3,22);X.save();X.globalAlpha=.42-i*.08;X.filter=`blur(${6*SC}px)`;X.fillStyle=i?'#9fb2e0':'#cdd9f5';pathPts(P);X.fill();X.restore()}}
 X.restore();whiteOut(ease(T,SCN[3]-.25,.25)*.9,'255,214,140')}
// ================= 3: skinner som blå planeter og diamanter =================
const PLN=[[95,0,1,['#c8ecff','#3c7de8','#0b2670']],[62,2.1,0,['#e0f3ff','#5aa2ff','#14308a']],[44,4.2,0,['#d9e8ff','#7b8cff','#1d2a7a']]];
function s3(t,T){const sk=wtn(3,'skinner'),bl=wtn(3,'blå'),pl=wtn(3,'planeter'),sk2=wtn(3,'skinner',2),di=wtn(3,'diamanter'),ja=wtn(3,'ja');
 const C=camK(T,[[SCN[3],600,1200,1.12,540,1220],[SCN[4],600,1150,1.0,540,1220]]);X.save();applyCam(C);
 vgrad([[0,'#071034'],[.6,'#132a78'],[1,'#1d3d9e']]);stars(T,90,21,.8);glow(640,1150,820,'#ffcf7a',.5*(1-ease(T,sk+.6,1.2))+.18);glow(560,1180,520,'#8fd0ff',.25+.25*hit(T,sk,3));
 const orb=(i,front)=>{const [r,ph,ring,hue]=PLN[i],a=TAU*2*T/TOTAL+ph,x=600+Math.cos(a)*430,y=1120+Math.sin(a)*150,f=Math.sin(a)>0;if(f!==front)return;const k=pop(T,[bl-.05,bl+.25,pl][i]);if(k<=0)return;planet(x,y,r*k*(f?1.15:.85),{ring,hue,tilt:-.3})};
 for(let i=0;i<3;i++)orb(i,false);herHead(620,1220,1.45,T,{rim:mixH('#dff3ff','#ffe6a8',hit(T,sk,2)),earring:pop(T,di,.3),wind:.15,hair:'#2c4bb0'});for(let i=0;i<3;i++)orb(i,true);
 [[250,900,.5,sk2],[930,980,.42,sk2+.18],[260,1560,.46,di-.1],[900,1640,.55,di+.08]].forEach(([x,y,s,t0],i)=>{const k=pop(T,t0);if(k>0)diamond(x,y+Math.sin(T*2+i)*14,s*k,.2*Math.sin(T+i),{T,spark:.7})});
 if(T>=ja){sparkle(560,1240,520*hit(T,ja,3),1,T)}X.restore();whiteOut(ease(T,SCN[4]-.2,.2))}
// ================= 4: ud på mission — mission-mærket =================
function s4(t,T){const mi=wtn(4,'mission');vgrad([[0,'#060d2c'],[1,'#17307e']]);stars(T,120,31,.9);
 const k=eio(lin(T,SCN[4],mi-.05)),sl=hit(T,mi,7),flip=Math.cos((1-k)*PI*1.5);X.save();X.translate(540,1200);X.scale(Math.max(.02,Math.abs(flip))*(1+.12*sl),1+.12*sl);X.rotate(-.06*(1-k));
 pcut(1,{b:18,x:14,y:20});circ(0,0,360,gold(-360,-360,360,360));pcut(0);circ(0,0,318,NAVY);circ(0,0,232,'#13286e');stars(T*0,30,40,.9,-220,220);
 X.save();X.beginPath();X.arc(0,0,232,0,TAU);X.clip();planet(80,-40,80,{ring:1});limo(-30,150,.34,T,{night:1});X.restore();
 if(flip>0){arcText('MISSION',0,0,272,-PI/2,62,GOLD,1);arcText('BLÅ HIMMEL',0,0,272,PI/2,44,'#dfe8ff',0)}X.strokeStyle=GOLD;X.lineWidth=5;X.beginPath();X.arc(0,0,232,0,TAU);X.stroke();X.restore();
 if(T>=mi)for(let i=0;i<6;i++){const a=i/6*TAU+.3,d=380+180*eo(lin(T,mi,mi+.4));sparkle(540+Math.cos(a)*d,1200+Math.sin(a)*d,50*hit(T,mi,3),1,0)}
 whiteOut(1-ease(T,SCN[4],.25))}
// ================= 5: jeg ser noget i dig, som jeg ikk' ser i nogen =================
function s5(t,T){const se=wtn(5,'ser'),di=wtn(5,'dig'),ik=wtn(5,'ikk'),no=wtn(5,'nogen');const C=camK(T,[[SCN[5],540,1250,1,540,1250],[no+.6,540,1230,1.35,540,1300]]);X.save();applyCam(C);
 vgrad([[0,'#0a1440'],[1,'#26418f']]);bokeh(T,5,14,['120,160,255','244,196,81']);const dull=ease(T,ik-.05,.5),lit=ease(T,se-.05,.3);
 if(lit>0){X.save();X.globalAlpha=lit*.55;const g=X.createLinearGradient(540,0,540,1600);g.addColorStop(0,'rgba(255,224,150,.0)');g.addColorStop(1,'rgba(255,224,150,.7)');X.fillStyle=g;X.beginPath();X.moveTo(470,-100);X.lineTo(610,-100);X.lineTo(760,1700);X.lineTo(320,1700);X.closePath();X.fill();X.restore()}
 const r=R(14);[[1240,.95,'#1c2b66'],[1480,1.12,'#22357a'],[1740,1.32,'#2a4190']].forEach(([y,s,c],row)=>{for(let i=0;i<6;i++){const x=40+i*200+(row%2)*100+r()*30;if(row===2&&Math.abs(x-540)<170)continue;person(x,y,s,mixH(c,'#3a3f52',dull*.8),{hair:r()<.4})}});
 X.save();glow(540,1640,380,'#ffcf7a',.55*lit);person(540,1740,1.32,mixH('#22357a',GOLD,lit*.85),{hair:1,rim:lit>0?'#fff4c8':null});X.restore();
 if(dull>0){X.fillStyle=`rgba(10,16,40,${.35*dull})`;X.fillRect(-120,-120,W+240,1350)}if(T>=di)sparkle(600,1520,90*hit(T,di,3),1,T);X.restore()}
// ================= 6: os to, drinks med passion =================
function s6(t,T){const to=wtn(6,'to'),dr=wtn(6,'drinks'),pa=wtn(6,'passion');vgrad([[0,'#0b1548'],[1,'#2b3f98']]);bokeh(T,8,18,['244,196,81','140,190,255','255,140,180']);
 const k=eo(lin(T,SCN[6],to+.1)),c=eio(lin(T,to+.1,dr)),xl=lerp(-260,lerp(330,440,c),k),xr=lerp(1340,lerp(750,640,c),k),rl=lerp(-.25,.16,c),rh=hit(T,dr,9);
 const fill=.7,liq=T>=pa?'#ffb03a':'#9fd4ff';coupe(xl-rh*10,1260,1.5,fill,{rot:rl,liq,passion:pop(T,pa)>0,T,seed:3});coupe(xr+rh*10,1260,1.5,fill,{rot:-rl,liq,passion:pop(T,pa+.08)>0,T,seed:5});
 if(T>=dr){sparkle(540,1150,170*hit(T,dr,4),1,0);const r=R(2);for(let i=0;i<14;i++){const a=-PI*r(),d=(T-dr)*(300+r()*400);circ(540+Math.cos(a)*d,1170+Math.sin(a)*d+600*(T-dr)**2,5+r()*6,`rgba(255,${T>=pa?190:230},120,${1-lin(T,dr,dr+.7)})`)}}}
// ================= 7: til hovedet, blændet af solen — solbriller =================
function s7(t,T){const ho=wtn(7,'hovedet'),bl=wtn(7,'blændet'),so=wtn(7,'solen'),ja=wtn(7,'ja');const sunU=ease(T,ho+.2,1.0);
 vgrad([[0,mixH('#0d1d5c','#2f6fd8',sunU)],[.7,mixH('#22398c','#8fc4ff',sunU)],[1,mixH('#2b4aa8','#ffe1a8',sunU)]]);
 const sx=860,sy=lerp(2200,1060,sunU);sun(sx,sy,80,1);
 const wob=Math.sin(T*5)*.05*ease(T,ho,.3);X.save();X.translate(420,1350);X.rotate(wob);X.translate(-420,-1350);manHead(420,1300,.8,{rim:GOLD});
 const lvl=ease(T,SCN[7]+.1,.6);X.save();X.translate(420,1300);X.scale(.8,.8);X.translate(-630,-1440);pathPts(HEADP.slice(0,-1));X.clip();const top=1900-900*lvl;const g=X.createLinearGradient(0,top,0,1900);g.addColorStop(0,'rgba(255,200,90,.9)');g.addColorStop(1,'rgba(255,150,60,.6)');X.fillStyle=g;X.fillRect(200,top,900,1000);
 const r=R(4);for(let i=0;i<40;i++){const bx=300+r()*600,by=1900-((r()*900+T*300*(1+r()))%900);if(by>top)circ(bx,by,6+r()*10,'rgba(255,255,255,.5)')}X.restore();
 const sd=eo(lin(T,ja-.18,ja+.02));if(sd>0){const ey=[420+(892-630)*.8,1300+(1318-1440)*.8];shades(ey[0]-30,lerp(-300,ey[1],sd),.95,.05)}X.restore();
 if(T<SCN[7]+.7){const r=R(6);for(let i=0;i<16;i++){const p=((T-SCN[7])*1.4+r())%1;circ(380+r()*140,lerp(1950,1500,p),6+r()*12,`rgba(255,230,170,${.7*(1-p)})`)}}
 const fl=ease(T,bl-.1,.3)*(1-ease(T,ja+.05,.5));whiteOut(fl*.9,'255,246,220');if(fl>0)glow(sx,sy,900,'#ffffff',fl)}
// ================= 8: kører ud af Indre By — by-skiltet streges over =================
function cityTag(x,y,s,txt,strike){X.save();X.translate(x,y);X.scale(s,s);rect(-8,0,16,460,'#8892a8');pcut(1);rr2(-210,-150,420,170,12,'#ffffff');pcut(0);X.strokeStyle='#111';X.lineWidth=6;rrect(-196,-136,392,142,8);X.stroke();
 X.fillStyle='#111';X.font='78px Anton';X.textAlign='center';X.fillText(txt,0,-32);if(strike>0){X.strokeStyle='#d8262e';X.lineWidth=22;X.lineCap='round';X.beginPath();X.moveTo(-180,-10);X.lineTo(-180+360*strike,-10-120*strike);X.stroke();X.lineCap='butt'}X.restore()}
function dawnBG(T,k=0){vgrad([[0,'#0b1a5c'],[.55,mixH('#3c5bc0','#6f8fe0',k)],[.82,mixH('#a98bd6','#ffb7a0',k)],[1,'#ffd6a8']])}
function s8(t,T){const ud=wtn(8,'ud'),ib=wtn(8,'indre'),by=wtn(8,'by');dawnBG(T,.4);stars(T,40,5,.4,-60,600);kbh(T,1480,.9,3);rect(-120,1480,W+240,500,'#081035');rect(-120,1480,W+240,6,'#2a3c80');
 const k=pop(T,ib-.12,.3);if(k>0){X.save();X.translate(300,1250);X.rotate(.08*(1-k));cityTag(0,0,1.25*k,'INDRE BY',ease(T,by,.22));X.restore()}
 const lx=lerp(-300,1500,lin(T,SCN[8],SCN[9]+.1));road(T,1480,lx*1.6);limo(lx,1760,.7,T,{night:1,spin:lx/30})}
// ================= 9: frisk klippet, tøjet splinternyt =================
function clipper(x,y,s,rot){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);pcut(1);rr2(-40,-150,80,250,30,gold(-40,0,40,0));pcut(0);rr2(-46,-170,92,30,6,'#d9dee8');for(let i=0;i<9;i++)rect(-42+i*9.5,-182,5,14,'#d9dee8');rect(-12,-60,24,60,'#7a5a20');X.restore()}
function s9(t,T){const kl=wtn(9,'klippet'),tj=wtn(9,'tøjet'),sp=wtn(9,'splinternyt'),ja=wtn(9,'ja');vgrad([[0,'#0b1650'],[1,'#2d4aa6']]);glow(540,900,700,'#ffcf7a',.18);
 pcut(1);X.fillStyle='#0f1c50';X.beginPath();X.moveTo(40,2000);X.lineTo(80,1680);X.bezierCurveTo(200,1560,380,1520,470,1500);X.lineTo(640,1500);X.bezierCurveTo(780,1520,950,1560,1040,1680);X.lineTo(1080,2000);X.closePath();X.fill();pcut(0);
 poly([[490,1500],[620,1500],[555,1760]],'#eef2fb');poly([[470,1500],[555,1760],[440,2000],[360,1600]],'#162560');poly([[640,1500],[555,1760],[670,2000],[750,1600]],'#162560');
 const sh=ease(T,sp,.5);if(sh>0&&sh<1){X.save();X.beginPath();X.rect(40,1500,1040,500);X.clip();const x=lerp(-200,1300,sh);const g=X.createLinearGradient(x-120,0,x+120,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.5,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');X.fillStyle=g;X.fillRect(x-120,1500,240,500);X.restore()}
 manHead(520,1080,.62,{rim:GOLD,fade:1});
 const cp=lin(T,SCN[9]+.05,kl+.15),hx=520,hy=1080;if(cp>0){X.save();X.translate(hx,hy);X.scale(.62,.62);X.translate(-630,-1440);X.beginPath();X.rect(560,1000,lerp(0,420,cp),260);X.clip();X.strokeStyle='rgba(140,170,255,.55)';X.lineWidth=5;for(let i=0;i<8;i++){X.beginPath();X.moveTo(560,1060+i*20);X.lineTo(930,1100+i*16);X.stroke()}X.restore()}
 if(cp>0&&cp<1)clipper(lerp(330,640,cp),900+Math.sin(T*60)*3,.9,-.5);
 const cut0=T>=sp,ty=cut0?1640+900*(T-sp)**2*2:1640,tr=cut0?(T-sp)*4:Math.sin(T*3)*.1;X.strokeStyle='#e8e2d0';X.lineWidth=3;if(!cut0){X.beginPath();X.moveTo(860,1580);X.lineTo(880,1640);X.stroke()}
 if(ease(T,tj-.1,.2)>0){X.save();X.translate(880,ty);X.rotate(tr);pcut(1);poly([[-50,0],[50,0],[50,120],[-50,120],[-70,60]],'#f4eee0');pcut(0);circ(-40,60,8,'#162560');X.fillStyle='#162560';X.font='40px Anton';X.textAlign='center';X.fillText('NY',8,58);X.font='30px Anton';X.fillText('100,-',8,100);X.restore()}
 if(T>=sp-.1&&T<sp+.3){const k=lin(T,sp-.1,sp);X.save();X.translate(870,1610);X.rotate(-.6);X.strokeStyle='#d9dee8';X.lineWidth=12;X.beginPath();X.moveTo(0,0);X.lineTo(-120,-40+40*k);X.moveTo(0,0);X.lineTo(-120,40-40*k);X.stroke();circ(-140,-40+40*k,18,GOLD);circ(-140,40-40*k,18,GOLD);X.restore()}
 if(T>=ja)sparkle(700,1640,120*hit(T,ja,3),1,T)}
// ================= 10: sik' et syn — vi' som et lyn =================
function s10(t,T){const sy=wtn(10,'syn'),ly=wtn(10,'lyn');nightBG(T,.8,0);X.save();X.globalAlpha=.5;kbh(T,1400,.6,12);X.restore();
 const go=eio(lin(T,ly-.05,ly+.25)),lx=lerp(540,2300,go);road(T,1400,T*900);
 if(T>=ly-.05){X.save();X.globalAlpha=1-lin(T,ly+.2,ly+.6);const g=X.createLinearGradient(-200,0,lx,0);g.addColorStop(0,'rgba(255,240,200,0)');g.addColorStop(1,'rgba(255,240,200,.8)');X.fillStyle=g;X.fillRect(-200,1350,lx+200,120);X.restore()}
 X.save();X.translate(lx,1600);X.transform(1+go*.6,0,0,1,0,0);limo(0,0,.8,T,{night:1,spin:T*20});X.restore();
 const r=R(17);for(let i=0;i<7;i++){const t0=sy-.12+i*.08+r()*.05,x=100+r()*880,y=900+r()*900;if(T>=t0){sparkle(x,y,140*hit(T,t0,6),1,0);glow(x,y,240,'#ffffff',.6*hit(T,t0,6))}}
 for(let i=0;i<10;i++){const y=1000+i*90+((T*1800+i*137)%180),x0=((i*263-T*2600)%1500+1500)%1500-200;rect(x0,y,260,4,'rgba(200,220,255,.25)')}
 if(T>=ly-.04){bolt(560,950,1.15,1-lin(T,ly+.35,ly+.55));whiteOut(.9*hit(T,ly,9),'240,246,255')}}
// ================= 11: vind i håret — mod Bellevue =================
function beach(T,k=1){vgrad([[0,'#16307c'],[.5,'#5f86d8'],[.66,'#ffc9a8'],[.7,'#ffe3b8']],-120,1360);sun(700,1330,58,.9);
 const g=X.createLinearGradient(0,1340,0,1560);g.addColorStop(0,'#3f6fc8');g.addColorStop(1,'#1d3f94');X.fillStyle=g;X.fillRect(-120,1340,W+240,240);
 for(let i=0;i<9;i++){const y=1360+i*22,x=((i*173+T*40*(i%2?1:-1))%600+600)%600;X.fillStyle='rgba(255,230,190,.35)';X.fillRect(560+((x+i*30)%200)-100,y,140-i*10,4)}
 rect(-120,1570,W+240,500,'#e8d6b0');X.fillStyle='rgba(180,150,110,.3)';X.fillRect(-120,1570,W+240,30);tower(780,1800,1.05)}
function s11(t,T){const vi=wtn(11,'vind'),ha=wtn(11,'håret'),kr=wtn(11,'kører'),be=wtn(11,'bellevue');const sw=eio(lin(T,kr-.3,kr+.05));
 X.save();X.translate(-W*sw,0);dawnBG(T,.7);const wind=ease(T,vi-.1,.3);herHead(560,1300,1.3,T,{wind:wind*1.4,rim:'#ffe6c8',hair:'#2c4bb0'});
 X.strokeStyle='rgba(255,255,255,.45)';X.lineWidth=4;for(let i=0;i<12;i++){const y=900+i*80,x=((i*211-T*2400)%1500+1500)%1500-200;X.beginPath();X.moveTo(x,y);X.lineTo(x+220*wind,y-10);X.stroke()}X.restore();
 if(sw>0){X.save();X.translate(W*(1-sw),0);beach(T);const k=pop(T,be-.18,.32);if(k>0){X.save();X.translate(330,1260);X.scale(k,k);roadSign(0,0,1.15,'Bellevue');X.restore()}X.restore()}
 if(sw>0&&sw<1){X.fillStyle='rgba(255,255,255,.15)';X.fillRect(-120,-120,W+240,H+240)}}
// ================= 12: den her drink smager af en til =================
function s12(t,T){const dr=wtn(12,'drink'),sm=wtn(12,'smager'),en=wtn(12,'en'),ti=wtn(12,'til');X.save();X.filter=`blur(${5*SC}px)`;beach(T);X.restore();X.fillStyle='rgba(10,20,60,.25)';X.fillRect(-120,-120,W+240,H+240);
 X.save();pcut(1);X.fillStyle='#f4f7ff';X.beginPath();X.ellipse(540,1980,900,330,0,PI,TAU);X.fill();pcut(0);X.restore();
 const k1=pop(T,dr-.12,.3),lvl=.8-.35*ease(T,sm,.5);if(k1>0)coupe(430,1450,1.45*k1,lvl,{liq:'#ffb03a',passion:1,T});
 const k2=eo(lin(T,en-.08,ti)),x2=lerp(1300,760,k2);if(k2>0)coupe(x2,1450,1.45,.8*ease(T,ti,.35),{liq:'#ffb03a',passion:1,T,seed:8});if(T>=ti)sparkle(760,1300,110*hit(T,ti,3),1,T)}
// ================= 13: det ku' være rart, hvis du ble' lidt — hænderne =================
function hand(x,y,s,dir,o={}){X.save();X.translate(x,y);X.scale(s*dir,s);const cl=o.clasp||0,L=lerp(1,.62,cl);
 rr2(-560,-74,560,148,40,o.sleeve||'#0f1c50');if(o.cuff){rect(-40,-76,28,152,GOLD);rect(-40,-76,28,152,'rgba(255,255,255,.15)')}
 pcut(1);X.fillStyle=SKIN;X.beginPath();X.moveTo(-6,-56);X.bezierCurveTo(60,-66,120,-64,150,-58);X.bezierCurveTo(150+90*L,-56,150+120*L,-40,150+122*L,-12+30*cl);X.bezierCurveTo(150+118*L,8+30*cl,150+90*L,14+20*cl,150,16);
 X.lineTo(150,20);X.bezierCurveTo(176,32,206,52,214,70);X.bezierCurveTo(218,84,196,88,176,80);X.bezierCurveTo(140,72,100,66,60,64);X.lineTo(-6,58);X.closePath();X.fill();pcut(0);
 X.strokeStyle=SKIN2;X.lineWidth=4;for(let i=0;i<3;i++){const yy=-36+i*16;X.beginPath();X.moveTo(150,yy);X.lineTo(150+100*L,yy+8+cl*24);X.stroke()}
 X.beginPath();X.moveTo(40,10);X.quadraticCurveTo(100,30,150,22);X.stroke();X.restore()}
function s13(t,T){const ra=wtn(13,'rart'),li=wtn(13,'lidt');vgrad([[0,'#2a1d3c'],[1,'#0f1c50']]);glow(540,1200,800,'#ffcf7a',.45);
 X.save();pcut(1);rr2(560,600,520,1500,20,'#f2f5fc');pcut(0);rect(600,640,440,1420,'#e3b866');glow(820,1300,500,'#fff2c8',.5);X.restore();
 const k=eio(lin(T,SCN[13],ra)),cl=ease(T,li-.1,.3);hand(lerp(-300,360,k),1330,1.25,1,{clasp:cl});hand(lerp(1380,720,k),1300,1.25,-1,{sleeve:'#1d1d2a',cuff:1,clasp:cl});
 if(T>=li){const s=pop(T,li,.3);X.save();X.translate(555,1150-60*(T-li));X.scale(s,s);X.fillStyle=GOLD;heartPath(0,0,90);X.fill();X.restore()}}
// ================= 14: ingen planer — nætterne bliver sene =================
function s14(t,T){const se=wtn(14,'senere'),bl=wtn(14,'bli'),ne=wtn(14,'nætter'),sn=wtn(14,'sene');const night=ease(T,bl,sn-bl+.2);
 vgrad([[0,mixH('#1b2f78','#050b26',night)],[1,mixH('#3a5ab8','#101e5c',night)]]);stars(T,80,44,night);if(night>0){X.save();X.globalAlpha=night;moonC(860,700+200*(1-night),62);X.restore()}
 const cx=540,cy=1260,cr=330;pcut(1,{b:16,x:12,y:18});circ(cx,cy,cr+26,gold(cx-cr,cy-cr,cx+cr,cy+cr));pcut(0);circ(cx,cy,cr,CR);X.fillStyle=NAVY;X.font='64px Anton';X.textAlign='center';
 for(let h=1;h<=12;h++){const a=h/12*TAU-PI/2;X.fillText(String(h),cx+Math.cos(a)*(cr-62),cy+Math.sin(a)*(cr-62)+22)}
 const hrs=22+5*eio(lin(T,bl,sn+.05)),ma=(hrs%1)*TAU-PI/2,ha=(hrs%12)/12*TAU-PI/2;X.lineCap='round';X.strokeStyle=NAVY;X.lineWidth=20;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(ha)*170,cy+Math.sin(ha)*170);X.stroke();
 X.strokeStyle=GOLD2;X.lineWidth=12;X.beginPath();X.moveTo(cx,cy);X.lineTo(cx+Math.cos(ma)*250,cy+Math.sin(ma)*250);X.stroke();X.lineCap='butt';circ(cx,cy,22,GOLD);
 const nk=pop(T,SCN[14]+.05,.3);if(nk>0){X.save();X.translate(250,880);X.rotate(-.08);X.scale(nk,nk);pcut(1);rr2(-150,-110,300,220,8,'#fff4b8');pcut(0);X.fillStyle=NAVY;X.font='44px Anton';X.textAlign='center';X.fillText('PLANER',0,-40);X.fillText('SENERE:',0,14);
  const st=pop(T,se,.25);if(st>0){X.save();X.rotate(-.12);X.scale(1+.6*(1-Math.min(1,st)),1+.6*(1-Math.min(1,st)));X.strokeStyle='#c0262e';X.lineWidth=7;rrect(-120,40,240,74,8);X.stroke();X.fillStyle='#c0262e';X.font='54px Anton';X.fillText('INGEN',0,98);X.restore()}X.restore()}}
// ================= 15: dig ved min side — for evigt (∞ i stjerner) =================
function s15(t,T){const si=wtn(15,'sid'),de=wtn(15,'del'),ev=wtn(15,'evigt');nightBG(T,1,0);X.save();X.globalCompositeOperation='screen';const g=X.createLinearGradient(0,300,1080,1100);g.addColorStop(0,'rgba(120,150,255,0)');g.addColorStop(.5,'rgba(150,170,255,.18)');g.addColorStop(1,'rgba(120,150,255,0)');X.fillStyle=g;X.fillRect(-120,-120,W+240,H+240);X.restore();
 const p=lin(T,de-.1,ev+.1);if(p>0){X.save();X.lineCap='round';const n=Math.floor(p*160),P=[];for(let i=0;i<=n;i++){const a=i/160*TAU,d=1+Math.sin(a)**2;P.push([540+300*Math.cos(a)/d,900+300*Math.sin(a)*Math.cos(a)/d])}
  for(const [lw,c] of [[30,'rgba(244,196,81,.25)'],[10,GOLD]]){X.strokeStyle=c;X.lineWidth=lw;X.beginPath();P.forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.stroke()}if(p<1){const h=P[P.length-1];sparkle(h[0],h[1],60,1,T*3)}X.restore();if(T>=ev)sparkle(540,900,200*hit(T,ev,3),1,0)}
 X.save();pcut(1);X.fillStyle='#eef2fb';X.beginPath();X.moveTo(-120,1760);X.quadraticCurveTo(540,1640,1200,1760);X.lineTo(1200,2050);X.lineTo(-120,2050);X.closePath();X.fill();pcut(0);X.restore();
 const lean=ease(T,si-.1,.4);person(430,1600,1.25,'#0a1238');X.save();X.translate(650,1620);X.rotate(-.22*lean);X.translate(-650,-1620);person(650-30*lean,1620,1.1,'#0a1238',{hair:1});X.restore();
 X.strokeStyle='rgba(200,215,255,.5)';X.lineWidth=4;X.beginPath();X.ellipse(430,1508,56,66,0,PI*1.15,PI*1.85);X.stroke()}
// ================= 16: 3-retters menuer, ind og ud af byer =================
const CITIES=[[300,1560,'KØBENHAVN'],[250,1060,'AARHUS'],[640,1240,'HAMBORG'],[860,1640,'PARIS']];
function plate(x,y,s,kind){X.save();X.translate(x,y);X.scale(s,s);pcut(1,{b:10,x:6,y:10});circ(0,0,130,'#ffffff');pcut(0);circ(0,0,96,'#eef2fb');X.strokeStyle=GOLD;X.lineWidth=4;X.beginPath();X.arc(0,0,118,0,TAU);X.stroke();
 if(kind===0){for(let i=0;i<7;i++){X.fillStyle=['#5fae5a','#7fcf6a','#c8e07a'][i%3];X.beginPath();X.ellipse(Math.cos(i)*30,Math.sin(i*1.7)*26,34,18,i,0,TAU);X.fill()}circ(10,-6,14,'#e0503a')}
 else if(kind===1){X.fillStyle='#6b2f1e';X.beginPath();X.ellipse(-10,0,64,40,-.2,0,TAU);X.fill();X.strokeStyle='#3a1a10';X.lineWidth=5;for(let i=-2;i<=2;i++){X.beginPath();X.moveTo(-50+i*14,-22);X.lineTo(-30+i*14,22);X.stroke()}circ(52,30,18,'#ffcf6a')}
 else{poly([[-50,40],[50,40],[40,-30],[-40,-30]],'#f4d9e6');rect(-50,0,100,10,'#c2185b');circ(0,-42,16,'#d81b3a')}X.restore()}
function s16(t,T){const me=wtn(16,'menuer'),ind=wtn(16,'ind'),by=wtn(16,'byer');fullBG('#16307e');
 X.save();X.fillStyle='#2f58c4';[[[ -100,700],[420,640],[520,980],[380,1300],[480,1700],[300,2100],[-100,2100]],[[600,1100],[1200,1000],[1200,2100],[700,2100],[640,1600]]].forEach(P=>{pathPts(P);X.fill()});X.restore();
 X.strokeStyle='rgba(255,255,255,.08)';X.lineWidth=2;for(let i=0;i<12;i++){X.beginPath();X.moveTo(0,640+i*110);X.lineTo(W,640+i*110);X.stroke();X.beginPath();X.moveTo(i*100,600);X.lineTo(i*100,H);X.stroke()}
 const out=eio(lin(T,ind-.15,ind+.25));[[SCN[16]+.05,0],[wtn(16,'menuer')-.25,1],[me+.05,2]].forEach(([t0,kd],i)=>{const k=pop(T,t0,.3);if(k<=0)return;const x=[260,540,820][i]+(i-1)*600*out,y=1240-500*out*(i===1?1:0);plate(x,y,1.05*k,kd);X.save();X.fillStyle=GOLD;X.font='56px Anton';X.textAlign='center';X.globalAlpha=1-out;X.fillText(String(i+1),x,y+200);X.restore()});
 if(out>0){const p=lin(T,ind,by+.4);X.save();X.globalAlpha=out;X.strokeStyle=GOLD;X.lineWidth=8;X.setLineDash([22,14]);X.beginPath();let pts=[];for(let i=0;i<CITIES.length-1;i++){const [a,b]=[CITIES[i],CITIES[i+1]];for(let k=0;k<=20;k++){const u=k/20;pts.push([lerp(a[0],b[0],u),lerp(a[1],b[1],u)-Math.sin(PI*u)*80])}}
  const n=Math.floor(p*pts.length);pts.slice(0,n).forEach(([x,y],i)=>i?X.lineTo(x,y):X.moveTo(x,y));X.stroke();X.setLineDash([]);
  CITIES.forEach(([x,y,nm],i)=>{const k=pop(T,ind+i*.18,.25);if(k<=0)return;circ(x,y,16*k,GOLD);circ(x,y,7*k,NAVY);X.fillStyle='#ffffff';X.font='38px Anton';X.textAlign='center';X.fillText(nm,x,y-34)});
  const h=pts[Math.max(0,n-1)];if(h)limo(h[0],h[1]+20,.16,T,{night:0,lights:0});X.restore()}}
// ================= 17: glasset fyldt med enzymer — længe siden jeg har set dyner =================
function molecule(x,y,s,rot,a){X.save();X.translate(x,y);X.rotate(rot);X.scale(s,s);X.globalAlpha*=a;X.strokeStyle=GOLD;X.lineWidth=5;const hex=(cx,cy)=>{X.beginPath();for(let i=0;i<6;i++){const an=i/6*TAU;X.lineTo(cx+Math.cos(an)*30,cy+Math.sin(an)*30)}X.closePath();X.stroke()};
 hex(0,0);hex(52,30);X.beginPath();X.moveTo(26,15);X.lineTo(26,15);X.moveTo(-30,0);X.lineTo(-60,-20);X.stroke();circ(-64,-22,9,'#ffffff');circ(82,30,8,'#ffffff');X.restore()}
function bed(x,y,s,T,dust){X.save();X.translate(x,y);X.scale(s,s);rect(-260,-40,26,200,'#6b4a2a');rect(234,-120,26,280,'#6b4a2a');pcut(1);rr2(-250,-20,500,90,16,'#f0f4fb');rr2(-240,-110,140,90,40,'#ffffff');
 X.fillStyle='#dfe8f8';X.beginPath();X.moveTo(-110,-30);X.bezierCurveTo(-60,-110,180,-100,250,-30);X.lineTo(250,40);X.lineTo(-110,40);X.closePath();X.fill();pcut(0);
 X.strokeStyle='rgba(255,255,255,.75)';X.lineWidth=2;X.save();X.translate(234,-120);for(let i=0;i<6;i++){X.beginPath();X.moveTo(0,0);X.lineTo(-90*Math.cos(i*.28),90*Math.sin(i*.28)+0);X.stroke()}for(let r=20;r<=80;r+=20){X.beginPath();for(let i=0;i<6;i++)X.lineTo(-r*Math.cos(i*.28),r*Math.sin(i*.28));X.stroke()}X.restore();
 X.fillStyle='rgba(160,140,110,.25)';X.fillRect(-250,-36,500,8);if(dust>0){const r=R(3);for(let i=0;i<18;i++)circ(-200+r()*420,-60-dust*80*r(),6+r()*10,`rgba(220,210,190,${.6*(1-dust)})`)}X.restore()}
function s17(t,T){const fy=wtn(17,'fyldt'),en=wtn(17,'enzymer'),la=wtn(17,'længe'),dy=wtn(17,'dyner');vgrad([[0,'#081341'],[1,'#22398c']]);bokeh(T,3,10,['90,160,255','244,196,81'],.7);
 const pan=eio(lin(T,la-.2,la+.25));X.save();X.translate(-1000*pan,0);
 const gx=540,gy=1240,lvl=ease(T,SCN[17],fy-SCN[17]+.35);X.save();X.beginPath();X.moveTo(gx-150,gy-340);X.lineTo(gx+150,gy-340);X.lineTo(gx+125,gy+330);X.lineTo(gx-125,gy+330);X.closePath();X.save();X.clip();
 const top=gy+330-660*lvl;const g=X.createLinearGradient(0,top,0,gy+330);g.addColorStop(0,'#7fe0ff');g.addColorStop(1,'#1f6fe0');X.fillStyle=g;X.fillRect(gx-160,top,320,700);glow(gx,gy,300,'#8fe8ff',.4*lvl);
 const ek=ease(T,en-.15,.4);for(let i=0;i<7;i++){const r=R(i+50),my=gy+300-((r()*600+T*90)%600);if(my>top+20)molecule(gx-90+r()*180,my,.55+r()*.3,T*(r()-.5)*2,ek)}
 X.restore();X.strokeStyle='rgba(230,246,255,.9)';X.lineWidth=7;X.stroke();X.fillStyle='rgba(255,255,255,.25)';X.fillRect(gx-120,gy-320,16,620);X.restore();
 bed(1540,1380,1.6,T,lin(T,dy,dy+.8));X.restore();if(T>=dy){X.save();X.translate(560+300,1020);const k=pop(T,dy,.3);X.scale(k,k);X.fillStyle=GOLD;X.font='120px Anton';X.textAlign='center';X.fillText('Z',0,0);X.strokeStyle='#d8262e';X.lineWidth=14;X.beginPath();X.moveTo(-70,-110);X.lineTo(70,20);X.stroke();X.restore()}}
// ================= 18: ser så mange ting — ser syner (kalejdoskop) =================
function eye(x,y,s,T,look){X.save();X.translate(x,y);X.scale(s,s);pcut(1,{b:14,x:0,y:14});X.fillStyle='#f6f2ea';X.beginPath();X.moveTo(-360,0);X.quadraticCurveTo(0,-300,360,0);X.quadraticCurveTo(0,300,-360,0);X.fill();pcut(0);
 X.save();X.beginPath();X.moveTo(-360,0);X.quadraticCurveTo(0,-300,360,0);X.quadraticCurveTo(0,300,-360,0);X.clip();const ix=look*60;const g=X.createRadialGradient(ix,0,20,ix,0,170);g.addColorStop(0,'#9fdcff');g.addColorStop(.6,'#2a63d0');g.addColorStop(1,'#0b1e66');circ(ix,0,170,g);circ(ix,0,72,'#050a20');
 X.save();X.beginPath();X.arc(ix,0,165,0,TAU);X.clip();planet(ix-70,-60,30,{ring:1});diamond(ix+70,-50,.22,0,{spark:0});X.restore();circ(ix-50,-60,24,'rgba(255,255,255,.85)');X.restore();
 X.strokeStyle=NAVY;X.lineWidth=12;X.beginPath();X.moveTo(-370,0);X.quadraticCurveTo(0,-310,370,0);X.stroke();X.restore()}
function kaleido(T,a){if(a<=0)return;X.save();X.translate(540,1000);X.scale(.78,.78);X.rotate(T*.6);X.globalAlpha=a;for(let k=0;k<8;k++){X.save();X.rotate(k*PI/4);if(k%2)X.scale(1,-1);
  planet(260,60,46,{ring:k%3===0});diamond(470,-40,.32,.3,{spark:0});coupe(160,-150,.45,.7,{liq:'#ffb03a',T});cardBack(640,120,.7,.6);sparkle(380,140,40,1,T);X.restore()}X.restore()}
function s18(t,T){const ti=wtn(18,'ting'),sy=wtn(18,'syner');const kk=ease(T,sy-.15,.4);vgrad([[0,'#071034'],[1,mixH('#1d3d9e','#3a1f7a',kk)]]);stars(T,80,61,.8);
 X.save();X.globalAlpha=1-kk*.85;const things=lin(T,ti-.3,ti+.2);eye(540,1020,1.15,T,Math.sin(T*2.2)*.6);
 if(things>0){for(let i=0;i<6;i++){const a=TAU*i/6+TAU*2*T/TOTAL*3,x=540+Math.cos(a)*470*things,y=1020+Math.sin(a)*300*things;[()=>planet(x,y,44,{ring:1}),()=>diamond(x,y,.3,0,{spark:0}),()=>limo(x,y+30,.13,T,{night:0,lights:0}),()=>coupe(x,y,.4,.7,{liq:'#ffb03a',T}),()=>cardBack(x,y,.6,a),()=>moonC(x,y,30)][i]()}}X.restore();
 kaleido(T,kk)}
// ================= 19: hold mig nede — hvis jeg flyver (op i den blå himmel = frame 0) =================
function suitMan(x,y,s,o={}){X.save();X.translate(x,y);X.scale(s,s);const c='#0a1238';X.fillStyle=c;const lg=o.legs||0;
 X.save();X.translate(-30,-120);X.rotate(lg*.25);rr2(-28,0,52,230,24,c);rr2(-44,226,70,26,12,'#05081a');X.restore();X.save();X.translate(32,-120);X.rotate(-lg*.35);rr2(-26,0,52,230,24,c);rr2(-26,226,70,26,12,'#05081a');X.restore();
 pcut(1);rr2(-62,-360,124,250,40,c);pcut(0);poly([[-14,-360],[14,-360],[0,-290]],'#eef2fb');poly([[-4,-352],[4,-352],[6,-300],[0,-290],[-6,-300]],GOLD);
 if(!o.noL){X.save();X.translate(-50,-330);X.rotate(o.armL??-.2);rr2(-22,0,44,190,22,c);circ(0,200,22,SKIN);X.restore()}
 X.save();X.translate(52,-330);X.rotate(o.armR??.2);rr2(-22,0,44,190,22,c);circ(0,200,22,SKIN);X.restore();
 circ(0,-420,56,c);X.strokeStyle=GOLD;X.lineWidth=5;X.beginPath();X.arc(0,-420,58,PI*1.2,PI*1.9);X.stroke();X.restore()}
function limb(a,b,w,col){X.strokeStyle=col;X.lineWidth=w;X.lineCap='round';X.beginPath();X.moveTo(a[0],a[1]);X.quadraticCurveTo((a[0]+b[0])/2,Math.max(a[1],b[1])+20,b[0],b[1]);X.stroke();X.lineCap='butt'}
function s19(t,T){const ho=wtn(19,'holde'),ne=wtn(19,'ned'),fl=wtn(19,'flyver');const pan=1920*eio(lin(T,fl-.08,TOTAL-.1)),G=1250;// handlingen ligger over CTA'en (y 700–1250)
 X.save();X.translate(0,pan);X.save();X.translate(0,-1920);daySky(T);X.restore();
 vgrad([[0,'#c4e4ff'],[.5,'#ffd9c0'],[.8,'#ffb59a'],[1,'#ff9f86']],0,G);sun(250,G-14,54,.85);rect(-120,G,W+240,1000,'#e8d6b0');X.fillStyle='rgba(120,100,80,.25)';X.fillRect(-120,G,W+240,22);
 cloudLayer(T,77,3,560,900,.45,.7,1,'#fff3ea','rgba(255,150,120,.25)');
 const S=.9,my0=G-136*S,lift=ease(T,ho-.2,.45)*150,fk=eio(lin(T,fl-.02,TOTAL-.32)),sy=lerp(my0-lift,-900,fk),my=sy-pan;
 const grab=ease(T,ne-.22,.22),rel=ease(T,fl-.06,.12),hs=.86,hy=G-262*hs;
 X.fillStyle=`rgba(60,40,30,${.3*(1-fk)})`;X.beginPath();X.ellipse(880,G+8,70*(1-Math.min(1,lift/300)),12,0,0,TAU);X.fill();
 X.fillStyle='rgba(60,40,30,.3)';X.beginPath();X.ellipse(600,G+8,110,14,0,0,TAU);X.fill();
 const shH=[600+52*hs,hy+16],shM=[880-50*S,my-326*S];const meet=[lerp(760,745,grab),lerp(shH[1]-150,(shH[1]+shM[1])/2+20,.6)];
 const hH=[lerp(meet[0],shH[0]+40,rel),lerp(meet[1],shH[1]-210,rel)];
 person(600,hy,hs,'#0a1238',{hair:1,rim:'#ffd2b8'});limb(shH,hH,38,'#0a1238');circ(hH[0],hH[1],20,SKIN);
 if(rel<1)limb(shM,[lerp(meet[0]+8,shM[0]-30,rel),lerp(meet[1]-8,shM[1]-220,rel)],36,'#0a1238');
 suitMan(880,my,S,{noL:rel<.5,armL:-PI*.95,armR:lerp(.25,-PI*.9,rel),legs:lerp(.12,.55,ease(T,ho,.3))*(1-rel*.5)});
 if(rel<.6)circ(meet[0]+8,meet[1]-8,20,SKIN);
 X.restore()}
function SHAKES(){return[[wtn(0,'hundred'),4],[wtn(0,'klar'),5],[wtn(1,'højt'),5],[wtn(1,'tæt'),7],[wtn(2,'limousine'),10],[wtn(2,'røg'),3],[wtn(2,'natten'),4],[wtn(3,'blå'),4],[wtn(3,'planeter'),5],[wtn(3,'diamanter'),6],[wtn(3,'ja'),4],
 [wtn(4,'mission'),9],[wtn(5,'dig'),4],[wtn(5,'nogen'),5],[wtn(6,'drinks'),6],[wtn(6,'passion'),5],[wtn(7,'hovedet'),4],[wtn(7,'solen'),6],[wtn(7,'ja'),5],[wtn(8,'indre'),5],[wtn(8,'by'),6],[wtn(9,'klippet'),4],[wtn(9,'splinternyt'),6],
 [wtn(10,'syn'),5],[wtn(10,'lyn'),13],[wtn(11,'håret'),3],[wtn(11,'bellevue'),7],[wtn(12,'drink'),4],[wtn(12,'til'),5],[wtn(13,'rart'),3],[wtn(13,'lidt'),4],[wtn(14,'senere'),6],[wtn(14,'sene'),4],[wtn(15,'sid'),3],[wtn(15,'evigt'),6],
 [wtn(16,'menuer'),4],[wtn(16,'byer'),4],[wtn(17,'enzymer'),4],[wtn(17,'dyner'),5],[wtn(18,'ting'),4],[wtn(18,'syner'),8],[wtn(19,'ned'),5],[wtn(19,'flyver'),6]]}
