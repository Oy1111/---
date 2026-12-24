// ÆGTE-3D: verdenen. Tre sæt i én scene (så lys og skygger er de samme hele vejen):
//  A  tankstation (origo): pumpe med tællende display, rapperens foto i lyskasse, vores hvide maske på pistolen, overdækning, kiosk, prisskilt
//  B  over vejen (z ≈ 22): Netto-butik med lysskilt, Lidl-pylon
//  C  køkken (x = KX): træbord, lampe, vægur, regninger, mors hænder, sedler der regner ned, BETALT-stempler
import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {RectAreaLightUniformsLib} from 'three/addons/lights/RectAreaLightUniformsLib.js';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {EXRLoader} from 'three/addons/loaders/EXRLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';
import * as T from './tex.js';
import {mkMaske} from './maske.js';
export const KX=60;
const ctex=(c,{srgb=true,rep=[1,1],aniso=8}={})=>{const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=aniso;if(rep[0]!==1||rep[1]!==1){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rep[0],rep[1])}return t};
const std=o=>new THREE.MeshStandardMaterial(o);
const box=(w,h,d,m,r=0)=>new THREE.Mesh(r?new RoundedBoxGeometry(w,h,d,3,r):new THREE.BoxGeometry(w,h,d),m);
const plane=(w,h,m)=>new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);
const cast=(o,c=true,r=true)=>{o.traverse(m=>{if(m.isMesh){m.castShadow=c;m.receiveShadow=r}});return o};

