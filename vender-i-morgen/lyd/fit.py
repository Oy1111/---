import numpy as np
z=np.load('on.npz');fr=float(z['fr']);o=z['snare']/np.percentile(z['snare'],99.5)+z['hat']/np.percentile(z['hat'],99.5)+.6*z['kick']/np.percentile(z['kick'],99.5)
o=np.minimum(o,2.);k=np.hanning(9);o=np.convolve(o,k/k.sum(),'same');n=len(o)
def score(P,ph,a,b):
    t=np.arange(np.ceil((a-ph)/P),np.floor((b-ph)/P)+1)*P+ph;return np.interp(t*fr,np.arange(n),o).mean()
def best(a,b,Ps):
    r=[]
    for P in Ps:
        for ph in np.arange(0,P,.006): r.append((score(P,ph,a,b),P,ph))
    r.sort(reverse=True);return r
for (a,b) in((5,140),(20,75),(78,130),(78,104),(100,130)):
    r=best(a,b,np.arange(.4560,.4720,.0002));u=[]
    for s,P,ph in r:
        if all(abs(P-q)>.0008 for _,q,_ in u): u.append((round(float(s),3),round(float(P),4),round(float(ph),3)))
        if len(u)>=4: break
    print((a,b),u)
P=60/130
print('fase pr. 10 s ved 130 BPM:')
for a in range(0,135,8):
    ph=np.arange(0,P,.004);s=[score(P,p,a,a+12) for p in ph];i=np.argsort(s)[::-1][:3];print(a,[(round(float(ph[j]),3),round(float(s[j]),2)) for j in i])
