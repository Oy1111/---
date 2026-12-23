---
name: lyric-video-ultimate
description: "Ultimativ lyric-video (TikTok 9:16, 1080x1920) hvor HVER kørsel opfinder en helt ny, gennemarbejdet edit-stil: graphic novel, projektor, Y2K-web, linjetegning, papir-klip, landkort, plakat-noir, 2,5D-nat og uendeligt mange flere. Kan bygge stilen ud fra et billede eller albumcover, søge en rapper frem på nettet og lave ham om til en karakter, fortælle sangen som en historie eller køre det hele som én kamerabevægelse. Brug når brugeren skriver lyric-video-ultimate, 'ny stil', 'lav en stil ud fra det her billede/cover', 'lav rapperen om til en karakter' eller sender en sang til en lyric-video og vil have noget vildt og nyt."
---

# Lyric-video ultimate

Svar altid på dansk. Skillet er brugerens "mester-skill" til lyric-videoer. Den har ét løfte: **hver gang den bruges, kommer der en NY stil**, som er lige så gennemarbejdet som referencerne i `references/stil-bibliotek.md`, og aldrig en kopi af en tidligere stil. Motoren (ord-sync, render, outro, film-look) genbruges fra de andre lyric-skills. Det nye her er, at stilen opfindes og bygges med omhu, og at hver scene får lang tid.

**Start ALTID med at læse `references/hukommelse.md`** (brugerens præferencer, hvad der virker, fælder). Slut ALTID med at opdatere den (§8).

Læs disse filer, når de bliver relevante:
- `references/stil-bibliotek.md`: de 7 referencestile nedbrudt til "stil-DNA" og listen over de gemte stil-skills.
- `references/stil-generator.md`: de akser, nye stile bygges af, og hvordan man sikrer, at en stil er ny.
- `references/karakter-pipeline.md`: find en rapper på nettet og gør ham til en karakter.
- `references/cover-til-verden.md`: albumcover eller billede → palet, motiver og en hel verden.
- `references/scene-haandvaerk.md`: tjeklisten for hver scene (lag, lys, sekundær bevægelse, kamera, overgang).
- `references/stil-register.md`: ALLE stile, der er lavet med skillet. Læs den før hver ny stil, og skriv i den bagefter.

