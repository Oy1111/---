# Repo: danske lyrik-videoer (TikTok 9:16)

- Svar altid på dansk.
- **Brugeren bruger repoet fra flere konti.** Find de nyeste regler først: arbejdet ligger på mange `claude/*`-grene. Find grenene med de nyeste commits, og læs deres `CLAUDE.md`, `HUKOMMELSE.md` og `stile/README.md`, før du går i gang. Er noget nyere end det, der står her, så flet det ind. Den nyeste besked fra brugeren vinder. Regler, hukommelse og skills ligger også på standardgrenen (brugeren sagde ja 2026-12-24 kl. 09.48), så en ny konto starter med dem. Videoernes egne mapper ligger på `claude/wizardly-keller-wr68uf`: `git fetch origin claude/wizardly-keller-wr68uf && git checkout FETCH_HEAD -- MAPPE`.
- **Brug skillet `lyrik-videos-dk` automatisk, hver gang** (brugeren 2026-12-23: "gør så jeg ikke skal bruge kommando, men så den altid bruger det skill"): når brugeren sender en sang, en sangtekst, et link, et cover eller en referencevideo, eller beder om en lyrik-video eller et edit. Brugeren skal aldrig skrive en kommando. Brug repoets udgave, `.claude/skills/lyrik-videos-dk/SKILL.md`. Kontoens plugin-udgave (`lyrik-videos-dk:lyrik-videos-dk`) kan være ældre.
- **Alt gemmes i skillet.** Hukommelse, stil-liste, lodtrækning, idébank, greb og byggeklodser ligger i `.claude/skills/lyrik-videos-dk/`, og alle stil-skills ligger ved siden af i `.claude/skills/`. `HUKOMMELSE.md` og `stile/` her i roden er genveje derind. Læs `HUKOMMELSE.md` før hver video, og skriv alt nyt i skillet bagefter: ønsker fra brugeren samme dag, og lærdom, stil og nye byggeklodser efter hver video (rutinen står i SKILL.md §0c).

## Hver video er sin egen verden, og nogle af dem er papirklip (brugeren 2026-12-31 om formiddagen, nyeste, med fem videoer)

- Brugeren: **"Vi enig om du laver for hver video såen forskellige nye ideer og såen ligesom har nogen er papercut og andre er noget helt andet forstår du"**. De fem videoer er fem forskellige verdener: papirklip med en rød snor (Mocro Maniacs), coverets hav (Udsigt), en boligblok som spilleautomat i papir (RamDenMil), én mand foran et publikum (Oke) og rapperne skåret fri på en scene (Hvadsaa).
- **Papirklip er nu sit eget udseende i lodtrækningen**, ca. hver 6. video. Er der gået seks videoer uden, bliver chancen tre gange så stor. Resten er noget helt andet, og samme udseende kommer ikke igen i de næste tre videoer.
- **Papirklip er ikke flad tegning.** Det er kraftigt papir i lag, klippet med få lige snit, med synlig tykkelse, svagt korn og en skygge ned mod højre, i sort, creme og grå med én farve. Bogstaverne er klippet ud ét for ét. Rapperen er et rigtigt foto i raster med hvid klippekant. Mål og greb: skillets `references/reference-katalog.md`, sæt Ø.
- **Én ting går gennem hele videoen og skifter arbejde på hver linje**, og den kommer fra sangen. Tag ikke snoren eller spilleautomaten, de er brugt.

## Ægte mærker på alt (brugeren 2026-12-23 kl. 21.32, nyeste, med 16 billeder)

