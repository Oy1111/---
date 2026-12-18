// DECEMBER — rekvisitter i vinter-noir: sort papirklip, koldt papir, is-blå, ét rødt.
// Tegner i den globale kontekst X med fillP/rp/cut fra index.html. fig(), campfire(), HEADP m.fl. ligger i figs.js.

// ---------- hjertet: dybde i lag, revne, frost og istapper ----------
// o: crack 0..1 (revne fra stikpunktet), frost 0..1 (bliver til is), stab [x,y] (istappens spids, lokale koord.), drip (tid siden "smerte")
function iceHeart(cx,cy,s,t,o={}){X.save();X.translate(cx,cy);const fr=o.frost||0;
 for(let d=8;d>0;d--){X.fillStyle=mix(mix(RED2,'#2c0d0a',d/8),mix('#3f6f8a','#16303f',d/8),fr);heartPath(d*2.4,d*3,s);X.fill()}
 X.fillStyle=mix(RED,'#8fc0da',fr);cut(1,{b:10,x:10,y:12});heartPath(0,0,s);X.fill();cut(0);
 X.save();heartPath(0,0,s);X.clip();
 X.globalAlpha=.35;X.fillStyle=HTD;X.fillRect(-s,s*.05,2*s,s);X.globalAlpha=1;
 if(fr>0){// iskrystaller der vokser ud fra midten
  X.strokeStyle=`rgba(255,255,255,${.85*fr})`;X.lineWidth=4;X.lineCap='round';
  for(let i=0;i<14;i++){const r=R(i*53+7),a=i/14*TAU+r()*.3,L=s*(.25+r()*.45)*cl(fr*1.4);let x=Math.cos(a)*s*.08,y=Math.sin(a)*s*.08-s*.05;
   X.beginPath();X.moveTo(x,y);const ex=x+Math.cos(a)*L,ey=y+Math.sin(a)*L;X.lineTo(ex,ey);
   for(let b=1;b<3;b++){const px=x+Math.cos(a)*L*b/3,py=y+Math.sin(a)*L*b/3;X.moveTo(px,py);X.lineTo(px+Math.cos(a+.7)*L*.22,py+Math.sin(a+.7)*L*.22);X.moveTo(px,py);X.lineTo(px+Math.cos(a-.7)*L*.22,py+Math.sin(a-.7)*L*.22)}X.stroke()}
  X.globalAlpha=.12*fr;X.fillStyle=HTL;X.fillRect(-s,-s,2*s,2*s);X.globalAlpha=1;const g=X.createRadialGradient(-s*.2,-s*.2,10,0,0,s*.7);g.addColorStop(0,`rgba(235,248,255,${.55*fr})`);g.addColorStop(1,'rgba(235,248,255,0)');X.fillStyle=g;X.fillRect(-s,-s,2*s,2*s)}
 if(o.crack>0&&o.stab){// revne fra stikpunktet ned gennem hjertet
  const P=[[o.stab[0],o.stab[1]],[o.stab[0]-s*.08,o.stab[1]+s*.12],[o.stab[0]+s*.03,o.stab[1]+s*.24],[o.stab[0]-s*.12,o.stab[1]+s*.38],[o.stab[0]-s*.05,o.stab[1]+s*.52],[o.stab[0]-s*.2,o.stab[1]+s*.66]];
  const n=1+Math.floor(o.crack*(P.length-1)),q=o.crack*(P.length-1)%1;X.strokeStyle=INK;X.lineWidth=9;X.lineJoin='round';X.beginPath();X.moveTo(...P[0]);
  for(let k=1;k<=n&&k<P.length;k++){const A=P[k-1],B=P[k],f=k<n?1:(q||1);X.lineTo(lerp(A[0],B[0],f),lerp(A[1],B[1],f))}X.stroke();
  X.strokeStyle=mix(RED2,ICE3,fr);X.lineWidth=3;X.stroke()}
 X.restore();
 X.fillStyle='rgba(255,255,255,.3)';X.beginPath();X.ellipse(-s*.25,-s*.25,s*.12,s*.06,-.6,0,TAU);X.fill();
 if(fr>.3){// istapper fra undersiden
  for(let i=0;i<6;i++){const r=R(i*29+3),x=(-.32+i*.13)*s,y0=s*(.24+(Math.abs(x)<s*.1?.14:.02)-Math.abs(x)/s*.3),L=s*(.08+r()*.14)*cl((fr-.3)/.7);
   X.fillStyle=ICE;X.beginPath();X.moveTo(x-10,y0);X.lineTo(x+10,y0);X.lineTo(x+1,y0+L);X.closePath();X.fill();X.fillStyle='rgba(255,255,255,.7)';X.fillRect(x-4,y0,3,L*.6)}}
 // røde dråber der drypper fra spidsen
 if(o.drip>0&&fr<.5){for(let k=0;k<4;k++){const age=(o.drip*1.3+k*.25)%1,y=s*.42+age*age*620;X.globalAlpha=(1-age)*(1-fr*2);X.fillStyle=RED;X.beginPath();X.arc(3,y,10-age*3,0,TAU);X.fill();X.beginPath();X.moveTo(-8,y-2);X.lineTo(3,y-26);X.lineTo(13,y-2);X.fill()}X.globalAlpha=1}
 X.restore()}

