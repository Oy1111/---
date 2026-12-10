---
name: stil-overgange
description: "Motion DNA, signature transitions and the reference-quality FINISH layer (photographed paper, per-frame grain, stop-motion on twos, beat camera bob, cut-paper shadows, halftone, word slam with smear, blurred push) measured frame by frame on the user's 34 reference lyric videos, with running canvas code in template/ (fin.js, piktogram-pro.html, stile-pro.html, stil-kit.html, stil-kit-2.html). Use with lyric-video-ultimate or any <stil>-lyric-stil whenever a video must look and move exactly like the references, or when the user sends a new reference video to train on."
---

# Stil-overgange: sådan BEVÆGER referencerne sig

Svar altid på dansk. `lyric-video-ultimate/references/stil-bibliotek.md` beskriver, hvordan stilene SER UD (R1–R7). Dette skill beskriver, hvordan de BEVÆGER sig: klip-rytme, ord-animation og overgange, målt frame for frame i brugerens referencer (5 videoer, 576×1024, 30 fps, 29–52 s). Alle overgange herunder findes som kørende kode i `template/stil-kit.html` (træningsvideoen, 27 s, 5 stile + outro).

## 1. Træningsmetoden (brug den på hver ny reference)
1. **Kontaktark 1 fps:** `ffmpeg -i ref.mp4 -vf "fps=1,scale=288:512,drawtext=text='%{pts\:hms}':x=5:y=5:fontsize=20:fontcolor=yellow:box=1:boxcolor=black,tile=6x3" -frames:v 3 ark%d.jpg`
2. **Klip-detektion:** `ffmpeg -i ref.mp4 -vf "select='gt(scene\,0.22)',metadata=print:file=cuts.txt" -an -f null -` → `grep -o 'pts_time:[0-9.]*' cuts.txt`.
   Læs klyngerne: tider med 0,07–0,1 s mellemrum er ÉN overgang på 4–8 frames (zoom, wipe, swing), ikke mange klip. Næsten ingen klip = én kontinuerlig kamerabevægelse med opløsninger.
