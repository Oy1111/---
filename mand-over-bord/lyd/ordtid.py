"""Linjerne i raekkefoelge med ordstart i sangtid; skriver ordtider.json (videotid). Omkvaed 1 ligger foer klippet, resten efter."""
import json
S0=74.197; B=60/110; D=24*B; Z=1702/30/(104*B)
LIN=[
("jeg1","Jeg prøver' stik' i de hoes",[74.79,74.97,75.30,75.57,75.72,75.90],76.40),
("ske1","De prøver at ligge i ske med de hoes",[76.45,76.59,76.87,77.00,77.39,77.47,77.75,77.92,78.10],78.60),
("stil1","De prøver stjæle min stil",[78.65,78.79,79.13,79.49,79.67],79.86),
("flous","Ligesom stik mig din flous,",[79.90,80.23,80.46,80.67,80.82],81.30),
("bil","stik mig din bil",[81.33,81.54,81.74,81.88],82.08),
("hus","og dit hus",[82.10,82.24,82.36],82.90),
("mob1","Mand over bord",[83.50,83.66,83.80],84.50),
("mob2","Mand over,",[84.57,84.74],85.60),
("mob3","mand over bord",[85.72,85.86,86.00],86.70),
("ja","Ja",[86.80],87.28),
("jeg2","jeg prøver' stik' i de hoes",[101.09,101.19,101.50,101.77,101.90,102.07],102.55),
("ske2","De prøver' ligge i ske med de hoes",[102.60,102.76,103.15,103.52,103.64,103.88,104.09,104.28],104.75),
("stil2","De prøver stjæle min stil",[104.80,104.96,105.30,105.68,105.87],106.05),
("juu","Ligesom, \"stik mig din juu,",[106.07,106.41,106.63,106.81,107.01],107.45),
("vin","stik mig din vin og din booze\"",[107.50,107.73,107.91,108.11,108.28,108.43,108.65],109.15),
("krus","Bartender stik mig et krus,",[109.17,109.69,109.91,110.20,110.28],110.72),
("sjus","stik mig en sjus,",[110.75,110.99,111.17,111.34],111.82),
("gin","stik mig lidt gin og lidt juice",[111.85,112.08,112.24,112.43,112.60,112.79,113.01],113.48),
("piller","Jeg ved de piller slet ikke kan bruges",[113.51,113.69,113.92,114.07,114.40,114.80,115.00,115.18],115.65),
("sne","Giv mig lidt sne jeg kan snus'",[115.70,115.86,116.04,116.18,116.43,116.60,116.78],117.80),
("posen","Jeg stikker fingeren i posen",[117.86,118.03,118.46,118.87,118.99],119.95),
("sus","Jeg tænker, \"sikke et sus\"",[120.05,120.23,120.58,121.00,121.15],122.00),
("myg","Som myggen jeg klar til at stikke i de hoes",[122.07,122.27,122.61,122.77,122.99,123.18,123.33,123.58,123.72,123.88],124.35),
("stik3","Stik, stik, stik i de hoes",[124.41,124.65,124.93,125.20,125.33,125.48],126.40),
("dok","Jeg beder doktoren stil' diagnose",[126.58,126.79,127.16,127.71,127.96],128.80),
("psyk","Han siger, \"du har nok en mindre psykose\"",[128.84,128.98,129.21,129.38,129.56,129.79,129.90,130.21],130.95),
("sind","Jeg siger mit sind er en stikkende rus,",[131.00,131.15,131.39,131.54,131.77,131.93,132.06,132.63],132.77),
("sko","så han siger han forstår men er ikke i min' sko",[132.78,133.01,133.14,133.37,133.54,133.90,134.09,134.27,134.48,134.60,134.75],135.10),
("rus","Befinder mig midt i en rus",[135.16,135.71,135.91,136.15,136.31,136.48],137.05),
("grus","Til den dag jeg ligger i grus",[137.20,137.45,137.62,137.88,138.07,138.46,138.64],139.60),
("sorg","Jeg prøver' drukne mine sorger",[139.69,139.88,140.24,140.60,140.76],141.10),
("raab","Så de råber \"Mand over bord\"",[141.14,141.35,141.52,141.86,142.08,142.41],142.58),
("matros","Men jeg' ikke en matros",[142.62,142.80,143.04,143.24,143.37],144.01)]
def v(T): return (T-S0-(D if T>90 else 0))*Z
if __name__=='__main__':
    UD=[]
    for k,t,w,s in LIN:
        o=t.split(' '); assert len(o)==len(w),(k,len(o),len(w)); assert all(a<b for a,b in zip(w,w[1:])),k
        UD.append(dict(k=k,t=t,ord=[[a,round(v(b),3)] for a,b in zip(o,w)],slut=round(v(s),3))); print('%-7s %6.2f-%6.2f %s'%(k,UD[-1]['ord'][0][1],UD[-1]['slut'],t))
    json.dump(UD,open('ordtider.json','w'),ensure_ascii=False,indent=0)
