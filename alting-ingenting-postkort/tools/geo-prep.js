const fs=require('fs'),tc=require('module').createRequire(process.cwd()+'/')('topojson-client');
// Kør: npm i world-atlas@2 topojson-client@3 i en tom mappe, og derfra: node geo-prep.js ud/geo.js
const W=process.cwd()+'/node_modules/world-atlas/';
const S=40,R=Math.PI/180;
const P=([lo,la])=>[lo*S,-Math.log(Math.tan(Math.PI/4+la*R/2))/R*S];
function rings(geo,bb,minD){const out=[];
  const polys=geo.type==='MultiPolygon'?geo.coordinates:geo.type==='Polygon'?[geo.coordinates]:[];
  for(const poly of polys)for(const ring of poly){
    let inb=ring.some(([lo,la])=>lo>bb[0]&&lo<bb[2]&&la>bb[1]&&la<bb[3]);if(!inb)continue;
    const a=[];let px=1e9,py=1e9;
    for(const c of ring){const [x,y]=P([Math.max(-179.9,Math.min(179.9,c[0])),Math.max(-80,Math.min(84,c[1]))]);if(Math.hypot(x-px,y-py)<minD)continue;a.push(Math.round(x*10),Math.round(y*10));px=x;py=y}
    if(a.length>=8)out.push(a)}
  return out}
function clipRing(r,bb){ // Sutherland–Hodgman mod rektangel i lon/lat
  const E=[[p=>p[0]>=bb[0],(a,b)=>{const t=(bb[0]-a[0])/(b[0]-a[0]);return[bb[0],a[1]+t*(b[1]-a[1])]}],
           [p=>p[0]<=bb[2],(a,b)=>{const t=(bb[2]-a[0])/(b[0]-a[0]);return[bb[2],a[1]+t*(b[1]-a[1])]}],
           [p=>p[1]>=bb[1],(a,b)=>{const t=(bb[1]-a[1])/(b[1]-a[1]);return[a[0]+t*(b[0]-a[0]),bb[1]]}],
           [p=>p[1]<=bb[3],(a,b)=>{const t=(bb[3]-a[1])/(b[1]-a[1]);return[a[0]+t*(b[0]-a[0]),bb[3]]}]];
  let o=r;for(const [ins,cut] of E){const inp=o;o=[];if(!inp.length)break;let s=inp[inp.length-1];
    for(const e of inp){if(ins(e)){if(!ins(s))o.push(cut(s,e));o.push(e)}else if(ins(s))o.push(cut(s,e));s=e}}
  return o}
function ringsClip(geo,bb,minD){const polys=geo.type==='MultiPolygon'?geo.coordinates:[geo.coordinates];const g={type:'MultiPolygon',coordinates:polys.map(p=>p.map(r=>clipRing(r,bb)).filter(r=>r.length>3)).filter(p=>p.length)};return rings(g,bb.map((v,i)=>i<2?v-1:v+1),minD)}
function lines(geo,bb,minD){const out=[];const ls=geo.type==='MultiLineString'?geo.coordinates:[geo.coordinates];
  for(const l of ls){if(!l.some(([lo,la])=>lo>bb[0]&&lo<bb[2]&&la>bb[1]&&la<bb[3]))continue;const a=[];let px=1e9,py=1e9;
    for(const c of l){const [x,y]=P(c);if(Math.hypot(x-px,y-py)<minD)continue;a.push(Math.round(x*10),Math.round(y*10));px=x;py=y}
    if(a.length>=4)out.push(a)}return out}
const BB=[-140,-50,50,78];
const l50=JSON.parse(fs.readFileSync(W+'land-50m.json'));const c50=JSON.parse(fs.readFileSync(W+'countries-50m.json'));
const l10=JSON.parse(fs.readFileSync(W+'land-10m.json'));const c10=JSON.parse(fs.readFileSync(W+'countries-10m.json'));
const land=rings(tc.merge(l50,l50.objects.land.geometries),BB,0.7);
const bord=lines(tc.mesh(c50,c50.objects.countries,(a,b)=>a!==b),BB,0.7);
const DKB=[-2,48.5,26,63.5];
const dk=ringsClip(tc.merge(l10,l10.objects.land.geometries),DKB,0.3);
const dkb=lines(tc.mesh(c10,c10.objects.countries,(a,b)=>a!==b),[5,53,17,58.5],0.3);
// Danmark alene (til omrids på "kongerige")
const dkc=c10.objects.countries.geometries.filter(g=>g.properties&&g.properties.name==='Denmark');
const dkland=rings(tc.merge(c10,dkc),DKB,0.12);
const js='const GEO='+JSON.stringify({S,land,bord,dk,dkb,dkland})+';\n';
fs.writeFileSync(process.argv[2],js);
const n=a=>a.reduce((s,r)=>s+r.length/2,0);
console.log('land',land.length,n(land),'bord',bord.length,n(bord),'dk',dk.length,n(dk),'dkland',dkland.length,n(dkland),'bytes',js.length);
