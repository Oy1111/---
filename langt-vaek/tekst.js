const Q=new URLSearchParams(location.search),SC=+(Q.get('scale')||1),FR=Q.get('fr')||'fr',W=1080,H=1920,TOTAL=54.5,LEAD=.04;
const C=document.getElementById('c');C.width=W*SC;C.height=H*SC;const X=C.getContext('2d',{willReadFrequently:false});
const mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>cl((t-a)/(b-a)),lerp=(a,b,k)=>a+(b-a)*k,eo=k=>1-Math.pow(1-cl(k),3),eio=k=>{k=cl(k);return k*k*(3-2*k)},eb=k=>{k=cl(k);const s=1.9;return 1+(s+1)*Math.pow(k-1,3)+s*Math.pow(k-1,2)};
const rnd=s=>{const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// f: 'b' = Anton versaler, 'i' = Playfair kursiv. rækker: [ord, tid, font]
const L=[
 {a:1.62,b:3.60,r:[[['MIN',2.03,'b'],['VEN',2.80,'b']]]},
 {a:3.42,b:6.10,r:[[['siden',3.63,'i']],[['1988',4.05,'b','aar']]],mx:235,y0:150},
 {a:6.45,b:8.75,r:[[['men',6.80,'i'],['hvor',7.18,'i']],[['ER',7.50,'b'],['DU',7.66,'b']],[['nu?',7.88,'i']]]},
 {a:9.42,b:13.35,r:[[['ville',9.78,'i'],['ønske',10.14,'i'],['jeg',10.66,'i']],[["KU'",11.03,'b'],['SE',11.25,'b'],['DIG',11.84,'b','lys']],[['igen',12.27,'i']]]},
 {a:13.50,b:16.05,r:[[['men',13.80,'i'],["du'",14.07,'i'],['så',14.20,'i']],[['LANGT',14.45,'b','vaek'],['VÆK',15.04,'b','vaek']],[['fra',15.38,'i'],['mig',15.65,'i']]]},
 {a:17.40,b:18.84,r:[[['hele',17.66,'i'],['byen',18.05,'i']],[['BRÆNDER',18.44,'b','ild']]]},
 {a:18.84,b:20.50,r:[[['hele',18.92,'i'],['byen',19.25,'i'],['står',19.62,'i'],['i',19.92,'i']],[['FLAMMER',20.06,'b','ild2']]]},
 {a:20.50,b:22.20,out:'aske',z:3.4,r:[[['og',20.53,'i'],['når',20.61,'i']],[['ASKEREGNEN',20.90,'b','aske']],[['rammer',21.65,'i'],['mig',22.03,'i']]]},
 {a:22.20,b:23.55,out:'aske',r:[[['så',22.23,'i'],['brænder',22.42,'i']],[['MINE',22.87,'b'],['RAMMER',23.24,'b','ild']]]},
 {a:23.64,b:25.62,r:[[['mens',23.65,'i'],['jeg',23.89,'i'],['leder',24.10,'i'],['efter',24.49,'i']],[['SANDHEDEN',24.86,'b','lygte']]]},
 {a:25.62,b:27.02,out:'fald',r:[[['prøver',25.72,'i'],["ikk'",26.06,'i'],['at',26.28,'i']],[['FALDE',26.46,'b','fald'],['NED',26.69,'b','fald']]]},
 {a:26.86,b:28.62,r:[[['gik',26.88,'i'],['fra',27.06,'i']],[['DELTID',27.27,'b','f25']],[['til',27.83,'i'],['HALVTID',28.10,'b','f50']]]},
 {a:28.62,b:30.26,r:[[['fra',28.64,'i']],[['FULDTID',28.89,'b','f100']],[['til',29.43,'i'],['ALTID',29.70,'b','altid']]]},
 {a:30.26,b:30.84,r:[[["det'",30.30,'i']],[['VANVID',30.48,'b','van']]]},
 {a:30.84,b:31.92,r:[[['ja',30.86,'i'],["det'",31.08,'i']],[['VANVID',31.24,'b','van2']]]},
 {a:31.92,b:33.32,z:5.2,r:[[['men',32.00,'i'],['jeg',32.22,'i']],[['STÅR',32.41,'b'],['HER',32.65,'b']],[['stadig',32.85,'i']]]},
 {a:33.32,b:34.40,r:[[['OVERFLADISK',33.38,'b','spejl']],[['mig',34.08,'i']]]},
 {a:34.42,b:36.40,r:[[['nej',34.45,'i'],['de',34.67,'i'],['kan',34.83,'i'],["ikk'",35.04,'i'],['se',35.23,'i']],[['DEN',35.42,'b','usyn'],['STOL',35.60,'b','usyn']],[['jeg',35.86,'i'],['sad',36.02,'i'],['i',36.28,'i']]]},
 {a:36.40,b:38.02,r:[[['hvis',36.43,'i'],['det',36.65,'i'],['en',36.85,'i'],['dag',37.03,'i']],[['REGNER',37.28,'b'],['MED',37.62,'b']],[['GULD',37.82,'b','guld']]]},
 {a:38.02,b:39.64,r:[[["så'",38.05,'i'],['det',38.25,'i'],['det',38.43,'i'],['som',38.63,'i'],['jeg',38.84,'i']],[["TA'R",39.01,'b'],['BAD',39.24,'b','guld'],['I',39.48,'b']]]},
 {a:39.64,b:41.18,r:[[['men',39.66,'i'],['de',39.90,'i'],['regner',40.07,'i'],['med',40.45,'i']],[['MIN',40.66,'b'],['VREDE',40.82,'b','vrede']]]},
 {a:41.18,b:42.74,r:[[['skriver',41.20,'i']],[['RIM',41.60,'b'],['MED',41.83,'b'],['HAD',42.05,'b','vrede'],['I',42.30,'b']]],y0:128,mx:200},
 {a:42.74,b:44.16,r:[[['selv',42.82,'i'],['de',43.05,'i'],['fjender',43.24,'i']],[['DU',43.63,'b'],['KENDER',43.82,'b','kold']]]},
 {a:44.16,b:46.02,r:[[['drømmer',44.20,'i'],['om',44.67,'i']],[['GULD',44.84,'b','guld'],['og',45.06,'i']],[["GRØN'",45.23,'b','groen'],['SKOVE',45.60,'b','groen']]]},
 {a:46.02,b:47.62,r:[[['og',46.05,'i'],['hvis',46.20,'i'],['du',46.46,'i'],['gerne',46.62,'i']],[['VIL',47.06,'b'],['MED',47.22,'b'],['DEM',47.44,'b']]]},
 {a:47.62,b:49.34,out:'sov',r:[[['så',47.65,'i'],["burd'",47.84,'i'],['du',48.04,'i']],[["begynd'",48.21,'i'],['at',48.64,'i']],[['SOVE',48.81,'b','sove']]]},
 {a:49.52,b:50.82,r:[[['FESTEN',49.60,'b','fest']],[['den',50.04,'i'],["ta'r",50.23,'i'],['OVER',50.46,'b','fest']]]},
 {a:50.82,b:52.46,r:[[['jeg',50.85,'i'],['får',51.04,'i'],['lov',51.23,'i'],['at',51.47,'i']],[["BAR'",51.64,'b'],["TAG'",51.84,'b']],[['HJEM',52.06,'b','hjem']]]},
];
const GLOW=[[0,'255,150,110'],[8.5,'255,150,110'],[9.8,'255,70,96'],[17.5,'255,70,96'],[17.8,'255,120,30'],[26.4,'255,120,30'],[26.9,'255,60,96'],[36.3,'255,60,96'],[37,'255,176,40'],[39.7,'255,176,40'],[40.7,'255,40,30'],[42.6,'255,40,30'],[43.1,'130,120,255'],[44.4,'130,120,255'],[45.2,'120,230,130'],[49.2,'120,230,130'],[49.6,'255,60,170'],[50.9,'255,60,170'],[51.6,'255,90,80'],[60,'255,90,80']];
const glowAt=t=>{for(let i=0;i<GLOW.length-1;i++){const[a,x]=GLOW[i],[b,y]=GLOW[i+1];if(t>=a&&t<b){const k=(t-a)/(b-a),p=x.split(',').map(Number),q=y.split(',').map(Number);return p.map((v,j)=>Math.round(lerp(v,q[j],k))).join(',')}}return '255,90,80'};
const SHK=[[.04,5],[17.66,16],[18.05,9],[18.44,14],[20.06,16],[24.86,5],[26.69,14],[30.48,10],[31.24,12],[37.82,8],[40.82,12],[42.05,9],[49.61,15],[50.46,8]];
const shake=t=>{let x=0,y=0;for(const[a,p]of SHK)if(t>=a&&t<a+.5){const k=p*Math.exp(-(t-a)/.11);x+=k*Math.sin((t-a)*95+a);y+=k*Math.cos((t-a)*83+a*2)}return[x,y]};
const fnt=(f,s)=>f==='i'?`${s}px Pf`:f==='s'?`${s}px Slab`:`${s}px Anton`;
function layout(){
// --- layout: hver række skaleres til bredden; hele blokken i zonen y 150..690
const MAXW=930;
for(const l of L){
  const sizes=l.r.map(r=>{const big=r.some(w=>w[2]==='b');X.font=fnt('b',100);let wd=0;r.forEach((w,i)=>{X.font=fnt(w[2],w[2]==='i'&&big?62:100);wd+=X.measureText(w[0]).width+(i?(big?24:26):0)});
    if(!big)return Math.min(98,MAXW/wd*100);return Math.min(l.mx||(r.length===1&&r[0][0].length<=4?330:300),MAXW/wd*100)});
  const hs=l.r.map((r,i)=>r.some(w=>w[2]==='b')?sizes[i]*1.13:sizes[i]*1.12);let tot=hs.reduce((a,b)=>a+b,0),k=Math.min(1,560/tot);
  let y=l.y0||Math.max(168,420-tot*k/2);l.w=[];
  l.r.forEach((r,ri)=>{const big=r.some(w=>w[2]==='b'),s=sizes[ri]*k,h=hs[ri]*k;const ms=r.map(w=>{const z=w[2]==='i'&&big?s*.62:s;X.font=fnt(w[2],z);return{w,z,wd:X.measureText(w[0]).width}});const gap=(big?.24:.26)*s;
    let x=W/2-(ms.reduce((a,m)=>a+m.wd,0)+gap*(ms.length-1))/2;const base=y+h*(big?.93:.80);
    for(const m of ms){l.w.push({t:m.w[1],s:m.w[0],f:m.w[2],fx:m.w[3]||'',z:m.z,x:x+m.wd/2,y:base,wd:m.wd,big:m.w[2]==='b'});x+=m.wd+gap}y+=h});
}
}
// --- billeder
const IM={};const load=src=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=src});
const FH=[],FB=[];let BG=null,ZM=null,TIT={};
const grain=[];function mkGrain(){for(let k=0;k<7;k++){const c=mk(540,960),x=c.getContext('2d'),d=x.createImageData(540,960);let s=k*7919+13;for(let i=0;i<d.data.length;i+=4){s=(s*1103515245+12345)&0x7fffffff;const a=s/0x7fffffff;s=(s*1103515245+12345)&0x7fffffff;const v=128+(a+s/0x7fffffff-1)*150;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}x.putImageData(d,0,0);grain.push(c)}}
const T=mk(W*SC,H*SC),TX=T.getContext('2d'),O=mk(),OX=O.getContext('2d'),MK=mk(540,960),MX=MK.getContext('2d',{willReadFrequently:true});
const CR='#fff3e2';
function word(g,w,o={}){ // tegn ét ord i (0,0) = midte/baseline
  g.font=fnt(w.f,w.z);g.textAlign='center';g.textBaseline='alphabetic';if(o.stroke){g.lineWidth=o.lw||4;g.strokeStyle=o.stroke;g.lineJoin='round';g.strokeText(w.s,0,0)}else{g.fillStyle=o.fill||CR;g.fillText(w.s,0,0)}}