// ---------- istap (kniven) fra (x0,y0) bred ende til spids (x1,y1) ----------
function icicle(x0,y0,x1,y1,w){const a=Math.atan2(y1-y0,x1-x0),nx=-Math.sin(a)*w/2,ny=Math.cos(a)*w/2;
 X.fillStyle=ICE;cut(1,{b:6,x:6,y:8});rp([[x0+nx,y0+ny],[x0-nx,y0-ny],[lerp(x0,x1,.5)-nx*.55,lerp(y0,y1,.5)-ny*.55],[x1,y1],[lerp(x0,x1,.55)+nx*.6,lerp(y0,y1,.55)+ny*.6]],401,.8);X.fill();cut(0);
 X.fillStyle=ICE3;rp([[x0-nx,y0-ny],[x0-nx*.2,y0-ny*.2],[x1,y1],[lerp(x0,x1,.5)-nx*.55,lerp(y0,y1,.5)-ny*.55]],402,.5);X.fill();
 X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=4;X.beginPath();X.moveTo(x0+nx*.5,y0+ny*.5);X.lineTo(lerp(x0,x1,.8)+nx*.1,lerp(y0,y1,.8)+ny*.1);X.stroke()}

// ---------- hængelås ----------
function padlock(cx,cy,s){X.save();X.translate(cx,cy);X.scale(s,s);X.strokeStyle=INK;X.lineWidth=22;X.beginPath();X.arc(0,-60,52,PI,0);X.lineTo(52,-10);X.moveTo(-52,-60);X.lineTo(-52,-10);X.stroke();
 fillP([[-80,-20],[80,-20],[80,100],[-80,100]],RED,411);X.fillStyle=INK;X.beginPath();X.arc(0,30,14,0,TAU);X.fill();X.fillRect(-6,30,12,40);X.restore()}

// ---------- kuvert med hjerte-segl (kan rives over: split 0..1) ----------
function envelope(cx,cy,s,ro,split){X.save();X.translate(cx,cy);X.rotate(ro);X.scale(s,s);
 const half=(side)=>{X.save();X.translate(side*split*140,split*split*260);X.rotate(side*split*.5);X.beginPath();X.moveTo(side*220,-150);X.lineTo(0,-150);for(let y=-140;y<=150;y+=20)X.lineTo(split>0?side*((y/20)%2?14:-2):0,y);X.lineTo(side*220,150);X.closePath();X.clip();
  fillP([[-180,-120],[180,-120],[180,120],[-180,120]],WP,421);X.strokeStyle='#9aa6b0';X.lineWidth=4;X.beginPath();X.moveTo(-180,-120);X.lineTo(0,20);X.lineTo(180,-120);X.stroke();
  X.fillStyle=RED;heartPath(0,22,90);X.fill();
  X.restore()};
 half(-1);half(1);X.restore()}

// ---------- notesbog-side med linjer og håndskrift ----------
function notebook(cx,cy,w,h,ro,k,t){X.save();X.translate(cx,cy);X.rotate(ro);
 fillP([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],WP,431);X.strokeStyle=ICE2;X.lineWidth=3;
 for(let y=-h/2+120;y<h/2-30;y+=64){X.beginPath();X.moveTo(-w/2+20,y);X.lineTo(w/2-20,y);X.stroke()}
 X.strokeStyle=RED;X.lineWidth=4;X.beginPath();X.moveTo(-w/2+90,-h/2+10);X.lineTo(-w/2+90,h/2-10);X.stroke();
 // håndskrift: kruseduller der skrives frem (k = antal skrevne linjer, decimal)
 X.strokeStyle=INK;X.lineWidth=5;X.lineCap='round';let tip=null;
 for(let l=0;l<Math.ceil(k)&&l<9;l++){const y=-h/2+110+l*64,f=Math.min(1,k-l),x0=-w/2+110,x1=x0+(w-160)*f;X.beginPath();
  for(let x=x0;x<=x1;x+=6){const r=Math.sin(x*.21+l*3)*9+Math.sin(x*.057+l)*6;X.lineTo(x,y-14+r)}X.stroke();if(f<1||l===Math.ceil(k)-1)tip=[x1,y-14]}
 X.restore();return tip?[cx+Math.cos(ro)*tip[0]-Math.sin(ro)*tip[1],cy+Math.sin(ro)*tip[0]+Math.cos(ro)*tip[1]]:null}

