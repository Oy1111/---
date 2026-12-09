import sherpa_onnx, soundfile as sf, json
D='sherpa-onnx-whisper-turbo/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'turbo-encoder.int8.onnx',decoder=D+'turbo-decoder.int8.onnx',tokens=D+'turbo-tokens.txt',language='da',task='transcribe',num_threads=4)
y,sr=sf.read('mix16.wav',dtype='float32')
for li in json.load(open('aligned.json')):
    for w,t in li:
        s=rec.create_stream(); s.set_option("max_tokens_per_second","10")
        s.accept_waveform(sr,y[int((t-0.03)*sr):int((t+0.8)*sr)]); rec.decode_stream(s)
        print(f"{w:12s} {t:6.2f} | {s.result.text}",flush=True)
