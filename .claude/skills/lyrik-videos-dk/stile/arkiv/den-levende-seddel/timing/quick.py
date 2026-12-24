from faster_whisper import WhisperModel
import soundfile as sf, json, time
from huggingface_hub import snapshot_download
for i in range(6):
    try: p = snapshot_download('Systran/faster-whisper-small.en'); break
    except Exception as e: print('retry', e); time.sleep(10*(i+1))
m = WhisperModel(p, device='cpu', compute_type='int8', cpu_threads=4)
y, sr = sf.read('song16.wav', dtype='float32')
segs, _ = m.transcribe(y[:int(120*sr)], language='en', word_timestamps=True, beam_size=5)
out=[]
for s in segs:
    print(f'{s.start:6.2f}-{s.end:6.2f} {s.text}', flush=True); out += [[w.word.strip(), round(w.start,3), round(w.end,3)] for w in s.words]
json.dump(out, open('quick.json','w'))