// ---------- ovalt portræt af kvinden (profil med knold) ----------
function portrait(cx,cy,s,sw){X.save();X.translate(cx,cy);X.rotate(sw);X.translate(0,0);
 X.strokeStyle=INK;X.lineWidth=5;X.beginPath();X.moveTo(0,-330*s);X.lineTo(-110*s,-170*s);X.moveTo(0,-330*s);X.lineTo(110*s,-170*s);X.stroke();
 X.fillStyle=INK;X.beginPath();X.arc(0,-330*s,10,0,TAU);X.fill();
 X.save();X.scale(s,s);X.fillStyle=INK;cut(1,{b:8,x:8,y:10});X.beginPath();X.ellipse(0,0,190,240,0,0,TAU);X.fill();cut(0);
 X.fillStyle=WP;X.beginPath();X.ellipse(0,0,160,210,0,0,TAU);X.fill();X.save();X.beginPath();X.ellipse(0,0,160,210,0,0,TAU);X.clip();
 X.fillStyle=HTL;X.fillRect(-170,-220,340,440);fig(-30,800,1.55,{hat:'bun',col:INK,seed:820,armF:.1,armB:.1});X.restore();
 X.strokeStyle=ICE2;X.lineWidth=6;X.beginPath();X.ellipse(0,0,174,224,0,0,TAU);X.stroke();X.restore();X.restore()}

// ---------- stor tung sten ----------
function stone(cx,cy,s){fillP([[cx-110*s,cy+60*s],[cx-120*s,cy-10*s],[cx-60*s,cy-80*s],[cx+40*s,cy-90*s],[cx+120*s,cy-30*s],[cx+110*s,cy+60*s]],'#2a313b',441);
 X.save();X.globalAlpha=.5;X.fillStyle=HTDK;rp([[cx-110*s,cy+60*s],[cx-120*s,cy],[cx+110*s,cy+10*s],[cx+110*s,cy+60*s]],442,.6);X.fill();X.restore();
 X.fillStyle=SNOW;rp([[cx-60*s,cy-80*s],[cx+40*s,cy-90*s],[cx+90*s,cy-55*s],[cx-80*s,cy-56*s]],443,.6);X.fill()}

// ---------- gadelygte (stolpe fra jorden med lygte øverst) ----------
function lampPost(x,gy,h,dir=-1){fillP([[x-12,gy],[x+12,gy],[x+9,gy-h],[x-9,gy-h]],INK,451,false,.4);
 X.strokeStyle=INK;X.lineWidth=14;X.beginPath();X.moveTo(x,gy-h);X.quadraticCurveTo(x,gy-h-70,x+dir*110,gy-h-60);X.stroke();
 fillP([[x+dir*80,gy-h-66],[x+dir*150,gy-h-66],[x+dir*170,gy-h-20],[x+dir*60,gy-h-20]],INK,452,false);X.fillStyle='rgba(255,244,214,.95)';X.beginPath();X.ellipse(x+dir*115,gy-h-16,46,10,0,0,TAU);X.fill()}

// ---------- vejskilt på stang (kan knække: k 0..1) ----------
function streetSign(x,gy,txt,k){fillP([[x-9,gy],[x+9,gy],[x+9,gy-300],[x-9,gy-300]],INK,461,false,.3);
 X.save();X.translate(x,gy-300);X.rotate(k*1.9);X.translate(0,k*k*260);fillP([[-9,0],[9,0],[9,-260],[-9,-260]],INK,462,false,.3);
 fillP([[-150,-330],[150,-330],[150,-240],[-150,-240]],INK,463);X.fillStyle=CREAM;X.font='64px Anton';X.textAlign='center';X.fillText(txt,0,-258);
 X.strokeStyle=CREAM;X.lineWidth=4;X.strokeRect(-138,-320,276,70);X.restore()}

