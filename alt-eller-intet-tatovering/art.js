// TATOVERING – motiver på ryggen (vers 1). Hver funktion tegner i lokale koordinater (centrum 0,0) med L/F/DOT/HI/LT.
// Stregerne (L) skal være de samme hver gang (de måles én gang) – bevægelse sker med transformationer.
// ---------- højhus ----------
function blockArt(w,h,o={}){const hw=w/2,sd=w*.32;// forside + skrå sidevæg (2,5D)
 const front=RC(-hw,-h,w,h),side=PL([[hw,-h],[hw+sd,-h-sd*.45],[hw+sd,-sd*.45],[hw,0]],1),roof=PL([[-hw,-h],[-hw+sd,-h-sd*.45],[hw+sd,-h-sd*.45],[hw,-h]],1);
 FG(front,lg(-hw,0,hw,0,[[0,.08],[1,.22]]));F(side,.55);F(roof,.25);DOT(side,260,1.4,.7,3);
 const cols=o.cols||5,rows=o.rows||9,ww=w/cols*.5,wh=h/rows*.52;
 for(let r=0;r<rows;r++)for(let k=0;k<cols;k++){const x=-hw+w/cols*(k+.25),y=-h+h/rows*(r+.24),d=RC(x,y,ww,wh),lit=o.lit&&o.lit(r,k);
  if(lit)RF(d,lit);else F(d,(r*7+k*3)%5===0?.25:.85);L(d,2)}
 for(let r=0;r<rows;r++){const y=-h+h/rows*(r+.24)+wh/2;L(SEG(hw+6,y-sd*.2-4,hw+sd-6,y-sd*.4-4),2)}
 L(front,5);L(side,4.5);L(roof,4);HI(PL([[-hw+6,-h+6],[-hw+18,-h+6],[-hw+18,-8],[-hw+6,-8]],1),.35)}
// ---------- lille dreng (silhuet) der rækker op ----------
function kidArt(){const d=CR([[0,-118],[12,-112],[14,-98],[8,-88],[16,-84],[34,-130],[44,-150],[52,-146],[40,-118],[26,-74],[22,-40],[30,0],[18,2],[8,-34],[-2,-36],[-10,0],[-24,-2],[-16,-44],[-20,-74],[-30,-54],[-36,-58],[-24,-90],[-10,-90],[-14,-100],[-10,-114]],1);
 F(d,.95);L(d,3);HI(OV(-2,-106,3,5),.6)}
// ---------- drømmeboble med krone ----------
function crownArt(s=1){const d=PL([[-60,20],[-70,-40],[-35,-8],[0,-58],[35,-8],[70,-40],[60,20]],1);FG(d,lg(0,-58,0,20,[[0,.15],[1,.75]]));L(d,4);L(SEG(-62,8,62,8),3);
 for(const x of[-70,0,70]){const y=x?-40:-58,b=OV(x,y-9,8);RF(b);L(b,2.5)}HI(PL([[-50,12],[-56,-18],[-44,-6]],1),.6);DOT(d,90,1.2,.5,11)}
function cloudPath(w,h,n=8){const p=[];for(let i=0;i<n;i++){const a=i/n*TAU,r=1+.16*Math.cos(i*2.3);p.push([Math.cos(a)*w*r,Math.sin(a)*h*r])}
 let s='';for(let i=0;i<n;i++){const a=p[i],b=p[(i+1)%n],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,ox=mx*1.38,oy=my*1.38;s+=(i?'':'M'+f1(a[0])+' '+f1(a[1]))+'Q'+f1(ox)+' '+f1(oy)+' '+f1(b[0])+' '+f1(b[1])}return s+'Z'}
function dreamArt(o){const bob=Math.sin(o.t*2.4)*6;G.save();G.translate(0,bob);const cd=cloudPath(170,100,9);F(cd,.08);DOT(cd,240,1.3,.55,5,(x,y)=>.2+.8*Math.hypot(x/170,y/100));L(cd,4.5);
 G.save();G.translate(0,12);crownArt();G.restore();
 for(const[x,y,r]of[[-120,140,16],[-150,190,10],[-168,230,6]]){const b=OV(x,y,r);F(b,.08);L(b,3)}
 HI(OV(-80,-50,14,7),.4);G.restore()}
// ---------- L0: lænden ----------
function artBlok(o){G.save();G.translate(-40,-200);SMOKE(330,250,.26,3);G.restore();G.save();G.translate(-40,0);blockArt(250,430,{cols:4,rows:8});G.restore();
 const g=CR([[-330,6],[-200,0],[-60,8],[120,0],[300,8]],0);L(g,4);DOT(PL([[-330,8],[300,8],[300,40],[-330,40]],1),300,1.2,.6,4);}
