# Scene-opskrifter (kørende kode i template/)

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

**Byen er en 3D-verden, ikke et foto.** Brugeren afviste det indsatte foto.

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
- **ALDRIG SFX** (brugerens regel 2026-12-16). Beat-skabelonerne må kun bruges til selve beatet, når der ikke er en sang. Lydsporet er ellers KUN brugerens sang.
- **ALTID LOOP:** længden er et helt antal takter, og lyden er klippet på beat-gitteret (12 ms mikro-fade). Sidste frame = første frame. Se SKILL.md trin 5 og §Q.

## N. Coveret bliver til en 3D-gård (Drama, ZK feat. Sivas, 2026-12-16)

Kørende eksempel: `traening/drama/` (`drama.html`, `drama-scene.js`, `drama-tekst.js`, `PLAN.md`, Remotion i `remotion/`).
Brug det, når coveret er et sted (boligblok, gade, gård), og sangen handler om det sted.

- **Cover → verden (match-cut).** Vis coveret i 1,3 s med et glimt hen over guldet. Derefter fader 3D-verden ind i samme komposition, og guldbogstaverne flyver forbi kameraet.
  - Skær guldet ud med en farvemaske: `r>g>b*1.15`, mætning > .35, `r>110`, `r-b>60`, `b<.5r`, `g>.55r`.
  - Lav en "cover uden guld"-kopi (`makeCov2`): huller ud, sløret udfyldning ind i hullerne. Så står guldet ikke dobbelt, mens det flyver.
  - Den flyvende kopi skal have præcis samme push-transform som coveret. Ellers springer bogstaverne.
- **3D-gård med painter's algorithm.**
  - Blokke deles i ~15 m segmenter, og fladerne sorteres efter afstand.
  - Vinduer, altaner og trappeglas tegnes som et ekstra lag på facaden.
  - Tilføj tåge, lygter, træer og stier.
- **Paletter efter tid på døgnet** (dag, skumring = coverets farver, nat, daggry), blandet med `todAt(t)`. Til "hver dag ×5": ét helt døgn pr. ord (time-lapse), og solen farer over himlen.
- **Kamera-keyframes med ease og klip.**
  - To keyframes under 0,07 s fra hinanden giver et hårdt klip. Læg et whip-blur (WLC tegnet 5× forskudt) på klippet.
  - **Lærdom:** lad aldrig kameraet flyve hen over gården mellem to scener. Det flyver gennem træer og facader. Lav et whip-klip i stedet: pan 0,1 s, klip, og land.
- **Figurer.**
  - `sideFig` er et skelet i profil med gang, løb, IK-arme og hætte. `sil()` giver rim-lys, og `fillFn` fylder figuren med lys (lanterne / "varm indeni").
  - **Skygger på muren:** en gulvlampe står mellem barnet og muren. Projicér barnets fødder og hoved fra lampen ind på murplanet (`s=(mur-lampe)/(barn-lampe)`) og tegn skyggen med `blur`. På "ældre" vokser skyggen til en voksen.
  - Står lampen tæt på barnet (≈2 m), bliver skyggen stor. Står den langt væk, er skyggen næsten lige så lille som barnet.
- **Altan, set udefra:** oplyst altandør bag børnene, så tegnes børnene, og til sidst gelænderet som tremmer.
  - Det skal være ÉN samlet tegning i listen, ellers sorterer facaden hen over døren.
  - Gelænderet må ikke være højere end ~1 m, ellers forsvinder børnene.
- **Dansk politi** tegnes som ægte bil i vores stil: hvid, blå/gul battenburg, "POLITI", blå blink og lygter. Drej bilerne lidt, så siderne ses.
- **Følsomme ord:**
  - "riffler" = blå strobe + split-tekst, ingen våben.
  - "cocaini" = stiliserede 1000-kr-sedler der brænder, ingen stoffer.
- **Nøgleord der slammes** (skala 1,32 → 1,15 → 1,05) skal have ekstra luft (`KP`, 7,5 % af ordets bredde på hver side). Ellers klistrer de til nabo-ordet i slam-øjeblikket.
- **Før fuld render:** kør `template/scan.mjs side.html`. Den tegner alle frames i lav opløsning og melder exceptions. Det fanger fx negative radier, når et punkt ligger bag kameraet, så en render på 2,5 min ikke dør på frame 1200.
- **Dansk tekst-timing:** `template/da_lyrics.py` (demucs + faster-whisper large-v3-turbo, `language="da"`). Kør derefter motion-reels `align.py` med `ord|udtale`-former (æ→ae, ø→oe, å→aa, kun a–z og _).
- **Lyd:** kun sangen (Drama blev oprindeligt leveret med SFX; brugeren vil ALDRIG have SFX igen).

## O. Levende oliemaleri + rapperens foto der rapper med (Baiana, Gilli, 2026-12-16)

Kørende eksempel: `traening/baiana/` (`baiana.html`, `baiana-scene.js`, `baiana-tekst.js`, `baiana-mund.js`, `baiana-foto.js`, `PLAN.md`, Remotion i `remotion/`).
Brug det, når coveret er et maleri eller en tegning med stærke farver, og brugeren vil have rapperens rigtige foto med "munden der bevæger sig".

- **Penselstrøg som sprites.** 6 former × alle palet-farver laves én gang ved load (`makeStrokes`):
  - børstehår (rækkestøj),
  - en impasto-kam (lys stribe foroven, mørk forneden),
  - en våd klat i starten,
  - en tør, flosset ende med huller.
  Tegn et strøg med `stk(x0,y0,x1,y1,bredde,farve,form,k)`. `k` er "males frem" 0→1 (kildebredde × k) og afspilles på 2'ere. Det er billigt nok til ~40 strøg pr. frame.
- **Coveret "tørrer frem".** Strøget males først i sin farve. 0,27 s senere tegnes det samme strøg som alfa-maske i et lag, og så `source-in` med coveret.
  - Mundpatchen lægges ovenpå med `source-atop`, ALDRIG `source-in`, for `source-in` sletter resten af laget.
  - Efter ~4,5 s krydstones til det fulde cover. Brug den samme mekanik baglæns til at male coveret tilbage før breaket.
- **Fotos af rapperen.** Officielle YouTube-autoframes (`maxres1/2/3.jpg`) eller thumbnail. Behandl hvert foto sådan:
  - klip fri med rembg (`u2net` giver ren kontur, `u2net_human_seg` er bedst til hel krop),
  - mal over med OpenCV `edgePreservingFilter` + `detailEnhance` + lidt mætning,
  - giv det en klistermærke-kant: dilatér silhuetten (30 forskudte kopier, ujævn radius), creme papir-farve, og bag skyggen ind i canvasset.
- **Mund-sync (`template/mundsync.js`).** Mål munden i hånden på et forstørret gitter-udsnit, ikke med Haar.
  - Mål: `mouth` = midt i læbe-sprækken, `mw` = halv bredde, `open` ≈ 0,07 × ansigtshøjden og `dir` = nedad langs kæben.
  - Fejl på 6 px giver "to munde".
  - Mund-åbningen kommer fra vokal-stemmen (`align.py` skriver lipsync.json, og `template/mund_js.py` laver den om til video-tid).
  - Åbn kun munden inde i den syngendes linjer: rapperen i vers og omkvæd, og cover-figuren på samples eller intro.
  - Mundhulen skal være blød (`blur` ~1,3 px × skærmskala) med svage tænder. Hårde kanter ligner en tegneserie.
- **Ét foto-skift pr. linje** (forfra / hoved-close-up / profil, også spejlvendt). Hvert skift popper ind med 1,16 → 1,07 → 1,02. Hold ansigtet under teksten (y ≥ 700).
- **Motiver tegnes i fotoets egne koordinater**, så de følger med. En kasket lander på hovedet med squash, og en sele krydser brystet. Fjerkronen (radiale strøg) ligger BAG klistermærket.
- **Følsomme ord:**
  - "røveri" bliver til fest-hænder med farvet kant og lyskegler.
  - "strapped up" bliver til en sikkerhedssele, der klikker.
  - "tagger" bliver til generiske @-klistermærker uden rigtige handles.
  - "paid" bliver til stiliserede sedler.
  - "hate" bliver til "#@!"-bobler, der splatter mod et skjold.
