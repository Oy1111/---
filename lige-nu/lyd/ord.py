"""ordtider i videotid -> ordtider.json. Omkvaedets tider er maalt i foerste omkvaed (praecis 36 takter tidligere), verset direkte i sangen"""
import json
K=55.1667/55.1724;T8=8*60/174
om=lambda t:round((t+36*T8-121.700)*K,3);ve=lambda t:round((t-77.386+10.858)*K,3)
R=[("Jeg sværger, jeg' så blæst lige nu",om,"22.50 22.70 23.09 23.23 23.45 23.85 24.13"),
("Ta' et sip, ta' et hvæs lige nu, ja, ja",om,"24.47 24.62 24.74 25.20 25.38 25.53 25.90 26.17 26.56 27.24"),
("Jeg sværger, jeg' så blæst lige nu",om,"28.017 28.217 28.607 28.747 28.967 29.367 29.647"),
("Ta' et sip, ta' et hvæs lige nu",om,"29.987 30.137 30.257 30.717 30.897 31.047 31.417 31.687"),
("Lige nu, lige nu",om,"32.06 32.30 32.72 32.97"),
("Så vi bestiller bare en Uber",ve,"77.41 77.59 77.75 78.30 78.56 78.72"),
("Der' jo ingen, der ka' køre, når vi boozer",ve,"79.64 79.86 80.06 80.36 80.53 80.69 81.03 81.23 81.41"),
("Jeg tror, jeg har fået for meget, sku' vi ikk' ha' været drejet?",ve,"82.42 82.58 82.80 82.94 83.12 83.28 83.46 83.75 83.97 84.07 84.32 84.50 84.82"),
("Fuck det, det' lige meget, jeg har det super (Jaja)",ve,"85.18 85.50 85.72 85.90 86.20 86.42 86.54 86.70 86.88 87.42"),
("De siger livet er en kamp, men i nat er det krig",ve,"87.80 87.91 88.15 88.67 88.82 88.96 89.32 89.54 89.66 89.86 90.00 90.16"),
("De lukker ikke alle ind, neger, hva' ska' jeg sige?",ve,"90.55 90.72 91.12 91.47 91.80 92.05 92.37 92.51 92.74 92.94"),
("Ikke minister for ligestilling, et barn uden en skilling",ve,"93.32 93.48 93.94 94.18 94.84 95.02 95.45 95.70 95.86"),
("Laver endnu en bestilling, tror jeg er Manu Sareen, jaer",ve,"96.22 96.55 96.95 97.07 97.58 97.76 97.86 97.94 98.25 98.99"),
("Tiden flyver fra mig, jeg må holde om mit ur",ve,"99.30 99.64 99.94 100.19 100.37 100.55 100.73 100.99 101.08 101.28"),
("Alle blev sløve af de skarpe, nu det også min tur",ve,"101.76 101.90 102.05 102.50 102.60 102.73 103.13 103.27 103.51 103.75 103.97"),
("De kendte de popper piller, de rige de popper 'pagne",ve,"104.60 104.82 105.01 105.16 105.51 105.88 106.11 106.41 106.59 106.91"),
("Det må være det, de unge kalder popkultur",ve,"107.30 107.42 107.65 107.95 108.13 108.34 108.63 108.97"),
("På toppen og vi deler vande, ligesom Skagen gør",ve,"110.48 110.69 111.07 111.21 111.40 111.76 112.12 112.42 112.86"),
("Men vi var her også dagen før",ve,"114.13 114.32 114.50 114.69 114.85 115.19 115.59"),
("De ældre siger, at man ikk' ka' være evigt ung",ve,"116.07 116.23 116.57 116.96 117.12 117.28 117.44 117.62 117.97 118.42"),
("Så jeg flyver højt som Peter Pan gør",ve,"119.28 119.46 119.63 119.91 120.16 120.34 120.69 121.04")]
L=[];f=-1;n=0
for s,g,tt in R:
    o=s.split();t=[g(float(q)) for q in tt.split()];assert len(o)==len(t),(s,len(o),len(t));assert t[0]>f and all(b>a for a,b in zip(t,t[1:])),s;f=t[-1];n+=len(o);L.append(dict(txt=s,ord=o,t=t))
json.dump(dict(T=T8*K,slag=60/174*K,S0=0.0195,K=K,N=1655,linjer=L),open('ordtider.json','w'),ensure_ascii=False,indent=0);print(len(L),'linjer',n,'ord, sidste',f)
