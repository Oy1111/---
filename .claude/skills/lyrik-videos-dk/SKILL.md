---
name: lyrik-videos-dk
description: "Brug ALTID det her skill af dig selv, når brugeren sender en sang (mp3, m4a, wav), en sangtekst, et YouTube-link, et cover eller en referencevideo, eller skriver 'Lav den 55 sec lang', 'lyrik-video', 'edit', 'ny stil'. Brugeren skal ikke skrive en kommando. Master skill for TikTok lyric edits of Danish and English songs (9:16, 1080x1920, seamless loop): finds ONE new idea in the song itself every time (a double meaning, one thing, one place), draws material, camera and how much the cover may decide, and shows each word as the real thing with the real brand logo exactly when it is sung (Lidl sign, bus 5C to Nørrebro, Danish banknotes, Danske Bank cash machine, a Mercedes, a Rolex, a hand wiping foggy glass, a knitted mask). Every edit gets a new idea AND a new look built from real photos of the rapper, real things and real light (never flat vector drawings); one single Blender object is fine, a whole 3D video only when the user asks for it, and any of the 139 saved styles comes back when the user says its name ('brug 3D', 'brug Piñataen'). Holds the user's rules, the memory, the list of used styles, an idea bank, measured techniques from the reference videos and ready building blocks. Use it also when the user says how the videos should be, so the wish is saved here."
---

# Lyrik-videoer DK: master-skillet

Svar altid på dansk, kort og konkret. Alt om videoerne ligger her: regler, hukommelse, stile, idéer, greb og kode. Reglerne i repoets `CLAUDE.md` går forud, og den nyeste besked fra brugeren går forud for alt.

## 0. Fra sang til færdig video (følg det hver gang, uden at spørge undervejs)

1. **Find de nyeste regler** (§0b), og læs toppen af `HUKOMMELSE.md`.
2. **Kig på linket:** `python3 stile/link.py LINK mappe`. **Hent musikvideoen:** `python3 stile/musikvideo.py "Kunstner - Titel" mappe` (30 sekunder i 1080p, delt i klip). Har sangen en, så er klip fra den med i videoen (brugeren 2026-12-31).
3. **Træk udseende og opbygning:** `python3 stile/vaelg_stil.py "Kunstner - Titel"`. Den giver udseende, materiale, farver, **form** (hvordan videoen er bygget), skrift, kamera, klipperytme, coverets rolle og tre greb. Har sangen en færdig idé (`stile/ideer.json`, 62 titler), så kommer den øverst. **Har brugeren nævnt en stil** ("brug 3D", "brug Piñataen", "den med tatoveringerne"), så kør `--brug "NAVN"` i stedet. Hele 3D-film bliver aldrig trukket, kun brugt på ordre (skillet **3d-lyric-stil**).
4. **Find idéen i sangen** med `references/idebank.md` (§1 opskriften, §2 ord med to betydninger), og byg den i den form, der er trukket. "Hvert ord bliver til en ting på samme sted" er vores vane og ikke en idé (9 af 14 videoer var bygget sådan, 2026-12-24). Tjek den: `python3 stile/vaelg_stil.py --ide "tingen stedet grebet"`. Skriv idéen til brugeren i én sætning, og gå i gang.
5. **Lyd og ordtider** (§1.1), udsnit på et helt antal slag, og loop-lyd.
6. **Scene-plan:** én bogstavelig hændelse pr. linje, præcis på ordet (§3). Brug 4-6 greb fra `references/reference-teknik.md`.
   **Skriv samtidig listen over AI-klip:** hver linje, som hverken musikvideoen, et foto eller en færdig ting kan vise, får et klip. Start dem i baggrunden: `python3 stile/ai_video.py plan.json mappe` (3-8 klip, ca. 3 minutter pr. klip, gratis og uden konto). Prompts, grænser og Higgsfield: `references/ai-video.md`. Aldrig AI af rapperen, og ingen gamle arkivfilm af dig selv.
7. **Byg.** Begynd i **`template/lys/README.md`**: motoren til den rigtige stil (rigtige materialer, lampe, skygge, korn, ren skrift, vand, Blender-ting som lag) med en startfil og tolv eksempler, som brugeren har set. Er udseendet et af de otte flade (Blækfilm, Dørspion, Kæmpeprikker, Én farve, Afgangstavle, Telenovela, Fotokopi, Kontaktark), så ligger de i `template/look/README.md`, men giv dem lys, skygge og korn. Tingene ligger færdige i `template/ting/README.md`: ægte logoer, biler, penge, automat, telefoner, ur, skilte, papirer og overgange ligger færdige. **Alle mærker i videoen er de rigtige** (brugeren 2026-12-23 kl. 21.32). Find rapperen med `python3 stile/rapper.py "Navn" mappe --link LINK`, og find manglende logoer med `python3 stile/logo.py find "navn"`.
8. **Look-tjek, før resten bygges** (brugeren 2026-12-24): tre færdige prøvebilleder → `python3 stile/look_tjek.py a.png b.png c.png`. Se på arket. Ligner det flade tegninger, en hel 3D-film eller en af de seneste seks videoer, så lav udseendet om, ikke detaljerne.
9. **Se det hele på kontaktark**, ret, render, og mål loop og ordtider (§5).
10. **Send videoen**, så snart den er klar.
11. **Gem alt i skillet** (§0c), commit og push.

