// TATOVERING – tidsplan: kamera-rejsen, tatoveringerne (stencil st, streger li, skygge sh) og hænderne foran maven.
// Ryg (B): lænd → flanker → midt → skulderblade → nakke. Forside (F): solar plexus → kraveben → navle → hjerte → øje → mave → hele overkroppen.
const CAM=[
 [0,'B',0,-330,1.5],
 [3.95,'B',-300,-980,1.5,.5],
 [8.1,'B',270,-1180,1.5,.5],
 [12.05,'B',0,-1620,1.5,.5],
 [15.75,'B',0,-2150,1.35,.45],
 [18.45,'B',0,-2110,.86,.5],
 [19.85,'B',0,-2380,1.0,.45],
 [23.5,'B',0,-2800,1.15,.55],
 [27.9,'B',0,-2300,.62,.6],
 [28.62,'F',0,-1000,.62],
 [29.6,'F',0,-760,1.45,.98],
 [31.25,'F',0,-1560,1.0,.5],
 [33.6,'F',0,330,1.5,.55],
 [35.0,'F',0,150,1.0,.4],
 [36.35,'F',300,-1150,1.45,.5],
 [39.05,'F',-300,-1150,1.45,.45],
 [43.0,'F',0,-260,1.0,.45],
 [48.6,'F',0,-200,1.0,1.2,'lin'],
 [51.6,'F',0,-1100,.6,3.0],
 [56.5,'F',0,-1100,.6]];
const TURN=[27.9,28.62];
const P=(id,w,x,y,o)=>Object.assign({id,w,x,y},o);
const PIECES=[
 // ---- vers 1 på ryggen ----
 P('blok','B',-60,-40,{s:.92,R:330,rc:[-40,-220],st:-1,li:[.25,.92],sh:[.96,1.2],art:artBlok}),
 P('dreng','B',-60,-40,{s:.92,R:120,rc:[-10,-540],st:-1,li:[1.7,2.18],sh:[2.22,2.36],art:artKid}),
 P('drom','B',230,-650,{s:.72,R:220,st:-1,li:[2.42,2.92],sh:[2.97,3.2],art:dreamArt}),
 P('maane','B',-330,-1040,{s:.9,R:240,st:2.6,li:[4.0,4.88],sh:[4.99,5.25],art:artMaane}),
 P('sigte','B',-330,-1040,{s:.9,R:240,st:4.2,li:[4.2,4.55],noM:1,art:artSigte}),
 P('ghetto','B',-300,-760,{s:.85,R:330,st:3.8,li:[5.3,6.38],sh:[6.48,6.7],art:artGhetto}),
 P('kold','B',120,-1240,{s:.78,R:260,st:7.0,li:[8.2,8.95],sh:[9.0,9.25],art:artKold}),
 P('varm','B',420,-950,{s:.78,R:300,rc:[40,-260],st:7.0,li:[9.5,10.9],sh:[10.99,11.2],art:artVarm}),
 P('kilo','B',0,-1560,{s:.85,R:330,rc:[0,-40],st:11.0,li:[12.1,12.92],sh:[12.97,13.3],art:artKilo}),
 P('vinger','B',0,-2120,{s:1.0,R:560,rm:.35,st:17.95,li:[18.0,18.33],sh:[18.36,18.72],art:artVinger}),
 P('don','B',0,-2160,{s:.82,R:340,rc:[0,-20],st:15.0,li:[15.72,16.2],sh:[16.25,16.5],art:artDon}),
 P('lyn','B',-300,-2560,{s:.85,R:240,st:19.4,li:[19.95,20.2],sh:[20.26,20.42],art:artLyn}),
 P('pistol','B',360,-2580,{s:.8,r:-.5,R:260,st:19.4,li:[20.3,21.04],sh:[21.07,21.2],art:artPistol}),
 P('hul','B',-470,-2150,{R:90,st:21.3,sh:[21.3,21.45],art:artHul,tx:0,ty:0}),
 P('9mm','B',420,-2330,{s:.9,R:220,st:20.5,li:[21.3,21.7],sh:[21.77,21.95],art:art9mm}),
 P('brodre','B',0,-2930,{s:.8,R:360,st:22.9,li:[23.55,24.05],sh:[24.08,24.3],art:artBrodre}),
 P('krig','B',0,-2620,{s:.82,R:360,st:22.9,li:[24.33,24.72],sh:[24.77,24.95],art:artKrig}),
 P('para','B',-430,-2560,{s:.72,R:240,st:22.9,li:[25.0,25.45],sh:[25.51,25.7],art:artPara}),
 P('sirene','B',430,-2560,{s:.8,R:230,st:22.9,li:[25.72,26.0],sh:[26.05,26.25],art:artSirene}),
 // ---- hook på forsiden ----
 P('sol','F',0,-760,{s:.95,R:260,st:28.6,li:[29.0,30.15],sh:[30.21,30.45],art:artSol}),
 P('skyline','F',0,-1520,{s:.92,R:640,rc:[0,60],st:28.6,li:[31.25,32.2],sh:[32.28,32.55],art:artSkyline}),
 P('her','F',-60,330,{s:.9,R:280,st:31.0,li:[33.4,33.8],sh:[33.86,34.05],art:artHer}),
 P('hjerte','F',300,-1150,{s:.82,R:300,st:34.0,li:[36.28,36.58],sh:[36.61,36.86],art:artHjerte}),
 P('oje','F',-300,-1170,{s:.85,R:240,st:36.0,li:[38.95,39.3],sh:[39.34,39.6],art:artOje}),
 P('blokken','F',-300,-930,{s:.8,R:320,st:36.0,li:[41.4,42.15],sh:[42.22,42.42],art:artBlokken}),
 P('aei','F',0,-300,{s:.92,R:600,rc:[0,40],st:42.0,li:[46.5,47.3],sh:[47.3,48.0],art:artAEI}),
 P('sg','F',0,40,{s:.95,R:420,st:42.0,li:[47.95,48.4],sh:[48.45,48.7],art:artSG}),
 // ---- omkvæd ----
 P('noder','F',300,-1150,{R:500,st:48.9,art:artNoder}),
 P('drom2','F',0,-1950,{s:.62,R:260,st:48.6,li:[51.6,52.8],sh:[52.87,53.15],art:artDrom2})];
