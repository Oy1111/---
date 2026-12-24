# King Von, Lil Durk - From The Hood (55,5 s, 1080×1920, 24 fps, looper)

Stil: **Gips & Guld** (se `../SKILL.md`). Udsnit: sangen 1:36–2:31. Kun sangen som lyd. Version 2 (2026-12-23): engelsk outro, vandmærket MUSICFRAMES og et sømløst loop.

## Sådan bygges den igen
1. Python med `bpy`, `opencv-python-headless`, `pillow`, `OpenEXR`, `numpy` (et andet miljø: `PY=/sti/til/python`).
2. **`./opsaet.sh ARBEJDSMAPPE`** kopierer koden, henter Blender Studios Human Base Meshes (CC0) og bygger de 14 figurer på ca. 3 minutter. Prøvet forfra 2026-12-24 (figurer og 8 stills).
3. Sangen ligger ikke i repoet. Lav også et instrumentalspor fra 80,0 s og frem (fx med spleeter), så klippets start og slutning bliver rene.
4. Nye eller ændrede figurer: tilføj dem i `SPEC` i `figs.py`, og kør `./buildall.sh NAVN NAVN`.
5. Nøgleord: `python kw.py HOOD:dark KING:gold …` (listen står i `pages.py`: K-ord + tone).
6. Lige frames: `rend.py block 0 868 2 fr/block`, `rend.py stage 868 1154 2 fr/stage`, `rend.py final 1154 1321 2 fr/final` (del gerne i to processer med trin 4).
7. Kamera: `cams.py block 0 870 fr/cam_block.npz` (samme for stage 866–1156 og final 1152–1322).
8. Ulige frames: `warp.py block 0 868` osv., derefter `vaelg.py`, som skriver `plan.json` med de frames, der skal renderes rigtigt.
9. Loopet: `loop.py final 1307 1326 fr/loopA`, `loop.py start 1322 1332 fr/loopB` og derefter `loopmix.py`. Kameraet dykker fra byen ind i øjet, tårerne løber baglæns, og billede 1331 går over i billede 0.
10. `python lyd.py sang.mp3 instrumental.wav` og `./final.sh ud.mp4`. Lyden er 55,5 s = 148 slag ved 160 bpm og slutter med musikken lige før klippets start. `final.sh` lægger lyden på med `loopmux.py` og måler loopet med `looptjek.py`.
11. `python synk.py vokal.wav` viser, hvor langt hvert nøgleord ligger fra anslaget i vokalen.
12. Sidste kontrol: `python blink.py` (mellembilleder, der hopper), `python frisk.py` + `SPRING=1 python comp.py video cl 0 1332` (kun ændrede billeder laves om) og `python ordtjek.py ud.mp4` (nøgleord i den færdige fil).

Færdig film og lyd ligger på grenen `claude/gracious-babbage-r0its7` i `videoer/king-von-from-the-hood/`: `git fetch origin claude/gracious-babbage-r0its7 && git show "origin/claude/gracious-babbage-r0its7:videoer/king-von-from-the-hood/FIL" > FIL`.

## Filer
| Fil | Indhold |
|---|---|
| `words.py` | ordtider (videosekunder), beatgrid, drop |
| `pages.py` | tekstsider: rækker, størrelser, toner, delt sort/hvid tekst |
| `kit.py`, `core.py` | mesh-værktøjer, materialer, kamera, partikler (aske, røg, splinter, guldstøv), bevægelse på toere |
| `heads.py`, `people.py`, `dress.py`, `figs.py` | ansigter, kroppe, stofsimulering, figurbibliotek |
| `block.py`, `film.py` | kvarteret og scenerne 0–36 s |
| `stage.py`, `finale.py` | den mørke scene 36–48 s og slutningen |
| `kw.py` | 3D-nøgleord i gips, der samles og splintres |
| `rend.py`, `rendl.py` | render af faste skridt og af udvalgte frames |
| `warp.py`, `cams.py`, `vaelg.py` | mellemframes fra dybde + kamera |
| `loop.py`, `loopmix.py`, `lyd.py`, `loopmux.py`, `looptjek.py`, `tempo.py` | sømløst loop i billede og lyd, og kontrol af det |
| `hals.py` | eksempel på at rette en 3D-fejl i færdige frames ud fra deres dybde |
| `blink.py`, `ordtjek.py`, `synk.py`, `frisk.py` | kontrol af mellembilleder, ordtider og hvilke billeder der skal laves om |
| `comp.py`, `outro.py`, `final.sh` | tekst, filmfinish, outro (`SPROG` = `en` eller `da`), vandmærke (`NAVN`) og kodning |

## Krediter
Kropsmodeller: Human Base Meshes, Blender Studio (CC0). Fonte: Anton og Playball (SIL OFL). Figurerne er egne, opdigtede karakterer.
