// RØD TUSCH – radiologens noter oven på filmen + farvede undtagelser (blod, Dropbox-logo, patientkort med rapperens foto)
const RED='#ee2b36';
function mkStroke(g,pts,p,w=8,col=RED,a=.95){if(p<=0||pts.length<2)return;let tot=0;const L=[0];for(let i=1;i<pts.length;i++){tot+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);L.push(tot)}
 const lim=tot*cl(p);g.save();g.beginPath();g.moveTo(...pts[0]);for(let i=1;i<pts.length;i++){if(L[i]<=lim)g.lineTo(...pts[i]);else{const k=(lim-L[i-1])/(L[i]-L[i-1]||1);g.lineTo(lerp(pts[i-1][0],pts[i][0],k),lerp(pts[i-1][1],pts[i][1],k));break}}
 g.lineCap='round';g.lineJoin='round';g.globalAlpha*=a;g.strokeStyle=col;g.lineWidth=w;g.shadowColor='rgba(255,40,40,.35)';g.shadowBlur=w*1.2;g.stroke();g.shadowColor='transparent';
 g.globalAlpha*=.35;g.lineWidth=w*.32;g.strokeStyle='#ff9a9a';g.translate(-w*.12,-w*.12);g.stroke();g.restore()}
// håndtegnet ellipse der skyder lidt over (turns>1)
function mkEll(cx,cy,rx,ry,seed=1,turns=1.15,rot=0){const r=FIN.R(Math.floor(seed)+3),a0=-PI*.6+r()*.4,n=48,pts=[],w1=r()*.08,w2=r()*.06;
 for(let i=0;i<=n;i++){const u=i/n,a=a0+u*turns*TAU,k=1+w1*Math.sin(u*7+r())+w2*u;const X=Math.cos(a)*rx*k,Y=Math.sin(a)*ry*k;pts.push([cx+X*Math.cos(rot)-Y*Math.sin(rot),cy+X*Math.sin(rot)+Y*Math.cos(rot)])}return pts}
function mkLine(x1,y1,x2,y2,seed=1,bend=.06){const r=FIN.R(seed),n=12,b=(r()-.5)*2*bend*Math.hypot(x2-x1,y2-y1),pts=[];for(let i=0;i<=n;i++){const u=i/n,o=Math.sin(u*PI)*b;pts.push([lerp(x1,x2,u)-(y2-y1)/Math.hypot(x2-x1,y2-y1||1)*o,lerp(y1,y2,u)+(x2-x1)/Math.hypot(x2-x1,y2-y1||1)*o])}return pts}
function mkArrow(g,x1,y1,x2,y2,p,seed=1,w=8){mkStroke(g,mkLine(x1,y1,x2,y2,seed),lin(p,0,.7),w);const a=Math.atan2(y2-y1,x2-x1),h=Math.min(46,Math.hypot(x2-x1,y2-y1)*.3);
 mkStroke(g,[[x2+Math.cos(a+2.6)*h,y2+Math.sin(a+2.6)*h],[x2,y2],[x2+Math.cos(a-2.6)*h,y2+Math.sin(a-2.6)*h]],lin(p,.7,1),w)}
function mkX(g,cx,cy,r,p,w=10,seed=1){mkStroke(g,mkLine(cx-r,cy-r,cx+r,cy+r,seed,.04),lin(p,0,.5),w);mkStroke(g,mkLine(cx+r,cy-r,cx-r,cy+r,seed+1,.04),lin(p,.5,1),w)}
function mkHeart(cx,cy,s,seed=1){const pts=[],n=40;for(let i=0;i<=n;i++){const a=i/n*TAU;const x=16*Math.pow(Math.sin(a),3),y=-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a));pts.push([cx+x*s/17,cy+y*s/17])}return pts}
function mkBubble(cx,cy,s,seed=1){const pts=mkEll(cx,cy-s*.12,s,s*.72,seed,1.0,0);pts.push([cx-s*.5,cy+s*.5],[cx-s*.7,cy+s*.9],[cx-s*.1,cy+s*.55]);return pts}
// håndskrift: tekst afsløres fra venstre mod højre
function mkText(g,str,x,y,size,p,rot=0,col=RED,align='center'){if(p<=0)return;g.save();g.translate(x,y);g.rotate(rot);g.font=`${size}px PM`;g.textAlign=align;g.textBaseline='middle';
 const w=g.measureText(str).width,x0=align==='center'?-w/2:align==='right'?-w:0;g.beginPath();g.rect(x0-10,-size,(w+20)*cl(p),size*2);g.clip();
 g.fillStyle=col;g.shadowColor='rgba(255,40,40,.4)';g.shadowBlur=10;g.fillText(str,0,0);g.restore()}
