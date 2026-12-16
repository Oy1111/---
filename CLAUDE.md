# Lyrik-videoer i dette repo

- Svar altid på dansk.
- **Brug altid skillet `lyrik-videos-dk`** (i `skills/lyrik-videos-dk/` og `.claude/skills/lyrik-videos-dk/`), når opgaven er en lyric-video, lyric-edit, TikTok-/Reels-edit, fan-edit eller musikvideo-agtig edit af en sang. Det gælder også, når brugeren ikke nævner skillet og kun sender en sang, en tekst, et cover, et rapper-navn, et musikvideo-link eller en referencevideo. Læs dens `SKILL.md` først.
- Skillet bruger **nogle gange rigtige fotos fra nettet**, også af rapperen. Prioritet: brugerens egne → CC (Openverse/Wikimedia) → officielle kilder (presseside, Wikipedia, YouTube-thumbnail fra den officielle musikvideo). Alt krediteres i `assets/KREDITERING.md`, og ikke-frie billeder skrives som "ikke fri: kun til brugerens egen fan-edit".
- Elefanthue over rapperens ansigt (N31), musikvideo-klip bag muren (N32) og Remotion Studio: se `skills/lyrik-videos-dk/references/rapper-og-musikvideo.md`.
- Remotion-projekter (fx `traening/stil-kit-3/remotion/`): `npm install && npm run dev` åbner Remotion Studio.
- Aldrig: watermarks, handles eller TikTok-logo fra referencerne; tegnede våben eller stoffer; 1:1-kopier af pengesedler.
- **Altid brugerens eget vandmærke `RAPFRADK`** på hver video: lille, gennemsigtigt og midt i billedet (`FIN.watermark(M,W*SC,H*SC,'RAPFRADK')` lige før grain). Det er brugerens eget navn, ikke et watermark fra referencerne.
