# Hukommelse (læs FØRST, opdatér ALTID til sidst)

Skillets langtidshukommelse om brugeren og om, hvad der virker. Læs hele filen før hver kørsel. Efter hver video tilføjes nye punkter, og forældede punkter rettes eller slettes (filen skal forblive kort og sand).

## Brugeren
- Svar altid på dansk, kort og konkret.
- Vil have, at du bare kører hele vejen (storyboard → scener → render → levering) uden at spørge om godkendelse undervejs.
- Skriver ofte via diktering/hurtigt: "Continental", "Co", "Continue" = **fortsæt**. Afbryder du en lang kommando, så tjek om den stadig kører, før du starter den igen.
- Vil have, at hukommelsen opdateres og skillet bliver bedre efter HVER video (regel fra 2026-12-09).
- Sender mp3 + YouTube-link + tekst + længde i én besked. Hedder kanalen på linket "… - Topic", er det selve sangen og ikke en stilreference.
- **Vandmærket er MUSICFRAMES** (brugerens eget, fra 2026-12-23). Det skal være i ALLE videoer: lille og læseligt på samme plads hele vejen (y≈1475, under midten og over TikToks billedtekst) og som stort guldord i outroens FOLLOW-række.
- **Videoen skal ALTID loope** i både billede og lyd ("AND REMEMBER MAKING IT LOOP", 2026-12-23). Planlæg det fra storyboardet: hvordan bliver sidste billede til det første? Kør `scripts/loop/looptjek.py` på den færdige fil.
- **Outroen skal være på engelsk, når sangen er engelsk:** LIKE "if it hit different" · FOLLOW MUSICFRAMES "for more" · COMMENT "what you think and request the next song". Ved danske sange: samme rækker på dansk, medmindre brugeren siger andet.
- Vil kun have sangen som lyd (ingen SFX), rigtige figurer med ansigter frem for silhuetter, og én sammenhængende verden frem for hårde sceneskift.
- Beder om en længde (fx "55 sec"). Kan sangteksten ikke rummes + outro, så sig tydeligt hvorfor videoen bliver længere, og tilbyd en præcis-længde-version.

## Lavede videoer (kort, detaljer i stil-register.md)
- 2026-12: D1ma - Vågn op · Papirteatret (Remotion, papirklip, 13 scener, 58,6 s). Projekt: `projects/d1ma-vaagn-op/`.
- 2026-12: King Von, Lil Durk - From The Hood · Gips & Guld (ægte 3D i Blender/Cycles, v2: 55,5 s med loop, vandmærke og engelsk outro, sangen 1:36–2:31). Projekt: `videoer/king-von-from-the-hood/`, stil-skill: `gips-og-guld-lyric-stil`.

## Det virker (genbrug)
- **Ægte 3D uden GPU:** `bpy` + Cycles på 4 kerner klarer 720×1280 ved 5 samples med OIDN på ca. 12 s pr. frame i alt (tre renders samtidig). 55 s video tog ca. 3,5 times render. Hele pipelinen (figurer med stof, aske, røg, 3D-nøgleord, kamera, finish) ligger i `gips-og-guld-lyric-stil/template/`.
- **Render kun hver anden frame:** resten beregnes præcist fra dybde + kamera (`warp.py`, ca. 1 s pr. frame). Figurerne står på toere og kameraet på enere, så det ligner stop-motion. Kun piskesmæld og hårde hændelser renderes rigtigt (`vaelg.py`).
- **Sømløst loop** (målt på King Von v2: springet sidste→første er lige så lille som mellem to almindelige naboer):
  1. Mål tempoet med `scripts/loop/tempo.py`. Beat-trackeren sagde 161,0 bpm, men sangen er præcis 160,00, og det er nok til, at loopet kommer skævt.
  2. Vælg en længde, der er et helt antal takter (55,5 s = 148 slag), så lilletrommen fortsætter i takt.
  3. Slut lyden med det stykke musik, der ligger lige FØR klippets start i sangen (skift på et trommeslag). Så er overgangen en ægte del af sangen.
  4. Lad kameraet rejse tilbage til billede 0 på ca. 1 s, med samme lys, blænde og kamera-uro som i starten, og brems ned, så farten passer. Ting, der er sket (tårer, revner), spoles baglæns i dykket.
  5. `scripts/loop/loopmux.py` lægger lyden på uden AAC-hul. `looptjek.py` måler resultatet.
