#!/usr/bin/env python3
"""Trækker, hvordan næste edit skal SE UD, og finder gemte stile frem (brugerens regler 2026-12-23 og 2026-12-24).

  python3 stile/vaelg_stil.py "Kunstner - Titel"   træk til en ny video. Ligger der en færdig idé til sangen (ideer.json), så kommer den med
  python3 stile/vaelg_stil.py --ideer              alle idéer til rigtige titler. De 12 med nummer har brugeren set som billeder (12-nye-ideer.jpg)
  python3 stile/vaelg_stil.py --brug "Piñataen"    brugeren har nævnt en stil: opskrift, kode, preview og regler for den. Også "3d", "xerox", "tatovering" ...
  python3 stile/vaelg_stil.py --brug "nummer 3"    1-16 er DE 16 (de-16.jpg). "lys stil 3" er de tolv fra seks-nye-stile.jpg og seks-stile-7-12.jpg, "idé 3" de 12 idéer, "flad stil 3" de otte flade
  python3 stile/vaelg_stil.py --liste              alle gemte stile, sorteret efter udseende (3D-stilene for sig)
  python3 stile/vaelg_stil.py --ide "persienne vindue lys"   ligner idéen noget, der er lavet før? Skriv ting, sted og greb
  python3 stile/vaelg_stil.py --gem "Sang" "Stilnavn" medie-id udseende cover-rolle form   skriv den færdige video i historikken
  python3 stile/vaelg_stil.py --test 20000         mål chancerne

FØRST: python3 stile/link.py LINK (kig altid på linket).
PAPIRKLIP er sit eget udseende fra 2026-12-31 (brugeren med fem videoer: "nogen er papercut og andre er noget helt andet"): kraftigt papir i lag med skygge og korn. Det er ikke den flade tegning, brugeren sagde nej til.
STILEN ER RIGTIGE BILLEDER OG RIGTIGT LYS (brugeren 2026-12-24 kl. 09.48 om de flade idéer: "det er ikke den rigtige stil … nogle gange er det lidt 3D-agtigt … men ikke hele videoen, kun én ting").
Rapperens foto eller klip er med i 9 af de 16 referencer, og lys, skygger og korn er med i alle. Flade tegninger uden lys bliver kun trukket sjældent.
HELE 3D-film bliver ALDRIG trukket, kun brugt på ordre (--brug "3d" eller stilens navn). Én ting lavet i Blender i en ellers fotografisk video er i orden.
IDÉEN kommer altid fra sangen selv. Lodtrækningen bestemmer, hvordan den ser ud, og hvordan den er bygget. Samme udseende kommer aldrig igen i de næste tre videoer.
FORM (brugeren 2026-12-24 kl. 09: "for hver ny edit laver du en ny stil og ny idé ligesom de her videoer"): de 16 referencer er bygget på ti forskellige måder. 9 af vores
14 sidste var bygget ens (ét sted, hvor hvert ord bliver til en ting), og så føles de ens, også når farver og materiale er nye. Samme form kommer aldrig igen i de næste fem videoer.
COVERET (brugeren 2026-12-23): slet ikke / kun farverne / som en ting / hele stilen. "Hele stilen" ca. hver 6. gang fra 2026-12-30 (før hver 11.) og aldrig, hvis en af de sidste 3 var det.
"""
import json,os,re,secrets,signal,sys,datetime,unicodedata
signal.signal(signal.SIGPIPE,signal.SIG_DFL)
D=os.path.dirname(os.path.realpath(__file__));H=os.path.join(D,'historik.json');SK=os.path.dirname(D);ROD=os.path.abspath(os.path.join(SK,'..','..','..'))
R=secrets.SystemRandom()
GENBRUG=0.       # chance for en stil, der er brugt før. 0 fra 2026-12-25: "husk lav en ny stil og ny ide for hver ny edit". Gamle stile kommer kun, når brugeren siger navnet (--brug)
PAUSE_UD=3       # samme udseende må ikke komme igen i de næste 3 videoer (2 indtil 2026-12-31: "for hver video såen forskellige nye ideer")
PAPIR_SENEST=6   # har de sidste 6 videoer ikke været papirklip, er chancen for det tredoblet (brugeren 2026-12-31: "nogen er papercut og andre er noget helt andet")
PAUSE_STIL=8     # en gammel stil skal have ligget stille i mindst 8 videoer
PAUSE_COVER=3    # "hele stilen fra coveret": ca. hver 6. video, aldrig to inden for 4 (brugeren 2026-12-30 sendte Molo – Udsigt: "så den laver stil fra sang coveret ligesom her")
PAUSE_FORM=5     # samme opbygning må ikke komme igen i de næste 5 videoer
PAUSE_STED=10    # "sted-med-ting" har vi brugt for meget: højst hver 11. video
# HVORDAN DET SER UD: (vægt, beskrivelse, referencer). Vægtene er rettet 2026-12-24 kl. 09.48: rigtige billeder og rigtigt lys først, flade tegninger næsten aldrig
UD={
 'rapper-foto':(34,'RAPPERENS RIGTIGE FOTO eller klip bærer videoen: stort udklip i midten, print, skærm, plakat, projektor, spejlbillede, halvtone. Han er altid et BILLEDE i scenen, og scenen har lys, skygger og korn. Billederne: python3 stile/rapper.py "Navn" mappe --link LINK','Carmon 47, Gadepenge, Top Boy, Knokler hårdt, Muren, Holy Moly'),
 'foto-ting':(28,'RIGTIGE TING I RIGTIGT LYS: ægte materialer (asfalt, beton, sand, vand, metal, stof) og 1-3 rigtige ting under én lampe, med lange skygger, dybdesløring og korn. Rapperen er gerne med som print eller på en skærm. Højst ÉN ting er lavet i Blender. Motoren: template/lys/','Jalousi, To telefoner, Blændet af Penge, Højhuset'),
 'lys':(9,'ÉT LYS I MØRKET bærer det hele: flamme, lygte, projektor, skærm, neon. Kun det, lyset rammer, kan ses. Flammen eller lampen må være Blender-tingen','Frk. Escobar, Gadepenge'),
 'film':(18,'RIGTIGE FILMKLIP i videoens egne farver: sangens musikvideo (stile/musikvideo.py) og AI-klip til det, den ikke viser (stile/ai_video.py). ALDRIG gamle arkivfilm af dig selv: brugeren sagde nej 2026-12-31. Klippet efter ordets betydning, med korn, masker og delt skærm','Holy Moly, Muren'),
 'papirklip':(16,'PAPIRKLIP I LAG: alt er klippet i kraftigt papir og ligger i lag under én lampe. Sort, creme og 2-3 grå og ÉN farve, som kun den gennemgående ting har. Hver flade er klippet med få lige snit og har svagt papirkorn, en smal grå kant af tykkelse og en skygge ned mod højre, og bogstaverne er klippet ud ét for ét og står lidt skævt. Rapperen er et rigtigt foto i raster med hvid klippekant, og sedler og mærker er de ægte. Mål: references/reference-katalog.md sæt Ø. Kode at begynde med: template/lys/papir/ (karton i lag, lampen regner skyggerne, bogstaver, figurer, opklap, dag og nat), template/lys/de16/r06_billedbogen.py og template/lys/fotokopi/ (klippede fotos). Det orange ark, rejsen fra Strøget til Roskilde og papirdukkerne er brugt. ALDRIG ensfarvede flader uden skygge og korn','Mocro Maniacs, RamDenMil, Branco Cypher'),
 'tryk-papir':(8,'RIGTIGT PAPIR I RIGTIGT LYS: fotokopi, revet papir, plakat, avis, stof. Fotos er trykt på det, kanterne kaster skygge, og lyset falder skævt hen over','Top Boy, 60\'s, Alright'),
 'skaerm':(6,'EN SKÆRM ELLER ET DOKUMENT fra hverdagen: app, hjemmeside, spil, tekst-tv, formular. Ligner et rigtigt skærmbillede, gerne filmet af med genskin og støv på glasset','YouTube 2012'),
 'streg':(4,'TEGNET STREG oven på rigtige fotos eller rigtig film (rotoskop, duotone, navy-by). Aldrig kun streg på en tom flade','For Livet, Hele Dagen, Feelings'),
 'flad-grafik':(2,'SILHUETTER OG PLAKAT, men aldrig helt fladt: papirkorn, en lyskegle, lange skygger, slitage og en gammel films flimren. Brugeren sagde nej til den flade udgave 2026-12-24 kl. 09.48','Branco, 2 Steppers'),
}
FLADE=('flad-grafik','streg','tryk-papir')   # idéer i ideer.json med de udseender blev tegnet fladt på arket, og den udgave sagde brugeren nej til
# er rapperen med som rigtigt foto? 9 af de 16 referencer. Altid som et billede i scenen, aldrig sat realistisk ind i et sted eller en handling
# har sangen sin egen musikvideo, er han altid med (brugeren 2026-12-31). Findes den ikke, gælder de her vægte
RAPPER={'ja, som hovedbilledet (stort udklip, print eller skærm, der er med det meste af tiden)':30,'ja, som en ting i scenen (print, plakat, mobil, klistermærke, id-kort, spejlbillede)':28,'nej, kun rigtige ting og lys':42}
BLENDER=.18      # chance for "én ting må være lavet i Blender" (som tændstikken i Frk. Escobar)
ARBEJDSGREN='claude/wizardly-keller-wr68uf'   # her ligger alle videoernes mapper. Standardgrenen har kun regler, hukommelse og skills
TRE_D='3d'       # hele videoen i 3D: kun når brugeren siger det
# hvad coveret må bestemme: (vægt, beskrivelse)
COVER={
 'slet ikke':(36,'coveret bruges ikke, videoen får sin helt egen verden'),
 'farverne':(28,'tag 2-3 farver fra coveret (link.py skriver dem). Idé, ting og sted er noget helt andet'),
 'som en ting':(20,'et billede af coveret er med ét eller to steder: plade, plakat, mobil, klistermærke, avis, dias, eller kun som første og sidste billede. Resten er sin egen verden'),
 'hele stilen':(42,'coveret bliver til HELE VERDENEN som i Molo – Udsigt: coverets ting er hovedpersonerne, coverets bund fylder hele skærmen, og ord og mærker bliver skrevet i coverets eget materiale. Opskrift og værktøj: template/lys/cover/README.md. Er linket en musikvideo, så hent singlens cover (Deezer). Er coveret kun et ansigt eller ren tekst uden ting, sted eller materiale, så brug "farverne"'),
}
# id: (udseende, beskrivelse). Puljen af materialer. Er den ved at være tom for et udseende, så skriv nye ind
MEDIER={
 # skrevet ind 2026-12-25, da de 16 var lavet
 'garderobeskab':('rapper-foto','omklædningsrummets metalskabe: rapperens billeder hænger på indersiden af lågerne, og en ny låge smækkes op for hver linje'),
 'fotoalbum':('rapper-foto','familiens fotoalbum med fotohjørner og silkepapir: siderne vendes, og et billede mangler på det vigtigste ord'),
 'kamera-soeger':('rapper-foto','rapperen på skærmen af et kamera i mørke: fokusfelt, billedtæller og en finger, der bladrer til næste billede'),
 'vippekort':('rapper-foto','riflet vippekort: når kortet drejes i lyset, skifter rapperens billede til linjens ting'),
 'butiksrude-tv':('rapper-foto','elektronikbutik om natten set fra fortovet: skærmene bag ruden viser rapperen, og gaden spejler sig i glasset'),
 'isblok':('foto-ting','klar isblok på sort metal med koldt lys bagfra: tingene er frosset inde og kommer frem, når et stykke springer'),
 'elevator':('foto-ting','knappanel og døre i en gammel opgang: tallet over døren er linjens tal, og hver etage er et nyt billede'),
 'vaskehal':('foto-ting','vaskehallen set inde fra bilen: ordene skrives i skummet og bliver skyllet af'),
 'fyrvaerkeribatteri':('foto-ting','et nytårsbatteri på våd asfalt: hvert skud lyser linjens ting op i mørket, og tælleren løber'),
 'kuffertvaegt':('foto-ting','en åben kuffert på check-in-vægten: alt i sangen bliver pakket ned på ordet, og tallet stiger mod grænsen'),
 'toldbord':('foto-ting','et langt stålbord i tolden: en hånd i hvid handske lægger én ting frem pr. linje med en gul talbrik ved, og blitzen går på slaget'),
 'toerresnor':('foto-ting','tørresnor i solen: trøjer med de ægte mærker, sedler og fotos i klemmer, og vinden vender dem på slaget'),
 'sikringsskab':('foto-ting','eltavle med håndskrevne mærkater: hver linje slår en sikring til eller fra, og lyset falder på tingen'),
 'pantautomat':('foto-ting','pantautomaten i Netto: flasker og dåser med ægte mærker ryger ind, og displayet tæller op'),
 'lyskryds':('lys','alt er kun lyst op af et trafiklys om natten: rødt, gult og grønt skifter på slaget'),
 'fyrtaarn':('lys','lyskeglen fra et fyr fejer rundt, og hver omgang står der noget nyt i mørket'),
 'stearinlys':('lys','et bord med stearinlys: hver linje tænder eller puster et ud, og skyggerne fortæller resten'),
 'svejsning':('lys','et værksted i mørke, hvor kun glimtene fra svejsningen viser tingen, og ordet bliver svejset i metal'),
 'dashcam':('film','dashcam i en rigtig bil om natten: dato, fart og GPS i hjørnet, og linjen sker ude på vejen'),
 'dvd-menu':('film','menuen på DVD\'en til musikvideoen: klip fra den i ring, kapitler, sprog og undertekster, der fortæller linjen'),
 'moerkekammer':('rapper-foto','mørkekammeret i rødt lys: fotoet kommer langsomt frem i væsken, og negativ bliver til positiv på ordet'),
 'fotoautomat':('rapper-foto','automatens stålfront: strimler med fire billeder af rapperen falder ned i lommen på slaget, posen skifter, og blitzen lyser'),
 'tv-mur':('rapper-foto','en mur af gamle fjernsyn: hver skærm sit klip, og på nøgleordet er de ét stort billede'),
 'busskur':('rapper-foto','reklamen i et busskur om natten: plakaten skifter bag glasset, og folk går forbi som skygger'),
 'vaeg-projektor':('rapper-foto','projektoren rammer en rigtig mur, og billedet bøjer over sten, dør og gardin'),
 'tag-plakat':('rapper-foto','kæmpe plakat på en gavl i lav sol, skyggerne kører hen over, og plakaten skifter i strimler'),
 'polaroid':('rapper-foto','polaroids, der kommer frem, tages af bunken og får en tusch-tekst'),
 'halvtone-kaempe':('rapper-foto','ansigtet i kæmpe rasterprikker, der bliver store og små på slaget'),
 'dias-karrusel':('rapper-foto','diasprojektor i et mørkt rum: klik, nyt billede, og ordet er skrevet på diasrammen'),
 'pladecover-vaeg':('rapper-foto','en væg af pladecovers i en pladebutik, og fingeren bladrer til den rigtige'),
 'doerspion':('rapper-foto','næsten alt er sort, og rapperen ses gennem en dørspion, et nøglehul eller en kikkert'),
 'kontaktark':('rapper-foto','fotografens kontaktark: små sort-hvide billeder i rækker, og en rød fedtstift vælger, streger ud og skriver'),
 'plakatlag':('rapper-foto','lag på lag af plakater med rapperen, der bliver revet af og viser den forrige'),
 'foto-tusch':('rapper-foto','sort-hvidt foto med hvid og farvet tusch tegnet ovenpå: streger, kroner, pile og ord, der koger'),
 'pas-foto':('rapper-foto','kort, pas, medlemskort og nøglekort med rapperens foto, stemplet og hullet'),
 'foto-strimler':('rapper-foto','fotoet er skåret i strimler, der forskydes og bliver til et nyt foto på slaget'),
 'jumbotron':('rapper-foto','storskærmen på et stadion eller en station: fotoet er bygget af lysende prikker'),
 'schweizerplakat':('flad-grafik','schweizisk plakat: kæmpe ord, cirkler og diagonaler i to farver, der skubber til hinanden'),
 'en-farve':('flad-grafik','hele skærmen har mærkets eller tingens egen farve, og der er kun ét kæmpe logo eller ét ord ad gangen'),
 'sejlfaerge':('flad-grafik','plakat fra et gammelt færgeselskab: skibssiden med koøjne, havet i tre farver, trykkorn og en lyskegle fra broen'),        # 'nattog' er taget ud: brugt som Ekstratoget 2026-12-26
 'skilteverden':('flad-grafik','hele historien fortalt med piktogrammer og advarselsskilte, som ændrer sig'),
 'tegneserie-noir':('flad-grafik','sort, creme og én farve med hårde skygger, som et stillbillede fra en graphic novel'),
 # papirklip, skrevet ind 2026-12-31. Find altid den gennemgaaende ting i sangen selv
 'papir-maskine':('papirklip','et hus, en bil eller en bygning fra sangen er bygget om til en maskine i papir med hjul, håndtag, låger og en skuffe, og maskinen svarer på hver linje'),
 'papir-snor':('papirklip','én ting i videoens eneste farve går gennem alle billeder og skifter arbejde på hver linje. Ikke en rød tråd (det er Mocro Maniacs): en røgstribe, en vej, en ledning, et bånd eller en flod fra sangen'),
 'pop-op-bog':('papirklip','en pop-op-bog under en lampe: siden slås op på slaget, og linjens sted rejser sig og folder sammen igen'),
 'paaklaedningsdukke':('papirklip','påklædningsdukken på karton: tøj med små flige og ægte mærker bliver klippet ud og sat på for hver linje'),
 'silkepapir':('papirklip','silkepapir i lag på en lysplade: hvor to farver ligger oven på hinanden, kommer ordet eller tingen frem'),
 'papirfoldning':('papirklip','ét ark papir folder sig om til linjens ting: fly, hjerte, bil, seddel, og foldes ud igen med folderne synlige'),
 'papkassen':('papirklip','byen er skåret ud i bølgepap med lys i vinduerne: snittet, tapen og kassens tryk kan ses, og låget åbnes på nøgleordet'),
 'tilbudsavisen':('papirklip','alt er klippet ud af tilbudsaviser og blade og limet på ensfarvet karton, med priser, raster og bagsiden af papiret'),
 'nittefigurer':('papirklip','figurer i karton med nitter i leddene, der går, slås og danser i hak foran kulisser på pinde'),
 'papirby-oppefra':('papirklip','byen set lige oppefra i lag af papir: tage, veje og skygger, og kameraet falder ned mod det, linjen siger'),
 'titteskab':('papirklip','et titteskab af karton i syv lag: hver linje skubber et nyt lag ind fra siden, og lampen flytter skyggerne'),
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
 'scenelys':('film','rapperne skåret fri af musikvideoen på en mørk scene: tåge, lamper bagved og et blankt gulv, der spejler dem. Én rigtig ting pr. linje står forrest, og i omkvædet skifter alt lyset farve'),
 'stumfilm':('film','musikvideoen som stumfilm med mellemtekster, blændeåbning, der lukker sig, og ujævn fart'),
 'telenovela':('film','musikvideoen klippet som en tv-serie med dramatisk zoom og gule undertekster, der ikke passer til det, de siger'),
 'delt-skaerm':('film','to til seks klip på skærmen ad gangen, rapperen fra musikvideoen ved siden af AI-klip af det, han siger, og de spiller sammen på slaget'),
 'spejl-film':('film','musikvideoen ses kun som spejling: i en solbrille, en bilrude, en vandpyt og en fælg, og hver linje skifter det, den spejler sig i'),
 'ai-dobbelt':('film','hver linje to gange: først rapperen fra musikvideoen, så det, han siger, som et AI-klip i samme lys og samme farver, klippet på samme bevægelse'),
 'gavl-projektion':('film','musikvideoen kastet op på gavle, broer og tog om natten som AI-klip af byen: billedet lægger sig ovenpå muren og flytter med kameraet'),
 'fryse-klip':('film','klippet fra musikvideoen fryser på nøgleordet, personen bliver klippet fri, og baggrunden skifter til det, linjen siger'),
 'super8':('film','musikvideoen og AI-klip som familiens smalfilm: varm, rystende, med lyslæk og datoer'),
 'overspillet-vhs':('film','et VHS-bånd med musikvideoen optaget oven i noget andet: det andet titter frem mellem linjerne og svarer på dem'),
 'raafilm':('film','ufærdige optagelser fra en filmdag: klaptræ med linjen på, omtagninger, mikrofonen i billedet og instruktørens kryds på det bedste'),
 'risograph':('tryk-papir','risograph i 2-3 stærke farver med forskudte lag og korn'),
 'avis':('tryk-papir','forsiden af en avis, hvor fotos og overskrifter lever'),
 'traesnit':('tryk-papir','japansk træsnit: flade farver, bølger og regn i streger, ét tryk pr. farve'),
 'cinemaplakat':('tryk-papir','håndmalede biografplakater, der skiftes på facaden'),
 'frimaerker':('tryk-papir','frimærker i et album, hvert ord får sit eget mærke og stempel'),
 'passtempler':('tryk-papir','stempler i et pas: hvert ord slår ned med blæk på guillocheret papir'),
 'stempel':('tryk-papir','gummistempler og stempelpude på et gammelt skema'),
 'lysbord':('rapper-foto','lysplade set oppefra med filmstrimler og dias: en lup kører fra billede til billede, og en rød fedtstift markerer ordet'),
 'xerox':('tryk-papir','sort-hvid fotokopi med hvid saksekant, tape og én neonfarve'),
 'tapet':('tryk-papir','tapetet i stuen: mønstret lever, og hjørnerne skaller af'),
 'dymo':('tryk-papir','ord på prægede plaststrimler og mærkater, der sættes på fotos'),
 'broderi':('tryk-papir','broderi på stof set lige på: sting for sting'),
 'vandfarve':('tryk-papir','vandfarve på groft papir, farven løber ud og tørrer foran dig'),
 'ascii':('skaerm','terminal: alt er bygget af tegn og bogstaver'),
 'afgangstavle':('skaerm','afgangstavlen i lufthavnen: bogstaverne klapper om til ordene'),
 'story-udenfor':('skaerm','en story på en telefon i en hånd: kameraet trækker sig ud og viser, hvordan billedet er lavet'),
 'tekst-tv':('skaerm','Tekst-TV: sidetal, klodset grafik og otte farver'),
 'gammel-iphone':('skaerm','den første iPhone: opkald, sms, kort og alarm i det gamle design'),
 'censureret-sag':('skaerm','et maskinskrevet dokument, hvor de sorte bjælker bliver fjernet, når ordet synges'),
 'karaoke':('skaerm','karaoke-bar med dårlig 90er-video og tekst, der farves'),
 'soegefelt':('skaerm','en søgning, hvor forslagene og "Mente du" fortæller historien'),
 'flamme':('lys','én lighter eller tændstik (Blender-tingen) lyser et foto op, og flammen læner sig med musikken'),
 'lommelygte':('lys','en lygte leder hen over en mørk væg, og ordene står kun i lyskeglen'),
 'soegelys':('lys','søgelyset over sort vand eller en gård om natten finder tingene én ad gangen'),
 'overhead':('lys','overheadprojektoren i et mørkt lokale: planchen lyser på væggen, transparenter lægges oven på hinanden, og hænder er skygger i lyset'),
 'fyrvaerkeri':('lys','kun glimtene fra fyrværkeri eller blitz viser rummet, et nyt billede pr. glimt'),
 'neonroer':('lys','bøjede neonrør på sort væg, der tændes led for led'),
 'skyggeteater':('lys','skyggeteater med hænder og figurer bag et lagen'),
 'lysmaling':('lys','lysmaling i mørke: lang lukkertid og én lygte, der tegner'),
 'vandpyt':('foto-ting','våd asfalt om natten: alt ses som spejling i en vandpyt, og hver dråbe laver ringe på slaget'),
 'koeleskab':('foto-ting','køleskabet er det eneste lys i et mørkt køkken, og hver linje har noget nyt på hylderne'),
 'kassebaand':('foto-ting','kassebåndet i supermarkedet eller bagagebåndet i lufthavnen: tingene fra teksten kører forbi'),
 'bagrude':('foto-ting','bagruden på en bil set tæt på: regn, by og ting bag glasset, og et foto foran'),
 'vaerksted':('foto-ting','et værktøjsbord under én lampe, set lige oppefra, hvor hænder og værktøj skiller tingen ad'),
 'loegnedetektor':('foto-ting','en måler på papir set lige oppefra: løgnedetektor, seismograf eller hjertemåler, hvor nålene skriver og lamperne svarer'),
 'terning-sand':('foto-ting','ting halvt begravet i sand eller sne med lav sol og meget lange skygger'),
 'vaskemaerke':('foto-ting','mærket i tøjet helt tæt på: vævet tekst, sting og broderi med nål og tråd i skråt lys'),
 'forstaerker':('foto-ting','en gammel forstærker i mørke: varme visere, der følger sangens rigtige lyd, en stor drejet knap og lys i knapperne'),
 'skrivemaskine':('foto-ting','skrivemaskinen set forfra: typearme, farvebånd og papir, der ruller op på slaget'),
 'draabebrev':('foto-ting','et brev ved et vindue: vanddråber forstørrer ordene og opløser blækket'),
 'viskerblad':('foto-ting','forruden i regn: viskeren stryger billedet rent på hvert slag'),
 'spejlskaar':('foto-ting','et knust spejl på gulvet, hvor hvert skår viser sit eget billede'),
 'koebmandsdisk':('foto-ting','montre med glas og pristavler, lyset tændes hylde for hylde'),
 'vindue-regn':('foto-ting','ægte dråber på en rude med lysene fra byen sløret bagved'),
 'scanner':('foto-ting','ting lagt direkte på en scanner: helt flade, helt skarpe, sort bund, og lyset kører hen over dem'),
 'skyggevaeg':('foto-ting','en solbeskinnet væg, hvor kun skyggerne spiller: hænder, palmer og vinduer, og skyggen rører ved rigtige ting (motor: template/lys/skygge/)'),
 'jernspaaner':('rapper-foto','jernspåner på et sort bord: rapperens foto og tingene samler sig om en magnet, og rigtige ting ligger ovenpå (motor: template/lys/magnet/)'),
 'runde-ting':('foto-ting','runde ting i skarp sol lige oppefra, der ruller, vender og hældes over i hinanden på samme sted (motor: template/lys/rundt/)'),
 'bevismateriale':('foto-ting','rigtige fotos af ting med nummerskilt og lineal, som i en politirapport'),
}
# HVORDAN IDÉEN ER BYGGET: (vægt, hvad videoen er, hvad der sker på hver linje, referencer, udseender der passer). Vægtene følger de 16 referencer
FORM={
 'portraet':(3,'Rapperen (foto eller tegnet figur) står stille midt i billedet HELE vejen','verden bag dem skifter, eller noget kommer ind foran dem','Carmon 47, Muren, Never Sober',('rapper-foto','flad-grafik','streg','tryk-papir','papirklip')),
 'billedserie':(3,'Hver linje er et helt nyt, stort billede i samme tryk. Der er intet sted og ingen gennemgående ting','billedet skifter lige på slaget, og det nye er større, tættere på eller vendt om','Gadepenge, 2 Steppers, Top Boy',('rapper-foto','flad-grafik','tryk-papir','film','papirklip')),
 'fortaelling':(3,'Én person, vi følger gennem hele historien fra scene til scene','personen gør det, linjen siger, og slutningen af én scene er starten på den næste','Branco Cypher, For Livet, Højhuset',('flad-grafik','streg','film','papirklip')),
 'skaermbrug':(1.5,'Nogen bruger en skærm, en side eller en app, og vi ser kun skærmen','der bliver klikket, rullet, skrevet og slettet, og svarene er teksten','Ukronede Konger',('skaerm',)),
 'naesten-ingenting':(1.5,'Et tomt billede med ét lys, én skygge eller én lille ting. Teksten er alene','kun lyset, skyggen eller den ene ting flytter sig','Jalousi',('foto-ting','lys','flad-grafik','rapper-foto','papirklip')),
 'forvandling':(1.5,'Én form midt i billedet bliver til det næste ord uden klip','samme streg eller form bøjer sig om til det nye','Frk. Escobar',('streg','lys','flad-grafik','tryk-papir','papirklip')),
 'afsloering':(1.5,'Billedet er der fra starten, men er dækket til','hver linje åbner et nyt stykke (tørrer, river, trækker lynlåsen, tænder)','Knokler hårdt',('rapper-foto','tryk-papir','foto-ting','skaerm','papirklip')),
 'soegning':(1.5,'En lup, en lygte eller et kamera leder hen over ét kæmpestort billede','der bliver fundet en ny detalje, og den bliver ringet ind','Holy Moly',('rapper-foto','foto-ting','tryk-papir','lys','skaerm')),
 'taeller':(1.5,'Ét tal, én måler eller én stak vokser eller falder hele vejen og styrer det hele','tallet løber videre til det, linjen siger','Blændet af Penge',('skaerm','flad-grafik','tryk-papir','foto-ting','papirklip')),
 'taet-paa-tingen':(1.5,'Én eller to ting fylder hele billedet, og alt foregår PÅ dem (i glasset, på skærmen, på mærkaten)','tingen svarer på linjen: ringer, lyser, drejer, går i stykker','To telefoner',('foto-ting','flad-grafik','skaerm','rapper-foto','tryk-papir','papirklip')),
 'rejse':(1,'Ét spor i én tagning: ned, op eller hen ad noget, der aldrig stopper','det, linjen siger, kommer forbi på vejen','Natkørsel, Én tagning',('streg','flad-grafik','film','skaerm','papirklip')),
 'sted-med-ting':(.8,'Ét sted eller én flade, hvor hvert ord bliver til en ting. BRUGT FOR MEGET: 9 af vores 14 seneste var sådan','tingen lander, flytter sig eller går i stykker','ingen af de 16 er kun det',('rapper-foto','flad-grafik','streg','film','tryk-papir','skaerm','lys','foto-ting')),
}
KAMERA=['stille: kun det, der er i billedet, bevæger sig','langsomt fremad i én tagning','sidelæns kørsel','ind gennem ét motiv til det næste','håndholdt og tæt på','trækker sig ud hele videoen, så helheden først ses til sidst','hårde klip lige på slaget']
# skriften: ren skrift i 13 af de 16 referencer, men kun i 6 af vores 14 seneste. Teksten skal kunne læses først, og materialet er krydderi
TEKST={'REN, stor skrift alene i øverste tredjedel (smal, fed, versaler), sort eller hvid, og ét ord i accentfarven. Ingen materiale i bogstaverne':10,'ren skrift, som bliver skåret af lyset, skyggen eller personen (halvt sort, halvt hvidt)':2,'ordene står på noget, der hører til i verdenen: mærkat, skilt, skærm, seddel, tape':2,
 'ordene ligger der på forhånd og bliver afsløret':1,'ordene er lavet af selve materialet (kun når det er hele idéen)':1}
