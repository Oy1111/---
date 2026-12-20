// Render af ÆGTE-3D-sider (three.js/WebGL) med Playwright.
// Siden serveres over en lille lokal http-server (ES-moduler virker ikke fra file://),
// og hver arbejder starter en frisk browser pr. bid (WebGL i software løber ellers tør for hukommelse).
//   node render3d.mjs stills  <rod> <side> <udmappe> t1 t2 ...   [--scale .5] [--q "foto=..."]
//   node render3d.mjs video   <rod> <side> <ud.mp4> [--audio lyd.wav] [--workers 3] [--chunk 90] [--fps 30] [--from 0 --to N]
import {createRequire} from 'module';const require=createRequire(import.meta.url);const {chromium}=require('playwright');
import fs from 'fs';import path from 'path';import http from 'http';import {spawn} from 'child_process';
const [mode,root,page,out,...rest]=process.argv.slice(2);
const opt=(k,d=null)=>{const i=rest.indexOf(k);return i>=0?rest[i+1]:d};
const MIME={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json','.woff2':'font/woff2','.glb':'model/gltf-binary','.exr':'application/octet-stream','.jpg':'image/jpeg','.png':'image/png','.webp':'image/webp'};
const srv=http.createServer((q,s)=>{const f=path.join(path.resolve(root),decodeURIComponent(q.url.split('?')[0]));if(!f.startsWith(path.resolve(root))||!fs.existsSync(f)||fs.statSync(f).isDirectory()){s.writeHead(404);s.end();return}
 s.writeHead(200,{'Content-Type':MIME[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(s)});
await new Promise(r=>srv.listen(0,'127.0.0.1',r));const port=srv.address().port;
const url=`http://127.0.0.1:${port}/${page}?scale=${opt('--scale',1)}${opt('--q')?'&'+opt('--q'):''}`;
const ARGS=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-gpu-sandbox'];
async function open(){const b=await chromium.launch({args:ARGS});const p=await b.newPage({viewport:{width:540,height:960}});
 p.on('pageerror',e=>console.error('ERR',e.message));p.on('console',m=>{if(m.type()==='error'||m.text().startsWith('LOG'))console.log(m.text())});
 await p.goto(url);await p.waitForFunction(()=>window.ready===true,null,{timeout:180000});return {b,p}}
const grab=async(p,t,q)=>{const d=await p.evaluate(async([t,q])=>{await renderAt(t);return document.getElementById('c').toDataURL('image/jpeg',q)},[t,q]);return Buffer.from(d.split(',')[1],'base64')};
if(mode==='stills'){fs.mkdirSync(out,{recursive:true});const {b,p}=await open();for(const t of rest.filter(x=>!x.startsWith('--')&&!isNaN(+x)&&rest[rest.indexOf(x)-1]!=='--scale')){const t0=Date.now();fs.writeFileSync(`${out}/s_${(+t).toFixed(2).padStart(6,'0')}.jpg`,await grab(p,+t,.88));console.log('still',t,((Date.now()-t0)/1000).toFixed(1)+'s')}await b.close()}
else{const fps=+opt('--fps',30);let {b,p}=await open();const TOTAL=await p.evaluate(()=>TOTAL);await b.close();
 const N=Math.round(TOTAL*fps),dir=out+'_frames',from=+opt('--from',0),to=Math.min(N,+opt('--to',N));fs.mkdirSync(dir,{recursive:true});
 const chunk=+opt('--chunk',90),nw=+opt('--workers',3);const jobs=[];for(let s=from;s<to;s+=chunk)jobs.push([s,Math.min(to,s+chunk)]);let done=0;const t0=Date.now();
 await Promise.all([...Array(nw)].map(async()=>{while(jobs.length){const [a,z]=jobs.shift();const todo=[];for(let i=a;i<z;i++){const f=`${dir}/f${String(i).padStart(5,'0')}.jpg`;if(!fs.existsSync(f))todo.push([i,f])}
  if(!todo.length)continue;const {b,p}=await open();for(const [i,f] of todo){fs.writeFileSync(f,await grab(p,i/fps,.93));if(++done%30==0)console.log(done,'/',to-from,((Date.now()-t0)/1000).toFixed(0)+'s')}await b.close()}}));
 const all=fs.readdirSync(dir).filter(f=>f.endsWith('.jpg')).length;
 if(all>=N){const audio=opt('--audio');const args=['-y','-v','error','-framerate',String(fps),'-i',dir+'/f%05d.jpg'];if(audio)args.push('-i',audio);
  args.push('-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-movflags','+faststart');if(audio)args.push('-c:a','aac','-b:a','192k','-shortest');args.push(out);
  await new Promise(r=>spawn('ffmpeg',args,{stdio:'inherit'}).on('close',r));console.log('done',out)}else console.log('frames',all,'/',N,'(kør igen for resten)')}
srv.close();