- **Brug altid de rigtige logoer og mærker, på alle ting og i alle stile:** Mercedes-stjernen, BMW- og Audi-mærket sidder på selve bilen, Rolex på uret, Gucci, Louis Vuitton og Nike på tøjet, og Netto, Lidl, 7-Eleven, MobilePay, Instagram og Spotify ser ud som i virkeligheden. 248 logoer ligger klar i `template/ting/maerker.py`. Mangler et: `python3 stile/logo.py find "navn"`. Tegn aldrig et opdigtet mærke, når der findes et ægte.
- **Danske penge og en dansk automat:** rigtige 1000-, 500-, 200-, 100- og 50-kr.-sedler (`seddel.py`), mønter (`udklip.moent`) og Danske Banks hæveautomat med kort ind, pinkode og sedler ud (`automat.py`). Sedler er altid i bevægelse, skrå eller buede, aldrig en flad kopi.
- **Find billeder af rapperen:** `python3 stile/rapper.py "Navn" mappe --link YOUTUBE`. Den henter pressefoto, covers og billeder fra musikvideoen, finder ansigterne og kan klippe personen fri. Vis rapperen som et billede i videoen (plakat, klistermærke, projektor, halvtone, papirklip).
- **3D er i orden på enkelte ting i alle stile:** et logo, der drejer, en mønt, en seddel, en telefon. En hel video må kun ligne 3D, når brugeren selv siger det (se længere nede).
- **Siger teksten Nørrebro, så skal det ses på ordet:** bus 5C med "5C NØRREBRO" i ruden, S-togsskiltet, gadeskiltet Nørrebrogade eller det gule byskilt (`bil.tegn(..., visning='bus')`, `skilte.station`, `gadeskilt`, `byskilt`). Det samme med andre bydele og byer.
- De rigtige ting fra brugerens billeder (Mercedes, BMW, Rolex, Nokia 3310, iPhone, hævekort, girokort, mønter, maske) ligger klippet ud i `template/ting/maerker/foto/`. Oversigten med eksempler er skillets `template/ting/README.md`.

## Klip fra musikvideoen og AI-video (brugeren 2026-12-31 lige efter midnat, nyeste, med fem referencer)

- Brugeren: **"kan du ikke gøre så den også kan generare ai videoer … så den altid generere videoer hvis den har brug for det … gør så den ikke bruger såën videor men så den bruger også videoer fra musikvideoen hvis sangen har musikvideo"**.
- **Har sangen en musikvideo, så brug klip fra den i videoen, hver gang:** `python3 stile/musikvideo.py "Kunstner - Titel" mappe`. Den finder den selv og henter 30 sekunder i 1080p. Findes den ikke, så brug billeder af rapperen (`stile/rapper.py`). Klippene er et billede i videoens verden, i samme farver og korn.
- **Skal en linje vise noget, som hverken musikvideoen eller et foto har, så lav et AI-klip, uden at spørge:** `python3 stile/ai_video.py plan.json mappe`. Det sker her på maskinen, gratis og uden konto. Start det i baggrunden, så snart scene-planen er skrevet. 3-8 klip i en hel video.
- **AI-billeder til plader og startbilleder:** `python3 stile/ai_billede.py plan.json mappe`. En rude, et spejl eller en skærm laves grøn og skæres ud, og en video lægges bag. Den kan også rette i et foto (`ref`).
- **Se efter mærkerne på hvert AI-billede** (brugeren 2026-12-31 om natten: "KAN DU SE BIL LOGOEDE HER DU SKAL LAVE TIL MERCEDES / LIGESOM HER"). AI finder på falske logoer. Brug et rigtigt foto af den rigtige bil som plade, eller læg det ægte mærke ovenpå.
- **Et menneske eller dyr tæt på må ikke ligne AI** (brugeren 2026-12-31 om hunden bag rattet: "lav det så det er en releastisk chafør … så det ikke ligner ai"). Brug ét foto-ægte billede, en rigtig optagelse bagved og vores egen bevægelse, aldrig et AI-klip: skillets `references/ai-video.md` §3c.
- **Aldrig AI af rapperen selv eller andre rigtige mennesker.** Tekst, logoer og penge er altid vores egne, aldrig AI.
- **Ingen gamle arkivfilm** som i Hverdagsting, medmindre brugeren siger "Oplysningsfilmen" eller beder om gammel film.
- Er der AI-klip i, så sig til brugeren, at "AI-genereret indhold" skal slås til i TikTok. Alt om det: skillets `references/ai-video.md`.

## Linket og coveret (brugeren 2026-12-23 kl. 19.23)

