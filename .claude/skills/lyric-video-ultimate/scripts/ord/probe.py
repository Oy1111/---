"""Probe usikre steder med lidt længere Whisper-vinduer (1,2–1,5 s), når DP-alignment fejler.
brug: python probe.py sang.wav FRA TIL [step=0.3] [vindue=1.4]
Kræver asr.py i samme mappe og modellen sherpa-onnx-whisper-turbo/ i arbejdsmappen.
Læs outputtet: et ord starter cirka der, hvor det første gang står FØRST i vinduets tekst."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
wav, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.3
L = float(sys.argv[5]) if len(sys.argv) > 5 else 1.4
sys.argv = ["asr.py", wav]
exec(open(os.path.join(here, "asr.py")).read().split("if __name__")[0])
x = a
while x < b:
    print(f"{x:6.2f}-{x + L:6.2f}  {dec_(x, x + L)}", flush=True)
    x += step