export async function build(renderer,opts={}){
 RectAreaLightUniformsLib.init();
 const S=new THREE.Scene(),W={scene:S};
 // ---- himmel, tåge, miljølys (CC0 HDR fra @pmndrs/assets)
 const sky=T.mk(16,512),sx=sky.getContext('2d'),sg=sx.createLinearGradient(0,0,0,512);sg.addColorStop(0,'#05070c');sg.addColorStop(.42,'#0b1220');sg.addColorStop(.5,'#1c2433');sg.addColorStop(.53,'#2a2a2c');sg.addColorStop(1,'#0c0c0d');sx.fillStyle=sg;sx.fillRect(0,0,16,512);
 const skyM=new THREE.MeshBasicMaterial({map:ctex(sky),side:THREE.BackSide,fog:false,depthWrite:false});const skyB=new THREE.Mesh(new THREE.SphereGeometry(300,32,16),skyM);S.add(skyB);
 S.fog=new THREE.Fog(0x0c1119,30,140);
 const exr=await new EXRLoader().loadAsync('assets/night.exr');exr.mapping=THREE.EquirectangularReflectionMapping;const pm=new THREE.PMREMGenerator(renderer);S.environment=pm.fromEquirectangular(exr).texture;S.environmentIntensity=.55;
 // ---- materialer
 const M={
  beton:std({map:ctex(T.beton(),{rep:[26,26]}),roughness:.88,metalness:0}),
  asfalt:std({map:ctex(T.asfalt(),{rep:[30,3]}),roughness:.82,color:0x9a9a9a}),
  graf:std({color:0x2b2e33,metalness:.55,roughness:.4}),graf2:std({color:0x3d4148,metalness:.5,roughness:.38}),
  alu:std({color:0xc4c8ce,metalness:1,roughness:.3}),gummi:std({color:0x101010,roughness:.62}),
  sort:std({color:0x0d0e10,metalness:.3,roughness:.35}),hvid:std({color:0xe8eaed,roughness:.55}),
  gul:std({color:0xe2b100,roughness:.5,metalness:.1}),groen:std({color:0x1d8f4a,roughness:.45}),
  glas:new THREE.MeshPhysicalMaterial({color:0xffffff,metalness:0,roughness:.05,transparent:true,opacity:.14,envMapIntensity:1.6,depthWrite:false}),
 };W.M=M;
 // ================= A: TANKSTATION =================
 const A=new THREE.Group();S.add(A);
 const gnd=plane(240,240,M.beton);gnd.rotation.x=-Math.PI/2;gnd.receiveShadow=true;A.add(gnd);
 const road=plane(240,11,M.asfalt);road.rotation.x=-Math.PI/2;road.position.set(0,.006,12.5);road.receiveShadow=true;A.add(road);
 for(let X=-60;X<60;X+=6){const l=plane(3,.14,std({color:0xdedede,roughness:.7}));l.rotation.x=-Math.PI/2;l.position.set(X,.012,12.5);A.add(l)}
 for(const z of [6.9,18.1]){const k=box(240,.14,.3,std({color:0x8d8f92,roughness:.8}));k.position.set(0,.07,z);cast(k);A.add(k)}
 // pumpe-ø med pullerter
 const isl=box(1.8,.16,3.8,std({color:0x9c9ea2,roughness:.75}),.03);isl.position.set(0,.08,0);cast(isl);A.add(isl);
 const stripe=T.mk(256,64),stx=stripe.getContext('2d');for(let i=-2;i<10;i++){stx.fillStyle=i%2?'#111':'#e8b400';stx.beginPath();stx.moveTo(i*32,64);stx.lineTo(i*32+32,0);stx.lineTo(i*32+64,0);stx.lineTo(i*32+32,64);stx.fill()}
 for(const z of [-1.905,1.905]){const e=plane(1.8,.16,std({map:ctex(stripe),roughness:.6}));e.position.set(0,.08,z);if(z<0)e.rotation.y=Math.PI;A.add(e)}
 for(const [x,z] of [[-.62,2.15],[.62,2.15],[-.62,-2.15],[.62,-2.15]]){const p=new THREE.Mesh(new THREE.CylinderGeometry(.075,.075,1.05,20),M.gul);p.position.set(x,.52,z);cast(p);A.add(p);
  const c=new THREE.Mesh(new THREE.CylinderGeometry(.077,.077,.1,20),M.sort);c.position.set(x,.82,z);A.add(c)}
 // pumpen
 W.dispC=T.mk(512,512);W.dispT=ctex(W.dispC,{aniso:4});T.pumpDisplay(W.dispC,0,0,13.49);
 W.fotoT=ctex(T.portraet(opts.foto||null));
 const pump=mkPump(W,M,true);A.add(pump);W.pump=pump;
 // masken (vores egen hvide maske) hænger i elastikken over højre pistol (krogen = toppen af pistolgrebet)
 W.maske=mkMaske();W.maske.pivot.position.set(.6,1.315,.115);A.add(W.maske.pivot);
 for(const [x,rz] of [[-4.6,.06],[4.6,-.06]]){const i2=isl.clone();i2.position.x=x;A.add(i2);const p2=mkPump(W,M,false);p2.position.x=x;p2.rotation.y=rz;A.add(p2)}
 // overdækning
 const can=box(15,.7,10,std({color:0x9da2a8,roughness:.6}));can.position.set(0,5.35,-.5);cast(can,true,false);A.add(can);
 const fas=box(15.1,.72,.08,std({color:0xf4f6f8,roughness:.4,emissive:0xffffff,emissiveIntensity:.18}));fas.position.set(0,5.35,4.52);A.add(fas);
 const band=box(15.12,.14,.09,std({color:0x1b7a3d,emissive:0x1b7a3d,emissiveIntensity:.5}));band.position.set(0,5.2,4.53);A.add(band);
 const panelM=new THREE.MeshBasicMaterial({color:0xffffff});for(const x of [-4.5,-1.5,1.5,4.5])for(const z of [-3,0,3]){const p=plane(1.6,.5,panelM);p.rotation.x=Math.PI/2;p.position.set(x,4.995,z);A.add(p)}
 for(const x of [-6.8,6.8]){const c=box(.45,5,.45,std({color:0xc9cdd2,roughness:.5}),.02);c.position.set(x,2.5,-1.2);cast(c);A.add(c)}
 // kiosk med lyst butiksvindue
 const shop=box(20,4.4,7,std({color:0x1d1f23,roughness:.7}));shop.position.set(0,2.2,-13.5);cast(shop);A.add(shop);
 const bA=T.butik(4,true);const win=plane(16,2.9,std({map:ctex(bA,{rep:[2.75,1]}),emissive:0xffffff,emissiveMap:ctex(bA,{rep:[2.75,1]}),emissiveIntensity:.42,roughness:.2}));win.position.set(-1,1.6,-9.98);A.add(win);
 for(let x=-9;x<=7;x+=2){const m=box(.08,2.95,.08,M.graf);m.position.set(x,1.6,-9.95);A.add(m)}
 const kS=T.mk(1024,160),kx=kS.getContext('2d');kx.fillStyle='#f2f2f2';kx.fillRect(0,0,1024,160);kx.fillStyle='#1b7a3d';kx.font='900 96px Inter';kx.fillText('KIOSK · 24/7',60,118);
 const ksign=plane(6,.95,std({map:ctex(kS),emissive:0xffffff,emissiveMap:ctex(kS),emissiveIntensity:.9}));ksign.position.set(-1,3.7,-9.97);A.add(ksign);
 // prispylon
 const py=new THREE.Group();py.position.set(7.8,0,-5);py.rotation.y=-.35;A.add(py);const pst=box(.25,3.2,.25,M.graf);pst.position.set(0,1.6,0);py.add(pst);
 const pc=box(1.5,2.6,.3,M.graf2,.03);pc.position.set(0,4.4,0);py.add(pc);const pf=plane(1.4,2.46,std({map:ctex(T.prisSkilt()),emissive:0xffffff,emissiveMap:ctex(T.prisSkilt()),emissiveIntensity:1.2}));pf.position.set(0,4.4,.151);py.add(pf);cast(py);
 // fjerne huse og gadelys (dybde i baggrunden)
 const r=T.R(77);const winM=new THREE.MeshBasicMaterial({color:0xffcf85});
 for(let i=0;i<26;i++){const w=6+r()*10,h=5+r()*16,b=box(w,h,6,std({color:0x14171c,roughness:.9}));const ang=r()*Math.PI*2,dist=48+r()*40;b.position.set(Math.cos(ang)*dist,h/2,Math.sin(ang)*dist);b.lookAt(0,h/2,0);A.add(b);
  for(let k=0;k<5;k++)if(r()<.6){const wl=plane(.9,1.1,winM);wl.position.set((r()-.5)*w*.8,(r()-.3)*h*.7,3.01);b.add(wl)}}
 for(let X=-40;X<=40;X+=13){const lp=new THREE.Group();lp.position.set(X,0,6.3);A.add(lp);const po=new THREE.Mesh(new THREE.CylinderGeometry(.07,.1,7,10),M.graf);po.position.y=3.5;lp.add(po);
  const arm=box(1.4,.08,.08,M.graf);arm.position.set(0,7,.6);arm.rotation.y=Math.PI/2;lp.add(arm);const hd=box(.5,.12,.25,M.graf);hd.position.set(0,6.95,1.25);lp.add(hd);const bulb=plane(.42,.2,new THREE.MeshBasicMaterial({color:0xffb35c}));bulb.rotation.x=Math.PI/2;bulb.position.set(0,6.88,1.25);lp.add(bulb)}
 // ================= B: NETTO + LIDL over vejen =================
 const B=new THREE.Group();S.add(B);
 const nb=box(28,6.2,12,std({color:0x34373c,roughness:.75}));nb.position.set(-1,3.1,28.2);cast(nb);B.add(nb);
 const panT=T.mk(512,256),ptx=panT.getContext('2d');ptx.fillStyle='#3a3d42';ptx.fillRect(0,0,512,256);ptx.strokeStyle='#26282c';ptx.lineWidth=3;for(let i=0;i<=512;i+=64){ptx.beginPath();ptx.moveTo(i,0);ptx.lineTo(i,256);ptx.stroke()}
 const fac=plane(28,3.4,std({map:ctex(panT,{rep:[6,1]}),roughness:.6,metalness:.3}));fac.rotation.y=Math.PI;fac.position.set(-1,4.5,22.18);B.add(fac);
 const bT=T.butik(9,false);const nwin=plane(20,2.6,std({map:ctex(bT,{rep:[3.8,1]}),emissive:0xffffff,emissiveMap:ctex(bT,{rep:[3.8,1]}),emissiveIntensity:.38,roughness:.2}));nwin.rotation.y=Math.PI;nwin.position.set(-3,1.45,22.17);B.add(nwin);
 for(let x=-13;x<=7;x+=2.5){const m=box(.1,2.7,.1,M.graf);m.position.set(x,1.45,22.12);B.add(m)}
 const door=plane(3,2.6,std({color:0xdde8f0,emissive:0xcfe2ff,emissiveIntensity:.8,roughness:.1}));door.rotation.y=Math.PI;door.position.set(9.5,1.35,22.16);B.add(door);
 const nbox=box(7.4,1.9,.4,std({color:0x222,roughness:.5}),.04);nbox.position.set(-2.5,4.75,21.85);B.add(nbox);
 const nT=ctex(T.nettoSign());W.nettoM=std({map:nT,emissive:0xffffff,emissiveMap:nT,emissiveIntensity:0,roughness:.35});const nf=plane(7.2,1.72,W.nettoM);nf.rotation.y=Math.PI;nf.position.set(-2.5,4.75,21.645);B.add(nf);
 const lp2=new THREE.Group();lp2.position.set(7.5,0,19.2);B.add(lp2);const lpo=box(.3,6,.3,M.graf);lpo.position.y=3;lp2.add(lpo);
 const lbx=box(2.8,2.8,.45,M.graf2,.05);lbx.position.y=7.2;lp2.add(lbx);const lT=ctex(T.lidlSign());W.lidlM=std({map:lT,emissive:0xffffff,emissiveMap:lT,emissiveIntensity:0,roughness:.35});
 const lf=plane(2.6,2.6,W.lidlM);lf.rotation.y=Math.PI;lf.position.set(0,7.2,-.23);lp2.add(lf);cast(lp2);
 // indkøbsvogne-skur og parkeringsstriber
 for(let x=-12;x<8;x+=2.6){const l=plane(.12,4.6,std({color:0xe8e8e8,roughness:.7}));l.rotation.x=-Math.PI/2;l.position.set(x,.008,20.2);B.add(l)}
 W.coin5=mkCoin(5);W.coin20=mkCoin(20);
 // ================= C: KØKKEN =================
 const C=new THREE.Group();C.position.x=KX;S.add(C);W.C=C;
 const floor=plane(8,8,std({color:0x4a3a2e,roughness:.7}));floor.rotation.x=-Math.PI/2;floor.position.y=.002;floor.receiveShadow=true;C.add(floor);
 const tapM=std({map:ctex(T.tapet(),{rep:[6,3]}),roughness:.9});const wall=plane(8,3.2,tapM);wall.position.set(0,1.6,-1.6);wall.receiveShadow=true;C.add(wall);
 const wall2=plane(8,3.2,tapM);wall2.rotation.y=Math.PI/2;wall2.position.set(-2.4,1.6,1.5);C.add(wall2);
 const lst=box(8,.12,.03,std({color:0xdedad2,roughness:.6}));lst.position.set(0,.06,-1.585);C.add(lst);
 const wood=ctex(T.trae(),{aniso:16});wood.rotation=Math.PI/2;wood.center.set(.5,.5);const tableM=std({map:wood,roughness:.55,metalness:0});
 const top=box(1.7,.045,1.0,tableM,.012);top.position.set(0,.74,0);cast(top);C.add(top);
 for(const [x,z] of [[-.78,-.42],[.78,-.42],[-.78,.42],[.78,.42]]){const l=box(.06,.72,.06,tableM);l.position.set(x,.36,z);cast(l);C.add(l)}
 // stol bag bordet
 const ch=new THREE.Group();ch.position.set(0,0,-.75);C.add(ch);const chM=std({color:0x2a211b,roughness:.6});const seat=box(.46,.04,.44,chM,.01);seat.position.y=.46;ch.add(seat);
 for(let i=0;i<5;i++){const s=box(.03,.5,.03,chM);s.position.set(-.18+i*.09,.73,-.2);ch.add(s)}const cr=box(.48,.06,.04,chM,.01);cr.position.set(0,1.0,-.2);ch.add(cr);cast(ch);
 // pendel-lampe
 const shade=new THREE.Mesh(new THREE.CylinderGeometry(.06,.24,.2,40,1,true),std({color:0x101214,metalness:.6,roughness:.35,side:THREE.DoubleSide}));shade.position.set(0,1.62,0);C.add(shade);
 const bulb=new THREE.Mesh(new THREE.SphereGeometry(.045,20,12),new THREE.MeshBasicMaterial({color:0xfff0cf}));bulb.position.set(0,1.56,0);C.add(bulb);
 const cord=new THREE.Mesh(new THREE.CylinderGeometry(.005,.005,1.2,6),M.sort);cord.position.set(0,2.32,0);C.add(cord);
 // vægur
 const clk=new THREE.Group();clk.position.set(.55,1.78,-1.56);C.add(clk);const rim=new THREE.Mesh(new THREE.CylinderGeometry(.17,.17,.045,48),std({color:0x16171a,metalness:.4,roughness:.4}));rim.rotation.x=Math.PI/2;clk.add(rim);
 const face=new THREE.Mesh(new THREE.CircleGeometry(.155,48),std({map:ctex(T.urskive()),roughness:.4}));face.position.z=.0235;clk.add(face);
 const hand=(l,w,c,z)=>{const g=new THREE.Group();const m=box(w,l,.003,std({color:c,roughness:.4}));m.position.y=l*.4;g.add(m);g.position.z=z;clk.add(g);return g};
 W.clock={h:hand(.085,.012,0x111111,.026),m:hand(.125,.008,0x111111,.029),s:hand(.13,.003,0xc8102e,.032)};
 const cglas=new THREE.Mesh(new THREE.CircleGeometry(.158,48),M.glas);cglas.position.z=.034;clk.add(cglas);
 // krus, kuglepen, briller-etui, mønter
 const mugPts=[];for(let i=0;i<=12;i++){const u=i/12;mugPts.push(new THREE.Vector2(.04+.002*Math.sin(u*3),u*.095))}mugPts.push(new THREE.Vector2(.035,.095),new THREE.Vector2(.035,.004));
 const mug=new THREE.Mesh(new THREE.LatheGeometry(mugPts,40),std({color:0xf1efe9,roughness:.25,side:THREE.DoubleSide}));mug.position.set(.55,.7625,-.22);C.add(mug);
 const hdl=new THREE.Mesh(new THREE.TorusGeometry(.026,.007,10,24,Math.PI),mug.material);hdl.position.set(.592,.81,-.22);hdl.rotation.z=-Math.PI/2;C.add(hdl);
 const cof=new THREE.Mesh(new THREE.CircleGeometry(.035,24),std({color:0x2a160b,roughness:.1}));cof.rotation.x=-Math.PI/2;cof.position.set(.55,.84,-.22);C.add(cof);cast(mug);cast(hdl);
 const pen=new THREE.Mesh(new THREE.CylinderGeometry(.0045,.0045,.14,10),std({color:0x1b3fa0,roughness:.3}));pen.rotation.z=Math.PI/2;pen.rotation.y=.5;pen.position.set(-.25,.768,.22);cast(pen);C.add(pen);
 for(const [x,z,t] of [[-.62,.25,20],[-.58,.29,20],[-.66,.31,5],[-.52,.2,5],[-.6,.36,20]]){const c=(t===5?W.coin5:W.coin20).clone();c.position.set(x,.7625+.001,z);c.rotation.set(0,Math.random()*6,0);C.add(c)}
 // papirer (bøjet geometri, så de ligner rigtigt papir)
 W.papers=[];const paperM=c=>std({map:ctex(c,{aniso:16}),roughness:.82,metalness:0,side:THREE.DoubleSide});
 const mkPaper=(c,w,h,curl=.006)=>{const g=new THREE.PlaneGeometry(w,h,16,16);const p=g.attributes.position;for(let i=0;i<p.count;i++){const X=p.getX(i)/w,Y=p.getY(i)/h;p.setZ(i,curl*(Math.pow(Math.abs(X)*2,2)+.4*Math.pow(Math.abs(Y)*2,3)))}g.computeVertexNormals();const m=new THREE.Mesh(g,paperM(c));m.rotation.x=-Math.PI/2;m.castShadow=true;m.receiveShadow=true;return m};
 const add=(m,x,z,rz,y=0)=>{const g=new THREE.Group();g.add(m);g.position.set(x,.7625+y,z);g.rotation.y=rz;C.add(g);g.userData.rest=g.position.clone();g.userData.rz=rz;return g};
 W.loen=add(mkPaper(T.loenseddel(),.21,.186),-.3,-.12,.22,0);
 W.ib1=add(mkPaper(T.indbetalingskort({seed:3}),.21,.105),.1,.05,-.1,.0012);
 W.ib2=add(mkPaper(T.indbetalingskort({firma:'Boligselskabet Øst',belob:'6.204',ore:'00',kunde:'71204883',ocr:'000009120488310',seed:6}),.21,.105),-.08,.2,.16,.0024);
 W.ryk=[1,2,3].map(n=>add(mkPaper(T.rykker({n,ialt:['2.518,50','2.618,50','2.718,50'][n-1],dato:['2. december 2026','9. december 2026','16. december 2026'][n-1],senest:['16.12.2026','23.12.2026','30.12.2026'][n-1]}),.21,.297,.01),.18+n*.03,-.08-n*.02,-.32+n*.11,.003+n*.0012));
 // BETALT-stempler (decals)
 const stM=new THREE.MeshStandardMaterial({map:ctex(T.stempel()),transparent:true,roughness:.7,polygonOffset:true,polygonOffsetFactor:-4,depthWrite:false});
 W.stamps=[0,1,2].map(i=>{const m=plane(.17,.073,stM);m.rotation.x=-Math.PI/2;const g=new THREE.Group();g.add(m);C.add(g);g.visible=false;return g});
 // sedler (front + bagside deler bøjet geometri)
 W.notes=[];const nr=T.R(4242);const vals=[1000,1000,1000,500,1000,200,1000,1000,500,1000,1000,1000,200,1000,500,1000,1000,1000,1000,500,1000,1000];
 const NT={};for(const v of [1000,500,200]){NT[v]={f:ctex(T.banknote(v,'front',v),{aniso:16}),b:ctex(T.banknote(v,'back',v+1),{aniso:16}),mr:ctex(T.noteMR(v),{srgb:false})};NT[v].b.wrapS=THREE.RepeatWrapping;NT[v].b.repeat.x=-1}
 vals.forEach((v,i)=>{const S_=T.NOTES[v],w=.155*S_.w/1024,h=w*S_.h/S_.w;const g=new THREE.PlaneGeometry(w,h,18,8);g.userData.base=g.attributes.position.array.slice();
  const fm=std({map:NT[v].f,roughnessMap:NT[v].mr,metalnessMap:NT[v].mr,roughness:1,metalness:1,side:THREE.FrontSide});const bm=std({map:NT[v].b,roughness:.8,side:THREE.BackSide});
  const n=new THREE.Group();const a=new THREE.Mesh(g,fm),b=new THREE.Mesh(g,bm);a.rotation.x=b.rotation.x=-Math.PI/2;a.castShadow=b.castShadow=true;a.receiveShadow=b.receiveShadow=true;n.add(a,b);C.add(n);
  n.userData={g,w,h,t0:16.05+i*.1+nr()*.08,dur:.85+nr()*.35,x0:(nr()-.5)*1.1,z0:(nr()-.5)*.5,y0:1.35+nr()*.5,x1:(nr()-.5)*1.15,z1:-.12+(nr()-.5)*.62,yaw0:nr()*6.28,yaw1:(nr()-.5)*1.4,spin:(nr()-.5)*8,ph:nr()*6,stack:i*.0006,big:i%6===0};n.visible=false;W.notes.push(n)});
 // mors hænder (skinned hånd-model, MIT, @webxr-input-profiles/assets) med strikærmer
 const gl=new GLTFLoader();const skin=new THREE.MeshPhysicalMaterial({color:0x8f6a5a,roughness:.52,sheen:.35,sheenColor:new THREE.Color(0xffc9a8),sheenRoughness:.5,clearcoat:.08,clearcoatRoughness:.6});W.skin=skin;
 const knitC=T.mk(256,256),kc=knitC.getContext('2d');kc.fillStyle='#5a1f26';kc.fillRect(0,0,256,256);for(let y=0;y<256;y+=8)for(let x=0;x<256;x+=8){kc.fillStyle=(x/8+y/8)%2?'rgba(0,0,0,.18)':'rgba(255,255,255,.06)';kc.beginPath();kc.ellipse(x+4,y+4,3,4.4,.5*((x/8)%2?1:-1),0,7);kc.fill()}
 const knit=std({map:ctex(knitC,{rep:[3,2]}),roughness:.95});W.hands={};
 W.gltf={};for(const side of ['venstre','hoejre'])W.gltf[side]=await gl.loadAsync(`assets/haand-${side}.glb`);
 W.mkHand=(side,F,N)=>mkHand(W.gltf[side].scene,side==='hoejre',skin,F,N);
 for(const side of ['venstre','hoejre']){const h=W.mkHand(side,new THREE.Vector3(0,0,1),new THREE.Vector3(0,-1,0));C.add(h.holder);
  const sl=new THREE.Mesh(new THREE.CylinderGeometry(.036,.043,.36,24,1,true),knit);sl.rotation.x=Math.PI/2+.08;sl.position.set(0,.01,-.2);sl.castShadow=sl.receiveShadow=true;h.holder.add(sl);h.sleeve=sl;W.hands[side]=h}
 // POV-hånd (højre, håndfladen op) der følger kameraet, med mønter der lander i hånden
 W.pov=W.mkHand('hoejre',new THREE.Vector3(-.12,.32,-1),new THREE.Vector3(.05,1,.3));W.pov.coins=[];
 for(const [t_,o] of [[20,[.02,.0,.055]],[5,[-.012,.004,.07]],[20,[.006,.008,.085]],[5,[.02,.012,.074]],[20,[-.004,.016,.062]]]){const c=(t_===5?W.coin5:W.coin20).clone();c.userData.o=o;W.pov.holder.add(c);W.pov.coins.push(c)}
 // ================= LYS (fast antal hele videoen: ingen shader-genkompilering) =================
 const hemi=new THREE.HemisphereLight(0x5d6f96,0x1b1a18,.35);S.add(hemi);
 const rect=new THREE.RectAreaLight(0xf2f6ff,2.2,12,7);rect.position.set(0,4.98,-.3);rect.lookAt(0,0,-.3);S.add(rect);
 const sA=new THREE.SpotLight(0xf4f7ff,38,16,.75,.85,1.6);sA.position.set(.6,4.9,2.6);sA.target.position.set(0,1.2,0);sA.castShadow=true;sA.shadow.mapSize.set(2048,2048);sA.shadow.bias=-.0004;sA.shadow.normalBias=.004;sA.shadow.radius=4;S.add(sA,sA.target);
 const pShop=new THREE.PointLight(0xffe2b0,12,22,1.8);pShop.position.set(-1,2.5,-8.5);S.add(pShop);
 W.pNetto=new THREE.PointLight(0xffd84a,0,16,1.6);W.pNetto.position.set(-2.5,3.8,20.4);S.add(W.pNetto);
 const sB=new THREE.SpotLight(0xffa84f,140,30,.9,.7,1.5);sB.position.set(1,7,9);sB.target.position.set(0,0,14);S.add(sB,sB.target);
 W.pLidl=new THREE.PointLight(0x7fb0ff,0,14,1.6);W.pLidl.position.set(7.5,6.6,18.2);S.add(W.pLidl);
 const sC=new THREE.SpotLight(0xffdcb4,4.2,6,.82,.9,1.3);sC.position.set(KX,1.55,0);sC.target.position.set(KX,0,0);sC.castShadow=true;sC.shadow.mapSize.set(2048,2048);sC.shadow.bias=-.0003;sC.shadow.radius=5;sC.shadow.camera.near=.05;S.add(sC,sC.target);
 const pC=new THREE.PointLight(0xffc48a,.5,8,1.5);pC.position.set(KX+1.2,1.4,1.6);S.add(pC);
 W.pPov=new THREE.PointLight(0xfff0dd,0,3,2);S.add(W.pPov);
 W.pMaske=new THREE.PointLight(0xe6ecff,0,1.6,2);W.pMaske.position.set(.95,1.4,.95);S.add(W.pMaske);   // blødt fyldlys på masken (styres i index.html)
 W.lights={hemi,rect,sA,sB,sC,pShop,pC};
 return W}

