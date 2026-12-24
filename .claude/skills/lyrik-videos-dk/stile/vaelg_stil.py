#!/usr/bin/env python3
"""Trækker, hvordan næste edit skal SE UD, og finder gemte stile frem (brugerens regler 2026-12-23 og 2026-12-24).

  python3 stile/vaelg_stil.py                      træk til en ny video
  python3 stile/vaelg_stil.py --brug "Piñataen"    brugeren har nævnt en stil: opskrift, kode, preview og regler for den. Også "3d", "xerox", "tatovering" ...
  python3 stile/vaelg_stil.py --liste              alle gemte stile, sorteret efter udseende (3D-stilene for sig)
  python3 stile/vaelg_stil.py --gem "Sang" "Stilnavn" medie-id udseende cover-rolle   skriv den færdige video i historikken
  python3 stile/vaelg_stil.py --test 20000         mål chancerne

FØRST: python3 stile/link.py LINK (kig altid på linket).
3D MÅLES PÅ, HVORDAN DET SER UD (brugeren 2026-12-24: "jeg føler lige nu, du laver bare 3D hele tiden"). Alt, der ligner noget fra et 3D-program,
tæller som 3D, også når filmen er sat sammen i 2D: ting og rum fra Blender, figurer med rundt lys og skygge, realistiske borde og gårde med ting på.
3D bliver derfor ALDRIG trukket. Det bliver kun brugt, når brugeren siger det (--brug "3d" eller stilens navn). Enkelte små ting (et logo, der drejer, en mønt, en seddel) er i orden.
IDÉEN kommer altid fra sangen selv. Lodtrækningen bestemmer kun, hvordan den ser ud. Samme udseende kommer aldrig igen i de næste to videoer.
COVERET (brugeren 2026-12-23): slet ikke / kun farverne / som en ting / hele stilen. "Hele stilen" kun ca. hver 11. gang og aldrig, hvis en af de sidste 5 var det.
"""
import json,os,re,secrets,signal,sys,datetime,unicodedata
signal.signal(signal.SIGPIPE,signal.SIG_DFL)
D=os.path.dirname(os.path.realpath(__file__));H=os.path.join(D,'historik.json');SK=os.path.dirname(D);ROD=os.path.abspath(os.path.join(SK,'..','..','..'))
R=secrets.SystemRandom()
GENBRUG=.08      # chance for en stil, der er brugt før (aldrig en 3D-stil)
PAUSE_UD=2       # samme udseende må ikke komme igen i de næste 2 videoer
PAUSE_STIL=8     # en gammel stil skal have ligget stille i mindst 8 videoer
PAUSE_COVER=5    # "hele stilen fra coveret" kun nogle få gange
# HVORDAN DET SER UD: (vægt, beskrivelse, referencer). Vægtene følger de 15 referencer, brugeren har sendt fem gange
UD={
 'rapper-foto':(30,'RIGTIGE FOTOS eller film af rapperen fylder billedet: sort-hvidt, halvtone, xerox, udklip med hvid kant, bag glas, på dias, i bogstaverne. Tingene omkring er også fotos eller tegnet. Billederne: python3 stile/rapper.py "Navn" mappe --link LINK','Gadepenge, Top Boy, Muren, Holy Moly, Knokler hårdt, Carmon 47'),
 'flad-grafik':(24,'FLADE FORMER i 2-4 farver med papirkorn og hårde skygger: plakat, piktogram, tegneserie, billedbog. Mennesker som rene silhuetter eller enkle figurer. Ingen runde overgange fra lys til skygge','Branco, 2 Steppers, Never Sober, Højhuset'),
 'streg':(13,'TEGNET STREG på en rolig bund: blæk, kuglepen, kridt, fedtstift eller streger oven på rigtig film (rotoskop). Stregen lever og ændrer sig','For Livet, Hele Dagen, Feelings'),
 'film':(10,'RIGTIGE FILMKLIP i videoens egne farver: Internet Archive (Prelinger), brugerens klip eller musikvideoen. Klippet efter ordets betydning, med korn, undertekster, masker og delt skærm','Holy Moly, Muren'),
 'tryk-papir':(9,'TRYK OG PAPIR set lige på: riso, linoleum, stempler, frimærker, avis, papirklip, stof. Bunden er rolig, og farven ligger i flade lag','Top Boy, 60\'s, Alright'),
 'skaerm':(8,'EN SKÆRM ELLER ET DOKUMENT fra hverdagen fylder det hele: app, hjemmeside, spil, tekst-tv, formular, kvittering. Alt er fladt og ligner et rigtigt skærmbillede','YouTube 2012'),
 'lys':(3,'GLØD PÅ SORT: neonrør, røg, gnister, lysmaling, projektor. Kun lyset ses, ingen rum og ingen ting med rund skygge','Frk. Escobar'),
 'foto-ting':(3,'ÉT RIGTIGT FOTO af én ting på en rolig bund med ægte lys og skygge (et rigtigt foto, aldrig en render), og næsten intet andet i billedet','Jalousi'),
}
TRE_D='3d'       # kun når brugeren siger det
# hvad coveret må bestemme: (vægt, beskrivelse)
COVER={
 'slet ikke':(36,'coveret bruges ikke, videoen får sin helt egen verden'),
 'farverne':(28,'tag 2-3 farver fra coveret (link.py skriver dem). Idé, ting og sted er noget helt andet'),
 'som en ting':(20,'et billede af coveret er med ét eller to steder: plade, plakat, mobil, klistermærke, avis, dias, eller kun som første og sidste billede. Resten er sin egen verden'),
 'hele stilen':(16,'coveret er blevet levende: samme teknik, farver, motiv og skrift, men en ny historie. Kun når linket er et cover (er det en musikvideo, så brug "farverne")'),
}
# id: (udseende, beskrivelse). Puljen af materialer. Er den ved at være tom for et udseende, så skriv nye ind
MEDIER={
 'halvtone-kaempe':('rapper-foto','ansigtet i kæmpe rasterprikker, der bliver store og små på slaget'),
 'dias-karrusel':('rapper-foto','diasprojektor i et mørkt rum: klik, nyt billede, og ordet er skrevet på diasrammen'),
 'pladecover-vaeg':('rapper-foto','en væg af pladecovers i en pladebutik, og fingeren bladrer til den rigtige'),
 'doerspion':('rapper-foto','næsten alt er sort, og rapperen ses gennem en dørspion, et nøglehul eller en kikkert'),
 'kontaktark':('rapper-foto','fotografens kontaktark: små sort-hvide billeder i rækker, og en rød fedtstift vælger, streger ud og skriver'),
 'fotoautomat':('rapper-foto','strimler fra en fotoautomat: fire billeder ad gangen, og posen skifter på slaget'),
 'plakatlag':('rapper-foto','lag på lag af plakater med rapperen, der bliver revet af og viser den forrige'),
 'foto-tusch':('rapper-foto','sort-hvidt foto med hvid og farvet tusch tegnet ovenpå: streger, kroner, pile og ord, der koger'),
 'pas-foto':('rapper-foto','kort, pas, medlemskort og nøglekort med rapperens foto, stemplet og hullet'),
 'foto-strimler':('rapper-foto','fotoet er skåret i strimler, der forskydes og bliver til et nyt foto på slaget'),
 'jumbotron':('rapper-foto','storskærmen på et stadion eller en station: fotoet er bygget af lysende prikker'),
 'schweizerplakat':('flad-grafik','schweizisk plakat: kæmpe ord, cirkler og diagonaler i to farver, der skubber til hinanden'),
 'en-farve':('flad-grafik','hele skærmen har mærkets eller tingens egen farve, og der er kun ét kæmpe logo eller ét ord ad gangen'),
 'nattog':('flad-grafik','flade silhuetter i vinduerne på et tog, en opgang eller et højhus. Kun lys og mørke'),
 'skilteverden':('flad-grafik','hele historien fortalt med piktogrammer og advarselsskilte, som ændrer sig'),
 'tegneserie-noir':('flad-grafik','sort, creme og én farve med hårde skygger, som et stillbillede fra en graphic novel'),
 'papirsilhuet':('flad-grafik','sorte silhuetter i profil mod store rolige farveflader, i takt med dansen'),
 'billedbog':('flad-grafik','gammel billedbog i tre farver: enkle figurer, store former, lidt forskudt tryk'),
 'spillekort-flad':('flad-grafik','spillekort og lotterikort tegnet fladt, hver linje er et kort med navn og nummer'),
 'landkort-app':('flad-grafik','kortet på telefonen set fladt: vejene staver ordene, og ruten bliver tegnet'),
 'rotoskop':('streg','rigtig film tegnet om til blyant billede for billede, tolv i sekundet'),
 'kuglepen':('streg','kuglepenstegninger i et ternet kladdehæfte, der blader sig selv'),
 'en-linje':('streg','én ubrudt linje, der tegner det hele og aldrig løfter pennen'),
 'arkitekt':('streg','arkitekttegning: plan, snit og mål i hvid streg på blåt'),
 'retstegning':('streg','tegninger fra retssalen: hurtig fedtstift og kul, og tegneren følger med'),
 'tavlekridt':('streg','kridttavlen i klasselokalet: skrives, viskes ud og efterlader spor'),
 'flipbog':('streg','en flipbog: siderne slippes på slaget, og figuren løber'),
 'stumfilm':('film','stumfilm med mellemtekster, blændeåbning, der lukker sig, og ujævn fart'),
 'telenovela':('film','gammel tv-serie med dramatisk zoom og gule undertekster, der ikke passer til det, de siger'),
 'delt-skaerm':('film','to til seks rigtige klip på skærmen ad gangen, og de spiller sammen på slaget'),
 'undervisningsfilm':('film','undervisningsfilm fra 1950\'erne, der forklarer sangens ord helt alvorligt'),
 'super8':('film','familiens smalfilm: varm, rystende, med lyslæk og datoer'),
 'risograph':('tryk-papir','risograph i 2-3 stærke farver med forskudte lag og korn'),
 'avis':('tryk-papir','forsiden af en avis, hvor fotos og overskrifter lever'),
 'traesnit':('tryk-papir','japansk træsnit: flade farver, bølger og regn i streger, ét tryk pr. farve'),
 'cinemaplakat':('tryk-papir','håndmalede biografplakater, der skiftes på facaden'),
 'frimaerker':('tryk-papir','frimærker i et album, hvert ord får sit eget mærke og stempel'),
 'passtempler':('tryk-papir','stempler i et pas: hvert ord slår ned med blæk på guillocheret papir'),
 'stempel':('tryk-papir','gummistempler og stempelpude på et gammelt skema'),
 'xerox':('tryk-papir','sort-hvid fotokopi med hvid saksekant, tape og én neonfarve'),
 'tapet':('tryk-papir','tapetet i stuen: mønstret lever, og hjørnerne skaller af'),
 'dymo':('tryk-papir','ord på prægede plaststrimler og mærkater, der sættes på fotos'),
 'broderi':('tryk-papir','broderi på stof set lige på: sting for sting'),
 'vandfarve':('tryk-papir','vandfarve på groft papir, farven løber ud og tørrer foran dig'),
 'ascii':('skaerm','terminal: alt er bygget af tegn og bogstaver'),
 'afgangstavle':('skaerm','afgangstavlen i lufthavnen: bogstaverne klapper om til ordene'),
 'tekst-tv':('skaerm','Tekst-TV: sidetal, klodset grafik og otte farver'),
 'gammel-iphone':('skaerm','den første iPhone: opkald, sms, kort og alarm i det gamle design'),
 'censureret-sag':('skaerm','et maskinskrevet dokument, hvor de sorte bjælker bliver fjernet, når ordet synges'),
 'karaoke':('skaerm','karaoke-bar med dårlig 90er-video og tekst, der farves'),
 'soegefelt':('skaerm','en søgning, hvor forslagene og "Mente du" fortæller historien'),
 'neonroer':('lys','bøjede neonrør på sort væg, der tændes led for led'),
 'skyggeteater':('lys','skyggeteater med hænder og figurer bag et lagen'),
 'lysmaling':('lys','lysmaling i mørke: lang lukkertid og én lygte, der tegner'),
 'overhead':('lys','overheadprojektor: transparenter lægges oven på hinanden med hånden'),
 'scanner':('foto-ting','ting lagt direkte på en scanner: helt flade, helt skarpe, sort bund, og lyset kører hen over dem'),
 'bevismateriale':('foto-ting','rigtige fotos af ting med nummerskilt og lineal, som i en politirapport'),
}
RAMMER=['ét sted, der ændrer sig med døgnet','en rejse fra A til B','én ting, der bliver større og større','en samling, der bliver fyldt op','et rum, der bliver tømt','noget, der går i stykker og samles igen','en hånd, der laver det hele foran dig','et spor, vi følger','én person, der står stille, mens alt andet skifter']
KAMERA=['stille: kun det, der er i billedet, bevæger sig','langsomt fremad i én tagning','sidelæns kørsel','ind gennem ét motiv til det næste','håndholdt og tæt på','trækker sig ud hele videoen, så helheden først ses til sidst','hårde klip lige på slaget']
TEKST=['ordene laves af selve materialet','ordene ligger der på forhånd og bliver afsløret','ordene falder på plads på slaget','ordene skubber til tingene i scenen','ordene bliver til det, de betyder','ordene slides, brænder eller vaskes væk','ordene står bag personen og bliver skåret af kroppen']
FARVER=['sort-hvid med én farve','creme, sort og én farve','to farver og papir','kolde farver med ét varmt lys','næsten hvidt med sort tekst og én farve','mørk navy med to små farver','støvede farver som en gammel plakat']
EN_TAGNING=('langsomt fremad i én tagning','trækker sig ud hele videoen, så helheden først ses til sidst','sidelæns kørsel')
KLIP={'ingen klip: én tagning, og alt skifter inde i samme verden':3,'roligt: 20-30 skift i minuttet':5,'hurtigt: 60-90 skift i minuttet, lige på slagene':3}   # maalt paa de 16 referencer
# greb fra referencerne med færdig kode i skillets template/ting/ (se references/reference-teknik.md). Tre trækkes som forslag
GREB=['skiltet skyder op på en pind lige på ordet (skilte.py)','byskiltet klikkes på plads og bliver liggende (skilte.py)','sedler, der bøjer og flyver forbi (seddel.py)','sedler, der lander i en bunke og bliver talt (seddel.py)',
 'seddeltælleren løber op til tallet i teksten (seddeltaeller.py)','bilen kører ind i videoens egen streg eller tryk, og stjernen tændes (bil.py)','en hånd tørrer duggen af ruden, og fotoet kommer frem (rude.py)','ordet skrives med en finger i duggen og løber (rude.py)',
 'masken strikkes og rulles ned, række for række (maske.py)','kæden falder ned om halsen og glimter gennem bogstaverne (kaede.py)','papiret rives over, og næste scene ligger bagved (papirer.py)','papiret brænder langs en glødende kant (papirer.py)',
 'bonen kører ud og fortæller linjen (papirer.py)','breve og rykkere hober sig op (papirer.py)','persiennen lukker på ordet','kalenderbladene drejer væk hurtigere og hurtigere','muren bygges sten for sten','næste scene ses lille i en rude eller en skærm og vokser til fuld størrelse',
 'en lup finder det rigtige billede','en væg af ægte logoer ruller bag teksten (maerker.vaeg)','logoet fra teksten er trykt, tegnet eller bøjet i neon (maerker.logo)','kortet bliver AFVIST, og skærmen ryster (automat.py)','bus 5C kører ind med bydelens navn i ruden (bil.py)',
 'telefonen viser sms, opkald eller MobilePay på ordet (skaerme.py)','Nokia 3310 skriver linjen tast for tast (udklip.nokia)','girokortet får stemplet RYKKER (papirer.giro)']