- **Kig altid på det YouTube-link, brugeren sender:** `python3 stile/link.py LINK mappe`. Den henter coveret og tre billeder fra selve videoen og siger, hvad det er. (YouTube selv er blokeret her, men billederne kan hentes.)
- **Coveret må gerne blive til hele verdenen, ca. hver 6. gang** (brugeren 2026-12-30, nyeste, med videoen Molo, Benny Jamz – Udsigt: "så den laver stil fra sang coveret ligesom her"; hvor tit er Claudes bud, brugeren har ikke sagt et tal). Coverets ting er hovedpersonerne, coverets bund fylder skærmen, og ord og mærker bliver skrevet i coverets eget materiale, som skummet efter jetskierne. Opskrift, mål og værktøj: skillets `template/lys/cover/README.md`. Siger brugeren "brug coveret" eller "som Molo": `python3 stile/vaelg_stil.py --brug "coveret"`.
- **Resten af gangene styrer coveret ikke stilen** ("du skal ikke hele tiden bruge coveret til at lave en stil … det skal du kun gøre nogle få gange", 2026-12-23). `vaelg_stil.py` trækker coverets rolle hver gang:
  - **slet ikke:** videoen har sin egen verden;
  - **farverne:** 2-3 farver fra coveret og en helt anden idé;
  - **som en ting:** et billede af coveret er med i videoen, fx som plade, plakat, mobil, klistermærke eller første og sidste billede;
  - **hele stilen:** coveret bliver hele verdenen som i Udsigt. Ca. hver 6. video, og aldrig hvis en af de sidste 3 var det.
- **Er der en rigtig musikvideo, så brug klip fra den** (brugeren 2026-12-31, nyeste; før var det "kun nogle gange"). Hvordan de er brugt, skifter fra video til video. Er de 30 sekunder ikke nok, må brugeren gerne sende videoen som fil.
- Ansigt, krop og handling på rigtige mennesker ændres ikke realistisk. Masker, kroner og lignende tegnes tydeligt som tegning, strik eller papir ovenpå. Våben og stoffer aldrig i hånden på en rigtig person.

## Ordet kommer op som tingen selv (brugeren 2026-12-23: "behold som du gør nu, men tilføj noget mere")

- **Siger teksten Lidl, Netto eller Aldi, kommer skiltet op præcis på ordet.** Det samme med Mercedes (bilen tegnet i videoens egen stil), Nørrebro (gaden), penge (danske 1000-kr-sedler, der bøjer og flyver som rigtige), regninger, ure og kæder.
- **Lad noget fysisk ske med tingen:** en hånd tørrer duggen af ruden, en maske rulles op række for række, vandet stiger i bagruden, seddeltælleren tæller op, muren bygges.
- **Skift materiale fra video til video:** papirklip, foto, træ, glas og dug, voks, stof, skærm, tegning. Alt det nye i referencerne står i skillets `references/reference-katalog.md` (sæt R til X), og selve grebene er målt i `references/reference-teknik.md`. Alt det færdige står i `template/ting/README.md`.

## De 16 stile er lavet og gemt (brugeren 2026-12-25, nyeste)

- Brugeren: **"du skal lave alle de 16 ikke kun 3 også gem dem ned alle sammen så den har det [i] hukommelsen også laver den en ny idé og ny stil for hver edit, men først lav lige alle de 16"** og **"også lav kun sådan 10 sec klip af alle de 16"**.
- **Alle 16 er lavet som klip på cirka 10 sekunder og sendt**, hver bygget præcis efter sin reference: 1 Plakaten (2 Steppers), 2 Neonbyen (den maskerede figur), 3 Duggen (Knokler hårdt), 4 Tanken (Blændet af Penge), 5 YouTube 2012 (Ukronede Konger), 6 Billedbogen (Branco Cypher), 7 Muren (Jer), 8 Projektoren (Gadepenge), 9 Persiennen (Jalousi), 10 Lysbordet (Holy Moly), 11 Navy streg (For Livet), 12 To telefoner, 13 Natlejligheden (Højhuset), 14 Revet fotokopi (Top Boy), 15 Grøn ild (Frk. Escobar), 16 Bagruden (Carmon 47). Billedet af dem alle er `stile/de-16.jpg`.
- **Siger brugeren et af navnene, "nummer 7" eller "som Top Boy":** `python3 stile/vaelg_stil.py --brug "nummer 7"`. Rene numre er altid de 16. Samme stil, men en ny idé fra den nye sang. Overblikket er skillets `references/de-16.md`, og koden er `template/lys/de16/`.
- **Fra nu af får hver ny edit en helt ny stil og en helt ny idé.** Brugeren igen 2026-12-25 kl. 01.06: **"gem alt. men husk lav en ny stil og ny ide for hver ny edit"**. Lodtrækningen giver kun materialer, der aldrig er brugt, heller ikke i de korte klip. De 16 er målestokken for, hvor flot det skal være, og ikke en liste at gentage.
- **Beder brugeren om "10 sec klip"**, så lav ét klip på 9-12 sekunder med 4-6 scener, som looper, med note, vandmærke og LIKE/FØLG/SKRIV ligesom i de lange. Ellers er en edit ca. 55 sekunder.
- Sange fra andre konti og grene: `python3 stile/hent_sang.py "navn" mappe`.