Scripts i `scripts/`:
- `character.py FOTO UD [--looks …] [--tint #hex --dark #hex --light #hex]`: udklip + 7 karakter-looks (projector, duotone, cel, poster, ink, halftone, sticker) + kontaktark.
- `palette.py BILLEDE [swatch.png]`: palet og roller (bg, ink, accent, glow, mid) fra et cover eller en reference.
- `reference_sheet.sh VIDEO UD`: kontaktark, frames og klip-rytme fra en referencevideo.
- `render.mjs`: Playwright-render af en canvas-side (`node render.mjs video side.html ud.mp4 --fps 30 --audio klip.wav --workers 4`) eller stills (`node render.mjs stills side.html mappe 1.0 2.5 …`).
- `sheet.py MAPPE ud.jpg [kolonner]`: stills-ark til kontrol.
- `scripts/ord/`: præcise ordtider. Engelsk/andre sprog: `fw_multi.py` (faster-whisper, flere modeller × offsets) → `fw_median.py` (difflib mod teksten, median pr. ord, viser uenighed) → `gen_timing_eksempel.py` (markup + overrides → timing.js). Dansk: samme kæde med `fw_multi.py --models mobiuslabsgmbh/faster-whisper-large-v3-turbo --offsets=-1.2,-0.5,0,0.3,0.7 --lang da` (fulde repo-navne virker) og `fw_median.py` (ALIAS-kort for talesprog: hva'→hvad, sku'→skulle …); alternativt asr.py, scan.py, align.py, verify.py (sherpa-onnx; se hukommelse.md). Mål taktlængden ud fra afstanden mellem to vers – librosa giver ofte 4/3-fejl.
- `templates/graverings-motor/`: canvas-motor til GRAVEREDE stile (pengeseddel, kobberstik, frimærke, aktiebrev). Hver scene tegner en blød tone, og en pixel-pass laver den om til verdens-forankrede intaglio-linjer med linje-oktaver (uendelig zoom fra hel seddel til makro). Den har også guilloche/rosetter/mikrotekst/serienumre, blindpræg→tryk-nøgleord, UV-lampe, overgangene dive/press/flip og tekst og vandmærke, der skifter farve efter baggrunden. Se README.md.
- `scripts/engrave.py FOTO UD [--crop --spacing --tone]`: foto → graveret portræt-PNG (CLAHE, bølgelinjer der bøjer om ansigtet, krydsskravering). `--tone` gemmer også tonebilledet til graverings-motoren.
- `templates/kridt-motor/`: canvas-motor til KRIDT-stile (fortovskridt på våd asfalt om natten). Procedural asfalt med højdekort, et kridt-pass pr. pixel (kridtet sætter sig på stenene), lampekegler/vådt skær/regn, én verden hvor kameraet kører rundt om en karré mellem stationer (to baner), boble-bogstav-nøgleord, børnefigurer, doodles og rigtige ting oven på kridtet. Se README.md.
- `scripts/loop_check.py side.html`: renderer frame 0 og TOTAL−1/FPS og viser forskellen (bånd + maske). Kun tekst/note/outro må afvige. Kør det før hver endelig render.
- `templates/glas-motor/`: canvas-motor til GLAS-stile (blyindfattet farveglas med baglys: kirkevindue, Tiffany, mosaik). Scenerne tegner flade farveformer, og et pixel-pass gør dem til glas med bly, Voronoi-snit, glastekstur, baglys, frost og grisaille. Verdenen er periodisk i rum og tid (kopi n tegnes ved y − n·PERIOD med tiden t − n·TOTAL), så loopet er automatisk. Den har også medaljoner, glasfigurer og glasbogstaver, der tændes på ordet, samt bevægelses-uskarphed ved pisk-pans, hvor teksten forbliver skarp. Se README.md.
- `templates/cyanotypi-motor/`: canvas-motor til FOTOGRAM-/CYANOTYPI-stile (solkopier, blueprints, herbarier, mørkekammer). Arkene tegnes som masker (blokering, belægning), og et pixel-pass fremkalder dem: eksponering → skyl → hvide silhuetter på preussisk blå, vådt skær og solstreif. Kemien er ord-hændelsen: fremkald på nøgleordet og bleg væk på "uden …". Rigtige ting i farver ligger på arket og løftes af. Verdenen er periodisk (automatisk loop), kameraet har en fartprofil med langsomme zoner, og tekst og outro er papirstrimler, der fremkaldes. Se README.md.
- `templates/blik-motor/`: canvas-motor til BLIK-stile (litograferet bliklegetøj, emaljeskilte, jukebokse, flipperspil, spilleautomater). Alt tegnes fladt i lag (lak, materiale, højde), og et pixel-pass laver trykt blik: pude-præg, softbox-refleks, halvtone i lakken, slid ved kanterne og emissive pærer. Kabinettet er fast; i ruden er der et hjul med 12 paneler à 2 takter (loopet er automatisk). Tekst er blikplader, der vipper om på ordet. Outroen er en udbetalingsplade, og titlen står i skilt og bånd. Se README.md.
- `templates/stof-motor/`: canvas-motor til STOF-stile (voksprint/Ankara, batik, kanga, bandana, silketørklæde). Scenerne tegner fladt i to lag (farve + kontur-tryk) i stofkoordinater, og et pixel-pass laver trykt stof: vind-folder, forskudt farvelag, crackle i voksen, vævning og voksglans. Helte-motiver står som hvid voks og FARVES på nøgleordet (`waxDye`). Scener skifter ved, at næste stof KASTES ind over det gamle (bølgende kant, rullet søm, skygge). Tekst er skrædderkridt, der bliver trykte bogstaver. Outroen er et hang-tag. Se README.md.
- `scripts/klip_plan.mjs timing.js|side.html`: planlæg klippene FØR scenerne bygges. Viser pausen mellem hver linjes sidste og næste linjes første nøgleord, foreslår overgangsvinduer og udskriver `CUTS`.
- `scripts/overgang_check.mjs side.html`: lister ord, der synges under hver overgang (siden giver `TRANSITIONS`), og fejler, hvis et nøgleord lander i en overgang. Kør det før render.
- `scripts/halftone.py TONE UD [--mask --cell --angle --ink --paper]`: tonebillede → halvtone-prikker + papir-silhuet (læg silhuetten under prikkerne).
- `templates/maler-motor/`: canvas-motor til MALEDE stile (olie-impasto der koger, lærred, glød, regn, overgange ripple/flare/brush/smoke, pensel-afslørede nøgleord, tegnede figurer med poser). Se README.md. Skift palet, strøg og typografi, så stilen bliver ny.
- `templates/remotion-papir/`: Remotion-startkit (papir-lag, parallax, skygger, captions-markup, papir-wipe, stills.mjs). Genbrug motoren, men opfind altid ny stil ovenpå.
- Fonte (Anton, Playfair Display italic, Space Mono) ligger i `fonts/`. Flere fonte: `npm pack @fontsource/<navn>` og brug `files/<navn>-latin-*.woff2` (latin dækker æøå).

