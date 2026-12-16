# Cover/billede → hel verden

Når brugeren sender et albumcover, et sangcover eller et billede ("lav en verden ud fra det her").

## 1. Læs coveret
- `python3 scripts/palette.py cover.jpg swatch.png` → roller (bg, mid, ink, accent, glow). Se også `accenter_fundet`: små stærke farver, som k-means ellers overser.
- Se coveret i fuld størrelse og skriv ned:
  - **Medie/overflade:** foto, maleri, 3D-render, tegning, collage, grafisk/typografisk? Korn, papir, glans?
  - **Motiver:** hvad er på det (person, bil, by, symbol, objekt, landskab)? Hvilket objekt er "hovedmotivet"?
  - **Lys:** retning, tid på døgnet, hårdt/blødt, farvet lys?
  - **Komposition:** centreret/asymmetrisk, horisont, negativ plads.
  - **Typografi på coveret:** font-familie (serif/grotesk/håndskrift/gotisk), versaler, spatiering → find nærmeste fri font via `@fontsource`.
  - **Stemning** i 3 ord.

## 2. Byg verdenen
- **Coveret er et vindue ind i en større verden.** Spørg: hvad ligger uden for coverets kant? Hvad sker der før og efter øjeblikket på coveret? Hvem bor der? Byg 4–8 "steder" i samme verden, som kameraet rejser imellem.
- **Hovedmotivet bliver det gennemgående motiv**, og det ændrer sig hen over videoen (bilen kører, månen går ned, rosen visner, figuren vender sig om).
- **Intro:** start PÅ coveret (fladt, som et cover/en vinyl/en plakat) → kameraet kører ind i det, og det bliver 2,5D/3D (lagene skilles ad med parallakse). **Outro:** zoom ud, så verdenen bliver til coveret igen, med titlen.
- Overfør coverets medie til tegningen: er coveret et kornet foto, bliver verdenen fotografisk/2,5D med korn; er det en tegning, tegnes verdenen i samme streg; er det typografisk/grafisk, bliver videoen kinetisk typografi med de samme former.
- Brug coverets palet strengt (roller fra `palette.py`) og coverets font-logik til nøgleordene.

## 3. Rettigheder
- Er det **sangens eget cover** (brugerens/kunstnerens), må det vises direkte i intro/outro og skilles ad i lag.
- Er det **et andet værks cover** (inspiration), kopieres det ikke: tag palet, stemning, medie og motiv-type, og lav eget motiv.

## 4. Andre billeder som input
- **Et sted** (foto af en gade/by): byg stedet i stilens medie, med de genkendelige ting (skilte, bygningsformer, farver) og ét kamerarejse-forløb gennem det.
- **En stemning/et moodboard:** træk palet + medie + lys ud, og opfind en verden.
- **En stil-reference (screenshot af en anden video/illustration):** se `SKILL.md` §3 "Fra billede/reference". Mål: en still skal kunne stå side om side med referencen.
