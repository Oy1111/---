# Benny Jamz, Gilli - Chicagenhagen · lyric-video (stil: Graveret Seddel)

55 s (sangtid 27,7–82,7: hook → vers 1 → hook), 1080x1920, 30 fps. Remotion + canvas-motor.

- `src/engine/` – motoren (`renderAt(ctx, t)`): `note.js` forside, `back.js` bagside, `frontfx*.js`/`backfx.js` ord-hændelser, `captions.js`, `engine.js` kamera + sekvens, `timeline.js` (genereret).
- `timing/` – ordtider (Whisper-scan + DP-alignment), `markup.txt`, `gen_timeline.py`.
- `tools/engrave.py` – foto → graveret portræt. `tools/render.mjs` + `dev.html` – hurtige stills.
- Render: `npx remotion render Chicagenhagen out/raw.mp4 --browser-executable=/opt/pw-browsers/chromium_headless_shell --gl=swangle --concurrency=4 --crf=18 --timeout=600000`
