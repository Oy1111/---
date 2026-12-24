---
name: "gips-og-guld-lyric-stil"
description: "Use with lyric-video-ultimate or lyrik-videos-dk when the user wants the 'Gips & Guld' style or real 3D figures: the neighbourhood is a white plaster model on a studio table, the people are near-black clay figures with real faces and cloth, and gold is the only colour (kintsugi cracks, chain, tears, crown, windows). Contains a complete free pipeline in Blender (bpy) + Cycles on CPU: figures, cloth, ash, smoke, 3D key words that crack and shatter, captions, old-film finish and depth-based in-betweens that halve the render time."
---

# Gips & Guld: ægte 3D-lyric-video uden GPU

Svar altid på dansk. Første video: King Von, Lil Durk - From The Hood (55,5 s med loop, 2026-12-23). Al koden ligger i `template/`. Start med `template/opsaet.sh ARBEJDSMAPPE` (ca. 3 minutter), så er figurerne klar.

**3D kommer aldrig af sig selv.** Brug stilen, når brugeren siger "3D", "gips" eller "Gips & Guld" (2026-12-24). Reglerne i `CLAUDE.md` går forud for det, der står her: ægte mærker, vandmærke, note, loop og slutkort.

## 1. Stilen
- **Koncept:** kvarteret er en hvid gipsmodel på et lysegråt studiebord. Menneskerne er næsten sorte lerfigurer. **Guld er den eneste farve**, og det bruges kun, når det betyder noget: revner der heles (kintsugi), kæde, tårer, krone, vinduer, en låst mund.
- **Palet:** himmel/bord #d9d7d2 · gips #ece9e3 · mudder/ler #1d1b19–#3a3734 · guld #f0bd55 (lyst) / #9a6a14 (dybt).
- **Hovedperson:** en original lerdukke med hjelm-kasket, dreads og en kæde med et hus. Han findes både i menneskestørrelse og som en kæmpe buste bag byen. Aldrig en portræt-lighed med en rigtig person.
- **Lys-dramaturgi følger musikken:** dagslys i hooket → mørklægning præcis på downbeatet → vinduer tænder etage for etage → skumring → nat → mørk scene med ét spot i breakdownet → alt hvidt og guld på droppet.
- **Kamera:** én verden, få klip. Overgange er match-cuts (guld-snurretop → guld-vedhæng), piskesmæld og dyk ned i et objekt.
- **Figurer "på toere"** (12 billeder i sekundet), kameraet glat. Det giver stop-motion-følelsen.

