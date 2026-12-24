# Beat til ÆGTE-3D-eksemplet "Fuld Tank" (90 BPM, 48 slag = 32 s, sømløst loop). Kun numpy. Ingen SFX.
# Mørk boom bap / trap: Cm - Ab - Fm - G, 808-bas, klap på 2 og 4, hats med små ruller. Breaks på whip-pans (5,33 maske / 10,67 Netto / 16,0 uret / 26,67 fuld tank).
import numpy as np, wave
SR=44100; BPM=90; B=60/BPM; E=B/2; S16=B/4; NB=48; TOTAL=NB*B; TAIL=2.0
n=int((TOTAL+TAIL)*SR); out=np.zeros(n); r=np.random.default_rng(7)
T=lambda d: np.arange(int(d*SR))/SR
def add(sig,t,g=1.0):
    i=int(t*SR)
    if i<0 or i>=n: return
    j=min(n,i+len(sig)); out[i:j]+=sig[:j-i]*g
def sm(x,k): return np.convolve(x,np.ones(k)/k,'same')
def nz(d,k=1): x=r.standard_normal(int(d*SR)); return sm(x,k) if k>1 else x
def hp(x): return np.diff(np.concatenate([[0],x]))
def kick(): t=T(.5); return np.tanh(2.2*np.sin(2*np.pi*np.cumsum(45+120*np.exp(-t*30))/SR))*np.exp(-t*7)
def clap(): t=T(.3); e=np.exp(-t*18)+.6*np.exp(-np.maximum(0,t-.012)*22)*(t>.012)+.4*np.exp(-np.maximum(0,t-.024)*24)*(t>.024); return hp(nz(.3,2))*e*.7
def hat(d=.035,g=.12): t=T(d); return hp(hp(nz(d)))*np.exp(-t*140)*g
def ohat(): t=T(.25); return hp(hp(nz(.25)))*np.exp(-t*14)*.07
def b808(f,d): t=T(d); f_=f*(1+.5*np.exp(-t*40)); return np.tanh(1.8*np.sin(2*np.pi*np.cumsum(f_)/SR))*np.minimum(1,t*200)*np.exp(-t*.9)*.5
def keys(fs,d,g=.045): t=T(d); s=sum(np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*2*f*t)*np.exp(-t*3) for f in fs); return s*np.exp(-t*1.1)*np.minimum(1,t*60)*g
def bell(f,g=.05): t=T(1.4); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.01*t)+.2*np.sin(2*np.pi*f*3.98*t))*np.exp(-t*2.6)*g
def pad(fs,d,g=.02): t=T(d); s=sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.3*t)) for f in fs); return s*np.minimum(1,t/.6)*np.minimum(1,(d-t)/.4)*g
def riser(d): t=T(d); return sm(nz(d),8)*(t/d)**2*.25
CH=[[130.8,155.6,196.0],[103.8,130.8,155.6],[87.3,103.8,130.8],[98.0,123.5,146.8]]   # Cm Ab Fm G
ROOT=[65.4,51.9,43.65,49.0]
BREAKS=[5.33,10.67,16.0,26.67]
for bar in range(NB//4+1):
    t0=bar*4*B; ch=CH[bar%4]
    add(pad([f*2 for f in ch],4*B),t0); add(keys(ch,1.5*B),t0); add(keys(ch,1.5*B,.03),t0+2*B); add(keys([f*2 for f in ch],B,.02),t0+3.5*B)
    for k,f in enumerate([2,3,2.5,3,4]):
        add(bell(ch[k%3]*f/2*2,.03),t0+k*E*1.5)
    add(b808(ROOT[bar%4],2.6*B),t0); add(b808(ROOT[bar%4]*1.5,.9*B),t0+3*B,.7)
    for k in range(16):
        t=t0+k*S16
        if any(bb-.05<t<bb+B*.9 for bb in BREAKS): continue
        if k in (0,7,10): add(kick(),t,.9)
        if k in (4,12): add(clap(),t,.75)
        if k%2==0: add(hat(),t,1.0 if k%4==0 else .7)
        if bar%2==1 and k in (13,14,15): add(hat(.02,.09),t); add(hat(.02,.08),t+S16/2)
        if k==6: add(ohat(),t)
for bb in BREAKS: add(riser(.6),bb-.6,1.0); add(kick(),bb+B,1.0); add(b808(ROOT[0]*.5,1.5),bb+B,.6)
# sømløst loop: halen efter TOTAL lægges ind i starten (takten fortsætter)
L=int(TOTAL*SR); tail=out[L:].copy(); fade=np.linspace(1,0,len(tail)); out[:len(tail)]+=tail*fade; out=out[:L]
out/=np.max(np.abs(out))*1.08
st=np.stack([out,np.roll(out,70)*.97],1)
w=wave.open('beat.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close(); print('ok',TOTAL)
