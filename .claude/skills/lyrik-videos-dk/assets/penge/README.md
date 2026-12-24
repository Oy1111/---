# Danske penge: brugerens egne billeder (sendt 2026-12-21)

Brugeren sendte disse billeder af danske sedler og mønter og bad om, at de bliver husket og brugt. Brug dem, hver gang teksten nævner penge (kroner, lapper, tusinder, cash, "penge", "sedler"): udklippede sedler, der regner, stables, tælles eller flyver ud af en bil, og mønter, der triller eller drysser.

![](oversigt.jpg)

| Fil (`udklip/`) | Hvad | Str. (px) | Kilde |
|---|---|---|---|
| `seddel-1000.png` | 1000 kr. forside (Storebæltsbroen), skarp | 1082 × 460 | rettet ud af bunke-fotoet; et lille hjørne, som en 500-seddel dækkede, er malet op og teksten "DANMARKS NATIONALBANK" skrevet igen |
| `seddel-500.png` / `-200` / `-100` / `-50` | forsider, rene rektangler | ca. 240–300 × 130–140 (lav opløsning) | skærmbilledet med de fire sedler |
| `bundt-200-500-100.png` | tre sedler i en vifte, allerede fritlagt | 465 × 268 | webp med gennemsigtig baggrund |
| `moent-20kr-dronning`, `-20kr`, `-10kr`, `-5kr-krone`, `-5kr`, `-2kr`, `-1kr`, `-50oere-krone`, `-50oere` | mønter (for- og bagsider) | 90–125 | png med gennemsigtig baggrund |

`originaler/` har de fire billeder, som brugeren sendte. `seddelbunke-50-1000.jpg` (1920 × 1081) er en hel bunke sedler: god som baggrund, "seng af penge" eller kamera-zoom ind på en seddel.

**Sådan bruges de:**
- Altid som udklip med skygge (og gerne en tynd hvid kant i collage-stile), animeret i stilen: regn med rotation og 3D-flip (`cos`-skalering af bredden), bundter der lander med shake, vifte der foldes ud, mønter der triller.
- **Bedre udgaver (2026-12-23):** `template/ting/maerker/foto/seddel-500/200/100/50.webp` er 820-1016 px brede og fra den nyeste serie. `template/ting/seddel.py` bruger dem af sig selv og giver dem de rigtige størrelser i forhold til hinanden. De små filer her i mappen er de gamle.
- Aldrig som en flad, printbar 1:1-kopi: altid i bevægelse, skrå, i perspektiv eller delvist dækket.