FARVER=['sort-hvid med én farve','creme, sort og én farve','to farver og papir','kolde farver med ét varmt lys','næsten hvidt med sort tekst og én farve','mørk navy med to små farver','støvede farver som en gammel plakat']
EN_TAGNING=('langsomt fremad i én tagning','trækker sig ud hele videoen, så helheden først ses til sidst','sidelæns kørsel')
KAM={'rejse':(KAMERA[1],KAMERA[2]),'billedserie':(KAMERA[0],KAMERA[6]),'naesten-ingenting':(KAMERA[0],KAMERA[1]),'portraet':(KAMERA[0],KAMERA[1],KAMERA[5]),'skaermbrug':(KAMERA[0],KAMERA[4]),'forvandling':(KAMERA[0],KAMERA[1])}   # kameraer, der passer til formen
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
def klar(gruppe=None): return [q for q in json.load(open(os.path.join(D,'klar.json'))) if gruppe in (None,q['gruppe'])]      # materialer med faerdig kode: 'lys' = de tolv i template/lys/ (den rigtige stil), 'flad' = de otte i template/look/
def kodetekst(q):
    if q['gruppe']=='lys': return f"FÆRDIG KODE (den rigtige stil: rigtige billeder og rigtigt lys): {q['kode']}\n   Eksempel at kopiere: template/lys/{'eksempel2' if q['nr']>6 else 'eksempel'}/{q['scene']}.py, motoren er template/lys/lys.py (læs template/lys/README.md). Billede: stile/{'seks-stile-7-12' if q['nr']>6 else 'seks-nye-stile'}.jpg (nr. {q['nr']}, {q['navn']}). Brug materialet, lyset og skriften til en ny idé, ikke en kopi af eksemplet"
    return f"FÆRDIG KODE (prøvet): template/look/look.py -> {q['kode']}\n   Eksempel at kopiere: funktionen {q['scene']} i template/look/eksempel/otte.py. Billede: template/look/eksempel/otte.jpg (nr. {q['nr']}, {q['navn']}). Flad er ikke stilen i sig selv: giv den en lampe, skygger og korn (template/lys/lys.py), og brug den til en ny idé"
