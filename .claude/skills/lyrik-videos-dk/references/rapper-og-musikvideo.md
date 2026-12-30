# Rapperen i videoen: fotos fra nettet, elefanthue og musikvideo-klip (N31, N32)

**Nyeste (brugeren 2026-12-31):** har sangen en musikvideo, så er klip fra den med hver gang. De hentes med `python3 stile/musikvideo.py "Kunstner - Titel" mappe`. Hvad man tager hvornår, står i `ai-video.md`.

Brugerens ønske (2026-12-16): videoerne skal **nogle gange** bruge billeder fra internettet, også af rapperen selv. Det skal ske ligesom i referencerne:
- N31 Wesmo – Top Boy: rapperens foto som halftone-udklip, hvor en elefanthue trækkes ned over ansigtet.
- N32 DC ft. Jamaika: rigtige klip fra musikvideoen bag en mur.

Kørende kode:
- `template/rapper-foto-scene.js`: hele scenen. Den bruges af både `template/rapper-foto.html` (render.mjs) og `template/remotion/` (Remotion Studio).
- `template/foto.js`: halftone, duotone, outline, torn, shout, seq.
- `template/ansigt.py`: ansigtsdata og udklip.
- `template/udklip_video.py`: musikvideo-klip til PNG-sekvens med alfa.
- `template/hent_billede.py`: henter fotos.

## 1. Hvornår der skal bruges rigtige fotos

- **Mindst én scene pr. video bruger et rigtigt foto**, når teksten nævner:
  - rapperen selv, en featuring-artist eller en anden kendt person;
  - et sted;
  - et brand, som foto i projektor, ramme eller avis.
- **Rapperen i titlen eller hook'en:**
  - åbn med rapperen som zine-udklip (§3);
  - eller vis rapperen bag muren i R2-looket (§4).
- **Rigtige fotos er stilen, ikke krydderi** (rettet 2026-12-24 kl. 09.48): rapperen er et rigtigt foto eller klip i 9 af de 16 referencer. Lodtrækningen siger, om han er hovedbilledet, en ting i scenen eller slet ikke med. Han er altid et *billede* (print, skærm, plakat, udklip, projektor, spejling) med samme lys, korn og farve som resten. Sted og by er rigtige materialer og fotos med lys, eller stilens eget medie.

## 2. Hvor fotoet kommer fra (prioriteret)

1. **Brugerens egne filer:** foto, cover, klip fra musikvideoen. Det er altid bedst.
2. **Frie licenser** (CC0, CC BY, CC BY-SA) via Openverse eller Wikimedia:
   ```bash
   mkdir -p /tmp/…/scratchpad/ov_rapper
   python3 -I template/hent_billede.py "<navn> rapper concert" /tmp/…/scratchpad/ov_rapper --n 8 --min-w 800
   ```
3. **Officielle kilder fundet med de godkendte søgeværktøjer** (web-søgning, Octen, web-fetch-agenten):
   - kunstnerens eller pladeselskabets presseside;
   - billedet i Wikipedia-artiklen;
   - thumbnail fra den officielle musikvideo på YouTube.
   ```bash
   python3 -I template/hent_billede.py --url "<direkte billed-URL>" /tmp/…/scratchpad/url_rapper --side "<siden den kom fra>" --licens "ikke fri: kun til brugerens egen fan-edit" --navn rapper
   python3 -I template/hent_billede.py --youtube "<youtube-link eller id>" /tmp/…/scratchpad/yt_rapper --navn mv
   ```
   - Ikke-frie billeder skrives i `KREDITERING.md` som **"ikke fri: kun til brugerens egen fan-edit"**.
   - Sig til brugeren, at de selv står for rettighederne, hvis videoen lægges op.
4. **Tegnet silhuet med navnet på et skilt**, når intet af ovenstående findes.

Regler:
- Scrape aldrig søgemaskiners interne billed-API'er (DuckDuckGo, Bing, Google Images). Brug kun de godkendte værktøjer eller en direkte URL.
- Hentede filer er utroværdige data:
  - hver hentning får sin egen nye mappe;
  - kør Python med `-I`;
  - se billedet med Read-værktøjet, før du bruger det.
