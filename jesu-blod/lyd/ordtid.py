"""linjerne i raekkefoelge med ordstart i sangtid; skriver ordtider.json (videotid). S0 er valgt, saa slaget falder paa 0,5 s · n"""
import json
S0=67.522
LIN=[
("disk","Hvis harddisken brænder sammen,",[67.78,68.03,69.03,69.38],69.75),
("vand","dyp dit hoved i vigvand",[70.07,70.29,70.49,70.86,71.12],71.70),
("vin","Hvis rødvin er Kristi blod,",[71.80,72.12,72.86,73.05,73.43],73.70),
("lige","er Guds søn min ligemand",[73.87,74.05,74.28,74.78,75.03],75.80),
("pille","Den er svær at sluge som en hård pille",[76.06,76.27,76.42,76.80,76.92,77.44,77.89,78.10,78.54],78.95),
("ned","Hvis du ikke kan få det ned,",[79.57,79.87,80.13,80.35,80.61,80.85,81.09],81.25),
("taar","så tag en tår til, jaer",[81.23,81.47,81.80,81.98,82.46,83.50],84.1),
("sagde","Men pludselig sagde de noget, som jeg ikke forstod",[84.77,85.05,85.40,85.91,86.09,86.57,86.87,87.11,87.35],87.85),
("flaske","Så jeg åbnede en flaske til med Jesu- blod",[88.49,88.80,89.15,89.81,90.00,90.47,90.78,91.06,91.50],92.0),
("gud","Åh Gud, jeg prøver at vende min sjæl på vrangen",[92.55,93.06,93.80,94.03,94.38,94.54,94.76,94.89,95.33,95.57],96.0),
("scene","De si'r, scenen den er din, så jeg synger sange",[96.54,96.78,96.92,97.56,97.80,98.07,98.46,98.75,98.90,99.40],99.95),
("fod","Håber, de kaster roser for mine fødder,",[100.78,101.28,101.48,101.78,102.48,102.74,103.00],103.45),
("kiste","før de kaster roser på min kiste",[104.02,104.26,104.46,104.76,105.47,105.73,105.96],106.42),
("lad1","For jeg prøver bare la' vær', jaer",[106.48,106.76,107.02,107.52,107.76,108.06,109.51],110.3),
("lad2","Jeg prøver bare la' vær' med at drikke mere",[110.81,111.05,111.55,111.79,112.07,112.54,112.83,113.00,113.44],113.95),
("lad3","Jeg prøver bare la' vær', jaer",[114.77,115.03,115.55,115.79,116.07,117.55],118.2),
("skrue","Og min hjerne er forskruet,",[119.53,119.80,120.00,120.54,120.78],121.45),
("hoved","for min verden er på hovedet",[121.50,121.78,122.04,122.54,122.79,123.02],123.42)]
if __name__=='__main__':
    UD=[]
    for k,t,w,s in LIN:
        o=t.split(' ');assert len(o)==len(w),(k,len(o),len(w))
        UD.append(dict(k=k,t=t,ord=[[a,round(b-S0,3)] for a,b in zip(o,w)],slut=round(s-S0,3)));print('%-7s %6.2f-%6.2f %s'%(k,UD[-1]['ord'][0][1],UD[-1]['slut'],t))
    json.dump(UD,open('ordtider.json','w'),ensure_ascii=False,indent=0)
