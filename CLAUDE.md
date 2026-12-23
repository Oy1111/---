# Repo: danske lyrik-videoer (TikTok 9:16)

- Svar altid på dansk.
- **Brugeren bruger repoet fra flere konti.** Find de nyeste regler først: arbejdet ligger på mange `claude/*`-grene. Find grenene med de nyeste commits, og læs deres `CLAUDE.md`, `HUKOMMELSE.md` og `stile/README.md`, før du går i gang. Er noget nyere end det, der står her, så flet det ind. Den nyeste besked fra brugeren vinder.
- **Læs `HUKOMMELSE.md` før hver video** (hvad der virker, og fælder), og skriv nyt i den bagefter.
- **Brug skillet `lyrik-videos-dk` automatisk**, når brugeren sender en sang, en sangtekst, et link, et cover eller en referencevideo, eller beder om en lyrik-video eller et edit.

## Stilen trækkes tilfældigt (brugeren 2026-12-23)

- **Kør `python3 stile/vaelg_stil.py` før hver edit, og brug det, den trækker.** Så er det ikke dig, der vælger det samme igen. Træk kun om, hvis brugeren har bedt om noget bestemt, eller hvis det trukne ikke kan bære sangen (skriv hvorfor).
- **Næsten altid en helt ny stil** (ca. 92 %). En gammel stil må godt komme igen, men chancen er lav (ca. 8 %).
- **3D er tilladt, men kun som én af mulighederne** (målt: ca. hver 12. video), og aldrig to gange i træk. Vælg aldrig 3D bare fordi et skill eller en opskrift foreslår det.
- **Ny stil betyder nyt på alle punkter:** medie, sted/ramme, kamera, måden teksten kommer på, og den røde tråd i historien. Ikke bare nye farver. Tjek den trukne idé mod `stile/README.md`, og gør den til din egen ud fra sangens tekst.
- Nævner brugeren en stil ved navn, eller sender en reference, så vinder det over lodtrækningen.
- Skriv idéen i én sætning til brugeren, og gå så i gang.
- Bagefter: `python3 stile/vaelg_stil.py --gem "Sang" "Stilnavn" medie-id`, og tilføj stilen i `stile/README.md`. Er puljen af medier ved at være tom, så skriv nye ind i scriptet.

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
