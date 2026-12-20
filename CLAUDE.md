# Repo: danske lyrik-videoer (TikTok 9:16)

- Svar altid på dansk.
- **Brug skillet `lyrik-videos-dk` automatisk** (uden at brugeren skriver en kommando), når brugeren sender en sang (mp3/wav), en sangtekst, et musikvideo-link, et cover eller en referencevideo, eller beder om en lyrik-video eller et edit.
- Standard-stil: **FOTO-2.5D collage-historie** (`.claude/skills/lyrik-videos-dk/references/foto-25d-collage.md`) med et nyt sæt hver gang. Se listen "Brugte sæt" i opskriften. Brugeren kan bede om en anden gemt stil ved navn (fx "Ægte-3D"), se SKILL.md §2b.
- Faste ønsker i hver video:
  - vandmærket RAPFRADK, lille og gennemsigtigt midt i billedet;
  - sømløst loop med en længde på et helt antal slag;
  - kun brugerens sang, ingen SFX;
  - teksten vises bogstaveligt;
  - nye stile og sæt gemmes i skillet bagefter.
- Færdige videoer ligger i `videoer/<navn>/`. Commit og push til arbejds-branchen.
