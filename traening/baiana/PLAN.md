# Gilli – "Baiana" (55 s lyric-edit)

**Udsnit:** sangen 0:16,6–1:11,6 (55,0 s).
- Det starter i en lille vokal-pause efter "alegria".
- Det slutter i ægte stilhed, lige før musikken slår an igen.

**Indhold:**
- Hele vers 1 og hele omkvædet (2×).
- Det portugisiske break som outro.

Vers 2 er ikke med i udsnittet (stoffer og seksuelle linjer).

**Tempo:** 112,6 BPM, beat 0,5326 s. Første beat i video-tid er 0,21 s, og droppet ligger på 9,265 s.

## Idé: et levende oliemaleri

Albumcoveret er et ekspressivt oliemaleri af en karnevalsdanser med fjerkrone, i gul, rød, grøn, blå og orange på mørkt.
Hele videoen males med rigtige penselstrøg i de farver. Strøgene er sprites med:
- børstehår,
- en impasto-kam,
- en tør, flosset ende.

Fotoene af Gilli er klippet fri og malet over (OpenCV edgePreservingFilter + detailEnhance). Hvert foto er et klistermærke med en papirkant og en bagt skygge.

### Mund-sync

Munden bevæger sig til vokalen:
- Vokal-stemmen (demucs) giver en envelope med 100 værdier i sekundet (`baiana-mund.js`).
- Pr. frame tegnes en blød, mørk mundhule, og underlæben og hagen skubbes ned i smalle strimler. De flyttes mest i midten og ikke i mundvigene.
- **Gilli** bevæger munden, kun når han rapper (vers og omkvæd).
- **Danseren på coveret** bevæger munden på de portugisiske dele.

## Scener (video-tid)

| tid | linje | billede |
|---|---|---|
| 0–4,9 | Ahh / Vou apresentá… | Lærredet males frem strøg for strøg, og maleriet "tørrer" frem gennem strøgene. Danseren synger, og fjerene svajer. |
| 7,6–9,26 | (opbygning) | Kameraet skubber ind mod hendes ansigt, og sorte strøg dækker alt. |
| 9,26 | DROP | Gilli springer ind som klistermærke, med blitz og rystelse. |
| 9,2–11 | Hel' rummet det står **stille** | Baggrunden fryser og bliver grå. Gilli rapper videre i farver. Farverne kommer igen på "ind". |
| 11–13 | de snakker… si'r det **ikk'** | Hviske-bobler ("bla bla", "psst…", "har du hørt?") bliver streget over med rødt. |
| 13–15 | **Hænder op** … røveri | Fest-hænder i silhuet med farvet kant, lyskegler og konfetti. Intet røveri tegnes. |
| 15–17 | historier | Gillis hoved (foto b) med papirark i kredsløb. |
| 17–19 | **alene** … backup | Foto c i profil i et spotlight. En skygge-flok dukker op i to hold på "andre" og "backup". |
| 19–22 | trykker … **tagger** | Telefon, fingeren trykker, tag-notifikationer og @-klistermærker. Ingen rigtige navne eller handles. |
| 22–24 | **strapped up** | En sikkerhedssele trækkes over brystet, og spændet klikker på "up". |
| 24–26 | **klubben** … **sandaler** … **cap** | Neon "KLUB", sandaler falder ned, og en rød kasket lander på hovedet. |
| 26,56 | OMKVÆD: Gjort det **længe** | Gilli får coverets fjerkrone af penselstrøg bag hovedet ("han bliver selv baianaen"). |
| 28–30 | på **farten** … **paid** | Fartstriber af maling, og stiliserede sedler sprøjter op. Sedlerne er ikke kopier af rigtige sedler. |
| 30–32 | **tidlig op** og sent i **seng** | En malet sol står op og går ned. Det bliver nat, og månen kommer frem. |
| 32–34 | små børns **hate** | Vrede "#@!"-bobler flyver ind og splatter mod et usynligt skjold. |
| 34–36 | gjort det **længe** | En kalender, hvor årene flyver af (2015 → 2026). |
| 36–38 | på farten (2) | Foto c spejlvendt, striber den anden vej og seddelregn. |
| 38–41 | tidlig op (2) | Solen går over himlen og bliver til månen, og et vækkeur ringer. |
| 41–43 | hate (2) | Bobler igen. Derefter maler strøg coveret tilbage. |
| 44,26–55 | Boa noite povo… / Mais outra vez… | Maleriet igen. Danseren synger, med dansk oversættelse i parentes, og konfetti falder. |
| 50,8–52,4 | outro | LIKE "hvis den ramte" · FØLG "for mere" · SKRIV "hvad du synes" + "og ønsk det næste nummer". Ikonerne er tegnet på malede klatter. |
| 53,5 | titel | G I L L I / BAIANA på en gul klat. |

## Finish

- Lærredsvævning (overlay).
- Grain for hver frame.
- Støv.
- Vignet.
- Vandmærket RAPFRADK: lille, gennemsigtigt, midt i billedet (`FIN.watermark`), fast og uden rystelse.
- Beat-bob og rystelser på nøgleord.
- Motiver på 2'ere (stop-motion), mund og kamera på 1'ere.

**Tekst:**
- Anton og Playfair italic.
- Nøgleord står på en malet klat i coverets farver.
- Nøgleord kommer ind med slam-frames 1,32 → 1,15 → 1,05.

## Lyd

`baiana-lyd.m4a` er sang-udsnittet plus syntetiske effekter (lavet med `baiana_sfx.py`: `python3 -I baiana_sfx.py sfx.wav baiana-tekst.js`):
- pensel-swish,
- drop-slag,
- pop ved fotoskift,
- klik på selen,
- neon-knitren,
- sedler,
- vækkeur,
- pop i outroen.

Effekterne er mixet −7 dB og sendt gennem en limiter.

## Sådan kører du den

- Browser: åbn `baiana.html` (lokal server eller `--allow-file-access-from-files`).
- Stills:
  ```bash
  node render.mjs stills baiana.html ud 9.4 27 46 --scale .5
  ```
- Video:
  ```bash
  node render.mjs video baiana.html ud.mp4 --audio baiana-lyd.m4a --workers 4
  ```
- Fejl-scan af alle frames:
  ```bash
  node scan.mjs baiana.html
  ```
- Remotion Studio: `cd remotion && npm install && npm run dev` (kompositionen "Baiana").
