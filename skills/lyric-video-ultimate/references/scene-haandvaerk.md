# Scene-håndværk: tjekliste for HVER scene

Ingen scene er færdig, før alle punkter er opfyldt (eller bevidst fravalgt, fordi stilen er minimal som plakat-noir; så skal den til gengæld være perfekt komponeret).

## Lag (mindst 4)
1. Baggrund i skærm-rum (gradient + tekstur: papir, korn, støj, himmel).
2. Fjernt plan (sløret/forenklet: skyline, horisont, vægmønster).
3. Mellemgrund (scenens hovedmotiv, skarpt).
4. Forgrund (stort, mørkt eller sløret: dørkarm, plante, skulder, glas, regn på ruden).
5. Atmosfære (dis, røg, støv i lyset, partikler, lysstråler).
6. Post (vignet, korn, evt. bloom/kromatisk aberration).
Parallakse: planerne flytter sig med forskellig hastighed (0,2 / 0,6 / 1,0 / 1,4), når kameraet bevæger sig.

## Lys
- Én tydelig lyskilde pr. scene (vindue, lampe, projektor, sol, skærm, neon) og alt belyses fra den: gradienter på flader, rim light på figurer, kastede skygger, kontaktskygge under ting.
- Lyskegler i `lighter`/`screen`, lav alpha, med støv i.
- Selv i flade stile (graphic novel, plakat): blød skygge under objekter + papirkorn, så det ikke ser digitalt-fladt ud.

## Bevægelse
- **Kameraet bevæger sig altid** (push-in 1,00→1,06, drift, handheld-vugge, rejse). Stilstand kun som bevidst effekt på et tungt ord.
- **Mindst 2 sekundære bevægelser:** røg der krøller, støv, regn, hår/tøj i vind, blink, flimmer i lys, vand der glitrer, blade, papirer, ur der tikker, figur der trækker vejret.
- **Ordhændelser** præcis på ordtiden: et objekt dukker op/ændrer sig, lyset skifter, et tal tæller op, noget knuses/vokser/tænder. Mindst én pr. linje, 2–3 i hook.
- Beat: let zoom-puls på kick i hook; punch + shake + flash på wow-ordet.

## Dvæle-scener (kun kamera)
Når en scene skal holde 4–8 s uden klip, skal den have **et forløb**: kameraet starter på en detalje og afslører helheden (eller omvendt), lyset ændrer sig (dag → skumring, lampe tænder), og noget vokser/ændrer sig i takt med ordene. En dvæle-scene er ikke en stillestående scene.

## Figurer og objekter
- Figurer ligner det, de skal være (kvinder ligner kvinder, børn ligner børn); hænder griber om ting; ansigter har øjne, bryn og mund i rigtige proportioner, eller er bevidst silhuetter.
- Objekter ligger rigtigt i rummet (perspektiv, kontaktskygge, refleks fra lyskilden).
- Detaljer, der fortæller noget: navneskilt på døren, kvittering med beløb, låseskærm med klokkeslæt, en post-it, et foto på væggen.

## Tekst i scenen
- Teksten i tekstzonen må aldrig dækkes af motivet (hold motivet under y≈620), medmindre stilen bevidst lader motivet overlappe (projektor-ansigter, Y2K).
- Nøgleordet har stilens særlige behandling. Små ord i italic serif. Ord, der ikke er sunget endnu, står svagt eller er skjult.
- Tekst inde i verdenen (skilte, sedler, skærme, spray) tæller som bonus.

## Overgange
- Hver scene har en designet vej ind og ud (match-cut, lys-whiteout, side der vendes, zoom gennem en åbning, popup der lukker, sort dip). Aldrig bare crossfade.
- Skift lige før første ord i linjen og på et beat.

## Kontrol (efter hver scene)
`node scripts/render.mjs stills side.html stills/<scene> <start+0.2> <midt> <slut-0.2>` → se dem → find det svageste og forbedr det. Spørg: "Har denne scene sit eget lille wow?" Hvis ikke: tilføj en detalje, en lysændring eller en bedre ordhændelse.

## Ydelse
- Baggrunde og teksturer forberegnes én gang ved load (offscreen-canvas). Ingen `ctx.filter = blur()` på store lag; brug lav-opløsnings-lag, der skaleres op (`soft()` fra `lyric-video`).
- Mål ≤1 s pr. frame; render i baggrunden med `--workers 4`.

## Remotion/SVG-fælder (fra Lamin – Enzym)
- **Filtre skalerer med transform:** `feGaussianBlur stdDeviation` inde i en `scale(s)`-gruppe bliver s gange større (et hjerte med `b1` i `scale(330)` blev en kæmpe tåge). Læg filtre/glød UDEN for skala-gruppen, eller tegn i rigtige pixels.
- **Kamera-hjælper `camT(cx, cy, z, dybde, rot)`** flytter punktet (cx, cy) til skærmens midte. Bruger du fx cy=1400 for et motiv ved y=1470, ryger hele laget 440 px op. Sæt cx/cy = det punkt, du vil have i midten, og tjek en still.
- **Tal i boble-fonte:** Bagel/boble-fonte gør "5" til et "S" (X5'er blev læst som XS'ER). Sæt cifre i nøgleord i en tydelig font (Anton) inde i samme gradient-span.
- **Hænder:** tegn håndfladen først og fingrene ovenpå med en gradient, der toner fra gennemsigtig ved basen → fingrene smelter ind i håndfladen uden hård kant. Afrund håndfladens øvre hjørner, og læg bløde "knoglepuder" ved fingerbasen.
- **Øjne/ansigter i nærbillede:** hudfladen skal være større end billedet (rect + ellipse), ellers ses kanten som en maske. To øjne: afstanden mellem dem ≈ 0,7–1 øjenbredde.
- **Tekst-chunks må ikke overlappe:** chunk slutter `t1 = næste.t0 − 0,16` (når pausen ≤ 1,9 s, ellers sidste ord + 1,5 s), og næste chunk starter tidligst ved `t1`. Ellers står næste linjes skabelon oven i den forrige.
- **Trøje-/plakat-tryk som outro:** tegn trykket i fuld 1080×1920 inde i et 9:16-felt (`HoodieBack` + `PrintArt`). Ved pull=0 fylder feltet præcis skærmen (s = 1080/feltbredde), så sidste scene glider sømløst over i "det hele var et tryk på hendes trøje".

