"""hent.py MAPPE: de rigtige fotos til filmen, i stor størrelse fra Pexels (gratis licens). Nummeret er tallet sidst i fotoets adresse.
Find nye: websøgning på "pexels <engelsk ord> black and white photo", og tag tallet fra adressen. Kør roligt, ét ad gangen."""
import os,sys,time,urllib.request
F=dict(haand=19650674,telefon=6279115,blok=7967488,kasse=37183548,venner=18337417,kalender=9810172,ski=15974815,dame=3812754,dronning=27515528,tacho=17793820,moenter=20407406,
    baenk=24284154,fisker=27196588,bon=14647295,line=2225771,hund=5810172,bus1=12382509,svane=2983136,jet=14983522,yacht=18274194,skak=4038397,loeb=18066197)
F['is']=19820885
if __name__=='__main__':
    ud=sys.argv[1]; os.makedirs(ud,exist_ok=True)
    for n,i in F.items():
        f=f'{ud}/{n}.jpg'
        if os.path.exists(f): continue
        q=urllib.request.Request(f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=2200',headers={'User-Agent':'Mozilla/5.0'})
        open(f,'wb').write(urllib.request.urlopen(q,timeout=60).read()); print(n,os.path.getsize(f)//1000,'kB'); time.sleep(1.5)
