// ÆGTE-3D: maske modelleret i kode, ingen glTF nødvendig. Standard er vores egen glatte hvide maske (stil 'neutral').
// Fladen er et gitter, der følger maskens omrids (bred ved kindbenene, spids hage). Dybden er en kuglekalot
// plus skulpturerede former (pande, brynbuer, øjenhuler, næse, høje smilekinder, smilefure, mund, hage).
// Farverne er malet i canvas i maskens egne koordinater (meter): hvid blank plastik, lyserøde kinder, sorte bryn,
// overskæg der krøller op, smal fipskæg. Øjnene er rigtige huller (alphaMap). Elastikken hænger over en krog.
//   const m=mkMaske();  m.pivot = gruppe med origo i krogen; m.mask = selve masken; m.attach = elastikkens fæster
import * as THREE from 'three';

const X0=-.084,X1=.084,Y0=-.122,Y1=.102,MW=X1-X0,MH=Y1-Y0;
// halv bredde af masken i højden y (meter). Øverst rund pande, nederst en spids hage.
export function hw(y){if(y>=0){const s=Math.min(1,y/.1);return .08*Math.sqrt(Math.max(0,1-Math.pow(s,3.2)))}
 const s=Math.min(1,-y/.12);return .08*Math.pow(Math.max(0,1-Math.pow(s,2.2)),.8)}
const G=(x,y,cx,cy,sx,sy)=>Math.exp(-(((x-cx)/sx)**2)-(((y-cy)/sy)**2));
const ss=(a,b,v)=>{const t=Math.min(1,Math.max(0,(v-a)/(b-a)));return t*t*(3-2*t)};
const segD=(px,py,ax,ay,bx,by)=>{const vx=bx-ax,vy=by-ay;const t=Math.max(0,Math.min(1,((px-ax)*vx+(py-ay)*vy)/(vx*vx+vy*vy)));return Math.hypot(px-ax-vx*t,py-ay-vy*t)};
export const ys=x=>-.056+6.5*x*x;                       // smilelinjen (munden)
export function depth(x,y,neutral=false){const ax=Math.abs(x),R=.083;
 let z=Math.sqrt(Math.max(0,R*R-x*x))-R;                 // buet på tværs
 const dy=y-.005;z-=dy>0?dy*dy/(2*.15):dy*dy/(2*.21);   // buet på langs
 const h=Math.max(hw(y),.0012),r=Math.min(1,ax/h);z-=.012*Math.max(0,(r-.8)/.2)**2;   // kanten ruller bagud
 z+=.004*G(x,y,0,.065,.045,.03);                         // pande
 z+=.0075*G(ax,y,.034,.043,.03,.011);                    // brynbuer
 z-=.0085*G(ax,y,.034,.021,.024,.011);                   // øjenhuler
 if(!neutral)z+=.003*G(ax,y,.034,.0275,.019,.0055);                  // øvre øjenlåg (smilende, halvlukkede øjne)
 const ramp=ss(.032,-.02,y)*Math.exp(-(Math.max(0,(-.031-y)/.004)**2));
 z+=.02*Math.exp(-((x/.0105)**2))*ramp;                 // næseryg
 z+=.011*G(x,y,0,-.026,.012,.01);                        // næsetip
 z+=.004*G(ax,y,.0135,-.03,.007,.006);                   // næsefløje
 z+=(neutral?.005:.016)*G(ax,y,.044,-.021,.02,.018);     // høje smilekinder (neutral: flade kinder)
 z+=.004*G(ax,y,.056,0,.02,.02);                         // kindben
 if(!neutral)z-=.0035*Math.exp(-((segD(ax,y,.017,-.031,.054,-.05)/.0035)**2));  // smilefure
 const w=Math.exp(-((x/.05)**(neutral?4:6)))*(neutral?.6:1),yl=neutral?-.06:ys(x);   // neutral: lille lige, lukket mund
 z+=.0045*Math.exp(-(((y-(yl+.006))/.005)**2))*w;        // overlæbe (under overskægget)
 z-=.0065*Math.exp(-(((y-yl)/.0026)**2))*w;              // mundfuren
 z+=.004*Math.exp(-(((y-(yl-.0075))/.0042)**2))*Math.exp(-((x/.034)**6));  // underlæbe
 z-=.002*G(x,y,0,-.072,.02,.005);
 z+=.0085*G(x,y,0,-.094,.018,.02);                       // hage
 return z}

