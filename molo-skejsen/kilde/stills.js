const {chromium}=require('playwright'); const path=require('path'); const fs=require('fs');
const SITE=path.join(__dirname,'site');
const TYPES={'.html':'text/html','.js':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2','.wav':'audio/wav'};
async function open(scale){
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:540,height:960}});
  await p.route('http://local.test/**',r=>{ const u=new URL(r.request().url()); const f=path.join(SITE,decodeURIComponent(u.pathname));
    if(!f.startsWith(SITE)||!fs.existsSync(f)) return r.fulfill({status:404,body:''});
    r.fulfill({status:200,body:fs.readFileSync(f),headers:{'content-type':TYPES[path.extname(f)]||'application/octet-stream'}}); });
  p.on('console',m=>console.log('PAGE',m.text()));
  await p.goto('http://local.test/index.html?t=0&scale='+scale); await p.waitForFunction('window.ready',null,{timeout:90000});
  return {b,p};
}
module.exports={open};
if(require.main===module)(async()=>{const [,,out,...ts]=process.argv; const {b,p}=await open(0.5);
for(const t of ts){ await p.evaluate(t=>renderAt(+t),t); const el=await p.$('#c'); await el.screenshot({path:`${out}/s_${(+t).toFixed(2).padStart(6,'0')}.png`}); }
await b.close();})();
