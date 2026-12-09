# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- **Fylder hele skærmen** (regel fra Bagmand, 2026-12-09): scenen skal gå fra kant til kant – aldrig et lille billede i en ramme/seddel/vindue. Teksten står oven på scenen (med papir-knockout/halo), ikke i et separat felt.
- **Mange forskellige overgange + meget kamera + beat-synk** (samme dag): 3D-agtige overgange (terning, kortflip, vip), whip, zoom-through, in-world wipes (stempel, fod), aldrig samme overgang to gange i træk; zoom-puls på beats, ryst på downbeats/nøgleord.
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: Gilli, Kimbo - Bagmand · Vandmærket (Remotion, pixel-kobberstik, 20 fuldskærms-scener, 55 s). Projekt: `gilli-bagmand/`. Motor gemt som `templates/remotion-gravure/`.

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.
- **Gravure-motoren** (`templates/remotion-gravure/`): S-kanal = tone/vinkel/mønster → kobberstik pr. pixel; `lighter`/`screen rgb(k,0,0)` lysner, `multiply rgb(k,255,255)` mørkner uden at ødelægge vinkel/mønster. Guldfolie = alt der lyser; rødt = stempler/serienumre.
- **Fuld skærm fra en vignet-verden:** én `BASE`-matrix (skala 1,12) for alle scene-lag + baggrunde fyldt til (−500,−400)…(1580,2300), så beat-ryst og kamera aldrig viser kanten.
- **Overgange som funktioner af (A-billede, B-billede, p):** render begge scener i hver sin buffer i overgangsvinduet (−0,2 s/+0,22 s om scenestart, snappet til nærmeste beat). 3D (terning/kortflip/vip) = billedet tegnet i 90 lodrette (120 vandrette) strimler med perspektiv f/(f+z) – hurtigt, ingen WebGL.
- **Beat-kamera:** zoom +1,2 % pr. beat, +1,6 % og 5 px ryst pr. downbeat, +5 % / 18 px / lille rul på nøgleord; dobbelt så meget i hooket. RGB-split kun ved hit > 0,3 og ≤ 9 px, ellers bliver teksten grumset.

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Tekst oven på mørke scener forsvinder, hvis mørket ligger i O-laget (konturlaget over teksten-knockouten): tegn store mørke flader (kikkertsigte, nat) i tone-laget S, så papir-knockouten kan rydde dem.
- Effekter, der var tegnet til vinduet (negativ-tryk, sigte-maske, lyskegler til y=1720), skal udvides til hele skærmen – søg efter faste koordinater (`WIN`, 640, 1708, 1720) efter en layout-ændring.
- `--concurrency` må ikke være højere end antal kerner (4 her) – ellers fejler Remotion straks.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
