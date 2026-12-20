// TATOVERING – motiver: don, vinger, lyn, pistol, BRØDRE/KRIG (ryg) og sol, skyline, hjerte, øje, bogstaver, måne (forside).
// ---------- L4: don med hat og cigar ----------
function artDon(o){
 // jakke, krave og slips
 const jak=CR([[-250,330],[-200,230],[-110,190],[-40,250],[0,330]],0)+'L0 330Z',jak2=CR([[250,330],[200,230],[110,190],[40,250],[0,330]],0)+'L0 330Z';
 FG(jak,lg(-250,200,0,330,[[0,.55],[1,.9]]));FG(jak2,lg(250,200,0,330,[[0,.75],[1,.95]]));DOT(PL([[-260,240],[260,240],[260,340],[-260,340]],1),500,1.3,.7,8);
 const kr=PL([[-70,175],[0,250],[70,175],[44,160],[0,205],[-44,160]],1);F(kr,.05);L(kr,3.5);const tie=PL([[-16,214],[16,214],[24,330],[0,345],[-24,330]],1);F(tie,.9);L(tie,3);
 L(jak,4.5);L(jak2,4.5);
 // ansigt
 const face=CR([[-108,-70],[-116,20],[-92,104],[-44,160],[0,170],[44,160],[92,104],[116,20],[108,-70]],0);FG(face+'Z',lg(-120,0,120,0,[[0,.06],[.55,.16],[1,.62]]));
 FG(face+'Z',lg(0,-80,0,30,[[0,.92],[.55,.5],[1,0]]));L(face,4.5);
 for(const s of[-1,1]){const er=CR([[s*112,-20],[s*134,-10],[s*134,30],[s*114,46]],0);L(er,3);F(er+'Z',.3)}
 L(CR([[-6,-18],[-14,46],[-2,66],[16,62]],0),3);F(CR([[2,-10],[16,40],[18,62],[0,66]],1),.3);
 const mu=CR([[-46,92],[-20,80],[0,86],[20,80],[46,92],[30,100],[0,96],[-30,100]],1);F(mu,.88);L(mu,2.5);
 L(QS(-34,118,0,124,30,116),3);L(QS(-50,150,0,176,50,150),2);
 HI(OV(-42,-24,5,2.5),.75);HI(OV(40,-24,5,2.5),.55);
 // cigar + glød + røg
 const cg=PL([[22,112],[138,128],[136,148],[20,128]],1);FG(cg,lg(0,112,0,148,[[0,.35],[1,.8]]));L(cg,3);L(SEG(50,116,48,132),2);const tip=PL([[136,128],[150,130],[148,150],[134,148]],1);RF(tip,.9);L(tip,2.5);
 if(MODE==='l'&&LDONE){for(let i=0;i<3;i++){const ph=o.t*1.6+i*2.1,pts=[];for(let k=0;k<7;k++){const u=k/6;pts.push([152+u*40+Math.sin(ph+u*5)*18*u,136-u*230-((o.t*40+i*60)%60)])}S(CR(pts,0),2.5,INK,.55-.12*i)}}
 // hat
 const crown=CR([[-142,-92],[-150,-196],[-96,-246],[-30,-236],[0,-222],[30,-236],[96,-246],[150,-196],[142,-92]],0)+'Z';FG(crown,lg(-150,0,150,0,[[0,.55],[.35,.35],[1,.95]]));L(crown,5);
 const band=PL([[-144,-128],[144,-128],[142,-92],[-142,-92]],1);F(band,1);L(band,3);
 const brim=CR([[-240,-74],[-150,-104],[0,-100],[150,-104],[240,-74],[210,-50],[100,-46],[0,-40],[-100,-46],[-210,-50]],1);FG(brim,lg(0,-104,0,-40,[[0,.6],[1,.95]]));L(brim,5);
 L(QS(-20,-236,0,-190,20,-236),3);HI(CR([[-120,-180],[-100,-226],[-60,-236]],0),.0);HIL(CR([[-126,-170],[-104,-220],[-64,-234]],0),5,.5);HIL(QS(-200,-80,-100,-96,-20,-92),4,.45);
 // rose i reverset (rød, når navnet synges)
 G.save();G.translate(-150,250);const ro=OV(0,0,30);if(o.t>=16.45){RF(ro,eo(cl((o.t-16.45)/.15)))}L(ro,3);L(CR([[-16,-6],[0,-18],[16,-4],[4,12],[-10,2]],1),2);L(QS(0,30,-10,70,-30,90),3);G.restore()}
