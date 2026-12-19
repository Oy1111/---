# vokal-envelope, anslag og stavelsestoppe -> syl.json (EOFF = vokalfilens start i sangen)
import sys, json, numpy as np, librosa, scipy.signal as ss
EOFF=float(sys.argv[1]) if len(sys.argv)>1 else 5.0
y,sr=librosa.load('vocals.wav',sr=16000)
b,a=ss.butter(4,[250,3500],btype='band',fs=sr);yb=ss.filtfilt(b,a,y)
hop=160;env=librosa.feature.rms(y=yb,frame_length=640,hop_length=hop)[0];env=ss.savgol_filter(env,7,2);env=np.maximum(env,0)
ons=librosa.onset.onset_detect(y=y,sr=sr,hop_length=hop,units='time',backtrack=True,delta=.04)+EOFF
pk,pr=ss.find_peaks(env,prominence=np.percentile(env,60)*.35,distance=8)
json.dump({'peaks':(pk*.01+EOFF).round(3).tolist(),'prom':pr['prominences'].round(4).tolist(),'ons':np.round(ons,3).tolist(),'env':env.round(5).tolist(),'envdt':.01},open('syl.json','w'))
print(len(pk),'peaks',len(ons),'onsets')
