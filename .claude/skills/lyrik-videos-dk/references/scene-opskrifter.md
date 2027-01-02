# Scene-opskrifter (kørende kode i template/)

> **Vandmærket (brugeren 2026-12-30):** står der RAPFRADK eller MUSICFRAMES i en opskrift, så er det fra før. Nu hedder det **RapFraDK** og **MusicFrames** og sidder ved y 1445.

Alle tider er i sekunder fra scenens start (`lt`), medmindre andet står. `stp(t)` = `FIN.step` (stop-motion på 2'ere, 15 fps). `eo` / `eio` / `backO` = ease-out / ease-in-out / overshoot. Hver scene tegner i sit eget lag (`drawLayer`), så push-overgange kan smøre to scener på én gang.

## A. FIN-biblioteket (template/fin.js)

| Funktion | Hvad | Typiske tal |
|---|---|---|
| `paper(w,h,{col,seed,mott,specks})` | fotograferet papir (pletter, fibre, folder) | creme `#efe8da` |
| `vig(w,h)` | vignet, tegnes med `multiply` | – |
| `grain(X,t,w,h,a1,a2,SC)` | korn der skifter hver frame | papir `.06/.24`, noir `.085/.3` |
| `dust(X,t,w,h,dark,amt)` | støv og hår | `.8–1.3` |
| `film(X,t,w,h,{dark,flicker,scratch,blot})` | gammel film: flimmer pr. frame, 2 lodrette ridser i 6-frame-blokke, sjælden klat | noir `.035/.45/.04`, let `.02/.2/.02` |
| `weave(t,amp)` | filmgate-vaklen (`dx ±1,2`, `dy ±1,7` pr. frame) | `amp .6–1` |
| `step(t)` | tid på 2'ere | – |
| `bob(t,grid,keys)` | kamera-bob på hver ottendedel + punch på nøgleord | – |
| `shake(t,[[tid,styrke],…])` | drop-shake: dæmpet svingning i 0,5 s (`e=exp(-d*8)`, `cos(d*58)`) | stort objekt 12–15, mellem 6–8, lille 3–4 |
| `bounce(t,beat,amt)` | squash/stretch på hvert slag → `{sx,sy}` | `.012–.04` |
| `cut(X,on,SC,{col,b,x,y})` | papirklip-skygge (`shadowBlur` + offset) | – |
| `rp(X,pts,amp,seed)` | ru papirkant på et polygon (rystende kant pr. seed) | `.5–1.4` |
| `halftone(X,mean,spread,seed,clump)` | stipple/raster-mønster til skygger, røg og grå figurer | – |
| `smear(X,src,x,y,w,h,v)` | lodret motion blur til push | – |
| `resample(P,n)` / `alignOff(A,B)` / `rot(B,o)` / `morph(A,B,k)` | polygon-morph (se B) | `n=160–180` |
| `plume(tx,ty,len,wid,t,sd,n)` | røgsøjle som polygon med svajende midterlinje | – |
| `lumMask(canvas)` | luminans-maske til delt tekst (se C) | `lo 88`, `hi 132` |

## B. Morph (transformer-overgange): "det ene bliver til det andet"

```js
const A=FIN.resample(formA,N), B=FIN.resample(formB,N);      // samme antal punkter, begge med uret
const off=FIN.alignOff(A,B);                                 // find den rotation, der giver kortest vej
const S=FIN.morph(A,FIN.rot(B,off),k);                       // k=eio(lin(t,t0,t1))
// wobble midt i morphet, så det lever:
const w=Math.sin(Math.PI*k); S.forEach((p,i)=>{p[0]+=Math.sin(i*.37+t*8)*14*w; p[1]+=Math.cos(i*.29+t*7)*10*w});
```

Opskrifter, der er bygget og testet:

1. **Lyskegle → billygte** (piktogram-noir `sAB`, 3,15–3,85 s).
   - Keglens 5 hjørner `BP` lerper mod forlygtens kegle `CP`, mens bilen kører ind fra venstre (3,25–4,0 s).
   - Lyset skæres ud af mørket med `destination-out` (`light(P)`), så papiret under bliver lyset.
   - Figurerne inde i lyset clippes til keglen.
2. **Måne → bold.** Månen falder i en parabel (`y=640+804k²`) og krymper. Kameraet tilter ned (push nedad), og bolden lander med 3 hop (150 → 55 → 14 px) og shake 12 → 5 → 2.
3. **Bold → sort skærm.** Bolden flyver mod kameraet og vokser til r=4200 på 0,6 s. Fyld med INK, så næste scene kommer ud af det sorte.
4. **Mand → grå → røg → cigar** (piktogram-noir `sDE`).
   - Silhuetten `CLAW` bliver grå stipple (`smokeFill` med alpha `kc`, 12,35–12,7 s).
   - Polygonet morpher derefter til `FIN.plume` fra cigarspidsen (12,55–13,45 s), med wobble.
   - Bagefter stiger `smokeBits` (løse totter) fra cigaren i askebægeret.
5. **Sol → hjerte** (showcase `s1`, 3,62–4,0 s): `circPts` → `heartPts` (bézier-samplet), mens farven blandes `#f0a040` → rød.
6. **Hjerte-konturer → dørkarme** (showcase `heartLock`, `morph`-parameteren): 7 koncentriske `heartPts` morpher til `rectPts` (3,55–3,95 s), før kameraet zoomer ind i korridoren.
7. **Kort folder ud** (piktogram-noir, ved TMAP): `scaleY` via `backO` fra 0, med et mørkt kant-overlay mens det står på højkant. Danmark er tegnet fra lon/lat:
   `ll=([lo,la])=>[540+(lo-10.35)*.559*240, 1140-(la-56.15)*240]`.

## C. Delt tekst: halvt hvid og halvt sort over en lyskant (N21)

Tegn al tekst TO gange i hver sin offscreen:
- `TXL` i lys farve (creme);
- `TXD` i mørk farve (INK).

Lav så en luminans-maske af det færdige billede, FØR teksten kommer på:

```js
const mask=FIN.lumMask(c);                 // alpha 255 hvor billedet er MØRKT
TLX.globalCompositeOperation='destination-in';  TLX.drawImage(mask,0,0,W*SC,H*SC);   // lys tekst kun på mørkt
TDX.globalCompositeOperation='destination-out'; TDX.drawImage(mask,0,0,W*SC,H*SC);   // mørk tekst kun på lyst
M.drawImage(TXD,0,0); M.drawImage(TXL,0,0);
```

Fælde: på et travlt mønster (ternet jakke, mursten) bliver ordet hakket i striber. Læg en mørk gradient bag tekstzonen i den scene (showcase `s2`: `rgba(12,12,12,.86)` → 0 over 760 px). Så sker splittet kun ved rigtige lyskanter.

## D. Skygger

- **Cast shadow** (figurer på gulv, `castShadow(draw,fy,sk,sq,a)` i piktogram-noir):
  1. Tegn figuren i `SHX` med transformen `translate(0,fy); transform(1,0,-sk,-sq,0,0); translate(0,-fy)`. Det vælter den bagud og flader den ud.
  2. Fyld den med `source-in` og et mørkt stipple-mønster.
  3. Tegn den blurret med alpha ,8.
- **Vægskygge** (rapperen på murstensvæggen, `silShadow(draw,dx,dy,col,a)`): samme figur som silhuet (`rapper(t,true)`), forskudt `(130,-24)`, farve `#57544e`, `blur(3px)`.
- **Papirklip-skygge** på alle udklip: `cut(1,{b,x,y,col})` … `cut(0)`. Slå den fra i silhuet-pas (`NOSH=1`).

## E. Røg med korn

`smokeFill(P,t,a)` fylder polygonet `P` med stipple-mønsteret `HTS`. Mønstret scrolles opad hver frame:

```js
HTS.setTransform(new DOMMatrix().translate(R(STEP)()*60, -(t*90)%192));
```

Så "koger" kornet inde i røgen. Kanten er `FIN.rp(…,1.6, 900+STEP%3)`, så den ryster på 2'ere. Skorstensrøg: `smokeCh` (puffs der stiger, vokser og falmer). Aldrig glat grå `fill`: røg skal være kornet.

## F. Hjerte-lås → rapper → hjertet åbner i 3D → døre (V3)

`heartLock(cx,cy,s,{th,open,eyeX,blink,morph})`:
- **Ekstrudering:** 8 lag hjerter forskudt med `dep=s*.075`, mørkere bagud. 3D-drej: `scale(cos(th),1)` + forskydning `sin(th)*dep*2`.
- **Front:** radial gradient, glanskant, halftone-skygge, låseplade med 4 skruer. Nøglehullet er en clip-sti, og bag den sidder hud + et øje der kigger rundt (`eyeX`) og blinker (`blink`).
- **Åbning:** frontpladen er hængslet i venstre kant, `scale(cos(open*1.9),1)` omkring `cx-.5s`. Bagsiden vises mørkerød, når `cos<0`.
- **Indre:** sort med koncentriske hjerter i `DCOL`-farverne (rød, grå, creme). De morpher til dørkarme (`morph`).

Kamera i `s2`:
- start helt tæt på hjertet (`Z0=900/HS`, sømløst fra s1's hjerte i 900 px);
- zoom ud til hele rapperen (1,3–2,3 s);
- zoom tilbage (2,9–3,4 s);
- hjertet drejer `th` 0 → ,6 → ,15 og åbner (3,12–3,5 s);
- zoom ×5 ind i hullet (3,4–4,0 s) → korridoren.

`rapper(t)`: ternet jakke (`PLAID`-mønster), hvid T-shirt med sort meander, mikrofon-kugle med net, knytnæve med fingerled, ansigt med skygge-facet, baglæns kasket, solbriller med glans. Munden åbner på hvert slag. Muren er buet og af mursten.

`s3` korridor:
- dørkarm `i` ligger i dybden `z=.5+(i-fr)*.9`, med halv-størrelse `(300/z, 560/z)` og tykkelse `46/z`;
- farverne roterer;
- dørbladene er hængslet til venstre: frikantens dybde `z-.508*sin(phi)`, x `-254+508*cos(phi)`;
- lys for enden vokser;
- hvidt blink de sidste 0,3 s → næste scene.

## G. Diskette → sol → 3D-København (V5/N07)

**Byen er ikke et indsat foto** (brugeren afviste det). 3D-byen herunder hører kun til stilen V5/N07 og bruges kun, når stilen er trukket som 3D, eller brugeren beder om det (2026-12-23).

`floppy()`: metal-skodde med gradient glider til side (,6–1,2 s), etiket "lyrik dk" på et grønt bånd, skrivebeskyttelse.

Navet (`hub()`):
- lyser op (1,3–1,7 s);
- disketten falmer (1,75–2,3 s);
- navet flytter sig og vokser til en orange sol (1,95–2,8 s).

Navet krydsfades med solen i byens himmel (`lin(hk,.7,1)`), så det går sømløst.

**3D-motoren** (`city()` og hjælperne over den i `lyrik-showcase.html`):

- **Projektion:**
  - Ægte perspektiv: `pj([x,y,z]) = [540+F*(x-C.x)/(z-C.z), HY-F*(y-C.y)/(z-C.z)]` med `F=980`, horisont `HY=930` og øjenhøjde 120 over kajen.
  - `clipN` klipper polygoner ved near-planet (Sutherland–Hodgman), så huse kan passere kameraet.
  - `f3`, `path3` og `l3` fylder, laver stier og tegner linjer i 3D.
- **Verden:**
  - kajmure og kajer (`quays()`, `QX=330`) med pullerter;
  - vand i `WL=-45`;
  - facaderne står i planet `x=±FX` (420) fra z=280 til `ZEND` (3800);
  - åbent hav bag kanalen;
  - fjern kyst (`farShore()`, z=6000) med snoet spir og kuppel lige ved solen, så det læses som København.
- **Huse** (`HOUSES`, seedet):
  - 3–5 etager, 4 gavltyper (flad gesims, trekant, trappegavl, svungen hals-gavl) og 10 Nyhavn-farver;
  - vinduer med hvid ramme og sprosser, der tænder én for én;
  - gavlvindue, dør, butiksvindue, stribet markise, gesims, skorsten;
  - tagflade og gavlvæg i modlys, rim-light på gavlkanten;
  - bundmørkning og halftone.
  - Venstre side er lysere og varmere, højre side er i skygge.
  - Dis med dybden: `hz(col,z)` blander mod `#e9a46f`.
- **Pop-up-fold:** `fold(h,a)` roterer hele huset om kajkanten (`th=PI/2-a`): `outward=dx*cos(th)+v*sin(th)`, `up=-dx*sin(th)+v*cos(th)`.
  - `a=PI/2*backO(k,1.6)` giver overshoot.
  - Rækkefølgen går fjernt → nært (2,3–3,85 s). Taget, gavlvæggen og skorstenen kommer først på, når huset står.
- **Både** (`BOATS`):
  - de falder i vandet (3,5–4,3 s) med plask-ringe, shake 4 og plaske-lyd;
  - de vugger (`sin(t*2.2)`);
  - de har inderside, stribe, dæk, agterspejl, kahyt med lys vindue, mast med rig og rødt flag.
- **Lygter** (`LAMPS`) folder op ved 3,9 s og tænder med glød ved 4,7 s.
- **Måger** flakser på 2'ere.
- **Himmel og lys:**
  - himmel-gradient (navy → lilla → orange) med `ENG`-tuschlinjer;
  - papirklip-skyer med varm underside og halftone;
  - solglimmer i vandet (`screen`);
  - bloom over hele byen.
- **Spejling** (`reflect()`):
  - hele verdenen tegnes igen med `MIR=1` (y → `2*WL-y`) i et offscreen-lag;
  - laget kopieres i striber på 2 px med bølge-forskydning (`sin(d*.045+t*2.6)*(.6+d*.007)`) og alpha ,5;
  - mørke krusningsstreger lægges ovenpå.
  - Fælde: for stor forskydning giver takket "savtak". Hold amplituden lav.
- **Kamera:** dolly `C.z=1500*eio(4,4→7,25)` + et ryk mod solen (`2700*u²`, 7,25–7,8 s) + lille sideværts sving. Byen fader ud (7,45–7,8 s), mens solen bliver til hjertet (7,62–8,0 s).
- **Fælde:** skyer må ikke ligge i tekstzonen (y 200–650). Tynde lyse kanter giver striber gennem ordene, når teksten deles sort/hvidt.

Det samme kan bruges til andre steder: byt facadefarver og gavle, og byt kanalen ud med en gade (fortov i stedet for vand, biler i stedet for både) eller en havnefront.

## H. YouTube 2012 (V4)

`s4`:
- logoet "You" + rød "Tube"-boks;
- søgefelt, titel, kanal, gul "Abonner" der bliver til "✓ Abonneret" efter klikket;
- afspiller med kontrol-bar (tid, 360p, rød progress);
- visninger der tæller op til 5.500.000;
- like-bar, beskrivelse og kommentarer ("hvem lytter i 2026? :D").

Markøren er en tegnet pil og klikker play efter 0,6 s.

I afspilleren kører en Movie Maker-lyric:
- himmel-gradient med roterende stråler og en notesblok;
- Anton-ord med tyk sort kontur og gradient-fyld, der popper ind (1,35 → 1,15 → 1,05 → 1).

Gule pop-up-skilte med sort X-knap popper ind (backO) på slagene, med shake 7. Den mørke note-pille "Kan du huske, da man så lyrics sådan her?" popper ind ved 0,25 s. Siden zoomer langsomt 1 → 1,12.

## I. Projektor med rigtige fotos (N10)

- **Lærredet** er en skæv firkant `SQ`. Billedet mappes affint:
  `X.transform((p1-p0)/iw, …, p0)`, plus `contrast/saturate/sepia` og et hotspot.
- **Lysbilleder** skifter på hvert 2. slag: det nye glider ind fra højre på 0,14 s, med hvidt blink og et klik i lyden. Er billedet en seddel (`NOTE`), så "contain" på papir i stedet for "cover".
- **Lyskeglen** går fra linsen med `screen`-blend, og støvkorn driver op i den.
- **Rummet:** projektor-kasse, publikums-silhuetter og tusch-linjer i baggrunden.

## J. Brand-produkt (Capri-Sun-posen)

`pouch(cx,cy,s,th,sq,t)`:
- **Form:** sølvpose med bézier-buede sider, der klemmes ind med `sq`, og krympet top (lodrette riller).
- **Folie:** metallic gradient, hvor highlight-stopperne flytter sig med `th`, så den ser 3D ud, når den drejer.
- **Tryk:** orange sol med stråler, "Capri-Sun" i Playfair 700 italic, hvid med navy kontur, et orange "ORANGE"-bånd og appelsinskiver.

Animation:
- Den falder ind på 0,32 s med squash (,86 → ,93 → 1,04 → 1) og shake 15.
- Den drejer `th=sin(t*2.4)*.5`.
- Sugerøret glider ned i (1,45–1,75 s).
- Den klemmes (2,3–2,9 s), og dråber sprøjter ud.
- Baggrunden er roterende sunburst.

Samme skabelon kan bruges til andre produkter: dåse (cylinder + ellipse-top), flaske (silhuet + etiket-bånd), sko (sidebillede + logo-swoosh som path) og pakke (kasse + 3D-side).

## K. Danske sedler og bundter (V3)

- `NOTE`: illustreret 1000-kr-seddel tegnet i offscreen, med guilloche-bølger, rammer, "1000", "ET TUSINDE KRONER", rosette og bro-motiv. Den er stiliseret og er ikke en kopi.
- `note(cx,cy,w,ro,fy)`: seddel der flipper i luften (`scaleY=|cos|`, mørkere bagside).
- `bundle()`: bundt med hvid "10.000"-banderole. 7 bundter stables med 0,17 s mellemrum, hver med shake 7 og et thud.
- Til sidst et skilt ("7 LAPPER | 7.000 kr.") med backO.

## L. Outro

Titel i verdenen (piktogram-noir: små gående mænd i lyset; showcase: hjerte-lås der blinker). Derefter:
- ikonerne ♥ / ⊕ / 💬, tegnet med paths;
- LIKE "hvis den ramte" · FØLG "for mere" · SKRIV "hvad du synes", med 0,25 s mellemrum;
- "og ønsk det næste nummer".

## M. Lyd (beat5.py / beat6.py, kun numpy)

- **Byggeklodser:** `kick`, `snare`, `hat`, `bass`/`b808`, `keys`/`pad`, `crackle` (vinyl).
- **SFX:** `thud` (landing), `slap` (papir), `whoosh`, `sweep` (op/ned), `slide` (metal-skodde), `creak` (dør), `chime`, `pop`, `click`, `whir` (projektor), `squelch` (pose), `flutter` (sedler), `hiss` (røg), `engine`, `flap` (kort).

Læg SFX på præcis samme tider som `SHK`-listen og nøgleordene i HTML'en.

## N. Lyskeglen som rød tråd (piktogram-noir, "For Livet", 2026-12-18)

Mørk baggrund (#141414), creme papir kun inde i en lyskegle (5-punkts polygon, `destination-out` + halftone-penumbra), sorte papirsilhuetter og ÉN rød accent (#d4392b). Keglerne ligger i en tabel (`spot`, `diag`, `low`, `band`, `wide`, `right`, `full`, `rays`, `none`) og lerpes over 0,32 s ved hvert sceneskift. Kode: `for-livet/index.html` + `scenes.js` + `figs.js`.

- **Overgang = arvet form.** Det, der slutter en scene, starter den næste: rosens blade → sløjfen på en gaveæske, æsker → sandsække til en dæmning, vand → spiral, spiralens skår → fartstriber, striber → lampen over to stole, taleboble → grå sky, røg fra askebægeret → hovedprofil (`FIN.resample` + `alignOff` + `morph`), telefonens lys → månen på vandet, flaske-tal → 16-tæller, kalenderblad → kort, kort → pop-up-skov, handske → hjerte.
- **Grå dag:** en lille grå sky (cirkler med `HTDK`-halftone) over en figur med hængende hoved, og småregn under skyen fra scenens start. På "grå" bliver hele keglen grå halftone med regn. Lad aldrig scenen stå tom, mens man venter på nøgleordet.
- **Telefon om natten:** ingen kegle (`none`), kun radial glød fra skærmen. Hånd med tommel, fingre og håndflade, vindue med måne. Chatbobler popper med `backO`, skrive-prikker, klokken 03:12. Rødt hjerte på "op'".
- **Under vand:** overfladen tipper ned til "dybt". Læg en mørk gradient bag tekstzonen (0–780 px), ellers bliver split-teksten mellemgrå og ulæselig. Figuren flyder med armene ud til siden (armene lige op ligner kaninører).
- **Boksehandske (tegnes, så den læses som handske og ikke som en rød pille):** mørkerød manchet med cremefarvede kryds-snørebånd, en creme kant mellem manchet og næve, en stor næve der er højere end manchetten, og tommelfingeren som en lap langs OVERSIDEN med en mørk søm på undersiden og en stiplet søm. Tommelfingeren midt på næven ligner en mund. Boksering bag figuren (2 hjørnestolper, reb sort/rød/sort) fortæller "Tyson" uden at tegne en rigtig person.
- **Tekst-layout:** det sidste nøgleord starter sin egen store række. Er det et kort ord med flere ord efter (fx "Seksten *år* går så hurtigt"), hænger det alene ude til venstre, indtil resten kommer. Gør i stedet det lange ord til nøgleord. Rækker med et stort Å/Æ/Ø skal have lidt mere luft (0,95 × højden), ellers rammer ringen rækken ovenover.
- **Lyd:** klip sangen med `afade` ind 0,04 s og ud de sidste 0,65 s, så outroen ikke stopper brat midt i vokalen.

## O. Sømløst loop (brugerens krav: "Husk altid og lave loop", 2026-12-18)

TikTok afspiller videoen igen og igen. Slutningen skal derfor glide direkte over i starten.

- **Billedet:** de sidste ~0,75 s er en overgang tilbage til første scenes startbillede. Outro-teksten glider ud (grå, blur, op over 0,2 s), og outroens hovedmotiv bliver til det, første scene starter med. I "For Livet" falder hjertet ned i jorden, og rosen vokser op af den samme jord i starten. Lampen glider ned igen, keglen er den samme (`spot`), og kameraets zoom/pan lerpes tilbage til 1/0 i de sidste 0,6 s. Første scene må IKKE starte i sort (ingen "lyset tænder"-intro): frame 0 skal ligne sidste frame. Brug også samme seed til lyskeglens kanter.
- **Lyden:** vælg længden som et helt antal slag, helst delelig med 8 (For Livet: 120 slag à 0,4648 s ≈ 55,77 s, afrundet til hele frames: 1673/30). Så rammer slutningen samme sted i takten som starten. De sidste 0,45 s crossfades (equal-power, cos/sin) med lyden LIGE FØR klippets start (`x[S0-0,45 : S0]`). Når videoen starter forfra, fortsætter lyden derfor naturligt. Lav det i numpy (soundfile), ikke med ffmpeg `acrossfade`, som gav en tom fil, når 2. input var præcis lige så langt som fade-tiden. Ingen fade ind i starten.
- **Tjek:** render stills af [TOTAL−0,13, TOTAL−1/30, 0, 1/30, 0,1, 0,2] side om side. De skal ligne hinanden.
- **Sne og loop:** sne, der falder hele videoen, skal også loope. Giv hvert fnug et helt antal omgange over TOTAL (3–7) og en svajning med `sin(TAU*k*t/TOTAL+j)`. Så er frame 0 og sidste frame ens.
- **Kalender som outro-loop ("December"):** kalenderen bladrer et år tilbage (DECEMBER → … → NOVEMBER) på "husker tilbage". I outroen rives november-bladet af, og DECEMBER (rødt) står bag det. I de sidste 0,7 s falder kalenderen ud af billedet, så kun lyskeglen og lampen er tilbage, ligesom i frame 0.

## P. Vinter-noir: våben og stoffer som is og sne ("5ifty5ive x S1 – December", 2026-12-18)

Mørkeblå nat (`#0c1017`), koldt papir (`#e7eae8`) i lyskeglen, sne over alt, ÉN rød accent. Rød tråd: "hjertet fryser til" (fra "kniv i mit hjerte" til "koldere end december"). Kode: `december/index.html` + `props.js` + `scenes.js`.

- **Våben-ord bliver vinter:** "kniv" = en istap, der flyver ind i hjertet (revne + røde dryp). "Trammer" = fængselstremmer, der lukker sig, med en hængelås på nøgleordet. "Shooters"/"sigter" = drenge, der kaster snebolde mod en skydeskive og rammer forbi. Til sidst er der en bullseye på "sigter". "Piller" tegnes ikke. Rammer "shooter" kameraet, får linsen en snebold (`lensSplat`: blød blå gradient mod kanten, svage klumper, sprøjt rundt om, papirskygge; skarpe blå halvmåner ligner måner) og glider af.
- **Frosset hjerte** (`iceHeart`): rødt → is-blå `#8fc0da` med dybde mod `#3f6f8a`, krystaller, istapper og radial glød. Grå/lyserød mellemfarve ser syg ud; gå direkte mod blå.
- **Tæppe ved bålet:** tegn det som stof og ikke som en kasse. En top-kurve med en dyk mellem de to skuldre, siderne hænger ned, ternet mønster (mørkerøde striber + tynde lyse linjer), foldelinjer og frynser langs underkanten. En lige firkant ligner en sofa.
- **Lommelygte i mørke:** figuren skal være mørkeblå (`#34445a`) med en lys linse. En sort figur forsvinder i den mørke baggrund. Keglen fejer og låser på nøgleordet ("find").
- **Instrumental pause = snekugle:** hele den forrige scene (rundkørslen set oppefra) zoomer ud og ligger inde i en snekugle med kunstnernavnene på soklen. Kuglen ryster på beatet. Tegn ingen hænder på kuglen (de lignede kasser).
- **Kuvert, der rives over:** to halvdele klippet med en takket kant, ingen sort udfyldning bag. Ellers ser halvdelene ud som sorte blokke.
- **Ordbilleder:** "gaden knækket mig" = gadeskilt, der knækker, og en revne i isen. "Tankerne kør" = rundkørsel inde i en hovedprofil. "Forvæksler" = to ens figurer, der bytter plads, med "?" over. "Remember" = blitz + polaroid.

## Q. Én tagning der looper: gaden er en ring ("December (én tagning)", 2026-12-18)

Brugeren bad om "ny style … full længde … 1:20". Det blev én tagning gennem én snegade, 82,37 s = 129 slag. 1:20 ville have skåret "mener" over, og 130 slag ville tage starten af gentagelsen med. Sig det til brugeren, når længden ikke er præcis den ønskede. Kode: `december-tagning/` (`index.html` motor, `world.js` bygninger/figurer, `spots.js` steder A–Q + CAMKEYS).

- **Ringverden:** verdenen er WD=18600 bred, og kameraet slutter i `[TOTAL, startX+WD, …]` med samme zoom og y som frame 0. `world()` tegner hvert sted ved `x+k*WD` for k=-1,0,1, så slutningen ER starten. Den sidste strækning (Q) er bare to huse og lygter, der fører tilbage til bar-skiltet.
- **Alt, der bevæger sig, skal have hele perioder over TOTAL:** håndholdt drift (`sin(TAU*n*t/TOTAL)`), sne (parallax `p=1260*k/WD`, så en hel ring giver et helt antal skærmbredder), skyline med periode WD/8, en ting der blinker. Ting, der ændrer sig undervejs (revnet hjerte, tremmer, istap), nulstilles på et ord før slutningen ("tændt") og står som i frame 0. Nulstil ALLE afledte værdier, ikke kun flaget: istappen havde `stuck=false` efter "tændt", men `fall=1`, så den blev tegnet nede i hjertet i de sidste frames. Tjek altid sømmen i den FÆRDIGE fil (frames TOTAL·30−5, −1, 0, 1 side om side).
- **Tekst ved loopet:** første blok starter ≥0,12 s, så frame 0 er uden tekst. Sangen slutter lige før loopet, så CTA (LIKE/FØLG/SKRIV) kommer nederst, mens sidste lyrik-linje står øverst. Alt fader ud i TOTAL−0,78…−0,56, og kameraet når startbilledet præcis ved TOTAL.
- **(Første version, afvist af brugeren: se §R.) Våbensymboler i én verden:** kniv = istap fra en afsats, der falder ind i neon-hjertet. Trammer = kældervindue med tremmer. Shooters/sigter = basketbane (lysene klunker på, bolden misser på hvert "sigter"), dart i pubbens skive, bullseye på andet "sigter". Gøb/bøs/knep = en handsket knytnæve om en iskugle, der knuses (tæt beskåret, helten skjult imens). Dæmper = lysdæmper: hele gaden dæmpes på "dæmper/dæmpe", og lyset tænder i en kæde på "tændt".
- **Danske juleting virker:** flettet julehjerte i apotekets vindue (fryser til is på "koldere"), LED-tavle med "24 DEC"/temperatur der falder, julemarked med GLØGG/ÆBLESKIVER og karrusel, kalenderlys "24" i mors vindue, fotoautomat "FOTO" med strimmel.
- **Rød tråd gennem en lang tagning:** et rødt halstørklæde blæser fra hegnet, flyver over banen og sætter sig på antennen ved taget med kunstnernavnene i neon. Én rød ting, der bevæger sig gennem hele verdenen, binder stederne sammen.
- **Fejl, der skulle rettes:** kameranøgler for tæt på hinanden giver ryk. Hold mindst ~0,5 s mellem keys, og sæt dem i tidsorden efter ordtiderne. Biler/bus ude af billedet: sænk kameraets fy, så vejen er med. Figurer ved zoom > 2 ser grove ud, hold telefon-nærbilleder på 1,75–1,9. Ting foran (både, figurer) må ikke dække nøgle-propper (bladet i isen, fotostrimlen).

## R. Bogstavelige våben og piller ("December (én tagning)" v2, 2026-12-18)

Brugeren: "det er en gangstersang … lyt og gør, hvad han siger". Symbolerne blev skiftet ud med det, teksten siger. Kode: `december-tagning/weapons.js` + `spots.js`.

- **Kniv i hjertet:** `knifeReal` = stålklinge med gradient, slibefase, hulkehl, lys æg, glimt der glider, sort skaft med nitter. Kniven flyver ind fra skærmkanten på 0,22 s med 3 svage spøgelseskopier og klippes ved indgangen (`cut` = hvor dybt den er inde), så den sidder I hjertet. Sår = mørk ellipse + rød glød + røde stænk. "Smerte": blodspor løber ned ad hjertet, dryp falder ned på skiltet, hjertet slår hårdt (puls 1,16), tre røde hjerte-chokbølger og en rød vignet over hele skærmen. Alt nulstilles på et sent ord, så loopet passer.
- **Piller:** orange pilleglas med hvid etiket vælter, låget springer af, og 18 rød/hvide kapsler og hvide tabletter flyver i buer ud i sneen foran tremmerne. Tegn dem i stedets FORGRUND (`A_front`): fortovet tegnes efter baggrunden og dækkede dem.
- **"Tekster til murders":** fire maskerede silhuetter (hætte/kasket, lys øjenspalte = elefanthue) træder frem i koldt kantlys med machete ned langs siden, machete over skulderen, pistol lavt ved hoften og pistol op mod himlen. Forskellig skala og benstilling, ellers ligner de en række robotter. Våben må ikke pege på helten.
- **Våben i hånden:** `handOf(x,y,s,dir,a,el)` giver håndens position og underarmens vinkel for `fig()` (skulder (-2,-452), overarm 108, underarm 104). `aimA` giver armvinklen, der sigter på et punkt. `atHand(h,skala,fn)` tegner våbnet langs underarmen, `gunPt` giver mundingen i verden.
- **Banden skyder i alle retninger:** en liste `SHOTS()` med tid, skytte og mål (kurv, lysmast, resultattavle, hegn, sne, himmel). Armene drejer mod næste mål 0,2 s før skuddet og får rekyl 0,14 s. Hvert skud: mundingsglimt 2 frames, sporlys 0,12 s, nedslag efter type (gnister + kuglehul i metal, sne der sprøjter, lysmasten går ud med glasskår), plus et kort varmt lysglimt over hele skærmen. En rival løber forbi, og alle skud rammer ved siden af. Gør hegnet foran mere gennemsigtigt, mens der skydes, og zoom ind (0,92), så figurerne er store.
- **Pistol-nærbillede ("min gøb den er bøs … knep dig"):** `pistolReal` = slæde med riller, udkasterport, sigtemidler, løb, ramme, aftrækkerbøjle, ru greb, handske og ærme. Den løftes ind på "gøb", ladegrebet trækkes på "bøs" (slæden tilbage + glimt), skud på "knep" (stort glimt, rekyl, messinghylster der flyver, røg). Nærbilledet er et kæmpe objekt i verden, der fades ind/ud, mens kameraet zoomer, og helten skjules imens. Giv det et koldt baglys, ellers forsvinder det i en mørk mur.
- **"Læg dig, den har dæmper på, den kan dæmpe dig":** medium-billede på "læg": helten sigter på bilen, og de seks maskerede dukker sig. Så nærbillede igen: lyddæmperen skrues på (spalten lukkes, gevindstriber løber) og et dæmpet skud (lille glimt + røgring), mens gadelyset dæmpes.
- **Faldgrube:** `T(22,'dæmpe')` finder "dæmper" først (præfiks-søgning). Brug `T(22,'dæmpe',2)`.

## S. Bil i 2,5D: Mercedes med 6 maskerede ("December (én tagning)" v3, 2026-12-18)

Brugeren: "6 mand pressede op i en bil" skal være "en Mercedes med Mercedes logoet … 3D og 2D … 2,5D, og så zoomer man ind på bilen, og så er der 6 mand, der sidder i bilen med pistoler og våben". Kode: `december-tagning/merc.js` (`mercedes(o)`) + `mercPose` og `L_front` i `spots.js`.

- **Model:** en loft-mesh ud fra to profiltabeller: underkrop `MBL` (x, bund, skulder, top, bredde) med stationer hver 28. enhed og kabine `MBC` (x, tag-højde, tag-bredde) hver 22. Flader: siderne, top, under, for- og bagende, sideruder, forrude, bagrude og tag. View = yaw + pitch + perspektiv (`MBP=1700`); fladerne sorteres bagfra og frem efter view-z (painter's), flad skygge ud fra normalen.
- **Farver som tal:** bland farver som `[r,g,b]`-arrays (`mbM`) og lav først strengen til sidst (`mbC`). `mix()` i index.html giver en `'rgb(..)'`-streng; lægges den i `mix()` igen, bliver farven ugyldig, `fillStyle` ignorerer den, og hele bilen blev HVID.
- **Hjul:** fjerne hjul tegnes før karrosseriet, nære efter. Afgør nær/fjern med `Math.sign(w.z)` mod bilens nære side (view-z af to sidepunkter), ikke hjulets midt-z, ellers lægger det fjerne forhjul sig ovenpå. Fælge: 5 dobbelte eger, der drejer med `roll = -x/64`.
- **Mercedes-tegn:** stort gitter med kromramme og lodrette lameller, stjernen (ring + tre takker ved 90/210/330°, hver takke i en lys og en mørk halvdel) midt på gitteret og en lille stående stjerne på motorhjelmen. Stjernen glimter på "bil" (glød + lyskryds). LED-forlygter som lyse kiler, hvid nummerplade med rød kant.
- **De seks mænd:** billboards (hoved + skuldre) på sæderne, sorteret ind mellem fladerne. Elefanthue med hvid øjenspalte, koldt kantlys. Pistoler (skala .6) og macheter (.3, næsten vandrette, ellers stikker de op gennem taget). De kan KUN læses, når kabinen er lys: den bagerste rude set indefra fyldes med en kold lys farve (`interior` 0→1 fra "bil"), og ruderne gøres mere gennemsigtige. Så står mændene som mørke silhuetter mod lyset.
- **Bevægelse:** kører ind fra venstre med yaw -1,05 → -0,78 (front skråt mod kameraet), holder på "bil", på "jagt" kommer en arm med pistol frem ad sideruden og peger fremad, bilen drejer til næsten profil (yaw -0,12) og bremser på "stop" (næsen dykker, baglygter brænder, sne sprøjter). På "kæft" kører ruden op. På "læg" dukker alle seks hoveder.
- **Kamera:** 1,0 → 1,35 på "bil" → 1,6–1,68 på "jagt/efter", centreret så både stjernen og kabinen er med (for tæt zoom skar enten fronten eller mændene væk). Stop/læg: hæv kameraets y, så bilen ikke ligger i bunden af billedet.


## T. Dukkehuset: tværsnit af et hus i én tagning ("Ukendt Kunstner – Hun sagde", 2026-12-19)

En kærlighedssang om et brud, 55,0 s = 132 slag ved 144 BPM. Kode: `hun-sagde/` (`index.html` motor, `world.js` huset, `spots.js` scenerne A–N + CAMKEYS).

- **Verden:** tre bygninger sat sammen til en ring (WD=14000), set som et dukkehus uden facade. Etager `FL=[0,-640,-1280,-1920]`, betondæk (`SLAB`), vægge med lys/mørk dybde-kant langs loft og gulv, egne tapetmønstre pr. værelse (`WALLP`), loftsetage med bjælker under tegltag med skorstene og kviste, en tagterrasse på den midterste bygning og en trappeopgang med grøn sokkel og reposer. Regn i vinduerne og bag tagene. Hvert værelse er ét sted; kameraet glider mellem etagerne, ingen klip.
- **Lys fortæller historien:** et værelse kan dæmpes (`roomLight`), hele huset dæmpes på "famler i blinde" med lyn på "blinde", trappelyset går ud på "ikke". Mørke værelser får blå kantlys på figuren, ellers forsvinder den.
- **Bogstaveligt, men ikke selvskade:** "skar mit hjerte ud" = en saks klipper en stiplet hjerte-linje på brystet, hjertet springer ud, og hullet fyldes med tapetet bagved (roteret med kroppen om fødderne, ellers flyder hullet væk, når han bøjer sig). "Ville ønske jeg var død" = pæren springer (hvidt glimt, stråler, knækket glødetråd), uret stopper, TV'et viser "INGEN SIGNAL", telefonen går fra 1 % til 0 %. Ingen figur kommer til skade.
- **Ord → ting i et hjem:** "tørt" = planten visner, "kørt op" = komfur-knap på MAX med flammer og kedel der hopper, "dørklokke"/"dørmåtte" = rød dør med VELKOMMEN-måtte, "løse skruer" = skruer der flyver ud af hovedet og hopper ned ad trappen, "sorte katte og hvide duer" = sort kat med gule øjne + duer der letter fra gården, "tanker forsvinde" = tankesky af prikker der opløses, "faklerne blafrer i vinden" = fakler på tagterrassen, "mindre mandig" = hans skygge på væggen krymper, "mangler min kvinde" = hun fader ud af fotorammen til en stiplet kontur, "Barbie og Ken" = dukker i en lyserød æske med kalender FREDAG–SØNDAG (intet Barbie-logo), "bare en veninde" = stempel, "startede med hende" = brætspil med START-felt og brikker, "noget jeg aldrig vil glemme" = hendes taleboble flyver op og bliver en guldramme på væggen.
- **Loop i teksten:** vælg udsnittet, så sidste linje leder ind i første: "For hun sagde" → "Er du min mand?" → "Da hun sagde det var ovre". Start og slutning ligger på samme takt-fase.
- **Fejl, der skulle rettes:** figurer krydser hinanden, når én går ud af en dør (byt dem om), en siddende figur mod et mørkt vindue forsvinder (fjern vinduet, sæt en stol under), damp på kakler skal være hvid med grå forskydning, skygger på væg kræver alpha ≥ .6, tankeskyer må ikke gå op i etagen ovenover, store tegnede hænder ser klodsede ud (brug en ting i stedet).
- **Indhold:** vers 1 var seksuelt eksplicit, så udsnittet blev hook-halen + vers 2. Sig det til brugeren, og tilbyd en ikke-eksplicit version af det andet vers.

## U. Rød dør: graphic novel scene for scene med match-cuts ("Ukendt Kunstner – Hun sagde", ny stil, 2026-12-19)

Brugeren skrev "Ny stil" efter dukkehus-versionen. Samme udsnit (55,0 s = 132 slag), men V3-grammatikken i en hel video: grå/sort/creme + ét rødt, hjerte-låsen med øje, døre, ternet jakke. Kode: `hun-sagde-roed-doer/` (`index.html` = For Livet-motoren, `props.js` rekvisitter, `scenes.js` s0–s17).

- **Motor:** For Livet-motoren (scene pr. linje, `SCN[i]` = linjens første ord −0,1 s, `PUSHES` til lodrette skub med smear, delt sort/hvid tekst via `lumMask`). Ændret: kamera-drift er nu hele perioder over TOTAL (ingen ryk ved scene-skift), sidste tekstblok lever til `TOTAL-.33`, så sidste ord når at slå igennem, og outroen har kun CTA (ingen titel), fordi teksten kører videre øverst.
- **Hver overgang er et match-cut:** hjerte-låsen (s0) → kameraet zoomer ud, og den sidder på hans bryst (samme skærmposition og størrelse ved skiftet: `camK` med nøgle `[SCN, brystX, brystY, HS/CHW, HCx, HCy]`) → zoom ind i nøglehullets lukkede øje → hans lukkede øje i et stort profil-hoved → manometer → skub → saks klipper hjertet ud → hurtig sidepanorering (blur) til hendes røde dør → kameraet tipper ned til dørmåtten → hjertet knækker → skruerne flyver ud og lander i gaden → duerne fylder skærmen hvidt → EKG-skærm → skærmen slukker til en vandret streg → stregen morpher til hans hoved (`FIN.morph` med 160 punkter) → hovedets silhuet zoomer ud til ham på tagkanten → skub → fotorammen zoomes ind i korridoren af døre → døren i enden åbner til en creme kalender-scene → skub → opslagstavlen → zoom ind i hendes polaroid (fotoets billedflade har præcis 9:16, så den ER skærmen ved fuld zoom) → taleboblen morpher til hjerte-låsen = frame 0.
- **Loop:** den sidste scene tegner `s0draw(T-TOTAL)` i de sidste ~0,1 s. Alt i s0 er periodisk over TOTAL (øjets bevægelse `sin(TAU*22*T/TOTAL)`, bounce på beatet), så frame 1649 ≈ frame 0.
- **Rekvisitter, der virker i stilen:** `heartLock` med `crack`/`dry` (tørre revner på "tørt"), `blink` (låget lukket på "ovre"), `noScrews` (hullerne, når skruerne er ude). `splitHeart` = to halvdele klippet af en zigzag-linje, der glider fra hinanden med røde splinter. `frontMan` (mand forfra med ternet jakke, kasket og solbriller, hjerte-lås eller hul på brystet). `armIn` (ternet ærme + hånd ind fra kanten, med pegefinger). `redDoor` (fyldninger, dørspion, ringeklokke med navneskilt). `gauge` (manometer med rød zone, der revner). `monitor` (EKG der går fladt, støj, "INGEN SIGNAL", CRT der slukker). Papirdukker, rivekalender, gummistempel "BARE EN VENINDE", opslagstavle med rød snor og markør-cirkel.
- **Faldgruber:** `sil()` (farvelagt silhuet via SHX) skal bruge X's aktuelle transform, ellers står skyggen forkert, når kameraet zoomer. Skævvrid en skygge om fødderne (translate til fødderne → `transform(1,0,sk,1,0,0)` → tilbage), ikke om origo, ellers forskydes den hundredvis af pixels. Rødt neon på røde dørkarme forsvinder: lav det creme med rød glød og rød kant. Profil-figurer kan ikke bære et hjerte på brystet (armen dækker): brug en figur forfra.
- **Indhold:** "ville ønske jeg var død" = EKG der går fladt (ingen figur kommer til skade).
- **Filstørrelse:** kraftig korn + støv (grain 1,95 i `finish_scan`) gjorde crf 25 til 152 MB, over GitHubs 100 MB. Brug to-pas med fast bitrate: `-b:v 12M -maxrate 15M -bufsize 24M` (pass 1 uden lyd til /dev/null, pass 2 med `-c:a aac -b:a 160k`) = 84 MB for 55 s, uden synligt tab.
- **Fejl fundet i dukkehus-motoren:** sidste tekstblok sluttede ved `TOTAL-.78`, så det sidst sungne ord ('sagde' ved 54,59 s) aldrig slog igennem (kun spøgelsesordet). Lad sidste blok leve til `TOTAL-.33`.

## V. Telefonen: hele historien foregår på hans telefon ("Ukendt Kunstner – Hun sagde", tredje stil, 2026-12-19)

Brugeren skrev "Ny stil" igen. Samme udsnit (55,0 s = 132 slag). Hans hånd holder telefonen i et mørkt værelse med regn og uskarpt bylys; hver linje er én app-skærm. Kode: `hun-sagde-telefon/` (`index.html` = For Livet-motoren, `phone.js` telefon/hånd/værelse/UI-byggeklodser, `screens.js` skærmene, kamera, glas, overgange, `SHAKES`). Fonte: Inter (OFL, npm `@fontsource/inter`) til UI'en, Anton/Playfair til lyrikken som altid.

- **Opbygning:** `drawScene` kalder én `phoneScene(t)` for alle linjer (glat 2,5D, ikke 2'ere). Lag: værelse med parallakse (`zoom^0.3`) → skærmglød i appens farve → håndflade → telefonkrop (`ext` med 3D-kant) → skærm klippet til `rrect(0,0,SW,SH,84)` (`screenAt` + `glass` + `taps`) → glas-refleks + ø → fingre (krummer om højre kant, tommel langs venstre) → ting der falder ud af skærmen (`flyers`, uden for klip = 2,5D).
- **Kamera i skærmkoordinater:** nøgler `[t, ux, uy, zoom, sy]` = skærmpunktet (ux,uy) står i billedets (540, sy). Total = `[320,695,1,1345]`. Telefonen er 640×1390 og kun ~0,46 bred/høj, så zoomet ind ser man kun den nederste halvdel: hold vigtigt indhold i uy 350–1250, og lad status/header gå ind under lyrikken øverst. Lyrikken står i det mørke værelse over telefonen.
- **Skærme pr. linje:** chat ("Er du min mand?", skrive-prikker, "Det er ovre." tørrer ud til sand med revner på "tørt", tårer som vanddråber på glasset der løber på "trillede", hans beskeder hober sig op på "kørt op") → klistermærke (saks følger hjertets kontur, "ud" = hjertet løftes ud med hvid kant, "Send til Hun") → kamera ved hendes røde dør (finger på ringeklokken, ringe på "dørklokke", lampen går ud + banner "Hun er ikke hjemme" på "ikke", kameraet tipper ned, en hånd lægger hjertet på måtten, blitz på "dørmåtte") → chat med fotoet ("Læst" på "går", glasset revner fra hjertet på "itu", glitch-bånd) → hjemmeskærm (ikoner vrikker på "løse", falder ud af telefonen sammen med skruer på "skruer") → selfie-video (hætte, ansigt forfra → profil med kantlys på "skulderen", sort kat, hvide duer) → låseskærm (lavt batteri 1 %, CRT slukker på "død", tomt batteri blinker på "ingenting"/"duer") → genstart → Noter "Tanker" (linjer skrives, markeres, bogstaverne flyver væk på "forsvinde") → bagkamera fra tagkanten (sko set oppefra, svimmelheds-zoom på "kanten", fakler tændes, vind) → Favoritter (hans avatar krymper, hendes bliver til stiplet "?" og "Ukendt") → søgning "mening" = "Ingen resultater", lysstyrken skrues ned, berøringsbølger i mørket → kalender uge 51 (fre–søn "Hun ♥", Barbie- og Ken-klistermærker, grå blokke resten af ugen, stempel VENINDE) → galleri spoler tilbage til "Juni 2024", første billede af hende i solnedgang, dobbelttryk-hjerte → chatten scroller op til "Er du min mand?", der fastgøres på "glemme".
- **Overgange:** app-skift glider ind fra højre (0,3 s, den gamle skærm skubbes 30 % og mørknes), ark glider op, glitch = vandrette bånd fra to skærme med RGB-tone, låseskærm/genstart via sort skærm.
- **CTA som ark i telefonen** (`ctaSheet`): mørkt ark glider op fra bunden af skærmen med LIKE/FØLG/SKRIV i Anton + Playfair, rækkerne én ad gangen; kameraet zoomer, så teksten er stor nok. Den almindelige outro (`outroText`/`outroIcons`) er slået fra.
- **Loop:** chatten tegnes ud fra en "virtuel tid" `V`: i sidste linje ("For hun sagde") spoles `V` fra 20 tilbage til 0 (`eio`), så beskederne fortrydes i omvendt rækkefølge, "Er du min mand?" bliver til skrive-prikker igen, og scroll/kamera vender tilbage til total. Alt periodisk er hele perioder over TOTAL (regn, bylys, telefonens vippen, skrive-prikkerne `sin(TAU*79*T/TOTAL)`), så sidste frame = frame 0.
- **Faldgruber:** tommelen må ikke dække venstre side af chatten (hendes bobler står der): spidsen ved uy ~1170, smal. Hånden skal være mørk (værelset er mørkt), kun kanten mod skærmen lyser. En arm, der lægger noget på gulvet, skal komme nedefra (`handPoint(..., PI/2, ..., hold=1)`). Tårer: lyse kanter og højlys, ikke mørk rand, ellers ligner de sorte kugler. Ingen rigtige brands/logoer på telefonen eller i UI'en, og ingen system-emoji: hjerter, ikoner og nål er tegnet.

## W. Blå time: papirklip i blåt og guld ("Kesi, Hans Philip – Blå himmel", 2026-12-19)

Lys, drømmende rap (102 BPM) om at flyve højt: limousine, drinks, København → Bellevue. Kode: `blaa-himmel/` (`index.html` = For Livet-motoren, `props.js` rekvisitter, `scenes.js` s0–s19, `timing-tools/mk.py` → `timing.js`).

- **Palet og tekst:** navy/kobolt/himmelblå + guld og creme. Motorens `RED` er sat til guld (`#ffc94d`), så `!`-ord i markup (accent) bliver guld; `INK`/`CREAM` er navy/creme, og outro-ikonerne plus/boble er creme med navy tegn (ellers forsvinder de på mørkt). Spøgelses- og exit-farver er blågrå i stedet for brune.
- **Tekst-split på blåt:** standard `lumMask(c)` (88–132) gør teksten grå/blandet over mellemblå himmel. Brug `FIN.lumMask(c,150,172)`: creme tekst på alt blåt, navy kun på den lyseste himmel og sand.
- **Papirtekstur:** `PAPER` lægges ovenpå scenen med `soft-light` alpha .4 (før tekst og outro), så de rene vektorflader får papirets mottling uden at blive gule.
- **Rekvisitter (`props.js`):** `cloudLayer` (skyer der driver et helt antal gange over TOTAL = loop-sikre), `limo` (hvid stretch fra siden med nummerplade og lys dør), `manHead`/`herHead` (profiler fra `HEADP` med guld-/is-kant, vind i håret), `planet` (ring foran/bagved), `diamond`, `sparkle`, `coupe` (glas med væske-niveau og passionsfrugt), `cardBack`, `shades`, `kbh` (skyline med kobberspir), `roadSign` (blåt dansk vejskilt), `tower` (Bellevue-livreddertårn), `bolt`.
- **Ord → ting:** "hundred på" = et fly skriver 100 i kondensstriber; "kort tæt" = kortvifte der lukker; "puster røg" = `FIN.plume` fra bagruden; "blå planeter/diamanter" = planeter i kredsløb om hende + diamantørering; "mission" = mission-mærke der vendes og lander; "drinks med passion" = to coupe-glas skåler, passionsfrugt-halvdele popper; "blændet af solen" = solen stiger, hvid flare, guld-solbriller klikker på på "ja"; "Indre By" = byskilt der streges over; "frisk klippet" = trimmer kører hen over hovedet, prismærket klippes af på "splinternyt"; "syn/lyn" = paparazzi-blitz + lyn, limoen strækkes ud; "Bellevue" = vejskilt + livreddertårn; "en til" = et glas mere glider ind; "ingen planer" = gul seddel med INGEN-stempel; "sene nætter" = ur der drejer til 03; "for evigt" = stjerneskud der tegner ∞; "3-retters / byer" = tre tallerkner der glider ud og bliver til et kort med rute og mini-limo; "enzymer" = molekyle-sekskanter i glasset; "dyner" = urørt seng med spindelvæv og støv; "syner" = øje → kalejdoskop af alle videoens ting; "hold mig nede / flyver" = hun holder ham i hånden, han slipper og flyver op.
- **Loop:** udsnittet er hook 1 + hele Kesis vers = 96 slag (56,47 s), så sangen selv starter hooket igen lige efter sømmen. Sidste scene tilter kameraet op (verden flyttes ned 1920 px med `eio`) ind i præcis den samme `daySky(T)`, som s0 tegner; han flyver ud af toppen før `TOTAL-.32`. Lyden: de første 0,45 s af klippet er erstattet af lyden fra lige efter slutningen (hook-2's optakt) med cos²-crossfade tilbage, så sample-overgangen er kontinuerlig.
- **CTA over handlingen:** i sidste scene ligger horisonten på y = 1250, så hele handlingen (hun holder ham, han flyver) står i det tomme felt mellem teksten (236–700) og CTA'en (1260–1770), og CTA'en står rent på sandet.
- **Faldgruber:** en arm, der skal holde en anden, forsvinder mellem den andens ben i samme navy farve: løft ham ~150 px over jorden, og læg mødepunktet mellem skuldrene. En genstand, der kommer ind ved et pan, skal ligge helt uden for billedet før pannet (sengen lå 400 px inde i kanten). Figurer med arme på 220 px når ned til knæene: 190 px.

## X. Blitz: engangskamera til en fest ("Artigeardit, Lamin – Hvor fuck er min drink", 2026-12-19)

Fest-rap (104 BPM) om en drink, der hele tiden er væk. Hver linje er ét billede taget med et engangskamera. Kode: `min-drink/` (`index.html` = For Livet-motoren, `props.js` rekvisitter, `scenes.js` s0–s23, `timing-tools/mk.py` → `timing.js`).

- **Udseende:** mørk baggrund, der falder af til sort (`flashBG` = radial gradient), hård blitzskygge forskudt ned/højre (`fsh` = `cut` med `x:24,y:20,b:9`, alpha .62), uskarpe fest-lys (`partyBokeh`, periodisk over TOTAL), røde øjne i 0,4 s efter hver blitz (`redEye(T)`), orange datostempel `'26 12 19` nederst til højre med glød, lyslæk i højre kant (screen, periodisk). Ingen papirtekstur. Accent (`RED`) = orange `#ff8a2a`.
- **Overgange:** hvert linjeskift er enten et blitz-skud (hvid `.92` der dør ud med `hit(t,f,13)`, tegnet i scene-laget, så teksten ikke blitzes) eller filmen, der spoles frem (`FILM`-sættet: forrige billede skubbes ud til venstre, nyt ind fra højre på 0,2 s med en sort perforeringsstrimmel imellem, blitz bagefter). Ekstra blitz på slag-ord ("fuck", "Bayern", "bragt'").
- **Figurer (generiske, ikke rapperne):** `guy` (kasket bagfrem, hvid langærmet tee, guldkæde) og `girl` (langt hår, rød top, guldringe) i halvfigur med `face` (røde øjne, munde: smile/open/o/grit/flat, bryn). Arme er `limb` med mørk kant (ellers flyder hvide ærmer ud i kroppen). Korslagte arme: overarme ned langs siden, to vandrette underarme oven på hinanden – ikke et X over kroppen.
- **Den røde tråd:** drinken (`drink`: highball med is, lime og pink sugerør) – på hvert "drink" står kun et stiplet omrids (`ghost`) og et "?" (`qmark`), eller en våd ring på bordet (`wetRing`).
- **Ord → ting (rent, ikke seksuelt):** "anspændt" = skuldre op, rystelser og en fjeder (`spring`) / en ballon pustet til bristepunktet; "fylder hendes huller ligesom tandlægen" = en tand, hvor boret fylder hullerne, og tandlægelampen tænder (`tooth`, `drill`, `dentLamp`); "halvtændt" = pæren og hele billedet halvt mørkt (multiply-gradient); "vent'" = nummer-automat + ur; "plads" = fyldt sofa + RESERVERET; "lige haft den" = drinken forsvinder ud af hånden, omrids + "lige her!"; "kom en mas' ind" = døren sprænges op, mængden vælter ind; "resten" = tre store prikker; "bragt' den" = champagne løftes og sprøjter; "booze en masse" = indkøbsvogn fyldes; "Bri saften" = saftkarton med BRI-mærke; "mønt / skylder" = mønter og gælds-seddel med GÆLD-stempel; "Bayern ligesom Müller" = ølkrus der fyldes foran det bayerske rombe-flag og en rød trøje MÜLLER 25 (ingen klub-logo, ingen person); "øverste hylder" = kameraet tilter op ad bar-hylderne; "sidde on top" = hun sidder oven på højttalertårnet; "når vi er alen'" = PRIVAT-døren lukker; "buk dig ned" = han bukker sig ned og leder efter drinken under bordet med lommelygte; "dig-daggerin'" = dansetrin-diagram med fodspor + discokugle; "timer bli'r sene" = uret drejer til morgen, solen står op i vinduet.
- **Udsnit og loop:** hook 1 + hele verset = 96 slag (55,37 s): videoen slutter lige før hook 2 starter, så sangen selv looper ("Men eow, hvor min fucking drink hen', mand?" → "Pige, la' nu vær'…"). Billedet: de sidste 0,15 s brænder ud i hvidt (blitzen går af, tegnet øverst, også over teksten), og første billede kommer frem af samme hvide blitz; sidste tekstblok får lov at stå til slutningen (`t1 = TOTAL+1`), så den forsvinder i blitzen. Lyden: første 0,45 s erstattet af lyden lige efter slutningen med cos²-crossfade.
- **Faldgruber:** figurer i sort tøj forsvinder på mørk baggrund – blitz-stil kræver lyst tøj eller kant. Et ur eller skilt i tekstzonen (y 236–700) dækker ordene: hold rekvisitter under y 760. Bayersk rombe-ternet: farv efter række (`j%2`), ellers bliver det zigzag.

## Y. Overvågning: alt er politiets kameraer ("Cezar, Jamaika – HerEllerHabez", 2026-12-19)

Kode: `her-eller-habez/` (`look.js` = kamera-looket, `props.js` = figurer og rekvisitter i gråtoner, `scenes.js` = én scene pr. linje).
- **Look:** hver scene tegnes i gråtoner i et lag og farves bagefter pixel for pixel med en LUT (`LOOK.post`): CCTV = knuste sorte, grønlige mellemtoner, næsten hvide højlys; termisk = "ironbow" (sort → lilla → rød → orange → gul → hvid) efter 2 px blur. Til termisk tegnes kroppe/hænder/motor lyse (varme) og alt andet mørkt. Oven på: scanlines (mønster), rullende lys bjælke (periode TOTAL/11), mørk gradient bag teksten, søger-hjørner, skærmtekst i VT323 (● REC blinker på slagene, kamera-navn nederst, dato + tidskode der tæller med feedet; termisk får temperaturskala), kraftig grain, let blur (CCTV er blødt), 15 fps-scener.
- **To pas pr. scene:** `PASS 0` = feedet (farves), `PASS 1` = rødt accent oven på farvningen (sporingsrammer `track()`, stempler `stamp()`, politilys, hjertevinduer). I scenerne: `B(()=>…)` kun feed, `A(()=>…)` kun accent. Positioner, som accent-passet skal bruge (hænder, poser), gemmes i pas 0 (fx `DEALP[i]`).
- **Den røde tråd:** sporingsrammen. Den kommer stor ind og strammer til på nøgleordet (`k = pk(gt, ordtid)`), med mærkat ("COCA", "EFTERLYST", "INGEN FUND", "9MM #2") og blinkende LÅST.
- **Overgange (`tin` i `SCENES`):** `zoom` = digital zoom ind i rammens punkt (`zc`) med voksende pixelering (`LOOK.pixelate`), ny scene starter pixeleret og skarpstilles; `feed` = 3 frames støj + vandret flænge; `therm` = lys scanningslinje, der tegner det termiske billede ned over det gamle; `pan` = kameraet drejer (sidelæns skub med slør); `rew` = de sidste 0,42 s kører feedet baglæns ×3,5 med sporingslinjer og "◀◀ SPOLER", næste feed får "▶ AFSPIL" og +7 dage i datoen; `none` = samme kamera fortsætter (blokken med hjertet → nedrivningskuglen). Skærmvæggen (3×3 fliser, hver flise = en tidligere scene tegnet i 1/3) zoomer ud fra midterflisen, som er den forrige scene: midterflisen ×3 om (540,960) = hele billedet, så skiftet er sømløst.
- **Ord → ting (bogstaveligt, stiliseret):** "her eller habez" = delt skærm: gadehjørnet | arresten, hvor tremmerne smækker ned; "finde mig" = rammen låser på ham (MÅL FUNDET); "servicerer dem den coca" = hånd-til-hånd ved opgangen, posen og pengene bytter hænder, PiP-forstørrelse ×4 af posen; "ramme mill'n" = pengetæller der ruller til 1.000.000; "drugga" = tapede pakker, der falder ned på bordet; "shorta kommer" = politibil (POLITI + ternet bånd) med blink, hænderne op; "ikk' noget" = lommerne vendt ud, lommelygte, INGEN FUND; "efterlyst" = termisk helikopter, der følger ham, mens han løber; "mødes inde i byen" = kontakten under gadeuret, chat på telefonen, AFLYST-stempel; "lacag" = pengeregn i gården; "mushteri" = kø af kunder (KUNDE 1–4); "forsynes" = termisk bagagerum med taske og pakker; "blander coca og noget andet i forsøgsstuen" = to skåle (hvid og grå), handsker, vægt, FORSØGSSTUEN-skilt; "forelskede i den ghetto" = blokkens vinduer lyser op som et rødt hjerte; "ka' ikk' rives ud" = nedrivningskuglen rammer og preller af, NEDRIVNING-skiltet vælter; "anholdt" = bodycam, håndjern klikker; "det samme næste uge" = samme opgang spoles frem 7 dage, kalender 51 → 52; "gadedreng … del af det" = dreng på cykel slutter sig til gruppen; "ligger ladte" = magasin skubbes i pistolen; "hvad der ligger bag det" = el-tavlen glider til side og afslører pakker og penge; "en 9'er på sig, en anden i skabet" = pistol i bukselinningen + skabet åbner med pistol nr. 2.
- **Udsnit og loop:** hook 1 + vers 1 + hook 2 = 64 slag à 70 BPM (54,87 s). Hook 2 er en kopi af hook 1 i sangen (præcis 48 slag senere), så hook 2's ordtider = hook 1 + 41,143 s. Hook 2's sidste "nah" ligger over loop-sømmen og er klippet fra (de sidste 0,18 s crossfader ind i lyden lige før klippets start, −64 slag). Billedet: støj i de sidste 2 frames og første 3 frames, ligesom ved alle andre feed-skift.
- **Faldgruber:** 3-cifrede farvekoder (`'#444'`) giver NaN i `mixH` → forkert farve (hætten blev hvid); `hx6()` normaliserer nu. Mørke bukser forsvinder mod mørk asfalt i CCTV: brug `#383838` eller lysere. Hele LUT-farvningen kræver `getContext('2d',{willReadFrequently:true})` på lagene, ellers er `getImageData` langsom. På skærmvæggen tegnes fliserne kun i pas 0 (ellers dobbelte røde rammer).

## Z. Napoli-plakat: hver linje er en gammel italiensk plakat på en mur ("Cizzo – Turbo S", 2026-12-20)

Kode: `turbo-s/` (`index.html` = motor, overgange, tekst og outro; `props.js` = serigrafi-værktøjer, mur, figurer, biler; `scenes.js` = én plakat pr. linje).
- **Look:** flade serigrafi-farver (creme papir `#f3e6c9`, middelhavsblå, italiensk rød, citrongul, navy) i få trin (`bands()` i stedet for glatte gradienter), sol-stråler (`rays()`), halvtone-prikker som skygge (`ht()`/`htPoly()`: mønster i 45°-gitter). Hver plakat tegnes i sit eget lag og får så papir-fibre (multiply), klister-rynker (soft-light, `wrinkles()`) og solblegning (screen 7 %). Oven på alt: varm vignet, papirkorn og lidt støv. Plakatens indhold går på 2'ere; kameraet (slag-bob + rystelser) er glat.
- **Plakaten:** tekst-zone 200–660 (holdes rolig: himmel, nat, flad farve), motiv 660–1700, bundtitel 1700–1920 med et italiensk ord i Abril Fatface (`caption()`: NAPOLI, IL BOMBER, LUSSO, LA FUGA …) og en lille Oswald-linje. `ink:'D'` giver navy tekst på lyse plakater, ellers creme.
- **Teksten er trykt PÅ plakaten** (`drawText(t,li)` inde i plakat-laget): den rives af og kører med langs muren sammen med plakaten. Serigrafi-ord: mørk skygge-plade forskudt, en skæv rød registrerings-plade på nøgleord, let tilfældig rotation pr. ord, stempel-slam (1,36 → 1).
- **2,5D:** `L(dybde, fn)` lægger lag med dybde 0..1: de glider med plakatens drift (`drift:[dx,dy,ds]` i `SCENES`) og med kameraets slag-bob × dybde, så forgrunden bevæger sig mest.
- **Overgange (`tin`):** `rip` = den gamle plakat rives af langs en takket diagonal fra øverste højre hjørne (toppen = teksten afsløres først), med hvid papirkant, skygge og en creme flap (spejlet stykke) der folder tilbage; `pan` = kameraet zoomer ud til muren (afskallet puds, mursten, rester af gamle plakater) og kører 1240 px til næste plakat; `paste` = ny plakat rulles ned over den gamle med rulle-kant og våd klister-glans; `zoom` = zoom-match ind i et rundt punkt (`zc`) og ud af det næste motivs punkt (`zi`): bold → bæltespænde, mønt-bakke → lommer, bilrude → vejen, baghjul → spilleren; `cut` = hårdt klip med 2 frames creme blitz.
- **Ord → ting:** "Lady … Italia Napoli city Europa" = terrassen over bugten: hun vinker, trikoloren hejses, Vesuv ryger, byens vinduer tændes, 12 gule stjerner om solen; "striker … Osimhen" = angriberen bagfra i lyseblå nr. 9 med maske-remme, bolden i nettet, GOL!; "Ferragamo" = sort bælte med guld-spænde og glimt; "steak og hummer" = trattoria-dug, tallerken, hummerens klør; "youngin … aldrig ka' bevæge dig igen" = youngin med pistol skyder en flaske i stykker, kridtstreg og NON OLTREPASSARE-tape; "La Rue La Vraie" = blåt emalje-gadeskilt der bygges ord for ord + crewet der lander ét pr. ord; "linker Phones" = to hænder med telefoner og en stiplet forbindelse, LINK; "brormand sendt" = frimærke med brormand følger en rute på Italien-kortet, SPEDITO-stempel, rødt kryds på "nemt"; "coinmaster" = spilleautomaten COIN MASTER, hjulene stopper på ingenting, VINCITA: 0, en mønt triller væk; "ik' noget at hent'" = lommerne vendt ud, møl, NIENTE; "dø for mig" = hjerte med båndet FINO ALLA MORTE; "Audi" = de fire ringe + bilen der triller ind; "Sportmode S" = speedometer og gearvælger, S lyser rødt, nålen til 300; "romance … ryster" = roser og hjerter, bilen hopper på slagene, hun danser; "Ny Balance" = skoene med N slår ned; "fanger bram" = fartkameraet blitzer, BRAM!; "Turbo S" = 911-silhuet (lav front, faldende bagende, bagvinge, TURBO S); "Cole Palmer" = spiller nr. 20 der fryser (arme over kors, rysten, frost-ånde, iskrystaller), POP!, dap på "link up"; "afsoner fem et halvt … Lincoln" = tremmer smækker ned, streger på væggen, 5½ ÅR, blueprint med rød flugtrute; "vi så dem … youngin" = kikkert, hånd tager fat om pistolen, youngin skyder lygten og skiltet (ikke folk); "Mbappe" = rød racer med nr. 10 og MBAPPÉ, brormand hopper ind, bilen drøner; "en i min Parajumpers jakke" = dunjakken med det runde mærke og et pistolgreb, der stikker op af lommen.
- **Udsnit og loop:** "Lady kom med mig" + vers 1 + hook + vers 2 = 88 slag à 96 BPM = præcis 55,0 s (mp3 19,30–74,30). Hook 2's optakt "jeg" ligger lige efter "jakke", så de sidste 0,13 s crossfader ind i lyden lige før klippets start (−88 slag). Billedet: den sidste plakat (med klistermærkerne) rives af og afslører den første plakat; den nederste plakat tegnes med tid `t − TOTAL`, så alt (røg, både, drift) er identisk med frame 0.
- **Outro:** LIKE / FØLG / SKRIV som runde klistermærker på navy papirstrimler, der klasker på muren én ad gangen; de pilles af og flyver væk under det sidste riv.
- **Faldgruber:** `wt()` skal finde det eksakte ord først ("S" i "Sportmode S" og "sir"); scroll inde i en plakat (to motiver på én linje) skal være en hel skærmhøjde (1920), ellers ligger det gamle motiv bag teksten; mørke motiver på mørk bund forsvinder (dunjakken fik lys vinter-bund); en gul 911 med hvide vejstriber læses som en taxa: brug sølv.

## Æ. Asfalt-kridt: farvet gadekridt på asfalt, set lige oppefra ("Ukendt Kunstner – Overleve", 2026-12-20)

Kode: `overleve/` (`index.html` = motor: asfalt, kridt-tænder, tekst, vådt/regn, overgange, outro; `chalk.js` = kridt-værktøjer, figurer, motiver og rigtige ting; `scenes.js` = én tegning pr. linje).
- **Asfalt:** én lang stribe på 4 skærmhøjder (+170 px kant i hver side), der gentager sig lodret (`mkAsphalt()`): tonede pletter, ~30.000 små sten, olie-pletter, revner, finkornet støj, en slidt hvid kantlinje, et kloakdæksel og løse kridtstykker (rigtige, med skygge) i kanterne. Hvert felt (`POS[i]` = antal `pan` indtil scenen) bruger sin egen fjerdedel; antallet af pans skal være et multiplum af 4, så sidste felt er samme asfalt som frame 0 (loopet).
- **Kridt:** alt er polylinjer. `ln()` = streg med støvet halo + krop + lys kerne og kan tegnes frem (`part()` efter længde). `fl()` = tyndt lag + skraveringsstreger, der skribles ind. `seq()` tegner flere dele i rækkefølge (figurer, huse). `jt()` får kridtet til at "koge" på 2'ere. Bagefter river `TOOTH` (3 varianter, skifter på 2'ere) huller i kridtet med `destination-out`, så det ligner kridt på ru asfalt.
- **Rigtige ting i 2,5D:** kridtet, der tegner (`chalkStick` følger stregens spids og skriver hvert ord i teksten), en sten der hopper i hinkeruden, 5-kroner med hul, perler på snoren, svampen, efterårsblade i vinden, gult bevismærke "1", lommelygte, knappenåle og en spire. Skyggen vokser med højden over jorden (`h`).
- **Tekst:** skrevet med kridt i toppen (Caveat Brush, versaler; Permanent Marker tegner Æ som "AE" og må ikke bruges). Hvert ord skrives frem fra venstre i takt med ordtiden, og kridtet følger med. Nøgleord får scenens farve (`kc`), og det vigtigste ord bliver størst. Teksten ligger i feltet, så den kører med i pans og bliver skyllet væk.
- **Overgange (`tin`):** `pan` = kameraet zoomer lidt ud og kører en skærmhøjde op ad gaden. `erase` = en stor gul svamp tørrer tegningen af fra venstre (resterne smøres med). `wash` = regnvand skyller ned over asfalten med skum-kant, rindende kridtrester, våd glans og regnringe, og asfalten tørrer igen over 1,4 s. `zoom` = match på runde former (sol → solansigt, pære → kortnål). `match` = samme billede (omridset fortsætter).
- **Ord → ting:** "kæmper for at overleve" = to figurer skubber en kampesten op ad bakken, armene op, spire i en revne; "få det bedre" = søjlediagram, figur klatrer, pil skyder op; "hver dag er en ny dag" = hinkerude MAN–SØN + NY DAG og senere sol → måne og stjerner → ny sol over et hus; "kæmper" = boksehandsker og EKG med hjerte; "solen står op i morgen" = solen op bag byens tage, vinduer tændes, fugle; "får du det bedre" = solansigtet går fra surt til smil, blomster; "ja" = crewet med knytnæverne i vejret; "træer … pengene gror" = pengetræ med 1000-sedler og 5-kroner; "befjender din bror" = brødre vender ryggen til, revne og knust hjerte; "forretning … mord" = håndtryk og mappe → kridt-omridset af en krop, POLITI-tape og bevismærke; "borte med blæsten … jorden" = omridset blæser væk, grav og R.I.P.; "lys og lygte … verden er stor" = mørke, lommelygte og verdenskort; "penge ikk' … hjertet det bor" = penge streget ud, hus i et hjerte; "se dig smile" = svampen tørrer smilet af smileyen; "perler på snor" = rigtige perler falder ned på en snor; "det' okay" = paraply i regnen og en hånd på skulderen, flueben; "læg dine våben" = pistol og kniv lægges, hvidt flag, rødt kryds; "forstå" = ? bliver til en pære; "samme sted" = pile og figurer mod én kortnål.
- **Vådt og regn:** `wetBase(t)` (efter wash/erase og under broens støvregn) mørkner med multiply og lægger himmel-glans på. `rainAmt(t)` giver regnringe og regnstreger, der peger ud fra midten (dybde). Begge regnes med `t+TOTAL` for de første 1,6 s, så de fortsætter hen over loop-sømmen.
- **Udsnit og loop:** hook 1 + vers 1 + første halvdel af broen = 80 slag à 87 BPM = 55,17 s (mp3 21,10–76,27). Til sidst skyller regnen alt væk (også LIKE/FØLG/SKRIV), og den nye scene 0 tegnes med `t − TOTAL`: våd, tom asfalt, der er identisk med frame 0, hvor kridtet begynder at tegne bakken.
- **Faldgruber:** `BOIL` skal holdes positiv ved negativ tid (`((n%4)+4)%4`), ellers giver `TOOTH[-1]` en fejl i sidste frame. `s.index()` på en scene-start finder den første forekomst: to scener kan starte ens (`{tin:'wash',kc:K.g` er både scene 8 og 16). TIP (kridtets spids) skal transformeres, hvis en motiv-funktion tegnes i `X.scale()`. Mørke scener (lommelygten) skal holde tekst-zonen lys med en gradient (`destination-out`).

## Ø. Stjernebillede: et gammelt stjerneatlas om natten ("Ukendt Kunstner – Stjernekigger", 2026-12-20)
Kode: `stjernekigger/` (`astro.js` = himmel, sprites, stjernebilleder, gravering og forgrund; `scenes.js` = 12 scener; `index.html` = overgange, tekst, outro og finish).
- **Ide:** vi ligger på ryggen i græsset og kigger op. Hver linje bliver et stjernebillede: stjernerne popper frem én ad gangen (på 2'ere), forbindes med tynde linjer med luft ved stjernerne (atlas-stil), og en guld-gravering af den bogstavelige ting tegner sig over dem. Under hvert billede står et latinsk atlas-navn i kursiv (HOROLOGIUM, VIRGO, CLAVIS MUNDI, GEMINI, COR, LIBRA, SOL, LUNA, TELESCOPIUM, GALAXIA, STELLA CADENS).
- **Himlen:** gradient + ~22.500 felt-stjerner og en Mælkevej (bløde sprites + mørke støvbånd) i polarkoordinater om en pol under billedet (`POLE=[540,2750]`). `theta(t)` = jævn drift (`DR=.3` af en omgang) + trappe-trin ved hver `sweep`; i alt præcis én omgang på hele videoen, så himlen loop'er af sig selv. Under drejningen tegnes stjernerne som korte stjernespor (`om/34` rad lange). `skyLight(t)` lyser himlen op ("lyse himlen op", "stjernerne"), `skyDim(t)` dæmper stjernerne, mens telefonen lyser.
- **Gravering (kobberstik):** `eng(P)` = kraftig guld-streg + tynd parallel streg (`off(P,6)`); `hatch(P,vinkel,afstand)` skraverer inde i en form; alle former er polylinjer (`spl` = Catmull-Rom, `circ`, `heartPts`), så de kan tegnes frem med `sub(P,p)`. Rigtige ting i 2,5D med metal-gradient og skygge: nøgle, ring med diamant, telefon i hånd, månen (forud-renderet: `destination-out` for halvmånen kræver `fillStyle='#000'`, ellers bliver kun 25 % fjernet).
- **Stjernebilleder:** `con(C,{t0,dt,from,mk,flare})`: `C={p:[[x,y,mag]],e:[[i,j]]}`. Med `from` + `mk` morpher stjernerne fra et andet billede (ur → hendes profil, hjerte → "?" → vægt, to figurer → én stjerne). Stjernerne bouncer på beatet (`beatPulse`) og blinker med hele perioder over TOTAL.
- **Overgange (`tin`):** `sweep` = himlen drejer om polen, det gamle billede kører ud til venstre og det nye ind fra højre, med stjernespor. `morph` = stjernerne flyver til det næste billede. `zoom` = zoom ind i en stjerne med et blink, og det nye billede vokser ud af den. `shoot` = et stjerneskud visker diagonalt over (halvplan-klip bag hovedet). Hver scene zoomer langsomt 4,5 % ind (Ken Burns i `layer()`).
- **Ord → ting:** "ventet hele natten" = lommeur hvis visere snurrer; "hende" = uret morpher til hendes profil; "lyse himlen op" = hun stråler og himlen lyser; "gi'/luk' hendes verden op" = en arm rækker en guldnøgle, den drejes i globussens nøglehul, og globussen åbner med lys; "kigger på min telefon" = telefon i hånden (låseskærm), lyset skjuler stjernerne; "læg din telefon ned" = taleboble med pil ned, telefonen falder ud af billedet; "læg dig ned på ryggen" = to figurer vælter fra stående til liggende, prikkede blikke op, stjerneregn på "stjerner", hænderne mødes med et rødt hjerte på "mig"; "et og alt" = alle stjerner samles til én, der skyder stråler ud til hele himlen; "flytte ind hvor dit hjerte banker" = et lille hus hopper ind i et rødt hjerte, der slår; "er det virkelig sandt" = "?" der vipper og morpher til en vægt (Libra), der falder i balance på "ja"; "gas, der brænder" = zoom ind i en stjerne, der bliver en brændende sol; "min i nat" = halvmåne med hende i hulningen, en guldring falder ned om hende; "dele dig med alle andre" = hendes portræt brækker i stykker, og en flok silhuetter med teleskoper og telefoner rejser sig; "besat" = en spiralgalakse i hans øje; "falder langsomt ned" = han er et stjerneskud, der falder langsomt bag græsset.
- **Forgrund (2,5D):** græs nederst og bløde blade i siderne, med parallakse (×1,7–2,1 af kameraet) og vind med hele perioder.
- **Tekst:** Cinzel 700 (klassiske versaler med rigtigt Æ/Ø/Å), nøgleord i guld med en lysstribe der glider hen over og en 4-takket gnist, når ordet tænder; labels og CTA-undertekster i IM Fell English kursiv. Outro: titlen STJERNEKIGGER i guld + LIKE/FØLG/SKRIV med ikoner som små stjernebilleder.
- **Udsnit og loop:** hook + omkvæd = 72 slag à 77 BPM = 56,1 s (mp3 37,40–93,50). 55 s ville skære "ned" over eller bryde takten. Til sidst toner stjernebilleder, tekst og CTA ud (`LR0=TOTAL-.72`), og tilbage står den tomme himmel, som er frame 0; himlen har drejet præcis én omgang. Lyden crossfader de sidste 0,36 s ind i lyden før klippets start.
- **Faldgruber:** `timing.js` definerer `S0` (sang-offset), så scenerne må ikke hedde `S0..S11` (brug `Z0..`). En `do{…}while` med hash af en fast værdi looper for evigt (giv den en tæller). Tick-løkker med `if(k/60>p)break` tegner tick 0 ved `p=0`; brug `>=`. `finish_scan` giver kun "moving" ≈ 0,3 på en mørk nattehimmel, selvom stjernerne driver, blinker og kameraet bob'er; det er forventet for mørke stile.

## AA. Tegneserie: et pop-art tegneseriehæfte på gulnet avispapir ("Sleiman, Gilli – Alt Eller Intet", 2026-12-20)
Kode: `alt-eller-intet/` (`ink.js` = blæk, prikker, figurer og rekvisitter; `scenes.js` + `scenes2.js` = én rude pr. linje; `index.html` = motor, fortællebokse, outro).
- **Look:** flade farver med forskudt farveplade (fyldet tegnes +4/+3 px forskudt fra blækstregen), tyk sort tusch der "koger" ±1,2 px på 2'ere (`jit()` hasher punkt + step), rasterprikker som `CanvasPattern` (`dotPat()`, roteret med `setTransform`) og prikfelter med voksende prikker til himle og glød (`htField()`, caches i `cached()`/`blit()`). Til sidst multiply med avispapir (`FIN.paper` creme, 0,6) + svagt korn. Figurer er sorte silhuetter i hættetrøje med kantlys (figuren tegnes først forskudt i lysfarven, så sort ovenpå), hvide sneakers og hvide øjne-sprækker (forfra) eller hættesøm (bagfra). Poser er led-objekter (`PS.stand/reach/aim/wide/sit/hug/machete/gun/shield`), `mixPose()` blander dem.
- **Lydord:** `sfx()` i Luckiest Guy med sort kant, hvid inderkant, gradient-fyld og burst bag (BRRR!, KRAK!, BANG!, RIIIP!, BA-DUM!, KLIK). Actionlinjer (`focusLines`) og fartstriber (`speedLines`) bærer bevægelsen.
- **Ruder og overgange:** hver scene tegnes i en rude med 24 px papirkant og 11 px sort ramme. Overgange: side-glid (`up/down/left/right`: begge ruder med zoom-ud til 0,86 i midten, så rendestenen ses, + smear-spøgelser), `zoom` gennem et vindue (zc) med actionlinjer, `burst` (næste rude sprænger ind i et takket burst med sort/gul kant) og `flip` (bladet foldes fra nederste højre hjørne; flappen er spejlingen af det afskallede stykke i foldelinjen, tegnet som bagside med svag gennemskinnelig spejl-tryk, `flipDraw()`).
- **Tekst:** gule fortællebokse (Bangers, versaler, hård sort skygge, let skæve) øverst; én boks pr. `|`-del, stablet. Boksen **vokser med ordene** (venstrestillet, bredden følger de sungne ord), så der aldrig står en tom gul kasse. Nøgleord røde, accentord 1,3× røde med hvid+sort kant og slam. Balanceret ombrydning: `n=ceil(bredde/900)` rækker, mål-bredde `tot/n·1,12`.
- **Ord → ting (gangster bogstaveligt, stiliseret):** "bunden" = ormeperspektiv op ad en boligblok, drengen nederst; "jagtede en drøm" = tankeboble med guldkrone stiger op, han hopper efter den; "sigtede mod månen" = slangebøsse + rødt sigtekorn der låser på månen; "ghettobørn" = fire silhuetter dukker op på taget + graffiti-tag; "kold/varm" = kold blå by med BRRR! og frost, så glider en varm diagonal-rude ind (blokken med lys og folk i vinduerne); "cuttede og solgt' kilogram" = bord set oppefra med tapede 1 KG-pakker, kniv der skærer, pulversky, sedler smækkes, digital vægt tæller til 1.000 KG; "don Corleone" = ung don i jakkesæt, hat, rose og cigar i rød lænestol, guld-navneskilt DON; "vinger" = englevinger foldes ud; "drama det ramt" = uvejr, lyn + KRAK!, revne i ruden; "skudt ned med ni-millimeter" = indsat rød rude med pistol i handske, BANG!, et 9MM-hylster flyver, kuglen rammer vingen (fjer eksploderer), og han falder (ingen ramt krop, intet blod); "venner ændre ved krig" = polaroid "BRØDRE" rives over, halvdelene bliver "KRIG" med machetes og pistoler mod hinanden; "flere para, flere problemer" = sedler regner + blå/rødt sirenelys og "!"-bursts; "vender/skinner" = vennerne drejer ryggen til (scaleX→0), sunburst bag ham; "se hvor vi nået til / husk hvor langt nede" = toppen af et tårn med krone → kameraet farer hele vejen ned til den lille gamle blok med en "HER"-pil; "fuck verden" = langfinger mod en globus; "føl i hjertet" = hånd på brystet, hjertet lyser igennem, løftes op i skålede hænder; "ser ikk' tilbage / glemmer ikk' hvor vi fra" = bakspejlet klikkes op, et guldvedhæng formet som blokken svinger; "alt eller intet" = mønt med ALT/INTET der snurrer, kastes og gribes af en knytnæve; instrumental pause = hæftets forside (ALT ELLER INTET med 3D-bogstaver, SLEIMAN × GILLI, NR.1, 25 KR., stregkode, NYT NUMMER!-burst); omkvæd = tilbage på taget, noder stiger op, drømmeboblen flyver ind i månen.
- **Udsnit og loop:** vers 1 + hook + omkvædets første linje = 112 slag à 120 BPM = 56,0 s (mp3 29,18–85,18). Omkvædet ("vores drømme er det eneste vi har") er samme linje som introen præcis 112 slag før, så lyden crossfader `vi har` ind i intro-linjens `vi har` (54,85–55,25), helt uden hop. Billedet: sidste side (med tekst og outro) vendes som et blad fra 55,35 s og afslører side 1 i præcis frame-0-tilstand (`layer(0)` tvinges til t=0 de sidste 2 s).
- **Faldgruber:** indsætter man en scene i `SCENES` med `splice`, flytter alle senere indeks (scener der læser `SCENES[n].ts` peger forkert) – skriv listen i rækkefølge. En tom gul boks med ét ord ser forkert ud – lad boksen vokse. Små vinger der står opad ligner fluevinger: brug lange svingfjer der vifter fra håndleddet ned mod kroppen. En handske der dækker hele pistolen bliver en sort klump – lad slæde og løb være lyse og synlige.

## AB. Tatovering: sort-grå tatoveringer på brun hud, tegnet frem af en maskine ("Sleiman, Gilli – Alt Eller Intet (Tatovering)", 2026-12-20)
Kode: `alt-eller-intet-tatovering/` (`tat.js` = stier, blæk-tilstande, hud, maskine, køkkenrulle; `body.js` = ryg og forside som verdener; `art.js` + `art2.js` = motiverne; `scenes.js` = kamera, tidsplan, hænder; `index.html` = motor, tekst, outro).
- **Idé:** kameraet kører tæt hen over én krop. Vers 1 op ad ryggen (lænden = "bunden" med buksekanten → flanker → skulderblade → nakken), kroppen **vender** på "vender", og hook + omkvæd ned over bryst og mave. Hver linje er én tatovering, der laves mens man ser på.
- **Blæk-motoren:** motiverne skrives som SVG-sti-tekst (`PL`, `CR` catmull-rom, `OV`, `ARC`) og tegnes i 6 tilstande: `m` (mål længden med `getTotalLength` på en skjult `<svg>`), `s` (lilla stencil), `f` (fyld/skygge), `l` (streger med længde-budget → `setLineDash([budget, L])`, og nålens spids findes med `getPointAtLength` × `getTransform()`), `r` (rødme rundt om frisk blæk, sløret 10 px), `h`/`u` (hvidt blæk over/under stregerne – bånd skal have `u`, ellers dækker det hvide bogstaverne). Stregerne skal være de samme hver frame (de måles én gang); bevægelse sker kun med transformationer. Levende dele (`S`, `SF`) tegnes først når stregerne er færdige.
- **Rækkefølge pr. motiv:** stencil (fra `st`) → maskinen trækker stregerne i `li` med konstant fart → skyggen afsløres radialt fra `rc` i `sh` → rødmen falder over 3,2 s → stencilen tørres væk på 0,45 s. Blæk-laget lægges på huden med `multiply` (+0,5 px blur), og porerne lægges ovenpå igen med `soft-light`, så blækket sidder *i* huden. `SMOKE()` giver sort-grå røg-baggrund (radiale klatter).
- **Hud og krop:** formen og lyset bages én gang i et halvt-opløst billede pr. verden (rygsøjle-rende, lændegruber, skulderblade, kraveben, bryst, mavemuskler, kant-skygge, linning); porerne er en `CanvasPattern` i verdens-koordinater, klippet til silhuetten. Lav også en udgave uden arme til vendingen.
- **Maskinen:** pen-maskine (patron, rillet greb, krop, ledning) i sort nitril-handske med ærme, ryster ±0,9 px, blød skygge på huden; den flytter sig mellem job (løftes), og går ind/ud af billedet ved start og slut. Hold den lille (k ≈ 0,64), ellers dækker armen motivet.
- **Vending (ryg → forside):** hver skærm-søjle (270 strimler) slås op på en **elliptisk** cylinder (dybde 0,58 × bredde): `R'=hypot(a cosθ, b sinθ)`, `δ=atan2(b sinθ, a cosθ)`, `φ=asin(x/R')−δ`; ryggen hvis |φ|<π/2, ellers forsiden. Læg en hudfarvet søjle bag (ellers ses huller ved siden), mørkn kanterne og smør vandret.
- **Tekst:** Pirata One øverst; ordene står som lilla stencil-omrids og "tatoveres" (venstre→højre-klip på 0,14 s, rød glød) når de synges; nøgleord røde med sort kant. En blød lys glød bag bogstaverne (skygge tegnet 4000 px forskudt med `screen`) gør dem læsbare på huden.
- **Ord → ting (gangster bogstaveligt, stiliseret):** lænd = højhus + dreng på taget + drømmeboble med krone; sigtekorn låser på månen; GHETTOBØRN-bånd; kold klode med istapper / blok med røde vinduer og hjerte-røg; vægt med 1 KG-pakke, kniv der skærer, sedler; don med hat, cigar og rose (ikke en rigtig skuespiller); vinger der vokser ud fra skuldrene; rødt lyn der slår ned i vingen; 9 mm der skyder (mundingsglimt, sporlinje, hul i vingen, fjer der daler); BRØDRE-bånd der rives over, krydsede macheter + pistol + KRIG; sedler; sirene. Forside: sol på solar plexus, skyline langs kravebenene med krone, "HER" ved navlen, hånd med klode-tatovering der rækker fuck, flammende hjerte der slår, øje der kigger tilbage, BLOKKEN, knoer ★ALT / INTE+T på tommelen, "Alt eller Intet" i bue over maven, SLEIMAN × GILLI-bånd, noder på "lalala", måne med krone på halsen. Skud rammer tatoveringer, aldrig mennesker; rapperne tegnes ikke.
- **Udsnit og loop:** samme udsnit som §AA (112 slag, 56,0 s, `vi har` → `vi har`). Til sidst tørrer en køkkenrulle i handske huden af fra venstre mod højre; under den ligger frame 0 (lænden med stencilen og den lilla tekst). Begge billeder laves med hele `compose()` (tekst og CTA med), så intet popper ved sømmen.
- **Faldgruber:** clip før translate i et revet bånd giver dobbelte bogstaver – flyt først, klip så. Unifraktur-"A" og "I" læses som "U" og "J" – brug Pirata One til ord der skal læses. Mange tynde fjer i et foldet stadie ligner kruseduller med rødme: lad vingerne vokse (skala 0,3→1) i stedet, og skru rødmen ned (`rm`).

## AC. Røntgen: levende røntgenbilleder med radiologens røde tusch ("Mowgli – CPH Platform Freestyle", 2026-12-20)
Kode: `cph-platform/` (`xr.js` = objekt-lag + materialer + kranie forfra/profil, hånd, underarm, skelet i profil; `obj.js` = ting; `mark.js` = rød tusch, blod, Dropbox-logo, patientkort; `scenes.js` = én scene pr. linje; `index.html` = motor, overgange, tekst, HUD, outro, loop).
- **Idé:** hele videoen er gennemlysning (levende røntgen) på mørk blå film. Knogler, metal og glas lyser; blødt væv er en sløret tåge. En radiolog skriver noter med rød tusch (cirkler, pile, X, håndskrift i Permanent Marker). Det eneste røde ud over tuschen er blod, når teksten siger det.
- **Røntgen-motoren:** hvert objekt tegnes i gråtoner med `source-over` på et tomt objekt-lag (`xo(fn)`), og laget lægges oven på røntgen-laget med `lighter`. Så bliver overlap lysere (som på en rigtig film), men det enkelte objekt kan stadig have mørke huller (`destination-out`: øjenhuler, næsehule, revner, pupiller). Materialer: knogle = mellemgrå fyld + lys kant (`boneD`/`boneS`: bred lys streg + smal mørkere streg ovenpå = cortex), metal = næsten hvidt, glas/plast = svag fyld + lys kant, pap = næsten usynligt (kun hæfteklammer lyser), blødt væv = `softT` med blur 14–26 px. Lang knogle = én lukket sti med knudrede ender (`lbP`), så der ingen sømme er.
- **Finish pr. scene:** blå radial baggrund (lyskassen) + røntgen-laget med `lighter` + halation (røntgen-laget i halv opløsning, blur 9 px, `screen` 0,62) + tuschen ovenpå. Til sidst vignet, kraftigt korn (0,045/0,13) og vandmærke.
- **HUD (DICOM):** små mono-tekster i hjørnerne (`CPH PLATFORM · RØNTGEN`, `PT: MOWGLI`, `SE 1 · IM 07/25`, `kV 102 · mAs 24` = BPM), bly-markør "R" og en lineal i højre kant.
- **Skift (4 slags, skiftes):** scannerlinje (ny scene over/under en lys vandret bjælke), film-skift (filmen glider ud til siden med en hvid lyskasse-spalte og bevægelses-sløring), blitz (overeksponeret hvid) og signal-glitch (forskudte vandrette skiver + støj). `cut`, når to linjer deler kranie (scene 22→23).
- **Tekst:** Barlow Condensed 800 versaler øverst; kommende ord står svagt (0,2), og ord tændes på ordtiden med en let glød; røde ord får en håndtegnet tusch-ellipse (padding 12 px; mere giver overlap med naboordene). Slam højst 1,14, ellers klistrer ordene sammen.
- **Ord → ting:** tæller (klikker) der kører op til 9999 + "REKORD"; blodpose der revner og drypper rødt ned på kirurgbakken + skalpel der falder; skelet på briks (fjedre lyser) + psykologens clipboard; sovende skelet i jernseng + vækkeur der ringer + patientkort med rapperens eget foto på "Mowgli"; krone der lander på kraniet, revner + "FRAKTUR"; vægur med tandhjul, viserne snurrer, "85:00", tandhjul og skruer flyver ud på "ballade"; reagensglas der bobler og hældes ud → drink med is, pillen falder i og bruser; to kranier, det ene vender sig væk, en fod tramper ned ("talefod"); to mikrofoner + gave der viser en mikrofon indeni ("gavebod"); lille skelet på papkasser rækker efter kronen; timeglas; boksehandsker (lys læderskal + knytnæve indeni), slaget sender tænder ud + "K.O."; den slåede får en sut i munden ("sut" = ren læsning); skelet sætter sig, og "trip" farver hele billedet i regnbue (`color`-blend med konisk gradient, lagt på hele billedet så det også farver skiftet); "DISS"-seddel skylles ud i toilettet (vandlåsen ses som en hul kanal); armlægning + slikkepind ("sucker"); telefon der opdaterer + Dropbox-kasse (blåt logo) med mikrofon og notesbog indeni; hitliste med MOWGLI øverst + LABEL-plade der streges ud; scene med spotlights og publikum der blitzer → hvidt; pigen går fra kæresten til rapperen (øreringe, halskæde); controller med tandhjul ("fungerer"); hukommelseskort ind i kraniet + REC; batteri der fyldes til "LAGER FULDT", kraniet svulmer og revner; øjnene snurrer, X over øjnene på "fucked".
- **Patientkort:** papirkort med rød top, rapperens foto (brugerens eget), navn, stregkode og metal-clips; flyver ind med `bk`-ease. Rigtige kunstnere tegnes ikke som skelet med våben.
- **Udsnit og loop:** 102 BPM (båndvis autokorrelation gav takt 2,356 s; 136 BPM-toppen var punkterede hihats). 96 slag = 24 takter = 56,47 s fra nedslaget lige før første ord. Lyd: crossfade på kun 0,12 s mellem slutordet ("fucked", slut 65,57) og næste linjes første ord (65,61), resten er lyden 96 slag tidligere. Billede: sidste scene er kraniet forfra på samme sted som scene 0; de sidste 0,3 s glitcher det over i scene 0's start-tilstand (scene 0 tegnes med `t0 = TOTAL`, så lt er negativ og alt er nulstillet). Scene 0 må kun bruge lokal tid.
- **Faldgruber:** en hånd der "holder" noget, dækker det i røntgen (det lyser igennem) – læg tingen ved fingerspidserne og krum fingrene. Handsker oven i kæben forsvinder: læg dem i gard foran og under hagen. Arme med negativ skulder-vinkel peger bagud i `skelP` (positiv = fremad).

## AD. Arkade: 16-bit pixel-platformspil på en CRT-skærm ("Mowgli – CPH Platform Freestyle", ny stil, 2026-12-20)
Kode: `cph-platform-arkade/` (`px.js` = pixel-primitiver; `spr.js` = figur-rig + ting som tekst-kort; `world.js` = himmel, skyline, Nyhavn-huse, gade, metro, rum i snit; `scenes.js` = bane-zoner, helten pr. linje, spilskærme, scene-tabel; `index.html` = motor, overgange, dialogboks, HUD, menu-outro, CRT, loop).
- **Idé:** titlen "CPH Platform" bliver et platformspil. Rapperen er spilfiguren (tegnet efter brugerens foto: skaldet, stort sort skæg, solbriller, hvid denimjakke). Første halvdel er en sidescroller gennem København om natten (én zone pr. linje, kameraet panorerer, helten løber). Anden halvdel er spilskærme: kamp med livsbjælker og K.O., VS-skærm, opdatering, hitliste, arkadeskab, gem spil, inventar, GAME OVER.
- **Pixel-motoren:** alt tegnes på et 180×320-lærred (`LO`), og hver pixel bliver 6×6 i videoen (`drawImage` med `imageSmoothingEnabled=false`). Kun hele pixels: `fillRect`, egne linjer (Bresenham), cirkler og polygoner i rækker. Aldrig `arc()`/`stroke()`, de giver antialiasing.
- **Skrift:** Press Start 2P er skarp i 8/16/24/32 px direkte på `LO` (HUD, skilte, "K.O.", "GAME OVER"). Teksten står i høj opløsning i Pixelify Sans 700 (72 px). Sæt `letterSpacing='2px'` og `textRendering='optimizeSpeed'`, ellers laver fontens fi/fl-ligaturer "flere fisser" om til "Aere Asser".
- **Figurer:** et rig med led-vinkler (`POSE`: idle, run i 4 billeder, jump, punch, upper, guard, sit, mic, cheer, hold, throw, lie, ko …). Hovederne er 10 pixel brede tekst-kort pr. type. Hele figuren tegnes i et midlertidigt lærred og får et 1-px mørkt omrids (`PX.outlined`: silhuetten forskudt 4 retninger). `rot` = kvarte omgange. `pv:20` drejer om kroppens midte (salto); uden den drejer figuren om fødderne og ryger ned i gaden.
- **Ting:** tekst-kort med fælles palet (`SPR.MAPS`: krone, øje, hjerte, vækkeur, reagensglas, drink, pille, mikrofon, gave, timeglas, toilet, slikkepind, sut, hukommelseskort, mønt, kranie …). Skærmen bliver levende af små pixel-hop: `pop()` giver -3, -1, 0 px over to billeder, `dropY()` giver fald med et lille hop og `sparkle()` blink.
- **Verden:** himlen er dither-bånd. Bag den ligger en fjern skyline (parallakse 0,2) med snoet spir, rådhustårn, kuppel, dragespir, kraner og møller, og Nyhavn-huse (0,5) med trappegavle og tændte vinduer. Forrest er gaden, og under den ligger metroen med "CPH PLATFORM"-skilte og et tog, der kører forbi. Rum ses i snit (`WORLD.room`: væg, vindue, gulv, skilt) og butiksfacader (`shop()`). Facaderne vælges efter teksten: KIOSK ved snakken, PLADER ved mikrofonerne, URMAGER ved "timer nok", WC ved "pis" og en graffiti-mur med hegn som kamp-arena.
- **Tekst = RPG-dialogboks** øverst med navne-fane. Ordene skrives ind på ordtiden med et pixel-hop. Nøgleord er gule og røde ord røde, og de popper 8 px større, centreret om ordet. Når linjen er færdig, blinker en ▼. Linjebrud er balancerede (`splitRows`: '|' er foretrukne brud, et langt stykke deles i 2–4 rækker med mindst mulig bredeste række). Over 4 rækker slås de korteste naborækker sammen.
- **HUD:** hjerter (falder ved "skadet", fyldes ved potion og gave), point (+100 pr. nøgleord, +500 pr. rødt ord, med flydende "+100") og et ur. Uret hopper til 85:00 på "Klokken den er 85:00" og løber ned til 00:00 og "TIME UP!" på "timer nok". I kampen er HUD'en skiftet ud med livsbjælker.
- **Overgange** (scene-tabel i `buildScenes`):
  - `pan`: kamera og løbende helt.
  - `flash`: hvid i tre trin.
  - `wipe`: diagonal trappekant med gul kant.
  - `dis`: 4×4 bayer i 3×3-blokke.
  - `mosaic`: pixelerer op og ned.
  - `glitch`: rækker byttes.
  - Arkadeskabet: zoom ud fra 2,5× til 1×. Skabet tegnes skaleret, og banen tegnes ind i skabets skærm.
- **CRT til sidst:** bloom (1/6-opløsning, blur 2, screen 0,32), scanlinjer på hver 6. række, en lys bånd der ruller 3 gange pr. video, vignet og let korn. Vandmærket lægges oven på CRT'en.
- **Outro:** spilmenu "FORTSÆT?" nederst med pixel-ikoner (hjerte ×2, plus i ring, taleboble) og en blinkende ▶ på den nyeste række. Rækkerne kommer én ad gangen. Teksten LIKE / FØLG / SKRIV står i Pixelify i høj opløsning.
- **Ord → spil:**
  - "set" → et øje-tæller der kører til 9999.
  - "blod" → en blodpose sprænger og pøler på gulvet, ikke på folk.
  - "skøre historier" → en tankeboble med skiftende ikoner.
  - "sover over sig" → et vækkeur der viser 14:37 og ringer.
  - "Top G" → en krone på en platform.
  - "ballade" → en slagsmålssky med POW og BAM.
  - "drinks" → en pille der falder i glasset.
  - "talefod" → en kæmpefod der tramper på et dialogvalg.
  - "gavebod" → en gave med "+1 MIC".
  - "én mod én" og "fuck dig op" → ROUND 1, FIGHT, combo, uppercut og K.O.
  - "sut" → en sut.
  - "trip" → en regnbuepille med bølge og hue-rotate på hele billedet.
  - "diss" → bogstaver der preller af et skjold og skylles ud.
  - "1v1" → en VS-skærm med fotoet som pixel-portræt.
  - "suck'r this" → en slikkepind og "SUCKER!".
  - "opdaterings rapper" → en statuslinje til 99 % og Dropbox-logo.
  - "charten" → en hitliste, hvor han klatrer til nr. 1.
  - "label shit" → en kontrakt der rives over.
  - "blitz" → telefoner der blitzer hvidt.
  - "gamet fungerer" → zoom ud til arkadeskabet.
  - "memorise" → gem spil på et hukommelseskort.
  - "kapaciteten er bollet" → INVENTAR fuldt, og vinduet revner.
  - "øjnene … registrerer" → store pixeløjne og FEJL.
  - "fucked" → sprite-korruption og GAME OVER.
- **Pixel-portræt af et foto:** beskær hoved og skuldre, skalér ned i to trin til 50×60 med `imageSmoothingQuality='high'`, og kvantisér til 17 farver med ordnet 4×4-dither. Lys, grå baggrund i toppen og kanterne bliver lys lavendel.
- **Loop:** mosaikken pixelerer GAME OVER op i 0,18 s og derefter ned i startbilledet i de sidste 0,18 s, så sidste billede glider over i første. Alt efter `LOOPM` renderes med `te = t − TOTAL`, så tekst, HUD, point og kamera er i starttilstanden. Mosaikken ligger på hele det færdige billede før CRT'en, så også teksten pixeleres. HUD'en skal også tegnes for `te < 0`, ellers dukker den op i ét hop i første billede.
- **Faldgruber:** "én" normaliseres til "n" af `norm()` (é fjernes), så slå ordet op som `'n'`. Panorering skal starte senest 0,2 s før linjen, ellers glider sidste linjes pointe (fx "skadet") ud af billedet.

## AE. All-in: spillekort og jetoner på et casino-filtbord ("Ukendt Kunstner – Alting/ingenting", 2026-12-21)
Kode: `alting-ingenting/` (`kort.js` = kort, jetoner og rekvisitter; `scener.js` = de 16 zoner, kamera-nøgler, rive og loop-slut; `index.html` = verden, kamera, tekst, outro og efterbehandling; `timing-tools/` = markup, `mk.py`, `loopaudio.py`).
- **Idé:** "Du kan få alting eller ingenting" er et all-in ved et spillebord. Hele videoen er ét kamera over et grønt filtbord under en varm lampe, og hver linje er en kort-scene.
- **Verden som en cirkel:** 16 zoner ligger på en cirkel med radius `RW=3565` (zone 0 i origo, `θ0=-π/2`). `zf(k)` giver {x, y, a} med `a = θ + π/2`, og brøkdele af k er tilladt, så kameraet kører langs buen. Kameraet drejer 360° i løbet af videoen og ender præcis ved start. Hver zone tegnes i lokale koordinater med fokus på skærmens (540, 1120). Kamera-nøgler `CK` er [t, k, zoom, ox, oy] med eio, og panoreringer dykker zoomen med 0,13·sin. Hurtige panoreringer får smear (op til 9 kopier, når skærmfarten er over 22 px/frame).
- **Filt:** støjtekstur som pattern (`FELTT`) og svage guld-kulørkonturer mellem zonerne (`feltPrints`), plus en tekstbue "ALTING · ELLER · INGENTING" ved dækket. Buetekst i bunden skal have `ro=-PI/2` i `arcText`, ellers står den på hovedet.
- **Kort:** `cardFace(r,s)` caches som sprite (pips, spejlede bonkort K/Q/J med diagonal deling). Bagsiden er rød med guldgitter, krone-medaljon og "ALT · INTET". `card(o)` tager flip (`fu`), løft og skygge, så kortet kaster skygge på filtet, når det løftes.
- **Jetoner:** `chipStack(x,y,n,farve,værdi)` med lidt tilfældig forskydning pr. jeton, så stablerne ser håndstablede ud. Kantstabler (`DRESS`) står fast i de fleste zoner, så bordet aldrig er tomt.
- **Ord → kort-scene:** "hey" → Q♥ flipper ud af dækket med fire HEY-bobler; "vent" → korthus med VENT-håndflader, der vælter; "champagne" → flaske og coupe; "billetter til Rio" → billetter med RIO-stempel; "pandekager med sirup" → jetonstabler morpher til pandekager, og sirup løber; "lagner" → K♥ og Q♥ under et lagen, cigar med røg; "tukaner" → tukaner flyver over en spredt kortrække med vendebølge; "blitzen … blænder" → instant-kamera med blitz, polaroid og efterbilleder; "hånd … denne vej" → hendes hånd tager hans royal flush, pil; "steder" → riffle, vifte og kort der springer; "blive her" → Q popper op af dækket med BLIV HER-skilt; roulette på pre-hooket; "halvdelen af mit kongerige" → K♥ rives over; "alting eller ingenting" → stablerne skubbes all-in, mønt, og krone kløvet af en kastet J♠.
- **Croupierens rive (`rakeX`):** riven kommer ind bag bunken (−760 → −260) og fejer så over på 0,72 s med eio. Den skal komme ind bagfra og have tid til at blive set. En for hurtig fejning kan man ikke læse. Jetoner skubbes kun, når `t > ti`.
- **Størrelser:** rekvisitter skal være store (flaske ×1,32, pandekager ×1,4, tukaner ×1,75, kamera ×1,22). I første udkast var de for små til en telefonskærm.
- **Tekst:** Playfair Display 900. Nøgleord har guldfolie med en glans, der løber hen over; røde ord har rød gradient med guldkant.
- **Outro:** titlen ALTING / INGENTING på filtet, og LIKE / FØLG / SKRIV som jetonskilte (plaques), der glider ind fra venstre én ad gangen og skrabes væk mod højre på det sidste "ingenting".
- **Loop:** på "ingenting" skrabes alt af bordet, kortene flyver tilbage i dækket, og kameraet har kørt én hel omgang. Sidste billede er dækket alene med buen, som er det første billede. Kort-regnen og slut-stablerne (`ENDST`) tegnes kun i zone 0's slut-vindue.
- **Lyd-loop, fejl og rettelse:** `loopaudio.py` brugte `sh = round(NB·P·sr)` som forskydning, men klippet er afrundet til hele frames og var 10,7 ms kortere, så der kom et klik i sømmen (0,30). Brug altid `sh = n` (klippets præcise længde i samples). Efter rettelsen var sømmen 0,0175.
- **AAC-polstring:** `seam.py` på den færdige mp4 viser stadig ~0,28 i lyd-sømmen, fordi AAC lægger 768 nul-samples (16 ms) til sidst ved afkodning. Det er codec-niveau og findes i alle videoerne. Tjek lyd-sømmen i wav-filen før kodning, ikke i mp4'en.
- **Ord-sync:** vokal-CTC fejlede på pre-hooket og hooket (vokalen var for bløde melismer), så linje 9–16 tages fra mix-CTC. Tjek med gentagelser 4 takter fra hinanden (fx "pige" 66,48 = 77,388 − 10,909). Lange holdte "for" (70,6–77,4 og 81,5–86,3) blev fundet med et energiprofil af vokalen.

## AF. Postkort: ægte fotos som postkort på et gammelt verdenskort ("Ukendt Kunstner – Alting/ingenting", ny stil, 2026-12-21)

Kode: `alting-ingenting-postkort/` (`kort.js` = kort og postkort-tegning, `scener.js` = kamera og scener, `index.html` = motor, tekst, CTA). Samme udsnit og ordtider som All-in (80 slag, 54,533 s, `S0 = 42,9574`).

- **Idé:** sangen er en rejse ("turen starter her", Chicago, cubaner, tukaner, "nogen steder"). Hver linje bliver et ÆGTE foto, der lander som et postkort på det rigtige sted på kortet. Brugerens note siger "brug altid ægte billeder", så fotos er hovedsagen her, ikke kun billede-i-billedet.
- **Fotos uden Openverse:** api.openverse.org gav 403 fra proxyen. Open Images (Google, CC BY 2.0) virker:
  - Metadata fra `storage.googleapis.com/openimages/v7/` (`oidv7-class-descriptions.csv`, `oidv7-val-annotations-human-imagelabels.csv`, `oidv7-test-…`) og `…/2018_04/{validation,test}/…-images-with-rotation.csv` (titel, fotograf, Flickr-URL, licens).
  - Billeder fra `https://open-images-dataset.s3.amazonaws.com/{validation|test}/{id}.jpg` (maks. 1024 px).
  - Søg på label-ID (Toucan, Pancake, Champagne, Alarm clock …) OG på stednavne i titlen (Nyhavn, Havana, Chicago, Rio). Byg kontaktark af ~40 kandidater pr. motiv og vælg med øjnene.
  - Krediter hvert foto i `assets/KREDITERING.md` (fil, titel, fotograf, Flickr-URL, CC BY 2.0).
  - **Persondata:** et ægte boardingkort havde navn og billetnummer. Slør dem (GaussianBlur 14 på boksene) før brug, og skriv det i krediteringen.
- **Kortet:** npm `world-atlas@2` + `topojson-client@3`, forarbejdet af `tools/geo-prep.js` til `data/geo.js` (923 KB):
  - Mercator, `S = 40` verdens-enheder pr. grad, koordinater gemt ×10 som heltal.
  - `land`/`bord` i 50m til hele verden; `dk`/`dkb` i 10m klippet (Sutherland–Hodgman) til boksen lon −2..26, lat 48,5..63,5; `dkland` = kun Danmark (10m) til guld-markeringen.
  - Tegnes i to pas: pas A klippet til ALT UDEN FOR Danmark-boksen (evenodd) med 50m; pas B klippet til boksen med 10m. Så er København skarp på zoom 3, uden at hele verden skal være 10m.
  - Hvert pas: kystlinje-ringe (3 forskudte streger, som gamle kort), land med et verdensforankret støjmønster (`createPattern` + `setTransform`, så det ikke "svømmer"), kyst-blæk, stiplede grænser. Dertil gradnet, rød stiplet ækvator, landenavne i Playfair kursiv, kompasrose og foldelinjer for hver 1500 enheder.
- **Kamera:** nøgler `[t, lon, lat, zoom, rot]`. Zoom interpoleres i log, med et dyk midt i lange flyvninger (`z /= 1 + dip·0,85`, `dip = sin(πu)·min(5, afstand·z/1500)`), så kameraet zoomer ud, flyver og zoomer ind. Drift i hele cyklusser over `TOTAL`, så loopet passer.
- **Placering i skærm-koordinater:** `s2w(t, sx, sy)` regner et skærmpunkt om til verdens-koordinater ved kameraet på tidspunkt t. Kort og tusch-tegninger skrives som "her på skærmen, når de lander", og ligger så fast på kortet, når kameraet flytter sig. Bredde i verden = `ws / z`.
- **Postkortet:** hvid kant 4,5 %, foto, glans, billedtekst i Special Elite. Perforeret frimærke med mini-foto og landenavn, poststempel med dobbeltring, bynavn på buen og dato, der stemples 0,08 s efter landing. Indgang fra top, venstre/højre eller "flyv"; landing med bounce og shake; skygge efter løft. Rive (to halvdele med hvid flosset kant), vende (`scaleX = cos`) til en ægte blank postkort-bagside, vippe på beatet (`wob`).
- **Tekst:** Permanent Marker på malertape, der rulles ud, og ordet skrives frem med en klippe-afsløring. Nøgleord rødt med tusch-understregning, resten navy.
- **Rute og fly:** rød stiplet bue med hvid kant mellem byerne, et fly (path) følger buen under flyvningen.
- **"Nogen steder"-montage:** kameraet zoomer helt ud (z 0,235). 8 kort på slag med hver sin rute og nål.
  - **Lektie:** kort og nåle, der er placeret ved lav zoom, er KÆMPESTORE i verdens-enheder (et kort på ~1600 enheder). Når kameraet senere er zoomet ind på København, dukker deres kanter op som store grå flader, og vinden blæser dem gennem billedet. Giv dem `until` (fade ud lige efter montagen) og lad store kort kun fade i vinden, ikke flyve.
- **Tusch-tegninger over kortene** (HER-cirkel, pil "DENNE VEJ!", HEY-bobler): giv dem en slut-tid, så de ikke ligger oven på de næste kort. Danmarks guld-markering tegnes i et `under`-pas, under kortene.
- **Blitz:** hændelser `[t, styrke, x, decay]`. Korte blitz med decay 9, "blænder" med 2,4 og decay 4,2, plus lyspletter bagefter.
- **Outro:** en ægte blank postkort-bagside glider op nederst med et rundt stempel "ALTING · INGENTING" og LIKE / FØLG / SKRIV skrevet med tusch, én række ad gangen.
- **Loop:** på det sidste "ingenting" blæser vinden alle kort, nåle og tegninger af (små kort flyver, store fader), ruten trækkes tilbage, og kameraet lander på København i startindstillingen. Sidste frame er det tomme kort, som er første frame. Lyd: `klip_loop.wav` fra All-in.

## AG. Løsesum: udklippede fotos på en skæremåtte og løsesums-tekst ("Ukendt Kunstner – Spor 6", ny stil, 2026-12-21)

Kode: `spor-6/` (`index.html` = motor: måtte, sprites, items, tekst, CTA; `scener.js` = tidslinje og props; `tools/udklip.py` = udklip; `assets/cut/` = 26 udklip + `meta.json`/`meta.js`). 96 slag (BEAT 0,566), 54,333 s, loop-lyd `klip_loop.wav`.

- **Idé:** en grøn skæremåtte (1 cm-gitter, mm-streger, 45°/60°-linjer, knivridser) set ovenfra. Hver linje er et ÆGTE foto (Open Images, CC BY 2.0), klippet UD med hvid sakse-kant, der lander på måtten med skygge. Teksten er en løsesumsbesked: hvert nøgleord er bogstaver klippet ud af blade i forskellige skrifter og farver.
- **Udklip:** se `billeder-og-brands.md` §1b. Sprites får to forberedte lag: sløret skygge (`SHD`) og en papir-bagside (`BCK`) til flip. Skyggen flyttes `7 + 34·lift` px, så et løftet udklip svæver.
- **Items:** `I({im|draw, x, y, w, rot, t0, inn, t1, out, kf, mot, fx, z})`. Indgange `drop, l, r, up, down, pop, stab, flip`; udgange `l, r, u, d, blow, fade`. Nøglerammer `kf: [[t, x, y, w, rot]]` med eio. Landinger giver hop + shake (`sh`).
- **Løsesums-tekst:** `makeChip` måler glyffen (`measureText` bounding box) og klipper en skæv polygon rundt om. Nøgleord/røde ord får ét chip pr. bogstav (15 skrifter, 8 papirfarver); små ord får ét chip i halv størrelse. Bogstaver lander forskudt (`min(0,024, 0,16/len)` s), og hele linjen blæser væk 0,24 s før næste linje.
- **Tusch-doodles:** røde markerstreger skrives frem (`markerPath` med u = 0..1): cirkler, pile, hjerter, "HER!", djævlehorn, spiral. De ligger OVEN PÅ fotoene og giver bevægelse mellem landingerne.
- **Danske sedler:** tegnet i kode (`buildNotes`: 1000/500/200 med bro, foliestribe, guilloche), regner ned i `RAIN`-vinduer (n ≈ 17, hurtigt, 190–260 px). Tæt regn dækker scenen; hold den kort og sparsom.
- **Props tegnet i stilen:** tavle med kridt, korssting-broderi ("VERDENS BEDSTE BARNEBARN" med rød overstregning), papkasse i 2,5D med tape og fragtlabel, bardisk med tre streger og en rullet seddel, bog, EFTERLYST-plakat med dusør i løsesumsbogstaver.
- **Lektier fra kritik-loopet:**
  - Læg en verdens-transform på hele scenen (`translate(540,1190) scale(1.1) translate(-540,-1300)`), så udklippene fylder midten og ikke ligger lavt.
  - Hold breden ≤ 900 verdens-px (× 1,1 = 990 på skærmen), ellers skæres de ved kanten (bardisk, tavle).
  - En plakat med egen overskrift må ikke ligge op mod 3 rækker løsesums-tekst: flyt den ned, til der er luft.
  - Våben og skiver må ikke dække plakatens vigtigste tekst (DUSØR-beløbet).
- **Loop:** intro = en bladside ("Nyfødt", SIDE 6) med babyfotoet; saksen klipper langs babyens kontur, og bladsiden falder væk med hullet. Outro: en ny, hel bladside glider ind og saksen glider tilbage til startpositionen, så sidste frame = første frame. Lyd crossfades ind i lyden før klippets start. **Når klippet starter ved sangens begyndelse (S0 = 0)**, findes der ingen lyd før starten: overblænd halens sidste 12 ms mod det TIDSVENDTE hoved (`y[m:0:-1]`), så sidste sample er y[1] og næste er y[0]. Overblænding mod `y[:m]` ender på y[m−1] og giver et klik (fundet og rettet på Spor 6, `spor-6/timing-tools/loopaudio.py`).

## AH. Pitch-deck: hele videoen er en investorpræsentation ("Gilli – Ung Entreprenør", ny stil, 2026-12-21)

Kode: `ung-entreprenoer/` (`index.html` = motor: dias-lærred, 3D-overgange, overskrift, scene, finish; `slides.js` = de 15 dias; `tools/udklip.py` = udklip; `assets/cut/` = 11 udklip; `assets/penge/` = brugerens sedler og mønter). 112 slag à 0,5 s (120 BPM), 56,0 s, S0 = 61,52 s i mp3'en.

- **Idé:** "ung entreprenør" taget bogstaveligt. Hver tekstlinje er overskriften på et dias i et investor-deck, og diasets indhold viser linjen bogstaveligt som forretnings-grafik: regnskab, omsætning (DIG = DEM), vækst-søjler med "IKK' NOGET"-stempler, formler (penge + klog = dum), roadmap, risikoanalyse, lager (magasinet fyldes), exit (jet + boardingkort), trusler (BMW X6 + maskerede personer), likviditet (magasin 15 → 0), mål (6-cifret tæller), tempo (speedometer), næste skridt (tjekliste = CTA).
- **Dias som lærred:** hvert dias tegnes hver frame i sit eget lærred (940 × 1360, `renderSlide`), med etiket ("02 — REGNSKAB"), sidefod og sidetal. Indholdet får et langsomt push-in (1 → 1,035 over diasets levetid), men overskriften gør ikke.
- **3D-overgange uden WebGL:** diaset tegnes som lodrette (110) eller vandrette (140) strimler med perspektiv `F/(F+Z)`, F = 2600.
  - Terning: `X = x·cos θ − d·sin θ`, `Z = d − d·cos θ − x·sin θ` med d = bredde/2; det indkommende dias bruger θ − 90°. Tegn den fjerneste flade først. Skygge pr. flade lægges på dias-lærredet med `source-atop`, ikke på scenen.
  - Vend: `Y = y·cos a`, `Z = ±y·sin a`, først det gamle dias 0 → 90°, så det nye 90 → 0°.
  - Skub og magic-move-zoom er flade (skala + alfa).
  - Brug den eased værdi e (ikke u) i alle skala-dyk (`1 − 0,1·sin(π·e)`): med u snapper diaset den sidste procent på plads, og loop-sømmen springer (11 → 4,3 i sømmåling).
- **Overskrift:** Inter 800, −2 % tracking, auto-størrelse 100 → 76 px (derefter ombrydning). Hele linjen står som svag forhåndsvisning (alfa 0,13), og ordene bliver mørke på ordtiden: løft 22 px, nøgleord slammes 1,25 → 1 og får en highlighter, der fejer frem (grøn; rød for !-ord). Den forrige linje på samme dias glider op og ud. Forhåndsvisningen gør, at frame 0 aldrig er tom.
- **Udklip i deck-stil:** ren alfa uden hvid kant (`border=0` i `udklip.py`) og en blød, sløret skygge under (`SHD`). Mørk tone på et udklip (fx bil nr. 2) skal laves på en kopi af udklippet (`darkImg`), ikke med `source-atop` på scenen, ellers får man en grå firkant.
- **Personer med våben** tegnes som flade, anonyme, maskerede ikoner med hvid kant (`persona(s,{mask,gun,aim})`); uden kanten forsvinder den mørke arm mod bilens dæk. Skud rammer bilen (huller, sporlys), aldrig mennesker. Rapperen vises kun som et navn på et ikon.
- **Penge:** brugerens sedler regner inde i diaset (klippet til dias-formen) med `scaleY = |cos|` som 3D-flip, stables i bunker (`scaleY 0,42` = liggende), og mønter springer ud med tyngdekraft og `scaleX = |cos|` som spin.
- **Glas der ikke kan klippes:** en klar glaspære kan ISNet ikke skille fra baggrunden (kun glødetråden blev tilbage). Vælg en pære på sort baggrund, eller tegn den.
- **Loop:** sidste overgang (55,56–56,0 s) er en terning fra dias 15 til forsiden, der tegnes med `t − TOTAL` (= frame 0-tilstand). Grafens linje starter allerede ved −1,6 s, så den vokser under den sidste overgang og fortsætter i frame 0. Bokeh og kamera-drift er periodiske over TOTAL. Lyd: halens sidste 12 ms overblændes ind i `y[S0−m:S0]`; springet ved sømmen er da præcis sangens eget sample-skridt (0,22 her, fordi der ligger et bas-slag på S0).

## AI. Dugget rude: alt tegnes med en finger i duggen på en bilrude om natten ("Icekiid – Cypher", ny stil, 2026-12-21)

Kode: `icekiid-cypher/` (`index.html` = motor: udsigt, dug, maske, tekst, CTA, finish; `scenes.js` = de 21 fingertegninger; `timing-tools/` = ctc-ordtider, `mk.py`, `loopaudio.py`). 168 dobbelt-slag à 186 BPM (= 21 takter à 93 BPM), 54,2 s, S0 = 0. Medie: tegnet + glød (ingen fotos, undtagen brugerens 1000-krone og 2-krone bag glasset).

- **Idé:** inde i en bil om natten er ruden dugget til. Fingeren skriver hver linje i duggen og tegner linjen bogstaveligt ved siden af (Pinocchio med næse der vokser, Cocio-flaske med vinger, knytnæve-aftryk på "en to for en højre", tandmonster med kniv og gaffel på "kannibaler", sampler-pads der trykkes på beatet). Det klare glas viser byens lys bagved, så stregerne er mørke med farvede lysprikker i.
- **Tre lag pr. frame:**
  1. *Udsigt* (`OUT`): mørk navy gradient, bokeh-sprites (blød skive med lys kant) i parallakse 0,3 til kameraet, store gadelys-glød, forbipasserende billygter (`SWEEP`), regndråber på ydersiden (mønster i glas-koordinater) og ting, der står udenfor (seddel, mønt, drengene).
  2. *Dug* = udsigten skaleret ned til 270 × 480, `blur(8px)` (≈ 32 px i fuld størrelse) og strakt op igen + dis (lav-frekvent støj, blå-grå, alfa ≈ 0,5, tættere mod kanterne) + et fliset mønster af bittesmå dråber (lys prik + mørk skygge). Dis og dråber følger glasset (kamera-transform).
  3. *Maske* (`MK`): alt, fingeren har tørret af, tegnes sort i et maske-lærred; udsigten klippes med `destination-in` og lægges oven på duggen. En hvid, sløret kopi af masken (alfa 0,38) under det klare giver kanten af større dråber rundt om hver streg.
- **Fingerstreg** `S(t,t0,t1,punkter,{w,drip,end})`: tegnes efter længde (eio), bredde ≈ 22 px; streger ≥ 16 px får 1–4 dryp, der løber ned med `L·(1−e^(−1,4·t))` og en dråbe for enden. Alt dugger til igen (alfa 1 → 0 på 0,24 s), når scenens tid er slut: time-lapse af, at duggen kommer tilbage.
- **Aftryk:** håndflade (håndfladen + 4 hele fingre + tommel, led og linjer skåret ud med `destination-out`), knytnæve (4 knoer + 4 fingerled), læber (to buer med lodrette rynker). De "trykkes" på med 1,06 → 1 på 0,08 s og et drop-shake.
- **Flipbog i duggen:** noget, der bevæger sig (vinger, stopurets viser, dansere, publikum, flammer, kvasten på studenterhuen), tegnes på ny hvert dobbelt-slag, og den forrige tegning dugger væk på 0,12 s (`flip`). Det giver stop-motion uden at flytte stregerne.
- **Tekst skrevet i duggen:** Indie Flower 108 px (nøgleord 1,2×), `strokeText` med linjebredde 0,1·størrelse oven i `fillText`, så bogstaverne får fingerens runde bredde. Ordene afsløres venstre → højre på ordtiden. Teksten ligger i skærm-koordinater (ikke på glasset), så den står stille, når kameraet glider langs ruden. Røde ord: et rødt, elliptisk lys UDENFOR lige bag ordet, så bogstaverne lyser røde og duggen omkring gløder. Fjern røde bokeh fra tekst-zonen, ellers bliver tilfældige ord røde.
- **Ting bag glasset:** seddel/mønt tegnes i glas-koordinater (de sidder på ydersiden af ruden og er skarpe), og fingeren tørrer et felt af med en zigzag-streg (bredde 118–152) eller en spiral. Drengene udenfor tegnes i et eget lærred og sløres 16 → 2 px (fokus trækkes ud gennem ruden); refleksstriberne lyser op, når billygten passerer (`exp(−((sx−x)/190)²)`).
- **Varme:** "varme" = bilens blæser tørrer ruden nedefra med en bølget front (tre lag med alfa 1 / 0,55 / 0,25) og orange lys udenfor.
- **Kamera:** drift og bob er periodiske over TOTAL; "tag det videre" = kameraet glider 2 × 700 px langs ruden, mens en pil tegnes med (spidsen følger kameraet). Scenerne efter er tegnet i gamle koordinater og får kameraet forskudt 1400 px.
- **Loop:** alle tegninger, teksten og CTA dugger til ved 53,72–54,0, og kameraet svinger 1400 px tilbage (eio) til startpositionen præcis ved TOTAL. Sidste frame er den blanke rude = frame 0 (første ord "Er" skrives fra 0,07 s). Lyd: S0 = 0, så halens sidste 12 ms overblændes mod de første samples tidsvendt (`y[m:0:−1]`).
- **Fejl at undgå:** et hvidt "pust" (tæt dug over hele skærmen) for at skjule et kamera-hop lignede en fejl-frame; brug et sving tilbage i stedet. Bokeh skal sløres meget (≥ 30 px), ellers ligner det et bokeh-foto med grå hinde i stedet for dug.

## AJ. Modellervoks: claymation i stop-motion ("Icekiid – Cypher", ny stil, 2026-12-21)

Kode: `icekiid-cypher-ler/` (`index.html` = motor: lag, ler-pas, tekstur, scene, tekst, CTA, finish; `scenes.js` = de 21 ler-scener + figur-hjælperen `fig()`). Timing og loop-lyd er de samme som §AI (S0 = 0, 54,2 s, 168 dobbelt-slag). Medie: "3D-agtigt" ler tegnet i canvas, ingen fotos; pengene er tegnede ler-bundter (1000 kr, rødlige, aldrig printbare).

- **Lag:** tre lærreder i fuld størrelse: `LM` (hovedting), `LT` (detaljer og ting foran: øjne, munde, kasketter, arme, hænder, labels) og `LX` (tekst + CTA). Hvert lag får sit eget ler-pas og sin egen slagskygge, så detaljer, der ligger oven på en ting, får deres egen kant. Kontaktskygger på bordet (`csh`) og glød (`glow`) gemmes i lister med scenens kamera.
- **Ler-pas (`clay`)**, kørt i halv opløsning: lagets alfa kopieres ned. Så kommer fire pas, hvor en farve fylder hele lærredet, og den slørede, forskudte alfa skæres væk med `destination-out`. Resultatet lægges på laget med `source-atop`:
  1. *Mørk kant* nederst til højre: maske forskudt (−d, −d), blur b, alfa 0,5.
  2. *Volumen*: samme med 2,8·d og 2,6·b, alfa 0,3. Uden den bliver midten flad.
  3. *Lys kant* øverst til venstre: varm hvid, (+d, +d), alfa 0,3. Ved 0,44 bliver farverne mælkede.
  4. *Glans*: (+0,45·d), blur 0,3·b, alfa 0,2.
  - Hovedlag: b = 20, d = 7. Detaljer: b = 9, d = 4. Tekst: b = 8, d = 3,6.
  - *Slagskygge*: den samme halv-alfa, slørret og farvet mørk, forskudt (16, 13) med alfa 0,42.
- **Tekstur:** ét 320 × 320 fliseligt mønster med bløde pletter, fingeraftryk (koncentriske ellipse-buer, mørk + lys forskudt 1 px), værktøjsridser og prikker. Det fyldes oven på hver flade med `fill(path)` i figurens egen transform, så aftrykkene følger figuren (canvas-mønstre følger den aktuelle transform).
- **Stop-motion:** hele scenen (kamera, tekst, figurer) bruger `tq = floor(t·15)/15`. Kun kornet skifter hver frame. *Boil*: hver `put(id,…)` får en lille tilfældig flytning (±1,1 px, ±0,006 rad, ±0,6 % skala), der skifter hvert dobbelt-billede. Lysflimmer: ±1,7 % lysstyrke pr. billede.
- **Bevægelse:** `pop` (dæmpet fjeder med squash-stretch), `mash` (bliver trykket flad: sy → 0, sx → 1,32 på 0,16 s), `drop` (falder fra h og lander med squash). Hver scene er "ny klump popper op – gammel bliver mast". Kontaktskyggen hører til den næste `put` og krymper og forsvinder med tingen. Ellers bliver der mørke pletter liggende på bordet efter masningen.
- **Scenen:** petrol væg med hævede ler-prikker (periode 175 px vandret, 150 lodret) og et okker bord fra y = 1338. Den bygges én gang i et stort lærred, får ler-pas og en blur på 1,3 px (dybdeskarphed) og tegnes med kamera-transformen. Kameraet står på z = 1,16 og centrerer y = 1085. Ting står på GND = 1580 (tæt på kameraet, så de bliver store, og bordet foran dem bliver mindre). Lyset er en varm spot oppe til venstre ('lighter') og en vignet.
- **Figurer (`fig`)** i ler: sko, ben, krop i rundet rektangel, hoved, ører; arme som ruller (bezier med albue) med hånd-kugle på detaljelaget; øjne (hvid kugle + pupil + glimt), munde (smil/o/åben/flad/grin), kasket med skærm til siden, hue, hætte, refleksstriber, kæde, solbriller, briller og hår som funktion.
- **Tekst:** Fredoka 700, store bogstaver, 104 px (90 ved ≥ 4 rækker), nøgleord 1,16× gule, røde ord røde. "Tykkelse" er en mørkere kopi 0,5–1·th lavere, og strokeText med 0,085·størrelse giver runde ruller. Ordene popper på ordtiden (x-overskud højst 3 %, ellers rammer de nabo-ordet), og linjen bliver mast flad ved slutningen. Afstanden mellem ordene er 0,34·størrelse.
- **"Tag det videre":** kameraet glider 2 × 700 px. Væggens prikker gentager sig hver 175 px, så kameraet bliver stående derovre. Scener med a ≥ 20,2 tegnes med kameraet forskudt 1400 px. Der er intet sving tilbage, og loopet virker alligevel.
- **Loop:** frame 0 er den tomme scene med en lille lerklump (P.tan) midt på bordet. Klumpen vokser til hovedet på "Er du dum". Til sidst bliver alt mast (53,72–53,95), og klumpen popper op igen (låst til skala 1 fra 54,0). Sidste frame er frame 0 bortset fra boil.
- **Fejl at undgå:** `-x**2` uden parentes er en syntaksfejl. En scene, der starter lige før kamera-forskydningen (a = 20,4 mod grænsen 20,5), blev tegnet uden for billedet. Ting, der står på y = 1462 med z = 1, efterlod et tomt bord i den nederste tredjedel: ryk dem frem og zoom en anelse.

## AK. Neonlys-film: fotorealistisk 3D-kortfilm i duotone ("Ukendt Kunstner – Langt væk", ny stil, 2026-12-22)

**Brug den ikke som standard.** Brugeren skrev bagefter: ikke 3D hele tiden. Stilen trækkes tilfældigt, og 3D er kun én af mulighederne (2026-12-23). Stilen lå også for tæt på "Neongaden" (Noah Carter – winwin, 2026-12-17).

Kode: `langt-vaek/` (`figurer/` = MakeHuman → GLB, `3d/` = Blender-verdenen, `lyd/` = loop og ordtider, `flammer/` = ild-simulation). Medie: rigtig path-traced 3D (Blender som Python-modul, `pip install bpy`, CPU). Længde 54,5 s = 68 slag ved 74,86 BPM.

**Pipeline:** `scene.py` renderer EXR (farve + dybde, 540×960, 5 samples + OIDN) → `comp.py` (15→30 fps med optisk flow, bevægelsesuskarphed, partikler, 1080×1920) → `post.py` (dis fra dybden, bloom, halation, duotone) → `tekst.js` (canvas: tekst, øjenlåg, outro, vandmærke, korn) → ffmpeg.

- **Verden:** `world.py` bygger 5 husvarianter à 13 m med rigtige vinduesfordybninger, sprosser, gesims og kviste som én mesh hver og gentager dem som instanser. Tændte vinduer styres af en face-attribut × en view-layer-egenskab, så hele gadens lys kan dæmpes med ét tal.
- **Alt er en funktion af t:** `action.py` har `K` (kameranøgler: tid, sted, mål, brændvidde, rul, blænde, PCHIP) og `state(t)` (figurer, lys, ild, rekvisitter). Så kan ethvert billede renderes for sig, i tilfældig rækkefølge og af flere processer.
- **Emission pr. objekt:** ét materiale læser objektets egen egenskab `I` (`ShaderNodeAttribute`, OBJECT). Skilte, lygter, flammer og fotoets toning styres sådan uden nye materialer.
- **Lygteglas:** glasset skal være emission + gennemsigtigt for skygge-stråler. Ellers spærrer det for lyset, og den, der står under lygten, er sort.
- **Vandpytter:** roughness .015 og IOR 3,6 i pytten. Med vandets rigtige IOR er spejlbilledet for svagt til at kunne ses på en mobil. Area-lys skal have `visible_glossy=False`, ellers ses de som hvide felter i asfalten.
- **Hænder om et foto:** hold fra neden, tommelfingre foran (`hold.py`: to-leds-IK til håndled, faste retninger for fingrene i fotoets plan, twist −0,8). Fingre bag fotoet stikker let igennem.
- **Usynlig stol:** `visible_camera=False`. Skyggen og spejlbilledet bliver, stolen er væk. Den dukker op på "sad i".
- **Duotone pr. afsnit:** ramper med 5 stop i `post.py`, 86 % duotone + 14 % rigtig farve. Fotoet fra 1988 har næsten rigtige farver (22 %), så fortiden er den eneste tid med farver.
- **Dis fra dybden** samler lys fra scenen (stor bloom ganget ind i disen). Himlen skal have mindre dis end husene, ellers bliver den flad. Skyer = støj i verdens-shaderen.
- **Partikler i 3D:** en boks om kameraet med modulo, projiceret med det rigtige kamera og dybdetestet. Læg dem i det lineære billede FØR duotone og bloom, så hører de til i scenen.
- **Fart:** ca. 5,5 s pr. billede på 4 kerner, 1–2 timer i alt. Render 15 fps, og 30 fps kun hvor kameraet er hurtigt. Render i spring (hver 16., så 8., 4., 2.), så hele filmen kan ses efter 10 minutter. Lav først en prøve i 30 % størrelse med 2 samples: den fanger kollisioner og tomme billeder.
- **Tekst der gør ordet:** BRÆNDER/FLAMMER med ild-sprites på bogstaverne, ASKEREGNEN går i fliser som aske, SANDHEDEN findes af en lyskegle, FALDE NED falder bogstav for bogstav, DELTID/HALVTID/FULDTID er fyldt ¼/½/helt, VANVID snurrer, OVERFLADISK spejles, DEN STOL er kun en skygge, SOVE lukker øjenlåg, LANGT VÆK flyver ind i gaden og BLIVER til neonskiltet (skiltets plads projiceres med kameraet og gemmes i `titel.json`).
- **Loop:** slutbilledet er de samme hænder og det samme foto som frame 0, bare 80 m længere nede ad gaden. Kameraet ender på nøjagtig samme relative plads, og de sidste 10 billeder toner over i den samme pose ved y = 0 (`pre`-renderen). Lyden: de sidste 1,5 s er den stille optakt lige før hook-droppet, så sømmen er et åndedrag og ikke et klip.
- **Fejl at undgå:** kamera ved y < 0,08 sad inde i heltens hoved. Neonskilt ved billedkanten blev til "nlys". Tekst over et ansigt på fotoet: sænk kameraets mål, så ansigterne ligger under tekstzonen. Slukkede titelbogstaver hang sorte foran branden: skjul dem, når de slukker.
- **Skygge bag teksten i afsnittets farve:** et sort slør oven på ild bliver gråt. Brug `multiply` med en lys tone af afsnittets farve (`skyg(t)` i `tekst.js`), også til vignetten.
- **Flamme-sprites** farves om til filmens egen ild-rampe (`flammer/ramp.py`). De rå sprites var gule og lilla og lignede et klistermærke.
- **Dis på kanter:** regn disen ud i dybdens egen opløsning og skalér disen op, ikke dybden. Ellers går dybden gennem 100–600 m mellem hus og himmel, og der kommer en lys streg langs alle tage.
- **Bevægelsesuskarphed i hurtige ryk:** optisk flow gætter forkert på gentagne mønstre (tre linjer "rim med had" blev til rod). Hvor verden står stille, regnes flowet ud af kamera + dybde (`camflow` i `comp.py`), og de ulige billeder skal renderes rigtigt.
- **Sig tiden rigtigt:** mål s/billede, efter at 20 billeder er færdige, og læg samling og tjek oveni (2 timer i alt her, ikke 1½). Render de lige billeder først, saml en hel video, og send den. Kør de sidste ulige billeder bagefter.

## AL. Vaskekælderen: ægte ting i ét ægte rum ("Dangho, Doller – Vender i Morgen", ny idé, 2026-12-23)

**Idéen:** hele sangen foregår i en vaskekælder om natten. Tromlen er *verden* (jordkloden drejer inde i vaskemaskinen), displayet tæller ned til *i morgen*, og når tromlen vender på omkvædet, skifter rummet fra kold nat til varm morgensol. Alt ligner fotos, men intet er klippet ind.

Kode: `vender-i-morgen/kode/`. Kilde i lodtrækningen: `ting`. Længde 55,23 s = 1657 billeder.

**Teknikken: plader pr. lysgruppe (hurtig og meget genbrugelig).** Det er ikke en 3D-film. Hver indstilling er ét stillbillede, der renderes én gang i Blender og derefter filmes i 2D:

1. `plader.py <navn> 12 1.0` renderer opstillingen én gang **pr. lysgruppe i hvidt lys** (R loftsrør, S sol, M tromleskær, V kældervindue, N nabomaskiner, D display). 1–2 minutter pr. gruppe på 4 kerner.
2. `film.py`/`scener*.py` lægger grupperne sammen med **valgfri farve og styrke pr. billede**. Nat, morgen, politiblink, rødt tromleskær og blink i takt koster derfor ingen ny render.
3. Fladernes hjørner projiceres med kameraet og gemmes i `<navn>.json`. Tekst tegnes i Skia og lægges på med homografi (`paa()`): display, mobil, dørskilte, vaskemærke, kasse. Mode `blaek` ganger med lyset, så trykket følger skygger. Mode `lys` lyser selv.
4. Stof får et UV-pas og et nummer pr. trøje (`uvpas`). Så kan `farv()` give hver trøje sin farve og `tryk()` lægge tal og bogstaver på, som følger folderne.
5. Kameraet er 2D (zoom, panorering, rul, rystelse på slaget) på plader, der er større end skærmen. Uroen må aldrig stå stille.
6. Render: ca. 0,8 s pr. billede pr. proces, 4 processer ad gangen, så hele filmen tager 6–7 minutter. Alle rettelser i tekst, lys og klip kan altså ses med det samme.

**Scener og ord-hændelser:**

| Linje | Ting | Hændelse på ordet |
|---|---|---|
| Helt ung, jagter store drømme | rød nummer 10-trøje på snoren | DRØMME trykkes bogstav for bogstav på ryggen |
| Skulder tung, siden barndom | mørk voksentrøje på bøjle | snoren giver efter på TUNG, og kameraet kører tilbage til barnetrøjen |
| Hvor vi ikke vidste, hvad vi skulle lave | programvælgeren (SKOLE, JOB, BOLD …) | knappen hopper til et nyt program på hvert ord, displayet spørger "BOLD?" |
| Endte for tit ude i ballade | maskinen | politiblink i rummet, displayet viser FEJL 112 |
| Vil gerne være nu | mobil på maskinen | "47 nye beskeder" fra folk, der pludselig altid har troet på dig |
| Startede uden et navn | vaskemærket | feltet NAVN er tomt, og stregen blinker |
| For meget på gaden | trøjen | dækspor hen over ryggen |
| Tager den med i graven | set inde fra tromlen | lågen lukker, og GRAVEN slukker |
| Verden vender i morgen | jordkloden i tromlen | dag og nat drejer hen over kloden; en hel væg af maskiner staver I MORGEN |
| Græd de sidste tårer | lågen er et øje, kloden er iris | øjenlåg åbner, og tårerne løber ned ad glasset |
| Inden verden vender sig om | ordene sidder på lågens ring | ringen drejer hvert ord op, og billedet vender 180° på OM |
| Inden verden vender sig om (anden gang) | displayet | står på 23:59 og holder vejret; på droppet vender tromlen fire gange, og hvert hop gør rummet varmere, til det er morgen |
| Imoooorgen | displayet | O'erne løber ind et for et, drejeknappen lander på I MORGEN |
| Så det klart man kom ind | elevatordøre, dørtelefon, gruppechat, holdet i modlys | en ny ting hver gang linjen gentages |
| En ny stil | trøjer på stang, vaskepulver "NY STIL" | trøjen skifter tryk på hvert ord |
| Med holdet, det stabilt | seks trøjer på snore, vaterpas, foldet stak | trøjerne kommer op en ad gangen; boblen lægger sig i midten på STABILT |
| LIKE / FØLG / SKRIV | vaskemærket | rækkerne trykkes på mærket i takt |

**Byggeklodser, der kan genbruges i andre idéer:**
- `kerne.jord()`: jordklode med dag, nat, bylys, skyer og blank sol i en cirkel, hurtig (numba).
- `film.trommel()`: tromme med vand, skum, dråber på glasset, tøj (simuleret) og klode.
- `film.skumwipe()`: overgang, hvor rigtigt sæbeskum vælter op og synker igen.
- `film.vaadt()`: gør en maske til vand med brydning og glans.
- `film.zblur()` / `kerne.rotblur()`: zoom- og drejeslør i to omgange med helt jævne prøver.
- `tekst.display()`: LED-prikdisplay med glød. `tekst.Blok()`: lille linje + kæmpe nøgleord, hvor det kommende ord står svagt.
- `toej.troeje()`: syet trøje med stofsimulering (klemmer eller bøjle). `tumlesim.py`: tøj i en tromle, der kører.
- `doer.py`: døre, der åbner, og figurer, der går ind i modlys.
- `samlet.py ark`: kontaktark af hele filmen på et minut. `klip.py`: nabobilleder ved hvert klip. `sek.py`: enkelte tider i ønsket størrelse.

**Regler for stilen:** AgX-tone, ét orange (1,00 / 0,355 / 0,115) og creme som eneste stærke farver, nat = grøn-blå, morgen = varm sand. Anton til tekst. Aldrig hvidt lys uden en kilde i billedet.

## AN. Alt er kort: samlekort på sort is ("Benny Jamz – Kold Sport", ny idé, 2026-12-23)

Kode: `kold-sport/kode/`. Ingen 3D-program, ingen AI-billeder: tegnede kort (skia) og rapperens egne covers som sort-hvide udklip, lagt på is og fotograferet oppefra.

**Idéen i én sætning:** kold sport = ishockey, ishockey = samlekort, så alt i sangen er et *kort*, der smækkes ned i isen på slaget. Benny er "1/1"-kortet i cracked ice-folie, og de andre er grå, almindelige kort uden ansigt.

**Hvorfor den virker:** ordet *kort* er 20 forskellige ting på dansk. Led efter den slags ord i titlen eller teksten først; så skriver scenerne sig selv, og hver linje får sin egen vittighed uden at forlade verdenen.

| Linje | Kort | Hændelse på ordet |
|---|---|---|
| Nej de ka' ikk' stop' os | pakken med samlekort | pakken rives op; en klods lægges foran og ryger væk |
| De' ikk' som os … bli' det | 3×3 grå spillerkort | kopier med tegnede solbriller; ét 1/1-kort falder i midten |
| Op som helikopter | kvartetkort (4C) | rotoren drejer og letter fra kortet |
| Tomsnak om musikken | taletidskort | bobler vælter ud, noder på MUSIKKEN |
| Kontrol / sidder comfort | klippekort | der klippes på slaget |
| Ja jeg ka' godt se … ikk' ka' li' det | synskort | linjerne står i rækker som hos optikeren, uskarpt → skarpt på SE, tommel ned-klistermærke |
| Holdsport / kold sport | holdkort | HOLDSPORT fryser til KOLD SPORT, bogstav for bogstav |
| Topform / egen liga | skjoldkort med tal, bagsiden er ligatabellen | tallet tæller op til 99; kun ét hold i ligaen |
| De kan ikk' stop' os nu | brætspil med PRØV LYKKEN | bilen kører forbi FÆNGSEL uden at stoppe; "De kan ikke stoppe os" |
| Ka' ikk' stop' ×3 | STOP-kort | rives, skæres, splintres (tre forskellige måder) |
| Selvom at de ønsk' de ku' | ønskekort med musik | stjerneskud; kortet åbnes, og højttaleren spiller "ah ah ah ah" |
| (gentagelsen) | 400 dominokort | væggen vælter og bliver til Bennys portræt; den vender til et nyt portræt tre gange |
| Selvom at de ønsk' de ku' (2) | korthus af grå kort | bygges på hvert ord og skæres over af 1/1-kortet på YEAH |
| Rart at sid' forrest | flykabine set oppefra | kameraet kører fra sæde 23 til 1A, kortet lander i sædet |
| First class | boardingkort | CPH → TOP, tuschring om FIRST, stubben rives af |
| Ikk' varm', de fryser | vejrkort over Danmark | sol → sne, 24° → −30°, frosten gror ind over kortet |
| Hvorfor så køb' shorts | betalingskort og terminal | "ER DU SIKKER?" → GODKENDT; shorts med istapper lander |
| Fuck hva' de ønsk' for os | postkort "Vi ønsker dig alt det dårligste" | rives i to og i fire |
| Hop' ligesom frøsport | frø-kort | frøen hopper fra kort til kort, kameraet kører med |
| Fler' skejs | hævekort | automaten skyder fantasisedler ud |
| Ikk' tackle, rødt kort | taktikkort | X'erne tackler og ryger væk; dommeren viser rødt, og kortet fylder skærmen |
| Panser' i grøn Ford | kvartetkort (2B) | bilen kører ind over kortets kant på IND, bremser på FORD |
| Min bror køre fra jer | bladrebog af 16 kort | bilen bliver mindre side for side (14 tidspunkter pr. billede, og de vendte sider bliver liggende, ellers flimrer det); blitz → fartkontrol-foto på JER |
| Grænser, Hamborg, Hannover | landkort | foldes ud; bommen vælter på slaget; motorvejsskiltet, som teksten står på, skiftes på hver by |
| LIKE / FØLG / SKRIV | hjerter es, medlemskort, postkort | lander på tre slag |
| (loop) | pakken | alt suges ned i pakken, som lukker sig → billede 0 |

**Byggeklodser, der kan genbruges i andre idéer** (`kold-sport/kode/`):
- `kort.py`: `kort(tegn, b, h, radius, …)` gør en tegning til et rigtigt trykt kort (papirkant, slid, glans, folie). `laeg(I, kam, kort, Pose, højde, …)` lægger det i scenen med kontaktskygge, bøjning, bevægelsesslør og folie, der skifter farve med vinklen. `riv()` river et vilkårligt kort i to langs en linje. `knus()` splintrer det.
- `fl.py`: `smaek()` = et kort falder og lander præcist på ordet (0,20 s fald, hop på 1,8 cm, isstøv). `paa()` tegner noget fast oven på et liggende kort. 13 overgange, fx `ov_fold` (landkort foldes ud), `ov_strim` (makulator), `ov_blad` (bladring), `ov_riv`, `ov_ring`.
- `ism.py`: sort is med ridser, luftbobler, sne og spejling. Kan bruges som bund til alt set oppefra.
- `scB.py: v11`: dominobølge, der danner et billede af et vilkårligt foto (`mosaikbillede`).
- `scC.py: v23`: rute på rigtigt landkort (Natural Earth) med bil, skilte og grænsebom.
- `film.py`: tabellen `OV` styrer scener og overgange, `txt.py: TX` al tekst. Et ord flyttes ved at rette ét tal.

**Regler for stilen:** sort, hvid, isblå og kongeblå. Kun tre ting må have en anden farve: rødt kort, hjertet og den grønne Ford. Skrift: Sofia Sans Extra Condensed til tekst, samme skrift på kortene. Hvid tekst må ikke ligge på hvide kort; brug et mørkt felt, der hører til scenen (motorvejsskiltet, kortbagsiden).

**Ægte personer:** kun fotos udgivet under kunstnerens eget navn, som tryk på et kort, ikke sat ind i en virkelig situation. Tegnede genstande (boardingkort, sedler, vejrkort) er tydelige fantasikort med fantasinavne (BOC AIR, BOC BANK).

## AO. Andedammen: lysmaling over en å om natten, og chatten er badeænder ("Sondergaard – Chat Freestyle", ny idé, 2026-12-23)

Kode: `chat-freestyle/kode/`. Ét ægte 360°-foto af en skov, en ægte badeand som udklip fra 96 vinkler, og alt andet er lys, der tegnes i lang lukketid. Ingen AI-billeder, og scenen er ikke bygget i 3D.

**Idéen i én sætning:** et *stream* er en strøm, og en and siger *rap*, så chatten er badeænder i en å om natten, og alt, streameren rapper om, bliver malet med lys over vandet.

**Hvorfor den virker:** to ord i sangen betyder noget andet i forvejen (*stream*, *rap*), og "på **anden** dag" er en gave. Helten er den samme and med LED-headset i alle scener, så de 35 scener hænger sammen, selv om hver linje har sin egen ting. Vandet spejler både ord og lys, så teksten hører til i verdenen.

| Linje | Lystegning | Hændelse på ordet |
|---|---|---|
| Se hvor vi er | kortnål over anden | lander på ER, ringe i vandet, "DU ER HER" |
| Ka' ikk' tænk … godt | krusedulle over hovedet | kollapser til en streg; solbriller på GODT, også på flokken |
| De vil alle være her chatten | tom å → ænder fra begge bredder | én and pr. ord, "rap"-bobler |
| Live på mit Sønderthon | port med nedtællingsur og LIVE | 28:00:00 → "+1 AND" på AY |
| En vild karriere | en vildand flyver op i seks stillinger | "fig. 1: VILDAND" |
| Hele Danmark snakker om | kystlinjen tegnes, bobler fra byerne | "snakker om" fra chatten |
| Brist' eller bære | sæbeboble med anden i | brister på BRIST', vandet bærer på BÆRE |
| Drømmer om | drømmesky | teksten står i skyen, og kameraet flyver gennem den |
| Rodet værelse på Østerbro | værelset i streg med roderi og "husk: ryd op" | gadeskiltet lander |
| Mansion, Wendelbo | palæ, ét vindue tænder pr. and | dørskilt i messing |
| Pungen er tung, de gifter | pung med SUBS synker | plask sender gaver op, hat og slør på to ænder |
| Slog rekorden på dag to | målsnor "DANMARKSREKORD" | springer på REKORDEN, kalenderbladet rives af på TO |
| Bedste streamer | skammel, krone, laurbær | kronen lander, blitz |
| Hatede → fans | røde øjenbryn og HATER-skilte | skiltene vender til FAN♥ på FANS |
| Set på mig hele dagen | flokken stirrer i kameraet | sol og måne kører over himlen, natten bliver dag |
| De andre streamere bagud | svømmebaner | bagbølge, "VENT!" |
| Topstreamer / se og høre | pyramide af ænder | øje på SE, øre på HØRE |
| Fuck for Se og Hør | bladet med forsiden "AND SET I Å!" | helten vender halen til og sprøjter, trykker det under vand |
| CEO topdirektør | fugletårnet som hovedkontor | etagerne tænder, slips og messingskilt |
| Niveau / ingen røre | springvand og målepind | 28; hænder rækker op, "MÅ IKKE RØRES" |
| Wendel sagde hej til Lars shit | navneskilte og vinkende hånd | "HEJ!", "?!" |
| Har set ham før | kikkert | teksten står i det sorte |
| Op ad den trappe | lystrappe, ét trin pr. ord | ordene står som trin |
| Aldrig salat i spiserøret | and set i røntgen | salaten får forbud; burger, pizza og pomfritter ryger ned |
| Omkvæd 2 | større udgave af alt | 210 ænder til horisonten, badekar, ænderegn med paraply, skærm i skærmen, grafen som rutsjebane, Danmark lavet af 188 ænder set oppefra, dæmning der brister, stjernebilledet Anden |
| LIKE / FØLG / SKRIV | hjerte, plus og taleboble af lys | ællingerne *følger* efter helten |

**Byggeklodser, der kan genbruges i andre idéer:**
- `verden.py`: et HDRI-foto som sted. Skoven kan drejes (`foto=` i grader), så ét foto bliver til 24 steder. Himlen skiftes ud (skumring, nat, daggry, dag, stjernespor), lamper lyser på træer og jord, og vandet har krusninger, der går op i loopet.
- `lys.py`: `Lag` samler streger i rummet (`rum`, `tegn`), ænder (`anden`), lampepunkter (`gnist`, `lampe`) og spejler dem i vandet. `fyld` lægger en mørk flade bag en tegning, så noget bagved ikke skinner igennem.
- `txt.py`: ordene fejes frem af en LED-stang præcist på ordet, står svagt i forvejen og vaskes ned i vandet bagefter. Teksten lægges på **efter** overgangen, så den altid er skarp.
- `fx.py`: 15 overgange (zoom, dråbe, pisk, gennem en tegning, blænde, lysstang, ståluldsring, spiral, børste, dyk, dobbelteksponering, lyslækage, blitz, våd maling, en and forbi linsen).
- `scC.py: _droste`: skærm i skærmen i det uendelige, med zoom i takt.
- `and/duck.py`: udklip af en model i tre lyslag fra mange vinkler (Blender, ca. 30 minutter i baggrunden). Bagefter koster en ny and næsten intet.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- Tekstens spejling i vandet må slukkes, hvor åen starter højt i billedet (`L.txsp=0.`). Ellers ligner den en gul klat lige under ordet.
- Et kameraglimt må ikke blive helt hvidt i en mørk film: løft med varmt lys til ca. 70 % og fald over ca. 6 billeder (`ov_blitz`). Så kan ordet læses hele vejen, og billedet blinker ikke.
- Slutkortets ord skal også vaskes væk hen over loopet (`film.py`: `n==0 and t>40`). Ellers forsvinder de på ét billede, når scenen skifter.

**Regler for stilen:** sepia nat som coveret, varmt lyspærelys og ÉN accentfarve (andegul). Rødt kun til LIVE, hjerter, hatere og forbud; grønt kun til salaten. Skrift: Lilita One til nøgleordet, Dosis til resten. Intet sigtekryds i kikkerten.

## AP. Løvblæseren: alt ligger under bladene, og ordene blæses frem ("Ukendt Kunstner – Lige nu", ny idé, 2026-12-23)

Kode: `lige-nu/kode/`. Ægte fotos af blade og belægning, ting som udklip set lige oppefra, og en blad-motor i ren numba. Ingen 3D-verden og ingen AI-billeder.

**Idéen i én sætning:** *blæst* betyder både skæv og vind, så en løvblæser blæser efterårsbladene væk, og under dem ligger alt det, de rapper om.

**Hvorfor den virker:** sangens vigtigste ord ER handlingen. Hvert ord bliver blæst fri præcis, når det synges, så teksten er selve hændelsen og ikke noget, der er lagt ovenpå. Kameraet kigger altid lige ned, kun jorden skifter, og derfor hænger 20 forskellige steder sammen.

| Linje | Jord og ting | Hændelse på ordet |
|---|---|---|
| Jeg' så blæst lige nu | asfalt under et tykt løvtæppe | hele tæppet eksploderer væk på BLÆST |
| Ta' et sip, ta' et hvæs | fliser, glas med sugerør, smøg | glasset tømmes, gløden vokser, blæseren tager røgen |
| Samme linje igen | have i storm: trampolin, havestole, avis, paraply | paraplyen danser og flyver op i linsen på "nu" |
| Tredje gang, og lige nu, lige nu | mørke fliser | bladene samler SIG SELV til et krus, en smøg og ordene |
| Bestiller bare en Uber | vej om natten, telefon med kort | bilen triller ind, forlygterne tænder UBER |
| Der ka' køre, når vi boozer | rist i fortovet | bilnøglen ryger i risten, flaskerne triller ind |
| Ha' været drejet? | vej med tekst som vejstriber | bilen kører ligeud, kameraet tager svinget |
| Jeg har det super | brosten i forbandt | en pose fra supermarkedet "SUPER" flyver ind og op i linsen |
| Livet er en kamp / krig | fodboldbane | bolden sparkes på KAMP; det bliver nat, naboens blå løvblæser kommer ind fra højre, og bladkuglen imellem dem sprænger på KRIG |
| De lukker ikke alle ind | brosten og måtte "VELKOMMEN (ikke alle)" | dørens lys smækker i på IND, dørmandens skygge |
| Ikke minister for ligestilling | nedblæst valgplakat med "DIT ANSIGT HER" | IKKE sprayes over plakaten |
| Et barn uden en skilling | små gule gummistøvler | mønten rejser sig og triller sin vej |
| Endnu en bestilling / Manu Sareen | bonprinter, bonen kører ud | navneskilt klistres på bonen (kun navnet) |
| Tiden flyver / holde om mit ur | grus med vægur og armbåndsur | tal, visere og ordet FLYVER blæser væk; en handske griber uret |
| Sløve af de skarpe, min tur | picnictæppe med shots og flaske | billedet bliver uskarpt på SLØVE og skarpt på SKARPE; flasken peger på dig |
| De kendte / de rige | to stjernefliser | pillerne popper ud af pakken, proppen ud af flasken |
| Popkultur | rød løber | popcorn i stedet for blade; POP er lavet af popcorn |
| Skagen | Grenen fra luften, tekst gravet i sand | to have mødes, byskiltet lander |
| Også dagen før | terrassen fra scene 2 | Skagen er et kalenderblad, der rives af; dagen før er magen til |
| Evigt ung | hinkerude med aldre i kridt | den gamle mands skygge begynder at hoppe på UNG |
| Flyver højt som Peter Pan | park set højt oppefra | Peter Pans skygge flyver over; slutkortet er malet på plænen; dyk ned i bladbunken = billede 0 |

**Byggeklodser, der kan genbruges i andre idéer:**
- `motor.py`: `Blade` holder styr på 1.000–2.700 blade i en scene med vind, stød, hvirvler, tumlen, skygge og bevægelsessløring. En hel film tager ca. 5,5 minut på 4 kerner. `s.dæk(B, ord)` lægger dem præcis hen over ordene. `stoed(ord)` blæser hvert ord fri på tiden. `gu` er vinden, der fører løse blade ud af billedet.
- `grund.py`: `jord(navn, …)` laver en belægning af et Poly Haven-foto med sollys og skygge fra trækroner. `Ord` har fem materialer (`stil=`): `maling` (slidt vejmaling), `spray`, `kridt`, `tryk` og `grav` (gravet ned i sand).
- `scene.py`: `Mund` er løvblæserens mundstykke. Det peger af sig selv på det næste ord og rykker i takt.
- `hjaelp.py`: `Samling` får blade eller popcorn til at flyve sammen til et ord eller en figur. `Ark` er papir med folder (bon, plakat, kalender), og `roeg` er røg i vind.
- `overgang.py`: 20 forskellige skift, alle med ting fra scenen: røg, paraply, bladeksplosion, bil hen over linsen, ned i en rist, bunke, pose, tæpper af blade, plakat, bonpapir, popcorn, bølge, skygge, højdezoom og dyk.
- `blade.py`: klipper fotos af mange blade i enkelte, frie blade med højdeskygge.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Løse blade skal ud af billedet på 0,2 s.** Med blød vind (ca. 1.300 px/s²) hang de over ordet i et halvt sekund. Med ca. 3.700 px/s² opad og lidt til siden er ordet frit med det samme, og det ser mere ud som en rigtig løvblæser.
- Ting i luften (avis, paraply, mærkat) skal holdes væk fra ordet, indtil det er sunget. Tegn dem sidst, så blade og mønter ikke ligger ovenpå.
- Kommaer og ringen over Å rammer let næste linje. Regn med dem, når linjerne sættes.
- Når ældre linjer bliver stående, skal de dæmpes, så den nyeste er tydeligst.
- Slå ugedagen op, når der står en dato på noget. Den 23. december 2026 er en onsdag.

**Regler for stilen:** alt set lige oppefra. Solen kommer altid fra øverst til venstre, så alle skygger falder mod nederst til højre. Hvid vejmaling til teksten, og orange, der hører til løvblæseren, til de vigtigste ord. Løvblæseren ligger altid i nederste tredjedel. Skrift: Barlow Condensed og Saira Extra Condensed.

## AQ. Den røde tråd: coveret bliver levende, og vinen løber gennem hele filmen ("Ukendt Kunstner – Jesu Blod", stil ud fra coveret, 2026-12-23)

Kode: `jesu-blod/kode/`. Ren 2D i skia og numpy: dele klippet ud af coveret plus ca. 30 ting tegnet i samme streg. Ingen 3D og ingen AI-billeder.

**Idéen i én sætning:** hele filmen er tegnet i coverets mørkeblå og hvide streg, og den eneste farve er vinen, som løber fra scene til scene og fylder alt det, sangen nævner.

**Hvorfor den virker:** man kender coveret igen på første billede (værelset, manden bagfra, planten, lampen), og så begynder det at leve. Én farve med én betydning gør, at man altid ved, hvor man skal kigge. Hver linje har sin egen lille vittighed, som er tegnet på tingene og ikke skrevet i undertitlen.

| Linje | Sted | Hændelse på ordet |
|---|---|---|
| Hvis harddisken brænder sammen | coverets værelse, så ind i den bærbare | "FEJL 3:16: Harddisken er fuld." med knapperne "Glem det" og "Skål!"; skærmen revner, og flammerne slår op |
| dyp dit hoved i vigvand | døbefont med skiltet "IKKE DRIKKEVAND" | hovedet ryger i vandet på HOVED, og dampen står op |
| Hvis rødvin er Kristi blod | ned i koppen, set lige oppefra | vinen breder sig på RØDVIN, og vinduets fire ruder spejler sig i den på KRISTI, så der står et kors |
| er Guds søn min ligemand | politiets højdemåler | to glorier og et lighedstegn; de skåler |
| Den er svær at sluge / hård pille | vinduet, så pilleglasset "SANDHEDEN 500 mg. Må ikke tages med rødvin" | munden åbner sig; pillen lander, så bordet revner |
| Hvis du ikke kan få det ned | røntgen af halsen | "Fremmedlegeme: SANDHEDEN, sidder fast", og pillen hopper ét hak pr. ord |
| så tag en tår til, jaer | samme mand, flasken kommer ind | vinen skyller pillen ned, og hele manden bliver fyldt på JAER |
| Men pludselig sagde de noget, som jeg ikke forstod | inde i vinen, ring af hoveder | taleboblerne siger HOC EST CORPUS MEUM og bliver til HOKUS POKUS ??? (det er der, ordet kommer fra) |
| Så jeg åbnede en flaske til | proptrækkeren er en præst | armene går op, mens spiralen går ned; proppen flyver i kameraet |
| med Jesu blod | en række flasker fra MANDAG til FREDAG, så helt tæt på etiketten | "ÅRGANG 33 · Appellation Nazaret Contrôlée"; bogstaverne fyldes med vin |
| Åh Gud | kirken med lys i tomme flasker | vinen løber ned over ruden, og coverets lampe bliver en glorie |
| vende min sjæl på vrangen | foran tæppet | han bliver krænget ud som en trøje, og indeni sidder vaskemærket: "100 % sjæl. Tåler ikke rødvin" |
| De si'r, scenen den er din / synger sange | scenen, publikum er flasker | skiltet DIN tænder; der kommer nodelinjer af vin ud af mikrofonen, og noderne er glas |
| Håber, de kaster roser for mine fødder / på min kiste | scenen, fødderne (én sko, én sok), kisten | roserne regner; pladen på kisten siger "HAN PRØVEDE BARE" |
| For jeg prøver bare la' vær' | tavlen "DAGE UDEN RØDVIN" | tæller op til 003 og klapper tilbage til 000, da hånden tager glasset |
| la' vær' med at drikke mere | coverets plante får hans vin | planten bliver rød og siger "HIK! EN TIL?"; VAND på potten bliver rettet til VIN |
| Jeg prøver bare la' vær', jaer | salmetavlen i kirken | LIKE, FØLG og SKRIV sættes op som salmenumre |
| Og min hjerne er forskruet | kælderhvælvinger | proptrækkeren går ned i hjernen, folderne bliver til en skrue, og hele billedet vrides |
| for min verden er på hovedet | coverets værelse igen | rummet og ordet HOVEDET vender sig, og alt løst falder mod loftet; drejningen rundt er loopet |

**22 overgange, hver kun én gang, alle lavet af noget fra scenen:** ind i skærmen, flammer, dyk i vandet, dråbe, revne ned gennem billedet, ind i munden, pilleglas der ruller forbi, røgpuf, proppen, ind i etiketten, papir der rives, glorie der bliver til hul, tæppe, flasker der rejser sig, nodelinjer, fald, rose, kistepladen, pisk, blade, salmekort og vridning.

**Motoren (genbrug den, når coveret er en tegning):**
- **Farvekode først, farver til sidst.** Alt tegnes med rent rødt (streg), grønt (vin) og sort (grund). `blaek()` gør det til coverets farver, flytter kanterne en anelse, så de ligner tryk, og lægger papirkorn på. Udklip fra coveret og nye tegninger smelter helt sammen, og negativ er gratis.
- `dele.py`: coveret i 3000 px fra iTunes skæres i dele med omrids i hånden. Rummet males rent bagved, så manden kan gå, dreje hovedet og drikke.
- `penst()` er et strøg, der spidser til i enderne. `flade()` er mørk flade med hvid kant. Med de to og `K()` (blød kurve med valgfrie skarpe hjørner) kan næsten alt tegnes på 5–10 linjer.
- `ord_(…, 'vin', vin=0-1)` fylder bogstaverne med vin med en bølget overflade. `SIDER` er teksten: rækker, størrelser og hvilke ord der fyldes.
- Skriften skifter selv mellem hvid og mørkeblå: `AUTO` måler lysstyrken bag tekstfeltet.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Mål, hvor længe hvert ord står farvet, før siden skifter.** "NED" blev aldrig farvet, fordi næste linje begynder 0,14 s senere. Læg de to linjer på samme side.
- En åben mund på et hoved uden ansigt ligner et næb, hvis den er en kile. Brug et hak i silhuetten mod lys bund, og en rund mund med tænder mod mørk bund.
- Hjernen skal have korte, krumme folder i to halvdele. Én lang slynge lignede et overskæg.
- Ringen over Å går op i linjen ovenover: læg 0,19 × højden til, når en versallinje med Å ikke er den øverste.
- LIKE/FØLG/SKRIV skal ligge over y ≈ 1590, ellers dækker TikToks egen tekst det nederste.
- Når to scener er samme mand, skal kamera, pille og ting have samme værdi på begge sider af klippet.

**Regler for stilen:** mørkeblå (3, 20, 43), hvid (252, 251, 246) og vin (203, 18, 45), aldrig andre farver. Kun det, der er vin eller hjerte, er rødt. Skrift: Londrina Solid. Personen på coverets seng er nøgen og er aldrig med; sengen er tom.

## AR. Karaokemånen: månen er den hoppende bold, og gamle farvefilm spiller teksten ("D1ma – Moonlight", ny idé, 2026-12-23)

Kode: `moonlight/kode/`. Rigtige filmstykker fra 1937–1961, NASA's månekort på en kugle og karaoke-ord, der farves fra venstre. Ingen 3D-verden og ingen AI-billeder.

**Idéen i én sætning:** en karaokevideo fra 90'erne, hvor månen er bolden, der hopper fra ord til ord, præcis når det bliver sunget.

**Hvorfor den virker:** titlens ting (månen) er det, der læser teksten op. Bolden binder 35 meget forskellige filmklip sammen, og fordi klippene er rigtig film, ligner det ikke noget, der er lavet i kode. Klippene er valgt, så de spiller ordet, tit med en vittighed.

| Linje | Film | Hændelse på ordet |
|---|---|---|
| Vi danser kun i moonlight | kvinde i hvidt slør, så dans i hvid kjole | månen kommer frem bag sløret, og de to O'er i m-oo-nlight bliver til måner |
| Jeg ringer først, når du er derhjemm' | sort telefon, kvinde i telefonen | et tag lægger sig over "derhjemm'" |
| den måde, du bærer dig selv | skelet i profil fra en film om holdning | |
| flyvende fra natten til solen kalder | kvinde springer, by om natten, så solopgang fra rumstationen | "INDGÅENDE OPKALD: SOLEN KL. 06.00", svar eller udsæt; månen trykker |
| ikk' noget rundt om håndleddet | armbåndsur | månen kredser om uret |
| øjne har fat i min lomm' | øje helt tæt på | en jeanslomme kommer op, og månen falder i |
| historier, vi har oplevet | biografsal, så seks felter | hvert ord får sit eget minde fra videoen indtil nu |
| kør langsommer' | natkørsel | filmen går i slowmotion |
| klokken for mange for mig | urskive | månen er selve urskiven |
| tænd op en sang | plade, der sættes på | |
| balance for mig / vælter | linedanser, så bowling | månen er bowlingkuglen |
| ikk' den samm' for dig? | kvinde i spejl | spejlbilledet vender på hovedet |
| bange for mig | kranie, så skrig | |
| hvor du ender | par i bil, så vej | |
| fortiden | filmstrimmel, der spoler tilbage i sepia | |
| Kender ikk' vores liv | nøglehul | filmen ses gennem nøglehullet |
| den her mand er på forsiden | presse, så avisen "Måneposten" | sangens cover er forsidebilledet |
| afhængigt af årstiden | fire årstider i et hjul | hjulet drejer på ordet |
| Natten, det' vores tid | by om natten under NASA's måne | LIKE, FØLG og SKRIV som karaoke-menu, "KARAOKE-SCORE" tæller op |

**Motoren (genbrug den):**
- `bold.py`: banen er regnet ud på forhånd gennem alle ordtider. Bolden lander på midten af ordet, trykker det ned og farver det, mens den ruller hen over det. Skift kuglen ud med en bold, en dråbe eller en mønt.
- `hent.py`: Internet Archive kan hentes stykvis (`ffmpeg -ss … -i https://archive.org/download/ID/FIL -t …`), så en film på 1 GB koster 3 sekunder. Søg i Prelinger-samlingen. `10mbps`-udgaverne er 1440×1080 og kan fylde hele skærmen.
- `grund.py`: `klip()` beskærer 4:3 til 9:16 med eget midtpunkt, `duo()` og `blaa()` giver alle klip samme måneskins-farver, så film fra 14 kilder passer sammen.
- `overgang.py`: 34 overgange med noget fra klippet: hjerte, persienne, øjenlåg, ned i lommen, rift, pladen drejer, nøglehul, avisside, vinduesvisker, hjulnav.

**Rettet under kontrollen:** brug absolutte sekunder i den hele film, ikke i et udklip (udklip med `-c copy` starter 1–3 billeder forkert). Film med ansigter skal beskæres efter ansigtet, ikke midten. Teksten skal have mørk kant og blød skygge, for bunden skifter hele tiden.

## AS. Knoglefolket: coveret bliver levende, og titlens parenteser åbner sig om hvert ord ("D1ma – Moonlight", stil ud fra coveret, 2026-12-23)

Kode: `moonlight-cover/kode/`. Hvid blyant på sort papir, som på sangens cover: en knoglemand med tunge øjenlåg, to halvmåner om titlen og gotisk skrift. Alt er tegnet i 2D med numpy og numba. Ingen 3D-verden, ingen fotos af mennesker og ingen AI-billeder.

**Idéen i én sætning:** coverets knoglemand og hans kæreste spiller hver linje bogstaveligt i måneskin, og coverets to halvmåner er parenteser, der åbner sig om ordene, når de synges, og lukker til en måne, når der er stille.

**Hvorfor den virker:** et skelet kan skilles ad. Derfor kan næsten alle linjer vises helt bogstaveligt: hovedet under armen, brystet der åbnes, hånden der bliver hos hende, når han går. Det er sjovt og lidt trist på samme tid, præcis som coveret. Seeren kan genkende coveret i hvert billede.

| Linje | Scene | Hændelse på ordet |
|---|---|---|
| Vi danser kun i moonlight | de danser på en kirkegård foran månen | på "moonlight" lægger hun sig bagover i hans arm, og teksten står som på coveret |
| Jeg ringer først | månen er drejeskiven, og røret er en knogle | fingeren drejer på "ringer", røret hopper |
| når du er derhjemm' | et hus formet som et kranie, lys i øjnene | hendes silhuet i det ene øje |
| jeg lover | to hænder foran månen | lillefingrene griber fat |
| den måde, du bærer dig selv | catwalk | hun bærer sit eget hoved under armen |
| Jeg' udenfor | et maleri på væggen | han kravler ud over rammen |
| flyvende fra natten til solen kalder | ribbenene er vinger over København, så hvidt papir | solen er et kranie med knoglestråler, og solbrillerne kommer på |
| Har ikk' noget rundt om håndleddet | en hånd rækker op mod månen | uret falder af, for der er ikke noget at holde på |
| For jeg drømmer om / øjne har fat i min lomm' | månen er hængekøje, drømmebobler | øjne på stilke kigger op af lommen og holder fast i kanten |
| Det' historier, de godt ved | skeletterne i skabet | lågerne går op, og alle kigger |
| "Khouya, kør langsommer'" | bil af ribben | farten falder, og en snegl med et ur på ryggen overhaler |
| klokken for mange for mig | et ur | der kommer flere og flere arme på uret |
| hva' du har tænkt dig | hendes kranie har låg | låget løftes, og et spørgsmålstegn hopper op på en fjeder |
| Tænd op en sang | brystkassen er en xylofon | ribbenene lyser, når der slås på dem |
| tanker kræver balance | han står på månen med hovedet på en finger | |
| Men jeg åbner og vælter | brystet åbner sig som to låger | hjertet lyser, og så falder han i en dynge |
| Er jeg ikk' den samm' | samlet forkert | hofterne er hovedet, og hænderne er fødderne |
| bange for mig | Skriget | håret rejser sig, og streger på himlen bølger |
| Alting er ændret | coverets hjerte i to hænder | det revner, og hele billedet knækker langs revnen |
| Smutter jeg nu … du' med mig | han går | armen bliver i hendes hånd og trækker hende med |
| spil' dum | dummehat foran en tavle med 1+1=3 | hatten lander på "dum" |
| hvor du ender | dobbelt ligkiste set oppefra | hun falder ned på den tomme pude |
| ikk', hva' du får at vide | hun tager ansigtet af | bag det er fuldmånen, og den smiler |
| Hun har haft sin' minder, fortiden | ned gennem jorden | forstenede kærester, en ammonit, T-rex, og nederst en måne |
| Kender ikk' vores liv | vi kigger ind ad vinduet | de ser os og trækker gardinet for: PRIVAT |
| den her mand er på forsiden | "Måneposten" med det rigtige cover | på "mmh" sænker han bladet, og han er manden på forsiden |
| Prøver ikk' overdriv' | "så stor var fisken" | armene får flere og flere led: 27 cm, 197 cm, 9 meter |
| man er væk, afhængigt af årstiden | en bænk under et træ, der er en hånd | et viskelæder visker ham ud, og han kommer og går med årstiderne |
| Natten, det' vores tid | tilbage på kirkegården | LIKE, FØLG og SKRIV er tre gravsten, der skyder op på slagene |

**Motoren (genbrug den):**
- `blyant.py`: hver form er en højdeprofil (knogle, kæde, kugle, flade med rund kant), som får lys fra en lampe og derefter blyantsstreger på langs af formen. Lampen flyttes pr. scene (`Lys(x,y,z)`), så månen altid er den, der lyser. Al dis ligger i et lille lag for sig (1/6 størrelse) og koster næsten intet.
- `figur.py`: `Fig(x,y,s,…)` tager hænder og fødder som punkter og finder selv albue og knæ. Alle led kan slippes, så et hoved, en arm eller en hånd kan tages af.
- `tekst.py`: alle sider står samlet nederst i filen. Halvmånernes afstand regnes ud fra de ord, der er fremme, og fjedrer på plads. Er en side for bred, bliver den selv mindre.
- `overgang.py`: 31 overgange i samme streg: måne til drejeskive, telefonsnor, øjenlåg, rift, hendes hoved triller forbi, dagen skraveres ind, rullegardin, drømmeboble, billygter, hjul til ur, urviser, låg, tangenter, brikker, kridtkrads, skrig, revnen i hjertet, set oppefra, kistelåg, ammonit-spiral, bladre, blænde, viskelæder, sne.

**Rettet under kontrollen:**
- Sidste ord på en linje blev vist i under 0,1 s, fordi parenteserne lukkede med det samme. Nu slås korte linjer sammen, og ved korte pauser glider den gamle linje op og toner ud, mens den nye skrives. Tjek med `tekst.synlig()`: det korteste ord er 0,27 s (målet er 0,3 s).
- Scenen gøres mørkere lige bag ordene (`_daemp`), ellers forsvinder grå tekst i ribben og hår.
- Blyantsstreger, der er for lange og hårde, ligner træ. Korte, bløde streger og en lys kant ligner coveret.
- Hold teksten over y ≈ 1590, og flyt hellere scenen op end at lade teksten dække det, vittigheden handler om (sneglen, bladet).

## AT. Bordet sejler: værtshusbordet er skibet, og ordene er skåret i det ("Ukendt Kunstner – Mand over bord", ny idé, 2026-12-23)

Kode: `mand-over-bord/kode/`, og fotostudiet med 46 ting set lige oppefra i `mand-over-bord/st/` (også som `template/ting/oppefra.py`). Billedet er 2D i numpy og skia: ægte træ, ægte hav regnet ud som bølger, og ting, der er fotograferet én gang i seks slags lys.

**Idéen i én sætning:** et værtshusbord er et skib på havet om natten, set lige oppefra. Lampen svinger, bordet gynger i takt, og alt det, de rapper om, glider hen over pladen, indtil han selv ryger ud over bordkanten.

**Hvorfor den virker:** *bord* er både skibssiden og et bord, og *det sejler* er både havet, kaos og at være fuld. Hele sangen handler om noget, der bliver stukket: et bord kan vise det hele uden at blive forladt. Ordene ligger der på forhånd (skåret i træet, som på et rigtigt værtshusbord) og bliver fyldt med øl, vin, gin, juice eller sne, præcis når de bliver sunget.

| Linje | Sted | Hændelse på ordet |
|---|---|---|
| Jeg prøver' stik' i de hoes | bordet på havet, tre hjerter skåret i pladen | tre dartpile med dannebrog rammer et hjerte hver |
| De prøver at ligge i ske med de hoes | bordet | skeerne lægger sig helt tæt, én efter én, og den ternede serviet bliver trukket over dem som en dyne |
| De prøver stjæle min stil | kopimaskinens lys kører hen over pladen | pressefotoet bliver kopieret, dårligere og dårligere, med stemplet KOPI |
| Ligesom stik mig din flous | en åben hånd | 1000-, 500- og 200-kr.-sedler regner ned i hånden |
| stik mig din bil | bordet | Mercedes-nøglen glider ind, og låsen blinker |
| og dit hus | bordet | det grønne hus fra Matador lander |
| Mand over bord ×3 | bordet krænger på havet | alt skrider mod kanten; han og sedlerne ryger ud; redningskransen lander om ham |
| Jeg prøver' stik' i de hoes (2. gang) | mørkt bord | Tuborg-tændstikken bliver strøget på *stik'*, og flammen lyser ordene op |
| De prøver' ligge i ske (2. gang) | tændstikæsken | tændstikkerne ligger i ske, og æsken lukker som en dyne |
| De prøver stjæle min stil (2. gang) | en skolestil med håndskrift | hånden stjæler papiret, og det bliver revet over |
| stik mig din juu | Tuborg-askebægeret | røgen samler sig til JUU |
| stik mig din vin og din booze | bordet | rødvinen vælter og løber op i bogstaverne; Jack Daniel's lander |
| Bartender, stik mig et krus | bardisken i kobber | klokken ringer med ringe i lyset, og kruset glider ind |
| stik mig en sjus | bardisken | Coca-Cola, is og citron |
| stik mig lidt gin og lidt juice | bardisken | Tanqueray, og så Capri-Sun |
| Jeg ved, de piller slet ikke kan bruges | bordet | pilleglasset "VIRKER IKKE" vælter, og låget triller |
| Giv mig lidt sne, jeg kan snus' | det sner ned på bordet | SNE rejser sig i sne; en snemand, en bane og en rullet seddel |
| Jeg stikker fingeren i posen | bordet | en hånd stikker fingeren i lynlåsposen |
| Jeg tænker, "sikke et sus" | bordet på havet | vinden blæser alt af bordet og tager bogstaverne med |
| Som myggen, jeg klar til at stikke i de hoes | en hånd på bordet | myggen lander og stikker på *stikke* |
| Stik, stik, stik i de hoes | helt tæt på huden | tre myggestik hæver sig til STIK, STIK, STIK |
| Jeg beder doktoren stil' diagnose | journalen | kuglepennen skriver ordene |
| Han siger, "du har nok en mindre psykose" | udtalelsen | *mindre* står bittelille, og PSYKOSE bliver stemplet kæmpestort hen over hele arket |
| Jeg siger, mit sind er en stikkende rus | havet, dybt og mørkt | en brandmand gløder, og alle trådene skyder ud på *stikkende* |
| så han siger, han forstår, men er ikke i min' sko | havet | to Nike-sko sejler forbi som både |
| Befinder mig midt i en rus | bordet midt i en malstrøm | det snurrer hurtigere på *rus* |
| Til den dag jeg ligger i grus | kalenderen | bladene ryger af hurtigere og hurtigere; så ligger bordet som vraggods på en strand, og GRUS er lagt i lyse sten |
| Jeg prøver' drukne mine sorger | nede i øllet | en finger trykker SORGER under, og de popper op igen på ordet |
| Så de råber "Mand over bord" | koøjet, så havet | tre ølbrikker lander på *mand*, *over* og *bord*: LIKE, FØLG, SKRIV |
| Men jeg' ikke en matros | havet | matroshuen ryger af på *ikke* og får et kryds på *matros*; bølgen skyller bordet frem igen (loopet) |

**Motoren (genbrug den til alt, der ligger på et bord):**
- **Fotostudiet** (`st/studio.py`): hver ting bygges eller hentes i Blender og fotograferes én gang lige oppefra i seks lys (over, øst, nord, vest, syd og himmel) med alfa og højde. Bagefter er tingen 2D, men får rigtigt lys, glans og skygge fra lampen, uanset hvor den ligger, og hvordan den drejer. 5-240 sekunder pr. ting, og 0,02 sekunder pr. billede bagefter.
- **`Skrift`** skærer ord ned i en flade med højde, skrå kanter og ujævn bund, og fylder dem fra venstre med en væske (`FYLD`: emalje, guld, øl, vin, gin, juice, sne …). `Hoejt` gør det modsatte (sne, myggestik, sten).
- **`hav()`** er rigtige bølger (FFT), der går op i filmens længde, med måneglimt, lampens varme glimt og skum. `Skum` skriver ord på vandet, `ringe` laver plask, og `vid()` lægger bordet på havet og krænger det.
- **`Lampe`** svinger én tur på to slag. Lyset, skyggerne og glansen følger med, så alt er i takt uden klip.
- **`Blaek`** skriver håndskrift på papir ord for ord. **`Pyt`** lader væske brede sig. **`Roegskrift`** samler røg til bogstaver.

**Overgange, alle fra scenen selv:** bølge, svirp, serviet, blitz fra kopimaskinen, ind i Mercedes-stjernen, zoom ud, tændstikkens lys, tændstikæsken, papir der rives, røg, vin, bardisken, lampen, snefog, ind i snemanden, vindstød, ind i myggestikket, et ark der lægges ned, et ark der blades om, bordet vendes, skumsprøjt, malstrøm, øl og koøje.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Skum skal være tæt, når det er bogstaver.** Skum med huller i kan ikke læses. Gør bogstaverne næsten massive med boblet kant, og gør vandet lige omkring dem 55 % mørkere.
- **Hold teksten fri, når noget dækker fladen** (sne, røg, øl): `snelag(…, fri=[(y0, y1)])`.
- **Mål ordets bredde, før det skrives på papir.** DIAGNOSE var 1139 bredt på et ark på 940, så de sidste bogstaver faldt af.
- **Øl i et glas skal røre glasset** (væskens radius lidt større end glassets inderside). Ellers bliver der totalrefleksion, og øllet kan ikke ses.
- **Færdige 3D-modeller står op.** Set lige oppefra skal ur, lighter og flasker lægges ned (drej -90°), ellers ser man kun kanten. Tag altid en lille prøve først (`SP=2 LILLE=.4`, ca. 20 sekunder).
- **Det, der dækker klippet, skal dække hele billedet.** `klip.py` tegner fire billeder hen over hvert klip, og `klip.py liste` siger til, når samme overgang kommer to gange i træk.
- **Slutkortet skal ligge til venstre for x 950 og over y 1600**, ellers ligger det under TikToks knapper.
- Hånden skal stikke lige ind i tingen. En hånd, der peger ved siden af, ser forkert ud med det samme.
- **Gå de færdige bidder igennem billede for billede hen over hvert klip** (`kode/kig.py ud.jpg 12 190 17.37-17.73:1 …`), ikke kun stills midt i scenerne. Det fandt fire fejl, som ingen stills viste: ordet *stil* nåede aldrig at blive set (hånden lå over det, og papiret var revet, før det var skrevet), papiret hoppede op ud af billedet i starten af rive-overgangen, stemplet dækkede *mindre*, før det var sunget, og to tekster lå oven i hinanden i skummet.
- **Hvert sunget ord skal stå frit i mindst 0,3 sekunder.** Er der kort tid til næste linje, så lad ordet stå på forhånd (skåret, prikket som i et skrivehæfte, som omrids) og fyld det på ordet.
- **Leder du efter sorte hjørner, så lad maskinen gøre det:** `kode/sort.py` tæller rent sorte pixels i hvert billede. Den fandt tre skrå piskeslag, hvor to-tre billeder havde et sort hjørne. Flytter en overgang billedet skråt, så spejl kanten (`BORDER_REFLECT`), og del kun billedet langs den ene akse.
- **Drejning om et fast punkt:** `Kam(x, y, z, r)` flytter punktet ind midt i billedet. Skal det blive, hvor det er, så læg afstanden til midten til igen, ellers hopper billedet i det første billede.
- **Skyggen fra det, der dækker klippet, må ikke blive helt sort** (`.30 + .70 * skygge`), og når bordet vender, skal man se havet bagved, ikke sort.
- Papir og træ i samme farve flyder sammen: tændstikkerne kunne først ses, da bunden af æsken blev gjort mørkere.

**Regler for stilen:** ét varmt lys (lampen) og ellers kold nat. Alt ses lige oppefra, og kameraet kigger aldrig op. Rapperen er et papirklip med hvid saksekant og ligger aldrig i samme billede som alkohol, piller eller sne. Skrift: Alfa Slab One. Coveret er med som et revet hjørne under askebægeret.

## AU. Piñataen: alt, sangen nævner, hænger i en snor og bliver slået i stykker på slaget ("Gilli, Kesi, Sivas – Rica", ny idé, 2026-12-24)

Kode: `rica/kode/`, gårdspladsen i `rica/gaard/`. Piñataer, flag og konfetti kan bruges i andre videoer med pakken `template/ting/pinata/` (eksempel: `template/ting/eksempel/pinata_proeve.py`).

**Idéen i én sætning:** alt, sangen nævner, er en piñata, der hænger i en snor og bliver slået i stykker i takt med beatet, og ordene er skåret i farvede papirflag hen over gården.

**Hvorfor den virker:** sangen er halvt spansk (papi, mami, rica, bonita, me gusta) og handler om en, der er helt skør med ham. En piñata er både festen og slagene. Så snart man har set den første gå i stykker, venter man på den næste, og slaget ligger altid på trommen. Filmen begynder *inde* i piñataen (mørkt, avispapir, sprækker af sol), og den slutter med at køre ind i hullet i et hjerte. Det er loopet.

| Linje | Hvad hænger der | Hændelse på ordet |
|---|---|---|
| Hun er skør, skør, skør | vi sidder inde i piñataen | ordene slår huller i papmacheen, og solen vælter ind; på det sidste sprænger den |
| helt ligesom Griselda Blanco | enke-edderkoppen med krone | konfetti og slik fra sprængningen, sort flag til GRISELDA |
| Giver mig adressen | Google Maps-nålen | den falder ned på *adressen* |
| jeg skal komme og banke på | en blå dør | pinden banker to gange på *banke på*, og døren går i stykker |
| Papi, papi, hun ringer til min Tango | en telefon med det ægte Tango-logo | den ryster og ringer |
| Bombarderer min WhatsApp | WhatsApp-boblen | "hvor er du", "SVAR!!" og "HALLO??" klasker på den, og tælleren går mod 999 |
| der skal fart på | en Mercedes på en wire | gården bliver til striber på *fart*, og flagene står vandret |
| Bogotá, Mexico, Fiji, Parikia | kameraet kigger op i himlen | fire flag med de rigtige landes flag klikker ind, og SAS-flyet krydser imellem |
| ¿como te llamas? | en papegøje | næbbet siger det |
| si, Kiko Harerra | HOLA mi nombre es-skilte | navnene bliver skrevet med tusch |
| hun vil være min Shakira | et skørt med guldmønter | hofterne slår på trommen |
| Hadida, Gerica? | et spørgsmålstegn | det bliver slået, og ti forkerte navneskilte vælter ud |
| Åh mami, hvor skal du hen lige nu? | en kuffert med SAS-mærkat CPH → ??? | ordene er flagenes farvede solskygge på brostenene |
| Vi kan bare blive herhjemme | kufferten, så et hus | kufferten bliver slået væk på *blive*, og huset lander på *herhjemme* |
| Mami rica, aj-ja-ja-ja | bogstaverne R I C A under Gillis papirklip | ét bogstav pr. "ja", og ud kommer danske sedler |
| Bo-bonita, aj-ja-ja-ja | BO, NI, TA og et hjerte ved Kesis papirklip | samme, oppefra og ned |
| Mami nita, aj-ja-ja-ja | N, I, T og A i hvert sit hjørne om Sivas' papirklip | samme, rundt i hjørnerne |
| (me gusta) | Facebook-tommelen | tre slag, og den sprænger |
| Jeg ka' se, hun kigger hen | to øjne | de ruller hen mod flagene på *hen* |
| fordi at mand er varm | en chili med solbriller i papirflammer | på *varm* går der ild i flagene, og de brænder over i næste scene |
| hvor du har din salsa fra | et salsaglas fra Santa Maria, der danser | Netto-skiltet "SALSA, GANG 4 →" skyder op på *fra* |
| Rykker tættere … danse med mig | en lama og et æsel | de rykker et hop tættere på hvert ord og danser |
| smage lidt af Zanzibar | en ø med en palme | der bliver taget en bid af øen på *smage*, *lidt* og *af* |
| Helt lam ind på Balthazar | et lam, der er helt væk (*lam* er både dyret og følelsen) | BALTHAZAR tænder i pærer |
| Hælder ned, til vi ikke flere sanser har | en Moët-flaske hælder konfetti over fem sanser | øje, øre, næse, mund og hånd går ud én ad gangen |
| mig og dig, vi burde tage herfra | lamaen og æslet under et UDGANG-skilt | snorene bliver klippet på *herfra*, og de stikker af |
| Mami, tag min hånd, for du burde tage med mig | en hånd, så LIKE, FØLG og SKRIV | hjertet bliver slået, og vi kører ind i hullet: der er mørkt, og filmen begynder forfra |

**Motoren (genbrug den):**
- **`frynse.py`: enhver form bliver en piñata.** Giv den en tegning, et logo, et ikon eller et ord. Den laver en puklet krop med dybde og klistrer op til 8.000 crepestrimler på i rækker, med farven fra tegningen. Den kan dreje om sig selv (`th`), svinge (`rul`), blive ramt (`slag=[(tid siden slaget, x, y, styrke)]`, strimlerne flagrer) og gå i stykker (`brud`). 0,05-0,15 s pr. billede.
- **`flag.py`: `Raekke([(ord, tid), …], y, farver).tegn(I, t, lys)`** er en snor med papirflag. Ordet er præget i papiret på forhånd, og bogstaverne falder ud, præcis når de bliver sunget. Skriften skal være en stencil (her Big Shoulders Stencil), så midten i O og A bliver siddende. `braend` lader dem brænde nedefra.
- **`dele.portraet(navn)`** laver et foto om til et papirklip i tre toner med navnet under. Det er et udklip på en plakat, ikke en ændret person.
- **`fest.py`:** `Haeng` (piñata i snor, der svinger og går i stykker på et bestemt slag), `pind`, `slagglimt`, `knald` (konfetti, ægte slik og sedler).
- **`verden.py`: gårdspladsen er ét panorama** i tre lys (dag, gylden, aften), renderet én gang i Blender (10-15 min pr. styk) og slået op pr. billede. Kameraet kan dreje og kigge op og ned for 0,1 s, og lyset kan glide fra dag til aften. Piñataer og flag får farve og lys fra samme sol.
- **`paa_jorden`** lægger flagene som farvet solskygge på brostenene, rettet lidt ud, så rækkerne langt væk kan læses.

**Overgange (10 slags, aldrig samme to gange i træk):** piñataen sprænger, svirp, papirflag hen over linsen, ind i tingen, pinden slår billedet væk, ud fra himlen, blitz i solen, papir der rives, konfettistorm, ild i papiret.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Bogstav-piñataer skal have én farve hver.** Med striber på tværs kan man ikke se, hvad der er bogstav, og hvad der er frynser.
- **Snore tegnes før flag og skilte.** En snor hen over et ansigt eller et ord ses med det samme.
- **Lad ikke det udskårne stykke af et ansigt falde ned foran ansigtet.** Det ser dobbelt ud. Kun baggrunden og navnet falder; de lyse toner bliver skåret frem oppefra.
- **Et mørkt pressefoto (hætte, skygge) skal lysnes** (gamma 0,6) og have faste grænser, ellers bliver ansigtet én klat.
- **Flag, der svinger skråt, skal have ekstra plads i billedet**, ellers bliver hjørnerne skåret af.
- **Papir om natten skal være næsten tæt** (alfa 0,99), ellers skinner lyspærerne igennem teksten.
- **Lysskilte med pærer: én række pærer langs stregen** (`paereskilt`). To rækker eller fyldte bogstaver flyder sammen, især H og A.
- **Emoji-ikoner har ofte en skåret kant.** Øjnene blev tegnet selv som to ellipser.
- **Tegnet → findes ikke i alle skrifter.** Tegn pilen som en streg.
- **Et panorama har et hul lige under kameraet.** Kig ikke længere ned end panoramaet dækker (her −65°).
- **Se ord med Å i fuld størrelse.** Store bogstaver fyldte hele flaget, så bollen blev skåret af, og "ÅH" og "PÅ" lignede AH og PA. `_bolle` i `flag.py` gør kun de bogstaver lavere, så bollen kan være der.
- **Ligger en scene i to render-bidder, skal begge laves om**, ellers hopper teksten midt i scenen.
- **Teksten nederst skal slutte ved y ca. 1640**, ellers ligger den under TikToks egen tekst.
- **Mål, hvor længe hvert ord står frit** (`rica/kode/ordtjek.py`: tid fra ordet til næste overgang). 18 af 100 ord havde under 0,3 s. De fleste blev løst ved at flytte klippet 0,05-0,1 s og lægge det meste af overgangen efter klippet (`m=.4`).

**Regler for stilen:** stærke, klare papirfarver mod en malet gård; dag i vers 1, solnedgang i omkvædet, aften i vers 2. Rapperne er altid papirklip på deres eget flag. De er aldrig selv en piñata, og pinden rammer aldrig portrættet. Alkohol er ikke i samme billede som dem. Skrift: stencil på flagene, tusch på navneskiltene. Coveret (et strandfoto) er ikke brugt.

## AV. Seks nye stile med rigtige billeder og rigtigt lys (seks korte scener på brugerens egne sange, 2026-12-24)

Lavet, fordi brugeren skrev om de flade idéer: "det er ikke den rigtige stil … det ligner ikke det samme" (kl. 09.48). Seks sange, seks steder, seks slags lys, i ét klip på 35,67 s. **Koden, tallene og fælderne står i `template/lys/README.md`.** Billeder: `stile/seks-nye-stile.jpg`. Brugeren kan sige navnet eller nummeret.

**1. Mørkekammeret** (Ukendt Kunstner – Jesu Blod, 12 slag ved 120 BPM). POV: du ser dig selv udefra.

| Tekst | Det ser man |
|---|---|
| ÅH GUD, JEG PRØVER AT VENDE MIN SJÆL PÅ | fotoet af de to ligger som negativ i fremkalderen i rødt lys, og væsken bølger på slaget |
| VRANGEN | negativet bliver vendt og er nu et rigtigt billede. En bølge går ud fra midten |
| DE SI'R, SCENEN DEN ER DIN | det røde lys dæmpes, og forstørrerens hvide lys rammer de to som et spot på en scene |

**2. Køleskabet** (Benny Jamz – Kold Sport, 12 slag). POV: dit hold er iskoldt.

| Tekst | Det ser man |
|---|---|
| OG DET' EN | Samsung-dør med coveret som magnetfoto og en huskeseddel. Den går op, og lyset vælter ud |
| HOLDSPORT | elleve ægte Faxe Kondi med rygnumre står som et holdfoto med bold |
| DET' EN KOLD SPORT | rim kravler op ad dåserne på *kold* |
| JA, VI' I TOPFORM | isen springer, og anføreren hopper frem |
| OG VI' I VORES EGEN LIGA | kameraet kører ned: på hylden under ligger B-holdet, bulet og tomt |
| DE KAN IKK' STOP' OS NU | døren vil lukke, men bolden ligger i vejen på *stop'* |

**3. TV-muren** (Sondergaard – Chat Freestyle, 16 slag). POV: hele Danmark ser med.

| Tekst | Det ser man |
|---|---|
| DE VIL ALLE VÆRE HER, CHATTEN | syv gamle fjernsyn tænder et ad gangen, og chatten ruller hen over dem |
| JEG' LIVE PÅ MIT SØNDERTHON | LIVE lyser rødt på tre skærme, og på to af dem løber tallet med seere op |
| EN VILD KARRIERE | der bliver zappet gennem hans covers og billeder, et klik pr. slag |
| DET' MIG | de syv skærme bliver til ét ansigt: øjne, smil og hage på hver sin skærm |
| HELE DANMARK DE SNAKKER OM | et bykort pr. skærm: Esbjerg, Brande, Aalborg, Aarhus, Odense, København |

**4. Vandpytten** (D1ma – Moonlight, 12 slag). POV: du venter på det opkald.

| Tekst | Det ser man |
|---|---|
| VI DANSER KUN I MOONLIGHT | husene og månen ses kun som spejling i pytten, og månen danser i takt |
| BABY, JEG RINGER | telefonen på asfalten ringer og ryster, og der kommer ringe i vandet |
| FØRST, NÅR DU ER DERHJEMM' | ét vindue i spejlingen tændes varmt på *derhjemm'* |

**5. Sandet** (Gilli, Kesi, Sivas – Rica, 10 slag). POV: chaufføren kører mod lufthavnen.

| Tekst | Det ser man |
|---|---|
| SIGER TIL MIG, DER SKAL FART PÅ | polaroids af de tre i sandet under palmeskygger. Et flys skygge suser over på *fart på* |
| BOGOTÁ, MEXICO, FIJI, PARIKIA | et boardingkort lander for hver by. Avianca og Aeromexico har deres rigtige logo, de to andre er uden mærke |
| "¿COMO TE LLAMAS?" "SI, KIKO HARERRA" | et navneskilt med "Hola, me llamo" lander og bliver skrevet på med tusch |

**6. Søgelyset** (Ukendt Kunstner – Mand over bord, 8 slag). POV: skibet sejler uden dig.

| Tekst | Det ser man |
|---|---|
| JEG PRØVER' DRUKNE MINE SORGER | lyskeglen finder ordet *sorger*, som flyder på vandet, bliver vådt og synker |
| SÅ DE RÅBER "MAND OVER BORD" | redningskransen flyver ind i en bue og rammer vandet på *bord* |
| MEN JEG' IKKE EN MATROS | en matroshue lander i lyskeglen |

**Overgange (seks forskellige, hver lavet af scenens eget lys):** lampen slukkes, og køleskabsdøren går op · billedet klapper sammen som et gammelt fjernsyn · sne på skærmen · rap opad fra asfalt til sand · en skygge kører ind over sandet og bliver til havet · søgelyset rammer linsen og bliver til mørkekammerets røde lys (loopet).

**Tal:** hver sang ligger på hele slag af sig selv, så klippene passer med 0,0 ms forskel mellem lyd og billede (målt tre steder i alle seks). Lydene glider over i hinanden på 12 millisekunder præcis på slaget, alle sat til samme styrke (−12,7 LUFS).

**Rettet under kontrollen:** månen smeltede (bølgen i spejlet fra .92 til .62), fjernsynet slukkede for langsomt (.25 → .175 s), kornet var kraftigere end i referencerne (× .68), og en gammel linje stod oven i den nye (den forrige skal være væk 0,1 s før).

## AW. Skyggehånden: hele filmen er skyggerne af to hænder på en solbeskinnet væg ("Benny Jamz, Gilli, Kesi – Hajde", ny idé, 2026-12-24)

Kode: `template/lys/skygge/` (motoren, `README.md` og `oversigt.jpg`) og `template/lys/skygge/hajde/` (filmen). Lyd, opsætning og mp4: `hajde/` i repoet.

**Idéen i én sætning:** "Tag min hånd": hele videoen er skyggerne af to hænder på en væg i solen. Lyset viser, hvor vi er, hænderne spiller hver linje, og skyggerne kan røre ved rigtige ting.

**Hvorfor den virker:** sangen begynder med "Tag min hånd" og ender med "min dronning og mig". To hænder kan være alt det, der står imellem: en fugl, et fly, en hund, en snakkende mund, to der går. Seeren gætter med på hver linje, som når man laver skyggefigurer derhjemme. Der er kun væg, lys og skygge, så teksten står helt rent. Farven er coverets lyserøde solnedgang, og den fylder først billedet, når sangen når til hende.

| Linje | Lyset | Hændelse på ordet |
|---|---|---|
| Tag min hånd | morgensol gennem et vindue, palmeblade | to hænder griber hinanden på *hånd* |
| lad os rejs' væk, rejs' væk | samme | hænderne bliver til en fugl, der slår med vingerne på hvert ord og flyver ud ad ruden på det sidste *væk* |
| Jay Sean | persienne | en skyggefinger trykker play på en rigtig iPhone med Spotify og det ægte "Ride It"-cover |
| lad hende ride it, ride it | solens net gennem vand | hånden rider på en bølge, som når man holder den ud ad bilvinduet |
| Kærlighed, ka' ikke sig' nej til | sol gennem et træ | hænderne danner et hjerte, og hullet fyldes med lyserødt; så siger fingeren nej, nej |
| Ind i flyet | mørk kabine | rullegardinet skubbes op, og en Turkish Airlines-vinge ses i solen |
| bar' hajde, hajde (hajde) | tre ovale vinduer vugger på væggen | fingrene ruller ind: kom, kom |
| Baby, mama, ved hvad hun får | persienne i eftermiddagssol | et rigtigt Rolex glider ned om skyggens håndled på *får* |
| Varm blod, flydende i ovnen | glød gennem en rist på hvide fliser | IKEA-termometret stiger til 250, og fingeren brænder sig på *ovnen* |
| Bar' sov, vi ta'r den i morgen | nat, så solopgang | fingeren slukker på kontakten på *sov*, og bogstaverne lyser i mørket; solen kører op over væggen på *morgen* |
| Godfather, ingen Corleone | en spot på en hvid mur | hånden holder et marionetkors, og bogstaverne hænger i snorene; to fingre klipper CORLEONE ned |
| Baby, du' en velsignelse | kirkevindue med lyserødt glas | hænderne foldes, og lyset går op |
| Du' min bedste ven, holder mig smilende | vindue | to lillefingre hægtes i hinanden på *bedste*; et foto af to af rapperne bliver tapet op på *smilende* |
| Den måde du' loyal, ingen andre viser det | sol gennem et træ | en skyggehund gør på slaget, og hendes hånd klapper den |
| Al' problemer … i 10'erne | vindue | en rigtig vægkalender bliver revet af: 2016, 17, 18, 19 og så 2020 |
| Hvor vil du hen? Der ingen begrænsninger | fængselstremmer | hænderne tager fat og bøjer tremmerne, og palmerne er udenfor |
| Du ka' få min ringefinger, andre får min langefinger | vindue | en guldring glider ned over fingeren; så knyttes hånden, og langefingeren ryger op |
| Snak til mig, kom og ha' det rart | en lampe, så discokugle | to hænder snakker som munde; på *rart* tænder kuglen, og de rører hinanden |
| Klar til at gå hel' vejen med dig | morgensol | to par fingre går side om side på en hylde |
| jeg har set nogen piger før dig | en filmramme af fingre | tre profiler glider forbi, én pr. slag |
| Men aldrig … en kvinde som dig | hun er der alene, og lyset bliver lyserødt | hans finger løfter hendes hage på *dig* |
| En der' loyal, når du kender mine fejl | vindue | to knytnæver mødes på *loyal*; væggen revner gennem ordet FEJL, og hun sætter et rigtigt plaster på |
| det' min dronning og mig | solnedgang | en guldkrone lander på hendes skygge på *dronning*, og de mødes næse mod næse på *mig* |
| (slut) | solnedgang → morgen | tre billeder af rapperne og coveret skinner ind gennem hver sin rude. Hånden laver tommel (LIKE), trykker på en rød knap (FØLG) og skriver "hajde!" på en gul seddel (SKRIV). Så bliver det morgen, og hænderne kommer ind igen: loop |

**Overgange (20, og de sker alle i lyset):** persiennen lukker, vand stiger, en hånd fejer forbi linsen, en sky glider for solen, lyset kommer nedefra, lampen blinker, spot, mørke, døre går op, blade, et kalenderblad flyver hen over linsen, tremmerne skydes til side, et spot vokser, discoblink, filmramme, et palmeblad. Navnene står i `gaa()`.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Tre ord nåede næsten ikke at stå** ("mødt" 0,05 s, "mig" og "hen?" 0,1 s), fordi linjen var delt i to blokke lige der. Mål hvert ord: tid fra ordet til linjen går væk eller overgangen begynder. Under 0,25 s skal rettes. Lad helst hele linjen blive stående.
- **Hovederne skal være små nok til, at næserne ses** (412 og 438 px), og de skal vende rigtigt: 90 er mod højre.
- **Tomlen op:** en højrehånd fra siden peger nedad, hvis den ikke spejles. Se figuren, før scenen bygges.
- **Rå mursten tog al opmærksomheden** (look-tjek: 0,06 i ro). Større sten og 60 % sløring gav roen tilbage.
- **Knappen til FØLG lå under den gule seddel.** Ryd bordet 0,2 s før den næste ting kommer.
- **Skift placering for vandmærket, og alt skal passe til det:** termometer og ur blev flyttet, så RAPFRADK stadig kan læses.
- **"mig" blev holdt ind i næste omkvæd i sangen.** I loopet fik ordet en rumklang og to ekkoer på slaget af stemmesporet, så det klinger ud i stedet for at blive klippet.

**Regler for stilen:** kun skygger og rigtige ting, aldrig en tegnet hånd. Højst én ting i farver ad gangen. Rapperne er altid et billede: et print med tape eller et lysbillede i ruden. Ét stillbillede må være fra Blender (her kronen). Skrift: Anton som sort maling, nøgleordet i coverets lyserøde.

## AX. Opslaget: et opslag med 17 strimler på en mur om natten, og alt sker med papir ("Quando Rondo – ABG", ny idé, 2026-12-24)

Kode: `template/lys/opslag/` (motoren `papir.py` og `README.md`) og `template/lys/opslag/abg/` (filmen: `motiv.py`, `ord.py`, `film.py`, `lyd.py`, `opsaet.py`). Lyd, opsætning og render: `abg/` i repoet.

**Idéen i én sætning:** ABG betyder "anybody can get it", så filmen er et opslag på en mur om natten med 17 strimler, som alle kan rive af. De 17 strimler er også "seventeen times", og på "my clip filled up" får opslaget sine 17 strimler igen. Det er første billede, så filmen går i ring.

**Hvorfor den virker:** ét sted, ét kamera og ingen klip. Alligevel er der noget nyt på hver linje, fordi papir kan så meget: det kan smækkes op, vendes, tegnes på, glide, brænde, krølles, synke, få huller, rives af, blæse væk, blegne og blive skrevet på. Rapperen er rigtige fotos kørt gennem en kopimaskine. Kold mur, varm gadelampe og én neongul.

| Linje | Hvad der sker med papiret |
|---|---|
| Ray Bans, this shit just don't seem right | solbriller tegnes på fotokopien med tusch; på *right* springer hæfteklammen, og opslaget hænger skævt |
| All my n***as chase bands | vinden vender arket, og på bagsiden griner han med guldtænderne; danske sedler flyver forbi |
| at the green light | gadelampen skifter til grøn på *green* |
| what it be … slide on 'em | et gult spørgsmålstegn; billygter fejer over muren, og arket glider med |
| Hop out on they street, put that fire | Jumpman hopper; et foto af en gade smækkes op og brænder fra bunden på *fire* |
| We gon' ride … slide | bilen kører ind på arket med drejende hjul; så skrider hele arket ud |
| Leeky in the backseat, big four-five | bagruden set bagfra, lyset i kabinen tænder på *backseat*; et 4-tal og et 5-tal smækkes på |
| Quit all that flexin' … with it | 4 og 5 krølles til kugler og falder; et Rolex, der får stemplet FAKE på *with* |
| Catch his ass down bad … fitted | uret glider ned ad muren; en New Era-kasket får ét hul på *fitted* |
| A B G, anybody can get it | tre store ark smækker på bogstaverne; strimlerne bliver revet af. Anden gang bliver hele muren klistret til |
| Quit all that flexin' … ridin' | et vindstød tager alle 25 ark; hjulene triller fra bilen, og den står på klodser |
| in the streets … he lyin' | LOST: STREET CRED; næsen vokser ud af arket som en gul strimmel på *lyin'* |
| Glock 21, seventeen times | 17 huller, ét ad gangen. Anden gang: 17 strimler rives af, mens tallet tæller op til 17 |
| made it off my block, graduated | kort over Savannah med nål på *block*; årbogsfoto, og studenterhuen tegnes på |
| pistol for Christmas … decorated | en gave, hvor papiret afslører formen; lyskæden tænder på *Christmas*, og pærerne springer på *decorated* |
| Never sober, always faded, overrated | man ser dobbelt; en kopi af en kopi af en kopi, der blegner; 1,0 af 5 stjerner |
| Mama told me … born to be hated | mors håndskrevne seddel, ord for ord, og *hated* bliver streget under |
| Instagram thuggin' … pull up | et opslag på Instagram med tre strimler: LIKE, FOLLOW, COMMENT; billygter kører op foran |
| Hollow tips filled to the tip, my clip filled up | hjertet i LIKE fyldes til spidsen; det første opslag kommer på igen, og de 17 strimler sætter sig én for én |

**Overgange:** papir over papir. Samme bevægelse kommer aldrig to gange i træk: vend, smæk, glid, hop, brænd, skrid, krøl, synk, tapetser, blæs, pust til siden, fald.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Muren tog for meget opmærksomhed** (look-tjek: detaljer 0,149 mod 0,075). 58 % sløring i farven, svagere fuger, mørkere træ og tre rester i stedet for syv gav 0,099 og fik papiret til at lyse.
- **Ni ord stod under 0,25 s**, fordi næste linje kom oven i. `hold=` i `ord.py` lader sidste række stå, til næste linje skal bruge pladsen. Nu er det korteste ord 0,24 s.
- **Strimlerne manglede i slutningen**, fordi blafren bruger tid minus hele filmen (så løkken passer), og "hvornår" stadig var sangtid. Bland ikke de to ure.
- **Frilagte fotos mister håret i en fotokopi.** Brug fotoet med baggrund.
- **`farve=sort` på et logo med flere lag bliver en klods.** Lav toneren af logoets egne farver (`logo_ton(..., ens=False)`).
- **Hjul i en kopi skal tegnes med hvide eger**, ellers er de sorte skiver, og man kan ikke se dem dreje.

**Regler for stilen:** aldrig huller, ild eller flænger i rapperens billede. Våben kun som tryk eller gave, aldrig i en hånd. Alt, der tegnes på et foto, er tydeligt tusch.

## AM. Træsnit-motor (klar, endnu ikke brugt i en video)

Kode: `template/traesnit/` (`ts.py` = farver, streg og tryk på washi-papir; `fig/` = figurer og tøj fra Blender lavet om til streg). `press()` trykker flade farver (C) og sort stregblok (K) med årer, ujævn farve og forskudte plader. Brug den, når lodtrækningen giver `haandvaerk`, og sangen kan bære et gammelt japansk eller nordisk træsnit.

## AZ. Tre hele videoer bygget direkte efter tre referencer (Lamin, Node og Branco, 2026-12-24 aften)

Lavet, da brugeren om nummer 7-12 skrev: "NEJ LAV PRÆCIS SÅEN I DEN STIL SOM VIDEOERNE OGSÅ LAV IGEN". Udseendet er referencens, og sangen, billederne af rapperen, idéen pr. linje og vandmærket er vores egne.

| Video | Efter | Kode | Længde |
|---|---|---|---|
| **Lamin – 100 %** (Projektoren) | R2 Gadepenge | `template/lys/projektor/eksempel/lamin.py` | 30,0 s, 64 slag, 22 billeder |
| **Node – Pull Up** (Revet fotokopi) | R7 Top Boy | `template/lys/fotokopi/eksempel/node.py` | 28,8 s, 64 slag, 16 sider |
| **Branco – Ingen introduktion** (Lysbordet) | R11 Holy Moly | `template/lys/lysbord/eksempel/branco.py` | 34,3 s, 80 slag ved 140 BPM, 24 stop |

**Node, linje for linje:** PULL UP = hans bil kører ind foran ham · DEN PÅ SIG = gul ring om lommen · TO OP = hænder med to fingre, én pr. gang · PULL-PULL UP = forlygten blænder · DESIGNER = poser med Gucci, Louis Vuitton, Balenciaga og Prada · SKRUG OP = volumenknappen fra 3 til 11, og så tape med "NABOEN KLAGER" · STEN FRA DOLCE GABBANA = diamant med mærkeseddel · FRI MARIJUANA = protestskilt · DOMINICANA = fly, palmer og boardingpas SDQ → CPH · FLOUS = 1000-kr.-sedler · CHRISTIAN DIOR = mærket bliver syet på · SLÅR = kæmpe hånd på siden · JEG GI'R HVA' JEG FÅR = to pile i ring, og bagefter en chat. Loop: bilen kører ud, og første billede er det samme uden bil.

**Branco, linje for linje (verset synges to gange, og der er nye billeder anden gang):** HOPPER UD = han hænger ud ad bilruden / en åben bildør · FIRE GANG' FIRE'N = en grøn Defender · FIRE BRØDRE = vennerne fra hans egne videoer · 9'ERE = patroner · 15 LANGE ÅR = 15 røde streger hen over cellen, fem ad gangen / et timeglas · 15 HURTIG' SKUD = luppen suser hen over filmstrimlen (skud = fotos) · STILLE OG ROLIGT = skak / ham ved vandet · FAMILIEN = hånd i hånd / gamle familiefotos · GLEMMER = forglemmigej / billedet på diaset brænder ud og bliver hvidt · FRYGTEN I DERES ØJNE = pupillen vokser · HVA' DE SI'R = han peger / en leopard brøler og bliver streget ud · HJØRNET, INGEN BØRN = et tomt kryds med rød ring · FIND' SIN SØN = zoom ud over hele bordet, og luppen leder, mens LIKE, FØLG og SKRIV kommer · FINDE MIG SELV = luppen lander på ham i det første billede, og dér er loopet.

**Rettet undervejs:** pupillens og fingrenes form, ansigter bag laps, sort kant under et afskåret foto, grå huller i filmen (skygge nedenunder), luppen skudt lidt ved siden af motivet, "dag" og "nat" byttet om. **Takt:** sporingen gav 0,437 s pr. slag, men sangen er 140 BPM (0,4286). Mål altid med autokorrelation over 13, 27 og 34 s, før loopet vælges.

## AY. Seks stile til med rigtigt lys, nummer 7-12 (seks korte scener på brugerens egne sange, 2026-12-24 aften)

Lavet, da brugeren sendte de 16 referencer igen med ordene "kan du lave sådan nogen her som alle de her videoer" og uden en sang. Seks sange, der ikke var med i §AV, i ét klip på 35,8 s. **Koden er `template/lys/eksempel2/`**, billeder: `stile/seks-stile-7-12.jpg`.

**7. Fotoautomaten** (Branco – Ingen introduktion, 14 slag ved 138 BPM). POV: I kunne aldrig nøjes med ét billede.

| Tekst | Det ser man |
|---|---|
| HOPPER UD AF FIRE GANG' | automatens lomme helt tæt på. Den første strimmel med fire billeder falder ned på *fire*, og blitzen lyser |
| FIRE'N FIRE BRØDRE | kameraet kører ud, og tre strimler mere falder ned, én pr. ord: 4x4. Tælleren siger 1, 2, 3, 4 |
| FIRE F*CKING 9'ERE MED MIG | tælleren springer til 9, og fire hylstre triller ned i lommen |
| KA' TA' 15 LANGE ÅR, 15 HURTIG' SKUD | tælleren siger 15, og så løber den fra 1 til 15 på blitzene |

**8. Overheaden** (Gigis – Gertrud, 12 slag). POV: den ene lærer, der troede på dig.

| Tekst | Det ser man |
|---|---|
| OG JEG FIK ALTID 02 | planchen "Abdi 8.B" på væggen, og 02 bliver skrevet ud for dansk, matematik og engelsk |
| MEN GERTRUD | skyggen af en hånd med en tusch streger alle tre ud |
| HUN GA' MIG 10 | hun skriver 10 med rødt og en ring om |
| HUN SAGDE "ABDI DU MÅ IKK' END' PÅ GADEN" | fingeren vifter som skygge på *må ikk'*, og hendes navn bliver skrevet nederst |

**9. Vaskemærket** (Lamin – 100 %, 16 slag). POV: når nogen spørger, hvordan du har det.

| Tekst | Det ser man |
|---|---|
| SVÆRT AT FORTÆL' HVORDAN DET FØLES | mærket i trøjen: "Hvad er du lavet af?" Vasketegnene kommer på slagene, og stoffet bølger på *føles* |
| OM JEG VIL GØRE DET IGEN? | "Vendes og bruges igen" og det sidste vasketegn |
| HUNDREDE PROCENT | nålen syr *100* og så *%* med rød tråd |

**10. Forstærkeren** (Node – Pull Up, 12 slag). POV: naboen banker på væggen.

| Tekst | Det ser man |
|---|---|
| PULL-PULL UP, PULL UP | anlægget tændes på første ord, og viserne følger sangen |
| GI'R-GI'R DEM BAR' DESIGNER | Dior, Gucci, D&G og Prada tændes som fire knapper |
| SÅ SKRUG OP (fire gange) | knappen drejer to tal pr. gang, fra 3 til 11, og viserne ryger i det røde. Til sidst brænder lyset ud |

**11. Skrivemaskinen** (Will – Sætter Sig Fast, 10 slag). POV: overtænker klokken 03.14.

| Tekst | Det ser man |
|---|---|
| ER DET SOM OM DE SAMME SPØRGSMÅL | "hvad gemmer du?" (sangens første linje) bliver skrevet igen og igen, to slag pr. linje |
| SÆTTER SIG | vognen står stille, og bogstaverne rammer det samme sted |
| FAST | fem typearme sidder fast i hinanden |

**12. Dråbebrevet** (Zira – Jovina, 12 slag). POV: brevet, hun aldrig sendte.

| Tekst | Det ser man |
|---|---|
| UH, FOR HUN VILLE GRÆDE EN | en dråbe pr. slag på et brev i blåt blæk. Hver dråbe forstørrer det, der ligger under |
| SØ FOR MIG | dråberne løber sammen, og vandet stiger op over brevet |
| JEG TROR HUN KU' DØ FOR MIG | blækket er opløst, og hele søen er blå |

**Overgangene er scenens eget lys eller bevægelse:** blitz → projektorens firkant, lampen slukkes → lampen over stoffet, rap til siden → anlægget, for meget strøm → hvidt papir, arket rives op → brevet, solglimt → blitz (loop).

## BA. De 16: ét klip på 10 sekunder præcis i hver af brugerens 16 referencer (2026-12-25)

Lavet, fordi brugeren skrev: "du skal lave alle de 16 ikke kun 3 også gem dem ned alle sammen" og "også lav kun såen 10 sec klip af alle de 16". Udseendet er referencens. Sangen, idéen pr. linje, billederne af rapperen og vandmærket er vores. Oversigten med mål er `references/de-16.md`, koden er `template/lys/de16/`, og arket er `stile/de-16.jpg`. Tal i parentes er sekunder.

**1 Plakaten** (efter 2 Steppers · Michael Williams – Stepper · 10,0): BRÆKKER HENDE NED SOM EN KITKAT = skoen træder pladen midt over · HVEM ELLERS STEPPER SOM OS = tre silhuetter foran en rød cirkel under lampen · UH UH UH HU = skoen går ned ad trappen, et trin pr. ord · GIDER IKK' GENTAGE = gentag-knappen på mobilen bliver streget over · DER' KUN MIN GUAP PÅ AGENDAEN = tre punkter på listen, alle er guap, og sedlerne stikker op · STEPPER SOM OS = hele gaden går i takt, og skoen træder ned (loop).
**2 Neonbyen** (efter den maskerede figur · S1 – Halloween · 9,8): figuren står stille, byen skifter: LØJ TIL DEN B*TCH = den lange næse · BAD B'S = to B'er af neon · FOR KISS'N TELL = læber, hængelås · TÆNDER CALIWEED = grøn neonplante, grøn by · DEMONER SIDEN START OKTOBER = små horn i mørket og kalender 1. oktober · HALLOWEEN = orange måne og flagermus, og masken bliver et græskar · FINESHYT, DU SÅ FIN = omrids i neon ved siden af (loop).
**3 Duggen** (efter det duggede spejl · Gilli – Tidligt op · 10,2): øjnene i en fri stribe · LA' MIG VÆRE ALEN' = skrevet med finger, det løber ned · F*CK FALSKE MENNESKER = tre glade ansigter, som bliver vendt til sure · F*CK PENGE = seddel klistret på glasset · INGENTING AT FORTÆLLE = munden i striben og en tom taleboble · JEG HAR GENNEMSKUET = hånden tørrer det hele frit, og rapperen står der · dampen dugger til (loop).
**4 Tanken** (efter Blændet af Penge · Nik & Jay – Hot · 11,5): 21 ÅR = displayet tæller til 21,00 · BRÆNDER BENZIN AF = literne løber · PÅ H.C. ANDERSENS BOULEVARD = gadeskiltet på standeren · EN PIGE SPØRGER OM ET LIFT = papskilt "LIFT?" · COOL MED MIG = solbriller på pappet · SÆDET TILBAGE, VINDUET NED = bilen ved siden af · VOLUMEN OP = displayet bliver til lydstyrke · SOMMERLUFTEN IND = tilbage til displayet og skiltet (loop).
**5 YouTube 2012** (efter Ukronede Konger · TopGunn – Nik & Jay · 10,1): hele billedet er siden. PIGERNE VIL HA' VORES AUTO = en flok lyserøde msn-figurer løber efter bilen · FOR MIG OG BENNY = to udklip på en grøn eng · VI' DE NYE = en stjerne som i WordArt · NIK & JAY = skrevet i Paint med musen · SE SOLNEDGANGEN = solen går ned i afspilleren · kommentarerne under videoen siger LIKE, FØLG og SKRIV (loop).
**6 Billedbogen** (efter Branco Cypher · ZK – Drama i gården · 8,6): rødt tæppe op · DRAMA I GÅRDEN = skygger slås i en lyskegle, og drengen i vinduet ser det · opgangen kigger med · ZK HAHA = teatermasken vender fra trist til glad, delt sort og hvidt i lyskeglen · HAN DRØMT' OM AT HUL' = drømmeboblen er et hul · LAMBORGHINI = bilen med dørene op · tæppet lukker (loop).
**7 Muren** (efter Jer · Benny Jamz – Outside · 10,7): PÅ DET HJØRNE, HVOR VI STOD LÆNGE = gadeskilt og ur, viserne løber · OM DET REGNVEJR = hele billedet bliver koldt, og den røde paraply springer op · ELLER SOLSKIN = solen drejer og farverne bliver varme · HVOR' DERES HJERNE, HOVED HENNE = savnet-plakat med en hjerne · SVÆRT FOR DEM AT FORSTÅ = tavle, hvor regnestykket ikke går op · DE' IKK' UDENFOR, DE' INDENFOR = døren med tremmer og en fodlænke, der blinker (loop: alt dykker ned bag muren).
**8 Projektoren** (efter Gadepenge · Lamin – 100 % · 9,4): de sidste 20 slag af hele videoen (§AZ). HUNDREDE PROCENT = tælleren til 100 i en gammel filmnedtælling · SVÆRT AT FORTÆL' = tape over munden · FØLES = han falder i blåt vand · GØRE DET IGEN = billedet spoler tilbage. Lampen går ud og bliver tændt igen (loop).
**9 Persiennen** (efter Jalousi · BEKO – Fængselsbrev · 10,9): MIN BROR = striber på væggen · NÅR DU UDE, VED DU AT JEG HAR DIG = brevet i karmen, skriften kommer frem · SOLEN SKINNER = persiennen forfra med solen bag · DE NÆSTE FIRE SOMRE = lyset fra vinduet med tremmer kører fire gange over væggen, og hver gang bliver der ridset en streg · DIN SØSTER ER BLEVET ÆLDRE = målestregerne på karmen vokser · persiennen lukkes og åbnes (loop).
**10 Lysbordet** (efter Holy Moly · Branco – Ingen introduktion · 10,3): de sidste 24 slag af hele videoen (§AZ). Luppen begynder på ham, leder hen over filmstrimlerne og finder ham igen (loop).
**11 Navy streg** (efter For Livet · Merro8 – Love Over Money · 9,1): DEN HER = et rigtigt kassettebånd, og kameraet kører ind i hjulet · HAM PÅ GADEN = manden i en ravgul lyskegle · NI TIL FEM = kontorvinduet, og viserne løber fra 9 til 5 · HVER DERES MÅDE = otte vinduer, der tændes ét ad gangen, med hver sin ting · RO I DET = én mand ved vandet under månen · ALLE MIN' BRØDRE = flere vinduer lyser op · FÆNGSLET = det sidste vindue får tremmer, og ordet er det eneste røde (loop: kast tilbage til båndet).
**12 To telefoner** (efter "De kan få 10 gange" · D1ma – Offline · 11,1): JEG VAR OFFLINE = Nokia og iPhone ved siden af hinanden kl. 04.12 · DA DU RINGEDE = iPhonen lyser op med et opkald · IKK' ENGANG VÅGEN = kameraet glider over til sengen med Z'er, og Nokiaen ryster på natbordet · MIN' FEJL = Nokiaens skærm er næsten tom · DIN TRIP = beskederne bølger, og skærmen smelter · STRIDE MOD = opkaldet igen (loop).
**13 Natlejligheden** (efter Højhuset · Larry – 16 · 8,6): HVORFOR TA' 16 = 16 streger på væggen under lampen, én lille gruppe ad gangen · LÆG' 16 = stregerne bliver til 16 takter på et lydspor · LÆNER MIG TILBAGE = silhuet i stolen foran byen · TÆLLER SKEJSEN = sedlerne flyver fra hånden · TILBAGE I STUDIET = mikrofonen, og REC lyser rødt · GEJSTEN = den gløder indefra · TASKEN ER PAKKET = tasken lukkes · INGEN SLANGER = slangen kravler væk (loop: lampen tændes).
**14 Revet fotokopi** (efter Top Boy · Node – Pull Up · 10,4): de sidste 24 slag af hele videoen (§AZ), fra FLOUS til slutkortet, som bliver revet af, og FLOUS ligger nedenunder (loop).
**15 Grøn ild** (efter Frk. Escobar · Lamin – Enzym · 9,4): tændstikken tændes over blankt gulv · KØRER TILBAGE IND TIL BYEN = bilen er grøn ild og spejles, og byen er gnister · HUN VIL GERN' BLANDE ENZYM = en hånd af ild hælder i kolben, og den bliver orange · JEG' LIGE HENDES TYPE = kvinden af ild hvisker til stenmanden, og revnerne lyser op · MEN = vinden tager hende · PÅ SKYEN = han ligger på en rigtig sky over byens lys (loop: mørkt, og tændstikken er der igen).
**16 Bagruden** (efter Carmon 47 · Jamaika – Sugo · 10,3): fotoet stort foran ruden. PÅ BLOKKEN = gadeskiltet BLOKKEN og husene · C*SINO, ALL IN = 1000-kr.-sedler flyver ud på vejen · TASK FORCE = politibiler dukker op med blåt lys · STOP DEM, STOP DEM = politiets stopspade, én pr. gang · GØREMÅL = huskeseddel på ruden, der bliver krydset af · RYKKER NARKO = politihunden kigger ind · SIRENER HYLER = blåt lys i kabinen · DER' FART PÅ DEM = DIN FART 187 (loop: vejen er 72 m og gentager sig).

## BB. Magneten: rapperne, bilen og ordene er jernspåner, der samler sig om en rød magnet ("D1ma, Vc Barre – Come my Way", ny idé, 2026-12-24)

Kode: `template/lys/magnet/` (motoren, `README.md`, `start.py` og `oversigt.jpg`) og `template/lys/magnet/come_my_way/` (filmen). Lyd, opsætning og mp4: `come-my-way/` i repoet.

**Idéen i én sætning:** "Come my way" er en magnet. Alt kommer hans vej: pengene, blikkene og politiet.

**Hvorfor den virker:** en magnet har to poler, og sangens første linje er netop to poler: *Ena dan älskad, andra dan hatad*. Den ene trækker ansigtet sammen, den anden skubber det fra hinanden. Resten følger af sig selv: to ens poler er *ingen besties*, tre magneter mere er *fordobling*, hesten løber efter magneten på *I make 'em run my way*, og "man er made in stars" er bogstaveligt rigtigt, for jern bliver lavet inde i stjerner. Der er kun ét bord, én lampe og én rød ting, så teksten står rent.

**Udseende:** en sort gummimåtte under én varm lampe. 170.000 spåner i gråt, magneten i rødt, og rigtige ting klippet fri oven på. Rødt er den eneste accentfarve. Magneten er den eneste ting fra Blender.

| Tid | Linje | Hvad der sker |
|---|---|---|
| 0,2 | Ena dan älskad, | magneten fejer op over bordet, og Vc Barres pressefoto samler sig af spåner |
| 1,2 | andra dan hatad | magneten vender polerne på *hatad*, og ansigtet bliver skubbet væk |
| 2,1 | Tur för boom, pow, skallarna rakad | to poler slår ned på *boom* og *pow*, og spånerne står som stråler; et kranie i krom med afrohår får håret revet af på *rakad* |
| 3,8 | Fuck att va snäll, han ska dö, vadå skadad? | en smiley af spåner; bordet rystes på *dö*, og den er død; et plaster på *skadad* |
| 5,5 | Free brorsan, | magneten tager håndjernene |
| 6,2 | ey, brorsan blev jagad | én stålkugle bliver jaget gennem en bane af ni andre |
| 7,2 | är uppe i Stockholm, de vet vem som gäller | redningskransen "Stockholms Hamnar"; så Sveriges tre kroner, én pr. ord |
| 9,0 | Fick den att-, nu det Henny de häller | en flaske og et glas; Hennessy-etiketten smækkes på *Henny*, og flasken hælder spåner på *häller* |
| 10,8 | Empatilös, bror, kanske det stämmer | magneten river hjertet ud, og hullet står tilbage |
| 12,5 | Brorsan, jag kör när de andra, de väller | en Mercedes af spåner med tændte lygter; på *väller* vælter det hele ned |
| 14,2 | Vi tænker fordobling, fordobling | én magnet, to, fire. Feltlinjerne er ægte og skifter hver gang |
| 15,3 | siden køreskolen, har ikk' trådt på en kobling | tre pedaler; magneten river koblingen af på *kobling* |
| 17,0 | Automatisk, g'ir dem noget at fuck' med | magneten trækker gearet P-R-N-D, og bordet begynder at køre |
| 18,8 | Alle vendt' øje, fra sekundet vi trådt' ind | 30 rulleøjne drejer sig mod magneten, når den kommer ind |
| 20,5 | Soixante trois, skwa skwa skwa | 6 og 3 og AMG i krom, med et stød i spånerne for hvert ord |
| 22,3 | Push til' start, man er væk herfra | ENGINE START STOP bliver trykket ind på *start*; baglygter og to dækspor på *væk* |
| 23,8 | Ma kat fhamsh kil hmar | et æsel af spåner vipper med ørerne på *hmar* (arabisk for æsel) |
| 25,1 | Oh my God, deep in space | M101-galaksen drejer; kameraet dykker ind i kernen på *space* |
| 26,5 | Man er made in stars | D1ma fra coveret "Tom Indeni" som silhuet, fyldt med stjerner |
| 28,1 | Ho-Ho-Hold up, vent lige | et stopskilt smækkes ned tre gange, og alt bliver hængende i luften |
| 30,0 | Hvordan er den bitch så sexy? | en rød stilet; nu er det skoen, der trækker magneten til sig |
| 31,9 | og hvordan er mands drip så heftig? | Vc Barres to vedhæng og et Rolex flyver op på magneten |
| 33,4 | Benefit bitches, ingen besties | et guldhjerte i to halve, BES og TIES. De er to ens poler og kan ikke komme sammen |
| 34,8 | Come my way, lacag they come my way | danske sedler flyver op på magneten (*lacag* er somali for penge) |
| 36,9 | I make 'em run my way, baby, come my way | Muybridges galopperende hest af spåner løber efter magneten |
| 39,0 | Lacag they come my way | kroner hænger i kæde under polerne, én mere for hvert ord |
| 40,4 | I make 'em run my way | Nike-såler træder i spånerne, ét skridt pr. ord |
| 41,5 | Come-come my way, lacag they come my way | coveret er revet over; et lyn samler det igen, ligesom på det rigtige cover |
| 43,9 | I make 'em run my way, baby, come my way | kort fra Stockholm til København; kuglerne triller langs feltlinjerne |
| 46,0 | Lacag they come my way | alt fra filmen sidder på magneten |
| 47,4 | Come my way | titlen i spåner: COME står først, så løber spånerne ned og bliver til MY og så WAY |
| 49,6 | I make 'em run my way … (Ay, Martin!) | LIKE, FØLG og SKRIV er tre stålplader, som magneten trækker ind, og på *lacag* kommer sedlerne |

**Loopet:** stålpladerne og de sidste sedler bliver trukket ud af billedet, og magneten er på vej ind igen fra nederste venstre hjørne. Det er første billede.

**Overgange:** elleve forskellige flyveture for de samme 170.000 spåner (`fej`, `sug`, `spraeng`, `fald`, `stig`, `ryst`, `hvirvel`, `dyk`, `bolge`, `ring`, `drys`). Der er ingen klip uden om ét: kraniet lander på et slag.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Hele bordet var fyldt med spåner, og det blev til gråt mudder** (look-tjek: "for lidt ro"). Spånerne blev samlet om tingen, løse spåner sat ned til en femtedel, og måttens riller gjort halvt så dybe.
- **Spånerne lagde sig i ringe om polerne i stedet for i buer mellem dem**, fordi de fulgte lysets kant. `Billede(..., s1=30)` følger nu kun feltet.
- **Teksten druknede i spånerne.** Hvert ord skubber dem nu væk, når det lander (`skrub` i `tekst.py`). Det ser ud, som om ordet også er en magnet.
- **Mercedesen kom frem i firkantede klumper med store huller.** De spåner, magneten rev ud af hjertet, blev holdt uden for billedet, til bilen var færdig. Nu slipper et billede sine spåner undervejs i skiftet (`tilstand` i `film.py`), så alle når frem. **Se tre billeder inde i hvert skift, ikke kun før og efter.**
- **Titlen blinkede sort to gange på 0,4 sekund**, fordi hele billedet fløj ud og ind for hvert ord. Nu bliver ordet stående, og spånerne drysser videre til det næste (`drys`).
- **Ét enkelt billede viste titlen midt i slutkortet, 0,27 s før loopet.** Loopet begyndte 7 tusindedele for tidligt, så billedet faldt mellem to skift. `come-my-way/enkelt.py` finder den slags; et kontaktark finder dem kun, hvis man er heldig.
- **BOOM og POW blev brændt helt hvide.** Lyset i spånerne blev ganget op i selve det gemte billede, så det lagde sig oven i sig selv for hvert nyt billede. Ét stillbillede så rigtigt ud, men filmen gjorde ikke. Motoren kopierer nu altid billedet først. `come-my-way/taet.py` finder den slags: den regner billeder om for sig selv og sammenligner med de færdige bidder.
- **Kun de ændrede billeder blev regnet om** (157 af 1.654) og sat ind i de færdige bidder. Det tog to minutter i stedet for syv.

**Regler for stilen:** alt, der ikke er af metal, er spåner; alt af metal ligger ovenpå og kan trækkes. Rapperen er altid et billede af spåner, en silhuet eller et tryk. Ingen våben i nærheden af dem. Skift aldrig accentfarve.

## BC. Indlæser: en bilannonce på en skærm, hvor billedet loader hele sangen ("Volkan – Bimmer Eller Benza", ny idé, 2026-12-25)

**Idéen i én sætning:** *Og vi venter*: hele videoen er en bilannonce, hvor billedet loader på ulideligt langsomt internet, og for hvert omkvæd bliver klodserne finere, til man endelig ser, om det er en bimmer eller en Benza. Så er den solgt.

**Lodtrækning:** skærm, afsløring, én tagning uden klip, kamera der kører sidelæns, ren skrift, coveret kun som farver, rapperen ikke med. Accentfarve: ravgul som et blinklys. Kode: `bimmer-eller-benza/kode/`, og motoren alene i `template/lys/skaerm/`. 55,2 s = 92 slag ved 100 BPM, 1656 billeder, ca. 7 minutter med fire processer.

| Tid | Linje | Det, der sker på skærmen |
|---|---|---|
| 0,0 | (slaget) | grove klodser og hjulet "Indlæser …", noten "POV: du venter på din drømmebil" |
| 0,5 | Hvis de ikke rammer millen i morgen | opsparingen løber mod 1.000.000 og stopper på 999.900: "Ramte ikke millen" |
| 2,6 | prøver de igen ugen efter | musen klikker *Prøv igen* på *igen*, og ugedagene tændes én ad gangen |
| 5,5 | Imens de deler poser i gården | delemenuen: *pose_01.zip* til *pose_04.zip* (en zip-fil er en lynlåspose), til "Gården" |
| 7,4 | sidder drengene inde i Vestre | det rigtige kort: tre prikker kører ind i den krydsformede bygning, tremmer smækker ned på *Vestre* |
| 9,2 | Drømmer om en bimmer eller benza | kameraet kører ud, og klodserne samler sig næsten til en bil |
| 11,2 | Efter 2-15, gider ikke ældre | "Årgang efter" ruller til 2015, en 316i og en C180 streges over og glider væk |
| 13,4 | Sørger for et hus til den ene af mine forældre | et hus loader færdigt på *hus*. Køber: *Mor*, og *Far* bliver grå |
| 16,1 | For den anden var der aldrig til at hjælpe mig | søgefeltet "Hjælp": *far* → 404, "Far blev ikke fundet" på *hjælpe* |
| 18,2 | Da jeg havde brug for ham ×2 | beskeder til Far: "Ikke leveret" to gange, "Sidst set: aldrig" |
| 20,6 | Har ikk' brug for ham til at leve mit liv | "Slet »Far«?", og der bliver klikket på *liv* |
| 22,7 | Og jeg får ikk' brug for ham ×2 | "Gendan »Far«?" *Nej* på begge *ikk'*, og "Spørg ikke igen" krydses af |
| 25,4 | Til at lære at elske mit barn eller viv | hjertet fyldes, en børnetegning tegner sig selv, og en ring kommer frem |
| 27,9 | Og selvom jeg har meget modgang | et fejlvindue pr. stavelse, og så tyve i en hale |
| 30,2 | Læner mig tilbage, tænder, gør mit hoved lam | kameraet læner sig tilbage, en lighter spejler sig i glasset og viser fingeraftrykkene, og så svømmer skærmen ("svarer ikke") |
| 32,6 | Ved du elsker biler, prøver på at gør' det sam' | "din bil" bliver kopieret til "din bil – kopi", og kopien er i klodser |
| 34,7 | Så jeg køber kun en bil for at outshine ham | *Køb nu*, "Kun 1 bil", og lysstyrken skrues op til 100 %, til forlygterne brænder igennem |
| 38,0 | omkvæd 1 | grove klodser, hjulet med Mercedes-stjernen: 44 %, "Resterende tid: 7 år" |
| 42,8 | omkvæd 2 | finere klodser, hjulet med BMW-mærket: 99 %, "Stadig 99 %" |
| 47,5 | omkvæd 3 | helt skarp BMW på *bimmer* og Mercedes på *benza*. På *venter*: SOLGT |
| 51,2 | (og vi venter) | LIKE, FØLG og SKRIV er annoncens knapper, og musen klikker på dem |
| 54,6 | og vi venter | siden genindlæses, og klodserne og hjulet er første billede igen |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Kortet blev hængende i omkvædet**, fordi vinduet lukkede for sent. Når kameraet kører ud, skal alle vinduer være lukket: luk dem i det øjeblik, kameraet begynder at køre.
- **De første klodser var for grove til, at man anede en bil.** 22 px i vers, 13, 7 og 1 i omkvædene giver en rigtig afsløring.
- **"TÆNDER" stod kun i 0,2 sekund**, fordi næste linje begynder lige efter. Korte ord skal stå i samme blok som linjen efter.
- **Lighterens flamme forsvandt foran de hvide vinduer.** Genskin i glas kan kun ses mod det mørke. Den blev flyttet over i den mørke side.
- **Rystelsen på slaget må ikke give bevægelsessløring.** Kameraets fart regnes uden rystelsen, ellers bliver hvert slag uskarpt.
- **Vandmærket står på y = 800** i hele videoen, for vinduernes tekst ligger midt i billedet.

**Regler for stilen:** hver ting er et vindue, en knap eller et billede på skærmen. Kun lighteren og røgen er ude i rummet, og de ses som genskin i glasset. Ravgult er det eneste, der lyser. Musen gør alt det, linjen siger, præcis på ordet.

## BD. 23 Kilo: alt i sangen bliver pakket ned i én kuffert på vægten ("D-Block Europe, Central Cee – Overseas", ny idé, 2026-12-25)

**Idéen i én sætning:** *Overseas*: man må tage 23 kg med, og alt, der bliver sagt, bliver pakket ned i én åben kuffert på check-in-vægten. Tallet stiger hele sangen og rammer præcis 23.0 på *no money to waste*: ingen overvægt, intet gebyr.

**Lodtrækning:** rigtige ting i rigtigt lys, tæller, kameraet står stille, teksten står på noget i verdenen (foret i låget), coveret kun som farver (petroleum, sort, brun), rapperne kun som tre polaroids fra musikvideoen. Lodtrækningen gav tørresnoren som medie, men den kan ikke bære en sang om at rejse. Accentfarve: displayets gule. Kode: `template/lys/kuffert/`. 56,5 s = 64 slag = 16 takter ved 68 BPM (sangen går selv videre til omkvædet, så loopet er musikalsk), 1694 billeder, ca. 7 minutter med fire processer.

| Tid | Linje | Det, der sker |
|---|---|---|
| 0,0 | (slaget) | en tom kuffert ruller op på vægten, 0.0 KG, noten "POV: you're moving overseas with 23 kg" |
| 0,4 | the year has just started … cribs overseas | kalenderen 1. januar, to små huse, pas og enkeltbillet LHR-AGP |
| 3,9 | givin' my lady some drivin' lessons … Jeep | hjerte, det engelske L-skilt, prisskilt £100,000 og Jeep-nøglen |
| 7,3 | see me in public, no photos | tre polaroids med blitz, som vender sig om: NO PHOTOS |
| 9,4 | privacy please | dørskiltet fra et hotel |
| 10,7 | sat on my f*ce … legs have gone weak | lyset bliver dæmpet, sovemaske, og to stiletter vælter på *weak* (neutralt, ingen personer) |
| 14,2 | bad, bad, see the jakes outside | mørkt med blåt lys fra siderne på hvert andet slag, to poser |
| 16,0 | flushin' the work down the toilet | et toilet lander i kufferten, posen hvirvler rundt og væk, tallet falder til 0.0, og hele billedet suges med ned |
| 17,7 | mad mad Richard Mille, a crib by the port, imported | Richard Mille, huset, en Maersk-container og stemplet IMPORTED |
| 21,3 | sad, sad | låget smækker, og den lukkede kuffert kører ind bag gummilapperne |
| 22,0 | if you knew the truth … awkward | røntgen: på *truth* ses det skjulte i containeren (NOT DECLARED), på *awkward* er det en badeand |
| 25,2 | get money … taught him | røntgen bliver vasket væk, anden ligger der, bundter lander, og bogen HOW TO GET MONEY |
| 27,9 | I love the trap, trap | en musefælde med et hjerte som ost. Den smækker, og på det andet *trap* knækker hjertet |
| 29,6 | quarter milli' on cars | £250,000 på displayet, og tolv nøgler regner ned (Lamborghini, Ferrari, Porsche, BMW, Bentley, Jeep) |
| 32,4 | put it aside, cop me a villa in Marbs | bundterne skubbes ud, varm sol og palmeskygger, villaen og et postkort fra Marbella |
| 35,5 | ten racks … on my dargs | ti bundter tælles på displayet, og to hundetegn lander |
| 39,2 | swervin' the Rona … masks | kun en lygte i mørket: mundbindet slingrer ind, og en strikmaske lander ovenpå |
| 42,7 | fill up the drum … spin it back … target | røntgen igen: patronerne fylder tromlen til 50/50, den drejer baglæns, og et rødt sigte låser |
| 46,2 | kitchen, whippin' … off-white with no garlic | sigtets cirkel bliver til skålens kant. Piskeriset kører, Off-White-trøjen lander, og hvidløget bliver streget ud og knipset væk |
| 49,6 | it's a carousel … flight is delayed | bagagebåndet drejer med fire kufferter, tavlen skriver teksten, og på *delayed* stopper det hele i rødt |
| 53,3 | go flex in my Rollie, no money to waste | låget åbner, LIKE, FOLLOW og COMMENT er bagagemærker, Rolex, sedler, og 23.0 i grønt |
| 56,1 | (loop) | den fulde kuffert kører ud foroven, og en tom følger efter på det samme bånd |

**Sådan er det lavet:** hver ting er fotograferet én gang i Blender lige oppefra i seks lys (`st/`), og numpy-motoren lægger lampe, glans og skygge på bagefter. Selve kufferten er to store stakke (bund og låg) plus ni vinkler af låget. Teksten er trykt på foret: den får stoffets eget lys og væv. Røntgen er regnet ud fra tingenes egne højder med tre slags stof (metal blå, organisk orange, plast grøn).

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Blankt metal set lige oppefra brænder ud**, fordi det spejler lampen. Dæmp alt over 0,34 i de seks lys (`_mat` i `verden.py`), så ligner det aluminium.
- **Foret skulle være mørkere, og båndet næsten glat.** Riller og struktur i baggrunden gav "for lidt ro" i look-tjekket. Mørk petroleum bag cremehvid tekst gør hele forskellen.
- **Bogstaver, der er lysere end 0,9, gløder som neon.** 0,66 af hvidt og halv glød er nok.
- **En ting set oppefra kan være umulig at kende i røntgen.** Anden måtte ligge på siden. Tjek silhuetten alene.
- **Hvide ting (sedler, trøje, skål) skal have 60-70 % lys**, ellers forsvinder trykket.
- **To kufferter på samme bånd giver det bedste loop:** afstanden skal gå op i båndets mønster (1920 = 8 x 240).
- **Se halvdelen af filmen i fuld størrelse, før den sidste render.** Fem fejl kunne ikke ses i halv størrelse: husene var hvide klodser, vandmærket forsvandt på hængslerne, nøglerne tonede ind som spøgelser, teksten blev sort mellem de blå blink, og gummilapperne lignede en skyline.
- **Tone aldrig en faldende ting ind.** Den skal være der helt fra første billede og have bevægelsessløring.
- **Sidste ord i linjen skal kunne ses.** Når næste linje begynder inden for 0,3 sekund, forsvandt *him*, *f\*ce*, *a\*\*e* og *drum* næsten med det samme. `_plads()` i `film.py` rykker det sidste ord op til 0,06 s frem og lader næste linje vente op til 0,15 s. Udtoningen er 0,05 s.
- **Blinkende lys må ikke slukke teksten:** hold lampen på mindst 0,95 mellem blinkene.
- **Vandmærket** skifter selv til mørkt på lys bund (`vandm` i `film.py`) og ligger på det roligste sted midt i billedet.
- **Et kø-script må ikke rettes, mens det kører.** To ting kom ikke med og måtte køres bagefter.

**Regler for stilen:** alt lander i kufferten præcis på ordet, og tallet følger med. Displayet må også tale (£250,000, 7 x 100.000, DELAYED). 1-3 ting ad gangen, og en ny lampe til hver linje: kold hal, dæmpet, blåt blink, sol, lygte, røntgen.

## BE. Pauseskærmen: en undervurderet film på en DVD, hvor afspilleren gør, hvad linjen siger ("Willev – Undervuderet", ny idé, 2026-12-25)

**Idéen i én sætning:** *Undervurderet* er en film på DVD til 10,- som ingen har lejet: hver linje er et rigtigt filmklip, afspilleren udfører linjen (NÆSTE, FORTSÆT, SPROG, LYDSTYRKE, ×8, "Handling ikke mulig"), og DVD-logoet hopper hele vejen, til det rammer hjørnet på det sidste slag.

**Lodtrækning:** film, billedserie, DVD-menu som medie, mørk navy med to små farver, hårde klip på slaget, ren skrift delvist bagved personen, coveret slet ikke, rapperen ikke med. Kode: `template/lys/dvd/`. 54,63 s = 132 slag = 33 takter ved 145 BPM, 1639 billeder.

| Tid | Linje | Det, der sker |
|---|---|---|
| 0,0 | Lad mig kom' ind som Top 1 | en skikkelse bagfra i et spotlys, TOP 1 bag hovedet. Noten "POV: du venter på, at den rammer hjørnet" |
| 1,4 | De elsker og snak' de, up next | festivalpublikum. NÆSTE-ruden popper op med en ged og vokser til fuld skærm |
| 2,9 | Snak om GOAT, de må fortsæt' | geden, og GOAT står bag hornene. ▶ på *fortsæt* |
| 4,4 | El Paso, skift sprog nu | kaktusser. Sprogmenuen hopper fra DANSK til ESPAÑOL |
| 5,5 | Det historie | cowboy i silhuet, og så ×8 TILBAGE gennem klippene |
| 7,2 | Lær at snak' om dig selv … de andre | en mand, der ser sig selv i spejlet, og en menneskemængde |
| 8,8 | Ka' ik' styre dine tanker | fjernbetjening fra 1961 med forbudt-tegn: HANDLING IKKE MULIG |
| 9,9 | Lille showcase, flyv til de varmer' | mikrofon i lys, flyvinge |
| 11,6 | Rammer solen nu, vi i Banja | palme, og LYSSTYRKE skrues op på *solen* |
| 13,1 | Hent en forstærker, lyden er lidt lav, brormand | knapperne på en forstærker, studie, LYDSTYRKE fra 6 til 40 på *brormand* |
| 15,2 | Ik' nærm dig | ZOOM ×2, ×4, og så siger afspilleren nej |
| 17,2 | Du forsvinder i beatet | manden går i klodser, og klodserne bliver til søjlerne i beatet |
| 18,2 | Ser kun stjerner | Mælkevejen og fem stjerner, der fyldes |
| 19,0 | 60/40 i glasset, synet forstærker | glasset er delt 60 % og 40 %, og øjet zoomes ind |
| 20,7 | Hent dine Prada ud, invester ligesom Bagger | blanke sko og det ægte Prada-logo som ordet. Kursen tegner sig op til +60,40 % |
| 22,3 | Rammer en mil, hele holdet swagger | 1000-kr.-sedler og tælleren til 1.000.000 KR. To på en basketbane |
| 24,1 | Ud i gården, open binjada | to boligblokke mod lys himmel med sort skrift, og neonskiltet OPEN *er* ordet |
| 25,6 | (pause) | PAUSESKÆRM: logoet rammer næsten hjørnet. "(næsten!)" |
| 26,6 | Nu vil' kald på mig, lig' alt på mig | mobil, og fem klip bliver lagt ovenpå, ét pr. ord |
| 28,5 | Snak problemer finder en vej … til top, og de uden | motorvej om natten, klatrer, menneskene i krydset |
| 31,8 | Du skal ik' se mig | manden bliver mosaik, og så slukker fjernsynet |
| 33,6 | F*ck også dem alle, f*ck også telefonopkald | ⏭ NÆSTE for hvert ord, og den røde læg på-knap |
| 35,6 | Telefonen hele tiden tændt, har lidt travlt | mobilen tændes på *tændt*, ×8 på *travlt* |
| 37,6 | Prøver at bli' kendt bror, du ik' dem | REC og en blitz, og én alene foran kameraet |
| 39,3 | (pause) | KAPITELVALG med tolv klip |
| 39,9 | Snak om at være undervurderet | DVD-æsken med Willevs navn, TILBUD 10,- og én stjerne ud af fem |
| 41,3 | … ham fra kvarteret | en mørk gade, og tiden rammer 00:15:00 (et kvarter) |
| 43,2 | Ik' døm folk der ik' er nomineret | dommerhammer med forbudt-tegn, pokal |
| 44,6 | Champagne op i vejret, bare hæld i bægeret | proppen springer på *op*, glasset fyldes |
| 46,9 | Inde på den klub, undervurderet | klub, og stjernerne går fra én til fem |
| 48,4 | Giz inviterer, ik' venter outside | dj i silhuet, storby i hurtig gang |
| 50,3 | Som vejret altid offside, som bolden ik' observeret | lyn på *vejret* og *altid*, VAR-TJEK, og BOLD: IKKE FUNDET |
| 53,0 | (outro) | LIKE hvis den ramte, FØLG, SKRIV som DVD-menu. Logoet rammer hjørnet på slag 130 |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Hovedet skal ligge under y = 560**, når nøgleordet står bag personen. I første forsøg forsvandt SWAGGER, GIZ, MIG og BRORMAND bag hovederne. `hoej()` rykker billedet ned og lader baggrunden fortsætte opad.
- **Kun nøgleordet står bag personen.** De små ord er altid foran.
- **Antons versalhøjde er 0,86 af skriftstørrelsen, ikke 0,73**, som der står i `f16.py`. Ellers rører rækkerne hinanden. Ord med Å skal have ekstra luft (`luft=84`).
- **Korn på 0,024 gav "for lidt ro" i look-tjekket.** 0,015 er nok, og filen bliver mindre.
- **Gamle film i 640 x 480 bliver grød, når de zoomes til 9:16.** Fjernbetjeningen holder, fordi den er tæt på; børsfolkene gjorde ikke og blev skiftet ud med bylys, der ligner kurser.
- **Tjek skilte i baggrunden:** et stormagasin i Seoul hedder næsten det samme som et spil. Beskæringen blev flyttet.
- **Rens baggrunden bag en person på lys himmel:** håret får en grå kant. Kanten gøres mørk (`e` i `s_hold`).

**Regler for stilen:** ét nyt klip pr. linje, hårdt klip på slaget. Alt i navy og creme, og kun gult og rødt får lov at blive. Afspilleren må højst sige én ting ad gangen, og den skal *udføre* linjen. Logoet ligger over filmen og under teksten.

## §BF Pilotbriller (Benny Jamz – Pilot, 2026-12-25)

**Idéen i én sætning:** *Pilot* = pilotbriller. Alt er sløret af røg, og kun gennem brillen er verden skarp. Ordene er uskarpe, til de bliver sunget. Hver linje er et *par*, ét motiv til hvert glas.

**Rammen:** 55,2 s = 92 slag = 23 takter ved 100 BPM, 1656 billeder. Udsnit fra 0:24,6: omkvædet fra anden linje, hele vers 1. Omkvædets første linje og vers 2 er ikke med. RAPFRADK, note "POV: du låner Benny Jamz' pilotbriller", LIKE / FØLG / SKRIV som gavemærkater under juletræet.
**Bygget som:** tæt på tingen. Én brille hele vejen på ét kameraspor (`SPOR`), og verden bagved skifter. Udseende: rapperens fotos og rigtige klip. Kode: `template/lys/briller/`.

| Tid | Tekst | Det, man ser gennem glassene |
|---|---|---|
| 0,0 | Følelsen er der næsten, kald det en letning | landingsbanen om natten, flyet letter |
| 4,2 | man er pilot, ska' nok sørge for besætning | rapperen fra musikvideoen, cockpittet, og på *besætning* gruppebilledet fra coveret til *B.O. Bop*, ét ansigt i hvert glas |
| 7,4 | vi' højt op' | linkets cover: springet over skyerne, og brillen flyver væk på *op'* |
| 8,9 | ka' ikk' engang åbn' min øjn' op', så meget røg herinde | flyvinduer, og glassene dugger til |
| 12,2 | hun begynder at hive sin trøje op, sit tøj af | sikkerhedskontrollens bakker: sovemaske, lommeur, trøje, sko og en BMW-nøgle lander på ordene. Ingen person |
| 14,8 | "f*ck det, lad os bare gøre det herinde" | flyets toiletlås glider til OPTAGET |
| 16,5 | alting, kun ros | coveret til *1010* med 10/10 og fem stjerner |
| 17,6 | altid ur på, kald det en hypnose, psykose | Rolex, der bliver til en spiral |
| 21,2 | chocolate mushrooms, lastbil, futtog | chokolade i det ene glas og svampe i det andet, så lastbil og tog |
| 23,7 | alting spind' nu, tyfon, gatling, glycon | jetmotoren, en hvirvel i hvert glas, seks løb der drejer, og slangen (Glycon er en slangegud) |
| 26,6 | rapting, gyros, matching sutsko | *gyros* = flyets to kunstige horisonter, der vipper, og så et par sutsko |
| 29,6 | fat det nu, bro, vi stable kun flous | en bro i solnedgang, og bundter med danske 1000-kr.-sedler, et på hvert slag |
| 31,9 | skys, bruge nogle flytilstand | himmel med et fly og sedler, der blæser, og så knappen til flytilstand på en iPhone |
| 34,4 | de ka' ikk' ringe til min dryp, dryp, splash, vandpyt, gummistøvle | "Ukendt nummer ringer op … Opkaldet mislykkedes", ringe i en vandpyt, dråber på glassene, og et par grønne støvler lander, én i hvert glas (eneste Blender-ting) |
| 37,8 | de ska' ikk' tale til mig | to papegøjer |
| 40,3 | hun vil dans' med mig, jeg forsvandt | dansende ben, og så discokuglen, hvor selve brillen forsvinder i røg |
| 42,7 | bash på de cali-packs, øjn' rosenrøde | coveret til *Gelato*, der selv er en pose, og så bliver glassene røde foran våde roser |
| 45,0 | du ved, jamz, maler byen rød | coveret til *Koldt Herinde*, gruppebilledet fra *B.O. Bop*, og Nyhavn, der bliver malet rød |
| 47,5 | trykker sedel som et tastatur, har computer med | tasterne A og S bliver trykket ned, og en seddel flyver ud foran brillen for hvert tryk. MacBook |
| 49,8 | suser stadig, nye fælge, nye hjul på slæden | to fælge ruller ind i hvert sit glas og videre på en Mercedes |
| 52,3 | hundred packs, flere pakker end under juletræet | juletræet, og LIKE / FØLG / SKRIV på mærkaterne |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Genskin i glasset skal være tynde, skrå striber.** Lyskassen fra HDRI'en gav en hvid klat lige over rapperens øje.
- **Lyse himle æder den lyse tekst.** `scene()` måler den øverste tredjedel og dæmper den selv.
- **Gamle ord skal væk på 0,08 s, når næste linje kommer inden for et halvt sekund**, ellers ligger to nøgleord oven i hinanden (RINGE og DRYP).
- **`foer` må ikke være længere end 17 % af scenen.** Ellers ser man aldrig den korte scene skarp.
- **Zoom ind på covers, før de bruges.** Et af dem havde et lille våben trykt nederst, og det blev dækket.
- **Korn .026** gav ro nok i look-tjekket.

**Regler for stilen:** brillen er den eneste faste ting, og den bliver aldrig sat på rapperens ansigt. Baggrunden er altid samme verden som i glasset, bare sløret. Ét motiv pr. glas.

## §BG Uendeligt zoom (Tobias Rahim, Andreas Odbjerg – Stor Mand, 2026-12-25)

**Idéen i én sætning:** kameraet trækker sig ud hele vejen, og hvert billede viser sig at være en lille ting i det næste, til man til sidst ser, at det hele sidder på én stor mand. Han står selv som et lille billede på kortet over Jylland, som filmen begyndte med.

**Lodtrækning:** udseende *streg* (tegnet streg på rigtige fotos), medie *kuglepen*, to farver og papir, form *fortælling*, kamera "trækker sig ud, så helheden først ses til sidst", coveret slet ikke, rapperen som en ting. **Farverne kommer fra musikvideoen:** gule skjorter og blå skrift.
**Rammen:** 55,89 s = 136 slag = 34 takter ved 146 BPM, 1677 billeder. Udsnit fra 0:06,55: hele første vers, broen og det første omkvæd til og med "En stor mand som dig". RAPFRADK, note "POV: du danser med en stor mand for første gang", LIKE / FØLG / SKRIV i kuglepen ved siden af manden. Kode: `template/lys/zoom/`.

| Tid | Tekst | Billedet, og hvad det sidder på bagefter |
|---|---|---|
| 0,2 | Jeg' i Jylland, brænder Cali-weed | kortet over Danmark med Jylland i gult; jointen tændes på *Cali*. Kortet er etiketten på … |
| 3,2 | Min' tanker kører om en Evergreen | … en plade. Den drejer, og et containerskib med det ægte EVERGREEN-logo sejler rundt på den (en evergreen er også en sang) |
| 6,5 | Vi teamer op om godt halvanden time | … et vækkeur. Viserne løber præcis halvanden time, og to tegnede mænd giver high five |
| 9,8 | På Grønnegade med et dollargrin | … et klistermærke på en dollar. Gadeskiltet kommer på *Grønnegade*, og på *dollargrin* bliver der tegnet et grin og to dollartegn |
| 13,1 | Du siger, du ruller op, hvis jeg rister | … brødet i en brødrister. Papiret *RULLER OP* bliver rullet sammen, og på *rister* springer brødet op |
| 17,3 | Imens morgenerne bli'r til nætter | … vinduet i et hus. Solen går ned, månen op, og himlen bliver skraveret blå. De to sidder på taget |
| 20,4 | Alle er blå – blå silhuetter | … ryggen på en af fem silhuetter, der bliver skraveret blå på ordet |
| 23,6 | Jeg vil bar' gå endnu længere med dig | … et billede på en vej. Fodsporene går længere og længere væk |
| 28,0 | Driver langs åen | … et sejl på en papirbåd, der driver ned ad den rigtige å på kortet over Aarhus |
| 30,1 | jeg ser månen bli'r blokeret af dig | … månen. Den store mand træder ind foran den på *blokeret* |
| 34,5 | Ned' på Den Sidste er vi de første til at gå vores vej | … ølbrikken fra Den Sidste. De to går ud af billedet |
| 40,3 | Ta'r dig ind, ta'r dig nu, ta'r dig sommeren ud | … juni på en kalender. Juni, juli og august bliver revet af, og september er tom med et hjerte |
| 43,7 | Her, jeg gi'r dig mit hjerte i Århus | … Aarhus klippet som et hjerte i to hænder, med byskiltet på *Århus* |
| 47,7 | Har aldrig danset med en stor mand | … et frimærke på et kæmpe bukseben. Den lille mand danser på tagene mellem benene |
| 51,9 | En stor mand som dig | … hele den store mand over Aarhus (domkirken, rådhustårnet, ARoS' regnbue) med en målestok: STOR |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Å-ringen rammer linjen over.** Rækker med Å skal have 15-20 px mere luft.
- **Alt på det forrige billede skal sidde fast på det, der bevæger sig** (`foelg = True`). Ellers hopper hjertet og frimærket, når zoomet begynder.
- **Kameraets rette vinkel til næste billede** må først komme, når det er i gang: ur-visere og båden vokser op, mens zoomet kører, ellers dækker de hele skærmen i første billede.
- **Et rundt hul kræver flader med ekstra kant** (`HEL`), ellers ser man papirets kant.
- **Intet må ligge i tekstens zone på det sidste billede,** og LIKE-teksten må ikke røre vandmærket (y 978).
- **Vej, å og huse fra OpenStreetMap er for tætte bag tekst.** Kontrasten er sat ned til 30 % øverst.
- **Look-tjekket siger "for meget farve"**, fordi hele filmen er blå og gul. Det er stilen: to trykfarver på papir, og der er kun ét motiv ad gangen.
- **Frø til tilfældige tal skal være positive:** `default_rng(abs(int(frø)))`. Huse med negativ x stoppede renderingen.

**Regler for stilen:** kun blå, gul og papir (grønt er kun til Evergreen og klistermærket). Hver linje skal have en grund til at være *en ting*, så den kan sidde på den næste. Rapperen er altid et tryk eller et udklip, og det tegnede er tydeligt kuglepen.

## §BH Guldfiskeposen (Emil Stabil – Boom Boom Boom, 2026-12-25)

**Idéen i én sætning:** *klar som en plastikpose* = en guldfisk i en gennemsigtig pose vand, vundet i Tivoli. Posen er hjertet, og den slår på *boom boom boom*.

**Rammen:** 54,37 s = 116 slag = 29 takter ved 128 BPM, 1631 billeder. Udsnit: 0:07,35-0:43,10 (vers 1, broen og første halvdel af omkvædet), klip på en taktstreg til 0:50,60-1:07,30 (sidste "Du får mit hjerte" og vers 2), og til sidst introens stille takt 0:05,4-0:07,35 som luft før loopet. Anden halvdel af omkvædet og alt efter vers 2 (gentagelser) er ikke med. RAPFRADK, note "POV: du vandt den eneste ene i Tivoli", LIKE / FØLG / SKRIV som tre prismærker på snore.
**Bygget som:** næsten ingenting. Én ting, ét kamera uden klip, og lyset skifter på ordet. Linkets cover (jeep med blomster) gav kun farverne: navy, koral og grøn. Kode: `template/lys/pose/`.

| Tid | Tekst | Det, man ser |
|---|---|---|
| 0,0 | folk snakker, hør' ikk' på nogen | en bod fuld af poser med BLA BLA på mærkerne; de slukkes en for en |
| 2,2 | for de falsk' som silikone | en silikonefisk kommer ned på en krog og dirrer, mærket 100 % SILIKONE. Vores: ÆGTE |
| 4,2 | jeg' en ener, vi ku' bli' til to | mærket vender til 1 og så 2, og en hvid fisk svømmer ind på *to* |
| 6,0 | risikoen | en kat bagved: først øjnene, så hovedet |
| 7,9 | du en af trillion | 330 grå fisk i mørket, og kun vores er rød |
| 9,5 | stilikon | Louis Vuitton trykt på plastikken, tre blitz |
| 11,4 | hvis de truer dig, bli' i troen | en haj i mørket; på *troen* kommer der lys ovenfra, og den trækker sig |
| 13,3 | det kun dig der' i mit hovede | et hoved i profil mod lamperne, og posen hænger, hvor hjernen er |
| 15,0 | jeg ser det igen og du klar som en plastikpose | plastikken dugger til, bliver helt klar på *klar* og får det ægte Netto-tryk på *pose* |
| 18,7 | mine tanker, det banker | helt tæt på, og en finger banker to gange, så vandet ringer |
| 20,6 | og du sidder fast i hovedet | et kranie i krom ligger i posen, og fisken sidder fast i øjet |
| 22,4 | jeg klarer mig, jeg har dig | mørkt og alene, så varmt lys og to fisk |
| 24,2 | det ligemeget hva' du ska' bruge | tusindlapper og mønter synker gennem vandet |
| 26,2 | ingen andre der brænder mig | en lighter under posen, der ikke går i stykker |
| 28,5 | du får mit hjerte, boom ×9 | posen bliver til et hjerte og slår rødt; lampeguirlanden er en hjertekurve; i anden omgang slår hele boden med |
| 36,0 | til at gå … sidder fast lig'som superlim | snoren knækker, posen falder, og den stopper brat i limtråde fra en 3M-tube |
| 39,6 | jeg ville ønske at du var min | en tyvekrone som ønskebrønd, og mærket siger MIN |
| 41,4 | faktisk ønsker jeg tusind ting | Rolex, Richard Mille, Mercedes-nøgle, Nike, iPhone og Nokia falder i vandet |
| 43,1 | men bare du med så det super fint | tingene forsvinder, og kun de to er tilbage i varmt lys |
| 46,8 | Mercedes Benz, nå vi suser ind | lygterne tænder bag posen, og bilen kører forbi |
| 48,7 | og hundrede, lig'som jeg husker hend' | 100-skiltet og et polaroidbillede af den hvide fisk |
| 50,6 | vi holder sammen, bare tro på det | de to svømmer ens. Så LIKE / FØLG / SKRIV, og boden tænder igen |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **For- og bagside i rasteren:** ser man kun genskin og ingen fisk, er fortegnet på trekanterne byttet om.
- **En fisk som bånd bliver flad, når den vender.** Et tegnet ansigt forfra lignede et påskeæg. Løsningen er en hurtig vending (0,2 s), hvor hovedet drejer først og halen følger efter, og lidt vandret sløring.
- **Bollen over Å støder ind i rækken over.** `tekst.py` lægger nu 21 % ekstra luft ind.
- **Tryk på posen skal dreje modsat posen**, ellers kigger logoet væk.
- **Små poser bagved skal have mørkt vand.** Med lyst vand lignede de beige klatter.

**Regler for stilen:** posen hænger altid i samme snor og er det eneste skarpe. Teksten ligger bag posen, så man også ser den på hovedet i vandet. Prismærket skifter kun på et ord, og altid til noget, der kommenterer linjen.

## §BI Ekstratoget (Kesi – Ekstra, 2026-12-26)

**Idéen i én sætning:** *Ekstra* er et ekstratog. Kameraet kører langs et endeløst nattog i ét stræk uden klip, og hvert vindue er et rigtigt filmklip.

**Lodtrækning:** udseende *film*, medie *delt skærm* (to til seks klip ad gangen), form *rejse*, kamera sidelæns, kolde farver med ét varmt lys, coveret slet ikke, ingen rapper. Den delte skærm er blevet til togvinduer, så delingen har en grund.
**Rammen:** 53,33 s = 32 takter à 1,6667 s (144 BPM), 1600 billeder. Udsnit fra 0:27,7: anden halvdel af omkvædet og hele vers 1. Omkvædet kommer selv igen præcis dér, så sangen looper af sig selv. 33 takter (55,0 s) ville skære det over. RAPFRADK, note "POV: dine venner står aldrig af". Kode: `template/lys/tog/`.

| Tid | Tekst | Det, der sker |
|---|---|---|
| 0,1 | Alle jeg er sammen med, de' hele vejen | venner i hvert vindue; lystavlerne skifter fra EKSTRATOG til HELE VEJEN |
| 3,4 | Jeg har det så godt, du ska' ikk' tænk' på mig | sovevognen: badeand og solnedgang, og rullegardinerne ryger ned: "Forstyr ikke" |
| 5,6 | Ah, ah-ah, ved godt, hvad de' efter | vinduerne er to øjne, der åbner på *ah*. På *godt* bliver de til katteøjne |
| 9,6 | De ka' li' os for livsstilen, er så ekstra | spisevognen: proppen springer på *li'*. På *ekstra* trækker kameraet sig ud, og himlen er fuld af fyrværkeri |
| 12,5 | Jeg ka' vis' dig hvor'n man lever, alle, jeg' med | to skydedøre åbner på *vis'*, og festen er bagved |
| 15,6 | Jeg plejed' ikk' at ha' noget, men jeg fik det | en tom Mærsk-container med én pære. Porten ruller op på *fik*, og den næste er fuld af danske sedler, der blæser ud |
| 17,9 | jeg ga' aldrig op | tredje port ruller op: en bokser |
| 19,2 | Lig'meget hvor vi går, er der altid meget snak om os | dobbeltdækker i mørke. For hvert ord tænder et vindue med en mund, der snakker |
| 22,7 | Men de vil altid snak', når man har det godt | tunnel. En mand tager høretelefoner på på *godt* |
| 25,7 | Designer sidder på mig, som det' skræddersyet | Louis Vuitton, Gucci, Prada og Fendi i messing, syersker i vinduerne (film fra 1948), målebånd og sting langs vognen |
| 29,3 | Alt, jeg gør, gør det for min egen by | toget bremser og holder ved stationsskiltet MIN EGEN BY. Nyhavn i vinduerne |
| 32,1 | Vi har gjort alting, så det' aldrig nyt | ti vinduer med faldskærm, balloner, sportsvogn og yacht. På *aldrig nyt* går farven ud af dem alle, og tavlen siger KEDELIGT |
| 35,4 | Jeg har altid været mig selv, jeg har aldrig snydt | to spejle; derefter Rejsekort-standeren: kortet på, grøn OK, "God rejse" |
| 38,5 | Nej, nej, nej, nej, okay | fire signaler bliver røde ét ad gangen, toget holder. På *okay* bliver de grønne |
| 41,2 | Mine nætter kører i ring | toget bøjer sig til en ring rundt om månen og kører rundt |
| 43,7 | Jeg har damer, jeg har venner, ka' ikk' klage | salonen; tavlen skifter til KLAGER: 0 |
| 47,1 | Jeg har ting, som jeg skal nå, jeg har en plan | to stationsure, hvor viserne raser. Så kommer den gule køreplan: 20.10 PENGE, 21.35 DAMER, 22.00 VENNER … |
| 50,4 | Den her livsstil var alt, hvad jeg vil' ha' | LIKE / FØLG / SKRIV som klistermærker på tre ruder, og så kommer den første vogn igen |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Sidste ord nåede kun at stå 0,1-0,2 s**, fordi sangen hopper lige videre. Løsning: hele linjen står mørk og læselig fra begyndelsen (`venter=.25`), linjen bliver stående til næste ord lyder, og to korte linjer er slået sammen.
- **Billedet hoppede 60 px tilbage ved hver landing**, 30 gange i filmen, fordi kameraets drejning fulgte farten, og farten slap på ét billede. Kontaktarkene viste det ikke. Det blev fundet ved at måle, hvor mange pixels et punkt flytter sig fra billede til billede. Banen er nu glattet over 0,1 s og drejningen over 0,2 s.
- **Hvide blink i fyrværkeriklippet** (billede 10, 18 og 29) bliver sprunget over. Mål lyset billede for billede i hvert klip med fyrværkeri, koncert eller blitz.
- **Å-ringen** får luft efter skriftens størrelse (`luft=26 + .085 * st`).
- **Penge skal være danske.** Det frie klip viste dollars, så containeren blev fyldt med brugerens egne sedler i stedet.
- **Logoer med flere lag** (Mærsk, DSB) bliver til en massiv klods, når alle lag tegnes i samme metal. Brug `hul=` til det lag, der skal skæres ud.
- **Høje logoer (Gucci, Fendi) skal have bredde efter højden.** Ens bredde gav et F på størrelse med et vindue.
- **Fyrværkeriet skal være væk, før kameraet farer videre.** Ellers bliver det til hvide striber bag næste linje.
- **Ringen og det lige tog passer ikke helt sammen i farver.** De toner over i hinanden på 0,15 s.
- **Negative tal i en potens giver et sort billede** (`np.maximum(I, 0) ** 1.15`). Foto i lineært lys kan være en anelse under nul efter forstørrelse.
- **Klip med ansigter:** bag en høj rude ses kun 80 % af klippet. Se udsnittet ved starten, midten og slutningen af linjen.

**Regler for stilen:** ét tog, én retning, ingen klip. Alt, linjen siger, sidder på toget eller kommer forbi det. Klippene må have alle farver, men toget, himlen og jorden er kun navy, messing og sne.

## §BJ Vejrudsigten (ZK – Solskin, 2026-12-26)

**Idéen i én sætning:** *Vi venter på solskin.* ZK er vejrværten, klippet ud af papir, og hele København er vejrkortet: hver linje er et sted i byen med sit eget vejr, og alle venter på solen.

**Lodtrækning:** udseende *skærm*, medie *den første iPhone*, støvede farver som en gammel plakat, coveret slet ikke, form *søgning*, ét kamera, ren stor skrift. En telefon kan ikke bære en sang om at vente på solen. Skærmen er derfor blevet til vejrudsigten i fjernsynet, og telefonen er med på "Müsteri tripper på telefon". Lodtrækningens tre greb var en lup, dug og et byskilt, og ingen af dem er brugt: byens egne bydelsnavne står i stedet malet på kortet.
**Rammen:** 56,47 s = 24 takter ved 102 BPM, 1694 billeder. Udsnit 0:21,75 til 1:18,2: anden halvdel af vers 1, "Siden vi var små", "Hvem vil ikk'", "Forstår du" og første omkvæd. De første 8 takter af vers 1 og hele vers 2 er ikke med. "Så vi ka' gå hårdt ind" går direkte over i "Frisk klippet, dejlig brun". RAPFRADK, note "POV: ZK laver vejrudsigten". Kode: `template/lys/vejr/`.

| Tid | Tekst | Det, der sker |
|---|---|---|
| 0,1 | Frisk klippet, dejlig brun | ZK sidder i et ark papir. Saksen klipper langs den stiplede linje, og på *klippet* falder papiret væk. Fuld sol og et skilt: UV 7, HUSK SOLCREME |
| 2,6 | Müsteri tripper på telefon | iPhonen ringer med navnet Müsteri og hopper et skridt for hvert ord. Fodspor tripper forbi |
| 4,8 | Tjen dine skejs, glem skol' | danske mønter falder ned over Frederiksberg. Skiltet SKOLE vender og bliver til HEDEFRI, 27° |
| 7,2 | Frem med smilet og ikk' stol på nogen | solen får et smil, kigger sig til siderne og tager solbriller på |
| 9,6 | Hold dig til side, for det' nu det begynder | to store skyer viger til siden. Det bliver mørkt, og lynet slår ned på *begynder* |
| 12,0 | Hold dig tilbage og slip for din' synder | VARSEL: SYNDFLOD. Havnen stiger op i gaderne, og en redningskrans flyder forbi |
| 14,6 | Vågn op og be' dine bønner | solen står op af Øresund med lange skygger fra hvert hus. Lysstråler på *bønner* |
| 16,6 | Fortiden er grim, fremtiden er kønner' | to vejrskilte: I GÅR (torden) og I MORGEN (sol) |
| 19,4 | Siden vi var små har vi drømt om boksen | en barnetegning med sol i hjørnet. Pengeskabet er tegnet i farveblyant, og på *ja* flyver der sedler ud |
| 24,2 | Siden vi var små, men blev hurtig voksen | et termometer, hvor graderne er år. Det skyder op på 18 på *voksen* |
| 28,9 | Hvem vil ikk' være rig (fortæl mig) | vejrskilt: REGN, 1000 KR., og det regner med rigtige sedler |
| 30,8 | Hvem vil ikk' løbe fra politi (fortæl mig) | koldfronten er politiet: blå trekanter, blå blink og en patruljevogn efter fodsporene |
| 33,1 | Så de mødtes klokken ni | byen om natten. Fodspor fra fire sider mødes ved uret, og viserne stopper på 9 præcis på *ni* |
| 35,4 | Masken på, de rykker ti | solen får elefanthue på, og på *ti* er de ti |
| 38,2 | Forstår du hva' jeg siger, de små fra kvarteret de vifter med 9'er | gråvejr, 9 grader. Små flag med 9° vifter i bydelene. Anden gang er hele byen fuld af dem |
| 48,3 | Na na na na na na na | syv *na* = syv dage: MAN til SØN lander ét skilt ad gangen, alle med 9° |
| 49,9 | Vi venter på solskin | skyerne lukker. På *solskin* ryger de væk, og SØN bliver til sol |
| 52,2 | Na na na na na na na | én dag vender for hvert *na*, til hele ugen er 25°. LIKE / FØLG / SKRIV som emaljeskilte |
| 54,6 | Så vi ka' gå hårdt ind | skiltene flyver væk, og på *ind* hamrer solen og papiret med ZK ned igen |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Efterhoppet skal passe til faldet.** Skiltene på skærmen hoppede 24 gange for højt, fordi hoppet var i byens mål. Nu er det 5,5 % af faldhøjden.
- **Byen var for urolig** i look-tjekket. Den fik 30 % mindre farve, mørke og uskarphed væk fra midten, og så stod tingene frem.
- **"SIDE" stod kun fremme i et kvart sekund**, fordi næste ord kom lige bagefter. De to dele deler nu skærmen, og BEGYNDER får sin egen.
- **Hvide skyer på cremet emalje kan ikke ses.** Skiltene fik et felt af blå himmel.
- **Huse skiftede farve mellem det store og det tætte kort.** Hvert hus får nu farve efter sit eget nummer i OpenStreetMap.
- **Covers og pressefotos på navnet "ZK" var andre kunstnere.** Kun de tre billeder fra musikvideoen er den rigtige. Andre mennesker i billederne er klippet væk.
- **Å-ringen i "SMÅ" rørte linjen over.** 24 px mere luft.
- **Renderingen gik ned 17 billeder før loopet**, og scriptet samlede filmen alligevel. Fundet ved at tælle billederne; `byg.sh` gør det nu selv.
- **"9'er" er et våben i teksten.** Det er vist som 9 grader, så ingen rigtig person får et våben i billedet.

**Regler for stilen:** ét kamera, ingen klip. Alt er enten på kortet (det kan køres hen til) eller foran det (værten og ugens vejr). Kun solen og ét ord pr. linje er rigtig gult.

## §BK Klippet ud (Artigeardit, KESI – Er Her, 2026-12-26)

**Idéen i én sætning:** *"De andre de skal fjerne sig"* tages på ordet: hun har klippet alle de andre ud af sine billeder, og i hullet er han. *Jeg er her.*

**Lodtrækning:** udseende *rapper-foto*, form *billedserie*, hårde klip på slaget, ren Anton i øverste tredjedel med ét ord i accentfarven. Linket er en musikvideo, så coverets rolle er *farverne*: rav og mørkegrøn fra lamperne i baren.
**Rammen:** 55,2 s = 23 takter ved 100 BPM, 1656 billeder. Udsnit 0:09,63 til 1:04,83: hele vers 1 og de første fire linjer af omkvædet. KESIs vers er ikke med. RAPFRADK, note "POV: hun har klippet de andre ud". Kode: `template/lys/klippet/`.

| Tid | Tekst | Det, der sker |
|---|---|---|
| 0,6 | Hun ka godt lide fangeleg ligesom Tom og Jerry | en mus kigger ud af et lysende musehul og løber. På *Tom* er katten klippet ud og springer, på *Jerry* er musen hjemme igen |
| 3,1 | Vil ha hendes opmærksomhed men prøver ik ihærdigt | en hel koncertsal rækker hænderne mod scenen. Der er klippet et hul, og dér står han med armene over kors |
| 5,5 | Gir hende ik for mange komplimenter | buketten er klippet ud af hånden, bagved er en rose i farver. På *det hun vant til* regner det med buketter |
| 8,2 | alt for meget ansigt | saksen klipper hendes ansigt ud, og bagved er et endnu større ansigt. *For hun har nok af det*: ti ansigter lander i en bunke |
| 12,2 | Hendes x fyr har 2 telefoner der opladte | x-fyren falder ud af brudebilledet, to iPhones lander og når 100 % på *opladte* |
| 14,7 | set lidt af hvert | iris er et hul, og ni billeder kører forbi |
| 16,1 | ben op i vejret | fotoet af hæle på en trappe bliver vendt på hovedet, så de stritter op i himlen på næste billede |
| 17,7 | miste vejret | himlen er klippet ud og falder ned. Bagved er der fyrværkeri |
| 20,0 | tænke på nogle andre ting | baghovedet er et hul med skiftende ting. På *ting* er det ham |
| 21,8 | en der ka forandre hende | kjolen er et hul og skifter stof seks gange |
| 23,5 | Rapper med et dranker gen | flasken er et hul med øl i, og boblerne snor sig som DNA |
| 25,0 | Og med fis i kasketten | kasketten letter som et låg, og der kommer røg ud |
| 26,5 | Alt for mange falske … en ægte | tre mannequiner med stemplet FALSK. Den sidste bliver klippet ud, og han står bagved med mærkatet ÆGTE |
| 29,2 | villig til at åbne op | saksen klipper langs tre sider af døren, og den går op på et hængsel. Kameraet dykker ind i festen |
| 31,4 | Hendes øjne siger at jeg ska gå amok | ild i øjenhullerne, og på *amok* bliver hele billedet flænset |
| 33,0 | Hun plejer ik ku tåle folk | hovederne i mængden bliver hullet ud, ét for ét |
| 34,7 | de andre de ska fjerne sig | fire venner bliver klippet ud på ordene, og kun hun står tilbage |
| 37,0 | hun nyder at jeg er her | hun kigger op, og på *her* glider han ind bag hullet ved siden af hende |
| 39,0 | (musik) | han er også i lænestolen, i guldrammen, i vinduet og i himlen, ét billede pr. slag |
| 41,7 | jeg er her | spejlbilledet falder ud af hendes sidespejl, landskaber kører forbi derinde, og på *her* er det ham |
| 44,4 | (musik) | KESI på mobilen, i leoparden og i saksen |
| 46,4 | Ja … jeg er her | pupillen vokser på slaget, fordi hun nyder det, og han står derinde. Så klipper saksen hele iris ud |
| 49,2 | LIKE · FØLG · SKRIV | billedet bliver vendt om. På Fujifilms bagside er ordene klippet ud med lyset bagved, og alle de udklippede drysser ned |
| 54,1 | her | HER i kæmpe bogstaver, som selv er hullerne. Kameraet dykker gennem E'et og ned i det første billede |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Et foto af en kvinde i lysegrå leggings lignede en nøgen kvinde i sort-hvid.** Skiftet ud med hvide bukser og hæle på en trappe. Tjek alle fotos af mennesker, *efter* farven er væk.
- **Seks ord stod under 0,2 sekund**, fordi linjen var delt i for små bidder. Ved hurtig rap: hele linjen i ét billede på tre rækker.
- **I de korte billeder på ét slag så man ham kun i 0,15 s.** Stykket bliver nu revet ud til siden og er væk efter 0,3 s.
- **HER var bredere end skærmen.** Anton på 735 px, strakt 1,42 gange i højden, fylder præcis.
- **Loopet havde et gult skær i de sidste billeder**, fordi lyset i hullet også farvede det billede, vi dykker ned i. `Visning.neutral` går mod 1 under dykket.
- **Blå studiebaggrund og bogstaver fra coveret** ødelagde farverne i hullet. `person()` beholder rapperen og farver baggrunden om til rav.
- **To scener stod stille i 1,5 sekund, før noget skete** (spejlet og øjet), og det sås først på det tætte ark over hele filmen. Lad hullet åbne på første slag, og lad noget skifte derinde, til ordet kommer.
- **Orange ord oven på orange lys kan ikke læses** (DRANKER, ÅBNE OP). Ordet er creme, når hullet ligger bag det.
- **Røgen var en gul klat.** Totter med støj og lys fra siden (`roeg`) ligner røg.
- **StockSnaps download-knap afviser robotter efter et par hentninger.** De frie 960 px-udgaver er nok, når fotoet bliver til et print med korn.

## §BL Batteriet (Shooter Gang – Stjerneskud, 2026-12-27)

**Idéen i én sætning:** *Stjerneskud* af *Shooter Gang* er et nytårsbatteri med 32 skud, ét pr. takt. Alt er mørkt, og hvert skud lyser det op, linjen siger.

**Lodtrækning:** udseende *rigtige ting*, medie *vaskehal*, farver *sort-hvid med én farve*, coveret slet ikke, form *tæller*, ren stor skrift øverst, uden rapperen. En vaskehal kan ikke bære en sang om et stjerneskud, så tingen blev et fyrværkeribatteri. Resten af lodtrækningen er fulgt: tælleren er SKUD 01/32 til 32/32, og farven er rød.
**Rammen:** 54,1 s = 32 takter ved 142 BPM, 1623 billeder. Sangen gentager selv omkvædet præcis dér. Udsnit 0:40,7 til 1:34,7: første omkvæd (16 takter) og hele vers 2 (16 takter). Vers 1 og Bellys vers er ikke med. RAPFRADK, note "POV: 32 skud, og alle rammer teksten". Kode: `template/lys/fyr/`.

| Tid | Tekst | Det, der sker |
|---|---|---|
| 0,5 | Wavy, wavy | lunten brænder, og to kometer flyver i bølger hen over blokken, én på hvert ord |
| 2,1 | nu de alle copy, paste | batteriet bliver markeret med en stiplet ramme og sat ind igen og igen, til gården er fuld |
| 3,8 | For vi startede en ny wave | kasserne skyder på række som en publikumsbølge |
| 5,5 | Set dem falde, set dem hate | kopierne bliver sprængt i luften og falder. Originalen står. På *hate* er der en rød tommelfinger ned på himlen |
| 7,2 | stjerneskud, det Mercedes | en komet flyver ind og bliver til Mercedes-stjernen i gnister |
| 10,6 | Samme farve ligsom Bailey | en hvid Mercedes får samme farve som flasken ved siden af, og nummerpladen er BAILEY |
| 12,3 | Ude og grind, og det daily | en evighedskalender med gnister fra en vinkelsliber. På *daily* skifter dagen, til den er 31. december |
| 13,9 | Wavy ... set dem hate | de samme linjer ved havnen. Alt sker to gange, for vandet kopierer det. 👎 på himlen er 👍 i vandet |
| 20,8 | stjerneskud, det Mercedes | kølerstjernen i krom, og bomben springer lige bag den |
| 24,2 | Samme farve ligsom Bailey | flasken skænker op i en irsk kaffe |
| 25,9 | Ude og grind, og det daily | en svejser i gnistregn |
| 27,3 | Så svært at forstå | brugsanvisningen er på kinesisk |
| 28,2 | så let at bli' dræbt | to fareskilte og LIVSFARE bliver klistret på |
| 29,3 | du kan ende i en dragt | en rumdragt: Apollo 16 på månen, med fyrværkeri over |
| 30,9 | Sender dem videre, lig'som det fragt | en DHL-pakke mærket 1.4G flyver væk på to raketter |
| 32,6 | tæller en stak ... penge, magt, respekt | en stak 1000-kr.-sedler vokser og springer, og på *respekt* er der en krone af gnister |
| 35,6 | Ud på post bag en hæk | en hæk og en kikkert med fyrværkeri i glassene |
| 37,5 | Når panser kommer, så det væk | blåt blink og en politibil. På *væk* er alle kasserne væk |
| 38,9 | Hurtig videre som en stafet | lunten løber fra kasse til kasse, og hver af dem skyder, når den får ilden |
| 41,0 | Skubber bølger, wavy | et skud springer i vandet og sender ringe ud |
| 42,7 | Ude på flåden lig'som Navy | tre skibe på række, der saluterer |
| 44,2 | De spørg om det mig, maybe | tre spørgsmålstegn på himlen |
| 45,9 | hun vil date me | iPhone kl. 23:59, "Skal vi på date?", og et hjerte rundt om den |
| 47,8 | Træk en slah, det min løsning | en pistol tegnet kun af gnister, og den opløser sig i en bombe. Den er aldrig i hånden på nogen |
| 49,5 | Mangler du en? Køb en | UDSOLGT på hylden. På *køb* kommer Netto-skiltet: 99,95 |
| 51,2 | Ude på blokken jeg en høvding | en rigtig boligblok, og på *høvding* får den fjerkrone af kometer |
| 52,5 | Stjerneskud, keep on searchin' | tre kasser: LIKE, FØLG og SKRIV. Røgen åbner sig ind til det første batteri, som er tændt igen |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Lyset brændede det hele hvidt.** Bilen var ikke Baileys-farvet på ordet *Bailey*, fordi bomben lyste for stærkt. Tingene får nu kun .3-.5 af lyset.
- **En tommelfinger af kun et omrids lignede ingenting.** Knyttet hånd med fire fingre, fyldt med prikker, kan genkendes på et kvart sekund.
- **Kasserne væltede som stive papskilte.** Et foto kan ikke lægge sig ned uden at ligne et skilt. Nu bliver de sprængt op og falder ud af billedet, og det passer også bedre til *falde*.
- **Politibilen havde stadig nummerpladen BAILEY**, fordi det var den samme bil. Tjek altid en ting, der bliver brugt to gange.
- **Et kæmpe Å rørte tælleren.** 46 px mere luft i linjer med Å i første række.
- **Flasken skænkede med proppen i siden af billedet.** Halsen skal stå lige over glasset, og strålen skal starte dér.
- **Noten lå oven på titlen på kassen.** Den står nu i det mørke felt over.
- **Skriften fra linjen før lå oven i den nye.** Linjen slutter .09 s før næste ord.
- **Syv ord var tændt i under 0,2 s** (FALDE, KOMMER, FLÅDEN, DADA, SLAH …), fordi linjerne var delt i to blokke. Nu står hele linjen i ét billede på to eller tre rækker. `eksempel/ordtjek.py` finder dem på fem sekunder: kør den, før filmen renderes.
- **"Flåden" var ét skib.** De to andre lå gemt bag det første. Tre skibe i en V-form fylder hele horisonten.
- **Hækken sluttede midt i billedet** med en lige kant mod asfalten, og den forreste række dukkede først op på ordet. En ting, der er i forgrunden, skal gå helt ud af billedet fra første billede.
- **Guldregn på himlen ødelagde "én farve".** Den blev hvid.

**Regler for stilen:** ét skud pr. takt, og tælleren følger med. Røgen er det eneste klip. Kun rød, sort og hvid, undtagen Baileys og politiet.

## §BM Plænen (TopGunn – Kongens Have, 2026-12-28)

**Idéen i én sætning:** hele videoen er plænen i Kongens Have, set lige oppefra. Der, hvor nogen har ligget og gået, bliver græsset gult og trådt ned, så alt det, de to nåede, står som aftryk i græsset, og hendes aftryk mangler dér, hvor hun ikke kom.

**Lodtrækning:** udseende *rigtigt lys*, form *forvandling*, rapperen som hovedbillede, coveret slet ikke, én tagning uden klip. Mediet *fyrtårn* (ét lys i mørke) er ikke brugt: videoen før var også mørke med glimt, og en sommerpark skal have sol. Resten er fulgt. Lyset går i stedet gennem to døgn.
**Rammen:** 55,4 s = 24 takter ved 104 BPM (96 slag), 1662 billeder. Sangen selv gentager omkvædet præcis dér, så loopet er sangens eget. Udsnit fra 1:18,0: hele vers 2, "min mor"-stykket og omkvæd 2. Vers 1 er ikke med. RAPFRADK, note "POV: du venter stadig på hende i parken". Kode: `template/lys/graes/`.

| Tid | Tekst | Det, der sker |
|---|---|---|
| 0,0 | Hun er fra Århus, og jeg er fra København | Danmark er gult i græsset. Knappenåle og fotoprint lander på de to byer, og der bliver kridtet en stiplet linje: 157 KM |
| 4,3 | Og hun havde lagt mærk' til mig | hans portræt gror frem i græsset. Rød spray tegner en ring om ham og en pil |
| 6,0 | Lang tid før at jeg havde kendt hendes navn | skyerne jager hen over ham som en dag på hurtig frem. Et navneskilt lander: HEJ, JEG HEDDER ... |
| 9,1 | Vi havde ikke så meget til fælles | to kridtede cirkler, HENDE og MIG. Det eneste i midten er en Tuborg-kapsel |
| 11,3 | Men vi blev lidt forelsket | cirklerne glider sammen, bliver til et hjerte, og krammet fra musikvideoen gror inden i det. Tusindfryd springer ud hele vejen rundt |
| 13,7 | Ingen havde set den komme | en skygge vokser, og en fodbold lander midt i hjertet på *komme* |
| 15,3 | så f*cked op ... ham du tog hjem med | flaske og kapsler i hjertet, som falmer. To par fodspor går ud af billedet sammen, og en DSB-billet ligger tilbage: 2 × VOKSEN, ENKELT, sidder sammen |
| 18,5 | Min mor havde advaret mig om din slags | telefonen i græsset ringer, og så skriver hun. På *din slags* et planteskilt ved en rød rose: HJERTEKNUSER, *Cordifraga pulchra*, smuk · stikker · flytter sig |
| 24,4 | Smukke piger er altid på jagt | plænen visner til savanne, og en løvinde gror frem. Øjnene lyser på *jagt* |
| 27,7 | Men jeg tror | sprederen gør græsset grønt igen, og han står med lukkede øjne og armene over hjertet |
| 30,2 | at vi stadigvæk ku' ha' holdt kontakt | et stik hopper nærmere for hvert slag og rammer den smilende stikdåse på *kontakt*: lyskæden tænder |
| 33,7 | Men du skred! | stikket ryger ud, alt bliver revet med, og et hjulspor flår plænen op |
| 34,9 | sammen med ham frem for mig | en stemmeseddel i kridt: kryds ved HAM, tomt ved MIG |
| 37,1 | Jeg sku' ha' gået her med dig | hans fodspor bliver trådt ét pr. halve slag. Hendes er kun stiplede |
| 39,4 | Jeg sku' ha' stået her med dig | hans lange skygge i lav sol. Hendes er kun en stiplet streg |
| 41,7 | Jeg håber du er alene, synd man ærger sig | en stor tusindfryd bliver plukket: ELSKER MIG / ELSKER MIG IKKE, og det sidste blad falder på *ærger* |
| 46,3 | Du sku' ha' gået / stået her med mig | måneskin og ildfluer. Der springer tusindfryd ud i hendes tomme fodspor og i hendes omrids |
| 50,6 | Du når det hele, men du nåede ik' i Kongens Have med mig | en huskeseddel: ☑ LIKE ☑ FØLG ☑ SKRIV på slaget, og KONGENS HAVE *med mig* får en rød ring og aldrig et flueben. Vinden tager sedlen, og Danmark gror frem igen |

**Det, der bærer den:** "her med dig" og "her med mig" er samme billede to gange, først tomt i solen og så fyldt med blomster om natten. Det er seeren, der opdager, at blomsterne kun er dér, hvor hun mangler.

**Rettet undervejs:** ansigtet var for lille til at kunne genkendes i strå, malingen fulgte stråene og flossede teksten, papir og skilte kastede skygge på sig selv, telefonens beskeder var for små, titlen på coveret groede med i portrættet, kvindens omrids var et rod af stiplede linjer, farven var for kraftig, og linjer overlappede hinanden i skiftet.

## §BN Gul streg (Benny Jamz, Kesi – Tjep, 2026-12-29)

**Idéen i én sætning:** alt, han har, er et sort-hvidt foto, og alt, han drømmer om, bliver tegnet ovenpå med én hurtig gul streg.

**Lodtrækning:** udseende *streg* (tegnet oven på rigtige fotos), form *fortælling*, coveret kun som *farverne* (gul og sort). Mediet *retstegning* blev til gul fedtstift på sort-hvide fotos, fordi sangen handler om at ville have noget, der ikke er der endnu.
**Rammen:** 55,2 s = 92 slag ved 100 BPM, 1656 billeder. Udsnit fra 0:18 til 1:16: omkvædet to gange, hele Benny Jamz' vers og omkvædet igen. Én tom takt (1:03,5 til 1:05,9) er klippet ud. KESIs vers er ikke med. RAPFRADK, note "POV: drømmene er større end saldoen". Kode: `template/lys/fedtstift/`.

| Tid | Tekst | Det, der sker |
|---|---|---|
| 0,0 | Bar' gi' mig den check | en tom hånd i mørket. Stregen tegner checken i den: *til: mig, 1.000.000,-*, underskrift og flueben |
| 2,1 | Ind på kontoen, la' dem gå tjep | Danske Bank på mobilen: 12,50 kr., Netto, Shell, Flaskepant og Lidl. De 12,50 bliver streget ud til 1.000.000. På hvert *tjep* flyver en 1000-kr.-seddel ud mod os på sine egne vinger, og til sidst står der 12,50 igen |
| 5,1 | Bar' gi' mig den check | en sort notesbog: jet, yacht og Mercedes, med et flueben på hvert *check* |
| 6,9 | Ind på kontoen, la' dem gå tjep | gammelt kasseapparat, sedlen skal i skuffen. En løber får vinge på hælen og fartstreger |
| 10,2 | Prøver lav' penge med min dag-ét'er | to venner om natten: krone, pengebundter og et ettal |
| 12,0 | Ligemeget hvilken dato | alle dage bliver krydset ud, og den 30. får ringe |
| 13,8 | Så meget is, at man ka' slalom | diamanterne glimter, og strengen kører videre som skisporet ned ad bakken med porte |
| 15,9 | Hun sagd', hun ikk' ka' li' mig, hun er fan nu | hun er sur med tegnet røg. På *fan* får hun hjertebriller, smil og bøllehat |
| 18,0 | Jeg vil bar' stabl' noget | én 50-kr.-seddel på bordet, og bundterne stables i streg ovenpå |
| 19,2 | Ikk' tid til at ha' nogen dame på | klør dame i en ring. *NEJ*: hun bliver krydset over |
| 21,3 | For det' seks cifre, Oli | kilometertælleren står på 86490. Stregen skriver et nul mere, så der er seks |
| 23,1 | Store sedler, småpenge, det' for småligt | mønter i en hånd. Sedlen tegnes stor, og mønterne bliver kradset over |
| 25,5 | En aften, ikk' en seng og vågn' op i | en tom bænk om natten. Lampen er tegnet, og bænken bliver til en seng med dyne, z'er og vækkeur |
| 27,6 | Det' kun penge, der' min hobby | lystfiskeren uden fisk får en 1000-kr.-seddel på krogen |
| 30,3 | De ved, jeg' ok, ved, jeg' en af drengene | filmstrimmel med rapperen fra musikvideoerne. Ringe om drengene |
| 33,0 | Jeg betaler bar', jeg ser ikk' på regningen | bonen bliver kradset over |
| 35,4 | Ta'r pengetræk, laver ikke et fejltrin | en skakbrik flyttes. En linedanser går på den gule streg |
| 37,5 | Smiler altid, så længe der tikker skejs ind | smilet får et glimt, og hullerne i filmstrimlen bliver til mønter |
| 39,9 | Vi har al' drøm' at jagt' | en hund jager en seddel med vinger. Total, tæt på, total, og så slipper sedlen væk |
| 42,9 | Drømmer privatjet, drømmer yacht | bus 5C til Nørrebro får vinger og letter. En svanebåd får skrog, dæk og flag |
| 45,9 | Bar' gi' mig den check | filmstrimlen: på hvert *check* bliver en tegning til et rigtigt farvefoto |
| 47,7 | Ind på kontoen, la' dem gå tjep | mobilen igen, nu i farver: 1.000.000,00 og rigtige danske sedler, der flyver ud |
| 50,7 | Bar' gi' mig den check, ind på kontoen | notesbogen: ☑ LIKE ☑ FØLG ☑ SKRIV på de tre *check* |
| 54,0 | tjep | hånden igen. Det gule løber ud af den i tre ryk, og den er tom, som da vi begyndte |

**Det, der bærer den:** hvert foto mangler præcis dét, sangen siger. Farverne kommer først, da drømmene bliver til virkelighed ved 45,9, og de forsvinder igen på *tjep*.

**Rettet undervejs:** ti tegnede sedler på én gang blev til rod, millionen blev stående på kontoen, elleve ord var tændt i under 0,3 s, *CHECK* lå oven i linjen over sig, hundens bagkrop manglede i masken, og sceneafsnittene med smilet og hunden stod for stille, så de fik klip på takten.

## §BO Ledningen (Finn Askew – Music All Over Her Body, 2026-12-29)

**Idéen i én sætning:** musikken er bogstaveligt all over her body: ét langt høretelefonkabel fra en iPod løber hen over hendes jeans, og på hvert ord strammer det sig til det, han synger.

**Lodtrækning:** scriptet trak lys, fyrværkeri og søgning, og det kunne ikke bære en sang om at høre musik sammen. Valgt i stedet: *rigtige ting i rigtigt lys*, form *rejse* (én tagning), coveret *som en ting* (på iPod'ens skærm).
**Rammen:** 55,73 s = 18 takter ved 77,5 BPM, 1672 billeder. Udsnit fra 0:12,4 til 1:14,3. To takter midt i (gentagelsen af "I lost my love … music all over her body") er klippet ud, og vers 2 er ikke med. MUSICFRAMES, note "POV: you gave her the left earbud", LIKE / FOLLOW / COMMENT. Kode: `template/lys/ledning/`.

| Tid | Tekst | Det, der sker |
|---|---|---|
| 0,0 | (body) | danseren er syet i tråd på bukserne og danser over iPod'en. Kablet er hendes omrids |
| 0,6 | I like how she glow, light bulb | kablet løber ind i en pære og bliver til glødetråden. Den tændes på *glow*, og kameraet kører ind i lyset |
| 3,7 | Attracted to her flame, 'cause it don't burn out | ud af lyset og ned i en Zippo. Flammen er kabel og gul tråd. På *burn* er den ved at gå ud, og så rejser den sig igen |
| 6,9 | Pretty, pretty rings, white gold | to ringe glider ind på ledningen, en for hvert *pretty*, og griber fat i hinanden. De glimter i hvidguld |
| 9,8 | There's something in the bass | ledningen er rullet op til en højttaler om en jeansknap. Stoffet buler ud på hvert bas-slag |
| 12,5 | You and me | L rejser sig på *you*, R på *me* |
| 14,3 | Don't it sound like destiny? | de to ledninger bliver til et hjerte, og det bliver syet rødt |
| 17,5 | It's a super symphony | g-nøgle, fem linjer af syning og nitter som noder |
| 22,2 | She got me like, she got me like | R alene, viklet ind. Knuden strammer på hvert *like* |
| 25,4 | Trippin' | en Nike-sko snubler over ledningen |
| 26,0 | But I never took no shroom | den tomme ledning, og så er den en svamp i skævt lys, og hele stoffet snor sig |
| 28,7 | Recognize myself, I'm a damn fool | et håndspejl med dug. Finns pressefoto kommer frem på *myself*, og på *fool* får spejlet narrehat med bjælder |
| 32,0 | I lost my love to the party | L og R ligger sammen. L ruller væk, og på *party* er der diskokugle |
| 35,2 | Music all over her body | danseren bleget ned i denim med ledningen om sig og nodelinjer hen over hele kroppen |
| 38,0 | If I had some pride | en løve med manke af kabel (*pride* er også en løveflok) |
| 39,3 | I would go home | manken folder sig ud til et hus. Lyset tændes på *home* |
| 40,8 | But I cannot relax on my damn own | R ligger alene på den store, tomme flade, og kameraet trækker sig væk |
| 44,1 | Bass note | basnøglen |
| 44,9 | Tryna take her home | bil med L og R i forruden og knapper som hjul |
| 47,2 | Key change | bilnøglen skifter: Mercedes, BMW, Porsche |
| 48,0 | Tryna rock her soul | guitaren, syet i orange, og strengene svinger |
| 50,5 | I lost my love to the party | L løber rundt om kuglen, og R ligger udenfor |
| 52,6 | (outro) | iPod'en i lommen med menuen Like / Follow / Comment |
| 53,8 | Music all over her body | zoom ud: ledningen går op i den syede danser. *Now Playing*. Forfra |

**Det, der bærer den:** L og R er de to. De bliver til et hjerte, L går til fest, og R bliver liggende. Den historie kan følges uden lyd.

**Rettet undervejs:** stoffet var for lyst og groft, pæren var mælkehvid, iPod'en brændte ud, diskokuglen manglede i den anden fest, skoen stak ind i nabostedet, kablet blev skåret skarpt af ved ringene, og fem ord stod under 0,3 s.

## §BP Hotelfacaden (Kundo – Shen Mao, 2026-12-29)

**Idéen i én sætning:** Shen Mao er et hotel, og hvert af de 6400 vinduer er en billedprik: de tænder, slukker og trækker for på ordet, så huset selv viser det, han siger, og til sidst ham.

**Lodtrækning:** rapper-foto, form *portræt*, coveret som *farver* (rød, orange, gul). Det trukne medie (kameraets søger) lignede Engangskameraet og Kontaktarket, og et forsøg med en elevator lignede Big Suite. Derfor facaden: kartoteket havde intet hus, der selv er skærmen.
**Rammen:** 56,5 s = 28 takter ved 118,96 slag i minuttet, 1695 billeder. Udsnit 0:57,4 til 1:55,9: anden halvdel af omkvædet, hele vers 2, broen og de første fire takter af det sidste omkvæd. Én tom takt før omkvædet er klippet ud, og vers 1 er ikke med. RAPFRADK, note "POV: du har booket et værelse på Hotel Shen Mao", LIKE / FØLG / SKRIV. Kode: `template/lys/hotel/`.

| Tid | Tekst | Det, der sker |
|---|---|---|
| 0,0 | Outside, street lights | fortovet foran hotellet. En Mercedes holder ved lobbyen, vinduerne slukker, og gadelygterne tænder på *street* og *lights* |
| 4,3 | Hotel | op i luften: HOTEL-skiltet tænder ned ad siden, og alle vinduer vågner |
| 5,9 | Kom og se mig | vinduerne bygger Kundos smil, ét ad gangen |
| 8,3 | Shen Mao | tagskiltet, ét ord ad gangen, og en farve fra coveret løber ned ad huset |
| 9,9 | Fuck et penthouse | de tre øverste etager tænder i guld, og en hånd af vinduer rejser langefingeren mod dem |
| 12,0 | I burd' allesammen | tæt på: der er folk i alle vinduer |
| 13,9 | Tage noget ansvar | de trækker alle gardinet for. Én når ikke at gemme sig |
| 15,7 | Direkte ud ad motorvejen | huset er E45 mod Vejle, med hvide og røde lygter |
| 18,6 | Overgearet, borderline | vinduerne er sangens egen equalizer, og på *borderline* slår den over den røde streg |
| 20,5 | Vi stod ude i solen | nat bliver til dag, og solen spejler sig i ruderne |
| 22,5 | Selvom det var hårdt arbejde | en vinduespudser i sin gondol, midt i solen |
| 24,3 | Du faldt som en meteor | meteoren falder ned langs huset og lyser hver karm op |
| 26,6 | Landede hernede på jorden | nedslaget sender en bølge op gennem etagerne, og vinduerne bliver til jordkloden |
| 28,6 | Ramt' mig med blinde ord | alle persienner (*blinds*) ryger ned, og ordene står i blindskrift |
| 30,6 | Jeg fik så meget indenbords | huset fyldes med øl, med skum på |
| 33,2 | Uforsvarlig | et fjernsyn ryger ud gennem ruden |
| 34,9 | Tendenser, jeg har dem | og så alt det andet: kuffert, stol, sko, Nokia, sedler |
| 37,1 | Vi' så farlige | en tiger, og på *farlige* fire flænger |
| 38,7 | Sidste timer var så poppin' | uret går 03:00, 04:00, 05:00, og så er der fest på hvert værelse |
| 41,2 | Telefonen larmede | én telefon i ét vindue. På *larmede* vågner hele huset |
| 42,7 | Ka' ikk' mærk' min sjæl og arme | en figur af lys. Sjælen går op i blåt, og armene slukker |
| 45,2 | Du vil gerne ha' mig | et banner med Kundos foto ruller ned ad facaden |
| 46,7 | Men jeg ta'r den hele vejen | elevatoren, fra stuen til skiltet og månen |
| 48,9 | Outside, street lights | gaden igen, nu med en BMW |
| 52,8 | Hotel, kom og se mig | ♥ LIKE, ✚ FØLG, 💬 SKRIV i vinduerne |
| 55,6 | (loop) | kameraet dykker ned til Mercedesen, hvor det begyndte |

**Det, der bærer den:** man vil hele tiden vide, hvad huset bliver til bagefter, og hver tur helt tæt på minder om, at det er rigtige værelser.

**Rettet undervejs:** neonrørene havde pigge (nu tegnet af et afstandskort), gaden lignede sand, månen lå foran huset, portrættet med foldede hænder blev et kranie og er nu et banner, FØLG lå bag HOTEL-skiltet, figuren var et piktogram uden krop, og de faldende ting druknede i oplyste værelser.

## §BQ Uden for billedet (Maluda – Napoli, 2026-12-30)

**Idéen i én sætning:** hver linje er en story fra "Italien", og så trækker kameraet sig ud af telefonen og viser, hvordan den er lavet derhjemme: *Napoli* er pizzeriaet på hjørnet.

**Lodtrækning:** skærm, form *afsløring*, coveret som *farver*, rolig klipning. Det trukne medie (Tekst-TV) kunne ikke bære sangen: den handler om *stories*, *likes* og om at poste fra et hotel, når man er hjemme. Derfor en telefon. Kasketten på coveret er rød, og rød er den eneste farve uden for telefonen.
**Rammen:** 54,5 s = 30 takter ved 132 slag i minuttet, 1636 billeder. Udsnit 1:44,6 til 2:39,1: de sidste to linjer af omkvædet og hele vers 2. Vers 1 og de andre omkvæd er ikke med. RAPFRADK, note "POV: hun er "i Italien" igen", LIKE / FØLG / SKRIV som klistermærker i storyen. Kode: `template/lys/udenfor/`.

| Tid | Tekst | Storyen | Uden for billedet |
|---|---|---|---|
| 0,0 | Italien, Napoli igen | flyvinduet "over Alperne" | et toiletbræt foran en plakat |
| 3,4 | Hun vil til Italien, Napoli igen | udsigten over bugten | en plakat på pizzeriaet, og neonskiltet *Napoli* er selv ordet |
| 7,2 | Hun vil gerne være rig | en vifte af 1000-kr.-sedler | |
| 8,4 | men ikke married | ringen, og afstemningen *Gift?* NEJ 100 % | |
| 9,4 | tage til fashionweek i Paris | Eiffeltårnet i aftenrødt | en souvenir på radiatoren |
| 12,4 | Og når hun kommer hjem | | lejligheden, som den er: tøj, pizza og cola |
| 14,6 | poster hun stadig stories | telefonen leder efter det ene pæne hjørne | "Deler story" |
| 17,0 | fra sit hotel | svaner af håndklæder | hendes egen seng |
| 19,1 | mad struggles med sin mor og far | drinken i solnedgang | køkkenet. Mor: *Er du hjemme?* Far: *Ring til os* |
| 22,1 | så store planer for sin fremtid | samlevejledningen FREMTID fra IKEA, tegning for tegning | papskiver og værktøj. 214 dele mangler |
| 26,1 | Ude er godt, men hjemme' bedst | stranden | en stueplante foran en plakat, og broderiet på væggen |
| 27,6 | Har du nogensinde hørt den? | musikmærket NAPOLI, Maluda, og ind i coverets sorte stjerne | |
| 29,4 | Det her liv det bare en test, regner med at blive kendt | MIG på Walk of Fame | folie på stuegulvet, hendes egne sko, og en blitz på *kendt* |
| 32,9 | Hvad er det, du vil gemme væk | palmen i sollys | alt rodet skubbes ud til siderne, lige uden for billedet |
| 36,7 | Tjekker hele tiden sine likes | 0 likes, set af mor, far og Maluda | sengen kl. 02:14 |
| 40,9 | Paris, Venedig, Milano | tre storyer på en terning | tre postkort på køleskabet |
| 43,2 | svært ved at finde hjem | | sedlen: *Kommer du hjem og spiser? Kh. mor* |
| 44,6 | Svært ved at holde på mennesker | tre skygger, "alle mine venner" | frakker og hatte på en knage. På *mindes* går lyset ud |
| 48,1 | Klubtøj med borde og flasker | champagne og lametta | badeværelset og vaskemaskinen |
| 50,9 | hvor ryger de penge hen? | sedlerne blæser ud af telefonen | |
| 51,7 | Baby, det her liv, det løber | løb langs havet, LIKE FØLG SKRIV | et løbebånd foran en væg |
| 53,7 | ingen vegne | næste story er flyvinduet igen | (loop) kameraet kører ind i den |

**Det, der bærer den:** man lærer reglen på to sekunder, og så glæder man sig til at se, hvad det næste flotte billede i virkeligheden er. Og historien vender til sidst: dem, der ser hendes stories, er mor og far.

**Rettet undervejs:** toilettet var rustent og er formet om, plakaten på ledige vægge blev spejlet i kanten, køkkenbeskeden var for lille, vejledningens titel stod der før ordet, vandmærket lå oven i fire vigtige tekster, SKRIV stod under TikToks knapper, og sedlerne forsvandt i klippet i stedet for at flyve videre.

## §BR Uroen (Noah Carter – Vis dit hjerte, 2026-12-30)

**Idéen i én sætning:** hjertet i et ur hedder *uroen*, så hele videoen er ét ur: han er skiven, viserne er DIG og MIG, og hjertet sidder bag en låge på hans bryst.

**Lodtrækning:** foto-ting, medie *værksted*, form *tæller*, coveret *slet ikke*, én tagning med kameraet fremad. Urmagerens værksted blev til selve uret. Tælleren er vinduet *Hun vågner om*, der går fra 7.08 til 0.00.
**Rammen:** 54,6 s = 33 takter ved 145,17 slag i minuttet, 1637 billeder. Udsnit 0:12,5 til 1:05,4 og takten lige før: hele vers 1 og hele omkvædet. Vers 2, broen og sidste omkvæd er ikke med. RapFraDK, note "POV: hjertet i et ur hedder uroen". Kode: `template/lys/uro/`.

| Tid | Tekst | Uret | Kameraet |
|---|---|---|---|
| 0,9 | Elsker dig så højt | viserne slår sammen ved kl. 12 | ind på ansigtet |
| 2,0 | kan aldrig elske nogen igen | de skilles | ud |
| 3,9 | Kan man dø af at være forelsket | alt går i stå, og lyset går ud. Så tikker det igen | tæt på ansigtet |
| 5,3 | bare venner | viserne peger hver sin vej | hele uret |
| 7,5 | Verden ved mine fødder | måneskiven drejer, og jordkloden kommer op under ham | ned til ruden |
| 8,6 | hvorfor du ikk' i mine arm' | viserne er armene, og de er tomme | ud |
| 10,7 | tage det hel' tilbage | viserne spoler baglæns og fejer to ældre fotos frem, og tælleren går op | uret drejer med |
| 12,8 | hvis jeg bare ku' | alt snapper tilbage | ansigtet |
| 13,9 | Du elsker mig så højt | hendes viser rejser sig | følger skiltet |
| 15,1 | du siger du dør | hendes viser falder slapt ned og svinger ud | falder med |
| 17,1 | sammen med andre | to stålvisere mere: HAM og HENDE | ud |
| 18,6 | beg' to bedre steder | hvert par i sit lys | delt skærm |
| 20,8 | Hr. og Fru Hov | viserne støder sammen, og glasset revner | slag |
| 21,7 | fuck skal man gøre | reparationssedlen: *Hr. og Fru Hov, uroen er løs* | |
| 23,2 | mennesker | et fingeraftryk på glasset | nærbillede |
| 24,0 | Ses med dem der er ligeglade | HAM og HENDE er der igen | ud |
| 25,6 | tag hjem til dem vi elsker | huset i ruden tænder lys | ned til ruden |
| 27,2 | Vis dit hjerte | lågen på brystet flækker i zigzag | |
| 28,1 | frem | kameraet kører ned gennem hullet, og uroen svinger om et guldhjerte | dyk |
| 29,7 | Før du glemmer mig | HUSK MIG bliver slebet væk | |
| 31,9 | tanken som der tæller | tælleren suser ned | |
| 33,3 | Jeg' væk | medaljonen med hans foto vender: *GIK KL. 06.58* | |
| 34,6 | når du vågner | tælleren er 0, hammeren slår, og det bliver morgen | kvart omgang |
| 36,7 | Så nyd mig mens du kan | gangreserven: HELE NATTEN, EN TIME, ET KYS, TOM | |
| 39,7 | Vi' ustoppelige sammen | to tandhjul griber fat, og alt drejer | |
| 42,6 | en sårbar kamp | en tand knækker, gnister, og alt står stille | |
| 46,5 | For du er væk | hendes hjul er væk. Kun rubinen er tilbage | |
| 48,0 | når jeg vågner | op gennem hullet til koldt morgenlys. Kun én viser | op |
| 50,0 | var du nogensinde her | fingeraftrykket, det eneste bevis, fordamper på *her* | nærbillede |
| 52,7 | LIKE, FØLG, SKRIV | alt spoler baglæns til billede 0: revnerne heler, og hun kommer tilbage | ud |

**Det, der bærer den:** ét billede, alle forstår (to visere, der leder efter hinanden), og et hjerte, man først ser, når *hjerte* bliver sunget. Slutningen spørger, om hun var der, og det sidste bevis forsvinder.

**Rettet undervejs:** første halvdel viste hele uret hele tiden og fik nye udsnit til hver linje. Slibningen og det blå blev dæmpet efter look-tjekket. Medaljonen var sort, delelinjen lå på tværs, og fem skilte lå bag teksten.

## §BS Løgnedetektoren (D1MA – I Know, 2026-12-30)

**Idéen i én sætning:** hendes kæreste har sat D1MA i en løgnedetektor: spørgsmålene står på papiret, sangen er svarene, og maskinen siger SANDT eller LØGN.

**Lodtrækning:** rapper-foto, form *næsten ingenting*, coveret *farverne*, langsomt fremad i én tagning, ordene ligger der på forhånd. Fotos af rapperen er med fem gange, men maskinen er hovedpersonen, så den er skrevet ned som foto-ting og *tæt på tingen*. Orange og creme er fra coveret.
**Rammen:** 54,7 s = 104 slag ved 114 slag i minuttet, 1642 billeder. Udsnit 0:31,7 til 1:26,5: hele omkvædet og de to linjer, der fører ind i det. Starten af vers 1 og hele vers 2 er ikke med. RapFraDK, note "POV: hendes kæreste har en løgnedetektor". Kode: `template/lys/loegn/`.

| Tid | Tekst | Papiret | Maskinen og kameraet |
|---|---|---|---|
| 0,0 | At du f*cker med en smooth operator | nålene har tegnet D1MA som bølgelinjer | HAM og HENDE skriver i hver sin side |
| 1,9 | Hun siger: "Oh, well | hendes pen svinger ud og skriver det selv | |
| 3,2 | I can only kiss you, if you don't tell | *Spørgsmål 1: Har du kysset min kæreste?* Et læbestiftkys og bilag A: finger på læben | |
| 5,3 | Lay low, meet me at the hotel | LAY LOW ligger ned, dørhænger: *Forstyr ikke* | lampen bliver dæmpet |
| 7,0 | Ender ind' i Holiday Inn | *Hvor var du i lørdags?* Nøglekortet til værelse 114 | |
| 9,7 | holder sig vågen for mig | pennen tegner et øje, der åbner sig, og nålene fylder det ud | |
| 12,2 | Har ventet på jeg svared' | pennene står stille, og blækket løber ud i klatter | tæt på nålene |
| 14,2 | jeg ta'r herfra med hende | tre spor. HAM og HENDE går over i hinanden og ud, DIG bliver tilbage alene | |
| 17,2 | I don't catch feelings, girl | *Har du følelser for hende?* Stempel: **LØGN** | rød lampe |
| 18,5 | I catch flights | boardingpas CPH til RAK. Stempel: SANDT | |
| 19,5 | Brrp i den whip, tryk sport | | ned til knappen SPORT, der bliver trykket ind og lyser |
| 20,9 | butterfly doors | rød McLaren, hvor dørene går op på ordet | |
| 22,5 | get the f*ck out my face | siden bliver flået af | slag |
| 23,6 | B*tch, I'm ballin' of course | basketbold, der hopper hen over siden | |
| 25,1 | headline tour | bilag C: ham på scenen | |
| 26,7 | lacag comin' my way | danske sedler kører op af maskinen | |
| 27,9 | business off-shore | visitkortet glider ud over kanten | |
| 29,3 | Skatte-far scorer | brevet fra SKAT | |
| 32,0 | Hvor'n sku' jeg kende hende? Oh Lord | *Kender du hende?* Alle tre penne går amok | alt bliver rødt |
| 33,5 | min ven i Tom Ford | labelen | |
| 35,1 | heavy guarded | tre af ham bagfra, skulder ved skulder | |
| 36,3 | comfort | | ned til knappen COMFORT, blåt lys |
| 37,6 | suicide doors, når jeg sætter mig ind | lampen går ud. Lyset kommer gennem prikker i papiret: stjernehimmel, Rolls-Royce Wraith og logoet | mørkt |
| 40,5 | Vi forsvinder uden spor | nålen er tør. FORSVINDER falmer, og UDEN SPOR er kun trykket ned i papiret | strejflys fra siden |
| 41,9 | Og hun griner af alt | hendes latter i orange bølgelinjer | |
| 43,0 | hva' du gjorde for hende | kærestens liste: *hentede hende kl. 04, lavede lasagne …* Hendes pen skriver *ha!* | |
| 44,6 | du sørgede for hende | bilag F: roser, 24 stk. | |
| 46,7 | Du åbnede døren for hende | en dør i papiret går op, og i døren står D1MA | kameraet kører ind gennem døren og ud i lyset |
| 48,9 | så'n jeg vidst' | *Hvordan vidste du det?* Stempel: **SANDT** | hvid lampe |
| 50,4 | trust no b*tch, 'cause I know | LIKE, FØLG og SKRIV er tre felter, der får flueben | rød lampe, så hvid på *know* |
| 52,9 | (loop) | papiret rykker om til portrættet igen, og *At du* bliver sunget | |

**Det, der bærer den:** maskinen har en mening. Man venter på, om den siger LØGN, og på *I know* siger den for første gang SANDT med hele lampen.

**Rettet undervejs:** 35 ord stod for kort, fordi papiret rykkede, før ordet var læst. Gitteret og de blege ord var væk, fordi gennemsigtigheden blev læst forkert. Sedlerne dækkede teksten, silhuetten i døren manglede hovedet, og maskinens navneskilt kørte ind i vandmærket.

## §BT En omgang til: alt, Don Domingo bestiller, er rundt ("Suspekt feat. Lukas Graham – Søndagsbarn", ny idé, 2026-12-30)

**Idéen i én sætning:** verset er én lang bestilling ("ti af hver, tak", "far ska' ha' lidt mer'"), så det bliver en *omgang*: en runde drinks og en tur rundt. Alt, teksten nævner, er noget rundt på præcis samme sted, og hver ting bliver til den næste uden et eneste klip.

**Udsnit:** hele vers 2 og de to gange "Roder rundt" (96,42 → 152,42 i mp3'en) = 56,0 s = 28 takter ved 120 BPM. Brugeren bad om 55 s, men så ryger sidste ord. Omkvædet er ikke med.

**Udseende:** rigtige materialer set lige oppefra i skarp sol fra venstre med lange skygger og palmeblade. Coverets to farver: gulvene er kun midnatsblå eller hvide, og gul er eneste accent. Ren Anton, creme på blåt og dyb blå på hvidt. Rapperne er med ét sted: som pressefotoet i et Canon-objektiv på *se mig*.

| Tid | Linje | Den runde ting | Skiftet ind |
|---|---|---|---|
| 0,0 | Liderlig' kvinder | lommespejl med himmel, kys på glasset | skummet falder sammen (loopet) |
| 1,0 | solen skinner, Don Domingos | Rolex Day-Date, dagen hopper SÁBADO → DOMINGO | solen i spejlet blænder |
| 3,0 | fler' bohemer, poserer ned af stranden | parasoller, der slår op én for én | uret vender som en mønt |
| 4,7 | så de nemmer' ka' se mig | Canon-linse, blænden åbner sig om Suspekt | kameraet kører hen ad stranden |
| 6,0 | stråhat, dolk, søndagsproblemer | hatten er et solur, dolken er viseren, skyggen stopper ved SØN | hatten lander på linsen |
| 8,0 | bruger ikk' kræfter, jeg er | Eleiko 20 kg | verden glider, skiven ruller ind |
| 9,9 | far ska' ha' lidt mer', ti af hver, ti af hver slags | glas, der løber over → ti ens → ti forskellige | ind gennem hullet i skiven, glasset skrumper |
| 14,8 | ti Nike Air Max | ti sko som eger i et hjul | drinksene slynges ud |
| 17,0 | festaber, ude hele natten, de gamle bailer | abe i et koøje → diskokugle → månen → lommeur, der ruller hjem | ind i abens øje |
| 20,0 | hvidvin på min Escalade | Cadillac-fælg med vin over | verden glider den anden vej |
| 21,8 | vågner op, min sexede dame | vækkeur med SØNDAG, kys på glasset | øjenlåg |
| 24,7 | skål i Pouilly Fumé | to glas mødes, proppens ende | to halvdele dug mødes i skålen |
| 26,3 | proletar, jeg vasker gulv i Moët | moppe → champagnekapsel | moppen tørrer det gamle væk |
| 28,0 | mousserende musiker, strålende bouquet | LP med bobler og coveret som etiket → buket | mønt, solstråler |
| 30,0 | vi lever lige nu, åbne rosé'en | ur, hvor alle tal er NU → proppen lige i kameraet → rosé | urviser, uret skrumper til proppen |
| 32,8 | morgensex, pandekager, hva' tror du jeg laver | dørhåndtag med VIL IKKE FORSTYRRES → pandekager, siruppen skriver ? | glasset løber over og ud, døren går op |
| 38,1 | hvis du overnatter her | hotelbrik nr. 7, natlampen tændes | verden glider lodret |
| 40,1 | roder rundt med stuepige | Roomba med stuepigekappe, der suger propper op | den suger billedet ind |
| 41,9 | pi-pisser i jacuzzi'en | Jacuzzi med badeand, vandet bliver gult | ring i vandet |
| 44,1 | kigger på den so | en gris i koøjet, trynen helt fremme på SO | afløb |
| 45,6 | min kone gi'r mig hovedpine | vielsesring, der strammer → T-R-E-O i et glas vand | koøjet falder ud, vandet stiger |
| 48,0 | gentagelsen | robotten med anden på, så jacuzzien, og kapslerne LIKE, FØLG, SKRIV; grisen med festhat; ringen; Treo bruser op | robotten kører over, næseboret |

**Motoren:** `template/lys/rundt/` (README med alle ting, skift og fælder).

**Rettet undervejs:** gulvene havde fire farver og for meget struktur (look-tjekket: farve 0,22 → 0,13, kanter 0,15 → 0,07); alle bobler var hvide klatter (alfa); lommeuret og dolken stod på højkant; anden lignede et æg; "GI'R MIG" stod med creme på hvidt, til linjen blev delt i to farver; LIKE, FØLG og SKRIV lå for lavt.

**Valgt fra:** "Spørg' ikk' om din alder" (omkvædet) og vers 1 er ikke med. *Morgensex* og *liderlig'* bliver vist med et dørskilt og læbestift, aldrig med mennesker.

## §BU Oplysningsfilmen (Shooter Gang – Hverdagsting, 2026-12-30)

**Idéen i én sætning:** hele videoen er en oplysningsfilm fra 1950'erne om en gangsters hverdag, og alt det, der ikke er normalt, får klistret den samme lille røde mærkat på: HVERDAGSTING.

**Lodtrækning:** film, stumfilm, coveret *som en ting*, form *sted med ting*, næsten hvidt med sort tekst og én farve, ingen rapper. Bygget som *billedserie*, for hver linje er et nyt filmklip. Der er ca. 45 skift på 56,7 s, altså flere end de 20-30 i minuttet, der blev trukket, fordi vokalen er så hurtig.
**Rammen:** 56,73 s = 104 slag = 26 takter ved 110 slag i minuttet, 1702 billeder. Udsnit fra 17,515 s: hele omkvædet, hele vers 1 og tre fjerdedele af omkvæd 2. Vers 2 er ikke med. RapFraDK, note "POV: din hverdag er blevet en oplysningsfilm fra 1954". Kode: `template/lys/oplysning/`.

| Tid | Tekst | Filmklippet | Overgangen ind |
|---|---|---|---|
| 0,0 | Står op, tænker f*ck det hele | vækkeur på 7, mand i stribet pyjamas på sengekanten | billedet hopper i filmporten |
| 1,9 | Hver dag det samme, ja, kald det en **hverdagsting** | samme tandbørstning på fem rækker: MAN, TIR, ONS, TOR, FRE | rækkerne kommer én ad gangen |
| 4,6 | Chaufføren han har lige sagt op | chaufføren råber ud ad ruden og går så sin vej | skråt, lysglimt |
| 7,6 | så vi stresser om en ny, ja. Kald det en **hverdagsting** | rattet uden chauffør | blænden lukker og åbner |
| 9,2 | Fang mig på torvet | menneskemylder på torvet set oppefra | urviser |
| 10,1 | med en brumbasse i munden | cigar i mundvigen, og en ægte humlebi lander på den | lup |
| 11,1 | og nogen klip klapper på. Det er en **hverdagsting** | kasseapparat, og bundter af tusindkronesedler lander | glimt, røg |
| 13,4 | Normalt vi overtræder loven | betjenten løfter hånden | filmen brænder over |
| 15,0 | gir' en f*ck for en straf, ja. Kald det en **hverdagsting** | dommeren slår i bordet, forbryderfoto fra Terminal Island | persienne, blitz |
| 17,7 | Sent om natten ind' i studiet | San Francisco om natten, ON AIR-skiltet tændes | lyset går, lyset tændes |
| 19,0 | med en Jack D | glasset og flasken med det ægte mærke | pisk |
| 19,6 | skriver poesi, hvert rim har jeg gennemtænkt | hånden, der skriver | glider ned |
| 21,8 | f*ck en topline, jeg har bars | pladen bliver skåret, et gitter (*bars* = tremmer) | viser, tremmer |
| 23,1 | jeg vil indspille meget på mit hjert', så de ord kommer lige til | mand i studiet, så et bankende hjerte | dør, negativ |
| 26,4 | Ka' ikk' længer' gi' en f*ck for de folk, de er fake | mannequindukker, og hovedet drejer på *fake* | slag |
| 28,5 | Nu er jeg fuld fokuseret | et øje, der bliver skarpt på ordet | øjenlåg |
| 29,9 | på kun at get paid | coverets seddeltæller i et fjernsyn fra 1961 med rødt 100, og sedlerne flyver ud | ind i pupillen |
| 30,7 | (Onsdag) Kommer ud af barbershoppen med en frisk ny fade | nedtællingscirklen med ONSDAG, barberpælen, maskinen i nakken, og filmen *fader* | glimt, striber |
| 33,0 | Har et møde klokken seks, men jeg kommer nok late | uret spoler frem til seks, manden sover | hvidt, hop |
| 35,2 | (Torsdag) F*ck det hate og deres jalousi | sladder i øret, kvinden, der kigger ondt | lup, dør |
| 37,2 | ka' mærk' loyaliteten er blevet ironi | hunden sidder trofast og går sin vej på *ironi* | pisk |
| 39,6 | Ders' brormands ord har ikk' nogen garanti | to venner, og GARANTIBEVIS på brormands ord rives midt over | vendt blad |
| 41,5 | for nogen gange er venner virkelig din enemies | fire venner om et bord, så slås de | klip på slaget |
| 43,6 | (Fredag) hele omkvædet igen | samme klip, men nu sidder mærkaterne der allerede, og der kommer flere | blænden åbner |
| 53,0 | (slut) | LIKE, FØLG, SKRIV som tre små mærkater | toner ud i hvidt og ind i vækkeuret |

**Det, der bærer den:** mærkaten er vittigheden. I første omkvæd bliver den sat på én ting ad gangen, og i andet omkvæd er alt mærket på forhånd, fordi det nu er hverdag.

**Rettet undervejs:** en kant ved y 545, hvor det hvide begyndte; humlen svævede over cigaren; ON AIR var skåret af; JD-etiketten var for lys; hjertet, tremmerne og vennerne blev byttet til tydeligere film; hjertefilmens titel blinkede i negativ; kornet var så groft, at look-tjekket faldt på det; "Sent om natten" lå 0,2-0,6 s for tidligt i vokalen (mixet og spektrogrammet gav de rigtige tider); fire mærkater rørte vandmærket; 31 ord stod for kort til at blive læst (`laesbar`).

**Min tolkning, sagt til brugeren:** *klip* er bundter af sedler, *brumbasse* er en humlebi, og *bars* er både rim og tremmer.

## §BV Uden chauffør (Shooter Gang – Hverdagsting, anden udgave, 2026-12-31)

**Idéen i én sætning:** *Chaufføren han har lige sagt op*, så bilen kører selv, og hele hverdagen bliver set fra bagsædet af en Mercedes uden nogen bag rattet.

**Hvorfor:** brugeren sendte fem referencer med AI-billeder og klip fra musikvideoer og sagde "også lav hverdagsting om også lav den nu". Undervejs kom et foto af en Mercedes-AMG-kabine: "KAN DU SE BIL LOGOEDE HER DU SKAL LAVE TIL MERCEDES / LIGESOM HER".

**Udseendet:** *Oke*: næsten sort, magenta fra venstre og guld fra højre, lys der slår på slagene og går helt ud på "sagt op", og creme Anton på en rolig, mørk flade i øverste tredjedel.

**Vittigheden, der går igen:** et duftetræ med HVERDAGSTING falder ned foran kameraet, hver gang ordet bliver sunget. Hver gang en ny farve og en ny dag: duft af mandag, tirsdag, onsdag … De gamle bliver hængende i spejlet. Slutkortet er tre duftetræer: LIKE, FØLG, SKRIV.

| Tid | Linje | Billede | Skift |
|---|---|---|---|
| 0,0 | Står op, tænker f*ck det hele | kabinen, rattet drejer selv, rapperen sidder i bakspejlet | – |
| 1,8 | hver dag det samme | den samme gade springer tilbage på hvert slag, og kun dagen på skærmen skifter | går tæt på |
| 3,6 | kald det en **hverdagsting** | bakspejlet, træ 1 | klip |
| 4,6 | Chaufføren han har lige sagt op | kasket og opsigelse på sædet, kameraet drejer ind på brevet, lyset går ud på *op* | blink |
| 6,3 | så vi stresser om en ny | rapperen slår ud med armene på bagsædet (musikvideoen), så skærmen: SØGER NY CHAUFFØR, INGEN I NÆRHEDEN | hovedet drejer |
| 7,6 | **hverdagsting** | kabinen, træ 2 | blink |
| 9,3 | Fang mig på torvet | banden går mod bilen (musikvideoen gennem forruden), navigation: TORVET 0 M | klip |
| 10,1 | med en brumbasse i munden | kraniemasken i bakspejlet, og en humle lander på glasset | hovedet drejer |
| 11,2 | nogen klip klapper på, **hverdagsting** | tusindlapper klasker ned på sædet, træ 3 | går tæt på |
| 13,5 | overtræder loven | speedometeret løber fra 50 til 130, og blåt lys fylder bilen | blink |
| 15,8 | gir' en f*ck for en straf | fartkameraets sort-hvide billede af bilen, nummerplade HVERDAG, rød ramme om det tomme sæde: FØRER: INGEN | blitz |
| 16,6 | **hverdagsting** | bakspejlet, træ 4 | klip |
| 17,7 | sent om natten ind' i studiet | baggyden: skiltet STUDIET tænder rødt på ordet | hovedet drejer |
| 18,9 | med en Jack D | flasken i kopholderen med det ægte mærke | klip |
| 19,6 | skriver poesi, hvert rim gennemtænkt | en finger skriver i duggen på ruden | går tæt på |
| 21,9 | f*ck en topline, jeg har bars | søjlerne på bilens skærm slår i bund | blink |
| 23,1 | indspille meget på mit hjert' | hjertelampen banker i instrumentet, REC | klip |
| 25,0 | så de ord kommer lige til | koncerten (musikvideoen) lige foran forruden | går tæt på |
| 26,4 | de folk, de er fake | mannequiner i et butiksvindue, neon: FAKE | hovedet drejer |
| 28,5 | fuld fokuseret | ruden er sløret af regn, og viskeren gør den skarp på ordet | klip |
| 29,7 | get paid | tusindlapper blæser mod forruden | blink |
| 30,9 | barbershoppen, frisk ny fade | barberpælen gennem sideruden, og billedet *fader* nedefra | hovedet drejer |
| 33,0 | møde klokken seks, men jeg kommer nok late | 18:00 på skærmen, så en kø af røde lygter: ANKOMST 18:47 | går tæt på |
| 35,6 | hate og deres jalousi | øjne bag en persienne, som klapper i på ordet (jalousi er også en persienne) | hovedet drejer |
| 37,2 | loyaliteten er blevet ironi | nikkehunden nikker ja og ryster så på hovedet | hovedet drejer |
| 39,6 | brormands ord har ikk' nogen garanti | instrumentet: GARANTI UDLØBET | blink |
| 41,5 | venner, virkelig din enemies | sidespejlet: VENNER I SPEJLET KAN VÆRE FJENDER, lygterne kommer nærmere og bliver røde | går tæt på |
| 43,9 | omkvædet igen | en ny chauffør i jakke, kasket og handsker sidder bag rattet, og hovedet falder på *fuck*. Så siger han også op: JEG SIGER OGSÅ OP, Den nye (før var det en hund, og brugeren ville have et rigtigt menneske) | blink |
| 52,9 | torvet, brumbasse, klip, **hverdagsting** | det hele igen, og LIKE, FØLG og SKRIV falder ned som træer. De rykkes op, og bilen er tilbage, hvor den startede | loop |

**Rettet undervejs i Uden chauffør:** den opdigtede stjerne på AI-rattet (brugeren så den) blev til brugerens egen Mercedes med ægte mærker; Jack Daniel's-etiketten blev hvid, fordi logoet har sin egen sorte bund (klip det til, og farv det ikke); teksten ramte dyserne, så skærmen blev flyttet ned; den mærkelige figur på vejen i køen blev malet over; kornet blev halveret for look-tjekket; brevets spids rørte vandmærket.

**Min tolkning, sagt til brugeren:** *klip* er bundter af sedler, *brumbasse* er en humlebi, *bars* er søjlerne på skærmen, og *jalousi* er også en persienne.

## §BW Elevatoren (MellemFingaMuzik – AMG, 2026-12-31)

**Idéen i én sætning:** *Stadig fra en kælder til en fucking penthouse*: hele sangen er én elevatortur, og hver linje er noget, der sker i en elevator.

**Hvorfor ikke det trukne:** lodtrækningen gav en isblok og formen *søgning*. En isblok kan ikke gå fra en kælder til en penthouse, så mediet blev elevatoren (stod ubrugt i idébanken) og formen *afsløring*: dørene.

**Udsnittet:** 22 takter ved 98 BPM = 53,9 s = 1616 billeder. Hele omkvæd 1, AMG sound og Maserati sound, hele vers 1, hele omkvæd 2 med halen. To takter i halen, der er ren gentagelse, er klippet ud (`eksempel/lyd.py`).

**Udseendet:** fotografisk ægte metal, næsten ingen farve, og rødt LED som accent. Første omkvæd er en slidt vareelevator i koldt grågrønt lys, verset er børstet stål, og andet omkvæd er guld og sort marmor. Creme Anton: en lille linje og ét kæmpe ord.

| Tid | Linje | Billede | Skift |
|---|---|---|---|
| 0,0 | (nedslag) | elevatoren lander i kælderen, lyset blinker, display K | loop |
| 0,4 | Der' ikk' nogen **pause** | knappanelet: pauseknappen får skiltet UDE AF DRIFT klasket på | ned |
| 1,9 | all'samm' har **travlt** | dørene springer op til en banegård i myldretiden | side |
| 3,0 | hop ind i **bilen** | den sorte AMG bagfra (musikvideoen) | dørene |
| 4,3 | **AMG** sound | mærket tæt på, ryster med bassen (musikvideoen) | klip |
| 5,3 | forretningen **boomer** | dørene buler, og tusindlapper vælter ud | klip |
| 6,5 | men ting skal **begraves** | displayet falder til -6, og bag dørene er der jord med en taske i | zoom |
| 7,9 | stadig fra en **kælder** | kældergang med blinkende pære | klip |
| 8,9 | til en fucking **penthouse** | dørene står åbne, og otte etager suser forbi, til den rammer PH på ordet | dørene |
| 10,4 | AMG **sound** | hullerne i højttaleren danner AMG og lyser med sangens egen bas | zoom |
| 12,3 | **Maserati** sound | treforken på rød lak, så gitteret (musikvideoen) | etage op |
| 14,7 | kursen den er **steget**, sahbe | displayet er en børskurs | etage op |
| 16,5 | dobbel op i **pris** | 500 løber op til 1000, X2 | – |
| 17,5 | solo **Santorini** | dørene går op til de blå kupler | dørene |
| 18,6 | og lidt **shopping** i Paris | elevatoren kører en etage op til Eiffeltårnet, og LV, Dior, Gucci og Prada lander på gulvet | etage |
| 20,0 | (…) **yahri** | rapperen i elevatorens spejl | etage op |
| 21,4 | fuck ogs' the **police** | to betjente løber mod dørene, og de lukker for næsen af dem | klip |
| 22,7 | økonomisk **fædre**, partner | de to i guldramme på væggen | etage op |
| 23,9 | alting har sin **pris** (x2) | prislapper på dør, luft, tavshed og ekko. VENNER koster 0,- | side |
| 26,1 | der' ik' så meget **fis** | emaljeskilt: INGEN FIS I ELEVATOREN | ned |
| 27,2 | det bare **spis spis spis** | dørene er en mund: durum, burger, hummer. Displayet siger NAM | dørene |
| 28,7 | t-t-trækker stadig **tråde** | skakten nedefra, og ordet hænger i wirerne | klip |
| 29,7 | de har ikk' noget **bevis** | overvågningsskærmen: tasken med pengene er der, signalet hopper, INGENTING AT SE | ned |
| 31,1 | j-jump op i **båden** | en hvid speedbåd set lige fra oven skyder op gennem døren, og kabinen gynger | klip |
| 32,1 | hent **tasken**, vi ses | Gucci-tasken i bagagerummet (musikvideoen), og VI SES samles, når dørene lukker | dørene |
| 34,4 | der' ikk' nogen **pause** | guldpanelet: pauseknappen falder af og efterlader to ledninger | etage op |
| 36,1 | all'samm' har **travlt** | lobbyen: kameraet farer forbi tre elevatorer: telefonen, uret, kæden | side |
| 37,3 | hop ind i **bilen** | den røde Maserati med lygterne tændt | klip |
| 38,6 | AMG **sound** | AMG i krom på gulddørene, der deler mærket | klip |
| 39,6 | forretningen **boomer** | 1 elevator bliver til 4 og 9, alle fulde af penge | hop på slaget |
| 40,8 | men ting skal **begraves** | tasken fuld af penge falder ned i skakten og slår støv op | zoom |
| 42,2 | stadig fra en **kælder** | knapperne tænder fra K og op | side |
| 43,7 | **penthouse** | poolen (musikvideoen) bag gulddørene | klip |
| 44,7 | AMG **sound** | måtten i elevatoren med AMG vævet ind | ned |
| 46,2 | (hale) | LIKE, FØLG og SKRIV som tre knapper, der tænder på slagene | etage op |
| 49,5 | **Maserati** sound | aben foran gitteret (musikvideoen) | side |
| 51,1 | (hale) | wiren ryger: hele turen baglæns i frit fald, fra guld over stål til kælderen | loop |

**Det, der bærer den:** andet omkvæd siger det samme som første, men elevatoren er blevet til guld, og hver ting er blevet værre: pauseknappen er ikke bare i stykker, den falder af.

**Min tolkning, sagt til brugeren:** *kursen* er en aktiekurs, *fis* er et skilt i en elevator, *trækker tråde* er elevatorens wirer, og *yahri* er skrevet alene, fordi ordene før stod som [?] i teksten.

## §BX Tændstikkerne (Benny Jamz – Vi varme, 2026-12-31)

**Idéen i én sætning:** *Vi varme*: to tændstikker er parret. Hver for sig er de bare træ, og når hovederne rører hinanden, er de varme.

**Hvorfor den virker:** sangen er én lang modsætning mellem *varm* og *væk*, og en tændstik har netop de to tilstande. Alt i teksten kan en tændstik gøre uden at blive til noget andet: ligge i seng (æsken), danse, hænge med hovedet, blive til et hjerte, holde om en anden og blive pustet ud. Termometeret i siden siger, hvor varmt det er lige nu, og er svaret på formen *tæller*.

**Hvorfor ikke det trukne:** lodtrækningen gav Motorhjelmen, en gammel stil. Der må ikke trækkes gamle stile mere (brugeren 2026-12-25), så kun udseendet (rigtige ting i rigtigt lys), formen (tæller) og coverets rolle (som en ting) blev beholdt.

**Udsnittet:** 26 takter ved 115 slag i minuttet = 54,27 s = 1628 billeder. Fra "Når vi læg' os i seng" til "vi' varm', når vi'", og så er det "Når vi læg' os i seng" igen, så sangen selv lukker loopet. Resten af teksten er ikke med. Sangen har ingen musikvideo (tjekket hos Apple), så Benny Jamz er med tre gange gennem coveret.

**Udseendet:** makrofoto. Mørkt egebord, asketræ, svovl med korn, koldt teal i baggrunden og flammen som den eneste varme farve. Coverets egne to farver er de to hoveder: himlen er ham, det røde er hende. Creme Anton, og kun ordene om varme er orange.

| Tid | Linje | Billede | Skift |
|---|---|---|---|
| 0,0 | (coveret) | æskens etiket er coveret. Den glider op, og æsken er en seng | loop |
| 0,3 | Når vi læg' os i **seng** | to tændstikker på en pude, og den ternede dyne trækkes op | – |
| 1,4 | er det langt fra en lur | hovederne mødes, og det gnistrer | – |
| 2,5 | Det' kogende herind', ja, det' **varm** | termometeret i siden vokser op midt i billedet og koger | termometeret vokser |
| 4,6 | Den måde hun bevæg' sig | hun danser med ild i håret | fokus skifter |
| 5,6 | det fremmer **naturen** | han får blade på | – |
| 6,7 | Kun kigger mig i **øjnene** | hun går hen foran coveret og lyser ham i øjnene. På *sværger* bliver flammen større | whip til siden |
| 8,9 | Sværg at du' ked, at de ting som du **gjorde** | en bunke udbrændte, og han hænger med hovedet. Én mere falder på *gjorde* | ild forbi linsen |
| 10,9 | jeg gi' dig mit **ord** | ORD bliver lagt af tændstikker og går ild i | whip ned |
| 12,8 | det hele, hel' **verden**, og mer' | en jordklode af svovlhoveder, som ilden løber ud over fra Danmark, og månen kommer på *mer'* | papirbrand |
| 15,2 | Alt der ikk' har **tid** | uret er tolv tændstikker, og de brænder ud én for én | klode bliver til ur |
| 17,0 | For du' min **baby** | der står pludselig en lille lilla imellem dem | urviser |
| 18,1 | ikk' stress, ikk' tænk | hans hoved ryger | – |
| 19,1 | bar' **smil** det væk | en sur mund bøjer sig til et smil og blæser væk | røg |
| 21,2 | la' mig **kys'** dig lidt | to hoveder støder sammen fra hver sin side, og det blusser | ryk til siden |
| 22,7 | tryl' din **bikini** væk | bikinien hænger på en snor mellem dem. En tryllestav, puf, og der er kun røg og klemmer | ild |
| 25,4 | hold mig **væk**, langt væk | han hopper længere og længere ud i mørket. Termometeret falder til minus 8 | røg |
| 28,0 | og ikk' kom' **tæt** | skiltet HOLDES VÆK FRA VARME med det rigtige faresymbol smækkes ned | – |
| 29,1 | hvorfor sig' det? Når du si'r det **sam'** | han bliver til to, fire, ti ens | æsken skydes forbi |
| 31,3 | hva' ska' jeg brug' det **til**? | alle ti bøjer sig til spørgsmålstegn, og hvert ord er et nyt | – |
| 33,2 | Ikk' send mig en **drøm** | hun er gået. Han er slukket, og røgen skriver DRØM | mørke |
| 35,4 | det' dét sam', jeg lover hende | streger på en betonvæg, fem ad gangen, én pr. ord | tændstik tæt på linsen |
| 37,0 | hver evig eneste **gang** | rækkerne løber ud over hele væggen, og på slagene bagefter går de alle ild i | – |
| 41,3 | Men når vi endelig er **sammen** | de to bøjer sig til et hjerte, og to flammer bliver til én | whip op |
| 43,2 | Hun hold om mig | hun snor sig om ham | dyk ind i flammen |
| 45,1 | som om at det' **sidste gang** | flammen blafrer og bliver pustet ud | – |
| 47,0 | (pause) | en tændstik stryges, og LIKE, FØLG og SKRIV er tre æsker | mørke |
| 49,3 | For du ved godt at | tæt på: to hoveder blandt tusinder, og det gløder mellem dem | dyk |
| 51,2 | vi' **varm'**, vi' **varm'** | de rører hinanden. Ilden løber ud, kameraet kører væk, og 13.000 hoveder er Benny Jamz | ét zoom |
| 53,7 | når vi' | etiketten falder ned over det hele | loop |

**Min tolkning, sagt til brugeren:** at parret er to tændstikker, at *baby* er et barn, og at *det samme* er streger på en væg.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Reglerne var blevet nyere, mens der blev bygget.** Den første hentning af grenene så ikke dem fra 30-31/12, og det blev først opdaget under renderen: vandmærket var flyttet, og musikvideoen skulle tjekkes. Kør `git for-each-ref --sort=-committerdate refs/remotes/origin | head -3` igen lige før render.
- **"Varm'" stod orange på gult** i det øjeblik, alt blussede op. Scenen dæmpes nu bag teksten i et halvt sekund.
- **Stregerne lå bag fire linjer tekst.** De øverste rækker kommer nu først, når teksten er væk.
- **Svovlet var pixels helt tæt på.** Kornet læses nu blødt.
- **Røgen lignede en pensel** med hårde spidser. Mere spredning, mere sløring og en blød front.

## §BY Spar es (Jamaika – Bandolero, 2026-12-31)

**Idéen i én sætning:** coveret er et spar es, halvt hvidt og halvt sort, og hele filmen er det ene kort: alt, der krydser stregen i midten, skifter farve.

**Hvorfor den virker:** teksten er et sæt kort af sig selv. *Ace* er esset (han er også tatoveret med det), *kongekroner* er kongen, *habibti* er damen, *bandolero* er knægten, og *Messi* er ti'eren. I outroen trækker kameraet ud, og viften er de fem billeder, man lige har set.

**Lodtrækningen** gav "coveret bliver levende", formen *portræt* (hovedet bliver stående i midten, verden skifter) og coveret som hele stilen. Det blev brugt, som det var. Sidste video i historikken med coveret som hele stilen var Moonlight (coverversionen). **Hold afstand til *Alt er kort* (Kold Sport) og *All-in*:** her er der ét kort, der er verdenen, og ikke mange kort på et bord, og ingen jetoner eller filt.

**Udsnittet:** 100,0 slag i minuttet. Sangen 49,5-102,3 (hele verset og hele andet omkvæd) + 104,7-107,1 (én "Messi, jeg' lago" mere) = 55,2 s = 92 slag = 1656 billeder. Introen, første omkvæd og de sidste gentagelser er ikke med. Efter "uh-uh, ja" kommer *Dalé* i forvejen, så loopet er sangens eget.

**Udseendet:** coverets eget papir (`cover.py bund`), rigtig skygge i kanten af det sorte ark, foto trykt i sort-hvid. Rødt er den eneste farve. Guld kun på krone, plader, flaske og mønter. Look-tjek på tre billeder fra den færdige film: farve 0,080, kanter 0,084 og lys 0,446, alt sammen tæt på referencerne. "Rolige flader" gav kun 0,006 mod 0,420, fordi papiret har korn overalt. Det er accepteret med øjnene: der er 1-2 ting ad gangen.

| Tid | Linje | Billede | Skift |
|---|---|---|---|
| 0,1 | **Dalé**, don **dalé** | coveret vender 180 grader på hvert *dalé* | loop |
| 0,9 | det' ligesom **Don Omar** | det sorte ark dækker det hele, og Don Omar griner ud af det | stregen kører ud til siden |
| 2,3 | **Ace** han snakker | en stor spar springer op bag Jamaika | stregen tilbage |
| 3,1 | født til ha' **kongekroner** | kronen lander på huen, og hjørnet skifter fra A til K | – |
| 4,6 | Stabler skejser, ligesom **millioner** | bundter af tusindlapper bygger en mur op foran ham, til kun øjnene og kronen er fri | – |
| 7,6 | **Dudu**, dudu, dudu, ind' i **zoner** | en papirring på hvert *dudu*, og så kører vi ind i tunnelen, hvor han står inderst | ringene |
| 9,4 | A-**akrapa** har en lang ting med en **sabel** | hans egen skorpion fra *Trip Nok* kravler hen over stregen, og sablen skærer kortet skråt over | sablen drejer stregen |
| 12,4 | for **sjakal** er **radikabel** | en sjakal kommer ud af det sorte, og øjnene bliver røde | – |
| 14,5 | Hele **staten** prøver' få os væk, men vi **tales** | Christiansborg rykker ind på det hvide ark og skubber ham ud. Så er han tilbage | stregen skubber |
| 16,9 | Den er **millioner**, den bli'r lavet til et **stabel** | tusindlapper flyver ind fra alle sider og bliver til én stabel | – |
| 19,1 | **Guldplader**, platinplader, bar' flash dem | én plade, guld på det hvide og platin på det sorte, og en blitz | pladen triller ud |
| 21,3 | Om jeg vil, det' **flasken** | flasken er først et hul i papiret, og så guld med en spar på (Armand de Brignac) | – |
| 23,6 | Jeg kom fra **ghetto** | to blokke bag ham, dag på hvidt og nat på sort | – |
| 24,4 | men min stil, den er **fashion** | stregen fejer hen over, og alt er modehusenes logoer | stregen fejer |
| 25,8 | **Habibti**, helwa, jeg' **pop** den, jeg' **nasty** | hjerter dame med røde læber og حبيبتي, hjerterne springer, og læberne kommer stort | kortet vender |
| 27,8 | Jeg' **bandolero** | en mand i hætte med spar es for ansigtet | det sorte ark dækker |
| 28,6 | med min' drømm', min **bror** | der er to af dem, én på hver side | stregen tilbage |
| 30,4 | Ligesom **Don Omar**, har jeg ogs' **dreams** | et billedkort: Don Omar den ene vej og Jamaika den anden. Det vender, og skyerne vokser frem | stregen drejer |
| 32,8 | Gemmer, gemmer **guldplader**, bror | pladerne glider ind under det sorte ark, og guldlyset siver ud af sprækken | – |
| 35,2 | Hel' min' **kælder**, resten gemmer **platin** | stregen bliver til gulvet, og nedenunder er en kælder fuld af plader | stregen lægger sig ned |
| 37,3 | Brormand, ligesom **Don** … har jeg **suego** | stregen gløder som en lunte, det hvide ark brænder væk, og der er ild bag ham | papirbrand |
| 40,9 | Har den til dig, Messi **lago** | ti'eren bliver delt lige op i kameraet. De ti fodbolde bliver til tyvere | nyt hvidt ark |
| 43,3 | Ligger **Messi**, ja, jeg **lago** | bolden ligger på stregen, snurrer og er en tyver | stregen er græsset |
| 45,7 | **Balenciaga**, jeg' **walaalo** | mærket i nakken, og så bliver hovedet til syv brødre | – |
| 48,2 | **Messi**, ja, Messi, jeg' **lago** | trøjen med 10 og mønter ned over det hele. Så ti bolde i bane om ham, der bliver til penge | – |
| 51,9 | uh-uh, ja … | kameraet trækker ud: 10, J, Q, K, A er filmens egne billeder. ♥ LIKE, ♠ FØLG, ♦ SKRIV | hele billedet er et kort |
| 54,7 | uh-uh, ja | ind i esset | loop |

**Min tolkning, sagt til brugeren:** *lago* er penge (somali: lacag), *suego* er ild (spansk: fuego), *akrapa* er skorpion (arabisk: aqrab), *walaalo* er brødre (somali), og Messi er 10. To steder i teksten stod der **(?)**. De er ikke gættet og ikke vist.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Ilden lå hen over ansigtet og var lyserød på det hvide papir.** Nu brænder det hvide ark væk først, og ilden er bag ham på sort.
- **Flere scener forsvandt midt i billedet,** fordi den næste tog over, før de var ude. Udgangen slutter nu præcis, når den næste begynder.
- **Bundterne dækkede hele ansigtet.** Én række færre, så øjnene er fri.
- **Mønterne var blege.** Fotoet er lagt over på den samme guldkurve som pladerne.
- **Biblioteket havde kun B'et fra Balenciaga.** Navnetrækket er tegnet af fra ejerens side og ligger nu som `balenciaga-ord`.
- **Fodboldtrøjen var hvid på hvide striber.** Navn og nummer er nu røde med hvid kant.

## §BZ Vejmanden (Ukendt Kunstner – Hele dagen, 2026-12-31)

**Idéen i én sætning:** den lille mand på skiltet for vejarbejde har gravet hele dagen, og i hver linje er han på arbejde i et nyt dansk vejskilt.

**Hvorfor den virker:** "jeg har knoklet hele dagen" er sangens omkvæd i verset, og der er kun én, der altid knokler: manden på A39. Næsten hver linje har sit eget rigtige skilt: *stopper* er STOP, *tog* er jernbaneoverskæringen, *holde tilbage* er hold tilbage-trekanten, *se tilbage* er u-vending forbudt, *toppen* er stigning 10 %, *Lolland til Skagen* er motorvejstavlen, og *guld og diamanter* er hovedvejsskiltet, som er en gylden diamant.

**Lodtrækningen** gav *film* og formen *sted med ting*, som var brugt for tit. Formen blev **fortælling** (et døgn fra nat til nat). Mediet (overspillet VHS) blev ikke brugt, for sangen har ingen musikvideo.

**Udsnittet:** 84 slag i minuttet. Sangen 22,945-68,661 (hele vers 1) + 80,090-88,662 (tre takter af omkvædet) = 54,3 s = 19 takter = 76 slag = 1629 billeder. Vers 2 og resten af omkvædet er ikke med. Trommerne holder pause fra "selv min doktor" og kommer igen på "står på toppen".

**Udseendet:** rigtige skilte med refleksfolie foran 16 rigtige optagelser, der er meget uskarpe. Omgivelserne er næsten uden farve, så skiltets gule, røde og blå er det eneste, der lyser. Look-tjek: farve 0,12, kanter 0,08, lys 0,17 (ok). "Rolige flader" gav 0,17 mod 0,42, fordi optagelserne har struktur. Accepteret med øjnene: der er ét skilt ad gangen.

| Tid | Linje | Skilt og hændelse | Skift |
|---|---|---|---|
| 0,4 | Det' godt at være **tilbage** | A39 er tom, manden kommer gående med skovlen på nakken og graver | – |
| 1,8 | ka' ikk' **klage** | han graver, og forlygter fejer hen over folien | – |
| 3,0 | har **klaus-** | vognbredde-skiltet klemmer ham fra 2,0 m til 0,4 m | drejer om stolpen |
| 4,7 | jeg' i **boksen** hele dagen | blåt skilt: høretelefoner og mikrofon. Undertavle HELE DAGEN | drejer |
| 6,0 | jeg **bokser** med de ord | han slår på slagene, og der kommer buler i skiltet | Netto-lastbil |
| 7,4 | fuckin' **Floyd May** | undertavle 50 - 0 | – |
| 8,9 | jeg **stopper** ikk' i dag | han skubber bogstaverne STOP ud over kanten, så de falder | slået rundt |
| 10,5 | jeg har **knoklet** hele dagen | A39 falder ned på stolpen med en større bunke | nedefra og op |
| 11,7 | selv i går **tog** jeg på job | damplokomotivet kører ind, og et rigtigt tog kører bagved. JOB →, så ← HJEM | whip |
| 14,5 | popped' en **Ipren** | hjemzone-skiltet og den rigtige pakke. Tabletterne flyver op | whip |
| 16,3 | i **kanen** | salto i hotel-sengen, og lyset slukkes | drejer |
| 17,4 | klokken **fire** … lidt i **tre** | P-skiven: han skubber viseren rundt, og himlen bliver dag | lyset tændes |
| 20,3 | det det **sam'** | rundkørslen, han løber i ring | slået rundt |
| 21,9 | det koster jo at **tjene** | skiltet er en 20-krone, der snurrer | drejer |
| 23,1 | selv min **doktor** | LÆGE-tavlen | op ad stolpen |
| 24,6 | holde lidt **tilbage** | lægen trækker i ham i hold tilbage-trekanten. 12 TIMERS HVILE | drejer |
| 25,8 | ikk' med **bakspejl** | duoen i trafikspejlet, som falder af | DSB kører forbi |
| 27,4 | se **tilbage** | u-vending, og stregen bliver slået over på ordet | drejer op |
| 28,7 | med at **knokle** | A39 om natten, undertavle 0 - 24 | drejer |
| 30,4 | bobler nede i **'pagnen** | en flaske Moët skyder op af bunken | champagnen fylder billedet |
| 31,7 | **'pagnen?** Ja, til der' bobler i **spaen** | to i et boblebad. Den ene spørger, den anden svarer | champagnen løber væk |
| 34,4 | står på **toppen**, kom tilbage | han står oven på 10 %-skiltet i solopgang og rutsjer ned igen | kameraet op |
| 36,1 | ikk' en del af **planen** | omkørsel, pilen tager en anden vej | drejer |
| 37,4 | gjorde **rent bord** | rasteplads fuld af mudder, han fejer bordet | mudder |
| 39,3 | lig'som **Cillit Bang** | den rigtige flaske, ét sprøjt, og skiltet er rent | – |
| 40,3 | fordobler min **kage** | lagkagen er 1, 2, 4 og 8 lag og vokser ud af skiltet. 1000 KR. PR. LAG | et glimt |
| 41,9 | til **ottende** etage | lagene har numre som etager | kameraet op |
| 43,1 | fra Lolland op til **Skagen** | motorvejstavlen med Danmark, han løber turen | op |
| 44,7 | knoklet **hele dagen** | A39 med et bjerg, der er højere end skiltet | zoom |
| 45,7 | gi'r hende **guld** og diamanter | gangsti-skiltet: han går på knæ, og ruden vokser til hovedvejsskiltet | blitz |
| 48,6 | gu-gu-gu- | trykluftbor, en klump guld på hvert *gu* | drejer |
| 51,4 | guld og diamanter | LIKE, FØLG og SKRIV drejer ind på stolpen, ét pr. slag | whip |
| 54,1 | – | skiltene drejer, og A39 er tom igen | loop |

**Min tolkning, sagt til brugeren:** at han er manden på skiltet. *50 - 0* er Mayweathers rekord. *Klaus-* er klaustrofobi, som teksten selv klipper af.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Tredje tekstlinje ramte skiltets spids.** Alle skilte står nu med foden ved 1402 og er højst 705 px høje, og zoomets fodpunkt er foden.
- **Han stod skævt, når han stod stille.** Brug `forfra()`: skuldrene ud og lige ben som på gangsti-skiltet.
- **Den gamle linje lå under den næste.** `_linjer()` sørger selv for, at den er væk først.
- **Boblerne var flade prikker.** Champagnen er nu en gylden væske med tynde perler og skum i kanten.
- **Mudderet lignede leopardskind.** Lys på en blød højde gjorde det vådt.

## §CA Møntkikkerten (ZK – Udsigt, 2026-12-31)

**Idéen i én sætning:** det koster 20 kr. at se udsigten, så hele sangen bliver set gennem en møntkikkert.

**Hvorfor den virker:** sangen hedder *Udsigt* og handler om at drømme sig væk fra et sted uden penge. En møntkikkert er netop udsigt mod betaling, og når tiden er gået, bliver det sort. *Tiden er penge* er dens regel. Hjemme ses i gråt, drømmen i guld og rosa, så farven fortæller, hvor vi er.

**Hvad der bærer den:** kikkerten på fotoet har et ansigt. Den nikker, når den svarer, blinker med ét øje på *du forstår, hvad jeg mener*, får en ven på *gahba* og stirrer igen, når *Danske Bank* spørger.

**Lodtrækningen** gav *lys*, lommelygte, sort-hvid med én farve, cover *slet ikke*, form *søgning* og ord, der ligger der på forhånd. Lommelygten blev til linsen, for den er også en rund plet i mørket, og sangen handler om at se langt, ikke om at lede tæt på.

**Udsnittet:** 101 slag i minuttet. Takt 4-23 (hook, "penge, magt", hele vers 1 til "tiden er penge, ja") + takt 52-55 (broen "jeg vil bare gerne fortælle dig") = 24 takter = 57,03 s = 1711 billeder. Hooken går lige over i broen, og broens "synger med mig" går lige over i "vi drømmer alle". Vers 2 og de sidste omkvæd er ikke med.

**Udseendet:** 19 rigtige fotos, 8 optagelser og 5 klip fra ZK's egne to musikvideoer, alle bag det samme glas med støv, fnug og en mørk rund kant. Look-tjek: farve 0,093 (referencerne 0,093), kanter 0,073 (0,075), lys og skygge 0,40 (0,42). "Rolige flader" gav 0,11 på grund af kornet. Accepteret med øjnene.

| Tid | Linje | Det, man ser | Skift |
|---|---|---|---|
| 0,0 | – | en 20-krone falder i slidsen, og øjnene går op | – |
| 0,4 | Vi drømmer alle om at komme **væk** | den grå blok i sne | ind gennem øjet |
| 2,2 | **herfra** | flyet letter hen over ordet, der er skrevet på himlen | sving op |
| 2,9 | **Hollanda** | møllen drejer foran ordet | sving |
| 4,1 | **Rotterdam** | ordet står bag Erasmusbroen | sving |
| 5,2 | **udsigt** | København i solnedgang | fokus |
| 5,7 | **champagne** | den bliver skænket på slaget | bladet klapper |
| 6,9 | med min **gahba** | to venner set bagfra i aftensol | sving |
| 8,1 | med min **gahba** (to gange) | kikkerten får en ven, og de nikker i takt | ud gennem øjet |
| 10,2 | **penge** | danske sedler regner over byen | ind |
| 10,6 | **magt** | spiret på Christiansborg | sving op |
| 10,9 | **kokaina** | et snebjerg, og et dankort skraber i sneen | zoom |
| 12,5 | du forstår, hvad jeg **mener** | kikkerten blinker med ét øje foran vinduer om natten | hvid |
| 14,9 | penge, magt, **kokaina** | sedler, spiret, og flyets hvide stribe | ind, sving, klap |
| 17,3 | De vil bare have noget **finere** | et gammelt sejlskib, så en megayacht | sving |
| 19,4 | **khoya khoya** | en måge kigger | fokus |
| 20,9 | alt for meget **larm** | mågen skriger ind i linsen | zoom |
| 21,6 | vi havde ikke **noget** | kun tåge | hvid |
| 22,6 | tiderne var **stramme** | blænden strammer til et lille hul | – |
| 23,8 | **Danske Bank**, spørg hvor jeg har pengene fra | bankens egen kikkert kigger igen og kommer tættere på | klap |
| 25,9 | jeg siger **slap af** | katten gaber | sving |
| 27,1 | jeg skal nok **forklare** | ZK på taget (hans egen video) | fokus |
| 28,7 | navnet er **Zaman** … bedre kendt som **ZK** | navneskiltet på kikkerten vender, og han står foran ZK | ud og ind |
| 31,1 | om natten er vi **på** | vinduerne tænder på ordet | klap |
| 32,0 | om morgenen er vi **ædru** | solopgang, så champagne | hvid |
| 33,3 | der, hvor jeg kommer fra, er alt **lay low** | vinduerne slukker et for et | klap |
| 35,7 | **flasher** du for meget | Rolex med et glimt | klip |
| 36,6 | er du langt fra at være **tæt på** | yachten langt væk, så helt tæt på uret | zoom |
| 38,2 | de går i **chok** | surikaterne vender sig | zoom |
| 39,0 | når jeg **vælter ind** | ZK til hest (hans egen video) | sving |
| 40,4 | de kan ikke tåle at **se** … **skinne** | han står på taget, linsen får solbriller, og han bliver til modlys | fokus |
| 42,8 | hallo, **slap af** | en anden kat strækker sig | hvid |
| 43,7 | lad mig gøre **min ting** | ZK i liften | sving |
| 45,4 | tiden er **smart** | uret, og blænden er ved at lukke | klap |
| 46,4 | tiden er **penge**, ja | klokken bliver til en 20-krone, den falder i, og kikkerten åbner igen | sort |
| 48,5 | jeg vil bare gerne **fortælle dig** | kikkerten foran vinduerne | nat |
| 50,8 | om de dage nede i **kælder** | den tomme kælder | ind |
| 52,5 | nu står jeg **helt stiv** | havnen i Marbella med dobbeltsyn | klap |
| 53,6 | her i **Marbella** | agterspejlet, hvor der står MARBELLA | – |
| 55,6 | og min gahba **synger med mig** | de to kikkerter med LIKE, FØLG og SKRIV, og mønten er på vej | ud, loop |

**Min tolkning, sagt til brugeren:** *stiv* er dobbeltsyn, *kokaina* er sne og en hvid stribe på himlen, og *Danske Bank* er en kikkert, der kigger igen.

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Ansigtet stod to gange i øjet,** fordi kanten blev spejlet. Billedet fylder nu altid hele øjet.
- **Ord stod kun 0,1 s.** `_tider()` lader linjen stå, til den næste begynder. Hører to linjer sammen, så lad dem stå sammen (*de kan ikke tåle at se / en perker skinne*).
- **HERFRA forsvandt i tågen.** Optagelsen af flyet var for svag, så det blev en silhuet af et rigtigt fly.
- **Mønten lignede en stak tallerkener,** da den drejede inde i sin egen sløring.
- **FORKLARE dækkede ZK's ansigt.** Står rapperen højt i sit eget klip, så læg linjen på benene (y 1020) i stedet for øverst.
- **To stykker af filmen manglede efter renderingen,** fordi flyets stribe gav et ganske lille negativt tal opløftet i 0,8. Tæl stykkerne, før de bliver samlet.

## §CB Det orange ark (Benny Jamz, Gilli – Orange Freestyle, 2026-12-31)

**Idéen i én sætning:** ét ark orange papir blæser ned ad Strøget og får nyt arbejde på hvert sted, til det lander som Orange Scene i Roskilde.

**Hvorfor den virker:** titlen er en farve, og historien i vers 2 ender på scenen i Roskilde. Når arket er det eneste orange i en verden af sort, creme og gråt, er det både rejsen og målet. Man kan følge det uden lyd.

**Lodtrækningen** gav *papirklip*, papir-maskine, cover *farverne*, form *rejse*, sidelæns kørsel og ingen klip. Maskinen er blevet til ét af stederne (landet, der spiser sedler og spytter regninger ud).

**Udsnittet:** sangen skifter tempo midt i. Del A er 135 slag i minuttet, del B er 149. Klippet går fra lige før hook 2, over skiftet og til Kenny i vers 2: 56,88-110,70 s = 53,8 s = 1615 billeder. Vers 1, første hook og slutningen af vers 2 er ikke med.

**Teksten er ikke skrevet ud.** Hver linje er en ting og ét stort stikord. Rapperne er to papirmænd med orange tørklæder, for der var ingen musikvideo, vi måtte bruge.

| Tid | Stikord | Det, man ser | Det orange ark er |
|---|---|---|---|
| 0,5 | STRØGET | butikken med kasket-manden i døren | på vej ind ad døren |
| 2,4 | 3 PAR | tre skoæsker lander i favnen på slaget, og STRØGET falder ned | æskerne |
| 5,4 | SKAT | ansøgning om fradrag kommer op af kuverten | stemplet AFVIST |
| 7,5 | LARM | fire hoveder snakker, og en hånd skubber dem ud | ærmet |
| 11,7 | KØBENHAVN | tårnene klapper op ét for ét, og bus 5C kører forbi | solen |
| 14,7 | VARMT | termometeret sprænger, isen smelter og griner | kviksølv og is |
| 18,6 | 35 GRADER | fire hop i havnebadet, et på hvert slag | badebukser og svømmering |
| 22,6 | LARM, RO | bogstaverne falder i skraldespanden, og låget smækker | låget |
| 25,6 | K B H | tre huse formet som bogstaver, solen går ned bagved | solen |
| 28,2 | (beatet skifter) | natten er trukket ned som et forhæng i tre ryk, og vinduerne i KBH spiller som en equalizer | vinduerne |
| 30,2 | BITTER | appelsinen bliver skrællet i en spiral og skærer ansigt | skrællen |
| 31,1 | LØGN | en mand i slips får en næse gennem hele billedet | næsen |
| 32,4 | HISTORIER | pop op-bogen slås op med slot, ulv og en, der råber | slottet |
| 34,3 | REGNINGEN | Danmark er en maskine: sedler ned, regninger ud, tre knapper | RENTER, GEBYR, GÆLD |
| 37,5 | (pris) | prisskiltet tæller op | skiltet |
| 38,0 | KATTEGAT | færgen, og skorstenen skyder konfetti | skorsten og konfetti |
| 40,7 | VALBY, ROSKILDE | toget kører, og domkirken klapper op | striben på toget |
| 42,0 | – | papirflyveren over publikum | flyveren |
| 43,9 | ORANGE | sejlet folder sig ud, og de to får tørklæde på | **Orange Scene** |
| 45,5 | HÆTTE | manden med leen og en i orange hætte svinger på hvert slag, og leen skærer ordet midt over | hætten |
| 47,9 | K-E-N-N-Y | saksen klipper, og kæden af dukker folder en ud pr. gentagelse; kameraet trækker sig ud | dukkerne |
| 50,5 | – | publikum holder LIKE, FØLG og SKRIV | sejlet, der letter, og loop |

**Rettet under kontrollen (gør det rigtigt fra starten):**
- **Et billede tog 4-14 s,** fordi hver ny farve byggede sin egen papirtekstur. Nu er der ét fælles strukturlag: 0,1 s.
- **Ting fra det forrige sted hang ved** (LARM over KØBENHAVN, vandet i nabostederne, toget gennem færgen). Lad dem falde ud, og luk vandet med en kaj.
- **KBH blev til KRH,** fordi buskene skjulte bunden af B.
- **Solen lå oven på vejen,** da den gik ned. Klip den af ved jorden.
- **LØGN kunne kun læses i stumper,** fordi kameraet kørte for hurtigt. Et ord på en kørende bane skal kunne ses helt i mindst 0,4 s.
- **Bornholm manglede** på kortet. Den ligger nu i sin egen ramme.
- **Stederne blev stille, når de var bygget færdige.** Der kom folk på gaden, en bus, fugle, papirdrys og bogstaver, der vipper på slaget.

## §CC Flipbogen (D1ma – Losses, 2026-12-31)

**Idéen i én sætning:** livet er en flipbog tegnet med blyant, hvert tab er et hul i papiret, og det er gennem hullerne, at lyset kommer ind.

**Hvorfor den virker:** sangen siger det samme på 22 måder: det dårlige bliver vendt til noget godt. Et hul i papiret er både et tab og et vindue, så ét greb kan bære hver linje. Der er kun to farver i hele filmen, koldt papir og varmt lys, og øjet ser derfor altid på hullet.

**Lodtrækningen** gav *streg* (tegnet streg oven på rigtig film), *flipbog*, kolde farver med ét varmt lys, cover *slet ikke* og form *forvandling*. Losses har ingen musikvideo, så D1ma er med to gange fra Tobias Rahims Bellevue, hvor han er med: med armene ude i åbningen og tæt på ved *alt i min' ord*. Han er maskeret i klippet og forbliver det.

**Udsnittet:** 155 slag, 18 dobbelttakter = 55,73 s = 1672 billeder. Hook 2 (kilde 48,5-73,5 s) og de sidste ti takter af verset (92,1-122,8 s). Samlingen ligger på en takt, hvor kun musikken spiller. Hook 1, starten af verset og hook 3 er ikke med.

| Tid | Stikord | Det, man ser | Hullet er |
|---|---|---|---|
| 0,0 | STOLT | D1ma breder armene ud på taget | solen bag ham |
| 2,6 | ÆNDRET | en monark letter fra blomsten | felterne i vingerne |
| 4,0 | VENDT | kurven falder, siden bliver vendt om, og fra bagsiden stiger den | kurven |
| 6,1 | OP FRA LOSSES | LOSSES står som en by ved vandet, og O'et letter | O'et, der bliver til solen |
| 8,0 | TJENT' / DELT | en 20-krone bliver gnedet frem med blyant, og siden rives over | kanten rundt om mønten |
| 10,1 | KENDT' / SET | et øje åbner sig i flængen | pupillen, og kameraet går ind gennem den |
| 12,3 | SOLSKIN / MORGENSTUND | solen over marken, og et smil med én guldtand (morgenstund har guld i mund) | solen, tanden |
| 14,0 | ELSKER | fire venner bagfra med armene om hinanden | et hjerte på hver ryg, ét pr. slag |
| 16,5 | VENDT | bogen bliver drejet 180°, og sandet løber igen | sandet i timeglasset |
| 18,7 | OP / ALHAMDULILLAH | solen kommer op bag minareten med الحمد لله foran | solen |
| 21,8 | OVERLEVE | asfalten revner, og en spire kommer op | revnen, bladene |
| 24,3 | – | hele bogen suser baglæns gennem alt det, vi har set | – |
| 25,4 | TIDE / GÅR OP / LÆRER | vækkeuret, en lynlås der går op, et barns første skridt | viserne, lynlåsen, fodsporene |
| 28,4 | VÆRSTE / OVERLEVET | bokseren i hjørnet bag en flad linje, der begynder at slå | pulsen, og siden rives over langs den |
| 31,1 | ALT I MIN' ORD | hjertet, sommerfuglen og kurven falder ned i ordet ORD oven på det håndskrevne vers | tingene og bogstaverne |
| 34,4 | TAK' DIG | to åbne hænder | lyset i dem |
| 35,1 | JORDEN | panden mod jorden | stregen, hvor panden rører |
| 36,4 | STORMEN / LAGT SIG | havet i storm, der lægger sig | horisonten, der bliver helt flad |
| 38,1 | SOVE / JALOUSIEN | horisonten bliver til persienner, og en mand kigger ud | sprækkerne |
| 40,9 | VELSIGNELSER | vand ned i to hænder | dråberne |
| 44,4 | CAREFREE | gyngen foran solen | solen |
| 45,9 | KHEIR | folk uden ansigter | hjerter uden lys, det eneste sted i filmen |
| 47,5 | BLODSUGERE / TAGE | myggen fylder sig, og siden bliver revet af stykke for stykke | myggens krop |
| 50,4 | GUD / SMIL | natten bag siden, og månen lægger sig ned og bliver et smil | stjerner og måne |
| 52,8 | TRØST | et kram | et hjerte bag dem |
| 53,6 | ØST | kompasset med LIKE, FØLG og SKRIV i de andre retninger | nålen og fuglene. Solen står op i øst, og der begynder filmen igen |

**Greb, der kan bruges igen:** hullet, der er det eneste varme, bogstavet, der bliver til solen, siden, der er spejlet fra bagsiden, hele bunken baglæns i et hul i sangen, pulsen, som siden rives langs, horisonten, der bliver til persienner, og siden, der bliver plukket væk, til natten bagved er alene.

**Det, der blev rettet undervejs**
- **To tekster stod oven i hinanden** på den side, hvor linjen skiftede. En række forsvinder nu på samme side, som den næste begynder.
- **Lyset skar gennem ordene** (vandet i VELSIGNELSER). Hullet lukker sig nu omkring teksten.
- **Himlen var fuld af streger.** Lyst papir får nu ingen, og så er der ro om ordet.
- **Sommerfuglens gamle omrids** stod tilbage på blomsten. Tag motivet helt væk, før det flyver.
- **Genkendelige folk fra gaden** med sorte hjerter i en linje om dårlige mennesker. Nu er de beskåret ved halsen.
- **Smilet kunne ikke ses.** Lyse ansigter skal have lokal kontrast først (`klar()`).
- **135 MB** ved crf 24. Blyant og korn skal have crf 28,5 og `preset medium` (40 MB).

## §CD Modlyset (Anton Westerlin, Lamin, Ozzy – Entré, 2026-12-31)

**Idéen i én sætning:** coveret bliver til hele verdenen, publikum i rød røg foran ét blændende scenelys, og ordene er selve lyset.

**Hvorfor den virker:** en *entré* er både døren ind og det øjeblik, hvor nogen træder frem i lyset. Linkets cover viser netop det, så verdenen var givet. Når alt er silhuet foran det samme lys, kan hver linje være én ting, der bliver holdt op, og der er ro, selv om der er 30 scener.

**Lodtrækningen** gav *foto-ting*, medie *cover*, cover-rolle *hele stilen* og form *næsten ingenting*. Der er ingen musikvideo (linket er kun coveret), så de tre er med som pressefotos på storskærmen i røgen.

**Udsnittet:** 108 slag, 25 takter = 55,57 s = 1667 billeder, fra 8,72 s i sangen: vers 1 og hele det dobbelte omkvæd i ét stræk uden klip i lyden.

| Sangens tid | Stikord | Det, man ser | Ind med |
|---|---|---|---|
| 8,7 | NOTIFIKATIONER | telefonen i to hænder foran scenen, beskederne kommer op på ordet: Snapchat, WhatsApp | – |
| 11,4 | OPLADT | ordet fyldes nedefra, og 46 telefonlygter tænder i publikum | ind gennem lyset |
| 12,8 | VARM D / GODT FAT | en hånd foran ilden griber til | ild |
| 15,2 | KONTANT | 1000-kr.-seddel i en hånd | hånd foran linsen |
| 16,2 | DAG / NAT | solen med DAG i sort. En skive glider for, og NAT lyser i formørkelsen | hvidt glimt |
| 18,6 | LANDET LIGGER | Københavns tårne i silhuet, og publikum er bakken | op |
| 19,9 | ALT / OMSAT | hænderne stiger, og sedlerne regner ned | spring, drejning |
| 22,6 | FINERE TING | Rolex på en knytnæve, Louis Vuitton i røgen | stråle |
| 25,1 | HUSTLER | Lamin på storskærmen | dobbelteksponering |
| 26,8 | KRUS / BÆL' | der bliver hældt op, og kruset bliver tømt | røg |
| 29,1 | FLOUS / UENDELIGHED | en tunnel af 1000-kr.-sedler ind mod lyset | ind gennem lyset |
| 31,1 | SELVTILLID | Anton alene foran lyset | slukket |
| 33,3 | SOLEN / GÅR NED | en BMW kører mod solen, og solen går ned | iris |
| 35,9 | LYS → LYST | alt er slukket, kun LYS står der, og så kommer T'et | lamperne går ud |
| 38,1 | MERE | Ozzy synger på storskærmen | hvidt glimt |
| 40,2 | GENERT / PLADS TIL JER | én hånd vokser sig modig, og flere kommer til | ned |
| 42,4 | RING | opkald fra Entré | hånd foran linsen |
| 44,6 | ENTRÉ | ordet er sort i det helt hvide lys | hvidt glimt |
| 45,3 | KOMMER FLYVENDE HERIND / BRÆNDT AF | et møl flyver ind i lampen og brænder, og lampen går ud | røg |
| 47,5 | INGENTING / BEKENDT | sort skærm med ét ord, og så går coveret selv op bag det | dobbelteksponering |
| 49,7 | SENT | uret går fra 04:51 til 04:52 på ordet | slukket |
| 50,9 | ENES | to hænder mødes i en trekant | iris |
| 53,3 | ENTRÉ | Anton i lyskeglerne på den rigtige scene | spring |
| 54,1 | FLYVENDE / BRÆNDT AF | en bliver båret oven på publikum | drejning |
| 56,4 | INGENTING / BEKENDT | bogstaverne går ud ét for ét. Telefonen filmer det ENTRÉ, vi så før | lamperne går ud |
| 58,6 | SENT / ENES | Anton med kasket, og to hænder bliver til et hjerte | stråle |
| 61,8 | LIKE / FØLG / SKRIV | knapperne på telefonen, og så er det låseskærmen fra første billede | ind gennem lyset |

**Greb, der kan bruges igen:** alt som ren lysstyrke med coverets farvekurve til sidst, et ord, der bliver til et andet, når ét bogstav tændes (LYS → LYST), møllet i lampen, den sorte skærm med ét ord på *ingenting*, telefonen, der filmer en scene, vi har set, og bogstaver, der går ud ét for ét.

**Det, der blev rettet undervejs**
- **Ordene flød ud i lyset.** Bogstavet er nu skarpt, og bag hver række ligger et blødt mørke. En hård mørk kasse lignede en undertekst, så kanten følger røgen.
- **Tredje linje druknede i det hvide.** `staa()` stabler rækkerne, og lyset er flyttet ned under dem.
- **Overgangene blev grå.** Når rødt lys bare ganges ned, bliver det gråbrunt. `daemp()` tager grøn og blå hurtigere end rød.
- **Hvidt glimt over sort blev brunt.** Det hvide skal være kort (`f ** 5`), og kun det røde må blive hængende. De 30 billeder blev lavet om for sig og sat ind i den færdige fil i stedet for at køre alt igen.
- **De sidste ord nåede ikke at stå tændt.** Et script målte hvert ord. Ord under 0,24 s fik klippet rykket lidt eller blev tændt op til 0,2 s før.
- **To linjer stod oven i hinanden**, når linjen skiftede midt i en scene. Den gamle er nu væk på 0,055 s.
- **Tallet i filnavnet er ikke nok:** to af de tolv dele stoppede, fordi `p` både var hånden og ffmpeg. Kald aldrig en global `p` i en film, der importerer `han` og `p`.
- **100 MB ved crf 26:** korn i rødt og sort fylder. Den sendte fil er crf 28,5 (59 MB).

## §CE Nordvæggen (Kundo, Lamin – North Face, 2027-01-01)

**Idéen i én sætning:** North Face betyder nordvæggen, så hele videoen er én bestigning op ad en kæmpe dunjakke, hvor folderne er bjergkamme og lynlåsen er liften, og når kameraet trækker sig ud, har nordvæggen fået Kundos ansigt.

**Hvorfor den virker:** mærket bliver taget på ordet. Sangen siger selv vejret (*koldt*, *varmt*), retningen (*one way, kun én retning*) og toppen (*etage*), så bjerget kan fortælle alle linjer uden at skifte sted. Lynlåsen går kun opad, og det er den røde tråd.

**Lodtrækningen** gav *flad-grafik*, medie *landkort-app*, farver *navy med to små farver*, cover *slet ikke*, form *portræt* og ét kamera uden klip. Udseendet blev *foto-ting* i stedet: brugeren har sagt nej til flade tegninger, og en jakke skal have rigtige folder for at være et bjerg. Kortet kom med som højdekurver i Krak-scenen, og portrættet som filmen på sneen. Formen blev *rejse*.

**Udsnittet:** 34 takter à 1,6326 s = 55,5 s = 1665 billeder (147 slag i minuttet), fra 12,80 s i sangen: hook 1 og hele Kundos vers, og så to takter af introen, der selv glider ind i hooket igen. Lamins vers er ikke med.

| Videoens tid | Stikord | Det, man ser | Kameraet |
|---|---|---|---|
| 0 | VI' TO BRANCHER | hele jakken i måneskin, og så et dyk ned til to mand på lynlåsens slæde | dyk |
| 1,1 | HÆTTE / HANDSKER / HUE | tynde streger peger på hver ting på ordet | tæt |
| 2,9 | KATALOG / HALV MIL / 1 UGE | gult vandreskilt: ½ mil = en halv million | op |
| 6,2 | KROM / STÅL | Rolex hænger i lynlåsens tap. KROM bliver streget, STÅL blinker | ned under slæden |
| 8,4 | BLÆST | stormen kommer, de to læner sig ind i den, og ordet blæser væk | rystet |
| 10 | 700 / PAUSE / HVILE | slæden suser op forbi et pauseskilt og et telt | fart op |
| 14 | INGEN ADRESSER / KRAK | stoffet bliver et landkort med højdekurver, nålen leder og vælter: 0 adresser | side |
| 16 | NORTH FACE / KOLDT | det broderede logo lyser på ordene. KOLDT bliver skrevet af sne | til logoet |
| 17,6 | VARMT | lampen bliver orange, og sneordet smelter | bliver |
| 18,8 | SIDDE PÅ MIG / SEDLER | hun sætter sig på kammen, og det sner med sedler | tilbage |
| 20,7 | KONTRAKT | en lang kontrakt ruller ned over folderne | side |
| 22,3 | KOLDT | **hele jakken er hvid, og Kundo fra musikvideoen er kastet op på den** | helt ud |
| 24,1 | VARMT / YEAH | sol bag kraven, og ansigtet smelter med sneen | helt ude |
| 27,4 | SUCCES / SMAGT | en ispind med SUCCES støbt i. Der er en bid af på *smagt* | tæt |
| 28,8 | HELBRED | sømmen er hjertekurven i rødt | tæt |
| 30,6 | STEMPLEDE EN AFTALE | et stempel rammer sneen, og AFTALE står trykket ned i den | tæt |
| 32,3 | ÆNDRET | jakken skifter fra sort til blå i en bølge | ud |
| 33,9 | 7100 / ONE WAY | højdeskiltet tæller op til 7100 Vejle, og ensrettet peger op | op |
| 37,2 | SAMLING | Kundo på bænken, kastet op på skulderen | ud |
| 40,1 | CORTEZ / CORTEIZ | skoen fra musikvideoen. Corteiz bliver streget | side |
| 41,9 | PRADA | en lille butik med lys i på kammen | tæt |
| 43,6 | KONTANT / KREDIT | bundter lander, og kortet fryser og knækker | side |
| 45 | MONEY FLOW / TIK | en lavine af sedler, og ordet får tik | ud, ind |
| 47,2 | STAK / ETAGE | bundter bliver til 1., 2. og 3. sal | op |
| 49,8 | FAMILIEN / BETALT | hytten på toppen med lys i, og girokortet får stemplet på ordet | toppen |
| 52,3 | LIKE / FØLG / SKRIV | vandreskilte foran den lukkede jakke | helt ud |
| 54,5 | – | slæden kører ned igen, og jakken bliver sort: første billede | stille |

**Motoren:** `template/lys/nordvaeg/`. Jakken er stof, der bliver simuleret én gang (23 s), og derefter et højdekort, som to lamper, sne, vand, skygger og film læser. Omkring 0,5 s pr. billede på fire kerner.

**Det, der blev rettet:** jakken lignede først en ballon (for højt tryk), skyggen på bagsiden var en trappe, hovederne stod oven i teksten i fem scener, ansigtet druknede i lampens lys (lamperne ned til 12 %, sne overalt under filmen), og farven blev taget ned efter look-tjekket.

**Tal til næste gang:** to hoveder med hætte skal være mindst 850 px nede, når der er tre rækker tekst. En film på hvid sne skal have hvidt klemt (`J/(1+1.3·max)`), ellers bliver tøjet til en lampe. Alle figurer får kantlys fra begge lamper, for sort tøj foran sort stof er ellers væk.

## §CF Månetrykket (Ukendt Kunstner – Feelings, 2027-01-01)

**Idéen i én sætning:** teksten siger aldrig, hvem *hun* er, men hun titter frem, lyser natten op, trækker tidevandet og er fuld, så hun er månen, og hver linje er et rigtigt japansk træsnit med den samme måne i.

**Hvorfor den virker:** månen står helt stille samme sted hele vejen, så 19 forskellige billeder bliver til én historie. Ordene står i den og bliver derfor aldrig svære at læse. Og *fuld* har to betydninger: månen er fuld i første halvdel, og til sidst er det ham, der er fuld og ser to måner.

**Lodtrækningen** gav *tryk-papir*, cover *som en ting*, form *billedserie* og ren skrift, der skæres af månen. Alt er fulgt. Coveret er med én gang, trykt som et træsnit.

**Udsnittet:** 24 takter à 2,3765 s = 57,0 s = 1711 billeder, fra 28,52 s i sangen: alle ti linjer med ord. Kun *lalala*-stykket til sidst er ikke med.

| Videoens tid | Stikord | Det, man ser | Skift derfra |
|---|---|---|---|
| 0 | HUN TA'R MIN HÅND / INSISTERER | Hiroshige: to kvinder hiver en rejsende ind. Nærbillede på *hånd*, et ryk pr. slag | arket krøller af |
| 4,9 | VÅGNER OP / SIGE MERE | Yoshitoshi: kvinden stiger op på *op* og børster tænder, mens han ikke kan sige mere | nyt ark bliver lagt ned |
| 9,3 | FORSTÅR | de to fra coveret, hvor ansigterne først får deres sorte plade på *jeg tror* | gnides frem med baren |
| 12,7 | VENDER SIG / GÅR | kvinden vender sig rundt på ordet og går ud til højre | hun trækker det næste tryk med sig |
| 15 | IKKE SIKKER / VED / MÅNEN ER FULD | fyrretræet med den runde gren: pladerne skrider, til de falder på plads på *ved*. Månen går fra ny til fuld, natten falder på, og lyset ligger i vandet | klip på slaget |
| 19 | FULD | samme måne fire gange: blomme, harer, gæs og krage | arket vender sig |
| 21,4 | UHH-AH / HA-HA | uglen, og så dæmonen, der griner | dyk ind i månen |
| 24 | HYLER NATTEN SORT | ræve i kreds med små flammer. Den sorte plade kommer på *sort* | klip |
| 25,9 | TITTER FREM / HVORNÅR | månen stiger bag skyerne og skifter plads på hvert slag bag båden | arket rives over |
| 30,9 | UHH-AH / HA-HA | den glade munk peger op på månen | lyset går ud |
| 33,3 | LYSER NATTEN OP | raketten bliver til månen, og gnisterne falder ud over byen | lyset brænder gennem papiret |
| 35,6 | HÅNDEN GENNEM MIT HÅR | frisøren. Håret får sin sorte plade på *hår* | arket bliver løftet af |
| 38,7 | HÅR (holdt) | **den udskårne træblok, spejlvendt og våd af farve** | nyt ark nedefra |
| 40,4 | UHH-AH / HA-HA | tre ansigter, én pr. råb | vender på den anden led |
| 42,9 | DANSER DANSEN | danserinden er en ræv i forklædning, og på *dansen* er hun ræven | vandet stiger op |
| 44,5 | TRÆKKER TIDEVANDET | Den store bølge stiger op til månen | klip |
| 46,5 | ÅR EFTER ÅR | hvirvlen fra 1855, og så havet fra 1909 | vandet løber ud |
| 48,7 | LIKE / FØLG / SKRIV | tre røde segl i græsset, ét pr. slag | arket bliver revet væk |
| 52,4 | IKKE SIKKER / TROR / FULD | den berusede mand svajer, og på *fuld* skrider pladerne, og der er to måner | arket bliver revet væk: første billede |

**Motoren:** `template/lys/maanetryk/`. Omkring 1 sekund pr. billede pr. kerne.

**Det, der blev rettet:** papiret lignede læder (relief og glans ned til en tredjedel), figurernes hår lå hen over bogstaverne (de bliver nu skåret væk omkring ordene), Å ramte linjen over, bunden manglede under fyrretræet (spejlet vand), stregerne på coveret forvred ansigterne (de er næsten væk igen, så de to ligner sig selv), og ansigterne sluttede midt i billedet (større). Til sidst: en hvid maskekant ved ræven, en rest af himlen i månen over hvirvlen, og MÅNEN ER blev samlet på én linje over FULD, så ordene læses i rigtig rækkefølge.

**Tal til næste gang:** `look_tjek` gav 0,02 i ro på grund af papir og korn, og 0,22 efter at begge dele var sat ned. Referencerne ligger på 0,42, så gå endnu længere ned med penselstriberne næste gang.

---

## §CG Synsbedraget (Kundo – Bedrag, 2027-01-01)

**Idéen i én sætning:** *bedrag* er et synsbedrag, så **hver linje i sangen er et rigtigt, kendt synsbedrag, der afslører sig præcis på ordet**. Verdenen er kold og sort-hvid. Det eneste varme er det, der er ægte.

**Hvorfor den passer:** sangen handler om at være ærlig i en verden, der ikke er det. Hver scene har derfor to trin: først ser man forkert, og så ser man rigtigt. Kundo er med i begyndelsen, midten og slutningen som sit eget, ægte coverfoto.

**Lodtrækningen** trak *film / fryse-klip / fortælling*. Den er fraveget, og det er skrevet ned: sangen har ingen musikvideo at fryse, og titlen gav en stærkere idé. Brugt i stedet: *rapper-foto*, form *afsløring*, coveret giver farverne og profilen. Kolde farver med ét varmt lys og hurtige klip på slaget er beholdt.

**Udsnittet:** 90 slag à 0,61225 s = 55,10 s = 1653 billeder, fra 14,73 s i sangen: fra *Penge før kærlighed* til og med hele det første hook. De første to linjer og vers 2 er ikke med.

| Sangens tid | Stikord | Synsbedraget | Afsløringen | Skift derfra |
|---|---|---|---|---|
| 14,73 | PENGE FØR KÆRLIGHED | sedler på snore, set fra siden er de rod | fra én vinkel er de et hjerte | kameraet hvirvler videre |
| 18,1 | SLIK FØR BROCCOLI | en skov i tåge med en lysende bamse | det er en tallerken broccoli og en vingummibamse | lampen slukker |
| 20,7 | SKRØBELIG SOM PORCELÆN / BLANK SOM ET VINDUE | Rubins vase: to gange Kundos profil fra coveret | mellemrummet bliver til en blåmalet vase, og et vindue spejler sig i glasuren | vasen brydes til fliser |
| 23,05 | JEG' LIGE, HVA' JEG ER | cafévæggen: linjerne ser skæve ud | et vaterpas viser, at de er lige | ind i fliserne |
| 24,2 | IKK' BANGE FOR AT SE NU | det sorte hul, der ser ud til at vokse | hullet er en pupil | øjet blinker |
| 26,6 | BANGE FOR AT SIGE DET | streger som en stregkode | kameraet lægger sig ned, og der står SIGE DET | arket bliver skubbet op |
| 28,7 | ANSVAR FOR DET HELE | en kugle mellem to fingre | det er Jorden | ned i havet |
| 30,74 | ALDRIG / LYVE / BEDRAG | **ordene findes kun i bevægelse**, hvert på sit eget slag. Fryser billedet, er der kun prikker | to gange fryser filmen selv, og ordet er væk. Til sidst lyser BEDRAG varmt | søjler falder ned |
| 33,7 | ANDRE STÅR OG LYTTER | hvide søjler | mellemrummene er mennesker, og de åbner øjnene | ind mellem to søjler |
| 35,5 | JEG' IKK' ET BARN | korridoren: én ligner et barn, én en kæmpe | de stiller sig på række og er lige store | loftslampen åbner sig |
| 38,5 | DE INVITERER | fire pizzaer, der mangler en fjerdedel (Kanizsa) | drejer de rigtigt, ligger der et kort, som ikke findes | hele bordet drejer |
| 40,9 | DE IMITERER | Kundos profil | mellemrummene er også ham, i det uendelige. Kun én er varm | op |
| 42,9 | LÆNGERE END DIT HJERT' BEGÆRER | to togskinner (Jastrow): den ene ser længst ud | de bytter plads, og så passer de oven på hinanden | klip |
| 45,3 | BAREN ER SAT LAVT | en bar | den er mindre end en sko | lyset går ud |
| 46,6 | SANDHED ER IKK' NOGET / DE VIL BÆRE | en grå farveprøve | SAND/HED står der kun, så længe der er farve. Fem bamser bærer den væk | bamserne trækker den næste scene med sig |
| 49,9 | WHY, WHY, WHY? | **én træklods**, der er W, H og Y fra tre sider | drejer på hvert ord | drejer ud |
| 51,45 | KONSEKVENSER / BARE MIG | én dominobrik | bagved står 45, og de vælter | tågen ruller ind |
| 53,7 | VENTER PÅ DEM 110 | lygtepæl, mand og stationsur | det er tallet 110 | gennem nullet |
| 56,2 | SNAK' FOR MEGET | danske stikkontakter er glade ansigter, der snakker | nogen sætter et stik i | strømmen går |
| 58,7 | ÆGTE LIGESOM MIG, MIG, MIG | *ingen*. Det er hans rigtige foto | én lampe og én skygge pr. *mig* | spiralen åbner sig i midten |
| 61,2 | LIGE FRA STARTEN | en spiral | en varm prik kører rundt og ender, hvor den startede: det er cirkler | ind i midten |
| 63,7 | HVORDAN JEG VIRKELIG HAR DET | et ansigt i gips, der følger dig | kameraet går rundt: ansigtet er hult | videre til siden |
| 66,1 | ENDER I ET MARERIDT | en kvinde ved et spejl (*All Is Vanity*, 1892) | det er et kranie | lyset går ud |
| 67,9 | BARE MIG ×4, LIKE / FØLG / SKRIV | hjertet hænger der igen, og det er ham | stykkerne vender sig og er penge: første billede | **loop** |

**Forklaringen på bunden:** en lille sort label siger sandheden i 2-6 ord, når man har nået at tage fejl (*De er lige store*, *Kortet findes ikke*, *Tryk pause: så er ordet væk*). Den er grunden til, at folk ser videoen igen.

**Motoren:** `template/lys/synsbedrag/`. Ca. 1,5 sekund pr. billede pr. kerne, plus 191 billeder i Blender.

**Tal, der virker**
- *Ordet i bevægelse:* prikker på 10 px, baggrunden 5 px ned og ordet 5 px op pr. billede. Er masken ikke flyttet med halve prikker, kan man se ordet på et stillbillede. Tjek det: `oejet.py` lægger bevægelsen oven på hinanden og viser, hvad øjet ser.
- *Farveprøven:* samme lysstyrke i begge farver, og ingen luft langs bogstaverne, ellers kan ordet ses i gråt. Korte ord i to rækker, åben skrift (Inter), ikke Anton.
- *Klodsen:* `klods.py` prøver alle måder at vende tre bogstaver på. Bogstaverne skal være tegnet i 5x5.
- *Hjertet:* læg først sedler langs kanten, og fyld så op. Ellers er det en klump.
- *Det hule ansigt:* vend dybden (`d = y0 - y`), lys nedefra, og lad kameraet svinge 30 grader, før det går rundt.

**Det, der blev rettet:** hjertet var en klump, teksten over prikkerne kunne ikke læses (mørkt felt bag), farveprøven viste ordet også i gråt, mændene svævede, hvid kant om Kundos hoved (farven i kanten hentes nu inde fra hovedet), 1-1-0 løb sammen, og **to ord, der ikke er i teksten, var sneget sig ind** (*mig* efter *byder* og *og* før *ærlighed*), BEDRAG kunne læses i prikkerne to sekunder for tidligt (nu kommer ALDRIG og LYVE først), og den første scene var for grå til en åbning (mørkere væg, mere lys på sedlerne). I den samlede film var det hule ansigt for lyst, så gipsens detaljer forsvandt, og *HAR DET* lå oven på blokken (mørkere lys med mere forskel på lys og skygge, og blokken flyttet ned under teksten). `ordtid.py` sammenligner nu alle ord i videoen med sangteksten.

## §CH Dashcam'et (Branco, Stepz, Gilli, Benny Jamz – Liv$til, 2027-01-01)

**Idéen i én sætning:** *siden nul seks* er 21 år, så **et dashcam har kørt den samme natlige tur hvert år siden 2006, i én tagning**. Viskeren tørrer året væk, og når kortet er fuldt, overskriver det 2006, og turen begynder forfra.

**Hvorfor den passer:** sangen siger, at det er en livsstil og ikke en hobby. En livsstil er det, man bliver ved med. Datoen i hjørnet (17-11) og uret (23:06) står stille, og kun årstallet skifter. Alt, sangen nævner, er noget, man møder på en vej: et skilt, en bom, en bro, en lystavle, en due på ruden.

**Lodtrækningen** trak *film / dashcam / sort-hvid med én farve / coveret giver farverne / fortælling*. Alt er brugt. Det røde er coverets.

**Udsnittet:** 22 takter à 2,5265 s = 55,58 s = 1667 billeder, fra 10,735 s i sangen: fra *Det min livsstil* over begge hooks og første vers til de første linjer af næste hook. Resten af sangen er ikke med.

| Filmens tid | År | Stikord | Det, der sker | Skift derfra |
|---|---|---|---|---|
| 0,0 | 2006 | DET MIN LIVSSTIL, IKK' MIN HOBBY | motorvejsportal: hvid pil over LIVSSTIL og rødt kryds over HOBBY | vi kører under |
| 1,6 | 2006 | HELT BLÆST / TÆL PENG' | bogstaverne i BLÆST blæser væk, og 1000-kr.-sedler klasker på ruden. Tælleren i hjørnet tæller med | |
| 3,5 | 2006 | SIDEN NUL SEKS | året lyser rødt, fem sedler sidder på ruden | **viskeren tørrer sedlerne og 2006 væk** |
| 5,1 | 2007 | DER IKK' SÅ MEGET VI GÅR OP I | en klapbro går *op* lige foran bilen | ryk over kanten |
| 6,7 | 2009 | IKK' SNAK, IKK' STIK, LAYLOW | kameraets egne ikoner: mikrofon fra, GPS fra. På *laylow* kører kameraet helt ned til vejen | på KÆFT går lygterne ud |
| 10,1 | 2010 | LIVSSTIL / HOBBY | snestorm, byskiltet LIVSSTIL og byskiltet HOBBY med rød streg | |
| 13,0 | 2010 | TÆL PENG' SIDEN | sneen bliver til sedler, og en kilometertæller ruller fra 2085 tilbage til **2006**, to gange | viskeren |
| 15,2 | 2012 | VI GÅR OP I | et tog kører forbi, og bommen går op | over skinnerne |
| 16,8 | 2013 | SNAK, STIK, LAYLOW, KÆFT | forbudsskilte mod at snakke og stikke, en bro med **0,6 m** og en råbende mund med rød streg | sort |
| 20,2 | 2014 | LIVSSTIL, IKK' NOGEN HOBBY | de fire er på et reklameskilt med coverets bogstaver | vi kører under |
| 22,0 | 2014 | IKK' SÅ MEGET VI GÅR OP I ×2 | verden vender på hovedet og tilbage: det, man ikke går op i, ligger nede | tåge |
| 25,3 | 2016 | DET GRØN' | rødt lys i tåge, der skifter på ordet | |
| 27,0 | 2016 | FORSKELLIGE FARVE' SOM TELETUBBIES | 50, 200, 100 og 1000 kr. er lilla, grøn, gul og rød, **præcis de fire Teletubbies**, og får antenner | viskeren |
| 29,7 | 2017 | HVA' VIL DU HA' JEG SKA' SIGE | hele linjen står på motorvejens lystavle, og den ender med at være tom | hvidt |
| 33,1 | 2019 | NEDEREN OVER | dagslys: en fugl rammer ruden (pletten ligner et hjerte). Viskeren smører det kun ud | viskeren |
| 35,5 | 2020 | GØR NOGET / STRESS | et skilt med to veje, og en bil med langt lys på den forkerte | blændet |
| 37,5 | 2021 | INGEN KAN KONTAKT MIG | telefonen i holderen: intet signal, ubesvarede opkald og flytilstand på FUCK DET | ud af tunnelen |
| 40,3 | 2023 | KAN IKK' ANDET END AT GRIN' | DIN FART-tavlen ser sur ud, til man kører 6, og så griner den | hurtigt sving |
| 42,7 | 2024 | JOKES OG KLOVN' | tre klovne i lyskeglen. Bilen holder stille, og en ballon flyver mod ruden | **ballonen springer** |
| 45,5 | 2026 | TAGET / IKK' NÆVN NOGEN NAVN' | radaren blitzer rødt, og politiets spørgeskema bliver streget over, navn for navn | viskeren |
| 49,9 | 2027 | LIKE / FØLG / SKRIV | bagsiden af en lastbil, der tænder én række pr. slag. Vi overhaler | |
| 53,5 | 2027 → 2006 | SIDEN NUL SEKS | **SD-KORT FULDT. OVERSKRIVER 2006** | **loop** |

**Motoren:** `template/lys/dashcam/`. Ca. 0,45 s pr. billede pr. kerne: hele filmen på 5-6 minutter.

**Tal, der virker**
- Alle klip er skåret, så vejens forsvindingspunkt ligger i (540, 1090). Så passer hvert skilt med det samme, og 11 klip ligner én vej. Skiltene står i meter (kameraet 1,35 m over vejen, 1050 px brændvidde).
- Kun det røde i filmen får lov at blive (`forb.grad`, `'r'`). Er vejen orange, så brug `'R'`.
- Bilens hjelm spejler billedet og har den samme stjerne hele vejen. Det er den, der binder årene sammen.
- Skilte læses i 0,4-0,8 s: lad dem stå fjernt længe, og lad farten stige til sidst.

**Det, der blev rettet:** filmen af sneen havde sin egen visker, som lignede en fejl, så de billeder er skiftet ud med nogle fra lige før eller efter (`forb.uden_visker`); årstallet kunne ikke læses i sne (mørk strimmel bag og større år); klovnens ballon var der to gange; venstrekørsel i to klip (spejlvendt); duens plet lignede et spejlæg; LIKE, FØLG og SKRIV stod først på vejskilte, der kørte forbi for hurtigt; et skilt med både lukket mund og rød streg sagde det modsatte; og toget fejlede i ét billede, fordi en stribe blev én pixel for lang.

## §CI Bjælken (TopGunn – Dejlig, 2027-01-01)

**Idéen i én sætning:** på coveret har alle en sort censurbjælke over øjnene undtagen TopGunn, så **bjælken er hovedpersonen**: den hopper af hendes øjne, bliver til alt, linjen siger, og lægger sig over de frække ord.

**Hvorfor den passer:** sangen handler om en, der er præcis som ham. Derfor er hun klippet i papirlag, og han er trykt i raster, men de har samme mål mellem øjnene, så deres ansigter kan deles på midten, skæres i strimler og byttes rundt. Og en sang med *fucked op* og *spreder benene* har brug for en censurbjælke alligevel.

**Lodtrækningen** trak *papirklip / coveret som hele verdenen / forvandling / stille kamera / rolige klip*. Alt er brugt: coverets blå væg, kabler, folk og malede bogstaver, klippet om i papir. Rød er eneste accent (drinken på coveret).

**Udsnittet:** 32 takter à 1,7264 s = 55,24 s = 1657 billeder, fra 12,965 s i sangen: omkvæd 1 og hele vers 1. Omkvæd 2 begynder lige efter, så loopet passer musikalsk. Vers 2 er ikke med.

| Tid | Stikord | Bjælken er | Det, der sker | Næste ark |
|---|---|---|---|---|
| 0,0 | (coveret) | over øjnene på alle andre | coveret i syv lag papir, kun han er et rigtigt foto | alle falder ud |
| 0,9 | HUN ER DEJLIG | falder af hendes øjne, bagsiden er rød | hendes ansigt i 21 lag papir | |
| 2,2 | LIGESOM JEG ER | en lodret streg midt i ansigtet | højre halvdel åbner som en dør og er ham. På ER smiler hun | |
| 4,4 | DEJLIG / JEG | to par solbriller | de står i samme positur, og brillerne falder på plads på hvert sit ord | oppefra |
| 7,4 | FUCKED OP | over UCK | billederne på væggen vender på hovedet, hendes på OP, hans på ER | fra højre |
| 11,2 | FUCKED OP | to skel | ansigtet i tre strimler, der bytter mellem hende og ham på hvert ord | nedefra |
| 14,8 | DEJLIG (rød) | en læbestift | kys af papir på ham, og på anden halvdel over det hele | fra venstre |
| 21,6 | FUCKED OP | en bardisk | hendes glas vælter op ad hans, og på JEG ryger hans også. Det røde drypper | rødt, nedefra |
| 25,1 | FUCKED OP | det, de holder fast i | rødt papirhav med isterninger, de flyder begge to | fra højre |
| 28,4 | SKOLEN | døren | hun ryger ud med hovedet først | |
| 29,7 | 10'ENDE KLASSE | over navnet | afgangsbevis: mødepligt -3, frikvarter 12, at være dejlig 12 | fra venstre |
| 32,0 | HØJE HÆLE | en stilet med rød sål | rejser sig fra en flad streg | |
| 33,3 | LOUI TASKE | hanken | ægte Louis Vuitton-monogram | nedefra |
| 34,5 | BOLLER IK' MED NOGEN | en bageplade | hendes ene bolle triller af | hun skubbes ud |
| 36,3 | BOLLER MED EN MASSE | en bageplade | han har kokkehue på, og det regner med boller | oppefra |
| 38,9 | RIGTIG ×4 | stangen | brevet folder sig ud fire gange | |
| 40,6 | KÆRESTE | over NEJ og MÅSKE | *Vil du være min kæreste?* Kryds ved JA | fra højre |
| 44,2 | EX / NAR | over hans øjne, så en narrehue | bjælder og rød næse | nedefra |
| 46,9 | SNAKKER MED SIN FAR | en telefon | Far ringer, hun trykker rødt, seks ubesvarede opkald | fra venstre |
| 50,1 | SPREDER BENENE | en saks | saksen står på sine ben. Bjælken over ENEN | **saksen klipper arket over** |
| 52,9 | ET PAR, LIKE / FØLG / SKRIV | tre knapper | samme positur igen | bjælkerne hopper på øjnene: **loop** |

**Motoren:** `template/lys/bjaelke/` oven på `template/lys/papir/papir.py`. Ca. 1 sekund pr. billede pr. kerne: hele filmen på 7 minutter.

**Tal, der virker**
- *Bjælke til bjælke:* drej og stræk den (`morf` gør det selv, når begge har fire hjørner). Flyttes hjørnerne i lige linjer, bliver den til en ruder undervejs.
- *Forvandlingen* tager 0,15-0,2 s og lander på ordet. Til en helt anden form er en klump midtvejs i orden, når det er så kort.
- *Et ansigt i papir:* hud i fire lag ved lysstyrke 38, 98, 148 og 192, hår i fire, og læber, iris og øreringe for sig. Slør først 5 px, og smid alt under 260 px² væk, ellers bliver det pletter.
- *Rapper og portræt side om side:* mål afstanden mellem øjnene på begge, og stil dem efter den. Drej coverfotoet, så øjnene er vandrette.
- *Ordene ligger på arket*, så næste ark dækker dem. Falder de af i stedet, ligger der bogstaver hen over næste scene.

**Det, der blev rettet:** bogstaver faldt ned over næste sted (nu ligger de på arket); bjælken over det frække ord faldt af, mens ordet stadig var der (nu hører den til ordet); bjælken blev til en ruder midt i et skift; den lodrette bjælke dækkede M'et i LIGESOM; kasketten var skåret flad i fem af ti billeder fra klippet; bollerne lignede guldkugler (færre lag og lysere brun); det regnede med boller foran teksten (nu bagved); og væggen var for urolig (større ark, næsten samme tone).
- **Til sidst rettet på den færdige film:** coveret faldt for langsomt og gav for mange skift mellem lyst og mørkt (.252, nu .177), og strimlerne byttede alle tre på én gang (.333). Nu flyver kun den strimmel, der bytter person (`SKIFT` i `sc1.py`).

## §CJ Silkeklædet (Kidd – Buongiorno, 2027-01-02)

**Idéen i én sætning:** sangen siger *lav en Houdini* to gange, så **hele videoen er et tryllenummer, og coverets lille gule firkant er tryllekunstnerens silkeklæde**.

**Hvorfor den passer:** han tryller hende væk fra festen, og hver linje er allerede et trick: noget forsvinder (*mønt på lommen*), noget bliver skjult (*livet som en leg* under klædet), nogen bliver hypnotiseret (*du blevet træt*). *Du* er tryllekunstnerens hvide kanin. Til sidst er klædet det rigtige gule mærke med *Buongiorno* på Kidds egen jakke, og kameraet går ind i det.

**Lodtrækningen** trak *foto af en ting / tæt på tingen / coverets farver* og mediet *sikringsskab*. Udseende, form og farver er brugt (navy, creme, gul). Sikringsskabet er skiftet ud, for det har intet med sangen at gøre.

**Udsnittet:** 30 takter ved 130 slag i minuttet = 55,4 s = 1662 billeder, fra 33,635 s i sangen: vers 1 og omkvædet bagefter. Vers 2 er ikke med.

| Tid | Stikord | Tricket | Næste |
|---|---|---|---|
| 0,0 | (klædet) | silken bliver trukket af billedet | |
| 0,3 | TANKER I DIT HOVED | porcelænshoved med felter, hvor tankerne bliver skrevet: *farlig, sjov, hjem?, kys, mor!* | silke |
| 3,8 | ORD I MUNDEN | Sandhedens Mund i Rom. Et gult bånd med ORD ORD ORD kommer ud af den | pisk |
| 7,5 | GLO / AT TRO | bægrene: under de to ligger øjne, der glor, og under den midterste en citron | |
| 11,0 | SNUP DIN JAK' | jakken med det gule mærke er væk, kun bøjlen hænger der | |
| 11,9 | LAV EN HOUDINI | coveret: de to mænd forsvinder på ordet, og pladsen er tom | stød ind |
| 12,9 | DET KUNNE BLIVE OS TO | tryllekunstnerens ringe er O'et i OS og TO og går ind i hinanden | |
| 15,3 | EN HOUDINI | håndjernene lander tomme på bordet | silke |
| 16,6 | TRO DU BILLIG | diamanten får et tilbudsskilt fra Netto: 5,- (SPAR 99.995,-) | gul cirkel ud af skiltet |
| 18,5 | UDNYT / RIMELIGT | citronen bliver skåret over, og de to halvdele vejer lige meget på vægten | |
| 22,4 | SNAK OM MIG | optrækkelige tænder, der klaprer | silke |
| 24,3 | PARAGLIDE | klædet fylder sig med luft og bliver til en skærm, og Kidd flyver i en høj hat | |
| 26,0 | SE PÅ EN / LIVET SOM EN LEG | klædet ligger over noget, to øjne kigger. Det bliver revet af: trold i æske med Kidd | iris til uret |
| 29,9 | SENT, YEAH | lommeuret løber til 04.52 | pisk |
| 31,8 | TRÆT, YEAH | uret svinger foran kaninen. På *træt* falder ørerne, og øjnene lukker | |
| 33,5 | HOP BAG PÅ CYKLEN | kaninen hopper op bag på en dansk bycykel | |
| 34,7 | HVOR DU SKAL SOVE | den sover i hatten under et lille gult klæde | |
| 37,0 | DIT BLIK | kaninens øje i nær, og Kidd spejler sig i det | et blink |
| 39,0 | SÅ LÆNGE | en kæde af silkebånd uden ende op af hatten | |
| 40,8 | MANGLER MØNT PÅ LOMMEN | den ægte 20-krone er Ø'et i MØNT og forsvinder. Lommen er tom | stød ind |
| 42,2 | VI TO MANGLER INGENTING | to under klædet. På *ingenting* falder det tomt sammen | silken bliver hængende et halvt sekund |
| 45,0 | BUONGIORNO | klædet bliver revet væk, og det er morgen med mokkakande og sol | pisk |
| 47,6 | LIKE / FØLG / SKRIV | tre bægre, en knap under hvert | silke |
| 52,4 | BUONGIORNO | Kidd i jakken med det gule mærke, og kameraet går ind i mærket | **loop**: mærket er silken |

**Motoren:** `template/lys/silke/`. Ca. 1 sekund pr. billede pr. kerne: hele filmen på 8 minutter med fire processer.

**Tal, der virker**
- *Stoffet:* 110-130 punkter på hver led og 18-22 små trin pr. billede. Et klæde på 96 cm falder sammen på cirka et halvt sekund, når formen under det bliver taget væk.
- *Overgangen:* stoffet dækker alt i 7 billeder (k 7-13). Klip midt i dem. Skal den blive hængende, så hold også i den bageste kant, til ordet kommer. Ellers driver den væk for tidligt.
- *Coverets to farver på alle fotos* gør 20 forskellige billeder til én film. Kun det gule får lov at blive.
- *Skriften skifter selv farve*, hvor den krydser noget lyst. Det redder ord over en hvid kanin eller et ur, men sæt den helst frit alligevel.

**Det, der blev rettet:** to pukler gled ud af klædet (punkterne fik slæk); silken i mærket var spejlvendt, og det var ORD på båndet også; silken slap et kvart sekund før *Buongiorno*; masken stod bag MUNDEN (flyttet ned); uret stod oven i YEAH; en kanin med fire ører (se hukommelsen); og et porcelænshoved, som AI lavede om til et kranie (taget som nærbillede af det første hoved i stedet).
- **Til sidst rettet på den færdige film:** folderne i silken flimrede, mens den fyldte hele skærmen (.325 ved 16,5 s og .946 ved 44,2 s, hvor den hænger i et halvt sekund; grænsen er .25). Nu løfter `rolig_` skyggerne, og den hængende silke er glattet over tid, så folderne glider. Hele filmen ligger på .186.

## §CK Vippekortet (Jonathan – Fake det, 2027-01-02)

**Idéen i én sætning:** hele videoen er ét riflet **vippekort**: den ene side viser det, hun spiller, og når kortet vippes på ordet, ser man det, der er sandt.

**Hvorfor den passer:** sangen handler om en, der spiller skuespil, og om ham, der har *gennemskuet* det. Hver linje har allerede to sider: *når du græder, ser jeg igennem det*, *når du griner, er det slet ikke ægte*. Et vippekort er netop et billede, der siger to ting, alt efter hvor man ser fra. **Reglen hele vejen: det falske er i støvede farver med gul skrift, det sande er sort-hvidt som coveret med hvid skrift.** Så kan man se uden lyd, hvornår nogen lyver.

**Lodtrækningen** trak *rapperens foto / vippekort / støvede farver / søgning / coverets farver*. Alt er brugt. *Du* er en opdigtet ung kvinde (AI), og *jeg* er Jonathan på tre billeder fra YouTube, som er rettet ind efter øjnene og ellers ikke ændret.

**Udsnittet:** 30 takter ved 128 slag i minuttet = 56,25 s = 1688 billeder, fra 22,5 s i sangen: fra *Alle er væk* og til og med omkvæd 1 med *ahh ohh*. De to første linjer og vers 2 er ikke med.

| Tid | Ordene | Falsk side (farver) | Sand side (sort-hvid) | Næste |
|---|---|---|---|---|
| 0,0 | ALLE ER VÆK / ALENE / TILBAGE, TILBAGE | festen med fem venner | hun står der alene. På *tilbage* er de der igen, og så væk igen | kortet bliver vendt om på bagsiden |
| 8,1 | LIDT FOR GAMMEL / SÅDAN HER | hun surmuler på gulvet i supermarkedet | samme stilling, men hun er 85 år | kastet væk |
| 11,9 | SÅ TAG DOG NOGET ANSVAR | hunden og den smadrede vase, skilt: DET VAR MIG | hun sidder bag den med fodbolden, skilt: DET VAR HENDE → | ind i fodbolden, ud af kompasset |
| 15,4 | DIT ETISKE KOMPAS / FUCKED OP | messingkompas med RIGTIGT og FORKERT | knust, og nålen snurrer | det næste kort bliver smækket oveni |
| 19,4 | TROEDE DET VAR GODT NOK | Jonathan smiler | Jonathan er alvorlig, samme kasket, øjnene samme sted | skub til siden |
| 21,7 | NÅR DU GRÆDER / IGENNEM DET | tårerne løber | et halvt løg under øjet | skub nedad med regnen |
| 25,5 | SKUESPIL / NEDE PÅ KNÆENE | på knæ på en våd gade i regn | et filmsæt: lamper, mikrofon og en mand på en stige med en vandkande | lameller som på en gammel reklametavle |
| 29,5 | GENNEMSKUET ALT VED DIG | hende | før: Jonathans blik. Efter: røntgen med et urværk, hvor hjertet skulle være | samme kort tipper tilbage |
| 32,3 | DU KAN IKKE LÆNGER' FAKE DET | hendes smil | hun tager masken af | nye kort bliver smækket oveni på slaget |
| 34,7 | (videre) | Rolex · 500-krone | prisskilt KOPI 49,- · stempel LEGEPENGE | kastet væk |
| 36,6 | NÅR DU GRINER / IKKE ÆGTE | en mund, der griner | et gebis i et vandglas med bobler | tre bid af kortet |
| 40,5 | KONFRONTERE DIG / BENÆGTE | hun har chokolade i hele ansigtet og ryster på hovedet, når kortet vippes | kagen med et stort hul | vendt om den anden vej |
| 44,5 | GENNEMSKUET ALT VED DIG | den pæne villa | en kulisse af krydsfiner med sandsække | kameraet kører ud til bordet |
| 47,0 | FAKE DET, ahh ohh | 25 kort på et bord | de vipper som en bølge, og rækkerne skriver FAKE, DET og JONATHAN | |
| 52,1 | LIKE / FØLG / SKRIV | rækkerne vipper på hvert sit slag | | |
| 55,0 | | kameraet dykker ned i festen | | **loop** |

**Motoren:** `template/lys/vippekort/`. `kort.py` er selve kortet, `scener.py` de 15 kort, `vaeg.py` bordet til sidst, `film.py` tidslinjen og overgangene, og `billeder.py` gør fotos til kort. Mål og brug står i dens README.

**Tal, der virker**
- *Rillerne:* 100 på kortets bredde. Hver rille har sin egen vinkel til øjet, så skiftet løber hen over kortet i stedet for at være en overblænding. Det er det, der gør det ægte.
- *Vippet:* .20-.28 s med et lille overslag, og det begynder 30 % før ordet, så siden er skiftet præcis på det.
- *De to sider skal ligge oven på hinanden.* Side B er altid lavet med side A som forlæg. Ansigter bliver rettet ind efter øjnene.
- *Skriften sidder i kortet* og vipper med. Gul på den falske side, hvid på den sande.

**Det, der blev rettet:** - Skriften lå først som en flad tekst ovenpå. Nu er den trykt i kortet, så den vipper, skifter farve og bliver delt af rillerne sammen med billedet.
- Barnet i supermarkedet blev forkert og er taget ud. Nu bliver hun selv 85 år på *gammel*.
- Hunden fik to nye billeder: vasen er smadret, og hun sidder på hug, så teksten ikke dækker hendes hoved. Fodbolden er skåret ud og lagt frit på knæet, for skiltet dækkede den.
- De hvide vægge på den sande side blev sænket til 40 % (`bagud`), ellers kunne den hvide skrift ikke læses.
- Når kortet stod helt på kanten, var bordet tomt i et billede. Vinklen stopper nu ved 80°.
- "HENDE" og "HVAD DU SYNES" lå oven i vandmærket. Begge er flyttet.
- Flimmeret var for højt fire steder (op til .446, og grænsen er .25): fire vip på ét sekund, rystelser på 7 Hz over de smalle riller, og kameraet, der kører ud og ind. Nu er et af vippene kun et lille nik, rystelserne er på 3 Hz og 1,1-1,3°, og kameraet har bevægelsesslør (`fart()` i `vaeg.py`). Hele filmen ligger på .227.
- LIKE, FØLG og SKRIV kommer nu på tre slag i træk, så alle tre står stille i halvandet sekund, før kameraet dykker.
- Glansen på rillerne var stærkere i sidste billede end i det første. Nu glider lampe og glans over i det første korts egne tal, så slut og start er det samme billede.
