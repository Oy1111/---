# Gravure-motor (fra "Larry - 16")
1. `cd public && python3 screens.py` → screen1.png, screen2.png, paperNoise.png.
2. `<EngraveDefs id="eg" ink="#1d3566" />` i `<defs>`, og læg scenen i `<g filter="url(#eg)">…</g>`. Filterets koordinater er skærm-koordinater (userSpaceOnUse) → linjetætheden er ens uanset zoom inde i gruppen.
3. Tegn ALT i gråtoner: hvid = papir (ingen streg), mørk = tykke linjer + krydsskravering. Brug gradienter til skygge/volumen; sorte konturer bliver massiv blæk.
4. Fotos: udklip (rembg), gråtone, `CLAHE(2.0,(8,8))`, let lysning → `<image>` inde i den filtrerede gruppe.
5. Farve/guld/hologram/UV lægges OVENPÅ uden filter.
Ydelse: ~0,6 s/frame ved 1080×1920 (4 workers ≈ 7 min for 55 s).
