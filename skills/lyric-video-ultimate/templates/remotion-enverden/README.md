# remotion-enverden – motor til "én verden, ét take" i React/SVG

Brugt første gang på **D1ma - Offline** (stil NATSEJLADS, projekt `d1ma-offline/` i repoet). Genbrug motoren, opfind altid ny verden.

## Filer
- `kamera.ts`: `makeCamera(KEYS)` (log-zoom, 1/z-vægt ved store push-ins, håndholdt drift, fart til smear), `lockTo(...)` (kameraet følger et objekt, der selv bevæger sig, i nærbilleder) og `blurFor(c0, c1)` (retnings-smear + dybdeskarphed i ét filter).
- `Spejling.tsx`: krom-nøgleord med rislende vandspejling (`feTurbulence` + `feDisplacementMap`, seed på 2'ere).

## Mønstre (kopiér fra `d1ma-offline/src/Video.tsx`)
1. **Dybdeskarphed med fokus-lag.** Hele verden i én `<g filter=url(#smear)>` med `stdDeviation = "bx by"` fra `blurFor`. Når `dof > 0.3` tegnes fokus-objekterne (telefon, glas, luge) IGEN ovenpå med samme kamera- og objekt-transform, men uden filter → skarpt objekt mod sløret verden. Koster næsten intet og ligner et rigtigt objektiv.
2. **Kig gennem et vindue/en luge:** en indlejret `<svg viewBox="0 0 1080 810" preserveAspectRatio="xMidYMid slice">` med hele det indre rum som egen komponent. Rummet kan tegnes i fuld opløsning og zoomes 8× uden at falde fra hinanden. Spejlinger i glasset ovenpå (fades ud, når kameraet er helt inde).
3. **Lås kameraet til objektet** (`lockTo`) ved zoom > ~2: en båd, der krænger 1°, flytter et punkt 870 enheder fra omdrejningspunktet ~15 enheder = 180 px ved zoom 12.
4. **"Slukket/offline" = mørke-dyk, ikke hvidt blink.** En hvid flash over lyse flader (sejl, hud) gør billedet gråt og udvasket. Brug et kort dyk til ~0,6 sort (henfald ~0,15 s), lys der slukker i en kæde (i × 0,07 s), lille displacement-glitch (scale ≤ 60) og derefter ~0,24 permanent dæmpning.
5. **Nøglehændelser som tidstabel** (`events.ts`: `TL.offline`, `TL.baby` …) genereret fra ordtiderne, så alle effekter flytter med, når timingen rettes.

## Fælder
- Nærbilleder af små objekter (en telefon på et bord) kræver zoom 11–14 i en verden på ~5000 enheder; under ~9 er de ulæselige på mobil.
- Lyse materialer i måneskin (skrog, sejl, ruf) skal være midt-grå/blå (#b9c7d9 → #3d4c66), ellers bliver hele billedet gråt, når de fylder billedet.
- Store, lyse flader bag teksten: læg en mørk gradient øverst (0 → 0,55 sort over de øverste ~700 px).