KLIPREGEL='''KLIP (brugeren 2026-12-31: "så den bruger også videoer fra musikvideoen" og "generere videoer, hvis den har brug for det"):
   1. rapperen og stemningen: klip fra musikvideoen, sat ind som et billede i videoens verden
   2. en ting, et sted eller en hændelse, som hverken musikvideoen eller et foto viser: AI-klip, 3-8 i en hel video.  python3 stile/ai_video.py plan.json mappe   (start det i baggrunden med det samme, ca. 3 minutter pr. klip)
   3. aldrig AI af rapperen selv eller andre rigtige mennesker, og aldrig gamle arkivfilm, medmindre brugeren siger "Oplysningsfilmen" eller beder om dem. Reglerne: references/ai-video.md'''
def musikvideo(sang):
    """har sangen en musikvideo? Spørger Apple. Uden net: ingen besked, og trækningen er som før"""
    try:
        sys.path.insert(0,D);import musikvideo as m;m.VENT=(0,3);f=m.find(sang)
        return ('egen' if f[0][0]>=3 else 'andre',[f"{x['artistName']} - {x['trackName']}" for _,x in f[:4]]) if f else ('ingen',[])
    except Exception as e: return ('ukendt',[str(e)[:80]])
def ideer(): return json.load(open(os.path.join(D,'ideer.json')))      # idéer til rigtige titler. Dem med nr har kode i template/ide/
def ideer_til(tekst_):
    """idéer, hvor titlen (og helst kunstneren) står i teksten. Den længste titel først"""
    n=' '+norm(tekst_)+' ';L=[]
    for q in ideer():
        t=norm(q['titel']);ku=[norm(k) for k in q['kunstner'].split(',')];med=[k for k in ku if ' '+k+' ' in n];rest=n
        for k in ku: rest=rest.replace(' '+k+' ',' ')
        if ' '+t+' ' in n and (len(t)>4 or (med and rest.strip()==t)): L.append((len(t)+50*bool(med),q))
    return [q for _,q in sorted(L,key=lambda z:-z[0])][:3]
