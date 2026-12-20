// ASFALT-KRIDT – værktøjskasse. Alt kridt tegnes som polylinjer, der kan tegnes frem (part), "koger" på 2'ere (jt),
// og får asfaltens tænder (tooth-maske, sættes på i panel()). Rigtige ting (kridt, perler, mønter, svamp, blade)
// tegnes oven på kridtet med skygge, der vokser med højden over jorden (2,5D).
const K={w:'#f2efe6',y:'#f6d55c',p:'#f29bb5',b:'#8fd0ef',g:'#9edc8a',o:'#f5a25d',r:'#ef5d5d',v:'#b9a0e8',db:'#6f9be0',br:'#c98b5a',gr:'#b8bcc4',dk:'#1c1d20',gd:'#58b86a'};
let BOIL=0,TIP=null,TIPT=null,T=0;
const hs=n=>{const s=Math.sin(n*12.9898+78.233)*43758.5453;return s-Math.floor(s)};
const D=(a,d=.4)=>eo(lin(T,a,a+d)),Dl=(a,d=.4)=>lin(T,a,a+d);
function hex(c){const n=parseInt(c.slice(1),16);return[n>>16,n>>8&255,n&255]}
function lite(c,k=.45){const[r,g,b]=hex(c);return`rgb(${r+(255-r)*k|0},${g+(255-g)*k|0},${b+(255-b)*k|0})`}
function dark(c,k=.4){const[r,g,b]=hex(c);return`rgb(${r*(1-k)|0},${g*(1-k)|0},${b*(1-k)|0})`}
function jt(p,a=1.2,sd=0){return p.map(([x,y],k)=>[x+(hs(k*1.37+sd+BOIL*7.13)-.5)*2*a,y+(hs(k*2.11+sd*1.7+BOIL*3.77+9)-.5)*2*a])}
function plen(p){let L=0;for(let k=1;k<p.length;k++)L+=Math.hypot(p[k][0]-p[k-1][0],p[k][1]-p[k-1][1]);return L}
function part(p,f){if(f>=1)return p;if(f<=0)return[];const L=plen(p)*f;let acc=0;const out=[p[0]];
 for(let k=1;k<p.length;k++){const d=Math.hypot(p[k][0]-p[k-1][0],p[k][1]-p[k-1][1]);if(acc+d>=L){const q=d?(L-acc)/d:0;out.push([p[k-1][0]+(p[k][0]-p[k-1][0])*q,p[k-1][1]+(p[k][1]-p[k-1][1])*q]);return out}acc+=d;out.push(p[k])}return out}
function path(p,cl){X.beginPath();p.forEach(([x,y],k)=>k?X.lineTo(x,y):X.moveTo(x,y));if(cl)X.closePath()}
// kridtstreg: støvet halo + krop + lysere kerne
function ln(p,col,w=16,f=1,o={}){if(f<=0||!p||p.length<2)return;const pp=part(p,f);if(pp.length<2)return;
 const q=jt(pp,o.j??1.2,o.sd??(p.length*3.1+p[0][0]*.013+p[0][1]*.007)),a=o.a??1;
 X.save();X.lineCap='round';X.lineJoin='round';X.strokeStyle=col;
 X.globalAlpha=a*.2;X.lineWidth=w*1.6;path(q);X.stroke();
 X.globalAlpha=a*.93;X.lineWidth=w;path(q);X.stroke();
 X.globalAlpha=a*.45;X.strokeStyle=lite(col,.6);X.lineWidth=w*.38;path(q);X.stroke();X.restore();
 if(f<1&&!o.notip){const e=q[q.length-1];TIP={x:e[0],y:e[1],c:col}}}
function bb(p){let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const[x,y]of p){if(x<x0)x0=x;if(y<y0)y0=y;if(x>x1)x1=x;if(y>y1)y1=y}return[x0,y0,x1,y1]}
// kridt-fyld: tyndt lag + skraveringsstreger, der skribles ind (f)
function fl(p,col,f=1,o={}){if(f<=0||!p)return;const a=o.a??.6;X.save();path(jt(p,1,(o.sd??0)+5),true);X.clip();const[x0,y0,x1,y1]=bb(p);
 X.globalAlpha=a*.45*Math.min(1,f*2);X.fillStyle=col;X.fillRect(x0-6,y0-6,x1-x0+12,y1-y0+12);
 const ang=o.ang??-.75,sp=o.sp??12,ca=Math.cos(ang),sa=Math.sin(ang),cx=(x0+x1)/2,cy=(y0+y1)/2,R=Math.hypot(x1-x0,y1-y0)/2+10;
 const n=Math.ceil(2*R/sp),m=Math.ceil(n*Math.min(1,f));X.strokeStyle=col;X.lineWidth=o.hw??sp*.55;X.lineCap='round';X.globalAlpha=a;
 for(let k=0;k<m;k++){const d=-R+k*sp+(hs(k+BOIL*3.3)-.5)*3,px=cx-sa*d,py=cy+ca*d;X.beginPath();X.moveTo(px-ca*R,py-sa*R);X.lineTo(px+ca*R,py+sa*R);X.stroke()}
 X.restore()}
