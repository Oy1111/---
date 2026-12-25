#!/usr/bin/env python3
"""lyden til et klip: python3 lav_lyd.py r13 sang.mp3 ud.wav   (start og længde står i klip.json, krydsfade så den looper, og præcis N billeder lang ved 30 pr. sekund)"""
import json,os,subprocess,sys,tempfile,numpy as np,soundfile as sf
from scipy.interpolate import interp1d
D=os.path.dirname(os.path.abspath(__file__)); k,ind,ud=sys.argv[1:4]; q=json.load(open(D+'/klip.json'))[k]
with tempfile.TemporaryDirectory() as m:
    subprocess.run(['ffmpeg','-v','error','-y','-i',ind,'-ar','48000','-ac','2',m+'/h.wav'],check=True)
    subprocess.run(['python3',D+'/../projektor/lyd_loop.py',m+'/h.wav',str(q['start']),str(q['sek']),m+'/a.wav'],check=True)
    x,sr=sf.read(m+'/a.wav'); n=q['N']*1600; sf.write(ud,interp1d(np.arange(len(x)),x,axis=0,kind='cubic')(np.linspace(0,len(x)-1,n)),48000)
