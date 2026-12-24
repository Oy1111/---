from faster_whisper import WhisperModel
import json, sys
m = WhisperModel(sys.argv[2] if len(sys.argv)>2 else "small.en", device="cpu", compute_type="int8", cpu_threads=4)
import soundfile as sf
aud,_sr=sf.read(sys.argv[1],dtype="float32")
segs, info = m.transcribe(aud, language="en", word_timestamps=True, vad_filter=False, beam_size=5, condition_on_previous_text=False)
out=[]
for s in segs:
    print(f"{s.start:7.2f}-{s.end:7.2f} {s.text}", flush=True)
    out.append({"start":s.start,"end":s.end,"text":s.text,"words":[[w.word,w.start,w.end,w.probability] for w in s.words]})
json.dump(out, open(sys.argv[3] if len(sys.argv)>3 else "fw.json","w"), ensure_ascii=False)