## 0. Hvad brugeren vil have (barren)
- **Fedt, ikke simpelt.** Hver stil skal kunne stå ved siden af referencerne: rige lag, rigtigt lys, tekstur, detaljer, figurer, der ligner noget, og kamera, der lever. En flad baggrund med en tekst og ét ikon er en fejl.
- **Lang tid på HVER scene.** Byg én scene ad gangen, render stills af den på 3 tidspunkter, se dem, og forbedr mindst én gang, før næste scene påbegyndes. Lav aldrig 15 hurtige scener i ét hug. Det er hellere 10 scener, der hver er et lille kunstværk, end 25 skitser.
- **Engageret i hver video.** Læs teksten som et manuskript, find dobbeltbetydninger, ordspil og en rød tråd, og giv hvert nøgleord sin egen hændelse på præcis det ord.
- **Uendelig variation.** Ny stil hver gang, så ingen video ligner den forrige (se `stil-register.md`). Nogle stile har mange scener, andre er én verden, hvor kun kameraet bevæger sig.
- **Altid et loop.** Slutningen glider direkte over i starten (outro på åbningsscenen), så seeren ser den igen uden at opdage klippet.
- **Perfekt når der er en reference.** Sender brugeren et billede, et cover eller en video, rammer stilen dens niveau og grammatik: palet, streg, lys, typografi, tempo. Den bliver alligevel et eget univers (se §9).

## 1. Vælg tilstand ud fra beskeden (de kan kombineres)
| Brugeren siger/sender | Tilstand | Gør |
|---|---|---|
| "lyric-video-ultimate" + sang, intet andet | **Ny stil** | Generér en frisk stil med `stil-generator.md`, som ikke findes i registret. |
| "ny stil" på en sang, der allerede er lavet | **Ny stil, samme timing** | Genbrug ordtider og lyd, byg en helt anden verden, og gem som `(edit v2)`, `v3` … |
| Et billede/screenshot "lav sådan en stil" | **Stil fra billede** | Analysér billedet (§3), byg stil-DNA, og lav videoen i den stil. |
| Et album- eller sangcover | **Cover-verden** | `cover-til-verden.md`: hele videoen bliver en rejse gennem coverets univers. |
| "Rapperen X skal med som karakter" | **Karakter** | `karakter-pipeline.md`: søg, hent, skær ud, stilisér og placér ham i alle scener. |
| "Historiefortællende" / "fortæl historien" | **Historie** | Graphic-novel-grammatik (Rød dør-DNA): hovedperson, kapitler og bogstavelig handling linje for linje. |
| "Kun kamera" / "ingen scener" / "én tagning" | **Én verden** | Ét sammenhængende sted, hvor kameraet rejser mellem stationer (se også `en-tagning-lyric-stil`). |
| En referencevideo | **Ny gemt stil** | `reference_sheet.sh` → DNA i `stil-bibliotek.md` (eller en ny `<navn>-lyric-stil`) → brug den. |

