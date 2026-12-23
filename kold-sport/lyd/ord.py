"""ordtider (sekunder i sangen) -> videotid"""
import json
S0=8.25;T=240/113;K=(1657/30)/(26*T);BG=26
L=[("Nej de ka' ikk' stop' os som en stopklods",[8.38,8.51,8.62,8.75,8.92,9.21,9.45,9.59,9.71]),
("De' ikk' som os nej de ku' aldrig bli' det",[10.22,10.31,10.45,10.81,11.07,11.31,11.44,11.61,11.84,12.00]),
("For vi' op som helikopter",[12.89,13.04,13.27,13.45,13.68]),
("Derfor folk tomsnak om musikken",[14.51,15.04,15.29,15.88,15.95]),
("Og man har kontrol sidder comfort",[17.03,17.15,17.27,17.43,17.91,18.23]),
("Ja jeg ka' godt se at de ikk' ka' li' det",[18.73,18.85,19.03,19.29,19.55,19.83,19.99,20.09,20.21,20.37,20.59]),
("Og det' en holdsport det' en kold sport",[21.25,21.37,21.56,21.68,22.18,22.36,22.46,22.66]),
("Ja vi' topform og vi' i vores egen liga",[23.00,23.12,23.30,23.82,23.94,24.04,24.12,24.34,24.60]),
("De kan ikk' stop' os nu ka' ikk' stop' ka' ikk stop' ka' ikk' stop'",[25.11,25.35,25.67,25.92,26.22,26.50, 27.72,27.86,28.14, 28.27,28.40,28.67, 28.80,28.93,29.20]),
("Selvom at de ønsk' de ku' yeah ah ah ah ah",[29.12,29.63,29.88,30.14,30.43,30.68,31.62,31.86,32.12,32.39,32.65])]
A=4*T;L+=[(L[8][0],[t+A for t in L[8][1]]),(L[9][0],[t+A for t in L[9][1]])]
L+=[("Yeah det' rart at sid' forrest",[41.56,42.41,42.63,42.85,42.95,43.18]),("Helt ramt inde i first class",[44.26,44.54,44.80,44.94,45.04,45.28]),
("De' ikk' varm' nej de fryser",[46.36,46.50,46.64,46.88,47.04,47.18]),("Hvorfor så køb' shorts",[48.79,49.15,49.31,49.55]),
("Fuck hva' de ønsk' for os",[50.87,51.11,51.27,51.43,51.67,51.85]),("De ka' hop' ligesom frøsport",[52.23,52.33,52.51,52.75,53.01]),
("Fler' skejs ja vi ønsk' os",[53.83,54.03,54.33,54.49,54.71,54.99]),("Mig ka' de ikk' tackle det' rødt kort",[55.15,55.35,55.51,55.71,55.83,56.03,56.23,56.45]),
("Panser' de kom ind i grøn Ford",[57.27,57.69,57.85,58.11,58.25,58.35,58.59]),("Se min bror køre fra jer",[58.83,58.99,59.11,59.37,59.59,59.73]),
("Grænser vi drøn' over",[60.46,60.84,61.00,61.30]),("Fra Hamborg til Hannover",[61.90,62.08,62.45,62.59])]
o=[]
for t,q in L:
    w=t.split();assert len(w)==len(q),(t,len(w),len(q));o.append(dict(txt=t,ord=w,t=[round((a-S0)*K,4) for a in q]))
json.dump(dict(linjer=o,T=T*K,S0=S0,K=K,N=1657,takt0=round((4*T-S0)*K,4)),open('ordtider.json','w'),ensure_ascii=False,indent=0)
for i,l in enumerate(o): print(i,'%.2f'%l['t'][0],l['txt'])
