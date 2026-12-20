// RØNTGEN – ting (tegnes på objekt-laget, kaldes inde i xo(x=>…)). Metal = næsten hvidt, plast/glas = svagt med lys kant, pap = næsten usynligt (kun hæfteklammer lyser).
function rot(x,cx,cy,a,fn){x.save();x.translate(cx,cy);x.rotate(a);fn();x.restore()}
// ---- tælleapparat (klikker) ----
function tally(x,cx,cy,s,val,press=0){rot(x,cx,cy,-.12,()=>{metalD(x,rrP(-.62*s,-.46*s,1.24*s,.92*s,.22*s),.55,s*.03);hole(x,rrP(-.5*s,-.2*s,s,.36*s,.05*s),.55);
 x.fillStyle=XC.metal;x.font=`600 ${.3*s}px MONO6`;x.textAlign='center';x.textBaseline='middle';const str=String(Math.floor(val)).padStart(4,'0').slice(-4);
 for(let i=0;i<4;i++){x.globalAlpha=.95;x.fillText(str[i],(-.375+i*.25)*s,-.01*s);x.globalAlpha=.4;x.fillRect((-.25+i*.25)*s-1.5,-.18*s,3,.34*s)}x.globalAlpha=1;
 metalD(x,rrP(-.12*s,-.7*s+press*.1*s,.24*s,.26*s,.05*s),1,3);metalD(x,ellP(-.62*s,.05*s,.09*s,.09*s),.9,3);
 x.lineWidth=s*.07;x.strokeStyle=XC.metal;x.beginPath();x.arc(0,.66*s,.24*s,0,TAU);x.stroke();screw(x,.42*s,.3*s,10,0,.8);screw(x,-.42*s,.3*s,10,0,.8)})}
// ---- kirurgiske instrumenter ----
function scalpel(x,cx,cy,L,a){rot(x,cx,cy,a,()=>{metalD(x,rrP(0,-L*.035,L*.62,L*.07,L*.02),1,2);x.globalAlpha=.6;x.strokeStyle='rgb(120,130,140)';x.lineWidth=2;for(let i=0;i<9;i++){x.beginPath();x.moveTo(L*(.08+i*.035),-L*.03);x.lineTo(L*(.08+i*.035),L*.03);x.stroke()}x.globalAlpha=1;
 const b=new Path2D();b.moveTo(L*.6,-L*.02);b.lineTo(L*.86,-L*.045);b.quadraticCurveTo(L*1.02,-L*.02,L,L*.035);b.lineTo(L*.6,L*.03);b.closePath();metalD(x,b,1,2)})}
function forceps(x,cx,cy,L,a,op=.1){rot(x,cx,cy,a,()=>{for(const s of[-1,1]){const p=new Path2D();p.moveTo(0,0);p.lineTo(L*.5,s*L*(.06+op*.5));p.lineTo(L,s*L*(.012+op));p.lineTo(L,s*L*(.03+op));p.lineTo(L*.5,s*L*(.09+op*.5));p.lineTo(-L*.02,s*L*.02);p.closePath();metalD(x,p,1,2)}})}
function scissors(x,cx,cy,L,a,op=.12){rot(x,cx,cy,a,()=>{for(const s of[-1,1]){x.save();x.rotate(s*op);const p=new Path2D();p.moveTo(L*.05,0);p.lineTo(L*.62,s*L*.02);p.lineTo(L*.6,s*L*.06);p.lineTo(L*.05,s*L*.05);p.closePath();metalD(x,p,1,2);
 x.lineWidth=L*.035;x.strokeStyle=XC.metal;x.beginPath();x.ellipse(-L*.2,s*L*.1,L*.15,L*.09,0,0,TAU);x.stroke();x.beginPath();x.moveTo(-L*.06,s*L*.06);x.lineTo(L*.06,s*L*.03);x.stroke();x.restore()}metalD(x,ellP(L*.05,0,L*.03,L*.03),1,2)})}
function tray(x,cx,cy,w,h){x.globalAlpha=.32;x.fillStyle=XC.metalM;x.fill(rrP(cx-w/2,cy-h/2,w,h,h*.2));x.globalAlpha=.9;x.lineWidth=7;x.strokeStyle=XC.metal;x.stroke(rrP(cx-w/2,cy-h/2,w,h,h*.2));x.globalAlpha=.5;x.lineWidth=3;x.stroke(rrP(cx-w/2+18,cy-h/2+18,w-36,h-36,h*.15));x.globalAlpha=1}
function ivBag(x,cx,cy,w,h,lvl=.75){const b=crP([[cx-w/2,cy-h/2+20],[cx,cy-h/2],[cx+w/2,cy-h/2+20],[cx+w/2+6,cy+h*.35],[cx+w*.3,cy+h/2],[cx-w*.3,cy+h/2],[cx-w/2-6,cy+h*.35]]);plastD(x,b,.6,3);
 x.save();x.clip(b);x.globalAlpha=.32;x.fillStyle='rgb(140,156,166)';x.fillRect(cx-w,cy+h/2-h*lvl,w*2,h);x.restore();hole(x,ellP(cx,cy-h/2+24,12,8),.8);
 x.lineWidth=5;x.strokeStyle='rgb(190,206,216)';x.globalAlpha=.8;x.beginPath();x.moveTo(cx-14,cy+h/2);x.lineTo(cx-14,cy+h/2+40);x.moveTo(cx+14,cy+h/2);x.lineTo(cx+14,cy+h/2+30);x.stroke();x.globalAlpha=1}
