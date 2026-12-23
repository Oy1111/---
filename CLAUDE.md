# Repo: danske lyrik-videoer (TikTok 9:16)

- Svar altid på dansk.
- **Brugeren bruger repoet fra flere konti.** Find de nyeste regler først: arbejdet ligger på mange `claude/*`-grene. Find grenene med de nyeste commits, og læs deres `CLAUDE.md`, `HUKOMMELSE.md` og `stile/README.md`, før du går i gang. Er noget nyere end det, der står her, så flet det ind. Den nyeste besked fra brugeren vinder.
- **Brug skillet `lyrik-videos-dk` automatisk, hver gang** (brugeren 2026-12-23: "gør så jeg ikke skal bruge kommando, men så den altid bruger det skill"): når brugeren sender en sang, en sangtekst, et link, et cover eller en referencevideo, eller beder om en lyrik-video eller et edit. Brugeren skal aldrig skrive en kommando. Brug repoets udgave, `.claude/skills/lyrik-videos-dk/SKILL.md`. Kontoens plugin-udgave (`lyrik-videos-dk:lyrik-videos-dk`) kan være ældre.
- **Alt gemmes i skillet.** Hukommelse, stil-liste, lodtrækning, idébank, greb og byggeklodser ligger i `.claude/skills/lyrik-videos-dk/`. `HUKOMMELSE.md` og `stile/` her i roden er genveje derind. Læs `HUKOMMELSE.md` før hver video, og skriv alt nyt i skillet bagefter: ønsker fra brugeren samme dag, og lærdom, stil og nye byggeklodser efter hver video (rutinen står i SKILL.md §0c).

## Ægte mærker på alt (brugeren 2026-12-23 kl. 21.32, nyeste, med 16 billeder)

- **Brug altid de rigtige logoer og mærker, på alle ting og i alle stile:** Mercedes-stjernen, BMW- og Audi-mærket sidder på selve bilen, Rolex på uret, Gucci, Louis Vuitton og Nike på tøjet, og Netto, Lidl, 7-Eleven, MobilePay, Instagram og Spotify ser ud som i virkeligheden. 229 logoer ligger klar i `template/ting/maerker.py`. Mangler et: `python3 stile/logo.py find "navn"`. Tegn aldrig et opdigtet mærke, når der findes et ægte.
- **Danske penge og en dansk automat:** rigtige 1000-, 500-, 200-, 100- og 50-kr.-sedler (`seddel.py`), mønter (`udklip.moent`) og Danske Banks hæveautomat med kort ind, pinkode og sedler ud (`automat.py`). Sedler er altid i bevægelse, skrå eller buede, aldrig en flad kopi.
- **Find billeder af rapperen:** `python3 stile/rapper.py "Navn" mappe --link YOUTUBE`. Den henter pressefoto, covers og billeder fra musikvideoen, finder ansigterne og kan klippe personen fri. Vis rapperen som et billede i videoen (plakat, klistermærke, projektor, halvtone, papirklip), og kun nogle gange.
- **3D må gerne bruges på enkelte ting i alle stile:** et logo, der drejer, en bil, en mønt, en seddel, en telefon. Hele videoer i 3D er stadig kun nogle gange (se længere nede).
- **Siger teksten Nørrebro, så skal det ses på ordet:** bus 5C med "5C NØRREBRO" i ruden, S-togsskiltet, gadeskiltet Nørrebrogade eller det gule byskilt (`bil.tegn(..., visning='bus')`, `skilte.station`, `gadeskilt`, `byskilt`). Det samme med andre bydele og byer.
- De rigtige ting fra brugerens billeder (Mercedes, BMW, Rolex, Nokia 3310, iPhone, hævekort, girokort, mønter, maske) ligger klippet ud i `template/ting/maerker/foto/`. Oversigten med eksempler er skillets `template/ting/README.md`.

## Linket og coveret (brugeren 2026-12-23 kl. 19.23)

- **Kig altid på det YouTube-link, brugeren sender:** `python3 stile/link.py LINK mappe`. Den henter coveret og tre billeder fra selve videoen og siger, hvad det er. (YouTube selv er blokeret her, men billederne kan hentes.)
- **Coveret styrer kun nogle få gange hele stilen** ("du skal ikke hele tiden bruge coveret til at lave en stil … det skal du kun gøre nogle få gange"). `vaelg_stil.py` trækker coverets rolle hver gang:
  - **slet ikke:** videoen har sin egen verden;
  - **farverne:** 2-3 farver fra coveret og en helt anden idé;
  - **som en ting:** et billede af coveret er med i videoen, fx som plade, plakat, mobil, klistermærke eller første og sidste billede;
  - **hele stilen:** coveret bliver levende. Ca. hver 11. video, og aldrig hvis en af de sidste 5 var det.