- **Vandmærke på både lys og mørk bund:** creme på mørkt og blæk på lyst, valgt pixel for pixel ud fra sløret lysstyrke, 66 % synligt, blød skygge og tynde billedramme-hjørner (`maerke()` i `gips-og-guld-lyric-stil/template/outro.py`). Det må ikke tone ind i billede 0, for så ses loopet.
- **Læg teksten på stills, før der renderes** (`STILL=1 comp.py stills …`). Så opdages det i tide, når et ord dækker et ansigt.
- **Planlæg et tomt tekstfelt i hver indstilling** (y 0,08–0,30), og flyt kameraet i stedet for teksten.
- **Lys-dramaturgi:** lad lyset skifte præcis på downbeats (mørklægning, vinduer der tænder, spot). Det giver flere "wow" end nye scener.
- **Remotion + SVG papirklip:** `templates/remotion-papir/` (paper.tsx med `rough()`, `Layer` parallax, skygge-filtre, `captions.tsx` med markup `*nøgle*` `!rød!` `_italic_`, `Main.tsx` med revet papir-wipe, `stills.mjs` til hurtige stills fra én bundle).
- **Ordtider:** `scripts/ord/` (sherpa-onnx Whisper turbo; scan i 0,8 s-vinduer med 0,1 s step → monoton DP-alignment → verificér nøgleord i [t−0,03, t+0,7]). Scriptene har projektstier – tilpas.
- Slå ord op pr. linje (`atL(ord, linje)`) – aldrig "n-te forekomst".
- Kontaktark af ALLE scener (2–3 stills pr. scene) før endelig render fanger de fleste fejl.
- **Automatisk blink-kontrol:** sammenlign hver frame med gennemsnittet af dens to naboer, og se kun på de 20 værste (`blink.py` i `gips-og-guld-lyric-stil/template/`). Den fandt på 15 sekunder de fejl, som kontaktarkene ikke viste.

## Fælder (er sket – undgå)
- Bevægelse på toere + motion blur giver halvgennemsigtige figurer, hvis springet ligger inde i lukkertiden: læg nøglen en halv frame før.
- Guld-script oven på guldrevner forsvinder: skift småordene til creme, og mørkn bunden bag teksten.
- Pytter og blanke flader spejler studielyset som hvide krimskrams under teksten: gør fladen mat dér, hvor teksten står.
- Baggrundsjob, som værktøjet selv holder øje med, dør, hvis de pauses (SIGSTOP). Start lange renders løsrevet, og vent på en `.done`-fil.
- **Nærbilleder skal ses i 1:1, FØR den lange render starter.** Kontaktarket skjulte en takket halskant, et ansigt ude af fokus og sting ved siden af munden, så 45 billeder måtte renderes om. Tjek hals, mund, hænder og øjne, og sammenlign kameraets fokusafstand med dybden dér, hvor ansigtet er.
- Skriver brugeren "hvornår er den færdig?", så giv et klokkeslæt i dansk tid (serveren går i UTC), og ret det selv, hvis det skrider. Send et smugkig, så snart et sammenhængende stykke er klar.
- **Sæt 30 minutter af til sidste kontrol, når du giver et klokkeslæt.** King Von-videoen blev lovet til kl. 3.15 og kom 3.36, fordi kontrollen fandt knækkede gitterstænger i mellembillederne, takkede kanter lige før droppet og en hvid stribe i sidste sekund.
- **Et filter, der fjerner støv, fjerner også tynde ting** (stænger, ledninger, tråde). Fjern kun små, løse pletter, og se altid på en scene med gitter eller ledninger bagefter.
- Test altid med friske stills. Gamle stills i samme mappe fik mig næsten til at rette et kamera, der allerede var rettet.
- **AAC giver et klik ved loopet:** pakkerne fyldes op med stilhed i kanterne (her 19 ms). Brug `loopmux.py` i stedet for en almindelig `-c:a aac`.
- Lange engelske rækker rammer let det lyse fortov eller kanten. Mål rækkens bredde, og hold hele linjen på den mørke flade.
- Whisper-scan afkortes uden `max_tokens_per_second=25`.
- Overlappende dialog (skits/intro) høres kun delvist → sæt rækkefølge og tider manuelt.
- Italic-markup over flere ord (`_a b_`) bryder parseren – ét ord ad gangen.
- `stills.mjs ... | tail` skjuler crashes: et opslag der kaster (fx `at("op", 999)`) gav exit 0 og manglende stills. Tjek altid antal filer / læs fejlen.
- Octen-billedsøgning kan give 403 og Wikimedia rate-limit → WebSearch + og:image fra Viberate/YouTube-thumbnails.
- Brand-logoer på kunstnerens tøj tegnes ikke (kun form/farver).
- Hurtige reveals (<0,5 s) ses ikke – gør store "wow"-overgange ≥0,9 s.
- Figurer i forgrunden bliver for små/afskårne, når kameraet zoomer; placér hovedfiguren i y≈1300–1650 og s≥1,0.
