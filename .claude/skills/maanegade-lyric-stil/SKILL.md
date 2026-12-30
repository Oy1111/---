---
name: "maanegade-lyric-stil"
description: "Use with viral-lyric-edit when the user wants the black-and-white ink street style ('Månegaden'): white line art on black, grain/spray reveals, a silhouette walking a deep perspective street under a big moon."
---

# Månegaden – black-and-white ink street style for TikTok lyric edits

Use together with the viral-lyric-edit skill. Timing, word alignment, captions logic, the rules about brands, people, weapons and drugs, the outro text and versioning all come from there. This file only describes the look.

Use it when the user:
- asks for this style ('som Feelings-videoen', 'den sort/hvide stil', 'måne-stilen', 'Månegaden');
- asks for a 'ny stil' / 'ny still' version and this look has not been used for that song yet.

## Reference (attachment 2026-11-07, 576x1024, ~64 s, Ukendt Kunstner - Feelings, a MusikFraFloor edit)

Never copy the 'MusikFraFloor' watermark or the TikTok watermark. Never use the photo of the artists from the opening; replace it with a poster that only has text on it.

### Look: a monochrome photocopy / ink look
- Near-black background (about 0.07–0.09 grey) with **white line art only**: thin white outlines on buildings, windows, roofs, street lamps, overhead wires, cobblestones and shop shelves. There is no colour at all, so the edit must work in pure black/white/grey.
- **Heavy texture everywhere**:
  - a stipple/spray of white specks (like a bad photocopy or a spray-paint overspray) that clumps around bright areas;
  - film grain;
  - a slight vignette.
- Bright areas are flat white (the moon, lit shop windows, a poster). Shop windows are white rectangles with small black, threshold-style stock on shelves.
- **Characters** are flat black silhouettes with a thick white outline (4–6 px at 1080 width) and almost no inner detail: a hair/cap shape, a small white curve on the chest, white seams on the trousers. A woman has long hair and a skirt. Faces are blank or have a minimal white smile. Keep them generic, never a real person.

### World: one long city street at night, seen in deep one-point perspective
- Old 4–5-storey facades with pointed gables and dormers.
- Shop windows run down both sides and converge on a vanishing point in the middle.
- Lamps hang from wires across the street, and a **huge white full moon** sits at the vanishing point. The moon is the recurring motif and grows when the lyrics mention the moon or the night.
- Wet cobblestones with long white reflections of the windows and lamps. Puddles get ripple rings when someone dances or steps.
- Shop signs carry generic text only, such as ELEKTRONIK, CAFÉ, URE & SMYKKER.

### Camera and transitions
- Mostly a **slow constant dolly forward down the street**, with occasional cuts to a medium shot (two figures in front of a lit shop window) or a facade close-up.
- Cuts are hidden by **grain dissolves**: the frame breaks into white specks and the next shot assembles from specks, never a clean hard cut.
- **Mirror/kaleidoscope moments**: the street is mirrored top-to-bottom or left-to-right for a beat, and on a big line the frame can split into a 4-way mirrored street.
- A big 'flash' of spray (a white burst of specks from the moon) on drops.

### Payoffs (seen in the reference)
Literal and quiet, in the same street:
- **'tar min hånd'**: two figures, and a hand reaches over.
- **'insisterer'**: a wheat-paste poster on the wall.
- **'vågner op'**: a lamp flicks on.
- **'kan ikk sige mere'**: a TV-wall of mouths in a shop window.
- **'forstår'**: a '?' sign in a window.
- **'månen er fuld'**: the camera tilts up and the moon fills half the frame, with lamps hanging in front of it.
- **'jeg hyler natten sort'**: a wolf-shaped silhouette on a shop sign in front of a spray-halo moon.
- **'hun titter frem'**: a figure peeks out of a doorway.
- **'man ved ikk hvornår'**: a big white clock face sliding in from the right, hands spinning.
- **'lyser natten'**: a spray of light bursting behind her.
- **'fører hånden gennem mit hår'**: a close medium shot of the two figures.
- **'danser'**: ripple rings on the wet street.
- **'tidevandet'**: water reflections stretching.
- **'år efter år'**: she dances on the spot while the street keeps scrolling.

