// OVERVÅGNING – kamera-looket: grønlig sort-hvid CCTV, termisk (ironbow), pixeleret digital zoom, støj ved feed-skift,
// scanlines, rullende bjælke, skærmtekst (REC, kamera, tid), sporingsrammer i rødt. Alt i kode.
const LOOK=(()=>{
 const w=W*SC,h=H*SC,FRAME=FIN.mk(w,h),TMP=FIN.mk(w,h),TX=TMP.getContext('2d',{willReadFrequently:true});
 const SM=FIN.mk(Math.ceil(w/2),Math.ceil(h/2)),SX=SM.getContext('2d');
 const hx=s=>[1,3,5].map(i=>parseInt(s.substr(i,2),16));
 function lut(stops,curve=x=>x){const L=new Uint32Array(256);for(let v=0;v<256;v++){const x=curve(v/255);let j=0;while(j<stops.length-2&&x>stops[j+1][0])j++;
  const [a,ca]=stops[j],[b,cb]=stops[j+1],k=cl((x-a)/(b-a)),A=hx(ca),C=hx(cb),r=Math.round(lerp(A[0],C[0],k)),g=Math.round(lerp(A[1],C[1],k)),bb=Math.round(lerp(A[2],C[2],k));
  L[v]=(255<<24)|(bb<<16)|(g<<8)|r}return L}
 // CCTV: knuste sorte, grønlig mellemtone, næsten hvide højlys
 const LC=lut([[0,'#070c09'],[.18,'#16221a'],[.45,'#4f6a58'],[.72,'#a6bfac'],[1,'#f1fbf2']],x=>Math.pow(x,1.08));
 // termisk "ironbow": koldt = sort/lilla, varmt = rød/orange/gul/hvid
 const LT=lut([[0,'#05030f'],[.2,'#26075e'],[.38,'#7a0f86'],[.52,'#c4224c'],[.66,'#ef5a12'],[.8,'#f8a51e'],[.92,'#fde27a'],[1,'#fffdf0']]);
 function post(x,mode,cv){if(mode==='raw')return;const ww=cv.width,hh=cv.height;let src=x;
  if(mode==='therm'){TX.setTransform(1,0,0,1,0,0);TX.filter=`blur(${(2.2*SC).toFixed(1)}px)`;TX.clearRect(0,0,ww,hh);TX.drawImage(cv,0,0);TX.filter='none';src=TX}
  const d=src.getImageData(0,0,ww,hh),u=new Uint32Array(d.data.buffer),L=mode==='therm'?LT:LC;
  for(let p=0,n=u.length;p<n;p++){const v=u[p];u[p]=L[((v&255)*77+((v>>8)&255)*150+((v>>16)&255)*29)>>8]}
  x.setTransform(1,0,0,1,0,0);x.putImageData(d,0,0)}
 function pixelate(x,cv,px){const ww=cv.width,hh=cv.height,w2=Math.max(8,Math.ceil(ww/px)),h2=Math.max(8,Math.ceil(hh/px));
  SX.setTransform(1,0,0,1,0,0);SX.imageSmoothingEnabled=true;SX.clearRect(0,0,w2,h2);SX.drawImage(cv,0,0,w2,h2);
  x.setTransform(1,0,0,1,0,0);x.imageSmoothingEnabled=false;x.drawImage(SM,0,0,w2,h2,0,0,ww,hh);x.imageSmoothingEnabled=true}
 // støj-felter (forudberegnet)
 const NOI=[...Array(6)].map((_,k)=>{const cv=FIN.mk(216,384),x=cv.getContext('2d'),d=x.createImageData(216,384),r=R(k*991+5);
  for(let y=0;y<384;y++){const band=r()<.08?r()*120:0,off=(r()-.5)*40;for(let xx=0;xx<216;xx++){const v=cl(r()*255*.9+band+off,0,255)|0,p=(y*216+xx)*4;d.data[p]=v*.92;d.data[p+1]=v;d.data[p+2]=v*.94;d.data[p+3]=255}}
  x.putImageData(d,0,0);return cv});
 function noise(ctx,t,a){if(a<=0)return;ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=a;ctx.imageSmoothingEnabled=false;
  const f=Math.floor(t*30+1e-4);ctx.drawImage(NOI[f%6],0,0,216,384,0,0,w,h);
  ctx.imageSmoothingEnabled=true;ctx.restore()}
 // scanlines
 const SLc=FIN.mk(4,Math.max(2,Math.round(4*SC))),slx=SLc.getContext('2d');slx.fillStyle='rgba(0,0,0,.22)';slx.fillRect(0,0,4,Math.max(1,Math.round(2*SC)));const SL=M.createPattern(SLc,'repeat');
 const VIG=FIN.vig(w,h,{pow:1.05});
 function pad(n){return String(n).padStart(2,'0')}
 function clock(i,t){const S=SCENES[i],[hh,mm,ss]=S.clk||[23,41,7],tt=Math.max(0,t-SCN[i]),sec=ss+Math.floor(tt),fr=Math.floor((tt%1)*25);
  const s2=sec%60,m2=mm+Math.floor(sec/60);return`${pad(hh)}:${pad(m2%60)}:${pad(s2)}:${pad(fr)}`}
 function osd(ctx,t,i){const S=SCENES[i];ctx.save();ctx.setTransform(SC,0,0,SC,0,0);ctx.font='46px VT';ctx.textBaseline='alphabetic';ctx.shadowColor='rgba(0,0,0,.9)';ctx.shadowBlur=6*SC;
  // REC blinker på slagene
  const on=(((t-BOFF)/BEAT)%1+1)%1<.55;if(on&&S.mode!=='body'){ctx.fillStyle=RED;ctx.beginPath();ctx.arc(76,190,13,0,TAU);ctx.fill()}
  ctx.fillStyle=OSD;ctx.textAlign='left';ctx.fillText(S.mode==='body'?'● BODYCAM':'REC',S.mode==='body'?60:100,206);
  ctx.fillText(S.cam,60,1866);
  ctx.textAlign='right';ctx.fillText((S.date||'19-12-2026')+'  '+clock(i,t),1020,206);
  if(S.mode==='therm'){// temperaturskala
   const g=ctx.createLinearGradient(0,1240,0,780);[['#05030f',0],['#26075e',.2],['#7a0f86',.38],['#c4224c',.52],['#ef5a12',.66],['#f8a51e',.8],['#fde27a',.92],['#fffdf0',1]].forEach(([c_,k])=>g.addColorStop(k,c_));
   ctx.fillStyle=g;ctx.fillRect(1002,780,22,460);ctx.strokeStyle=OSD;ctx.lineWidth=2;ctx.strokeRect(1002,780,22,460);ctx.font='34px VT';ctx.fillStyle=OSD;ctx.fillText('37°',994,796);ctx.fillText('-4°',994,1238)}
  if(S.tag){ctx.textAlign='right';ctx.font='40px VT';ctx.fillStyle=OSD;ctx.fillText(S.tag,1020,1866)}
  // søger-hjørner
  ctx.strokeStyle='rgba(232,242,232,.75)';ctx.lineWidth=4;ctx.shadowBlur=0;const L=56;
  [[44,236,1,1],[1036,236,-1,1],[44,1810,1,-1],[1036,1810,-1,-1]].forEach(([x,y,sx,sy])=>{ctx.beginPath();ctx.moveTo(x+sx*L,y);ctx.lineTo(x,y);ctx.lineTo(x,y+sy*L);ctx.stroke()});
  ctx.restore()}
 function screen(ctx,t,i){ctx.save();ctx.setTransform(SC,0,0,SC,0,0);
  // rullende bjælke (hele perioder over TOTAL, så loopet passer)
  const per=TOTAL/11,y=((t/per)%1)*(H+500)-250;ctx.globalCompositeOperation='screen';const g=ctx.createLinearGradient(0,y-120,0,y+120);g.addColorStop(0,'rgba(200,255,215,0)');g.addColorStop(.5,'rgba(200,255,215,.07)');g.addColorStop(1,'rgba(200,255,215,0)');ctx.fillStyle=g;ctx.fillRect(0,y-120,W,240);
  ctx.globalCompositeOperation='source-over';ctx.restore();
  ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.fillStyle=SL;ctx.fillRect(0,0,w,h);ctx.restore();
  // mørk bund bag teksten øverst
  ctx.save();ctx.setTransform(SC,0,0,SC,0,0);const tg=ctx.createLinearGradient(0,0,0,780);tg.addColorStop(0,'rgba(0,0,0,.62)');tg.addColorStop(.7,'rgba(0,0,0,.4)');tg.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=tg;ctx.fillRect(0,0,W,780);ctx.restore();
  osd(ctx,t,i)}
 // feed-skift: støj + vandret flænge
 function finish(ctx,t,i){let a=0;for(let j=0;j<SCN.length;j++){const T=SCENES[j].tin;if(T==='feed'){const s=SCN[j];a=Math.max(a,t>=s-.035&&t<s+.1?1:0,t>=s+.1&&t<s+.2?.35:0)}}
  if(t>TOTAL-.07)a=1;
  // spol tilbage: sporingslinjer i de sidste 0,4 s før et 'rew'-skift
  for(let j=0;j<SCN.length;j++)if(SCENES[j].tin==='rew'){const k=lin(t,SCN[j]-.42,SCN[j]);if(k>0&&k<1){ctx.save();ctx.setTransform(SC,0,0,SC,0,0);const r=R(Math.floor(t*30)*13);
   for(let n=0;n<5;n++){const yy=((r()*H+t*2600*(n+1))%H);ctx.globalAlpha=.55;ctx.drawImage(NOI[n%6],0,0,216,10,0,yy,W,18+r()*30)}
   ctx.globalAlpha=1;ctx.font='92px VT';ctx.fillStyle=OSD;ctx.textAlign='center';ctx.shadowColor='rgba(0,0,0,.9)';ctx.shadowBlur=8*SC;ctx.fillText('◀◀ SPOLER',540,1120);ctx.restore()}}
  // efter et feed-skift: et vandret udsnit hopper sidelæns
  for(let j=0;j<SCN.length;j++){const T=SCENES[j].tin;if(T==='feed'||T==='rew'){const k=t-SCN[j];if(k>=.1&&k<.3){const r=R(Math.floor(t*30)*71+j),y0=(500+r()*1000)*SC,hh=(40+r()*140)*SC,dx=(r()-.5)*90*SC;
    ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.drawImage(c,0,y0,w,hh,dx,y0,w,hh);ctx.restore()}}}
  noise(ctx,t,a);
  FIN.grain(ctx,t,w,h,.12,.38,SC);
  ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.globalCompositeOperation='multiply';ctx.drawImage(VIG,0,0);ctx.globalCompositeOperation='source-over';ctx.restore()}
 return{FRAME,post,pixelate,screen,finish,noise,LT,LC}})();

