# loop-lyd: sang 13,64 -> 66,61 og videre ind i 11,99 -> 13,64, 1639 billeder
import subprocess,numpy as np,soundfile as sf
SR=44100; subprocess.run('ffmpeg -v error -y -i sang.mp3 -ar 44100 -ac 2 -c:a pcm_f32le s44f.wav',shell=True); x,_=sf.read('s44f.wav',dtype='float32'); s=lambda t:int(round(t*SR))
A,B,C=13.64,66.61,11.985; F=int(.035*SR); N=round(1639/30*SR); T=N-(s(B)-s(A)); a=x[s(A):s(B)+F].copy(); k=np.linspace(0,1,F)[:,None]
b=x[s(A)-T:s(A)].copy(); print('takt 7 fra',(s(A)-T)/SR); a[-F:]=a[-F:]*np.cos(k*np.pi/2)+b[:F]*np.sin(k*np.pi/2); y=np.vstack([a,b[F:]]); assert len(y)==N,(len(y),N); y*=.97/np.abs(y).max(); sf.write('loop.wav',y,SR,subtype='PCM_16'); d=np.abs(y[-1]-y[0]).max(); print(len(y)/SR,'spring i loopet',d,'top',np.abs(y).max())