Er der tvivl om tilstanden, så vælg selv den mest spændende og sig det i én linje. Spørg kun, hvis der mangler noget, der ikke kan gættes (se §2).

## 2. Input og tidslinje
- Brugeren sender lyd (mp3/m4a/wav), "Kunstner - Titel", tekst (ofte HappyScribe-tekst eller .srt med tidsstempler) og evt. billeder, cover eller noter om slang.
- **Find afsnit og ordtider præcis som i `viral-lyric-edit`** ("Finding the section and timing") og `lyric-video-cinematic` §8 (Whisper turbo, scanning med korte vinduer og verifikation af nøgleord). Mangler der både tidsstempel og .srt, så bed om .srt (eller tidsstemplet), før der bygges.
- Standardlængde 40 s (inkl. outro på ~4–6 s), medmindre brugeren siger andet. Gem timing som `words.json` `[[ord, tid], …]`, `beats.json` og `lines.json` i projektmappen, så "ny stil" kan genbruge dem.
- Find beats/downbeats og energi (librosa) → sektioner (vers/hook/drop), så kameraet og skiftene følger musikken.

## 3. Byg stilen (før der tegnes noget)
Udfyld et **stil-DNA-kort** og vis det kort for brugeren (3–8 linjer) sammen med storyboardet:
```
STIL: <navn i to ord>          KONCEPT: <én sætning, hele videoen hænger på den>
MEDIE: <fx graphic novel / projektor-foto / Y2K-web / blæk-streg 3D / papir-klip / plakat>
PALET: bg #… · mid #… · ink #… · accent #… (· glow #…)   LYS: <én tydelig lyskilde-logik>
FORM: <streg/fyld/tekstur/kornet>   FIGURER: <hvem, hvordan tegnet, kunstnerens rolle>
KAMERA: <scener med klip / én verden med rejse / fast figur + skiftende bagtæppe>
OVERGANGE: <match-cut på form / lyskegle / wipe / popup / side vendes …>
TYPOGRAFI: små ord <font/farve> · store ord <font> · nøgleord <særlig behandling>
MOTIV: <et gennemgående objekt, der ændrer sig hen over videoen>   OUTRO: <titlen inde i verdenen → LIKE/FØLG/SKRIV>
```
- **Fra billede/reference:** kør `palette.py` og se billedet i fuld størrelse. Beskriv medie, stregtykkelse, fyld (fladt/gradient/tekstur), lys, skygger, hvordan figurer er bygget (proportioner, ansigter, tøj), typografi og komposition (hvor sidder teksten, hvor sidder motivet). Byg DNA'et ud fra det. Mål for "perfekt": en still fra videoen ved siden af referencen skal ligne samme kunstner og serie.
- **Ny stil uden reference:** brug `stil-generator.md` (vælg én værdi på hver akse, tjek registret, og forkast hvis den ligner noget tidligere).
- Hold DNA'et hele videoen: én palet (eller en bevidst palet pr. sektion), én typografi-logik, ét figur-system.