// ---------- former (polylinjer) ----------
function circP(cx,cy,r,a0=-PI/2,n=0,ry){n=n||Math.max(22,Math.round(r*.32));ry=ry??r;const p=[];for(let k=0;k<=n;k++){const a=a0+TAU*k/n;p.push([cx+Math.cos(a)*r,cy+Math.sin(a)*ry])}return p}
function arcP(cx,cy,r,a0,a1,n=0,ry){n=n||Math.max(10,Math.round(Math.abs(a1-a0)*r*.06));ry=ry??r;const p=[];for(let k=0;k<=n;k++){const a=a0+(a1-a0)*k/n;p.push([cx+Math.cos(a)*r,cy+Math.sin(a)*ry])}return p}
function bzP(a,b,c,d,n=22){const p=[];for(let k=0;k<=n;k++){const u=k/n,v=1-u;p.push([v*v*v*a[0]+3*v*v*u*b[0]+3*v*u*u*c[0]+u*u*u*d[0],v*v*v*a[1]+3*v*v*u*b[1]+3*v*u*u*c[1]+u*u*u*d[1]])}return p}
function qP(a,c,b,n=16){const p=[];for(let k=0;k<=n;k++){const u=k/n,v=1-u;p.push([v*v*a[0]+2*v*u*c[0]+u*u*b[0],v*v*a[1]+2*v*u*c[1]+u*u*b[1]])}return p}
function crP(pts,n=6,closed=false){const P=closed?[pts[pts.length-1],...pts,pts[0],pts[1]]:[pts[0],...pts,pts[pts.length-1]];const out=[];
 for(let i=1;i<P.length-2;i++){const[p0,p1,p2,p3]=[P[i-1],P[i],P[i+1],P[i+2]];for(let k=0;k<n;k++){const u=k/n,u2=u*u,u3=u2*u;
  out.push([.5*(2*p1[0]+(-p0[0]+p2[0])*u+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*u2+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*u3),.5*(2*p1[1]+(-p0[1]+p2[1])*u+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*u2+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*u3)])}}
 out.push(closed?out[0]:pts[pts.length-1]);return out}
function rectP(x,y,w,h){return[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]]}
function rotP(p,cx,cy,a){const c=Math.cos(a),s=Math.sin(a);return p.map(([x,y])=>[cx+(x-cx)*c-(y-cy)*s,cy+(x-cx)*s+(y-cy)*c])}
function trP(p,dx,dy,s=1,ox=0,oy=0){return p.map(([x,y])=>[ox+(x-ox)*s+dx,oy+(y-oy)*s+dy])}
function heartP(cx,cy,s){const p=[];for(let k=0;k<=56;k++){const a=k/56*TAU,x=16*Math.pow(Math.sin(a),3),y=-(13*Math.cos(a)-5*Math.cos(2*a)-2*Math.cos(3*a)-Math.cos(4*a));p.push([cx+x*s/32,cy+y*s/32+s*.06])}return p}
function starP(cx,cy,r,n=5,ri=.45,a0=-PI/2){const p=[];for(let k=0;k<=n*2;k++){const a=a0+PI*k/n,rr=k%2?r*ri:r;p.push([cx+Math.cos(a)*rr,cy+Math.sin(a)*rr])}return p}
function arrow(p,col,w,f,hl=46){ln(p,col,w,f);if(f>=.92){const a=p[p.length-1],b=p[p.length-2],an=Math.atan2(a[1]-b[1],a[0]-b[0]);const k=lin(f,.92,1);
 ln([[a[0]-Math.cos(an-.5)*hl,a[1]-Math.sin(an-.5)*hl],a,[a[0]-Math.cos(an+.5)*hl,a[1]-Math.sin(an+.5)*hl]],col,w,k,{notip:1})}}