// ---- briks / seng / stol ----
function couch(x,cx,cy,w){const h=w*.16;x.globalAlpha=.28;x.fillStyle='rgb(130,140,150)';x.fill(rrP(cx-w/2,cy-h/2,w,h,14));x.globalAlpha=.7;x.lineWidth=4;x.strokeStyle='rgb(190,200,208)';x.stroke(rrP(cx-w/2,cy-h/2,w,h,14));x.globalAlpha=1;
 for(let i=0;i<9;i++){const sx=cx-w/2+w*.08+i*w*.105;spring(x,sx,cy-h*.38,sx,cy+h*.38,h*.17,5,2.6,.9)}
 // ryglæn (svunget)
 const br=crP([[cx-w/2,cy-h/2],[cx-w/2-w*.05,cy-h*2.2],[cx-w/2+w*.08,cy-h*2.8],[cx-w/2+w*.14,cy-h*2.4],[cx-w/2+w*.1,cy-h*.6]]);plastD(x,br,.45,3);for(let i=0;i<4;i++)spring(x,cx-w/2+w*.02,cy-h*(.7+i*.48),cx-w/2+w*.09,cy-h*(.7+i*.48),h*.1,4,2,.7);
 for(const lx of[cx-w*.42,cx+w*.42]){metalS(x,[[lx,cy+h/2],[lx+(lx<cx?-14:14),cy+h/2+60]],10);metalD(x,ellP(lx+(lx<cx?-14:14),cy+h/2+68,13,13),1,2)}}
function bed(x,cx,cy,w){const h=w*.11;metalS(x,[[cx-w/2,cy-h*2.4],[cx-w/2,cy+h*2.2]],12);metalS(x,[[cx+w/2,cy-h*1.4],[cx+w/2,cy+h*2.2]],12);metalS(x,[[cx-w/2,cy],[cx+w/2,cy]],9);metalS(x,[[cx-w/2,cy+h],[cx+w/2,cy+h]],9);
 x.globalAlpha=.6;x.lineWidth=2;x.strokeStyle=XC.metal;for(let i=0;i<24;i++){const xx=cx-w/2+i*w/23;x.beginPath();x.moveTo(xx,cy);x.lineTo(xx+w/46,cy+h);x.lineTo(xx+w/23,cy);x.stroke()}x.globalAlpha=1;
 for(const k of[-1,1])for(let i=0;i<3;i++)metalS(x,[[cx+k*w/2,cy-h*(.4+i*.6)],[cx+k*w/2-k*0,cy-h*(.4+i*.6)]],3);
 for(let i=0;i<3;i++){metalS(x,[[cx-w/2,cy-h*(.6+i*.55)],[cx-w/2+0.1,cy-h*(.6+i*.55)]],14)}}
function chair(x,cx,cy,s,F=1){metalS(x,[[cx-F*s*.5,cy-s*1.5],[cx-F*s*.45,cy],[cx+F*s*.5,cy],[cx+F*s*.55,cy+s*1.0]],11);metalS(x,[[cx-F*s*.45,cy],[cx-F*s*.5,cy+s*1.0]],11);
 metalS(x,[[cx-F*s*.5,cy-s*1.5],[cx-F*s*.62,cy-s*1.52]],11);plastD(x,rrP(Math.min(cx-F*s*.5,cx+F*s*.55),cy-s*.08,s*1.05,s*.1,6),.5,3);plastD(x,rrP(cx-F*s*.56-s*.05,cy-s*1.35,s*.12,s*.7,6),.4,3)}
