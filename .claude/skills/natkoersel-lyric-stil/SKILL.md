---
name: "natkoersel-lyric-stil"
description: "Use with viral-lyric-edit when the user wants the night-drive style: one continuous chase-cam shot behind a black car driving through a navy line-art 3D city at night, every line becoming something on the road."
---

# Natkørsel – a one-take night drive through a navy 3D city

Use together with the viral-lyric-edit skill. Timing, word alignment, the content rules (brands, people, weapons, drugs, slurs), slang lookup, the outro text and versioning all come from there. This file only describes the look.

Use it when the user:
- asks for this style ('som Lange Nætter-videoen', 'bil-stilen', 'natkørsel');
- asks for a 'ny stil' version and this look has not been used for that song yet.

It fits songs about driving, nights, the city, missing someone, a lifestyle. It is a cousin of en-tagning-lyric-stil (no scene cuts) and the 3D street engine in maanegade-lyric-stil (reuse that engine).

## Reference (Download_26, 2026-11-07, 576x1024, ~57 s, '... - Lange Nætter', a MusikFraFloor edit)

Never copy the 'MusikFraFloor' / TikTok watermark.

The car is a **generic** black hatchback/sedan with no badge. If the lyric names a car brand ('en ny Benz'), the brand is only caption text, and the passing car stays generic.

### Look
- **Colour:** everything in deep **navy/indigo** (about #1a2340 → #0e1428) with a soft vignette and light grain.
- **The city** is real **3D line-art**:
  - building facades drawn with thin pale-blue/white lines over slightly lighter navy fills;
  - lots of small **lit windows** (cream/white squares, some warm);
  - street lamps with small glows, overhead tram/traffic wires;
  - zebra crossings, white lane dashes;
  - a big full **moon** low over the road, and stars.
- **The hero car** is drawn from behind in the lower-middle of the frame:
  - near-black with a slight blue rim;
  - **glowing red tail lights** and a white plate;
  - two silhouettes visible through the rear window;
  - a faint red reflection on the road.
- **Accent:** red, used only for the tail lights and a red glow on charged words. Everything else is navy and white.

### Camera: one continuous chase-cam, no cuts
The camera follows the car the whole time. It changes distance, height and angle with the lyric:
- **Default:** a low chase cam a few metres behind, the road converging to the vanishing point, buildings streaming past on both sides (real parallax), the lane dashes rushing under the car.
- **Push in to the rear window** (an over-the-shoulder view of the two silhouettes on the back seat, with a red light bar under the window) for intimate lines ('når jeg ruller min ...', 'du sagde ...', 'tag min hånd' – a hand reaches across).
- **Flip/roll** the whole world on 'jeg ser verden fra den værste vinkel': the camera barrel-rolls so the city is upside down, then rights itself.
- **Rise up / pull back** to a high wide shot when the song opens up ('så flyver vi af sted'):
  - the car crosses a long suspension bridge;
  - then it **lifts off and flies** over the city;
  - 'over' passes the clouds, 'under' dips under them, 'ud i natten' goes into dark sky, 'gennem' passes through.
- **Ending:** it lands on empty countryside roads ('ude på landet'), with fields as a navy grid.

### Payoffs seen (all on or by the road)
- **'livsstil'**: the word appears ghost-grey over the street, then solid.
- **'vi falder'**: the camera dips.
- **'og samles'**: other people/silhouettes gather on the pavement at a crossing.
- **'samlebånd'**: an overhead **gantry sign** over the road that the car drives under.
- **'min tank er tom'**: a **fuel gauge** appears in the corner with the needle dropping to E, and the word TOM glows red.
- **'jeg så dig ude i byen'**: a figure on the pavement.
- **'skubber sikkert en ny Benz'**: another car pulls up alongside and overtakes.
- **'jeg rullede forbi dig'**: a house is passed slowly.
- **'dine lys tændt'**: the windows of one house light up one by one.
- **'antidepressiver / gør det svært at mingle'**: the reference rains pills. Per our drug rule that is **not** drawn: use a neutral payoff, e.g. the street lights dim and blur, rain starts, or the other people on the pavement fade.
- **'sandheden'**: a motorway **direction sign** where every arrow says 'SANDHEDEN'.
- **'lange nætter'**: the **moon becomes a clock face**, the hands spinning.
- **'så flyver vi af sted'**: the bridge, then the sky flight.

### Typography
- **Font:** condensed heavy white caps (Anton / Bebas Neue) with a soft dark shadow, in the top 30%, left-aligned or centred alternating.
- **Word build:** words build word by word. The **next word shows ghost-grey** (about 35%) and becomes white when sung.
- **Key word** on its own line, about 1.7× bigger. Charged words get a **red glow** (TOM, JUU?); others get a **white glow** (TÆNDT).
- A word can appear huge and transparent behind the scene for a beat before it settles (LIVSSTIL, SAMLEBÅND).

### Title and outro
- **In-world title of at least 1 s** (standing rule), e.g.:
  - the title on a motorway sign;
  - on the car's plate;
  - in the sky after the flight;
  - on the moon-clock.
- **Outro (not in the reference, which is cut):** the car drives off into the vanishing point and the frame darkens to navy. Then the ARTIST and TITLE in white condensed caps, and LIKE / FØLG / SKRIV rows with a red heart, in the house layout.

## Implementation notes (pycairo, reuse the 3D engine from maanegade-lyric-stil)
- **Palette:** SKY (0.1, 0.14, 0.25), NAVY_B (0.055, 0.08, 0.157), LINE (0.8, 0.86, 1.0), WIN (0.98, 0.95, 0.85), TAIL (1.0, 0.18, 0.15).
- **World:** procedural 3D buildings along both sides of a straight road (z from 0 to 400 m, recycled behind the camera), each with a window grid where about 40% of windows are lit (seeded).
  - Lamps every 15 m, zebra crossings every 80 m, and a few gantry signs placed at the z where their lyric lands.
- **Camera:** keyframes (t, height, distance behind the car, yaw, pitch, roll, fov), eased with smoothstep, timed to K(i)/ct(i).
  - The car moves forward at a constant about 14 m/s; the camera is placed relative to it.
  - Roll 180° for the flip; rise to 60–120 m for the flight; the car's y lifts off on 'flyver'.
- **Car sprite:** draw the car in screen space at a size set by its projected distance. Rear trapezoid body, rear window with two head-and-shoulder silhouettes, two tail-light bars with a glow (3 wider strokes at low alpha), a plate, and a red reflection ellipse under it.
- **Speed feel:** lane dashes and lamp glows streak (draw each as a short line from its position now to its position 1/30 s ago).

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
- **Moon → clock:** cross-fade the moon disk into a clock face (12 ticks, two hands) and spin the hands at 4 rad/s.