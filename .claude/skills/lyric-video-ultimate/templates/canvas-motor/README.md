# canvas-motor (Remotion + canvas)

Første gang brugt til *Benny Jamz, Gilli - Chicagenhagen* (stil: Graveret Seddel). Genbrug MOTOREN, opfind altid en ny stil ovenpå.

## Opsæt
1. `npx create-video@latest --yes --blank --no-tailwind <projekt>` og `npm i`.
2. Kopiér `src/` (Composition.tsx, Root.tsx, index.ts, engine/) og `dev.html` ind; kopiér `scripts/render.mjs` og `scripts/sheet.py` til `tools/`.
3. Sang i `public/song.mp3`, fonte i `public/fonts/`, billeder i `public/img/`.
4. Ordtider → `timing/words.json` (`[[ord, sangtid, linje], …]`) + `timing/markup.txt` (én linje pr. tekstlinje: `*nøgle*`, `_lille_`, `~mikro~`) → `python3 timing/gen_timeline.py` skriver `src/engine/timeline.js`.

## Arbejdsgang
- Stills (ingen server nødvendig): `node tools/render.mjs stills dev.html stills/x 1.2 3.4 --scale 0.5` og `python3 tools/sheet.py stills/x ark.jpg 6`.
- Remotion-still: `npx remotion still Main out/s.png --frame=300 --browser-executable=/opt/pw-browsers/chromium_headless_shell --gl=swangle`
- Render med lyd: `npx remotion render Main out/raw.mp4 --browser-executable=/opt/pw-browsers/chromium_headless_shell --gl=swangle --concurrency=4 --crf=18 --timeout=600000`
  (timeout op, fordi init() bygger store canvas i hver fane; `continueRender` sker først efter første tegnede billede.)

## lib.js (værktøjer)
- `hatch(ctx, clipFn, {angle, spacing, weight(x,y), color, bbox, step, wave})`: variabel-bredde skravering (stålstik). Tonen styres af `weight` 0..1.
- `rosette(ctx, cx, cy, {R, r, d, copies, color, lw, rot, scaleY})`: guilloche-rosetter (hypotrokoider). `guillocheBand`, `guillocheOval`.
- `foilFill(ctx, w, h, fase, {gold})`: holografisk/guld folie over alt, der er tegnet på et offscreen-canvas (source-in + diffraktionslinjer + sweep).
- `paperTexture`, `rng(seed)`, `noise1`, `ease/easeOut/easeIn/easeOutBack/smooth`, `spaced`, `textOnArc`.

## captions.js
Ord-for-ord (bruger fontene Cinzel, Playfair Display italic og Space Mono – indlæs dem i assets.js eller skift FONT øverst): pop + fade på ordtid, usungne ord svagt (ghost 0,2), nøgleord i folie med prægning, småord i italic rød, mikroord i mono. Blød radial glød bag tekstblokken (`backing`, `mode: "uv"` giver mørk glød).