// ---- vækkeur med to klokker ----
function alarm(x,cx,cy,r,t,ring=0){const j=ring*Math.sin(t*90)*.06;rot(x,cx,cy,j,()=>{for(const s of[-1,1]){metalD(x,ellP(s*r*.62,-r*1.02,r*.42,r*.3,s*.5),.85,3);metalS(x,[[s*r*.55,r*.85],[s*r*.75,r*1.2]],10)}
 metalS(x,[[0,-r*1.08],[0,-r*1.32]],8);metalS(x,[[-r*.25,-r*1.3],[r*.25,-r*1.3]],8);const hm=ring?Math.sin(t*90)*r*.3:0;metalS(x,[[0,-r*.95],[hm,-r*1.25]],6);metalD(x,ellP(hm,-r*1.27,10,10),1,2);
 x.globalAlpha=.4;x.fillStyle=XC.metalM;x.beginPath();x.arc(0,0,r,0,TAU);x.fill();x.globalAlpha=1;x.lineWidth=r*.1;x.strokeStyle=XC.metal;x.beginPath();x.arc(0,0,r,0,TAU);x.stroke();
 gear(x,-r*.25,r*.2,r*.32,12,t*2,.55);gear(x,r*.3,-r*.1,r*.26,10,-t*2.4,.55);gear(x,r*.05,-r*.42,r*.18,8,t*3,.5);
 x.globalAlpha=.8;for(let i=0;i<12;i++){const a=i/12*TAU;metalS(x,[[Math.cos(a)*r*.78,Math.sin(a)*r*.78],[Math.cos(a)*r*.88,Math.sin(a)*r*.88]],i%3?3:6)}x.globalAlpha=1})}
function hands(x,cx,cy,r,ha,ma){metalS(x,[[cx,cy],[cx+Math.sin(ha)*r*.5,cy-Math.cos(ha)*r*.5]],r*.07);metalS(x,[[cx,cy],[cx+Math.sin(ma)*r*.78,cy-Math.cos(ma)*r*.78]],r*.04);metalD(x,ellP(cx,cy,r*.06,r*.06),1,2)}
// ---- krone ----
function crown(x,cx,cy,w,a=0){rot(x,cx,cy,a,()=>{const h=w*.55,p=new Path2D();p.moveTo(-w/2,h*.35);p.lineTo(-w/2,-h*.2);p.lineTo(-w*.3,h*.05);p.lineTo(-w*.15,-h*.5);p.lineTo(0,0);p.lineTo(w*.15,-h*.5);p.lineTo(w*.3,h*.05);p.lineTo(w/2,-h*.2);p.lineTo(w/2,h*.35);p.closePath();
 metalD(x,p,1,4);for(const [u,v] of[[-.15,-.5],[.15,-.5],[-.5,-.2],[.5,-.2]])metalD(x,ellP(u*w,v*h-10,9,9),1,2);x.globalAlpha=.9;x.fillStyle='rgb(255,255,255)';x.fillRect(-w/2,h*.2,w,h*.12);x.globalAlpha=1;
 for(let i=0;i<3;i++)hole(x,ellP((-.25+i*.25)*w,h*.08,w*.045,w*.06),.6)})}
// ---- vægur ----
function wallClock(x,cx,cy,r,ha,ma,gr=0){x.globalAlpha=.25;x.fillStyle=XC.metalM;x.beginPath();x.arc(cx,cy,r,0,TAU);x.fill();x.globalAlpha=1;x.lineWidth=r*.07;x.strokeStyle=XC.metal;x.beginPath();x.arc(cx,cy,r,0,TAU);x.stroke();
 x.globalAlpha=.6;x.lineWidth=r*.02;x.beginPath();x.arc(cx,cy,r*.9,0,TAU);x.stroke();x.globalAlpha=1;
 gear(x,cx-r*.3,cy+r*.25,r*.3,14,gr,.5);gear(x,cx+r*.28,cy+r*.3,r*.22,10,-gr*1.4,.5);gear(x,cx+r*.05,cy-r*.3,r*.26,12,gr*1.2,.45);gear(x,cx-r*.35,cy-r*.3,r*.14,8,-gr*2,.45);
 for(let i=0;i<60;i++){const a=i/60*TAU,l=i%5?.05:.11;x.globalAlpha=i%5?.6:1;metalS(x,[[cx+Math.cos(a)*r*.84,cy+Math.sin(a)*r*.84],[cx+Math.cos(a)*r*(.84-l),cy+Math.sin(a)*r*(.84-l)]],i%5?3:8)}x.globalAlpha=1;hands(x,cx,cy,r,ha,ma)}
// ---- reagensglas, glas, pille ----
function tube(x,cx,cy,h,w,lvl,a=0,seed=1,t=0,fizz=0){rot(x,cx,cy,a,()=>{const p=new Path2D();p.moveTo(-w/2,-h/2);p.lineTo(-w/2,h/2-w/2);p.arc(0,h/2-w/2,w/2,PI,0,true);p.lineTo(w/2,-h/2);
 x.save();x.clip(p);x.globalAlpha=.42;x.fillStyle='rgb(150,170,182)';const ly=h/2-h*lvl;x.fillRect(-w,ly,w*2,h);x.globalAlpha=.9;x.strokeStyle=XC.boneE;x.lineWidth=3;x.beginPath();x.ellipse(0,ly,w/2,w*.12,0,0,TAU);x.stroke();
 const r=FIN.R(seed);for(let i=0;i<10+fizz*20;i++){const bx=(r()-.5)*w*.75,sp=40+r()*80,by=h/2-((t*sp+r()*h)%(h*lvl));x.globalAlpha=.8;x.lineWidth=2;x.beginPath();x.arc(bx,by,2+r()*5,0,TAU);x.stroke()}x.restore();
 x.globalAlpha=1;x.lineWidth=5;x.strokeStyle=XC.glassE;x.stroke(p);x.globalAlpha=.4;x.lineWidth=3;x.beginPath();x.moveTo(-w/2+8,-h/2+10);x.lineTo(-w/2+8,h/2-w*.6);x.stroke();x.globalAlpha=.9;x.lineWidth=7;x.beginPath();x.moveTo(-w/2-6,-h/2);x.lineTo(w/2+6,-h/2);x.stroke();x.globalAlpha=1})}