function letters(w){X.font=fnt(w.f,w.z);const o=[];let x=-w.wd/2;for(let i=0;i<w.s.length;i++){const a=X.measureText(w.s.slice(0,i)).width,b=X.measureText(w.s.slice(0,i+1)).width;o.push({c:w.s[i],x:-w.wd/2+(a+b)/2,wd:b-a})}return o}
function flames(g,w,t,k,big){ // flammer op ad bogstavernes overkant
  if(!FH[0])return;const n=Math.ceil(w.wd/(w.z*.42));g.save();g.globalCompositeOperation='screen';for(let i=0;i<n;i++){const f=Math.floor(t*30+i*17)%80,im=(i%3===1&&FB[0])?FB[f]:FH[f],fw=w.z*(big?.95:.72)*(.8+.5*rnd(i)),fh=fw*(im===FB[f]?1.05:2)*(.65+.35*k)*(big?1.05:.8);const x=-w.wd/2+(i+.5)*w.wd/n;g.globalAlpha=Math.min(1,k*.95);g.drawImage(im,x-fw/2,-w.z*(.30+.45*rnd(i+5))-fh*.80,fw,fh)}g.restore()}
function gold(g,w,t,cols){const a=g.createLinearGradient(-w.wd/2,-w.z*.8,w.wd/2,0);const p=((t*.55)%1.6)-.3;a.addColorStop(0,cols[0]);a.addColorStop(cl(p-.12,.01,.97),cols[1]);a.addColorStop(cl(p,.02,.98),cols[2]);a.addColorStop(cl(p+.12,.03,.99),cols[1]);a.addColorStop(1,cols[0]);return a}
function drawWord(g,w,t,l,gl){
  const on=t>=w.t-LEAD,k=lin(t,w.t-LEAD,w.t-LEAD+.15),e=eb(k),age=t-w.t+LEAD;g.save();g.translate(w.x,w.y);
  const cy=-w.z*.38;
  if(!on){const a=lin(t,l.a,l.a+.18)*(w.big?.20:.28);g.globalAlpha=a;if(w.fx==='usyn'){}word(g,w,{fill:'#ffe9d8'});g.restore();return}
  const sl=w.s.length>8?.5:1;let s=lerp(1+.30*sl*(w.big?1:.5),1,e);g.translate(0,cy);g.scale(s,s);
  const fl=Math.exp(-age/.13),pul=.5+.5*Math.exp(-(((t-.04)%.801496))/.22);
  const glow=(b,a,c)=>{g.shadowColor=`rgba(${c||gl},${a})`;g.shadowBlur=b*SC};
  const base=(fill)=>{g.save();g.shadowColor='rgba(0,0,0,.62)';g.shadowBlur=26*SC;g.shadowOffsetY=5*SC;word(g,w,{fill});g.restore();g.save();glow(w.big?46+60*fl:22+20*fl,w.big?.85:.55);word(g,w,{fill});g.restore();if(fl>.05){g.save();g.globalCompositeOperation='screen';g.globalAlpha=fl*.8;word(g,w,{fill:'#fff'});g.restore()}};
  g.translate(0,-cy);
  switch(w.fx){
   case'ild':case'ild2':{const kk=eo(lin(age,0,.3)),b=w.fx==='ild2';g.save();g.globalCompositeOperation='source-over';flames(g,w,t,kk,b);g.restore();const a=g.createLinearGradient(0,-w.z*.8,0,0);a.addColorStop(0,'#ffb347');a.addColorStop(.45,'#ffe9b8');a.addColorStop(1,'#fffaf0');base(a);g.save();g.beginPath();g.rect(-w.wd/2-60,-w.z*3,w.wd+120,w.z*2.45);g.clip();flames(g,{...w,z:w.z*.55},t+3,kk*.8,false);g.restore();break}
   case'aske':{base(CR);g.save();g.globalCompositeOperation='destination-out';word;g.restore();break}
   case'lygte':{g.save();g.globalAlpha=.30;word(g,w,{fill:'#ffe9d8'});g.restore();const px=lerp(-w.wd*.62,w.wd*.05,eio(lin(age,0,.42))),R=lerp(w.z*.75,w.wd*.75,eio(lin(age,.40,.75)));const a=g.createRadialGradient(px,-w.z*.38,R*.55,px,-w.z*.38,R);a.addColorStop(0,'#fffdf4');a.addColorStop(1,'rgba(255,253,244,0)');g.save();glow(50,.8);word(g,w,{fill:a});word(g,w,{fill:a});g.restore();break}
   case'f25':case'f50':case'f100':case'altid':{const p={f25:.25,f50:.5,f100:1,altid:1}[w.fx]*eio(lin(age,.02,.28));g.save();g.globalAlpha=.9;glow(16,.5);word(g,w,{stroke:'rgba(255,240,226,.95)',lw:w.z*.018});g.restore();g.save();g.beginPath();g.rect(-w.wd/2-20,-w.z*1.2,(w.wd+40)*p,w.z*1.6);g.clip();base(CR);g.restore();if(w.fx==='altid'&&age>.1){for(let i=1;i<6;i++){g.save();const q=((age*1.3+i/6)%1);g.globalAlpha=(1-q)*.34*lin(age,.1,.3);g.translate(0,-w.z*.4);g.scale(1+q*.55,1+q*.55);g.translate(0,w.z*.4);word(g,w,{stroke:`rgba(${gl},1)`,lw:3});g.restore()}}break}
   case'van':case'van2':{const d=w.fx==='van'?1:-1,r=(1-eo(lin(age,0,.34)))*d*Math.PI*1.0;g.translate(0,cy);g.rotate(r+d*.05+Math.sin(t*31)*.014);const j=6+16*fl;for(const[c,sx]of[['255,40,70',-1],['120,80,255',1]]){g.save();g.globalCompositeOperation='screen';g.globalAlpha=.75;g.translate(sx*j*(1+Math.sin(t*47+sx)*.6),Math.cos(t*39)*3*sx-cy);word(g,w,{fill:`rgb(${c})`});g.restore()}g.translate(0,-cy);base(CR);break}
   case'fald':{const lt=letters(w);const t0=w.t+(w.s==='NED'?.22:.30);lt.forEach((q,i)=>{const a=Math.max(0,t-t0-i*.035),y=1500*a*a,ro=a*(rnd(i+w.t)-.5)*5;g.save();g.translate(q.x+a*(rnd(i*3+w.t)-.5)*240,y);g.translate(0,cy);g.rotate(ro);g.translate(0,-cy);g.font=fnt(w.f,w.z);g.textAlign='center';g.fillStyle=CR;g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=22*SC;g.fillText(q.c,0,0);g.shadowColor=`rgba(${gl},.8)`;g.shadowBlur=40*SC;g.fillText(q.c,0,0);g.restore()});break}
   case'spejl':{base(CR);const kk=lin(age,.05,.3);if(kk>0){const hh=w.z*.95;OX.save();OX.setTransform(1,0,0,1,0,0);OX.clearRect(0,0,W,400);OX.translate(W/2,320);word(OX,w,{fill:'#ffd9d2'});OX.restore();const N=46;for(let i=0;i<N;i++){const yy=i/N,sy=320-w.z*.86*yy;g.globalAlpha=kk*.62*(1-yy*.85);const dx=Math.sin(yy*17+t*9)*(3+18*yy)*(1+1.5*Math.exp(-age/.3));g.drawImage(O,0,sy-w.z*.86/N,W,w.z*.86/N+1,-W/2+dx,8+yy*hh,W,hh/N+1)}g.globalAlpha=1}break}
   case'usyn':{const v=eo(lin(t,35.98,36.12));g.save();g.shadowColor='rgba(0,0,0,.95)';g.shadowBlur=16*SC;g.shadowOffsetX=4000*SC;g.shadowOffsetY=20*SC;g.translate(-4000,0);g.globalAlpha=1;word(g,w,{fill:'#000'});word(g,w,{fill:'#000'});g.restore();g.save();g.shadowColor=`rgba(${gl},.9)`;g.shadowBlur=18*SC;word(g,w,{stroke:'rgba(255,214,206,.92)',lw:3.5});g.restore();if(v>0){g.globalAlpha=v;base(CR)}break}
   case'guld':base(gold(g,w,t,['#a8650f','#ffce57','#fffbe0']));break;
   case'groen':base(gold(g,w,t,['#2f9a57','#b9f08a','#f8ffe0']));break;
   case'vrede':{g.translate((rnd(Math.floor(t*30))-.5)*10*(.4+fl*2),(rnd(Math.floor(t*30)+9)-.5)*8*(.4+fl*2));const a=g.createLinearGradient(0,-w.z*.8,0,0);a.addColorStop(0,'#ff3a28');a.addColorStop(1,'#ffd3c0');base(a);break}
   case'kold':base('#eaf0ff');break;
   case'fest':{const c=['#ff6ec7','#ffd166','#8ef6ff','#ffffff'][Math.floor((t-49.60)/.200374)%4|0];g.translate(0,cy);g.scale(1+.035*pul,1+.035*pul);g.translate(0,-cy);for(let i=2;i>=1;i--){g.save();g.globalAlpha=.45;g.translate(0,i*9);word(g,w,{stroke:c,lw:5});g.restore()}base('#fff');break}
   case'hjem':{const a=g.createLinearGradient(0,-w.z*.8,0,0);a.addColorStop(0,'#ffe3a1');a.addColorStop(1,'#fff8e6');g.save();glow(120,.9,'255,170,80');word(g,w,{fill:a});g.restore();base(a);break}
   case'lys':{const f=(age>.09&&age<.14)?.35:1;g.globalAlpha=f;base('#fff');break}
   case'aar':{const p=lin(t,4.01,4.98);const lt=letters(w);lt.forEach((q,i)=>{const a=lin(t,[4.01,4.22,4.46,4.78][i],[4.01,4.22,4.46,4.78][i]+.12);g.save();g.globalAlpha=Math.max(.16,a);g.translate(q.x,0);g.font=fnt(w.f,w.z);g.textAlign='center';g.fillStyle='#fff3e2';g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=26*SC;g.fillText(q.c,0,0);if(a>0){g.shadowColor='rgba(255,130,60,.9)';g.shadowBlur=50*SC;g.fillText(q.c,0,0)}g.restore()});break}
   default:base(w.big?CR:'#fff');
  }
  g.restore();
}
function tiles(src,p,seed){ // går i aske: fliser løfter sig og blæser væk
  const s=14;X.save();for(let y=140;y<740;y+=s)for(let x=60;x<1020;x+=s){const r=rnd(x*.13+y*7.1+seed),q=cl(p*1.9-r*.55-(1-(x/1080))*.20-(1-y/740)*.45);if(q>=1)continue;X.globalAlpha=1-q;X.drawImage(src,x*SC,y*SC,s*SC,s*SC,x+q*q*(120+160*r),y-q*(60+190*r)+Math.sin(q*9+r*6)*14*q,s*(1-q*.4),s*(1-q*.4))}X.restore()}
