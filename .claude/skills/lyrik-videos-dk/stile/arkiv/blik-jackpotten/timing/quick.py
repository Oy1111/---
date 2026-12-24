# hele sangen, dansk, faster-whisper large-v3-turbo (multilingual) med ordtider
from faster_whisper import WhisperModel
import soundfile as sf, json, time, sys
from huggingface_hub import snapshot_download
REPO = sys.argv[1] if len(sys.argv) > 1 else 'mobiuslabsgmbh/faster-whisper-large-v3-turbo'
for i in range(6):
    try: p = snapshot_download(REPO); break
    except Exception as e: print('retry', e, flush=True); time.sleep(10*(i+1))
m = WhisperModel(p, device='cpu', compute_type='int8', cpu_threads=4)
y, sr = sf.read('song16.wav', dtype='float32')
t0 = time.time()
segs, _ = m.transcribe(y, language='en', word_timestamps=True, beam_size=5, vad_filter=False)
out = []
for s in segs:
    print(f'{s.start:6.2f}-{s.end:6.2f} {s.text}', flush=True); out += [[w.word.strip(), round(w.start,3), round(w.end,3)] for w in s.words]
json.dump(out, open('quick.json','w'), ensure_ascii=False)
print('tid', round(time.time()-t0), flush=True)