// tusch-krusseduller (snak/skøre historier)
function mkScribble(cx,cy,w,h,seed,n=6){const r=FIN.R(seed),pts=[];for(let i=0;i<=n*8;i++){const u=i/(n*8);pts.push([cx-w/2+u*w+Math.sin(u*n*TAU)*w*.06,cy+Math.cos(u*n*TAU+r())*h*.5])}return pts}
// ---------- røde bloddråber (det eneste røde i røntgenbilledet) ----------
function bloodDrop(g,x,y,r,a=1){g.save();g.globalAlpha*=a;g.fillStyle='#c8101c';g.shadowColor='rgba(255,30,30,.55)';g.shadowBlur=r*.8;g.beginPath();g.moveTo(x,y-r*1.9);g.bezierCurveTo(x+r*.9,y-r*.6,x+r,y+r*.2,x,y+r);g.bezierCurveTo(x-r,y+r*.2,x-r*.9,y-r*.6,x,y-r*1.9);g.fill();
 g.globalAlpha*=.5;g.fillStyle='#ff6670';g.beginPath();g.ellipse(x-r*.3,y-r*.1,r*.18,r*.3,-.3,0,TAU);g.fill();g.restore()}
function bloodPool(g,cx,cy,rx,ry,p,seed=5){if(p<=0)return;const r=FIN.R(seed);g.save();g.fillStyle='#b40f1a';g.shadowColor='rgba(255,30,30,.5)';g.shadowBlur=20;g.beginPath();const n=24;
 for(let i=0;i<=n;i++){const a=i/n*TAU,k=(.75+.35*Math.sin(a*3+r()*6))*eo(p);const X=cx+Math.cos(a)*rx*k,Y=cy+Math.sin(a)*ry*k;i?g.lineTo(X,Y):g.moveTo(X,Y)}g.closePath();g.globalAlpha*=.92;g.fill();g.restore()}
// ---------- Dropbox-logo (blå, navnet i teksten) ----------
function dropboxLogo(g,cx,cy,s,a=1){g.save();g.globalAlpha*=a;g.fillStyle='#0061fe';g.shadowColor='rgba(40,120,255,.6)';g.shadowBlur=s*.5;
 const dia=(x,y)=>{g.beginPath();g.moveTo(x,y-s*.5);g.lineTo(x+s*.82,y);g.lineTo(x,y+s*.5);g.lineTo(x-s*.82,y);g.closePath();g.fill()};
 dia(cx-s*.82,cy-s*.5);dia(cx+s*.82,cy-s*.5);dia(cx-s*.82,cy+s*.5);dia(cx+s*.82,cy+s*.5);
 g.beginPath();g.moveTo(cx,cy+s*1.08);g.lineTo(cx+s*.82,cy+s*1.58);g.lineTo(cx,cy+s*2.08);g.lineTo(cx-s*.82,cy+s*1.58);g.closePath();g.fill();g.restore()}
// ---------- patientkort med rapperens foto (brugerens eget billede) ----------
function card(g,x,y,rot,p,w=300){if(p<=0)return;const e=bk(cl(p)),h=w*1.42;g.save();g.translate(x+(1-e)*420,y-(1-e)*60);g.rotate(rot+(1-e)*.35);
 g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=30;g.shadowOffsetY=12;g.fillStyle='#e9ece6';g.beginPath();g.roundRect(-w/2,-h/2,w,h,10);g.fill();g.shadowColor='transparent';
 g.fillStyle='#c62630';g.fillRect(-w/2,-h/2,w,w*.13);g.fillStyle='#fff';g.font=`600 ${w*.075}px MONO6`;g.textAlign='left';g.fillText('PATIENT',-w/2+w*.06,-h/2+w*.092);
 const pw=w*.84,ph=pw*1.05,px=-pw/2,py=-h/2+w*.18;g.save();g.beginPath();g.rect(px,py,pw,ph);g.clip();g.filter='contrast(1.08) saturate(.85)';
 const sw=320,sh=sw*ph/pw;g.drawImage(IMG,90,0,sw,sh,px,py,pw,ph);g.filter='none';g.restore();g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=2;g.strokeRect(px,py,pw,ph);
 g.fillStyle='#121619';g.font=`800 ${w*.19}px BC`;g.textAlign='left';g.fillText('MOWGLI',-w/2+w*.08,py+ph+w*.2);
 g.fillStyle='#4b555c';g.font=`${w*.052}px MONO`;g.fillText('CPH PLATFORM FREESTYLE',-w/2+w*.08,py+ph+w*.29);
 g.fillStyle='#1a1f23';for(let i=0;i<34;i++){const bw=(i*7%3)+1;g.fillRect(-w/2+w*.08+i*w*.024,h/2-w*.14,bw*w*.006,w*.08)}
 // metal-clips
 const cg=g.createLinearGradient(-30,-h/2-34,30,-h/2+30);cg.addColorStop(0,'#e9eef2');cg.addColorStop(.5,'#8d979e');cg.addColorStop(1,'#d7dde1');g.fillStyle=cg;g.beginPath();g.roundRect(-46,-h/2-30,92,58,8);g.fill();
 g.fillStyle='rgba(0,0,0,.35)';g.fillRect(-30,-h/2-14,60,8);g.restore()}