### Typography
- **Font:** one condensed heavy sans in caps (Anton / Bebas-like). It is off-white/light grey (about 0.85), not pure white, with a **distressed, eroded texture**: a noise mask eats small holes in the letters, and edges have specks.
- **Placement:** centred in the top third, roughly y 120–420 at 1080x1920.
- **Line 1:** the small words of the phrase build **word by word** exactly on the sung word, at about 70–90 px.
- **Line 2:** the **key word** drops onto its own line, much bigger (about 150–190 px), same font and colour, e.g. 'AT MÅNEN' / 'ER FULD', 'MAN VED IKK'' / 'HVORNÅR'.
- **Reveal and exit:**
  - a word appears with a quick spray/grain reveal: random specks fill in the letter shape over about 0.1 s;
  - at the end of a phrase the whole caption dissolves into specks and blows away, or fades with a ghost double image.
- **Key-word treatment for this style:** the spray-stencil reveal plus a short white speck burst around the word. Optionally the word flickers once (an alpha 1 → 0.4 → 1 'bad photocopy' flicker).
- No colour, no gradients, no glow halos on the text.

### Title and outro
- In the reference the title only appears in the outro. For our edits, the standing rule still applies: an **in-world title moment of at least 1 s**. Good spots:
  - the title as text on a wheat-paste poster at the start;
  - the title as a shop sign;
  - the title stencilled in white across the moon.
- **Outro, on a flat dark grey background (about 0.12) with grain:**
  - the ARTIST in very wide letter-spaced distressed grey caps (about 0.45 grey);
  - a short white rule;
  - the TITLE smaller, also spaced grey caps;
  - then the rows build in one by one: a white heart outline icon + **LIKE** (big condensed white) + 'hvis den ramte' (small lowercase light grey); a circle check icon + **FØLG** + 'for mere'; a speech-bubble icon + **SKRIV** + 'hvad du synes';
  - finally 'og ønsk det næste nummer' small grey below.
  - No colour boxes, unlike our usual pill outro.

## Implementation notes (pycairo, same pipeline as viral-lyric-edit)
- **Palette:** INK = (0.08, 0.08, 0.08), LINE = (0.93, 0.93, 0.9), GREY = (0.45, 0.45, 0.45). Everything is drawn as white strokes (line width 2–4) on INK, with white fills only for light sources.
- **Street generator:** a vanishing point VP at about (540, 1000), moving slightly as the camera dollies.
  - Facades are quads between two depth planes. Windows are perspective-projected rectangles. Shop windows are filled white with random black 'stock' blocks.
  - A dolly variable z(t) scrolls the depth planes towards the camera and wraps them (a repeating street).
- **Spray texture:** pre-render 6–8 noise tiles of white specks of mixed radius (0.6–2.5 px), clumped with a low-frequency mask. Overlay at alpha 0.25–0.5, and shift the tile every frame (2–3 tiles cycle) so the grain 'boils'.
- **Spray halo:** around the moon and lamps, place thousands of specks with density falling off with radius (a Gaussian), rather than a soft glow.
- **Grain dissolve transition:** for 0.25 s, mask the outgoing frame with growing random speck holes and the incoming frame with the inverse.
- **Eroded text:** draw the text into a group, then subtract a noise mask with DEST_OUT at about 15% coverage. Add 20–40 specks scattered just outside the glyph edges. For the spray reveal, multiply the text group by a speck mask whose density rises from 0 to 1 over 0.1 s.
- **Silhouette figures:** fill the body path in INK first, then stroke the same path in LINE at 5 px. Walk cycle by swinging the leg and arm segments. Reflections are the same figure flipped under the ground line at alpha 0.25 with horizontal streaks.

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
- **Mirror moment:** render the frame to a surface, then paint it flipped (scale 1, −1) into the top or bottom half.