3. **Strimler omkring hver overgang:** `ffmpeg -ss T -t 1.2 -i ref.mp4 -vf "fps=13,scale=192:341,tile=8x2" -frames:v 1 strip.jpg`. Ark på 1 s ser aldrig overgange, blink eller hvordan et ord kommer ind.
4. **"Hvert stort ord gennem hele sit liv"** (fra HyperFrames' reverse-any-video): se ordets boks fra første til sidste frame: hvordan kommer det ind (pop, blur, fade, overshoot), ændrer det sig (glød der falder, farve), og hvordan forsvinder det (dæmpes, klippes)?
5. **Byg øvelses-scener med EGNE motiver** i stilens grammatik → stills → læg dem ved siden af referencens kontaktark → ret de 3 største afvigelser → render. Kopiér aldrig referencens motiver, figurer eller watermark (§9 i lyric-video-ultimate).

## 2. Målt bevægelses-DNA pr. stil

| Stil (reference) | Klip-rytme | Ord-animation | Kamera | Signatur-overgang |
|---|---|---|---|---|
| **Plakat-noir / piktogram** (R1 + "2 steppers") | Ny scene ca. hver 1,9 s (13 klip på 25 s), hårde klip på slaget | Ord for ord, fuldt synlige på 1–2 frames; blød skygge (blur 14, y+7); småord italic serif; nøgleord rødt | Næsten statisk, langsomt push-in (+1,4 %/s) | **Sko-tramp-wipe:** kæmpe sneaker træder ned i billedet (0,2 s, ease-in), rystelse 0,18 s + støvskyer, kameraet skubbes ind i buksebenet til det sorte fylder skærmen (0,4 s) → næste scene. Også: kvittering der printes ud af kasseapparatet |
| **Rød dør / graphic novel** (R6) | Scene ca. hver 1,5–2,5 s, men overgangene er klynger på 4–8 frames (bevægelse, ikke hårde klip) | Creme Anton + italic serif småord; røde nøgleord med mørk forskudt skygge (+7, +8); tal som skilte | Klip mellem udsnit; korridor-flyvning; søjler i forgrunden glider forbi (parallax) | **Zoom ind i et objekt:** kameraet skubbes ind i hjertet på jakken → hjertet fylder skærmen med koncentriske hjerte-konturer (0,5 s) → korridor af røde/creme/grå dørkarme. **Søjle-wipe:** forgrundssøjle glider over billedet, mens "11 år / 12 år / 13 år" tæller forbi på søjlerne. **Dobbeltdør** svinger op som afsløring |
| **Varm nat 2,5D** (R2) | Næsten INGEN klip (1 på 34 s): én verden, langsomme pans + dybdeskarphed | Ordet toner ind (~0,1 s); nøgleordet lyser GULD med stærk glød og falder til hvid på ~0,6 s; forrige linje dæmpes til ca. 40 %, når nøgleordet kommer | Langsom push-in og drift; baggrund sløret, forgrund skarp | **Partikler → form:** ~300 stykker slik strømmer ud af røret i buer og lægger sig som et kranie (1,6 s, forskudt start pr. partikel). Regningen glider ind på "GRATIS". Lys tænder vindue for vindue ved scenestart |
| **Y2K-web 2012** (R7) | Scene ca. hver 2,5–3 s, meget sker INDE på siden uden klip | Hvide Anton-versaler med sort kontur (pop); WordArt-nøgleord med 3D-ekstrudering + gradient + overshoot (back-ease, ~0,25 s), let roteret | Zoom ind/ud af afspilleren; scroll; vinduer popper op og stables (hver 0,4–0,5 s) | **BSOD-blink** (blå skærm, 0,23 s) → eksplosion med sunburst → **XP "Velkommen"-skærm** som overgang. Markør-hånd klikker på ord og knapper. **Zoom ud fra scene til afspiller** (forrige scene bliver "videoen på siden") |
| **Navy blæk-streg 3D** (R4) | Lange tagninger: 3–6 s pr. kamerabevægelse, få klip | Usungne ord står svage (grå, ~22 %); ordet kommer med blur→skarp (~0,15 s) + lille skalering; nøgleord gule | Ægte 3D: tunnelfart, kran op ad facader, tilt fra himmel ned til gade | **Match-cut på form:** disketten/kassettens runde nav bliver til månen → kameraet tipper NED (månen forlader billedet opad) → linjetegnet kanal/gade i perspektiv |

Fælles for alle 5: tekst i den øverste zone (y≈8–35 %), nøgleord på præcis ordtiden, outro med titel i verdenen → ♥ LIKE "hvis den ramte" · ✓ FØLG "for mere" · 💬 SKRIV "hvad du synes" + "og ønsk det næste nummer", rækkerne én ad gangen (~0,35 s mellemrum).

## 3. Kode-opskrifter (alle i `template/stil-kit.html`)
Kontrakt: `#c`, `renderAt(t)`, `TOTAL`, `window.ready`, `?scale=` → render med `node template/render.mjs video stil-kit.html ud.mp4 --fps 30 --audio lyd.wav --workers 4` (27 s render på ~15 s). Stills: `node template/render.mjs stills stil-kit.html mappe 1.2 3.4 …` (skriv IKKE `--scale 0.5` sidst: tallet bliver læst som en still-tid).
- `row(række, t, paint, dimAll)` + `paintPikto/paintDoor/paintNight/paintNavy`: ord-layout pr. linje med stilens egen ord-animation (pop, guld-glød der falder, blur-ind, svage usungne ord).
- `walker()` (gående silhuet med gangcyklus, hætte/kasket/maske) · `sneaker()` + tramp-wipe i `segPikto`.
- `segDoor`: korridor af dørkarme i perspektiv (`s=1.5/z`, farver roterer, tåge med dybden, åbne dørblade) + `kidBack()` (figur bagfra, der går ind) + `heartPath()` hjerte-zoom med koncentriske konturer.
- `mkFacade(lit)`: facade forudtegnet på offscreen-canvas med `filter='blur(7px)'` (dybdeskarphed gratis pr. frame), mørk + tændt version, vinduer tænder etage for etage via clip. `candies[]`: punkter samplet i en polygon (point-in-polygon), kvadratisk bézier-flugt fra kilden med forskudt start.
- `page()`, `xpBar()`, `xpDialog()`, `wordArt()`, `strokeWord()`, `galaxy()`, `cursorHand()`: hele Y2K-siden. Zoom-ud: tegn forrige scene inde i afspilleren med skala `PL.h/H`, og zoom siden fra `H/PL.h` til 1 omkring afspillerens midte. BSOD + CRT-sluk (linje der klapper sammen til en prik).
- `cassette()` → månen, `proj(x,y,z)` + `street()`: linjetegnet 3D-kanal (facadeplaner udfyldt mørkt FØR stregerne, vinduer, gule vinduer, lygter med glød, vandstriber + refleksion af det gule vindue), `waves()` bølgelinje-himmel.
- `grain()` (trinvis korn 12 fps), `vignette()`, `icon()` (hjerte, flueben, taleboble til outroen).

## 4. Fælder fundet under træningen
- **Tilt ned = horisonten kommer nedefra.** Vanishing-punktet skal starte UNDER skærmen (vy≈2900) og glide op; ting på himlen (månen) forlader billedet OPAD.
- **Clip ikke ved horisonten**, når der er bygninger: de rager op over den. Udfyld facadeplanerne mørkt, ellers skinner himmel-mønstret igennem stregtegningen.
- **Former, der ligger på et bord, skal squashes max ca. 0,65–0,7** vertikalt. Ved 0,42 kunne kronen ikke læses.
- **Emoji findes ikke i headless Chromium** (bliver til tomme kasser): tegn ikoner med canvas-paths, eller brug tegn som ▶ ◀) [ ].
- Ved zoom fra fuld skærm ind i et 16:9-vindue: start-zoom = `H/vindueshøjde`, så første frame er identisk med forrige scene (sømløst).
- Figurer, der går ind i en korridor, skal starte ved z≈1,6 (ikke 1,0), ellers er fødderne under billedkanten.