// ---------- vinger ----------
const FEA=(b,p,w)=>{const dx=p[0]-b[0],dy=p[1]-b[1],l=Math.hypot(dx,dy),nx=-dy/l,ny=dx/l,m=[b[0]+dx*.55,b[1]+dy*.55];
 return CR([[b[0]+nx*w*.35,b[1]+ny*w*.35],[m[0]+nx*w,m[1]+ny*w],[p[0]+nx*w*.18,p[1]+ny*w*.18],p,[p[0]-nx*w*.18,p[1]-ny*w*.18],[m[0]-nx*w*.9,m[1]-ny*w*.9],[b[0]-nx*w*.35,b[1]-ny*w*.35]],1)};
function wingHalf(){const bone=u=>[480*u,-210*Math.sin(u*PI*.62)-30*u];
 const rows=[[11,.1,1,300,440,74,.62],[8,.05,.93,150,210,64,.34]];
 rows.forEach(([n,u0,u1,l0,l1,w,sh],ri)=>{for(let i=0;i<n;i++){const u=u0+(u1-u0)*i/(n-1),b=bone(u),ang=lerp(PI*.5,-PI*.06,Math.pow(u,.9))+(ri?.08:0),l=lerp(l0,l1,u),p=[b[0]+Math.cos(ang)*l,b[1]+Math.sin(ang)*l],d=FEA(b,p,w*(ri?1:.9));
  FG(d,lg(b[0],b[1],p[0],p[1],[[0,sh+.3],[.55,sh],[1,sh*.35]]));L(d,ri?3:3.8);if(ri<2)L(SEG(b[0],b[1],lerp(b[0],p[0],.86),lerp(b[1],p[1],.86)),1.6);if(ri===0)HIL(SEG(lerp(b[0],p[0],.3),lerp(b[1],p[1],.3),lerp(b[0],p[0],.8),lerp(b[1],p[1],.8)),2.5,.35)}});
 const top=CR([[0,0],[120,-110],[280,-180],[480,-190]],0);L(top,6);HIL(CR([[30,-24],[130,-120],[280,-188]],0),4,.45)}
function artVinger(o){const op=eo(cl((o.t-17.98)/.48)),fl=Math.sin(o.t*2.3)*.035*op;for(const s of[-1,1]){G.save();G.translate(s*190,-20);G.scale(s,1);G.rotate(lerp(.45,0,op)+fl);G.scale(lerp(.3,1,op),lerp(.3,1,op));wingHalf();G.restore()}}
// ---------- L5: lyn, pistol, kuglehul ----------
function artLyn(o){G.save();G.translate(-10,-250);SMOKE(220,110,.5,13,8);G.restore();const b=PL([[-60,-230],[40,-230],[0,-80],[70,-80],[-40,170],[-10,10],[-80,10]],1);RF(b,.95);FG(b,lg(-60,-230,40,170,[[0,.0],[1,.35]]));L(b,5);HIL(PL([[-40,-216],[20,-216],[-12,-90]],0),4,.6);
 if(MODE==='l'&&o.t>=20.75&&o.t<21.6){const R=rng(Math.round(o.t*30)),pts=[[-40,170]];const tg=[-180,370];for(let i=1;i<=6;i++){const u=i/6;pts.push([lerp(-40,tg[0],u)+(i<6?(R()-.5)*60:0),lerp(170,tg[1],u)])}G.save();G.globalAlpha*=cl(1-(o.t-20.82)/.7)+.3;G.lineWidth=6;G.strokeStyle=RED;G.stroke(new Path2D(PL(pts)));G.lineWidth=2;G.strokeStyle=INK;G.stroke(new Path2D(PL(pts)));G.restore()}
 if(MODE==='h'&&o.t>=20.8&&o.t<21.3){HI(OV(-40,170,60*(1-(o.t-20.8)/.5)+10),.7*(1-(o.t-20.8)/.5),1)}}