function lyrics(t){
  const gl=glowAt(t);
  for(const l of L){
    const od=l.out==='aske'?.26:l.out==='fald'?.05:.17;if(t<l.a||t>l.b+od)continue;const p=lin(t,l.b,l.b+od);
    TX.setTransform(SC,0,0,SC,0,0);TX.clearRect(0,0,W,H);const vk=l.w.find(w=>w.fx==='vaek');for(let w of l.w){if(w.fx==='vaek'||w.w)continue;if(vk&&w.y>vk.y){const k=eio(lin(t,15.50,15.98)),tr=TIT[Math.max(462,Math.round(t*30))];if(tr)w={...w,y:lerp(w.y,tr[1]+240,k)}}drawWord(TX,w,t,l,gl)}
    if(l.z&&ZM){MX.clearRect(0,0,540,960);MX.drawImage(ZM,0,0,540,960);const d=MX.getImageData(0,0,540,960),D=(Math.log2(l.z)+2)*30;for(let i=0;i<d.data.length;i+=4){const v=d.data[i];d.data[i+3]=255*cl((D-v)/5+.5)}MX.putImageData(d,0,0);TX.save();TX.globalCompositeOperation='destination-out';TX.drawImage(MK,0,0,W,H);TX.restore()}
    if(p>0&&l.out==='aske'){tiles(T,p,l.a);continue}
    X.save();if(p>0){X.globalAlpha=(1-p)**2.4;X.translate(0,-46*p*p);if(!l.out)X.filter=`blur(${(14*p*SC).toFixed(1)}px)`}X.drawImage(T,0,0,W,H);X.restore();
    // LANGT VÆK trækker sig ud i gaden og bliver til neonskiltet
    const lv=l.w.filter(w=>w.fx==='vaek');if(lv.length){const k=eio(lin(t,15.62,15.98)),tr=TIT[Math.round(t*30)]||[540,700,520],cx=540,cy=lv[0].y-lv[0].z*.38,wd=lv[1].x+lv[1].wd/2-(lv[0].x-lv[0].wd/2),dr=eio(lin(t,14.45,15.6));
      X.save();const sc=lerp(lerp(1.0,.80,dr),tr[2]/wd,k);X.translate(lerp(cx,tr[0],k),lerp(cy,tr[1],k));X.scale(sc,sc);X.translate(-cx,-cy);X.globalAlpha=1-lin(t,15.80,15.98);for(const w of lv)drawWord(X,{...w,fx:''},t,l,gl);X.restore()}
  }
}
function spaced(g,s,x,y,ls){g.save();g.textAlign='left';let w=0;for(const c of s)w+=g.measureText(c).width+ls;w-=ls;let q=x-w/2;for(const c of s){g.fillText(c,q,y);q+=g.measureText(c).width+ls}g.restore();return w}
function intro(t){const a=eo(lin(t,.10,.40))*(1-lin(t,1.50,1.72));if(a<=0)return;X.save();X.globalAlpha=a;X.translate(0,18*(1-eo(lin(t,.1,.5)))-20*lin(t,1.5,1.72));X.textAlign='center';X.shadowColor='rgba(255,110,90,.85)';X.shadowBlur=46*SC;X.fillStyle='#fff3ea';X.font='150px Slab';X.fillText('langt væk',540,420);X.font='54px Slab';X.shadowBlur=26*SC;X.fillText('ukendt kunstner',540,505);X.restore()}
// --- outro-ikoner som stier
function heart(g,s){g.beginPath();g.moveTo(0,s*.36);g.bezierCurveTo(-s*.62,-s*.06,-s*.40,-s*.52,0,-s*.22);g.bezierCurveTo(s*.40,-s*.52,s*.62,-s*.06,0,s*.36);g.closePath()}
function outro(t){
  const out=lin(t,54.12,54.36);if(t<52.40||out>=1)return;const R=[[52.50,'LIKE','hvis den ramte',0],[52.72,'FØLG','for mere',1],[52.94,'SKRIV','hvad du synes',2]];
  X.save();X.globalAlpha=1-out;X.translate(0,-40*out*out);
  R.forEach(([a,b,c,ic],i)=>{const k=lin(t,a,a+.20);if(k<=0)return;const e=eb(k),y=235+i*142;X.save();X.globalAlpha*=eo(k);X.translate(540,y);X.scale(lerp(1.18,1,e),lerp(1.18,1,e));X.translate(-540,-y);
    X.font='112px Anton';const w1=X.measureText(b).width;X.font='62px Pf';const w2=X.measureText(c).width;const tw=96+30+w1+24+w2;let x=540-tw/2;
    X.save();X.translate(x+48,y-42);const pop=1+.22*Math.exp(-Math.max(0,t-a-.30)/.12)*(t>a+.30?1:0);X.scale(pop,pop);X.shadowColor='rgba(255,60,80,.9)';X.shadowBlur=34*SC;X.lineWidth=7;X.lineCap='round';X.lineJoin='round';X.strokeStyle='#fff3e2';
    if(ic===0){heart(X,104);X.fillStyle=t>a+.30?'#ff3b52':'rgba(255,59,82,0)';X.fill();if(t<=a+.30)X.stroke()}
    if(ic===1){X.beginPath();X.arc(0,0,42,0,7);if(t>a+.42){X.fillStyle='#ff3b52';X.fill();X.beginPath();X.moveTo(-19,1);X.lineTo(-5,16);X.lineTo(21,-15);X.stroke()}else{X.stroke();X.beginPath();X.moveTo(-19,0);X.lineTo(19,0);X.moveTo(0,-19);X.lineTo(0,19);X.stroke()}}
    if(ic===2){X.beginPath();X.roundRect(-45,-38,90,64,20);X.fillStyle='#fff3e2';X.fill();X.beginPath();X.moveTo(-24,20);X.lineTo(-30,44);X.lineTo(2,22);X.closePath();X.fill();X.shadowBlur=0;X.fillStyle='#8c1230';for(const q of[-21,0,21]){X.beginPath();X.arc(q,-6,6.5,0,7);X.fill()}}
    X.restore();x+=126;X.textAlign='left';X.shadowColor='rgba(0,0,0,.6)';X.shadowBlur=24*SC;X.fillStyle=CR;X.font='112px Anton';X.fillText(b,x,y);X.shadowColor='rgba(255,90,80,.7)';X.shadowBlur=36*SC;X.fillText(b,x,y);X.font='62px Pf';X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=18*SC;X.fillText(c,x+w1+24,y-4);X.restore()});
  const k=eo(lin(t,53.18,53.40));if(k>0){X.globalAlpha*=k;X.textAlign='center';X.font='56px Pf';X.fillStyle='#ffe9d8';X.shadowColor='rgba(0,0,0,.7)';X.shadowBlur=18*SC;X.fillText('og ønsk det næste nummer',540,620+14*(1-k))}X.restore()}
