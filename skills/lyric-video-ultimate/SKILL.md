---
name: lyric-video-ultimate
description: Master-skill til TikTok lyric-videoer (9:16, Remotion). Hver ny video får en HELT NY stil, der gemmes som egen stil-skill, og skillen bliver klogere for hver edit. Researcher rapperne (rigtige fotos som karakterer) og alle brands/steder i teksten (rigtige logoer), og bygger et bogstaveligt billede pr. linje. Brug sammen med lyric-video-cinematic (ord-sync, render, postfx).
---

# Lyric-video ULTIMATE

Svar på dansk. Byg altid i Remotion (et projekt pr. sang i repoet, fx `monte-carlo/`). Ord-sync, render og film-look hentes fra `lyric-video-cinematic` (§8 ord-sync, `postfx.sh`).

## 0. Den gyldne regel: NY STIL HVER GANG
- **Genbrug aldrig en tidligere stil.** Læs stil-loggen nederst, og vælg noget der er tydeligt anderledes (verden, palet, typografi, overgange, kamera, tekstplacering).
- Stilen skal udspringe af **sangen selv**: titlen, coveret, det sted/den ting sangen handler om. (Monte Carlo → kasino: roulette, spillekort, jetoner, guldmønter som på coveret.)
- Når videoen er færdig: gem stilen som ny skill `skills/<navn>-lyric-stil/SKILL.md` + en linje i stil-loggen her + nye lærdomme i §6. Det sker automatisk, uden at brugeren beder om det.
- Hver edit skal være **bedre end den forrige**: læs §6 før du starter, og løft mindst ét punkt (flere ord-hændelser, bedre overgange, mere detalje, bedre sync).

## 1. Research (før storyboard)
**Rapperne som karakterer (rigtige fotos):**
1. Søg kunstnernavn + "rapper" (WebSearch) for at være sikker på at det er den rigtige person (fx Jimilian = dansk-albansk sanger, Fouli = dansk afrobeat-rapper).
2. Fotos: **Deezer API virker uden nøgle** og giver 1000×1000-billeder:
   - `https://api.deezer.com/search/artist?q=<navn>` → `picture_xl` (pressefoto)
   - `https://api.deezer.com/artist/<id>/albums?limit=30` → `cover_xl` (covers viser ofte kunstneren i hel figur – tjek visuelt hvilket der er bedst)
   - `https://api.deezer.com/search?q=<artist> <titel>` → singlens cover (giver tit hele konceptet!)
   - Tjek ALTID billederne visuelt (kontaktark) – artist-billedet kan være et duo-cover med en anden person.
3. Friklip: `rembg` med `isnet-general-use` (birefnet-portrait er 1 GB og løb tør for RAM). Hul i tøjet: luk masken (morph close 41 px + `binary_fill_holes`) og tag RGB fra originalen. Crop til bbox.
4. Brug dem som: klistermærke-udklip (hvid kant via 4× drop-shadow), spillekort/plakater/mønter (duotone-guld: grayscale→sepia→saturate), i modlys (brightness), i elevatorer/biler/døre.

**Ord → rigtige logoer/billeder (brands, biler, steder, flag):**
- Gå teksten igennem og lav en liste over ALT der kan vises som rigtigt logo/sted: tøjmærker (YSL, Valentino, Ferragamo…), biler (Lamborghini, Mercedes…), ure (Rolex), steder (Monaco, Milano), flag.
- Kilder der virker: `https://cdn.worldvectorlogo.com/logos/<slug>.svg` (fx yves-saint-laurent-1 = monogram, salvatore-ferragamo, rolex, valentino, lamborghini, mercedes-benz-9), `npm pack simple-icons` (lamborghini, ferrari, dior …), Wikimedia Commons `Special:FilePath/<fil>.svg` (flag) – Wikimedia giver ofte 429 fra proxyen; brug så de andre kilder. octen-billedsøgning kræver betaling, Bing via proxy giver skrald.
- Fjern hvid baggrunds-rect i SVG'en (`<path fill="#fff" d="M0 0h192.756…"/>`), så logoet kan bruges som **CSS-maske** → guldfolie, eller som farvet aftryk på poser/skilte. Negativ `width` i SVG'en (worldvectorlogo-fejl) skal rettes, ellers vises den ikke.
- Ordspil er guld: "Murciélago" = flagermus → flagermus-sværm; "lapper" = 1000-kr-sedler; "bunden" = elevator fra beton til kasino; "all in" = jetoner skubbes ind; "spændt op" = kortbunke der springer op i en vifte.

## 2. Idé-motor (pr. linje)
For hver linje: **nøgleord → bogstaveligt billede → ord-trigger → overgang**. Spørg:
1. Er der et navn/brand/sted? → rigtigt logo/flag/bygning.
2. Er der et tal? → tallet som objekt (jetoner, tæller, ur).
3. Er der et verbum? → handlingen udføres på ordet (rulle, træde ind, vinde, stoppe).
4. Er der en dobbeltbetydning/oversættelse? → brug den (murciélago, bagateller = små 1-kr.-jetoner der snakker).
5. Kan rapperne selv være med? → udklip/kort/mønt med deres ansigt.
Mindst 2 ord-hændelser pr. scene, og ét WOW pr. 10 s (guld-glimt + punch + shake, se `WOW` i `monte-carlo/src/Video.tsx`).

