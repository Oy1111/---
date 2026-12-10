# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- **Ingen SFX** i lyric-videoerne: kun sangen (bad om at fjerne dem 2026-12-10, Kærlighed v2 → v3). Gælder også selv om lyrik-videos-dk §1.5 nævner SFX.
- Når brugeren nævner **lyrik-videos-dk**, er det master-skillet for alle danske lyric-videoer: dets finish (§4), anti-slop-tjekliste (§5) og levering (crf 25) skal med, også når stilen opfindes med lyric-video-ultimate.
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: Gilli, Atypisk, Kesi - Kærlighed · Kirkevinduet (Remotion, glasmosaik, én verden + kamera-rejse, 55 s). Projekt: `gilli-kaerlighed/` (repo `oy1111/---`). v2 = samme video med lyrik-videos-dk-finish (bob/weave/drift, drop-shake, ord-slam, exit, støv, løftet sort, SFX, KESI-skilt).

## Det virker (genbrug)
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.
- **Lab-komposition** (ét felt centreret, props `{panel, t0, z}`) til at bygge og tjekke scener enkeltvis; hele videoens kontaktark (36 stills) tager kun ~30 s med `stills.mjs` fra én bundle.
- **Vers med tæt rap:** automatisk DP-alignment presser verset sammen. Lås linjestarter fra 0,8 s-scannet, afkod 1,8 s-vinduer pr. linje, og ret ordene med `scripts/ord/strip.py` (hvæs/stemme-strimler).
- **Udsnit til en ønsket længde:** vælg et udsnit, der slutter lige før hooket gentages, og lad det næste hook spille under outroen → videoen looper tilbage til starten.
- **Postfx på stills først:** `scripts/postfx-glas.sh still.png - ud.png` viser look'et på 3 stills, før hele videoen kodes.

## Fælder (er sket – undgå)
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
- **Lang Remotion-render med tung SVG (mange mønstre/felter) dør med "Page crashed"** (Chrome-fanen OOM ~3 GB efter ~1200 frames). Render i bidder på ~420 frames med frisk browser pr. bid og `ffmpeg -f concat -c copy` (se `gilli-kaerlighed/post/render-chunks.sh`). Bidder er også hurtigere end én lang render.
- Ordopslag med normaliseret ord: `wt(linje, "speed")`, ikke `"speed'"` (apostrof/tegnsætning strippes) – ellers kaster opslaget.
- Farve-`mix` mellem komplementærfarver (blå→amber) bliver gråt midtvejs → krydsfade lag i stedet.
- Tekstur-billede strakt over store felter ligner tåge → mønster i fast verdensskala.
- **Et skill brugeren nævner, men som ikke er indlæst, kan ligge på en anden gren.** "lyrik-videos-dk" og "stil-overgange" lå kun på `claude/cool-allen-vh9yns` (`.claude/skills/`). Søg ALTID i alle remote-grene før du siger, at det ikke findes: `for b in $(git branch -r); do git ls-tree -r --name-only $b | grep -i <navn>; done`. Kopiér til `~/.claude/skills/<navn>` (bliver indlæst med det samme) og til `.claude/skills/` på arbejdsgrenen.