def hist(): return json.load(open(H)) if os.path.exists(H) else []
def norm(s): return re.sub(r'[^a-z0-9]+',' ',unicodedata.normalize('NFKD',s.lower().replace('æ','ae').replace('ø','oe').replace('å','aa')).encode('ascii','ignore').decode()).strip()
# ---------- kartoteket: alle gemte stile
def kartotek(): return json.load(open(os.path.join(D,'kartotek.json')))
def klar(): return json.load(open(os.path.join(D,'klar.json')))      # materialer med faerdig kode i template/look/ (proevet i klippet "Otte flade stilarter")
def kodetekst(q): return f"FÆRDIG KODE (prøvet): template/look/look.py -> {q['kode']}\n   Eksempel at kopiere: funktionen {q['scene']} i template/look/eksempel/otte.py. Billede: template/look/eksempel/otte.jpg (nr. {q['nr']}, {q['navn']}). Brug den til en ny idé, ikke som en kopi af eksemplet"
def gamle_navne(): return [q['navn'] for q in kartotek() if q['ud']!=TRE_D]
def rolle(h):
    nylig=any(q.get('cover')=='hele stilen' for q in h[-PAUSE_COVER:]);k=[c for c in COVER if not (nylig and c=='hele stilen')];return R.choices(k,[COVER[c][0] for c in k])[0]