function rack(x,cx,cy,w,h){x.globalAlpha=.85;metalS(x,[[cx-w/2,cy+h/2],[cx-w/2,cy-h/2],[cx+w/2,cy-h/2],[cx+w/2,cy+h/2]],7);metalS(x,[[cx-w/2,cy-h*.1],[cx+w/2,cy-h*.1]],5);metalS(x,[[cx-w/2-20,cy+h/2],[cx+w/2+20,cy+h/2]],9);x.globalAlpha=1}
function highball(x,cx,cy,w,h,lvl,t=0,fizz=0,ice=1){const p=new Path2D();p.moveTo(cx-w/2,cy-h/2);p.lineTo(cx-w*.44,cy+h/2);p.lineTo(cx+w*.44,cy+h/2);p.lineTo(cx+w/2,cy-h/2);
 x.save();x.clip(p);const ly=cy+h/2-h*lvl;x.globalAlpha=.38;x.fillStyle='rgb(140,158,170)';x.fillRect(cx-w,ly,w*2,h*2);x.globalAlpha=.9;x.strokeStyle=XC.boneE;x.lineWidth=3;x.beginPath();x.moveTo(cx-w,ly);x.lineTo(cx+w,ly);x.stroke();
 const r=FIN.R(4);for(let i=0;i<(ice?4:0);i++){const ix=cx+(r()-.5)*w*.6,iy=Math.max(ly+30,cy-h*.2+i*h*.17)+Math.sin(t*3+i)*4;x.globalAlpha=.55;x.lineWidth=3;x.save();x.translate(ix,iy);x.rotate(r()*1.5+Math.sin(t+i)*.1);x.strokeRect(-w*.14,-w*.14,w*.28,w*.28);x.globalAlpha=.15;x.fillStyle='#fff';x.fillRect(-w*.14,-w*.14,w*.28,w*.28);x.restore()}
 for(let i=0;i<fizz*40;i++){const bx=cx+(r()-.5)*w*.8,sp=60+r()*120,hh=Math.max(1,cy+h/2-ly),by=cy+h/2-((t*sp+r()*hh)%hh);x.globalAlpha=.85;x.lineWidth=2;x.beginPath();x.arc(bx,by,2+r()*4,0,TAU);x.stroke()}x.restore();
 x.globalAlpha=1;x.lineWidth=6;x.strokeStyle=XC.glassE;x.stroke(p);x.globalAlpha=.75;x.fillStyle='rgb(170,186,196)';x.fillRect(cx-w*.44,cy+h/2-h*.08,w*.88,h*.08);x.globalAlpha=1}
function pill(x,cx,cy,L,a){rot(x,cx,cy,a,()=>{const r=L*.22;const p=rrP(-L/2,-r,L,2*r,r);x.globalAlpha=.75;x.fillStyle='rgb(200,214,224)';x.fill(p);x.globalAlpha=1;x.lineWidth=3;x.strokeStyle=XC.metal;x.stroke(p);x.beginPath();x.moveTo(0,-r);x.lineTo(0,r);x.stroke()})}
// ---- fod (fra siden) ----
function footB(x,cx,cy,s,a=0,F=1){rot(x,cx,cy,a,()=>{x.scale(F,1);boneD(x,crP([[-.55*s,-.05*s],[-.35*s,-.3*s],[-.1*s,-.28*s],[-.05*s,.05*s],[-.45*s,.12*s]]),{w:s*.03});boneD(x,ellP(-.1*s,-.42*s,.18*s,.13*s),{w:s*.03});
 for(let i=0;i<5;i++){const y0=-.18*s+i*.05*s;boneD(x,lbP(.05*s,y0,.62*s,y0+.12*s+i*.02*s,s*.07,1.6,1.4),{w:s*.02});boneD(x,lbP(.68*s,y0+.14*s+i*.02*s,.86*s,y0+.2*s+i*.02*s,s*.06,1.4,1.3),{w:s*.02})}
 boneD(x,lbP(-.15*s,-.55*s,-.2*s,-1.4*s,.16*s,1.6,1.5),{w:s*.03})})}