## "Som de her videoer" betyder præcis den stil (brugeren 2026-12-24, kl. 23.01)

- Brugeren om klippet med nummer 7-12: **"NEJ LAV PRÆCIS SÅEN I DEN STIL SOM VIDEOERNE OGSÅ LAV IGEN"** og **"Gem alt ned"**.
- **Sender brugeren videoer og siger "lav sådan nogen", så byg udseendet direkte efter en bestemt af dem:** samme slags billede, lys, farver, skrift, placering, tempo og overgange. Læg et prøvebillede ved siden af referencens eget billede, og ret, til de to ligner hinanden. En ny idé "i samme ånd" er ikke nok. Det går forud for "ny stil til hver edit", når brugeren selv peger på videoerne.
- **Tre af referencerne er bygget efter mål og lavet som hele videoer** (sendt 2026-12-24 om aftenen): **Projektoren** (som Gadepenge, Lamin – 100 %), **Revet fotokopi** (som Top Boy, Node – Pull Up) og **Lysbordet** (som Holy Moly, Branco – Ingen introduktion). Motorerne ligger i skillets `template/lys/projektor/`, `fotokopi/` og `lysbord/`, hver med mål i px og en hel video som eksempel. Siger brugeren "som Top Boy" eller navnet: `python3 stile/vaelg_stil.py --brug "top boy"`. De er nummer 8, 14 og 10 af de 16.
- Skal en ny reference rammes: mål den, læg ét prøvebillede lige under referencens, og byg først resten, når de to ligner hinanden (`references/reference-teknik.md` §2b3).
- Sangen, billederne af rapperen og vandmærket er brugerens egne. Navn og logo fra den, der lavede referencen, kommer aldrig med.
- Gem og push undervejs, ikke først til sidst.

## Stilen er rigtige billeder og rigtigt lys (brugeren 2026-12-24 kl. 09.48, med de samme 16 videoer)

- Brugeren om de 12 flade idéer: **"det er ikke den rigtige stil … det ligner ikke det samme … nogle gange er det lidt 3D-agtigt, og nogle gange er det lidt Blender-ting … men ikke hele videoen, kun én ting på en af videoerne … du kan se fx musikvideoer af rapperen eller billeder af rapperen … lav sådan nogle nye stile for hver ny video og ny idé for hver ny video."**
- **Sådan er de 16 lavet** (set billede for billede):
  - rapperen er et rigtigt foto eller rigtige klip i 9 af de 16;
  - resten er rigtige ting og materialer, eller billeder i lag med rigtigt lys: en lampe, skygger, støv, korn og mørke kanter;
  - én verden pr. video, 1-3 ting ad gangen, næsten ingen farve og én accentfarve;
  - samme rene skrift i næsten alle: Anton i creme, hvid eller sort. Ordene toner frem ét ad gangen, først en lille linje og så ét kæmpe nøgleord i øverste tredjedel.
