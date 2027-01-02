# Hukommelse (samlet fra alle grene og begge konti, 2026-12-23)

Læs før hver video. Reglerne fra brugeren står i `CLAUDE.md` og gælder altid. Her står baggrunden, hvad der virker, og hvilke fælder der er. Tilføj nyt efter hver video, og ret det, der ikke længere er sandt. Er to punkter uenige, gælder det nyeste fra brugeren.

## Brugerens ønsker, med dato

- **2027-01-02, om eftermiddagen dansk tid (nyeste sang):** **Jonathan – Fake det**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Vippekortet*: hele videoen er ét riflet vippekort. Den ene side viser det, hun spiller, og på ordet vipper kortet til det, der er sandt. 56,3 s = 30 hele takter fra *Alle er væk* til og med omkvæd 1 med *ahh ohh*. De to første linjer og vers 2 er ikke med. Opskrift §CK, motor `template/lys/vippekort/`. **Mangler: brugerens svar.**
  - Linket er kun coveret, og der blev ikke fundet en musikvideo. Jonathan er derfor med på tre billeder fra YouTube, rettet ind efter øjnene og ellers ikke ændret. *Du* er en opdigtet ung kvinde. Alt med hende er AI, så brugeren har fået at vide, at "AI-genereret indhold" skal slås til.
  - **Mediet kan selv være pointen.** Et vippekort siger to ting, alt efter hvor man ser fra. Én fast regel (falsk = farver og gul skrift, sandt = sort-hvidt og hvid skrift) gør, at man forstår historien uden lyd.
  - **Side B skal laves med side A som forlæg (`ref`)** og samme ord for stilling og billedudsnit. Ellers ligger de to billeder ikke oven på hinanden, og så ligner vippet et almindeligt klip.
  - **AI-fejl, der skulle fanges med øjnene:** *football* gav en amerikansk fodbold (skriv *classic round black and white soccer ball*), øjnene blev røde, når man bad om gråd (lav tårerne selv), der kom en fremmed hånd ind i kagen, og vasen var hel, da hunden skulle have smadret den. Lav aldrig gråden eller skriften med AI.
  - **Skal to AI-billeder hænge sammen, så flyt tingen, ikke prompten.** Fodbolden blev skåret ud af ét billede og lagt på hendes knæ i et andet (`bolden.py`). Masken fik hendes eget ansigt på (`masken.py`). Det tog minutter, og nye billeder tager tre minutter hver.
  - **Voksne bliver ældre, børn er ikke med.** *For gammel* blev vist som samme kvinde på 85, ikke som et barn.
  - **Et skilt, der ligger midt i billedet, rammer vandmærket (y 1445).** Gør plads til det mellem linjerne. Det samme med den lille tekst under SKRIV. `vaerktoej/stribe.py` viser det på 12 sekunder.
  - **Mål flimmer, før filmen renderes.** `vippekort/blink.py 10:12.6 47:49` måler udvalgte stykker på et halvt minut. Riller og rystelser over 3 Hz giver flimmer, og bevægelsesslør på kameraet fjerner det.
  - **Skal slutningen være lig begyndelsen, så sammenlign de to billeder i kode** (`s13(TOT)` mod billede 0). Her skulle også lampe og glans være ens.
  - **Se efter, hvad den forrige video brugte.** De klaprende tænder var lige brugt i *Silkeklædet*, så grinet blev til et gebis i et vandglas.
- **2027-01-02, ved 2-3-tiden om natten dansk tid (næstnyeste sang):** **Kidd – Buongiorno**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme nat** som *Silkeklædet*: sangen siger *lav en Houdini*, så hele videoen er et trylleshow, og coverets lille gule firkant er tryllekunstnerens silkeklæde. 55,4 s = vers 1 og omkvædet bagefter. Vers 2 er ikke med. Opskrift §CJ, motor `template/lys/silke/`. **Mangler: brugerens svar.**
  - Linket er kun coveret, og der blev ikke fundet en officiel musikvideo. Kidd er derfor med som stills fra fire optagelser på YouTube (The Voice og ZULU Awards 2021, Musiksommer på P3 og *Kysset med Jamel*), klippet ud i coverets farver. **På ZULU Awards havde han selv en jakke på med et gult mærke og *Buongiorno***, og kameraet går ind i det til sidst. Kig efter den slags på rapperens egne optrædener: det var den bedste idé i videoen.
  - **22 ting og steder er AI-billeder**, så brugeren har fået at vide, at "AI-genereret indhold" skal slås til. Tolkningen er sagt højt: *du* er den hvide kanin.
  - **Ét ord kan være nøglen til en hel sang.** *Houdini* står to gange, og så var resten af linjerne allerede tricks. Led efter det ord først.
  - **En farveflade på coveret kan være stof.** Stoffet er regnet ud rigtigt (`silke.py`), og det er derfor, overgangene ikke ligner en skabelon.
  - **Alle fotos i coverets to farver** (`duo`) gør 20 AI-billeder til én film, og de ligner ikke AI mere. Kun den tredje farve får lov at blive.
  - **Beder man AI om "ørerne hænger", sætter den to nye ører på** og lader de gamle stå. Ret det selv: tag de gamle væk med en maske, og brug kroppen fra det første billede, så kun det nye skifter (`kanin_t.py`). Lukkede øjne på hvid pels kan ikke ses, så tegn dem op.
  - **Beder man om et nærbillede af en ting, får man ofte en ny ting** (hovedet blev til et kranie). Skær nærbilledet ud af det første billede, og gør det fire gange større.
  - **Striber, der flytter sig hurtigt over hele skærmen, flimrer** (folderne i silken: .325 og .946, og grænsen er .25). Løft skyggerne mod stoffets egen farve, mens det fylder alt (`rolig_`), og glat bevægelsen over tid, hvis stoffet hænger. Så er det nede på .14 og ligner stadig silke. `template/lys/vaerktoej/flimmer.py` viser alle stederne på én gang, også i en enkelt del, mens resten bliver lavet.
  - **Kig efter spejlvendt skrift på alt, der er lagt på stof eller bånd.** Det skete to gange.
  - **Ret kun de billeder, der er ændret:** `film.py del 488 504 fix/b.mp4`, og skift dem ud i den færdige del med `template/lys/vaerktoej/bytdel.py`. Det tager et halvt minut pr. overgang.
- **2027-01-02, lige efter midnat dansk tid:** **TopGunn – Dejlig**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme nat** som *Bjælken*: coverets sorte censurbjælke er hovedpersonen og bliver til alt, linjen siger. 55,2 s = omkvæd 1 og hele vers 1. Vers 2 er ikke med. Opskrift §CI, motor `template/lys/bjaelke/`. **Mangler: brugerens svar.**
  - Linket er kun coveret, og *Dejlig* har ingen musikvideo. Ham, der synger i scenen med læbestiften, er fra hans egen video *VARM* (2018), trykt i raster. Resten er coverfotos.
  - **Hun og ekskæresten er opdigtede AI-ansigter** og bollerne et AI-foto, alle klippet om til papir, så brugeren har fået at vide, at "AI-genereret indhold" skal slås til.
  - To tolkninger er sagt højt: *boller* er bageboller, og *spreder benene* er en saks, der står på sine ben. Bjælken ligger over de frække ord. **Det frække kan være et ordspil i stedet for et billede**, og det er sjovere og holder på TikTok.
  - **Se på coveret efter det, der er gjort ved folkene** (bjælke, maske, streg, mærkat), ikke kun efter tingene. Det var hele idéen her.
  - **Et AI-ansigt ligner ikke AI, når det er klippet om i papirlag** med få snit. Det er en god vej, når en sang handler om en person, der ikke må være en rigtig.
  - **Mål afstanden mellem øjnene på alle ansigter**, og stil dem efter den. Så kan to mennesker deles på midten, skæres i strimler og byttes rundt uden mere arbejde.
  - **Ordene hører til deres eget ark.** Falder de af ved et skift, ligger der bogstaver hen over næste scene. Det samme gælder en bjælke over et frækt ord: den må aldrig falde af før ordet.
  - **Mål glimt på den færdige film, også når hvert skift ser roligt ud** (`template/lys/dashcam/glimt.py`, grænsen er .25). To steder lå over: ansigter, der byttes i tre strimler på én gang (.33), og et kontrastrigt cover, der faldt langsomt (.25). Det hjalp at **kun flytte den strimmel, der bytter person**, og at **lade coveret falde hurtigt fra starten**. Begge dele ser også bedre ud: hendes ansigt er fremme præcis på "dejlig".
  - **En hård master går over 1,0, når den bliver til AAC** (her 1,2). Skru 1,6 dB ned, og brug 256k: `-af volume=-1.6dB -b:a 256k`.
  - **Ret kun de dele af filmen, der er ændret:** lav dem som ekstra filer, og sæt dem ind i `l.txt`. Det tager ét minut i stedet for syv.
  - **`pgrep -f plan1.json` i en ventesløjfe finder sig selv** og venter for evigt. Start næste job direkte, eller vent på filen.
  - **Et script, der kører fra en anden mappe (`byg.sh`), finder ikke filer med korte stier.** Brug altid `{S}/...`.
- **2027-01-01, ved 23-tiden dansk tid:** **Branco, Stepz, Gilli, Benny Jamz – Liv$til**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme aften** som *Dashcam'et*: et dashcam har kørt den samme natlige tur siden *nul seks*, i én tagning, og viskeren tørrer året væk. 55,6 s = 22 hele takter fra *Det min livsstil* over hooks og første vers til de første linjer af næste hook. Opskrift §CH, motor `template/lys/dashcam/`. **Mangler: brugerens svar.**
  - Der blev ikke fundet en musikvideo, så de fire er på et reklameskilt med deres pressefotos og coverets bogstaver. Det er tydeligt et skilt, ikke dem på vejen.
  - **De tre klovne er AI-billeder**, så brugeren har fået at vide, at "AI-genereret indhold" skal slås til.
  - **Led efter årstal, klokkeslæt og steder i teksten, før du vælger idé.** *Siden nul seks* blev til hele videoen: alt står stille, og kun året skifter.
  - **Skær alle klip, så forsvindingspunktet ligger samme sted.** Så ligner 11 klip fra hele verden én vej, og et skilt kan stilles i meter uden at blive flyttet i hånden.
  - **Se de rå klip billede for billede for ting, de selv har med:** egen visker, instrumentbræt, venstrekørsel, andre skilte. Snefilmens visker lignede en fejl i vores.
  - **Det, idéen hænger på, skal kunne læses på den lyseste baggrund.** Årstallet forsvandt i sneen, indtil det fik en mørk strimmel bag sig.
  - **Det, seeren skal nå at læse (LIKE, FØLG, SKRIV), skal følge med bilen.** På vejskilte var det væk på et halvt sekund. På bagsiden af en lastbil står det roligt.
  - **Vandmærket forsvandt på mellemgrå asfalt.** `lys.vandmaerke` er rettet for alle videoer: hvidt med en svag mørk skygge bag, og kun mørkt på helt lyst. Se et udsnit af vandmærket fra hver scene før levering.
  - **`dashcam/glimt.py` måler den færdige film**: antal billeder, glimt pr. sekund og loopet, på under et minut.
  - **Lad det, der fejler, råbe op.** Et billede fejlede i renderen, og filmen blev 43 billeder for kort. Tæl altid billederne i den færdige fil mod planen.
- **2027-01-01, sent om aftenen dansk tid (før det):** **Kundo – Bedrag**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme aften** som *Synsbedraget*: bedrag = synsbedrag, så hver linje er et rigtigt synsbedrag, der afslører sig på ordet. 55,1 s = fra *Penge før kærlighed* til og med hele hook 1. De to første linjer og vers 2 er ikke med. Opskrift §CG, motor `template/lys/synsbedrag/`. **Mangler: brugerens svar.**
  - Linket er kun lyden med cover (*Kundo - Topic*). Ingen musikvideo fundet. Coveret til hans *Bar en drøm* er en ren profil mod lys bund, og den bar fire scener. Pressefotoet på Deezer kan være en anden med samme navn, så det er ikke brugt.
  - **Der er AI-billeder i** (broccoli, pizza, korridor, mini-bar, manden i frakke), så brugeren har fået at vide, at "AI-genereret indhold" skal slås til. Kundo er altid det ægte foto.
  - **Spørg titlen: er den en hel slags billeder?** *Bedrag*, *trick*, *drøm*, *kopi* og *skygge* har hver deres familie af kendte billeder, og så har hver linje sin egen idé med det samme.
  - **Lad seeren tage fejl først.** Alle scener har to trin: først forkert, så rigtigt, og det sidste kommer på ordet. En lille label siger sandheden bagefter.
  - **Sammenlign ordene i videoen med sangteksten i et script, hver gang.** To ord, der ikke var i teksten, var sneget sig ind (*mig* og *og*), og de blev kun fundet af `ordtid.py`.
  - **Det, der kun kan ses i bevægelse, skal bevises med et script**, for stillbilleder og kontaktark viser det ikke.
  - **Start lange Blender-job i 540x960 med 14 prøver.** Det tog ca. 20 s pr. billede mod 60 s i 756x1344, og under kornet kan man ikke se forskel.
- **2027-01-01, om aftenen dansk tid:** **Ukendt Kunstner – Feelings**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Månetrykket*: "hun" er månen, og hver linje er et rigtigt japansk træsnit trykt igen plade for plade, med samme måne samme sted. 57,0 s = alle linjer med ord, og kun *lalala* til sidst er ikke med. Opskrift §CF, motor `template/lys/maanetryk/`. **Mangler: brugerens svar.**
  - Linket er kun coveret. Der blev ikke fundet en musikvideo. De to fra coveret er med én gang, trykt som træsnit, og ansigterne er ikke ændret.
  - Ingen AI-klip og ingen AI-billeder, så der skal ikke slås noget til i TikTok. Træsnittene er frie hos museerne (The Met, Art Institute of Chicago, Cleveland).
  - **Spørg, hvem "hun" er, før idéen vælges.** Siger teksten aldrig navnet, så er der plads til en anden hovedperson, og resten af teksten svarede selv: fuld, tidevand, lyser natten op.
  - **Museernes åbne samlinger er en gratis billedbank af høj kvalitet** uden nøgle og uden AI. Søg på engelsk efter tingen i linjen, og tag kun det, museet selv kalder frit.
  - **Én ting, der står helt stille, binder 19 billeder sammen.** Her er det månen med ordene i.
  - **Ændr ikke i ansigter for effektens skyld.** Graverede streger hen over de to fra coveret fik dem til at ligne nogle andre, så stregerne blev næsten fjernet igen.
  - **Se hele filmen som strimler (4 billeder i sekundet), før den sendes.** Stillbilleder fandt ikke den hvide kant ved ræven, og kun de 260 berørte billeder blev lavet om.
  - **Skru lyden 2-3 dB ned, når sangens fil topper over 0 dB.** Feelings gjorde det, og aac lagde endnu mere på.
- **2027-01-01, om morgenen dansk tid:** **Kundo, Lamin – North Face**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Nordvæggen*: North Face betyder nordvæggen, så hele videoen er én bestigning op ad en kæmpe dunjakke med lynlåsen som lift. 55,5 s = hook 1 og hele Kundos vers. Lamins vers er ikke med. Opskrift §CE, motor `template/lys/nordvaeg/`. **Mangler: brugerens svar.**
  - Linket **er** sangens musikvideo. Tre klip fra den er kastet op på jakken som film: Kundo ved bordet, Kundo på bænken og skoen på *Cortez*.
  - Ingen AI-klip. Men figurerne på jakken (de to i jakker, klatrerne, kvinden) og nogle ting er **AI-billeder**, aldrig rapperne. Det er sagt til brugeren, så de selv kan slå "AI-genereret indhold" til.
  - To tolkninger er sagt højt: *halv mil* er vist både som afstand og som en halv million, og *7100* som Vejle.
  - **Oversæt et mærkes navn ord for ord, før du vælger idé.** Nordvæggen, koldt, varmt, én retning og etage lå klar i teksten, så snart navnet var et bjerg.
  - **En ting, der er kæmpestor, er et sted.** Ét materiale i rigtigt lys bar 30 scener uden et eneste klip.
  - **Musikvideoen virker stærkest, når den er lys på noget** (sne, stof, en væg) og ikke en firkant oven på scenen. Skru scenens egne lamper ned til 12 %, mens den kører.
- **2026-12-31, sent om aftenen dansk tid:** **Anton Westerlin, Lamin, Ozzy – Entré**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Modlyset*: coveret er hele verdenen, et publikum i rød røg foran ét scenelys, og ordene er selve lyset. 55,6 s = vers 1 og hele det dobbelte omkvæd i ét stræk. Vers 2 og resten er ikke med. Opskrift §CD, motor `template/lys/modlys/`. **Mangler: brugerens svar.**
  - Linket er kun coveret, og der er ingen musikvideo. Lamin, Ozzy og Anton er med som billeder på storskærmen i røgen, fra deres egne videoer på YouTube. Hvem der synger hvilke linjer, er ikke bekræftet, og det er sagt til brugeren.
  - Ingen AI-klip og ingen AI-billeder, så der skal ikke slås noget til i TikTok.
- **2026-12-31, om formiddagen dansk tid (nyeste ønske til reglerne), lige efter Hele dagen, med fem videoer (Mocro Maniacs, Udsigt, RamDenMil, Oke, Hvadsaa):** "Vi enig om du laver for hver video såen forskellige nye ideer og såen ligesom har nogen er papercut og andre er noget helt andet forstår du".
  - Der var ingen sang med, så der er ikke lavet en video. Svaret er ja, og det er sat ind i lodtrækningen.
  - **Det var ikke rigtigt før:** papirklip havde ikke sit eget udseende og lå under *flad-grafik* med 2,9 % chance. Ingen af de lange videoer siden juleaften er papirklip, og 10 af de sidste 26 var *foto-ting*. Nu er papirklip sit eget udseende (15,9 % målt over 20.000 træk, 62 % for den næste video), der er 11 nye papir-materialer, og samme udseende er spærret i tre videoer i stedet for to.
  - Tre af de fem var sendt før (sæt Z og Æ). De to nye er RamDenMil og Hvadsaa. Alle fem er målt i `references/reference-katalog.md`, sæt Ø. **Mangler: brugerens svar og en sang.**

- **2026-12-31, om aftenen dansk tid:** **D1ma – Losses**, med mp3, link og tekst: **"Lav den 55 sec lang"**, sendt to gange (anden gang efter en afbrydelse, og det betød: gør den færdig). **Videoen er lavet og sendt samme dag** som *Flipbogen*: en flipbog tegnet med blyant efter rigtig film, hvor lyset kommer ind gennem huller i papiret. 55,7 s. Hook 2 og de sidste ti takter af verset. Hook 1, starten af verset og hook 3 er ikke med. Opskrift §CC, motor `template/lys/flipbog/`. **Mangler: brugerens svar.**
  - Losses har ingen musikvideo. D1ma er med to gange fra *Bellevue* (Tobias Rahim feat. D1MA), tegnet om med blyant. Det er en antagelse, at den maskerede i klippet er D1ma, og det er sagt til brugeren.
  - Alle ord er skrevet ud på ordet, for sangens historie ligger i linjerne.
- **2026-12-31, sidst på eftermiddagen dansk tid:** **Benny Jamz, Gilli – Orange Freestyle**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Det orange ark*: ét ark orange papir blæser fra Strøget til Roskilde, får nyt arbejde på hvert sted og ender som Orange Scene. 53,8 s, fordi det er hele takter hen over et temposkift (135 til 149 slag). Hook 2, skiftet og vers 2 til Kenny. Vers 1, første hook og slutningen af vers 2 er ikke med. Opskrift §CB, motor `template/lys/papir/`. **Mangler: brugerens svar.**
  - **Den første papirklip-video efter reglen om "nogen er papercut".** Papir med rigtige skygger, ikke flad tegning.
  - Teksten er ikke skrevet ud linje for linje. Hver linje er en ting og ét stort stikord, og rapperne er to papirmænd. Det er sagt til brugeren.
  - Linket er kun lyden med coveret. Der findes en officiel video på YouTube, men kun billeder fra den kan hentes her. Vil brugeren have klip fra den i videoen, skal de sende den som fil.
  - Ingen AI-klip og ingen AI-billeder, så der skal ikke slås noget til i TikTok.
  - **Lyt efter et beat-skift, før idéen vælges.** Et skift er en scene i sig selv: her bliver det nat.
  - **Når kun én ting har farve, følger øjet den hele vejen,** også når den skifter form. Det holder en video uden klip sammen.

- **2026-12-31, om eftermiddagen dansk tid:** **ZK – Udsigt**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Møntkikkerten*: det koster 20 kr. at se udsigten, så hele sangen er set gennem en møntkikkert. 57,0 s, fordi det er 24 hele takter. Hooken, hele vers 1 og broen. Vers 2 og de sidste omkvæd er ikke med. Opskrift §CA, motor `template/lys/moentkikkert/`. **Mangler: brugerens svar.**
  - Sangen har ingen musikvideo, så ZK er med gennem to af sine egne videoer (*Solskin* og *Po Po*). Drengen ved siden af ham på hesten er skåret ud af billedet.
  - Ingen AI-klip og ingen AI-billeder, så der skal ikke slås noget til i TikTok.
  - *Det er den første video efter reglen om papirklip og "noget helt andet". Den er "noget helt andet": rigtige fotos gennem glas.*
  - **En ting med et ansigt kan spille hovedrollen.** To linser og en hals er nok til at nikke, blinke og stirre. Det giver et svar på linjer, der ellers ikke har et billede (*du forstår, hvad jeg mener*, *jeg vil bare gerne fortælle dig*).
  - **Ét glas foran alt samler billeder fra mange kilder** til én film: samme runde kant, støv, fordrejning, korn og farver.

- **2026-12-31, om formiddagen dansk tid:** **Ukendt Kunstner – Hele dagen**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Vejmanden*: den lille mand på skiltet for vejarbejde har gravet hele dagen, og i hver linje er han på arbejde i et nyt dansk vejskilt. 54,3 s, fordi det er 19 hele takter. Hele vers 1 og tre takter af omkvædet. Vers 2 og resten af omkvædet er ikke med. Opskrift §BZ, motor `template/lys/vejmand/`. **Mangler: brugerens svar.**
  - Linket er kun lyden med coveret, og Apple har **ingen musikvideo** til sangen. Duoen er med gennem deres pressefoto, som ses i trafikspejlet på *bakspejl*.
  - Ingen AI-klip og ingen AI-billeder, så der skal ikke slås noget til i TikTok.
  - De rigtige ting er Ipren-pakken (den danske), Cillit Bang-flasken, 20-kronen, Moët, Netto og DSB.
  - **Et ord kan være et skilt.** Danske vejskilte er kendt af alle og kan læses på et halvt sekund. Brug dem på ord som *stop*, *tog*, *hjem*, *tilbage*, *toppen* og bynavne, også i andre stile.

- **2026-12-31, om morgenen dansk tid:** **Jamaika – Bandolero**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Spar es*: coveret er et spar es, og hele filmen er det ene kort, hvor alt, der krydser stregen i midten, skifter farve. 55,2 s = 92 slag. Hele verset, hele andet omkvæd og to runder af "Messi". Introen, første omkvæd og de sidste gentagelser er ikke med. Opskrift §BY, motor `template/lys/spar_es/`. **Mangler: brugerens svar.**
  - Linket er kun lyden med coveret. Apple svarede ikke, så det er **ikke afgjort, om sangen har en musikvideo**. Jamaika er med gennem sit pressefoto.
  - I teksten stod der **(?)** to steder i de linjer, der er med. De er ikke vist, og det er sagt til brugeren.
  - Syv ting er AI-billeder (kronen, flasken, sablen, kælderen, trøjen, sjakalen og mærket i nakken). Aldrig rapperen.

- **2026-12-31, om morgenen dansk tid:** **Benny Jamz – Vi varme**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Tændstikkerne*: parret er to tændstikker, der kun er varme, når de rører hinanden, og et termometer tæller hele vejen. 54,3 s, fordi det er 26 hele takter. Fra "Når vi læg' os i seng" til "vi' varm', når vi'". Resten af teksten er ikke med. Linket er et cover, og sangen har ingen musikvideo, så Benny Jamz er med gennem coveret. Opskrift §BX, motor `template/lys/taendstik/`. **Mangler: brugerens svar.**

