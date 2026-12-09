# Stil: Miniature-diorama ("spillebrættet")

Første gang brugt: **Jamaika – Sugo** (Remotion-projekt `jamaika-sugo/`). Bruges med `lyric-video-ultimate`.

## Look
- Sangens verden bygges som en **model på et bord**: en boligblok (3 lameller + et tårn) på en plint med ringvej, gård med fliser, græsplæner, gadelygter og små figurer (~0,3 enheder høje).
- Bordet er **grønt casino-filt** med et trykt brætspil-spor (felter med ord fra sangen: START, ALL IN, ×2, SVERIGE, CASINO, HABEZ, BLOKKEN, SUGO, SAHEB) og en polstret læderkant. Uden for bordet: mørkt kasinorum med bløde bokeh-lys.
- **Skalaspring:** rigtige casino-ting står som giganter ved siden af blokken – sjetonstakke på højde med husene, terninger, en telefon der ligger fladt som et fodboldbane, en champagneflaske større end tårnet, en bro mod bordkanten over en stribe "vand".
- **Lys:** én varm pendel-spot over bordet (skygger, 2048-map), køligt blåt kantlys bagfra, tændte vinduer (emissiveMap fra canvas), politiblink og fyrværkeri som faste point-lights.
- **Miniature-look i efterbehandling:** tilt-shift (gblur σ≈11 blandet ind med en lodret gradient-maske; skarp zone omkring y 920–1440), lidt ekstra mætning (1,18), bloom + varm halation, svagt flimmer, korn, vignet.
- **Kamera:** høj vinkel (30–85°) som når man kigger ned på en modelbane; langsomme kran-bevægelser og push-ins, top-down "brætspils-overblik" ved store skift; tætte nærbilleder (afstand 2–4) af figurerne for at sælge miniature-følelsen.
- **Tekst:** "jackpot"-tromler (se SKILL.md §4): hvid Anton for småord, nøgleord i guldfolie der ruller ind, slang i Playfair kursiv champagnefarve, mørkt bånd foroven.
- **Outro:** mørk plade med kunstnernavn spatieret + titlen i guldfolie + LIKE / FØLG / SKRIV i én række.

## Byggeklodser (kode i `jamaika-sugo/src/three/`)
- `tex.ts`: filt+bræt, asfalt/gård, facade (map + emissiveMap fra samme seed), sjetong top/side, seddel (generisk "SUGO BANK"), telefon-skærm, roulette, terningsider, læder, etiket, glød.
- `Props.tsx`: `Slab` (blok med facade-materialer + tag-ting + paraboler), `Person`, `Car` (+politi-lysbjælke), `ChipStack` (n kan være brøk → sidste sjetong falder ned), `Die`, `Phone`, `NoteRain`, `CashTower`, `Champagne` (lathe-flaske + prop), `Burst` (fyrværkeri/skum/konfetti med raket-spor), `Sign`, `Lamp`, `Cage`, `RoomBokeh`.
- `camera.ts`: `orbit()` + nøgleliste; `Scene3D.tsx`: alle hændelser styret af `EV` (genereret).
- `render.sh`: World i bidder à 330 frames → concat → tilt-shift + film-look → overlay af Text (ProRes 4444) → lyd.

## Varianter til næste gang
- Andre "borde": skakbræt (blokken som tårn/brikker), flipperspil, togbane-plade, et kort over byen på et køkkenbord, en snekugle.
- Andre tidspunkter: morgen med blegt lys, regn på bordet (dråber som kæmpe glaskugler).