- **"Står stille"-frys:** kopier verdenslaget gennem `grayscale(1) brightness(.7)` til et temp-canvas og tilbage, stop strøgenes `ts` og sæt bob-amplituden til 0. Rapperen tegnes bagefter, i farver.
- **Tekst:** nøgleord står på en malet klat i en af coverets farver, med mørk eller creme tekst efter klattens lyshed. Portugisiske/engelske linjer får en dansk oversættelse i parentes under sig.
  - Linjer med en pause på over 0,6 s bagefter skal forsvinde 0,3 s før næste linje. Ellers overlapper de på et drop.
- **Lyd:** kun sangen (Baiana blev oprindeligt leveret med SFX; brugeren vil ALDRIG have SFX igen).

## P. Kridt på coverets grå væg + mørkekammer-intro (Begyndelsen, Ukendt Kunstner, 2026-12-16)

Kørende eksempel: `traening/begyndelsen/` (`begyndelsen.html`, `begyndelsen-scene.js`, `begyndelsen-tekst.js`, `PLAN.md`, Remotion i `remotion/`).
Brug det, når coveret er et **sort-hvidt foto** (personer foran en neutral væg), og der ikke er nogen musikvideo, kun en cover-video.

- **Udsnit uden grimme linjer.** Hvis teksten har n-ordet, stoffer eller nedsættende ord, skal 55 s-vinduet lægges, så de linjer slet ikke er med.
  - Begyndelsen: vers-linje 1–18, cut i vokalpauser fundet på vokal-stemmens RMS-kort.
  - Tegn ALDRIG sådan en linje sammen med en rigtig person på coveret.
  - Fortæl brugeren i rapporten, hvad der er udeladt og hvorfor.
- **Mørkekammer-intro.**
  - Rødt sikkerhedslys (radial gradient + lampe), en bakke og krusninger på væsken.
  - Coveret "fremkaldes": hvidt papir, coveret med stigende alfa, og så `multiply` med rgb(255,118,104).
  - Titlen skrives ét bogstav pr. 1/11 af fire beats, med rød tape under.
  - De sidste 0,7 s før droppet kører kameraet ind i væggen mellem personerne (zoom ×8,6), og det røde tones ud.
  - På droppet klippes der til en grå, plettet væg (`FIN.paper` mørk + store soft-light-pletter + gamle udviskede kridtspor) med et hvidt blink. Væggen ER tavlen resten af videoen.
- **Kridt-motor.**
  - Kridt-mønster: 256² hvid med vn-støj i alfa og 8 % huller, brugt som `strokeStyle` og `fillStyle`.
  - `chalk(punkter,{w,k,cl,fill,sd})`:
    - deler linjen op for hver ~34 px,
    - wobble ±1,1 px med nyt seed for hver 2. frame (boil),
    - anden, tyndere streg med alfa 0,3,
    - afsløring `k` via `setLineDash([L*k, L+60])`.
  - Silhuetter er sorte med en lys kridt-kant: tegn formen først i kridtfarve forskudt (-4,-3), så sort ovenpå (`sil(fn)`).
  - Én generisk figur `fig(x,y,s,{aL,aR,lL,lR,kL,kR,hood,cap,lean,col})` dækker alle personer: forfra/bagfra, arme og ben med vinkler, hætte eller kasket.
- **Én bogstavelig kridt-scene pr. linje**, med sceneskift på linjens første ord (−0,06 s): pop 1,07 → 1,035 → 1,012 + 2 frames kridtstøv-blink. Eksempler, der virkede:
  - jungle med panter der brøler,
  - BLA BLA-ballon der springer på "overdriver",
  - ulv der springer mod kameraet på "struben",
  - kirke og skole der synker ned i sumpen,
  - tavle med knude,
  - dukkefører med jordklode og narrehue,
  - rotteræs med startlys,
  - dansker på kloden med Dannebrog og krone,
  - smertemåler hvor TÆRSKEL-klodsen skubbes,
  - ANSVAR-sten,
  - panser fra Sydkap til Svalbard,
  - neon og plade med UOPFØRT-stempel,
  - kridt-gade i perspektiv,
  - sure ansigter,
  - kulørte blade,
  - sladderblad med blitz,
  - mikrofoner om coveret.
- **Kridt-jordklode** (`globe(cx,cy,r,rot,tilt)`): ortografisk projektion med hældning, grove kontinent-polygoner (lon, lat) og gradnet. Punkter bag kloden projiceres ud på kanten.
  - Returnerer `sph(lon,lat)`, så nåle kan sættes på rigtige steder: Sydkap (18,5; −34,3) og Svalbard (16; 78) ligger på næsten samme længdegrad, så rot = −17°.
- **Én accentfarve** (sikkerhedslysets rød) på tape, øjne, flag, nåle, neon og stempel. Brud den kun, når teksten siger det ("kulørte blade": gråt → farver på ordet).
- **Slut = coveret igen** midt i blitz og mikrofoner, med titel på hvid tape under, så videoen looper til mørkekammeret.

## Q. Lys sommer-filt-collage uden cover og uden fotos (Sommer, Jakob Theander, 2026-12-16)

Kørende eksempel: `traening/sommer/` (`sommer.html`, `sommer-scene.js`, `sommer-tekst.js`, `PLAN.md`, Remotion i `remotion/`).
Brug det, når der hverken er cover eller musikvideo, sangen er glad/sommerlig, og kunstneren er ung eller ukendt (så ingen fotos).

- **Producer-tag væk.** Ligger der et tag ("Yo, yo … Production") lige før verset, så start udsnittet med sangens instrumental-stem
  (`no_vocals.wav` fra demucs) og krydsfade ind i det fulde mix i en vokalpause (fundet på vokal-stemmens RMS-kort).
- **Stil N06** (`papir-collage-lyric-stil`): alt er `FIN.tex`-filt (himmel, bakker, vej, hvid, navy, hud, orange, gul, rød, pink, blå, sand, træ),
  skygge `rgba(20,40,70,.32)` blur 10 forskudt (5,9), håndklippede kanter med `FIN.rp`. Stop-motion: hele scenen tegnes med `ts = floor(t·15)/15`.
- **Papirdukke `kid(x,y,s,{aL,aR,lL,lR,puff,rot,shades,chain,pan,shirt,mouth,blink,hair})`**: fødder i (x,y), arme løftes med vinkel (0 = ned, π = op),
  `puff` gør krop og hoved bredere ("tykke"), `rot` lægger den ned (flyve, hængekøje), hår: strimler/kort/krøller/kasket.
  `hand(x,y,s,side,vinkel)` giver håndens position, så ting (is, flag) kan holdes. Fire faste venner (K[0..3]) går igen i alle scener.
- **Filt-sol** `sun(x,y,r,{k,rays,rot,shades,s})`: fire ringe der popper ind én ad gangen (k), stråler der drejer, solbriller der glider ned.
- **Sticker-tekst**: sort Anton med hvid kant (14–17 % af størrelsen) + blå-sort skygge, nøgleord i orange/rød filt-mønster med lille tilt,
  småord i kursiv Playfair. Ord popper på toere (1,32 → 1,12 → 1,04).
- **Én bogstavelig scene pr. linje.** Eksempler, der virkede:
  - venner der popper op bag bakken og letter på "flyvende",
  - nonfirmation med Dannebrog-ranke og stiliserede filt-sedler op af lommerne ("skejserne"),
  - POV fra bilen med vejskilt "DEN GODE TID 2 KM" (og senere "SOMMER 0 KM" + match-zoom ind i solen til omkvæd 2),
  - JUNI-kalender der krydses af,
  - grill-aften med lyskæde, der tændes på "hygge",
  - is-tårne,
  - dans på bordet med konfetti,
  - "drippy" = outfittet drypper bogstaveligt vand,
  - Nyhavn i 3D-filt (facader som planer langs kanalen, projiceret med `pr(x,y,z)`, kameraet sejler frem) med klassen på kajen,
  - pomfritter + burger lag for lag uden logo,
  - Peter Pan-hat,
  - FORÅR-skilt der rives af og afslører SOMMER,
  - årstidshjul,
  - pool oppefra med "KLAGER"-kasse der får LUKKET-stempel,
  - badebro med plask,
  - tulipan → solsikke,
  - hængekøje,
  - banden i solnedgang som slutbillede under titel og outro.