def ideblok(q): return f"IDÉ{' %d'%q['nr'] if 'nr' in q else ''}: {q['titel']} ({q['kunstner']})\n   {q['ide']}\n   form: {q['form']} ({FORM[q['form']][1]}), "+(f"udseende: byg den af RIGTIGE BILLEDER OG RIGTIGT LYS i det udseende, der er trukket (på arket var den {q['ud']}, og den flade udgave sagde brugeren nej til 2026-12-24)" if q['ud'] in FLADE else f"udseende: {q['ud']}")+(f"\n   Den flade prøve: {q['kode']}, billedet står på stile/12-nye-ideer.jpg. Brug idéen, ikke udseendet" if 'kode' in q else '')
def gamle_navne(): return [q['navn'] for q in kartotek() if q['ud']!=TRE_D]
def rolle(h):
    nylig=any(q.get('cover')=='hele stilen' for q in h[-PAUSE_COVER:]);k=[c for c in COVER if not (nylig and c=='hele stilen')];return R.choices(k,[COVER[c][0] for c in k])[0]
def form(h,ud):
    """opbygningen: aldrig en af de sidste fem, og "sted-med-ting" højst hver 11. gang"""
    ok=[f for f in FORM if ud in FORM[f][4]];sidst=[q.get('form') for q in h];k=[f for f in ok if f not in sidst[-(PAUSE_STED if f=='sted-med-ting' else PAUSE_FORM):]]
    if not k: k=[min((f for f in ok if f!='sted-med-ting'),key=lambda f:max([i for i,q in enumerate(sidst) if q==f] or [-1]))]      # alle er brugt lige for nylig: tag den, der er længst siden
    return R.choices(k,[FORM[f][0] for f in k])[0]
