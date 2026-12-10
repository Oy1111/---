"""Vokal-separation med spleeter 2-stems via sherpa-onnx (ingen tensorflow nødvendig).

Model: https://github.com/k2-fsa/sherpa-onnx/releases/download/source-separation-models/sherpa-onnx-spleeter-2stems-fp16.tar.bz2
Brug:  python separate.py IND.wav VOKAL.wav [--model /tmp/mdl/sherpa-onnx-spleeter-2stems-fp16] [--acc AKK.wav]
IND bør være 44,1 kHz stereo: ffmpeg -i sang.mp3 -ss <start-1> -t <len+2> -ar 44100 -ac 2 seg44.wav
Husk: tider i VOKAL.wav er relative til segmentets start (læg offset til).
"""
import argparse, numpy as np, soundfile as sf, sherpa_onnx

ap = argparse.ArgumentParser()
ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--model", default="/tmp/mdl/sherpa-onnx-spleeter-2stems-fp16")
ap.add_argument("--acc", default=None)
ap.add_argument("--threads", type=int, default=4)
a = ap.parse_args()
d = a.model.rstrip("/") + "/"
cfg = sherpa_onnx.OfflineSourceSeparationConfig(
    model=sherpa_onnx.OfflineSourceSeparationModelConfig(
        spleeter=sherpa_onnx.OfflineSourceSeparationSpleeterModelConfig(
            vocals=d + "vocals.fp16.onnx", accompaniment=d + "accompaniment.fp16.onnx"),
        num_threads=a.threads))
sp = sherpa_onnx.OfflineSourceSeparation(cfg)
x, sr = sf.read(a.inp, dtype="float32", always_2d=True)
if x.shape[1] == 1: x = np.repeat(x, 2, axis=1)
out = sp.process(sample_rate=sr, samples=np.ascontiguousarray(x.T))
for i, path in enumerate([a.out, a.acc]):
    if not path: continue
    v = np.array(out.stems[i].data)
    sf.write(path, v.T if v.ndim == 2 else v, out.sample_rate)
    print("skrev", path, v.shape, out.sample_rate)
