from faster_whisper import WhisperModel
import json, sys, soundfile as sf
wav, model, a, b, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4)
aud, sr = sf.read(wav, dtype="float32"); aud = aud[int(a*sr):int(b*sr)]
prompt = "Let's get the party started. See you at the bar, you was hardly talkin'. This ain't Gucci, this is Prada, darlin'. Brake lights giving you the red skin."
segs, info = m.transcribe(aud, language="en", word_timestamps=True, beam_size=5, condition_on_previous_text=True, initial_prompt=prompt)
res = []
for s in segs:
    print(f"{s.start+a:7.2f} {s.text}", flush=True)
    res.append([[w.word.strip(), round(w.start+a, 3), round(w.end+a, 3), round(w.probability, 2)] for w in s.words])
json.dump(res, open(out, "w"), ensure_ascii=False)
