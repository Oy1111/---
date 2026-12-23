# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["demucs", "torch", "torchaudio", "soundfile", "numpy", "scipy", "faster-whisper"]
# ///
# Dansk tekst-timing: demucs (vokal-stem) + faster-whisper på dansk.
# Brug: uv run da_lyrics.py <film-mappe> [model] ["prompt med sangens egne ord"]
#   <film-mappe>/audio/music.wav skal findes (motion-reel-layout); resultat: docs/whisper_<model>.json
# Lyd indlæses med soundfile + resample_poly til 16 kHz (undgår av.open-fejlen i faster-whisper).
import sys, subprocess, json
from pathlib import Path
import numpy as np, soundfile as sf
film = Path(sys.argv[1]); wav = film/"audio"/"music.wav"
stems = film/"audio"/"stems"; stems.mkdir(parents=True, exist_ok=True)
voc = stems/"vocals.wav"
if not voc.exists():
    subprocess.run([sys.executable, "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", str(stems/"tmp"), str(wav)], check=True)
    out = stems/"tmp"/"htdemucs"/"music"
    (out/"vocals.wav").rename(voc); (out/"no_vocals.wav").rename(stems/"no_vocals.wav")
print("stems ok", flush=True)
from faster_whisper import WhisperModel
model = sys.argv[2] if len(sys.argv) > 2 else "large-v3-turbo"
wm = WhisperModel(model, device="cpu", compute_type="int8")
from scipy.signal import resample_poly
PROMPT = sys.argv[3] if len(sys.argv) > 3 else ""
if not PROMPT and (film/"docs"/"tekst.txt").exists():
    PROMPT = " ".join((film/"docs"/"tekst.txt").read_text(encoding="utf-8").split())[:220]
y,sr=sf.read(str(voc),dtype="float32")
y=y.mean(1) if y.ndim>1 else y
y16=resample_poly(y,16000,sr).astype(np.float32)
segs, info = wm.transcribe(y16, language="da", word_timestamps=True, condition_on_previous_text=False, vad_filter=False,
  initial_prompt=PROMPT or None)
res = []
for s in segs:
    d = {"t0": s.start, "t1": s.end, "text": s.text, "nsp": s.no_speech_prob, "words": [{"w": w.word, "t0": w.start, "t1": w.end, "p": w.probability} for w in (s.words or [])]}
    res.append(d); print(f"{s.start:7.2f} {s.end:7.2f} {s.text}", flush=True)
(film/"docs").mkdir(exist_ok=True)
json.dump(res, open(film/"docs"/f"whisper_{model}.json", "w"), ensure_ascii=False, indent=1)
