#!/usr/bin/env python3
"""STIL-KATALOGET: billeder af alle gemte stile med navn, så brugeren kan pege ("brug Piñataen").
  python3 stile/katalog.py          skriver stile/3d-stilene.jpg, stile/otte-flade.jpg og stile/Stil-katalog.pdf ud fra kartotek.json, klar.json og previews (side 1 er stile/de-16.jpg, side 2 og 3 er stile/seks-stile-7-12.jpg og stile/seks-nye-stile.jpg). Kør den, når en ny stil er gemt.
"""
import json,os,skia
D=os.path.dirname(os.path.realpath(__file__));ROD=os.path.abspath(os.path.join(D,'..','..','..','..'));TT=os.path.join(D,'..','template','ting','ttf')
K=json.load(open(D+'/kartotek.json',encoding='utf-8'));K=K if isinstance(K,list) else K['stile']
UD=[('rapper-foto','Rapperens foto'),('papirklip','Papirklip'),('flad-grafik','Flad grafik'),('streg','Tegnet streg'),('film','Rigtige filmklip'),('tryk-papir','Tryk og papir'),('skaerm','Skærm'),('lys','Lys på sort'),('foto-ting','Foto af en ting'),('3d','3D (kun når du siger det)')]
A=skia.Typeface.MakeFromFile(TT+'/anton.ttf');B=skia.Typeface.MakeFromFile(TT+'/inter-600.ttf')
B_,RK,H=1080,8,320                                   # bredde, luft, højde på previewet
def billede(x):
    p=x.get('preview');p=p and os.path.join(ROD,p)
    return skia.Image.open(p) if p and os.path.exists(p) else None
def linjer(s,f,b):
    o=[''];
    for w in s.split():
        if f.measureText((o[-1]+' '+w).strip())<=b: o[-1]=(o[-1]+' '+w).strip()
        else: o.append(w)
    return o