function seq(items,f){const Ls=items.map(it=>it.L??Math.max(1,plen(it.p)));const tot=Ls.reduce((a,b)=>a+b,0);let rem=f*tot;
 items.forEach((it,k)=>{const lf=cl(rem/Ls[k]);rem-=Ls[k];if(lf<=0)return;if(it.fill)fl(it.p,it.fill,lf,it.fo||{});if(it.c)ln(it.p,it.c,it.w||16,lf,it.o||{})})}
// kridt-tekst (etiketter i tegningerne)
function ctxt(s,x,y,sz,col,f=1,o={}){if(f<=0)return;sz*=1.2;X.save();X.translate(x,y);X.rotate(o.rot||0);X.font=`${sz}px CB`;X.textAlign='left';const w=X.measureText(s).width,x0=o.al==='l'?0:o.al==='r'?-w:-w/2;
 if(f<1){X.beginPath();X.rect(x0-10,-sz*1.3,(w+20)*f,sz*1.8);X.clip()}
 X.fillStyle=col;X.globalAlpha=o.a??.95;X.fillText(s,x0+(hs(BOIL+x)-.5)*1.5,0);X.globalAlpha=(o.a??.95)*.35;X.strokeStyle=col;X.lineWidth=2;X.strokeText(s,x0,0);X.restore();return w}
// ---------- kridt-figurer ----------
const PO={
 stand:{h:[0,-268],n:[0,-232],p:[0,-130],le:[-36,-182],lh:[-42,-124],re:[36,-182],rh:[42,-124],lk:[-16,-66],lf:[-24,0],rk:[16,-66],rf:[24,0]},
 push:{h:[60,-238],n:[40,-210],p:[-12,-124],le:[74,-196],lh:[112,-214],re:[78,-180],rh:[116,-198],lk:[-40,-64],lf:[-84,0],rk:[22,-70],rf:[14,0]},
 push2:{h:[60,-238],n:[40,-210],p:[-12,-124],le:[74,-196],lh:[112,-214],re:[78,-180],rh:[116,-198],lk:[-6,-70],lf:[-26,0],rk:[-30,-62],rf:[-80,0]},
 armsUp:{h:[0,-268],n:[0,-232],p:[0,-130],le:[-54,-272],lh:[-70,-328],re:[54,-272],rh:[70,-328],lk:[-20,-66],lf:[-34,0],rk:[20,-66],rf:[34,0]},
 fistUp:{h:[0,-268],n:[0,-232],p:[0,-130],le:[-54,-176],lh:[-24,-138],re:[30,-292],rh:[36,-348],lk:[-20,-66],lf:[-34,0],rk:[20,-66],rf:[34,0]},
 box:{h:[6,-262],n:[4,-228],p:[0,-130],le:[-42,-180],lh:[-16,-234],re:[48,-186],rh:[52,-244],lk:[-24,-64],lf:[-40,0],rk:[22,-66],rf:[38,0]},
 cross:{h:[0,-268],n:[0,-232],p:[0,-130],le:[-36,-186],lh:[24,-176],re:[36,-186],rh:[-24,-168],lk:[-16,-66],lf:[-24,0],rk:[16,-66],rf:[24,0]},
 reach:{h:[6,-266],n:[2,-232],p:[0,-130],le:[-34,-182],lh:[-40,-124],re:[52,-204],rh:[104,-212],lk:[-16,-66],lf:[-24,0],rk:[16,-66],rf:[24,0]},
 point:{h:[4,-268],n:[0,-232],p:[0,-130],le:[-34,-182],lh:[-40,-124],re:[46,-226],rh:[88,-276],lk:[-16,-66],lf:[-24,0],rk:[16,-66],rf:[24,0]},
 sit:{h:[14,-150],n:[6,-118],p:[-12,-28],le:[24,-86],lh:[54,-70],re:[34,-92],rh:[60,-76],lk:[46,-76],lf:[72,0],rk:[54,-70],rf:[84,0]},
 comfort:{h:[-4,-268],n:[0,-232],p:[0,-130],le:[-84,-196],lh:[-150,-160],re:[44,-246],rh:[54,-302],lk:[-16,-66],lf:[-24,0],rk:[16,-66],rf:[24,0]},
};
function poseL(a,b,k){const o={};for(const key in a)o[key]=[lerp(a[key][0],b[key][0],k),lerp(a[key][1],b[key][1],k)];return o}
function fig(x,y,s,pose,col,f=1,o={}){if(f<=0)return;const P=typeof pose==='string'?PO[pose]:pose,fx=o.flip?-1:1,Tp=([px,py])=>[x+px*s*fx,y+py*s];
 const h=Tp(P.h),n=Tp(P.n),p=Tp(P.p),vx=p[0]-n[0],vy=p[1]-n[1],vl=Math.hypot(vx,vy)||1,ux=-vy/vl,uy=vx/vl;
 const sh=(e)=>{const d=(e[0]-n[0])*ux+(e[1]-n[1])*uy,sg=d>=0?1:-1;return[n[0]+ux*24*s*sg,n[1]+uy*24*s*sg+6*s]};
 const torso=[[n[0]+ux*30*s,n[1]+uy*30*s],[p[0]+ux*22*s,p[1]+uy*22*s],[p[0]-ux*22*s,p[1]-uy*22*s],[n[0]-ux*30*s,n[1]-uy*30*s],[n[0]+ux*30*s,n[1]+uy*30*s]];
 const w=(o.w||20)*s,le=Tp(P.le),re=Tp(P.re),sd=o.sd??x*.1;
 seq([{p:circP(h[0],h[1],31*s,-PI/2,26),c:col,w:w*.8,fill:o.hc||col,fo:{a:.55,sd},o:{sd}},
  {p:torso,c:col,w:w*.75,fill:o.tc||col,fo:{a:.62,sd:sd+1},o:{sd:sd+1}},
  {p:[sh(le),le,Tp(P.lh)],c:col,w,o:{sd:sd+2}},{p:[sh(re),re,Tp(P.rh)],c:col,w,o:{sd:sd+3}},
  {p:[p,Tp(P.lk),Tp(P.lf)],c:col,w:w*1.1,o:{sd:sd+4}},{p:[p,Tp(P.rk),Tp(P.rf)],c:col,w:w*1.1,o:{sd:sd+5}}],f);
 if(f>=1){if(o.gloves){for(const hh of[Tp(P.lh),Tp(P.rh)]){fl(circP(hh[0],hh[1],25*s),o.gloves,1,{a:.8});ln(circP(hh[0],hh[1],25*s),o.gloves,9*s,1)}}
  if(o.face){X.save();X.fillStyle=K.dk;X.globalAlpha=.8;X.beginPath();X.arc(h[0]+o.face*13*s*fx,h[1]-4*s,5.5*s,0,TAU);X.fill();X.restore()}}}
