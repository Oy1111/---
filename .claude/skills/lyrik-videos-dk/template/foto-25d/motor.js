// FOTO-2.5D: motor til lyrik-videoer bygget af RIGTIGE fotos (udklip) i lag med dybde.
// Ikke fuld 3D: hvert foto er et fladt lag med dybde z, kastet skygge, lys, glans og dybdeskarphed. Kameraet glider hen
// over lagene (parallakse). Enkelte ting kan være ægte 3D (masken, en pumpe), renderet i three.js og lagt ind som et lag.
// Bruges fra en side med kontrakten #c, renderAt(t), TOTAL, window.ready, ?scale=  (se index.html).
export const mk=(w,h)=>{const c=document.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c};
export const R=s=>()=>(s=(s*16807)%2147483647)/2147483647;
export const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),lin=(t,a,b)=>clamp((t-a)/(b-a)),eo=u=>1-Math.pow(1-u,3),eio=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
export async function hent(src){const i=new Image();i.src=src;await i.decode();return i}

// ---------- billed-forarbejdning ----------
// beskær et foto (kilde-px) og evt. farvelæg det, så alle fotos i videoen ligner hinanden (samme lys/kontrast)
export function beskaer(img,[x,y,w,h]=[0,0,img.width,img.height],{filter='none',ud=null}={}){const s=ud?ud/w:1,c=mk(w*s,h*s),g=c.getContext('2d');g.filter=filter;g.drawImage(img,x,y,w,h,0,0,c.width,c.height);return c}
// hvid klistermærke-kant om et udklip (som musikvideo-udklippene i R4): alfa-masken stemples rundt i en cirkel
export function kant(img,{px=12,farve='#fff',n=28}={}){const p=Math.ceil(px)+3,c=mk(img.width+2*p,img.height+2*p),x=c.getContext('2d');
 const m=mk(c.width,c.height),mx=m.getContext('2d');for(let i=0;i<n;i++){const a=i/n*Math.PI*2;mx.drawImage(img,p+Math.cos(a)*px,p+Math.sin(a)*px)}
 mx.globalCompositeOperation='source-in';mx.fillStyle=farve;mx.fillRect(0,0,c.width,c.height);x.drawImage(m,0,0);x.drawImage(img,p,p);return c}
