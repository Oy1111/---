"""python3 render.py a b ud.mp4 : billede a til b i fuld stoerrelse (naesten uden tab, til samling bagefter)"""
import sys,subprocess,time; from film import *; hent(); cv2.setNumThreads(1)
a,b=int(sys.argv[1]),int(sys.argv[2]); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','%dx%d'%(BW,BH),'-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv444p',sys.argv[3]],stdin=subprocess.PIPE); T=time.time()
for i in range(a,b):
    p.stdin.write(np.ascontiguousarray(ramme(i)).tobytes())
    if (i-a)%10==9: print(i,'%.2f s/billede'%((time.time()-T)/(i-a+1)),flush=True)
p.stdin.close(); p.wait(); print('faerdig %d-%d %.2f s/billede'%(a,b,(time.time()-T)/(b-a)),flush=True)