// ---- mikrofon ----
function mic(x,cx,cy,L,a){rot(x,cx,cy,a,()=>{const R=L*.2;x.globalAlpha=.45;x.fillStyle=XC.metalM;x.beginPath();x.arc(0,0,R,0,TAU);x.fill();x.globalAlpha=.85;x.lineWidth=2;x.strokeStyle=XC.metal;
 x.save();x.beginPath();x.arc(0,0,R,0,TAU);x.clip();for(let i=-8;i<=8;i++){x.beginPath();x.moveTo(-R,i*R/8);x.lineTo(R,i*R/8+R*.3);x.moveTo(i*R/8,-R);x.lineTo(i*R/8-R*.3,R);x.stroke()}x.restore();
 x.globalAlpha=1;x.lineWidth=6;x.beginPath();x.arc(0,0,R,0,TAU);x.stroke();metalD(x,rrP(-R*.35,-R*.3,R*.7,R*.6,6),1,2);
 const b=new Path2D();b.moveTo(R*.75,-R*.62);b.lineTo(L,-R*.32);b.lineTo(L,R*.32);b.lineTo(R*.75,R*.62);b.closePath();x.globalAlpha=.45;x.fillStyle=XC.metalM;x.fill(b);x.globalAlpha=1;x.lineWidth=5;x.stroke(b);
 pcb(x,R*1.1,-R*.18,L*.45,R*.36,7,.8);for(let i=0;i<3;i++)metalS(x,[[L-R*.1,(i-1)*R*.15],[L+R*.05,(i-1)*R*.15]],5)})}
// ---- pap (næsten usynligt – kun hæfteklammer og tape lyser) ----
function box(x,cx,cy,w,h,seed=1,lid=0){x.globalAlpha=.16;x.fillStyle='rgb(150,160,168)';x.fillRect(cx-w/2,cy-h/2,w,h);x.globalAlpha=.5;x.lineWidth=4;x.strokeStyle='rgb(170,180,188)';x.strokeRect(cx-w/2,cy-h/2,w,h);
 x.globalAlpha=.35;x.beginPath();x.moveTo(cx-w/2,cy-h/2);x.lineTo(cx-w/2-lid*w*.25,cy-h/2-lid*h*.4);x.lineTo(cx-lid*w*.05,cy-h/2-lid*h*.5);x.moveTo(cx+w/2,cy-h/2);x.lineTo(cx+w/2+lid*w*.25,cy-h/2-lid*h*.4);x.lineTo(cx+lid*w*.05,cy-h/2-lid*h*.5);x.stroke();
 x.globalAlpha=1;const r=FIN.R(seed);for(let i=0;i<6;i++){const sx=i<3?cx-w/2+8:cx+w/2-8,sy=cy-h/2+20+r()*(h-40);metalS(x,[[sx-5,sy-14],[sx+5,sy-14]],4);metalS(x,[[sx-5,sy-14],[sx-5,sy-4]],3);metalS(x,[[sx+5,sy-14],[sx+5,sy-4]],3)}x.globalAlpha=1}
// ---- timeglas ----
function hourglass(x,cx,cy,h,top,t=0){const w=h*.42;for(const s of[-1,1])plastD(x,rrP(cx+s*w*.62-10,cy-h/2,20,h,6),.55,3);plastD(x,rrP(cx-w*.75,cy-h/2-24,w*1.5,26,8),.6,3);plastD(x,rrP(cx-w*.75,cy+h/2-2,w*1.5,26,8),.6,3);
 const bulb=s=>{const p=new Path2D();p.moveTo(cx-w*.5,cy+s*h*.46);p.bezierCurveTo(cx-w*.55,cy+s*h*.1,cx-w*.06,cy+s*h*.08,cx-w*.04,cy);p.lineTo(cx+w*.04,cy);p.bezierCurveTo(cx+w*.06,cy+s*h*.08,cx+w*.55,cy+s*h*.1,cx+w*.5,cy+s*h*.46);p.closePath();return p};
 const sand=(p,yy,dir)=>{x.save();x.clip(p);x.globalAlpha=.85;x.fillStyle='rgb(196,210,220)';dir<0?x.fillRect(cx-w,yy,w*2,h):x.fillRect(cx-w,yy,w*2,h);x.restore()};
 const bt=bulb(-1),bb=bulb(1);sand(bt,cy-h*.44*top,-1);const lv=1-top;x.save();x.clip(bb);x.globalAlpha=.85;x.fillStyle='rgb(196,210,220)';x.beginPath();x.moveTo(cx-w,cy+h*.46);x.lineTo(cx-w,cy+h*.46-h*.3*lv);x.lineTo(cx,cy+h*.46-h*.42*lv);x.lineTo(cx+w,cy+h*.46-h*.3*lv);x.lineTo(cx+w,cy+h*.46);x.fill();x.restore();
 if(top>.01&&top<.99){x.globalAlpha=.9;x.strokeStyle='rgb(210,222,230)';x.lineWidth=4;x.beginPath();x.moveTo(cx,cy);x.lineTo(cx+Math.sin(t*40)*1.5,cy+h*.44-h*.4*lv);x.stroke();x.globalAlpha=1}
 for(const p of[bt,bb]){x.lineWidth=5;x.strokeStyle=XC.glassE;x.globalAlpha=.9;x.stroke(p);x.globalAlpha=1}}