function mkPump(W,M,hero){const g=new THREE.Group();g.position.y=.16;
 const pl=box(1.02,.12,.52,M.sort,.01);pl.position.y=.06;g.add(pl);
 const body=box(1.0,1.15,.5,M.graf,.035);body.position.y=.12+.575;g.add(body);
 // front-dekal: ventilationsriller, brændstof-mærker, rygeforbud
 const dc=T.mk(1024,1180),d=dc.getContext('2d');d.fillStyle='rgba(0,0,0,0)';d.fillRect(0,0,1024,1180);d.fillStyle='rgba(0,0,0,.55)';for(let i=0;i<12;i++)d.fillRect(80,640+i*30,300,12);
 d.fillStyle='#1d8f4a';d.beginPath();d.roundRect(70,90,300,84,12);d.fill();d.fillStyle='#fff';d.font='800 46px Inter';d.fillText('Blyfri 95',92,148);d.beginPath();d.arc(330,132,26,0,7);d.lineWidth=5;d.strokeStyle='#fff';d.stroke();d.font='800 22px Inter';d.fillText('E10',311,140);
 d.fillStyle='#111';d.beginPath();d.roundRect(654,90,300,84,12);d.fill();d.fillStyle='#fff';d.font='800 46px Inter';d.fillText('Diesel',684,148);d.fillStyle='#fff';d.fillRect(880,108,52,50);d.fillStyle='#111';d.font='900 30px Inter';d.fillText('B7',886,145);
 d.fillStyle='#f3f3f3';d.fillRect(560,640,300,180);d.strokeStyle='#c8102e';d.lineWidth=12;d.beginPath();d.arc(640,730,56,0,7);d.stroke();d.beginPath();d.moveTo(600,690);d.lineTo(680,770);d.stroke();
 d.fillStyle='#111';d.font='800 30px Inter';d.fillText('SLUK',712,712);d.fillText('MOTOREN',712,748);d.font='500 20px Inter';d.fillText('Rygning forbudt',712,782);
 const dm=std({map:(()=>{const t=new THREE.CanvasTexture(dc);t.colorSpace=THREE.SRGBColorSpace;return t})(),transparent:true,roughness:.4});const dp=plane(1.0,1.15,dm);dp.position.set(0,.695,.2515);g.add(dp);
 const head=box(1.04,.66,.54,M.graf2,.035);head.position.y=1.27+.33;g.add(head);
 const bez=box(.74,.56,.03,M.sort,.01);bez.position.set(0,1.6,.27);g.add(bez);
 const disp=plane(.66,.5,hero?new THREE.MeshBasicMaterial({map:W.dispT,toneMapped:false}):new THREE.MeshBasicMaterial({map:(()=>{const c=T.mk(512,512);T.pumpDisplay(c,0,0,13.49);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t})()}));
 disp.position.set(0,1.6,.287);g.add(disp);
 // hylde med kvitteringer
 const sh=box(.9,.03,.12,M.alu);sh.position.set(0,1.28,.3);g.add(sh);
 // pistoler + slanger
 for(const s of [-1,1]){const hol=box(.1,.24,.16,M.sort,.01);hol.position.set(s*.56,1.02,.05);g.add(hol);
  const noz=new THREE.Group();noz.position.set(s*.6,1.08,.12);g.add(noz);const grip=box(.05,.17,.07,s<0?M.groen:M.sort,.015);grip.rotation.z=s*.15;noz.add(grip);
  const sp=new THREE.Mesh(new THREE.CylinderGeometry(.011,.013,.2,12),M.alu);sp.position.set(s*-.02,-.13,.05);sp.rotation.x=.9;noz.add(sp);
  const crv=new THREE.CatmullRomCurve3([new THREE.Vector3(s*.5,1.78,-.05),new THREE.Vector3(s*.72,1.6,-.02),new THREE.Vector3(s*.78,.7,.05),new THREE.Vector3(s*.7,.35,.12),new THREE.Vector3(s*.64,.75,.16),new THREE.Vector3(s*.61,1.0,.13)]);
  const hose=new THREE.Mesh(new THREE.TubeGeometry(crv,64,.016,10),M.gummi);g.add(hose)}
 // lyskasse med rapperens foto
 if(hero){const fr=box(1.16,1.36,.1,M.alu,.02);fr.position.set(0,2.62,0);g.add(fr);
  const ph=plane(1.04,1.24,new THREE.MeshBasicMaterial({map:W.fotoT,color:0xb8b8b8}));ph.position.set(0,2.62,.052);g.add(ph);
  for(const s of [-1,1]){const p=box(.06,.3,.06,M.alu);p.position.set(s*.42,1.98,0);g.add(p)}}
 cast(g);return g}