def traek(h):
    x=_traek(h);x['cover']=rolle(h)
    if x['cover']=='hele stilen': x.update(type='coveret bliver levende',ud=x['ud'],medie='cover');[x.pop(k,0) for k in('stil','medie_beskrivelse','farver')]
    x.update(ramme=R.choice(RAMMER),kamera=R.choice(KAMERA),tekst=R.choice(TEKST))
    x['klip']=list(KLIP)[0] if x['kamera'] in EN_TAGNING else list(KLIP)[2] if x['kamera'].startswith('hårde') else R.choices(list(KLIP),list(KLIP.values()))[0];x['greb']=R.sample(GREB,3);return x
def _traek(h):
    sidst={q.get('ud') for q in h[-PAUSE_UD:]};nye={q['stil'] for q in h[-PAUSE_STIL:]}
    k=[q for q in kartotek() if q['ud']!=TRE_D and q['ud'] not in sidst and q['navn'] not in nye]
    if k and R.random()<GENBRUG: q=R.choice(k);return dict(type='gammel stil igen',stil=q['navn'],ud=q['ud'],medie='gammel')
    u=[a for a in UD if a not in sidst];ud=R.choices(u,[UD[a][0] for a in u])[0];brugt={q.get('medie') for q in h};ok=[m for m,(f,_) in MEDIER.items() if f==ud];m=R.choice([m for m in ok if m not in brugt] or ok)
    return dict(type='ny idé',ud=ud,medie=m,medie_beskrivelse=MEDIER[m][1],farver=R.choice(FARVER))
