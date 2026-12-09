---
name: lyric-video-ultimate
description: "Lav den bedst mulige TikTok lyric-video (1080x1920, 9:16) til en rapsang: ægte 3D i Remotion (three.js), én sammenhængende verden hvor kameraet følger teksten, præcis ord-for-ord-sync via Whisper, et bogstaveligt billede pr. ord, film-look og outro. Samler lyric-video, lyric-video-cinematic, viral-lyric-edit, en-tagning og neon-avatar samt alle brugerens faste ønsker. Brug når brugeren beder om lyric-video-ultimate, /lyric-video-ultimate eller den 'bedste'/'vildeste' lyric-video."
---

# Lyric-video ULTIMATE

Den samlede master-skill. Svar på dansk. Den bygger på alt fra de andre lyric-skills. Læs også:
- `skills/lyric-video-cinematic/SKILL.md` i dette repo: ord-sync (afsnit 8), brugerens faste ønsker (9) og alle lærdomme.
- `skills/neon-avatar-lyric-stil/SKILL.md`: "Ægte 3D i Remotion", dvs. opsætningen, karakteren af meshes, lys og fælder.
- `skills/en-tagning-lyric-stil/SKILL.md`: én tagning og kamera-grammatik.
Hvis noget i dem strider mod denne fil, gælder denne fil.

## Input
- Lydfil (hele sangen eller et klip), kunstner, titel og tekst.
- Længde: standard 55 s, medmindre brugeren siger andet. Udsnittet vælges så det starter lige før første sungne linje i et vers/intro med energi og helst indeholder et helt omkvæd.
- Mangler teksten, laves et udkast med Whisper. Det gælder kun brugerens egne sange.

## Pipeline (fast rækkefølge)
1. **Nyt Remotion-projekt** i `<kunstner>-<titel>/` i repoet. Kopiér `branco-3d/` som skabelon: package.json, remotion.config.ts (headless-shell + angle), lib.ts, FX.tsx, Lyrics.tsx, postfx.sh, render_chunks.sh og timing-tools. Kør `npm ci`.
2. **Ord-sync** med sherpa-onnx whisper-turbo (`pip install sherpa-onnx librosa soundfile`; model fra k2-fsa/sherpa-onnx releases `asr-models/sherpa-onnx-whisper-turbo.tar.bz2`). Kæden er:
   1. Sektions-prefix (8–10 s) for at få rækkefølgen.
   2. Fin scanning med [x, x+0,8] i trin på 0,1 s for at finde ord-STARTER. Prefix alene giver 0,4–0,6 s for sene tider.
   3. Snap til onsets inden for ±0,06 s.
   4. Verifikation på [t−0,03, t+0,7].
   5. Omkvæd der gentages, krydskorreleres (vokal-RMS) og genbruges med forskydning.
   **Bedst (fundet på Barber):** tvungen justering med `torchaudio.pipelines.MMS_FA`. Installér med `pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu`; modellen kommer fra dl.fbaipublicfiles.com. Normalisér teksten (æ→ae, ø→o, å→aa, tal skrives som ord, `*` mellem linjer for ad-libs) og justér pr. sektion (vers, omkvæd 1, omkvæd 2). Det giver alle ordstarter på én gang, typisk præcist inden for ~0,05 s. Brug starttid −0,04 s. Ord med score < 0,2 og et hul > 1 s til næste ord er forkerte; ret dem med Whisper-scanningen. Se `barber-ingen-beviser/timing-tools/fa.py`.
   Pas på Whisper-fin-scanningen: et vindue der starter i stilhed før ordet, "begynder" også med ordet. Ordets start er der, hvor det FORRIGE ord forsvinder fra vinduernes begyndelse.
   Skriv `words.txt` (`{stil} ord@tid *nøgleord@tid ~småord@tid`), og `gen.py` laver `src/data/timing.ts` (ord uden @ interpoleres efter stavelser).
3. **Koncept i én sætning + shotliste:** linje → nøgleord → hvad der sker i verden på ordet → kamera. Der skal være én verden og én hovedperson (egen original karakter), et gennemgående motiv der vender tilbage i slutningen, og ét wow-øjeblik på sangens stærkeste ord.
4. **Ægte 3D-scene** (`@remotion/three`, `three`, `@react-three/fiber@9`, `@react-three/drei@10`):
   - Én sammenhængende 3D-verden (gade, tag, klub, bil …).
   - Kameraet er en keyframe-liste (tid → position/target/fov) med eased interpolation og let håndholdt drift. Det skifter kun ved at flyve, panorere og dykke ind i ting, aldrig med hårde klip.
   - Materialer: MeshPhysical (clearcoat/sheen) og CanvasTexture-facader med tændte vinduer (emissive).
   - Atmosfære og lys: få rigtige lys, fog, regn/partikler som InstancedMesh.
   - Hvert nøgleord udløser en hændelse i 3D på ordtiden (`wordTimes(linje, ord)`).
   - Ingen @react-three/postprocessing i render, fordi det giver sorte/hvide frames. Bloom og korn klares af postfx.sh.
5. **Tekst-lag (HTML over 3D):**
   - Hvid Anton-versaler ord for ord i toppen (y≈250–650). Kommende ord står svagt (~22 %).
   - Nøgleord er store med guld-gradient eller en stil der passer til ordet.
   - Småord i Playfair italic.
   - Tekst vises 0,04 s før ordet.
   - Hold 3D-motiverne ude af tekstzonen.