def traek(h):
    x=_traek(h);x['cover']=rolle(h);x['form']=form(h,x['ud'])
    if x['cover']=='hele stilen': x.update(type='coveret bliver levende',ud=x['ud'],medie='cover');[x.pop(k,0) for k in('stil','medie_beskrivelse','farver')]
    x.update(kamera=R.choice(KAM.get(x['form'],KAMERA)),tekst=R.choices(list(TEKST),list(TEKST.values()))[0])
    x['rapperen']=R.choices(list(RAPPER),list(RAPPER.values()))[0] if x['ud']!='rapper-foto' else list(RAPPER)[0]
    if R.random()<BLENDER: x['blender']='én ting i videoen må gerne være lavet i Blender (flammen, bilen, kæden …). Resten er fotos, rigtige materialer og lys'
    x['klip']=list(KLIP)[0] if x['kamera'] in EN_TAGNING else list(KLIP)[2] if x['kamera'].startswith('hårde') else R.choices(list(KLIP),list(KLIP.values()))[0];x['greb']=R.sample(GREB,3);return x
def _traek(h):
    sidst={q.get('ud') for q in h[-PAUSE_UD:]};nye={q['stil'] for q in h[-PAUSE_STIL:]}
    k=[q for q in kartotek() if q['ud']!=TRE_D and q['ud'] not in sidst and q['navn'] not in nye]
    if k and R.random()<GENBRUG: q=R.choices(k,[UD[q['ud']][0] for q in k])[0];return dict(type='gammel stil igen',stil=q['navn'],ud=q['ud'],medie='gammel')
    brugt={q.get('medie') for q in h}|{q['medie'] for q in klar()}      # også dem, brugeren kun har set som korte klip, er brugt
    fri={a:[m for m,(f,_) in MEDIER.items() if f==a and m not in brugt] for a in UD};u=[a for a in UD if a not in sidst and fri[a]] or [a for a in UD if fri[a]]
    if not u: sys.exit('PULJEN ER TOM: skriv nye materialer ind i MEDIER, og træk igen.')
    sidst_p='papirklip' in {q.get('ud') for q in h[-PAPIR_SENEST:]};ud=R.choices(u,[UD[a][0]*(3 if a=='papirklip' and not sidst_p else 1) for a in u])[0];m=R.choice(fri[ud])
    if len(fri[ud])<4 and '--test' not in sys.argv: print(f'OBS: kun {len(fri[ud])} nye materialer tilbage i {ud}. Skriv mindst fem nye ind i MEDIER, når videoen er gemt.')
    return dict(type='ny idé',ud=ud,medie=m,medie_beskrivelse=MEDIER[m][1],farver=R.choice(FARVER))
