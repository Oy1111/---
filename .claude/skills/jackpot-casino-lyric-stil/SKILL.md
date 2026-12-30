---
name: jackpot-casino-lyric-stil
description: Stil nr. 6 (brugt til "Jimilian, Fouli – Monte Carlo"). Grønt kasinofilt med art-deco-guldramme, rapperne som spillekort (konger) og præge-guldmønter, rigtige luksuslogoer i guldfolie, roulette/spillemaskine/jetoner. MÅ IKKE genbruges som den er – brug som opslag på teknikker (se lyric-video-ultimate §0).
---

# Jackpot Casino → v2 "Monaco-guld" (Remotion-projekt `monte-carlo/`)

> **ADVARSEL:** v1 med roulette, spillemaskine, jetoner, spillekort og CASINO-skilte blev AFVIST af TikTok (gambling-reglen). v2 er den gyldige version: jetoner → guldmønter/pengestakke, roulette → guldfælg på en luksusbil, spillemaskine/JACKPOT → Monaco Grand Prix-pokal + ternede målflag, spillekort → VIP-portrætkort uden kulører, CASINO-skilte → MONACO/MONTE CARLO, ALL IN-skilt → stakkene smelter til én guldmønt, "fucking" → "f*cking". Teksten nedenfor beskriver v1; byg ALDRIG de kasino-elementer igen.

**Koncept i én sætning:** hele videoen er ét spin i kasinoet i Monte Carlo – fra blokken (grå beton) op til guld-bordet, og kuglen lander på "MONTE CARLO" i omkvædet. Inspireret af singlens cover (to guldmønter med rappernes ansigter på grønt).

## Look
- **Bord:** radial filt-gradient (#0d5a3c → #063524 → #021a11) + feTurbulence-støj i overlay (0,55) + varm lampe-kegle i screen. Art-deco-ramme (dobbelt guldkant + vifte-hjørner) ligger altid ovenpå.
- **Palet:** filtgrøn, guld (#e9c46a/#a8741f, folie-gradient med lys-sweep), kasino-rød #c8102e, creme #f6ecd2. "Bunden" = grå beton (tone-blend af filtet).
- **Typografi:** Cinzel 700 (creme, småord), Cinzel 900 i guldfolie med sweep + mørk 3D-skygge (nøgleord, egen række), Playfair 700 italic i rød (ad-libs: bror, aji aji, næ-æh, ey, ha). Tekst-tavle øverst (y 205–645) med mørk gradient.
- **Rekvisitter (src/c/Props.tsx):** `Card` (rapper som konge, rank/kulør i hjørnerne, navnebånd, krone), `Coin` (guldmønt med perlekant og præget duotone-portræt, kan snurre), `Chip` (jeton med kantstriber, tilt), `Roulette` (37 felter i rigtig rækkefølge, kugle-radius styres), `Slot` (3 hjul der lander på 7-7-7, lamper, håndtag), `Bill`, `Bubble`, `Sparkles`, `LogoFoil` (rigtigt logo som CSS-maske → guld), `Cutout` (klistermærke-kant, gold-duotone 0..1).
- **Overgange:** kort-flip (rotateY), kæmpe "MC"-jeton der ruller hen over skærmen, slide, zoom-ind; hvidt glimt 0,12 s.
- **WOW:** guld-glimt (screen) + punch 5 % + shake på Monaco, vinde, Valentino, all in, overtaget, YSL, Lamborghini, Monte Carlo.

## Ord → billede (Monte Carlo)
spenderer lapper → Fouli-kortet deles ud, 1000-kr-sedler eksploderer · kender godt til det → Jimilian-kortet glider ind · fucking ligemeget → kortbunken blandes · spændt op → bunken springer op i en vifte af 4 konger · aji aji → begge udklip popper ind under lyskegler · litty → konfetti · snakker → snakkebobler stemplet UKENDT · næ-æh → "Ukendt nr." afvises · stadig bar' på / vågn' → art-deco-ur drøner 22→06, solen står op over Monacos havn (yachts) · Monaco → vajende Monaco-flag · vinde → JACKPOT 7-7-7, guldmønter med deres ansigter vælter ud · started' det hele op selv → én jeton "1" i spotlys bygger et tårn · ruller → roulette · bagateller → små 1-kr.-jetoner der snakker op til guldmønten og knipses væk · fra bunden → elevator B→MC, udklip går fra guld-duotone til farve · klubben/Valentino → rød løber, fløjlsreb, døre går op, Valentino-logo i guld, paparazzi-blitz · eh-eh-eh-ey → fire konger vendes én pr. "eh" · all in → otte jeton-stakke skubbes ind, ALL IN-skilt · overtaget → kroner falder på kongerne, guldstråler · YSL → monogram i guldfolie + indkøbsposer · Salvatore Ferragamo → signaturen skrives på et skolåg · Milano → tricolore-wipe, Duomo-silhuet, boardingkort MXP→MCM · Lamborghini → skjoldet · Murciélago → flagermus-sværm + gul kilebil · vin → to glas skåler foran kasinoets facade · Monte Carlo → roulette-kuglen lander, de to mønter fra coveret lander, outro.

## Teknik-noter
- Logo-maske: `WebkitMaskImage: url(logo.svg)` + `maskSize: contain` på en div med folie-gradient. Kræver transparent SVG (fjern hvid rect).
- Spillemaskine-hjul lander på symbol 0: `land = ceil(spin/6)*6`, ease 0,15 s.
- Vajende flag: 30 lodrette strimler af samme billede med sin-forskydning i y og lysstyrke.

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