- **Er linket en rigtig musikvideo, må billeder af rapperen fra den bruges, men kun nogle gange**, ikke i hver edit. Er tre billeder ikke nok, så bed brugeren sende et klip eller 2-3 fotos sammen med sangen.
- Ansigt, krop og handling på rigtige mennesker ændres ikke realistisk. Masker, kroner og lignende tegnes tydeligt som tegning, strik eller papir ovenpå. Våben og stoffer aldrig i hånden på en rigtig person.

## Ordet kommer op som tingen selv (brugeren 2026-12-23: "behold som du gør nu, men tilføj noget mere")

- **Siger teksten Lidl, Netto eller Aldi, kommer skiltet op præcis på ordet.** Det samme med Mercedes (bilen tegnet i videoens egen stil), Nørrebro (gaden), penge (danske 1000-kr-sedler, der bøjer og flyver som rigtige), regninger, ure og kæder.
- **Lad noget fysisk ske med tingen:** en hånd tørrer duggen af ruden, en maske rulles op række for række, vandet stiger i bagruden, seddeltælleren tæller op, muren bygges.
- **Skift materiale fra video til video:** papirklip, foto, træ, glas og dug, voks, stof, skærm, tegning. Alt det nye i referencerne står i skillets `references/reference-katalog.md` (sæt R til V), og selve grebene er målt i `references/reference-teknik.md`. Alt det færdige står i `template/ting/README.md`.

## Ny idé til hver edit (brugeren 2026-12-21 og 2026-12-23, sagt flere gange)

- **Hver edit får sin egen idé, ikke bare en ny tegnestil.** Idéen kommer fra sangen selv: én ting, ét sted eller en dobbeltbetydning fra titlen eller teksten, som bærer hele videoen. Fx "Jalousi" = persienner, "Blændet af Penge" = benzinstander, "Vender i Morgen" = vaskemaskine. "Kold Sport" = samlekort på is, hvor alt i sangen er et *kort*. De sendte referencer står i skillets `references/reference-katalog.md`, sæt R til V, med en tjekliste over det, de har til fælles. Læs tjeklisten og `references/idebank.md` (ord med to betydninger og færdige idéer), før du vælger idé.
- **Kør `python3 stile/vaelg_stil.py` før hver edit, og brug det, den trækker.** Den bestemmer, hvad billederne laves af: rapperens musikvideo eller fotos, ægte ting, et ægte sted, håndværk/tegnet, en skærm eller 3D. Samme kilde kommer aldrig to gange i træk. Træk kun om, hvis brugeren har bedt om noget bestemt, eller hvis det trukne ikke kan bære sangen (skriv hvorfor).
- **Hele videoer i 3D kun få gange** (brugeren 2026-12-23, sagt igen to gange samme dag: "3D kun nogen gange, men ikke mange gange". Enkelte ting i 3D er altid i orden): ca. hver 20. video og mindst 8 videoer imellem. Det gælder også fotorealistiske rum bygget i 3D. Byg ellers af fotos, udklip, tryk, papir, tegning, skærme eller ting set oppefra. En gammel stil må godt komme igen, men chancen er lav (ca. 8 %).
- Tjek idéen mod `stile/README.md`, så den ikke ligner noget, der er lavet. Nyt på alle punkter: ting, sted, kamera, og måden teksten kommer på.
- Nævner brugeren en stil ved navn, eller sender en reference, så vinder det over lodtrækningen.
- Skriv idéen i én sætning til brugeren, og gå så i gang.
- Bagefter: `python3 stile/vaelg_stil.py --gem "Sang" "Stilnavn" medie-id kilde cover-rolle`, og tilføj stilen i `stile/README.md`. Er puljen af medier ved at være tom, så skriv nye ind i scriptet.

## Faste ønsker i hver video

- vandmærket, lille og gennemsigtigt, samme sted hele vejen: **RAPFRADK til danske sange, MUSICFRAMES til engelske sange** (brugeren 2026-12-23);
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
