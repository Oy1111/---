"""linjerne i raekkefoelge med ordstart i sangtid; skriver ordtider.json (videotid)"""
import json
K=54.46666667/54.45378151;S0=64.36;L27=27*240/119
LIN=[
("moon","Vi danser kun i moonlight",[64.64,64.92,65.46,65.74,65.97],66.97),
("ringer","Baby, jeg ringer først, når du er derhjemm'",[67.03,67.51,67.77,68.23,68.51,68.77,69.05,69.29],70.6),
("lover","Uh-na, baby, jeg lover den måde, du bærer dig selv",[70.54,71.02,71.52,71.78,72.26,72.50,72.76,72.98,73.28,73.53],73.76),
("sol","Jeg' udenfor, flyvende fra natten til solen kalder om morgen'",[73.78,74.09,75.05,75.55,75.79,76.27,76.53,77.03,77.57,77.81],78.7),
("morgen","Om morgen'",[79.52,79.70],80.2),
("haand","Har ikk' noget rundt om håndleddet",[25.82,25.97,26.15,26.31,26.49,26.65],27.2),
("lomme","For jeg drømmer om, øjne har fat i min lomm'",[27.31,27.43,27.61,27.93,28.13,28.39,28.61,28.85,28.93,29.15],29.6),
("hist","Det' historier, de godt ved, al' de ting vi har oplevet",[29.89,30.07,30.50,30.70,31.00,31.28,31.44,31.62,31.86,31.96,32.15],32.75),
("lang","Jeg siger: \"Khouya, kør langsommer'",[32.81,32.93,33.15,33.47,33.71],34.33),
("klok","Lige nu' klokken for mange for mig, ved ikk' hva' du har tænkt dig\"",[34.41,34.51,34.67,35.03,35.21,35.55,35.71,35.91,36.05,36.19,36.39,36.49,36.67,36.95],37.12),
("sang","Tænd op en sang for mig, tanker kræver balance for mig",[37.17,37.37,37.55,37.71,38.09,38.23,38.40,38.78,39.08,39.60,39.72],39.88),
("vaelt","Men jeg åbner og vælter",[39.90,40.10,40.30,40.58,40.74],41.1),
("samm","Er jeg ikk' den samm' for dig?",[41.15,41.23,41.45,41.61,41.77,42.11,42.31],42.42),
("bange","Pludselig, hun er blevet bange for mig, hun siger: \"Alting er ændret\"",[42.45,42.81,42.93,43.05,43.29,43.63,43.81,43.93,44.09,44.33,44.65,44.79],45.18),
("smut","Smutter jeg nu, bae, så ved jeg, du' med mig",[45.21,45.55,45.75,45.91,46.05,46.25,46.41,46.59,46.80,46.91],47.2),
("ender","Du ka' spil' dum, men jeg ved, hvor du ender, og hun siger:",[47.26,47.38,47.50,47.80,47.96,48.12,48.30,48.46,48.66,48.90,49.30,49.38,49.59],50.0),
("vide","\"Jeg' ikk', hva' du får at vide\"",[50.17,50.31,50.47,50.63,50.85,51.17,51.37],51.5),
("fort","Hun har haft sin' minder, det' fortiden, mmh",[51.55,51.71,51.87,52.09,52.35,52.53,52.83,53.5],54.2),
("liv","Kender ikk' vores liv",[54.35,54.70,54.88,55.40],55.62),
("fors","For hun ved ikk', den her mand er på forsiden, mmh",[55.64,55.76,55.90,56.00,56.16,56.26,56.42,56.54,56.64,56.90,57.5],58.2),
("aar","Prøver ikk' overdriv', man er væk afhængigt af årstiden, mmh",[58.38,58.71,58.95,59.65,59.81,59.95,60.15,60.71,60.95,61.6],62.3),
("nat","Natten, det' vores tid",[62.41,62.77,62.95,63.28],64.0)]
if __name__=='__main__':
    UD=[]
    for n,(k,t,w,s) in enumerate(LIN):
        o=t.split(' ');assert len(o)==len(w),(k,len(o),len(w))
        v=lambda x:(x-S0 if n<5 else x+L27-S0)*K
        UD.append(dict(k=k,t=t,ord=[[a,round(v(b),3)] for a,b in zip(o,w)],slut=round(v(s),3)))
        print('%-7s %6.2f-%6.2f %s'%(k,UD[-1]['ord'][0][1],UD[-1]['slut'],t))
    json.dump(UD,open('ordtider.json','w'),ensure_ascii=False,indent=0)
