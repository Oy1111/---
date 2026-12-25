"""Lyd og ordtider: sang.wav -> loop.wav + ord.json.   python3 lav.py MAPPE   (29 takter a 1,875 s ved 128 BPM)"""
import sys,json,numpy as np,soundfile as sf
m=sys.argv[1]; y,sr=sf.read(m+'/sang.wav',always_2d=True)
DEL=[(7.35,43.10),(50.60,67.30),(5.425,7.35)]          # vers 1 + optakt + halvt omkvaed | sidste "Du faar mit hjerte" + vers 2 | takten foer verset
N30=1631; L=int(round(N30/30*sr)); X=int(.018*sr); ud=np.zeros((L+sr,2)); p=0
for i,(a,b) in enumerate(DEL):
    n=int(round((b-a)*sr)); s=int(round(a*sr)); q=y[s-X//2:s+n+X-X//2].copy(); w=np.linspace(0,1,X)[:,None]; w=np.sin(w*np.pi/2)
    q[:X]*=w; q[-X:]*=np.cos(np.linspace(0,1,X)*np.pi/2)[:,None]; o=p-X//2
    if o<0: ud[:len(q)+o]+=q[-o:]; hale=q[:-o]
    else: ud[o:o+len(q)]+=q
    p+=n
ud[L-len(hale):L]+=hale; ud=ud[:L]; sf.write(m+'/loop.wav',ud,sr,subtype='PCM_16'); print('sek',L/sr,'top',abs(ud).max())
