# D1ma - Offline (lyric-video, 55 s, 9:16)

Stil **NATSEJLADS**: én tagning rundt om en sejlbåd i måneskin. Hans telefon ligger alene på cockpitbordet og lyser op, når hun ringer, mens han sover i kahytten.

- Timing: `cd timing && python3 gen.py` (manuelle ankre i sangtid → `src/data/timing.ts` + `src/data/events.ts`).
- Stills: `node stills.mjs stills 3.9 26.1 …`
- Render: `post/render-chunks.sh` → `out/raw.mp4`, derefter `post/postfx.sh out/raw.mp4 public/offline.mp3 "out/D1ma - Offline.mp4"`.