## 3. Projektskabelon (fra `monte-carlo/`)
- `timing-tools/words.txt`: `ord tid|ord tid|/|…` (sangtid; `/` = ny tekstbid, `*` = nøgleord, `~` = kursiv accent). `gen.py` → `src/data/timing.ts` (snap til vokal-onsets ±0,07, LEAD 0,04 s, beats).
- `src/lib.ts`: `wt(linje, idx)` og `wf(linje, "ordstart")` giver ordtider → al animation keyes på ord, ikke på faste sekunder.
- `src/Video.tsx`: `SCENES = [[førsteLinje, Scene, overgang]]`, overgange `flip | chip | slide | zoom`, beat-zoom, WOW-tabel, outro.
- `src/c/Lyrics.tsx`: nøgleord får egen række, størrelse = `min(big, 880/(len·0.8))` (ellers bliver lange ord som VALENTINO/LAMBORGHINI skåret).
- Stills: `node stills.mjs <dir> t1 t2 …` → kontaktark (2 pr. scene: start+0,6 og slut−0,3). Render: `./render.sh` (remotion render + `postfx.sh`).
- Lyd: `ffmpeg -ss OFF -t 55 … afade in 0,08 / out 0,8` → `public/<sang>.mp3`.

## 4. Ord-sync (kort)
Fin-scan [x, x+0,8] i trin på 0,1 s (whisper-turbo, sherpa-onnx) → aflæs hvilket ord hvert vindue starter med → `words.txt` → verificér [t−0,03, t+0,7]: høres forrige ord → ryk 0,1–0,15 s senere. Første gæt var systematisk ~0,1 s for tidligt. Kør ikke prefix-dekodning samtidig (halverer hastigheden); den er unødvendig når teksten er kendt.

## 5. Valg af 55 s
Find sektionerne med en grov transskription (6 s vinduer). Bedst: hele vers 1 + hele omkvædet, så videoen slutter på titel-ordet. Outroen (titel + LIKE/FØLG/SKRIV) lægges over det sidste titel-ord.

## 6. Lærdomme (opdateres efter HVER video)
- **TIKTOK-REGLER (vigtigst – Monte Carlo blev afvist):** vis ALDRIG gambling: ingen roulette, spillemaskiner/"JACKPOT", jetoner, spillekort med kulører, terninger, "CASINO"-skilte, "ALL IN"-skilte eller odds. Synger rapperen om kasino/all in, så oversæt det til noget lovligt (guldmønter, pengestakke, trofæ, bilfælg, Monaco-havn). Stjern bandeord i teksten (f*cking). Vær forsigtig med alkohol (glas der skåler er i den lyse ende; ingen flasker/druk/fuldskab), stoffer, våben og vold. Tjek shotlisten mod disse regler FØR storyboardet.
- (Monte Carlo) Singlens cover kan give hele konceptet – hent det altid først.
- (Monte Carlo) Objekter i midten skal være store (kort ≥ 480 px bredde); små rekvisitter på et stort filt ser tomme ud.
- (Monte Carlo) Tekst-zonen (y 205–645) skal holdes fri for baggrundstekst (fx "CASINO" i en skakt der scroller forbi).
- (Monte Carlo) Hele-skærm-overgange (kæmpe jeton der ruller forbi) virker bedre end crossfades; skift overgangstype hver scene.
- (Monte Carlo) Kør ikke to tunge Python-jobs + rembg samtidig – OOM-killer.

## 7. Stil-log (brug ALDRIG en stil igen)
| # | Sang | Stil-skill | Kerne |
|---|------|-----------|-------|
| 1 | Zira – Jovina | (lyric-video-cinematic ref. 1) | varm nat, guld-nøgleord, Paris-agtig gade |
| 2 | Zira – Tunge følelser | (cinematic ref. 2+3) | duotone, maske-figur, tekst som del af scenen |
| 3 | Gigis – Gertrud / Node – Pull Up | (cinematic §8) | vektor-busts, ren 404-stil |
| 4 | Will – Sætter Sig Fast | `en-tagning-lyric-stil` | én stue, én tagning, regn |
| 5 | Branco – Ingen Introduktion | `neon-avatar-lyric-stil` | kunstner i midten, neon-by, ægte 3D |
| 6 | Jimilian, Fouli – Monte Carlo | `jackpot-casino-lyric-stil` (v2 "Monaco-guld") | grønt fløjl, art-deco-guld, rapperne som VIP-kort/guldmønter, rigtige luksuslogoer i guldfolie, Grand Prix-trofæ, guldfælg (v1 med kasino blev afvist af TikTok) |