| Behov | Læs |
|---|---|
| Hvad der virker, fælder, og alt brugeren har ønsket (med dato) | `HUKOMMELSE.md` |
| Nye idéer, ord med to betydninger, "når sangen siger …" | `references/idebank.md` |
| Grebene i referencerne med tider, tekst, overgange, rapperen, coverets fire roller | `references/reference-teknik.md` |
| Hvilken referencevideo viser hvad, og tjeklisten for en ny idé | `references/reference-katalog.md` |
| Idéer til 62 rigtige sange (12 med billede, kode og nummer) | `stile/ideer.json` (`--ideer`), `stile/12-nye-ideer.jpg`, `template/ide/README.md` |
| Lodtrækning, look-tjek og alle 139 gemte stile med navn, kode og preview | `stile/vaelg_stil.py` (`--liste`, `--brug "NAVN"`), `stile/look_tjek.py`, `stile/kartotek.json`, `stile/README.md` |
| 3D, når brugeren siger det | skillet **3d-lyric-stil** |
| Koden til stile fra andre grene | `stile/arkiv/<navn>/` (`HERFRA.md` siger, hvor film og sang ligger) |
| Opskrift på hver stil, scene for scene (§A til §CK) | `references/scene-opskrifter.md` |
| **Klip fra musikvideoen og AI-video** (hvad man tager hvornår, prompts, grænser) | `references/ai-video.md`, `stile/musikvideo.py`, `stile/ai_video.py` |
| Rapperen som udklip, musikvideo, maske | `references/rapper-og-musikvideo.md` |
| Ægte mærker, billeder af rapperen, penge, kreditering | `references/billeder-og-brands.md`, `stile/logo.py`, `stile/rapper.py` |
| **Præcis som brugerens referencer:** tre motorer, der er målt og lagt side om side: `projektor/` (Gadepenge), `fotokopi/` (Top Boy), `lysbord/` (Holy Moly), hver med en hel video som eksempel. Værktøjerne til prøvebilleder, render og levering er `vaerktoej/` | `template/lys/projektor/README.md`, `template/lys/fotokopi/README.md`, `template/lys/lysbord/README.md` |
| Mange billeder af rapperen, og rigtige fotos af ting | `stile/soeg_video.py` (find hans egne videoer), `stile/hent_yt.py navn=ID` (cover og tre billeder i 1280x720 fra hver), `stile/soeg_foto.py ark.jpg "navn=engelsk ord"` (frie fotos) |
| **Coveret bliver hele verdenen** (som Molo – Udsigt): tag tingene ud, lav bunden til 9:16, skriv i coverets materiale | `template/lys/cover/README.md`, `cover.py`, `--brug "coveret"` |
| **De 16**: ét klip efter hver af brugerens referencer, med nummer 1-16, mål, kode og fælder (2026-12-25) | `references/de-16.md`, `template/lys/de16/README.md`, `stile/de-16.jpg` |
| Brugerens egne sange, som ligger på andre grene | `python3 stile/hent_sang.py "navn" mappe` |
| **Motoren til den rigtige stil** (rigtige billeder og rigtigt lys) og de tolv stile med nummer: 1 Mørkekammeret, 2 Køleskabet, 3 TV-muren, 4 Vandpytten, 5 Sandet, 6 Søgelyset, 7 Fotoautomaten, 8 Overheaden, 9 Vaskemærket, 10 Forstærkeren, 11 Skrivemaskinen, 12 Dråbebrevet | `template/lys/README.md`, `stile/seks-nye-stile.jpg`, `stile/seks-stile-7-12.jpg`, `stile/klar.json` |
| Otte flade udseender med færdig kode ("flad stil 3" eller navnet) | `template/look/README.md`, `stile/klar.json` |
| **AI-billeder og AI-klip på maskinen**, klip fra musikvideoen | `references/ai-video.md`, `stile/ai_billede.py`, `stile/ai_video.py`, `stile/musikvideo.py` |
| Færdige ting i kode (skia og numpy) | `template/ting/README.md` |
| Finish i canvas-stile | skill **stil-overgange** (`references/finish-referencekvalitet.md`) |

Kommandoerne kører fra repoets rod, hvor `stile/` og `HUKOMMELSE.md` er genveje ind i skillet. Er skillet hentet som plugin uden repoet, så brug skillets egen mappe foran stien.

## 0b. Find de NYESTE regler (brugeren 2026-12-22)

Reglerne ligger på arbejds-grenene, og en ny session starter ofte fra en gammel gren. Brugeren har måttet minde om regler, der allerede var gemt. Gør derfor altid dette først:

1. `git fetch origin`, og find grenen med det nyeste commit: `git for-each-ref --sort=-committerdate --format='%(committerdate:iso) %(refname:short)' refs/remotes/origin | head`.
2. Læs dens `CLAUDE.md` og dette skill (`git show origin/<gren>:CLAUDE.md`). Er din gren en forfader til den, så `git merge --ff-only origin/<gren>`, før du bygger noget. Ellers flet det nyeste ind.
3. Kontoens plugin-udgave af skillet kan være ældre end repoets. Er de uenige, gælder repoets nyeste.
4. Har en anden gren ændret `HUKOMMELSE.md` eller `stile/` på den gamle plads (almindelige filer i roden), så flet indholdet ind i skillets filer, og behold genvejene.

## 0c. Gem alt i skillet (brugeren 2026-12-23: "så den gemmer alt i skillet")

**Når brugeren siger, hvordan videoerne skal være, eller sender referencer** (samme dag, også uden en sang):
- ønsket med dato og klokkeslæt øverst i `HUKOMMELSE.md`; ret det gamle punkt, hvis det nye siger noget andet;
- gælder det hver video, så også i `CLAUDE.md`;
- nye referencer i `references/reference-katalog.md` (idéen i én sætning, materialet, vittighederne) og nye greb med tider i `references/reference-teknik.md`.

**Efter hver video:**
- `python3 stile/vaelg_stil.py --gem "Sang" "Stilnavn" medie-id udseende cover-rolle form`. Udseendet er det, en fremmed ville sige, at videoen ligner, og formen er, hvordan den er bygget;
- stilen i `stile/kartotek.json` (navn, ud, kort, sang, mappe, opskrift, preview, og i `ogsaa` de ord, brugeren kunne finde på at kalde den), så den kan kaldes frem;
- `python3 stile/katalog.py`, så billedkataloget over alle stile passer;
- en række i `stile/README.md` og et preview (`stile/preview/<navn>.jpg`, 8 billeder side om side);
- en opskrift i `references/scene-opskrifter.md` (idéen, linje → scene, motoren, hvad der blev rettet);
- det, der virkede, og fælderne, i `HUKOMMELSE.md`, og videoen på listen nederst;
- ting, der kan bruges igen (et skilt, en bil, en overgang), som et modul i `template/ting/`;
- to nye idéer i `references/idebank.md` eller `stile/ideer.json` (idéer til rigtige titler), og streg den brugte;
- commit og push til arbejds-grenen.

**Kontoens egen kopi** bliver ikke opdateret af et push. Er der kommet meget nyt, så lav en fil med `python3 stile/konto_fil.py mappe` og send den: brugeren trykker selv "Save plugin", én gang på hver konto. Den har skillet, 3D-skillet og de ni stil-skills, der ellers kun ligger i repoet.

## 1. Arbejdsgang (følg den hver gang)

1. **Sang og tekst.** Tag brugerens lyd og tekst. Find BPM og beat-grid, og lav ordtider.
   - Brug **motion-reel** til transskription og word alignment, hvis teksten ikke er timet.
   - Eller brug `template/timing/`. **Bedst: `ctc_align.py`** (forced alignment af den kendte tekst med omnilingual 1B CTC, på både vokal og mix). Whisper turbo (`fine.py`/`ver.py`) bruges kun til at afgøre usikre ord. Resultatet skrives i markup-filen `tekst.txt` → `gen.py` → `timing.js`. Se README'en og lyric-video-cinematic §8.
   - BPM: autokorrelation af onset-envelopen, ikke `librosa.beat.beat_track` (gav 125 i stedet for 94 BPM på drill).
   - Uden lyd: lav et beat med `template/beat6.py` som skabelon (kun numpy, 90 BPM, SFX på hver hændelse).
