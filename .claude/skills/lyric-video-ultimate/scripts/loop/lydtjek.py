"""lydtjek.py SANG [start slut] – finder ødelagte steder i en sangfil, FØR den bruges: støjudbrud, huller i diskanten og toppe over 0 dB.
Mp3-filer fra nettet kan have ødelagte pakker (10–50 ms støj). De høres som knæk og kan repareres: se vender-i-morgen/lyd/reparer.py."""
import sys,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
f=sys.argv[1];a,b=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (0.,1e9);sr=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:a:0','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
x=x[int(a*sr):int(min(len(x),b*sr))];B=220;n=len(x)//B;e=lambda s:np.sqrt((s[:n*B].reshape(n,B)**2).mean(1))+1e-7
def grupper(q,mel=8): return [] if len(q)==0 else np.split(q,np.where(np.diff(q)>mel)[0]+1)
H=sosfiltfilt(butter(4,5000,'hp',fs=sr,output='sos'),x,axis=0);E=e(np.abs(H).sum(1));med=np.array([np.median(E[max(0,i-60):i+61]) for i in range(n)]);top=np.abs(x[:n*B]).max(1).reshape(n,B).max(1);S=e(x[:,0]-x[:,1]);M=e(x.sum(1));sm=np.array([np.median((S/M)[max(0,i-60):i+61]) for i in range(n)])
t=lambda g:'%.3f s'%(a+g[0]*B/sr)
print('top over 1,2 (kig her først):',[(t(g),f'{len(g)*5} ms',round(float(top[g].max()),2)) for g in grupper(np.where(top>1.2)[0])])
print('støjudbrud (>25x naboerne):',[(t(g),f'{len(g)*5} ms') for g in grupper(np.where((E>25*med)&(med>1e-4))[0])])
print('kun sidesignalet er vildt:',[(t(g),f'{len(g)*5} ms') for g in grupper(np.where((S/M>8*sm)&(top>1.))[0])])
print('hul i diskanten:',[(t(g),f'{len(g)*5} ms') for g in grupper(np.where((E<.02*med)&(med>1e-4))[0]) if len(g)>3])
