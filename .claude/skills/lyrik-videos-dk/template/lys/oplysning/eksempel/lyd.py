import soundfile as sf, numpy as np
x,sr=sf.read('lyd/fuld.wav'); S0=17.515; L=round(1702/30*sr); a=round(S0*sr); per=104*60/110
print('26 takter =',round(per,3),'s, film =',round(1702/30,3))
f=int(.035*sr); y=x[a:a+L].copy(); k=np.linspace(0,1,f)[:,None]; y[-f:]=y[-f:]*np.cos(k*np.pi/2)+x[a-f:a]*np.sin(k*np.pi/2)
p=np.abs(y).max(); y=y*min(1,.97/p); sf.write('f/lyd.wav',y,sr); print(y.shape,p, 'rms sidste/første 50 ms',np.sqrt((y[-2205:]**2).mean()),np.sqrt((y[:2205]**2).mean()), 'spring i samling',np.abs(y[0]-y[-1]).max())
