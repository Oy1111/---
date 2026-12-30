---
name: "lyric-video"
description: "Lav en animeret lyric-video (TikTok/Reels, 9:16) til en rapsang ud fra et lydklip og en tekst, bygget i kode med kamera-effekter og tekst synkroniseret til vokalen."
---

# Animeret lyric-video (kode-animation, 9:16)

Korte animerede lyric-videoer til danske rappere: flad 2D-verden bygget i HTML canvas, renderet til MP4 med sangen under. Ingen AI-videomodel. Mål: færdig video på 10–15 min. Svar på dansk.

Input: lydklip (mp3/wav, typisk 15–30 sek), kunstnernavn(e), sangtekst. Spørg kun om det, der mangler: stavning af slang, om bandeord skal stå på skærmen (standard: nej), og slutbilledet (standard: "KUNSTNER / *Titel* / UDE SNART").

## 1. Timing FØRST (vokal, ikke beat)
Tekst lagt på beatet kommer for sent. Find hvornår hver linje rappes, før storyboardet:

```bash
# HuggingFace er blokeret; Whisper som ONNX fra GitHub virker
mkdir -p /tmp/mdl && cd /tmp/mdl
curl -sL -o w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 && tar xjf w.tar.bz2
pip install --break-system-packages -q sherpa-onnx soundfile librosa
ffmpeg -v error -y -i KLIP.mp3 -ac 1 -ar 16000 a.wav
```
```python
import sherpa_onnx, soundfile as sf, numpy as np
d='sherpa-onnx-whisper-small/'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'small-encoder.int8.onnx',decoder=d+'small-decoder.int8.onnx',tokens=d+'small-tokens.txt',language='da',task='transcribe',num_threads=2)
a,sr=sf.read('a.wav',dtype='float32')
def run(x): s=r.create_stream(); s.accept_waveform(sr,x); r.decode_stream(s); return s.result.text
for st in np.arange(0,len(a)/sr,0.5): print(f'{st:4.1f}', run(a[int(st*sr):int((st+2)*sr)]))
```
Whisper giver ingen ordtider her, så kør 2-sek vinduer med 0,5 sek hop og aflæs, hvor hver linjes første ord dukker op (transskriptionen er fonetisk rodet — match på lyd, fx "kominer" = kometer). Notér linjestarter (en scene pr. linje) og nøgleord til effekter (fx "fireball"). Find også tempo med `librosa.beat.beat_track` til små zoom-pulser.

## 2. Kreativ retning (hver sang skal have sin egen verden)
Vælg ÉN verden der passer til sangens stemning — gentag ikke den forrige video:
- Natteby / klub (neon, gadelys, biler) · Papir-cutout på pap · Opslagstavle/detektiv med rød snor · Tegneserie-paneler med speech bubbles · Retro-spil/pixel-level · Blueprint/tegnebræt · VHS-optagelse · Kridttavle · Mobilskærm/sociale medier-univers · Rumrejse/arkade.
Regler for kreativitet:
- **Historie, ikke slideshow:** én sammenhængende rejse (fx tag → gade → bil → klub → telefon), så scenerne giver mening sammen.
- **Hver linje får et bogstaveligt eller punchline-agtigt billede** ("flere penge flere problemer" = vinduer der går fra penge til røde advarsler).
- **Ét "wow"-øjeblik** på sangens stærkeste ord (zoom-punch + rystelse + RGB-split + lysglimt).
- **Hver scene forvandler sig til den næste** (kamera kører ind i en pupil, lygte bliver ildkugle, ring bliver telefonskærm) — ingen hårde klip.
- Kunstnerne som flade dukke-figurer med led (kasket, jakke i hver deres farve, navneskilte).
- Typografi: fed sans (Inter 900) + ét led i kursiv serif i accentfarve; ord fader op fra sløret med lille løft.

Kamera-menu (brug 4–6 forskellige pr. video): dolly-out fra ekstrem close-up, fald/drop med dutch tilt, whip-pan med lysspor, langsomt push-in med parallakse-forgrund, lav heltevinkel + slowmo + speed-ramp, zoom-punch på beat, 360° kredsløb (byt tegnerækkefølge + vandret squash), match-cut ind i skærm, fokusskift (dybdeskarphed), lysglimt mellem scener.

## 3. Storyboard (kort) og godkendelse
Lav ét storyboard-billede: 8 lodrette rammer (SVG-skitser, 211×375) i én række med tid, tekstlinje, hvad der bevæger sig, kamera-effekt og overgang. Screenshot med `google-chrome --headless=new --no-sandbox --screenshot`. Vis det og vent på "kør". Små noter → ret og vis igen; byg ikke før godkendelse.