// kuglens spor: fra hullet tilbage til pistolens munding (lokale koordinater for 'hul')
{const pi=PIECES.find(p=>p.id==='pistol'),h=PIECES.find(p=>p.id==='hul'),c=Math.cos(pi.r),s=Math.sin(pi.r),mx=-216*pi.s,my=-4*pi.s;h.tx=pi.x+mx*c-my*s-h.x;h.ty=pi.y+mx*s+my*c-h.y}
// ---------- hænder foran maven (skærm-koordinater) ----------
function skinShape(g,path,x0,y0,x1,y1,dk=.35){g.save();const gr=g.createLinearGradient(x0,y0,x1,y1);gr.addColorStop(0,'#b67d56');gr.addColorStop(.45,'#a06a47');gr.addColorStop(1,'#6a3f27');g.fillStyle=gr;g.fill(path);g.clip(path);
 g.fillStyle=SKPAT;g.globalAlpha=.7;g.fillRect(-2000,-2000,5000,5000);g.globalAlpha=1;g.lineWidth=12;g.strokeStyle=`rgba(50,20,8,${dk})`;g.filter=`blur(${5*SC}px)`;g.stroke(path);g.filter='none';g.restore()}
function cap2(u0,v0,u1,v1,w){const p=new Path2D(),dx=u1-u0,dy=v1-v0,l=Math.hypot(dx,dy)||1,nx=-dy/l*w/2,ny=dx/l*w/2,a=Math.atan2(ny,nx);p.moveTo(u0+nx,v0+ny);p.lineTo(u1+nx,v1+ny);p.arc(u1,v1,w/2,a,a+PI,true);p.lineTo(u0-nx,v0-ny);p.arc(u0,v0,w/2,a+PI,a,true);p.closePath();return p}
function handGlobe(g,t){const inn=eo(cl((t-34.72)/.28)),out=eio(cl((t-35.82)/.4)),fin=eo(cl((t-35.12)/.14));if(inn<=0||out>=1)return;
 const y=lerp(2300,1180,inn)+out*1300;g.save();g.setTransform(SC,0,0,SC,0,0);
 const sil=()=>{const p=new Path2D(CR([[-150,-60],[-120,-130],[0,-150],[130,-130],[160,-50],[150,80],[120,170],[150,800],[-150,800],[-120,170],[-155,80]],1));return p};
 g.save();g.translate(560+20,y+40);g.globalAlpha=.45;g.filter=`blur(${22*SC}px)`;g.fillStyle='#1c0a03';g.fill(sil());g.fill(cap2(-30,-140,-30,lerp(-225,-450,fin),70));g.restore();g.filter='none';
 g.translate(540,y);g.rotate(-.06);
 // tommelfinger, krummede fingre, langfinger
 skinShape(g,cap2(-140,30,-215,-90,74),-250,0,-120,0);
 const lf=lerp(-225,-450,fin);
 for(const[x,l,w]of[[-100,-232,70],[40,-228,68],[108,-205,58]])skinShape(g,cap2(x,-110,x,l,w),x-40,0,x+40,0);
 skinShape(g,cap2(-30,-110,-30,lf,72),-70,0,10,0);
 g.save();g.fillStyle='rgba(235,200,180,.55)';g.beginPath();g.roundRect(-52,lf-28,44,62,20);g.fill();g.strokeStyle='rgba(70,30,12,.35)';g.lineWidth=2;g.stroke();g.restore();
 skinShape(g,sil(),-160,0,170,0,.4);
 // knoer
 g.save();for(const x of[-100,-30,40,108]){g.fillStyle='rgba(255,226,198,.22)';g.beginPath();g.ellipse(x,-138,24,12,0,0,TAU);g.fill();g.strokeStyle='rgba(70,30,12,.35)';g.lineWidth=2.5;g.beginPath();g.moveTo(x-14,-126);g.quadraticCurveTo(x,-118,x+14,-126);g.stroke()}
 g.strokeStyle='rgba(70,30,12,.3)';g.lineWidth=2;for(const x of[-100,40,108]){g.beginPath();g.moveTo(x-16,-196);g.quadraticCurveTo(x,-188,x+16,-196);g.stroke()}if(fin>.6){for(const yy of[lf+150,lf+60]){g.beginPath();g.moveTo(-46,yy);g.quadraticCurveTo(-30,yy+8,-14,yy);g.stroke()}}g.restore();
 // klode-tatovering (lægt, ikke frisk), der drejer
 g.save();g.clip(sil());g.globalCompositeOperation='multiply';g.translate(0,20);const r=92,sp=t*1.6;g.strokeStyle=INK;g.fillStyle=ia(.18);g.lineWidth=5;g.beginPath();g.arc(0,0,r,0,TAU);g.fill();g.stroke();
 g.lineWidth=2.4;for(let i=0;i<6;i++){const ph=sp+i*PI/6,k=Math.cos(ph);if(Math.sin(ph)<0)continue;g.beginPath();g.ellipse(0,0,Math.abs(k)*r+.5,r,0,-PI/2,PI/2,k<0);g.stroke()}
 for(const yy of[-.5,0,.5]){const yv=yy*r,xv=Math.sqrt(r*r-yv*yv);g.beginPath();g.moveTo(-xv,yv);g.lineTo(xv,yv);g.stroke()}
 g.fillStyle=ia(.75);for(let i=0;i<3;i++){const cx=Math.sin(sp+i*2.1)*r*.55,vis=Math.cos(sp+i*2.1);if(vis<0)continue;g.beginPath();g.ellipse(cx,(i-1)*30,26*vis+4,22,0,0,TAU);g.fill()}
 g.restore();g.restore()}
