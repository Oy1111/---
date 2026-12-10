# lyrik-videos-dk: skill-pakke til Claude

Laver danske TikTok-lyric-videoer (9:16, 1080×1920) i kode: papirklip og gammel-film-finish, morph-overgange, delt sort/hvid tekst, 3D-pop-up-byer (København), hjerte → døre, YouTube 2012, projektor, brand-produkter og sedler. Sig fx til Claude: *"Lav en lyrik video dk til den her sang"* og send lyd og tekst.

## Indhold

| Mappe / fil | Hvad |
|---|---|
| `lyrik-videos-dk` | Master-skillet: arbejdsgang, stil-kort, scene-opskrifter, regler for billeder og brands, kørende skabeloner (`template/`) |
| `stil-overgange` | Bevægelse, overgange og finish-laget (korn, papir, stop-motion, bob, smear) + flere skabeloner |
| `gradient-nat-lyric-stil`, `groen-ild-lyric-stil`, `papir-collage-lyric-stil`, `papirklip-moerk-lyric-stil` | Fire stil-skills, som master-skillet kan vælge |

## Installation

**Claude.ai / Claude-appen**
1. Slå kodekørsel til: Indstillinger → Funktioner (Capabilities).
2. Upload hver zip fra mappen `upload-til-claude-ai/` under Indstillinger → Funktioner → Skills → "Upload skill".
3. Start med `lyrik-videos-dk.zip` og `stil-overgange.zip`.

**Claude Code**
Kopiér mapperne i `skills/` til `~/.claude/skills/` (for dig selv) eller til `<dit projekt>/.claude/skills/`, og start Claude Code igen.

## Det skal være installeret for at rendere video

- Node.js med Playwright og Chromium. Render med `node template/render.mjs video side.html ud.mp4 --audio lyd.wav --workers 4`.
- ffmpeg.
- Python 3 med numpy (lyd-skabelonerne `beat5.py`/`beat6.py`).

Billed-scriptet `template/hent_billede.py` henter fotos med fri licens fra Openverse (kun Python-standardbiblioteket). Det skriver selv kreditering.

## Godt at vide

- Skillsene nævner andre skills: `lyric-video-ultimate`, `viral-lyric-edit`, `piktogram-lyric-stil`, `nat-streg-lyric-stil`, `motion-reel` m.fl.
  - De er ikke med i pakken.
  - Master-skillet virker uden dem. De giver bare flere stile.
- Stierne `traening/referencer/` og `skills/_downloadet/` hører til det oprindelige projekt og er ikke med. Det samme gælder de 34 referencevideoer: de er andres værker, så kun beskrivelserne af dem er med.
- Skrifttyperne er under SIL Open Font License 1.1 (se `template/fonts/OFL.txt`).
- Fotos i `template/assets/` er CC0 og CC BY 2.0. Se `KREDITERING.md`, og husk at kreditere fotografen.
