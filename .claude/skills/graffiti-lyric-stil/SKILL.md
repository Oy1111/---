---
name: "graffiti-lyric-stil"
description: "Use with viral-lyric-edit when the user wants the graffiti-wall / spray-paint style: a concrete wall where a spray can sprays every word and drawing, sticker cut-outs, colourful stencil key words."
---

# Graffiti-væg – spray paint on a concrete wall

Use together with the viral-lyric-edit skill. Timing, word alignment, the content rules (brands, people, weapons, drugs, slurs), slang lookup, the outro text and versioning all come from there. This file only describes the look.

Use it when the user:
- asks for this style ('graffiti-stilen', 'spraymaling', 'som Danjoo-videoen');
- asks for a 'ny stil' version and this look has not been used for that song yet.

Each edit gets new drawings and a new wall (a different place, a different time of day, different tags), never a copy of an earlier one.

## References

Never copy the 'MusikFraFloor' / TikTok watermark.

- **The first graffiti reference**, already described in viral-lyric-edit; used for Aras - B,S Brøndby: 'GRAFFITI-VÆG', a daylight concrete wall in Brøndby Strand.
- **Download 2026-11-07T192759** (576x1024, ~28 s, Danjoo x Lil Hawaii - Wah Freestyle).

The second reference uses things we never copy:
- traced photos of the real rappers;
- real NBA players ('James Harden');
- a known cartoon character (Dora);
- a real album cover.

In our edits:
- Names appear as sprayed TEXT only.
- The narrator is an **original stencil/halftone comic character** (beanie, jacket with a fur collar, chain), unless the user sends a photo of the artist (see the photo rule in viral-lyric-edit).
- Generic stand-ins replace known people and characters: a generic basketball player silhouette in plain colours with no team marks; a generic explorer kid with a backpack; a generic music-app card with no real cover.

### Look
- **The wall:** a grey concrete wall fills the frame and is the fixed backdrop for the whole video, with:
  - faint graffiti tags and scribbles in faded red/blue/purple;
  - cracks, damp stains and water streaks;
  - slab joints and poster scraps;
  - a **dark horizontal pipe/ledge** with brackets and rust drips in the lower third;
  - a dark asphalt strip at the bottom;
  - a soft vignette.
- **A spray can** (generic black can, no brand) flies in and "sprays" each word and each drawing onto the wall. The paint reveal follows the can nozzle, with a soft overspray halo and small drips running down from fresh paint.
- **Drawings** look like stickers/cut-outs pasted on the wall (a thick white border and a slight shadow) or stencil-sprayed in flat colours.
- **The recurring narrator character** reacts to the lyrics, e.g.:
  - a speech bubble 'bla bla' gets crossed out with a red X;
  - a broken red heart on his chest;
  - his chain glows ice-blue on 'is', then a copper chain is drawn and crossed out on 'kobber'.

### Payoffs seen (as generic versions)
- **'stepper'**: a jump-shot sticker with ghost copies trailing behind ('4 3 2 1' echoes), i.e. motion echoes of the figure.
- **'chancen'**: a basketball hoop, and the ball swishes in.
- **'struggle'**: the narrator close-up.
- **'landet'**: a country map in solid red with a small flag.
- **'hele verden'**: a globe spinning on a finger.
- **'bag'**: a cartoon bag with googly eyes and a mouth, with red notes flying out of it.
- **'hun bitch hun sir kom'**: a phone with a message bubble pops up.
- **'hele byen sover'**: a navy city skyline with a crescent moon and 'z z z'.
- **'bror'**: two cut-out figures arm in arm under a street lamp.
- **'is / kobber'**: the chain swap.

### Typography
- **Small words** in white/light grey sprayed condensed caps, stacked above.
- **Key words** sprayed big in bold **stencil / sprayed condensed letters**, each in its own spray colour (red, blue, yellow, hot pink, ice-blue), with a dark drop shadow and a few drips under the letters.
- The can sprays the key word left to right, synced to the sung word.
- Max 1–2 key words per panel.

### Title and outro
- **Intro title** sprayed on the wall over the narrator:
  - ARTIST huge in grey stencil at the top, 'X ARTIST 2' in yellow, the song title small in red;
  - then a quick **blur/glitch shake** (horizontal smear) knocks it out as the first line starts.
- **In-world title of at least 1 s** (standing rule): this intro title counts if it is held for at least 1 s.
- **Before the outro:** a short black card where the can writes 'ARTIST X ARTIST' in white caps with a thin red underline and the song title small below (about 1.5 s).
- **Outro on the same wall**, sprayed row by row:
  - a red heart + **LIKE** in red spray caps + 'hvis den ramte' small white;
  - a yellow check + **FØLG** in yellow + 'for mere';
  - a speech-bubble icon + **SKRIV** in white + 'hvad du synes';
  - finally 'og ønsk det næste nummer' in light blue.

### Camera and transitions
- The wall is one long wall split into 1080-wide panels. The camera slides from panel to panel (0.32 s ease) just before each group's first word, with **speed streaks** during the slide.
- Do not use multi-sample motion blur, because it ghosts the text.
- Paint-smear / streak wipes across the wall are fine as a variation.

## Implementation notes (pycairo, same pipeline as viral-lyric-edit)
- **Concrete:** one low-frequency noise tile repeated per panel, plus per-panel random stains, water streaks, faded tags (random scribble polylines at alpha 0.15–0.3), cracks, poster scraps, slab joints, the pipe with brackets and rust drips, and the asphalt strip.
- **Spray reveal:** render the word/drawing into a group; mask it with the union of soft circles along the nozzle path up to progress p; add an overspray halo of 200–400 tiny dots at alpha 0.1 around the revealed part; drips are thin rounded lines growing downward 20–60 px over 0.6 s from random points on the lower edge.
- **Sticker:** stroke the shape path in white at width 18 under the fill, plus a shadow offset (6, 8) at alpha 0.35.
- **Motion echo ('stepper'):** draw 3–4 copies of the sticker at previous positions with alpha 0.15–0.4.
- **Glitch out:** for 0.25 s, slice the frame into 12 horizontal bands, shift each by random ±60 px, and add a horizontal smear (repeat each band at +8, +16 px with low alpha).

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
- **Layout:** drawings scaled about 1.4× around the panel's bottom centre so the wall isn't empty; the text stack sits in the top 35%.