const FIST_L=[['★',43.2],['A',43.36],['L',43.47],['T',43.58]],FIST_R=[['I',44.39],['N',44.5],['T',44.6],['E',44.7],['T',44.82]];
function fist(g,cx,cy,letters,t,mir){g.save();g.translate(cx,cy);g.scale(mir?-1:1,1);
 const body=new Path2D(CR([[-170,-150],[-150,-200],[150,-205],[175,-140],[175,120],[120,230],[-140,230],[-180,120]],1));skinShape(g,body,-180,0,180,0,.45);
 for(let i=0;i<4;i++){const x=-118+i*78;skinShape(g,new Path2D(CR([[x-36,-196],[x,-214],[x+36,-196],[x+36,-56],[x,-46],[x-36,-56]],1)),x-36,0,x+36,0,.4);
  g.save();g.strokeStyle='rgba(70,30,12,.4)';g.lineWidth=3;g.beginPath();g.moveTo(x-30,-40);g.quadraticCurveTo(x,-30,x+30,-40);g.stroke();g.fillStyle='rgba(255,226,198,.2)';g.beginPath();g.ellipse(x-6,-190,20,9,0,0,TAU);g.fill();g.restore();
  skinShape(g,new Path2D(CR([[x-34,-36],[x+34,-36],[x+32,30],[x,40],[x-32,30]],1)),x-34,0,x+34,0,.5)}
 for(let i=0;i<3;i++){const x=-79+i*78;g.save();g.strokeStyle='rgba(40,16,6,.55)';g.lineWidth=5;g.filter=`blur(${2*SC}px)`;g.beginPath();g.moveTo(x,-190);g.lineTo(x,36);g.stroke();g.restore()}
 const th=cap2(160,80,-60,70,78);skinShape(g,th,0,40,0,110,.4);g.save();g.fillStyle='rgba(235,200,180,.5)';g.beginPath();g.roundRect(-92,48,58,44,18);g.fill();g.restore();
 // bogstaver på fingrene (og tommelen)
 g.save();g.globalCompositeOperation='multiply';letters.forEach(([ch,t0],i)=>{if(t<t0)return;const a=t-t0,pop=bk(cl(a/.16)),x=i<4?(mir?118-i*78:-118+i*78):(mir?-20:20),y=i<4?-118:84;
  g.save();g.translate(x,y);g.scale(mir?-1:1,1);g.scale(pop,pop);g.font='86px GG';g.textAlign='center';g.textBaseline='middle';if(a<2.5){g.save();g.filter=`blur(${8*SC}px)`;g.fillStyle=`rgba(208,80,63,${.55*(1-a/2.5)})`;g.fillRect(-36,-46,72,92);g.restore()}
  g.fillStyle=INK;if(ch==='★'){g.beginPath();for(let k=0;k<10;k++){const r=k%2?13:32,an=-PI/2+k*PI/5;g.lineTo(Math.cos(an)*r,Math.sin(an)*r)}g.closePath();g.fillStyle=RED;g.fill();g.lineWidth=3;g.strokeStyle=INK;g.stroke()}else g.fillText(ch,0,6);g.restore()});g.restore();g.restore()}
