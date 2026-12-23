// MUNDSYNC — få munden på et rigtigt (udklippet) foto til at bevæge sig med vokalen. Fra Gilli "Baiana" (traening/baiana/).
// Teknik: (1) foto tegnes normalt, (2) en blød mørk mundhule (+ svag tand-antydning) tegnes fra mundlinjen og ned,
// (3) underlæbe + hage skubbes ned i smalle strimler: mest i midten, 0 i mundvigene. Kæbe-stykket [0,cd] flyttes s,
// halsen under [cd,YB] presses sammen, så alt hænger sammen. Ingen ansigtsmodel, ingen deformation af resten af fotoet.
//
// Data pr. foto (målt i hånden på forstørrede gitter-udsnit, i fotoets egne pixels; Haar-landmarks er ofte forkerte):
//   {mouth:[x,y] = midt i læbe-sprækken, mw = HALV mundbredde, open = maks. åbning i px, dir:[dx,dy] = nedad langs kæben (vipper med hovedet),
//    chin:[x,y] (valgfri)}
// Mund-åbning: motion-reels align.py skriver lipsync.json ({rate:100, open:[0..1]}) fra vokal-stemmen. Lav den om til video-tid med mund_js.py.
//
// Brug (inde i din scene, X = aktiv 2D-kontekst, samme transform som fotoet er tegnet med):
//   const J=MUND.mkJaw(data, fotoCanvasEllerImg, pad);         // én gang ved load (pad = hvor fotoet ligger i src, fx klistermærke-kant)
//   X.drawImage(src,0,0); J.zs=skærmSkala; MUND.patch(X,J,MUND.open(MO,t,LY,erRap));
//   erRap(L) = true for linjer hvor netop DENNE person synger (fx L.sec starter med 'v' eller 'h' for rapperen).
// Krav til kilden: munden skal være nogenlunde lukket eller let åben på fotoet. Profilbilleder virker, bare med lille mw/open.
(function(){
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),TAU=Math.PI*2;
function mkJaw(P,src,pad=0){const l=Math.hypot(P.dir[0],P.dir[1]),D=[P.dir[0]/l,P.dir[1]/l],T=[D[1],-D[0]];
 const M0=[P.mouth[0]+pad,P.mouth[1]+pad];const cd=P.chin?Math.max(P.mw*1.2,(P.chin[0]-P.mouth[0])*D[0]+(P.chin[1]-P.mouth[1])*D[1]):P.mw*1.65;
 const XW=Math.ceil(P.mw*1.3),YB=Math.ceil(cd*1.8);const c=document.createElement('canvas');c.width=2*XW;c.height=YB;const x=c.getContext('2d');
 x.setTransform(T[0],D[0],T[1],D[1],XW-(M0[0]*T[0]+M0[1]*T[1]),-(M0[0]*D[0]+M0[1]*D[1]));x.drawImage(src,0,0);
 return{c,XW,YB,cd,M0,ang:Math.atan2(T[1],T[0]),P,zs:1,sc:1}}
function patch(X,J,o,SC=1){if(!J)return;const P=J.P,d=o*P.open;if(d<.5)return;const{XW,YB,cd}=J,mw=P.mw,wf=u=>{const q=u/(mw*1.12);return q*q>=1?0:Math.pow(1-q*q,.75)};
 X.save();X.translate(J.M0[0],J.M0[1]);X.rotate(J.ang);
 const N=24;X.beginPath();for(let i=0;i<=N;i++){const u=-mw*1.12+2*mw*1.12*i/N;X.lineTo(u,-.06*wf(u)*d)}for(let i=N;i>=0;i--){const u=-mw*1.12+2*mw*1.12*i/N;X.lineTo(u,wf(u)*d+1.5)}X.closePath();
 const g=X.createLinearGradient(0,0,0,d+2);g.addColorStop(0,'#3a1411');g.addColorStop(.45,'#1d0807');g.addColorStop(1,'#4a1a17');
 X.save();X.filter=`blur(${(1.3*SC*J.zs).toFixed(2)}px)`;X.fillStyle=g;X.fill();X.restore();
 X.save();X.clip();X.filter=`blur(${(1.6*SC*J.zs).toFixed(2)}px)`;X.fillStyle=`rgba(232,220,204,${.38*cl(d/(P.open*.4))})`;X.beginPath();X.ellipse(0,-.8,mw*.5,Math.min(d*.24,P.open*.18),0,0,TAU);X.fill();
 X.fillStyle='rgba(150,56,58,.45)';X.beginPath();X.ellipse(0,d*1.05,mw*.55,d*.32,0,0,TAU);X.fill();X.restore();
 const sw=Math.max(.8,mw/30);for(let u=-XW;u<XW;u+=sw){const s=wf(u+sw/2)*d;if(s<.15)continue;const sx=u+XW;
  X.drawImage(J.c,sx,0,sw,cd,u,s,sw+.6,cd-.1*s);X.drawImage(J.c,sx,cd,sw,YB-cd,u,cd+.9*s,sw+.6,YB-cd-.9*s)}
 X.restore()}
// mund-åbning 0..1: vokal-envelope (MO={rate,open}), kun inde i den syngendes linjer (LY=[{t0,t1,sec}]), ellers lukket
function open(MO,t,LY,isMine){const a=MO.open,v=i=>{const j=i*MO.rate,j0=Math.floor(j),k=j-j0;return (a[j0]||0)+((a[j0+1]||0)-(a[j0]||0))*k};
 const o=Math.pow(cl((Math.max(v(t),v(t-.03)*.9)-.16)/.64),.85);let g=0;for(const L of LY){if(!isMine(L))continue;g=Math.max(g,lin(t,L.t0-.12,L.t0-.02)*(1-lin(t,L.t1+.05,L.t1+.22)))}return o*g}
window.MUND={mkJaw,patch,open};
})();