## 4. Manuskript → shotliste → storyboard
1. **"Historien: …"** i én sætning + konceptet. Find hovedperson, rød tråd, gennemgående motiv og sangens stærkeste ord (wow-øjeblikket).
2. **Shotliste pr. linje:** tid · tekst · nøgleord · billede · udsnit (total/halvnær/detalje) · lys · `ORD → hændelse` (mindst én pr. linje, gerne 2–3) · kamera · overgang. Aldrig to ens udsnit i træk.
3. **Bogstaveligt + ordspil:** steder → selve stedet (eller et kort med rute), tal → antal ting / tallet fylder skærmen, handlinger → handlingen, abstrakte ord → et symbol (skygge på væg, tom stol, ur, hjerte på en snor). Dobbeltbetydninger er guld.
4. **Scener eller kamera?** Vælg bevidst pr. sektion: (a) klip pr. frase (2–3 s, skift på downbeat), (b) én verden, hvor kameraet glider fra station til station, (c) fast figur + skiftende bagtæppe, (d) dvælende scener (4–8 s), hvor kun kamera, lys og detaljer ændrer sig, mens ordene kommer. Et godt edit blander typisk to af dem (fx vers = én verden, hook = hurtige klip).
5. **Storyboard:** 10–16 lodrette rammer i ét billede (detaljerede SVG/canvas-skitser i den rigtige palet) med tid, tekst, `ORD → hændelse` (blå), kamera (gul) og overgang (grøn). Vis storyboard + stil-DNA, og byg derefter videre (brugeren vil have, at du bare kører, medmindre de har bedt om at godkende først).

## 5. Byg scenerne (her bruges tiden)
- Én HTML-side med canvas (kontrakt: `#c`, `renderAt(t)`, `TOTAL`, `window.ready`, `?scale=`; 1080×1920) eller et Remotion-projekt, når der skal ægte 3D/React til (se `neon-avatar-lyric-stil` → "Ægte 3D i Remotion"). Øverst i filen: `WORDS`, `LINES`, `SCENES`, `HITS`, `PALETTE`, så timing rettes ét sted.
- **Konturlag + farvelag:** tegner en stil streger i et separat lag oven på farverne, så skal et fyld også viske stregerne UNDER sig ud (`destination-out` i kontur-laget, se `dye()` i `templates/stof-motor/dye.js`). Ellers skinner baggrundens mønster-streger igennem forgrundens figurer.
- **Overgange må aldrig ligge oven i et nøgleord** (spin, wipe, klip): læg dem i pausen mellem en linjes sidste nøgleord og næste linjes første. Er der ingen pause, så lav ord-hændelsen i skærmrum (fx et mærke på glasset), så den overlever overgangen. Tjek med `scripts/overgang_check.mjs`.
- **Byg scene for scene** efter tjeklisten i `references/scene-haandvaerk.md`: ≥4 dybdelag, én tydelig lyskilde, tekstur/korn, mindst 2 sekundære bevægelser (røg, støv, hår, regn, blink, flimmer), kamera der altid bevæger sig, ordhændelser på præcis ordtiden og en designet overgang ind og ud.
- Efter hver scene: `node scripts/render.mjs stills side.html stills/<scene> t1 t2 t3` → se billederne (beskåret tæt på ansigter, hænder og objekter) → ret → næste scene. Gem en backup af siden før hver større rettelse.
- Genbrugsfigurer og -objekter bygges som funktioner med options (vinkel, lys, udtryk), så de bliver konsistente på tværs af scener.
- Typografi efter DNA'et: små fyldord i italic serif (accentfarve), normale ord i heavy grotesk med versaler, og nøgleordet stort med stilens særlige behandling. Ord dukker op på deres ordtid (pop 1.15→1.0 + fade 0,12 s, eller stilens egen reveal), og ord, der ikke er sunget endnu, kan stå svagt. Teksten holdes i den øverste tekstzone (y≈180–620), medmindre stilen gør teksten til en del af scenen (skilt, popup, seddel, spray). To tekstbidder må aldrig stå oven i hinanden: den næste toner først ind, når den forrige er væk, og bidens sidste ord står mindst 0,16 s (se `chunkWin()` i `templates/maler-motor/text.js`). Tekst inde i verdenen (skilte, skærme, titler) tegnes skarpt EFTER efterbehandling/maling med samme kamera-transform, ellers bliver den ulæselig. Skifter baggrunden mellem lys og mørk i samme stil, så lad tekstfarven følge med: mål lysheden bag tekst-blokken (`chunkL()` i `templates/graverings-motor/text.js`) og skift til lys tekst med mørk halo, når det er mørkt.

