from faster_whisper import WhisperModel
import json, sys, soundfile as sf
aud, sr = sf.read("song16.wav", dtype="float32")
runs = []
for model in ["medium.en", "small.en"]:
    m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4)
    for a, prompt in [(14.0, None), (15.3, "Let's get the party started."), (16.1, None), (16.9, "Let's get the party started. See you at the bar."), (17.15, None)]:
        segs, _ = m.transcribe(aud[int(a*sr):int(74*sr)], language="en", word_timestamps=True, beam_size=5, initial_prompt=prompt)
        ws = [[w.word.strip(), round(w.start+a, 3), round(w.end+a, 3)] for s in segs for w in s.words]
        runs.append({"model": model, "a": a, "words": ws}); print(model, a, len(ws), flush=True)
        json.dump(runs, open("multi.json", "w"), ensure_ascii=False)
