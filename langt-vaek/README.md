# Ukendt Kunstner – Langt væk (Neonlys-film)

54,5 s = 68 slag, 1080×1920, 30 fps, sømløst loop. Opskrift: §AK i `lyrik-videos-dk/references/scene-opskrifter.md`.

Rækkefølge:
1. `figurer/`: MakeHuman-figurer → GLB, foto og portræt til plakaterne.
2. `flammer/sim.py` → sprites, `flammer/ramp.py` → filmens ild-farver.
3. `3d/tex.py` → skilte og plakater. `3d/final.sh` → kamera (`cam.npy`) og alle EXR-billeder (`ren/`, loop-sømmen i `pre/`).
4. `3d/titel.py` → `titel.json` (hvor neonskiltet står på skærmen).
5. `3d/comp.py fr 0 1635 1` → 30 fps, bevægelsesuskarphed, partikler, farver.
6. `rend.mjs vid` → tekst, outro, vandmærke, korn. Derefter ffmpeg med `lyd/loop.py`'s lydfil.

Stierne i scripts peger på arbejdsmappen fra sessionen. Store filer (EXR, GLB, teksturer fra Poly Haven) er ikke i repoet.
