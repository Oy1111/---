"""Ordstart i sangtid. ordtider.json er i videotid. Ringen er 23 takter ved praecis 101 slag i minuttet: hele omkvaedet (8 takter) og hele foerste vers (12 takter), 18,36-66,12 s,
og bagefter de tre takter lige foer omkvaedet, 11,467-18,36 s. Sangen koerer altsaa videre af sig selv, naar klippet starter forfra."""
import json
S0,KLIP=18.36,66.12; TAKT=240/101.; RING=23*TAKT; UD=1640/30.; K=UD/RING
LIN=[
("haand","Tag min hånd, lad os rejs' væk, rejs' væk",[18.62,18.77,18.92,19.21,19.36,19.50,19.84,20.36,20.74],20.97),
("jay","Jay Sean, lad hende ride it, ride it",[20.98,21.26,21.55,21.71,21.92,22.19,22.79,23.09],23.34),
("nej","Kærlighed, ka' ikke sig' nej til, nej til",[23.37,23.82,23.97,24.12,24.31,24.57,25.13,25.44],25.71),
("fly","Ind i flyet, bar' hajde, hajde",[25.74,25.86,26.03,26.35,26.57,27.50],28.30),
("faar","Baby, mama, ved hvad hun får",[29.32,29.78,30.22,30.47,30.62,30.79],31.30),
("ovn","Varm blod, flydende i ovnen",[31.69,32.16,32.59,32.92,33.02],33.70),
("sov","Bar' sov, vi ta'r den i morgen",[34.09,34.50,34.80,34.93,35.07,35.38,35.48],36.05),
("god","Godfather, ingen Corleone",[36.44,37.07,37.34],38.45),
("vels","Baby, du' en velsignelse",[39.57,39.87,40.03,40.16],41.10),
("ven","Du' min bedste ven, holder mig smilende",[41.22,41.35,41.54,42.01,42.27,42.52,42.67],43.22),
("loyal","Den måde du' loyal, ingen andre viser det",[43.29,43.61,43.87,43.99,44.49,44.80,45.08,45.39],45.62),
("tierne","Al' problemer vi havde, vi lod dem bli' i 10'erne",[45.68,45.84,46.27,46.42,46.72,46.88,47.01,47.16,47.33,47.46],48.20),
("hen","Hvor vil du hen? Der ingen begrænsninger",[48.73,48.93,49.06,49.21,49.41,49.53,49.69],50.45),
("ring","Du ka' få min ringefinger, andre får min langefinger",[50.50,50.58,50.73,50.85,51.04,51.60,51.88,52.01,52.13],53.10),
("snak","Snak til mig, kom og ha' det rart med mig",[53.39,53.66,53.84,53.99,54.14,54.25,54.42,54.58,54.85,55.01],55.15),
("vejen","Klar til at gå hel' vejen med dig",[55.18,55.43,55.60,55.81,56.09,56.35,56.68,56.81],56.94),
("piger","For baby, jeg har set nogen piger før dig",[56.96,57.07,57.27,57.38,57.55,58.00,58.17,58.56,58.79],59.15),
("kvinde","Men aldrig nogensinde mødt en kvinde som dig",[59.20,59.40,59.68,60.27,60.39,60.51,60.97,61.15],61.68),
("fejl","En der' loyal når du kender mine fejl",[61.73,61.89,62.09,62.60,62.73,62.90,63.20,63.49],64.30),
("dron","Så for livet, det' min dronning og mig",[64.39,64.54,64.66,64.98,65.11,65.27,65.63,65.86],66.12)]
def v(T): return (T-S0)*K if T>=S0 else (T-S0+RING)*K
SLAG=[v(18.656+i*TAKT/4) for i in range(80)]+[v(18.656+(80+i)*TAKT/4) for i in range(12)]      # 92 slag
if __name__=='__main__':
    U=[];foer=-1
    for k,t,w,s in LIN:
        o=t.split(' ');assert len(o)==len(w),(k,len(o),len(w));assert all(a<b for a,b in zip(w,w[1:])),k;assert w[0]>=foer-1e-6,(k,foer);foer=s;assert s>w[-1]
        U.append(dict(k=k,t=t,ord=[[a,round(v(b),3)] for a,b in zip(o,w)],slut=round(v(s),3)));print('%-7s %6.2f-%6.2f %s'%(k,U[-1]['ord'][0][1],U[-1]['slut'],t))
    json.dump(dict(linjer=U,slag=[round(x,4) for x in SLAG],laengde=UD),open('ordtider.json','w'),ensure_ascii=False,indent=0);print('outro fra %.3f, laengde %.4f, %d billeder, strakt %.5f'%(v(KLIP),UD,round(UD*30),K))