function pistolArt(o){const rc=o.t>=21.22?Math.exp(-(o.t-21.22)*9)*Math.sin(Math.min(PI,(o.t-21.22)*18)):0;G.save();G.translate(150,60);G.rotate(-rc*.22);G.translate(-150,-60);
 const grip=PL([[60,30],[150,30],[196,238],[104,250]],1);FG(grip,lg(60,0,200,0,[[0,.7],[1,.95]]));DOT(grip,380,1.4,.85,4);L(grip,4);L(PL([[100,236],[198,226],[202,250],[104,262]],1),3);
 const frame=PL([[-150,22],[150,22],[150,48],[40,52],[-150,44]],1);FG(frame,lg(0,22,0,52,[[0,.5],[1,.8]]));L(frame,4);
 const tg=CR([[-24,50],[-30,92],[20,104],[56,52]],0);L(tg,4);L(CR([[6,52],[2,78],[14,86]],0),3.5);
 G.save();G.translate(rc*-26,0);const sl=PL([[-210,-30],[160,-30],[166,24],[-210,24]],1);FG(sl,lg(0,-30,0,24,[[0,.25],[.3,.12],[1,.75]]));L(sl,4.5);
 for(let x=96;x<152;x+=9)L(SEG(x,-26,x,18),2);L(RC(-40,-24,70,20),2.5);F(RC(-40,-24,70,20),.6);L(PL([[-206,-30],[-200,-40],[-188,-30]],0),3);L(PL([[146,-30],[150,-42],[160,-30]],0),3);L(OV(-210,-4,6),2.5);
 HIL(SEG(-196,-20,150,-20),3,.55);G.restore();G.restore()}
function artPistol(o){pistolArt(o);if(o.t>=21.2&&o.t<21.62){const k=cl(1-(o.t-21.22)/.4),R=rng(Math.round(o.t*30)+3),pts=[];for(let i=0;i<18;i++){const a=PI+(i/18-.5)*2.2,r=(i%2?80:170+R()*90)*(.55+.45*k);pts.push([-226+Math.cos(a)*r,-4+Math.sin(a)*r*.75])}
  SF(PL(pts,1),RED,k);if(MODE==='l'){G.save();G.globalAlpha*=k;G.lineWidth=4;G.strokeStyle=INK;G.stroke(new Path2D(PL(pts,1)));G.restore()}if(MODE==='h')HI(OV(-240,-4,34*k+8),.7*k,1)}}
function artHul(o){// kuglen rammer vingen: hul + revnede fjer + sporlinje tilbage til pistolen
 const d=OV(0,0,26);F(d,1);L(d,3);for(let i=0;i<9;i++){const a=i/9*TAU+.3,r=26;L(SEG(Math.cos(a)*r,Math.sin(a)*r,Math.cos(a)*(r+24+(i%3)*10),Math.sin(a)*(r+24+(i%3)*10)),2.4)}RF(OV(0,0,16),.0);
 if(MODE==='l'&&o.k<.5){G.save();G.globalAlpha*=1-o.k/.5;G.setLineDash([14,12]);G.lineWidth=5;G.strokeStyle=RED;G.beginPath();G.moveTo(0,0);G.lineTo(o.p.tx,o.p.ty);G.stroke();G.setLineDash([]);G.restore()}
 // fjer der daler ned (levende)
 if(MODE==='f'){const R=rng(17);for(let i=0;i<6;i++){const k=o.k-i*.06;if(k<0)continue;const x=(R()-.5)*160+Math.sin(k*2.6+i)*50,y=k*(90+R()*60)+20,rot=Math.sin(k*3+i)*.9+R();G.save();G.translate(x,y);G.rotate(rot);G.fillStyle=ia(.55);G.fill(PD(FEA([0,0],[0,70],18)).p);G.lineWidth=2;G.strokeStyle=INK;G.stroke(PD(FEA([0,0],[0,70],18)).p);G.restore()}}}
function art9mm(o){banner(300,80,{tail:56,dip:10});LT('9MM',0,22,62,'GG',{ls:4,red:1})}
// ---------- L6: BRØDRE, KRIG, penge, sirene ----------
function handArt(s){// underarm med manchet + hånd (s=1 fra venstre)
 const arm=PL([[-330,-34],[-90,-30],[-90,40],[-330,46]],1),cuff=PL([[-110,-40],[-80,-40],[-80,48],[-110,48]],1);FG(arm,lg(0,-34,0,46,[[0,.12],[1,.55]]));F(cuff,.85);L(arm,4);L(cuff,3);
 const hd=CR([[-84,-34],[-30,-48],[20,-30],[40,0],[20,34],[-40,44],[-84,40]],1);FG(hd,lg(0,-48,0,44,[[0,.1],[1,.45]]));L(hd,4);for(let i=0;i<3;i++)L(QS(-30+i*18,-40,-20+i*18,0,-34+i*18,40),2)}
