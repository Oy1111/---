from faster_whisper import WhisperModel
import soundfile as sf, sys
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=4)
aud, sr = sf.read("song16.wav", dtype="float32")
for item in sys.argv[1:]:
    w, t = item.rsplit("@", 1); t = float(t)
    seg, _ = m.transcribe(aud[int((t-0.03)*sr):int((t+0.8)*sr)], language="en", beam_size=3, without_timestamps=True)
    print(f"{t:6.2f} {w:<10} -> {' '.join(s.text for s in seg)}", flush=True)