IDE='''
Find idéen i sangen, før du bygger noget (idebank.md i skillet har dobbeltbetydninger og færdige idéer til inspiration):
 1. Skriv 5 idéer ud fra titlen og hovedordet: en ting, et sted, en dobbeltbetydning, en situation alle kender, og rapperen selv.
 2. Streg dem, der ligner noget i stile/README.md.
 3. Vælg den, man forstår på ét sekund uden lyd, og som kan bære HELE teksten. Materialet ovenfor er et forslag. Passer et andet bedre til idéen, så tag det, men behold udseendet.
 4. Hver linje viser sine ord med ting, der hører hjemme i den verden. Outroen (LIKE/FØLG/SKRIV) også.
 5. Alle mærker er de ægte (maerker.py, skilte.py, bil.py; mangler ét: python3 stile/logo.py find "navn"). Penge er danske.
LOOK-TJEK, før resten bygges: lav 3 færdige prøvebilleder, og kør  python3 stile/look_tjek.py a.png b.png c.png . Ligner det 3D eller en af de sidste seks videoer, så lav stilen om, ikke detaljerne.'''
SMAA=set('jeg vil gerne bruge brug kan du lave lav den det de en et i paa og eller er som med der ikke noget nogen til fra for af at stil stilen stile skill skills igen video videoen edit ligesom find findes saa men har min din'.split())
def brug(navn):
    n0=norm(navn);tal=re.search(r'\b(?:nr|nummer|stil|stilart) ?([1-8])\b',n0) or re.fullmatch(r'([1-8])',n0)
    for q in klar():
        if any(norm(k['navn'])==norm(q['navn']) for k in kartotek()): continue      # er den blevet til en hel video, så er det den, der gælder
        if (tal and int(tal.group(1))==q['nr']) or re.search(r'\b'+norm(q['navn'])+r'(en|n|et|r|s)?\b',n0): print(f"STILART {q['nr']}: {q['navn']}   (ser ud som: {q['ud']}, materiale: {q['medie']})\n{q['kort']}\n{kodetekst(q)}\nNy sang = ny idé fra sangen. Reglerne i CLAUDE.md gælder stadig (loop, vandmærke, note, slutkort).");return 0
    K=kartotek();n=' '.join(w for w in norm(navn).split() if w not in SMAA) or norm(navn);ord3d=n in('3d','3 d','tre d','i 3d','3d stil','3d stilen','3d stile','3d skill','3d skills','3d agtig','aegte 3d','rigtig 3d')
    if ord3d:
        print('3D-STILENE (skillet .claude/skills/3d-lyric-stil/SKILL.md har opskriften). Har brugeren ikke nævnt en bestemt, så vælg den, der passer til sangen, og giv den en ny idé:\n')
        for q in K:
            if q['ud']==TRE_D: print(f"- {q['navn']}: {q['kort']}\n    kode: {q['mappe']}   opskrift: {q['opskrift']}")
        return 0
    ens=lambda w,S:any(w==x or (len(w)>3 and (x.startswith(w) or (len(x)>3 and w.startswith(x)))) for x in S)   # "skelet" finder "skeletter"
    def point(q):
        a=norm(q['navn']);o=set(n.split());navne=set(a.split())-SMAA;ogsaa=set(norm(q.get('ogsaa','')+' '+q.get('sang','')).split())-SMAA;kort=set(norm(q['kort']).split())-SMAA
        return (100 if a==n else 60 if len(n)>3 and (n in a or a in n) else 0)+sum(14 if ens(w,navne) else 8 if ens(w,ogsaa) else 3 if ens(w,kort) else 0 for w in o)
    L=[q for q in sorted(K,key=lambda q:-point(q)) if point(q)>=3]
    M_=[(m,u,t) for m,(u,t) in MEDIER.items() if any(w not in SMAA and ens(w,set(norm(m+' '+t).split())) for w in n.split())]   # materialer, der ligger klar, men ikke er lavet endnu
    if M_ and (not L or point(L[0])<8): print('MATERIALE i puljen (ikke lavet som hel video endnu):',*[f'{m} ({u}): {t}'+''.join('\n    '+kodetekst(q) for q in klar() if q['medie']==m) for m,u,t in M_[:4]],sep='\n  - ')
    if M_ and not L: return 0
    if not L: print(f'Ingen gemt stil hedder "{navn}". Se dem alle: python3 stile/vaelg_stil.py --liste');return 1
    q=L[0];P=lambda p:os.path.join(ROD,p)
    print(f"STIL: {q['navn']}   (ser ud som: {q['ud']})\n{q['kort']}\nSang, den er lavet til: {q.get('sang') or '-'}\nMappe med koden: {q['mappe']} {'(findes)' if os.path.exists(P(q['mappe'])) else '(MANGLER)'}\nOpskrift: {q['opskrift']}\nPreview: {q.get('preview') or '-'}")
    m=re.match(r'§(\S+)',q['opskrift'])
    if m:
        s=open(os.path.join(SK,'references','scene-opskrifter.md')).read();i=re.search(r'^## '+re.escape(m.group(1))+r'\. .*$',s,re.M)
        if i: l=s[:i.start()].count('\n')+1;print(f"Læs opskriften: references/scene-opskrifter.md fra linje {l}: {i.group(0)[3:140]}")
    print('Sådan bruges den igen: ny sang, ny idé fra sangen og nye scener, men samme materiale, lys, skrift og overgange. Reglerne i CLAUDE.md gælder stadig (loop, vandmærke, note, slutkort).')
    if len(L)>1: print('Ligner også:',', '.join(x['navn'] for x in L[1:5]))
    return 0
