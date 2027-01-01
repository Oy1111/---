# ordene i videoen mod sangteksten, og tiderne mod vokalen
import re,sys; sys.path.insert(0,'frys' if 0 else 'kode'); from film import *
W_=[(t,o) for q in BLOK for o,_,_,_,t,_,_ in q.R]+[(t,o) for o,t in LED1+LED2]+[(T(40.44),'HVA-'),(T(24.67),'NUL'),(T(24.99),'SEKS'),(T(25.31),'NUL'),(T(25.63),'SEKS')]; W_.sort(); har=' '.join(o for _,o in W_)
TX="""Det min livsstil, ikk' min hobby Jeg var på, helt blæst, tæl peng', siden nul-seks (nul-seks) Der ikk' så meget vi går op i Ikk' snak, ikk' stik, laylow - bar' hold kæft
Det min livsstil, ikk' min hobby Jeg var på, helt blæst, tæl peng', siden nul-seks (nul-seks) Der ikk' så meget vi går op i Ikk' snak, ikk' stik, laylow - bar' hold kæft
Livsstil, ikk' nogen hobby Ikk' så meget vi går op i, ikk' så meget vi går op i Me-men du kan godt se, at det grøn' Det kom' i forskellige farve', som teletubbies Hva-hva' vil du ha' jeg ska' sige, man har ikk' så meget at sige
Nederen over, men så'n er det (så'n er det) De-e-det op til dig at gør noget ve' og stress der kommer Ingen kan kontakt mig, selvom holdet, fuck det' (peng') Ka-a-kan ikk' andet end at grin' For de ikk' andet end jokes og klovn'
Og hvis du blir' taget, ikk' sig noget, ikk' nævn nogen navn' Det min livsstil, ikk' min hobby Jeg var på, helt blæst, tæl peng', siden nul-seks (nul-seks)"""
n=lambda s:re.sub(r"[^a-zæøå' ]",' ',s.lower()).split(); a,b_=n(har),n(TX); print(len(a),len(b_),'ENS' if a==b_ else 'FORSKEL')
if a!=b_:
    import difflib; [print(x) for x in difflib.ndiff(b_,a) if x[0]!=' ']
tt=[t for t,_ in W_]; print('tider stiger:',all(x<y for x,y in zip(tt,tt[1:])),'foerste/sidste',round(tt[0],2),round(tt[-1],2),'SEK',round(SEK,2))
vis=[(q.R[0][0],round(q.til-q.R[-1][4],2)) for q in BLOK]; print('korteste tid fra sidste ord til blokken er vaek:',sorted(vis,key=lambda x:x[1])[:8])
