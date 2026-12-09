from faster_whisper import WhisperModel
import json,sys,soundfile as sf
m=WhisperModel(sys.argv[1],device='cpu',compute_type='int8',cpu_threads=4)
a,_=sf.read('vocals.wav',dtype='float32')
segs,_=m.transcribe(a[:16000*66],language='da',word_timestamps=True,vad_filter=False,condition_on_previous_text=False,initial_prompt="La' os tage derop af, brormand. Okay, min bror, hva' går vi ind til? 22, 2200, hvem holder festen? Tjekker hel' lokalet. Hopper ud af Benz'en, knæk en smøg.")
out=[]
for s in segs:
  for w in s.words: out.append([w.word.strip(),round(w.start,2),round(w.end,2)])
json.dump(out,open(f'fw_{sys.argv[1]}.json','w'),ensure_ascii=False)
print(' '.join(f'{w}@{a}' for w,a,b in out))
