"""hvor laenge staar hvert ord frit, foer naeste overgang begynder?"""
import json; from film import *; hent(); D=json.load(open(os.path.join(ROD,'lyd','ordtider.json'))); st=[s-d*k.get('m',.5) for s,g,i,d,k in SCENER][1:]+[TOT-SCENER[0][3]*SCENER[0][4]['m']]
for l in D:
    for w,t in l['ord']:
        n=min(x for x in st if x>t); 
        if n-t<.32: print('%-10s %.2f -> %.2f  %.2f s'%(w,t,n,n-t))
print('scener',len(SCENER),'klip pr. minut %.1f'%(len(SCENER)/TOT*60))