// ---------- motiver ----------
function glove(cx,cy,s,flip,col,f){const F=flip?-1:1,M=pp=>pp.map(([x,y])=>[cx+x*s*F,cy+y*s]);
 const body=M([[-40,-78],[20,-92],[78,-66],[104,-14],[96,42],[60,80],[0,90],[-46,72],[-64,24],[-60,-40]]),thumb=M([[-30,-40],[10,-30],[40,-6],[30,16],[-10,6],[-40,-8]]),cuff=M([[-58,-54],[-128,-50],[-134,54],[-62,62]]);
 seq([{p:crP(body,6,true),c:lite(col,.25),w:13*s,fill:col,fo:{a:.85}},{p:[...cuff,cuff[0]],c:lite(col,.25),w:12*s,fill:dark(col,.25),fo:{a:.85}},{p:crP(thumb,5),c:lite(col,.45),w:10*s}],f);
 if(f>=1){ln(M([[-104,-46],[-108,48]]),K.w,13*s,1,{notip:1});ln(M([[30,-70],[70,-40]]),lite(col,.6),8*s,1,{notip:1})}}
function pistolC(cx,cy,s,col,f,rot=0){const sl=[[-110,-48],[120,-48],[124,-14],[-110,-14],[-110,-48]],gr=[[-104,-14],[-40,-14],[-56,96],[-120,92],[-104,-14]],tg=arcP(-14,0,26,PI*.1,PI*.95,10);
 const M=pp=>rotP(pp.map(([x,y])=>[cx+x*s,cy+y*s]),cx,cy,rot);
 seq([{p:M(sl),c:col,w:12*s,fill:K.gr,fo:{a:.55}},{p:M(gr),c:col,w:12*s,fill:K.dk,fo:{a:.9}},{p:M(tg),c:col,w:9*s},{p:M([[96,-48],[96,-60],[106,-60],[106,-48]]),c:col,w:8*s}],f)}
