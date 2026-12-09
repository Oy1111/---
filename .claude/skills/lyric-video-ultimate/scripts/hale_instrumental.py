#!/usr/bin/env python3
"""Byg videoens lydspor, så outroen ikke rammer næste afsnits vokal.

Original mix fra OFF til OFF+VOKAL_SLUT, derefter crossfade over i instrumental-stemmen
(spleeter 2-stems via sherpa-onnx) og fade ud til videoens slut.

Brug: python3 hale_instrumental.py sang.mp3 OFF VOKAL_SLUT TOTAL ud.wav
  OFF        = sangens tid (s) hvor videoen starter
  VOKAL_SLUT = videotid (s) hvor den sidste sungne linje er færdig (fx 55.95)
  TOTAL      = videoens længde (s)
Kræver modellen i /tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/ (se scripts/ord/asr.py for download).
"""
import sys, subprocess, tempfile, os
import numpy as np, soundfile as sf, sherpa_onnx

src, OFF, VEND, TOTAL, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
tmp = tempfile.mkdtemp()
seg0 = OFF + VEND - 2.0  # udskil kun halen (hurtigt)
tail = os.path.join(tmp, "tail.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(seg0), "-t", str(TOTAL - VEND + 3), "-i", src, "-ar", "44100", "-ac", "2", tail], check=True)
d = "/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16/"
cfg = sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(
    spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(vocals=d + "vocals.fp16.onnx", accompaniment=d + "accompaniment.fp16.onnx"), num_threads=4))
a, sr = sf.read(tail, dtype="float32")
res = sherpa_onnx.OfflineSourceSeparation(cfg).process(sample_rate=sr, samples=np.ascontiguousarray(a.T))
acc = os.path.join(tmp, "acc.wav"); sf.write(acc, np.array(res.stems[1].data).T, res.sample_rate)
fo = TOTAL - VEND - 1.6  # fade ud de sidste ~1,6 s
flt = (f"[0:a]aresample=44100,afade=t=out:st={VEND}:d=0.3[a];"
       f"[1:a]aresample=44100,afade=t=in:st=0:d=0.3,afade=t=out:st={max(0.3, fo)}:d=1.6,adelay={int(VEND*1000)}|{int(VEND*1000)}[b];"
       f"[a][b]amix=inputs=2:normalize=0:duration=longest,atrim=0:{TOTAL}[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(OFF), "-t", str(VEND + 0.35), "-i", src, "-ss", "2.0", "-i", acc,
                "-filter_complex", flt, "-map", "[o]", "-ac", "2", out], check=True)
print("ok", out)