// ---------- maling (canvas i maskens koordinater) ----------
const CW=1024,CH=Math.round(CW*MH/MW);
const P=(x,y)=>[(x-X0)/MW*CW,(Y1-y)/MH*CH],S=v=>v/MW*CW;
const quad=(a,c,b,t)=>[(1-t)*(1-t)*a[0]+2*(1-t)*t*c[0]+t*t*b[0],(1-t)*(1-t)*a[1]+2*(1-t)*t*c[1]+t*t*b[1]];
function strokeShape(ctx,pts,wf,mir=true){// polygon rundt om en midterlinje med bredde wf(t)
 for(const m of mir?[1,-1]:[1]){const up=[],dn=[];for(let i=0;i<pts.length;i++){const t=i/(pts.length-1);const a=pts[Math.max(0,i-1)],b=pts[Math.min(pts.length-1,i+1)];
   let nx=-(b[1]-a[1]),ny=b[0]-a[0];const l=Math.hypot(nx,ny)||1;nx/=l;ny/=l;const w=wf(t);up.push(P(m*(pts[i][0]+nx*w),pts[i][1]+ny*w));dn.push(P(m*(pts[i][0]-nx*w),pts[i][1]-ny*w))}
  ctx.beginPath();ctx.moveTo(...up[0]);for(const p of up.slice(1))ctx.lineTo(...p);for(const p of dn.reverse())ctx.lineTo(...p);ctx.closePath();ctx.fill()}}
const line=(f,n=48)=>[...Array(n)].map((_,i)=>f(i/(n-1)));
const BRYN=line(t=>quad([.0085,.0345],[.03,.061],[.066,.041],t));
const OEJE=line(t=>[.012+(.057-.012)*t,.0205+.001*t+.0045*Math.sin(Math.PI*t)]);
let EH=1;const OEJE_H=t=>.0019*EH*Math.pow(Math.sin(Math.PI*t),EH>1?.55:.75);   // EH>1: større, mandelformede øjne (neutral)
const SKAEG=line(t=>{const k=[[0,-.0372],[.013,-.0405],[.027,-.0425],[.039,-.0412],[.0485,-.0358],[.0555,-.0268],[.0585,-.0185]];const f=t*(k.length-1),i=Math.min(k.length-2,Math.floor(f)),u=f-i;
 const p0=k[Math.max(0,i-1)],p1=k[i],p2=k[i+1],p3=k[Math.min(k.length-1,i+2)];const cr=(a,b,c,d)=>.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u*u*u);return [cr(p0[0],p1[0],p2[0],p3[0]),cr(p0[1],p1[1],p2[1],p3[1])]},64);