## 6. Kontrol før render
- `sheet.py` på 2 stills pr. scene → ét ark. Tjek: læselig tekst, palet og lys konsekvent, scenen matcher ordet, ingen tomme/flade scener, ingen to scener ens.
- Nærbilleder: ansigter (øjne, mund, kvinder ligner kvinder), hænder der griber om ting, væske/røg fra kilden og objekter, der ligger rigtigt i rummet (tjeklisten i `lyric-video-cinematic` §3b).
- Ord-sync: kontrollér nøgleordene mod lyden (cinematic §8). Brugeren tjekker det altid.
- Spørg dig selv: "Ville det her kunne stå ved siden af referencerne?" Hvis nej, så forbedr de svageste 3 scener, før der renderes.

## 7. Render og efterbehandling
- `node scripts/render.mjs video side.html "Kunstner - Titel.mp4" --fps 30 --audio klip.wav --workers 4` (render i baggrunden, og hold øje med fremdriften).
- Film-look efter stilen (kun når det passer): bloom/halation, korn, let rgbashift, vignet og flimmer via ffmpeg som i cinematic §9 (`-crf 21 -maxrate 14M`).
- **LOOP ALTID (brugerens faste regel):** videoen skal loope sømløst på TikTok. Sidste scene ender PRÆCIS i åbningsscenens første billede (samme kamera, baggrund, røg/regn/partikler – kør dem med `t − TOTAL`, så de fortsætter ind i loopet), og outroen ligger oven på det billede. Ingen ind-/udtoning til sort. Lyden: `scripts/loop_audio.py sang.mp3 START SLUT klip.wav --beats beats.json` (længde = helt antal takter, crossfade bagt ind i begge ender); brug den udskrevne længde som TOTAL. Er SLUT låst (næste vokal begynder lige efter, eller der er et producer-tag før START), så brug `--bars N --barlen SEK`: START regnes baglæns fra SLUT, og scriptet advarer, hvis crossfadet rammer vokal. Tjek med `scripts/loop_check.py side.html` (frame 0 og `TOTAL − 1/FPS` skal være ens bortset fra tekst/outro). Alt, der kan ses fra loop-billedet, skal være i samme tilstand ved 0 og TOTAL – også stationer, der tegnes over tid, og glimt/flimmer (brug perioder, der går op i TOTAL). Se `references/scene-haandvaerk.md` → Loop.
- **NOTE ALTID (brugerens faste regel):** en TikTok-tekst-note som i referencerne ("Gillis mest undervurderede sang?", "POV: din storebror har 2 telefoner"): SORT afrundet label (rgba(0,0,0,.88), radius ~20) med hvid fed TikTok Sans (`fonts/tiktok-sans-latin-700-normal.woff2`, ~44 px), centreret ved y≈1240 (0,645 H), 1–2 linjer. KUN i starten: toner ind 0,2→0,6 s og ud 3,6→4,1 s (blød fade, ingen pop) – derefter er den væk resten af videoen. Skrives på sangens sprog: engelsk sang → engelsk note ("POV: you went from friends to lovers", "Dave's most underrated verse?"), dansk sang → dansk. Kode: `NOTE`/`drawNote()` i `templates/maler-motor/main.js`.
- **VANDMÆRKE ALTID:** **MUSICFRAMES på engelske sange, RAPFRADK på danske** (2026-12-23) – lille, gennemsigtigt (hvid ~.3 alpha, TikTok Sans 700 ~36 px, let spærret), centreret lige under noten (y≈1310), på HELE videoen inkl. outro. **Farven følger baggrunden:** på lyst papir/lyse stile skiftes til mørk blæk ~.29 alpha, ellers forsvinder det (mål lysheden bag det i den færdige frame: `measureWM()` i `templates/graverings-motor/main.js`). Hold outro-titlen fri af det (titlen starter under y≈1340). Kode: `WATERMARK`/`drawWatermark()` i `templates/maler-motor/main.js`.
- Outro (sidste 4–6 s, oven på åbningsbilledet): titlen vises først INDE i verdenen (på et skilt, en diskette, en vinylplade, en popup, en plakat), derefter kunstner + titel og rækkerne ♥ LIKE "hvis den ramte" · ✓ FØLG "for mere" · 💬 SKRIV "hvad du synes" + "og ønsk det næste nummer" i stilens typografi. Ingen TikTok-logo eller -watermark.
- Lever: MP4'en (send den med SendUserFile), stil-DNA-kortet og en kort liste over 3–5 af de bedste ord-hændelser.