// ---- boksehandske (blødt væv + knytnæve indeni) ----
function gloveSoft(wx,wy,a,s,al=1){const p=new Path2D();p.ellipse(wx+Math.cos(a)*s*.75,wy+Math.sin(a)*s*.75,s*.78,s*.6,a,0,TAU);softT(p,.95*al,8,'rgb(70,88,100)');
 const c=new Path2D();c.ellipse(wx-Math.cos(a)*s*.05,wy-Math.sin(a)*s*.05,s*.45,s*.42,a,0,TAU);softT(c,.6*al,8,'rgb(70,88,100)')}
function gloveLines(x,wx,wy,a,s){rot(x,wx,wy,a,()=>{x.globalAlpha=.5;x.lineWidth=3;x.strokeStyle='rgb(190,206,216)';x.beginPath();x.ellipse(s*.75,0,s*.78,s*.6,0,0,TAU);x.stroke();x.globalAlpha=.8;for(let i=0;i<4;i++){metalS(x,[[-s*.15+i*s*.12,-s*.3],[-s*.1+i*s*.12,s*.3]],3)}x.globalAlpha=1})}
// ---- sut ----
function pacifier(x,cx,cy,s,a){rot(x,cx,cy,a,()=>{x.lineWidth=s*.09;x.strokeStyle='rgb(215,228,236)';x.globalAlpha=.9;x.beginPath();x.arc(-s*.55,0,s*.38,0,TAU);x.stroke();
 const sh=crP([[0,-s*.7],[s*.12,-s*.55],[s*.14,0],[s*.12,s*.55],[0,s*.7],[-s*.08,s*.4],[-s*.08,-s*.4]]);plastD(x,sh,.85,4);hole(x,ellP(s*.04,-s*.38,s*.05,s*.08),.8);hole(x,ellP(s*.04,s*.38,s*.05,s*.08),.8);
 const tt=crP([[s*.12,-s*.16],[s*.5,-s*.24],[s*.82,-s*.14],[s*.86,s*.1],[s*.5,s*.18],[s*.12,s*.14]]);plastD(x,tt,.5,3);metalD(x,ellP(-s*.12,0,s*.1,s*.1),.9,2)})}
// ---- toilet (porcelæn er tæt; vandlåsen ses som en hul kanal) ----
function toilet(x,cx,cy,s){const body=crP([[-.75,-.2],[.85,-.2],[.9,-.1],[.7,.35],[.38,.6],[.3,1.0],[-.5,1.0],[-.45,.6],[-.75,.25]].map(([u,v])=>[cx+u*s,cy+v*s]),true,.3);
 x.globalAlpha=.75;x.fillStyle='rgb(150,166,176)';x.fill(body);x.globalAlpha=1;x.lineWidth=8;x.strokeStyle=XC.metal;x.stroke(body);
 const bowl=crP([[-.62,-.12],[.75,-.12],[.55,.3],[.2,.45],[-.15,.42]].map(([u,v])=>[cx+u*s,cy+v*s]),true,.4);hole(x,bowl,.75);x.lineWidth=5;x.globalAlpha=.9;x.stroke(bowl);
 const trap=[[-.05,.42],[-.25,.55],[-.2,.72],[.1,.7],[.15,.55],[-.05,.6],[-.3,.85],[-.45,.95]].map(([u,v])=>[cx+u*s,cy+v*s]);x.save();x.globalCompositeOperation='destination-out';x.lineWidth=s*.09;x.globalAlpha=.7;x.stroke(crP(trap,false));x.restore();
 x.globalAlpha=.9;x.lineWidth=3;x.stroke(crP(trap,false));
 const tank=rrP(cx-.85*s,cy-1.05*s,.42*s,.82*s,.06*s);x.globalAlpha=.6;x.fillStyle='rgb(150,166,176)';x.fill(tank);x.globalAlpha=1;x.lineWidth=7;x.stroke(tank);
 x.globalAlpha=.35;x.fillStyle='rgb(120,140,152)';x.fillRect(cx-.8*s,cy-.7*s,.32*s,.4*s);x.globalAlpha=1;metalS(x,[[cx-.7*s,cy-.6*s],[cx-.55*s,cy-.82*s]],5);metalD(x,ellP(cx-.53*s,cy-.86*s,.07*s,.05*s),1,2);metalS(x,[[cx-.75*s,cy-.95*s],[cx-.75*s,cy-.35*s]],6);
 plastD(x,rrP(cx-.62*s,cy-.32*s,1.42*s,.1*s,.05*s),.7,4)}