- **Flade tegninger er ikke stilen.** Ensfarvede flader uden lys, korn og skygge har brugeren sagt nej til. (Papirklip i rigtige lag med skygge og korn er noget andet og hører til, se øverst.)
- **Motoren til den rigtige stil ligger klar: `template/lys/` i skillet** (rigtige materialer, lampe, skygger, korn og ren skrift). Begynd hver ny video i `template/lys/README.md` og `template/lys/eksempel/start.py`.
- **Tolv stile er lavet på den og sendt til brugeren 2026-12-24** som to klip på brugerens egne sange. Kl. 13: **1 Mørkekammeret, 2 Køleskabet, 3 TV-muren, 4 Vandpytten, 5 Sandet, 6 Søgelyset** (`stile/seks-nye-stile.jpg`). Om aftenen, da brugeren sendte de 16 videoer igen ("kan du lave sådan nogen her som alle de her videoer"): **7 Fotoautomaten, 8 Overheaden, 9 Vaskemærket, 10 Forstærkeren, 11 Skrivemaskinen, 12 Dråbebrevet** (`stile/seks-stile-7-12.jpg`). Brugeren har ikke sagt endnu, hvilke de kan lide. Siger de navnet eller "lys stil 3": `python3 stile/vaelg_stil.py --brug "lys stil 3"`. Samme stil, men altid en ny idé fra den nye sang.
- **Lidt 3D er fint, en hel 3D-video er ikke.** Én ting i videoen må nogle gange være lavet i Blender (som tændstikken i Frk. Escobar). En hel video i 3D kun, når brugeren siger det.

## Ny idé, nyt udseende OG ny opbygning til hver edit (brugeren 2026-12-24 kl. 07.59, 08.02, 09.04 og 09.48, og sagt mange gange før)

- **Hver edit får sin egen idé og ser anderledes ud end de forrige.** Idéen kommer fra sangen selv: én ting, ét sted eller en dobbeltbetydning fra titlen eller teksten, som bærer hele videoen. Fx "Jalousi" = persienner, "Blændet af Penge" = benzinstander, "Vender i Morgen" = vaskemaskine. "Kold Sport" = samlekort på is, hvor alt i sangen er et *kort*. De sendte referencer står i skillets `references/reference-katalog.md`, sæt R til X, med en tjekliste over det, de har til fælles. Læs tjeklisten og `references/idebank.md` (ord med to betydninger og færdige idéer), før du vælger idé.
- **Kør `python3 stile/vaelg_stil.py` før hver edit, og brug det, den trækker.** Den trækker, hvordan videoen skal *se ud*: oftest rapperens rigtige fotos eller rigtige ting i rigtigt lys, og sjældnere en skærm, tryk og papir, filmklip, streg eller én Blender-ting i mørket. Samme udseende kommer aldrig igen i de næste tre videoer. **En gammel stil bliver aldrig trukket mere** (brugeren 2026-12-25): den kommer kun igen, når brugeren selv siger navnet eller nummeret. Træk kun om, hvis brugeren har bedt om noget bestemt, eller hvis det trukne ikke kan bære sangen (skriv hvorfor).
- **Videoen skal også være *bygget* på en ny måde** (brugeren 2026-12-24 kl. 09.04 med 16 referencer: "for hver ny edit, så laver du en ny stil og ny idé ligesom de her videoer … helt nye idéer og ny stil"). De 16 er bygget på ti forskellige måder. 9 af vores 14 seneste var bygget ens: ét sted, hvor hvert ord bliver til en ting. Derfor trækker lodtrækningen også en **form** (portræt, billedserie, fortælling, skærm i brug, næsten ingenting, forvandling, afsløring, søgning, tæller, tæt på tingen, rejse). Samme form kommer ikke igen i de næste fem videoer, og "sted med ting" højst hver 11. gang. **Skriften er oftest ren og stor**, ikke lavet af materialet: sådan er den i 13 af de 16.
- **Giv lodtrækningen sangens navn: `python3 stile/vaelg_stil.py "Kunstner - Titel"`.** 62 rigtige sange har en færdig idé (`stile/ideer.json`, se dem med `--ideer`), og så kommer den med. **12 af dem har brugeren set som billeder med nummer** (`stile/12-nye-ideer.jpg`, sendt 2026-12-24): 1 Mozart, 2 Hvis væggene kunne tale, 3 Danser Med Diablo, 4 Ligesom Mig, 5 Hjerte Til Salg, 6 A.P. Møller, 7 Kobra, 8 Stor Mand, 9 Hun Er Varm, 10 Blod på mine hænder, 11 Trylleri, 12 Falder Fra Månen. Siger brugeren "idé 3", er det dem: `--brug "idé 3"`. (Rene numre fra 1 til 16 er de 16 klip, for det ark er nyest.) **Idéerne må bruges, men ikke det flade udseende:** det sagde brugeren nej til kl. 09.48. Byg dem med rigtige billeder og rigtigt lys.
- **Hele videoer i 3D kun, når brugeren siger det** (brugeren 2026-12-24 kl. 07.59: "Jeg føler lige nu, du laver bare 3D hele tiden", og kl. 09.48: "nogle gange er det lidt 3D-agtigt … men ikke hele videoen, kun én ting"). Figurer, gader og rum fra et 3D-program hele vejen igennem er 3D. Rigtigt lys, skygger, blanke ting og én Blender-ting i en ellers fotografisk video er ikke, og det hører til stilen.
- **Alle stile er gemt og kan kaldes frem ved navn** (brugeren 2026-12-24: "gem 3D-stilen, så hvis jeg vil bruge den, så skal jeg bare sige, jeg vil bruge den"). Siger brugeren "brug 3D", "brug Piñataen" eller "den med tatoveringerne": `python3 stile/vaelg_stil.py --brug "NAVN"`. Den finder koden, opskriften og previewet. De 11 3D-stile har deres eget skill, `.claude/skills/3d-lyric-stil/SKILL.md`. Samme stil betyder stadig en ny idé fra den nye sang.
- **Otte flade stilarter ligger klar med nummer** (brugeren har fået dem i ét klip 2026-12-24): 1 Blækfilm, 2 Dørspion, 3 Kæmpeprikker, 4 Én farve, 5 Afgangstavle, 6 Telenovela, 7 Fotokopi, 8 Kontaktark. De er flade, så brug dem kun, når brugeren siger navnet eller "flad stil 3": `python3 stile/vaelg_stil.py --brug "Telenovela"`. Koden og fælderne står i skillets `template/look/README.md`.
- **Look-tjek, før resten bygges:** lav tre færdige prøvebilleder, og kør `python3 stile/look_tjek.py a.png b.png c.png`. Ligner de flade tegninger, en hel 3D-film eller en af de seneste seks videoer, så lav udseendet om. Referencerne har dobbelt så meget ro og halvt så meget farve som vores seneste videoer: ét stærkt billede, 1-3 ting ad gangen, sort, hvid eller creme og én accentfarve, stor tekst i øverste tredjedel.
- Tjek idéen mod `stile/README.md`, så den ikke ligner noget, der er lavet. Nyt på alle punkter: ting, sted, kamera, og måden teksten kommer på.
- Sender brugeren en reference sammen med en sang, vinder den over lodtrækningen.
- Skriv idéen i én sætning til brugeren, og gå så i gang.
- Bagefter: `python3 stile/vaelg_stil.py --gem "Sang" "Stilnavn" medie-id udseende cover-rolle form`, og tilføj stilen i `stile/kartotek.json` og `stile/README.md`. Er puljen af medier ved at være tom, så skriv nye ind i scriptet.

