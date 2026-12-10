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

## Farve, tekstur og lys (lærdomme)
- **Krydsfade lag, bland ikke farver.** Nat→dag som `mix(blå, amber, k)` giver grå/brun mudder midtvejs. Tegn nat-laget og dag-laget oven på hinanden og fade dag-lagets opacity.
- **Tekstur i fast verdensskala.** Et tekstur-billede strakt til et stort felt bliver til "tåge" ved zoom. Brug et `<pattern patternUnits="userSpaceOnUse">` med fast størrelse (fx 560 px), og hold overlay-styrken ≤0,3.
- **Kolde/mørke overlays sparsomt.** Et "koldt" filter over et helt felt (>0,15) gør det mudret; lad stemningen komme fra paletten i stedet.
- **Én verden med kamera-rejse:** dæmp fjerne felter (fokus-lys) kun når kameraet er zoomet ind; ved total-billeder (zoom <0,4) skal hele verdenen stå tændt, ellers ser intro/outro døde ud.
- **Outro over verdenen:** brug en lodret gradient bag teksten (mørk i midten, lys i top/bund) i stedet for et fuldt mørkt lag, så verdenen stadig ses.

## Ydelse
- Baggrunde og teksturer forberegnes én gang ved load (offscreen-canvas). Ingen `ctx.filter = blur()` på store lag; brug lav-opløsnings-lag, der skaleres op (`soft()` fra `lyric-video`).
- Mål ≤1 s pr. frame; render i baggrunden med `--workers 4`.