- **2026-12-31 om natten dansk tid (nyeste sang):** **MellemFingaMuzik – AMG**, med mp3, link og tekst: **"Lav den 55 sec lange"**. **Videoen er lavet og sendt samme nat** som *Elevatoren*: "stadig fra en kælder til en fucking penthouse" er én elevatortur, og dørene går op på hvert ord. 53,9 s = 22 takter. Hele omkvæd 1, hele vers 1 og hele omkvæd 2. Vers 2, broen og outroen er ikke med. Opskrift §BW, motor `template/lys/elevator/`. **Mangler: brugerens svar.**
  - Musikvideoen er med i 12 scener, og 21 AI-billeder er steder og ting, aldrig rapperne.
  - I teksten stod der **[?] yahri**. Modellen kunne heller ikke høre det, så kun YAHRI står på skærmen. Ord, man ikke kan høre, digter man ikke. Det er sagt til brugeren.
  - Lodtrækningen gav en isblok. Den blev byttet til elevatoren, fordi linjen er en rejse mellem to steder.

- **2026-12-31 om natten dansk tid (nyeste), lige efter at Uden chauffør var sendt, med et billede af hunden bag rattet:** "istedet for det en hund så lav det så det er en releastisk chafør der sidder der så det ikke ligner ai men gør så godt du kan".
  - **Mennesker og dyr i videoen skal se ægte ud, ikke som AI.** Hunden var et AI-klip (LTX), og det kunne ses. Nu sidder der en chauffør i jakke, kasket og handsker. Sedlen bagefter er fra "Den nye" og ikke fra hunden. **Sendt samme nat. Mangler: brugerens svar.**
  - **Sådan bliver et menneske ægte:** ét foto-ægte AI-billede, en rigtig optagelse bag ruden og bevægelsen lavet af os selv. Aldrig AI-video af et menneske tæt på. Opskriften er `references/ai-video.md` §3c, og koden er `template/lys/chauffoer/ny.py`.
- **2026-12-31 om natten dansk tid (nyeste), mens den nye Hverdagsting blev bygget, med et udsnit af AI-kabinen og et foto af en Mercedes-AMG-kabine:** "KAN DU SE BIL LOGOEDE HER DU SKAL LAVE TIL MERCEDES / LIGESOM HER".
  - **AI finder på mærker.** Rattet i AI-kabinen havde en opdigtet stjerne. Et billede med AI skal altid have det ægte mærke, også når det er lille. Se efter på hvert AI-billede: rat, kølergitter, hjul, flasker, tøj og skilte.
  - **Bedst er et rigtigt foto af den rigtige bil som plade.** Brugerens foto blev gjort til nat, ruderne skåret ud og rattet taget fri, så det kan dreje. AI'en malede kun det, der lå bag rattet (`ai_billede.py` med `ref`). Koden er `template/lys/chauffoer/amg.py`.
- **2026-12-31 om natten dansk tid, med de samme fem videoer igen:** "så nu kan den lave såen noget her efter så gem det til hukommelsen / nu?" og lige efter: **"også lav hverdagsting om også lav den nu"**.
  - **Hverdagsting er lavet om** som *Uden chauffør*: hele hverdagen set fra bagsædet af en Mercedes, der kører sig selv. AI-billeder og AI-video om natten i magenta og guld (lyset fra Oke), og rapperen og de andre fra deres egne musikvideoer i bakspejlet og gennem ruderne. Opskrift §BV, motor `template/lys/chauffoer/`. **Videoen er sendt samme nat** (56,7 s = 26 takter, 25 AI-billeder, 5 AI-klip efter at hunden blev til en chauffør og klip fra musikvideoerne til Safeman og Stjerneskud). **Mangler: brugerens svar.**
  - **AI-billeder** kan nu også laves på maskinen: `stile/ai_billede.py`. Skriv, at ruden, spejlet eller skærmen er *flat solid pure chroma green*, så kan den skæres ud, og en video lægges bag.

- **2026-12-31 lige efter midnat dansk tid (nyeste ønske til reglerne), lige efter Hverdagsting, med fem videoer (Oke, Mocro Maniacs, Udsigt, Frk. Escobar, Top Boy):** "kan du ikke gøre så den også kan generare ai videoer fx her i den her video er der generated videoer med ai add et plugin eller såen så den altid generere videoer hvis den har brug for det … gør så den ikke bruger såën videor men så den bruger også videoer fra musikvideoen hvis sangen har musikvideo ligesom på de her så har han sendt fx et billede af rapperen eller såen også. den har også lavet ai generatede".
  - **Musikvideoen:** `stile/musikvideo.py` finder den og henter 30 sekunder i 1080p. Lodtrækningen spørger selv og siger JA eller nej. Har sangen en, er rapperen altid med. Retter "kun nogle gange" fra 2026-12-23.
  - **AI-video:** `stile/ai_video.py` laver klip på maskinen uden konto. Et plugin er ikke nødvendigt. Alle plugins i kataloget kræver egen konto og credits.
  - **"Såën videor"** er læst som arkivfilmene i Hverdagsting. Det er en tolkning, og den er sagt til brugeren. De bliver aldrig trukket mere, kun brugt, når brugeren siger det.
  - Alt om det: `references/ai-video.md`. **Mangler: brugerens svar.**

- **2026-12-30 (nyeste sang), sent om aftenen dansk tid:** **Shooter Gang – Hverdagsting**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme aften** som *Oplysningsfilmen*: en ægte oplysningsfilm fra 1950'erne om en gangsters hverdag, hvor alt det, der ikke er normalt, får den samme røde mærkat på. 56,7 s, fordi det er 26 hele takter. Hele omkvædet, hele vers 1 og tre fjerdedele af omkvæd 2. Vers 2 er ikke med. At *klip* er seddelbundter og *brumbasse* en humlebi, er min tolkning, og det er sagt til brugeren. Shooter Gang har slørede ansigter i deres egen video, så de er ikke med. Opskrift §BU, motor `template/lys/oplysning/`. **Mangler: brugerens svar.**
- **2026-12-30, om eftermiddagen dansk tid:** **D1MA – I Know**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Løgnedetektoren*: hendes kæreste har sat D1MA i en løgnedetektor, spørgsmålene står på papiret, og sangen er svarene. 54,7 s = 104 slag. Hele omkvædet og de to linjer før. Starten af vers 1 og vers 2 er ikke med. At det er et forhør, er min tolkning, og det er sagt til brugeren. D1MA er maskeret, og det bliver han ved med: kun billeder med maske, bagfra eller som silhuet. Opskrift §BS, motor `template/lys/loegn/`. **Mangler: brugerens svar.**
- **2026-12-30:** **Noah Carter – Vis dit hjerte**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Uroen*: hjertet i et ur hedder uroen, så hele videoen er ét ur med Noah på skiven og viserne DIG og MIG. 54,6 s, fordi det er 33 hele takter. Hele vers 1 og hele omkvædet. Vers 2, broen og sidste omkvæd er ikke med. Opskrift §BR, motor `template/lys/uro/`. **Mangler: brugerens svar.**
- **2026-12-30 om morgenen dansk tid (nyeste ønske til reglerne), lige efter Napoli, med videoen Molo, Benny Jamz – Udsigt:** "Tilføj nu update til watermark, lav det lidt mere nede, også lav det ikke alt stort, bare 'RapFraDK'. Også add så den laver stil fra sang coveret ligesom her. Men det gør den allerede, men se den her video, add også det til hukommelsen."
  - **Vandmærket:** RapFraDK (engelske sange: MusicFrames, efter samme regel), ren halvfed skrift, midt for ved y 1445. Det er præcis dér, det sidder i den video, brugeren sendte. Gælder alt fra nu af, og Napoli er sendt igen med det. **Se en stribe af y 1360-1530 for hele filmen, før du renderer** (`crop=540:170:270:1360`, hvert 20. billede i ét ark): i Napoli ramte mærket fire tekster på den nye plads, og de blev flyttet.
  - **Coveret:** det kan blive hele verdenen som i Udsigt. Set billede for billede, målt og prøvet på Molos cover: `template/lys/cover/README.md`. Lodtrækningen er sat op fra hver 11. til ca. hver 6. video, for i de 14 videoer før var det slet ikke sket. Tallet er Claudes bud og sagt til brugeren. Resten af gangene er coveret stadig kun farver, en ting eller slet ikke med ("ikke hele tiden", 2026-12-23).
- **2026-12-30 om natten dansk tid:** **Maluda – Napoli**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme nat** som *Uden for billedet*: hver linje er en story fra Italien, og så trækker kameraet sig ud af telefonen og viser, hvordan den er lavet derhjemme. 54,5 s, fordi det er 30 hele takter. De sidste to linjer af omkvædet og hele vers 2. Vers 1 er ikke med. At det hele er falsk, og at Napoli også er pizzeriaet på hjørnet, er min tolkning, og det er sagt til brugeren. Opskrift §BQ, motor `template/lys/udenfor/`. **Mangler: brugerens svar.**
- **2026-12-30 lige efter midnat dansk tid:** **Kundo – Shen Mao**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme nat** som *Hotelfacaden*: Shen Mao er et hotel med 6400 vinduer, og hvert vindue er en billedprik, der tænder på ordet. 56,5 s, fordi det er 28 hele takter. Anden halvdel af omkvædet, hele vers 2, broen og sidste omkvæd. Vers 1 er ikke med. At Shen Mao er et hotel, er min tolkning, og det er sagt til brugeren. Opskrift §BP, motor `template/lys/hotel/`. **Mangler: brugerens svar.**
- **2026-12-29 om aftenen:** **Finn Askew – Music All Over Her Body**, med link og tekst først og mp3'en lige efter: **"Make it 55 sec Long"**. **Videoen er lavet og sendt samme aften** som *Ledningen*: ét langt høretelefonkabel hen over hendes jeans, der på ordet strammer sig til det, han synger. 55,7 s, fordi det er 18 hele takter. Vers 1, omkvædet, broen og sidste omkvæd. To takter gentagelse er klippet ud, og vers 2 er ikke med. Engelsk sang, så MUSICFRAMES og LIKE / FOLLOW / COMMENT. Linket var en andens lyric-video, så der er ikke brugt billeder fra den. Opskrift §BO, motor `template/lys/ledning/`. **Mangler: brugerens svar.**
- **2026-12-29:** **Benny Jamz, Kesi – Tjep**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Gul streg*: alt, han har, er et sort-hvidt foto, og alt, han drømmer om, bliver tegnet ovenpå med én gul fedtstift. 55,2 s = 92 slag. Omkvædet to gange, hele Benny Jamz' vers og omkvædet igen. KESIs vers er ikke med. Opskrift §BN, motor `template/lys/fedtstift/`. **Mangler: brugerens svar.**
- **2026-12-28:** **TopGunn – Kongens Have**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Plænen*: hele videoen er plænen i parken set lige oppefra, hvor alt, de to nåede, står som aftryk i græsset, og hendes aftryk mangler. 55,4 s, fordi det er 24 hele takter, og omkvædet kommer igen præcis dér. Hele vers 2, "min mor"-stykket og omkvæd 2. Vers 1 er ikke med. Opskrift §BM, motor `template/lys/graes/`. **Mangler: brugerens svar.**
- **2026-12-27:** **Shooter Gang – Stjerneskud**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Batteriet*: et nytårsbatteri med 32 skud, ét pr. takt, hvor hvert skud lyser linjen op i mørket. 54,1 s, fordi det er 32 hele takter, og omkvædet kommer igen præcis dér. Første omkvæd og hele vers 2. Vers 1 og Bellys vers er ikke med. Opskrift §BL, motor `template/lys/fyr/`. **Mangler: brugerens svar.**
- **2026-12-26 om aftenen:** **Artigeardit, KESI – Er her**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Klippet ud*: hun har klippet alle de andre ud af sine billeder, og i hullet er han. 55,2 s = hele vers 1 og de første fire linjer af omkvædet. KESIs vers er ikke med, men han er i tre af billederne. Opskrift §BK, motor `template/lys/klippet/`. **Mangler: brugerens svar.**
- **2026-12-26:** **ZK – Solskin**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Vejrudsigten*: ZK er vejrvært foran hele København med rigtige huse, og alle venter på solskin. 56,5 s, fordi det er 24 hele takter. Første 8 takter af vers 1 og hele vers 2 er ikke med. Opskrift §BJ, motor `template/lys/vejr/`. **Mangler: brugerens svar.**
- **2026-12-26:** **Kesi – Ekstra**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Ekstratoget*: ét kamera langs et nattog uden klip, hvor hvert vindue er et rigtigt filmklip. 53,3 s, fordi sangen selv gentager sig præcis dér. Anden halvdel af omkvædet og hele vers 1. Opskrift §BI, motor `template/lys/tog/`. **Mangler: brugerens svar.**
- **2026-12-25 om aftenen:** **Emil Stabil – Boom Boom Boom**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Guldfiskeposen*: en guldfisk i en pose vand, vundet i Tivoli. Posen er hjertet og slår på hvert *boom*. 54,4 s. Opskrift §BH, motor `template/lys/pose/`. Anden halvdel af omkvædet og gentagelserne efter vers 2 er ikke med. **Mangler: brugerens svar.**
- **2026-12-25 om eftermiddagen:** **Tobias Rahim, Andreas Odbjerg – Stor Mand**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Uendeligt zoom*: kameraet trækker sig ud hele vejen, og hvert billede viser sig at være en lille ting i det næste, til det hele sidder på én stor mand over Aarhus. Alt er trykt i blå kuglepen og gul, farverne fra musikvideoen. 55,9 s. Opskrift §BG, motor `template/lys/zoom/`. Vers 2 er ikke med. **Mangler: brugerens svar.**
- **2026-12-25 om eftermiddagen:** **Benny Jamz – Pilot**, med mp3, link og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Pilotbriller*: alt er sløret i røg, og kun gennem en pilotbrille i guld er verden skarp. 55,2 s. Opskrift §BF, motor `template/lys/briller/`. Omkvædets allerførste linje og vers 2 er ikke med. **Mangler: brugerens svar.**
- **2026-12-25 om eftermiddagen:** **Willev – Undervuderet**, med mp3 og tekst: **"Lav den 55 sec lang"**. **Videoen er lavet og sendt samme dag** som *Pauseskærmen*: en undervurderet film på DVD, hvor afspilleren gør, hvad linjen siger, og DVD-logoet hopper, til det rammer hjørnet. 54,6 s. Opskrift §BE, motor `template/lys/dvd/`. Vers 2 er ikke med. **Mangler: brugerens svar.**
- **2026-12-25 formiddag:** **D-Block Europe, Central Cee – Overseas**, med mp3, link og tekst: **"Make it 55 sec Long"**. **Videoen er lavet og sendt samme dag** som *23 Kilo*: én kuffert på check-in-vægten, hvor alt i sangen bliver pakket ned, og tallet rammer 23.0. 56,5 s, fordi det er hele 16 takter. Vandmærke MUSICFRAMES og LIKE / FOLLOW / COMMENT, for sangen er engelsk. N-ordet er skrevet N****, og FACE og ARSE er skrevet med stjerner. Opskrift §BD, motor `template/lys/kuffert/`. **Mangler: brugerens svar.**
- **2026-12-25 formiddag:** ny sang: **Volkan – Bimmer Eller Benza, 55 sekunder** ("Lav den 55 sec lang"). Link og tekst kom først, mp3'en lige efter. **Videoen er lavet og sendt samme dag** som *Indlæser*: en bilannonce på en skærm i ægte pixels, hvor billedet loader hele sangen. Kode og ordtider: `bimmer-eller-benza/` på `claude/amazing-lovelace-yb44kt`, opskrift §BC. **Mangler: brugerens svar.**
  - Mangler mp3'en i en bestilling, så sig det med det samme, og lav idé, udseende, motor og prøvebilleder imens. Så er der kun ordtider og scener tilbage, når den kommer.
- **2026-12-25, kl. 01.06 dansk tid (nyeste, da de 16 klip var ved at være færdige):** "gem alt. men husk lav en ny stil og ny ide for hver ny edit".
  - **Hver ny edit får en stil og en idé, der aldrig er brugt.** `vaelg_stil.py` trækker ikke gamle stile mere (chancen er 0), og materialer fra de korte klip tæller som brugt. Er en pulje ved at være tom, siger scriptet det, og så skrives der nye ind.
  - Gamle stile, også de 16, kommer kun igen, når brugeren siger navnet, nummeret eller referencen.
- **2026-12-25, lige efter midnat dansk tid (svar på de tre videoer Lamin, Node og Branco):** "du skal lave alle de 16 ikke kun 3 også gem dem ned alle sammen så den har det [i] hukommelsen også laver den en ny ide og ny stil for hver edit men først lav lige alle de 16".
  - **Alle 16 er lavet og sendt** natten til 25-12, hver præcis i referencens stil. Oversigten er `references/de-16.md`, arket er `stile/de-16.jpg`, og koden er `template/lys/de16/`. **Mangler: brugerens svar på, hvilke de kan lide.**
  - Kort efter: **"også lav kun såen 10 sec klip af alle de 16"**: ét klip på cirka 10 sekunder pr. reference, ikke hele videoer.
  - **Alle 16 gemmes** med motor, mål, opskrift og preview, så de kan hentes frem ved navn.
  - **Fra nu af: ny idé og ny stil til hver edit** (de 16 er lavet, så reglen gælder igen). De 16 bruges kun igen, når brugeren siger navnet, nummeret eller referencen, og så med en ny idé fra den nye sang.
- **2026-12-24, kl. 23.01 dansk tid (svar på klippet med nummer 7-12):** "NEJ LAV PRÆCIS SÅEN I DEN STIL SOM VIDEOERNE OGSÅ LAV IGEN", og lige efter: "Gem alt ned".
  - **Nummer 7-12 ramte ikke.** Brugeren vil have videoer, der ligner de 16 referencer *selv*, og ikke nye idéer "i samme ånd". Når brugeren siger "som de her videoer", så tag udseendet direkte fra en bestemt reference (samme slags billede, lys, farver, skrift, placering, tempo og overgange), og læg de to ved siden af hinanden, før resten bygges.
  - Sangen, teksten, billederne af rapperen og vandmærket er stadig brugerens egne. Afsenderens navn og logo fra referencen kommer aldrig med.
  - **Svaret, sendt samme aften: tre hele videoer, hver bygget direkte efter én af de 16:** Lamin – 100 % efter Gadepenge (projektoren), Node – Pull Up efter Top Boy (revet fotokopi) og Branco – Ingen introduktion efter Holy Moly (lysbordet med lup). Koden ligger i `template/lys/projektor/`, `fotokopi/` og `lysbord/`, opskriften er §AZ. **Mangler: brugerens svar.**
  - **Gem alt med det samme**: ønsker, kode, ark og færdige ting bliver skrevet ned og pushet undervejs og ikke først til sidst.
- **2026-12-24, kl. 18.46 dansk tid (de samme 16 videoer igen, uden en sang):** "Kan du lave sådan nogen her som alle de her videoer."
  - Alle 16 er de samme som sæt X og Y (set igennem igen, 24 billeder pr. video). Brugeren vil altså stadig have flere stile af den slags: rigtige ting, rigtigt lys og én idé fra sangen.
  - **Svaret, sendt samme aften: seks stile mere i ét klip på 36 sekunder**, på seks af brugerens egne sange, der ikke var med sidst: 7 Fotoautomaten (Branco), 8 Overheaden (Gigis), 9 Vaskemærket (Lamin), 10 Forstærkeren (Node), 11 Skrivemaskinen (Will), 12 Dråbebrevet (Zira). Koden er `template/lys/eksempel2/`, arket er `stile/seks-stile-7-12.jpg`, opskriften §AY.
  - **Rene numre fra 1 til 12 er nu de tolv stile.** De 12 idéer hedder "idé 1" til "idé 12", og de flade "flad stil 1" til 8.
  - **Mangler: en sang og brugerens svar på, hvilke numre de kan lide.** Kommer referencer uden en sang, så lav prøver på de sange, der ligger i repoet, og bed om en sang bagefter. Vent ikke på den.
- **2026-12-24, kl. 09.48 dansk tid (de samme 16 videoer som sæt X):** "Ja, du må godt gemme det, men det er ikke den rigtige stil … det er ikke det samme, det ligner ikke det samme, fordi nogle gange er det lidt 3D-agtigt, og nogle gange er det lidt Blender-ting … men ikke hele videoen, kun én ting på en af videoerne. Men på de andre videoer, jeg ved ikke, hvordan de bliver lavet, men du skal lave sådan nogle i den stil. Du kan se fx musikvideoer af rapperen eller billeder af rapperen … og så skal du lave sådan nogle nye stile for hver ny video og ny idé for hver ny video."
  - **Nej til de 12 flade idéer** (og dermed også til de otte flade stilarter som standard). Fejlen var min: jeg læste "du laver bare 3D hele tiden" som "hold det fladt", og så forsvandt lys, skygger, korn, rigtige materialer og rapperens foto. Det er netop dét, stilen er lavet af.
  - **Sådan er de 16 lavet, billede for billede:** rapperen er et rigtigt foto eller klip i 9 af 16 (Carmon 47, For Livet, Gadepenge, Ukronede Konger, Top Boy, Knokler hårdt, Muren, Holy Moly, Blændet af Penge). Rigtigt lys og rigtige ting bærer Jalousi, To telefoner, Blændet af Penge og Højhuset. Kun to er flade (Branco Cypher og 2 Steppers), og selv de har korn, lyskegler og skygger. Én har Blender-ting (Frk. Escobar: tændstikken og hovedet), og én er 3D hele vejen (Never Sober).
  - **Svaret, sendt kl. 13 samme dag: seks nye stile i ét klip på 36 sekunder**, på brugerens egne sange og med rigtig tekst og lyd: 1 Mørkekammeret (Jesu Blod), 2 Køleskabet (Kold Sport), 3 TV-muren (Chat Freestyle), 4 Vandpytten (Moonlight), 5 Sandet (Rica), 6 Søgelyset (Mand over bord). Alt er rigtige fotos, materialer og mærker under rigtigt lys, og tre af dem har én Blender-ting (dåserne, fjernsynene, redningskransen). Motoren er `template/lys/`, arket er `stile/seks-nye-stile.jpg`, og `--brug "nummer 3"` henter dem.
  - **Mangler: brugerens svar på, hvilke numre de kan lide.** Skriv det her med dato, når det kommer. Indtil da er de seks det bedste bud på stilen.
  - **Ja:** regler, hukommelse, skills og den automatiske påmindelse må ligge på repoets standardgren, så alle konti starter med dem (svar på mit spørgsmål kl. 09.45). Andre ting er ikke med i det ja.
- **2026-12-24, kl. 09.04 dansk tid (16 referencer, sæt X):** "Så for hver ny edit, så laver du en ny stil og ny idé ligesom de her videoer i går, sådan nogle her: helt nye idéer og ny stil."
  - Alle 16 er gengangere (sendt to til seks gange). Svaret er altså ikke at beskrive dem igen, men at få vores videoer til at ligne dem mere.
  - Lagt side om side med vores 14 seneste: **9 af vores er bygget ens** (ét sted eller én flade, hvor hvert ord bliver til en ting), 4 er fortællinger og 1 er en billedserie. De 16 er bygget på ti forskellige måder. Derfor føles vores ens, også når farver og materiale er nye. Og skriften er ren og stor i 13 af de 16, men kun i ca. 6 af vores 14.
  - Derfor trækker `vaelg_stil.py` nu også **form** og **skrift**, og `--gem` skal have formen med til sidst. `--ide "ting sted greb"` siger, om idéen ligner noget, vi har lavet.
  - **62 idéer til rigtige titler** ligger i `stile/ideer.json`, og de 12 bedste er tegnet, i `template/ide/`. Brugeren har fået dem som ark med nummer (`stile/12-nye-ideer.jpg`) og som klip i bevægelse (24 s, `template/ide/klip12.py`). Kommer sangen, så ret idéen til, når teksten er læst: de er lavet ud fra titlen alene.
  - Navnene på kunstnerne blev slået op bagefter, og 4 af 12 manglede en rapper. Slå dem altid op (Deezer: `api.deezer.com/track/ID`, feltet `contributors`), før et navn står på skærmen.