## 4. Byg siden (én HTML-fil, canvas 1080×1920)
Kontrakt til renderen (saas-animation-skillens `scripts/render.mjs`): canvas `#c`, `window.renderAt(t)`, `window.TOTAL`, `window.ready`, `?t=` og `?scale=`.
Struktur der virker:
- Øverst: `B = [linjestarter]`, `END`, `HIT = tid for wow-ordet`, `LINES = [[relStart, 'STOR LINJE', 'kursiv linje'], …]` pr. scene. Ret timing = én linje.
- `ORIG[i]` = længden scenen er koreograferet til; kald `SC[i](c, lt * ORIG[i] / sceneLængde)` så scenerne time-warpes til vokalen. Scener med egne tider (slutbillede) kører på ægte tid.
- Hver scene: `cam(c, cx, cy, zoom, rot)` + tegn verden + figurer. Tekst tegnes skarpt ovenpå i zonen y≈280–480 — hold scene-elementer (skilte, telefon) UDE af den zone.
- Post pr. frame: kick (zoom-pulse + rystelse) på scenestarter og HIT, RGB-split på HIT, lysglimt ved udvalgte overgange, vignette, filmkorn (4 forberegnede støj-lag, alpha .07 overlay).

## Ydelse — undgå disse fælder (koster 40–60 sek/frame)
- **Fyld aldrig himlen med en kæmpe fillRect i kamera-rum.** Tegn baggrundsgradient i skærm-rum: `c.save(); c.setTransform(SCALE,0,0,SCALE,0,0); fillRect(0,0,W,H); c.restore()`.
- **Ingen `ctx.filter = blur()` på store lag.** Brug en lav-opløsnings-lag-funktion i stedet (tegn med samme transform ×1/div på et lille canvas og skaler op):
```js
const LOWS={}; function soft(c,div,draw){const L=LOWS[div]||(LOWS[div]=Object.assign(document.createElement('canvas'),{width:Math.ceil(W/div),height:Math.ceil(H/div)})),l=L.getContext('2d');const m=c.getTransform();l.setTransform(1,0,0,1,0,0);l.clearRect(0,0,L.width,L.height);l.setTransform(m.a/SCALE/div,m.b/SCALE/div,m.c/SCALE/div,m.d/SCALE/div,m.e/SCALE/div,m.f/SCALE/div);draw(l);c.save();c.setTransform(SCALE,0,0,SCALE,0,0);c.imageSmoothingQuality='high';c.drawImage(L,0,0,W,H);c.restore();}
```
- **Ingen motion blur ved at gennemsnitte sub-frames** — det ser trappet ud og er 3–6× langsommere. Brug et let helbillede-blur kun i ~0,3 sek omkring hurtige overgange.
- Mål: ~1 sek/frame. Tjek med en bench-side der timer `render(t)` for én tid pr. scene og skriver resultatet til `window.EVENTS` (`node render.mjs events bench.html out.json`).

## 5. Tjek og render
- Stills: `node render.mjs stills side.html st 0.5 … ` (ca. 2 pr. scene), saml dem i et 9:16-ark med PIL (contact_sheet.py fra saas-animation laver 16:9 og strækker billedet). Se efter: tekst der kolliderer med elementer, sorte huller ved whip-pans, ting der er udenfor billedet, slutbillede-tekst der er for bred.
- Render: `node render.mjs video side.html "Kunstner - Titel.mp4" --fps 30 --scale 1 --audio KLIP.mp3` (1080×1920 er rigtigt til TikTok; ~3–4 min). Kør i baggrunden og poll.

> **Nyeste regler går forud (2026-12-24):** repoets `CLAUDE.md` og skillet `lyrik-videos-dk` bestemmer over det, der står her: sømløst loop, vandmærke (RapFraDK på danske sange, MusicFrames på engelske, nederst midt for ved y 1445), kort note de første 4 sekunder, kun sangens egen lyd, ægte logoer og danske penge, LIKE / FØLG / SKRIV til sidst, og en ny idé fra sangen hver gang.
- Send MP4'en, opsummer i 2–3 linjer, og tilbyd rettelser med scenenummer (fx "ildkuglen 0,2 sek tidligere"). Gem hver version som ny fil (v2, v3) og behold den gamle side som backup før hver rettelsesrunde.