IDE='''
Find idéen i sangen, før du bygger noget (idebank.md i skillet har dobbeltbetydninger og færdige idéer til inspiration):
 1. Ligger der en færdig idé til sangen, så står den øverst her (62 titler, se dem med --ideer). Ret den til, når teksten er læst. Skriv ellers 5 idéer ud fra titlen og hovedordet: en ting, en dobbeltbetydning, en situation alle danskere kender, en person og noget helt simpelt.
    Byg dem i den FORM, der er trukket. "Hvert ord bliver til en ting på samme sted" er ikke en idé, det er vores dårlige vane.
 2. Streg dem, der ligner noget, vi har lavet: python3 stile/vaelg_stil.py --ide "tingen stedet grebet"
 3. Vælg den, man forstår på ét sekund uden lyd, og som kan bære HELE teksten. Materialet ovenfor er et forslag. Passer et andet bedre til idéen, så tag det, men behold udseendet.
 4. Hver linje viser sine ord med ting, der hører hjemme i den verden. Outroen (LIKE/FØLG/SKRIV) også.
 5. Alle mærker er de ægte (maerker.py, skilte.py, bil.py; mangler ét: python3 stile/logo.py find "navn"). Penge er danske.
LOOK-TJEK, før resten bygges: lav 3 færdige prøvebilleder, og kør  python3 stile/look_tjek.py a.png b.png c.png . Ligner det flade tegninger, en hel 3D-film eller en af de sidste seks videoer, så lav stilen om, ikke detaljerne.'''
SMAA=set('jeg vil gerne bruge brug kan du lave lav den det de en et i paa og eller er som med der ikke noget nogen til fra for af at stil stilen stile skill skills igen video videoen edit ligesom find findes saa men har min din'.split())
def vis_klar(q): print(f"{'STIL' if q['gruppe']=='lys' else 'FLAD STILART'} {q['nr']}: {q['navn']}   (ser ud som: {q['ud']}, materiale: {q['medie']})\n{q['kort']}\n{kodetekst(q)}\nNy sang = ny idé fra sangen. Reglerne i CLAUDE.md gælder stadig (loop, vandmærke, note, slutkort).")
def brug(navn):
    n0=norm(navn)
    if re.search(r'\b(cover|coveret|covers|molo|udsigt|jetski)\b',n0) and 'kridt' not in n0:
        print('COVERET BLIVER HELE VERDENEN (som Molo – Udsigt, brugeren 2026-12-30): '+COVER['hele stilen'][1]+'\nPrøvebillede: .claude/skills/lyrik-videos-dk/template/lys/cover/proeve.jpg\nBagefter: --gem med cover-rollen "hele stilen".');return 0
    flad=re.search(r'\bflade?\b',n0);t=re.search(r'\b(?:stil|stilart|stilarten|nr|nummer) ?(?:nr|nummer)? ?(\d{1,2})\b',n0) or re.fullmatch(r'(\d{1,2})',n0);idenr=re.search(r'\bide(?:en)? ?(?:nr|nummer)? ?(\d{1,2})\b',n0);tal=int(t.group(1)) if t and not idenr else 0;stil=bool(re.search(r'\bstil(?:art|arten)? ?(?:nr|nummer)? ?\d',n0))
    # Fem ark har numre. Det nyeste vinder: 1-16 er DE 16 (ét klip på 10 sekunder efter hver reference, 2026-12-25). "lys stil 3" er de tolv fra 2026-12-24, "idé 3" de 12 idéer, og "flad stil 3" de otte flade
    lys=re.search(r'\blys(?:et)?\b',n0);ny16=[q for q in kartotek() if tal and q.get('nr')==tal] if not (flad or lys) else []
    if ny16:
        vis_gemt(ny16[0]);g=next((x['navn'] for x in klar('lys') if x['nr']==tal),'');print(f'(Nummeret er fra det nyeste ark, stile/de-16.jpg.'+(f' På arket fra 2026-12-24 er "lys stil {tal}" {g}.' if g else '')+')');return 0
    six=[] if flad else [q for q in klar('lys') if q['nr']==tal]
    v=[] if six or flad else [q for q in ideer() if 'nr' in q and ((idenr and int(idenr.group(1))==q['nr']) or (tal==q['nr'] and not stil))] or ([] if tal or idenr else [q for q in ideer_til(navn) if 'nr' in q and not any(norm(k['navn'])==norm(q['titel']) for k in [*kartotek(),*klar()])])
    if v: print(ideblok(v[0])+'\nEr sangen en anden, så tag måden at bygge på, og find en ny idé fra den nye sang. Reglerne i CLAUDE.md gælder stadig (loop, vandmærke, note, slutkort).');return 0
    faerdig={norm(k['navn']) for k in kartotek()}      # er en af dem blevet til en hel video, så er det videoen, der gælder
    for q in six or [x for x in klar() if norm(x['navn']) not in faerdig and ((tal==x['nr'] and x['gruppe']=='flad' and (flad or stil)) or re.search(r'\b'+norm(x['navn'])+r'(en|n|et|r|s)?\b',n0))]:
        vis_klar(q)
        if six: g=next((x['navn'] for x in klar('flad') if x['nr']==tal),'');print(f'(På de ældre ark: "idé {tal}" er {next(x["titel"] for x in ideer() if x.get("nr")==tal)}'+(f', og "flad stil {tal}" er {g}' if g else '')+'. Er det uklart, hvilken brugeren mener, så er det den nyeste.)')
        return 0
    if tal: print(f'Intet ark har nummer {tal}. 1-16 er de 16 klip (stile/de-16.jpg), "lys stil 1" til 12 er de tolv med rigtigt lys, "idé 1" til "idé 12" er idéerne, og "flad stil 1" til 8 er de flade. Se dem alle: python3 stile/vaelg_stil.py --liste');return 1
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
    L=[q for q in sorted(K,key=lambda q:-point(q)) if point(q)>=3];ny=max(klar('lys'),key=point)                     # "vandpyt", "tv mur", "køleskab": de tolv uden endelse
    if norm(ny['navn']) not in faerdig and point(ny)>=8 and (not L or point(ny)>point(L[0])): vis_klar(ny);return 0
    M_=[(m,u,t) for m,(u,t) in MEDIER.items() if any(w not in SMAA and ens(w,set(norm(m+' '+t).split())) for w in n.split())]   # materialer, der ligger klar, men ikke er lavet endnu
    if M_ and (not L or point(L[0])<8): print('MATERIALE i puljen (ikke lavet som hel video endnu):',*[f'{m} ({u}): {t}'+''.join('\n    '+kodetekst(q) for q in klar() if q['medie']==m) for m,u,t in M_[:4]],sep='\n  - ')
    if M_ and not L: return 0
    if not L: print(f'Ingen gemt stil hedder "{navn}". Se dem alle: python3 stile/vaelg_stil.py --liste');return 1
    vis_gemt(L[0])
    if len(L)>1: print('Ligner også:',', '.join(x['navn'] for x in L[1:5]))
    return 0
