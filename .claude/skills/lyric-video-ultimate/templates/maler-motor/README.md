# Maler-motor (digitalt olie-impasto i canvas)

Genbrugelig motor fra "Det gyldne regnmaleri" (Dave & Tems - Raindance). Den gør groft tegnede canvas-scener til et levende oliemaleri: penselstrøg der følger formerne, "koger" hver 3. frame, lærredsvæv, glød og skarpe overlays ovenpå. Brug den, når en NY stil skal være malet (olie, gouache, akvarel-agtig, pastel …) – skift palet, strøgstørrelse, flow og typografi, så den ikke ligner Raindance.

Kør demoen: `node ../../scripts/render.mjs stills index.html ud 1.5 3.3 4.5`

## Filer
- `engine.js` – konstanter (W/H/FPS, `?scale=`), lærreder, matematik (`eio`, `eout`, `after`, `pulse`, `fbm`, `rnd`), palet `P`, `paintPass(seed,{flow,detail,big})`, `bloom(target,amt,thr)`, `rain()`, `splashes()`, `motes()`, lærred-tekstur og vignet.
- `main.js` – komposition: `composeBase` (overgange ripple / flare / brush / smoke / cut i base-opløsning) → `paintPass` → `bloom` → scenens `over()` → lærred + vignet → kamera-ryk fra `HITS` → mørk tekstzone → `drawOutro()` (hvis defineret) → `drawLyrics()` → ind-/udtoning. Loader fonte og `ASSETS`, sætter `window.ready`.
- `text.js` – typografi: små ord i Cormorant 600, nøgleord i Cormorant 700 italic med bladguld-gradient, pensel-afsløring (børstet kant), glorie og gnister. `TEXT_OPT[linje] = {ks, y, maxW}`. `chunkWin()` sørger for at to bidder ALDRIG står oven i hinanden, og at sidste ord altid står ≥0,16 s.
- `figures.js` – tegnede figurer med poser (`POSE.stand/walk/dance/sit/sitBack/walkBack/holdUp …`, `lerpPose`, `figure(c,pose,{back,flip,noLegs,dress,skin,rimA…})`, `man()`, profil-hoved, stort øje) + `glow`, `vgrad`, `blob`, `smokeField`.
- `scenes.js` – eksempel. Scene-kontrakt: `{ t0, trans, draw(c,t,lt), over(c,t,lt), detail(t,lt), bloom, bloomThr, flow, big }`.
- `timing.js` – eksempel på genereret timing (`LINES`, `CHUNKS`, `at(linje, ord)`).

## Sådan virker malingen
1. `draw()` tegner scenen GROFT i base-lærredet (360×640, verdens-enheder 1080×1920, `BK = 1/3`). Flader, gradienter, glød – ingen fine detaljer (de forsvinder alligevel).
2. `paintPass` maler om i fuld opløsning: lag 1 store strøg (gitter 22), lag 2 mellemstrøg langs kanter (Sobel-gradient) med impasto-højlys, lag 3 fine strøg kun i `detail`-rektangler (ansigter, hænder, objekter, der skal kunne læses). `flow:true` = strøg følger fbm-strømning i stedet for kanter (himmel, røg, vand).
3. Frøet skifter hver 3. frame (`Math.floor(f/3)`) → strøgene koger som stop-motion-maleri.
4. `bloom` kun på højlys (`thr`), `over()` lægger regn/gnister/skarp tekst ovenpå, så lærred (overlay .28) + vignet (multiply).

## Loop (altid)
`main.js` har ingen ind-/udtoning: videoen skal loope. Gør åbningsscenens verden til en funktion (Raindance: `coverSky(c, t, z, cy, o)` i `dave-raindance/scenes.js`) og kald den også i sidste scene med `tt = t − TOTAL`, kamera der lander i åbningens startposition, og effekter der er væk på sidste frame. `rain()`/`motes()` bruger `pmod`, så negativ tid virker. Lyd: `scripts/loop_audio.py`.

## Regler (lært den hårde vej)
- **Tekst inde i verdenen tegnes i `over()`, ikke i `draw()`** – malingen gør den ulæselig. Brug samme `cam()`-kald i `over()`, så den følger kameraet.
- Lys-figurer (glød) brænder ud: hold glød-alpha lav (≤.3) og sæt `bloomThr` op (.7) i lyse scener.
- Et objekt i forgrunden skal have mørk kontur/kontaktskygge, ellers opløses det i strøgene (fx en guldring mod lys himmel: tegn en mørk ring under).
- Smoke-overgangen bruger `getImageData` pr. pixel i base-opløsning – den er langsommere end de andre; hold den ≤0,6 s.
- Render: `node scripts/render.mjs video index.html ud.mp4 --fps 30 --audio klip.wav --workers 4` (~10–12 fps på 4 kerner).
