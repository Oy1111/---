# lyrik-videos-dk: skill-pakke til Claude

Laver danske TikTok-lyric-videoer (9:16, 1080×1920) i kode i stilen fra 37 referencevideoer: papirklip og gammel-film-finish, morph-overgange, delt sort/hvid tekst, 3D-pop-up-byer (København), hjerte → døre, YouTube 2012, projektor, brand-produkter og sedler. Nyt: dugget glas, grime-zine og musikvideo bag muren. Rigtige fotos af rapperen fra nettet med en realistisk elefanthue, der trækkes ned over ansigtet. Musikvideo-klip bag en realistisk mur. Kan også køre i Remotion Studio. Sig fx til Claude: *"Lav en lyrik video dk til den her sang"* og send lyd og tekst.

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

## Så Claude bruger skillet automatisk (uden at du skriver navnet)

- Beskrivelsen i `SKILL.md` siger allerede "brug ALTID ved lyric-video, lyric-edit, TikTok-edit, fan-edit …", så Claude vælger det selv.
- **Claude.ai / appen:** skriv også én linje under Indstillinger → Profil → personlige præferencer:
  > Når jeg beder om en lyric-video, lyric-edit eller TikTok-edit af en sang, så brug altid skillet lyrik-videos-dk.
- **Claude Code:** læg en `CLAUDE.md` i dit projekt med samme linje. Det gør dette projekt selv.

## Det skal være installeret for at rendere video

- Node.js med Playwright og Chromium. Render med `node template/render.mjs video side.html ud.mp4 --audio lyd.wav --workers 4`.
- ffmpeg.
- Python 3 med numpy (lyd-skabelonerne `beat5.py`–`beat8.py`).
- Til rigtige fotos og musikvideo-klip: `pip install "opencv-python-headless<5" "rembg[cpu]" yt-dlp`.
  - `ansigt.py` finder ansigtet og laver udklippet.
  - `udklip_video.py` laver et klip om til PNG-sekvens med alfa.
  - rembg henter sine modeller første gang.
- Til Remotion Studio: gå ind i `template/remotion/` og kør `npm install`, derefter `npm run dev`. Kompositionen hedder `RapperFoto`.

Billed-scriptet `template/hent_billede.py` henter fotos med fri licens fra Openverse eller Wikimedia, en direkte billed-URL (`--url`) eller thumbnail fra en YouTube-musikvideo (`--youtube`). Det bruger kun Python-standardbiblioteket og skriver selv kreditering. Billeder uden fri licens markeres "ikke fri: kun til brugerens egen fan-edit": du står selv for rettighederne, hvis du lægger videoen op.

## Godt at vide

- Skillsene nævner andre skills: `lyric-video-ultimate`, `viral-lyric-edit`, `piktogram-lyric-stil`, `nat-streg-lyric-stil`, `motion-reel` m.fl.
  - De er ikke med i pakken.
  - Master-skillet virker uden dem. De giver bare flere stile.
- Stierne `traening/referencer/` og `skills/_downloadet/` hører til det oprindelige projekt og er ikke med. Det samme gælder de 37 referencevideoer: de er andres værker, så kun beskrivelserne af dem er med.
- Skrifttyperne er under SIL Open Font License 1.1 (se `template/fonts/OFL.txt`).
- Fotos i `template/assets/` er CC0 og CC BY 2.0 (Nyhavn og en marmorbuste, der står i stedet for en rapper i elefanthue-demoen). Se `KREDITERING.md`, og husk at kreditere fotografen.
