"""Ordstart i sangtid (sekunder i mp3-filen) -> videotid. Ringen: 9,25-56,44 s (Barres vers, D1mas vers, "Hold up" og omkvaedet) og saa introen 1,307-9,25 s som slutning.
Sangen gaar altsaa selv fra introen over i verset, naar klippet starter forfra. 1654 billeder = 55,1333 s = 125 slag ved 136 slag/min."""
import json
S0,X,Y=9.25,56.44,56.44-1654/30.;UD=1654/30.;SLAGL=60/136.;FASE=.1511
LIN=[
("dag","Ena dan älskad, andra dan hatad",[9.47,9.69,9.91,10.33,10.56,10.77],11.12),
("boom","Tur för boom, pow, skallarna rakad",[11.17,11.39,11.62,11.84,12.02,12.45],12.90),
("doe","Fuck att va snäll, han ska dö, vadå skadad?",[12.95,13.08,13.20,13.33,13.53,13.63,13.84,13.99,14.24],14.66),
("free","Free brorsan, ey, brorsan blev jagad",[14.70,14.90,15.42,15.57,15.82,16.06],16.30),
("sthlm","Är uppe i Stockholm, de vet vem som gäller",[16.33,16.54,16.77,16.89,17.20,17.36,17.51,17.66,17.83],18.20),
("henny","Fick den att–, nu det Henny de häller",[18.25,18.44,18.60,18.86,18.99,19.16,19.42,19.60],20.00),
("empati","Empatilös, bror, kanske det stämmer",[20.05,20.67,20.91,21.17,21.34],21.72),
("koer","Brorsan, jag kör när de andra, de väller",[21.77,22.07,22.21,22.35,22.53,22.72,22.95,23.11],23.42),
("dobbelt","Vi tænker fordobling",[23.46,23.60,23.88],24.40),
("skole","Siden køreskolen har ikk' trådt på en kobling",[24.43,24.65,25.12,25.21,25.34,25.57,25.67,25.84],26.24),
("auto","Automatisk, g'ir dem noget at fuck' med",[26.29,27.09,27.23,27.35,27.53,27.61,27.82],27.98),
("oeje","Alle vendt' øje, fra sekundet vi trådt' ind",[28.02,28.24,28.48,28.64,28.79,29.20,29.34,29.62],29.72),
("63","Soixante trois, skwa skwa skwa",[29.76,30.22,30.60,30.82,31.05],31.48),
("push","Push til' start",[31.54,31.77,31.93],32.19),
("vaek","Man er væk herfra",[32.22,32.34,32.45,32.65],33.00),
("hmar","Ma kat fhamsh kil hmar",[33.04,33.13,33.30,33.51,33.70],34.14),
("rum","Oh my god, deep in space",[34.19,34.39,34.62,35.06,35.31,35.47],35.72),
("stars","Man er made in stars",[35.75,35.89,36.00,36.21,36.36],37.15),
("hold","Ho-Ho-Hold up, vent lige",[37.27,37.96,38.54,38.85],39.04),
("sexy","Hvordan er den bitch så sexy?",[39.07,39.58,39.70,39.87,40.13,40.36],40.94),
("drip","Og hvordan er mands drip så heftig?",[40.98,41.06,41.34,41.42,41.64,41.88,42.10],42.46),
("best","Benefit bitches ingen besties, hmm",[42.51,42.96,43.27,43.43,43.80],43.87),
("k1","Come my way, lacag they come my way",[43.90,44.12,44.34,44.73,45.04,45.22,45.45,45.67],46.04),
("k2","I make 'em run my way, baby, come my way",[46.09,46.21,46.39,46.56,46.75,46.97,47.15,47.43,47.65,47.87],48.22),
("k3","Lacag they come my way",[48.28,48.59,48.77,48.99,49.21],49.55),
("k4","I make 'em run my way",[49.60,49.75,49.92,50.08,50.29,50.50],50.66),
("k5","Come-Come my way, lacag they come my way",[50.70,51.16,51.39,51.80,52.11,52.29,52.50,52.73],53.08),
("k6","I make 'em run my way, baby, come my way",[53.13,53.27,53.45,53.60,53.80,54.03,54.22,54.49,54.70,54.91],55.06),
("k7","La-Lacag they come my way",[55.11,55.65,55.83,56.05,56.27],56.44),
("o1","Come my way",[1.46,1.74,1.98],3.60),
("o2","I make 'em run my way, come my way",[3.72,3.81,3.99,4.19,4.38,4.61,5.01,5.27,5.51],6.70),
("o3","La-Lacag they come my way",[7.01,7.56,7.72,7.96,8.20],9.20)]
def v(T): return T-S0 if T>=S0 else T-Y+X-S0
SLAG=sorted([v(FASE+k*SLAGL) for k in range(200) if S0<=FASE+k*SLAGL<X or Y<=FASE+k*SLAGL<S0]);TAKTER=sorted([v(FASE+4*k*SLAGL) for k in range(60) if S0<=FASE+4*k*SLAGL<X or Y<=FASE+4*k*SLAGL<S0])
if __name__=='__main__':
    U=[]
    for k,t,w,s in LIN:
        o=t.split(' ');assert len(o)==len(w),(k,len(o),len(w));assert all(a<b for a,b in zip(w,w[1:])),k;assert s>w[-1],k
        U.append(dict(k=k,t=t,ord=[[a,round(v(b),3)] for a,b in zip(o,w)],slut=round(v(s),3)));print('%-8s %6.2f-%6.2f %s'%(k,U[-1]['ord'][0][1],U[-1]['slut'],t))
    json.dump(dict(linjer=U,slag=[round(x,4) for x in SLAG],takter=[round(x,4) for x in TAKTER],laengde=UD),open('ordtider.json','w'),ensure_ascii=False,indent=0);print('laengde %.4f = %d billeder, %d slag, skift ved %.3f (sang %.3f -> %.3f), trommerne ind %.3f'%(UD,round(UD*30),len(SLAG),X-S0,X,Y,v(14.269)))