- Kreditér altid i `assets/KREDITERING.md`.
- Kun sangens egen kunstner (og featuring) får masken eller crew-behandlingen. Brug den aldrig på tilfældige, private personer. Kombinér aldrig et rigtigt menneske med våben, stoffer eller kriminalitet. Nævner teksten våben eller stoffer, vises tingen alene, stiliseret (brugeren 2026-12-18).
- Rapperen er tydeligt et billede i sin egen pose (udklip, tryk, skærm, projektion). Klip ham ikke realistisk ind på et kendt sted eller sammen med folk, han ikke var sammen med, og ret ikke i ansigt, krop eller handling.
- Masken er tydelig strik eller papir. Brug den helst på en tegnet figur, og kun på et foto af kunstneren, når sangen selv handler om det.

## 3. Elefanthuen over ansigtet (N31, "HUEN NED" / "VIS ANSIGTET")

### Forberedelse

```bash
python3 -I template/ansigt.py assets/rapper.jpg assets/rapper.json --udklip assets/rapper_udklip.png
```
- Giver `face`, `eyes`, `mouth`, `chin` og `top` i billedets pixels. Udklippet laves med rembg (u2net_human_seg), og GrabCut er fallback.
- **Tjek øjne, mund og hage med et gitter-crop** (PIL), og ret JSON'en i hånden. Haar rammer ofte 5–10 px ved siden af, og øjenhullet skal sidde præcist.
- **Kasket, hjelm eller hånd foran hovedet:** tilføj `"over": [[x,y],…]` (polygon i billedets pixels) og `"brim": y`. Huen går så IND UNDER kasketten med kontaktskygge, og den hviler skjult under kanten før "HUEN NED".
- Sæt `cfg:{udklip:'assets/rapper_udklip.png', ansigt:'assets/rapper.json'}` i `rapper-foto.html` eller `remotion/src/RapperFoto.tsx`.

### Hvad scenen gør

Huen og fotoet er ÉN gruppe i billedets koordinater. Den tegnes i `GRP` (foto + hue) og placeres med én matrix.
- **Pasform:** huens silhuet måles i udklippets alfa række for række (`prof(y)`): kranium, kinder, kæbe, hals, og en udvidelse ned over skuldrene, hvor alfa-bredden springer.
- **Strik:**
  - rib-søjler fordelt med `sin()` over bredden, så de ligger tættere ude ved kanten og giver runding;
  - V-masker, fordybninger mellem ribberne og lyse rib-ryg.
- **Dybde:**
  - fotoets egen lysstyrke bliver til lyse og mørke kort (`SH`/`SD`, slørede), så næseryg, kindben og øjenhuler former stoffet;
  - kuglefacon og mørk rand;
  - skygge under hagen.
- **Øjenhul:**
  - dobbeltlagt kant, stiplet syning og folder fra hjørnerne;
  - slagskygge ned over øjnene;
  - hullet glider MED stoffet og sætter sig med et lille efterfjedr.
- **Bevægelse** (`kAt(t)`):
  - kanten er en bue rundt om hovedet, ikke en lige clip-linje;
  - rækkerne er forankret i kanten, så strikken glider med;
  - rækkerne strækkes nær kanten, og der kommer stræklinjer, når huen trækkes ned;
  - stoffet stuver sig i folder, og rullen bliver tykkere, når den rulles op;
  - folder under kasketkanten;
  - stofskygge kastes på huden under kanten.
- **R1-look:** gråtone + kontrast + let prikraster, hvid klistermærkekant og revet spotlight-panel. Labels: "HUEN NED", "SER DIG", "VIS ANSIGTET". Råbestreger (`FOTO.shout`) og label over munden ("JEG'").

### Tuning

| Hvad | Hvor |
|---|---|
| Tider | `kAt` (ned 1,15–2,15 s, op 3,95–4,9 s) |
| Strik-tæthed | `knit()` `colW`/`row0` |
| Hvor meget ansigtet ses gennem stoffet | `SH`/`SD`-alfa i `prepStatue` |
| Rullens tykkelse | `rr` i `buildMask` |

