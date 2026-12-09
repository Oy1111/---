# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version.
- Sender ofte hele sangteksten (hook + 2 vers + outro) men vil have ét klip: vælg selv det stærkeste sammenhængende udsnit (typisk hook + vers 1) og sig hvilket.
- Kombinerer gerne skills ("brug lyric-video-cinematic og lyric-video-ultimate" + `/remotion:remotion-create`): byg i Remotion med ultimate-reglerne og cinematic-håndværket.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: Benny Jamz, Noah Carter - Outside · Oliemaleriet / Impasto-hjørnet (Remotion + canvas-penselstrøgsmotor, 21 scener, 59 s; bedt om 55 s). Projekt: `outside-benny-jamz/`.

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)` / `wt(linje, ord)`) – aldrig "n-te forekomst". Normalisér opslagsordet (apostrof, komma) på begge sider.
- **Malet look:** `templates/remotion-oliemaleri/` (glat base → penselstrøg der følger kanterne, koger hver 3. frame, impasto-relief; skarpt `top`-lag til regn/glød; penselstrøgs-wipes). ~0,8 s/frame/tråd.
- **Lydhale:** når outroen ville ramme næste afsnits vokal → `scripts/hale_instrumental.py` (original mix til sidste ord, crossfade til instrumental-stem, fade ud). Brug `song_cut.wav` i Remotion uden `trimBefore`.
- **Ord-hændelser der virker:** én konkret ting pr. nøgleord på præcis ordtiden (kagestykket glider ud på "kagen", glasur hældes på "glasur", pærer tænder på "ansigt", "2"-flag popper på "to", startlys bliver røde på "ræs", en løber stikker af på "tyvestart").
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- Whisper (dansk) hører engelske ord i en dansk sang forkert ("Outside" → "Altså") og hallucinerer i hooks → find linjestarter fra vokal-fraser (energi i `vocals.wav`) og lås dem manuelt; brug Whisper kun til at verificere.
- 3D-props placeret for langt ude i siden havner uden for 9:16-billedet (startlys, gadeur). Tjek `pj.pt()`-x mellem 80 og 1000, før du bygger detaljer på dem.
- Lemmer som tynde streger ligner tændstikmænd. Silhuet-figurer i action: lemmer ≥ 1/6 af længden i bredde, puffer-krop ≥ 70 % af skulderbredden, hætte og hvide sneaker-såler.
- Emoji (♥ ✓ 💬) og "×" findes ikke i headless Chrome/Anton → SVG-ikoner og "&".
- To fly/objekter, der krydser samme himmelstykke samtidig, ser ud som en fejl: læg dem i hver sin tid eller højde.