// ---------- snebold og splat ----------
function snowball(x,y,r){X.fillStyle=SNOW;cut(1,{b:4,x:4,y:6});X.beginPath();X.arc(x,y,r,0,TAU);X.fill();cut(0);X.fillStyle='rgba(120,150,170,.45)';X.beginPath();X.arc(x+r*.25,y+r*.25,r*.65,0,TAU);X.fill()}
function splat(x,y,r,sd){const P=[];for(let i=0;i<14;i++){const q=R(sd*31+i)(),a=i/14*TAU,rr=r*(i%2?.45+q*.2:.8+q*.5);P.push([x+Math.cos(a)*rr,y+Math.sin(a)*rr])}fillP(P,SNOW,sd+500,true,1.2)}
// ---------- skydeskive (malet på en mur) ----------
function target(cx,cy,r,hit){[[1,INK],[.78,CREAM],[.56,INK],[.34,CREAM],[.16,hit?RED:INK]].forEach(([k,c],i)=>{X.fillStyle=c;if(i===0)cut(1,{b:6,x:6,y:8});X.beginPath();X.arc(cx,cy,r*k,0,TAU);X.fill();if(i===0)cut(0)})}
// ---------- kaster: figur der kaster med højre arm (fase p 0..1) ----------
function thrower(x,gy,s,p,o={}){const a=p<.5?lerp(.3,-2.6,eo(p*2)):lerp(-2.6,2.2,eo((p-.5)*2));fig(x,gy,s,{hat:o.hat||'cap',dir:o.dir||1,armF:a,elF:-.4,armB:.6,elB:.4,lean:p>.5?.12:-.05,legF:.35,legB:-.3,knF:.2,knB:.15,seed:o.seed||600})}

// ---------- tørklæde (rødt) der kan blafre ----------
function scarf(x,y,s,ro,t,lie){X.save();X.translate(x,y);X.rotate(ro);X.scale(s,s);X.fillStyle=RED;cut(1,{b:5,x:5,y:7});X.beginPath();X.moveTo(-160,0);
 for(let i=0;i<=16;i++){const u=i/16,xx=-160+u*320,w=lie?0:Math.sin(u*7-t*14)*30*u;X.lineTo(xx,w-16)}for(let i=16;i>=0;i--){const u=i/16,xx=-160+u*320,w=lie?0:Math.sin(u*7-t*14)*30*u;X.lineTo(xx,w+16)}X.closePath();X.fill();cut(0);
 X.fillStyle=RED2;for(let i=0;i<5;i++){const xx=150+i*8;X.fillRect(xx,(lie?0:Math.sin(7-t*14)*30)-14+i*7,22,4)}X.restore()}

// ---------- bil set oppefra (lygter fremad = +x) ----------
function carTop(x,y,ro,s,lights){X.save();X.translate(x,y);X.rotate(ro);X.scale(s,s);
 if(lights){const g=X.createLinearGradient(110,0,560,0);g.addColorStop(0,'rgba(255,244,214,.75)');g.addColorStop(1,'rgba(255,244,214,0)');X.fillStyle=g;X.beginPath();X.moveTo(110,-50);X.lineTo(560,-170);X.lineTo(560,170);X.lineTo(110,50);X.fill()}
 fillP([[-120,-60],[110,-60],[126,-40],[126,40],[110,60],[-120,60],[-130,40],[-130,-40]],INK,471);
 X.fillStyle='#2b3646';X.fillRect(20,-46,56,92);X.fillRect(-90,-44,40,88);X.fillStyle=SNOW;X.globalAlpha=.85;X.fillRect(-46,-50,60,100);X.globalAlpha=1;
 X.fillStyle=RED;X.fillRect(-132,-52,10,22);X.fillRect(-132,30,10,22);X.fillStyle='rgba(255,244,214,.95)';X.fillRect(120,-50,10,20);X.fillRect(120,30,10,20);X.restore()}