- **Navne på rigtige personer** i teksten (andre rappere, venner) vises kun som tekst eller som navneskilt på en generisk dukke, aldrig som en tegning der skal ligne dem.
- **Lyd: kun sangen, ingen SFX.** Limiter 0,82, så toppen efter AAC holder sig under −0,5 dBFS.
- **Loop:**
  - Længden er 96 beats (24 takter) = 1646 frames ved 105 BPM. Udsnittet starter 0,44 s før en downbeat og slutter i breaket før vers 2, så slut → start lyder som et drop.
  - Titel og outro flyver ud på `OUTX = BT(94)`.
  - Derefter glider åbningsbilledet `hills(0,0,0)` ned som et papirark (`WIPE0..WIPE1`, 0,4 s), og scene-zoomen lerper til 1. Sidste frame = første frame (gns. pixel-forskel ~5/255, kun korn og bob).

## R. Glat 404-nat-gradient med gade-slang vist bogstaveligt (Præsident, Carmon, 2026-12-17)

Kørende eksempel: `traening/praesident/` (`praesident.html`, `praesident-scene.js`, `praesident-tekst.js`, `PLAN.md`, Remotion i `remotion/`).
Brug det til en hård/flex-rap-sang uden cover og uden musikvideo-link, især når teksten har trap-slang, der ALDRIG må tegnes som stoffer eller våben.

- **Whisper missede et helt vers** (vokal-RMS viste tæt vokal, men whisper gav en hallucineret sætning).
  - Løsning: brugerens tekst går direkte i `align.py` (MMS-FA på vokal-stemmen).
  - Vinduerne klippes ved vokalens pauser, som findes på RMS-kortet med 50 ms opløsning (`' .:-=+*#%@'`).
  - Hvis en linje bliver presset sammen (lav score, og vokalen fortsætter efter den), deles vinduet ved næste pause, og alignet køres igen.
- **Udsnit og loop-søm:**
  - 33 takter ved 145 BPM = 132 beats = 1639 frames, og video-tid 0 ligger på en downbeat.
  - Slutningen er sangens eget break før vers 2, og den springer til intro-beatet før vers 1, så det lyder som break → nyt vers.
  - Vers 2's optakt (de første ord før takten) fjernes ved at krydsfade de sidste 0,7 s over i `no_vocals.wav`.