function artBrodre(o){const tr=o.t>=24.3?eo(cl((o.t-24.3)/.4)):0;
 for(const s of[-1,1]){G.save();G.translate(s*tr*50,tr*30);G.rotate(s*tr*.18);G.scale(s,1);handArt(s);G.restore()}
 for(const s of[-1,1]){G.save();G.translate(s*tr*70,-140+tr*60);G.rotate(s*tr*.35);G.beginPath();G.rect(s<0?-600:0,-400,600,800);G.clip();banner(540,100,{tail:70});LT('BRØDRE',0,22,70,'GG',{ls:4});G.restore()}
 if(tr>0&&MODE==='l'){G.save();G.translate(0,-140);G.lineWidth=3;G.strokeStyle=INK;G.globalAlpha*=tr;G.stroke(new Path2D(PL([[0,-60],[-12,-30],[10,-6],[-8,20],[6,50]])));G.restore()}}
function macheteArt(){const bl=CR([[0,-16],[200,-22],[330,-30],[400,-6],[380,26],[200,22],[0,18]],1);FG(bl,lg(0,-26,0,26,[[0,.05],[.4,.12],[1,.5]]));L(bl,4);HIL(CR([[20,-10],[200,-14],[330,-20],[380,-6]],0),3,.6);
 const h=PL([[-150,-20],[-6,-22],[-6,22],[-150,20]],1);F(h,.92);L(h,4);for(const x of[-110,-60])L(OV(x,0,6),2);L(SEG(0,-30,0,30),6)}
function artKrig(o){SMOKE(330,230,.3,15);for(const s of[-1,1]){G.save();G.rotate(s*.62);G.translate(-130,0);G.scale(1,s);macheteArt();G.restore()}
 G.save();G.translate(0,-10);G.rotate(-PI/2);G.scale(.7,.7);pistolArt({t:0});G.restore();LT('KRIG',0,170,120,'GG',{ls:6,red:1,ol:10})}
function billArt(n){const b=RC(-130,-62,260,124);FG(b,lg(-130,0,130,0,[[0,.12],[1,.3]]));L(b,3.5);L(RC(-118,-50,236,100),1.8);L(OV(0,0,36,42),2.5);DOT(OV(0,0,36,42),120,1.2,.6,n);LT('1000',-80,-22,28,'GG');LT('1000',84,44,28,'GG')}
function artPara(o){for(let i=0;i<3;i++){G.save();G.translate(0,90);G.rotate((i-1)*.32);G.translate(0,-120);billArt(i+3);G.restore()}}
function artSirene(o){const base=RC(-90,30,180,40),dome=ARC(0,30,74,PI,TAU,96)+'Z';F(base,.85);L(base,4);RF(dome,.95);FG(dome,lg(-74,0,74,0,[[0,.0],[1,.45]]));L(dome,4.5);HIL(ARC(0,30,50,PI*1.15,PI*1.45,70),6,.7);
 const rot=o.q>=1?o.t*2.2:0;G.save();G.translate(0,-20);G.rotate(rot);for(let i=0;i<10;i++){G.save();G.rotate(i*TAU/10);L(SEG(0,-120,0,-170),4,i%2?INK:RED);G.restore()}G.restore()}
// ---------- forside ----------
function artSol(o){const rot=o.q>=1?(o.t-30.2)*.25:0;G.save();G.rotate(rot);for(let i=0;i<16;i++){G.save();G.rotate(i*TAU/16);const l=i%2?165:235,d=PL([[-24,-96],[0,-l],[24,-96]],1);FG(d,lg(0,-96,0,-l,[[0,.55],[1,.1]]));L(d,3.5);G.restore()}G.restore();
 const c=OV(0,0,96);FG(c,rg(-30,-30,10,100,[[0,.04],[1,.4]]));L(c,5);L(OV(0,0,70),2.5);DOT(OV(0,0,70),500,1.2,.6,12,(x,y)=>Math.hypot(x,y)/70);
 for(let i=0;i<12;i++){G.save();G.rotate(i*TAU/12);L(QS(0,-18,16,-44,0,-68),2);G.restore()}RF(OV(0,0,16));L(OV(0,0,16),2.5);
 if(MODE==='h'&&o.t>=30.15&&o.t<31){const k=1-(o.t-30.15)/.85;HI(OV(0,0,110+k*60),.32*k,1)}}