## Faste ønsker i hver video

- vandmærket, lille og gennemsigtigt, samme sted hele vejen: **RapFraDK til danske sange, MusicFrames til engelske sange**, ikke alt med stort, og nede ved y 1445 (brugeren 2026-12-30, nyeste);
- sømløst loop på et helt antal slag, i både billede og lyd;
- kun brugerens sang, ingen SFX;
- en kort note de første ca. 4 sekunder (sort, afrundet label med hvid tekst, fx "POV: …"), på sangens sprog;
- scenen fylder hele skærmen, mange forskellige overgange, kamera og hændelser i takt med musikken;
- brands, produkter og steder i teksten vises, så de kan genkendes. Våben og stoffer må vises, når teksten siger det (stiliseret, intet blod på mennesker). Gambling-ord censureres (L*TTO);
- teksten vises bogstaveligt og præcist på ordet;
- LIKE / FØLG / SKRIV til sidst (på engelsk, når sangen er engelsk);
- ny stil, opskrift og preview gemmes bagefter.

Kør hele vejen uden at spørge undervejs. "Co", "Continue" og "Continental" betyder fortsæt. Er et skill uenigt med denne fil, gælder denne fil.

Commit og push til arbejds-branchen. Ingen pull request, medmindre brugeren beder om det.
