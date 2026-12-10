# remotion-lys – motor til lys-baserede stile (lang lukketid, neon, lyspen)

Første gang brugt til **Mas - Småting** (stil: LANG LUKKETID). Genbrug MOTOREN, opfind altid en ny stil ovenpå.

Kopiér `src/lib.ts`, `src/engine/*`, `src/fonts.ts`, `stills.mjs`, `postfx.sh`, `remotion.config.ts` ind i et nyt
`npx create-video@latest --yes --blank --no-tailwind <navn>`-projekt (+ `@remotion/bundler @remotion/renderer @remotion/fonts`).

| Fil | Indhold |
|---|---|
| `lib.ts` | easing, `pulse/on`, `rng(seed)`, `mix(hexA,hexB,t)`, `poly/curve`, **`proj(cam)`** (3D→2D med yaw/pitch/roll), **`ribbon(fn,u0,u1,w)`** (perspektiv-bånd langs en kurve), palet `C` |
| `engine/Light.tsx` | `LightDefs` (glow/dof-filtre, gradienter), **`Trail`** (3-lags lysstribe i screen-blend, `dash` = stiplet, `head` = lysende spids), `Halo` (`core` kun for små lys/sol – store halos uden hvid kerne, ellers grå skive), `Bokeh`, `Glint`, `Moon`, **`StarTrails`**, `Sparks` (stålulds-gnister), `Haze`, `Dust` |
| `engine/City.tsx` | `Sky`, **`Street3D`** (facader, vinduer, butiksruder, lygter, våde refleksioner, bil-striber pr. vognbane, `gap` = sidegade) |
| `engine/Figure.tsx` | parametrisk silhuet (puffer, kasket, baggy bukser, sneakers) med rim light, `POSES`, `walkPose`, `ghost` (multipel eksponering), `kid` (barn) |
| `engine/Hud.tsx` | søger-HUD (BULB-timer pr. skud, f/8 · ISO, skudnummer, eksponeringsskala) + `Iris` (7 blade) |
| `engine/Lyrics.tsx` | ord-for-ord; `key/red/gold` skrives af en **lyspen** (clip-reveal venstre→højre + gnist + understregning) |
| `engine/Post.tsx` | vignet, feTurbulence-korn, flash, dip |
| `engine/Scene.tsx` | `Frame` (svg + defs), `Cam` (zoom/x/y/rot om ABSOLUT centrum), **`handheld(t, amt, cx, cy)` returnerer ABSOLUTTE koordinater** |
| `stills.mjs` | `node stills.mjs mappe t1 t2 …` (én bundle, JPG'er, `SCALE`/`COMP` env) |
| `postfx.sh` | bloom/halation, rgbashift, grade, flimmer, korn, vignet (crf 21) |

Fælder fra første brug:
- `handheld` skal give absolutte koordinater (ikke offsets), ellers glider hele scenen ud af billedet.
- Lys-striber tæt på kameraet bliver kæmpe flader: begræns bredden (`Math.min(16, 0.13·f/dz)`) og start striber ≥1,5 enheder foran kameraet.
- Store `Halo`'er med hvid kerne giver grå skiver; sæt `core` kun på små lys.
- Et ben/en sko set oppefra ligner en klat – vis handlinger (træde på pedal, hoppe ind) i PROFIL.