def vis_gemt(q):
    P=lambda p:os.path.join(ROD,p)
    print(f"STIL{' '+str(q['nr'])+' af de 16' if q.get('nr') else ''}: {q['navn']}   (ser ud som: {q['ud']})\n{q['kort']}\nSang, den er lavet til: {q.get('sang') or '-'}\nMappe med koden: {q['mappe']} {'(findes)' if os.path.exists(P(q['mappe'])) else '(MANGLER)'}\nOpskrift: {q['opskrift']}\nPreview: {q.get('preview') or '-'}"+(f"\nKlippet på 10 sekunder: {q['klip']}" if q.get('klip') else '')+("\nVærktøjet til alle 16: template/lys/de16/README.md, oversigten: references/de-16.md" if q.get('nr') else ''))
    if not os.path.exists(P(q['mappe'])): print(f"Hent mappen (videoernes egne mapper ligger på arbejdsgrenen): git fetch origin {ARBEJDSGREN} && git checkout FETCH_HEAD -- {q['mappe'].rstrip('/')}")
    m=re.match(r'§(\S+)',q['opskrift'])
    if m:
        s=open(os.path.join(SK,'references','scene-opskrifter.md')).read();i=re.search(r'^## '+re.escape(m.group(1))+r'\. .*$',s,re.M)
        if i: l=s[:i.start()].count('\n')+1;print(f"Læs opskriften: references/scene-opskrifter.md fra linje {l}: {i.group(0)[3:140]}")
    print('Sådan bruges den igen: ny sang, ny idé fra sangen og nye scener, men samme materiale, lys, skrift og overgange. Reglerne i CLAUDE.md gælder stadig (loop, vandmærke, note, slutkort).')
def ide(tekst_):
    """er tingen, stedet eller grebet brugt før?"""
    o=[w for w in norm(tekst_).split() if w not in SMAA and len(w)>2];L=[]
    for q in [*kartotek(),*klar()]:
        t=set(norm(' '.join((q['navn'],q.get('ogsaa',''),q['kort']))).split());ram=[w for w in o if any(w==x or (min(len(w),len(x))>3 and (x.startswith(w) or w.startswith(x))) for x in t)]
        if ram: L.append((len(ram),q['navn'],q['ud'],ram,q['kort']))
    L.sort(key=lambda q:-q[0]);bank=open(os.path.join(SK,'references','idebank.md')).read();n=max([q[0] for q in L] or [0])
    print('LIGNER NOGET, VI HAR LAVET. Vend idéen, eller find en ny:' if n>=2 else 'Kun små ligheder. Kig dem igennem:' if L else 'Ny: intet i kartoteket ligner.')
    for k,navn,ud,ram,kort in L[:6]: print(f"  - {navn} ({ud}): {', '.join(ram)}  |  {kort[:120]}")
    b=[l.strip()[:170] for l in [*bank.split('\n'),*[f"{q['titel']} ({q['kunstner']}): {q['ide']}" for q in ideer()]] if len(l)>30 and sum(w in norm(l).split() for w in o)>=max(1,min(2,len(o)))]
    if b: print('Står allerede i idebanken (må gerne bruges, streg den bagefter):',*b[:4],sep='\n  - ')