// ---------- sporingsramme (rød) – tegnes i accent-passet ----------
// k: 0..1 (låser på ordet), label: tekst i mærkatet, o.lock: viser LÅST, o.cross: sigtekorn, o.a: alpha
function track(x,y,w,h,k,label,o={}){if(k<=0)return;const e=eo(cl(k)),s=lerp(1.9,1,e),ww=w*s,hh=h*s,a=(o.a??1)*cl(k*4);
 X.save();X.globalAlpha=a;X.strokeStyle=o.col||RED;X.lineWidth=o.lw||6;X.lineCap='square';const L=Math.min(ww,hh)*.24,x0=x-ww/2,y0=y-hh/2,x1=x+ww/2,y1=y+hh/2;
 X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=4*SC;
 [[x0,y0,1,1],[x1,y0,-1,1],[x0,y1,1,-1],[x1,y1,-1,-1]].forEach(([px,py,sx,sy])=>{X.beginPath();X.moveTo(px+sx*L,py);X.lineTo(px,py);X.lineTo(px,py+sy*L);X.stroke()});
 if(o.cross){X.lineWidth=3;X.beginPath();X.moveTo(x-22,y);X.lineTo(x-8,y);X.moveTo(x+8,y);X.lineTo(x+22,y);X.moveTo(x,y-22);X.lineTo(x,y-8);X.moveTo(x,y+8);X.lineTo(x,y+22);X.stroke()}
 X.shadowBlur=0;
 if(label){const fs=o.fs||40;X.font=`${fs}px VT`;const tw=X.measureText(label).width,ly=o.below?y1+8:y0-fs-6;X.fillStyle=o.col||RED;X.fillRect(x0-3,ly,tw+20,fs+2);X.fillStyle='#fff';X.textAlign='left';X.textBaseline='top';X.fillText(label,x0+7,ly+1);X.textBaseline='alphabetic'}
 if(o.lock&&k>=1){const bl=Math.floor((o.t??0)*6)%2===0;if(bl){X.font=`${(o.fs||40)}px VT`;X.fillStyle=o.col||RED;X.textAlign='right';X.textBaseline='top';X.fillText(o.lockTxt||'LÅST',x1,y1+8);X.textBaseline='alphabetic'}}
 X.restore()}