## 5. Referencekvalitet: finish-laget (SKAL med i hver video)
Læs `references/finish-referencekvalitet.md`. Kort fortalt: en canvas-tegning ligner først referencen, når den ligner et FOTO af papir/film. Det kræver:
- fotograferet papir med kraftig vignet (multiply);
- grain der skifter hver frame (sort løftes til ~#171717) og støv;
- objekter på 2'ere i papirstilene;
- beat-bob på hver ottendedel og punch på nøgleord;
- langsom kamera-drift, så der sker noget i ~70 % af alle frames;
- papirklip-skygger og facetterede figurer med de målte proportioner;
- halftone-grå til sekundære figurer;
- tekst-slam med grå smear i 3 frames, og gamle linjer der går grå, blurrer og glider op;
- push-overgange med glat motion blur og overshoot.

Kode: `template/fin.js` (paper, vig, grain, dust, step, bob, cut, rp, halftone, brush, smear, tex + nyt: film, weave, resample/alignOff/rot/morph, plume, lumMask, shake, bounce). Gammel film, morph-overgange, delt sort/hvid tekst, drop-shake, røg med korn og cast shadows er bygget i `template/piktogram-noir.html` (N21) og beskrevet i skill **lyrik-videos-dk** (`references/scene-opskrifter.md`), som også har hjerte→døre, diskette→sol→by, YouTube 2012, projektor, brands og sedler. Færdige eksempler:
- `template/piktogram-pro.html` (N24/N21 genopbygget med egne motiver, lyd `beat3.py`);
- `template/stile-pro.html` (mørkt papirklip N27, filt-collage N06, 404-nat N11, grøn ild N08, match-zoom sol→måne, lyd `beat4.py`);
- `template/stil-kit-2.html` (første batch-2-øvelse, uden finish, til sammenligning).

Mål din egen video med `tools/finish_scan.py` (ligger i `template/`) og sammenlign med tabellen.

## 6. Batch 2: 29 nye referencer (N01–N29) og stilfamilier
| Stilfamilie | Videoer | Skill |
|---|---|---|
| Piktogram (creme papir, sort silhuet, ét rødt) | V1, N01, N03, N05, N16, N17, N19, N21, N22, N24, N29 | piktogram-lyric-stil + `references/piktogram-ordbog.md` + `piktogram-pro.html` |
| Mørkt papirklip | N27 | papirklip-moerk-lyric-stil |
| Filt-collage sommer | N06 | papir-collage-lyric-stil |
| 404-nat gradient | N11, N14 | gradient-nat-lyric-stil |
| Grøn ild | N08 | groen-ild-lyric-stil |
| Nat-streg / natkørsel / neon-avatar / VHS / graffiti / chat / månegade | V5, N13, N23, N26 / N25 / N15 / N02 / N09 / N20 / N04 | de eksisterende <stil>-lyric-stil-skills (finish-tal i tabellen) |

Klip-rytme (gns. s pr. hårdt klip): piktogram 1,3–2,0 (lange byggende 3,7–5,3), mørkt papir 5,1, 404-nat 1,9–3,6, neon 3,3, collage 2,8, grøn ild 2,4. Nat-streg, chat og natkørsel har 0 hårde klip. Fulde noter: `traening/referencer/NOTER.md`.

## 7. Plugins og hentede skills
- **Motion Reel** (installeret 2026-12-10): beat-grid, shot list, kritik-loop på kontaktark, three.js 3D, -14 LUFS-mix. Brug den til lyd-mix og kritik-loopet, når en video skal leveres.
- **HyperFrames-skills** (Apache 2.0) ligger i `skills/_downloadet/hyperframes/`: `reverse-any-video/references/match.md` (tekst målt efter blæk, ord gennem hele livet, retningsbestemt motion blur, sweep-fill, glas-tekst) og `style-sampling`. Deres CLI kræver konto/cloud, så brug kun metoden og opskrifterne.