- **2026-12-24, kl. 08.02 dansk tid:** "Men gem 3D-stilen, så hvis jeg vil bruge den, så er den gemt i skillet og i hukommelsen, så skal jeg bare sige, jeg vil bruge den … du skal bare gemme 3D-skills og alle skills."
  - Alle 11 3D-stile ligger i skillet `3d-lyric-stil` med kode, opsætning, render-tid og fælder: Neonlys-film, Vaskekælderen, Andedammen, Bordet sejler, Piñataen, Gips & Guld, Modellervoks, 3D-gården, Skakbrættet, Ægte 3D-gade og Fuld Tank. Alle er bygget igen fra de gemte filer og sammenlignet med den færdige film.
  - Alle stile (122 lige nu) står i `stile/kartotek.json`. **Siger brugeren et navn eller en beskrivelse** ("brug 3D", "brug Piñataen", "den med ænderne"): `python3 stile/vaelg_stil.py --brug "NAVN"`. Samme stil, men altid en ny idé fra den nye sang.
  - Koden til 33 stile fra andre grene og fra den anden konto er hentet ind i `stile/arkiv/`, og de stil-skills, der kun lå på kontoen, ligger nu i `.claude/skills/`.
- **2026-12-24, kl. 07.59 dansk tid (15 referencer og 1 billede, sæt W):** "Du skal huske altid at lave en ny stil og ny idé for hver edit. Jeg føler lige nu, du laver bare 3D hele tiden … du skal lave sådan forskellige type nye idéer og stil ligesom de her."
  - Brugeren havde ret: 5 af de 10 seneste videoer *så* 3D ud (Neonlys-film, Vaskekælderen, Andedammen, Bordet sejler, Piñataen), og de to sidste kom lige efter hinanden. Fejlen var, at reglen talte teknikken ("bygget af udklip, altså ikke 3D") og ikke det, man ser.
  - Målt mod de 15 referencer har vores seneste videoer kun halvt så meget ro i billedet (0,22 mod 0,42), dobbelt så meget farve (0,175 mod 0,093) og flere detaljer (0,103 mod 0,075).
  - (Rettet kl. 09.48: hele 3D-film er stadig kun på ordre, men lys, skygger og én Blender-ting hører til stilen.) Derfor: lodtrækningen går nu efter udseendet, hele 3D-film bliver aldrig trukket, samme udseende kommer ikke igen i de næste to videoer, og tre prøvebilleder skal igennem `stile/look_tjek.py`, før resten bygges. (Erstatter "hele videoer i 3D ca. hver 20. video".)
  - Brugeren har fået et klip på 20 sekunder med **otte flade stilarter** på Rica: Blækfilm, Dørspion, Kæmpeprikker, Én farve, Afgangstavle, Telenovela, Fotokopi og Kontaktark. Motoren er `template/look/`. Siger brugeren et navn eller "flad stil 3", så brug `--brug`. (Kl. 09.48 kom svaret på det flade: "det er ikke den rigtige stil".)
- **2026-12-23, kl. 21.32 dansk tid (16 billeder af ægte ting):** "Gør, så [du] altid bruger rigtige mærker/logoer, Mercedes og alle de der, BMW og alle de andre ting … dansk penge, dansk automat, Danske Bank … rigtige logoer … også Mercedes-logo på bilen. Det skal være branded mærker på alle ting, og find billeder af rapperen, og det må også være 3D og forskellig stil, og hvis han siger Nørrebro, så skal det være sådan."
  - Derfor er der nu et bibliotek med 242 ægte logoer, som kan laves i alle materialer og drejes i 3D (`maerker.py`, `stile/logo.py`), logoer på selve bilerne, en Danske Bank-automat, butiksskilte med de rigtige logoer, bus 5C og S-togsskilt til Nørrebro, telefonskærme og hævekort.
  - Brugerens billeder er klippet ud og gjort levende: Mercedes, BMW, Rolex med rigtige visere, Nokia 3310 med egen tekst, iPhone, mønter, girokort, maske, sedler. (Erstatter "tegn ikke rigtige logoer" fra de ældre skills.)
  - `stile/rapper.py` finder selv billeder af rapperen. (Erstatter "bed brugeren sende et foto", som nu kun er nødvendigt, når intet passer.)
  - 3D på enkelte ting er i orden i alle stile. Hele videoer i 3D kun, når brugeren siger det (24-12).
- **2026-12-23, kl. 19.23 dansk tid (16 referencer, sæt V):**
  - "Du skal ikke hele tiden bruge coveret til at lave en stil med det … det skal du kun gøre nogle få gange." Andre gange kun farverne, eller et billede af coveret i videoen. Lodtrækningen trækker rollen (erstatter "er det et cover, skal stilen laves ud fra coveret" fra kl. 17.33).
  - "Prop alt, du lærer, i det der skill lyrik-videos-dk, og gør, så jeg ikke skal bruge kommando, men så den altid bruger det skill, så den gemmer alt i skillet." Derfor ligger hukommelse, stil-liste, idébank og byggeklodser nu i skillet, og en lille hook (`.claude/hooks/brug_skillet.py`) minder om det, når en sang bliver sendt.
  - "Behold som du gør nu, men tilføj noget mere": papirklip, realistisk, træ, glasruden med en rigtig hånd, YouTube-siden, Nørrebro når det siges, masken der rulles op, Mercedes i videoens stil, danske penge der ligner 3D, Lidl- og Netto-skilte.
- **2026-12-23, kl. 17.33 dansk tid:** "Kig altid på det link, jeg sender dig med YouTube." Er det en normal YouTube-video (musikvideo), må billeder fra den bruges, men kun nogle gange. Værktøj: `stile/link.py`.
- **2026-12-23, kl. 17.29 dansk tid (16 referencer, sæt U):** "Behold som du gør nu, men tilføj noget mere": rapperen fra musikvideoer eller billeder, skiltet op når butikken nævnes (Lidl, Netto), rigtige danske penge der ligner 3D, gaden når Nørrebro nævnes, Mercedes i videoens stil, en rigtig hånd der tørrer ruden, masken der rulles op. Hele tiden nye stile: papirklip, realistisk, træ, glas.
- **2026-12-23, kl. 10.29 og 10.43 dansk tid (sagt to gange med 30 referencevideoer):** "Du skulle ikke lave 3D hele tiden, du skal lave en ny og god og kreativ idé for hver gang" og "Kun nogen få gange at 3D skal være der". To videoer i træk (Neonlys-film og Vaskekælderen) blev opfattet som 3D, selv om den ene var "ægte ting". Derfor bygges "ting" og "sted" af fotos, tryk, udklip eller tegning, og hele 3D-film kommer ikke af sig selv. Tjeklisten over det, referencerne har til fælles, står sidst i `reference-katalog.md`.
- **2026-12-23 (vigtigst, sagt tredje gang med de samme referencer):** "Lav en ny idé for hver edit … nogle gange bruger den musikvideoer fra rapperen eller billeder eller realistiske billeder af ting og så helt nye idéer." Det er IDÉEN, der skal være ny, ikke kun tegnestilen. Referencernes opskrift:
  1. Én fysisk ting eller ét sted fra titlen bærer hele videoen (persienner, projektor, benzinstander, dugget spejl, lysbord, to telefoner på et bord, en mur).
  2. Rapperens foto eller musikvideo er med i ca. 8 af 13, realistiske ting i ca. 5 af 13, og tegnet i ca. 4 af 13. Aldrig det samme to gange i træk.
  3. Lille linje og ét kæmpe nøgleord i smal, fed skrift i øverste tredjedel. Sort eller creme og ÉN accentfarve. Ordene kommer ét ad gangen, og det kommende ord står svagt.
  4. Teksten bliver også skrevet på tingene i scenen (display, mærkat, dug, skilt).
  5. Outroen foregår i samme verden (skilte på pinde, lysbordet, bonen).
- **2026-12-23:** Stilen trækkes tilfældigt (fra 25-12 altid en ny, aldrig en gammel). 3D kun, når brugeren siger det (24-12, se øverst). (Erstatter "2,5D/3D altid" fra 12-09.)
- **2026-12-23, rettet 2026-12-30:** Vandmærke: RapFraDK til danske sange, MusicFrames til engelske, ikke alt med stort, ved y 1445.
- **2026-12-23:** Altid loop i billede og lyd ("AND REMEMBER MAKING IT LOOP"). Outro på engelsk, når sangen er engelsk.
- **2026-12-21:** Gambling-ord censureres på skærmen (L*TTO), fordi TikTok fjerner dem. Rapperen (foto/musikvideo) kun i nogle edits. Ikke samme medie to gange i træk.
- **2026-12-20:** Ægte ting frem for symboler: sedler, regninger, butikslogoer og produkter skal ligne de rigtige.
- **2026-12-18:** Våben, piller og lignende vises bogstaveligt, når teksten siger det: stiliseret, intet blod på mennesker, aldrig i hånden på en rigtig kunstner. (Erstatter "tegnes aldrig" i de ældre skills; 12-10: "alkohol, stoffer og våben må gerne vises".)
- **2026-12-16:** En NOTE i starten: sort, afrundet label med hvid fed tekst (y ≈ 0,645 af højden), toner ind 0,2–0,6 s og ud 3,6–4,1 s. Fx "POV: …" eller "<kunstner>s mest undervurderede sang?". På sangens sprog.
- **2026-12-10:** Ingen SFX, kun sangen. Produkter i teksten (Capri-Sun …) skal kunne genkendes som DET produkt og animeres på ordet.
- **2026-12-09:** Scenen fylder hele skærmen, aldrig et lille billede i en ramme. Mange forskellige overgange, meget kamera, og det hele i takt med musikken. Aldrig samme overgang to gange i træk; dyk gerne IND i en ting til næste scene.
- **Rapperen som karakter:** søg "<navn> rapper", så det er den rigtige. Gør ham til en figur i stilens medie. Eget univers og egen figur, ikke referencens foto klistret ind.
- **Arbejdsform:** kør hele vejen uden at spørge undervejs. "Continental", "Co" og "Continue" betyder fortsæt. Kort og konkret på dansk.
- **Længde:** brugeren skriver fx "55 sec". Kan hele teksten ikke være der, så vælg det stærkeste udsnit, sig hvilket, og hvad der er udeladt.
- **Klokkeslæt:** giv dansk tid, regn 30 minutter til sidste kontrol, og send en hel video, så snart den findes.

## Det virker (genbrug)

- **Find sangens modsætning, og giv den én fysisk ting.** I Come my Way (§BB) er *älskad/hatad* de to poler på en magnet. Så kom resten af sig selv: to ens poler er *ingen besties*, tre magneter mere er *fordobling*, og hesten løber efter magneten. Led efter ordpar som elsket/hadet, op/ned, varm/kold, før du leder efter en ting.
- **Lad teksten røre ved verden.** Hvert ord skubber spånerne væk, når det lander. Det gør teksten læselig og ser samtidig ud, som om ordet selv er en magnet. Prøv det samme i sand, blade, vand og støv.
- **De samme 170.000 spåner hele filmen, og elleve slags flyvetur.** Så er hvert skift en forvandling og ikke et klip. Motoren er `template/lys/magnet/`.
- **Regn kun de billeder om, der er ændret, og sæt dem ind i de færdige bidder.** 157 af 1.654 billeder i stedet for 13 hele bidder.
- **Skal det ligne en reference, så mål den og læg dem oven på hinanden.** Fire fulde billeder, et tæt ark af én overgang, mål i px, og så ét prøvebillede *lige under* referencens. Alle tre motorer ramte i første eller andet forsøg på den måde (§AZ). De 12 stile "i samme ånd" ramte ikke.
- **Mange rigtige billeder af rapperen er halvdelen af stilen.** `stile/soeg_video.py` finder hans egne videoer, og `stile/hent_yt.py` henter cover og tre billeder i 1280x720 fra hver. 8-10 videoer giver 25-40 billeder. Tjek på et ark, at det er ham, og drop billeder med våben, stoffer og fremmede.
- **Et stillbillede kan leve som film:** klip personen fri, og lad ham vokse lidt mere end baggrunden (`Foto` i `template/lys/lysbord/lysbord.py`).
- **Rigtige fotos af ting på fire sekunder:** `stile/soeg_foto.py` (StockSnap og Burst, frie). Openverse svarer tit 429 herfra.
- **Ord med to betydninger bærer hele scener:** "skud" er fotos på en filmstrimmel, "glemmer" er en forglemmigej, og "ku' ikk' finde mig selv" er luppen, der leder og lander på ham i det første billede.

- **Lad tingen i scenen reagere på sangens rigtige lyd.** Viserne i Forstærkeren (§AY) er sangens egen styrke, målt billede for billede (`kurve()` i `template/lys/eksempel2/faelles2.py`). Det føles levende uden en eneste ekstra animation, og det kan bruges til lys, flammer, vand og højttalere.
- **Find apparatet, der gør det, linjen siger:** skrug op = volumenknap, sætter sig fast = typearme i en klump, 02 bliver til 10 = lærerens tusch, skud = blitz, 100 % = vaskemærket, græde en sø = dråber på et brev. Et apparat har sine egne bevægelser, så scenen animerer næsten sig selv.
- **Lad overgangen være det, de to scener har til fælles:** blitzen bliver til projektorens firkant, og for meget strøm på forstærkeren brænder ud til hvidt papir.
- **Kør prøvebilleder med fire processer** (`eksempel2/still.py`). Fire billeder tager 3-6 sekunder i stedet for 15, og hele klippet som ark tager 25 sekunder. Så bliver der rettet flere ting.

- **Én streng regel for hele filmen er stærkere end 20 gode ting.** I Hajde (§AW) må der kun være skygger på en væg og én rigtig ting ad gangen. Så hænger 21 scener sammen som ét sted, teksten står helt rent, og hver ny skygge er en lille gåde, man når at gætte.
- **Lad lyset fortælle, hvor vi er.** Vindue, persienne, flyvinduer, kirkerude, tremmer, vand og discokugle er alt sammen den samme væg med et nyt hul, solen skinner igennem. Det er meget hurtigere at bygge end 21 steder, og det ligner ægte optagelser.
- **Skygger kan spille det, en rigtig rapper ikke må laves om til.** Hænder og profiler er ingen bestemt person. De kan holde i hånd, blive brændt, få ring på og kysse. Rapperne er med som et billede ved siden af (print med tape, lysbillede i ruden).
- **Overgangen må være vejret eller en hånd:** en sky, en dør, et palmeblad, en persienne eller en hånd, der fejer forbi. 20 af dem ligger klar i `template/lys/skygge/tingene.py` (`gaa`).
- **Tag titlen eller første linje helt bogstaveligt som filmens hovedperson.** "Tag min hånd" gjorde hånden til hovedpersonen, og så gav hver linje sin egen håndbevægelse. Lodtrækningen gav egentlig "bevismateriale" (politifotos), men den kunne ikke bære en kærlighedssang, og det må man gerne afvige fra, når grunden bliver skrevet ned.
- **Flyt koden ind i skillet, og sammenlign med den færdige film** (44 billeder, ens på nær to usynlige gråtoner). Så ved den næste konto, at den virker.
- **Lyset er halvdelen af idéen.** Alle seks nye stile (§AV) kan kendes på lyset alene: rødt mørkekammer, koldt køleskab, skærme, måne, lav sol, lyskegle. Vælg lampen samtidig med stedet, og lad den gøre noget på nøgleordet (tænde, slukke, flytte sig, blive hvid).
- **Tag et ord med to betydninger, og lad tingen vende det:** *ringer* giver ringe i vandet, *vrangen* vender negativet, *holdsport* er dåser som et holdfoto, *drukne mine sorger* er ordet, der synker. Man forstår det uden lyd.
- **Rapperen virker bedst som en ting i scenen:** et foto i fremkalderen, en polaroid i sandet, syv fjernsyn. Så er det hans rigtige ansigt, og der er ikke lavet om på noget.
- **Overgangen er scenens eget lys:** lampen slukkes, fjernsynet klapper sammen, søgelyset rammer linsen. Så hører klippet til historien, også når de to scener er helt forskellige.
- **Én Blender-ting koster kun få billeder.** Fjernsynene er ét stillbillede og ét lag lys pr. skærm, køleskabet er fire stillbilleder, og kransen er 63 små billeder. Resten er fotos og numpy, og klippet på 36 sekunder renderede på under 20 minutter.
- **Lav seks små prøver i stedet for én stor**, når stilen er i tvivl. Brugeren kan pege på et nummer, og hver prøve er en rigtig scene med rigtig tekst og lyd.
- **Find noget, der skal gå i stykker på slaget.** I Piñataen (§AU) hænger alt fra sangen i en snor, og hvert trommeslag rammer det. Man venter på det næste slag, så man bliver hængende. Motoren `template/ting/pinata/` gør enhver tegning, ethvert ord og ethvert logo til en piñata.
- **Slut filmen dér, hvor den begyndte, ved at køre ind i tingen.** Piñataen begynder indefra, og til sidst kører vi ind i hullet i et hjerte. Loopet er en del af idéen og ikke en teknisk detalje.
- **Byg stedet som ét panorama, og render det kun én gang.** Gårdspladsen er lavet i Blender i tre slags lys (10-15 minutter pr. styk) og slås op pr. billede på 0,1 sekund. Den fylder 1,4 MB pr. lys i repoet (`rica/gaard/pak.py`). Så får man et rigtigt rum med dag, solnedgang og aften, uden at filmen bliver en 3D-video.
- **Skift lyset med sangens dele:** dag i vers 1, solnedgang i omkvædet, aften i vers 2. Man mærker, at der sker noget nyt, selv om stedet er det samme.
- **Er rapperne tre, så giv dem hver sit bogstavspil i omkvædet.** Gilli, Kesi og Sivas kommer som papirklip på hvert sit flag, og titlen bliver slået i stykker ved siden af dem. De bliver aldrig selv ramt.
- **Se alle ord med Æ, Ø og Å i fuld størrelse før renderen.** Bollen over Å blev skåret af på flagene, og det kunne ikke ses på et lille kontaktark.
- **Mål, hvor længe hvert ord står frit, med et script** (`rica/kode/ordtjek.py`), og flyt klippet 0,05-0,1 s, hvor det er for kort. Det er hurtigere end at lede med øjnene.
- **Prøv projektmappen, før den bliver gemt:** byg 8 billeder fra repoets kode, og sammenlign med originalen. Så ved vi, at en anden konto kan bygge videre.
- **Fotografér tingen én gang i seks lys, så er den 2D bagefter.** Hver ting bliver taget lige oppefra med lys fra oven, fra fire sider og fra himlen. Så kan den ligge hvor som helst på et bord, dreje, svæve og få rigtig glans og skygge fra en lampe, der svinger, for 0,02 sekunder pr. billede (`template/ting/oppefra.py`, 46 ting klar, §AT). Det ligner et foto, og det føles ikke som en 3D-video.
- **Lad ordene ligge der på forhånd.** I Bordet sejler er teksten skåret i træet, før den bliver sunget, og bliver så fyldt med øl, vin eller sne. Man kan se, at der kommer noget, og det rammer præcist.
- **Lad farten komme fra det, der sker:** lampen svinger i takt, bordet krænger, og tingene skrider. Så lever billedet hele tiden, også når kameraet er roligt.
- **Bogstaver på vand skal være næsten massive** (kun kanten bobler), og vandet omkring dem skal være mørkere. Skum med huller kan ikke læses.
- **Mål ordets bredde, før det bliver skrevet på papir eller sat i en række** (`bred()`), ellers falder de sidste bogstaver af.
- **Lav en lille fil, der tegner fire billeder hen over hvert klip** (`klip.py`), og se dem alle før renderen. Den fandt to klip, hvor det dækkende ikke dækkede hele billedet, og to steder med samme overgang i træk.
- **Se også de færdige bidder billede for billede hen over hvert klip, mens resten renderer** (`mand-over-bord/kode/kig.py`). Det fandt ord, der aldrig nåede at stå frit, og en overgang, der hoppede. Ret, og render kun de berørte bidder om.
- **Kør `mand-over-bord/kode/sort.py` på de færdige bidder:** den finder sorte hjørner i overgange, som er så korte, at de ikke ses på et kontaktark.
- **Hvert sunget ord skal stå frit i mindst 0,3 s.** Tjek det i bevægelse: en hånd, et stempel eller en overgang dækker det let.
- **Sangens musikvideo kan hentes uden YouTube** (2026-12-31): Apples smagsprøve er 30 sekunder i op til 1080p, gratis og uden login (`stile/musikvideo.py`). Klip i mørke videoer findes kun, når hvert billede først løftes til samme lysstyrke: i Shooter Gang – TG Bando fandt den gamle måde 8 klip og den nye 19.
- **AI-video kan laves her på maskinen** (2026-12-31): LTX-Video 2B, knap 3 minutter for 1,9 s i 1080x1920 (`stile/ai_video.py`). Biler, gader, blokke og et rigtigt gadefoto, der bliver levende, er rigtig godt. Mennesker, skrift, logoer og flade produktfotos er dårligt.
- **Gammel film kun på ordre** (brugeren 2026-12-31). Sådan hentes den, hvis brugeren beder om det:
- **Rigtig gammel film kan hentes i sekunder.** Internet Archive (Prelinger) er offentlig ejendom, kræver ingen nøgle, og `ffmpeg -ss … -i https://archive.org/download/ID/FIL -t 3` henter kun de sekunder, der skal bruges. Søg efter det, ordet betyder, og giv alle klip samme farver (`duo()` i `moonlight/kode/grund.py`). Det er det nærmeste, vi kommer en rigtig musikvideo, når rapperens egen ikke kan hentes.
- **Lad titlens ting læse teksten op.** Månen er karaoke-bolden og hopper fra ord til ord (`bold.py`, §AR). Så er synkroniseringen selve idéen.
- **Prøv altid hentningen i en tom mappe, og sammenlign med originalen billede for billede.** I Moonlight var fire klip forskudt 1–3 billeder, fordi de var klippet ud med `-c copy`.
- **Er coveret en tegning, så lær dens streg og lad figuren leve.** Er coveret kun 720 px, kan det ikke skæres ud, men stilen kan bygges op i kode: hver form er en højdeprofil med lys fra én lampe og korte blyantsstreger på langs (`blyant.py` og skelettet i `figur.py`, §AS, `moonlight-cover/kode/`). Det rigtige cover vises så som en ting i filmen (forsiden på "Måneposten"), på det ord, der handler om det.
- **Lad coverets grafik være tekstens ramme.** De to halvmåner om titlen blev parenteser, der åbner sig om hvert ord og lukker til en måne imellem linjerne. Så er selv teksten coveret.
- **En figur, der kan skilles ad, kan spille hver linje bogstaveligt** (hovedet under armen, brystet der åbnes, armen der bliver hængende i hendes hånd). Det gav 32 forskellige scener uden at gentage noget.
- **Hvert ord skal kunne ses i ca. 0,3 s** (det korteste, vi har målt og godkendt, er 0,27 s)**.** Mål det med et lille tjek (`tekst.synlig()`), ellers forsvinder sidste ord på hurtige linjer. Slå korte linjer sammen, og lad den gamle linje glide op og tone ud, mens den nye skrives. Gør scenen mørkere lige bag ordene.
- **Er linket et cover, så skær coveret i levende dele.** iTunes giver det i 3000 px (`https://itunes.apple.com/search?term=…&country=dk&entity=song`, og skift `100x100bb` i `artworkUrl100` ud med `3000x3000bb`). Klip personen, armen og planten ud, mal rummet rent bagved, og tegn resten i samme streg. Så kender man coveret igen på første billede, og alt nyt hører til (Den røde tråd, §AQ, `jesu-blod/kode/`).
- **Tegn i farvekode, og giv farver til sidst.** Rød kanal = streg, grøn = accentfarve, sort = grund. Ét filter til sidst laver coverets farver, trykkant og papirkorn. Udklip og nye tegninger smelter sammen, og en scene kan vendes til negativ med ét tal.
- **Én farve med én betydning** (kun vin er rød) gør 25 forskellige scener til én film. Lad farven løbe fra scene til scene, også op i bogstaverne.
- **Læg vittigheden på tingene, ikke i undertitlen:** fejlbesked på skærmen, skilt på døbefonten, vaskemærke i sjælen, tavlen "Dage uden rødvin". Man kan se videoen igen og finde nyt.
- **Vælg udsnittets start, så slaget falder på et helt antal billeder** (120 BPM = hvert 15. billede). Så rammer alle landinger præcist, og loopet passer på sekundet.
- **Lad titlens ord være selve handlingen.** *Blæst* er også vind: en løvblæser blæser ordene fri af efterårsblade, præcis når de synges (Løvblæseren, §AP, `lige-nu/kode/`). Så er teksten hændelsen og ikke noget, der er lagt ovenpå, og den samme bevægelse kan bære 20 forskellige steder.
- **Små ting i tusindvis uden 3D:** blad-motoren (`lige-nu/kode/motor.py`) flytter 1.000–2.700 fotograferede blade med vind, skygge og sløring. Skift bladene ud med popcorn, sne, sedler eller konfetti. `Samling` får dem til at flyve sammen til ord og figurer.
- **Jord og blade som ægte fotos, begge CC0:** belægninger fra Poly Haven (`jord()`) og bladark fra ambientCG (`ambientcg.com/get?file=LeafSet030_2K-JPG.zip`). Set lige oppefra ligner det et foto med det samme.
- **Når hele filmen renderer på 5–6 minutter, så render den hele om** i stedet for at holde styr på lapper. Brug tiden imens på repoet.
- **Prøv `opsaet.sh` i en tom mappe, og sammenlign 4 billeder med arbejdsmappen** (forskellen skal være 0). Så ved vi, at en anden konto kan bygge videre.
- **To ord med dobbelt betydning er nok til en hel verden.** *Stream* er en strøm, og en and siger *rap*: så er chatten badeænder i en å, og titlens "anden dag" passer af sig selv (Andedammen, §AO, `chat-freestyle/kode/`). Lad også ordet lyse op inde i andre ord ("alle de **AND**re").
- **Poly Haven (CC0) er stabil og kræver ingen nøgle:** `api.polyhaven.com/files/<navn>` giver adresserne, og HDRI i 8k og modeller hentes på få sekunder. Ét 360°-skovfoto blev til 24 steder ved at dreje det og skifte himlen ud (`verden.py`). Det ligner et ægte foto, fordi det er et.
- **Udklip fra mange vinkler i stedet for 3D-scener:** render tingen én gang fra 96 vinkler i tre lyslag (ca. 30 minutter i baggrunden). Bagefter koster 200 stk. i billedet næsten intet, og det føles ikke som en 3D-video.
- **Læg teksten på EFTER overgangen** (`lagtekst` i `chat-freestyle/kode/lys.py`). Så er ordene skarpe midt i et pisk eller en spiral, og de kommer stadig præcist på ordet.
- **Kontaktark af hele filmen før render, fire processer ad gangen** (`ark.sh`, 219 billeder på ca. 1½ minut). Det fandt en fejl, som ville have stoppet renderingen ved 39,5 s.
- **Frys koden i sin egen mappe, før renderen starter.** Hver bid starter en ny proces, så rettelser undervejs ville ellers give to udgaver i samme film.
- **Find et ord, der betyder mange ting.** "Kort" er samlekort, taletidskort, boardingkort, landkort, rødt kort og 15 andre. Så skriver scenerne sig selv, hver linje får sin egen vittighed, og alt hører stadig til samme verden (Alt er kort, §AN, `kold-sport/kode/`).
- **Kort-motoren** (`kold-sport/kode/kort.py`): tegn et kort i skia, og læg det på en flade set oppefra med papirkant, slid, glans, folie og kontaktskygge. Ligner et foto, kræver ingen 3D og tager 1–3 s pr. billede pr. proces. Et kort, der *smækkes ned på ordet* (0,20 s fald, lille hop, støv), er en ord-hændelse, der virker til alt.
- **Små "rigtige" tekster er halvdelen af humoren:** "TIL FOLK MED MEGET AT SIGE", "ER DU SIKKER?", "FØRER: FOR HURTIG". Skriv mindst én på hver ting.
- **Rapperens covers i høj opløsning:** Deezers åbne API har alle covers (op til 1200 px, stabilt). iTunes giver op til 3000 px, når `100x100bb` i billedadressen skiftes til `3000x3000bb`, men svarer nogle gange 403. Se `kold-sport/kode/hent.py`. Klip ud med BiRefNet, gør det sort-hvidt, og fjern coverets påtrykte tekst (`kold-sport/kode/rens.py`), ellers står der titel og label på trøjen.
- **Hvid tekst over noget hvidt:** læg et mørkt felt, der hører til scenen, bag teksten (et motorvejsskilt, en kortbagside), i stedet for en skygge.
- **Render i 12 bidder med en kø på 4** (`xargs -P4`) i stedet for 4 faste dele: tunge scener holder ikke resten op, og en rettelse koster kun en bid.
- **Ægte ting som plader pr. lysgruppe** (Vaskekælderen, §AL, `vender-i-morgen/kode/`): render hver indstilling som ÉT stillbillede pr. lyskilde i hvidt lys, og læg dem sammen med valgfri farve pr. billede. Så koster nat → morgen, blink i takt og alle tekstrettelser ingen ny render. Hele 55 sekunder færdiggøres på ca. 7 minutter. Klart den hurtigste vej til noget, der ligner fotos. Tekst sættes på tingene med homografi og på stof med et UV-pas.
- **Se hele filmen på kontaktark, FØR den rigtige render** (`samlet.py ark`), og se derefter 3 billeder på hver side af hvert klip (`klip.py`). Næsten alle fejl sad i klippene: dobbelte kanter, hop, og den samme overgang to gange i træk.
- **Én idé, der betyder to ting:** ordet "verden" var en tromle med en jordklode, så hvert omkvæd kunne vise det samme på en ny måde (kloden, en væg af maskiner, et øje, ordene på lågens ring). Led efter den ting, der kan være titlen på flere måder.
- **Sæbeskum, tårer og dråber** ser først ægte ud, når de er små kupler med lys kant, glans og brydning, i mange størrelser. Flade pletter ligner puds, og tynde streger ligner ridser.
- **Slør uden striber:** læg zoom- og drejeslør på i to omgange (grovt, så fint) med helt jævne prøver uden dobbelte endepunkter.
- **Ægte 3D uden GPU:** `bpy` + Cycles på 4 kerner klarer 720×1280 ved 5 samples med OIDN på ca. 12 s pr. frame i alt (tre renders samtidig). 55 s video tog ca. 3,5 times render. Hele pipelinen (figurer med stof, aske, røg, 3D-nøgleord, kamera, finish) ligger i `gips-og-guld-lyric-stil/template/`.
- **Render kun hver anden frame:** resten beregnes præcist fra dybde + kamera (`warp.py`, ca. 1 s pr. frame). Figurerne står på toere og kameraet på enere, så det ligner stop-motion. Kun piskesmæld og hårde hændelser renderes rigtigt (`vaelg.py`).
- **Sømløst loop** (målt på King Von v2: springet sidste→første er lige så lille som mellem to almindelige naboer):
  1. Mål tempoet med `scripts/loop/tempo.py`. Beat-trackeren sagde 161,0 bpm, men sangen er præcis 160,00, og det er nok til, at loopet kommer skævt.
  2. Vælg en længde, der er et helt antal takter (55,5 s = 148 slag), så lilletrommen fortsætter i takt.
  3. Slut lyden med det stykke musik, der ligger lige FØR klippets start i sangen (skift på et trommeslag). Så er overgangen en ægte del af sangen.
  4. Lad kameraet rejse tilbage til billede 0 på ca. 1 s, med samme lys, blænde og kamera-uro som i starten, og brems ned, så farten passer. Ting, der er sket (tårer, revner), spoles baglæns i dykket.
  5. `scripts/loop/loopmux.py` lægger lyden på uden AAC-hul. `looptjek.py` måler resultatet. `blink.py` finder korte blink i billedet.
