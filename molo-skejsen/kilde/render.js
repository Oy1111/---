const {open}=require('./stills.js'); const {spawn}=require('child_process');
(async()=>{const [,,out,fps='30',from='0',to='55']=process.argv; const {b,p}=await open(1);
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-i',__dirname+'/klip.wav','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 const F=+fps, n=Math.round((+to-+from)*F); const t0=Date.now();
 for(let i=0;i<n;i++){ const t=+from+i/F; const d=await p.evaluate(t=>{renderAt(t);return document.getElementById('c').toDataURL('image/jpeg',.93).split(',')[1]},t);
   if(!ff.stdin.write(Buffer.from(d,'base64'))) await new Promise(r=>ff.stdin.once('drain',r));
   if(i%150===0) console.log(i,'/',n,((Date.now()-t0)/1000).toFixed(0)+'s'); }
 ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('done',((Date.now()-t0)/1000).toFixed(0)+'s');})();
