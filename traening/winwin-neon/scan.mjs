// Tegner ALLE frames i lav opløsning (scale .25) og melder exceptions, før en lang render.
// Brug: node scan.mjs side.html [fps]   (siden skal følge kontrakten: renderAt(t), TOTAL, window.ready)
import {createRequire} from 'module'; const {chromium} = createRequire(import.meta.url)('playwright');
import path from 'path';
const page_ = path.resolve(process.argv[2]);
const b = await chromium.launch(); const p = await b.newPage({viewport:{width:270,height:480}});
const errs=[]; p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+page_+'?scale=.25'); await p.waitForFunction('window.ready===true||window.loadError',null,{timeout:120000}).catch(()=>{});
await p.evaluate(()=>window.ready&&window.ready.then?window.ready:null).catch(()=>{});
const fps = +(process.argv[3]||30);
const bad = await p.evaluate(async(fps)=>{const out=[];const n=Math.round(window.TOTAL*fps);for(let f=0;f<n;f++){const t=f/fps;try{await window.renderAt(t)}catch(e){out.push([t.toFixed(3),String(e).slice(0,160)])}}return out},fps);
console.log(JSON.stringify(bad.slice(0,30)), bad.length, errs.slice(0,3)); await b.close();
