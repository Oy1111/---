# Timing – Danni "Afdeling A"
1. `vocals.wav` = spleeter 2-stems (sherpa-onnx) af sang 10–81 s; `a16.wav` = hele mixet 16 kHz mono.
2. `tb.py a16.wav start slut vindue hop` = Whisper-turbo scanning (ankerpunkter: hvornår et ord forsvinder fra vinduet ≈ ordets start).
3. `align2.py` = MMS forced alignment (torchaudio 2.8) **pr. sektion** mellem ankerpunkterne → `align3.json` (2. kørsel med rettede hook-segmenter).
4. `build.py` = håndrettelser (omkvæd linje 20–21), onset-snap, chunks/nøgleord/stile, hits, flashes → `src/data/timing.ts`. Lyd-offset 14,6 s.
