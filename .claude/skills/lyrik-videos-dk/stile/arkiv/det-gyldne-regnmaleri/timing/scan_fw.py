from faster_whisper import WhisperModel
import soundfile as sf, json, numpy as np
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=4)
aud, sr = sf.read("song16.wav", dtype="float32")
out = []
for x in np.arange(16.8, 72.6, 0.1):
    seg, _ = m.transcribe(aud[int(x*sr):int((x+0.8)*sr)], language="en", beam_size=1, without_timestamps=True, condition_on_previous_text=False)
    out.append([round(float(x), 2), " ".join(s.text.strip() for s in seg)])
    if len(out) % 25 == 0:
        json.dump(out, open("scan.json", "w"), ensure_ascii=False); print(x, out[-1], flush=True)
json.dump(out, open("scan.json", "w"), ensure_ascii=False); print("done")
