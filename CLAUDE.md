# Repo: danske lyrik-videoer (TikTok 9:16)

- Svar altid på dansk.
- **Brugeren bruger repoet fra flere konti.** Find de nyeste regler først: arbejdet ligger på mange `claude/*`-grene. Find grenene med de nyeste commits, og læs deres `CLAUDE.md`, `HUKOMMELSE.md` og `stile/README.md`, før du går i gang. Er noget nyere end det, der står her, så flet det ind. Den nyeste besked fra brugeren vinder.
- **Læs `HUKOMMELSE.md` før hver video** (hvad der virker, og fælder), og skriv nyt i den bagefter.
- **Brug skillet `lyrik-videos-dk` automatisk**, når brugeren sender en sang, en sangtekst, et link, et cover eller en referencevideo, eller beder om en lyrik-video eller et edit.

## Linket og coveret (brugeren 2026-12-23, nyeste)

- **Kig altid på det YouTube-link, brugeren sender:** `python3 stile/link.py LINK mappe`. Den henter coveret og tre billeder fra selve videoen og siger, hvad det er. (YouTube selv er blokeret her, men billederne kan hentes.)
- **Er linket et cover, så byg stilen ud fra coveret:** samme teknik, farver, motiv og skrift, så videoen ligner, at coveret er blevet levende. Det vinder over lodtrækningen. Idéen og historien skal stadig være ny.
- **Er linket en rigtig musikvideo, må billeder af rapperen fra den bruges, men kun nogle gange**, ikke i hver edit. Er tre billeder ikke nok, så bed brugeren sende et klip eller 2-3 fotos sammen med sangen.
- Ansigt, krop og handling på rigtige mennesker ændres ikke realistisk. Masker, kroner og lignende tegnes tydeligt som tegning, strik eller papir ovenpå. Våben og stoffer aldrig i hånden på en rigtig person.

## Ordet kommer op som tingen selv (brugeren 2026-12-23: "behold som du gør nu, men tilføj noget mere")

- **Siger teksten Lidl, Netto eller Aldi, kommer skiltet op præcis på ordet.** Det samme med Mercedes (bilen tegnet i videoens egen stil), Nørrebro (gaden), penge (danske 1000-kr-sedler, der bøjer og flyver som rigtige), regninger, ure og kæder.
- **Lad noget fysisk ske med tingen:** en hånd tørrer duggen af ruden, en maske rulles op række for række, vandet stiger i bagruden, seddeltælleren tæller op, muren bygges.
- **Skift materiale fra video til video:** papirklip, foto, træ, glas og dug, voks, stof, skærm, tegning. Alt det nye i de 59 sendte referencer står i `references/reference-katalog.md`, sæt R, S, T og U.

## Ny idé til hver edit (brugeren 2026-12-21 og 2026-12-23, sagt flere gange)

- **Hver edit får sin egen idé, ikke bare en ny tegnestil.** Idéen kommer fra sangen selv: én ting, ét sted eller en dobbeltbetydning fra titlen eller teksten, som bærer hele videoen. Fx "Jalousi" = persienner, "Blændet af Penge" = benzinstander, "Vender i Morgen" = vaskemaskine. "Kold Sport" = samlekort på is, hvor alt i sangen er et *kort*. De sendte referencer står i `references/reference-katalog.md`, sæt R, S, T og U, med en tjekliste over det, de har til fælles. Læs tjeklisten, før du vælger idé.
- **Kør `python3 stile/vaelg_stil.py` før hver edit, og brug det, den trækker.** Den bestemmer, hvad billederne laves af: rapperens musikvideo eller fotos, ægte ting, et ægte sted, håndværk/tegnet, en skærm eller 3D. Samme kilde kommer aldrig to gange i træk. Træk kun om, hvis brugeren har bedt om noget bestemt, eller hvis det trukne ikke kan bære sangen (skriv hvorfor).
- **3D kun få gange** (brugeren 2026-12-23, sagt igen to gange samme dag: "3D kun nogen gange, men ikke mange gange"): ca. hver 20. video og mindst 8 videoer imellem. Det gælder også fotorealistiske rum bygget i 3D. Byg ellers af fotos, udklip, tryk, papir, tegning, skærme eller ting set oppefra. En gammel stil må godt komme igen, men chancen er lav (ca. 8 %).
- Tjek idéen mod `stile/README.md`, så den ikke ligner noget, der er lavet. Nyt på alle punkter: ting, sted, kamera, og måden teksten kommer på.
- Nævner brugeren en stil ved navn, eller sender en reference, så vinder det over lodtrækningen.
- Skriv idéen i én sætning til brugeren, og gå så i gang.
- Bagefter: `python3 stile/vaelg_stil.py --gem "Sang" "Stilnavn" medie-id kilde`, og tilføj stilen i `stile/README.md`. Er puljen af medier ved at være tom, så skriv nye ind i scriptet.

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
