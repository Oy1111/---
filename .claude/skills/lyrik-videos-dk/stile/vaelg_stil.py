#!/usr/bin/env python3
"""Trækker, hvad næste edit skal bygges af (brugerens regel 2026-12-23).

  python3 stile/vaelg_stil.py                      træk
  python3 stile/vaelg_stil.py --gem "Sang" "Stilnavn" medie-id kilde cover-rolle   skriv den færdige video i historikken
  python3 stile/vaelg_stil.py --test 20000         mål chancerne

FØRST: python3 stile/link.py LINK (kig altid på linket).
COVERET (brugeren 2026-12-23, kl. 19.23, nyeste): "du skal ikke hele tiden bruge coveret til at lave en stil". Derfor trækkes coverets rolle:
slet ikke / kun farverne / som en ting i videoen / hele stilen. "Hele stilen" kommer kun ca. hver 11. gang og aldrig, hvis en af de sidste 5 var det.
IDÉEN kommer altid fra sangen selv (titel, hovedord, dobbeltbetydning). Lodtrækningen bestemmer kun, hvad
billederne laves af: rapperens musikvideo/fotos, ægte ting, et ægte sted, håndværk/tegnet, en skærm eller 3D.
Ca. 92 % helt nyt, ca. 8 % en gammel stil igen. Samme kilde kommer aldrig to gange i træk. 3D kommer kun ca. hver 20. gang
og aldrig, hvis en af de sidste 8 videoer var 3D.
"""
import json,os,re,secrets,sys,datetime
D=os.path.dirname(os.path.abspath(__file__));H=os.path.join(D,'historik.json')
R=secrets.SystemRandom()
GENBRUG=.08      # chance for en stil, der er brugt før
# hvad billederne laves af: (vægt, beskrivelse). Vægtene følger brugerens 13 referencer fra 2026-12-23
KILDER={
 'rapper':(28,'rapperens egen musikvideo eller fotos: klippet ud, i en ramme, på dias, bag glas, i en avis. Find dem med python3 stile/rapper.py "Navn" mappe --link LINK (pressefoto, covers, musikvideo, klipper fri), eller brug det, brugeren sender. Ansigt og krop ændres ikke. Findes der intet, så træk om'),
 'ting':(26,'ægte ting set som fotos: ÉN ting fra titlen eller teksten er hele scenen (telefon, benzinstander, nøgler, kort, kvittering). Byg dem af fotos, tryk eller tegning oppefra eller forfra, ikke som et 3D-rum'),
 'sted':(12,'et ægte sted, som alle danskere kender, med lys, der skifter (opgang, kiosk, S-tog, venteværelse). Brug frie fotos, collage eller tegning, ikke et 3D-rum'),
 'haandvaerk':(20,'håndlavet eller trykt: tegning, tryk, stof, papir, materiale'),
 'skaerm':(8,'en skærm eller et stykke papir fra hverdagen: app, hjemmeside, spil, tv, dokument'),
 '3d':(8,'3D, men en helt anden verden og et andet materiale end de tidligere 3D-videoer'),
}
# hvad coveret må bestemme: (vægt, beskrivelse)
COVER={
 'slet ikke':(36,'coveret bruges ikke, videoen får sin helt egen verden'),
 'farverne':(28,'tag 2-3 farver fra coveret (link.py skriver dem). Idé, ting og sted er noget helt andet'),
 'som en ting':(20,'et billede af coveret er med ét eller to steder: plade, plakat, mobil, klistermærke, avis, dias, eller kun som første og sidste billede. Resten er sin egen verden'),
 'hele stilen':(16,'coveret er blevet levende: samme teknik, farver, motiv og skrift, men en ny historie. Kun når linket er et cover (er det en musikvideo, så brug "farverne")'),
}
SKAERM={'skaerm'}                       # medie-familier, der hører til kilden 'skaerm'
PAUSE_FAM=2      # samme slags medie må ikke komme igen i de næste 2 videoer
PAUSE_STIL=8     # en gammel stil skal have ligget stille i mindst 8 videoer
PAUSE_COVER=5    # "hele stilen fra coveret" kun nogle få gange
PAUSE_3D=8       # brugeren 2026-12-23 (to gange): 3D kun få gange. Mindst 8 videoer imellem
# id: (familie, beskrivelse)
MEDIER={
 'broderi':('tekstil','broderi på stof: sting for sting, trådender og knuder, stramt i en broderramme'),
 'strik':('tekstil','strikket mønster, hvor maskerne skifter farve og bliver til billeder'),
 'linoleum':('tryk','linoleumstryk: sort farve rulles på, papiret trækkes af, små skærespor'),
 'risograph':('tryk','risograph i 2-3 stærke farver med forskudte lag og korn'),
 'avis':('tryk','forsiden af en avis, hvor fotos og overskrifter lever'),
 'traesnit':('tryk','japansk træsnit: flade farver, bølger og regn i streger, ét tryk pr. farve'),
 'cinemaplakat':('tryk','håndmalede biografplakater, der skiftes på facaden'),
 'frimaerker':('tryk','frimærker i et album, hvert ord får sit eget mærke og stempel'),
 'origami':('papir','ét ark papir, der foldes om og om igen til det næste motiv'),
 'popup':('papir','pop-up-bog, hvor hver side folder en scene ud'),
 'neonroer':('lys','bøjede neonrør på sort væg, der tændes led for led'),
 'skyggeteater':('lys','skyggeteater med hænder og figurer bag et lagen'),
 'lysmaling':('lys','lysmaling i mørke: lang lukkertid og én lygte, der tegner'),
 'overhead':('lys','overheadprojektor: transparenter lægges oven på hinanden med hånden'),
 'sandlys':('materiale','sand på et lysbord, hvor fingre tegner og visker ud'),
 'blaek-vand':('materiale','blæk og farve, der falder i vand og danner billeder'),
 'madbord':('materiale','mad på et bord set oppefra: sukker, sauce og brødkrummer bliver til motiver'),
 'magneter':('materiale','køleskabsdøren: magnetbogstaver, sedler og magneter flytter sig'),
 'vandfarve':('tegnet','vandfarve på groft papir, farven løber ud og tørrer foran dig'),
 'kuglepen':('tegnet','kuglepenstegninger i et ternet kladdehæfte, der blader sig selv'),
 'hvidblyant':('tegnet','hvid blyant på sort papir, tætte streger der følger formen, lys fra én lampe'),
 'arkitekt':('tegnet','arkitekttegning: plan, snit og mål i hvid streg på blåt'),
 'boernebog':('tegnet','gammel børnebog med varme illustrationer, men mørk tekst'),
 'ascii':('skaerm','terminal: alt er bygget af tegn og bogstaver'),
 'pixelkalender':('skaerm','LED-tavle og digitalskilte som på en station'),
 'karaoke':('skaerm','karaoke-bar med dårlig 90er-video og tekst, der farves'),
 'tv-zapping':('skaerm','gammelt tv, hvor hver linje er en ny kanal'),
 'kvittering':('ting','en kvittering, der printes hele vejen gennem sangen'),
 'kassette':('ting','kassettebånd og mixtape-cover, båndet bliver til streger og steder'),
 'tarot':('ting','tarotkort, der vendes ét for ét'),
 'arkivmappe':('ting','en sagsmappe med bilag, stempler og clips'),
 'bord':('ting','et bord set lige oppefra i lampelys: tingene fra sangen glider hen over pladen, og ordene er skåret i træet og bliver fyldt'),
 'pinata':('papir','alt er en piñata af crepepapir i en snor, der bliver slået i stykker på slaget, og ordene er skåret i papirflag'),
 'noegleknippe':('ting','ting fra en lomme tømt ud på et bord, hver ting har en linje'),
 'finer':('trae','indlagt træ: billeder lagt af tynde stykker i mange træsorter, og årerne løber igennem dem'),
 'marionet':('trae','trædukker i snore på en lille scene, hænderne ses foroven'),
 'laserskaaret':('trae','laserskåret krydsfiner i lag med brændte kanter og lys bagved'),
 'skyggeboks':('papir','klippet papir i ti lag i en kasse med lys bagved'),
 'xerox':('tryk','sort-hvid fotokopi med hvid sakse-kant, tape og én neonfarve'),
 'tapet':('tryk','tapetet i stuen: mønstret lever, og hjørnerne skaller af'),
 'stempel':('tryk','gummistempler og stempelpude på et gammelt skema'),
 'strygeperler':('materiale','strygeperler på plade: billederne er små plastikrør, og strygejernet smelter dem sammen'),
 'mosaik':('materiale','små fliser i fuge, der lægges og vendes'),
 'gele':('materiale','tingene ligger fanget i klar gelé på et fad og dirrer på slaget'),
 'frost':('materiale','isblomster på en rude, der vokser til billeder, og en finger der smelter dem'),
 'flipbog':('tegnet','en flipbog i en hånd: tommelfingeren slipper siderne på slaget'),
 'spejle':('lys','alt ses i spejle: sidespejl, barberspejl, diskokugle, vandpyt'),
 'tekst-tv':('skaerm','Tekst-TV: sidetal, klodset grafik og otte farver'),
 'metrokort':('typo','linjerne på et S-togskort bliver til figurer, og stationerne er ordene'),
 'dymo':('typo','ord på prægede plaststrimler og mærkater, der sættes på ting'),
 'typografi':('typo','kun bogstaver: ordene selv er bygninger, folk og vejr'),
 'skilte':('typo','vejskilte, butiksskilte og gadenavne danner sætningerne'),
}
TRE_D_STILE=('Gips & Guld','Neonlys-film','Neon-avatar','3D-gården','3d')   # navne der er 3D
er3d=lambda n:'3d' in n.lower() or n in TRE_D_STILE
RAMMER=['ét sted, der ændrer sig med døgnet','en rejse fra A til B','én ting, der bliver større og større','en samling, der bliver fyldt op','et rum, der bliver tømt','noget, der går i stykker og samles igen','en hånd, der laver det hele foran dig','et spor, vi følger']
KAMERA=['fast oppefra','langsomt fremad i én tagning','sidelæns kørsel','ind gennem ét motiv til det næste','roterende om midten','håndholdt og tæt på','trækker sig ud hele videoen, så helheden først ses til sidst']
TEKST=['ordene laves af selve materialet','ordene ligger der på forhånd og bliver afsløret','ordene falder på plads på slaget','ordene skubber til tingene i scenen','ordene bliver til det, de betyder','ordene slides, brænder eller vaskes væk']
FARVER=['to farver og papir','én farve pr. del af sangen','sort-hvid med én farve','varme støvede farver','kolde farver med ét varmt lys','klare primærfarver']
EN_TAGNING=('langsomt fremad i én tagning','trækker sig ud hele videoen, så helheden først ses til sidst','sidelæns kørsel')
KLIP={'ingen klip: én tagning, og alt skifter inde i samme verden':3,'roligt: 20-30 skift i minuttet':5,'hurtigt: 60-90 skift i minuttet, lige på slagene':3}   # maalt paa de 16 referencer
# greb fra referencerne med færdig kode i skillets template/ting/ (se references/reference-teknik.md). Tre trækkes som forslag
GREB=['skiltet skyder op på en pind lige på ordet (skilte.py)','byskiltet klikkes på plads og bliver liggende (skilte.py)','sedler, der bøjer og flyver forbi kameraet (seddel.py)','sedler, der lander i en bunke og bliver talt (seddel.py)',
 'seddeltælleren løber op til tallet i teksten (seddeltaeller.py)','bilen kører ind i videoens eget materiale, og stjernen tændes (bil.py)','en hånd tørrer duggen af ruden (rude.py)','ordet skrives med en finger i duggen og løber (rude.py)',
 'vandet stiger i ruden, og noget synker (rude.py)','masken strikkes og rulles ned, række for række (maske.py)','kæden falder ned om halsen og glimter gennem bogstaverne (kaede.py)','papiret rives over, og næste scene ligger bagved (papirer.py)',
 'papiret brænder langs en glødende kant (papirer.py)','bonen kører ud og fortæller linjen (papirer.py)','breve og rykkere hober sig op (papirer.py)','persiennen lukker på ordet','kalenderbladene drejer væk hurtigere og hurtigere','muren bygges sten for sten',
 'næste scene ses lille i en rude eller en skærm og vokser til fuld størrelse','en lup finder det rigtige billede',
 'et ægte logo drejer i 3D på slaget (maerker.drej)','en væg af ægte logoer ruller bag teksten (maerker.vaeg)','logoet fra teksten er strikket, skåret i træ eller bøjet i neon (maerker.logo)','Danske Bank-automaten sluger kortet og spytter sedlerne ud (automat.py)',
 'kortet bliver AFVIST, og skærmen ryster (automat.py)','bus 5C kører ind med bydelens navn i ruden (bil.py)','telefonen viser sms, opkald eller MobilePay på ordet (skaerme.py)','Nokia 3310 skriver linjen tast for tast (udklip.nokia)','Rolex-viserne løber til klokkeslættet i teksten (udklip.ur)',
 'mønterne drejer og triller (udklip.moentregn)','girokortet får stemplet RYKKER (papirer.giro)']