function artKid(o){G.save();G.translate(-10,-478);kidArt();G.restore()}
// ---------- L1: månen + sigtekorn + bånd ----------
function moonArt(r){const d=OV(0,0,r);FG(d,rg(-r*.35,-r*.35,r*.1,r*1.05,[[0,.04],[.6,.22],[1,.85]]));
 const R=rng(21);for(let i=0;i<9;i++){const a=R()*TAU,rr=R()*r*.72,cx=Math.cos(a)*rr,cy=Math.sin(a)*rr,cr=r*(.06+R()*.12),cd=OV(cx,cy,cr);FG(cd,rg(cx+cr*.3,cy+cr*.3,0,cr,[[0,.05],[1,.45]]));L(cd,2)}
 DOT(d,700,1.3,.5,9,(x,y)=>.3+.7*cl((x+y)/r*.6+.4));L(d,6);HI(ARC(0,0,r-8,3.6,4.9),.45)}
function reticleArt(r){const d=OV(0,0,r);L(d,5,RED);L(OV(0,0,r*.55),2.5,RED);for(const[a,b,c,e]of[[0,-r-30,0,-r*.25],[0,r+30,0,r*.25],[-r-30,0,-r*.25,0],[r+30,0,r*.25,0]])L(SEG(a,b,c,e),4,RED);
 for(let i=1;i<4;i++){L(SEG(-8,i*r*.18,8,i*r*.18),2,RED);L(SEG(i*r*.18,-8,i*r*.18,8),2,RED)}RF(OV(0,0,6))}
function artMaane(o){SMOKE(300,260,.42,5,11);moonArt(165);// stjerner
 for(const[x,y,s]of[[-230,-150,1],[240,-120,.7],[210,170,.5]]){const st=PL([[0,-24],[6,-6],[24,0],[6,6],[0,24],[-6,6],[-24,0],[-6,-6]].map(([a,b])=>[x+a*s,y+b*s]),1);F(st,.9);L(st,2)}}
function artSigte(o){const lock=eo(cl((o.t-4.55)/.44)),sx=lerp(170,0,lock),sy=lerp(-130,0,lock),sp=(1-lock)*.9+Math.sin(o.t*3)*.02*(1-lock);G.save();G.translate(sx,sy);G.rotate(sp);reticleArt(210);G.restore()}
function artGhetto(o){G.save();banner(560,104,{tail:84});G.restore();LT('GHETTOBØRN',0,22,74,'GG',{ls:3})}
// ---------- L2: kold verden / varm blok ----------
function globeArt(r){const d=OV(0,0,r);FG(d,rg(-r*.3,-r*.3,r*.1,r,[[0,.05],[1,.5]]));L(d,5);
 for(const k of[-.6,-.25,.25,.6])L(`M0 ${f1(-r)}A${f1(r*Math.abs(k))} ${f1(r)} 0 0 ${k>0?1:0} 0 ${f1(r)}`,2.2);L(SEG(0,-r,0,r),2.2);
 for(const y of[-.5,0,.5]){const yy=y*r,xx=Math.sqrt(r*r-yy*yy);L(SEG(-xx,yy,xx,yy),2.2)}
 const land=CR([[-r*.5,-r*.5],[-r*.1,-r*.6],[r*.1,-r*.3],[-r*.05,0],[-r*.35,r*.1],[-r*.55,-r*.15]],1),land2=CR([[r*.2,r*.1],[r*.55,-r*.05],[r*.6,r*.35],[r*.3,r*.6],[r*.12,r*.4]],1);F(land,.75);F(land2,.75);DOT(land,120,1.1,.7,2);L(land,2.5);L(land2,2.5)}
function snowflake(s){for(let i=0;i<6;i++){G.save();G.rotate(i*PI/3);L(SEG(0,0,0,-s),3.2);L(SEG(0,-s*.55,-s*.22,-s*.78),2.4);L(SEG(0,-s*.55,s*.22,-s*.78),2.4);L(SEG(0,-s*.3,-s*.14,-s*.44),2);L(SEG(0,-s*.3,s*.14,-s*.44),2);G.restore()}}
function artKold(o){SMOKE(240,220,.26,7);globeArt(150);// istapper under kloden
 const R=rng(31);for(let i=0;i<7;i++){const x=-110+i*36,l=40+R()*70,d=PL([[x-11,118-Math.abs(x)*.25+10],[x,118-Math.abs(x)*.25+10+l],[x+11,118-Math.abs(x)*.25+10]],1);FG(d,lg(x,120,x,120+l,[[0,.15],[1,.6]]));L(d,2.5);HI(SEG(x-3,128-Math.abs(x)*.25,x,120-Math.abs(x)*.25+l*.7),2.5,.6)}
 G.save();G.translate(-170,-170);snowflake(52);G.restore();G.save();G.translate(150,-200);snowflake(34);G.restore();G.save();G.translate(180,140);snowflake(26);G.restore();
 // levende sne
 if(MODE==='f'&&o.q>0){const R2=rng(5);for(let i=0;i<14;i++){const x=-240+R2()*480,sp=20+R2()*30,y=((-260+R2()*500+o.t*sp)%520+520)%520-260;SF(OV(x+Math.sin(o.t*2+i)*8,y,3+R2()*3),ia(.55))}}}