2. **Kig på YouTube-linket først: `python3 stile/link.py LINK mappe`** (brugeren 2026-12-23: "kig altid på det link, jeg sender"). MUSIKVIDEO = brug klip fra den (`stile/musikvideo.py`, brugeren 2026-12-31). COVER = coveret bliver til **hele verdenen ca. hver 6. gang** (brugeren 2026-12-30 med Molo – Udsigt, opskrift i `template/lys/cover/README.md`); ellers bruges kun farverne, eller et billede af coveret er med som en ting. Lodtrækningen siger hvilken. Siger brugeren "brug coveret", så er det altid hele verdenen.
   **Træk udseendet: `python3 stile/vaelg_stil.py`** (tilfældigt, altid et nyt materiale, aldrig en gammel stil og aldrig 3D af sig selv; brugeren 2026-12-25: "husk lav en ny stil og ny ide for hver ny edit"). **En NY hver gang** (brugerens ønske 2026-12-19: "lav ny stil hver edit og gem alle styles"). Se `stile/README.md` for alle stile, der allerede er brugt, og vælg en, der ikke står der, medmindre brugeren beder om en bestemt stil ved navn. Når videoen er færdig: tilføj stilen i `stile/README.md` (navn, udseende, sang, mappe, opskrift) og et preview (`stile/preview/<navn>.jpg`, 8 frames side om side), og skriv en opskrift i `scene-opskrifter.md`.
   **Skift også medie (brugerens rettelse 2026-12-21):** ikke ægte fotos hver gang. Vælg mellem fx helt tegnet/illustreret, glød/partikler, tekstil, tryk, spil, fotocollage, rapperens foto eller musikvideo-frames, og brug ikke samme medie to videoer i træk. Penge kan være én seddel i 3D, tegnet i stilens udtryk. Har sangen en musikvideo, er rapperen med (brugeren 2026-12-31). Se sæt R til W i `references/reference-katalog.md`.
3. **Scene-plan: én bogstavelig scene pr. linje.**
   - Overgangene skal være *morph eller match-cut*, ikke bare klip. Det, der slutter en scene, bliver til det, der starter den næste.
   - Skriv planen som en tabel: tid, tekst, motiv, overgang ind, hvad lander på beatet.
   - Ord-til-objekt-regler: §3.
4. **Byg i canvas.** Kopiér den skabelon, der ligner mest, og hold kontrakten: `#c`, `renderAt(t)`, `TOTAL`, `window.ready`, `?scale=`. Hver scene er en funktion `sX(t)` på egen lag-canvas. Bag på kommer det fælles finish-pas i `renderAt` (§4).
5. **Lyd.** Brug kun brugerens sang. **Ingen SFX**, medmindre brugeren selv beder om det (brugeren fik SFX fjernet igen på Kærlighed, 2026-12-10). `template/remotion-fin/sfx.py` findes, hvis de en dag ønskes.
6. **Kritik-loop.** Render stills: `node template/render.mjs stills side.html mappe t1 t2 …`. Byg et kontaktark med `ffmpeg … tile=8x3` og læg det ved siden af referencens ark. Ret de 3 største afvigelser, og gentag mindst 2 gange.
7. **Loop.** Planlæg overgangen fra outro tilbage til første scene allerede i scene-planen (se §5 og opskrift §O). Tjek med stills af de sidste 3 og første 3 frames side om side.
8. **Render og lever.**
   - Render: `node template/render.mjs video side.html ud.mp4 --audio lyd.wav --workers 4`. Den skriver crf 18 og frames i `ud.mp4_frames`.
   - Lever: `ffmpeg -i ud.mp4 -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "Navn.mp4"`.
   - Slet `_frames`-mappen bagefter (den fylder ~0,5 GB).

## 2. Stil-kort (hvilket skill til hvad)

Hele listen med 139 stile: `python3 stile/vaelg_stil.py --liste`. En stil hentes frem med `--brug "NAVN"`, også på ord som "ler", "ænder" eller "skak". Rækkerne mærket **3D** bruges kun, når brugeren siger det.