def hist(): return json.load(open(H)) if os.path.exists(H) else []
def stile():
    n=re.findall(r'^\| \*\*(.+?)\*\*',open(os.path.join(D,'README.md')).read(),re.M);return list(dict.fromkeys(n))
def rolle(h):
    nylig=any(q.get('cover')=='hele stilen' for q in h[-PAUSE_COVER:]);k=[c for c in COVER if not (nylig and c=='hele stilen')];return R.choices(k,[COVER[c][0] for c in k])[0]
def traek(h):
    x=_traek(h);x['cover']=rolle(h)
    if x['cover']=='hele stilen': x.update(type='coveret bliver levende',kilde='cover',familie='cover',medie='cover');[x.pop(k,0) for k in('stil','billeder','medie_beskrivelse','farver')]
    if 'ramme' not in x: x.update(ramme=R.choice(RAMMER),kamera=R.choice(KAMERA),tekst=R.choice(TEKST))
    x['klip']=list(KLIP)[0] if x['kamera'] in EN_TAGNING else R.choices(list(KLIP),list(KLIP.values()))[0];x['greb']=R.sample(GREB,3);return x
def _traek(h):
    sidst=h[-1].get('kilde') if h else None;tred=any(q['familie']=='3d' for q in h[-PAUSE_3D:])
    gamle=[s for s in stile() if s not in {x['stil'] for x in h[-PAUSE_STIL:]}]
    if tred: gamle=[g for g in gamle if not er3d(g)]             # 3D kun efter en lang pause
    if gamle and R.random()<GENBRUG:
        g=R.choice(gamle);return dict(type='gammel stil igen',stil=g,familie='3d' if er3d(g) else 'gammel',kilde='3d' if er3d(g) else 'gammel')
    ks=[k for k in KILDER if k!=sidst and not (k=='3d' and tred)];kilde=R.choices(ks,[KILDER[k][0] for k in ks])[0];x=dict(type='ny idé',kilde=kilde,billeder=KILDER[kilde][1])
    if kilde in('haandvaerk','skaerm'):
        ny_fam={q['familie'] for q in h[-PAUSE_FAM:]};brugt={q.get('medie') for q in h};ok=[m for m,(f,_) in MEDIER.items() if (f in SKAERM)==(kilde=='skaerm')]
        m=R.choice([m for m in ok if m not in brugt and MEDIER[m][0] not in ny_fam] or [m for m in ok if m not in brugt] or ok);x.update(medie=m,familie=MEDIER[m][0],medie_beskrivelse=MEDIER[m][1])
    else: x.update(medie=kilde,familie=kilde)
    x.update(ramme=R.choice(RAMMER),kamera=R.choice(KAMERA),tekst=R.choice(TEKST),farver=R.choice(FARVER));return x