function mkCoin(type){const g=new THREE.Group();const bump=new THREE.CanvasTexture(T.moentBump(type));
 const m=new THREE.MeshStandardMaterial({color:type===5?0xd4d7dc:0xd8b252,metalness:.6,roughness:.38,bumpMap:bump,bumpScale:2,envMapIntensity:2.2});
 const R0=type===5?.0143:.0135,th=type===5?.0016:.0023;let geo;
 if(type===5){const pts=[new THREE.Vector2(.0037,0),new THREE.Vector2(R0,0),new THREE.Vector2(R0,th),new THREE.Vector2(.0037,th),new THREE.Vector2(.0037,0)];geo=new THREE.LatheGeometry(pts,48);
  const faceG=new THREE.RingGeometry(.0037,R0,48);for(const y of [0,th]){const f=new THREE.Mesh(faceG,m);f.rotation.x=y?-Math.PI/2:Math.PI/2;f.position.y=y;g.add(f)}}
 else{geo=new THREE.CylinderGeometry(R0,R0,th,48);}
 const c=new THREE.Mesh(geo,m);if(type!==5)c.position.y=th/2;g.add(c);g.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});return g}

// hånd-model: hvile-pose peger langs -Y. Find finger-retning F, håndflade-normal N og tommel-side ud fra knoglerne,
// og drej hånden så F -> Fm og N -> Nm (i holderens rum). Håndleddet ligger i holderens origo. curl(θ) bøjer fingrene ind mod håndfladen.
function mkHand(src,right,skin,Fm,Nm){const root=SkeletonUtils.clone(src);root.updateMatrixWorld(true);const b={};root.traverse(o=>{if(o.isBone)b[o.name]=o;if(o.isMesh){o.material=skin;o.castShadow=o.receiveShadow=true;o.frustumCulled=false}});
 const P=n=>b[n].getWorldPosition(new THREE.Vector3());const wrist=P('wrist');const F=P('middle-finger-tip').sub(wrist).normalize();
 const Tm=P('thumb-tip').sub(P('pinky-finger-tip'));Tm.sub(F.clone().multiplyScalar(Tm.dot(F))).normalize();
 const N=right?new THREE.Vector3().crossVectors(Tm,F):new THREE.Vector3().crossVectors(F,Tm);const ax=new THREE.Vector3().crossVectors(F,N).normalize();
 for(const [n,o] of Object.entries(b)){if(!/phalanx|metacarpal/.test(n)||n==='wrist')continue;const q=o.getWorldQuaternion(new THREE.Quaternion());o.userData.q0=o.quaternion.clone();o.userData.ax=ax.clone().applyQuaternion(q.invert()).normalize();o.userData.k=/thumb/.test(n)?.45:/metacarpal/.test(n)?.15:/proximal/.test(n)?.8:1.1}
 const fm=Fm.clone().normalize(),nm=Nm.clone().sub(fm.clone().multiplyScalar(Nm.dot(fm))).normalize();
 const Mr=new THREE.Matrix4().makeBasis(F,N,ax),Mt=new THREE.Matrix4().makeBasis(fm,nm,new THREE.Vector3().crossVectors(fm,nm));const Rm=Mt.multiply(Mr.clone().transpose());
 const inner=new THREE.Group();inner.quaternion.setFromRotationMatrix(Rm);inner.position.copy(wrist.clone().applyQuaternion(inner.quaternion).multiplyScalar(-1));inner.add(root);
 const holder=new THREE.Group();holder.add(inner);
 const tmp=new THREE.Quaternion();const curl=(th,spread=0)=>{for(const o of Object.values(b)){if(!o.userData.q0)continue;o.quaternion.copy(o.userData.q0).multiply(tmp.setFromAxisAngle(o.userData.ax,th*o.userData.k))}};
 // punkt i håndfladen (til mønter): lidt frem fra håndleddet, ud af håndfladen
 return {holder,bones:b,curl,palm:fm.clone().multiplyScalar(.07).add(nm.clone().multiplyScalar(.012)),fm,nm}}
