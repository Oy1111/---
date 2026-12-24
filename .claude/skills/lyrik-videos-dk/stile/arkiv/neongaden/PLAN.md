# winwin · NEONGADEN (Noah Carter) – plan

**Idé (helt ny, ikke fra kataloget):** hele sangen foregår på én lang, våd Nørrebro-gade om natten. Kameraet står stille ved en
facade pr. 2 linjer og glider (whip-pan med bevægelses-slør) videre til næste ~0,2 s før første ord. Hver linje **tænder et
neonskilt, der viser ordet bogstaveligt**. Teksten øverst er selv neon: hele blokken står som slukkede glasrør og tænder ord for ord
med flimmer. Nøgleord har egen farve, småord er små og lyserøde.

- 54,0 s = 1620 frames = 144 beats (36 takter) ved 160,003 BPM. Samme lyd, udsnit og ordtider som `traening/winwin/`.
- **Loop:** gaden er cirkulær (18 facader × 1080 px). Efter outroen glider kameraet fra markisen videre til facade 18 = facade 0,
  der tegnes med tiden t − 54 s, så alt er slukket præcis som i frame 0. Bob-amplitude 0 i start og slut, zoom 1,0 begge steder,
  regn og vandkrusninger er periodiske over 54 s.
- **Lys:** slukket rør = mørkt glas med højlys; tændt rør = farvet kant + hvidglødende kerne + bloom (kvart opløsning, blur 2/9/30 px,
  'lighter'), som også lyser murstenene op. Den våde gade spejler de nederste 740 px (vendt, krusninger i 36 striber).
- **Finish:** regn i to parallakse-lag + plask-ringe, korn, vignet, RAPFRADK midt i billedet. **Ingen SFX.**

| facade | tid | linjer | skilt / handling |
|---|---|---|---|
| 0 | 0–3,05 | Fra jeg åbner min' øjn' … win-win | øje-plakat (thumbnail); neon-øjet tegnes nedre låg på "åbner", øvre låg + vipper på "øjn'"; ÅBEN tænder; vælger LET · SVÆR · **WIN-WIN** |
| 1 | 3,05–6,05 | tilbage i seng / Tak til Gud, okay | prikker hopper ind i pink neon-seng + Zz; gul skrift-"Tak" + glorie med stråler; grøn OK ✓ |
| 2 | 6,05–9,05 | Hvor' vi henne? / Bølgelængde, tjek kompasset | to "?"; cyan bølge tænder fra venstre; kompasnålen snurrer og låser på "kompasset" |
| 3 | 9,05–12,05 | Indadvendt min frekvens / én af shabsne | radio med FM 104.2 og frekvens-buer på beatet; fire hoveder tænder, det 4. sputter ud + rødt X |
| 4 | 12,05–15,05 | Hallo, vent / Ryk dig … pas' ind | fodgængerlys: grøn mand på "hallo", rød på "vent"; pink firkant rykker mod et rundt hul og passer ikke (X) |
| 5 | 15,05–18,05 | Recidiv, resident / sandkassen | ↻-pil der løber rundt; RESIDENT-hus + dørtelefon-lys; spand, skovl, sandslot |
| 6 | 18,05–21,05 | B.O, ah / forrest i klassen | kæmpe B.O (rød → blå), AH-AH; podie med tre figurer, "1" og stjerne |
| 7 | 21,05–24,05 | spændt som en student / hatten passer | studenterhue tænder, lander på hovedet, ✓ PASSER |
| 8 | 24,05–27,05 | Orale, orale / mexicaner | ¡Órale! i neon-skrift (pink → orange) med gnister; flyrute DK → MX + kortnål (ingen stereotyper) |
| 9 | 27,05–30,05 | træt, træt / gaber | batteri 4 → 2 → 1 (blinker rødt), måne + Zzz; mund-plakat (thumbnail) i neonlæber, der gaber op |
| 10 | 30,05–33,05 | Noahs ark, fucking art / dansker | neon-ark på bølger, guldramme på "art", folk med "?" og Dannebrog, der vajer |
| 11 | 33,05–36,05 | handsker / gjort, pas' mig | BOKS + hængende boksehandsker; jab ×3 med POW-stjerne |
| 12 | 36,05–39,05 | Ung 22-00'er / fra gulv op | 2200 · KØBENHAVN N; figuren lyser op fra fødderne til toppen ord for ord |
| 13 | 39,05–42,05 | Skyndt' mig ud af døren … yeah | stort grønt nødudgangsskilt (løberen løber på beatet), døren lyser op, festen tænder, YEAH! |
| 14 | 42,05–45,05 | dage hvor vi ikk' tjent' penge | kalenderen bladrer; KR-mønten sputter ud på "penge"; 0 KR; tom tegnebog med en møl |
| 15 | 45,05–48,05 | sov længe / instinkt kick ind | vækkeur 12:47 → 14:32 + Zzz; lyn + blitz på "kick"; grøn ON-knap |
| 16 | 48,05–51,05 | Fra jeg åbner min' øjn' … win-win | øjet igen: lukket → halvt → helt åbent; WIN-WIN med løbende pærer; ÅBEN |
| 17 | 51,05–53,36 | tilbage i seng / Tak til Gud | biograf-markise NOAH CARTER · WINWIN (>2 s), outro: ♥ LIKE · ⊕ FØLG · 💬 SKRIV + "og ønsk det næste nummer" (tegnede ikoner); slukker 53,29; pan til facade 0 |

Filer: `neon.html` (indpakning), `neon-scene.js` (hele scenen), `winwin-tekst.js` (ordtider), `assets/` (thumbnail-strimler + kreditering),
`fonts/` (OFL), `remotion/` (Remotion Studio: `npm install && npm run dev`, komposition "WinwinNeon").