function fists(g,t){const inn=eo(cl((t-42.72)/.32)),out=eio(cl((t-46.38)/.42));if(inn<=0||out>=1)return;const bump=t>=46.1&&t<46.45?Math.sin(cl((t-46.1)/.3)*PI):0;
 const y=lerp(2400,1120,inn)+out*1500;g.save();g.setTransform(SC,0,0,SC,0,0);
 g.save();g.globalAlpha=.4;g.filter=`blur(${24*SC}px)`;g.fillStyle='#1c0a03';g.fillRect(90,y-160,900,560);g.restore();
 fist(g,300+bump*34,y,FIST_L,t,false);fist(g,780-bump*34,y+6,FIST_R,t,true);g.restore()}
function OVER(g,cam,t){if(cam.w!=='F')return;handGlobe(g,t);fists(g,t)}
// ---------- landinger (ryst) ----------
function SHAKES(){return[[.96,8],[2.97,5],[4.99,8],[6.48,6],[9.0,6],[10.99,7],[12.97,6],[14.5,8],[16.25,7],[18.36,10],[20.82,12],[21.22,12],[21.77,8],[24.33,6],[24.77,12],[25.51,6],[26.05,7],[28.27,8],[30.21,10],[32.28,8],[33.86,9],[35.24,8],[36.61,10],[39.99,6],[42.22,8],[43.36,9],[44.39,10],[46.23,12],[52.87,8]]}