function maling(neutral=false){const c=document.createElement('canvas');c.width=CW;c.height=CH;const x=c.getContext('2d');
 const g=x.createLinearGradient(0,0,0,CH);g.addColorStop(0,'#f2f1ee');g.addColorStop(.55,'#eceae6');g.addColorStop(1,'#e2dfda');x.fillStyle=g;x.fillRect(0,0,CW,CH);
 // svag plastik-struktur
 const id=x.getImageData(0,0,CW,CH),d=id.data;let s=11;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<d.length;i+=4){const n=(rnd()-.5)*5;d[i]+=n;d[i+1]+=n;d[i+2]+=n}x.putImageData(id,0,0);
 // lyserøde kinder
 if(!neutral)for(const m of [1,-1]){const [cx,cy]=P(m*.045,-.019);const r=S(.026);const rg=x.createRadialGradient(cx,cy,0,cx,cy,r);rg.addColorStop(0,'rgba(222,112,132,.62)');rg.addColorStop(.55,'rgba(226,128,146,.3)');rg.addColorStop(1,'rgba(230,140,155,0)');
  x.fillStyle=rg;x.beginPath();x.ellipse(cx,cy,r,r*.85,0,0,7);x.fill()}
 // svag skygge i øjenhulerne og ved næsefløjene (malet, som på den rigtige maske)
 for(const m of [1,-1]){const [cx,cy]=P(m*.034,.021);const rg=x.createRadialGradient(cx,cy,0,cx,cy,S(.022));rg.addColorStop(0,'rgba(120,110,108,.28)');rg.addColorStop(1,'rgba(120,110,108,0)');x.fillStyle=rg;x.fillRect(cx-S(.03),cy-S(.03),S(.06),S(.06))}
 x.fillStyle='#141212';
 if(neutral){x.strokeStyle='rgba(60,54,52,.55)';x.lineCap='round';x.lineWidth=S(.0012);x.beginPath();x.moveTo(...P(-.016,-.06));x.lineTo(...P(.016,-.06));x.stroke()}
 else{strokeShape(x,BRYN,t=>.0036*(1-Math.pow(t,1.7))+.0003);          // bryn: tykke ved næsen, spidse udadtil
 strokeShape(x,SKAEG,t=>.0031*Math.pow(Math.sin(Math.PI*(.2+.8*t)),.75)+.0003);   // overskæg, krøller op
 // fipskæg fra underlæben ned til hagespidsen
 x.beginPath();x.moveTo(...P(-.0016,-.0655));x.quadraticCurveTo(...P(-.0052,-.085),...P(-.0032,-.1));x.lineTo(...P(0,-.1205));x.lineTo(...P(.0032,-.1));x.quadraticCurveTo(...P(.0052,-.085),...P(.0016,-.0655));x.closePath();x.fill();
 // mundlinje og øjenlågs-streg
 x.strokeStyle='rgba(40,34,34,.85)';x.lineCap='round';x.lineWidth=S(.0016);x.beginPath();for(let i=0;i<=40;i++){const xx=-.047+.094*i/40;const [px,py]=P(xx,ys(xx));i?x.lineTo(px,py):x.moveTo(px,py)}x.stroke();
 for(const m of [1,-1]){x.lineWidth=S(.0013);x.strokeStyle='rgba(30,26,26,.9)';x.beginPath();OEJE.forEach((p,i)=>{const [px,py]=P(m*p[0],p[1]+OEJE_H(i/(OEJE.length-1))+.0007);i?x.lineTo(px,py):x.moveTo(px,py)});x.stroke();
  }
 }
 // øjenhullernes kant (højre, og spejlet til venstre)
 x.fillStyle='#0b0b0b';strokeShape(x,OEJE,t=>OEJE_H(t)*1.15,false);x.save();x.translate(CW,0);x.scale(-1,1);strokeShape(x,OEJE,t=>OEJE_H(t)*1.15,false);x.restore();
 return c}
function huller(){const c=document.createElement('canvas');c.width=CW>>1;c.height=CH>>1;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.scale(.5,.5);x.fillStyle='#000';
 strokeShape(x,OEJE,t=>OEJE_H(t),false);x.translate(CW,0);x.scale(-1,1);strokeShape(x,OEJE,t=>OEJE_H(t),false);return c}
function relief(neutral=false){const c=document.createElement('canvas');c.width=CW>>1;c.height=CH>>1;const x=c.getContext('2d');x.fillStyle='#808080';x.fillRect(0,0,c.width,c.height);x.scale(.5,.5);
 if(neutral)return c;
 x.filter='blur(3px)';x.fillStyle='#b4b4b4';strokeShape(x,BRYN,t=>.0036*(1-Math.pow(t,1.7))+.0003);strokeShape(x,SKAEG,t=>.0031*Math.pow(Math.sin(Math.PI*(.2+.8*t)),.75)+.0003);return c}