| Stil | Referencer | Skill |
|---|---|---|
| Piktogram / plakat-noir (creme papir, sort silhuet, ét rødt) | V1, N01, N03, N05, N16, N17, N19, N22, N24, N29 | piktogram-lyric-stil + stil-overgange (`piktogram-pro.html`) |
| **Piktogram noir / spotlight** (mørkt, lyskegle, røg, morph, gammel film) | N21 | dette skill: `piktogram-noir.html` |
| **Rød dør / graphic novel** (hjerte-lås, rapper, døre) | V3 | dette skill: `lyrik-showcase.html` s2–s3; hel video: `hun-sagde-roed-doer/` + opskrift §U |
| **Telefonen** (hele historien på hans telefon: chat, kamera, noter, kalender i 2,5D med hånd) | – | dette skill: `hun-sagde-telefon/` + opskrift §V |
| **Blå time** (papirklip i blåt og guld: himmel, limousine, planeter, København → Bellevue; lyse, drømmende numre) | – | dette skill: `blaa-himmel/` + opskrift §W |
| **Blitz** (engangskamera til en fest: hårdt blitzlys, røde øjne, datostempel, filmrulle mellem billederne; fest-/klubnumre) | – | dette skill: `min-drink/` + opskrift §X |
| **Overvågning** (politiets kameraer: grønlig CCTV, termisk helikopter, bodycam, skærmvæg med 9 feeds, røde sporingsrammer; gade-/gangster-rap) | – | dette skill: `her-eller-habez/` + opskrift §Y |
| **Napoli-plakat** (gamle italienske rejse-/sports-/reklameplakater på en mur: flade serigrafi-farver, halvtone, papir og klister-rynker, 2,5D-lag, riv/kør langs muren/klistre over; bil-/luksus-/Italien-rap) | – | dette skill: `turbo-s/` + opskrift §Z |
| **Asfalt-kridt** (farvet gadekridt på asfalt set oppefra: tegnes frem streg for streg, kogende kridt, rigtige ting med skygge, kameraet kører op ad gaden, svamp og regnvand som overgange; håb/kamp/livet-numre) | – | dette skill: `overleve/` + opskrift §Æ |
| **Stjernebillede** (gammelt stjerneatlas om natten: stjernebilleder der popper frem og forbindes, guld-gravering af tingen, latinske atlas-navne, himlen drejer med stjernespor, morph/zoom/stjerneskud; kærligheds-/længsels-/natte-numre) | – | dette skill: `stjernekigger/` + opskrift §Ø |
| **Tegneserie** (pop-art tegneseriehæfte på avispapir: rasterprikker, tyk tusch der koger, forskudte farveplader, gule fortællebokse, lydord KRAK!/BANG!, ruder der glider/zoomer/sprænger/vendes som blade; gangster-/drømme-/fra-bunden-numre) | – | dette skill: `alt-eller-intet/` + opskrift §AA |
| **Tatovering** (sort-grå tatoveringer på brun hud: kameraet kører hen over én krop, lilla stencil → maskine i sort handske trækker stregerne → skygge → rødme; levende tatoveringer; kroppen vender; køkkenrulle tørrer af til loopet; gangster-/gade-/fra-bunden-numre) | – | dette skill: `alt-eller-intet-tatovering/` + opskrift §AB |
| **Røntgen** (levende røntgenbilleder på mørk blå film: knogler, metal og glas lyser, blødt væv er tåge; radiologens røde tusch; blod er det eneste røde; scannerlinje/film-skift/blitz/glitch; patientkort med rapperens foto; rap med krop, læge, stoffer, slagsmål) | – | dette skill: `cph-platform/` + opskrift §AC |
| **Arkade** (16-bit pixel-platformspil på CRT: rapperen som spilfigur i en sidescroller gennem nattens København; én bane-zone eller spilskærm pr. linje; RPG-dialogboks, HUD, kampskærm, VS med foto-pixelportræt, hitliste, arkadeskab, GAME OVER; mosaik-loop) | – | dette skill: `cph-platform-arkade/` + opskrift §AD |
| **All-in** (spillekort og jetoner på grønt casino-filt under en lampe; ét kamera der kører én hel cirkel rundt om bordet, én kort-scene pr. linje; guldfolie-tekst; outro som jetonskilte og croupier-rive; loop: alt skrabes væk og kortene flyver tilbage i dækket) | – | dette skill: `alting-ingenting/` + opskrift §AE |
| **Postkort** (rejse på et gammelt foldet verdenskort med ægte kystlinjer; hver linje er et ægte foto som postkort med frimærke og poststempel på det rigtige sted; rød stiplet rute med fly; tusch-tekst på malertape; loop: vinden blæser kortene af, kameraet lander på det tomme kort) | – | dette skill: `alting-ingenting-postkort/` + opskrift §AF |
| **Løsesum** (ægte fotos klippet UD med sakse-kant på en grøn skæremåtte set ovenfra; løsesums-tekst af udklippede bladbogstaver; rød tusch-doodles; tegnede danske sedler regner; saksen klipper babyen ud af en bladside som loop) | – | dette skill: `spor-6/` + opskrift §AG |
| **Pitch-deck** (investorpræsentation: hvide dias på navy scene, 3D-overgange med perspektiv-strimler, overskrift bygges ord for ord med highlighter, animerede grafer/stempler, ægte udklip og brugerens egne sedler; terning tilbage til forsiden som loop) | – | dette skill: `ung-entreprenoer/` + opskrift §AH |
| **Dugget rude** (fingertegning og håndskrift i duggen på en bilrude om natten; byens bokeh skinner gennem stregerne, røde nøgleord lyser fra et rødt lys udenfor; aftryk af hånd/knytnæve/læber, flipbog hvert slag, dryp; ting bag glasset; alt dugger til igen som loop) | – | dette skill: `icekiid-cypher/` + opskrift §AI |
| **Modellervoks** (**3D**, claymation: alt i ler, stop-motion på 2'ere, blød ler-skygge + fingeraftryk + slagskygge, boil; rullede ler-bogstaver der popper og bliver mast; ting bliver mast og nye popper op; lerklump som loop) | – | dette skill: `icekiid-cypher-ler/` + opskrift §AJ |
| **Neonlys-film** (**3D**, fotorealistisk 3D-spillefilm renderet i Blender/Cycles: én våd københavnsk natgade, rigtige figurer, lysspor, flammer, ur, badekar med guld, fest; hvert vers-afsnit har sin egen duotone-farve; teksten opfører sig som ordet; loop: vennen er tilbage på polaroiden) | – | dette skill: `langt-vaek/` + opskrift §AK |
| **Vaskekælderen** (**3D**, ægte ting som plader pr. lysgruppe: tromlen er verden, displayet tæller ned) | – | dette skill: `vender-i-morgen/` + opskrift §AL |
| **Alt er kort** (samlekort på sort is oppefra, rapperen som sort-hvidt udklip på 1/1-kortet) | – | dette skill: `kold-sport/` + opskrift §AN |
| **Andedammen** (**3D**, lysmaling over en å om natten, chatten er lysende badeænder) | – | dette skill: `chat-freestyle/` + opskrift §AO |
| **Løvblæseren** (efterårsblade på ægte belægning oppefra, ordene blæses fri) | – | dette skill: `lige-nu/` + opskrift §AP |
| **Den røde tråd** (coveret levende i mørkeblå og hvid streg, vinen er den eneste farve) | – | dette skill: `jesu-blod/` + opskrift §AQ |
| **Karaokemånen** (gamle farvefilm, månen er den hoppende bold) | – | dette skill: `moonlight/` + opskrift §AR |
| **Knoglefolket** (hvid blyant på sort papir, halvmåner som parenteser om ordene) | – | dette skill: `moonlight-cover/` + opskrift §AS |
| **Skyggehånden** (skygger af to hænder på en væg i solen; de rører ved rigtige ting, og overgangene sker i lyset) | – | dette skill: `template/lys/skygge/` + `hajde/` + opskrift §AW |
| **Pauseskærmen** (rigtige filmklip i navy og creme; en DVD-afspiller udfører linjen, og DVD-logoet hopper, til det rammer hjørnet) | – | dette skill: `template/lys/dvd/` + opskrift §BE |
| **Uendeligt zoom** (kameraet trækker sig ud hele vejen, og hvert billede er en lille ting i det næste; rigtige fotos trykt i blå kuglepen og gul på papir) | – | dette skill: `template/lys/zoom/` + opskrift §BG |
| **Guldfiskeposen** (en guldfisk i en pose vand på én snor, uden klip; vandet bryder lyset, posen bliver til et hjerte og slår på ordet; prismærket kommenterer hver linje) | – | dette skill: `template/lys/pose/` + opskrift §BH |
| **Ekstratoget** (ét kamera langs et nattog uden klip; hvert vindue er et rigtigt filmklip, og det, linjen siger, sidder på toget eller kommer forbi: station, røde signaler, rejsekort, køreplan, container fuld af sedler; toget bliver til en ring om månen) | – | dette skill: `template/lys/tog/` + opskrift §BI |
| **Vejrudsigten** (rapperen er vejrvært, klippet ud af papir, foran hele København som vejrkort med rigtige huse, skygger og vand; hver linje er et sted med sit eget vejr: syndflod, solopgang, regn af 1000-kr.-sedler, koldfront af politi, 9°-flag, syv dage på syv *na*) | – | dette skill: `template/lys/vejr/` + opskrift §BJ |
| **Klippet ud** (sort-hvide papirfotos fylder skærmen, en saks klipper de andre ud på ordet, og gennem hullerne ses farverne og rapperen; fotoet vendes om til sidst) | – | dette skill: `template/lys/klippet/` + opskrift §BK |
| **Batteriet** (et nytårsbatteri med 32 skud, ét pr. takt: alt er mørkt, og hvert skud lyser rigtige ting op over våd asfalt og havn, med tæller og røg som overgang; 👎 på himlen er 👍 i vandet) | – | dette skill: `template/lys/fyr/` + opskrift §BL |
| **Plænen** (en rigtig plæne set lige oppefra, strå for strå: rapperens foto, Danmark og en løvinde gror frem i gult græs, teksten er stribemaling, og fodspor, skygger og tusindfryd fortæller, hvem der mangler; døgnet går fra dag til nat) | – | dette skill: `template/lys/graes/` + opskrift §BM |
| **Ledningen** (ét langt hvidt høretelefonkabel på rigtigt denim, set oppefra, der på ordet strammer sig til det, der bliver sunget; broderi, diskokugle og iPod; én tagning uden klip) | – | dette skill: `template/lys/ledning/` + opskrift §BO |
| **Hotelfacaden** (ét hotel om natten, hvor hvert af de 6400 vinduer er en billedprik: rapperens ansigt, motorvej, sol, jordklode, øl og tiger; tæt på er der rigtige værelser med folk; banner, tagskilt og gade med Mercedes; én flyvetur uden klip) | – | dette skill: `template/lys/hotel/` + opskrift §BP |
| **Uden for billedet** (en story fylder skærmen, og så trækker kameraet sig ud af telefonen og viser, hvordan den er lavet derhjemme; varmt lys inde, koldt lys og rod udenfor, kun rødt har farve) | – | dette skill: `template/lys/udenfor/` + opskrift §BQ |
| **Løgnedetektoren** (en gammel løgnedetektor set oppefra: papiret kører, spørgsmålene står på det, nålene tegner fotos som bølgelinjer, og lamperne siger SANDT eller LØGN; én Blender-maskine i syv slags lys, resten er rigtige fotos og papir) | – | dette skill: `template/lys/loegn/` + opskrift §BS |
| **Uroen** (ét ur i ægte metal: rapperen er skiven, viserne er DIG og MIG, en tæller går ned, og på ordet hjerte åbner en låge på brystet, så kameraet kører ned mellem tandhjulene; navy, guld og rubinrød) | – | dette skill: `template/lys/uro/` + opskrift §BR |
| **Gul streg** (rigtige sort-hvide fotos, der hver mangler noget, og én gul fedtstift tegner det, sangen drømmer om; til sidst bliver tegningerne til farvefotos, og så løber det hele ud igen) | – | dette skill: `template/lys/fedtstift/` + opskrift §BN |
| **Pilotbriller** (alt er sløret i røg, og kun gennem en guldbrille er verden skarp; hver linje er et par, ét motiv i hvert glas; ordene kommer i fokus) | – | dette skill: `template/lys/briller/` + opskrift §BF |
| **23 Kilo** (en åben kuffert på check-in-vægten set lige oppefra; alt i sangen lander i den på ordet, og tallet stiger til 23.0; røntgen og bagagebånd) | – | dette skill: `template/lys/kuffert/` + opskrift §BD |
| **Indlæser** (en bilannonce på en skærm i ægte pixels, hvor billedet loader hele sangen; vinduer popper op på ordet, og musen spiller linjen; ét kamera uden klip) | – | dette skill: `template/lys/skaerm/` + `bimmer-eller-benza/` + opskrift §BC |
| **Opslaget** (et opslag med 17 riv-strimler på en mur om natten; alt sker med papir i ét kamera) | – | dette skill: `template/lys/opslag/` + `abg/` + opskrift §AX |
| **De 16** (1 Plakaten · 2 Neonbyen · 3 Duggen · 4 Tanken · 5 YouTube 2012 · 6 Billedbogen · 7 Muren · 8 Projektoren · 9 Persiennen · 10 Lysbordet · 11 Navy streg · 12 To telefoner · 13 Natlejligheden · 14 Revet fotokopi · 15 Grøn ild · 16 Bagruden) | alle 16 | dette skill: `template/lys/de16/` + opskrift §BA og `references/de-16.md` |
| **Magneten** (jernspåner på et sort bord samler sig til ansigter, biler og ord om en rød magnet; rigtige ting ligger ovenpå) | – | dette skill: `template/lys/magnet/` + `come-my-way/` + opskrift §BB |
| **En omgang til** (alt i teksten er en rund ting på samme sted i skarp sol oppefra, og hver ting ruller, vender eller hældes over i den næste uden klip; midnatsblå, hvid og gul) | – | dette skill: `template/lys/rundt/` + opskrift §BT |
| **Uden chauffør** (set fra bagsædet af en Mercedes om natten uden nogen bag rattet; AI-plader med grønne ruder, AI-klip og musikvideo bagved, magenta og guld lys på slagene, duftetræ på det ord, der går igen) | – | dette skill: `template/lys/chauffoer/` + opskrift §BV |
| **Elevatoren** (hele sangen er én elevatortur fra kælder til penthouse; fotografiske døre, der går op på ordet med musikvideo, optagelser og AI-steder bag, LED-display, knappanel, frit fald som loop) | – | dette skill: `template/lys/elevator/` + opskrift §BW |
| **Tændstikkerne** (parret er to tændstikker, der kun er varme, når hovederne rører hinanden; makrofoto med flammen som eneste lampe, termometer der tæller hele vejen, 13.000 svovlhoveder bliver til coveret) | – | dette skill: `template/lys/taendstik/` + opskrift §BX |
| **Spar es** (coverets spillekort er hele verdenen: sort ark oven på hvidt, og alt, der krydser stregen, skifter farve; rapperens foto i sort-hvidt tryk, rødt som eneste farve, guld på krone og plader; stregen drejer, bliver til horisont og brænder; viften til sidst er filmens egne billeder) | – | dette skill: `template/lys/spar_es/` + opskrift §BY |
| **Vejmanden** (manden på skiltet for vejarbejde går på arbejde i et nyt dansk vejskilt på hver linje: STOP, tog, P-skive, rundkørsel, motorvej; ægte skilte med refleksfolie foran uskarpe optagelser, undertavlen kommenterer linjen, og skiltet drejer om stolpen og er det næste) | – | dette skill: `template/lys/vejmand/` + opskrift §BZ |
| **Møntkikkerten** (hele sangen er set gennem en møntkikkert til 20 kr.: hjemme er gråt, drømmen er guld og rosa; kikkerten er et rigtigt foto i lag, der nikker, blinker og får en ven; rigtige fotos, optagelser og rapperens egne videoer bag samme støvede glas, dobbeltsyn, metalblad der falder ned, når tiden er gået) | – | dette skill: `template/lys/moentkikkert/` + opskrift §CA |
| **Det orange ark** (papirklip med rigtige skygger: ét orange ark blæser fra Strøget til Roskilde og får nyt arbejde på hvert sted, til det lander som Orange Scene; ét kamera uden klip langs et papirpanorama, der er en ring; dag bliver til nat, når beatet skifter) | – | dette skill: `template/lys/papir/` + opskrift §CB |
| **Flipbogen** (rigtig film og fotos tegnet om med blyant, side for side på koldt papir; det eneste varme er lyset gennem huller i siden, og hullet skifter form fra ord til ord; bladre, rive, vende og blæse siden væk som overgange) | – | dette skill: `template/lys/flipbog/` + opskrift §CC |
| **Modlyset** (coveret er hele verdenen: publikum og hænder i silhuet i farvet røg foran ét blændende scenelys, ordene er selve lyset og tænder ét ad gangen, rapperen på storskærm i røgen; alt er ren lysstyrke med coverets farvekurve til sidst; overgange af lys, røg og hænder) | – | dette skill: `template/lys/modlys/` + opskrift §CD |
| **Nordvæggen** (en kæmpe dunjakke er et bjerg i rigtigt lys: stoffet er simuleret, sneen lægger sig i folderne, lynlåsen er liften, ord bliver skrevet af sne eller trykket ned i den, og musikvideoen bliver kastet op på stoffet; én tagning opad, kold lampe mod varm lampe) | – | dette skill: `template/lys/nordvaeg/` + opskrift §CE |
| **Månetrykket** (rigtige japanske træsnit fra museer, trykt igen plade for plade på washi under en lampe; månen er hullet i farven med lys bag, ordene er sorte i månen og hvide udenfor; arkene krøller, rives, vendes og gnides frem, og under ét af dem ligger den udskårne træblok) | – | dette skill: `template/lys/maanetryk/` + opskrift §CF |
| **Synsbedraget** (hver linje er et rigtigt, kendt synsbedrag, der afslører sig præcis på ordet: to profiler bliver en porcelænsvase, pengesedler på snore er et hjerte fra én vinkel, et ord findes kun i bevægelse, et hult ansigt følger dig; kold sort-hvid verden, og kun det ægte er varmt) | – | dette skill: `template/lys/synsbedrag/` + opskrift §CG |
| **Dashcam'et** (rigtige natfilm af veje i sort-hvid med ét rødt, set gennem en forrude i én tagning: skilte, broer, tog, lastbil og folk står på vejen i meter, ting klasker på ruden, viskeren skifter år og scene, hjelmen spejler det hele; dato, ur og fart i hjørnet; bil-/gade-/år, der går) | – | dette skill: `template/lys/dashcam/` + opskrift §CH |
| **Bjælken** (coveret klippet i kraftigt papir under en blitz; den sorte censurbjælke er den gennemgående ting og bliver til briller, læbestift, dør, stilet, taskehank, bageplade, narrehue, telefon og saks uden klip; hun er et portræt i 20 lag papir, rapperen er raster, og ansigterne deles på midten og byttes i strimler; kærligheds-/flirt-/drille-numre og numre med frække ord) | – | dette skill: `template/lys/bjaelke/` + opskrift §CI |
| **Silkeklædet** (sangen er et trylleshow, og coverets farveflade er tryllekunstnerens silkeklæde, regnet ud som rigtigt stof: det dækker, falder tomt sammen, bliver til en paraglider og er selv overgangen; hver linje er et trick med rigtige ting i coverets to farver, og kun klædet har den tredje; numre med trick, væk, skjult, magi, flirt eller *ingenting*) | – | dette skill: `template/lys/silke/` + opskrift §CJ |
| **Vippekortet** (hele videoen er ét riflet vippekort med to sider, der skifter rille for rille på ordet: den falske side i støvede farver med gul skrift, den sande i sort-hvidt med hvid skrift; til sidst skriver 25 kort på et bord titlen; numre om at lade som om, løgn, masker, svigt, to ansigter eller før og nu) | – | dette skill: `template/lys/vippekort/` + opskrift §CK |
| **Oplysningsfilmen** (ægte sort-hvide film fra 1950'erne, overbelyst op i hvidt, og én rød Dymo-mærkat, der bliver klistret på alt det, sangens ord handler om; 25 filmovergange) | – | dette skill: `template/lys/oplysning/` + opskrift §BU |
| **Bordet sejler** (**3D**, værtshusbord som skib på natligt hav, set lige oppefra; ord skåret i træet og fyldt med øl og vin, skumskrift på vandet) | – | dette skill: `mand-over-bord/` + opskrift §AT |
| **Piñataen** (**3D**, alt, sangen nævner, hænger i en snor og bliver slået i stykker på slaget; ordene er skåret i papirflag hen over en malet gård, dag til aften; fest, sommer, spansk) | – | dette skill: `rica/` + opskrift §AU |
| **Mørkekammeret · Køleskabet · TV-muren · Vandpytten · Sandet · Søgelyset · Fotoautomaten · Overheaden · Vaskemærket · Forstærkeren · Skrivemaskinen · Dråbebrevet** (rigtige billeder og rigtigt lys, numrene 1-12; prøvet som korte scener, klar til hele videoer) | – | dette skill: `template/lys/` + opskrift §AV og §AY |
| **Gips & Guld, 3D-gården, Skakbrættet, Ægte 3D-gade, Fuld Tank** (**3D**) | – | skillet 3d-lyric-stil |
| **Træsnit-motor** (klar, ikke brugt endnu) | – | opskrift §AM |
| **Y2K-web / YouTube 2012** | V4 | dette skill: s4 + stil-overgange (`stil-kit.html` page/xpDialog) |
| **Projektor med rigtige fotos** | N10 | dette skill: s5 + `billeder-og-brands.md` |
| Diskette/cover → sol/måne → by | V5, N07 | dette skill: s1 (3D pop-up-København) eller nat-streg-lyric-stil (streg-by) |
| Mørkt papirklip | N27 | papirklip-moerk-lyric-stil |
| Filt-collage sommer | N06 | papir-collage-lyric-stil |
| 404-nat gradient | N11, N14 | gradient-nat-lyric-stil |
| Grøn ild | N08 | groen-ild-lyric-stil |
| Navy streg | V5, N13, N23, N26 | nat-streg-lyric-stil |
| Seddel-gravure (kobberstik som på en pengeseddel) | – | seddel-gravure-lyric-stil |
| Monaco-guld (grøn filt og guldfolie; version 1 med gambling blev afvist af TikTok) | – | jackpot-casino-lyric-stil |
| Natkørsel / neon-avatar / VHS / graffiti / chat / månegade / én tagning | N25 / N15 / N02 / N09 / N20 / N04 / N12, N18 | de tilsvarende `*-lyric-stil`-skills |
| Helt ny stil hver gang | – | lyric-video-ultimate (brug finish og opskrifter herfra) |
| Generel 1-scene-pr-linje-skabelon | – | viral-lyric-edit |

## 3. Ord → objekt (bogstaveligt, med de ægte ting)

- **Se først i `template/ting/README.md`** (færdig kode i skia, kan farves og lægges ind i alle stile): 248 ægte logoer i alle materialer og i 3D, biler med logoet på, bus 5C, butiksskilte med de rigtige logoer, danske sedler og mønter, Danske Bank-automat, hævekort, Rolex, Nokia, iPhone med sms, MobilePay og Instagram, seddeltæller, kæde, strikket maske der rulles ned, dugget rude med finger og hånd, bon, girokort, rykker, papir der rives eller brænder. **Skiltet, bilen eller sedlen er helt fremme i samme billede, som ordet er sunget** (0,1-0,2 s), og det, der er landet, bliver liggende.
- **Brand nævnt i teksten** (Capri-Sun, Cocio, Faxe Kondi, Haribo, Nike, Louis Vuitton …): vis det ÆGTE mærke med det rigtige logo, i videoens materiale (brugeren 2026-12-23 kl. 21.32: "altid rigtige mærker/logoer … på alle ting").
  - Logoet: `maerker.logo(c, 'nike', x, y, b, 'strik')`, drejende i 3D: `maerker.drej(...)`, en hel væg: `maerker.vaeg(...)`. Mangler det: `python3 stile/logo.py find "navn"`.
  - Bilen har logoet på gitter, hjelm og hjul (`bil.tegn(..., maerke='bmw')`), eller er brugerens foto (`udklip.ting(c, 'mercedes', …)`).
  - Rigtig form, farver og navnetræk, også når det er papir, træ eller strik.
  - Det falder ind med drop-shake og drejer i 3D (`cos(th)`-skalering + glans der flytter sig).
  - Brugeren har bedt om rigtige produkter. Se opskriften `pouch()` og brand-noterne i `billeder-og-brands.md`.
- **Rapper eller sang nævnt** (fx Gilli, Kesi, Tessa, Branco): vis et billede af personen i videoens stil (projektor, plakat, avis, klistermærke, halvtone, papirklip). Find det selv (brugeren 2026-12-23 kl. 21.32: "find billeder af rapperen"):
    1. et foto eller klip, brugeren sender;
    2. `python3 stile/rapper.py "Navn" mappe --link LINK`: pressefoto, covers og billeder fra musikvideoen, med ansigterne fundet. `--klip foto.jpg` klipper personen fri. Se kontaktarket, og tjek, at det er den rigtige;
    3. en tegnet silhuet med navnet på et skilt.
  - Skriv kilden i `assets/KREDITERING.md`. Billederne tilhører fotografen og pladeselskabet, så sig det i én linje, når videoen bliver sendt.
  - Ansigt, krop og handling ændres ikke realistisk. Sæt ikke personen realistisk ind på et bestemt sted, sammen med andre eller med våben eller stoffer. Brug ikke covers med nøgne personer.
- **Ægte fotos skal klippes UD (brugerens krav 2026-12-21):** aldrig et rektangulært foto lagt oven på scenen. Fjern baggrunden (`spor-6/tools/udklip.py`, rembg/ISNet), giv udklippet sakse-kant og skygge, og animér det i stilen. Brug klip fra musikvideoen (`stile/musikvideo.py`) og brugerens egne filer (YouTube beder om login herfra). Se `billeder-og-brands.md` §1b.
- **Penge / kroner / "lapper"**: brug BRUGERENS EGNE billeder af danske sedler og mønter i `assets/penge/` (sendt 2026-12-21, se `assets/penge/README.md`): udklippede 1000/500/200/100/50-sedler og 9 mønter, der regner, stables, tælles og triller. Altid i bevægelse/perspektiv, aldrig en flad printbar 1:1-kopi.
  - Lav aldrig en 1:1 printbar kopi af en rigtig seddel: altid stiliseret, skæv eller i perspektiv.
- **Hæve penge, automat, kort, konto**: `automat.haev(...)` (Danske Bank: kort ind, pinkode, beløb, sedler ud, eller AFVIST), `udklip.kort(...)` og `skaerme.mobilepay(...)`. Regninger: `papirer.giro(...)` og `papirer.rykker(...)`.
- **Nørrebro, København, en by, et sted**: skiltet med navnet kommer op på ordet (til Nørrebro også bus 5C, S-togsskiltet og Nørrebrogade: `bil.tegn(..., visning='bus', linje='5C', maal='NØRREBRO')`, `skilte.station('Nørrebro')`, `skilte.gadeskilt('Nørrebrogade')`), og stedet vises i **stilens eget medie** (tegnet, klippet, trykt, syet, projiceret …) med dybde og liv, og det gør det, linjen siger. Et foto er kun med, når det er en ting i scenen (side, postkort, polaroid, skærm, udklip), ikke som baggrund. `city()` (3D-by) bruges kun, når brugeren beder om 3D (2026-12-24).
  - I 3D: `city()` i `lyrik-showcase.html`, en kanal i Nyhavn-stil, der folder sig op som en pop-up-bog, med gavle, tage, skorstene, både, lygter og spejling. Kameraet flyver ind.
  - Til noir: skylinen `kbh()`.
- **Danmark / landet**: lon/lat-kortet `denmark()` folder ud (piktogram-noir).
- **Fart / bil / "250"**: cabrio fra lyskeglen, speedometer med fartstriber (`speedo()`).
- **Røg / "røg" / cigar**: plume-røg med kornet stipple (`FIN.plume` + mønster), aldrig glat grå.
- **Hjerte / følelser**: hjerte-lås med øje → åbner → døre (V3).
- **Internet / "kan du huske"**: YouTube 2012-siden med pop-up-skilte og note-pillen "Kan du huske, da man så lyrics sådan her?".
- **Gambling-ord censureres på skærmen (brugerens krav 2026-12-21, TikTok tillader ikke gambling):** "lotto" skrives "L*TTO" (en stjerne i stedet for en vokal), og det samme gælder casino, bet/odds, poker, jackpot og lignende. Sæt stjernen allerede i markup-filen (`!*l*tto`; `mk.py` fjerner kun `*` og `!` foran ordet). Lyden røres ikke. Undgå lottokugler, spillemaskiner og roulette i billedet, og find noget andet, der siger det samme.
- **Gangster-/rapsange vises bogstaveligt (brugerens ønske 2026-12-18):** står der kniv, piller, pistol, machete eller "shooters", så tegnes det: en realistisk kniv i hjertet med smerte (blod løber, hjertet banker, rødt i kanten), piller der vælter ud, folk fra blokken med machetes/pistoler, banden der skyder i alle retninger. Ingen pæne omskrivninger (istap for kniv, snebolde for skud). Hold det stiliseret: skud rammer ting (gnister, kuglehuller, sne der sprøjter), aldrig mennesker, og ingen blod på mennesker. Rigtige kunstnere tegnes ikke med våben. Kode: `december-tagning/weapons.js` (`knifeReal`, `pistolReal`, `pistolSil`, `macheteDraw`, `muzzle`, `tracer`, `pillBottle`). Slå gadesprog op ("gøb"/"bøs" = pistol, "tchicka" = pige, "trammer" = tremmer).

## 4. Finish-passet (skal med i hver video)

Rækkefølge pr. frame (se `renderAt` i begge skabeloner):

1. Papir (`FIN.paper`) eller mørk bund.
2. Scene-lag på 2'ere (`FIN.step`, 15 fps).
3. Kamera: `FIN.bob` × `FIN.shake` (drop-shake) × `FIN.weave` (filmgate) × langsom drift.
4. Push-overgange med `FIN.smear`.
5. Tekst-split: `FIN.lumMask` af billedet. Lys tekst bliver klippet til de mørke områder og mørk tekst til de lyse, så ordet er halvt hvidt og halvt sort over en lyskant (N21).
6. Efterbehandling i denne rækkefølge:
   1. `FIN.grain`;
   2. `FIN.dust`;
   3. `FIN.film` (flimmer, ridser, klat: gammel film);
   4. vignet med multiply.

Objekter **bouncer på beatet** (`FIN.bounce`: squash/stretch 2–4 %). Alt, der **lander**, får en `SHK`-hændelse `[tid, styrke]` (stort objekt 12–15, mellem 6–8, lille 3–4).

## 5. Anti-AI-slop-tjekliste (før levering)

- [ ] Hver figur har cast shadow eller papirklip-skygge. Intet flyder.
- [ ] Mindst halvdelen af overgangene er morph eller match-cut, ikke hårde klip.
- [ ] Grain skifter hver frame. Der er støv, film-flimmer og vignet. Sort er løftet til ~#151515.
- [ ] Figurer er høje og facetterede (hat, frakke, taske, cigaret), ikke pinde. Proportioner som N21/N24.
- [ ] Teksten ligger i den øverste zone, nøgleord slammes på ordtiden, og gamle linjer bliver grå, blurrer og glider op.
- [ ] Mindst ét ord er delt sort/hvidt over en lyskant (hvis scenen har lys og mørke).
- [ ] Hver landing har shake. Hvert beat har en lille bounce. (SFX kun hvis brugeren beder om det.)
- [ ] Ingen watermark, @-handle eller TikTok-logo fra referencerne, og ingen kopierede figurer. Egne motiver i stilens grammatik.
- [ ] Brugerens EGET vandmærke, **RapFraDK på danske sange og MusicFrames på engelske**, på hele videoen: ikke alt med stort, lille og gennemsigtigt, midt for og **nede ved y 1445** (brugeren 2026-12-30: "lidt mere nede … ikke alt stort bare 'RapFraDK'"; målt på Molo – Udsigt). I `template/lys/`: `vandmaerke(I)` eller `vandmaerke(I, 'MusicFrames')`. I canvas, til sidst i `renderAt`: `X.save();X.globalAlpha=.22;X.font='600 38px Inter';X.textAlign='center';X.fillStyle='#fff';X.fillText('RapFraDK',540,1459);X.restore();` Ét og samme sted hele vejen, så loopet ikke hopper. På lyse baggrunde (papir, kort) skal det være mørkt. **Hold y 1415-1475 fri** for noter, mærkater og vigtig tekst: noten ligger ved y 1500 eller lavere, og klistermærker over y 1400. Gammel kode og arkivet kan stadig have det midt i billedet: ret det, når den bruges igen.
- [ ] Outro: titel i verdenen → ♥ LIKE "hvis den ramte" · ⊕ FØLG "for mere" · 💬 SKRIV "hvad du synes" + "og ønsk det næste nummer". Rækkerne kommer én ad gangen (~0,25 s mellemrum). Ikoner er tegnet med paths, ikke emoji.
- [ ] Byer og steder er lavet i stilens eget medie med dybde og kamerabevægelse, ikke flade fotos. 3D kun, når brugeren bad om det.
- [ ] **Look-tjekket er bestået:** rigtige billeder og rigtigt lys, ikke flade tegninger, ikke en hel 3D-film og ikke en af de seneste seks (`stile/look_tjek.py`).
- [ ] Der er ro i billedet: 1-3 ting ad gangen, en rolig bund og én accentfarve.
- [ ] Fotos og brands er krediteret (`assets/KREDITERING.md`).
- [ ] **Loop (brugerens krav, altid):** sidste frame glider sømløst over i første frame. Ingen fade til sort, lyset/scenen er tændt fra frame 0, og kameraet er tilbage i startindstillingen. Lyden er et helt antal slag (helst delelig med 8), og slutningen crossfader ind i lyden lige før klippets start. Opskrift: `references/scene-opskrifter.md` §O (én tagning: §Q, gaden som en ring). Ønsker brugeren en bestemt længde, så vælg det nærmeste hele antal slag, der ikke skærer en linje over, og sig hvorfor.

## 5b. Finish i Remotion (React/SVG) i stedet for canvas

`template/remotion-fin/` er FIN porteret til Remotion (brugt på Kirkevinduet, Gilli, Atypisk, Kesi - Kærlighed):
- `fin.ts`: `bob(t, nøgletider)` på de rigtige beats (BEATS), `weave`, `shake(t, [[tid, px]])`, `bounce`, `drift`. Læg dem på kamera-transformen; teksten får bob+shake+weave, men ikke drift/zoom.
- `FilmFinish.tsx`: støv/hår, flimmer og svage ridser som overlay øverst. Grain og løftet sort (`colorlevels` ~0,075) lægges på i ffmpeg-postfx, hver frame.
- `sfx.py`: syntetiske SFX (glas-ting, skår, revne, whoosh, thud, chime, pop) på ordtider, −17 dB under vokalen. **Bruges ikke som standard**: brugeren vil kun have sangen.
- `render-chunks.sh`: render i bidder på ~420 frames (én lang Remotion-render med tung SVG dør med Chrome-OOM).
- **Glatte 2,5D-stile** (én verden, kamera-rejse): ingen 2'ere. Brug i stedet bob + weave + drift, så "moving" når ~0,7 i `finish_scan.py` (uden dem: 0,51).
- **Ord-slam på lange ord:** skalér slam ned (0,35× for ord over 8 bogstaver), ellers klippes de ved kanten.

## 5c. Motorerne i Python (skia og numpy), der er bedst lige nu

De seneste otte videoer er bygget sådan, og hele filmen renderer på 5-20 minutter:
- **Én fil pr. scene, en fælles motor**, og `samlet.py` med tidslinjen. Kør med `python3 samlet.py ark|video|stills`.
- **Fire processer ad gangen, 12 bidder i kø** (`xargs -P4`). Frys koden i en egen mappe, før renderen starter.
- **Kontaktark af hele filmen før render**, og bagefter 3 billeder på hver side af hvert klip.
- **Lyset, materialerne, kornet og skriften** hentes fra `template/lys/lys.py` (kopiér `template/lys/eksempel/start.py`), **flade udseender** fra `template/look/look.py`, og **tingene** fra `template/ting/`.
- Eksempler at kopiere fra: `template/lys/eksempel/s1.py` til `s6.py` med `samlet.py` og `lyd.py` (seks steder i seks slags lys), `template/look/eksempel/otte.py` (otte flade scener), `jesu-blod/kode/` (streg og udklip), `lige-nu/kode/` (blad-motor, ting i tusindvis), `mand-over-bord/kode/` (ting på et bord med rigtigt lys, hav, skåret skrift), `kold-sport/kode/` (kort og papir oppefra), `moonlight/kode/` (gamle film), `moonlight-cover/kode/` (blyant).

## 6. Værktøjer og plugins (undersøgt 2026-12-10)

- **Har vi og bruger:**
  - motion-reel: beat-grid, alignment, kritik-loop, mix;
  - watch-video: se referencer, keyframes og transskription;
  - de 13 `*-lyric-stil`-skills;
  - lyric-video-ultimate, viral-lyric-edit, stil-overgange;
  - HyperFrames-metoden: `skills/_downloadet/hyperframes`.
- **Foreslået til installation:** plugin **animation-studio** (kode-tegnede, håndanimerede 9:16-shorts).
- **AI-video:** `stile/ai_video.py` (LTX-Video på maskinen, 2026-12-31). Higgsfield er kun læsbar, til brugeren selv slår den fulde til.
- **Musikvideo:** `stile/musikvideo.py` (Apples smagsprøve).
- **Billeder:**
  - Openverse API (`template/hent_billede.py`): gratis og uden nøgle, men giver 429 i stød, så vent og prøv igen.
  - Wikimedia Commons: 429 fra den delte proxy.
  - Octen image_search: kræver betaling (403).
  - MCP-registret har **Parallel Search** (uden login, med image search). Det kan tilføjes, hvis Openverse ikke rækker.
- Playwright/Chromium er forinstalleret. Brug aldrig `playwright install`.
