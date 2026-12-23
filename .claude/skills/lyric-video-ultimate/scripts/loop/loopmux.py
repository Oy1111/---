"""loopmux.py VIDEO.mp4 LYD.wav UD.mp4 [kbit] – lægger lyden på, så filen looper uden klik eller hul.
AAC koder i pakker á 1024 prøver og fylder kanterne med stilhed. Her kodes med lidt af slutningen FØR starten og lidt af starten EFTER slutningen, og de ekstra pakker klippes fra bagefter.
Lyden skal være præcis lige så lang som billedet, og dens sidste sample skal gå direkte over i den første."""
import sys,wave,subprocess,tempfile,os,numpy as np
V,L,U=sys.argv[1:4]; br=(sys.argv[4] if len(sys.argv)>4 else '256')+'k'
w=wave.open(L); sr=w.getframerate(); x=np.frombuffer(w.readframes(-1),np.int16).reshape(-1,w.getnchannels()); N=len(x); K=8*1024
dv=float(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',V],capture_output=True,text=True,check=True).stdout.strip().strip(','))
if abs(dv-N/sr)>.002: sys.exit(f'billedet er {dv:.3f} s, men lyden er {N/sr:.3f} s')
a=subprocess.run(['ffmpeg','-v','error','-f','s16le','-ar',str(sr),'-ac',str(x.shape[1]),'-i','-','-c:a','aac','-b:a',br,'-f','adts','-'],input=np.concatenate([x[-K:],x,x[:K]]).tobytes(),capture_output=True,check=True).stdout
F=[]; i=0
while i+7<=len(a): n=((a[i+3]&3)<<11)|(a[i+4]<<3)|(a[i+5]>>5); assert a[i]==0xff and n>7; F.append(a[i:i+n]); i+=n
n=-(-N//1024); t=tempfile.NamedTemporaryFile(suffix='.aac',delete=False); t.write(b''.join(F[8:9+n])); t.close()      # pakke 0 er kun indsving og skjules af filens redigeringsliste
subprocess.run(['ffmpeg','-v','error','-y','-i',V,'-itsoffset',f'{-1024/sr:.13f}','-i',t.name,'-map','0:v:0','-map','1:a:0','-c','copy','-bsf:a',f"setts=duration='if(gte(N,{n}),{(N-(n-1)*1024)*28224000//sr},DURATION)'",'-movflags','+faststart',U],check=True); os.unlink(t.name)
print(f'{U}: {N/sr:.3f} s, {os.path.getsize(U)/1e6:.1f} MB')