// papir-støj (til polaroid-ramme, tape, sedler)
function stoej(w,h,a=10,seed=3){const c=mk(w,h),g=c.getContext('2d'),d=g.createImageData(c.width,c.height),r=R(seed);for(let i=0;i<d.data.length;i+=4){const v=128+(r()-.5)*a*2;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}g.putImageData(d,0,0);return c}
// polaroid: hvid, let gulnet ramme med bred bund, fotoet lidt mat og varmt, valgfri tekst med tusch-agtig Anton
export function polaroid(img,{w=620,ramme=30,bund=140,tekst='',seed=1}={}){const iw=w-2*ramme,ih=iw*img.height/img.width,c=mk(w,ramme+ih+bund),g=c.getContext('2d');
 const pg=g.createLinearGradient(0,0,w,c.height);pg.addColorStop(0,'#f6f3ec');pg.addColorStop(1,'#e9e3d6');g.fillStyle=pg;g.fillRect(0,0,w,c.height);
 g.globalCompositeOperation='multiply';g.globalAlpha=.25;g.drawImage(stoej(w,c.height,14,seed),0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';
 g.filter='contrast(1.06) saturate(.88) sepia(.12)';g.drawImage(img,ramme,ramme,iw,ih);g.filter='none';
 g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=2;g.strokeRect(ramme,ramme,iw,ih);
 const sh=g.createLinearGradient(0,ramme,0,ramme+ih);sh.addColorStop(0,'rgba(255,255,255,.07)');sh.addColorStop(1,'rgba(0,0,0,.12)');g.fillStyle=sh;g.fillRect(ramme,ramme,iw,ih);
 if(tekst){g.fillStyle='rgba(25,25,30,.88)';g.font=`${Math.round(bund*.42)}px Anton`;g.textAlign='center';g.save();g.translate(w/2,ramme+ih+bund*.64);g.rotate(-.02);g.fillText(tekst,0,0);g.restore()}
 return c}
// tape-stykke med flossede ender
export function tape(w=180,h=54,seed=2){const c=mk(w,h),g=c.getContext('2d'),r=R(seed);g.beginPath();g.moveTo(0,0);for(let y=0;y<=h;y+=6)g.lineTo(r()*7,y);for(let x=0;x<=w;x+=40)g.lineTo(x,h-r()*2);for(let y=h;y>=0;y-=6)g.lineTo(w-r()*7,y);g.closePath();
 g.fillStyle='rgba(236,226,196,.72)';g.fill();g.globalCompositeOperation='source-atop';g.globalAlpha=.3;g.drawImage(stoej(w,h,30,seed),0,0);return c}
// knappenål set lidt fra siden (rødt plasthoved med glans)
export function naal(farve='#c8202e',s=46){const c=mk(s,s*1.5),g=c.getContext('2d');g.strokeStyle='#bbb';g.lineWidth=s*.07;g.beginPath();g.moveTo(s*.5,s*.75);g.lineTo(s*.56,s*1.45);g.stroke();
 const rg=g.createRadialGradient(s*.38,s*.3,s*.04,s*.5,s*.42,s*.42);rg.addColorStop(0,'#fff');rg.addColorStop(.18,farve);rg.addColorStop(1,'#4a0a10');g.fillStyle=rg;g.beginPath();g.ellipse(s*.5,s*.42,s*.4,s*.36,0,0,7);g.fill();
 g.fillStyle=farve;g.beginPath();g.ellipse(s*.5,s*.72,s*.2,s*.08,0,0,7);g.fill();return c}

// ---------- kamera og lag ----------
// cam = {x, y, zoom, rot, fokus (z der er skarp), dof (sløring pr. dybdeforskel)}
// lag = {img, x, y (verden, px), z (1 = papirplanet, >1 længere væk, <1 tættere på), w (bredde i px ved z=1), rot, a (alfa), s (skala),
//        loeft (højde over fladen bagved: giver skyggens længde og blødhed), blur, glans (0..1: lys der glider over), flip (0..1: vend om lodret akse), filter}
export function projekter(L,cam,W,H){const k=cam.zoom/(L.z||1),q=k*W/1080;return{k,x:W/2+(L.x-cam.x)*q,y:H/2+(L.y-cam.y)*q}}   // verden-px er 1080-px; skaleres med ?scale
const off=mk(8,8);
export function tegnLag(X,L,cam,S,t=0){if(!L||!L.img||L.a===0)return;const W=S.W,H=S.H,p=projekter(L,cam,W,H),k=p.k;
 const s=(L.s??1),w=L.w*k*s*S.k,h=w*L.img.height/L.img.width,fx=L.flip?Math.cos(L.flip*Math.PI):1;
 const x=W/2+(p.x-W/2)*1,y=p.y;if(x+w<-W*.6||x-w>W*1.6||y+h<-H*.6||y-h>H*1.6)return;
 const dof=Math.abs(1/(L.z||1)-1/(cam.fokus||1))*(cam.dof||0)*S.k,blur=((L.blur||0)*S.k+dof);
 const a=L.a??1;
 // kastet skygge: silhuetten, sort og sløret, forskudt væk fra lyset
 const lf=(L.loeft??8)*S.k*k;if(L.skygge!==false&&lf>0){X.save();X.globalAlpha=a*(L.skyggeA??.55)*clamp(1.15-lf/(260*S.k));X.translate(x+S.lys[0]*lf,y+S.lys[1]*lf);X.rotate(L.rot||0);X.scale(fx,1);
  X.filter=`brightness(0) blur(${(3+lf*.35).toFixed(1)}px)`;X.drawImage(L.img,-w/2,-h/2,w,h);X.restore()}
 X.save();X.globalAlpha=a;X.translate(x,y);X.rotate(L.rot||0);X.scale(fx,1);
 const f=[L.filter||'',blur>.3?`blur(${blur.toFixed(1)}px)`:''].join(' ').trim();X.filter=f||'none';
 if(L.glans){// lys-stribe der glider hen over (kun på selve billedet)
  if(off.width<w+4||off.height<h+4){off.width=Math.ceil(w+4);off.height=Math.ceil(h+4)}const o=off.getContext('2d');o.setTransform(1,0,0,1,0,0);o.globalCompositeOperation='source-over';o.clearRect(0,0,off.width,off.height);o.drawImage(L.img,0,0,w,h);
  o.globalCompositeOperation='source-atop';const ph=((t*.35+(L.glansFase||0))%1.6)-.3,gx=ph*w*1.6-w*.3;const gr=o.createLinearGradient(gx-w*.25,0,gx+w*.25,h*.4);gr.addColorStop(0,'rgba(255,255,255,0)');gr.addColorStop(.5,`rgba(255,255,255,${.38*L.glans})`);gr.addColorStop(1,'rgba(255,255,255,0)');o.fillStyle=gr;o.fillRect(0,0,w,h);
  X.drawImage(off,0,0,w,h,-w/2,-h/2,w,h)}else X.drawImage(L.img,-w/2,-h/2,w,h);
 if(L.flip){const sh=Math.abs(Math.sin(L.flip*Math.PI))*.5;if(sh>.01){X.globalCompositeOperation='source-atop';X.fillStyle=`rgba(0,0,0,${sh})`;X.fillRect(-w/2,-h/2,w,h)}}
 X.restore()}

// lander: genstanden falder ned på fladen (skygge strammes), lille hop. Giver {s, loeft, a} eller null før den kommer.
export function land(t,t0,{dur=.3,fra=1.3,hoejde=90}={}){if(t<t0-dur)return null;const u=clamp((t-(t0-dur))/dur),e=u*u;
 const hop=t>t0?Math.abs(Math.sin((t-t0)*22))*Math.exp(-(t-t0)*11)*.05:0;return{s:fra+(1-fra)*e+hop,loeft:hoejde*(1-e)+hop*120,a:clamp(u*3)}}
// svæv: blidt flydende (til ting der hænger, eller fotos i dis)
export const svaev=(t,ph=0,a=1)=>({dx:Math.sin(t*.9+ph)*6*a,dy:Math.cos(t*.7+ph*1.3)*5*a,rot:Math.sin(t*.6+ph)*.012*a});
// musikvideo-lag: rapperen klippet ud af musikvideoen, frame for frame (udklip.py --video). billeder = liste af udklip
export const videoLag=(billeder,fps=15)=>t=>billeder[Math.floor(t*fps)%billeder.length];

// ---------- lys og finish ----------
// spot: mørk omgivelse + varm lyskegle (multiply), og et svagt skær hvor lyset rammer (screen)
export function spot(X,W,H,{x=.35,y=.25,r=.85,amb='rgb(42,40,46)',farve='rgb(255,236,206)',skaer=.1}={}){X.save();const g=X.createRadialGradient(W*x,H*y,0,W*x,H*y,Math.max(W,H)*r);
 g.addColorStop(0,farve);g.addColorStop(.45,'rgb(200,186,170)');g.addColorStop(1,amb);X.globalCompositeOperation='multiply';X.fillStyle=g;X.fillRect(0,0,W,H);
 if(skaer>0){const s=X.createRadialGradient(W*x,H*y,0,W*x,H*y,Math.max(W,H)*r*.45);s.addColorStop(0,`rgba(255,226,180,${skaer})`);s.addColorStop(1,'rgba(255,226,180,0)');X.globalCompositeOperation='screen';X.fillStyle=s;X.fillRect(0,0,W,H)}X.restore()}
// lysstribe fra et vindue/persienne der glider hen over billedet (stemning)
export function persienne(X,W,H,t,{a=.08,vinkel=-.5,n=5}={}){X.save();X.globalCompositeOperation='screen';X.translate(W/2,H/2);X.rotate(vinkel);for(let i=0;i<n;i++){const y=((i/n+t*.02)%1-.5)*H*1.6;const g=X.createLinearGradient(0,y-60,0,y+60);g.addColorStop(0,'rgba(255,240,210,0)');g.addColorStop(.5,`rgba(255,240,210,${a})`);g.addColorStop(1,'rgba(255,240,210,0)');X.fillStyle=g;X.fillRect(-W*1.2,y-60,W*2.4,120)}X.restore()}
// støvkorn i lyset
export function stoev(X,W,H,t,{n=60,a=.5,seed=5}={}){const r=R(seed);X.save();X.globalCompositeOperation='screen';for(let i=0;i<n;i++){const x0=r()*W,y0=r()*H,sp=.3+r(),ph=r()*9,s=(.8+r()*2.2)*W/1080;
 const x=(x0+Math.sin(t*.4*sp+ph)*40*W/1080+t*8*sp*W/1080)%W,y=(y0+t*14*sp*W/1080+Math.cos(t*.3+ph)*30)%H;X.globalAlpha=a*(.3+.7*Math.abs(Math.sin(t*1.3+ph)));X.fillStyle='#fff3dc';X.beginPath();X.arc(x,y,s,0,7);X.fill()}X.restore()}