def liste():
    K=kartotek()
    for u in [*UD,TRE_D]:
        r=[q for q in K if q['ud']==u]
        if r: print(f"\n{'3D (kun når brugeren siger det)' if u==TRE_D else u}: {len(r)}");[print(f"  - {q['navn']}: {q['kort'][:110]}") for q in r]
    print('\nKLAR TIL BRUG, ikke lavet som hel video endnu (template/look/, sig navnet eller nummeret):');[print(f"  {q['nr']}. {q['navn']} ({q['ud']}): {q['kort']}") for q in klar()]
    print(f'\n{len(K)} gemte stile. Find én frem: python3 stile/vaelg_stil.py --brug "NAVN"')
if __name__=='__main__':
    a=sys.argv[1:];h=hist()
    if a[:1]==['--gem']:
        sang,stil,m,ud=a[1:5];assert ud in UD or ud==TRE_D,'udseende skal være en af: '+', '.join([*UD,TRE_D])+'. Vælg det, en fremmed ville sige, at videoen ligner';cov=a[5] if len(a)>5 else 'slet ikke';assert cov in COVER,'cover-rolle skal være en af: '+', '.join(COVER)
        h.append(dict(dato=str(datetime.date.today()),sang=sang,stil=stil,medie=m,ud=ud,cover=cov));json.dump(h,open(H,'w'),ensure_ascii=False,indent=1);print('gemt:',h[-1]);K=kartotek()
        if not any(q['navn']==stil for q in K): print('HUSK: skriv også stilen i stile/kartotek.json (navn, ud, kort, sang, mappe, opskrift, preview), ellers kan brugeren ikke kalde den frem')
    elif a[:1]==['--brug']: sys.exit(brug(' '.join(a[1:]) or '3d'))
    elif a[:1]==['--liste']: liste()
    elif a[:1]==['--test']:
        n=int(a[1]);hh=list(h);T={};C={};ens=0;gl=0;taet=0
        for _ in range(n):
            x=traek(hh);k=x['ud'];gl+=x['type']=='gammel stil igen';C[x['cover']]=C.get(x['cover'],0)+1;taet+=x['cover']=='hele stilen' and any(q.get('cover')=='hele stilen' for q in hh[-PAUSE_COVER:]);T[k]=T.get(k,0)+1;ens+=k in {q.get('ud') for q in hh[-PAUSE_UD:]};hh.append(dict(stil=x.get('stil','ny'),medie=None,ud=k,cover=x['cover']));hh=hh[-60:]
        print(f'{n} træk: gammel stil igen {100*gl/n:.1f} %, samme udseende inden for {PAUSE_UD} videoer {100*ens/n:.1f} %, 3D {100*T.get(TRE_D,0)/n:.1f} %');print(', '.join(f'{k} {100*v/n:.1f} %' for k,v in sorted(T.items(),key=lambda q:-q[1])));print('coveret: '+', '.join(f'{k} {100*v/n:.1f} %' for k,v in C.items())+f'; to hele cover-videoer inden for {PAUSE_COVER}: {taet}')
    else:
        x=traek(h);print('Sidste videoer så ud som:',', '.join(f"{q['stil']} ({q.get('ud')})" for q in h[-4:]))
        for k,v in x.items():
            if k=='greb': print('greb, du kan bygge ind:',*v,sep='\n  - ')
            elif k=='medie' and any(q['medie']==v for q in klar()): print(f'medie: {v}\n   '+kodetekst(next(q for q in klar() if q['medie']==v)))
            else: print({'ud':'udseende'}.get(k,k)+f': {v}'+(f' ({COVER[v][1]})' if k=='cover' else f'\n   {UD[v][1]}\n   Se på: {UD[v][2]}' if k=='ud' and v in UD else ''))
        print(IDE)
