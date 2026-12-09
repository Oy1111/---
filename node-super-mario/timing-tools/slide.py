import sherpa_onnx, soundfile as sf, sys
D='sherpa-onnx-whisper-turbo/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'turbo-encoder.int8.onnx',decoder=D+'turbo-decoder.int8.onnx',tokens=D+'turbo-tokens.txt',language='da',task='transcribe',num_threads=2)
y,sr=sf.read(sys.argv[5] if len(sys.argv)>5 else 'mix16.wav',dtype='float32')
st,en,step,wn=map(float,sys.argv[1:5]); x=st
while x<=en:
    s=rec.create_stream(); s.set_option("max_tokens_per_second","12")
    s.accept_waveform(sr,y[int(x*sr):int((x+wn)*sr)]); rec.decode_stream(s)
    print(f"{x:6.2f} | {s.result.text}", flush=True); x+=step