function artSkyline(o){G.save();G.translate(0,-120);SMOKE(560,170,.22,17,12);G.restore();const B=[[-520,150,0],[-440,230,1],[-350,180,0],[-270,300,2],[-180,210,0],[-90,250,1],[0,360,3],[90,240,0],[170,290,1],[260,200,0],[340,270,2],[430,180,0],[500,140,1]];
 L(SEG(-560,60,560,60),4);
 B.forEach(([x,h,ty],i)=>{const w=ty===3?92:70,d=RC(x-w/2,60-h,w,h);FG(d,lg(x-w/2,0,x+w/2,0,[[0,.18],[1,.62]]));L(d,3.5);
  for(let y=60-h+16;y<40;y+=26)for(const xx of[x-w/2+12,x+6])F(RC(xx,y,12,14),((i+y)%3)?.85:.15);
  if(ty===2)L(SEG(x,60-h,x,60-h-60),3);if(ty===1)L(PL([[x-w/2,60-h],[x,60-h-30],[x+w/2,60-h]],0),3)});
 // kran
 L(SEG(-610,60,-610,-260),4);L(SEG(-650,-250,-470,-250),4);L(SEG(-600,-250,-610,-200),2);L(SEG(-500,-250,-500,-150),2);
 // krone på toppen af det højeste tårn
 if(o.t>=32.6){const k=bk(cl((o.t-32.6)/.25));G.save();G.translate(0,-330);G.scale(k*.55,k*.55);G.translate(0,-20);if(MODE!=='m')crownArtDyn();G.restore()}}
function crownArtDyn(){const d=PL([[-60,20],[-70,-40],[-35,-8],[0,-58],[35,-8],[70,-40],[60,20]],1);FG(d,lg(0,-58,0,20,[[0,.15],[1,.75]]));if(MODE==='l'&&LDONE){G.lineWidth=4;G.strokeStyle=INK;G.stroke(PD(d).p)}for(const x of[-70,0,70]){RF(OV(x,(x?-40:-58)-9,8))}HI(PL([[-50,12],[-56,-18],[-44,-6]],1),.6)}
function artHer(o){G.save();G.scale(.42,.42);blockArt(220,320,{cols:4,rows:6});G.restore();
 const ar=CR([[260,-250],[200,-200],[150,-150],[110,-100]],0);L(ar,5);const hd=PL([[96,-130],[104,-84],[146,-104]],1);F(hd,1);L(hd,3);LT('HER',290,-240,80,'GG',{ls:4,red:1,ol:6})}
function heartPath(w,h){return `M0 ${f1(h*.45)}C${f1(-w*.9)} ${f1(-h*.1)} ${f1(-w*.55)} ${f1(-h*.72)} 0 ${f1(-h*.32)}C${f1(w*.55)} ${f1(-h*.72)} ${f1(w*.9)} ${f1(-h*.1)} 0 ${f1(h*.45)}Z`}
function artHjerte(o){const ph=(((o.t-BOFF)%BEAT)+BEAT)%BEAT,beat=o.q>=1?1+.07*Math.exp(-ph*9):1;
 SMOKE(250,250,.2,19);for(let i=0;i<14;i++){G.save();G.rotate(i*TAU/14);L(SEG(0,-190,0,-240+(i%2)*26),3);G.restore()}
 G.save();G.scale(beat,beat);
 // flamme
 const fl=CR([[-56,-118],[-84,-170],[-62,-196],[-58,-232],[-30,-210],[-12,-288],[14,-226],[38,-262],[52,-206],[78,-176],[56,-118]],1);FG(fl,lg(0,-288,0,-118,[[0,.05],[.5,.3,1],[1,.85,1]]));L(fl,4);L(CR([[-24,-128],[-34,-176],[-10,-214],[10,-176],[22,-128]],0),2.5);HIL(CR([[-16,-140],[-14,-180],[2,-200]],0),3,.5);
 const h=heartPath(230,300);FG(h,rg(-50,-40,10,200,[[0,.55,1],[1,1,1]]));FG(h,lg(-150,0,150,0,[[0,0],[1,.45]]));L(h,6);HIL(CR([[-110,-60],[-92,-96],[-60,-110]],0),7,.7);HI(OV(-80,-30,14,8),.5);
 // tornekrans
 const th=CR([[-150,-10],[-60,30],[60,-10],[150,30]],0);L(th,5);for(let i=0;i<7;i++){const x=-130+i*44,y=i%2?20:2;L(SEG(x,y,x+(i%2?10:-10),y+(i%2?-26:24)),3)}
 L(CR([[-150,30],[-60,-6],[60,34],[150,-4]],0),4);G.restore()}
