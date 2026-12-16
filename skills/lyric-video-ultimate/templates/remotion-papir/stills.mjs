// node stills.mjs ud-mappe t1 t2 ...  (sekunder) -> JPG'er (540x960) via én bundle
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition, openBrowser} from '@remotion/renderer';
import path from 'path'; import fs from 'fs';
const [out,...ts]=process.argv.slice(2); fs.mkdirSync(out,{recursive:true});
const serveUrl=await bundle({entryPoint:path.resolve('src/index.ts'),onProgress:()=>{}});
const browser=await openBrowser('chrome',{browserExecutable:process.env.CHROME||undefined});
const comp=await selectComposition({serveUrl,id:'VaagnOp',puppeteerInstance:browser});
for(const t of ts){const f=Math.round(+t*30);await renderStill({composition:comp,serveUrl,frame:f,output:`${out}/s_${(+t).toFixed(2).padStart(6,'0')}.jpg`,imageFormat:'jpeg',jpegQuality:85,scale:0.5,puppeteerInstance:browser});}
await browser.close({silent:true});console.log('ok',ts.length);