function lids(t){ // øjenlåg på "sove", åbner på "festen"
  const c=eio(lin(t,48.86,49.24))*(1-eo(lin(t,49.52,49.72)));if(c<=0)return;X.save();X.filter=`blur(${(26*(1-c*.6)*SC).toFixed(1)}px)`;X.fillStyle='#050308';const y=lerp(-260,1010,c),b=lerp(H+260,930,c),q=lerp(420,40,c);
  X.beginPath();X.moveTo(-80,-80);X.lineTo(W+80,-80);X.lineTo(W+80,y-q);X.quadraticCurveTo(W/2,y+q,-80,y-q);X.closePath();X.fill();X.beginPath();X.moveTo(-80,H+80);X.lineTo(W+80,H+80);X.lineTo(W+80,b+q);X.quadraticCurveTo(W/2,b-q,-80,b+q);X.closePath();X.fill();X.restore()}
// skyggen bag teksten har afsnittets farve: sort oven på ild bliver gråt
const SK=[[0,[170,118,140]],[17.45,[170,118,140]],[17.75,[212,112,66]],[26.3,[212,112,66]],[26.8,[170,112,146]],[36.3,[170,112,146]],[36.95,[196,146,84]],[39.8,[196,146,84]],[40.7,[190,96,90]],[42.5,[190,96,90]],[43.1,[140,140,196]],[44.35,[140,140,196]],[45.3,[130,176,146]],[49.2,[130,176,146]],[49.5,[186,112,176]],[50.9,[186,112,176]],[51.7,[170,112,140]],[60,[170,112,140]]];
function skyg(t){let c=SK[0][1];for(let i=0;i<SK.length-1;i++)if(t>=SK[i][0]&&t<SK[i+1][0]){const k=eio(lin(t,SK[i][0],SK[i+1][0]));c=SK[i][1].map((v,j)=>lerp(v,SK[i+1][1][j],k))}return q=>`rgb(${c.map(v=>Math.round(lerp(255,v,q))).join(',')})`}
const P2=k=>2*Math.PI*k/TOTAL;
function renderAt(t){
  const f=Math.round(t*30);X.setTransform(SC,0,0,SC,0,0);X.globalAlpha=1;X.filter='none';X.globalCompositeOperation='source-over';X.fillStyle='#07030a';X.fillRect(0,0,W,H);
  const[sx,sy]=shake(t),wx=1.3*Math.sin(P2(61)*t)+.8*Math.sin(P2(143)*t),wy=1.5*Math.sin(P2(47)*t+1)+.7*Math.sin(P2(171)*t);
  X.save();X.translate(W/2+sx+wx,H/2+sy+wy);X.scale(1.024,1.024);X.translate(-W/2,-H/2);if(BG)X.drawImage(BG,0,0,W,H);X.restore();
  // blødt mørke bag teksten + slag-lys på droppene
  const tl=L.some(l=>t>l.a&&t<l.b+.1)||(t>52.4&&t<54.3)||t<1.7;tl;let g=X.createLinearGradient(0,60,0,860);const sk=skyg(t);g.addColorStop(0,sk(.85));g.addColorStop(.45,sk(1));g.addColorStop(1,'#fff');X.save();X.globalCompositeOperation='multiply';X.fillStyle=g;X.fillRect(0,0,W,860);X.restore();
  for(const[a,p,c]of[[.04,.30,'255,226,200'],[17.66,.55,'255,170,80'],[20.06,.45,'255,190,90'],[49.61,.5,'255,190,230']])if(t>=a-.001&&t<a+.7){X.save();X.globalCompositeOperation='screen';X.fillStyle=`rgba(${c},${p*Math.exp(-(t-a)/.10)})`;X.fillRect(0,0,W,H);X.restore()}
  lids(t);X.save();X.translate(sx*.6+wx,sy*.6+wy);intro(t);lyrics(t);outro(t);X.restore();
  // RAPFRADK – brugerens vandmærke
  X.save();X.font='40px Anton';X.lineWidth=3.5;X.lineJoin='round';X.strokeStyle='rgba(28,20,12,.95)';X.globalAlpha=.22;const S='RAPFRADK';{X.textAlign='left';let w=0;for(const c of S)w+=X.measureText(c).width+12;w-=12;let q=540-w/2;for(const c of S){X.globalAlpha=.20;X.strokeText(c,q,978);X.globalAlpha=.30;X.fillStyle='#fff';X.fillText(c,q,978);q+=X.measureText(c).width+12}}X.restore();
  // film
  g=X.createRadialGradient(W/2,H*.5,H*.34,W/2,H*.5,H*.66);{const v=skyg(t);g.addColorStop(0,'#fff');g.addColorStop(1,v(1.25));}X.save();X.globalCompositeOperation='multiply';X.fillStyle=g;X.fillRect(0,0,W,H);X.restore();
  const fk=.035*(.5+.5*Math.sin(P2(377)*t)*Math.sin(P2(229)*t));X.fillStyle=`rgba(0,0,0,${fk})`;X.fillRect(0,0,W,H);
  X.save();for(let i=0;i<3;i++){const h=Math.floor(f/2)*17+i*131;if(rnd(h)>.80){X.globalAlpha=.20+.25*rnd(h+1);X.fillStyle=rnd(h+2)>.5?'#fff':'#000';X.beginPath();X.ellipse(rnd(h+3)*W,rnd(h+4)*H,1.5+4*rnd(h+5),1+2.4*rnd(h+6),rnd(h+7)*3,0,7);X.fill()}}if(rnd(Math.floor(f/5)*3.3)>.86){X.globalAlpha=.07;X.fillStyle='#fff';X.fillRect(rnd(Math.floor(f/5))*W+Math.sin(t*20)*3,0,1.6,H)}X.restore();
  X.save();X.globalCompositeOperation='overlay';X.globalAlpha=.20;const gr=grain[f%7],ox=Math.floor(rnd(f)*80),oy=Math.floor(rnd(f+.5)*80);X.drawImage(gr,-ox,-oy,W+90,H+160);X.restore();
}
async function frameAt(t){const f=Math.round(t*30),n=String(f).padStart(5,'0');BG=await load(`${FR}/${n}.jpg`);const l=L.find(l=>l.z&&t>=l.a&&t<=l.b+.4);ZM=l?await load(`${FR}/${n}.z.png`):null;renderAt(t);return !!BG}
window.TOTAL=TOTAL;window.ready=(async()=>{await Promise.all([document.fonts.load('40px Anton'),document.fonts.load('40px Pf'),document.fonts.load('40px Slab')]);await document.fonts.ready;layout();TIT=await fetch('titel.json').then(r=>r.json()).catch(()=>({}));mkGrain();for(let i=1;i<=80;i++){const n=String(i).padStart(3,'0');for(const[A,q]of[[FH,'h'],[FB,'b']]){A.push(await load(`ild2/${q}${n}.png`))}}return true})();