// ---------- snekugle med base og navneskilt ----------
function snowGlobe(cx,cy,r,t,inner){X.save();X.translate(cx,cy);
 fillP([[-r*.82,r*.78],[r*.82,r*.78],[r*.98,r*1.22],[-r*.98,r*1.22]],INK,481);X.fillStyle=CREAM;X.font=`${Math.round(r*.2)}px Anton`;X.textAlign='center';X.fillText('5IFTY5IVE × S1',0,r*1.08);
 X.save();X.beginPath();X.arc(0,0,r,0,TAU);X.clip();X.fillStyle='#1a2533';X.fillRect(-r,-r,2*r,2*r);if(inner)inner(r);
 X.fillStyle=SNOW;for(let i=0;i<70;i++){const q=R(i*17+5),a=q()*TAU+t*(1+q()*2)*(q()<.5?1:-1),d=r*(.15+q()*.8);X.globalAlpha=.9;X.beginPath();X.arc(Math.cos(a)*d,Math.sin(a)*d*.9+((t*60+q()*200)%60),2+q()*4,0,TAU);X.fill()}X.globalAlpha=1;X.restore();
 X.strokeStyle='rgba(230,240,245,.9)';X.lineWidth=8;X.beginPath();X.arc(0,0,r,0,TAU);X.stroke();X.strokeStyle='rgba(255,255,255,.6)';X.lineWidth=14;X.beginPath();X.arc(0,0,r*.82,-2.6,-1.9);X.stroke();X.restore()}

// ---------- dokument med overskrift ----------
function docSheet(cx,cy,s,ro,title){X.save();X.translate(cx,cy);X.rotate(ro);X.scale(s,s);fillP([[-260,-340],[260,-340],[260,340],[-260,340]],WP,491);
 X.fillStyle=INK;X.font='76px Anton';X.textAlign='center';X.fillText(title,0,-230);X.fillRect(-200,-200,400,6);X.fillStyle='#9aa6b0';for(let i=0;i<8;i++)X.fillRect(-200,-150+i*52,i%3==2?250:400,12);X.restore()}
function stamp(cx,cy,s,ro,txt){X.save();X.translate(cx,cy);X.rotate(ro);X.scale(s,s);X.strokeStyle=RED;X.lineWidth=14;rp([[-250,-80],[250,-80],[250,80],[-250,80]],495,1.5);X.stroke();
 X.fillStyle=RED;X.font='120px Anton';X.textAlign='center';X.textBaseline='middle';X.fillText(txt,0,8);X.globalCompositeOperation='destination-out';X.fillStyle=HT;X.globalAlpha=.35;X.fillRect(-260,-90,520,180);X.restore()}

// ---------- polaroid ----------
function polaroid(cx,cy,s,ro,inner){X.save();X.translate(cx,cy);X.rotate(ro);X.scale(s,s);fillP([[-200,-230],[200,-230],[200,250],[-200,250]],WP,501);
 X.save();X.beginPath();X.rect(-170,-200,340,340);X.clip();X.fillStyle='#202a38';X.fillRect(-170,-200,340,340);if(inner)inner();X.restore();X.restore()}

// ---------- vægkalender (måned øverst, dagenes gitter, én dag i rødt) ----------
function calPage(w,h,month,red){fillP([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]],WP,511);X.fillStyle=red?RED:INK;X.fillRect(-w/2,-h/2,w,h*.24);
 X.fillStyle=WP;X.font=`${Math.round(h*.15)}px Anton`;X.textAlign='center';X.textBaseline='middle';X.fillText(month,0,-h/2+h*.125);X.textBaseline='alphabetic';
 X.fillStyle='#8f9aa4';for(let r=0;r<5;r++)for(let c=0;c<7;c++){X.fillRect(-w/2+w*.08+c*w*.123,-h/2+h*.32+r*h*.13,w*.08,h*.07)}}
function calendar(cx,cy,s,t,month,flip,red){X.save();X.translate(cx,cy);X.scale(s,s);const w=520,h=600;
 X.fillStyle=INK;X.beginPath();X.arc(0,-h/2-40,10,0,TAU);X.fill();X.strokeStyle=INK;X.lineWidth=5;X.beginPath();X.moveTo(0,-h/2-40);X.lineTo(-90,-h/2);X.moveTo(0,-h/2-40);X.lineTo(90,-h/2);X.stroke();
 cut(1,{b:10,x:10,y:12});X.fillStyle=WP;X.fillRect(-w/2,-h/2,w,h);cut(0);calPage(w,h,month,red);
 if(flip&&flip.k>0&&flip.k<1){// side der vender op og over (perspektiv-skalering)
  const k=flip.k,sy=Math.cos(k*PI);X.save();X.translate(0,-h/2);X.scale(1,sy);X.translate(0,h/2);if(sy>0)calPage(w,h,flip.from,flip.red);else{X.fillStyle='#cfd6da';X.fillRect(-w/2,-h/2,w,h)}X.restore()}
 X.fillStyle='#2b3646';for(let i=0;i<9;i++)X.fillRect(-w/2+30+i*58,-h/2-12,12,26);X.restore()}
