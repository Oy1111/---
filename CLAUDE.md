# Lyrik-videoer i dette repo

- Svar altid på dansk.
- **Brug altid skillet `lyrik-videos-dk`** (i `skills/lyrik-videos-dk/` og `.claude/skills/lyrik-videos-dk/`), når opgaven er en lyric-video, lyric-edit, TikTok-/Reels-edit, fan-edit eller musikvideo-agtig edit af en sang. Det gælder også, når brugeren ikke nævner skillet og kun sender en sang, en tekst, et cover, et rapper-navn, et musikvideo-link eller en referencevideo. Læs dens `SKILL.md` først.
- Skillet bruger **nogle gange rigtige fotos fra nettet**, også af rapperen. Prioritet: brugerens egne → CC (Openverse/Wikimedia) → officielle kilder (presseside, Wikipedia, YouTube-thumbnail fra den officielle musikvideo). Alt krediteres i `assets/KREDITERING.md`, og ikke-frie billeder skrives som "ikke fri: kun til brugerens egen fan-edit".
- Elefanthue over rapperens ansigt (N31), musikvideo-klip bag muren (N32) og Remotion Studio: se `skills/lyrik-videos-dk/references/rapper-og-musikvideo.md`.
- Remotion-projekter (fx `traening/stil-kit-3/remotion/`): `npm install && npm run dev` åbner Remotion Studio.
- Aldrig: watermarks, handles eller TikTok-logo fra referencerne; tegnede våben eller stoffer; 1:1-kopier af pengesedler.
- **ALDRIG SFX / lydeffekter** (brugerens regel): lydsporet er KUN brugerens sang (udsnit, krydsfade, limiter). Ingen whoosh, pop, thud, klik, riser, plask osv., heller ikke svagt. Det gælder også, når et skill (motion-reel, `beat6.py`, gamle `*_sfx.py`) foreslår SFX.
- **Videoen skal ALTID loope** sømløst (brugerens regel):
  - Længden er et helt antal takter (4 beats) tæt på den ønskede længde, rundet til hele frames. Sommer: 96 beats ved 105 BPM = 1646 frames.
  - Lyden klippes på beat-gitteret med kun ~12 ms mikro-fade, ingen fade til stilhed.
  - Sidste frame = første frame: titel og outro går ud, og åbningsbilledet vender tilbage (fx som papir-wipe). Kamera-zoom slutter på samme værdi som i frame 0.
- **Altid brugerens eget vandmærke `RAPFRADK`** på hver video: lille, gennemsigtigt og midt i billedet (`FIN.watermark(M,W*SC,H*SC,'RAPFRADK')` lige før grain). Det er brugerens eget navn, ikke et watermark fra referencerne.