function knifeC(cx,cy,s,col,f,rot=0){const bl=[[-20,-22],[170,-22],[220,-4],[170,14],[-20,14],[-20,-22]],hd=[[-130,-18],[-20,-18],[-20,10],[-130,10],[-130,-18]],gd=[[-26,-36],[-14,-36],[-14,28],[-26,28],[-26,-36]];
 const M=pp=>rotP(pp.map(([x,y])=>[cx+x*s,cy+y*s]),cx,cy,rot);
 seq([{p:M(bl),c:K.w,w:10*s,fill:K.gr,fo:{a:.6}},{p:M(gd),c:K.w,w:9*s},{p:M(hd),c:col,w:11*s,fill:K.br,fo:{a:.85}}],f)}
function bodyOutline(cx,cy,s){const P=[[-192,-30],[-170,-58],[-150,-110],[-128,-165],[-108,-190],[-84,-182],[-92,-150],[-110,-100],[-118,-62],[-40,-56],[40,-52],[110,-80],[190,-118],[238,-140],[262,-124],[244,-100],[180,-62],[120,-18],[180,30],[236,78],[268,92],[262,120],[226,116],[160,72],[90,52],[20,56],[-60,58],[-118,64],[-100,120],[-90,170],[-104,196],[-132,190],[-136,150],[-150,100],[-172,60],[-194,30],[-210,48],[-250,56],[-286,34],[-296,-4],[-284,-40],[-252,-58],[-214,-50]];
 return crP(P.map(([x,y])=>[cx+x*s,cy+y*s]),4,true)}
const CONT=[[[150,860],[300,826],[420,846],[436,900],[384,960],[330,1004],[300,1064],[256,1040],[216,982],[166,940]],[[330,1080],[402,1090],[432,1150],[402,1240],[362,1330],[338,1262],[318,1172]],
 [[520,860],[600,838],[644,880],[604,920],[540,924]],[[520,952],[632,950],[684,1022],[652,1122],[602,1204],[560,1132],[522,1042]],[[656,838],[800,818],[932,858],[952,930],[882,992],[800,1004],[722,962],[662,922]],[[830,1140],[922,1128],[954,1190],[882,1232],[822,1202]]];
function bulbP(cx,cy,r){const a0=PI*.72,a1=PI*2.28;const top=arcP(cx,cy,r,a0,a1,40);const L=[cx+Math.cos(a0)*r,cy+Math.sin(a0)*r],Rr=[cx+Math.cos(a1)*r,cy+Math.sin(a1)*r];
 return[[cx-r*.42,cy+r*1.12],...qP([cx-r*.42,cy+r*1.12],[cx-r*.48,cy+r*.85],L,8),...top,...qP(Rr,[cx+r*.48,cy+r*.85],[cx+r*.42,cy+r*1.12],8)]}
function pinP(cx,cy,r){const a0=PI*.78,a1=PI*2.22;const top=arcP(cx,cy,r,a0,a1,40);const tip=[cx,cy+r*1.95];
 return[tip,...qP(tip,[cx-r*.42,cy+r*1.1],[cx+Math.cos(a0)*r,cy+Math.sin(a0)*r],10),...top,...qP([cx+Math.cos(a1)*r,cy+Math.sin(a1)*r],[cx+r*.42,cy+r*1.1],tip,10)]}
function qmarkP(cx,cy,r){return[...arcP(cx,cy,r,PI*1.05,PI*2.25,26),...qP([cx+Math.cos(PI*2.25)*r,cy+Math.sin(PI*2.25)*r],[cx,cy+r*.9],[cx,cy+r*1.55],10)]}
function flagC(px,py,col,f,tt){const pole=[[px,py+330],[px,py]];const fl0=[];for(let k=0;k<=10;k++){const u=k/10;fl0.push([px+u*230,py+8+Math.sin(u*5-tt*7)*16*u])}
 const fl1=[];for(let k=10;k>=0;k--){const u=k/10;fl1.push([px+u*230,py+150+Math.sin(u*5-tt*7+.6)*16*u])}const P=[...fl0,...fl1,fl0[0]];
 seq([{p:pole,c:K.br,w:14},{p:P,c:col,w:11,fill:col,fo:{a:.55}}],f)}