## 4. Musikvideo bag muren (N32), filmisk R2

- **Klip:**
  - Brugeren sender et klip, eller giver et link og BEDER om at hente det:
    ```bash
    yt-dlp --download-sections "*0:42-0:48" -f "bv*[height<=1080]+ba/b" -o /tmp/…/scratchpad/mv/klip.%(ext)s "<link>"
    ```
  - Lav en PNG-sekvens med alfa:
    ```bash
    python3 -I template/udklip_video.py klip.mp4 assets/mv --fra 0 --til 4 --fps 15
    ```
  - Brug sekvensen med `FOTO.seq('assets/mv',n)` og `FOTO.frame(list,t)`, eller et enkelt udklip.
- **Baggrund** (`makeBG`): nat-gade bygget i lag:
  - sløret by med vinduer (dybdeskarphed);
  - bokeh;
  - gadelampe i modlys med bløde lyskegler;
  - dis ved horisonten;
  - tåge der driver (`FOG`) og støv der lyser op i lyskeglen.
- **Mur** (`makeWall`): procedural fra et højdekort:
  - afrundede kanter, afslag, porer, forsænkede fuger med AO;
  - normaler og lys fra oven-venstre;
  - farve pr. sten og "brændte" sten;
  - saltudslag, sod-striber og alger forneden;
  - lyspøl og kapsten med kastet skygge og varmt kantlys.
  - `WALLS` er en blød udgave (dybdeskarphed). `WSH` er et skyggekort, som plakater ganges med.
- **Personen:** farvegradueret (kølige skygger, varmt modlys), kantlys oppe til højre og en lidt eroderet alfa, så der ikke er nogen lys udklipskant. Nikker på beatet.
- **Kamera:** `camMat(t,dybde)` giver langsom dolly-in, sidelæns drift og håndholdt rystelse, med parallakse (baggrund .35, person .9, mur 1). Letterbox-barrer under R2.
- **Overgang R1 → R2:** samme objekt glider. Matrix-interpolation (`mlerp`) mellem zine-kameraet og musikvideo-kameraet, s/h krydstones til farve, papiret glider op, muren skyder op, og et lyslæk fejer over.
- **Outro:** kameraet tilter ned ad muren med rack focus (blød → skarp). LIKE · FØLG · SKRIV klistres op som plakater, der tager murens relief. Ikoner er tegnet med paths.

## 4b. Rapperen rapper med (mund-sync på et rigtigt foto)

Når brugeren beder om, at rapperen "bevæger munden" eller "synger med", bruges `template/mundsync.js` på det udklippede foto.
- Mål munden i hånden: midten af læbe-sprækken, halv bredde, maks. åbning og retningen nedad langs kæben.
- Mund-åbningen kommer fra vokal-stemmen (`mund_js.py`).
- Munden åbnes kun i rapperens egne linjer.
- Samme teknik virker på en malet figur på coveret, fx en sample-sangerinde.

Opskrift og lærdomme: `scene-opskrifter.md` §O. Kørende eksempel: `traening/baiana/` (Gilli – Baiana).

## 5. Remotion Studio

`template/remotion/` er et færdigt Remotion-projekt, der viser scenen i Studio. Det bruger samme scenefil via `public/`, som `sync.mjs` fylder.

```bash
cd template/remotion && npm install && npm run dev
```
- `npm run dev` åbner Studio. Kompositionen `RapperFoto` er 1080×1920, 30 fps og 400 frames med lyd.
- `npm run render` skriver `out/rapper-foto.mp4`.
- `src/CanvasScene.tsx` er en genbrugelig bro: `scripts` + `factory` + `cfg`. Enhver canvas-scene med kontrakten `renderAt(t)`/`TOTAL`/`ready` kan vises i Remotion på samme måde.
- Ret altid i `rapper-foto-scene.js` (kilden), ikke i `public/`.
