# Ukendt Kunstner – Langt væk (Neonlys-film)

54,5 s = 68 slag, 1080×1920, 30 fps, sømløst loop. Opskrift: §AK i `lyrik-videos-dk/references/scene-opskrifter.md`.

**Start med `./opsaet.sh`** (ca. et minut). Den bygger hele arbejdsmappen (`ARBEJDE`, ellers `arbejde/`): figurerne fra skillet `3d-lyric-stil/figurer/`, flammer og portrætter fra `faerdig/`, modeller, teksturer og himmel fra Poly Haven, skilte og plakater, og kameraet. Prøvet forfra i en ren mappe 2026-12-24.

Rækkefølge, alt sammen i `arbejde/w/`:
1. Prøvebilleder: `RES=.5 SPP=6 bash st.sh proeve 3 12 30 45`, og `python3 dsheet.py proeve 0 1635 1 ark.png 4` lægger dem på et ark.
2. `final.sh` → alle EXR-billeder (`ren/`, loop-sømmen i `pre/`), 1-2 timer.
3. Nye figurer: `figurer/mk.py`. Nye portrætter: `foto.py` og `portraet.py`. Nye flammer: `flammer/sim.py` og `ramp.py`.
4. `3d/titel.py` → `titel.json` (hvor neonskiltet står på skærmen).
5. `3d/comp.py fr 0 1635 1` → 30 fps, bevægelsesuskarphed, partikler, farver.
6. `rend.mjs vid` → tekst, outro, vandmærke, korn. Derefter ffmpeg med `lyd/loop.py`'s lydfil.

Læg sangens udsnit som `arbejde/w/loop.wav` (eller sæt `LYD=`), før `slut.sh` samler filmen. Sangen og EXR-billederne er ikke i repoet.