## 2. Tekst
- Normale ord: Anton i creme (på mørkt) eller blæk (på lyst) med let relief. Småord: Playball-script i guld. På guld-revner skiftes script til creme, ellers forsvinder det.
- Nøgleord er **ægte 3D-gips** (`kw.py`): skårene samles på ordet, guldet løber ud i revnerne, og ordet splintres igen. Hvert ord har sin egen opførsel (TEARS drypper, LOST bliver til aske, TRAPPIN' klapper sammen, TOP får et O der snurrer).
- **Delt sort/hvid tekst** (`split=True` i `pages.py`): ordet er blæk over lys og creme over mørke, pixel for pixel. Bruges, når kameraet pisker hen over en lyskant.
- **Outro og vandmærke** (`outro.py`): `SPROG='en'` til engelske sange og `'da'` til danske. `NAVN` er brugerens vandmærke: MUSICFRAMES på engelske sange, RAPFRADK på danske (2026-12-23). Det står småt på samme plads i hele filmen, vokser til guldordet i FOLLOW-rækken og går tilbage igen før loopet.
- Planlæg teksten FØR kameraet: hver indstilling skal have et roligt felt i y 0,08–0,30 af billedet. Flyt kameraet, ikke teksten.

## 3. Arbejdsgang
1. `pip install bpy opencv-python-headless pillow OpenEXR` (bpy 5.x har Cycles og OIDN indbygget, ingen GPU nødvendig).
2. `template/opsaet.sh ARBEJDSMAPPE` henter Blender Studios **Human Base Meshes** (CC0) og bygger de 14 figurer. Kroppene er kun råmodel: alle figurer får tøj på med stofsimulering (`dress.py`), før de bruges.
3. `words.py`: ordtider + beatgrid. `figs.py` bygger figurer til `lib/*.blend` (`buildall.sh`). `block.py` er kvarteret, `film.py` gade-scenen, `stage.py` den mørke scene, `finale.py` slutningen.
4. **Stills først:** `./stills.sh film.py 360x640x5 ark.jpg 8 "4.7 5.5" "11.0 12.2" "24.4 25.5"` pauser egne renders, kører tre processer samtidig og samler et ark med tekstzone-mærker. 20 stills tager under ét minut.
5. **Tekst oven på stills, før der renderes:** `STILL=1 python comp.py stills cp 4.75 6.15 …`.
6. **Render kun hver anden frame.** De ulige frames laves ud fra dybde og kamera (`warp.py`, ca. 1 s pr. frame mod 12–45 s for en rigtig render):
   - `rend.py SCENE a b 2 fr/SCENE` gemmer billede + dybde (`_z.exr`), og `cams.py` gemmer kameraet for hver frame.
   - `warp.py SCENE a b` flytter pixels fra naboframes til det rigtige sted i rummet og måler, hvor meget der er dækket.
   - `vaelg.py` finder de frames, der alligevel skal renderes (piskesmæld, store afdækninger, præcis på en hændelse), og `rendl.py` renderer dem.
   - Optisk flow duer ikke her: gitter, stænger og vinduer flænger.
7. `lyd.py` klipper sangen (instrumentalspor kun i de første og sidste brøkdele, så nabolinjer ikke høres). `comp.py video` lægger ord og filmfinish på.
8. **Loopet** (skal med i hver video):
   - `tempo.py SANG START LÆNGDE` finder det præcise tempo. Vælg et helt antal takter (her 37 takter = 55,5 s).
   - `loop.py` lader de sidste 1,1 sekunder blive et dyk fra byen ind i øjet. Kameraet blander finalens og startens bane (afstand logaritmisk, retning og linse glat), tårer og øjenlåg spoles tilbage til t=0, og uroen i kameraet er den samme som i billede 0.
   - Byen til sidst og byen ved start ser forskellige ud. Render dem hver for sig (`fr/loopA`, `fr/loopB`), og bland dem på 4 billeder, mens ansigtet fylder skærmen (`loopmix.py`).
   - Outroens rækker følger vejen under dykket (`med_vejen()`), så de ryger forbi kameraet i stedet for at tone ud.
   - `lyd.py` slutter med musikken lige før klippets start, og `loopmux.py` lægger den på uden AAC-hul. `looptjek.py` skal sige OK to gange.
9. **Sidste kontrol (sæt 30 minutter af):**
   - `blink.py` finder de mellembilleder, der stikker mest ud, og samler dem i ét ark. Er en kant eller stang knækket, så render framen rigtigt med `rendl.py`.
   - `frisk.py` + `SPRING=1 comp.py video cl 0 1332` laver kun de billeder om, hvor kilden er ændret.
   - `ordtjek.py VIDEO.mp4` viser billedet før og efter hvert nøgleord i den færdige fil.
   - Se de sidste to sekunder i fuld størrelse. Når kameraet trækker sig tilbage, kan noget snige sig ind i bunden (her en parkeret bils lygter).

## 4. Fælder (alle er sket)
- **Halvgennemsigtige figurer:** bevægelse på toere + motion blur giver dobbelteksponering, hvis springet ligger inde i lukkertiden. Læg nøglen en halv frame før (`bake`: `f+1-.5`).
- **Sort-klumpet røg/aske:** mange små korn (40.000+, 2–6 mm), der falder lodret ned langs silhuetten, ligner aske. Få store kugler ligner popcorn.
- **Hvide pletter i mudderet:** pytter spejler studielyset. Sæt `wet`=0 på den del af gaden, hvor der skal stå tekst.
- **Figurer i nat-scener ligner dagslys:** brug light linking (`receiver_collection`), så figurernes lys ikke rammer facaden.
- **Guldrevner flimrer:** flad, ellipseformet profil indlagt i fladen i stedet for runde rør.
- **Coplanare flader:** guldkernen i 3D-ord skal ligge 2 cm bag skårenes forside.
- **`transparent_max_bounces` ≥ 32**, ellers bliver røg og glas sorte.
- **Lange renders** startes løsrevet (`go.sh`), og hele scenen bygges i hver proces, så intet popper mellem bidderne.
- Render aldrig fire Blender-processer oven i hinanden på fire kerner: to-tre er hurtigst i alt.
- **Takkede kanter i mellemframes** ses kun mod lys baggrund, så tjek dér. Løsningen ligger i `warp.py`: løse støvkorn ud af dybden, kun rene pixels langs en silhuet, og 0,8 px blød kant til sidst.
- **Støvfilteret må ikke spise tynde stænger.** Gitterstænger og ledninger ligner støv for et filter, der kun ser på dybde. `dust()` fjerner derfor kun små pletter (højst 46 px og 11 px på hver led). Er stængerne samtidig slørede af bevægelse, så render framen rigtigt.
- **Mørke ansigter under en kasket:** løft dem i `comp.py` med `FACE` (et blødt lys på et 3D-punkt, maskeret med dybden), så skal der ikke renderes igen.
- **Kæmpebyen må ikke være hvid under teksten:** kør kameraet, så teksten står på himmel eller asfalt.
- **Kald en still først god i fuld størrelse.** Et kontaktark skjuler takker, mørke ansigter, forkert fokus og ord, der rører et ansigt.
- **Fokus:** mål dybden ved munden (`_z.exr`) og brug den som `fo` i kameranøglen. Blænde 0,9 på en meter giver kun 1 cm skarphed; brug 2,8 i nærbilleder.
- **Råmodellens hals er takket,** når kraven sidder løst: `Giant.hals` i `film.py` laver et glat foret stykke, og `hals.py` viser, hvordan samme fejl lukkes i færdige frames.

## 5. Regler
- Våben og stoffer må vises, når teksten siger det (se `CLAUDE.md`). I King Von-videoen blev de til symboler: "hits" blev guldplader, "opps got hit in his top" blev snurretoppe, "trappin'" en nattevagt med et ur, og tavshed blev en mund syet med guldtråd.
- Ingen SFX, kun sangen. Ingen rigtige logoer.
- Krediter: Human Base Meshes (Blender Studio, CC0), fontene Anton og Playball (OFL).
