---
name: "krypteret-chat-lyric-stil"
description: "Use with viral-lyric-edit when the user wants the encrypted-chat style: the lyrics arrive as messages in a dark, green, end-to-end-encrypted phone chat that decrypts word by word, with a self-destruct timer."
---

# Krypteret chat – the song as a self-destructing encrypted conversation

Use together with the viral-lyric-edit skill. Timing, word alignment, the content rules (brands, people, weapons, drugs, slurs), slang lookup, the outro text and versioning all come from there. This file only describes the look.

Use it when the user:
- asks for this style ('som Frejas Sal-videoen', 'chat-stilen', 'den krypterede');
- asks for a 'ny stil' version and this look has not been used for that song yet.

It suits songs that sound like a message to a friend ('bromand, du snakker på ...'), about secrecy, phones, deals or travel.

## Reference (Download_25, 2026-11-07, 576x1024, ~20 s, Bigx - Frejas Sal, a MusikFraFloor edit)

Never copy the 'MusikFraFloor' / TikTok watermark.

The chat app must be a **generic, invented** dark chat UI with no real app's name, logo or icon. Song-named apps ('Wickr') appear only as message text.

### Look: a full-screen phone chat, dark mode
- **Screen:** a near-black background (about 0.06) with faint scanlines and a soft vignette. The camera floats slightly (small zoom/rotate drift, a slight depth-of-field blur on bubbles far from the newest one).
- **Top bar:**
  - a status bar (time '23:47', signal, battery);
  - a back arrow, a round avatar with a letter, the contact name (e.g. 'Bromand', from the lyric);
  - under it, in green, '🔒 ende-til-ende krypteret';
  - on the right a **self-destruct countdown pill** '⏱ 00:12.50' that counts down over the whole video and turns into a glowing green outline in the last seconds;
  - a thin green progress line under the header that shrinks with the timer.
- **First message:** a system card with a big green padlock, 'Ende-til-ende krypteret', 3 rows of hex key codes (monospace grey, e.g. '1B7E 4B4F C75B 0F32') and a pill '⏱ Selvdestruktion slået til'.
- **Bottom:** an input field '🔒 Krypteret besked' and a round green send button with an up arrow.
- **Accent colour:** one neon/mint green (about #3df07a), used for:
  - key words;
  - the padlock and the send button;
  - map routes and pins;
  - the progress line;
  - the LIVE tag.
  Everything else is white or grey on dark grey bubbles (about 0.15).

### Lyrics as messages
- **One message bubble per phrase**, sliding up from the bottom, alternating sides a little; the chat scrolls up as new ones arrive.
- Each bubble has a small timestamp '23:47 ✓✓'.
- **Decrypt effect (the signature):**
  - each word first appears as **scrambled random letters** ('Ktocf', 'Gerbodq', 'Xqàghdnàeul') in grey;
  - exactly on the sung word it **resolves** into the real word;
  - small words resolve to white;
  - the **key word** resolves to big bold **green** with a short glow and slight RGB-split/blur that settles.
- **Key word bracket:** a key word can get corner brackets '[ ]' that snap around it (like a scanner lock-on), e.g. 'docker,'.

### Payoffs as chat attachments, between the text bubbles
- **A place** ('jeg inde i Germany', 'en trap i Nørrebro'): a **shared-location card**.
  - a dark map with a green dashed route that draws itself to a green pin with a short label ('DE', 'Nørrebro'), radar rings pulsing;
  - the caption '📍 Delt lokation' with a green '● LIVE' tag.
- **A name** ('sammen med Beckenbauer'): a **contact card** with a generic shirt icon, a 'DELT KONTAKT' label and the name in text only, plus a small detail line ('Trøje nr. 5').
- **An action** ('sluk for din browser'): a quick **browser screenshot** card flicks in and is wiped away.
- **A choice** ('enten ditches eller power'): two big pill **reply buttons** 'DITCHES' / 'POWER' slide in. A finger-tap circle presses one, and it fills green.
- **The ending (the title moment):**
  - the timer hits 00:00.00, the chat **glitches into pixel blocks** and dissolves;
  - a centred padlock with 'BESKEDER SLETTET' (green), scrambling into nonsense;
  - then it resolves into the ARTIST name in huge white caps with a **blinking green text cursor block** after it.

### Typography
- **Bubble text:** a clean geometric bold sans (Inter / Archivo Black for the key words, Inter Semibold for the rest), white, about 70–90 px at 1080 width, left-aligned in bubbles.
- **Key words:** green, about 1.3× bigger, bold.
- **UI labels:** small grey Inter; codes and timers in a monospace font (JetBrains Mono / DM Mono).

### Title and outro
- **In-world title of at least 1 s** (standing rule): the contact name in the header can be the song title, or the final 'ARTIST█' + TITLE card after 'BESKEDER SLETTET'.
- **Outro on the dark screen:**
  - the ARTIST big in white with the blinking green cursor, the TITLE below in green spaced caps;
  - then three **green pill buttons** pop in: a black heart + **LIKE** 'hvis den ramte', a check + **FØLG** 'for mere', a speech-bubble + **SKRIV** 'hvad du synes';
  - each is 'tapped' by a finger-tap ring;
  - finally an input field where 'og ønsk det næste nummer' is **typed letter by letter** with a cursor.

## Implementation notes (pycairo, same pipeline as viral-lyric-edit)
- **Palette:** BG (0.06, 0.065, 0.07), BUBBLE (0.15, 0.16, 0.17), TEXT (0.97, 0.97, 0.97), GREY (0.55, 0.57, 0.6), GREEN (0.24, 0.94, 0.48).
- **Fonts via npm:** @fontsource/inter, @fontsource/jetbrains-mono, plus Archivo Black from the usual set.
- **Scramble:** for each word, before its time, show random letters of the same length from a seeded RNG that reshuffles every 2–3 frames. In the last 0.12 s before the word time, lock letters left to right. Draw unresolved letters GREY at 60% alpha.
- **Chat layout:** keep a list of bubbles with their own heights. New bubbles slide in from y + 80 with alpha 0 → 1 over 0.2 s. The scroll offset eases so the newest bubble sits about 300 px above the input bar.
- **Depth of field:** blur bubbles further than 2 messages from the newest by drawing them at 0.6 alpha with 3 offset copies at 0.15.
- **Map card:** a dark grey rounded rect with a faint street grid (random lines), a dashed GREEN polyline drawn by progress, a pin (circle + triangle) with a label, and 2–3 expanding ring strokes.
- **Timer:** remaining = DUR_LYRICS − t, formatted as 00:SS.cc; the header progress line width = remaining / total.

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
- **Pixel glitch out:** slice the frame into 24 px blocks, randomly displace or drop them and tint some GREEN, over 0.4 s.