## 8. Efter hver video: opdatér hukommelsen og gør skillet bedre (OBLIGATORISK, uden at blive bedt om det)
Videoen er ikke færdig, før alle punkter herunder er gjort, synkroniseret og committet:
- **Hukommelse:** tilføj/ret i `references/hukommelse.md`: nye præferencer fra brugeren, videoen i "Lavede videoer", hvad der virkede, og nye fælder. Slet det, der ikke længere er sandt.
- **Forbedr skillet med mindst én konkret ting** pr. video: et genbrugeligt script/komponent i `scripts/` eller `templates/`, en skarpere regel i SKILL.md eller en ny teknik i en reference-fil. Skriv i commit-beskeden, hvad der blev bedre.
- **Synkronisér alle kopier:** `skills/lyric-video-ultimate/` (repo) → `.claude/skills/lyric-video-ultimate/` og `~/.claude/skills/lyric-video-ultimate/`, og byg `dist/lyric-video-ultimate.zip` igen. Commit og push.
- Tilføj stilen i `references/stil-register.md` (sang, stilnavn, koncept, medie, palet, nøgleordsbehandling, kamera-grammatik), så den aldrig gentages.
- Nye tekniske lærdomme (fælder, gode tricks, nye effekter) skrives i den relevante reference-fil.
- Ny referencevideo fra brugeren → nyt DNA-afsnit i `stil-bibliotek.md` (eller en egen `<navn>-lyric-stil`, hvis den er stor) + en note i `viral-lyric-edit`'s liste over gemte stile, hvis den skill er i brug.

## 9. Regler (altid)
- **Rigtige personer:** kunstneren/rapperen må med som stiliseret karakter (projektor-foto, duotone, sticker, tegnet karakter) ud fra brugerens egne fotos eller pressefotos fundet på nettet (se `karakter-pipeline.md`). Vis aldrig en rigtig person med våben, stoffer eller i noget nedværdigende eller seksuelt, og lad aldrig ansigtet blive en grim karikatur. Våben- og stof-ord vises som symboler eller dobbeltbetydninger (9'ere → trøjenumre, skud → kamerablitz, "hvæs" → røg/damp/en dampende kop).
- **Brands og andres værker:** brug de rigtige logoer på tingene, når mærket er i teksten eller hører til tingen (brugeren 2026-12-23: "altid rigtige mærker/logoer"). De ligger i skillet `lyrik-videos-dk`, `template/ting/maerker.py`. Få det aldrig til at ligne en reklame eller et samarbejde. Tegn ikke kendte tegneseriefigurer, og kopiér ikke andres cover-art 1:1. Sangens eget cover må vises (fx i outroen), og verdenen bygges ud fra dets palet og motiver.
- **Referencer = niveau og grammatik, ikke kopi:** tag referencens håndværk, kamera og typografi-logik, men lav eget univers, egne motiver og egne farvevalg inden for DNA'et. Kopiér aldrig andre skaberes watermark/handle.
- Teksten skrives kun ud for sange, brugeren selv har givet teksten til eller ejer, aldrig udgivne numre, de ikke har sendt tekst til.