// ---- slikkepind ----
function lollipop(x,cx,cy,r,a){rot(x,cx,cy,a,()=>{plastD(x,rrP(-6,0,12,r*2.4,5),.7,2);x.globalAlpha=.7;x.fillStyle='rgb(200,214,224)';x.beginPath();x.arc(0,-r*.1,r,0,TAU);x.fill();x.globalAlpha=1;x.lineWidth=5;x.strokeStyle=XC.metal;x.stroke()})}
// ---- telefon ----
function phoneX(x,cx,cy,w,h,seed=2){const o=rrP(cx-w/2,cy-h/2,w,h,w*.14);x.globalAlpha=.3;x.fillStyle=XC.metalM;x.fill(o);x.globalAlpha=1;x.lineWidth=9;x.strokeStyle=XC.metal;x.stroke(o);
 x.globalAlpha=.6;x.fillStyle='rgb(160,176,188)';x.fillRect(cx-w*.38,cy-h*.12,w*.76,h*.5);x.globalAlpha=.8;x.lineWidth=2;x.strokeStyle=XC.metal;for(let i=1;i<4;i++){x.beginPath();x.moveTo(cx-w*.38,cy-h*.12+i*h*.125);x.lineTo(cx+w*.38,cy-h*.12+i*h*.125);x.stroke()}x.globalAlpha=1;
 pcb(x,cx-w*.38,cy-h*.44,w*.76,h*.28,seed,1);metalD(x,ellP(cx+w*.22,cy-h*.38,w*.1,w*.1),1,4);metalD(x,ellP(cx+w*.22,cy-h*.38,w*.05,w*.05),1,2);metalD(x,ellP(cx+w*.22,cy-h*.25,w*.1,w*.1),1,4);
 metalD(x,rrP(cx-w*.2,cy+h*.42,w*.4,h*.03,4),1,2);for(const [u,v] of[[-.42,-.46],[.42,-.46],[-.42,.46],[.42,.46]])screw(x,cx+u*w,cy+v*h,10,PI/2,.9);
 x.globalAlpha=.7;x.lineWidth=2;for(let i=0;i<5;i++){x.beginPath();x.ellipse(cx,cy+h*.13,w*(.1+i*.04),w*(.1+i*.04),0,0,TAU);x.stroke()}x.globalAlpha=1}
// ---- clipboard / vinyl ----
function clipboard(x,cx,cy,w,h){x.globalAlpha=.2;x.fillStyle='rgb(150,160,170)';x.fill(rrP(cx-w/2,cy-h/2,w,h,16));x.globalAlpha=.55;x.lineWidth=4;x.strokeStyle='rgb(180,192,200)';x.stroke(rrP(cx-w/2,cy-h/2,w,h,16));x.globalAlpha=1;
 metalD(x,rrP(cx-w*.22,cy-h/2-30,w*.44,70,14),1,4);hole(x,rrP(cx-w*.1,cy-h/2-18,w*.2,22,8),.7);metalS(x,[[cx-w*.18,cy-h/2+40],[cx+w*.18,cy-h/2+40]],6)}
function vinyl(x,cx,cy,r,a){x.globalAlpha=.35;x.fillStyle='rgb(140,156,166)';x.beginPath();x.arc(cx,cy,r,0,TAU);x.fill();x.globalAlpha=.55;x.lineWidth=1.5;x.strokeStyle='rgb(200,214,222)';for(let i=0;i<26;i++){x.beginPath();x.arc(cx,cy,r*(.38+i*.023),0,TAU);x.stroke()}
 x.globalAlpha=1;x.lineWidth=5;x.strokeStyle=XC.metal;x.beginPath();x.arc(cx,cy,r,0,TAU);x.stroke();x.globalAlpha=.5;x.beginPath();x.arc(cx,cy,r*.33,0,TAU);x.stroke();x.globalAlpha=1;hole(x,ellP(cx,cy,r*.04,r*.04),.95);
 x.globalAlpha=.7;x.lineWidth=3;for(let k=0;k<3;k++){const an=a+k*2.1;x.beginPath();x.arc(cx,cy,r*.22,an,an+.6);x.stroke()}x.globalAlpha=1}
// ---- scene: mikrofonstativ, spotlight ----
function micStand(x,bx,by,h,top){metalS(x,[[bx,by],[bx,by-h]],10);for(const s of[-1,0,1])metalS(x,[[bx,by],[bx+s*70,by+40]],8);metalS(x,[[bx,by-h],[top[0],top[1]]],8)}
function spot(x,cx,cy,s,a,on=1){rot(x,cx,cy,a,()=>{metalD(x,rrP(-s*.5,-s*.38,s*1.1,s*.76,s*.1),.6,4);metalD(x,ellP(s*.6,0,s*.12,s*.4),.9,4);x.globalAlpha=on;x.lineWidth=3;x.strokeStyle=XC.metal;x.beginPath();for(let i=0;i<6;i++){x.lineTo(s*.05+i*s*.06,(i%2?-1:1)*s*.08)}x.stroke();x.globalAlpha=1;
 metalS(x,[[-s*.1,-s*.38],[-s*.1,-s*.75]],7);metalS(x,[[-s*.4,-s*.75],[s*.2,-s*.75]],7)})}