def raekke(c,x,y,n=6):
    """navn, kort forklaring og n billeder. Giver højden."""
    f=skia.Font(A,46);g=skia.Font(B,25);c.drawString(x['navn'],24,y+52,f,skia.Paint(Color=0xFFFFFFFF,AntiAlias=True));h=66
    for l in linjer(x['kort'],g,B_-48)[:2]: c.drawString(l,24,y+h+24,g,skia.Paint(Color=0xFFB9B9B9,AntiAlias=True));h+=32
    I=billede(x);h+=12
    if I:
        v=[1,2,3,4,5,6] if n==6 else list(range(n));b=(B_-48-(n-1)*6)/n;q=b*320/180
        for i,k in enumerate(v): c.drawImageRect(I,skia.Rect.MakeXYWH(k*180,0,180,320),skia.Rect.MakeXYWH(24+i*(b+6),y+h,b,q),skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        h+=q
    return h+34
def hoejde(x,n=6):
    g=skia.Font(B,25);return 66+32*len(linjer(x['kort'],g,B_-48)[:2])+12+(((B_-48-(n-1)*6)/n)*320/180 if billede(x) else 0)+34
def side(c,titel,under,L,w=None):
    c.clear(0xFF101010);c.drawString(titel,24,92,skia.Font(A,76),skia.Paint(Color=0xFFFFD23F,AntiAlias=True));c.drawString(under,24,136,skia.Font(B,27),skia.Paint(Color=0xFFE8E8E8,AntiAlias=True));y=172
    for x in L: y+=raekke(c,x,y)
    return y
def klar_side():
    """de otte flade stilarter, der ligger klar (klar.json): ét billede til hver, med nummer og navn"""
    L=[x for x in json.load(open(D+'/klar.json',encoding='utf-8')) if x['gruppe']=='flad'];I=skia.Image.open(D+'/preview/otte-flade.jpg');b=(B_-48-3*14)/4;q=b*320/180;h=int(172+2*(q+176));S=skia.Surface(B_,h);c=S.getCanvas()
    c.clear(0xFF101010);c.drawString('OTTE FLADE STILARTER',24,92,skia.Font(A,76),skia.Paint(Color=0xFFFFD23F,AntiAlias=True));c.drawString('Sig navnet, fx "brug Telenovela", eller "flad stil 3"',24,136,skia.Font(B,27),skia.Paint(Color=0xFFE8E8E8,AntiAlias=True))
    for i,x in enumerate(L):
        X,Y=24+i%4*(b+14),172+i//4*(q+176);c.drawImageRect(I,skia.Rect.MakeXYWH(i*180,0,180,320),skia.Rect.MakeXYWH(X,Y,b,q),skia.SamplingOptions(skia.CubicResampler.Mitchell()));f=skia.Font(A,34);c.drawString(f"{x['nr']}. {x['navn']}",X,Y+q+44,f,skia.Paint(Color=0xFFFFFFFF,AntiAlias=True));g=skia.Font(B,18)
        for j,l in enumerate(linjer(x['kort'],g,b)[:4]): c.drawString(l,X,Y+q+72+j*23,g,skia.Paint(Color=0xFFB9B9B9,AntiAlias=True))
    return S,h
def seks_side(ark,fra):
    """seks af de tolv stile med rigtige billeder og rigtigt lys: et ark (3 x 2) med navn under hver, fra nummer fra"""
    L=[x for x in json.load(open(D+'/klar.json',encoding='utf-8')) if x['gruppe']=='lys' and fra<=x['nr']<fra+6];I=skia.Image.open(D+'/'+ark);bi,hi=I.width()/3,I.height()/2;b=(B_-48-2*14)/3;q=b*hi/bi;h=int(172+2*(q+176));S=skia.Surface(B_,h);c=S.getCanvas()
    c.clear(0xFF101010);c.drawString(f'STIL {fra} TIL {fra+5}',24,92,skia.Font(A,76),skia.Paint(Color=0xFFFFD23F,AntiAlias=True));c.drawString('Rigtige billeder og rigtigt lys. Sig navnet eller nummeret, fx "lys stil '+str(fra+2)+'"',24,136,skia.Font(B,27),skia.Paint(Color=0xFFE8E8E8,AntiAlias=True))
    for i,x in enumerate(L):
        X,Y=24+i%3*(b+14),172+i//3*(q+176);c.drawImageRect(I,skia.Rect.MakeXYWH(i%3*bi,i//3*hi,bi,hi),skia.Rect.MakeXYWH(X,Y,b,q),skia.SamplingOptions(skia.CubicResampler.Mitchell()));c.drawString(f"{x['nr']}. {x['navn']}",X,Y+q+44,skia.Font(A,34),skia.Paint(Color=0xFFFFFFFF,AntiAlias=True));g=skia.Font(B,18)
        for j,l in enumerate(linjer(x['kort'],g,b)[:4]): c.drawString(l,X,Y+q+72+j*23,g,skia.Paint(Color=0xFFB9B9B9,AntiAlias=True))
    return S,h
def main():
    d3=[x for x in K if x['ud']=='3d'];h=int(172+sum(hoejde(x) for x in d3)+10);S=skia.Surface(B_,h);side(S.getCanvas(),'3D-STILENE',f'{len(d3)} stile. Sig navnet, fx "brug {d3[4]["navn"]}", så bliver den brugt.',d3)
    S.makeImageSnapshot().save(D+'/3d-stilene.jpg',skia.kJPEG,86);n=0
    st=skia.FILEWStream(D+'/Stil-katalog.pdf');doc=skia.PDF.MakeDocument(st);MAX=2300
    I=skia.Image.open(D+'/de-16.jpg');h=I.height()*B_/I.width();c=doc.beginPage(B_,h);c.drawImageRect(I,skia.Rect.MakeWH(B_,h),skia.SamplingOptions(skia.CubicResampler.Mitchell()));doc.endPage();n+=1      # de 16, det nyeste ark
    for ark,fra in (('seks-stile-7-12.jpg',7),('seks-nye-stile.jpg',1)): S,h=seks_side(ark,fra);c=doc.beginPage(B_,h);c.drawImage(skia.Image.MakeFromEncoded(S.makeImageSnapshot().encodeToData(skia.kJPEG,88)),0,0);doc.endPage();n+=1
    S,h=klar_side();c=doc.beginPage(B_,h);c.drawImage(skia.Image.MakeFromEncoded(S.makeImageSnapshot().encodeToData(skia.kJPEG,86)),0,0);doc.endPage();n+=1;S.makeImageSnapshot().save(D+'/otte-flade.jpg',skia.kJPEG,88)
    for ud,navn in UD:
        L=sorted([x for x in K if x['ud']==ud],key=lambda x:billede(x) is None);S_=[[]];y=172
        for x in L:
            q=hoejde(x)
            if y+q>MAX and S_[-1]: S_.append([]);y=172
            S_[-1].append(x);y+=q
        for i,s in enumerate(S_):
            h=int(172+sum(hoejde(x) for x in s)+10);S=skia.Surface(B_,h);side(S.getCanvas(),navn.upper(),f'{len(L)} stile'+(f' · side {i+1} af {len(S_)}' if len(S_)>1 else '')+' · sig bare navnet',s)
            c=doc.beginPage(B_,h);c.drawImage(skia.Image.MakeFromEncoded(S.makeImageSnapshot().encodeToData(skia.kJPEG,80)),0,0);doc.endPage();n+=1
    doc.close();st.flush();del st;print(len(K),'stile,',n,'sider;',*(f'{q} {os.path.getsize(D+"/"+q)/1e6:.1f} MB' for q in ('3d-stilene.jpg','Stil-katalog.pdf')))
if __name__=='__main__': main()
