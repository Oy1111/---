"""Linjerne med ordstart i sangtid; skriver ordtider.json i videotid (billede 0 = 19,757 s i sangen, foerste et-slag = 0,300 s, takt 2,5 s)"""
import json
LIN=[
("skoer","Hun er skør, skør, skør,",[19.80,19.90,20.00,20.34,20.68],20.98),
("grisel","helt ligesom Griselda Blanco",[21.00,21.16,21.47,21.95],22.36),
("adr","Giver mig adressen,",[22.38,22.72,22.87],23.31),
("kom","siger til mig, jeg skal komme og banke på",[23.33,23.48,23.65,23.80,23.94,24.14,24.33,24.45,24.68],25.20),
("papi","Papi, papi, hun ringer til min Tango",[25.36,25.85,26.16,26.34,26.61,26.75,26.96],27.36),
("whats","Bombarderer min WhatsApp,",[27.40,28.04,28.18],28.64),
("fart","siger til mig, der skal fart på",[28.66,28.83,28.97,29.11,29.23,29.45,29.73],30.25),
("steder","Bogotá, Mexico, Fiji, Parikia",[30.38,30.86,31.35,31.65],32.50),
("como","Hun siger, \"¿como te llamas?\",",[32.59,32.72,32.90,33.19,33.28],33.62),
("kiko","siger, \"si, Kiko Harerra\"",[33.64,33.79,33.95,34.28],35.20),
("shak","Ai, ai, hun vil være min Shakira",[35.42,35.91,36.17,36.35,36.48,36.68,36.80],37.80),
("hadida","Hadida, Gerica?",[38.03,38.54],39.62),
("aah","Åh mami, hvor skal du hen lige nu?",[39.72,40.04,40.81,40.95,41.18,41.35,41.62,41.97],42.23),
("blive","Vi kan bare blive, blive herhjemme lige nu",[42.25,42.38,42.56,42.90,43.49,43.65,44.16,44.47],44.62),
("ri1","Mami rica,",[59.65,60.05],60.98),
("aj1","aj-ja-ja-ja",[60.994],62.20),
("bo","Bo-bonita,",[62.25],63.45),
("aj2","aj-ja-ja-ja",[63.494],64.62),
("ni","Mami nita,",[64.64,65.08],65.95),
("aj3","aj-ja-ja-ja",[65.994],67.10),
("ri2","Mami rica",[67.14,67.56],67.85),
("gus1","(me gusta)",[67.87,67.98],69.45),
("varm","Jeg ka' se, hun kigger hen,",[79.74,79.90,80.04,80.27,80.41,80.67],80.86),
("mand","fordi at mand er varm",[80.87,81.21,81.51,81.80,81.95],82.14),
("salsa","Mamacita, sig mig, hvor du har din salsa fra",[82.16,82.86,83.04,83.20,83.36,83.50,83.70,84.00,84.46],84.72),
("ryk","Rykker tættere,",[84.77,85.06],85.36),
("dans","bare fordi hun gerne vil danse med mig",[85.38,85.58,85.83,86.01,86.21,86.49,86.79,86.95],87.18),
("zanz","Så jeg la' hende smage lidt af Zanzibar",[87.22,87.42,87.58,87.87,88.15,88.50,88.69,88.86],89.60),
("gus2","(me gusta)",[89.62,89.79],90.30),
("lam","Helt lam ind på Balthazar",[90.37,90.54,90.99,91.15,91.34],92.12),
("sans","Hælder ned, til vi ikke flere sanser har",[92.20,92.56,92.84,93.02,93.24,93.50,93.80,94.35],94.70),
("ay","Ay, mig og dig, vi burde tage herfra",[94.79,95.38,95.60,95.73,96.03,96.18,96.49,96.93],97.22),
("haand","Mami, tag min hånd,",[97.24,97.76,98.00,98.13],98.36),
("mig","for du burde tage med mig",[98.37,98.50,98.67,99.00,99.16,99.28],99.74)]
def v(T): return T-(19.757 if T<50 else 34.757 if T<75 else 44.757)
if __name__=='__main__':
    UD=[]; foer=-1
    for k,t,w,s in LIN:
        o=t.split(' '); assert len(o)==len(w),(k,len(o),len(w)); assert all(a<b for a,b in zip(w,w[1:])),k; assert v(w[0])>=foer-1e-6,k; foer=v(s); assert s>w[-1]
        UD.append(dict(k=k,t=t,ord=[[a,round(v(b),3)] for a,b in zip(o,w)],slut=round(v(s),3))); print('%-7s %6.2f-%6.2f %s'%(k,UD[-1]['ord'][0][1],UD[-1]['slut'],t))
    json.dump(UD,open('ordtider.json','w'),ensure_ascii=False,indent=0)