6. **Intro og outro:**
   - Intro: kunstnernavn/titel i de første ~1 s.
   - Outro: titlen i verden (skilt/skærm), derefter et mørkt kort med KUNSTNER (spatieret), en orange streg, titlen i Playfair og rækkerne LIKE / FØLG / SKRIV + "og ønsk det næste nummer".
   - Aldrig TikTok-watermark.
7. **Tjek før render:**
   - Render 2 stills pr. sektion (`stills.mjs`) i et kontaktark.
   - Beskær nærbilleder af figur, hænder og objekter og ret dem.
   - Tjek at teksten kan læses, at hændelserne sker på ordene, og at intet ryger ud af billedet. I 9:16 ser man kun ±1 m i siderne ved z≈−2.
8. **Render:**
   - `render_chunks.sh`: render i bidder med frisk browser, `--gl=angle`, scale 0,75 og concurrency 4. Skaler op til 1080x1920, sæt bidderne sammen og læg lyden på (trimmet til udsnittet).
   - Kør derefter `postfx.sh` (bloom, halation, korn, vignet; `-crf 21 -maxrate 14M`).
   - Filnavn: `out/<Kunstner> - <Titel>.mp4`.
9. **Commit og push** projektet uden `node_modules`, `out` og store wav-filer. Skriv derefter nye lærdomme ind under "Lærdomme" nedenfor uden at blive bedt om det.

## Faste regler
- Ingen våben, stoffer eller vold som billede. Omskriv det med en dobbeltbetydning: skud → kamerablitz/skud ud (shout-out), 9'ere → trøjenumre.
- Grove ord (fx n-ordet, "pik") vises som tekst med censur-stjerne (`n*gga`, `p*k`) og får intet billede.
- Brands står kun som tekst ("Mercedes"), og rigtige logoer tegnes aldrig.
- Egen original karakter, ikke et foto af kunstneren.
- En reference er inspiration og ikke en skabelon. Hver video får en ny verden og en ny historie.
- Nye referencer fra brugeren bliver til en ny `<navn>-lyric-stil`-skill + en note her.

## Lærdomme
(Tilføj en kort note efter hver video: sang, udsnit, koncept, hvad der virkede og hvad brugeren rettede.)

**Barber ft. Suus – Ingen Beviser** (projekt `barber-ingen-beviser/`, 55 s, sang 16,4–71,4 s: vers 1 + hele omkvædet ×2 + Suus' første linje):
- **Koncept:** "Han efterlader ingen beviser". Én verden: et parkeringstag (P-dæk) i København om natten med skyline og havnekraner. Gule bevis-markører 1–16 popper frem på "16", afspærringstape krydser på "krydser på tværs", markørerne forsvinder én for én i omkvæd 2 under politilys nedefra, og til sidst står INGEN BEVISER malet på asfalten (kameraet kører op i top-down) før outroen.
- **Ord → hændelse:**
  - "gå fod": lavt kamera ved sneakers, der går.
  - "løfter niveauet": etage-display P1→TAG.
  - "MOLO … knæk en kode": keypad skriver M-O-L-O → ÅBEN.
  - "mørkt": lygterne slukker i kæde.
  - "pelikaner fælder fjer": hvide fjer i en kold lyskegle.
  - "beregnet, klart overblik": top-down med neon-ruter tegnet på gulvet.
  - "distance … langt væk": stiplet linje til skylinen + "999 m".
  - "anlæg": bagagerum med højttalere, der pumper på beatet.
  - "skud ud til Lee Charlie": graffiti sprayes frem på den anden væg + blitz.
  - "klodser deres pinde": jenga-tårn vælter.
  - "hopper": en kugle hopper mellem pullerter.
  - "koldt blik": frost på brillerne.
  - "sensei": bræt flækker.
  - "vers oven på vers": papirark stables.
  - "Mercer": lys-sweep over en generisk sedan.
  - "klæ'r den": jakker på et stativ svinger.
  - Suus: en anden original figur i hvid dynejakke.
- **Teknik der virkede:**
  - Kamera-keyframes `{t, p, l, fov}` med smoothstep.
  - Skift `look` opad med `d·0,13` langs kameraets op-vektor, så motivet altid ligger under teksten.
  - Følge-kamera beregnet fra heltens position, mens han går.
  - Hemisphere-lys ~2 og spotlys på 100–150 (three r170 bruger fysiske enheder). Ellers bliver alt sort.
  - Fjer som `MeshBasicMaterial` (lyse uanset lys).
  - Konsekutive nøgleord på samme tekst-række.
  - Hold kun 1–2 nøgleord pr. linje, ellers dækker teksten motivet.
- **Fælder:**
  - Sort billak ser usynlig ud om natten. Brug mørk blågrå + et spot ovenfra.
  - En væg i 9:16 er smal: ved fov 46 ser man kun ~0,5·afstand i bredden. Gør skilte/graffiti ≤3 m brede, eller gå længere væk.
  - Store blitz-sprites tæt på kameraet hvider hele billedet ud.
  - Et lysende display bag figuren ender i tekstzonen. Dæmp det efter sin scene.

