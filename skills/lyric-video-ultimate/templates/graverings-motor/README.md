# Graverings-motor (pengeseddel / intaglio / kobberstik)

Lavet til *NorthSideBenji – Left Hollywood* ("Den levende seddel"). Genbrug MOTOREN, men opfind altid en ny stil ovenpå: den kan også bruges til frimærker, aktiebreve, gamle avis-stik, kort, certifikater og andre graverede verdener.

## Pipeline pr. frame
1. `tone(c,t,lt,cam)`: scenen tegner et **blødt tone-billede** (farve + lyshed) i verdens-koordinater (verden = skærm ved z=1). Gradienter, ellipser, polygoner, et foto (`scripts/engrave.py --tone`). Gennemsigtig = bordet bag sedlen.
2. `engravePass(cam, opt)` (engine.js) laver hver pixel om til **graverede linjer**:
   - Familie A: bølgede vandrette linjer `u = y + amp·sin(x/lam) + bow·(x−bx)²`. Tykkelsen følger mørket (`tmin..tmax`), og der er intet blæk over `hi`.
   - Familie B: krydsskravering (vinkel `ang`) i partier mørkere end `hatch`.
   - `mode: 'rings'` (koncentriske ringe om `rx, ry`, godt til linser, pengeskabe og medaljer) eller `'vert'`.
   - **Linje-oktaver:** linjerne er forankret i verden, og når man zoomer, vokser nye linjer ind imellem de gamle (`g = 2^f − 1`). Det giver uendelig zoom fra hel seddel til makro uden grove streger. Lad `px` vokse lidt med zoom (`px·(1+.32·log2 z)`), så makro ser graveret og grafisk ud.
   - Farve: papiret får tonens kulør let (×.22), og blækket = tonens farve mørknet (brun tone → brun intaglio). `con` er kontrast.
   - `uv: (x,y)=>0..1` giver UV-lampe-tilstand (violet papir, mørkt blæk). Tegn fluorescerende fibre/tekst med `lighter` i `over()`. `rake` er strejflys.
3. Bord (`drawTable`), gravering, **papir-flise med fibre** (multiply, verdens-forankret, svagere ved zoom), `over()` med skarpe vektor-ornamenter (ornaments.js: `rosette`, `guillocheBand`, `ropeOval`, `microLine/microRing`, `drawEngravedText` med linje-fyld, `serial`, `glory`, `shiftInk` kobber→grøn farveskift), `screen()`, valgfri `focus()`-blur.
4. Overgange (main.js `compose`): `dive` (ny plade i en voksende guilloche-ring), `press` (tryk-valse ruller ned), `flip` (sedlen vendes), `fade`, `cut`.

## Plade-layout (vignettes.js)
`VW` er vignet-vinduet med buet top. Brug `platePaper`, `sky`, `cyl` (søjler), `house`, `bundle`, `poly`, `ell`, `lgrad/rgrad`, `stamp` (rødt stempel med huller) og `plateOver(c,t,{title,sub,num,micro,serial})` (kant-guilloche, ramme, bånd med serienavn, hjørne-valører, serienummer). Tekstzonen y≈180–620 holdes som lyst papir.

## Typografi (text.js)
Småord i Pinyon Script, nøgleord i Cinzel Decorative med linje-fyld. Et nøgleord er først **blindpræget** (relief uden blæk), bliver så **trykt** på ordet (presse-stød, blæk-spredning) og skifter kobber → grøn. **Farven følger baggrunden**: `chunkL()` måler lysheden bag tekst-blokken i den færdige frame og skifter til lys tekst med mørk halo på mørk baggrund.

## Note + vandmærke
`NOTE` som altid (sort label, kun i starten, fades). **Vandmærket skifter farve efter baggrunden** (`measureWM`): hvid .32 på mørkt og mørk blæk ~.29 på lyst papir. Ellers forsvinder det på lyse stile.

## Loop
Sidste scene lander i åbningens kamera (`CAM0`) med nul fart. Tidsafhængige detaljer køres med `t − TOTAL`, og titel-glimt ender i startværdien.

## Kør
```
node ../../scripts/render.mjs stills index.html stills 0 2 4 6
node ../../scripts/render.mjs video index.html raw.mp4 --fps 30 --audio klip.wav --workers 4   # ~17 fps på 4 kerner
```
Film-look til papir: INGEN kraftig halation (papir er højlys!). Brug en tærskel ~0,9, fint korn og let unsharp (se `postfx.sh` her i mappen).