- **Stil (gradient-nat-lyric-stil, alt på 1'ere):**
  - Navy-gradienter, måne med glød og lyskegle, stjerner der blinker, bokeh og regn.
  - `drawCity()`: to lag skyline med varme vinduer + et kobbergrønt spir og en kuppel (= København uden at kopiere en bygning).
  - `water()` laver spejlinger i havnen.
  - Rim-light-silhuetter med `rimFill(path,…)`: `hoodBack` (hætte bagfra), `suitPath` (jakkesæt + solbriller), danser og `runner`.
  - `crowd()` tegner hele publikum som én sti, så skyggen kun regnes én gang.
- **Tekst:**
  - Marmor-Anton (MARBLE-mønster) med stor blød skygge. Accent-ord i kursiv Playfair `#ff5b6e` med ekstra glød.
  - Ordene fader og skalerer ind (1,24 → 1) på 1'ere.
  - Kursive ord får +12 % luft, ellers hælder de ind i næste ord.
  - Ingen ord-pop på toere i denne stil.
- **Kamera:** dolly-in 1,2 %/s, et let skub ved hvert klip og bob på beatet.
  - Bob-amplituden er 0 i frame 0 og i loop-slutningen.
  - Rystelse på nøgleord.
  - `rgbSplit()`: rød- og blå-kanal forskudt i 6–7 frames på de store slag.
  - Blitz på "præsident", "skejs", "litty" og "intenst".
- **Slang → bogstaveligt billede (aldrig stoffer/våben):**
  - "varerene … for days" = VARER-flyttekasser + kalender der river dage af → ∞.
  - "de trapper" = TRAPPER (dansk ordspil): figurer løber op ad en trappe til et pengeskab. I omkvædet er trend-grafen selv en trappe.
  - "keys … piano" = en nøglering, der falder ned på et klaver.
  - "første firma, det var bando" = et tilnagglet hus med DIREKTØR-skilt og neon "Firma nr. 1".
  - "dør sparket op" = opgangsdør med støvlespor og blåt blink i vinduet (ingen betjente, ingen våben).
  - "umuligt at fange ham" = overvågningskamera, der kun fanger en sløret streg → "INGEN MATCH".
  - "star som the ceiling" = fiber-stjerner i bilens loft + panorama-tag.
- **Præsident-motivet:**
  - Generisk sort sedan uden logo (`car()`) med små fantasiflag (rød med hvid stjerne).
  - Rød løber, gyldent segl (`seal()`), søjlefacade, paparazzi-blitz.
  - Talerstol i finalen og kortege over en hængebro.
  - Figuren der stiger ud er et anonymt jakkesæt, aldrig kunstneren.
- **Overgang:** baglygte-bjælken (rød lys-stribe) glider over billedet ved omkvædet og igen i loop-wipen.
- **Loop-wipe:**
  - Åbningsbilledet tegnes med NEGATIV tid (`opening(t, t−TOTAL)`), så alt, der bevæger sig (bilen på kajen, blink, spejlinger), fortsætter rent hen over sømmen.
  - Målt forskel mellem første og sidste frame: ~3/255.
- **Lyd:** kun sangen, ingen SFX. Limiter 0,82 → −10,1 LUFS, peak −1,5 dBFS.

## S. Piktogram med coverets accentfarve + medarbejderkort med coverets foto (Hjem fra fabrikken, Andreas Odbjerg, 2026-12-17)

Kørende eksempel: `traening/hjem/` (`hjem.html`, `hjem-scene.js`, `hjem-tekst.js`, `PLAN.md`, Remotion i `remotion/`).
Brug det til en glad pop/hverdags-sang med et cover eller et musikvideo-link, hvor teksten fortæller en lille historie fra A til B.

- **Udsnit der springer gentagne linjer over:**
  - Vers 1 lå ikke på takt-grænser, og vokalen startede 0,32 s inde. Derfor tre segmenter, klippet på 4. slag (6,70 → 14,70 og 22,70 → 26,70), så takt-fasen holder.
  - Tjek først at akkorderne gentager sig: chroma pr. takt (numpy-FFT) viste 4-takts-periode i første halvdel af verset og 2-takts-periode i anden halvdel → begge spring er rene.
  - 25 ms equal-power-krydsfade ved springene. Rester af næste linje fjernes med en cosinus-rampe over i `no_vocals.wav`.
  - 27 takter ved 120 BPM = 1620 frames = 54,0 s. Slut på 3. slag looper til start på 3. slag.
  - Ordtider: MMS-FA af brugerens tekst (whisper lagde hele vers 1 i ét segment). Filtrér linjer, så kun dem med t0 STRENGT inde i et segment kommer med (ellers dukker de sprungne linjer op).
- **Stil:** V1/N24-piktogram på creme papir (`piktogram-pro.html`-grammatik), sort blæk + ÉN accent hentet fra coveret (koboltblå overalls: `#2c59c9`, mørk `#1d3c90`, lys `#86a3e6`, halftone-mønster i samme blå).
  - Stop-motion på 2'ere, push-overgange med `FIN.smear`, papirklip-skygger (`FIN.cut`) og håndklippede kanter (`FIN.rp`).
  - Arbejderen (`workerF` forfra, `workerS` fra siden med gang-fase) bouncer på beatet med `FIN.bounce(TNOW−B0, BEAT, .022)`.
- **Én bogstavelig scene pr. linje:**
  - "et minut tilbag'" = stort fabriksur i nærbillede, der zoomer ud til et stempelur (kort stemples på "ur").
  - "pakker mine ting" = omklædningsskab, ting flyver i tasken. "si'r farvel" = fabriksport med vinken og skorstene.
  - "dig som jeg skal hjem til" = rutekort, der tegnes ruten til et hus med hjerte; match-cut-zoom ind i mobilens skærm.
  - "skriver til dig" = chatbobler med tegnede hjerter (aldrig emoji). "supersonisk fart" = flyvende arbejder med gennemsigtig lydmur-kegle (alpha ~.6, ellers ligner den et skjold) og ringe.
  - "gennem byen" = 3D-by med perspektiv-projektion `P(x,y,z)`, bygninger der bouncer på "byen". "smilet" = ringe der breder sig.
  - "mangler du noget" = butik/indkøb. "dyrt eller tungt" = tung kasse løftes. "venter på mig" = hjem med dør, kvinde og tre hjerter på "mig, mig, mig".
- **Delt tekst (N21) i lyse scener:** teksten tegnes to gange med to paletter; `FIN.lumMask(canvas, 88, 132)` klipper den ene til mørke og den anden til lyse områder, så ordene kan stå over mørke bygninger uden at forsvinde.
- **Titel = medarbejderkort:** coverets/thumbnailens foto af kunstneren beskåret som ID-foto på et kort i en snor (pendul-sving), med "FABRIKKEN" (generisk, intet firmanavn), kunstnernavn, sangtitel og stregkode. Outro-rækkerne kommer ved siden af.
  - Foto fra den officielle musikvideo-thumbnail (`hent_billede.py --youtube <id>`), krediteret "ikke fri: kun til brugerens egen fan-edit".
  - Indlejr fotoet som data-URL (`assets/andreas-foto.js`), ellers bliver canvas "tainted" i `scan.mjs`.
- **Loop-wipe:** et nyt papirark med åbningsbilledet (`opening(t, t−TOTAL)`) glider op med revet kant og skygge; målt forskel første/sidste frame ~3/255.
- **Hurtige rettelser efter fuld render:** `render.mjs` springer eksisterende frames over → slet kun de berørte frames i `ud.mp4_frames` og kør igen (390 frames på 48 s).
- **Lyd:** kun sangen, ingen SFX. Limiter 0,82 → −12,4 LUFS, peak −1,6 dBFS.

## T. Revet sort-hvid foto-collage fra thumbnailen (winwin, Noah Carter, 2026-12-17)

Kørende eksempel: `traening/winwin/` (`winwin.html`, `winwin-scene.js`, `winwin-tekst.js`, `PLAN.md`, Remotion i `remotion/`).
Brug det, når musikvideoens thumbnail eller coveret er et sort-hvidt foto af kunstneren klippet i strimler, og sangen er hurtig rap.

- **Udsnit midt i omkvædet:** 160 BPM giver takter på 1,5 s (halftime-følelse 80). 36 takter = 1620 frames = 54,0 s.
  - Start ved omkvædets takt 5 ("Fra jeg åbner min' øjn'"), kør vers 1 og et helt omkvæd, og slut ved omkvædets takt 8.
  - Sømmen går fra takt 8 → takt 5. Tjek med chroma pr. takt, at takt 1 og 5 har samme akkord (her 0,99). Så er det ét sammenhængende uddrag uden interne spring.
  - Vokal-rampe over i `no_vocals.wav` i de yderste ~0,05–0,15 s, så "okay" og halen af forrige ord ikke hakker i loopet.
- **Fotostrimler fra thumbnailen:** beskær øjet og munden til to brede strimler (1080 bred), og lysn munden med gamma ~0,6, ellers er den sort i 9:16.
  - Indlejr dem som data-URL'er (`assets/winwin-foto.js`), så canvas ikke bliver "tainted".
  - `strip(x,y,w,h,seed,fill)`: revet rektangel (takket top/bund) med en hvid fiberkant (samme form lidt større med en anden seed) og indholdet klippet til den indre kant.
  - Øjet åbnes: et sort papirlåg med en malet lukket øjenlinje rives af i to ryk ("åbner" → "øjn'").
  - Træt: låget glider ned over øjet på hvert "træt". Gab: mundstrimlen klippes langs læbernes linje, og de to halvdele trækkes fra hinanden.
- **Papirklip på sort:** grå halftone-toner (`HTW/HTL/HT/HTD/HTK`), sorte skygger (`rgba(0,0,0,.62)`), og ÉN rød accent (`REDP` = halftone med tint `[106,-64,-74]`).
  - Brug rød til WIN-WIN, studenterhuens bånd, Dannebrog, boksehandskerne og lynet.
  - Løsesums-labels: `label(txt,x,y,size,bg,fg,rot,seed,font)`. Gummistempler med slidt blæk: `stamp(...)`.
  - Tekst-stilen `T` lægger ordet på en revet papirlap. Tekst-laget deles stadig med `FIN.lumMask` (lys tekst på sort, mørk på papir).
- **Overgange:**
  - Revne strimler: fire vandrette strimler med takkede kanter (`EDG`) glider ind fra skiftevis venstre og højre med 1,5 frames forskydning, kastet skygge og hvid kant (`stripCompose`). Det er thumbnailens strimmel-look som overgang.
  - Blandes med lodret push (`FIN.smear`) og hårde klip på slam-ord.
  - Loop-wipen er de samme strimler med åbningsbilledet (`opening(t,t−TOTAL)`). Når alle strimler er på plads, tegnes billedet direkte, så der ikke står sømme.
- **Bogstavelige scener for slang/ordspil:**
  - "indstilling win-win" = en drejeknap med AF / LOSE / WIN / WIN-WIN.
  - "Ung 22-00'er" = postnummeret 2200 KØBENHAVN N som skilt med løsesums-tal.
  - "Stilet, det' fra gulv op" = figuren scannes fra gulvet og op.
  - "student … hatten passer" = studenterhue der kastes og lander.
  - "Noahs ark, fucking art" = arken med dyr i par i en kunstramme.
  - "Orale … mexicaner" = fantasi-pas med stempler. Ingen stereotype figurer.
  - "holder hovedet i min' handsker" = røde boksehandsker i garde.
- **Finish:** `FIN.film(…,{dark:true})` (flimmer + ridser) + `FIN.dust(…,true)` + grain + `FIN.weave` giver thumbnailens filmkorn.
- **Lyd:** kun sangen, ingen SFX. Limiter 0,82 → −10,7 LUFS, peak −1,2 dBFS. Målt forskel mellem første og sidste frame: ~3/255 (kun korn).

## U. Neongaden: én våd natgade, hver linje tænder et neonskilt (winwin, Noah Carter, 2026-12-17)

Kørende eksempel: `traening/winwin-neon/` (`neon.html`, `neon-scene.js`, `PLAN.md`, Remotion "WinwinNeon" i `remotion/`).
Brug det, når brugeren beder om "en ny stil" eller "en helt ny idé" til en natte-/bysang, eller når teksten er fuld af konkrete ord,
der kan blive til skilte. Samme lyd og ordtider kan genbruges fra en tidligere version (her `traening/winwin/`).

- **Verden:** én lang facade-række, én 1080-bred facade pr. scene (2 linjer):
  - mursten (forrenderet 2160×1600-tekstur, forskudt `i*377` pr. facade) og to vinduer øverst, nogle med varmt, dæmpet lys og persienner;
  - skiltezone y 680–1240, butiksfront 1180–1555 (vindue med bokeh, dør), fortov 1555–1645, våd asfalt resten.
  - Kameraet holder ved hver facade og whip-panner 1080 px på 0,4 s (`eio`, P−0,2 → P+0,2) med 3 forskudte kopier som bevægelses-slør.
- **Neonrør (`tube(fn,col,k,w)`):** én sti-funktion tegnes to gange.
  - Slukket: mørkt glas `#35323e` + 30 % højlys, så skiltene kan ses, før de tænder.
  - Tændt: bred farvet kant (26 %), kant 1,12·w, hvid kerne 0,46·w (`mixW(col,.8)`) + samme sti på et glød-lag i kvart opløsning.
  - Gløden lægges på med 'lighter' i tre blur-radier (2/9/30 px), så skiltene lyser murstenene op.
  - `ntext()` er det samme for tekst (Tilt Neon = enstregs-rør, Neonderthaw = neon-skrift). Glødstregen er begrænset til ≤13 px, ellers flyder store ord ud.
  - `lightFill(fn,col,k,core,gk)` til lyskasser (fodgængerlys, nødudgang, markise). Hold `gk` lavt (0,1–0,3) på store flader, ellers brænder gløden teksten ud.
- **Tænding:** `on(lt,t0,off)` giver flimmer-mønsteret `[1,0,.85,0,0,1,.55,1]` (frames efter t0) og en sputter-slukning ved `off`.
  - Alt, der tændes, sker på ordets tid. Kæder (bølge, prikker, pærer, frekvens-buer) går på `beatPh(lt,div)`.
- **Teksten er neon:** hele blokken står som slukkede glasrør og tænder ord for ord.
  - Nøgleord får en farve fra paletten (pink, cyan, gul, grøn, orange, violet), rød for 'r'. 'T' får en neon-ramme om ordet.
  - Småord står små med lille begyndelsesbogstav i Tilt, ikke i skriveskrift (Neonderthaw er ulæselig under ~120 px). Hvid tekst får lilla glød.
  - Udgang: rørene sputter ud på 3 frames, blokken løfter sig 70 px og fader på 0,16 s. Med længere udgang står gammel og ny blok oven i hinanden.
- **Våd gade:** den nederste del af billedet (740 px over fortovet) kopieres vendt ned i en tredjedels-opløsning og lægges med 'lighter' i 36 vandrette striber med sinus-forskydning (krusninger) + et svagt helt lag.
  - Regn: 170 streger i to parallakse-lag (følger kameraet ×1,5/×2) + plask-ringe på asfalten.
- **Ord → skilt (bogstaveligt):**

  | Tekst | Skilt |
  |---|---|
  | "åbner" | ÅBEN-skilt i butiksvinduet |
  | "øjn'" | neon-øje om en foto-plakat |
  | "indstilling win-win" | vælger LET · SVÆR · WIN-WIN med pil |
  | "hallo, vent" | dansk fodgængerlys skifter grøn/rød på ordene |
  | "kan ikk' pas' ind" | firkant mod et rundt hul + rødt X |
  | "tjent penge" | KR-mønten sputter ud, "0 KR", tom tegnebog med en møl |
  | "ud af døren" | stort grønt nødudgangsskilt + dør der lyser |
  | "kick ind" | lyn + hvid blitz over hele billedet |
  | "gaber" | neonlæber om mund-plakaten åbner sig |
  | titel | biograf-markise med løbende pærer og mørke bogstaver |
- **Fotos:** thumbnail-strimler hænger som plakater (`poster()`), mørke indtil skiltet ved siden af tænder (`light`-parameter). Aldrig klip fotoet itu: et split ser grimt ud. Lad neonen bevæge sig i stedet.
- **Loop:** gaden er cirkulær.
  - Facade 18 tegnes som facade 0 med `t − TOTAL`, så alt er slukket som i frame 0.
  - Panoreringen til den ender ~0,1 s før slut.
  - Bob-amplituden rampes til 0 i begge ender.
  - Regnens x-forskydning `camX·p` skal gå op i 1080 ved slut. Plask-seeds tages mod perioden. Krusninger bruger `TAU·48/TOTAL`.
  - Målt forskel mellem første og sidste frame: ~3,6/255 (korn og regn).
- **Lyd:** kun sangen, ingen SFX. RAPFRADK midt i billedet før korn.

## V. Skærmtid: hele sangen på telefonen, app-pointer med dobbelt betydning (winwin, Noah Carter, 2026-12-17)

Kørende eksempel: `traening/winwin-skaermtid/` (`skaermtid.html`, `skaerm-scene.js`, `PLAN.md`, Remotion "WinwinSkaermtid" i `remotion/`).
Brug det, når brugeren beder om "en ny stil" med "ideer ligesom" en creator, der gør ordene bogstavelige med hverdagsting
(brugerens skærmoptagelse af MusikFraFloor-edits, 2026-12-17), eller når teksten er fuld af ord, der også er noget på en telefon
(indstilling, tilbage, gentag, besked, kort, kompas, batteri, opdatering, alarm, saldo, oversæt).

- **Idé-grammatikken fra referencen** (lær idéerne, kopiér aldrig materialet):
  - ordet bliver den ægte hverdagsting ("CHIPS" = casino-jetoner, "regninger" = rykker, "hvidt/sort" = lønseddel + sedler, "plan" = MIG → MÅL);
  - **dobbeltbetydning** er pointen: et ord, der betyder én ting i sangen og noget andet i hverdagen;
  - rekvisitterne hober sig op i scenen og forsvinder først ved næste;
  - rapperen er til stede (udklip/foto), teksten står i Anton-versaler med røde nøgleord;
  - danske hverdagsreferencer: Nørrebro, 2200, 12-tal, studenterhue, Dannebrog, Kiosk Nørrebrogade.
- **Konceptet:** ét døgn på rapperens telefon. Låseskærm 07:00 → … → 23:59. Hver linje er én app-skærm, hvis UI selv er pointen:

  | Tekst | Skærm |
  |---|---|
  | "åbner min' øjn'" | Face ID scanner rapperens øje (thumbnail-strimmel) → "Genkendt" |
  | "indstilling win-win" | appen Indstillinger → "Indstilling": Lose-lose / Win-lose / Lose-win / ✓ Win-win |
  | "tilbage i seng" | ‹ Tilbage-knappen trykkes → Søvn "Gå i seng" |
  | "Tak til Gud igen, okay" | beskeder til kontakten "Gud" (sky + glorie, verificeret), svaret "okay" |
  | "Hvor' vi henne? / tjek kompasset" | kortet søger "Hvor er vi henne?" → kompas-appen låser på 55°41′ N |
  | "indadvendt min frekvens" | Kontrolcenter: Forstyr ikke "indadvendt", musik-flisen 160 BPM |
  | "én af shabsne" | gruppechatten "Shabsne": "Du blev fjernet fra gruppen" |
  | "hallo, vent" | opkald sat på hold |
  | "kan ikk' pas' ind" | vrikkende hjemmeskærm, ikonet DU: "Ingen plads" |
  | "recidiv, resident" | **gentag-knappen** "GENTAG: TIL", "Afspillet 2.200 gange" (aldrig kriminalitet) |
  | "sandkassen" | Minder: for 15 år siden / i dag "Stadig de samme" |
  | "forrest i klassen" | Karakterer: 12-taller, "#1" |
  | "student / hatten passer" | kamera-filteret "Student", huen lander, "✓ Passer" |
  | "orale / mexicaner" | Oversæt: "Registreret sprog: spansk (Mexico)" (ingen stereotyper) |
  | "træt / gaber" | "1 % tilbage. Bror, jeg' træt." → videoopkald med munden, der gaber |
  | "Noahs ark, fucking art" | autokorrektur ark → **art** + guldramme om telefonen (kunst) |
  | "handsker / pas' mig" | vejret 2° "Husk handsker" → kalender: "DET DER PASSER MIG" accepteret |
  | "22-00'er" | uret 22:00 → kolonet falder ud: **2200 KØBENHAVN N** |
  | "fra gulv og op" | "Dagens stil": sko, bukser, jakke, hue popper nedefra og op |
  | "ventede på mig" | lavine af notifikationer "vi er udenfor / vi venter på dig" |
  | "ikk' havde penge" | saldo tæller ned til −12,50 kr., "Afvist" |
  | "sov længe" | Slumret ×9 → "Vågnede kl. 14:32" |
  | "instinkt kick ind" | softwareopdatering "Instinkt 2.0" → sort + blitz → "Hej" |
- **Telefonen:** skærm 640×1360 tegnes på egen canvas (`renderScreen`), clippes med radius 76 i en hvid "klistermærke"-telefon
  (hvid kant + skygge, sort bezel, knapper). Midt i 1080×1920 ved (540, 1226), så teksten har y 70–480.
  - UI er egen, generisk iOS-agtig light/dark mode i **Inter** 400/600/700/800 (OFL, @fontsource/inter). Ingen logoer, ingen rigtige apps.
  - Hjælpere: `statusBar`, `homeBar`, `bigTitle`, `toggle`, `appIcon` (24 egne ikoner), `notif`, `bubble`, `keyboard`, `lockScreen`, `push` (iOS-push mellem to skærme), `tap` (trykring).
  - Scener med to skærme skifter med `push` ~0,2 s før næste linje; mellem scener swiper hele telefon-kortet (skala 1 − 0,1·sin).
  - Tegn tegn, som skriften mangler (→, ✓), som paths: subsettet har dem ikke.
- **Klistermærker** (`mkSticker(w,h,draw)`): tegnes én gang, får hvid kant (16 forskudte kopier, r 9) + skygge-canvas.
  Listen `st(id, t0, x, y, rot, skala, lag, t1, bevægelse)` i verdens-koordinater (de følger telefonens bob). Bevægelser:
  `fall` (DU falder ud af gruppen), `land` (huen falder på hovedet), `frame` (guldramme), `gloveL/R` (jab på ordene),
  `moth` (flyver op af tegnebogen), `ring` (vækkeur ryster). Pop 0,24 s med overshoot, ud på 0,22 s.
- **Tekst:** Anton-versaler øverst, ord for ord med pop 1,22 → 1 på 0,12 s, sort kant + skygge; nøgleord i rødt `#e8222a`,
  'T'-ord på rød boks. Hård udgang (0,07 s) når næste blok starter. Samme BSPEC-opdeling som §U kan genbruges.
- **Baggrund:** thumbnailen i sort-hvid, beskåret og stærkt sløret (blur 20, lysstyrke 0,62), periodisk drift + svag farvetone
  pr. scene (soft-light). Tonen i sidste scene = første scene.
- **Outro:** låseskærm 23:59 med widget "AFSPILLER NU winwin – Noah Carter" (titel i verdenen). Outro-rækkerne er **store
  notifikations-klistermærker (760 px) foran telefonen**, ikke inde i den (for små): ♥ LIKE "hvis den ramte" · ⊕ FØLG
  "for mere" · 💬 SKRIV "hvad du synes" + blå pille "og ønsk det næste nummer". Ikonerne er tegnede paths.
- **Loop:** frame 0 = låseskærm 07:00. Efter outroen går skærmen i dvale (sort, OFF0 = 53,36), og 07:00 tænder igen
  (53,62 → 53,86). Telefonens drift bruger kun sinusser med perioden TOTAL, bob-amplituden er 0 i begge ender, ingen
  klistermærker er aktive til sidst. Målt forskel første/sidste frame: 2,5/255 (kun korn).
- **Faldgruber set i kritikken:** glorie-klistermærket lå over teksten (læg dem under y 500); afspilningsknapperne vendte
  forkert; "Afspillet …" lå oven i bland-ikonet; et stærkt zoomet læbe-foto blev til ulæselig tekstur (brug 1,5 × skærmbredde
  med bløde kanter over den slørede baggrund); kamera-silhuetten skal have hals, ører, skuldre og ansigts-net + fokus-hjørner.
- **Lyd:** kun sangen, ingen SFX. RAPFRADK midt i billedet før korn.

## W. Skakbrættet: ét natligt skakparti, rapperen er den sorte konge (Bin Laden, S1, 2026-12-17)

Kørende eksempel: `traening/s1-binladen/` (`binladen.html`, `skak-scene.js`, `binladen-tekst.js`, `PLAN.md`, Remotion "S1BinLaden"
i `remotion/`). Brug det til hård gade-/drill-tekst uden cover, hvor teksten handler om magt, rivaler, retten, politi, snitches og
"last man standing". Skak er en ren metafor: kampen bliver til træk, ikke til våben.

- **Konceptet:** et sort, blankt marmorbræt under én spotlight om natten. **Rapperen er den SORTE KONGE**, og alle andre er hvide
  brikker. Hver linje er et træk med dobbelt betydning, med samme idé-grammatik som §V:

  | Tekst | Træk |
  |---|---|
  | "frozen" | kongen ises til (is-gradient clippet til brikken + gnister) |
  | "fik et opkald / veninder" | telefon på brættet ringer "UKENDT", to hvide dronninger glider ind |
  | "svinger forbi dig" | kongen svinger i en bue forbi en bonde med spøgelses-spor |
  | "forholdsregler / strapped" | kortet FORHOLDSREGLER krydses af (Ingen snak / Ingen tillid / Altid et træk foran), en **læderrem spændes om kongens fod** |
  | "vælter dem begge" | to hvide springere vælter til hver side (navne kun som tekst) |
  | "luk kæften / retten" | bondens "bla bla"-boble **lynes til**, dommerhammer slår |
  | "last man standing / mirakel" | alle hvide brikker ligger væltet, lysstråler |
  | "siden jeg var 13" | noteringsarket: træk "13." ringes ind |
  | "snak på mit navn" | kongen giver SKAK (rød ring om den hvide konge) |
  | "V12-motor" | kongen kører tværs med spøgelser, fartstriber og motorlys |
  | "hvem er du … tar' den" | "?" → slaget "K×e5", bonden flyver af |
  | "lonely" | kongen alene fra oven, glødende "1" på brættet |
  | "under two mand / murda" | kongen vokser, bønderne skrumper |
  | "udeby's" | kongen går ud over brættets kant |
  | "intet i gang" | modstanderens skakur står på 0:00 |
  | "polis / aviser / beviser" | hviskende bønder, politilys, avis falder ned, bevispose stemplet INTET |
  | "DMs / Selina" | dronninger kredser med DM-bobler, vælter, pink hjerte med navnet |
- **3D uden bibliotek:** kamera-pose `[yaw, elev, afstand, tx, ty, tz, brændvidde]` pr. linje (tabellen `PO`, linje → pose i `LP`).
  `poseAt` holder posen med lidt drift og blander til næste over [t0 − 0,24, t0 + 0,22]. `P3(x,y,z)` giver skærm-x/y, px pr.
  enhed og dybde. CX = 540, CY = 1290 (brættet i nederste halvdel, teksten i y 110–560). Afstande 4–6 til nærbilleder, 7–9 til
  totaler. Er brikker eller rekvisitter skåret af, så ryk dem eller kameraet, ikke omvendt.
- **Brættet:** ramme med tykkelse og guld-indlæg, 64 felter med affin marmor-tekstur (to `mkMarble`-canvas, mørk/lys). Hvert felt
  fyldes først med en ensfarvet flade, så der ikke kommer sømme. Spotlight som radial ellipse ('screen') + glansbånd.
- **Brikker:** drejede profiler (`PROF` for K/D/L/S/B) tegnet som én sti med vandret gradient + lodret glans + kant-ellipser,
  spejling i brættet (skala 1, −0,42, alfa 0,16) og kontaktskygge. Sorte brikker får en kold kantlinje, så de kan ses mod
  natten. Felter: `{k, col, x, z, tilt, dir, a, sc, frost, lift, face, beat}`. `tilt` vælter om fodkanten (`topple`, 0,3 s med
  lille efter-vip). Springerens hoved spejles med `scale(-1,1)`, ikke med en spejlet sti.
- **Rekvisitter:** `flat()` (lagt på brættet, affin) og `bill()` (står op mod kameraet). Svævende skilte, bobler og tal markeres
  `top:1` og tegnes øverst. Deres skærm-y holdes ≥ 760 og x inden for 170–910, så de aldrig rammer teksten eller kanten.
  Andre rekvisitter sorteres efter dybde sammen med brikkerne.
- **Tekst:** Anton, auto-layout: nøgleord 150 px, resten 78 px, maks. bredde 960, zone y 110–560. Farver pr. ord (rød, is-blå
  med glød, guld, blå, pink), pop + kant + skygge, gamle ord bliver grå. Skældsord censureres med stjerner i visningen.
- **Sikkerhed:** våben, stoffer og terror-billeder tegnes ALDRIG. Et navn som "Bin Laden" står kun som tekst (sangtitlen på
  skakuret); ingen bygninger og ingen fly. "Strapped" er en læderrem, "nina" er et navnekort. Rapperen (kongen) kobles ikke med
  kriminalitet: politi og beviser ender med "INTET".
- **Udsnit:** pre-hook → omkvæd ×2 → vers 2 → pre-hook = 28 takter ved 118 BPM (56,93 s). Et vers med skældsord springes over.
  Når pre-hooket er A B A B', er sømmen B' → A musikalsk ren.
- **Outro og loop:** outro-kort (♥ LIKE · ⊕ FØLG · 💬 SKRIV + rød pille) over brættet, ud ved 56,12 s. Derefter blander kameraet
  tilbage til åbnings-posen, og åbningens rekvisitter (skakuret "S1 | BIN LADEN") toner ind, så sidste frame = første frame.

## X. Forruden: førersædet om natten, dug, frost, viskere og fingerskrift (Bin Laden, S1, 2026-12-17)

Kørende eksempel: `traening/s1-binladen-forruden/` (`forruden.html`, `forrude-scene.js`, `PLAN.md`, Remotion "S1BinLadenForruden"
i `remotion/`). Samme uddrag, lyd og ordtider som §W, men en helt anden stil. Brug den til gade-/drill-tekst om biler, fart,
"på farten", opkald, politi og byen, eller når brugeren beder om en anden stil til en sang, der allerede er lavet.

- **Konceptet:** hele sangen ses fra førersædet gennem forruden. Udenfor kører vi på en motorvej om natten. Selve ruden er
  scenen: den **dugger** (fingerskrift + dryp), **fryser** (frostbregner gror ind fra kanten) og **fejes af viskerne**. Ting
  klasker på ruden udefra, og telefonen i holderen, instrumentbrættet, bakspejlet, solskærmen og selen gør resten.

  | Tekst | Bil / rude |
  |---|---|
  | "frozen … finere" | frost gror ind fra kanten, viskeren fejer en bue ren, displayet viser −3° og snefnug |
  | "fik et opkald / veninder" | telefonen ringer "UKENDT" → gruppechat "Veninder" med hjerter, farvet skær på ruden |
  | "svinger forbi dig" | S-sving (rat, panorering og vejkurve), vi svinger forbi en bil i højre bane |
  | "strapped / nina" | **selen glider ind og klikker** (rødt sele-ikon blinker før), "NINA" skrives i duggen |
  | "vælter dem begge" | to p-bøder klasker på ruden, viskeren fejer dem af på "begge" |
  | "luk kæften / retten" | opkaldet lægges på, blåt vejskilt "↑ RETTEN" kører over os på "retten" |
  | "last man standing / mirakel" | lygterne slukker fra de nærmeste og udad, den sidste står tilbage, månen + lysstråler |
  | "siden jeg var 13" | "13" skrives og ringes ind i duggen, displayet viser TRIP 13 |
  | "snak på mit navn" | gruppechat "Byen": "S1?", "hørt om S1?", "S1!!" |
  | "V12-motor / på farten" | ca. 250 km/t, omdrejninger i rødt, "V12 SPORT", fartstriber, rød lyslist, rysten |
  | "tar' den" | lygter i bakspejlet, vi overhaler |
  | "lonely" | "1" i duggen, kortet: "Ingen i nærheden" |
  | "en halv mil' fra en burner" | GPS "½ MIL – Burner Allé" + gammel klaptelefon på instrumentbrættet lyser |
  | "murda" | bremselys flammer op langt fremme |
  | "mest kendt / udeby's" | fem stjerner på telefonen, byskilt "BYEN" med rød streg (byzone slut) |
  | "intet i gang / uden Mysh" | bil med havariblink i nødsporet, kontaktkort "MYSH" |
  | "polis / aviser / beviser" | politibil med blåt lys i **modsat** retning + blåt i bakspejlet, avis klasker på ruden, viskeren fejer den væk, solskærmen vippes ned med et generisk førerbevis stemplet "INTET" |
  | "DMs / Selina" | DM-bobler flyder ud på ruden og fejes væk, hjerte + "SELINA" i duggen |
- **Udsigten:** pinhole-projektion `P(X,Y,z)`: horisont 770, f 900, kamerahøjde 1,25, panorering `PAN` og kurve
  `CURV·z²·0,0012`. Vejen er strimler langs z-listen `ZS` (420 → 1,4), stiplet midterlinje hver 6 m, autoværn i midten.
  Lygter hver 30 m på begge sider med glød, lyskegle og spejlstribe. Biler: modkørende er kun forlygter (z 170 → 1,4 på
  3,4 s), forankørende har karosseri + baglygter + spejling (`brake` = bremselys, `haz` = havariblink). Skilte og biler sorteres
  efter dybde sammen med lygterne. By-silhuetten er to canvas (mørke huse + vinduer), og vinduerne slukker sammen med lygterne.
- **Fart og loop:** `vAt(t)` (24, 12 i mørket, 70 ved V12, 36 ved overhalingen) integreres til `SD`, og strækningen skaleres
  (`SK`), så den ender på et helt antal lygte-afstande. Rat, `PAN` og `CURV` er 0 i begge ender, og ingen biler eller skilte er
  i nærheden af sømmen. Kortet på telefonen forskydes med `s·70/30 mod 70`, så det også looper.
- **Viskerne:** to arme med pivot under instrumentbrættet, vinkel A0 = π+0,03 → A1 = 1,8π og tilbage (0,44 s ud, 0,45 s
  tilbage). `passT(x,y,w0)` regner baglæns fra vinkel til tid, så hver regndråbe, bøde, avis og frost-pixel ved, hvornår viskeren
  rammer den. Dråber kommer igen efter en tilfældig forsinkelse (0,35–3,75 s). Frosten fejes med en ringsektor (destination-out)
  op til den aktuelle viskervinkel.
- **Frost:** 170 bregner gror fra kanterne ind, tegnet én gang i 6 lag efter afstand til kanten (`edgeDist`). Lagene tones ind
  efter hinanden, så frosten gror indad. Smelter 0,6–3,2 s efter viskeren.
- **Dug indefra (N30-opskriften i stort):** dug-tæthed `FD` i halv opløsning (cyklus: dannes på 0,45 s, tørrer nedefra og op på
  0,75 s med bølget front, + kant-dug og en svag grund-dis hele tiden). Duggen er en sløret, lysnet kopi af billedet (216×384,
  blur, 'screen' med blågrå) + perle-tekstur, maskeret med `FD`. Fingerskriften (enkeltstregs-glyffer `fw` fra `stil-nye.html`)
  og hjerte/ring tegnes med destination-out, så den skarpe udsigt ses gennem stregerne. Dryp gror ned fra bogstavernes bund.
  Placér fingerskrift højt (y 500–900), så den tørrende front når den sidst. Lad ikke en dug-cyklus dække en vigtig ting udenfor
  (overhaling, bøder): ryk cyklussen, ikke tingen.
- **Kabinen** er tegnet én gang til en canvas (`mkInt`): loft med tekstur og kuppellys, solskærm, keramisk prikkekant langs
  ruden, A-stolper, instrumentbræt med hætte, ure med skalaer. Levende ovenpå: visere, midter-display (snefnug/SELE/13/V12/fart),
  bakspejl (lygter bagfra, blåt lys), højre solskærm (vipper ned), telefon (skala 1,16), klaptelefon, rat (drejer med `steer`,
  smal markering med `lineCap='butt'`), sele og ambient-lyslist (is-blå, rød ved V12, blå ved politi).
- **Tekst:** samme Anton-auto-layout som §W, men zonen er loftet: y 58–396, maks. bredde 960.
- **Sikkerhed:** våben, stoffer og terror-billeder tegnes ALDRIG. "Strapped" = selen, "nina" = et navn i duggen. Navne står kun
  som tekst. Rapperen kobles ikke med kriminalitet: politiet kører forbi i modsat retning, og kørekortet stemples "INTET".
  Generiske skilte, avis og førerbevis (ingen rigtig by, intet rigtigt medie, ingen rigtig person). Ingen bilmærker.
- **Outro og loop:** outro-kort over instrumentbrættet, ud ved 56,12 s. Så dugger ruden til igen, og titlen "S1 / BIN LADEN"
  skrives med fingeren i samme position som i frame 0 (S1 på 0,22 s, BIN LADEN på 0,45 s), så sidste frame = første frame.

## Y. Engangskameraet: én dag som fremkaldte fotos i en bunke på et strandhåndklæde (Nik & Jay, TopGunn ft. Benjamin Hav, 2026-12-18)

Kørende eksempel: `traening/nikjay/` (`nikjay.html`, `nikjay-scene.js`, `nj-fotos.js`, `PLAN.md`, Remotion "NikJay" i
`remotion/`). Brug den til glade sommer-/venskabs-sange med "vi"/"os"/"den her dag", strand, sol, bål, Sankt Hans,
solnedgang/solopgang og "i morgen", og når brugeren vil have noget nyt, der ikke er nat, gade eller papirklip.

- **Konceptet:** hele udsnittet er én dag skudt på et generisk engangskamera. Hver linje = ét fremkaldt foto, der falder ned i
  en bunke på et stribet strandhåndklæde set oppefra. De 3 forrige fotos ligger synligt under (egen tilfældig forskydning
  ±29/±19 px og drej ±4°). Det nyeste lander med **blitz** (hvid skærm 0,42–0,62 → 0 på 0,3 s), drop fra skala 1,13 med drej og
  shake, og er **overeksponeret** de første 0,5 s (hvid hinde der fader), som et foto der fremkaldes.
- **Kameraet er titlen:** i frame 0 står det stort i midten (skala 1,6) med papomslag "NIK & JAY / ARTIST × ARTIST / ÉN DAG ·
  24 BILLEDER · ISO 400". På første ord blitzer det og glider ned i hjørnet (skala 0,54). Tælleren tæller 24 → 0 pr. foto,
  filmhjulet drejer, og blitz-vinduet gløder. Hold tekst og linse adskilt (linsen øverst til højre, titlen til venstre).
- **Fotomotiverne** (`nj-fotos.js`) tegnes i kode på 800×960 (det rigtige foto i landskab 920×620) og **bages én gang** med
  film-look: blitz-fald mod kanten på natbilleder (multiply radial), varm soft-light, løftede sorte (`lighten` rgb(30,24,36)),
  lyslæk i kanten på hvert 3. foto, vignet, indbagt korn (overlay 0,2) og blur 0,7 px. Print = hvidt papir med 32 px kant og
  150 px bund (der skrives på). Datostemplet er orange 7-segment ('26 6 23) med glød, tegnet live, så det kan skifte
  ('26 6 24 på "i morgen").
- **Ét rigtigt foto** blandt de tegnede: thumbnail fra den officielle musikvideo, beskåret så logoet er væk, krediteret "ikke
  fri". Alle andre figurer er generiske silhuetter (`guy()` med poser: hug, jump, run, five, sit, hold; `backGuy()` ved bålet
  med varm kant), aldrig rigtige personer og aldrig kriminalitet.
- **Tusch:** nøgleordet skrives med sort tusch på den hvide kant (`fw`-glyffer + nye '+', '=', '&', '✓'), centreret, på
  ordtiden. På selve billedet: cirkel om solen/skiltet/skallen, hjerter, pil, stjerne, overstregning (BYEN → TRÆN ✓),
  smiley på isen, kruseduller over solbrillerne på "blind", vindstreger, og pop-klistermærker (NYE!-stjerne, sol, prikker på
  "prik"). Alle tegnes frem med `strokeProg` (0,2–0,55 s).
- **Lys gennem døgnet:** håndklædet ganges med en ambient-farve (eftermiddag → solnedgang → nat 70,78,130 → blå time →
  solopgang). Fotos og kamera får 35 % af den. Bålnat: flimrende varmt 'screen'-lys fra hjørnet (15 fps-trin).
  Top-scrim bag teksten.
- **Tekst:** nøgleord i Anton 150 px i solnedgangsfarver (orange, pink, guld, havblå, hvid); resten i **Playfair Display kursiv
  700** med original store/små bogstaver. Auto-layout som §W med blandede skrifttyper (mellemrum 0,2 em for Anton, 0,26 em for
  Playfair). Zone y 78–548.
- **Kamera:** FIN.bob på hvert andet beat (fase = første beat), shake på landing (9) og nøgleord (5), langsom push-in 2,4 %
  pr. foto, og et "enormt"-zoom (×1,5) med origo i det, der er cirklet på fotoet.
- **Outro og loop:** bunken krymper til 0,7 og glider op; tre tapede papirlapper (♥ LIKE · ⊕ FØLG · 💬 SKRIV) + en mørk pille
  "og ønsk det næste nummer". Ved 54,85 s blæser vinden fotoene væk til højre (det øverste sidst), kameraet kommer tilbage til
  midten i frame-0-størrelse, tælleren spinner tilbage til 24, og lyset er eftermiddag igen. Sidste frame = første frame
  (loop-diff 3,7 = kun korn).


## Z. Poolen: en pool set lige oppefra gennem et sommerdøgn, nøgleord som oppustelige badebogstaver (Nik & Jay, TopGunn ft. Benjamin Hav, 2026-12-18)

Kørende eksempel: `traening/nikjay-poolen/` (`poolen.html`, `poolen-scene.js`, `pool-ting.js`, `PLAN.md`, Remotion
"NikJayPoolen" i `remotion/`). Brug den til glade sommer-/fest-sange (pool, sol, "vi", leg, kærlighed) når brugeren vil have en
ny stil uden fotos, og som 2. stil til en sang, der allerede har én sommer-version (samme lyd og ordtider, helt nyt look).

- **Bunden:** (W+60)×H mosaik af 30 px fliser på lys fuge, en mørkeblå bane med T-ender, afløb, dybde-gradient (multiply) og
  støj. Den tegnes i 16 px vandrette strimler, der hver forskydes med to sinusser (`ph = t/TOTAL·TAU·20`) = lysbrydning.
  **Kaustik:** 24 periodiske Worley-frames (F2−F1, celle 21 på 270×480, punkterne kører i cirkler), lagt på med screen +
  en større kopi forskudt 12 frames. Frame-index `floor(((t/TOTAL·28)%1)·24)` = periodisk over loopet.
- **Badebogstaver** (`pool-ting.js word()`): Fredoka 700 med tyk streg (0,15·size) i hver sit farve (`'rb'` = regnbue pr.
  bogstav), derefter `puff()`: fire source-atop-pas med blur og forskudt kopi af formen = mørk rand, mørk side nede til
  venstre, hvid highlight oppe til højre og en skarp spec-glans. Plus en søm-streg. Bages én gang pr. ord som sprite med
  egen skygge. Lander på ordtiden med drop (skala 1,4 → 1 på 0,22 s), plask og en ring, og bobber let derefter.
- **Badedyr som bogstavelige billeder:** flamingo-ring, generisk cabriolet set oppefra, to figurer i baderinge med durag
  (generiske, ingen rigtige personer), badeand (lille → KÆMPE på "enormt"), hjerte, læber, solbriller, smiley-/prikket
  badebold, spillekort der vender, luftmadrasser. Alle har skygge på bunden (forskudt og blurret) og bobber periodisk
  (frekvenser rundet til hele perioder over TOTAL, så loopet passer).
- **Plask uden lyd:** hvid skum-glød 0,3 s + dråber 0,6 s + 3 ringe, der breder sig i 2,4 s. Ingen SFX, kun billede.
- **Døgnet:** ambient-multiply på vandet (dag → solnedgang 255,190,150 → nat 78,92,150 → blå time → solopgang). Solnedgangens
  spejling er **orange glitter** (190 korte glimt i en ellipse + varm glød), ikke hvide streger. Nat: fire turkise poollys
  (screen-glød fra væggene, tænder med 20 Hz-flimmer på ordet), bål i fadet med flakkende glød og spejlstribe, lanterner.
- **Vigtigt for natten:** tingene på vandet tegnes i et **eget lag** (`OBJ`) og får kun en mild udgave af ambient
  (source-atop-farve med alpha `0,12 + 0,5·(1 − lysstyrke)`), ellers bliver badedyrene grumsede om natten.
- **Tekst:** nøgleord = badebogstaver i 156 px; småord i Fredoka 600 64 px hvid med navy kant. Zone y 96–640 og en mørk
  top-scrim. Terrasse nederst med håndklæde, hvor artistnavnene står (bliver til "og ønsk det næste nummer" i outroen).
- **Outro og loop:** tre luftmadrasser (pink/turkis/orange) glider ind en ad gangen med ♥ LIKE · ⊕ FØLG · 💬 SKRIV, glider ud
  igen ved 54,85 s, og titelbogstaverne "NIK & JAY" flyder tilbage til deres frame-0-pladser. Ringene fades ud før slut.
  Loop-diff sidste → første frame = samme som to almindelige nabo-frames (kun kaustik og korn).