// stil: 'neutral' (standard) = vores egen glatte hvide maske: flade kinder, lige lukket mund, mandeløjne, ingen malede bryn/skæg.
// Vi kopierer ikke designet fra film- eller merch-masker.
export function mkMaske({NU=150,NV=230,hook=[0,.19,-.185],stil='neutral'}={}){const N_=stil==='neutral';
 // gitter der følger omridset
 const pos=[],uv=[],idx=[];
 for(let j=0;j<=NV;j++){const y=Y0+(j/NV)*MH;const h=Math.max(.0012,hw(y));for(let i=0;i<=NU;i++){const r=-1+2*i/NU;const x=r*h;pos.push(x,y,depth(x,y,N_));uv.push((x-X0)/MW,(y-Y0)/MH)}}
 for(let j=0;j<NV;j++)for(let i=0;i<NU;i++){const a=j*(NU+1)+i,b=a+1,c=a+NU+1,d=c+1;idx.push(a,b,d,a,d,c)}
 const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));geo.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));geo.setIndex(idx);geo.computeVertexNormals();
 const tx=(c,srgb)=>{const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
 EH=N_?2.1:1;const aM=tx(huller(),false);
 const front=new THREE.MeshPhysicalMaterial({map:tx(maling(N_),true),bumpMap:tx(relief(N_),false),bumpScale:.6,alphaMap:aM,alphaTest:.5,roughness:.26,metalness:.06,clearcoat:.85,clearcoatRoughness:.16,envMapIntensity:1.5});
 const back=new THREE.MeshStandardMaterial({color:0x2a2a2c,roughness:.75,alphaMap:aM,alphaTest:.5,side:THREE.BackSide});
 const mask=new THREE.Group();const fm=new THREE.Mesh(geo,front),bm=new THREE.Mesh(geo,back);fm.castShadow=bm.castShadow=true;fm.receiveShadow=true;mask.add(fm,bm);
 // sort net bag øjenhullerne (som på de rigtige masker), så hullerne er mørke uanset baggrunden
 const ng=new THREE.PlaneGeometry(.136,.036,40,1),np_=ng.attributes.position;for(let i=0;i<np_.count;i++){const x=np_.getX(i),y=np_.getY(i)+.023;np_.setY(i,y);np_.setZ(i,depth(x,y,N_)-.0065)}ng.computeVertexNormals();
 mask.add(new THREE.Mesh(ng,new THREE.MeshStandardMaterial({color:0x060606,roughness:.95,side:THREE.DoubleSide})));
 // rullet kant hele vejen rundt
 const rim=[];const N=120;for(let i=0;i<=N;i++){const y=Y0+.002+(Y1-Y0-.004)*i/N;const x=Math.max(.0012,hw(y))-.0004;rim.push(new THREE.Vector3(x,y,depth(x,y,N_)-.0006))}
 for(let i=N;i>=0;i--){const y=Y0+.002+(Y1-Y0-.004)*i/N;const x=-(Math.max(.0012,hw(y))-.0004);rim.push(new THREE.Vector3(x,y,depth(x,y,N_)-.0006))}
 const rimM=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(rim,true),480,.0011,6,true),front);rimM.castShadow=true;mask.add(rimM);
 // elastik: fra maskens sider i øjenhøjde op over krogen
 const pivot=new THREE.Group();pivot.add(mask);mask.position.set(-hook[0],-hook[1],-hook[2]);
 const band=new THREE.MeshStandardMaterial({color:0x0c0c0d,roughness:.55});const yA=.024;
 const attach=[1,-1].map(m=>{const x=m*(hw(yA)-.004);return new THREE.Vector3(x,yA,depth(x,yA,N_)-.003)});
 for(const a of attach){const p0=a.clone().add(mask.position),p2=new THREE.Vector3(0,0,0),p1=p0.clone().lerp(p2,.5).add(new THREE.Vector3(a.x*.25,0,-.01));
  const tb=new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(p0,p1,p2),40,.0012,6),band);tb.castShadow=true;pivot.add(tb)}
 // lille sløjfe om krogen
 const loop=new THREE.Mesh(new THREE.TorusGeometry(.012,.0012,6,24),band);loop.rotation.y=Math.PI/2;pivot.add(loop);
 return {pivot,mask,attach,front}}
