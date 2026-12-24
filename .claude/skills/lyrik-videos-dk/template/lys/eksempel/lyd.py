"""klipper de seks udsnit ud af loop-lydene, giver dem samme styrke og sætter dem sammen på slaget. Skriver lyd/samlet.wav"""
import sti,os,sys,json,subprocess,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d
S=os.environ.get('LYS_LYD','')+'/';D=sti.ROD+'/lyd/';os.makedirs(D,exist_ok=True)   # LYS_LYD = mappen med sangenes loop-lyd
K=[('jb/lyd',25.0,12*60/120),('ks/lyd/fuld',12.859,12*1657/30/26/4),('cf/lyd',3.245,16*60/145),('ml/lyd',.135,12*60/119),('rica/lyd',8.86,10*60/96),('mob/lyd',52.365,8*60/110)]
SR=48000;TOT=sum(k[2] for k in K);N=round(TOT*30);F=N/30/TOT;fa=.006;ud=np.zeros((int(round(N/30*SR))+SR,2));cum=0.;L=[]
def lufs(x,navn):
    sf.write(D+navn,x,SR,subtype='FLOAT');r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',D+navn,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
for i,(m,st,sek) in enumerate(K):
    x,sr=sf.read(f'{S}{m}/loop.wav',dtype='float64');assert sr==SR;n0=int(round((st-fa)*SR));n1=int(round((st+sek+fa)*SR));q=x[np.arange(n0,n1)%len(x)];M=int(round((sek*F+2*fa)*SR));q=np.stack([np.interp(np.linspace(0,len(q)-1,M),np.arange(len(q)),q[:,c]) for c in (0,1)],1);l,p=lufs(q,'d.wav');L.append((m,round(l,1),round(p,1)));q*=10**((-12.6-l)/20);nf=int(2*fa*SR);w=np.sin(np.linspace(0,np.pi/2,nf))**2;q[:nf]*=w[:,None];q[-nf:]*=w[::-1,None];a=int(round((cum*F)*SR))-int(fa*SR);idx=np.arange(a,a+M);NT=int(round(N/30*SR));np.add.at(ud,idx%NT,q);cum+=sek
NT=int(round(N/30*SR));y=ud[:NT];LIM=10**(-2.0/20);p=SR//2;z=np.concatenate([y[-p:],y,y[:p]]);top=np.abs(resample_poly(z,4,1,axis=0)).max(1).reshape(-1,4).max(1);g=np.minimum(1,LIM/np.maximum(np.maximum(top,np.roll(top,1)),1e-9));k=int(.008*SR)|1;g=minimum_filter1d(g,k);h=np.hanning(k);h/=h.sum();g=np.convolve(g,h,'same');y=(z*g[:,None])[p:-p];sf.write(D+'samlet.wav',y,SR,subtype='PCM_16')
print(L);print('samlet',N,'billeder',round(NT/SR,4),'s faktor',round(F,6),'LUFS/top',lufs(y,'d.wav'),'mest dæmpet %.1f dB'%(20*np.log10(g.min())),'spring ved loop %.4f'%np.abs(y[0]-y[-1]).max())