function houseP(cx,cy,s){return{roof:[[cx-70*s,cy-10*s],[cx,cy-80*s],[cx+70*s,cy-10*s]],body:rectP(cx-55*s,cy-10*s,110*s,90*s),door:rectP(cx-14*s,cy+36*s,28*s,44*s),win:rectP(cx+22*s,cy+8*s,24*s,22*s)}}
// ---------- rigtige ting (2,5D, med skygge) ----------
function shadowBlob(fn,h,blur=4){X.save();X.fillStyle='rgba(6,7,9,.42)';X.filter=`blur(${((blur+h*10)*SC).toFixed(1)}px)`;X.translate(10+h*38,14+h*48);fn();X.fill();X.restore()}
function chalkStick(x,y,col,ang=.78,len=120){const dx=Math.cos(ang),dy=Math.sin(ang),nx=-dy,ny=dx,w0=14,w1=17,ex=x+dx*len,ey=y+dy*len;
 X.save();X.fillStyle='rgba(6,7,9,.4)';X.filter=`blur(${(4*SC).toFixed(1)}px)`;X.beginPath();X.moveTo(x+nx*w0*.7,y+ny*w0*.7);X.lineTo(ex+24+nx*w1,ey+32+ny*w1);X.lineTo(ex+24-nx*w1,ey+32-ny*w1);X.lineTo(x-nx*w0*.7,y-ny*w0*.7);X.closePath();X.fill();X.restore();
 const g=X.createLinearGradient(x+nx*w1,y+ny*w1,x-nx*w1,y-ny*w1);g.addColorStop(0,lite(col,.55));g.addColorStop(.45,col);g.addColorStop(1,dark(col,.38));
 X.save();X.fillStyle=g;X.beginPath();X.moveTo(x+dx*14+nx*w0,y+dy*14+ny*w0);X.lineTo(ex+nx*w1,ey+ny*w1);X.lineTo(ex-nx*w1,ey-ny*w1);X.lineTo(x+dx*14-nx*w0,y+dy*14-ny*w0);
 X.quadraticCurveTo(x-dx*5,y-dy*5,x+dx*14+nx*w0,y+dy*14+ny*w0);X.closePath();X.fill();
 X.fillStyle=lite(col,.28);X.beginPath();X.ellipse(ex,ey,w1*.5,w1,ang,0,TAU);X.fill();
 X.fillStyle=col;for(let k=0;k<7;k++){const a=hs(k+BOIL*5)*TAU,r=8+hs(k*3+BOIL)*18;X.globalAlpha=.55;X.fillRect(x+Math.cos(a)*r,y+Math.sin(a)*r,3,3)}X.restore()}
function stickFlat(x,y,col,ang,len=130){X.save();X.translate(x,y);X.rotate(ang);X.save();X.fillStyle='rgba(6,7,9,.45)';X.filter=`blur(${3*SC}px)`;X.beginPath();X.roundRect(-len/2+6,-15+8,len,30,13);X.fill();X.restore();
 const g=X.createLinearGradient(0,-15,0,15);g.addColorStop(0,lite(col,.5));g.addColorStop(.5,col);g.addColorStop(1,dark(col,.35));X.fillStyle=g;X.beginPath();X.roundRect(-len/2,-15,len,30,13);X.fill();
 X.fillStyle=lite(col,.25);X.beginPath();X.ellipse(len/2-4,0,5,14,0,0,TAU);X.fill();X.restore()}
function pebble(x,y,r,h=0){const s=1+h*.4;shadowBlob(()=>{X.beginPath();X.ellipse(x,y,r*1.05,r*.85,.3,0,TAU)},h,3);
 const g=X.createRadialGradient(x-r*.4*s,y-r*.4*s,r*.1,x,y,r*1.1*s);g.addColorStop(0,'#c9c6bf');g.addColorStop(.6,'#8f8b84');g.addColorStop(1,'#55524e');X.fillStyle=g;X.beginPath();
 for(let k=0;k<=12;k++){const a=k/12*TAU,rr=r*s*(.85+hs(k*1.7)*.25);k?X.lineTo(x+Math.cos(a)*rr,y+Math.sin(a)*rr*.85):X.moveTo(x+Math.cos(a)*rr,y+Math.sin(a)*rr*.85)}X.fill()}