// ---- controller ----
function controller(x,cx,cy,s){const o=crP([[-1,-.3],[-.5,-.42],[.5,-.42],[1,-.3],[1.18,.35],[1.05,.62],[.75,.55],[.45,.2],[-.45,.2],[-.75,.55],[-1.05,.62],[-1.18,.35]].map(([u,v])=>[cx+u*s,cy+v*s]),true,.5);
 x.globalAlpha=.3;x.fillStyle='rgb(140,156,168)';x.fill(o);x.globalAlpha=.8;x.lineWidth=5;x.strokeStyle='rgb(200,214,222)';x.stroke(o);x.globalAlpha=1;pcb(x,cx-s*.55,cy-s*.32,s*1.1,s*.45,11,.95);
 for(const [u,v] of[[-.62,-.06],[.32,.08]]){metalD(x,ellP(cx+u*s,cy+v*s,s*.16,s*.16),.8,4);metalD(x,ellP(cx+u*s,cy+v*s,s*.07,s*.07),1,2)}
 for(const s2 of[-1,1]){metalD(x,ellP(cx+s2*s*.88,cy+s*.3,s*.12,s*.17),.95,3);gear(x,cx+s2*s*.88,cy+s*.3,s*.07,8,0,.7)}
 for(const [u,v] of[[.68,-.2],[.82,-.07],[.54,-.07],[.68,.06]])plastD(x,ellP(cx+u*s,cy+v*s,s*.055,s*.055),.9,3);for(const [u,v] of[[-.7,.3],[.7,.3],[0,.1]])screw(x,cx+u*s,cy+v*s,8,0,.9)}
// ---- SD-kort ----
function sdCard(x,cx,cy,s,a){rot(x,cx,cy,a,()=>{const p=new Path2D();p.moveTo(-s*.5,-s*.7);p.lineTo(s*.25,-s*.7);p.lineTo(s*.5,-s*.45);p.lineTo(s*.5,s*.7);p.lineTo(-s*.5,s*.7);p.closePath();plastD(x,p,.7,3);for(let i=0;i<8;i++)metalD(x,rrP(-s*.42+i*s*.11,-s*.62,s*.07,s*.2,2),1,1);metalD(x,rrP(-s*.3,-s*.2,s*.6,s*.5,4),.8,2)})}
// ---- boksehandske på underarm: skal (læder er tæt nok til at ses som en lys skal) + knytnæve indeni ----
function gloveArm(ex,ey,wx,wy,s,side=1,a=1){const ang=Math.atan2(wy-ey,wx-ex);const L=Math.hypot(wx-ex,wy-ey),nx=-(wy-ey)/L,ny=(wx-ex)/L;
 const arm=new Path2D();arm.moveTo(ex+nx*s*.26,ey+ny*s*.26);arm.lineTo(wx+nx*s*.24,wy+ny*s*.24);arm.lineTo(wx-nx*s*.24,wy-ny*s*.24);arm.lineTo(ex-nx*s*.26,ey-ny*s*.26);arm.closePath();softT(arm,.5*a,14);
 xo(x=>{forearm(x,ex,ey,wx,wy,s);rot(x,wx,wy,ang,()=>{const sh=new Path2D();sh.moveTo(-s*.42,-s*.42);sh.lineTo(-s*.42,s*.42);sh.lineTo(s*.05,s*.46);
  sh.bezierCurveTo(s*.6,s*.72,s*1.32,s*.6,s*1.34,s*.02);sh.bezierCurveTo(s*1.34,-s*.62,s*.62,-s*.78,s*.18,-s*.6*side);sh.bezierCurveTo(s*.05,-s*.85,-s*.25,-s*.72,-s*.1,-s*.46);sh.closePath();
  x.globalAlpha=.7;x.fillStyle='rgb(100,118,130)';x.fill(sh);x.globalAlpha=1;x.lineWidth=s*.07;x.strokeStyle='rgb(214,228,236)';x.stroke(sh);
  x.globalAlpha=.5;x.lineWidth=s*.025;x.beginPath();x.moveTo(-s*.42,-s*.3);x.lineTo(-s*.05,-s*.3);x.moveTo(-s*.42,s*.3);x.lineTo(-s*.05,s*.3);x.stroke();
  x.globalAlpha=.9;x.strokeStyle=XC.metal;x.lineWidth=s*.03;for(let i=0;i<4;i++){x.beginPath();x.moveTo(-s*.36+i*s*.1,-s*.18);x.lineTo(-s*.31+i*s*.1,s*.18);x.stroke()}x.globalAlpha=1});
  handB(x,wx,wy,ang,s*.78,{curl:1,spread:.04,side})},a)}