// lille stempel/mærkat (rødt) – accent
function stamp(x,y,txt,k,o={}){if(k<=0)return;const s=lerp(o.s0??2.2,1,eo(cl(k))),fs=o.fs||64;X.save();X.translate(x,y);X.rotate(o.rot??-.08);X.scale(s,s);X.globalAlpha=cl(k*3)*(o.a??1);
 X.font=`${fs}px BSD`;const tw=X.measureText(txt).width;X.strokeStyle=o.col||RED;X.lineWidth=6;X.strokeRect(-tw/2-18,-fs*.62,tw+36,fs*1.12);X.fillStyle=o.col||RED;X.textAlign='center';X.fillText(txt,0,fs*.32);X.restore()}
// PiP: forstørret udsnit i en ramme (digital zoom). draw() tegner scenen igen; (sx,sy) = punktet, z = zoom
function pip(x,y,w,h,sx,sy,z,k,draw,label){if(k<=0)return;const e=eo(cl(k));X.save();X.globalAlpha=1;X.beginPath();X.rect(x,y,w*e,h);X.clip();if(PASS===0){X.fillStyle='#000';X.fillRect(x,y,w,h)}
 X.translate(x+w/2,y+h/2);X.scale(z,z);X.translate(-sx,-sy);draw();X.restore();
 X.save();X.strokeStyle=PASS===1?RED:'#e8f2e8';X.lineWidth=PASS===1?5:3;X.strokeRect(x,y,w*e,h);X.restore();
 if(PASS===1&&label){X.save();X.font='38px VT';X.fillStyle=RED;const tw=X.measureText(label).width;X.fillRect(x,y-40,tw+18,38);X.fillStyle='#fff';X.textBaseline='top';X.fillText(label,x+8,y-39);X.restore()}}