function coin5(x,y,r,h=0){const s=1+h*.45,R=r*s;shadowBlob(()=>{X.beginPath();X.arc(x,y,r,0,TAU)},h,3);
 const g=X.createRadialGradient(x-R*.4,y-R*.45,R*.1,x,y,R);g.addColorStop(0,'#fbfbfb');g.addColorStop(.55,'#c3c6cc');g.addColorStop(1,'#7c8088');X.fillStyle=g;X.beginPath();X.arc(x,y,R,0,TAU);X.arc(x,y,R*.26,0,TAU,true);X.fill('evenodd');
 X.strokeStyle='rgba(70,72,78,.6)';X.lineWidth=R*.06;X.beginPath();X.arc(x,y,R*.86,0,TAU);X.stroke();X.beginPath();X.arc(x,y,R*.34,0,TAU);X.stroke();
 X.fillStyle='rgba(80,82,90,.55)';for(let k=0;k<9;k++){const a=k/9*TAU;X.beginPath();X.arc(x+Math.cos(a)*R*.6,y+Math.sin(a)*R*.6,R*.07,0,TAU);X.fill()}}
function sponge(x,y,rot=0){X.save();X.translate(x,y);X.rotate(rot);
 X.save();X.fillStyle='rgba(6,7,9,.45)';X.filter=`blur(${10*SC}px)`;X.beginPath();X.roundRect(-104+22,-64+30,208,128,24);X.fill();X.restore();
 const g=X.createLinearGradient(0,-64,0,64);g.addColorStop(0,'#ffe58a');g.addColorStop(1,'#d9a92f');X.fillStyle=g;X.beginPath();X.roundRect(-104,-64,208,128,24);X.fill();
 X.fillStyle='rgba(150,96,18,.42)';for(let k=0;k<80;k++){const px=-92+hs(k*1.3)*184,py=-36+hs(k*2.7)*92,r=2+hs(k*5.1)*5.5;X.beginPath();X.ellipse(px,py,r,r*.75,hs(k)*3,0,TAU);X.fill()}
 X.fillStyle='#2f7d45';X.beginPath();X.roundRect(-104,-64,208,28,[24,24,4,4]);X.fill();X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-90,-58,180,7);
 X.fillStyle='rgba(255,255,255,.2)';X.beginPath();X.roundRect(-92,-30,184,16,8);X.fill();X.restore()}
function pearl(x,y,r,h=0){const s=1+h*.4,R=r*s;shadowBlob(()=>{X.beginPath();X.ellipse(x+r*.2,y+r*.3,r,r*.8,0,0,TAU)},h,2);
 const g=X.createRadialGradient(x-R*.35,y-R*.4,R*.05,x,y,R);g.addColorStop(0,'#ffffff');g.addColorStop(.35,'#f4eee8');g.addColorStop(.8,'#cdc1c8');g.addColorStop(1,'#958b98');X.fillStyle=g;X.beginPath();X.arc(x,y,R,0,TAU);X.fill();
 X.save();X.globalAlpha=.22;X.fillStyle='#f7c3d4';X.beginPath();X.arc(x+R*.25,y+R*.3,R*.45,0,TAU);X.fill();X.restore()}
function leaf(x,y,rot,s,h,col){const P=[];for(let k=0;k<=10;k++){const a=k/10*TAU,rr=(k%2?.5:1)*(k===5?.2:1);P.push([Math.cos(a)*rr*48,Math.sin(a)*rr*40])}const Q=crP(P,4,true);
 X.save();X.translate(x,y);X.rotate(rot);const sc=s*(1+h*.4);X.scale(sc,sc);
 X.save();X.fillStyle='rgba(6,7,9,.4)';X.filter=`blur(${((3+h*10)*SC).toFixed(1)}px)`;X.translate((10+h*40)/sc,(14+h*50)/sc);path(Q,true);X.fill();X.restore();
 const g=X.createLinearGradient(-40,-40,40,40);g.addColorStop(0,lite(col,.25));g.addColorStop(1,dark(col,.3));X.fillStyle=g;path(Q,true);X.fill();
 X.strokeStyle=dark(col,.45);X.lineWidth=2.5;X.beginPath();for(let k=0;k<10;k+=2){const a=k/10*TAU;X.moveTo(-50,0);X.lineTo(Math.cos(a)*36,Math.sin(a)*30)}X.moveTo(-50,0);X.lineTo(-70,6);X.stroke();X.restore()}
