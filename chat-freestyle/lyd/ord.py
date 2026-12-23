"""ordtider (sekunder i sangen) -> videotid. Omkvaed 2 er en kopi af omkvaed 1, praecis 24 takter senere"""
import json
T=4*60/145;S0=.0188+9*T-.640;N=1639;TOT=33*T;K=(N/30)/TOT
O=[("Se hvor vi er",[14.34,14.60,14.75,14.92]),("ka' ikk' tænk bror vi har det godt (godt)",[15.48,15.63,15.71,15.87,16.03,16.15,16.29,16.46,16.86]),
("De vil alle være her chatten",[17.58,17.69,17.85,18.04,18.26,18.62]),("jeg' live på mit Sønderthon ay",[18.88,19.00,19.20,19.32,19.45,20.32]),
("En vild karriere",[20.93,21.13,21.32]),("det' mig hele Danmark de snakker om (snakker om)",[21.94,22.06,22.18,22.32,22.62,22.75,23.09,23.46,23.88]),
("Lad det brist' eller bære",[24.18,24.31,24.43,24.63,24.85]),("dét her det' lige hva' vi drømmer om",[25.24,25.36,25.50,25.62,25.77,25.92,26.05,26.38])]
V=[("Gik fra et rodet værelse på Østerbro",[26.18,26.31,26.42,26.50,26.74,27.13,27.31]),("Til et mansion med chatten og Wendelbo (gang gang)",[27.92,28.06,28.15,28.42,28.56,28.90,29.00,29.40,29.62]),
("Pungen den er tung og de gifter nu",[29.79,30.03,30.13,30.21,30.37,30.47,30.61,30.97]),("For vi slog rekorden kun på dag to",[31.13,31.26,31.40,31.54,31.98,32.13,32.28,32.54]),
("Bedste streamer det' til dato",[33.06,33.36,33.66,33.80,33.96]),("Dem der hatede de' blevet fans nu",[34.74,34.88,35.02,35.26,35.38,35.56,35.92]),
("De har set på mig hele dagen nu",[36.14,36.24,36.41,36.64,36.78,36.99,37.25,37.54]),("Alle de andre streamere de' bagud let's go",[37.80,37.94,38.08,38.31,38.66,38.94,39.44,39.68]),
("Topstreamer man vil se og høre",[40.16,40.76,40.86,41.00,41.22,41.30]),("Gi'r ikk' en fuck for Se og Hør",[41.83,41.94,42.02,42.20,42.43,42.60,42.85,42.95]),
("CEO topdirektør",[43.43,43.99]),("Det her niveau det ka' ingen røre",[45.10,45.20,45.37,45.68,45.82,45.97,46.20]),
("Wendel sagde hej til Lars shit",[46.75,46.94,47.22,47.38,47.60,47.94]),("Tror ikk' at manden har set ham før",[48.38,48.58,48.69,48.86,49.08,49.20,49.34,49.50]),
("Han kom gående op ad den trappe",[49.92,50.05,50.24,50.56,50.68,50.76,50.90]),("Der' aldrig salat i hans spiserør (yeah)",[51.60,51.72,51.99,52.31,52.38,52.52,53.02])]
L=[(t,q) for t,q in O]+V+[(t,[a+24*T for a in q]) for t,q in O];o=[]
for t,q in L:
    w=t.split();assert len(w)==len(q),(t,len(w),len(q));o.append(dict(txt=t,ord=w,t=[round(max(0,a-S0)*K,4) for a in q]))
json.dump(dict(linjer=o,T=T*K,slag=T*K/4,S0=S0,K=K,N=N,takt0=round(.640*K,4),brk=round((40*T+.0188+T/2-S0)*K,4),drop=round((40*T+.0188+T/2-S0+T/2)*K,4)),open('ordtider.json','w'),ensure_ascii=False,indent=0)
json.dump([(w,a) for t,q in L for w,a in zip(t.split(),q)],open('ord_sang.json','w'),ensure_ascii=False)
for i,l in enumerate(o): print(i,'%.2f-%.2f'%(l['t'][0],l['t'][-1]),l['txt'])
print({k:v for k,v in json.load(open('ordtider.json')).items() if k!='linjer'})