def liste():
    K=kartotek();print('DE 16, ét klip efter hver af brugerens referencer (stile/de-16.jpg, template/lys/de16/). Sig navnet eller nummeret, fx "brug nummer 3":');[print(f"  {q['nr']}. {q['navn']} ({q['ud']}): {q['kort'][:110]}") for q in sorted((q for q in K if q.get('nr')),key=lambda q:q['nr'])]
    for u in [*UD,TRE_D]:
        r=[q for q in K if q['ud']==u]
        if r: print(f"\n{'3D (kun når brugeren siger det)' if u==TRE_D else u}: {len(r)}");[print(f"  - {q['navn']}: {q['kort'][:110]}") for q in r]
    for g,t in (('lys','DE TOLV STILE MED RIGTIGT LYS, den rigtige stil (template/lys/, 2026-12-24). Sig navnet eller "lys stil 3"'),('flad','OTTE FLADE, ikke lavet som hel video (template/look/). Sig navnet eller "flad stil 3"')): print('\n'+t+':');[print(f"  {q['nr']}. {q['navn']} ({q['ud']}): {q['kort']}") for q in klar(g)]
    print(f'\n{len(K)} gemte stile. Find én frem: python3 stile/vaelg_stil.py --brug "NAVN"')
if __name__=='__main__':
    a=sys.argv[1:];h=hist()
    if a[:1]==['--gem']:
        sang,stil,m,ud=(a[1:5]+['']*4)[:4];fo=a[6] if len(a)>6 else '';assert ud in UD or ud==TRE_D,'udseende skal være en af: '+', '.join([*UD,TRE_D])+'. Vælg det, en fremmed ville sige, at videoen ligner';cov=a[5] if len(a)>5 else 'slet ikke';assert cov in COVER,'cover-rolle skal være en af: '+', '.join(COVER);assert fo in FORM,'form (sidst) skal være en af: '+', '.join(FORM)+'. Hvordan er videoen bygget?'
        h.append(dict(dato=str(datetime.date.today()),sang=sang,stil=stil,medie=m,ud=ud,cover=cov,form=fo));json.dump(h,open(H,'w'),ensure_ascii=False,indent=1);print('gemt:',h[-1]);K=kartotek()
        if not any(q['navn']==stil for q in K): print('HUSK: skriv også stilen i stile/kartotek.json (navn, ud, kort, sang, mappe, opskrift, preview), ellers kan brugeren ikke kalde den frem')
    elif a[:1]==['--brug']: sys.exit(brug(' '.join(a[1:]) or '3d'))
    elif a[:1]==['--liste']: liste()
    elif a[:1]==['--ide']: ide(' '.join(a[1:]))
    elif a[:1]==['--ideer']: [print(ideblok(q)) for q in ideer()]
    elif a[:1] and a[0].startswith('--') and a[0]!='--test': sys.exit('Kender ikke '+a[0]+'. Se toppen af filen: '+', '.join(re.findall(r'vaelg_stil\.py (--\w+)',__doc__)))
    elif a[:1]==['--test']:
        n=int(a[1]);hh=list(h);T={};C={};F={};X={};ens=0;gl=0;taet=0;ensf=0;sted=0
        for _ in range(n):
            x=traek(hh);k=x['ud'];gl+=x['type']=='gammel stil igen';C[x['cover']]=C.get(x['cover'],0)+1;taet+=x['cover']=='hele stilen' and any(q.get('cover')=='hele stilen' for q in hh[-PAUSE_COVER:]);T[k]=T.get(k,0)+1;ens+=k in {q.get('ud') for q in hh[-PAUSE_UD:]};f=x['form'];F[f]=F.get(f,0)+1;X[x['tekst'][:12]]=X.get(x['tekst'][:12],0)+1;ensf+=f in {q.get('form') for q in hh[-PAUSE_FORM:]};sted+=f=='sted-med-ting' and any(q.get('form')==f for q in hh[-PAUSE_STED:]);hh.append(dict(stil=x.get('stil','ny'),medie=None,ud=k,cover=x['cover'],form=f));hh=hh[-60:]
        print(f'{n} træk: gammel stil igen {100*gl/n:.1f} %, samme udseende inden for {PAUSE_UD} videoer {100*ens/n:.1f} %, 3D {100*T.get(TRE_D,0)/n:.1f} %');print(', '.join(f'{k} {100*v/n:.1f} %' for k,v in sorted(T.items(),key=lambda q:-q[1])));print('coveret: '+', '.join(f'{k} {100*v/n:.1f} %' for k,v in C.items())+f'; to hele cover-videoer inden for {PAUSE_COVER}: {taet}');print(f'form: '+', '.join(f'{k} {100*v/n:.1f} %' for k,v in sorted(F.items(),key=lambda q:-q[1]))+f'; samme form inden for {PAUSE_FORM} videoer: {100*ensf/n:.1f} %; to gange sted-med-ting inden for {PAUSE_STED}: {sted}');print('skrift: '+', '.join(f'{k}... {100*v/n:.1f} %' for k,v in sorted(X.items(),key=lambda q:-q[1])))
    else:
        fund=ideer_til(' '.join(a)) if a else [];sidst={q.get('ud') for q in h[-PAUSE_UD:]}
        for q in fund: print(ideblok(q)+('\n   OBS: det udseende er brugt i en af de to seneste videoer. Lav idéen i det udseende, der er trukket nedenfor.' if q['ud'] in sidst else '')+'\n')
        if fund: print('Idéen er fundet ud fra titlen. Brug dens form. Udseendet er det, der er trukket nedenfor, medmindre idéen selv står som rigtige billeder, og ret den til, når teksten er læst.\n')
        mv=musikvideo(' '.join(a)) if a else ('ukendt',[]);x=traek(h)
        if mv[0]=='egen' and x['rapperen'].startswith('nej'): x['rapperen']=R.choices(list(RAPPER)[:2],list(RAPPER.values())[:2])[0]
        if a: print('MUSIKVIDEO: '+{'egen':f'JA, sangen har sin egen. Brug klip fra den i videoen:  python3 stile/musikvideo.py "{" ".join(a)}" mappe','andre':f'ikke til den her sang, men kunstneren har andre ({"; ".join(mv[1])}). Tjek, at det er den rigtige, og brug dem til billeder af rapperen:  python3 stile/musikvideo.py "{" ".join(a)}" mappe','ingen':'ingen hos Apple. Brug billederne fra link.py og rapper.py. Brugeren må gerne sende videoen som fil (musikvideo.py --fil)','ukendt':'Apple svarer ikke lige nu, så det vides ikke. Kør om et par minutter  python3 stile/musikvideo.py "Kunstner - Titel" mappe'}[mv[0]]);print(KLIPREGEL+'\n')
        print('Sidste videoer:',', '.join(f"{q['stil']} ({q.get('ud')}, {q.get('form')})" for q in h[-5:]))
        for k,v in x.items():
            if k=='greb': print('greb, du kan bygge ind:',*v,sep='\n  - ')
            elif k=='medie' and any(q['medie']==v for q in klar()): print(f'medie: {v}\n   '+kodetekst(next(q for q in klar() if q['medie']==v)))
            elif k=='form': print(f'FORM: {v}. {FORM[v][1]}\n   På hver linje: {FORM[v][2]}\n   Se på: {FORM[v][3]}')
            else: print({'ud':'udseende'}.get(k,k)+f': {v}'+(f' ({COVER[v][1]})' if k=='cover' else f'\n   {UD[v][1]}\n   Se på: {UD[v][2]}' if k=='ud' and v in UD else ''))
        print(IDE)