- **Vandmærke på både lys og mørk bund:** creme på mørkt og blæk på lyst, valgt pixel for pixel ud fra sløret lysstyrke, 66 % synligt, blød skygge og tynde billedramme-hjørner (`maerke()` i `gips-og-guld-lyric-stil/template/outro.py`). Det må ikke tone ind i billede 0, for så ses loopet.
- **Læg teksten på stills, før der renderes** (`STILL=1 comp.py stills …`). Så opdages det i tide, når et ord dækker et ansigt.
- **Planlæg et tomt tekstfelt i hver indstilling** (y 0,08–0,30), og flyt kameraet i stedet for teksten.
- **Lys-dramaturgi:** lad lyset skifte præcis på downbeats (mørklægning, vinduer der tænder, spot). Det giver flere "wow" end nye scener.
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.
- **Automatisk blink-kontrol:** sammenlign hver frame med gennemsnittet af dens to naboer, og se kun på de 20 værste (`blink.py` i `gips-og-guld-lyric-stil/template/`). Den fandt på 15 sekunder de fejl, som kontaktarkene ikke viste.
- **Engelske ordtider:** `scripts/ord/fw_multi.py` (faster-whisper medium.en + small.en, 5 start-offsets) → `fw_median.py` (median pr. ord). Ret de ord, hvor kørslerne er uenige, manuelt i overrides.
- **Malede stile:** `templates/maler-motor/` (grov scene i 360×640 → penselstrøg der koger hver 3. frame → glød → skarpe overlays). Albumcoveret (renset for logo/tekst med cv2.inpaint) kan bruges som verden i første og sidste scene.
- Rapperen som malet karakter: Wikimedia-pressefoto (CC BY-SA) → `character.py` udklip → farvegradér mod paletten (mix ~.7) → mørkere `tintImg()`-version til natscener.
- **Graverede stile:** `templates/graverings-motor/` (tone → pixel-pass med verdens-forankrede intaglio-linjer + linje-oktaver = uendelig zoom fra hel seddel til makro; guilloche/rosetter/mikrotekst; blindpræg→tryk-nøgleord; UV-lampe; overgange dive/press/flip). Rapper-portræt: pressefoto → `character.py` udklip → tonebillede (CLAHE, lysere midtoner) → tegnes i en oval og graveres live (zoom ind i brilleglasset virker).
- En hel video som ÉT objekt (fantasi-pengeseddel) + "plader" (vignetter i samme design-system) gav en stærk rød tråd. Dobbeltbetydninger: trap → musefælde med en 1-seddel som agn, tank → pansret pengebil, Frank's → FRANCS-seddel stemplet NO, nothin' → tom plade med 0-vandmærke, fake → UV-test ("REAL ONE" lyser).
- **Kridt-stile / én verden med kamera-rejse:** `templates/kridt-motor/` (procedural asfalt med højdekort → kridt-pass pr. pixel, så kridtet sætter sig på stenene; lampekegler, vådt skær, regn; stationer langs en rute rundt om en karré; boble-bogstav-nøgleord). Rigtige ting (mønt, sko, avis, revne) oven på kridtet giver kontrast og "wow".
- Rapperen som gadekunst-kridt bagfra (coverets pose) virker respektfuldt og kræver intet ansigt.
- **Glas-stile / periodisk verden:** `templates/glas-motor/` (flade farveformer → pixel-pass med bly, Voronoi-snit, glastekstur, baglys, frost, grisaille). En verden, der er periodisk i rum OG tid (kopi n ved y − n·PERIOD med tiden t − n·TOTAL), giver et loop helt automatisk – slut-hændelser skrives som negativ tid i næste kopi.
- Bevægelses-uskarphed langs kameraets skærm-hastighed + skarp tekst ovenpå gør hurtige pisk-pans (70–146 px/frame) behagelige og læselige.
- Uncial Antiqua som glasbogstaver er læselig; ord står svagt (.48 lys) før de synges og tændes på ordet.
- Rapperen som stiliseret mindefigur i glas (bedende, lukkede øjne, stjernekrone) kræver intet foto og er respektfuld.
- `scripts/loop_check.py side.html`: renderer frame 0 og TOTAL−1/FPS og viser forskellen i bånd. Kør det før hver endelig render.
- Slå ord op pr. linje (`at(linje, ord)`) – aldrig "n-te forekomst" i hele sangen.
- **Blik-stile:** `templates/blik-motor/` (flade lag: lak, materiale og højde → blik-pass med pude-præg, softbox-refleks, halvtone, slid og pærer).
  - Et fast kabinet med et hjul, der skifter panel, gav en tydelig rød tråd og et automatisk loop (panel 12 = panel 0 med negativ tid).
  - Bliklegetøj som ord-hændelser (høj-stryger, muldvarpe-spil, gribemaskine, radiobiler) passer til flirtende hooks.
- **Ord-hændelser i skærmrum** (LIKE-sticker og læbestiftkys på glasset) overlever overgangen. Brug det, når et nøgleord lander i et spin eller klip.
- **Tempo:** krydskorrelation af chroma mellem hook 1 og hook 2 (66,79 s = 32 takter) fastlåste takten præcist (115 BPM). librosa gættede 112.
- **Tekst og titler:** blikplader, der viser stålryggen før ordet og vipper om på ordet (hængsel forneden). Titlen vipper ind i krone-skiltet + plakatens bånd i outroen.
- **Stof-stile:** `templates/stof-motor/`.
  - Voks→farve på nøgleordet (formen står hvid og farven flyder ud fra et punkt) er en tydelig ord-hændelse, der virker til alle motiver.
  - Stof-kast (næste stof kastes ind med bølget kant, søm og skygge) er en flot og billig overgang.
  - Lodrette folder (bølger med stor ku, lille kv) ligner hængende stof. Runde bølger i alle retninger lignede skyer/snavs.
