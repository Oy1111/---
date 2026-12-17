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
- I malede/filtrerede stile: tegn tekst inde i verdenen i et skarpt lag efter filteret (samme `cam()`), og giv objekter mod lys baggrund en mørk kontur, ellers opløses de.
- Bidder af samme linje må ikke krydstone oven i hinanden (rodet ord-suppe); tone den gamle helt ud før den nye kommer.

## Overgange
- Hver scene har en designet vej ind og ud (match-cut, lys-whiteout, side der vendes, zoom gennem en åbning, popup der lukker, sort dip). Aldrig bare crossfade.
- Skift lige før første ord i linjen og på et beat.

## Loop (ALTID – brugerens regel fra 2026-12-16)
Brugerens referencer (skærmoptagelse af TikTok-edits: Gilli "Knokler hårdt", B100 · 5ifty5ive "Bigbro 2 telefoner") looper sådan:
- **Outroen står på åbningsscenen.** Sidste 1–2 s vender tilbage til præcis det billede, videoen starter med (samme baggrund, samme udsnit, samme motiv glider ind igen). Kunstner + titel står, hvor sangteksten plejer at stå; "LIKE · FØLG · ØNSK NÆSTE SANG" står i scenens egen typografi (fx i en label, hvor en billedtekst sad).
- **Når videoen starter forfra, skifter kun teksten** (outro → første linje). Ingen sort, ingen fade, intet hop i kameraet.
- Byg det sådan: lav åbningens baggrund som en funktion (fx `coverSky(c, t, z, cy, o)`) og kald den både i første og sidste scene. Sidste scene bruger `tt = t − TOTAL` til alt tidsstyret (røg, regn, støv, flimmer), så det fortsætter uden hop. Kameraet lander med hastighed 0 i åbningens startposition (eio/cos-kurver), og alle ekstra effekter er væk på sidste frame.
- **Periodisk verden (stærkeste loop-teknik, `templates/glas-motor/`):** byg verdenen, så den gentager sig hver PERIOD i rum, og lad kameraet flytte sig præcis én PERIOD over TOTAL. Tegn kopi n ved `y − n·PERIOD` med tiden `t − n·TOTAL`. Så er sidste frame automatisk første frame, og hændelser i slutningen skrives som negativ tid i næste kopi. Kamera-funktionen skal give næste/forrige kopi for t uden for [0, TOTAL) (vigtigt for motion blur).
- Brug positiv modulo (`pmod`) i partikel-/regnfunktioner – negativ tid med `%` får dem til at forsvinde.
- Lyd: `scripts/loop_audio.py` (helt antal takter + bagt crossfade). Videoens TOTAL = lydens længde.
- Tjek: stills ved `0` og `TOTAL − 1/FPS` ved siden af hinanden, og afspil overgangen (`ffmpeg -stream_loop 1`).

## Note (ALTID)
TikTok-tekst-note som i brugerens referencer: SORT afrundet label (rgba(0,0,0,.88), radius ~20), hvid fed TikTok Sans ~44 px, centreret ved y≈0,645 H (1240), KUN i starten (ind 0,2→0,6 s, ud 3,6→4,1 s), 1–2 linjer, ingen animation ud over et hurtigt fade. Tonen er en hook til kommentarfeltet ("POV: …", "<kunstner>s mest undervurderede sang?", "Tag en der …"). Sproget følger sangen (engelsk sang → engelsk note). Hold de første ~4 s' vigtigste detalje (ansigt, hænder, ordhændelse) uden for y≈1200–1330.

## Vandmærke (ALTID)
- Farven følger baggrunden: hvid ~.32 på mørkt, mørk blæk ~.29 på lyst (mål lysheden bag det i den færdige frame, `measureWM()`).
Brugerens navn **MUSICFRAMES** centreret lige under noten (y≈1310): hvid ~.3 alpha, TikTok Sans 700 ~36 px, letterSpacing 4 px, svag skygge. Står på hele videoen (også i outroen og når noten er væk), tegnes øverst over alt andet. Referencerne har deres eget navn samme sted ("MusikFraFloor") – brug ALDRIG andres navn.

## Graverede verdener (pengeseddel, kobberstik, frimærke)
- Tegn ALDRIG linjerne selv: tegn en blød tone (gradienter, ellipser, et foto) og lad `engravePass()` lave intaglio-linjer pr. pixel (`templates/graverings-motor/`). Så får alle scener samme håndværk.
- Linjerne skal være forankret i verden (bevæger sig med kameraet) og have linje-oktaver, så man kan zoome fra hel seddel til makro. Lad `px` vokse lidt med zoom, så makro ser grafisk ud.
- Mørke dybder og rene hvide: kontrast `con ≈ 1,18`, `hi ≈ .94–.975` (intet blæk på det lyseste papir), krydsskravering under `hatch ≈ .25`.
- `mode: 'rings'` til linser, pengeskabe og medaljer. Farvet tone giver farvet blæk (brun træ → brun intaglio).
- Skarpe ornamenter (guilloche, rammer, valører, tekst i verdenen) tegnes i `over()` efter graveringen.
- Et fast "plade-layout" (vignet + bånd med serienavn + hjørne-valører) gør mange scener til én serie. Varier overgangene (dive/press/flip), så det ikke bliver ens.

## Kontrol (efter hver scene)
`node scripts/render.mjs stills side.html stills/<scene> <start+0.2> <midt> <slut-0.2>` → se dem → find det svageste og forbedr det. Spørg: "Har denne scene sit eget lille wow?" Hvis ikke: tilføj en detalje, en lysændring eller en bedre ordhændelse.

## Ydelse
- Baggrunde og teksturer forberegnes én gang ved load (offscreen-canvas). Ingen `ctx.filter = blur()` på store lag; brug lav-opløsnings-lag, der skaleres op (`soft()` fra `lyric-video`).
- Mål ≤1 s pr. frame; render i baggrunden med `--workers 4`.