function eyeArt(o){SMOKE(260,170,.22,21);const op=o.t<39.05?.06:eo(cl((o.t-39.05)/.3)),look=o.t>=39.95&&o.t<40.7?Math.sin(cl((o.t-39.95)/.75)*PI)*-1:0;
 G.save();G.scale(1,lerp(.08,1,op));const lid=CR([[-200,0],[-100,-90],[40,-100],[200,0],[90,70],[-80,72]],1);FG(lid,lg(0,-100,0,72,[[0,.18],[1,.05]]));
 G.save();G.clip(PD(lid).p);G.translate(look*70,0);const ir=OV(0,-6,62);FG(ir,rg(0,-6,8,62,[[0,.2],[1,.7]]));for(let i=0;i<24;i++){G.save();G.translate(0,-6);G.rotate(i*TAU/24);L(SEG(0,-26,0,-58),1.4);G.restore()}L(ir,3);F(OV(0,-6,26),1);HI(OV(-18,-24,10,7),.9);G.restore();
 L(lid,5);L(CR([[-200,0],[-100,-98],[40,-108],[200,0]],0),3);for(let i=0;i<9;i++){const u=.12+i*.09,x=lerp(-160,170,u),y=-Math.sin(u*PI)*104;L(QS(x,y,x+10,y-30,x+22,y-46),2.6)}
 L(CR([[-220,-150],[-80,-176],[80,-170],[220,-130]],0),6);G.restore()}
function artOje(o){eyeArt(o)}
function artBlokken(o){LT('BLOKKEN',36,30,96,'GG',{ls:6,ol:4});G.save();G.translate(-250,40);G.scale(.24,.24);blockArt(220,320,{cols:4,rows:6});G.restore();L(CR([[-170,62],[-40,74],[120,62],[250,72]],0),4,RED)}
function artAEI(o){LTA('Alt eller Intet',0,1150,1180,160,'PO',{ls:3,ol:6});L(CR([[-520,90],[-300,140],[0,120],[300,140],[520,90]],0),5);for(const s of[-1,1]){const st=PL([[0,-28],[8,-8],[28,0],[8,8],[0,28],[-8,8],[-28,0],[-8,-8]].map(([a,b])=>[s*560+a,40+b]),1);RF(st);L(st,3)}}
function artSG(o){banner(720,104,{tail:84});LT('SLEIMAN × GILLI',0,22,64,'GG',{ls:3})}
function noteArt(k){const h=OV(0,0,20,14);G.save();G.rotate(-.35);F(h,1);G.restore();L(SEG(18,-4,18,-110),5);if(k%2)L(QS(18,-110,50,-90,44,-56),5);else{L(SEG(18,-110,76,-124),7);L(SEG(76,-124,76,-18),5);G.save();G.translate(58,-14);G.rotate(-.35);F(OV(0,0,20,14),1);G.restore()}}
function artNoder(o){const LA=[48.96,49.28,49.6,49.92,50.24,50.56,50.88,51.2];LA.forEach((t0,k)=>{if(o.t<t0)return;const a=o.t-t0,pop=bk(cl(a/.2));G.save();G.translate(-260+k*20+Math.sin(a*1.7+k)*30,-60-k*95-a*22);G.scale(pop*.9,pop*.9);
 if(MODE==='f'){const h=OV(0,0,20,14);G.save();G.rotate(-.35);G.fillStyle=k%3===1?RED:INK;G.fill(PD(h).p);G.restore();G.lineWidth=5;G.strokeStyle=INK;G.beginPath();G.moveTo(18,-4);G.lineTo(18,-100);G.stroke();G.beginPath();G.moveTo(18,-100);G.quadraticCurveTo(50,-84,44,-52);G.stroke()}
 if(MODE==='r'&&a<1.2){G.globalAlpha*=1-a/1.2;G.fillStyle='#d0503f';G.beginPath();G.arc(0,0,34,0,TAU);G.fill()}G.restore()})}
function artDrom2(o){SMOKE(240,240,.3,23);const m=`M60 -120A130 130 0 1 0 60 120A100 100 0 1 1 60 -120Z`;FG(m,lg(-130,0,60,0,[[0,.85],[1,.25]]));DOT(m,400,1.3,.6,14);L(m,5);
 G.save();G.translate(30,-170);G.scale(.8,.8);crownArt();G.restore();for(const[x,y,s]of[[150,-60,1],[180,80,.6],[110,170,.5]]){const st=PL([[0,-24],[6,-6],[24,0],[6,6],[0,24],[-6,6],[-24,0],[-6,-6]].map(([a,b])=>[x+a*s,y+b*s]),1);F(st,.9);L(st,2)}}
