import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';
const require=createRequire(import.meta.url);const {chromium}=require('/opt/node22/lib/node_modules/playwright');
const [,,mode,out,...a]=process.argv;const root=process.cwd();
const srv=http.createServer((q,r)=>{const p=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg'}[path.extname(p)]||'application/octet-stream'});r.end(d)})});
await new Promise(r=>srv.listen(0,r));const port=srv.address().port;fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const pg=await b.newPage();pg.on('pageerror',e=>console.log('FEJL',e.message));pg.on('console',m=>m.type()==='error'&&!/404/.test(m.text())&&console.log(m.text()));
const sc=process.env.SCALE||1;await pg.goto(`http://127.0.0.1:${port}/tekst.html?scale=${sc}&fr=${process.env.FR||'fr'}`);await pg.evaluate(()=>window.ready);
const L=mode==='stills'?a.map(x=>Math.round(+x*30)):(()=>{const[s,e,st]=a.map(Number),o=[];for(let i=s;i<e;i+=st)o.push(i);return o})();
for(const f of L){const fn=`${out}/${String(f).padStart(5,'0')}.jpg`;if(mode!=='stills'&&fs.existsSync(fn))continue;const [ok,d]=await pg.evaluate(async f=>{const ok=await frameAt(f/30);return[ok,document.getElementById('c').toDataURL('image/jpeg',.95)]},f);if(!ok)console.log('mangler bg',f);fs.writeFileSync(fn+'.t',Buffer.from(d.split(',')[1],'base64'));fs.renameSync(fn+'.t',fn)}
await b.close();srv.close();