function marker(x,y,n,h=0){const s=1+h*.4;X.save();X.translate(x,y);X.scale(s,s);
 X.save();X.fillStyle='rgba(6,7,9,.45)';X.filter=`blur(${((4+h*10)*SC).toFixed(1)}px)`;X.translate(14+h*40,18+h*50);X.beginPath();X.moveTo(-52,40);X.lineTo(52,40);X.lineTo(46,-36);X.lineTo(-46,-36);X.closePath();X.fill();X.restore();
 X.fillStyle='#c99a12';X.beginPath();X.moveTo(-46,-36);X.lineTo(46,-36);X.lineTo(40,-52);X.lineTo(-40,-52);X.closePath();X.fill();
 const g=X.createLinearGradient(0,-36,0,40);g.addColorStop(0,'#ffd53d');g.addColorStop(1,'#e8b417');X.fillStyle=g;X.beginPath();X.moveTo(-52,40);X.lineTo(52,40);X.lineTo(46,-36);X.lineTo(-46,-36);X.closePath();X.fill();
 X.fillStyle='#16161a';X.font='58px Anton';X.textAlign='center';X.fillText(String(n),0,26);X.restore()}
function sprout(x,y,g){if(g<=0)return;X.save();X.fillStyle='rgba(10,10,10,.7)';X.beginPath();X.moveTo(x-40,y+6);X.lineTo(x-12,y-3);X.lineTo(x+6,y+4);X.lineTo(x+44,y-2);X.lineTo(x+46,y+3);X.lineTo(x+6,y+9);X.lineTo(x-12,y+3);X.lineTo(x-42,y+10);X.fill();X.restore();
 const top=[x+8*g,y-92*g];X.save();X.strokeStyle='rgba(6,7,9,.35)';X.lineWidth=8;X.filter=`blur(${3*SC}px)`;X.beginPath();X.moveTo(x+12,y+12);X.quadraticCurveTo(x+30,y-30*g+14,top[0]+34,top[1]+40);X.stroke();X.restore();
 X.strokeStyle='#4a9a3c';X.lineWidth=8;X.lineCap='round';X.beginPath();X.moveTo(x,y);X.quadraticCurveTo(x+14,y-46*g,top[0],top[1]);X.stroke();
 const lv=(a,sz)=>{X.save();X.translate(top[0],top[1]);X.rotate(a);const gg=X.createLinearGradient(0,-sz*.4,sz,sz*.4);gg.addColorStop(0,'#8ad35e');gg.addColorStop(1,'#3d8a2e');X.fillStyle=gg;X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(sz*.5,-sz*.42,sz,0);X.quadraticCurveTo(sz*.5,sz*.42,0,0);X.fill();X.strokeStyle='rgba(30,80,20,.6)';X.lineWidth=2;X.beginPath();X.moveTo(0,0);X.lineTo(sz*.85,0);X.stroke();X.restore()};
 lv(-2.5,56*g);lv(-.65,62*g)}
function flashlight(x,y,ang){X.save();X.translate(x,y);X.rotate(ang);X.save();X.fillStyle='rgba(6,7,9,.5)';X.filter=`blur(${8*SC}px)`;X.fillRect(-150+16,-28+22,240,56);X.restore();
 const g=X.createLinearGradient(0,-26,0,26);g.addColorStop(0,'#6b6f78');g.addColorStop(.4,'#2a2c31');g.addColorStop(1,'#121316');X.fillStyle=g;X.beginPath();X.roundRect(-150,-24,180,48,10);X.fill();
 X.fillStyle=g;X.beginPath();X.moveTo(30,-24);X.lineTo(70,-38);X.lineTo(86,-38);X.lineTo(86,38);X.lineTo(70,38);X.lineTo(30,24);X.closePath();X.fill();
 X.fillStyle='#fff6d0';X.beginPath();X.ellipse(86,0,8,34,0,0,TAU);X.fill();X.fillStyle='rgba(255,255,255,.25)';X.fillRect(-140,-18,160,6);X.fillStyle='#b83a2e';X.fillRect(-40,-26,22,8);X.restore()}
function pushpin(x,y,col){X.save();X.fillStyle='rgba(6,7,9,.45)';X.filter=`blur(${4*SC}px)`;X.beginPath();X.arc(x+16,y+22,22,0,TAU);X.fill();X.restore();
 const g=X.createRadialGradient(x-8,y-9,2,x,y,24);g.addColorStop(0,lite(col,.6));g.addColorStop(.5,col);g.addColorStop(1,dark(col,.4));X.fillStyle=g;X.beginPath();X.arc(x,y,24,0,TAU);X.fill();
 X.fillStyle=dark(col,.2);X.beginPath();X.arc(x,y,13,0,TAU);X.fill();X.fillStyle='rgba(255,255,255,.6)';X.beginPath();X.arc(x-8,y-9,5,0,TAU);X.fill()}