IDE='''
Find idéen i sangen, før du bygger noget (idebank.md i skillet har dobbeltbetydninger og færdige idéer til inspiration):
 1. Skriv 5 idéer ud fra titlen og hovedordet: en ting, et sted, en dobbeltbetydning, en situation alle kender, og rapperen selv.
 2. Streg dem, der ligner noget i stile/README.md.
 3. Vælg den, man forstår på ét sekund uden lyd, og som kan bære HELE teksten på samme sted med samme ting.
 4. Hver linje skal vise sine ord med ting, der hører hjemme i den verden. Outroen (LIKE/FØLG/SKRIV) også.
 5. Alle mærker er de ægte (maerker.py, skilte.py, bil.py; mangler ét: python3 stile/logo.py find "navn"). Enkelte ting må være 3D i alle stile. Penge er danske.
Eksempel: "Vender i Morgen" -> tromlen i en vaskekælder er verden, og displayet tæller ned til i morgen.'''
if __name__=='__main__':
    a=sys.argv[1:];h=hist()
    if a[:1]==['--gem']:
        sang,stil,m=a[1:4];fam='3d' if m=='3d' else MEDIER[m][0] if m in MEDIER else m;kil=a[4] if len(a)>4 else '3d' if fam=='3d' else 'skaerm' if fam in SKAERM else 'haandvaerk' if m in MEDIER else m;assert kil in [*KILDER,'cover','gammel'],'kilde skal være en af: '+', '.join([*KILDER,'cover','gammel'])
        cov=a[5] if len(a)>5 else 'slet ikke';assert cov in COVER,'cover-rolle skal være en af: '+', '.join(COVER)
        h.append(dict(dato=str(datetime.date.today()),sang=sang,stil=stil,medie=m,familie=fam,kilde=kil,cover=cov));json.dump(h,open(H,'w'),ensure_ascii=False,indent=1);print('gemt:',h[-1])
    elif a[:1]==['--test']:
        n=int(a[1]);hh=list(h);T={};C={};ens=0;gl=0;taet=0
        for _ in range(n):
            x=traek(hh);k=x['kilde'];gl+=x['type']=='gammel stil igen';C[x['cover']]=C.get(x['cover'],0)+1;taet+=x['cover']=='hele stilen' and any(q.get('cover')=='hele stilen' for q in hh[-PAUSE_COVER:]);T[k]=T.get(k,0)+1;ens+=bool(hh) and k==hh[-1].get('kilde') and k!='gammel';hh.append(dict(stil=x.get('stil','ny'),medie=x.get('medie') if n<9 else None,familie=x['familie'],kilde=k,cover=x['cover']))
        print(f'{n} træk: gammel stil igen {100*gl/n:.1f} %, samme kilde to gange i træk {100*ens/n:.1f} %');print(', '.join(f'{k} {100*v/n:.1f} %' for k,v in sorted(T.items(),key=lambda q:-q[1])));print('coveret: '+', '.join(f'{k} {100*v/n:.1f} %' for k,v in C.items())+f'; to hele cover-videoer inden for {PAUSE_COVER}: {taet}')
    else:
        x=traek(h)
        for k,v in x.items(): print(f'{k}: {v}'+(f' ({COVER[v][1]})' if k=='cover' else '')) if k!='greb' else print('greb, du kan bygge ind:',*v,sep='\n  - ')
        print(IDE)