function artVarm(o){G.save();G.translate(0,-200);SMOKE(230,260,.22,8);G.restore();const lit=(r,k)=>(r+k)%2===0?(.75+.25*Math.sin(o.t*9+r*3+k)):0;blockArt(240,400,{cols:4,rows:7,lit:o.q>=1?lit:null});
 // skorsten-røg som hjerte
 G.save();G.translate(70,-470);const sm=CR([[0,0],[-24,-40],[10,-80],[-16,-120],[14,-160]],0);L(sm,4);
 const hp='M0 -170C-40 -210 -90 -175 -60 -135L0 -80L60 -135C90 -175 40 -210 0 -170Z';G.translate(0,-30);RF(hp,.9);L(hp,4);HI('M-40 -170C-30 -185 -15 -185 -8 -175',.5);G.restore();
 RL(RC(52,-470,40,40),4);F(RC(52,-470,40,40),.7)}
// ---------- L3: vægt, kilo, kniv ----------
function brickArt(w,h){const d=PL([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],1),top=PL([[-w/2,-h/2],[-w/2+20,-h/2-14],[w/2+20,-h/2-14],[w/2,-h/2]],1),side=PL([[w/2,-h/2],[w/2+20,-h/2-14],[w/2+20,h/2-14],[w/2,h/2]],1);
 FG(d,lg(0,-h/2,0,h/2,[[0,.12],[1,.4]]));F(top,.18);F(side,.6);for(let i=-2;i<=2;i++)L(SEG(-w/2,i*h/6,w/2,i*h/6+4),1.6);L(SEG(-w*.1,-h/2,-w*.1+10,h/2),5);L(d,4);L(top,3);L(side,3);HI(SEG(-w/2+8,-h/2+8,w*.2,-h/2+8),3,.5)}
function knifeArt(){const bl=PL([[0,0],[230,-6],[268,4],[230,22],[0,24]],1),hd=CR([[-10,-4],[-130,-8],[-150,8],[-130,28],[-10,28]],1);FG(bl,lg(0,-6,0,24,[[0,.05],[.5,.15],[1,.55]]));L(bl,3.5);HI(PL([[10,2],[226,-2],[256,4],[226,6]],1),.7);
 F(hd,.92);L(hd,3.5);for(const x of[-40,-90])L(OV(x,10,5),2);L(SEG(0,-6,0,30),4)}
function artKilo(o){SMOKE(330,280,.2,9);const tip=o.t<14.5?0:eo(cl((o.t-14.5)/.35))*.12;
 // stander
 const post=PL([[-12,-250],[12,-250],[18,200],[-18,200]],1),base=PL([[-110,200],[110,200],[80,236],[-80,236]],1);FG(post,lg(-12,0,12,0,[[0,.2],[1,.7]]));F(base,.7);L(post,4);L(base,4);L(OV(0,-266,18),4);
 G.save();G.translate(0,-236);G.rotate(-tip);const beam=PL([[-250,-8],[250,-8],[250,8],[-250,8]],1);FG(beam,lg(0,-8,0,8,[[0,.15],[1,.7]]));L(beam,4);
 for(const s of[-1,1]){G.save();G.translate(s*240,0);G.rotate(tip);L(SEG(0,0,-80,230),2.5);L(SEG(0,0,80,230),2.5);const pan=ARC(0,230,110,0,PI,26);F(pan+'Z',.55);L(SEG(-110,230,110,230),4);L(pan,4);
  if(s<0){G.save();G.translate(0,196);brickArt(150,64);G.restore()}else{for(let i=0;i<3;i++){const b=RC(-70+i*4,170-i*22,140,30);F(b,.12);L(b,3);L(SEG(-70+i*4+40,170-i*22,-70+i*4+40,200-i*22),3)}LT('kr',26,190-44,28,'GG')}
  G.restore()}G.restore();
 // kniven skærer ned i pakken (levende)
 const cut=eo(cl((o.t-12.75)/.3));G.save();G.translate(-320+cut*30,-60+cut*26);G.rotate(.5);knifeArt();G.restore();
 // stempel "1 KG"
 if(o.t>=14.45){const sp=eo(cl((o.t-14.45)/.12));G.save();G.translate(-250,-20);G.rotate(-.18);G.scale(2-sp,2-sp);G.globalAlpha*=sp;if(MODE==='f'){G.lineWidth=7;G.strokeStyle=RED;G.strokeRect(-92,-44,184,82)}LT('1 KG',0,24,70,'GG',{red:1});G.restore()}}