- **Klip-planlægning først:** `scripts/klip_plan.mjs timing.js` gav CUTS før scenerne blev bygget, og `overgang_check` var grøn i første forsøg.
- Mange pisk-pans inde i samme stof (1000+ px på 0,3–0,4 s) virker energisk, når scenerne er mønstrede.
- **Én verden i Remotion/SVG:** `templates/remotion-enverden/` (kamera med log-zoom, `lockTo` til objekter der bevæger sig, smear + dybdeskarphed med skarpt fokus-lag ovenpå, indlejret `<svg>` som vindue ind til et andet rum). Én stor SVG-verden (~6000 enheder) holder til zoom 0,55–18 uden at falde fra hinanden.
- **Fortælling i en telefon:** låseskærm med notifikationer, der tikker ind på ordene, signal-bjælker der falder, "Ingen forbindelse", batteri 1 % → skærmen dør på det afbrudte ord. Brugeren kan læse historien uden teksten.
- **Ordtider med manuelle ankre** (`scripts/ord/ankre.py` + `probe.py`), når DP-alignment fejler; hold stil/nøgleord/italic pr. linje i samme liste og generér både `timing.ts` og en navngivet hændelsestabel (`TL.offline`).
- Render i bidder (`lyrik-videos-dk/template/remotion-fin/render-chunks.sh`, ~420 frames, frisk browser pr. bid) og film-look i ffmpeg bagefter (bloom, halation, korn, løftet sort).
- **Lab-komposition** (ét felt centreret, props `{panel, t0, z}`) til at bygge og tjekke scener enkeltvis; hele videoens kontaktark (36 stills) tager kun ~30 s med `stills.mjs` fra én bundle.
- **Vers med tæt rap:** automatisk DP-alignment presser verset sammen. Lås linjestarter fra 0,8 s-scannet, afkod 1,8 s-vinduer pr. linje, og ret ordene med `scripts/ord/strip.py` (hvæs/stemme-strimler).
- **Udsnit til en ønsket længde:** vælg et udsnit, der slutter lige før hooket gentages, og lad det næste hook spille under outroen → videoen looper tilbage til starten.
- **Postfx på stills først:** `scripts/postfx-glas.sh still.png - ud.png` viser look'et på 3 stills, før hele videoen kodes.
- **Lys-stile i Remotion:** `templates/remotion-lys/` (Trail/ribbon i perspektiv, StarTrails, Halo, Bokeh, Street3D, parametrisk silhuet med rim light, søger-HUD + iris, lyspen-tekst, postfx). Én stil-motor = hurtigt til 25 scener.
- **Vokal + præcis sync:** `scripts/ord/separate.py` (spleeter via sherpa-onnx, ingen tensorflow) → Whisper-verifikation på vokalen → `scripts/ord/snap.py` (onset-snap ±0,12 s). Hook 2 låses til hook 1 med `snap.py --repeat` (Småting: 9,605 s, korrelation 0,96).
- **55 s ud af en længere sang:** vælg vers + hele hooket ×2 som ét sammenhængende stykke, læg outroen over starten af næste vers, og fade lyden ud over de sidste ~2,5 s.
- **Autotune/rap-vokal:** isolér vokalen (spleeter via sherpa-onnx) → scan.json → `scripts/ord/spekt.py` (spektrogram-strimler med beat-grid, scan-tekst og dine ordtider ovenpå) → skriv `words_manual.txt` i hånden → `scripts/ord/manual2ts.py` → `timing.ts` med `at(linje, ord)`. Regel: onset ≈ starten af det SIDSTE scan-vindue, hvis tekst begynder med ordet, justeret til nærmeste onset/1/8-grid.
- **2,5D-motor:** `templates/remotion-25d/` (keyframe-kamera med log-zoom + håndholdt drift, parallakse-lag, lyskegle, støv, sne, røg, gnister, tekstur-mønstre, film-look). Ét gennemgående "helte-objekt" (støvlen), der får nye egenskaber pr. linje (dryp → vinger → øjne/smil → overrasket), binder 13 scener sammen.
- Nøgleord som "brændemærke" i en læderlap (glød der køler af + røg) passer til håndværks-universer; samme brænding genbrugt på titlen i outroen.
- **Gravure-motoren** (`templates/remotion-gravure/`): S-kanal = tone/vinkel/mønster → kobberstik pr. pixel; `lighter`/`screen rgb(k,0,0)` lysner, `multiply rgb(k,255,255)` mørkner uden at ødelægge vinkel/mønster. Guldfolie = alt der lyser; rødt = stempler/serienumre.
- **Fuld skærm fra en vignet-verden:** én `BASE`-matrix (skala 1,12) for alle scene-lag + baggrunde fyldt til (−500,−400)…(1580,2300), så beat-ryst og kamera aldrig viser kanten.
- **Overgange som funktioner af (A-billede, B-billede, p):** render begge scener i hver sin buffer i overgangsvinduet (−0,2 s/+0,22 s om scenestart, snappet til nærmeste beat). 3D (terning/kortflip/vip) = billedet tegnet i 90 lodrette (120 vandrette) strimler med perspektiv f/(f+z) – hurtigt, ingen WebGL.
- **Beat-kamera:** zoom +1,2 % pr. beat, +1,6 % og 5 px ryst pr. downbeat, +5 % / 18 px / lille rul på nøgleord; dobbelt så meget i hooket. RGB-split kun ved hit > 0,3 og ≤ 9 px, ellers bliver teksten grumset.
- **Airbrush-skyer:** `scripts/skyer.py` (shaded puffs). Ét sæt PNG'er + `Cloud`-komponent med bund-midte-placering giver hurtigt dybe sky-landskaber.
- **Bogstavelige objekter i SVG** (pengesedler, nøgle, hånd, øje, ishjerte, flamme, sidespejl, Fyn-kort fra lon/lat med Catmull-Rom-kyst) bygget som små komponenter med egen gradient + rim light holder stilen ens på tværs af 20 scener.
- **Outro-greb der virker:** sidste billede er et tryk på ryggen af en trøje (titel + kunstner står i trykket), kameraet trækker ud, LIKE/FØLG/SKRIV under.
- Byg 3 scener ad gangen og se et kontaktark efter hvert hold: hurtigere end én ad gangen og fanger stadig fejlene.
- Remotion-render af 56 s med tunge SVG-filtre: ~6 min med `--concurrency=4`; ffmpeg-film-look (`postfx.sh`: bloom + halation + korn + vignet) ~4 min. Farv halationen efter stilens palet (pink til airbrush, varm orange til nat-realisme).
- Slå ord op pr. linje (`atL(ord, linje)` / `wt(linje, ord)`) – aldrig "n-te forekomst". Normalisér opslagsordet (apostrof, komma) på begge sider.
- **Malet look:** `templates/remotion-oliemaleri/` (glat base → penselstrøg der følger kanterne, koger hver 3. frame, impasto-relief; skarpt `top`-lag til regn/glød; penselstrøgs-wipes). ~0,8 s/frame/tråd.
- **Lydhale:** når outroen ville ramme næste afsnits vokal → `scripts/hale_instrumental.py` (original mix til sidste ord, crossfade til instrumental-stem, fade ud). Brug `song_cut.wav` i Remotion uden `trimBefore`.
- **Ord-hændelser der virker:** én konkret ting pr. nøgleord på præcis ordtiden (kagestykket glider ud på "kagen", glasur hældes på "glasur", pærer tænder på "ansigt", "2"-flag popper på "to", startlys bliver røde på "ræs", en løber stikker af på "tyvestart").
- **Canvas-motor i Remotion** (`templates/canvas-motor/`): ét `renderAt(ctx, t)` bruges både af `dev.html` (Playwright-stills på sekunder) og af en Remotion-komposition (canvas tegnet i `useLayoutEffect`). Hurtig iteration + rigtig Remotion-render med lyd.
- **Graveret portræt af et foto:** `scripts/engrave.py` (bølgende linjer + krydsskravering + prikker) → PNG med alpha, der kan farves om i canvas. Virker til alle "tryk"-stile (sedler, frimærker, aktier, avis-stik).
- **Tekst-glød bag captions** (blød radial papirfarve, alpha ~0,9 i midten) gør teksten læselig over travle baggrunde uden en hård boks.
- **Skjult lag = wow:** samme objekt vist to gange med et nyt "lys" (UV-lampe, modlys, varmekamera) giver hook 3 en ny oplevelse uden nye scener.
- Hook gentaget: genbrug hook-markup og hændelser ved at forskyde tiden (`tl = t - forskel`), men vis den i et nyt lys/udsnit.
- **CSS-3D i Remotion** (perspektiv + preserve-3d + translateZ-lag) giver ægte dybde uden WebGL og renderer hurtigt (~0,5 s/frame). Gravure-filteret virker pr. lag (unikke filter-id'er pr. lag!).
- **Gravure-filter** (`templates/gravure/Engrave.tsx` + `screens.py`): tegn alt i gråtoner (gradienter = skygger) → SVG-filter laver bølgede kobberstik-linjer + krydsskravering i én blækfarve. Virker også på et udklippet pressefoto (rembg → gråtone + CLAHE → `<image>` i den filtrerede gruppe).
- **Kunstnerfoto via WebSearch → kunstnerens Viberate-side → `og:image`** (curl af én side) virkede, da octen gav 403 og billedsøgning-scraping blev blokeret.
- **Vokal-energistrip** når Whisper hallucinerer ("Hvad er det?", "Danske tekster af …") i hurtig rap: spleeter-vokal (sherpa-onnx `OfflineSourceSeparation`, `sherpa-onnx-spleeter-2stems-fp16`) → én tekstlinje pr. sekund med ` .:-=+*#%@` for RMS → pauser ses tydeligt; placér linjerne efter takt (1 linje ≈ 4 beats) + 3,5 s-vinduer (det vindue der STARTER med linjens første ord).

## Fælder (er sket – undgå)

- **Se tre billeder inde i hvert skift, ikke kun før og efter.** I Come my Way så alle scener rigtige ud, men bilen kom frem i firkantede klumper med huller: de spåner, magneten havde revet ud af hjertet, ventede uden for billedet, til skiftet var slut. Får en scene ting til at forsvinde, skal den slippe dem igen, når den næste begynder.
- **Et kontaktark viser kun hvert femte billede.** Et enkelt forkert billede lige før loopet i Come my Way blev kun set ved et tilfælde. Kør `come-my-way/enkelt.py` på de færdige bidder: den finder billeder, der ikke ligner hverken det før eller det efter, og sorte huller mellem to lyse billeder.
- **Et stillbillede kan være rigtigt, mens filmen er forkert.** I Come my Way blev en scene lysere og lysere, fordi koden ændrede det gemte billede for hvert nyt billede. Sammenlign derfor enkelte billeder, der er regnet for sig selv, med de samme billeder i den færdige film: `come-my-way/taet.py` gør det på to minutter. Gør det, **før** videoen bliver sendt.
- **Byg store ord op, så det første bliver stående.** Titlen fløj ud og ind for hvert ord, og det blinkede sort to gange på 0,4 sekund.
- **En baggrund fuld af detaljer bliver til gråt mudder.** Spåner over hele bordet gav "for lidt ro" i look-tjekket. Saml detaljerne om tingen, og lad resten af billedet være mørkt.
- **Frys hele `template/`, ikke kun `template/lys/`**, når koden kopieres til en arbejdsmappe før renderen. Uden `template/ting/` ved siden af mangler logoerne og skrifterne, og halvdelen af delene fejlede (24-12 aften). Kør seks prøvebilleder fra kopien, én pr. scene, før de lange dele starter.
- **Et cover med to navne siger ikke, hvem der er hvem** (24-12 aften: to fremmede ansigter var ved at komme på Brancos fotostrimmel). Læs `kilder.txt`, og brug kun billeder, hvor kilden selv siger, at det er rapperen. "Zira" på Deezer er en anden kunstner.
- **Fire blitz på et halvt sekund er for mange.** Højst tre kraftige blink i sekundet på hele skærmen, af hensyn til dem, der ikke tåler det.
- **En linje delt i to blokke skjuler det sidste ord i den første blok** (Hajde 24-12: "mødt" stod i 0,05 s, "hen?" og "mig" i 0,1 s). Kontaktark viser det ikke. Mål alle ord: tid fra ordet til linjen går væk eller skiftet begynder, og ret alt under 0,25 s. Lad helst hele linjen blive stående.
- **Læs teksten på skærmen igennem som en linje pr. sætning, før renderen**, og ikke kun billederne. Fejlen med "mødt" blev først set, da hele listen blev læst.
- **En ru mur eller stærk struktur tager opmærksomheden** (look-tjek: ro 0,06). Større sten og 60 % sløring.
- **cv2 kan ikke læse Blenders EXR her.** Læs den med `bpy`, og gem som `.npz` med gennemsigtig kant.
- **"Ikke 3D" betyder ikke "fladt"** (24-12). Da brugeren klagede over 3D, fjernede jeg også lys, skygger, korn og rigtige materialer, og så var det ikke stilen længere. Skal noget væk, så se referencerne igennem igen, og find ud af præcis hvad.
- **Prøv eksemplet i vejledningen, før den bliver gemt.** I den første udgave af `template/lys/README.md` var skyggen vendt om, så hele billedet blev sort. `start.py` er kørt og set.
- **Målet for et helt klip skal være midten (medianen), ikke gennemsnittet,** når nogle scener med vilje er næsten sorte. Med gennemsnittet lignede halvdelen af referencerne de flade.
- **Alt, der har et nummer, skal kun betyde én ting.** Nu er 1-6 de seks nye stile. "Idé 3" er de 12 idéer, og "flad stil 3" er de otte flade. Kommer der et nyt ark, så ret `brug()` i `vaelg_stil.py`, `CLAUDE.md` og påmindelsen i `.claude/hooks/`.
- **Fotos fra Deezer findes kun i kvalitet 80** (24-12): `…-000000-90` og `-95` giver en tom fil. `rapper.py` er rettet og prøver to størrelser. Mangler pressefotoet pludselig, så er det nok dét igen.
- **Se 10 billeder om hvert skift, også når hele arket ser godt ud** (prøveklippet 24-12). Fire fejl kunne kun ses dér: prikker uden for taleboblen, et hak tilbage i et klip, en dør, der var der på én gang, og et ark, der stod stille i et sekund.
- **Ord, der aldrig når at blive farvet.** Når næste linje begynder under 0,3 s efter det sidste ord, skifter siden for tidligt ("NED" i Jesu Blod). Mål det for alle ord før render (sidens slut minus ordets start), og læg de to linjer på samme side.
- **TikToks egen tekst dækker bunden.** LIKE/FØLG/SKRIV og alt vigtigt skal ligge over y ≈ 1590 (af 1920), og helst til venstre for x ≈ 940 mellem y 850 og 1550, hvor knapperne sidder.
- **Mund på et hoved uden ansigt:** en kile ligner et næb. Lav et hak i silhuetten mod lys bund, og en rund mund med tænder mod mørk bund.
- **Et cover kan vise en nøgen person.** Så vises coveret aldrig råt: klip det rent, og kontrollér delene på et ark, før de lægges i repoet.
- **To scener med samme figur:** kamera, stilling og løse ting skal have samme værdi på begge sider af klippet, ellers hopper det.
- **Løse ting, der hænger over ordet** (blade, popcorn, konfetti), gør teksten ulæselig, selv om den kommer på tiden. De skal ud af billedet på ca. 0,2 s: brug kraftig vind opad (3.500–4.200 px/s²), og se 3–4 billeder lige efter HVERT ord, ikke kun ét billede pr. scene.
- **Ting i luften foran nøgleordet** (paraply, avis) må først komme, når ordet er sunget.
- **Ringen over Å og prikker bliver skåret af**, når tekstfladen kun er lige så høj som bogstaverne. Regn med 1,7 × højden.
- **Datoer på ting:** slå ugedagen op (`python3 -c "import datetime;print(datetime.date(2026,12,23).strftime('%A'))"`). Kalenderen sagde først torsdag på en onsdag.
- **Skia-billeder fra numpy:** `skia.Image.fromarray` uden kopi giver lilla pletter eller nedbrud, når tallene bliver ryddet op. Brug `skia.Image.MakeRasterCopy(skia.Pixmap(...))`, og læs altid tilbage med `alphaType=kPremul`. Lys lægges sammen i F16, men klippes ved 1, så tegn alt lys delt med 8 og gang op bagefter.
- **"Division by zero" i numba med `fastmath`** kan være et NaN: et vægtet gennemsnit af lamper, der alle er slukket. Brug `max(sum, 1e-9)`.
- **Lys, der brænder ud:** store stråler på mange stjerner bliver til én hvid klat, og en tegning forsvinder. Små punkter (radius 0,015) og tydelige streger imellem kan læses.
- **Lyst dagslys bag hvid tekst** kan ikke læses. Hold også "dag" mørk (sepia), eller vent med skumringen, til slutkortet er læst.
- **Et hvidt glimt i en mørk film** sluger ordet og blinker hårdt. Løft med varmt lys til ca. 70 %, og lad det falde over 6 billeder.
- **Slutkortet blev skåret over ved loopet:** tekst, der vaskes væk i en overgang, skal også tegnes i de første billeder af scene 0. Se altid de sidste 20 billeder enkeltvis.
- **Tekstens spejling** bliver en gul klat ved horisonten, når kameraet kigger ned på en fuld flade. Sluk den i den scene (`L.txsp=0`).
- **Skilte, der falder ned, rammer teksten.** Lad dem glide ind fra siden under tekstzonen. Kig også efter bobler og skilte, der er skåret af i højre kant: midten skal ligge mindst en halv bredde + 30 px inde.
- **Kikkert:** intet kryds i midten, det ligner et geværsigte.
- **Skærm i skærmen:** læg LIVE-mærke og tal i bunden af skærmen, for toppen kører op gennem tekstzonen, når der zoomes.
- **To ordblokke, der deler tid, må ikke stå samme sted.** Lægger sangeren næste linje oven i den forrige (fx "stop'" og "selvom"), så sæt den nye linje under den gamle, og lad den stå tændt, når den nye blok kommer.
- **Ting, der flyver forbi eller bag om kameraet, dækker hele billedet i 1–2 billeder** (gråt eller hvidt blink). Regn dybden ud for ALLE hjørner: ton ud under ca. 0,55 m, og tegn slet ikke under 0,3 m. At gøre dem mørke er ikke nok.
- **Blink ses ikke på et kontaktark med 0,1–0,5 s mellem billederne.** Kør `python3 .claude/skills/lyric-video-ultimate/scripts/loop/blink.py film.mp4`: den finder 1–4 billeder, der afviger fra både før og efter. Regelmæssige mønstre i fart (sæderækker, striber) kan give falsk alarm; se de fundne steder igennem.
- **Hurtige støvkorn bliver til prikkede striber**, når slør laves med et fast antal prøver. Lad antallet følge farten: afstand / (0,8 × radius).
- **Bogstaver står dobbelt i hurtig bevægelse**, når sløret er få kopier oven i hinanden. Regn bevægelsen i forhold til KAMERAET (følger det med, er der intet slør), og fyld mellemrummet mellem kopierne ud med et kort stregslør i bevægelsens retning (`_linje` i `kold-sport/kode/kort.py`).
- **Se hver bid i stor størrelse, mens resten renderer.** Småting ses ikke på arket: skilte, der dækker hinanden på et kort, tekst, der stikker ud af sin ramme, når tallet får to cifre, ting på hovedet, noget skåret af i kanten. Ret dem som små lapper (`kold-sport/kode/lap.sh` renderer et stykke, `scripts/loop/lapper.py` samler billednøjagtigt) i stedet for at rendere hele bidder om.
- **`from modul import *` tager ikke navne med `_` med.** Importér dem ved navn.
- **Stopper du et script, kører dets ffmpeg videre** og skriver i den samme fil som den næste. Tjek med `ps -eo pid,etimes,args | grep ffmpeg`, stop dem ved id, og skriv altid til en midlertidig fil, der omdøbes til sidst (`lapper.py` gør det).
- **Ting, der vender hurtigere end ca. 3 billeder pr. gang** (sider i en bladrebog, splitflap), flimrer. Regn 10-14 tidspunkter pr. billede og tag gennemsnittet, og lad de vendte sider blive liggende, så baggrunden er rolig.
- **`while pgrep -f "script.py"`** finder sin egen kommandolinje og venter for evigt. Vent på en linje i en logfil i stedet.
- **Blender løber tør for hukommelse** med flere stofting med SUBSURF + SOLIDIFY (11 GB for seks trøjer). Bag modifierne ned i nettet først (`bag_fast()`), så fylder de 1,2 GB.
- **Bøjler stikker gennem skuldrene:** læg bøjlens arme bag om trøjen, og vis kun midterstykket i halsen.
- **Krydsfade mellem få render-billeder giver spøgelser:** lav mellembillederne med optisk flow, og sluk rumlyset i det område, der åbner sig.
- **Kommer ting op én ad gangen, skal deres skygge følge med** (maske med både ting og skygge), ellers hænger skyggerne der før tingen.
- **Kameraet og pladen hører sammen:** ændres udsnittet i 3D, skal pladen renderes om, før 2D-kameraet bedømmes.
- Bevægelse på toere + motion blur giver halvgennemsigtige figurer, hvis springet ligger inde i lukkertiden: læg nøglen en halv frame før.
- Guld-script oven på guldrevner forsvinder: skift småordene til creme, og mørkn bunden bag teksten.
- Pytter og blanke flader spejler studielyset som hvide krimskrams under teksten: gør fladen mat dér, hvor teksten står.
- Baggrundsjob, som værktøjet selv holder øje med, dør, hvis de pauses (SIGSTOP). Start lange renders løsrevet, og vent på en `.done`-fil.
- **Nærbilleder skal ses i 1:1, FØR den lange render starter.** Kontaktarket skjulte en takket halskant, et ansigt ude af fokus og sting ved siden af munden, så 45 billeder måtte renderes om. Tjek hals, mund, hænder og øjne, og sammenlign kameraets fokusafstand med dybden dér, hvor ansigtet er.
- Skriver brugeren "hvornår er den færdig?", så giv et klokkeslæt i dansk tid (serveren går i UTC), og ret det selv, hvis det skrider. Send et smugkig, så snart et sammenhængende stykke er klar.
- **Sæt 30 minutter af til sidste kontrol, når du giver et klokkeslæt.** King Von-videoen blev lovet til kl. 3.15 og kom 3.36, fordi kontrollen fandt knækkede gitterstænger i mellembillederne, takkede kanter lige før droppet og en hvid stribe i sidste sekund.
- **Et filter, der fjerner støv, fjerner også tynde ting** (stænger, ledninger, tråde). Fjern kun små, løse pletter, og se altid på en scene med gitter eller ledninger bagefter.
- Test altid med friske stills. Gamle stills i samme mappe fik mig næsten til at rette et kamera, der allerede var rettet.
- **Mp3-filer kan være ødelagt indeni** (sket 2026-12-23): 10–60 ms støj med toppe op til fem gange fuldt udslag. Kør `scripts/loop/lydtjek.py SANG start slut` på udsnittet, FØR lyden bruges. Den viser stederne, og `vender-i-morgen/lyd/reparer.py` har de tre måder at reparere på: dæmp kun det ødelagte sidesignal, brug den raske kanal, eller genskab hullet ud fra lyden før og efter.
- **Filmkorn gør filen stor:** crf 17 gav 166 MB for 55 s, og GitHub tager højst 100 MB pr. fil. Styr bitraten i stedet (11,6 Mbit/s = 80 MB), og kod i baggrunden.
- **AAC giver et klik ved loopet:** pakkerne fyldes op med stilhed i kanterne (her 19 ms). Brug `loopmux.py` i stedet for en almindelig `-c:a aac`.
- Lange engelske rækker rammer let det lyse fortov eller kanten. Mål rækkens bredde, og hold hele linjen på den mørke flade.
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- faster-whisper: `av.open(... metadata_errors)` TypeError → læs lyden med soundfile og giv numpy-array. HF Hub 429 → retry-løkke. Hele sangen kan hænge → transskribér kun afsnittet. Korte 0,8 s-vinduer med medium.en er alt for langsomme (encoder padder til 30 s).
- Tekst malet ind i scenen (skilte, skærme) blev ulæselig efter penselstrøgene → tegn den i `over()` efter malingen.
- Tegnede figurer så robot-agtige ud med tykke kapsel-lemmer og blåt jakkesæt → tilspidsede lemmer, varme mørke farver, rim light, hår/ansigtsskygge.
- Lys-figurer (coverets glød) brændte ud i hvidt → lav glød-alpha og bloomThr .7.
- Hvidt vandmærke forsvandt på lyst papir → vandmærkets farve skal følge baggrunden (`measureWM()`).
- Mørk tekst forsvandt ved makro-zoom ind i et mørkt ansigt → tekstfarven skal følge baggrunden (`chunkL()`).
- `destination-out` (huller i et stempel) direkte på scene-lærredet gennemhuller ALT under → tegn stemplet i sit eget lærred først.
- Halation-film-look blæser lyst papir ud → kun højlys over ~0,9 må gløde.
- Producer-tag lige før verset og næste vokal lige efter gjorde et helt-takt-loop umuligt med START efter tagget → lås SLUT før næste vokal (minus crossfade) og regn START baglæns (`loop_audio.py --bars N --barlen SEK`); stille intro-lyd før START er OK.
- `timeout` på en ffmpeg-kommando dræbte postfx midt i og efterlod en halv MP4 (42 MB) → kør lange encodes i baggrunden uden timeout, og tjek varigheden med ffprobe før levering.
- Krydstoning mellem to tekstbidder gav ord oven i hinanden → `chunkWin()` (ingen overlap).
- Gentaget hook: `fw_median.py` blandede de to gentagelser (spredning 4–40 s) → median af den STØRSTE klynge (±0,6 s) + monoton rækkefølge (rettet i scripts/ord/fw_median.py).
- Kontur-tryk i et separat lag over farverne: baggrundens mønster-streger skinnede igennem forgrunds-motiver → `dye()` visker kontur-laget ud under hvert fyld.
- Global funktion `at(x, y, …)` i motoren kolliderede med timing.js' `at(linje, ord)` → giv motorens hjælpere andre navne (`tf`, `T`).
- Helte-motiver tegnet i "naturlig" størrelse (300 px) var for små på 1080×1920 → skalér hovedmotivet til ~45–60 % af bredden.
- Motiv i samme farve som bunden (safran-hat på safran-stof) forsvandt → tjek kontrast mellem motiv og repeat.
- Fodspor tæt efter hinanden lignede en perlekæde → hold afstand, forskyd venstre/højre, og giv dem en svang.
- Stof-tekstur (crackle, vævning, korn) giver store filer: 84 MB ved crf 21 / maxrate 12M (under 100 MB, men hold øje).
- Whisper hørte "78th, grandma" som "San Diego in my" → stednavne/tal i rap skal ofte sættes manuelt (overrides) ud fra naboord.
- Octen-billedsøgning gav 403 igen → YouTube-thumbnail `i.ytimg.com/vi/<id>/maxresdefault.jpg` indeholder ofte coveret.
- Stationer langs en rute overlappede, fordi afstanden (~440) var mindre end tegningens højde (~900) → to baner skiftevis + større karré.
- En sen station tæt på startpunktet blev tegnet færdig og sås i slutbilledet, men ikke i startbilledet → loop-hop. Fang det med `loop_check.py`.
- `render.mjs stills … --scale 0.5` tolkede 0.5 som et ekstra tidspunkt → rettet (værdien efter et --flag springes over).
- Commons/Wikipedia-API gav 429 og Octen 403 igen → stilisér kunstneren uden foto (glasfigur, silhuet, bagfra), når der ikke er et foto.
- Grenze Gotisch/fraktur i versaler var ulæselig som sangtekst → kun til titler/inskriptioner; sangtekst i Uncial Antiqua eller en tydelig serif.
- `destination-in`-maske pr. verdens-kopi slettede de andre kopier → én samlet maske-sti for alle kopier.
- Bevægelses-uskarphed regnede hastigheden med `camAt(t − 1/120)` ved t = 0, men `camAt` brugte `pmod(t)` uden at forskyde y → hastighed = én PERIOD og spøgelses-kopier i frame 0. Periodiske kamera-funktioner skal give næste/forrige kopi uden for [0, TOTAL). `loop_check.py` fangede det (diff 9,8 i stedet for 2,4).
- **Cyanotypi-stile / fotogram:** `templates/cyanotypi-motor/` (ark med lysfølsom belægning → pass med eksponering/skyl/vådt; ting blokerer lyset = hvide silhuetter; rigtige ting i farver ligger ovenpå og løftes af på ordet). Fremkaldelse og blegning ER ord-hændelser: "uden dig" → hendes print bleges væk; "glemmer … minder" → tre minder bleges ét ad gangen.
- **Kunstnerfoto når Commons/Octen fejler:** Deezer API `api.deezer.com/search/artist?q=<navn>` → `picture_xl` (1000×1000, uden login).
- **Dansk tempo:** librosa gættede 107,7 BPM, men taktlængden var 2,945 s (4/3-fejl). Mål takten ud fra afstanden mellem vers 1 og vers 2 (krydskorrelation af chroma) eller autokorrelation af onsets, og tjek det mod sangteksten.
- **Danske ordtider:** `fw_multi.py` tager fulde repo-navne (`mobiuslabsgmbh/faster-whisper-large-v3-turbo`, `--lang da`), og `fw_median.py` har et ALIAS-kort for talesprog (hva'→hvad, sku'→skulle, ikk'→ikke …).
- Stationer placeret med `SY(tk) = Y(tk) + 80` ud fra kameraets fartprofil står altid midt i billedet på deres nøgleord. Langsomme zoner til lange stationer, normaliseret, så loopet holder.
- Glimt/flimmer med `sin(t*7.3)` er ikke periodisk i TOTAL → brug `sin(2π·k·t/TOTAL)` til alt, der kan ses ved loop-punktet.
- `argparse` læser `--offsets -1.2,…` som et nyt flag → skriv `--offsets=-1.2,…`.
- Pixel-pass dividerede med alpha → forkerte farver. `getImageData` er IKKE præmultipliceret.
- Debug-script med Playwright under `file://` gav "tainted canvas" → start Chromium med `--disable-web-security --allow-file-access-from-files`.
- `block(L, poly(...))` tegnede ingenting, fordi sti-funktioner kun bygger stien → brug `blockP` / `fillP` til stier.
- Mange overlappende ting (fjer) med fuld skygge blev næsten sorte → dæmp skyggen pr. ting (`shK`).
- Bidder overlappede, når sidste ord + 0,16 s gik forbi næste bids start → `chunkStart = max(t0 − .2, forrige chunkEnd)`.
- Spin lagt på downbeats (lige før næste linje) ramte linjens SIDSTE nøgleord ved alle 12 skift → læg overgangen i pausen mellem sidste nøgleord og næste første (`scripts/overgang_check.mjs` fanger det).
- En `const` på topniveau, der bruger en konstant fra en senere indlæst fil (`PH` fra main.js i panels.js), kaster ReferenceError og dræber resten af filen (`THEME` "before initialization"). Samme globale `const`-navn i to filer (`OUT`) → "already declared".
- Halvtone-prikker direkte på en farvet baggrund gjorde ansigtet grumset → læg en papir-silhuet (masken som alfa) under prikkerne (`scripts/halftone.py` laver begge).
- Kabinettets uigennemsigtige rude-felt dækkede hjulet, da outro-pladen blev tegnet med `keep` → ryd rude-området i lagene først.
- `fx: true` (spejlvendt objekt) spejlvender også teksten på det (radiobil "2" blev "S") → tegn teksten med `fx: false`.
- `align.py` satte "Yeh" 25 s for sent, fordi gentaget fyld ("Hvad er det?") dominerede scanningen → manuelle ankre.
- Hvidt blink på "offline/slukket" over lyse flader gav et gråt, udvasket billede → brug et mørke-dyk.
- Et nærbillede (zoom 12) af noget på en båd, der krænger, gled ind under teksten → lås kameraet til båden.
- Lyse materialer i måneskin (sejl, skrog) gjorde hele billedet gråt, når de fyldte billedet → midt-grå/blå.
- Regex til ord-opslag skal tillade tankestreg (`jeg–`), ellers KeyError.
- **Lang Remotion-render med tung SVG (mange mønstre/felter) dør med "Page crashed"** (Chrome-fanen OOM ~3 GB efter ~1200 frames). Render i bidder på ~420 frames med frisk browser pr. bid og `ffmpeg -f concat -c copy` (se `gilli-kaerlighed/post/render-chunks.sh`). Bidder er også hurtigere end én lang render.
- Ordopslag med normaliseret ord: `wt(linje, "speed")`, ikke `"speed'"` (apostrof/tegnsætning strippes) – ellers kaster opslaget.
- Farve-`mix` mellem komplementærfarver (blå→amber) bliver gråt midtvejs → krydsfade lag i stedet.
- Tekstur-billede strakt over store felter ligner tåge → mønster i fast verdensskala.
- **Et skill brugeren nævner, men som ikke er indlæst, kan ligge på en anden gren.** "lyrik-videos-dk" og "stil-overgange" lå kun på `claude/cool-allen-vh9yns` (`.claude/skills/`). Søg ALTID i alle remote-grene før du siger, at det ikke findes: `for b in $(git branch -r); do git ls-tree -r --name-only $b | grep -i <navn>; done`. Kopiér til `~/.claude/skills/<navn>` (bliver indlæst med det samme) og til `.claude/skills/` på arbejdsgrenen.
- Wikimedia/Openverse giver ofte 429 (delt IP) og Octen 403 – stol ikke på billedsøgning; tegn selv eller brug brugerens egne billeder.
- Kamera-hjælpere skal give ABSOLUTTE koordinater; en `handheld()` der gav offsets, flyttede hele scener ud af billedet.
- Lysstriber tæt på kameraet bliver kæmpe flader → begræns bredden og start dem ≥1,5 enheder foran kameraet.
- Store glødende halos med hvid kerne ligner grå skiver; kerne kun på små lys og solen.
- Fødder/hænder set oppefra ligner klatter (sko på pedal = "dumpling"). Vis handlinger i profil, med benet der kommer fra kroppen.
- Postfx med fuld bloom vasker hvide flader og tekst ud i stile, der allerede gløder → `templates/remotion-lys/postfx.sh` (tærskel 0,7, opacitet 0,3/0,4, gamma 1,0). Den kan også tage en ny lydfil som 3. argument (blødere fade).
- Korn gør den færdige MP4 ~100 MB (55 s): commit den ikke; send den med SendUserFile.
- Origami/fugle i lysstreg: fire spidser op = krone. Lad vingerne overlappe og hælde samme vej, hals og hale i fladere vinkel, og fyld fladerne svagt.
- DP-alignment (align.py) og automatisk "fuzzy" ordmatch fejler på autotune-vokal (sekunders drift) → tim manuelt med spekt.py.
- Personer/ben i forgrunden dækker skilte bag dem: ton benene ud opad (mask med gradient), og hold vigtige skilte over hovedhøjde.
- Flere ens rekvisitter (to hamre) i samme billede forvirrer – fjern sættets standard-rekvisit, når scenen animerer sin egen.
- SVG-vinkler: rotate(+) drejer med uret; en vinge der peger mod venstre (−x) skal have POSITIV vinkel for at løftes. Tjek "åben/løftet" i en still.
- Remotion-render af 1650 frames med mange blur-filtre: ca. 15–20 min på 4 kerner (`--concurrency=4`); start den i baggrunden og lav §8 imens.
- Tekst oven på mørke scener forsvinder, hvis mørket ligger i O-laget (konturlaget over teksten-knockouten): tegn store mørke flader (kikkertsigte, nat) i tone-laget S, så papir-knockouten kan rydde dem.
- Effekter, der var tegnet til vinduet (negativ-tryk, sigte-maske, lyskegler til y=1720), skal udvides til hele skærmen – søg efter faste koordinater (`WIN`, 640, 1708, 1720) efter en layout-ændring.
- `--concurrency` må ikke være højere end antal kerner (4 her) – ellers fejler Remotion straks.
- Autotunede hooks transskriberes dårligt: sæt tiderne fra beat-grid + stemme-onsets (vokal-stem via Spleeter) og verificér med dekodning af [t−0,03, t+0,7] (hører den forrige ord, er tiden for tidlig).
- Uklare ord i teksten ("[?]") gættes ud fra lyden og NÆVNES i leveringen (Enzym: "stablet").
- SVG-fælder (filter i scale, camT-centrum, boble-fontens "5", hænder): se `scene-haandvaerk.md`.
- Whisper (dansk) hører engelske ord i en dansk sang forkert ("Outside" → "Altså") og hallucinerer i hooks → find linjestarter fra vokal-fraser (energi i `vocals.wav`) og lås dem manuelt; brug Whisper kun til at verificere.
- 3D-props placeret for langt ude i siden havner uden for 9:16-billedet (startlys, gadeur). Tjek `pj.pt()`-x mellem 80 og 1000, før du bygger detaljer på dem.
- Lemmer som tynde streger ligner tændstikmænd. Silhuet-figurer i action: lemmer ≥ 1/6 af længden i bredde, puffer-krop ≥ 70 % af skulderbredden, hætte og hvide sneaker-såler.
- Emoji (♥ ✓ 💬) og "×" findes ikke i headless Chrome/Anton → SVG-ikoner og "&".
- To fly/objekter, der krydser samme himmelstykke samtidig, ser ud som en fejl: læg dem i hver sin tid eller højde.
- Octen-billedsøgning gav 403 igen (2026-12-09): gå direkte til YouTube-thumbnails (`i.ytimg.com/vi/<id>/maxresdefault.jpg`) og tidligere projekters assets.
- Remotion-render: brug `--browser-executable=/opt/pw-browsers/chromium_headless_shell --gl=swangle`, og sæt `--timeout=600000`, når init bygger store canvas (standard 30 s timer ud i hver fane). `continueRender` først EFTER første tegnede billede.
- Whisper-scan af ~55 s med 2 processer tager ~25 min – start den først, og byg stil/karakterer imens.
- En "tegnet person" af få primitiver ligner en klump: byg den af skraverede flader (ben, sko, krop, arme, hænder, hætte) med lys fra én side.
- Stempler/overlays må ikke dække titlen i outroen; læg dem på kanten af banderolen/objektet.
- Kamera-udsnit, der lægger en stor overskrift fra scenen bag tekstzonen (y≈200–560), gør teksten ulæselig: flyt kameraet, så overskriften er uden for zonen, eller dæmp den.
- Lange streger (flænger, ruter) uden clip/fade kan løbe ind i senere scener på samme flade – fade dem ud ved næste station.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver). På et foto: inpaint logoet væk (cv2.inpaint) før brug.
- Rigtig person + stof-linje ("Kokain … Carties"): vis IKKE kunstneren i den scene – vis genstanden alene (brillerne i et smykkeskrin).
- Scene i et lille vindue/en ramme = afvist af brugeren. Altid fuldskærm.

## Lært af de 16 (2026-12-25)

- **Kopiér referencens opbygning, ikke kun farverne.** Det, der får et klip til at ligne, er det ene faste i billedet (skoen, standeren, luppen, muren, persiennen) og måden, linjerne skifter på. Skrift og farver kommer bagefter.
- **Vælg sangen efter materialet.** Fængselsbrev passer til persiennen, Offline til telefonerne, Enzym til den grønne ild. Så kommer idéerne pr. linje af sig selv.
- **Ét klip på 10 sekunder er 4-6 scener.** 16-28 slag, og sidste ord skal være sunget færdigt før loopet.
- **Ét fælles værktøj (`f16.py`) og en kø (`klip.sh` én ad gangen i baggrunden)** gør, at næste klip kan bygges, mens det forrige renderer.
- **Rigtige fotos slår tegning, når noget er blødt:** sky, vand, hud og stof. Et foto kan laves om til ild, sten eller papir, men en tegnet sky ligner en sten.
- **Loopet skal ligge i det, der sker:** persiennen lukker, tændstikken går ud, damp dækker glasset, skoen træder ned, vejen gentager sig.
- **Noten må ikke dække ansigtet eller luppen.** Den ligger i det tomme felt lige over vandmærket.
- **Brugerens sange ligger spredt på 40 grene:** `python3 stile/hent_sang.py "navn" mappe` finder lyd og ordtider på få sekunder uden at hente grenene.

## Lært af Opslaget (2026-12-24)

- **Baggrunden skal være mørkere og roligere, end man tror.** Første væg var smuk alene, men tog opmærksomheden fra papiret. Slør farven 50-60 %, svæk fugerne, og kør look-tjek, før alle scener er færdige.
- **Mål, hvor længe hvert ord står** (`frit()` i `abg/ord.py`). Ved hurtig rap står sidste ord i en linje ofte under 0,2 s. Lad kun sidste række blive stående, til næste linje skal bruge pladsen.
- **Kør alle billeder gennem mindst én gang i lille størrelse før den endelige render.** En bid faldt på en rod af et negativt tal, som kun ramte fire billeder, og som ingen prøvebilleder havde vist.
- **Prøv mærkets egen hjemmeside, når Wikimedia er lukket** (Glock virkede; Ray-Ban og New Era gjorde ikke). Kan logoet ikke hentes, så skriv navnet som tekst. Tegn det ikke efter hukommelsen.
- **Demucs kan være lukket (429 fra Hugging Face).** Spleeter fra GitHub klarer 70 s på 3 s og er god nok til ordtider.

## Lært af 23 Kilo (2026-12-25)

- **Fotostudiet er den hurtigste vej til rigtige ting i rigtigt lys.** En ting er bygget på 10-30 linjer (højdekort eller drejet profil), fotograferet i seks lys på 1-3 minutter og kan bagefter ligge i alle vinkler under alle lamper. 20 nye ligger klar i `template/ting/oppefra/`: Richard Mille, nøgler med ægte bilmærker, toilet, musefælde, badeand, piskeris, skål, pose, container, seddelbundt, hundetegn, sovemaske, mundbind, strikmaske, Off-White-trøje, hvidløg, hjerte og den lukkede kuffert.
- **Ét sted kan bære 56 sekunder, når lyset skifter for hver linje.** Hallen, dæmpet, blåt blink, sol med palmer, lygte og røntgen føles som seks steder, selv om kufferten aldrig flytter sig.
- **Et tal, der stiger hele vejen, holder på seeren.** Sig grænsen fra start (LIMIT 23.0 KG), og ram den præcis på sangens sidste ord.
- **Røntgen er en hel stil for sig selv** (klassen `Xray` i `film.py`): det skjulte kan komme frem præcis på ordet, og våben og stoffer kan vises stiliseret.
- **Match-klip på en cirkel** (sigtekorn til skål) er den bedste overgang, vi har lavet på denne motor. Led efter to runde ting, der følger efter hinanden i teksten.
- **Lav en hel render tidligt og kig på den i fuld størrelse.** Den tager 6 minutter, og den viste fem fejl, som prøvearkene skjulte (se §BD). Regn med to gennemløb.
- **Tjek hver linjes sidste ord på den færdige film.** Synges næste linje lige bagefter, når ordet ikke at blive set. Løsningen er `_plads()` (§BD), og den kan bruges i alle motorer, der viser ordene én linje ad gangen.
- **Fotos uden konto:** StockSnap og Burst virkede, da Openverse og Wikimedia var lukket. Worldvectorlogo har Richard Mille og Off-White; begge ligger nu i logobiblioteket (246).

## Lært af Indlæser (2026-12-25)

- **En skærm bliver først til et foto, når man kan se, at det er en skærm:** tre striber pr. pixel, dybdesløring mod kanterne, fingeraftryk og støv i glasset, og et kamera, der aldrig står helt stille. Så kan en flad hjemmeside bestå look-tjekket.
- **Læg teksten på lærredet og ikke på skærmen.** Ordene er store og rene foran, og vinduerne siger vittigheden med små ord bagved.
- **Lad brugeren af skærmen spille linjen.** Musen, der klikker præcis på nøgleordet, er det, der binder ord og billede sammen. Skriv musens vej som en liste af (tid, x, y).
- **Ét kamera og vinduer i to kolonner:** hvert vindue popper op på den modsatte side af det forrige, så kameraet glider 200 px sidelæns for hver linje. Det giver tempo uden et eneste klip.
- **Ordtider med tre stemmer:** CTC på vokal og på hele mixet var enige på næsten alle ord. De seks, de var uenige om, blev afgjort af Parakeet v3 (`template/timing/README.md`). CTC'en skriver selv ingenting på denne sang, men passer alligevel teksten til lyden.
- **Rigtige kort er gratis:** OpenStreetMap giver veje og bygninger for et lille område (`template/lys/skaerm/kort.py`). Skriv "© OpenStreetMap" i leveringen.
- **Lukket den dag:** Openverse (dagens kvote), Wikimedia (for mange kald), Octen (betaling). Poly Havens 360°-fotos har rigtige huse og parkerede biler, som kan skæres ud med `pano.udsnit`.

## Lært af Pauseskærmen (2026-12-25)

- **Rigtige filmklip i én fælles farve ligner en musikvideo med det samme.** 30 klip fra ti forskellige steder hænger sammen, når alle går gennem `grad()` (navy til creme) og kun gult og rødt får lov at blive. Look-tjekket var grønt i andet forsøg.
- **Mixkit har gratis klip i HD uden konto**, men kun dem med "Mixkit Free License" må bruges (ikke "Restricted"). Hent roligt, ét ad gangen: efter mange hurtige kald lukker siden i og viser en robotspærring, og den omgås ikke. Internet Archive kan hentes i bidder med `ffmpeg -ss`, også CC0-klip fra Pixabay.
- **Ord bagved en person i levende film:** RVM (`dvd/maske.py`) giver et rent omrids på et par sekunder pr. klip. Personen skal rykkes ned, så hovedet kun dækker underkanten af ordet.
- **En lille ting, der følger med hele vejen, holder på seeren.** Logoet skal ramme hjørnet, og noten siger det fra starten. Lad det næsten ske midtvejs, og lad det ske lige før loopet. Banen looper, når antal ture på begge leder er lige.
- **"LIKE hvis den ramte" får to betydninger**, når noget rent faktisk rammer til sidst.
- **Linjens sidste ord:** `fr()` rykker det op til 0,23 s frem, når næste linje kommer lige efter, og udtoningen er 0,08 s. Målt på alle 192 ord: det korteste står fremme i 0,31 s.
- **Vent, til filen er skrevet færdig**, før den kontrolleres. En halv mp4 giver "moov atom not found".
- **Lukket den dag:** Wikimedia (for mange kald), Openverse og Octen.

## Lært af Uendeligt zoom (2026-12-25)

- **Overgangen kan være hele idéen.** Hver linje skulle være *en ting, der kan sidde på den næste* (etiket, urskive, klistermærke, brød, vindue, ryg, sejl, brik, kalenderblad, frimærke). Så kom billederne næsten af sig selv, og slutningen forklarer hele filmen.
- **Alt i to trykfarver gør 16 fremmede fotos til én verden.** Gør fotoet til mængden af blæk (`tryk.blaek`), læg prikker på, og lad streg og skrift bruge samme blæk. Tag de to farver fra musikvideoen.
- **Zoomet skal ske i ryk på linjens første ord** (0,7 s), og så drive langsomt. Jævn fart hele vejen kan ikke læses.
- **Ordene ligger som tomme omrids og bliver fyldt ud på ordet.** Så kan man læse linjen i ro, og ordet er stadig præcist.
- **Se hver overgang i syv billeder ved siden af hinanden,** før hele filmen renderes. Det fandt alle fejlene: hoppende hjerte, ur-visere over hele skærmen, papirkant i et rundt hul.
- **`lever.sh` skar sidste billede af** (`-shortest`), når lyden var kortere end et helt billede. Rettet: den bruger nu hele billedlængden.
- **Prikker og korn fylder:** crf 26,5 gav 54 MB, `-crf 29 -preset medium` gav 30 MB, og man kan næsten ikke se forskel.
- **Parakeet hører kun 12 af 104 ord, når der bliver sunget jysk og melodisk.** Tjek i stedet ordtiderne ved at klippe hver halve linje ud præcis ved tiderne og lade Whisper lytte: rammer teksten de rigtige stumper, så passer de. Og sammenlign ordtider fra vokalen med ordtider fra hele mixet (103 af 104 lå inden for 0,10 s).
- **Et færdigt logo-bibliotek kan have det forkerte firma.** "Evergreen" var et softwarefirma; rederiets logo kom fra evergreen-marine.com.
- **En kopi af koden, der ligger uden for repoet, skal have `SKILL=` sat**, ellers finder den ikke skillets mapper.

## Lært af Pilotbriller (2026-12-25)

- **Ét sted at være skarp giver ro.** Baggrunden må være hvad som helst, når den er sløret (skive på 44 px, ikke en blød Gauss) og alt det vigtige ligger i to små glas. Look-tjekket var grønt på alle fem tal, selv med 32 forskellige verdener.
- **"Hver linje er et par" er en regel, der finder på billederne selv:** to vinduer, to ure, to papegøjer, to taster, to hjul. Led efter en regel af den slags i hver ny idé.
- **Regn én ting ud i 3D i numpy/numba i stedet for Blender.** Den kan drejes frit og får rigtigt genskin fra en HDRI. Hele filmen tog 9 minutter på fire kerner (ca. 1,2 sekund pr. billede i alt). Blender blev kun brugt til støvlerne.
- **Ordene kommer i fokus** (uskarp til skarp på 0,11 s) i stedet for at hoppe ind. Det er roligt og kan bruges igen, hvis idéen handler om at se.
- **Nøgleord må aldrig ligge oven i hinanden:** er der under 0,5 s til næste linje, så ud på 0,08 s og væk 0,06 s før.
- **Overgangen "foer":** glasset, skærmen eller vinduet viser næste linje lidt før resten af billedet skifter. Højst 17 % af scenens længde.
- **Kig covers igennem i fuld størrelse.** Et af dem havde et lille våben trykt ved stregkoden. Det blev dækket.
- **Send en fil, telefonen kan hente:** crf 23 gav 82 MB, crf 26,5 gav 32 MB, og de to kan næsten ikke kendes fra hinanden. Brug `lever.sh ... 26.5`, når der er korn i billedet.
- **Brug ikke `sed -i` på `HUKOMMELSE.md` i roden:** det gør genvejen til en almindelig fil. Ret filen i skillet.
- **Et modul må ikke hedde `faelles.py`:** ting-mappen har allerede et.
- **`skia` mangler tit libEGL i en ny container:** `apt-get install -y libegl1 libgl1`.

## Lært af Guldfiskeposen (2026-12-25)

- **Én gennemsigtig ting bærer en hel video.** Når vandet bryder lyset, skifter indholdet i tingen, hver gang noget bevæger sig bagved. Der skal ikke klippes: kat, haj og bil bliver til nye billeder bare ved at være der.
- **En løbende joke holder folk fast.** Prismærket skifter på næsten hvert nøgleord og kommenterer linjen. Find en fast lille ting af den slags i hver idé.
- **Et rigtigt foto kan svømme.** Klip dyret ud, og bøj billedet som et bånd i dybden. Det er meget mere ægte end en 3D-model og tager 0,01 sekund.
- **Vend aldrig et fladt dyr langsomt.** Hurtig vending på 0,2 s, hovedet først, og lidt sløring.
- **Skift afstand, når stedet er det samme.** Otte forskellige størrelser og pladser på posen gjorde, at en enkelt optagelse ikke blev kedelig. Første udkast stod stille i ti sekunder midtvejs, og det kunne ses på arket.
- **Et ark med 16 billeder pr. halve film finder næsten alle fejl** på 30 sekunder: mærket oven i vandmærket, logo på bagsiden, for små BOOM.
- **Skær aldrig fire rækker tekst ind i én blok.** Nøgleordet bliver for lille. Højst tre rækker, og gerne ét kæmpe ord pr. slag i omkvædet.

## Lært af Ekstratoget (2026-12-26)

- **En trukket form, der lyder kedelig, bliver god, når den får en grund.** "Delt skærm" blev til togvinduer: seks klip ad gangen, uden at det føles delt.
- **Ordet i titlen kan være det halve af et andet ord.** Ekstra → ekstratog. Prøv altid at sætte noget foran eller bagved titlen (-tog, -nummer, -time, -udgave).
- **Stop er lige så vigtige som fart.** Toget holder ved stationen og for rødt. De to steder huskes bedst.
- **Lad kameraets rejse være den eneste overgang.** 17 vogne gav 33 linjer uden et eneste klip. Hver vogn har sin egen form (runde øjne, porte, dobbeltdækker, skydedøre), ellers ligner linjerne hinanden.
- **Ramme klippets hændelse på ordet:** skriv (tid i sangen, tid i klippet) og ikke bare en start. Øjet åbner på *ah*, proppen springer på *li'*.
- **Hurtig rap: vis hele linjen svagt fra start.** Så må sidste ord gerne kun være tændt i 0,2 s.
- **Mixkit: tjek licensen på hvert klips egen side.** 37 af 104 undersøgte klip var "Restricted" og må ikke bruges, især næsten alt med syning og mode. De 67 frie står med nummer og titel i `template/lys/tog/eksempel/kilder.json`, og de 37 forbudte også. Ét opslag hvert sjette sekund; ved 429 stop.
- **Gamle undervisningsfilm hos Internet Archive (Prelinger, public domain) har det, de gratis klipsider mangler:** hænder, der syr, måler og klipper, i flotte gamle farver. Hent kun de sekunder, der skal bruges, med `ffmpeg -ss … -i URL -t 7`.
- **Mål kameraets bevægelse, før hele filmen renderes:** hvor mange pixels flytter et punkt midt i billedet sig fra billede til billede? Skifter det retning på ét billede, er der et ryk, og det ses ikke på et kontaktark. En nøglebane (PCHIP) lander brat, så den skal glattes over cirka 0,1 s.
- **Vognene bygges én gang som plader** (2 minutter), og så tager et billede kun ca. 1 sekund.

## Lært af Vejrudsigten (2026-12-26)

- **Et rigtigt kort er en færdig verden.** OpenStreetMap har hvert hus med højde. Solens stilling giver skyggerne, og så er dag, nat, flod og gråvejr kun tal. København ligger færdig i `template/lys/vejr/kbh/`, så intet skal hentes.
- **Overpass:** `overpass.openstreetmap.fr` er hurtig. `kumi` svarer tit 504, og `overpass-api.de` er blokeret. `out tags geom` taber relationernes ringe (søer og store bygninger), så de hentes for sig med `out geom`.
- **Dæmp verdenen, ikke tingene.** 70 % farve, mørkere og uskarp væk fra midten. Look-tjekket klager stadig over detaljer, men tingen står klart.
- **Skyggen til skriften skal regne sig selv ud.** Mål lyset i den øverste tredjedel, og sænk det til samme niveau i hvert billede. Så virker creme skrift både i sol og nat.
- **Rigtige skyer:** klip dem ud af en himmel fra Poly Haven efter, hvor blå himlen er. Hvid sky på lys bund kræver et blåt felt bag.
- **Efterhoppet skal være en andel af faldhøjden** (5,5 %), ellers hopper ting på skærmen vildt.
- **Tal i teksten kan få en uskyldig dobbeltbetydning:** 9'er = 9 grader, syv *na* = syv dage. Så vises våben ikke sammen med en rigtig person, og linjen er stadig bogstavelig.
- **Shopifys fotoarkiv (Burst) svarer 429 efter to søgninger.** Tag StockSnap i stedet, og lad Burst være resten af dagen.
- **En del kan gå ned midtvejs, og filmen bliver alligevel samlet, bare for kort.** Her manglede 17 billeder lige før loopet, fordi en variabel kun fandtes, når papiret var synligt. `byg.sh` tæller nu billederne i hver del og siger præcis, hvilken der skal køres om. Prøv altid et stillbillede for hver halve takt hen over loopet før renderingen.
- **Et kæmpe Å (over 300) skal have 24 px ekstra luft op til linjen over**, ellers rører ringen bogstaverne (`tekst.py` i `vejr/eksempel/`).
- **Tjek, at fotos af rapperen er den rigtige.** Alle covers på navnet ZK var andre kunstnere.

## Lært af Klippet ud (2026-12-26)

- **Tag en linje på ordet, og lad den styre hele videoen.** "De andre de skal fjerne sig" blev til en saks, og titlen blev til det, man ser i hullet. Så skal hver scene kun svare på ét spørgsmål: hvad bliver klippet ud, og hvad er bagved?
- **Sort-hvidt foran og farver bagved gør 24 forskellige fotos til én verden.** Fotoene behøver ikke passe sammen, for printet, kornet og lampen er ens.
- **Et hul er den nemmeste ærlige måde at vise rapperen på.** Han er hele tiden et foto bag papiret, aldrig sat ind i et sted, han ikke har været.
- **Fotoets baggrund kan farves om, så alle billeder af rapperen passer sammen** (`person()` i `klippet/eksempel/film.py`): blåt studie, cover med bogstaver og skumring blev alle til rav.
- **Se fotos af mennesker igennem, efter farven er væk.** Lysegrå leggings ligner nøgen hud i sort-hvid.
- **960 px brede fotos er nok**, når de bliver til print med korn. StockSnaps download-knap afviser robotter efter nogle få hentninger, og så skal den have ro.
- **Hurtig rap: hele linjen på tre rækker i ét billede.** Delt i to blokke stod seks ord under 0,2 s. `klippet/eksempel/ordtjek.py` (tid fra ordet til blokken er væk) finder dem på få sekunder.
- **Loop gennem et hul:** det første billede ligger bagved og bliver regnet for tiden *t - T*, så lys og kamera fortsætter helt uden hop. Lyset fra hullet skal være slukket, når dykket er slut.

## Lært af Løgnedetektoren (2026-12-30)

- **Skriv spørgsmålet over linjen.** En almindelig linje bliver sjov, når den er et svar: *Har du følelser for hende?* / *I don't catch feelings* / LØGN.
- **Én Blender-ting renderet én gang pr. lampe** giver frit lys i hele filmen: lampe, rød, hvid, blå, orange og strejflys lægges sammen i koden. Lyspladerne fylder kun 4 MB i `pak.py`s format, så gem dem i skillet.
- **Render først de grove plader, og byg hele filmen på dem.** De fine tog længst tid af alt. 9-12 prøver er nok, når støjfilteret er slået til. Nye prøvebilleder bruger de fine, så snart de er færdige.
- **Mål læsetiden, før du renderer.** `loegn/ordtjek.py` fandt 35 ord under 0,3 s. Sæt sideskiftet tættere på næste ord og gør rykket kortere (0,13-0,25 s), så er det løst uden at flytte et ord.
- **Skia gemmer farver ganget med gennemsigtigheden.** Læs fladen med `alphaType=kPremul`, ellers bliver blege ting lysere end papiret.
- **Et foto som bølgelinjer** (`loegn/sving.py`) er stærkt til masker, øjne og profiler. Træk lys fra huden før omsætningen, ellers bliver ansigtet en grå flade.
- **Når kameraet kører ned på knapper og skilte, så se vandmærkets stribe for hvert andet billede i bevægelsen**, ikke kun hvert 25.: flyt til siden først og op bagefter, så lyset går uden om mærket.
- **Å har en ring, der rammer linjen over.** VÅGEN, SÅ'N og ÅBNEDE skal have ca. 1,35 x skriftstørrelsen op til linjen over. Er kun få billeder forkerte efter renderen, så lav kun dem om med `film.py del fra til`, og sæt stykkerne sammen igen.
- **En kunstner med maske skal blive ved med at have den på.** Vælg billeder med maske, bagfra eller silhuet.

## Lært af Uroen (2026-12-30)

- **Fagordet for en ting kan være hele idéen.** Hjertet i et ur hedder *uroen*. Slå delene op i et leksikon, før idéen vælges.
- **To mennesker kan være to dele af samme ting.** Viserne DIG og MIG kan mødes, falde, gå fra hinanden og støde sammen, uden at der skal tegnes en figur.
- **Se hele kontaktarket efter udsnit, ikke kun efter fejl.** Første udgave havde hele uret i billedet i 27 sekunder. Hver linje skal have sit eget udsnit.
- **Ægte metal uden Blender:** højdekort, normaler, børsteretning og et spejlet lys, lagt i lag (`uro/motor.py`). 0,8 s pr. billede, og hele filmen tog cirka ti minutter med fire processer.
- **Skilte, plader og tal i et nærbillede havner let bag teksten.** Regn ud, hvor de lander på skærmen, før kameraet lægges fast.
- **BiRefNet er for langsom uden grafikkort** (over fire minutter pr. billede). isnet i `stile/rapper.py` klarer det på et par sekunder.
- **Look-tjekket måler også korn som uro.** "Rolige flader" bliver lavt, når der er filmkorn og læder. Gå efter kanter, farver og kulører, og se på arket.

## Lært af Uden for billedet (2026-12-30)

- **Handler sangen om noget falsk, så vis begge sider i samme kamera.** Først det flotte, så sandheden udenom. Reglen er lært på to sekunder, og svaret er nyt hver gang.
- **Slutningen må gerne have et hjerte.** Vittighederne bærer det meste, men det, man husker, er sedlen fra mor.
- **Kør en tekst-kontrol før renderen:** alle ord talt op mod sangen, og hvor længe de står. Den fandt otte ord, der var forsvundet ved en rettelse (`udenfor/napoli/tjek_ord.py`).
- **Hukommelsen, ikke processoren, er grænsen ved mange fotolag.** Fire processer med alle verdener blev slået ihjel. Glem de verdener, der er færdige (`HUSK=2`), og del filmen i sammenhængende stykker.
- **Render og fil:** 1636 billeder tog 20 minutter med fire processer (hurtige træk koster op til 12 delbilleder), og crf 26 gav 40 MB.
- **Mål sløringen på kameraet selv.** Faste tre delbilleder gav dobbelte kanter i hurtige træk. Nu bestemmer farten antallet, 1 til 12.
- **Flyt vigtig tekst uden om vandmærket**, før hele filmen bygges. Det ligger ved y = 1445 fra 2026-12-30 (før: 1000).
- **Et kunstnernavn på Deezer kan være flere personer.** Fem af de 23 fundne billeder til Maluda var andre folk. Her er kun coveret brugt.

## Lært af Hotelfacaden (2026-12-29)

- **Et ord, ingen kender, må gerne få en verden.** Linjen før *Shen Mao* er *hotel*, så det er navnet på skiltet. Sig til brugeren, at det er en tolkning.
- **Et sted, der selv er et gitter, kan vise alt**, og det bliver ved med at være ét sted. Overgangen er bare vinduer, der skifter.
- **Skift mellem helt tæt på og langt væk.** 6400 prikker er kun spændende, fordi man lige har set, at der bor nogen i dem.
- **Rapperens ansigt i grove prikker skal beskæres tæt**, og der må ikke være hænder eller briller foran. Kan han ikke kendes på et halvt sekund, så brug et rigtigt trykt foto (her et banner, der ruller ned og blafrer).
- **Pressefotoet på Deezer kan være en anden med samme navn.** Kundo findes flere gange. Kun billeder fra hans egen musikvideo er brugt.
- **Look-tjekkets tal kan tage fejl af et gitter.** Vinduesrækker tæller som streger. Se på arket, og ret dét, der er uroligt for øjet.
- **Frys koden, før renderen starter** (`cp -r template frys/ && ln -s $PWD/assets frys/assets`: sedlerne ligger i `assets/`, og uden dem går delen ned). Så kan README og eksempler rettes imens.
- **Vinduer og korn fylder.** crf 24 gav 99 MB, og crf 28 gav 42 MB med de samme detaljer i ansigtet (`lever.sh navn lyd ud.mp4 28`). Hele renderen tog 16 minutter med fire processer.

## Lært af Ledningen (2026-12-29)

- **Tag titlen helt bogstaveligt først.** *Music all over her body* gav hele videoen: musikken ligger på hendes krop. Det er en stærkere idé end 20 gode enkeltbilleder.
- **Én ting, der kan bøjes, kan være alt.** Kablet er pære, flamme, hjerte, løve og hus. Så er der altid ét stærkt billede ad gangen, og overgangen er tingen selv.
- **Giv tingene et forhold.** L og R er de to i sangen. Fordi de er med hele vejen, bliver "I lost my love to the party" til en historie uden en eneste person.
- **`link.py` kan tage fejl af en lyric-video.** Den sagde "musikvideo", men linket var en andens lyric-video. Se på de tre billeder, før de bruges.
- **Tjek tempoet sample for sample, når sangen er lavet på maskine.** Bassen gentager sig efter to takter med 0,0 ms forskel, så gitteret er fast, og finjustering på vokalen gjorde det kun dårligere.
- **Et rigtigt klip af en danser kan blive til stof og tråd** (`billedbroderi` og `bleg` i `template/lys/ledning/`). Rækkerne skal ligge fast på stoffet, ellers ligner det støj.
- **`SK=.5` og `ark.sh` giver 48 prøvebilleder på 18 sekunder.** Hele filmen kan ses igennem i små billeder flere gange, før den bliver renderet.
- **Læg skiftet mellem over og under bag en ting.** To halve kabler, der mødes frit, giver en skarp kant.
- **Én fejl kræver ikke hele filmen om.** Kun den del, fejlen ligger i (1/12), blev lavet om, delt i fire stykker på hver sin kerne og samlet igen med `ledningen_del/l.txt`: under to minutter i stedet for 14.
- **Zoomer kameraet ud, kommer nabostedet ind i teksten.** Flyt kameraet samme vej som historien (ned mod huset, han kom fra), så øverste tredjedel er tom.

## Lært af Gul streg (2026-12-29)

- **Søg efter fotos, der mangler noget.** Tom hånd, tom bænk, fisker uden fisk, 12,50 kr. på kontoen. Så har tegningen et sted at være, og linjen fylder selv hullet. Et flot foto, der allerede viser det hele, er sværere at bruge.
- **Når alt er sort-hvidt, er det første farvefoto et højdepunkt.** Gem farverne til det sidste omkvæd.
- **Store fotos fra Pexels uden nøgle:** websøg "pexels <engelsk ord> black and white", tag tallet sidst i adressen, og hent `images.pexels.com/photos/ID/pexels-photo-ID.jpeg?auto=compress&cs=tinysrgb&w=2200`. Kør det roligt, ét ad gangen (`template/lys/fedtstift/eksempel/hent.py`).
- **Et rigtigt foto kan blive til pennestrøg i den rigtige rækkefølge** (`fedtstift/traek.py`: stregtegning, skelet, strøg). Det ligner en hånd, der tegner, i stedet for et billede, der toner frem.
- **Klip fri uden at løbe tør for hukommelse:** BiRefNet med `enable_cpu_mem_arena=False` og én proces pr. billede, cirka 20 sekunder hver.
- **Alt i historien skal gå op bagefter.** Pengene fløj ud af mobilen, men millionen stod der stadig. Spørg ved hver joke: hvad står der på skærmen, når den er slut?
- **Færre ting på slaget.** Ti sedler på *tjep* var rod. Én seddel pr. *tjep*, stor og på vej ud mod os, kunne ses på en mobil.
- **Lange scener skal klippe på takten i samme foto.** Hunden og smilet stod 2-3 sekunder i samme udsnit og føltes døde. Total, tæt på, total på hvert andet slag gjorde det levende uden et nyt billede.
- **Byg alle scener færdige i 6 fps-ark** (`select=not(mod(n,6))`, 14 × 5 små billeder), før filmen renderes sidste gang. Det tager sekunder, og man ser både rytmen, dækkede ord og scener, der står stille.
- **`byg.sh` læser film.py, når hver del starter.** Ret ikke i filmen, mens den kører, medmindre scenen ligger i en del, der ikke er begyndt.

## Lært af Plænen (2026-12-28)

- **Lad ét materiale være både lærred og historie.** Græsset kan vise et foto, bære teksten og fortælle, hvem der har været der. Så behøver videoen ingen klip: alt gror, visner, bliver trådt ned eller blæser væk.
- **Det samme billede to gange er stærkere end to nye.** "Her med dig" i solen med tomme omrids og "her med mig" om natten med blomster i dem er pointen i hele videoen.
- **Lav pladerne én gang, og regn resten i numpy.** Tre plader af plænen (stråene op, trådt til den ene side, trådt til den anden) tog 13 minutter i Blender. Bagefter koster hvert billede cirka ét sekund, også når alt ændrer sig.
- **Rapperens foto i et andet materiale virker med det samme,** når ansigtet er mindst 600 px bredt, og lyset i fotoet er strakt fra helt mørkt til helt lyst. Under 400 px kan ingen se, hvem det er.
- **Læg vandmærkets plads ind i planen fra begyndelsen** (y 1415-1475 fra 2026-12-30). Skilte og lister skal have luft dér, ellers står der to ting oven i hinanden.
- **Lodtrækningen må ændres på ét punkt, når sangen siger det:** et fyrtårn i mørke passer ikke til en sommerpark, og videoen før var også mørk. Skriv hvorfor.
- **`skaerme.sms` og `opkald` har hver sit klokkeslæt.** Sæt det samme på begge.


## Lært af Batteriet (2026-12-27)

- **Del filmen op i takter, og giv hver takt én hændelse.** 32 takter blev til 32 skud, og så skrev tælleren sig selv. Den fortæller også seeren, hvor langt der er igen.
- **Titlen og kunstnerens navn kan være varens navn.** "Shooter Gang · STJERNESKUD · 32 SKUD" ligner et rigtigt nytårsbatteri. Prøv det med andre: et øl, en parfume, en slikpose.
- **Kør `eksempel/ordtjek.py`, før filmen renderes.** Syv ord var tændt i under 0,2 s, og det blev først opdaget midt i renderingen. Hele linjen i ét billede på to-tre rækker løser det.
- **Stærkt lys æder farven.** Er det farven, linjen handler om, så giv tingen højst halvdelen af lyset.
- **Spejling i vand vender tingen om, og det kan være en pointe:** 👎 på himlen blev til 👍 i vandet.
- **Figurer af prikker skal være fyldt ud.** Kun et omrids kan ikke genkendes på et kvart sekund (`fyldt` i `fyr.py`).
- **Et foto kan ikke vælte.** Skal en kasse falde, så lad den blive kastet op og ud af billedet.
- **Kun de berørte dele skal renderes om.** En rettelse midt i renderingen: stop de dele, der er ramt, behold resten, og saml de 12 bidder til sidst.
- **NASA's billedarkiv (`images-api.nasa.gov`) er offentlig ejendom og virker her:** rumdragt, månen, skibe, raketter i stor størrelse.

## Lært af En omgang til (2026-12-30)

- **Tag gulvene ned til coverets to farver, før scenerne bygges.** Rigtige gulve i hver sin farve (sand, trælameller, turkise fliser, parket) ser flotte ud enkeltvis, men sammen er de dobbelt så farvede som referencerne. To farver og én accent samlede hele filmen på fem minutter.
- **Match-cut på form i stedet for klip:** når hovedtingen altid er samme størrelse på samme sted, kan alle skift ske i selve tingen. 29 skift, ingen gentaget to gange i træk.
- **Små fotostudie-billeder slår fulde 3D-scener.** 37 ting blev fotograferet i to slags lys på 20-60 s hver, og så er hele filmen 2D-sammensætning på 0,3 s pr. billede. Ting, der drejer, skal have solen fra fire sider.
- **Tjek hvert skift indeni med fire billeder.** Halvgennemsigtige overblændinger afslører sig som spøgelser: to ringe, to koøjer. Lad den nye ting vente, til den gamle står på kant.
- **Skias `toarray()` er ikke ganget med alfa.** (Hvide klatter i stedet for bobler.)
- **iNaturalist har dyr i høj opløsning med CC BY** (`api.inaturalist.org/v1/observations?photo_license=cc-by&taxon_name=…`), når Openverse og Wikimedia svarer 429.

## Lært af Oplysningsfilmen (2026-12-30)

- **Gamle oplysningsfilm har næsten alt, en rapsang nævner,** også cigar, betjent, dommer, forbryderfoto, frisør og sladder. Søg med `oplysning/soeg.py`, lav ét ark af hele filmen (et billede hvert 6. sekund), og find så sekundet på et tættere ark. 25 film på en halv time.
- **Et 4:3-klip fylder 9:16, når det løber ud i overbelyst hvidt foroven** (sort om natten). Så er der ro til teksten, og ingen ser, at billedet slutter.
- **Opskalering på CPU: brug bf16 og `channels_last`, så går den fra 6,6 s til 1-2 s pr. billede.** Fire processer med én tråd hver. Bland 28 % almindelig opskalering i, ellers bliver ansigterne til plastik.
- **Kør lige billeder først og så ulige.** Så kan hele filmen ses på ark, længe før opskaleringen er færdig.
- **Korn er uro for look-tjekket.** Samme billede: 0,03 med fuldt korn, 0,34 uden. Halvér kornet, før du laver motivet om.
- **Tjek vokalens tider mod mixet også inden for en linje.** 226 af 234 ord passede, men "Sent om natten" lå 0,2-0,6 s for tidligt i den rene vokal. Et spektrogram på 3 s afgjorde det.
- **Se vandmærket sammen med det, der lander,** ikke kun med teksten: fire mærkater rørte y 1445. `vaerktoej/stribe.py` laver striben og hele filmen på ark på et halvt minut.
- **Mål, hvor længe hvert ord står, før du renderer.** I hurtig rap stod 31 ord under 0,34 s, mest rimordene (*BARS* 0,16 s). `laesbar()` i `oplysning/eksempel/film.py` lader linjen stå, til den næste begynder, og rykker de sidste ord højst 0,2 s frem. Bagefter står alle i mindst 0,3 s.
- **`rev` går i ring på æøå her.** Brug python til at klippe slutningen af linjer.

## Lært af Spar es (2026-12-31)

- **Når coveret er hele stilen, så find dets regel.** Her er det "alt skifter farve ved stregen". Én maske og XOR gav 22 scener, der alle ligner coveret.
- **Teksten må være skåret i den modsatte farve af det, den ligger på.** Så kan den læses overalt, også mens stregen drejer.
- **Læg et foto som tryk på papiret:** på hvidt bliver lyst til bart papir, på sort bliver mørkt til bart papir. Så hører pressefoto, arkivfoto og AI-billeder sammen i ét udseende, og AI kan ikke ses.
- **En person, der er for svær at klippe ud, kan klippes med GrabCut** ud fra en grov hætte og skuldre (manden med esset).
- **Udgangen skal være slut, når den næste scene begynder.** Lav et ark med seks billeder før og fem efter hvert skift. Det viste med det samme, hvor noget forsvandt for tidligt.
- **Ild hører til på sort, og bag personen.**
- **Gem et stort billede af hver nøglescene i lineært lys,** så er outroens kort filmens egne billeder uden ekstra arbejde.
- **Slå fremmede ord op** (somali, arabisk, spansk), før scenen vælges. *Lago*, *akrapa*, *walaalo* og *suego* gav fire af de bedste billeder.

## Lært af Tændstikkerne (2026-12-31)

- **Tjek grenene igen lige før render.** Reglerne kan være blevet nyere, mens der bygges. Her var vandmærket flyttet, og det blev set 3 minutter inde i renderen.
- **Giv to ens ting hver sit lille kendetegn.** Guldbriller (fra coveret) og øreringe var nok til, at to tændstikker er et par i 16 scener.
- **Coverets farver kan være rollerne.** Himlen blev til ham og det røde til hende, og derfor kunne de samme to slags hoveder tegne coveret til sidst.
- **Slutbilledet er det samme, som begynder:** tæt på er det to hoveder, langt fra er det rapperen. Ét zoom på 1,5 sekund bærer hele finalen.
- **Et måleinstrument i siden** (termometeret) giver alle scener en fælles historie uden at fylde: 32 px bredt, og tallet hopper, når linjen gør.
- **Lyset skal komme fra tingen.** Hver flamme har sin egen lampe i regnestykket, så skygger og træ flytter sig, når den blafrer.
- **Mål læsbarheden på det lyseste billede** og ikke på et pænt et. Kontaktarket med ét billede pr. 0,4 s fandt de tre steder, hvor teksten druknede.

## Lært af Uden chauffør (2026-12-31)

- **AI-billeder med grønne ruder er den hurtigste vej til referencernes udseende.** 20 plader på 768x1344, og alt det, der bevæger sig (gaden, musikvideoen, skærmen, rattet, lyset), ligger bag eller ovenpå. Fem ud af fem på look-tjekket.
- **Se efter mærker på hvert AI-billede, før det bruges.** Brugeren så den opdigtede stjerne på rattet, før videoen var færdig. Med et foto af den rigtige bil som `ref` fik de næste billeder den rigtige stjerne af sig selv.
- **Et rigtigt foto kan skilles ad i lag:** bed AI'en om at fjerne én ting og lade resten være. Forskydningen var 0,2 px, så lagene passer oven på hinanden.
- **Skriv, at øverste tredjedel er mørkt loft,** så står teksten rent i alle skud.
- **Se efter små mærkelige figurer i AI-billeder.** I køen gik en person med vinger midt på vejen. Den blev malet over, før billedet blev til et klip.
- **Kornet igen:** 0,030 gav for lidt ro på look-tjekket (0,23), 0,017 gav 0,32.
- **Et ord, der kommer igen, må gerne være en ting, der falder ned:** duftetræet kom syv gange, hver gang med en ny farve og en ny dag, og de gamle blev hængende i spejlet.
- **AI-klip af kørsel får tit deres egen visker eller dråber undervejs.** Se klippet billede for billede, og brug kun den rolige del, langsomt (`glat()`), med vores eget zoom frem mod horisonten (`gade_ren()`). Så kører gaden også fremad hen over loopet.
- **Et AI-klip kan miste ting fra startbilledet.** Hunden mistede sin kasket. Det gjorde ikke noget her, men en ting, der bærer vittigheden, skal lægges på bagefter.
- **Noten toner ind på 0,2 s,** så loopet ikke hopper.
- **Mørk pletten bag vandmærket,** når det står på noget lyst og stribet (kølergitteret), i stedet for at flytte det.

## Lært af Modlyset (2026-12-31)

- **Lav alt om til lysstyrke, og giv det farve til sidst med coverets egen farvekurve.** Et foto, en optagelse, en 3D-hånd, en seddel og et bogstav hører sammen med det samme, fordi de har det samme lys og de samme farver. Det er den hurtigste vej til "hele stilen" fra et cover med ét stærkt lys.
- **Silhuetter fra rigtige optagelser:** del billedet med lyset i nabolaget (`matte()` i `modlys/forbered.py`), så er kun omridset tilbage, og vores eget lys kan stå bag.
- **Et ord som lampe skal have et skarpt bogstav og et blødt mørke bag.** Uden mørket drukner det. Med en hård kasse ligner det undertekster.
- **Rødt lys skal dø ud i mørkerødt.** Ganges alle tre farver ens ned, bliver det gråt i hver overgang (`daemp()` i `modlys/overgang.py`).
- **Mål, hvor længe hvert ord står tændt, før du renderer.** Kør scenerne uden at tegne, saml ordtiderne, og skriv alle ord under 0,24 s. Det fandt ti ord, som ingen ville have set på et ark.
- **Et ord, der bliver til et andet, når ét bogstav tænder** (LYS → LYST), er stærkere end et billede ved siden af.
- **Tjek altid `byg.log` for MANGLER.** To dele stoppede på et navn (`p`), der blev brugt to gange, og prøvebillederne kunne ikke vise det, for fejlen lå i den del af koden, der kun kører ved render.

## Lavede videoer på denne gren

- 2027-01-01: Kundo, Lamin - North Face · Nordvæggen (en dunjakke er et bjerg, lynlåsen er liften, ord af sne, musikvideoen kastet op på sneen, én tagning). Motor: `template/lys/nordvaeg/`.
- 2027-01-02: Kidd - Buongiorno · Silkeklædet (sangen er et trylleshow, og coverets gule firkant er et silkeklæde regnet ud som rigtigt stof; 22 tricks i mørkeblåt og creme, kun klædet er gult; til sidst er det mærket på Kidds egen jakke; 55,4 s = 30 takter ved 130 BPM, looper). Kode: `template/lys/silke/`.
- 2027-01-02: Jonathan - Fake det · Vippekortet (hele videoen er ét riflet vippekort: den falske side i farver, den sande i sort-hvidt, og kortet vipper på ordet; hund med skilt, kompas, løg, røntgen, gebis, kulissehus; 25 kort skriver titlen; 56,3 s = 30 takter ved 128 BPM, looper). Kode: `template/lys/vippekort/`.
- 2027-01-02: TopGunn - Dejlig · Bjælken (coveret klippet i papir, og den sorte censurbjælke bliver til briller, læbestift, dør, stilet, hank, bageplade, narrehue, telefon og saks; hun er et papirportræt, han er raster, og deres ansigter deles og byttes; 55,2 s, omkvæd 1 og vers 1). Kode: `template/lys/bjaelke/`.
- 2027-01-01: Branco, Stepz, Gilli, Benny Jamz - Liv$til · Dashcam'et (samme natlige tur hvert år siden 2006 i én tagning; rigtig film af veje i sort-hvid med ét rødt, skilte i meter, ting på ruden, viskeren tørrer året væk, og kortet overskriver 2006; 55,58 s = 22 takter) · `template/lys/dashcam/`
- 2027-01-01: Kundo - Bedrag · Synsbedraget (hver linje er et rigtigt synsbedrag, der afslører sig på ordet; profilen fra coveret bliver til en vase, et ord findes kun i bevægelse, hjertet er sedler og til sidst ham selv; 23 synsbedrag, koldt sort-hvidt, kun det ægte er varmt) · `template/lys/synsbedrag/`
- 2027-01-01: Ukendt Kunstner - Feelings · Månetrykket (hun er månen, rigtige japanske træsnit trykt igen plade for plade på washi, ord sorte i månen og hvide udenfor, den udskårne træblok) · `template/lys/maanetryk/`
- 2026-12-31: Anton Westerlin, Lamin, Ozzy - Entré · Modlyset (coveret er hele verdenen: publikum i silhuet i rød røg foran ét scenelys, ordene er lyset, seks optagelser, fem fotos og rapperne på storskærm, 30 scener og 14 slags overgange, 55,57 s = 25 takter ved 108 BPM, looper). Motor `template/lys/modlys/`
- 2026-12-31: Jamaika - Bandolero · Spar es (coverets spillekort er hele verdenen, sort ark oven på hvidt; pressefoto, rigtige fotos og syv AI-ting trykt på papiret, 22 scener uden klip, 55,20 s = 92 slag ved 100 BPM, looper). Projekt: `bandolero/`, motor `template/lys/spar_es/`.
- 2026-12-31: ZK - Udsigt · Møntkikkerten (alt set gennem en møntkikkert til 20 kr., 19 fotos, 8 optagelser og ZK's egne videoer bag samme glas, kikkerten er et foto i lag med ansigt, 42 scener, 57,03 s = 24 takter ved 101 BPM, looper). Projekt: `udsigt/`, motor `template/lys/moentkikkert/`
- 2026-12-31: D1ma - Losses · Flipbogen (rigtig film og fotos tegnet om med blyant, ti sider i sekundet, koldt papir og ét varmt lys gennem huller i siden, 33 scener og 12 slags sideskift, 55,73 s = 36 takter ved 155 BPM, looper). Motor `template/lys/flipbog/`
- 2026-12-31: Benny Jamz, Gilli - Orange Freestyle · Det orange ark (papirklip med rigtige skygger, ét orange ark fra Strøget til Orange Scene i Roskilde, 18 steder på ét papirpanorama, ét kamera uden klip, nat fra beat-skiftet, 53,83 s ved 135 og 149 BPM, looper). Motor `template/lys/papir/`
- 2026-12-31: Ukendt Kunstner - Hele dagen · Vejmanden (manden på A39-skiltet arbejder i 27 danske vejskilte med refleksfolie foran 16 rigtige optagelser, undertavler, 27 skift, 54,30 s = 76 slag ved 84 BPM, looper). Projekt: `hele-dagen/`, motor `template/lys/vejmand/`
- 2026-12-31: Benny Jamz - Vi varme · Tændstikkerne (to tændstikker er parret, termometeret tæller, og 13.000 svovlhoveder er coveret; alt i numpy og numba, 21 scener med 15 slags overgange, 54,27 s = 26 takter ved 115 BPM, looper). Projekt: `vi-varme/`, motor `template/lys/taendstik/`.
- 2026-12-31: Shooter Gang - Hverdagsting (anden udgave) · Uden chauffør (hele hverdagen fra bagsædet af en Mercedes-AMG, der kører sig selv; brugerens foto gjort til nat, AI-billeder med grønne ruder, AI-klip, Safeman og Stjerneskud i spejl og ruder, duftetræ på *hverdagsting*, fartkameraet FØRER: INGEN, nikkehund på *ironi*, en ny chauffør i omkvæd 2; 56,73 s = 26 takter ved 110 BPM). Bedt om igen med fem referencer. Projekt: `template/lys/chauffoer/`, §BV.
- 2026-12-30: Shooter Gang - Hverdagsting · Oplysningsfilmen (ægte oplysningsfilm fra 1950'erne, 35 klip fra 25 film, én rød Dymo-mærkat på alt det unormale, humlebi på cigaren, garantibevis på brormands ord, coverets seddeltæller i et fjernsyn fra 1961; ca. 45 skift, 56,73 s = 26 takter ved 110 BPM, looper gennem hvidt lys). Bedt om 55 s. Projekt: `template/lys/oplysning/`, §BU.
- 2026-12-30: Suspekt, Lukas Graham - Søndagsbarn · En omgang til (Don Domingos bestilling er en *omgang*: alt i teksten er en rund ting på samme sted i skarp sol, og hver ting bliver til den næste uden klip; 32 scener, 29 skift, 56,00 s = 28 takter ved 120 BPM, looper: hele vers 2 og de to "Roder rundt"). Bedt om 55 s; 56 for ikke at skære sidste ord over. Omkvædet er ikke med. Coverets to farver (midnatsblå og hvid) og gul. Suspekts pressefoto er med i en Canon-linse på *se mig*, og coveret er etiketten på LP'en. Brugeren har ikke svaret endnu. Motor og film: `template/lys/rundt/`, opskrift §BT.
- 2026-12-30: D1MA - I Know · Løgnedetektoren (papiret kører op af en gammel løgnedetektor set oppefra, spørgsmål og svar, nålespor af rigtige fotos, SANDT og LØGN i lamperne, SPORT og COMFORT som knapper, stjernehimmel gennem huller i papiret, blindtryk på *uden spor*, ind gennem døren; 54,7 s = 104 slag ved 114 BPM). Projekt: `template/lys/loegn/`, §BS.
- 2026-12-30: Noah Carter - Vis dit hjerte · Uroen (ét ur i ægte metal, Noah på skiven, viserne DIG og MIG, tælleren går mod *hun vågner*, låge i brystet og ned i værket; 54,6 s = 33 takter ved 145,17 BPM, alt spoler baglæns til billede 0). Projekt: `template/lys/uro/`.
- 2026-12-30: Maluda - Napoli · Uden for billedet (hver linje er en flot story fra Italien, og kameraet trækker sig ud af telefonen til toiletbræt, pizzeria, stueplante og rod; varmt lys inde, koldt udenfor, kun rødt har farve; mor og far skriver, 0 likes, seddel på køleskabet; 54,5 s = 30 takter ved 132 BPM, looper gennem flyvinduet). Projekt: `template/lys/udenfor/napoli/`, §BQ.
- 2026-12-29: Kundo - Shen Mao · Hotelfacaden (ét hotel om natten med 6400 vinduer, der hver er en billedprik og tæt på et rigtigt værelse; Kundos smil i vinduerne og på et banner; én flyvetur uden klip; Blender til skilte, tv, stol, gondol og meteor; 56,5 s = 28 takter ved 118,96 BPM, 0:57,4-1:55,9 med én takt klippet ud). RAPFRADK, "POV: du har booket et værelse på Hotel Shen Mao", LIKE/FØLG/SKRIV i vinduerne. Motor: `template/lys/hotel/`, noter: `shen-mao/`.
- 2026-12-29: Finn Askew - Music All Over Her Body · Ledningen (ét hvidt høretelefonkabel på rigtigt denim, set oppefra i én tagning; på ordet bliver det til pære, flamme, ringe, hjerte, g-nøgle, løve, hus, bil og guitar; danser fra en rigtig film, bleget og broderet; iPod med singlens cover; Blender kun til de små ting; 55,7 s = 18 takter ved 77,5 BPM). MUSICFRAMES, "POV: you gave her the left earbud"
- 2026-12-29: Benny Jamz, Kesi - Tjep · Gul streg (rigtige sort-hvide fotos fra Pexels og musikvideoerne, én gul fedtstift tegner det, der mangler; Danske Bank 12,50 kr.; bus 5C med vinger; filmstrimmel, hvor tegningerne bliver til farvefotos; helt nyt klip på næsten hver linje; ingen Blender; 55,2 s)
- 2026-12-28: TopGunn - Kongens Have · Plænen (en rigtig plæne set lige oppefra, uden klip; portrættet, krammet, Danmark og en løvinde gror i græsset; hans fodspor og skygge er rigtige, hendes er stiplede og bliver fyldt med tusindfryd; to døgn i lys; Blender kun til plænen og fodbolden; 55,4 s = 24 takter ved 104 BPM, 1:18,0-2:13,4). RAPFRADK, "POV: du venter stadig på hende i parken", LIKE/FØLG/SKRIV på en huskeseddel. Motor: `template/lys/graes/`, noter: `kongens-have/`.
- 2026-12-27: Shooter Gang - Stjerneskud · Batteriet (nytårsbatteri med 32 skud, ét pr. takt; rigtige fotos lyst op af gnister over våd asfalt og havn; Blender kun til kassen; tæller SKUD 01/32-32/32; 54,1 s = 32 takter ved 142 BPM, 0:40,7-1:34,7). RAPFRADK, "POV: 32 skud, og alle rammer teksten", LIKE/FØLG/SKRIV på tre batterier. Motor: `template/lys/fyr/`, noter: `stjerneskud/`.
- 2026-12-26: Artigeardit, KESI - Er Her · Klippet ud (sort-hvide papirfotos, en saks klipper de andre ud på ordet, og han er i hullet; 24 scener; HER er selv huller, og kameraet dykker igennem til første billede; 55,2 s = 23 takter ved 100 BPM, 0:09,63-1:04,83). RAPFRADK, "POV: hun har klippet de andre ud", LIKE/FØLG/SKRIV på bagsiden af fotoet. Motor: `template/lys/klippet/`, noter: `er-her/`.
- 2026-12-26: ZK - Solskin · Vejrudsigten (ZK som vejrvært i papirklip foran hele København med 148.771 rigtige huse; hver linje sit eget vejr; syv *na* = syv dage; 56,47 s = 24 takter ved 102 BPM, 0:21,75-1:18,2). Motor: `template/lys/vejr/`, noter: `solskin/`.
- 2026-12-26: Kesi - Ekstra · Ekstratoget (ét kamera langs et nattog uden klip, hvert vindue er et rigtigt filmklip; stopper ved MIN EGEN BY og for fire røde signaler; bliver til en ring om månen; 53,33 s = 32 takter ved 144 BPM, looper: anden halvdel af omkvædet og hele vers 1). RAPFRADK, "POV: dine venner står aldrig af", LIKE/FØLG/SKRIV på tre ruder.
- 2026-12-25: Emil Stabil - Boom Boom Boom · Guldfiskeposen (en guldfisk i en pose vand på én snor, uden klip; posen bliver til et hjerte og slår på *boom*; snoren knækker på *gå*, superlim på *fast*; 54,37 s = 116 slag = 29 takter ved 128 BPM, looper: vers 1, broen, halvt omkvæd og vers 2). RAPFRADK, "POV: du vandt den eneste ene i Tivoli", LIKE/FØLG/SKRIV på prismærker.
- 2026-12-25: Tobias Rahim, Andreas Odbjerg - Stor Mand · Uendeligt zoom (kameraet trækker sig ud hele vejen, 15 billeder i hinanden, uden klip; blå kuglepen og gul på papir, Jylland, Evergreen, Grønnegade, åen, Den Sidste og Aarhus; 55,89 s = 136 slag = 34 takter ved 146 BPM, looper: vers 1, broen og det første omkvæd). RAPFRADK, "POV: du danser med en stor mand for første gang", LIKE/FØLG/SKRIV. De to er med som tryk fra musikvideoen. Kode: `template/lys/zoom/`.
- 2026-12-25: Benny Jamz - Pilot · Pilotbriller (alt er sløret i røg, og kun gennem en guldbrille er verden skarp; 32 verdener, hver linje et par, ordene kommer i fokus; 55,20 s = 92 slag = 23 takter ved 100 BPM, looper: omkvædet fra anden linje og hele vers 1). RAPFRADK, "POV: du låner Benny Jamz' pilotbriller", LIKE/FØLG/SKRIV som gavemærkater. Rapperen er med som et billede fra musikvideoen og fire covers. Støvlerne er eneste Blender-ting. Kode: `template/lys/briller/`, projekt: `pilot/`.
- 2026-12-25: Willev - Undervuderet · Pauseskærmen (en undervurderet film på DVD; 30 rigtige filmklip og 17 fotos i navy og creme, 50 scener, DVD-afspilleren udfører linjen, og logoet rammer hjørnet på slag 130; 54,63 s = 132 slag = 33 takter ved 145 BPM, looper: vers 1, broen og første halvdel af omkvædet). RAPFRADK, "POV: du venter på, at den rammer hjørnet", LIKE/FØLG/SKRIV. Rapperen og coveret er ikke med. Kode: `template/lys/dvd/`, projekt: `undervuderet/`.
- 2026-12-25: D-Block Europe, Central Cee - Overseas · 23 Kilo (én åben aluminiumskuffert på check-in-vægten set lige oppefra; alt i sangen bliver pakket ned på ordet, og tallet stiger fra 0.0 til præcis 23.0; røntgen, toilet, bagagebånd, polaroids af de tre fra musikvideoen; 56,5 s = 64 slag = 16 takter ved 68 BPM, looper: hele omkvæd 2 og sidste vers). Kode: `template/lys/kuffert/`.
- 2026-12-25: Volkan - Bimmer Eller Benza · Indlæser ("Og vi venter" = en bilannonce, hvor billedet loader hele sangen på en skærm i ægte pixels; ét kamera uden klip, 20 vinduer og hændelser på ordet, BMW og Mercedes med de ægte mærker, det rigtige kort over Vestre Fængsel; 55,2 s = 92 slag = 23 takter ved 100 BPM, looper: hele verset og omkvædet). RAPFRADK, "POV: du venter på din drømmebil", LIKE/FØLG/SKRIV. Rapperen er ikke med. Projekt: `bimmer-eller-benza/`.

- 2026-12-25: De 16 · ét klip på 9-12 sekunder efter hver af brugerens referencer, på brugerens egne sange: Stepper (Plakaten), Halloween (Neonbyen), Tidligt op (Duggen), Hot (Tanken), Nik & Jay (YouTube 2012), Drama i gården (Billedbogen), Outside (Muren), 100 % (Projektoren), Fængselsbrev (Persiennen), Ingen introduktion (Lysbordet), Love Over Money (Navy streg), Offline (To telefoner), 16 (Natlejligheden), Pull Up (Revet fotokopi), Enzym (Grøn ild), Sugo (Bagruden). Alle looper. Kode: `template/lys/de16/`, opskrift §BA.
- 2026-12-24: D1ma, Vc Barre - Come my Way · Magneten ("Come my way" = en rød magnet på et sort bord; 170.000 jernspåner samler sig til Vc Barres foto, en Mercedes, et æsel, en galakse, Muybridges hest og titlen, og rigtige ting ligger ovenpå; 40 skift, 55,13 s = 125 slag ved 136 BPM, looper: hele Vc Barres vers, D1mas vers og omkvædet, og introen som bro tilbage). Svensk og dansk: RAPFRADK, "POV: alt kommer din vej". D1ma er silhuetten fra coveret "Tom Indeni", og linkets cover er med som en ting, der bliver revet over og samlet af et lyn. Magneten er eneste Blender-ting. Brugeren har ikke svaret endnu. Projekt: `come-my-way/`, motor: `template/lys/magnet/`.
- 2026-12-24 aften: Prøveklip, 36 sekunder · Seks stile til med rigtigt lys, nummer 7-12 (Fotoautomaten, Overheaden, Vaskemærket, Forstærkeren, Skrivemaskinen, Dråbebrevet) på seks af brugerens sange. Ikke en hel video. Kode: `template/lys/eksempel2/`, opskrift §AY.
- 2026-12-24: Quando Rondo - ABG · Opslaget (ABG = "anybody can get it" = et opslag med 17 riv-strimler på en mur om natten; alt sker med papir i ét kamera uden klip; 20 linjer, 24 scener, 54,53 s = 20 takter ved 88 BPM, looper: "Ray Bans" til "my clip filled up"). Engelsk: MUSICFRAMES, "POV: anybody can take one", LIKE/FOLLOW/COMMENT. Rapperen er tre rigtige fotos kørt gennem en kopimaskine, med briller og studenterhue tegnet på med tusch. Brugeren har ikke svaret endnu. Projekt: `abg/`, motor: `template/lys/opslag/`.
- 2026-12-24: Benny Jamz, Gilli, Kesi - Hajde · Skyggehånden (hele filmen er skyggerne af to hænder på en solbeskinnet væg, og de rører ved rigtige ting: iPhone, Rolex, stikkontakt, kalender, ring, plaster; 21 scener, 20 overgange i selve lyset, 54,67 s = 23 takter ved 101 BPM, looper: omkvædet, hele første vers og de tre takter før omkvædet). Tre billeder fra musikvideoen er med som print og lysbilleder, og farven er coverets lyserøde. Kronen er eneste Blender-ting. Brugeren har ikke svaret endnu. Projekt: `hajde/`, motor: `template/lys/skygge/`.
- 2026-12-24: Prøveklip, 36 sekunder · Seks nye stile med rigtige billeder og rigtigt lys (Mørkekammeret, Køleskabet, TV-muren, Vandpytten, Sandet, Søgelyset) på seks af brugerens sange. Ikke en hel video. Kode: `template/lys/`, opskrift §AV.
- 2026-12-24: Gilli, Kesi, Sivas - Rica · Piñataen (alt, sangen nævner, er en piñata, der bliver slået i stykker på slaget; ordene er skåret i papirflag hen over en malet gård, rapperne som papirklip fra Deezers pressefotos, 27 scener, 27 overgange, 55,00 s = 22 takter ved 96 BPM, looper: Gillis vers og "Åh mami", omkvædet og Kesis vers; Sivas' eget vers er ikke med). Coveret (strandfoto) er ikke brugt, selv om lodtrækningen sagde "som en ting". Projekt: `rica/`.
- 2026-12-23: Ukendt Kunstner - Mand over bord · Bordet sejler (et værtshusbord er et skib på havet, set lige oppefra; ægte træ, hav og 46 ting fotograferet i seks lys, ordene skåret i træet og fyldt med øl og vin, rapperen som papirklip, 29 scener, 29 overgange, 56,73 s = 26 takter ved 110 BPM, looper: omkvæd 1 fra "Jeg prøver' stik' i de hoes" til "Ja" + sangen fra 3. omkvæd til "matros"). Projekt: `mand-over-bord/`, opskrift §AT.
- 2026-12-24: Branco - Ingen introduktion (4x4) · Lysbordet (efter Holy Moly; filmstrimler, dias og lup på en hvid lysplade, 24 stop uden et eneste klip, 34,3 s = 20 takter ved 140 BPM, looper: verset to gange + starten på omkvædet til "ku' ikk' engang finde mig selv"). Projekt: `template/lys/lysbord/`.
- 2026-12-24: Node - Pull Up · Revet fotokopi (efter Top Boy; 16 sider med saks, raster og neongule laps, 28,8 s = 16 takter, looper). Projekt: `template/lys/fotokopi/`.
- 2026-12-24: Lamin - 100 % · Projektoren (efter Gadepenge; 22 billeder kastet op på en sort væg, 30,0 s = 16 takter, looper). Projekt: `template/lys/projektor/`.
- 2026-12-23: D1ma - Moonlight, coverversionen · Knoglefolket (coverets knoglemand og kæreste i hvid blyant på sort papir, coverets halvmåner er parenteser om ordene, 32 scener, 31 overgange, 54,47 s = 27 takter ved 119 BPM, looper). Samme lyd og ordtider som Karaokemånen. Projekt: `moonlight-cover/`.
- 2026-12-23: D1ma - Moonlight · Karaokemånen (rigtige farvefilm fra 1937–1961 + NASA's måne som hoppende bold, 35 skud, 34 overgange, 54,47 s = 27 takter ved 119 BPM, looper). Bagefter bad brugeren om, at stilen bygges ud fra coveret, når linket er et cover; det gælder fra og med Jesu Blod. Projekt: `moonlight/`.
- 2026-12-23: Ukendt Kunstner - Jesu Blod · Den røde tråd (stilen er bygget ud fra coveret, som brugeren bad om; 2D-streg i mørkeblå, hvid og vin, 25 scener, 22 overgange, 56,00 s = 28 takter ved 120 BPM, looper: vers 1 fra "Hvis harddisken" til "på hovedet"). 56 og ikke 55 s, fordi 27½ takt giver et skævt loop. Projekt: `jesu-blod/`.
- 2026-12-23: Ukendt Kunstner - Lige nu · Løvblæseren (efterårsblade på ægte belægning set lige oppefra, ordene blæses fri; 2D med fotos og udklip, 20 scener, 55,17 s = 20 takter ved 87 BPM, looper: omkvædets fire første takter + vers 1 uden de fire første linjer). Projekt: `lige-nu/`.
- 2026-12-23: Sondergaard - Chat Freestyle · Andedammen (lysmaling over en å om natten, chatten er badeænder; ægte 360°-foto + udklip, 35 scener, 54,63 s = 33 takter ved 145 BPM, looper: omkvæd 1 + verset + omkvæd 2, uden den talte intro og sidste gentagelse). Lodtrækningen gav først en gammel stil ("Skærmtid"); den blev trukket om, fordi brugeren samme dag to gange bad om en ny stil hver gang. Projekt: `chat-freestyle/`.
- 2026-12-23: Benny Jamz - Kold Sport · Alt er kort (samlekort på sort is, tegnet i skia + covers som udklip, ingen 3D, 24 scener, 55,23 s = 26 takter ved 113 BPM, looper). Projekt: `kold-sport/`.
- 2026-12-23: Dangho, Doller - Vender i Morgen · Vaskekælderen (ægte ting som plader fra Blender/Cycles, 29 scener, 55,23 s, sangen 1:20–2:15, looper). Projekt: `vender-i-morgen/`.
- 2026-12-22: Ukendt Kunstner - Langt væk · Neonlys-film (3D, 54,5 s). Projekt: `langt-vaek/`.

## Lavede videoer på andre grene

- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: King Von, Lil Durk - From The Hood · Gips & Guld (ægte 3D i Blender/Cycles, v2: 55,5 s med loop, vandmærke og engelsk outro, sangen 1:36–2:31). Projekt: `videoer/king-von-from-the-hood/`, stil-skill: `gips-og-guld-lyric-stil`.
- 2026-12: NorthSideBenji - Left Hollywood · Den levende seddel (canvas graverings-motor, pengeseddel/intaglio, 17 scener, 57,4 s = 21 takter, looper: finalen lander i åbningens hele seddel; brugeren bad om 55 s, men verset fra "I'll use you as a focal point" til "But for now" fylder alene 54,7 s, så det blev 21 takter – sig det og tilbyd 55 s-version). Projekt: `benji-left-hollywood/` i repoet.
- 2026-12: King Von - Don't Want to Be Me · Natkridt (canvas kridt-motor, fortovskridt på våd asfalt, én karré + 18 stationer, 55,08 s = 28 takter, looper: kameraet kører én gang rundt om karréen og lander i åbningens kridt-portræt). Brugeren bad om 55 s: hook 2 + hele verset til "bad news, huh?" = 28 takter = 55,08 s. Projekt: `kingvon-dont-want-to-be-me/` i repoet.
- 2026-12: Pop Smoke - Got It On Me · Rosevinduet (canvas glas-motor, blyindfattet farveglas, 2 lancetter med 25 medaljoner + rosevindue, 53,925 s = 20 takter = hook 1 + vers 1, looper: kameraet stiger én periode op ad vinduet til næste rose, og hook 2 starter lige efter med samme lyd). Brugeren bad om 55 s; 53,9 s er det naturlige loop – tilbød 55 s-version. Projekt: `popsmoke-got-it-on-me/` i repoet.
- 2026-12: Ukendt Kunstner - Uden Dig · Solkopien (canvas cyanotypi-motor, solkopier på et valnøddebord i eftermiddagssol, 16 stationer + rekvisitter, 55,958 s = 19 takter = intro-takt + vers 1 til hookens "uden dig?", looper: kameraet kører én periode ned ad bordet og lander i åbningens portræt; "Hva' sku' jeg gøre uden solskin?" følger lige efter i sangen). Brugeren bad om 55 s; 55,96 s er 19 hele takter. Hans Philip som tonet cyanotypi-portræt (Deezer-foto), note "Send den til den, du ikk' ku' undvære". Projekt: `ukendtkunstner-uden-dig/` i repoet.
- 2026-12: Ndotz - Embrace It · Blik-jackpotten (canvas blik-motor, litograferet blik-spilleautomat med 12 paneler på et hjul, 54,259 s = 26 takter à 2,0869 s = intro-takt + hook + vers til "Only you, and me", looper: hjulet lander på jackpot-plakaten igen, og "Homebody" følger lige efter i sangen). Brugeren bad om 55 s; 54,26 s er 26 hele takter. Ndotz er halvtone-tryk på en blikplakat (Deezer-foto), note "POV: this hook lives in your head". Projekt: `ndotz-embrace-it/` i repoet.
- 2026-12: Ndotz - Embrace It (edit v2) · Voksprintet (canvas stof-motor, afrikansk voksprint, 14 stykker stof + portræt-stof, samme timing og lyd som v1 = 54,259 s, looper: sidste stof kastes ind som portræt-stoffet, farverne vaskes tilbage til voks, og banneret går fra EMBRACE IT tilbage til NDOTZ). Brugeren skrev bare "New style" → tilstanden "ny stil, samme timing". Note "POV: she bad and you like this". Projekt: `ndotz-embrace-it-v2/` i repoet.
- 2026-12: Dave & Tems - Raindance · Det gyldne regnmaleri (canvas maler-motor, olie-impasto, 15 scener, 55,8 s = 33 takter, looper: finalen ender i åbningens cover-himmel; vers 1 + Tems' pre-hook, outro oven på de sidste to linjer). Projekt: `dave-raindance/` i repoet.
- 2026-12-10: D1ma - Offline · Natsejlads (Remotion/SVG, én tagning rundt om en sejlbåd i måneskin, 55 s præcis). Projekt: `d1ma-offline/` i repoet.
- 2026-12: Gilli, Atypisk, Kesi - Kærlighed · Kirkevinduet (Remotion, glasmosaik, én verden + kamera-rejse, 55 s). Projekt: `gilli-kaerlighed/` (repo `oy1111/---`). v2 = samme video med lyrik-videos-dk-finish (bob/weave/drift, drop-shake, ord-slam, exit, støv, løftet sort, SFX, KESI-skilt).
- 2026-12: Mas - Småting · Lang lukketid (Remotion, lang-eksponerings-natfoto gennem en søger, 25 scener, præcis 55 s = vers 1 + hook ×2; Måne-intro udeladt). Projekt: `mas-smaating/`.
- 2026-12: Chrome!, Skomager - Timberlands · Skomagerens Nat (Remotion, malet 2,5D-SVG, 13 scener, 55 s = omkvæd + vers 1). Projekt: `timberlands/` i repo `---`.
- 2026-12: Gilli, Kimbo - Bagmand · Vandmærket (Remotion, pixel-kobberstik, 20 fuldskærms-scener, 55 s). Projekt: `gilli-bagmand/`. Motor gemt som `templates/remotion-gravure/`.
- 2026-12: Lamin - Enzym · AIRBRUSH-TRØJEN (Remotion/SVG, 90'er-airbrush på sort bomuld, 20 scener, 56,3 s; ønsket var 55 s, men sidste linje + outro kræver 56,3). Projekt: `lamin-enzym/` i repoet.
- 2026-12: Benny Jamz, Noah Carter - Outside · Oliemaleriet / Impasto-hjørnet (Remotion + canvas-penselstrøgsmotor, 21 scener, 59 s; bedt om 55 s). Projekt: `outside-benny-jamz/`.
- 2026-12-09: Benny Jamz, Gilli - Chicagenhagen · Graveret Seddel (Remotion + canvas-motor, 55 s, hook → vers 1 → hook). Projekt: `chicagenhagen/` (repo-rod).
- 2026-12: Larry - 16 (v2) · Seddel-gravure i 3D-lag med 6 overgangstyper (portal/flip/curl/strips/stamp/dolly). Composition `LarryV2`.
- 2026-12: Larry - 16 · Seddel-gravure (Remotion, kobberstik-filter, 23 scener, 55 s, fuldskærm). Projekt: `larry-16/`.
